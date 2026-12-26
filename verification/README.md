# Reproduce the checks

With Python 3.8 or newer and NumPy installed, run from the repository root.

```sh
python verification/check_readout.py
```

The script compares the collective Toeplitz matrix with a direct composition of the charge-conserving arrival instrument. It checks the counting kernel for the interarrival charge cuts against exhaustive pairs of words up to length five.

At $`L=W=1`$, the script evaluates the complete split-charge receiver for two and three arrivals. The two-slot score is $`(3+\sqrt{2})/8`$, compared with $`(5+\sqrt{10})/16`$ for the optimum that sends the whole interior charge sector to a single shift. The three-slot receiver chooses the second split from the first shift label and attains $`(6+2\sqrt{2}+\sqrt{3}+\sqrt{6})/32`$.

For the line $`L=W=\sqrt n`$, the script checks the two ladder eigenvalues that give the finite streaming bounds and reproduces the table below. The collective column uses one explicit uniform initial token.

| Signals $`n`$ | Span $`L=W`$ | Collective, uniform token | Streaming lower bound | Streaming upper bound |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 4 | 0.56814763 | 0.26627939 | 0.32976222 |
| 64 | 8 | 0.52880956 | 0.17242940 | 0.20480977 |
| 256 | 16 | 0.50788751 | 0.12677753 | 0.14198541 |
| 1024 | 32 | 0.49709196 | 0.10516632 | 0.11231652 |

Finite checks support the formulas. The comparison against arbitrary covariant adaptive receivers uses the analytic converse.

## Small relative loss and the last level

From the repository root, with NumPy installed, run

```sh
python verification/check_reliability.py
```

The checks address the [reliability proof](../science/reliability.md) and the [last-level optimization](../science/last-level.md).

- Enumerate pairs of binary paths with equal final charge for two through seven signals, initial spans zero through three and retained spans from the initial span through one below equality. Across 630 choices of length, spans and starting charges, each one-sided hit count agrees exactly with reflection. Their sum bounds the actual count lost at the interarrival cuts. Overflows on both sides can be counted twice.
- Combine the input signs with the Kraus amplitudes explicitly. For 24 choices of token, prefix length and suffix length, the score equals the batch value minus the weighted cut loss. These examples enforce one cut and allow the later charge range to grow. They test the cut calculation even when the full sequence of caps would prohibit that receiver.
- For a three-sign adaptive receiver with both spans one, choose middle-sector probabilities of shift zero equal to one fifth on the first cut, then two thirds or one quarter according to the first shift. The balanced token gives score **0.3875200062**. The weighted cut bound is **0.4444930816**. The strict inequality tests the direction of the bound when histories at the same charge have different transcript laws.
- For three signs, initial span one and retained span two, check all eight guesses on each of the eight possible words. Total probability is one, and the optimized score is **0.5229096603**. Here the split is at the final cut, so this receiver meets every cap. The floating point comparisons use absolute tolerance $`10^{-12}`$.
- Test the geometry of the bins when the token is much wider than one bin, including odd and even word lengths. The displacement estimates use the center of the prefix charge range including the token.

For the last cut, the script also solves the equal-weighted-sine condition by bisection. It divides all edge weights by the leading scale before solving. Subtracting two nearly equal word probabilities would lose the small difference in floating point arithmetic.

| Signals | Loss relative to its leading term at $`L=0`$ | Same ratio at $`L=\lfloor\sqrt n\rfloor`$ |
| ---: | ---: | ---: |
| 16 | 0.99163625 | 1.06951125 |
| 64 | 0.99956242 | 1.01693088 |
| 256 | 0.99997364 | 1.00409265 |

These ratios use the batch-optimal token and the best angles **at that token**. The proof uses token stability to show that optimizing the token again preserves the asymptotic coefficient.

## Thermal detector with one token

With NumPy and SymPy installed, run the benchmark and the two exact certificates from the repository root.

```sh
python verification/check_thermal_records.py
python verification/verify_width2.py
python verification/verify_thermal_width1.py
```

The first script checks the scores of the specified instruments and parity measurements. The other two verify the rational sector formula, the exact supporting planes and the stationary root isolation. See the [science account](../science/thermal-token.md).

## Three-copy conclusive histories

Run `python verification/check_span.py` with NumPy. The script starts the free recursion at the balanced token and checks mass loss, signed transport, terminal pairing and a control with the two transport kernels exchanged. For a second test it starts from a broad profile to exercise both edges of a span-80 ladder. Twelve steps give 25 live histories with total mass 0.994697207205 before terminal pairing. It checks the support and reconstructs each parent budget from the translated pieces. The broad input tests the split in isolation. The [finite-ladder proof](../science/cube-root-span.md) accounts for preparation from the small token and the many-step estimates.

The [two-sign tests](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/0a4bfece22fe75173778f96b8137d0ca850efa3b/verification/check_terminal_return.py) check optimality by rational linear programming and verify the ordered three-qubit maps on all four words.
