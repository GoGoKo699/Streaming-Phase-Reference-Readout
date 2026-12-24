"""Finite checks of reflected walks, charge cuts and the last-level receiver."""

from collections import defaultdict
from itertools import accumulate, product
from math import asin, comb, cos, fsum, isqrt, pi, sin, sqrt

import numpy as np


def near(observed, reference):
    if not abs(observed - reference) <= 1e-12:
        raise AssertionError((observed, reference))


def check_reflection():
    """Enumerate meeting pairs directly, with only interarrival walls enforced."""
    cases = 0
    for n in range(2, 8):
        paths = [tuple(accumulate(bits, initial=0))
                 for bits in product(range(2), repeat=n)]
        for span in range(4):
            for left, right in product(range(span + 1), repeat=2):
                pairs = []
                for x, y in product(paths, repeat=2):
                    if left + x[n] != right + y[n]:
                        continue
                    both = ((left, x), (right, y))
                    walk = [2 * (j + p[t]) - t - span
                            for j, p in both for t in range(n + 1)]
                    ladder = [j + p[t] - t // 2
                              for j, p in both for t in range(1, n)]
                    pairs.append((max(walk), min(walk), max(ladder), min(ladder)))

                for width in range(span, span + n - 1):
                    offset = (width - span) // 2
                    up = sum(a > width for a, _, _, _ in pairs)
                    down = sum(b < -width for _, b, _, _ in pairs)
                    lost = sum(c + offset > width or d + offset < 0
                               for _, _, c, d in pairs)
                    center = n + width + 1
                    skew = span - left - right
                    assert up == comb(2 * n, center + skew)
                    assert down == comb(2 * n, center - skew)
                    assert lost <= up + down
                    cases += 1
    assert cases == 630
    print(f"Reflection counts and overflow bounds: {cases} cases")


def histories(token, cut, angles, word, guesses):
    """Propagate computational paths from signs through all slot Kraus maps.

    One two-window split occurs at 'cut'. Leave all later charge sums
    unrestricted. Histories interfere only at equal final charge and shift.
    """
    outputs = defaultdict(float)
    n = len(word)
    for bits in product(range(2), repeat=n):
        signal = 1.0
        readout = 1.0
        for x, g, b in zip(word, guesses, bits):
            signal *= (-1) ** (b * x) / sqrt(2)
            readout *= (-1) ** (b * g) / sqrt(2)
        for j, initial in enumerate(token):
            q = j + sum(bits[:cut])
            amp = initial * signal * readout
            for shift, factor in enumerate((cos(angles[q]), sin(angles[q]))):
                if q - shift not in range(len(angles) - 1):
                    near(factor, 0)
                    continue
                outputs[shift, j + sum(bits) - shift] += factor * amp
    return fsum(v * v for v in outputs.values())


def cut_loss(token, cut, remaining, angles):
    """Weighted Hellinger loss from the cut bound, using all ordered pairs."""
    amplitudes = np.convolve(token, [comb(cut, j) / 2**cut for j in range(cut + 1)])
    loss = 0.0
    for r, s in product(range(len(amplitudes)), repeat=2):
        if abs(r - s) <= remaining:
            kernel = comb(2 * remaining, remaining + r - s) / 4**remaining
            distance2 = ((cos(angles[r]) - cos(angles[s]))**2
                         + (sin(angles[r]) - sin(angles[s]))**2)
            loss += 0.5 * amplitudes[r] * amplitudes[s] * kernel * distance2
    return loss


def batch_matrix(n, span):
    return np.array([[comb(2 * n, n + i - j) / 4**n for i in range(span + 1)]
                     for j in range(span + 1)])


def check_cut():
    """Saturation in the relaxation with only one cut, including asymmetric tokens."""
    for token in ([1.0], [3/5, 4/5], [2/3, 1/3, 2/3]):
        for cut, k in product((1, 2), range(1, 5)):
            n = cut + k
            last = cut + len(token) - 1
            angles = [pi * (r / last)**2 / 2 for r in range(last + 1)]
            batch = np.dot(token, batch_matrix(n, len(token) - 1).dot(token))
            prediction = batch - cut_loss(token, cut, k, angles)
            for word in product(range(2), repeat=n):
                near(histories(token, cut, angles, word, word), prediction)
    print("Weighted cut calculation: 24 single-cut receivers")


def check_feedback():
    """Mix transcript laws for an adaptive W=L=1 receiver at the second cut."""
    paths = list(product(range(2), repeat=3))  # token, first bit, second bit
    laws = np.zeros((4, 4))  # prefix charge, shift transcript
    counts = np.zeros(4)
    branches = {}
    for j, a, b in paths:
        r = j + a + b
        counts[r] += 1
        law = np.zeros(4)
        p = (1.0, 1/5, 0.0)[j + a]
        for d, first in enumerate((p, 1 - p)):
            if not first:
                continue
            # The previous shift selects the next split.
            q = (1.0, (2/3, 1/4)[d], 0.0)[r - d]
            law[2*d:2*d+2] = (first * q, first * (1 - q))
        near(law.sum(), 1.0)
        laws[r] += law
        branches[j, a, b] = np.sqrt(law)

    vectors = np.sqrt(laws / counts[:, None])
    amplitudes = counts / (4 * sqrt(2))
    bound = 0.0
    for r, s in product(range(4), repeat=2):
        affinity = np.dot(vectors[r], vectors[s])
        if abs(r - s) > 1:
            near(affinity, 0.0)
        else:
            bound += amplitudes[r] * amplitudes[s] * affinity * (0.5 if r == s else 0.25)

    # Enumerate all computational histories on the correct outcome. The
    # transmitted and detected sign factors cancel for each input word.
    output = defaultdict(float)
    for (j, a, b), factors in branches.items():
        for code, amp in enumerate(factors):
            if not amp:
                continue
            d, e = divmod(code, 2)
            retained = j + a + b - d - e
            assert retained in (0, 1)
            for last in range(2):
                output[code, retained + last] += amp / (8 * sqrt(2))
    score = fsum(x**2 for x in output.values())
    # Independent two-level Kraus matrix composition for the same splits.
    near(score, 0.3875200062246993)
    assert score < bound - 1e-12
    print(f"Adaptive score {score:.10f}, weighted cut bound {bound:.10f}")


def check_three_bits():
    """Every outcome on all eight words. The cut is the last one."""
    token = [1 / sqrt(2)] * 2
    d = asin((sqrt(73) - 1) / 12)
    angles = [0, d, pi / 2 - d, pi / 2]
    words = list(product(range(2), repeat=3))
    prediction = (35 - 6 * (1 - cos(d)) - 9 * (1 - sin(2 * d))) / 64
    for word in words:
        scores = {g: histories(token, 2, angles, word, g) for g in words}
        near(fsum(scores.values()), 1.0)
        near(scores[word], prediction)
    print(f"Three-bit score at L=1, W=2: {prediction:.10f}")


def check_bins():
    """Check both displacements when the bin size is small beside the token."""
    for n, span, width in ((2**24, 4096, 2**22), (2**24 + 1, 4097, 2**22),
                           (2**20, 0, 2**18), (2**18, 31, 2**13)):
        m = n // width
        t = n - 4 * m * m
        first = (t + span - width) // 2 - 2 * m
        limit = (t + span + width) // 2 + m
        last = first + m * ((limit - first) // m + 1)
        assert first >= 0 and last + m - 1 <= t
        assert last - (first + m - 1) > width
        for q, edge in ((first, 0), (last + m - 1, span)):
            for j in (edge, abs(edge - min(m - 1, span))):
                assert 0 <= q - j <= t
                assert abs(2 * (q - j) - t) <= width - span + 10 * m
    print("Bin endpoints: 4 geometries")


def edge_ratio(n, span):
    """Fixed Perron token. Optimize angles using equal weighted sines."""
    t = n - 1
    _, vectors = np.linalg.eigh(batch_matrix(n, span))
    token = np.abs(vectors[:, -1])
    a = np.convolve(token, [comb(t, j) / 2**t for j in range(t + 1)])
    # Scale before the solve to retain the exponentially small deficit.
    weights = a[:-1] * a[1:] / (t * token[0]**2 / 4**t)
    lo, hi = 0.0, min(weights)
    for _ in range(64):
        mid = (lo + hi) / 2
        if fsum(asin(mid / w) for w in weights) < pi / 2:
            lo = mid
        else:
            hi = mid
    increments = [asin(lo / w) for w in weights]
    near(fsum(increments), pi / 2)
    cost = fsum(w * sin(d / 2)**2 for w, d in zip(weights, increments))
    return cost / (1 - 1 / sqrt(2))


if __name__ == "__main__":
    check_reflection()
    check_cut()
    check_feedback()
    check_three_bits()
    check_bins()
    print("n    last-cut loss / leading term (Perron token)")
    print("      L=0          L=floor(sqrt(n))")
    for size in (16, 64, 256):
        print(f"{size:3}   {edge_ratio(size, 0):.8f}   "
              f"{edge_ratio(size, isqrt(size)):.8f}")
