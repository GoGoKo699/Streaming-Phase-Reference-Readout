"""Small deterministic checks of third differences and smooth recentering.

The initial profile is broad to exercise both edges. This checks a component
of the protocol, not the preparation cost or the asymptotic estimates.
"""

from math import exp, fsum
import numpy as np


A = np.array([1., 0., 3., 0.]) / 4
B = np.array([0., 3., 0., 1.]) / 4
S, R = 40, 3  # Test parameters only. The retained span is 2*S.


def near(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=1e-12)


def norm(x):
    return np.abs(x).sum()


def third(x):
    return np.convolve(x, [1., -3., 3., -1.])


def transport(z):
    return (np.convolve(np.maximum(z, 0), B)
            - np.convolve(np.maximum(-z, 0), A))


def advance(x):
    y = np.minimum(np.convolve(x, A), np.convolve(x, B))
    z = third(x)
    near(x.sum() - y.sum(), norm(z) / 8)
    near(third(y), transport(z))
    assert norm(third(y)) <= norm(z) + 1e-12
    return y


def cut(t):
    if t <= 0:
        return 0.
    if t >= 1:
        return 1.
    a, b = exp(-1/t), exp(-1/(1-t))
    return a / (a+b)


def weight(j):
    u = (2*R / (S+R-j))**2
    saturated = 1. if u >= 1 else u + (1-u)*cut((4*u-1)/3)
    return cut(4*(j/S-0.5)) * saturated


def check_tree():
    grid = np.arange(-S, S+1)
    p = (1 - (grid / (S+1))**2)**3
    tree = [p / p.sum()]
    moved = {-1: 0., 1: 0.}
    spill = 0.
    for step in range(1, 13):
        # Charge coordinates use the moving center, +3/2 per sign.
        q = grid[0] - 1.5 + np.arange(len(grid)+3)
        new_grid = np.arange(-S, S+1) if step % 2 == 0 else np.arange(-S, S)+0.5
        right = np.array([weight(j) for j in q])
        left = right[::-1]
        masks = {-1: left, 0: 1-left-right, 1: right}
        children = []
        for x in tree:
            y = advance(x)
            spill += y[np.abs(q) > S].sum()
            recovered = np.zeros_like(y)
            for direction, mask in masks.items():
                part = mask * y
                assert np.all(part >= 0)
                occupied = part > 0
                if not np.any(occupied):
                    continue
                shift = direction * (3*S // 4)
                j = q[occupied] - shift
                assert np.all(np.abs(j) <= S)
                index = (j - new_grid[0]).astype(int)
                child = np.zeros_like(new_grid, dtype=float)
                child[index] = part[occupied]
                near(new_grid[index] + shift, q[occupied])
                recovered[occupied] += child[index]
                if direction:
                    moved[direction] += child.sum()
                children.append(child)
            near(recovered, y)
        predicted = fsum(x.sum() - norm(third(x))/8 for x in tree)
        tree, grid = children, new_grid
        total = fsum(x.sum() for x in tree)
        near(total, predicted)
        near(sum(tree), sum(tree)[::-1])
        z, w = third(tree[0]), third(tree[-1])
        assert norm(transport(z) - transport(w)) <= norm(z-w) + 1e-12
    assert len(tree) == 25 and spill > 0 and moved[1] > 0
    near(total, 0.994697207205)
    near(moved[1], 0.033569423576)
    near(moved[1], moved[-1])
    print(f"After 12 signs: {len(tree)} branches, mass {total:.12f}")
    print(f"Total mass moved per direction {moved[1]:.12f}")
    print(f"Total mass outside before recentering {spill:.12g}")


def check_free():
    x = np.array([0.5, 0.5])
    # A sign error in the transport identity changes the first iterate.
    z = third(x)
    wrong = np.convolve(np.maximum(z, 0), A) - np.convolve(np.maximum(-z, 0), B)
    assert norm(third(advance(x)) - wrong) > 0.1
    for step in range(1, 1001):
        x = advance(x)[1:-1]  # forced zeros at the two extreme charges
        assert len(x) == step + 2
        y = np.pad(x, (0, len(x) % 2))
        paired = 2 * np.minimum(y[::2], y[1::2]).sum()
        assert x.sum() - paired <= norm(np.diff(np.pad(x, 1))) + 1e-12
        if step in (1, 2, 10, 100, 1000):
            print(f"Free step {step}: mass {x.sum():.12f}, disjoint pairs {paired:.12f}")
    near(x.sum(), 0.219374697485)


if __name__ == "__main__":
    check_free()
    check_tree()
