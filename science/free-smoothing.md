# Why the losses are summable

[Three-copy model](heralded-words.md) · [Capped proof](cube-root-span.md)

Without a span cap, keep every conclusive sector coherent. For a nonnegative, finitely supported charge profile $`x`$, write

```math
A=(1,0,3,0)/4,\quad B=(0,3,0,1)/4,\quad
F(x)=\min(A*x,B*x),\quad \Delta x_j=x_j-x_{j-1}.
```

The kernels start at zero and the minimum is pointwise. Put $`M=\|x\|_1`$ and $`Z=\|\Delta^3x\|_1`$. Since $`4(A-B)*x=\Delta^3x`$, one step costs precisely $`Z/8`$ in probability. The key estimate is

```math
\|\Delta^3 F^t(x)\|_1\le C M t^{-3/2}\qquad(t\ge1).
```

This rate makes the total future cost finite. A broad enough profile can survive indefinitely with positive probability.

## Two walks that cancel

Write $`z=\Delta^3x=z_+-z_-`$ with nonnegative parts. Subtracting $`z_+/4`$ from $`A*x`$ gives $`F(x)`$, so

```math
\Delta^3F(x)=B*z_+-A*z_-.
```

Thus the two signs of the third difference move by different walks and cancel wherever they meet. Their combined mass never increases. After $`k`$ steps their surviving parts are bounded separately by $`U=B^{*k}*z_+`$ and $`V=A^{*k}*z_-`$, by induction. The surviving parts are disjoint, so their combined loss is at least $`\sum_j\min(U_j,V_j)`$. This comparison already accounts for all earlier cancellations.

**Finding nearby opposite mass.** Assume $`M\gt0`$ and set $`r=(M/Z)^{1/3}\ge1/2`$. Match the equal masses $`Z/2`$ of each sign in increasing order. The transport cost is $`\|\Delta^2 x\|_1`$ because the net mass crossing each edge is the cumulative sum of $`z`$ and no edge carries traffic both ways. With $`u_h`$ uniform on $`0,\ldots,h-1`$ and $`h=\lceil r\rceil`$,

```math
\|\Delta^2x\|_1
\le \|u_h*u_h*\Delta^2 x\|_1+(h-1)Z
\le 4M/h^2+(h-1)Z\le5rZ.
```

Here a unit translation costs at most $`Z`$, the mean double translation is $`h-1`$, and $`\|\Delta u_h\|_1=2/h`$. At least $`Z/4`$ of the matched mass travels distance at most $`20r`$.

**Making the parities agree.** Choose $`k=\lceil1600r^2\rceil`$ or the next integer. The two displacements have laws $`k+2\,\mathrm{Bin}(k,1/4)`$ and $`2\,\mathrm{Bin}(k,3/4)`$. Both means are $`3k/2`$. One choice of $`k`$ aligns the output parity for at least $`Z/8`$ of the nearby mass. The two translated means then differ by at most $`\sqrt k/2`$ on these pairs.

Each aligned pair has overlap at least $`e^{-3}/8`$. Indeed, the intervals of radius $`\sqrt k`$ around the means share at least $`\sqrt k/2`$ sites of that parity. Each binomial assigns at least $`e^{-3}/(4\sqrt k)`$ to every index within $`\sqrt k/2`$ of its mean. To see this, Chebyshev's inequality in radius $`\sqrt k`$ gives a modal probability at least $`1/(4\sqrt k)`$. Moving right from a mode, the log loss per step is at most

```math
\log\frac{(1-p)(i+1)}{p(k-i)}
\le\frac{i-kp+1-p}{p(k-i)}\le\frac4{\sqrt k}
```

in the stated range for $`p=1/4,3/4`$ and $`k\ge400`$. There are at most $`\sqrt k/2+1`$ steps. Reflection handles the left side.

The minimum of two sums dominates the sum of paired minima. Consequently $`Z`$ falls by a factor at most $`\rho=1-e^{-3}/64`$ within $`1608r^2`$ steps. Repeat using the original mass upper bound $`M`$ and each current $`Z_i`$. The successive $`r_i=(M/Z_i)^{1/3}`$ grow at least geometrically by $`\rho^{-1/3}`$. Through the end of block $`i`$ the elapsed time is at most $`1608r_i^2/(1-\rho^{2/3})`$, and within that block the third difference has norm at most $`M/r_i^3`$. For any time $`j`$ before the end of that block, $`j+1`$ is bounded by this same elapsed-time bound. This gives $`Z_j\le CM/(j+1)^{3/2}`$ with $`C=(1608/(1-\rho^{2/3}))^{3/2}`$. Extinction needs no further blocks.

## Positive limit with exact return

Start from $`b=(1/2,1/2)`$ and put $`x_t=F^t(b)`$, $`M_t=\|x_t\|_1`$. These masses decrease to a computable limit $`M_\infty`$ with

```math
0\le M_t-M_\infty\le C/(4\sqrt t)\qquad(t\ge1).
```

To prove strict positivity, first start from $`u_h*u_h*u_h`$. Its third difference has norm at most $`8/h^3`$. Monotonicity of that norm for the first $`h^2`$ steps and the tail estimate thereafter bound total loss by $`O(1/h)`$. Choose one sufficiently large finite $`h`$. From the balanced token, every free step grows a consecutive positive interval by one site. Some finite iterate therefore dominates a positive multiple of a translate of this profile. Order preservation, translation symmetry and homogeneity of $`F`$ give $`M_\infty\gt0`$.

Let $`P_t`$ be the optimal full success probability with terminal return. By the [sector bound](heralded-words.md), translating each refined history back by its charge shift and summing gives at most $`x_t`$, since $`\sum_iF(y_i)\le F(\sum_i y_i)`$. Hence $`P_t\le M_t`$. Conversely, on the free output pair charges $`2j,2j+1`$ and keep equal weights from each pair. Each accepted pair returns the balanced token by a definite shift. Perform this filter before the final announcement. The lost mass is at most $`\|\Delta x_t\|_1`$. Single-box smoothing as above gives

```math
\|\Delta x\|_1\le 2M/h+(h-1)\|\Delta^2x\|_1\le7M^{2/3}Z^{1/3}
\qquad(h=\lceil r\rceil).
```

Thus $`M_t-7C^{1/3}/\sqrt t\le P_t\le M_t`$. The optimal terminal-return probability and the free mass converge to the same strictly positive number.
