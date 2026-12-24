# How much charge range buys a small relative loss?

The receiver must guess every bit as it arrives. To approach the best joint measurement, should the receiver adjust its charge transfers to the past record? A fixed schedule already attains the optimal exponential rate. The reason involves **pairs** of charge histories. A rare excursion contributes to the lost score through histories that meet it at the same final charge.

[Model](model.md) · [Collective benchmark](exact-width.md) · [One missing level](last-level.md) · [Checks](../verification/README.md)

## Reliability law

The $`n`$ bits are independent and fair. Each equatorial signal and one disposable token share an unknown phase. The token has charge span at most $`L`$. The cap $`W`$ applies to the total retained charge span at each interarrival cut, including every quantum register. Allow arbitrary covariant instruments, neutral classical feedback and charge degeneracy. All trials are scored on the entire word.

Optimize the token separately for each receiver. Define

```math
\begin{aligned}
\lambda &=P_{\mathrm{batch}}(n,L),\\
\Delta &=1-P_{\mathrm{stream}}(n,L,W)/\lambda,\\
h&=W/\sqrt n .
\end{aligned}
```

All logarithms are natural. The fair-coin rate function uses the convention $`0\ln 0=0`$.

```math
\begin{aligned}
2I(z)&=(1+z)\ln(1+z)\\
&\quad +(1-z)\ln(1-z),\\
0&\le z\le 1 .
\end{aligned}
```

**Theorem.** Fix $`C\gt 0`$. Uniformly for $`0\le L\le C\sqrt n`$, $`h\to\infty`$ and $`W\le L+n-2`$,

```math
\begin{aligned}
F&=2nI((W-L)/n),\\
-\ln\Delta&=F+O_C(\ln h).
\end{aligned}
```

The estimate includes a charge eigenstate as the only available token ($`L=0`$). In that case the collective success itself tends to zero. The comparison still controls the fraction of that success retained by streaming. At $`W=L+n-1`$ the [exact accumulator](exact-width.md) has zero deficit.

## Designing for a target

Write $`W_a`$ for the least span achieving $`\Delta\le e^{-a}`$. The following limits assume $`L\le C\sqrt n`$ as above.

**Subexponential accuracy.** If $`a\to\infty`$ and $`a=o(n)`$, put $`z_a=I^{-1}(a/(2n))`$. Then

```math
\begin{aligned}
W_a&=L+n z_a\\
&\quad +O_C(\sqrt{n/a}\,\ln a),\\
W_a&\sim\sqrt{na}.
\end{aligned}
```

**Exponential accuracy.** If $`a/n\to\gamma\gt0`$, then $`W_a/n\to z`$ with $`2I(z)=\min\{\gamma,\ln 4\}`$. For $`\gamma\gt\ln 4`$ one eventually needs the entire exact span. The [last-level formula](last-level.md) gives the boundary cost more precisely.

For example, to lose at most one part in $`n`$ of the optimal joint score, the leading span is $`\sqrt{n\ln n}`$. In the first formula the initial span is an additive term. When $`L`$ is of order $`\sqrt n`$, the remainder is smaller than this term even for slowly increasing $`a`$.

To invert the theorem, increasing $`W`$ can only help. At $`L+n z_a`$ one has $`h\sim\sqrt a`$ since $`I(z)=z^2/2+O(z^4)`$ near zero. Changing $`W`$ by either sign of a sufficiently large constant times $`\sqrt{n/a}\ln a`$ brackets the target, rounding outwards to integer widths. Indeed $`\partial F/\partial W=2I'((W-L)/n)`$ stays of order $`\sqrt{a/n}`$ throughout this interval. For linear $`a`$ use fixed fractions of $`n`$ on either side of the limiting solution and the exact span as the upper endpoint. At the penultimate width $`F/n\to\ln 4`$, which also proves the claim for $`\gamma\gt\ln 4`$.

The theorem leaves open the general limiting curve when $`L/\sqrt n`$ and $`W/\sqrt n`$ approach unequal positive constants. The [equal-span case](approximate-width.md) has a separate solution.

## The collective token is stable

Let $`M=L+1`$ and set $`p_s(d)=4^{-s}\binom{2s}{s+d}`$ with out-of-range coefficients zero. For a normalized vector $`c`$ of nonnegative token amplitudes, the best batch score is $`c^{\mathsf T}Tc`$ with $`T_{jl}=p_n(j-l)`$. Linearity at fixed receiver permits pure tokens, and within-sector operations absorb phases. Let $`u`$ be the normalized positive top eigenvector. Reflection gives $`u_j=u_{L-j}`$.

In what follows, $`\lesssim`$ and $`\asymp`$ allow constants depending only on $`C`$. By Stirling's bounds each entry of $`T`$ is comparable to $`1/\sqrt n`$. The row sums bound the top eigenvalue. The eigenvector equation compares every pair of entries of $`u`$. Thus

```math
\lambda\asymp M/\sqrt n,\qquad
u_j\asymp 1/\sqrt M .
```

For $`f_j=c_j/u_j`$, expansion using $`Tu=\lambda u`$ gives

```math
\begin{aligned}
\lambda-c^{\mathsf T}Tc
&=\tfrac12\sum_{j,l} T_{jl}u_j u_l(f_j-f_l)^2 .
\end{aligned}
```

Since $`T_{jl}\gtrsim\lambda u_j u_l`$, the right side dominates a constant times $`\lambda`$ times the variance of $`f`$ under weights $`u_j^2`$. That variance is $`1-\langle c,u\rangle^2\ge\|c-u\|^2/2`$. Hence any receiver with score $`P`$ satisfies

```math
\|c-u\|^2\lesssim 1-P/\lambda .
```

An attempt to save memory by emptying an end of the token ladder must also pay this loss.

## A centered receiver and a reflected walk

Supply the token $`u`$ with its lowest charge translated to $`\lfloor(W-L)/2\rfloor`$ inside the ladder $`0,\ldots,W`$. Use the [binary sign instrument](approximate-width.md#buffered-receiver), removing a cumulative $`\lfloor s/2\rfloor`$ units after slot $`s`$. For any overflow, record a separate charge outcome, report a bit and continue guessing. The last slot needs no truncation. This protocol uses a fixed sequence of transfers on the retained branch. It requires no estimate of the unknown phase or knowledge of which answers were right.

At phase zero in the untruncated accumulator, each basis path starting at $`j`$ has amplitude $`2^{-n}u_j`$ on the correct record. A common phase multiplies all paths in a given final charge by the same factor. The two factors $`1/\sqrt{2}`$ per slot come from the signal and the instrument. Squaring at a common final charge pairs two paths. The nonoverflow score loses only pairs for which at least one path overflows. Overflow reports may add to this lower bound.

Write $`B_s`$ for the number of upward steps in the first $`s`$ binary digits. Set $`X_s=2j-L+2B_s-s`$. Twice the translated rung minus $`W`$ equals

```math
X_s+(s\bmod 2)-((W-L)\bmod 2).
```

Overflow therefore requires $`|X_s|\ge W+1`$. A path from $`j`$ and a path from $`l`$ contributing to the same final charge have the same $`X_n`$. Follow the first walk forward and the second backwards. This gives a bijection to all unit-step walks of length $`2n`$ from $`2j-L`$ to $`2l-L`$.

Reflect the tail after the first visit to $`W+1`$. The new endpoint is $`2(W+1)-(2l-L)`$. Every walk to that endpoint crosses the wall, so reflecting again inverts the map. The lower wall gives the other reflected count. After division by $`4^n`$, the lost pair count for these two starts is at most

```math
\begin{aligned}
&p_n(W+1+L-j-l)\\
&\quad +p_n(W+1-L+j+l)\\
&\le 2p_n(W+1-L).
\end{aligned}
```

Multiply by $`u_j u_l`$ and sum. The weights sum to at most $`M`$. Dividing by $`\lambda`$ bounds the relative loss by a constant times $`\sqrt n\,p_n(W+1-L)`$. For $`W\le n/2`$ the Stirling prefactor cancels $`\sqrt n`$, giving $`\Delta\lesssim e^{-F}`$. For $`W\gt n/2`$ use the binomial bound $`p_n(d)\le e^{-2nI(d/n)}`$ for $`0\le d\le n`$. It follows by comparing the fair coin with a coin whose mean matches the observed count. Here $`\sqrt n\le 2h`$, giving $`\Delta\lesssim h e^{-F}`$.

The resource estimate counts retained charge range. Token synthesis, classical computation of its eigenvector and physical gate costs are separate.

## A weighted bound for every feedback strategy

Cut the stream after $`t=n-k`$ signals, with $`1\le k\lt n`$. Let

```math
A_r=2^{-t}\sum_{j=0}^L c_j\binom{t}{r-j}.
```

These are the untruncated correct-prefix amplitudes. Let $`P`$ denote the score of any allowed streaming strategy using this token. We show that there exist unit vectors $`v_r`$ for every $`A_r\gt0`$ such that $`v_r\perp v_s`$ whenever $`|r-s|\gt W`$, and

```math
\begin{aligned}
c^{\mathsf T}Tc-P
&\ge \tfrac12\sum_{r,s} A_r A_s p_k(r-s)\\
&\qquad\quad {}\cdot\|v_r-v_s\|^2 .
\end{aligned}
```

Zero-weight terms are omitted. This retains information about nearby charges even when the unread suffix is too short to connect two distant ones directly.

1. Use fresh independent sign masks as in the [exact converse](exact-width.md#strict-gap-below-the-threshold). For a prefix basis input $`\alpha=(j,b)`$ with token charge $`j`$ and binary basis string $`b`$, the probability of reporting all zeros is $`2^{-t}`$. Condition on this record and let $`\mu_\alpha`$ be the law of the refined transcript, including the prefix Kraus charge shift. For any computational suffix and any retained state the probability of all future zero reports is $`2^{-k}`$. The independent future masks leave each such basis input unchanged up to phase and randomize the output labels.
2. For two full histories of equal total charge, positivity bounds the absolute off-diagonal entry of each refined zero-word effect by the geometric mean of its two diagonals. Summing gives at most $`2^{-n}`$ times the affinity $`\sum_v\sqrt{\mu_\alpha(v)\mu_{\alpha'}(v)}`$. For continuous records take densities relative to a common dominating measure, for example the sum of the finitely many prefix laws.
3. At fixed charge $`r=j+|b|`$, average the laws with weights $`2^{-t}c_j/A_r`$ for each individual basis history. Let $`v_r`$ be the square root of the resulting probability density. Cauchy–Schwarz shows that the affinity of two mixtures dominates the independently weighted average of their affinities. Each label specifies both the transcript and the net charge shift, so a common label sends both charges through the same shift into the same retained span. Thus charges separated by more than $`W`$ have disjoint branch supports.
4. By the sign symmetry the score is the zero-word success on the zero-word input. Each suffix pair balancing charges $`r,s`$ contributes the basis weight $`4^{-k}`$ after the prefix factors are taken out. The sum of these weights is $`p_k(r-s)`$ by binomial convolution. The batch score uses affinity one. Subtracting the bound on the streaming score and using $`1-\langle v_r,v_s\rangle=\|v_r-v_s\|^2/2`$ gives the inequality.

## A late cut with many charges per step

First take $`W\le n/2`$. We will show $`\Delta\gtrsim h^{-5}e^{-F}`$. For a given receiver let $`\delta=1-P/\lambda`$. It suffices to treat $`\delta\lt h^{-5}e^{-F}`$, so its token is close to $`u`$ by the stability estimate.

Choose

```math
m=\lfloor n/W\rfloor,\quad k=4m^2,\quad t=n-k.
```

Here $`m\ge2`$, $`k=o(n)`$ and $`m\asymp\sqrt n/h`$. Center the charge interval at $`b_0=(t+L)/2`$. Starting at $`\lfloor b_0-W/2\rfloor-2m`$, form consecutive disjoint bins of $`m`$ integers each. Stop after the first bin whose **start** exceeds $`b_0+W/2+m`$. For large $`n`$ they fit in $`[0,t]`$. Write $`B`$ for the number of gaps between bins. Then $`B=O(h^2)`$, every pair of charges from opposite end bins is separated by more than $`W`$, and across neighboring bins $`p_k(r-s)\gtrsim 1/m`$ by Stirling's bounds.

**Cost of a charge.** For $`r\le b_0`$ use just the first $`\min(M,m)`$ token levels in $`A_r`$. For $`r\gt b_0`$ use the last such levels. The sum of $`u_j`$ on either set is at least a constant times $`\sqrt M/h`$ since $`m/M\gtrsim 1/h`$. Replacing $`u`$ by $`c`$ changes the sum by at most $`\sqrt M\|c-u\|=O(\sqrt{M\delta})`$, negligible on that scale.

For the selected levels one has $`|2(r-j)-t|\le W-L+O(m)`$. Indeed the leftmost bin starts at $`(t+L-W)/2-O(m)`$, while at the center the displacement is at most $`L+O(m)`$. Eventually $`W\gt 2L`$. Reflection about the center gives the right estimate.

For a fair coin of length $`t`$, a displacement $`d=|2(r-j)-t|`$ in this range costs at most $`F/2+O(1)`$ in the exponent. To see this, the derivatives of $`sI(d/s)`$ with respect to $`d`$ and $`s`$ are, at $`z=d/s`$,

```math
\tfrac12\ln\frac{1+z}{1-z},\qquad
\tfrac12\ln(1-z^2).
```

Throughout the change from $`(n,W-L)`$ to $`(t,W-L+O(m))`$ the ratio stays bounded away from one. The respective derivative bounds are $`O(W/n)`$ and $`O(W^2/n^2)`$. Since $`mW/n\le1`$ and $`kW^2/n^2\le4`$, the extra cost is bounded. The Stirling lower bound thus yields

```math
A_r\gtrsim\frac{\sqrt M}{h\sqrt n}\,e^{-F/2}.
```

**Cost of traversing the interval.** Pick one charge uniformly and independently from each bin. The first and last vectors are orthogonal. Telescoping their difference and applying Cauchy–Schwarz forces the sum of squared differences along this sequence to be at least $`2/B`$. Averaging shows that summing over **all** pairs of charges across consecutive bins gives at least $`2m^2/B`$. Apply the weighted inequality to those pairs and divide by $`\lambda`$ to get

```math
\begin{aligned}
\delta
&\gtrsim\frac{M e^{-F}}{\lambda h^2 n}
          \frac{1}{m}\frac{m^2}{B}\\
&\gtrsim h^{-5}e^{-F}.
\end{aligned}
```

This choice of suffix and bins avoids losing a power of $`n`$, which could overwhelm the exponent for slowly growing $`h`$.

## A single unread bit near the exact width

For $`W\gt n/2`$ take $`k=1`$ and $`t=n-1`$. Consider $`W+1`$ consecutive unit steps starting at $`\lfloor(t+L-W-1)/2\rfloor`$. The entire path fits in $`[0,t+L]`$ because $`W\le t+L-1`$. The endpoint vectors must again be orthogonal.

As before it suffices to treat $`\delta\lt h^{-5}e^{-F}`$. Now $`F`$ is at least a positive constant times $`n`$, so both token endpoint amplitudes are comparable to $`1/\sqrt M`$. Use $`j=0`$ in $`A_r`$ on the left half and $`j=L`$ on the right. Then $`0\le r-j\le t`$ and $`|2(r-j)-t|\le W-L+2`$ for large $`n`$.

For $`q=r-j`$ and $`d=|2q-t|`$,

```math
2^{-t}\binom{t}{q}
\ge\frac{e^{-tI(d/t)}}{t+1}.
```

Indeed $`q`$ is a mode for a binomial with success parameter $`q/t`$, so it has probability at least $`1/(t+1)`$ there. Changing to a fair coin gives the bound. At the worst displacement, clipped at $`t`$, the rate argument differs from $`(W-L)/n`$ by $`O(1/n)`$. Integrating the logarithmic singularity of $`I'`$ near one costs $`O((\ln n)/n)`$. Thus every $`A_r`$ on the path is bounded below by $`e^{-F/2}`$ times an inverse polynomial in $`n`$.

The squared distances sum to at least $`2/(W+1)`$ and $`p_1(1)=1/4`$. The weighted bound gives $`\delta\ge e^{-F}n^{-O(1)}`$. Since $`\sqrt n\le2h`$, this costs only $`O(\ln h)`$ in the logarithm. The bound holds for every allowed receiver, completing the proof.

With a single missing level the possible shifts at the last cut reduce to two windows. Their exact tradeoff gives the [leading loss for one missing level](last-level.md).
