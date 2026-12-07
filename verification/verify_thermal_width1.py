"""Verify the exact width-one optimum using the polynomials in verify_width2.py."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys

import sympy as sp

if not (Path(__file__).resolve().parent / "verify_width2.py").exists():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "width2"))
from verify_width2 import D, N, P, S, r as phase_invariant

u, v, z, p, r, c = sp.symbols("u v z p r c")
ROOT_INTERVAL = (
    Fraction(59056907708420, 10**14),
    Fraction(59056907708421, 10**14),
)


def homogenize(expression, degree):
    """Undo the first-amplitude normalization in the sector formula."""
    return sum(
        term * u**(degree - i - 2*j - k) * v**i * p**j * z**k
        for (i, j, k), term in sp.Poly(expression, S, P, phase_invariant).terms()
    )


def interval_value(polynomial):
    """Enclose a polynomial with integer coefficients by exact interval Horner."""
    left, right = ROOT_INTERVAL
    lower = upper = Fraction(0)
    for coefficient in polynomial.all_coeffs():
        products = (lower*left, lower*right, upper*left, upper*right)
        lower = min(products) + int(coefficient)
        upper = max(products) + int(coefficient)
    return lower, upper


def expansion_coefficients(base, degree, lower_half):
    """Expand the powers of base+s, or base/(1+s) with denominator cleared."""
    if lower_half:
        return [
            {k: comb(degree-i, k)*base**i for k in range(degree-i+1)}
            for i in range(degree+1)
        ]
    return [
        {k: comb(i, k)*base**(i-k) for k in range(i+1)}
        for i in range(degree+1)
    ]


def quadrant_coefficients(gap, lower_u, lower_c):
    zero = sp.Poly(0, r, domain=sp.ZZ)
    degree_u = max(i for i, j in gap)
    degree_c = max(j for i, j in gap)
    u_terms = expansion_coefficients(sp.Poly(1-r*r, r), degree_u, lower_u)
    c_terms = expansion_coefficients(sp.Poly(r, r), degree_c, lower_c)
    quadrant = defaultdict(lambda: zero)
    for (i, j), coefficient in gap.items():
        for (a, f), (b, g) in product(u_terms[i].items(), c_terms[j].items()):
            quadrant[a, b] += coefficient*f*g
    return quadrant


def shear(coefficients, first_coordinate):
    """Replace either s by s+t or t by s+t to cover the two half-quadrants."""
    zero = sp.Poly(0, r, domain=sp.ZZ)
    result = defaultdict(lambda: zero)
    for (a, b), coefficient in coefficients.items():
        if first_coordinate:
            for k in range(a+1):
                result[k, b+a-k] += comb(a, k)*coefficient
        else:
            for k in range(b+1):
                result[a+b-k, k] += comb(b, k)*coefficient
    return result


def main():
    denominator = homogenize(D, 5).subs(p, z*z)
    numerator = homogenize(N, 6).subs(p, z*z)
    first_substitution = {v: 1+c*c, z: c}
    first_denominator = sp.Poly(denominator.subs(first_substitution), u, c)
    first_numerator = sp.Poly(numerator.subs(first_substitution), u, c)
    first = sp.cancel(first_numerator.as_expr()/first_denominator.as_expr())
    pair = (2*u**3 + 8*u*u*v + 5*u*v*v + v**3)/(2*(3*u*u + 3*u*v + v*v))
    assert sp.cancel((numerator/denominator).subs(z, 0)-pair) == 0
    assert sp.cancel(
        sp.diff(pair, v, 2)
        +u*u*(15*u**3 + 27*u*u*v + 12*u*v*v + v**3)/(3*u*u+3*u*v+v*v)**3
    ) == 0

    target = {u: 1-r*r, c: r}
    first_target = sp.factor(first.subs(target))
    pair_target = sp.factor(pair.subs({u: r*r, v: 1-r*r}, simultaneous=True))
    objective = first_target + pair_target
    stationary_derivative = sp.factor(sp.diff(objective, r))
    stationary_numerator = sp.Poly(stationary_derivative.as_numer_denom()[0], r)
    stationary_denominator = sp.Poly(stationary_derivative.as_numer_denom()[1], r)
    left, right = map(sp.Rational, ROOT_INTERVAL)
    assert stationary_numerator.eval(left) > 0
    assert stationary_numerator.eval(right) < 0
    assert interval_value(stationary_numerator.diff())[1] < 0
    assert interval_value(stationary_denominator)[0] > 0

    lambda_u = sp.factor(sp.diff(first, u).subs(target))
    lambda_c = sp.factor(sp.diff(first, c).subs(target)/(2*r))
    lambda_b = sp.factor(first_target-lambda_u*(1-r*r)-lambda_c*r*r)
    pair_target_point = {u: r*r, v: 1-r*r}
    pair_u = sp.diff(pair, u).subs(pair_target_point, simultaneous=True)
    pair_v = sp.diff(pair, v).subs(pair_target_point, simultaneous=True)
    # At stationarity the sum of the two supporting planes has slope zero
    # along the feasible allocation (u,c^2)=(x,1-x), (u',v')=(1-x,x).
    assert sp.cancel(
        stationary_derivative/(2*r) + lambda_u-lambda_c-pair_u+pair_v
    ) == 0
    slopes = (lambda_u, lambda_b, lambda_c)
    scale = sp.lcm([slope.as_numer_denom()[1] for slope in slopes])
    scale_polynomial = sp.Poly(scale, r, domain=sp.ZZ)
    assert interval_value(scale_polynomial)[0] > 0
    scaled_slopes = [sp.Poly(sp.cancel(slope*scale), r, domain=sp.ZZ)
                     for slope in slopes]

    # Polynomial for (lambda_u*u + lambda_b + lambda_c*c**2)D-N.
    gap = defaultdict(lambda: sp.Poly(0, r, domain=sp.ZZ))
    for (i, j), coefficient in first_denominator.terms():
        for (di, dj), slope in zip(((1, 0), (0, 0), (0, 2)), scaled_slopes):
            gap[i+di, j+dj] += coefficient*slope
    for key, coefficient in first_numerator.terms():
        gap[key] -= coefficient*scale_polynomial

    positive_counts = []
    for lower_u, lower_c in product((False, True), repeat=2):
        quadrant = quadrant_coefficients(gap, lower_u, lower_c)
        regions = (shear(quadrant, False), shear(quadrant, True)) if lower_u == lower_c else (quadrant,)
        for coefficients in regions:
            nonzero = [coefficient for coefficient in coefficients.values()
                       if not coefficient.is_zero]
            assert all(interval_value(coefficient)[0] > 0 for coefficient in nonzero)
            positive_counts.append(len(nonzero))
    assert positive_counts == [74, 45, 74, 74, 118, 87]

    root = sp.nsolve(stationary_derivative, sp.Rational(59, 100), prec=50)
    assert left < root < right
    optimum = (sp.Rational(1, 3)+objective).subs(r, root)
    split_optimum = sp.Rational(1, 3)+(sp.Rational(427, 219)+sp.Rational(8, 7)+sp.Rational(1, 2))/2
    print("Width-one tangent certificate passed in all six regions.")
    print("Stationary amplitude r =", root.evalf(22))
    print("Optimal width-one full record =", optimum.evalf(22))
    print("Optimal full record with the fixed first charge split =", split_optimum)


if __name__ == "__main__":
    main()
