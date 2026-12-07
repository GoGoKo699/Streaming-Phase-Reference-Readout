"""Exact SymPy verification of the two-use width-2 full-record optimum."""
import sympy as sp
from sympy.polys.rings import ring

# The interior detector sector uses the effective (unnormalized) bath vector
# (1,b,c,0). Its normalized phase invariant is r = Re(b*c).
S, P, r = sp.symbols("S P r")
N = (
    -48*P**2*(S+1)
    + P*(24*S**4 + 160*S**3 + S**2*(96*r+392)
         + S*(240*r+428) - 32*r**2 + 192*r + 180)
    + 9*S**5 + S**4*(12*r+75) + S**3*(116*r+247)
    + S**2*(48*r**2+352*r+383) + S*(72*r**2+404*r+260)
    - 16*r**3 + 8*r**2 + 140*r + 50
)
D = (
    -64*P**2
    + P*(48*S**3 + 224*S**2 + S*(96*r+384) + 96*r + 240)
    + 18*S**4 + S**3*(24*r+114) + S**2*(148*r+284)
    + S*(48*r**2+312*r+330) + 64*r**2 + 220*r + 150
)
lam = sp.Rational(32699, 47961)
mu = sp.Rational(30407, 47961)


def verify_fisher_formula():
    """Verify N/D from the symmetric logarithmic derivative equation."""
    u, t, z = sp.symbols("u t z")
    ring_ut, u_p, t_p, z_p = ring([u, t, z], sp.QQ_I)
    zero, one, j = ring_ut.zero, ring_ut.one, ring_ut(sp.I)

    # Invariant relative phase sets b=u and c=t*z with |z|=1.
    # A=z*(16 rho), B=z*(16 derivative); the z removes Laurent powers.
    norm = one + u_p**2 + t_p**2
    c0 = t_p*z_p**2
    c1 = t_p
    A = [
        [z_p*(norm+1), c0-u_p*z_p, u_p*z_p-c1, z_p*norm],
        [c1-u_p*z_p, z_p*(1+t_p**2), u_p*c1, -u_p*z_p],
        [u_p*z_p-c0, u_p*c0, z_p*(1+u_p**2), -c0],
        [z_p*norm, -u_p*z_p, -c1, z_p*norm],
    ]
    B = [
        [zero, -2*j*c0, -2*j*u_p*z_p, -2*j*z_p*norm],
        [2*j*c1, zero, zero, 2*j*u_p*z_p],
        [2*j*u_p*z_p, zero, zero, 2*j*c0],
        [2*j*z_p*norm, -2*j*u_p*z_p, -2*j*c1, zero],
    ]
    identity = [[one if i == k else zero for k in range(4)] for i in range(4)]

    def product(left, right):
        return [[sum(left[i][j]*right[j][k] for j in range(4))
                 for k in range(4)] for i in range(4)]

    def trace_product(left, right):
        return sum(left[i][k]*right[k][i] for i in range(4) for k in range(4))

    powers = [identity, A]
    for _ in range(3):
        powers.append(product(powers[-1], A))
    traces = [trace_product(power, identity) for power in powers[1:]]
    m1, m2, m3, m4 = traces
    e1 = m1
    e2 = (e1*m1-m2)/ring_ut(2)
    e3 = (e2*m1-e1*m2+m3)/ring_ut(3)
    e4 = (e3*m1-e2*m2+e1*m3-m4)/ring_ut(4)
    assert e4 == z_p**4

    # If h is the characteristic polynomial of A, divide h(x)-h(-y)
    # by x+y. Cayley-Hamilton replaces the reciprocal of the Sylvester
    # operator by -[h(x)-h(-y)]/[(x+y)h(-y)], reduced modulo h in y.
    # Each coefficient below is multiplied by the common denominator.
    coefficients = {
        (3,3): -(e1*e2-e3),
        (2,3): e1*(e1*e2-e3),
        (2,2): -e1*(e1**2*e2-e1*e3+e4),
        (1,3): -(e1*e2**2-e1*e4-e2*e3),
        (1,2): e1*e2*(e1*e2-e3),
        (1,1): -(e1**3*e4+e1*e2**3-2*e1*e2*e4-e2**2*e3+e3*e4),
        (0,3): -(e1**2*e4-e1*e2*e3+e3**2),
        (0,2): e1**3*e4-e1**2*e2*e3-e1*e2*e4+e1*e3**2+e3*e4,
        (0,1): e3*(e1*e2**2-e1*e4-e2*e3),
        (0,0): e1**2*e3*e4-e1*e2**2*e4-e1*e2*e3**2+e1*e4**2+e2*e3*e4+e3**3,
    }

    # Certify the reciprocal by a polynomial reduction in the actual ring.
    check_matrix = [[zero for _ in range(5)] for _ in range(5)]
    for (a, b), value in coefficients.items():
        check_matrix[a+1][b] += value
        check_matrix[a][b+1] += value
        if a != b:
            check_matrix[b+1][a] += value
            check_matrix[b][a+1] += value
    char_reduction = [-e4, e3, -e2, e1]
    for a in range(4):
        for b in range(4):
            if a != 0 or b != 0:
                assert (check_matrix[a][b]
                        + char_reduction[a]*check_matrix[4][b]
                        + char_reduction[b]*check_matrix[a][4]) == zero
    denom = e4*(e1**2*e4-e1*e2*e3+e3**2)
    assert (check_matrix[0][0]
            + char_reduction[0]*(check_matrix[4][0]+check_matrix[0][4])) == 2*denom

    products = [product(power, B) for power in powers[:4]]
    num_computed = sum(
        value*trace_product(products[a], products[b])*(1 if a==b else 2)
        for (a, b), value in coefficients.items()
    )
    den_computed = 16*denom*z_p
    substitution = {S:u**2+t**2, P:u**2*t**2, r:u*t*(z+1/z)/2}
    num_asserted = ring_ut.from_expr(sp.expand(z**3*N.subs(substitution)))
    den_asserted = ring_ut.from_expr(sp.expand(z**3*D.subs(substitution)))
    assert num_computed*den_asserted == den_computed*num_asserted
    assert den_asserted*z_p**3 == -(e1**2*e4-e1*e2*e3+e3**2)


def verify_supporting_plane():
    """Certify the phase maximum and the exact amplitude supporting plane."""
    t, v, k = sp.symbols("t v k")
    aligned_D = D.subs(r, t)
    aligned_N = N.subs(r, t)
    amplitudes = {S:2*t+v, P:t**2}
    cross = aligned_N*D - N*aligned_D
    phase_quotient = sp.Poly(sp.cancel(cross/(t-r)), r)
    phase_certificate = sum(
        coefficient.subs(amplitudes)*(t*(k-1))**power*(k+1)**(2-power)
        for (power,), coefficient in phase_quotient.terms()
    )
    assert all(coefficient > 0 for coefficient in sp.Poly(phase_certificate, t, v, k).coeffs())

    residual = sp.Poly(((lam+mu*S)*aligned_D-aligned_N).subs(amplitudes), v)
    constant = 16*(t-1)**2*(4*t**2+8*t+5)*(77118*t**2+90571*t+31335)/47961
    assert sp.expand(residual.nth(0)-constant) == 0
    for degree in range(2, residual.degree()+1):
        assert all(coefficient > 0 for coefficient in sp.Poly(residual.nth(degree), t).coeffs())

    # The quadratic in t^2 has negative discriminant and positive leading
    # coefficient. The remaining (odd) powers have positive coefficients.
    linear = sp.Poly(residual.nth(1), t)
    assert linear.nth(4) > 0 and linear.nth(0) > 0
    assert linear.nth(2)**2 < 4*linear.nth(4)*linear.nth(0)
    assert all(coefficient > 0 for (degree,), coefficient in linear.terms()
               if degree not in (0, 2, 4))
    assert (N/D).subs({S: 2, P: 1, r: 1}) == lam+2*mu == sp.Rational(427,219)
    assert (N/D).subs({S: 0, P: 0, r: 0}) == sp.Rational(1,3)
    h = (N/D).subs({P: 0, r: 0})
    h_expected = (S**3+5*S**2+8*S+2)/(2*(S**2+3*S+3))
    assert sp.cancel(h-h_expected) == 0
    assert sp.cancel(sp.diff(h, S, 2) + (S**3+12*S**2+27*S+15)/(S**2+3*S+3)**3) == 0
    split = sp.Rational(1,3) + (lam+2*mu)/2 + h.subs(S, 1)/2 + sp.Rational(1,4)
    assert split == sp.Rational(4353,2044)


if __name__ == "__main__":
    verify_fisher_formula()
    verify_supporting_plane()
    print("Width-2 optimum =", sp.Rational(1,3)+lam+2*mu)
