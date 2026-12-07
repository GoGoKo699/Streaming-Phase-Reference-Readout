# Related work

The problem combines a shared unknown phase, mandatory immediate bit decisions
and a cap on the peak charge span retained between decisions. The figure of
merit is success on every bit of a uniformly random word.
[Model](../science/model.md)

## Reference frames and charge modes

Group averaging and the interpretation of a finite quantum system as a
relational phase reference follow the framework in Bartlett, Rudolph and
Spekkens, §§ II.B–C and IV.A.1. The related measurement perspective in § VI.A.2
supports the [educational bridge](../learning/ANCHOR_BRIDGE.md).
[Bartlett, Rudolph and Spekkens, Rev. Mod. Phys. 79, 555 (2007)](https://doi.org/10.1103/RevModPhys.79.555)

Marvian and Spekkens show that a covariant operation preserves the mode of an
operator. For $`U(1)`$, the mode is the charge difference of its two indices.
Here a memory of span $`W`$ has no mode of magnitude greater than $`W`$.
Applying this restriction at specific interarrival cuts rules out certain
terms in the whole-word measurement. The exact realization threshold
additionally uses equality of the joint benchmark.
[Marvian and Spekkens, Phys. Rev. A 90, 062110 (2014)](https://doi.org/10.1103/PhysRevA.90.062110)

## Repeated sign measurements

Bartlett, Rudolph, Spekkens and Turner, § 3, study the same binary
superpositions of the vacuum and one-particle basis states, using an
oscillator as a phase reference. Their longevity analysis tracks the average
success of a later measurement after earlier measurements, with a specified
update. That quantity addresses marginal accuracy. The streaming objective here
is the probability of a complete correct record, optimized over covariant
causal receivers subject to the retained span at each cut.
[Bartlett et al., New J. Phys. 8, 58 (2006)](https://doi.org/10.1088/1367-2630/8/4/058) ·
[Open manuscript](https://arxiv.org/abs/quant-ph/0602069)

Vaccaro, Croke and Barnett, § 3.2, consider repeated preparation of coherent
qubits using a coherent charge reservoir. Their joint outcome law exposes
correlations that marginal scores can miss. Taking all outcomes equal to
plus in their Eq. (21) yields the same unrestricted shift polynomial
$`4^{-n}(1+\Delta)^n(1+\Delta^{-1})^n`$, with $`\Delta`$ a one-rung
translation. The polynomial produces the binomial kernel used in the
[collective benchmark](../science/exact-width.md). The streaming bound
constrains charge coherence after each compulsory guess, a condition absent
from that unrestricted reservoir calculation.
[Vaccaro, Croke and Barnett, J. Phys. A 51, 414008 (2018)](https://doi.org/10.1088/1751-8121/aac112) ·
[Open manuscript](https://arxiv.org/abs/1804.05154)

## The collective benchmark

For a covariant phase-estimation score with nonnegative Fourier
coefficients, Qian and Gagatsos identify the optimal charge profile through
the largest eigenvalue of its Fourier Toeplitz matrix. The score
$`\cos^{2n}(\theta/2)`$ gives the same binomial entries as the joint
whole-word benchmark. The project also derives this matrix directly from
the word ensemble and uses the equality conditions to analyze mandatory
decisions between signal arrivals.
[Qian and Gagatsos, arXiv:2606.18169v1 (2026)](https://arxiv.org/abs/2606.18169v1)

## Related receiver contracts

| Project | Contract |
|---|---|
| [Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) | Two copies of each sign, conclusive or abstention output, and exact return of the reference on conclusive outcomes at shared phase. Its repeated-use account includes a persistent phase offset. |
| [Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff) | Repeated copies of one sign and one joint decision, with optional abstention and reference-return constraints. |
| [Quantum Coherence Reuse](https://github.com/GoGoKo699/Quantum-Coherence-Reuse) | Prepare known coherent outputs and return the reference approximately. The resource is initial mean energy and the comparison uses joint output-state error. |

The [bibliography](references.bib) lists the external sources above. The
[science index](../science/README.md) links exact statements, constructions and
the scope of numerical checks.
