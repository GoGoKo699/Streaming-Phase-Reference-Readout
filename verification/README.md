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

## Thermal detector with one token

With NumPy and SymPy installed, run the benchmark and the two exact certificates from the repository root.

```sh
python verification/check_thermal_records.py
python verification/verify_width2.py
python verification/verify_thermal_width1.py
```

The first script checks the scores of the specified instruments and parity measurements. The other two verify the rational sector formula, the exact supporting planes and the stationary root isolation. See the [science account](../science/thermal-token.md).
