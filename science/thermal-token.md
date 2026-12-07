# Two thermal collisions with one detector phase token

A fixed two-call phase-estimation experiment gives a charge-span separation for a detector using one aligned token. The [thermal companion](https://github.com/GoGoKo699/Thermal-Output-Phase-Recovery/blob/main/science/finite-detector-token.md) defines the collision, the joint sensor score and the separately scored parity observable.

| Detector and record | Fisher information per two-call trial |
| --- | ---: |
| No bath record, joint sensor readout | 8/5 |
| Width 2, two streaming signs | 1.905733433730 |
| Width 1, hard first cut and both streaming signs | 1.870784955640 |
| Width 2, both signs and terminal charge | 2.090510265057 |
| Width 1, hard first cut, both signs and terminal charge | 2.033350370624 |
| Width 1, first cut with sector flag and optimized final detector | 4353/2044 |
| Optimal width 1 | 2.208451840839 |
| Optimal width 2 | 500/219 |

The charge-refined width-one sign receiver beats the original width-two sign receiver. After optimizing the full records, width 2 has a strict advantage of approximately 0.074653182. The binary thermal parity scores of the original sign receivers are 1 and 49/64 for width 2 and the width-one cut, respectively.

## Fixed experiment and benchmark

Use the two-sensor probe $`(|00\rangle+e^{2i\varphi}|11\rangle)/\sqrt2`$, at $`\varphi_0=0.3`$, and two independent equal-temperature collisions with $`p=q=c^2=s^2=1/2`$ and $`\chi=0`$. The sensor party keeps its furnished reference and both sensor outputs. The detector receives the outgoing baths and one aligned token $`R`$ in $`(|0\rangle+|1\rangle)/\sqrt2`$. Its operations are covariant and fresh ancillas are invariant. Its first neutral flag is due before the second collision. The cap applies to the spectral span of the total charge of all retained quantum registers on each transcript. A fixed flag meets the timing requirement because the experiment sets no accuracy or informativeness condition on the intermediate flag.

Sum the unnormalized symmetric logarithmic derivative Fisher information of the conditional joint sensor blocks over every detector flag. At equal bath populations the flag distribution is phase-independent: tracing out the sensor from the propagated single-sensor input coherence gives zero. The sensor SLD measurement conditioned on each flag attains the score locally.

To reproduce the benchmark, use the sign-and-charge accumulator in each slot.

```math
K_g|r,b\rangle=\frac{(-1)^{gb}}{\sqrt2}|r+b\rangle,
\qquad g,b\in\{0,1\}.
```

Width 2 retains the whole first output ladder. The width-one sign receiver projects it into $`\{0,1\}`$ and $`\{2\}`$ and records the sector. Each named sign benchmark discards terminal charge. Reading it as another flag gives the two charge-refined rows. The [record verifier](../verification/check_thermal_records.py) evaluates the complete effects and the parity statistics.

## Causal reduction

Refine the first detector flag by definite-shift Kraus labels. A covariant instrument with neutral classical outputs admits such Kraus operators. Refining the flag preserves its width and can only increase information. At width 1 each refined branch has support on input charges in $`\{0,1\}`$ or $`\{1,2\}`$ of $`R+B_1`$. Assign a singleton to either compatible window. Pool the pulled-back final effects by window and by final charge $`t`$. First-slot completeness gives the aggregate normalizations

```math
M_L=1\oplus A\oplus0,\qquad
M_H=0\oplus(I_2-A)\oplus1,\qquad 0\le A\le I_2 .
```

Effects of window $`J`$ and total charge $`t`$ can be refined to rank one. They sum to $`\Pi_t(M_J\otimes I_{B_2})\Pi_t`$. Conversely, apply $`K_J=\sqrt{M_J}`$ before the second collision, report $`J`$, then implement any positive decomposition of that block sum by conjugating the effects by the inverse of $`K_J`$ on its support. Complete the POVM on the kernel. This argument allows arbitrary neutral classical feedback and arbitrary charge degeneracy. At width 2, store $`R+B_1`$ intact and emit a fixed first flag. This realizes any final invariant POVM. Every causal detector pulls back to an invariant POVM.

The best score over positive decompositions of a block sum is concave and homogeneous in that sum. Concavity follows by combining two decompositions while retaining both sets of labels. Opposite rotations of the bath outputs conjugate the corresponding sensors by opposite rotations and fix the GHZ probe. Averaging makes $`A`$ diagonal without reducing the best score. At the operating point zero, applying $`X`$ to the token and baths and $`ZX`$ to each sensor preserves the collision and reverses $`\varphi`$. Conjugation by these flips relabels the detector charge sectors and requires no physical bit-flip operation. It exchanges the two windows and takes $`\operatorname{diag}(x,y)`$ to $`\operatorname{diag}(1-y,1-x)`$. Averaging gives $`A=\operatorname{diag}(x,1-x)`$, in the charge-one order $`(R,B_1)=(1,0),(0,1)`$. To work at $`\varphi_0`$, apply the corresponding common rotation of the bath charges to the detector effects. It acts within the total-charge blocks and consumes no reference.

In total charge one, use the detector basis with bath labels $`(00,01,10)`$. The token charge is fixed by the bath label. The two effect budgets at width 1 are $`(x,1,1-x)`$ and $`(1-x,0,x)`$. Total charge two gives the same scores by charge inversion. Each extreme total charge contributes $`1/6`$. For a diagonal budget, the outer products of $`(a,b\omega^j,c\omega^{-j})/\sqrt3`$, with $`\omega=e^{2\pi i/3}`$ and $`j=0,1,2`$, sum to $`\operatorname{diag}(a^2,b^2,c^2)`$. All three effects have equal score by symmetry. This decomposition realizes the aligned-vector witnesses.

## Sharp values

Let $`f(a,b,c)`$ be the sensor score for a bath effect vector $`a|00\rangle+b|01\rangle+c|10\rangle`$, before the factor $`1/2`$ from the token. The [phase envelope and width-two certificate](thermal-token-width-two.md) prove the global bound

```math
f(a,b,c)\le \frac{32699}{47961}|a|^2
       +\frac{30407}{47961}(|b|^2+|c|^2).
```

The aligned vector $`(1,1,1)`$ is tight. Its three-effect orbit is a projective Fourier measurement in each interior sector. It gives $`427/438`$ per interior sector and total $`1/3+427/219=500/219`$.

For width 1, let $`r`$ be the unique stationary point in $`[0.59056907708420,0.59056907708421]`$ of

```math
G(r)=f(\sqrt{1-r^2},1,r)+f(r,0,\sqrt{1-r^2}).
```

The [width-one certificate](thermal-token-width-one.md) gives global tangent bounds for the two effect budgets. At this stationary point their combined bound is constant as $`x`$ varies. The aligned phase orbits at $`x=1-r^2`$ attain both bounds, giving exactly $`1/3+G(r)`$. With the first hard cut alone, $`A=I`$, the sectors reduce to one full sector, one two-mode sector and one singleton in addition to the extremes. The full sector contributes $`427/438`$, the two-mode sector $`4/7`$ by concavity, and the singleton $`1/4`$. This gives $`4353/2044`$.

This comparison uses the streaming project's charge-span accounting and the thermal project's collision and sensor readout. The word-success converse assumes independent signs and a different score. The thermal scaling law assumes a furnished bath reference and a fixed local bath measurement. The review by Bartlett, Rudolph and Spekkens gives the underlying total-charge twirl and relational measurement. See the [learning bridge](../learning/ANCHOR_BRIDGE.md#two-thermal-collisions).
