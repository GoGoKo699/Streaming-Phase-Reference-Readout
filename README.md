# Streaming Phase Reference Readout

How much charge range must a receiver retain to read a word one bit at a time? A source encodes independent uniform bits in equatorial qubits and supplies one phase-aligned reference token. The phase is unknown. The receiver must give each answer before the next qubit arrives, and a trial succeeds only when every answer is right.

Optimize the token within charge span $`L`$. For a word of $`n\ge2`$ bits, the exact threshold for matching the best simultaneous measurement is

```math
W_{\mathrm{exact}}=L+n-1.
```

Here $`W`$ is the peak charge span of all quantum systems retained between arrivals. Arbitrary charge degeneracy and neutral classical feedback are allowed. A number-preserving binary instrument attains the threshold by reporting the sign and retaining the coherent charge sum.

## Almost matching the joint measurement

How many charge levels does the receiver need as the tolerance shrinks? Let the allowed **relative** loss from the joint score be $`e^{-a}`$. When $`L=O(\sqrt n)`$, $`a\to\infty`$ and $`a=o(n)`$, the minimum retained span obeys

```math
W_a\sim\sqrt{na}.
```

For example, losing at most one part in $`n`$ requires span asymptotic to $`\sqrt{n\ln n}`$. The [reliability law](science/reliability.md) gives a sharper formula including the initial span and covers exponentially small tolerances. The asymptotic statement requires decreasing tolerance. For fixed word length and tolerance the [finite program](science/finite-width.md) gives the exact comparison.

To attain the exponential rate, center the optimal joint token in a larger ladder. At each arrival read the sign within each sector while preserving coherence across the retained charges. Remove one unit of charge every second slot to keep the accumulated charge centered. Give an answer even on overflow. For an initial span of order at most the square root of the word length and a retained span growing faster than that scale, no feedback strategy improves the leading exponent below the exact threshold. At **one level below exact equality**, splitting the middle charges between two overlapping windows gives the [leading loss including its coefficient](science/last-level.md).

| Question | Established result |
| --- | --- |
| How is the best batch probability computed? | The leading eigenvalue of a binomial Toeplitz matrix. |
| What span is enough for a small relative loss? | If $`L\asymp\sqrt n`$, the necessary and sufficient order is $`\min\{n,\sqrt{n\log(1/\epsilon)}\}`$. |
| What happens if the receiver retains only the original charge range? | At $`L=W\sim\sqrt n`$, optimal streaming success tends to **8.48%**. The batch success has limiting lower bound **48.61%**. |
| Can a finite device be optimized exactly? | An explicit finite conic program covers all causal instruments under the span constraint. |

The finite program constructs optimal charge-shift instruments from a binary tree of charge profiles. Its size grows exponentially with the word length. Alternating two fixed charge shifts gives the asymptotically optimal streaming probability when the token already fills the permitted ladder at the diffusive scale.

## Three copies, no wrong labels and a returned token

Can one balanced two-level token support arbitrarily long words? Give the receiver three copies of each sign and let it abstain. A wrong label is forbidden even on an abandoned run. The token has to come back exactly when the whole word succeeds.

**A retained charge span of order $`n^{1/3}`$ is necessary and sufficient for success bounded away from zero.** To reach the positive limiting probability available with unlimited span, the ratio $`W/n^{1/3}`$ must tend to infinity.

[Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) derives the allowed conclusive charge weights and how to recover the token. The [three-copy streaming theorem](science/heralded-words.md) shows how to use that budget over time. The receiver preserves coherence across charges, splits off part of the profile near either end and shifts it inward. The original one-copy reliability law concerns mandatory guesses.

## When the source phase diffuses

Suppose the first signal is aligned to the token and each later phase takes an independent Gaussian step of variance $\kappa$. With initial span comparable to $\sqrt n$ and sufficient memory, the probability of reading every sign stays bounded away from zero exactly when $\kappa n^2$ stays bounded. The immediate receiver still attains the collective score. [Derivation and checks](science/phase-diffusion.md)

## Science

- [Receiver model and resource accounting](science/model.md)
- [Batch benchmark and exact streaming threshold](science/exact-width.md)
- [Approximate width and the critical whole-word gap](science/approximate-width.md)
- [Sharp reliability exponent and required span](science/reliability.md)
- [The price of the last charge level](science/last-level.md)
- [Exact finite-width optimization](science/finite-width.md)
- [Relationship to earlier work](references/RELATED_WORK.md)

## Thermal phase recovery with one token

The same charge accounting applies to the two-call detector in [Thermal Output Phase Recovery](https://github.com/GoGoKo699/Thermal-Output-Phase-Recovery). The [joint study](science/thermal-token.md) gives optimal full-record Fisher information of 2.208451840839 at width 1 and exactly 500/219 at width 2 for a fixed two-qubit GHZ probe. A width-one receiver already exceeds the original width-two sign-record benchmark.

## Learn and reproduce

Read the [reference-frame bridge](learning/ANCHOR_BRIDGE.md) and work through the [30 milestones](learning/MILESTONES.md). The [reproduction guide](verification/README.md) runs finite checks of the batch kernel, charge-cut bound, receiver instruments, reflected walks, and the last-level formula. The [file guide](llms.txt) maps questions to the relevant proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
