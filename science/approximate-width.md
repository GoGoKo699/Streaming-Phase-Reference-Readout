# Approximate width and the whole-word gap

We use the [receiver model](model.md), with $`W\ge L`$. Let the relative deficit be one minus the streaming optimum divided by the batch optimum. Fix positive constants $`a\le b`$. Uniformly for $`a\sqrt n\le L\le b\sqrt n`$ and all sufficiently small positive $`\epsilon`$, the minimum width for relative deficit at most $`\epsilon`$ is of order

```math
\min\{n,\sqrt{n\log(1/\epsilon)}\}.
```

Constants may depend on $`a,b`$. The minimum applies to finite words, including deficits exponentially small in $`n`$. The exact threshold in [the preceding proof](exact-width.md) supplies the linear cap.

## Buffered receiver

Use the number-preserving sign instrument of the exact receiver. Embed the token in a ladder with $`m`$ vacant levels on each side. At step $`t`$, subtract either zero or one charge unit so the total amount removed by then is $`\lfloor t/2\rfloor`$. Use the resulting binary instrument on input charges that land inside the ladder. Measure an overflow charge separately, report a bit on that branch and continue with an invariant memory. The full instrument is trace preserving even on overflow.

The correct nonoverflow amplitude is a sum over fair Bernoulli charge walks. A walk with cumulative count $`B_t`$ shifts the initial profile by $`B_t-\lfloor t/2\rfloor`$ before the slot projection. When its largest displacement is at most $`m`$, it preserves the entire initial support. The batch benchmark is the squared norm of the same sum without projections. For each walk, loss by projection has norm at most one. The triangle inequality bounds the total lost amplitude by the probability of a larger displacement.

The exponential maximal bound for the centered Bernoulli walk gives

```math
\Pr\!\left(\max_{t\le n}|B_t-\lfloor t/2\rfloor|\gt m\right)
\le 2\exp[-2(m-1)^2/n].
```

For example, apply the exponential supermartingale bound separately to $`B_t-t/2`$ and its negative using the Bernoulli moment bound $`\cosh(u/2)\le e^{u^2/8}`$. The difference of the squared norms is at most twice the lost amplitude. This yields additive loss at most $`4\exp[-2(m-1)^2/n]`$. The batch success is uniformly bounded below in the stated regime by the uniform-token Rayleigh quotient and the binomial local limit estimate. The additive bound therefore gives the relative-width upper bound with span $`L+2m`$.

## Charge-cut lower bound

Symmetrize sign guesses by charge-invariant sign flips. Before an interarrival cut, refine the prefix instrument by its classical transcript and fixed net Kraus charge shift. A coherence between prefix basis states whose charges differ by more than $`W`$ survives in no fixed-shift branch. The corresponding effective whole-word POVM entry vanishes. Positivity and the sign symmetrization bound every other entry by its batch value.

Let

```math
p_r(d)=4^{-r}\binom{2r}{r+d}.
```

This is the law of the difference of two independent fair $`r`$-step Bernoulli walks. In the Toeplitz element for token levels $`j,k`$, equality of the full charges forces the signal difference to be $`d=k-j`$. At the middle cut $`t=\lfloor n/2\rfloor`$, the absolute prefix charge difference equals the absolute remaining signal difference $`|v|`$. Thus an entrywise upper bound is the reduced kernel

```math
\sum_{|v|\le W}p_{n-t}(v)\,p_t(d-v).
```

One can likewise keep all cuts and use the full lazy difference walk killed on leaving $`[-W,W]`$. Its bridge mass bounds the entire streaming kernel, even with arbitrary adaptive transcript-dependent charge spectra.

For $`\sqrt n\le W\le n/8`$, restrict the deleted terms to $`W< v\le W+\lfloor\sqrt n\rfloor`$. Stirling bounds give $`p_r(u)\ge c r^{-1/2}\exp(-C u^2/r)`$ for $`|u|\le r/2`$, and $`p_n(d)\le C n^{-1/2}`$. For large enough $`n`$, the two binomial terms are in this range because $`|d|\le b\sqrt n`$. The conditional deleted mass, uniformly in the token levels, is at least

```math
c_b\,\exp(-C_bW^2/n).
```

Use the bound entrywise against each nonnegative normalized token profile and optimize. Smaller widths incur a fixed positive loss by monotonicity. Widths larger than $`n/8`$ already satisfy the claimed order lower bound. This proves the matching order and a strictly positive relative gap at any bounded ratio $`W/\sqrt n`$ in the stated regime.

## Exact limit on the original ladder

The one-slot discrimination probability with an arbitrary state on a ladder of span $`W`$ is bounded by

```math
g(W)=\frac{1+\cos(\pi/(W+2))}{2}.
```

The phase-twirled Helstrom trace norm involves only adjacent charge blocks. For weights $`p_j`$, positivity bounds each block's trace norm by $`\sqrt{p_jp_{j+1}}`$. Maximizing their sum uses the largest eigenvalue of the path adjacency matrix divided by two. The bound permits sparse charges, degeneracy, and a mixed state. Condition success sequentially on previous correct reports. Every next sign is still independent and equally likely, giving a word probability at most $`g(L)g(W)^{n-1}`$.

For $`L=W`$, let $`S`$ be the truncated charge raise on this ladder. Alternate the two instruments that have correct nonoverflow amplitude maps $`(I+S)/2`$ and $`(I+S^\dagger)/2`$. The top eigenvalue of their paired product is

```math
b(W)=\cos^2\!\left(\frac{\pi}{2W+3}\right).
```

Indeed, four times the product is tridiagonal with nearest-neighbor entries one, diagonal two and last diagonal one. Its positive sine eigenvector has the boundary conditions of a zero left ghost entry and a right ghost entry equal to minus the last entry. The positive eigenvector makes the correct nonoverflow probability $`b(W)^n`$ for even $`n`$. For odd $`n`$, the probability is at least $`b(W)^{n+1}`$, since the extra slot can only reduce the event. Overflow reports are still scored.

Both factors equal $`1-\pi^2/(4W^2)+O(W^{-3})`$. When $`W\to\infty`$ and $`n/W^2\to\tau`$ with positive finite $`\tau`$, the streaming optimum converges to $`e^{-\pi^2\tau/4}`$. In particular, $`L=W\sim\sqrt n`$ gives **0.08480497**. The batch uniform-token Rayleigh quotient converges to

```math
\frac{1}{\sqrt{\pi}}\int_{-1}^{1}(1-|u|)e^{-u^2}\,du
=\operatorname{erf}(1)-\frac{1-e^{-1}}{\sqrt{\pi}}.
```

It gives the limiting lower bound **0.48606496** on optimal batch success. These limits use identical token widths and the same success criterion. The full asymptotic curve for arbitrary unequal fixed ratios of $`L`$ and $`W`$ to $`\sqrt n`$ remains open. The [finite-width program](finite-width.md) supplies exact finite instances of that comparison.
