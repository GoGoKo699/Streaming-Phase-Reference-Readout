"""Independent history and transfer calculations of the diffusion kernel."""
from itertools import product
from math import comb, exp, isclose


def weights(n, variance):
    row = {0: 1.}
    for step in range(1, n+1):
        new = {}
        for x, a in row.items():
            for y, p in ((x-1, .25), (x, .5), (x+1, .25)):
                w = exp(-variance*y*y/2) if step < n else 1.
                new[y] = new.get(y, 0.) + a*p*w
        row = new
    return row


def direct(n, variance):
    row = {}
    for b in product(range(2), repeat=n):
        for a in product(range(2), repeat=n):
            d = sum(b)-sum(a)
            power = sum((sum(b[r:])-sum(a[r:]))**2 for r in range(1, n))
            row[d] = row.get(d, 0.) + 4**(-n)*exp(-variance*power/2)
    return row


for n in range(1, 7):
    for kappa in (0, .03, 1.):
        tab = weights(n, kappa)
        brute = direct(n, kappa)
        for d, value in tab.items():
            assert isclose(value, brute[d], rel_tol=1e-11)
            assert isclose(value, tab[-d])
            if kappa == 0:
                assert value == comb(2*n, n+d)*4**(-n)
        if n == 2:
            assert isclose(tab[0], .25+exp(-kappa/2)/8)
        if n == 1:
            assert tab[1] == .25

print('PASS')
