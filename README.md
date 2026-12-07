# Streaming Phase Reference Readout

How much charge range must a receiver retain to read a word one bit at a time? A source encodes independent uniform bits in equatorial qubits and supplies one phase-aligned reference token. The phase is unknown. The receiver must give each answer before the next qubit arrives, and a trial succeeds only when every answer is right.

For a token of charge span $`L`$ and at least two bits, the exact threshold for matching the best simultaneous measurement is

```math
W_{\mathrm{exact}}=L+n-1.
```

Here $`W`$ is the peak charge span of all quantum systems retained between arrivals. Arbitrary charge degeneracy and neutral classical feedback are allowed. A number-preserving binary instrument attains the threshold by reporting the sign and retaining the coherent charge sum.

| Question | Established result |
| --- | --- |
| How is the best batch probability computed? | The leading eigenvalue of a binomial Toeplitz matrix. |
| What span is enough for a small relative loss? | If $`L\asymp\sqrt n`$, the necessary and sufficient order is $`\min\{n,\sqrt{n\log(1/\epsilon)}\}`$. |
| What happens if the receiver retains only the original charge range? | At $`L=W\sim\sqrt n`$, optimal streaming success tends to **8.48%**. The batch success has limiting lower bound **48.61%**. |
| Can a finite device be optimized exactly? | An explicit finite conic program covers all causal instruments under the span constraint. |

The finite program constructs optimal charge-shift instruments from a binary tree of charge profiles. Its size grows exponentially with the word length. Alternating two fixed charge shifts gives the asymptotically optimal streaming probability when the token already fills the permitted ladder at the diffusive scale.

## Science

- [Receiver model and resource accounting](science/model.md)
- [Batch benchmark and exact streaming threshold](science/exact-width.md)
- [Approximate width and the critical whole-word gap](science/approximate-width.md)
- [Exact finite-width optimization](science/finite-width.md)
- [Relationship to earlier work](references/RELATED_WORK.md)

## Thermal phase recovery with one token

The same charge accounting applies to the two-call detector in [Thermal Output Phase Recovery](https://github.com/GoGoKo699/Thermal-Output-Phase-Recovery). The [joint study](science/thermal-token.md) gives optimal full-record Fisher information of 2.208451840839 at width 1 and exactly 500/219 at width 2 for a fixed two-qubit GHZ probe. A width-one receiver already exceeds the original width-two sign-record benchmark.

## Learn and reproduce

Read the [reference-frame bridge](learning/ANCHOR_BRIDGE.md) and work through the [30 milestones](learning/MILESTONES.md). The [reproduction guide](verification/README.md) runs finite checks of the batch kernel, charge-cut bound, receiver instruments, and scaling formulas. The [file guide](llms.txt) maps questions to the relevant proofs.
