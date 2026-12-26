# Keeping the charge span at the cube-root scale

[Experiment and theorem](heralded-words.md) · [Free smoothing](free-smoothing.md)

A hard cut through a smooth profile can create a large third difference. Instead, split off a small part of the profile near either edge and translate that part inward. The split probability grows smoothly to one before overflow. The receiver learns which translation to apply, without learning the charge.

We prove a lower bound with a ladder of span $`2S`$. After a short initial interval the probability of reading all $`n`$ signs and returning the token is at least

```math
M_\infty\exp\{-C(S^{-1/2}+n/S^3)\},
\qquad n\ge S,\quad S\ \text{sufficiently large}.
```

Here $`M_\infty\gt0`$ is the limit without a cap. Take $`S=\min(n,\lfloor W/2\rfloor)`$. For bounded positive spans or bounded lengths, returning the sole token each round gives $`2^{-n}`$, so adjusting absolute constants covers the remaining cases in the [theorem](heralded-words.md).

## The receiver

Write $`M,Z`$ for the mass and absolute third-difference sum, **summed over all live branches**. Profiles are unnormalized. Use moving coordinates centered at the initial midpoint and then advanced by $`3/2`$ per arrival. Sites alternate between integers and half-integers with unit spacing. This is bookkeeping. Actual charge transfers are integers, and the two grids in $`[-S,S]`$ each fit a ladder of span $`2S`$.

For each branch form $`y=F(x)`$ in the new coordinates. The two kernels $`A,B`$ of the [free step](free-smoothing.md) now have mean zero and jumps of size at most $`3/2`$. The mass lost is $`Z/8`$ across the branches before the split.

Fix a sufficiently large constant $`R`$, independent of $`S`$, and take $`S`$ much larger. Define

```math
d(j)=S+R-|j|,\quad
w_+(j)=\chi(4j/S-2)\,
 \sigma\!\left(\frac{4R^2}{(S+R-j)^2}\right),\quad
w_-(j)=w_+(-j).
```

Here $`\chi`$ increases smoothly from zero to one on $`[0,1]`$, constant outside. Use $`\sigma(u)=u+(1-u)\chi((4u-1)/3)`$ for $`u\ge0`$. This equals $`u`$ below $`1/4`$ and one above 1. Only sites within a fixed number of steps of the ladder are needed.

* Keep $`(1-w_+-w_-)y`$ in place.
* Move $`w_+y`$ left by $`\lfloor3S/4\rfloor`$ and $`w_-y`$ right by the same amount. Record the branch and use its own profile on the next arrival.

The outer masks have disjoint supports. Each moved part lands in $`|j|\le S/2`$ and each overflow site is moved with certainty. The split is feasible by the sector rule, costs no mass and uses no extra coherent charge register. At the last step perform the adjacent-pair return on each child before announcing the sign.

## Mass stays away from the edges

Set $`v(j)=(S+R-j)^{-5}+(S+R+j)^{-5}`$, comparable to $`d(j)^{-5}`$, and let $`P`$ be the sum of $`v(j)x_j`$ over all branches and sites. During any interval starting with mass $`M_0`$,

```math
P_{t+1}\le(1-c/S^2)P_t+C M_0/S^7. \qquad (1)
```

Here and below positive constants may change between estimates. To see (1), bound $`F`$ by the average of the two kernels, then apply the actual split to this upper bound. At an input site $`j`$, the mean-zero step increases the expected weight by at most $`C_0 d(j)^{-7}`$ by Taylor's theorem. This constant is independent of large $`R`$. For $`|j|\ge 7S/8`$, every possible landing site moves inward with probability at least $`c_0 R^2/d(j)^2`$. A move decreases the weight by at least $`c_1 d(j)^{-5}`$. Choosing $`R`$ large gives net drift at most $`-c v(j)/S^2`$. Elsewhere the Taylor cost and $`v(j)/S^2`$ are both $`O(S^{-7})`$, and moving cannot increase the weight. This proves (1). In particular $`P_t\le P_0+C M_0/S^5`$.

## The cost of splitting a smooth profile

Use the backward difference on each unit grid. Let $`a(j)`$ be a smooth function of $`j/S`$ between 1 and 2, equal to 1 for $`|j|\le S/2`$ and 2 for $`|j|\ge3S/4`$. Put

```math
E=\sum a(j)|\Delta^3 x_j|,\qquad
H=\sum_{|j|\ge3S/4}d(j)^{-2}|\Delta^3 y_j|.
```

All sums include histories. The quantity $`H`$ is taken **after** the free step and **before** splitting. In particular $`Z\le E\le2Z`$. Let $`e`$ be the sum of the third-difference norms of the two moved parts and of the change to the unmoved part relative to $`y`$. This compares the actual split with a free step whose two extra children are zero. We claim

```math
\begin{aligned}
 E_{\mathrm{next}}&\le E-cH+C Z/S^2+C P,\\
 e&\le C H+C Z/S^2+C P. \qquad (2)
\end{aligned}
```

**The free step.** Writing $`z=\Delta^3x`$, the signed update is $`B*z_+-A*z_-`$. Thus its absolute value is bounded by two positive mean-zero walks on the two parts. The weighted norm after that step is at most $`E+C Z/S^2`$ since the second derivative of $`a`$ is $`O(S^{-2})`$. Its ordinary norm is at most $`Z`$.

**Leading terms of the split.** In $`\Delta^3(wy)_j`$ retain $`w(j)\Delta^3 y_j`$ first. The three mask weights sum to one. On the outer region a translated term goes from weight 2 to weight 1, with moved fraction at least $`c d(j)^{-2}`$. Elsewhere moved terms cannot increase the weight. These leading terms therefore save at least $`cH`$ in the first inequality. In the second their contribution is at most $`C H+C Z/S^2`$, since the move probability outside the outer region is $`O(S^{-2})`$. These comparisons hold also in the three extra sites touched by the differences.

**Product errors.** The remaining terms for either outer mask are

```math
3\Delta w_j\,\Delta^2 y_{j-1}
+3\Delta^2w_j\,\Delta y_{j-2}
+\Delta^3w_j\,y_{j-3}.
```

The central mask has the negative sum of those errors. On a dyadic shell $`r\le d(j)\lt 2r`$ each mask difference of order $`k=1,2,3`$ is bounded by $`C_R r^{-2-k}`$. This follows by differentiation, including the transition regions $`d\asymp R`$ and $`d\asymp S`$. Extend profiles by zero. For an interval $`J`$ in the shell let $`Y,D`$ denote the sums of $`y`$ and $`|\Delta^3 y|`$ on its enlargement by $`4h+6`$ sites on each side, with $`h=\max(1,\lfloor\eta r\rfloor)`$ and $`\eta`$ small. Then, on the sites needed for the product terms,

```math
\begin{aligned}
\sum|\Delta^2y|&\le 4Y/h^2+2(h-1)D,\\
\sum|\Delta y|&\le 2Y/h+(h-1)(4Y/h^2+2(h-1)D).
\end{aligned}
```

For the first inequality average the second difference over two independent length-$`h`$ boxes. Each smoothed difference of a box has norm $`2/h`$ and a translation by one site costs at most the local third-difference norm. For the second, use one box and the first estimate on the enlarged interval. Splitting shells into left and right intervals gives bounded overlap of the enlargements since $`R`$ is large and $`\eta`$ is small.

Multiplication by the mask bounds and summation now cost, for arbitrarily small $`\epsilon\gt0`$,

```math
\epsilon\sum d(j)^{-2}|\Delta^3y_j|
  +C_\epsilon\sum d(j)^{-5}y_j
\le\epsilon H+C_\epsilon(Z/S^2+P).
```

Indeed $`h-1\le\eta r`$ and $`h\ge\eta r/2`$. The last estimate uses bounded jumps and $`y\le(A+B)*x/2`$. Choose $`\eta`$ after $`R`$ to absorb the errors, including the bounded multiplier and the three children, into the saving in $`H`$. This proves (2).

## A contraction over short intervals

For any integer $`1\le T\le\delta S^2`$ with $`\delta`$ a sufficiently small fixed constant, the following estimate holds for some $`\rho\lt1`$:

```math
E_T\le\rho E_0+C M_0 T^{-3/2}
           +C T(P_0+M_0/S^5). \qquad (3)
```

Write $`U=\sum_{t\lt T}H_t`$ and $`D_0=P_0+M_0/S^5`$. Iterating (1) and (2) first gives $`\max_{t\le T}E_t\le(1+C\delta)E_0+CTD_0`$. Summing those same estimates gives

```math
E_T\le(1+C\delta)E_0-cU+CTD_0,\qquad
\sum_{t\lt T} e_t\le CU+C\delta E_0+CTD_0 .
```

Compare each starting profile with free evolution for $`T`$ steps, always on its unmoved history and zero on its other descendants. In the third differences the free update is nonexpansive in the sum of absolute values. Indeed, for two scalar values the distances between positive parts and between negative parts sum to their original distance, and both kernels preserve positive mass. The discrepancy on the tree is therefore at most $`\sum e_t`$ by induction. [Free smoothing](free-smoothing.md) gives

```math
E_T\le2Z_T\le C M_0T^{-3/2}+CU+C\delta E_0+CTD_0.
```

A fixed convex combination of the two bounds for $`E_T`$ cancels $`U`$. The coefficient of $`E_0`$ is then strictly below one for small enough $`\delta`$, proving (3). This step accounts for all translated histories, including rare ones that move repeatedly.

## Starting from the supplied token

Run freely for $`m=\lfloor S/2\rfloor`$ signs. The occupied span increases by one each step and stays centered. At this point $`M_m\ge M_\infty`$, $`P_m=O(S^{-5})`$ and $`E_m=O(m^{-3/2})`$. We now apply (3) to intervals whose lengths start at $`m`$ and grow by a factor $`b\gt1`$ with $`\rho b^{3/2}\lt1`$, stopping at $`T_*=\lfloor\delta S^2\rfloor`$. Use $`\min(T_*,\lfloor bT\rfloor)`$ for each next length. Truncate the last interval if the word ends.

By (1), $`P=O(S^{-5})`$ throughout. On each interval of planned length $`T`$, its starting and intermediate $`E`$ are $`O(T^{-3/2})`$. For the starting values this follows by induction in (3), since $`T S^{-5}\le C T^{-3/2}`$ and the rescaled contraction is strict. For intermediate values use the maximum estimate above. Hence each interval costs $`O(T^{-1/2})`$ in mass. Up to the first interval of length $`T_*`$ the total cost is $`O(S^{-1/2})`$ by the geometric sum.

## Arbitrarily many further signs

At the start of equal intervals of length $`T_*`$ maintain

```math
P_0\le B_0 M_0/S^5,\qquad E_0\le D_1 M_0/S^3 .
```

These hold initially for sufficiently large constants by the startup bounds and $`M_\infty\gt0`$. Choose $`B_0`$ first. By (1), the end value in units of $`M_0/S^5`$ is at most $`e^{-c\delta/2}B_0+C`$, strictly below $`B_0`$ with fixed slack. Next choose $`D_1`$ large. By (3), the end value in units of $`M_0/S^3`$ is at most $`\rho D_1+C_\delta+C(B_0+1)`$, again with fixed slack. The intermediate bound gives $`E_t=O(M_0/S^3)`$ throughout, so the relative mass loss is at most $`C T/S^3`$ on any prefix of length $`T\le T_*`$. In particular the full loss is $`O(1/S)`$. Both slack bounds thus still hold relative to the **ending** mass, closing the induction.

Multiplying the survival factors costs at most $`Cn/S^3`$ in negative log probability. At the end, pair consecutive charges on each branch. The [first-difference estimate](free-smoothing.md) and Hölder's inequality bound the aggregate discarded mass by $`7M^{2/3}Z^{1/3}`$. During startup this is $`O(S^{-1/2})`$, while in the equal intervals it is $`O(M/S)`$. Together with the startup loss this proves the claimed bound with exact terminal return.

[Reproduce the split and transport checks](../verification/README.md)
