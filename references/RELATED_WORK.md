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

Bartlett, Rudolph, Spekkens and Turner study the same binary
superpositions of the vacuum and one-particle basis states, using an
oscillator as a phase reference (Section IV in the open manuscript). Their longevity analysis tracks the average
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

## What the reliability comparison adds

The [reliability law](../science/reliability.md) compares the **fraction of the batch score lost** when a receiver must announce each independent sign before receiving the next one. The shift polynomial gives the joint benchmark. Its expansion pairs two paths ending at the same total charge. The classical reflection principle, derived in the proof, then bounds the loss of one fixed schedule. For the converse, preserving charge differences at a cut rules out some pairs. The proof also quantifies the partial loss of interference between nearby charges. Comparing the conditional transcript distributions by their square-root overlap supplies that bound. It gives an optimal exponent even under arbitrary classical feedback. The [last-level calculation](../science/last-level.md) optimizes the two possible windows at the last cut and recovers an explicit leading coefficient.

## Related receiver contracts

| Project | Contract |
|---|---|
| [Quantum Phase Reference Lifetime](https://github.com/GoGoKo699/Quantum-Phase-Reference-Lifetime/blob/1670a49127a02e03c9bc02a68f5271772afff57c/science/model.md) | The same independent signs and immediate answers with a fixed marginal accuracy for each bit. Paths with earlier wrong answers continue to matter for later marginal scores. |
| [Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) | Two copies of each sign, conclusive or abstention output, and exact return of the reference on conclusive outcomes at shared phase. Its repeated-use account includes a persistent phase offset. |
| [Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff) | Repeated copies of one sign and one joint decision, with optional abstention and reference-return constraints. |
| [Quantum Coherence Reuse](https://github.com/GoGoKo699/Quantum-Coherence-Reuse) | Prepare known coherent outputs and return the reference approximately. The resource is initial mean energy and the comparison uses joint output-state error. |

The [bibliography](references.bib) lists the external sources above. The
[science index](../science/README.md) links exact statements, constructions and
the scope of numerical checks.

## Immediate error-free labels with terminal return

[Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/0a4bfece22fe75173778f96b8137d0ca850efa3b/science/terminal-return.md) derives the triple's parity budget and the adjacent-pair return rule. This supplies the local test in the [three-copy word problem](../science/heralded-words.md). The charge windows here must keep future unambiguous tests possible, with a final pure output. The [mistake-budget analysis](https://github.com/GoGoKo699/Quantum-Phase-Reference-Lifetime/blob/81135a0a7dd1d3ab8f8d5d6273c6c5ad1cd177af/science/mistake-budget.md) instead requires single-copy answers and counts errors. Its zero-mistake event permits incorrect announcements on other runs. Neither that event nor the marginal longevity of a degraded reference imposes the branchwise constraints used here.
