"""Reproduce the finite and scaling examples for streaming phase readout."""

from collections import Counter
from itertools import accumulate, product
from math import comb, cos, erf, exp, isclose, isqrt, pi, sqrt

import numpy as np


def binomial_probability(trials, weight):
    if 0 <= weight <= trials:
        return comb(trials, weight) / (1 << trials)
    return 0.0


def collective_matrix(n, token_span):
    return np.array([
        [binomial_probability(2 * n, n + j - k) for k in range(token_span + 1)]
        for j in range(token_span + 1)
    ])


def arrival_matrix(n, token_span):
    """Compose the correct-sign map of the uncapped retaining instrument."""
    amplitudes = np.eye(token_span + 1)
    for _ in range(n):
        next_amplitudes = np.zeros((len(amplitudes) + 1, token_span + 1))
        next_amplitudes[:-1] += amplitudes / 2
        next_amplitudes[1:] += amplitudes / 2
        amplitudes = next_amplitudes
    return amplitudes


def strip_count(n, memory_span, separation):
    """Count ordered pairs of words surviving every interarrival charge cut."""
    counts = Counter({separation: 1})
    for t in range(1, n + 1):
        next_counts = Counter()
        for charge, count in counts.items():
            for step, multiplicity in ((-1, 1), (0, 2), (1, 1)):
                next_charge = charge + step
                if t == n or abs(next_charge) <= memory_span:
                    next_counts[next_charge] += multiplicity * count
        counts = next_counts
    return counts[0]


def brute_strip_count(n, memory_span, separation):
    weights = [tuple(accumulate(word, initial=0)) for word in product((0, 1), repeat=n)]
    return sum(
        w[-1] - v[-1] + separation == 0
        and all(abs(w[t] - v[t] + separation) <= memory_span for t in range(1, n))
        for w in weights
        for v in weights
    )


def single_slot_bound(span):
    return (1 + cos(pi / (span + 2))) / 2


def paired_ladder_eigenvalue(span):
    return cos(pi / (2 * span + 3)) ** 2


def split_instrument(split):
    """Return the W=1 instrument indexed by bit guess and charge shift."""
    instrument = np.zeros((2, 2, 2, 4))
    shift_zero = (1.0, split, 0.0)
    for guess, charge, bit in product(range(2), repeat=3):
        total = charge + bit
        coefficient = (-1) ** (guess * bit) / sqrt(2)
        fractions = (shift_zero[total], 1 - shift_zero[total])
        for shift, fraction in enumerate(fractions):
            if 0 <= total - shift <= 1:
                instrument[guess, shift, total - shift, 2 * charge + bit] = (
                    coefficient * sqrt(fraction)
                )
    np.testing.assert_allclose(
        sum(k.T @ k for k in instrument.reshape(4, 2, 4)), np.eye(4), atol=1e-14
    )
    return instrument


def final_instrument():
    last = np.zeros((2, 3, 4))
    for guess, charge, bit in product(range(2), repeat=3):
        last[guess, charge + bit, 2 * charge + bit] = (-1) ** (guess * bit) / sqrt(2)
    np.testing.assert_allclose(sum(k.T @ k for k in last), np.eye(4), atol=1e-14)
    return last


def small_protocol_success(token, split_by_transcript, n):
    """Evaluate a complete W=1 receiver on the all-correct subevent."""
    signal = [np.array([1, (-1) ** bit]) / sqrt(2) for bit in range(2)]
    split = {key: split_instrument(value) for key, value in split_by_transcript.items()}
    last = final_instrument()

    success = 0.0
    for word in product(range(2), repeat=n):
        branches = {(): token}
        for bit in word[:-1]:
            branches = {
                shifts + (d,): split[shifts][bit, d] @ np.kron(retained, signal[bit])
                for shifts, retained in branches.items()
                for d in range(2)
            }
        for retained in branches.values():
            output = last[word[-1]] @ np.kron(retained, signal[word[-1]])
            success += np.vdot(output, output).real
    return success / (1 << n)


def balanced_examples():
    token = np.ones(2) / sqrt(2)
    two_slots = small_protocol_success(token, {(): 0.5}, n=2)
    three_slots = small_protocol_success(token, {(): 0.5, (0,): 1 / 3, (1,): 2 / 3}, n=3)
    return two_slots, three_slots


def check_finite_identities():
    for n in range(1, 11):
        for token_span in range(5):
            arrivals = arrival_matrix(n, token_span)
            np.testing.assert_allclose(
                arrivals.T @ arrivals, collective_matrix(n, token_span), atol=1e-14
            )

    for n in range(2, 6):
        for width in range(4):
            for separation in range(-4, 5):
                assert strip_count(n, width, separation) == brute_strip_count(
                    n, width, separation
                )

    for n in range(2, 11):
        for token_span in range(5):
            for separation in range(-token_span, token_span + 1):
                count = comb(2 * n, n + separation) if abs(separation) <= n else 0
                assert strip_count(n, token_span, separation) <= count
                assert strip_count(n, token_span + n - 1, separation) == count

    for span in range(13):
        shift = np.eye(span + 1, k=-1)
        forward = (np.eye(span + 1) + shift) / 2
        pair = forward.T @ forward
        assert isclose(np.linalg.eigvalsh(pair)[-1], paired_ladder_eigenvalue(span))
        one_slot = np.eye(span + 1) / 2 + (shift + shift.T) / 4
        assert isclose(np.linalg.eigvalsh(one_slot)[-1], single_slot_bound(span))

    assert isclose(np.linalg.eigvalsh(collective_matrix(2, 1))[-1], 5 / 8)
    two_slots, three_slots = balanced_examples()
    assert isclose(two_slots, (3 + sqrt(2)) / 8)
    assert isclose(three_slots, (6 + 2 * sqrt(2) + sqrt(3) + sqrt(6)) / 32)

    one_shift_matrix = np.array([[3, 1.5], [1.5, 2]]) / 8
    values, vectors = np.linalg.eigh(one_shift_matrix)
    one_shift = small_protocol_success(vectors[:, -1], {(): 1.0}, n=2)
    assert isclose(one_shift, values[-1])
    assert isclose(one_shift, (5 + sqrt(10)) / 16)


def print_scaling_examples():
    print(" n      L=W    batch uniform     online lower     online upper")
    for n in (16, 64, 256, 1024):
        span = isqrt(n)
        uniform = np.ones(span + 1) / sqrt(span + 1)
        batch = uniform @ collective_matrix(n, span) @ uniform
        lower = paired_ladder_eigenvalue(span) ** n
        upper = single_slot_bound(span) ** n
        print(f"{n:4}    {span:3}     {batch:.8f}        {lower:.8f}        {upper:.8f}")
    batch_limit = erf(1) - (1 - exp(-1)) / sqrt(pi)
    online_limit = exp(-(pi ** 2) / 4)
    print(f"Limit of the uniform-token batch curve: {batch_limit:.8f}")
    print(f"Limit of both online bounds: {online_limit:.8f}")


def main():
    check_finite_identities()
    two_slots, three_slots = balanced_examples()
    print(f"Two-slot split-charge receiver: {two_slots:.8f}")
    print(f"Three-slot adaptive split-charge receiver: {three_slots:.8f}")
    print_scaling_examples()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
