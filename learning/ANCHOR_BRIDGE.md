# From quantum reference frames to streaming readout

A receiver sees one pulse at a time. Each pulse carries a sign relative to a
phase shared with a finite quantum reference. The receiver reports a bit before
the next pulse arrives. A good next-bit success probability can still lead to
a poor chance of reading the entire word. The [model](../science/model.md)
specifies the input, timing and score.

The educational anchor is **Stephen D. Bartlett, Terry Rudolph and Robert W.
Spekkens, *Reference frames, superselection rules, and quantum information***,
Reviews of Modern Physics 79, 555–609 (2007). The readings below refer to the
authors' open, dated **arXiv v3, April 10, 2007**. The scientific arguments for
charge span and whole-word success are developed in this repository.
[Published article](https://doi.org/10.1103/RevModPhys.79.555) ·
[Open v3 PDF](https://arxiv.org/pdf/quant-ph/0610030v3)

## Targeted reading

| Read in the review | Bring to this project |
|---|---|
| [§§ II.B–C, phase references and group averaging](https://arxiv.org/pdf/quant-ph/0610030v3#page=4) | Apply a common rotation to all supplied systems. Averaging removes coherence between different total charges and preserves coherence within each total charge. Use this for M02–M06. |
| [§ IV.A.1, quantization of a phase reference](https://arxiv.org/pdf/quant-ph/0610030v3#page=21) and [§ IV.B, general reference frames](https://arxiv.org/pdf/quant-ph/0610030v3#page=24) | Treat the token as a physical register. Its coherence combines with signal coherence to form a relative phase within a fixed total-charge block. Use this for M05–M09. |
| [§ VI.A.2, measuring relational degrees of freedom](https://arxiv.org/pdf/quant-ph/0610030v3#page=44) | The measurement can act on the token and signal together. The measurable comparison belongs to their joint state. Use this for M08–M13. |
| [§ VI.B.2, degradation of a quantum reference frame](https://arxiv.org/pdf/quant-ph/0610030v3#page=46) | Repeated measurements change a bounded reference. The review works through a directional example. Here the test uses phase, requires one decision per arrival and scores a complete word. Use this for M11–M12 and M20–M22. |

The review writes phase rotations using total photon number for its optical
example. Here $`Q`$ is an integer charge in units of the signal gap, so the
rotation is $`e^{i\phi Q}`$. Photon number is one realization. In the project
$`j`$ labels an initial token charge, $`b\in\{0,1\}`$ labels a computational
basis charge, and the unknown sign bit determines the phase between those
two basis states. The initial token cap $`L`$ and the peak retained span
$`W`$ refer to different resources. Charges $`a,\ldots,a+W`$ occupy
$`W+1`$ rungs, and translating every charge by the same known amount
leaves $`W`$ unchanged.

## First complete example

Take two signs, a charge-eigenstate token ($`L=0`$), and no retained charge
spread ($`W=0`$). A joint measurement sees total signal charge zero or two
with combined probability $`1/2`$. Each sector is one-dimensional, with the
same conditional state for every word. Guessing scores $`1/4`$ there. The
charge-one sector has basis $`\lvert01\rangle,\lvert10\rangle`$. Their relative
sign tells whether the two input signs agree. This sector occurs with
probability $`1/2`$ and lets the joint receiver identify the word with
probability $`1/2`$. Its complete score is

```math
\frac12\cdot\frac14+\frac12\cdot\frac12=\frac38.
```

For a causal receiver, the initial token has only one charge and the
distribution of the first guess is identical for either sign. A retained
system in one charge sector and a neutral classical record offer no relative
phase for the next sign. Even conditional on a correct first guess, the
second sign is fresh and its best success probability is $`1/2`$. The complete
score is $`1/4`$. A retained span of one suffices to recover the joint value
through the [coherent accumulator](../science/exact-width.md).

## Steps developed in the project

| Step | Where it is derived |
|---|---|
| Convert invariant word discrimination to a positive matrix on the initial charge ladder. | [Collective benchmark and exact width](../science/exact-width.md) |
| Use equality of the joint measurement bound to show what every attaining causal implementation must preserve through its last cut. | [Exact charge-span converse](../science/exact-width.md) |
| Compare a buffered charge walk to the joint score and bound the loss from missing charge separations. | [Approximate span](../science/approximate-width.md) |
| Determine finite performance through a recursion over the charge profile on a correct branch. | [Finite-width optimization](../science/finite-width.md) |

The [30 milestones](MILESTONES.md) assemble these steps in order.
[Related work](../references/RELATED_WORK.md) identifies research ingredients
used in the comparison.

## From the phase average to a reliability estimate

The shared phase average in §§ II.B–C is the reason to count **two paths**. For a token in charge zero, the binary basis paths 010 and 100 both end at charge one. They can interfere even though their charges differ after the first signal. A record revealing which path was taken can reduce the joint score. An end-to-end calculation must account for what that record reveals at intermediate times.

The following steps extend the reference-frame discussion to a complete word.

1. **Compute a fractional loss.** In the two-sign example above, removing one memory level costs $`3/8-1/4=1/8`$ in absolute probability. Relative to the joint score this is one third. In [the reliability law](../science/reliability.md) the relative convention matters because the joint score can itself vanish.
2. **Follow a pair.** Draw one charge path forward and the other backwards from their matching endpoint. After subtracting the average drift and doubling the displacement, the steps are plus or minus one. Reflecting this walk at a wall counts the pairs that can be affected by overflow.
3. **Measure what the record reveals.** Replace each branch probability by its square root. The resulting vectors have length one. Identical branch distributions give inner product one, and disjoint distributions give zero. A path of neighboring charges must cover this distance even when no single neighboring pair is perfectly distinguishable.
4. **Remove just one level.** Two overlapping charge intervals suffice at the last cut. Their square-root probabilities form the sine and cosine of an angle. The [two-window calculation](../science/last-level.md) explains why the optimal angle can vary at small sizes, and why the two ends set the leading loss at large sizes.

M24–M30 connect this reasoning to the finite receiver. The repeated-use examples in § VI.B.2 motivate the task. The word deficit, weighted cut and final-angle optimization are derived here.

## Two thermal collisions

For the [joint thermal instance](../science/thermal-token.md), use [§§ II.B–C](https://arxiv.org/pdf/quant-ph/0610030#page=4) for the common charge twirl and [§ IV.A.1](https://arxiv.org/pdf/quant-ph/0610030#page=21) for the physical phase token. Use [§ VI.A.2](https://arxiv.org/pdf/quant-ph/0610030#page=44) to read the final measurement as a comparison within each total-charge sector. Connect M05–M09 and M25–M26 by reducing a first-slot width-one instrument to two charge windows. Then compare the Fisher information of the original signs with the score that also keeps terminal charge.

## A different use of the same charge sectors

Revisit sections II.B–C and IV.A.1 with [three copies per sign](../science/heralded-words.md). Averaging over the one common phase still leaves the even and odd alternatives in the same joint sector. Apply VI.A.2 and VI.B.2 to successive conclusive records. If the detector learned the sector, the next step would lose its phase information. A smooth split records only a shift and leaves a known pure profile on each conclusive history. Its third differences determine what the next announcement costs.
