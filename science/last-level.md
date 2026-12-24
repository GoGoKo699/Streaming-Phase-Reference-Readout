# The price of one missing charge level

With just one level missing, a streaming receiver can meet every deadline up to the final interarrival cut while retaining all charge histories. At that cut it must choose how to place the middle charges between two overlapping windows. Sending every middle charge into both windows with equal amplitude gives the optimal leading loss. The exact finite choice can be different.

[Receiver model](model.md) · [Exact span](exact-width.md) · [Reliability law](reliability.md) · [Checks](../verification/README.md)

## The boundary cost

Let $`n\ge2`$, $`t=n-1`$ and $`R=t+L`$. The exact threshold is span $`R`$. Here take $`W=R-1`$, which leaves $`R`$ levels. Write $`\lambda`$ for the batch optimum and $`u`$ for its normalized positive token vector. Under the same all-trial word score as in the [model](model.md), define $`\Delta=1-P_{\mathrm{stream}}/\lambda`$.

**Theorem.** For fixed $`C\gt0`$, uniformly in $`0\le L\le C\sqrt n`$ as $`n\to\infty`$,

```math
\Delta\sim
\left(1-\frac{1}{\sqrt2}\right)
\frac{t\,u_0^2}{4^t\lambda}.
```

This is the relative loss after optimizing both the token and the streaming strategy. A tolerance strictly below this **actual** loss forces the entire exact span by monotonicity. In particular, a tolerance smaller than the displayed equivalent by a fixed fractional margin eventually requires the last level.

Since $`u_0^2\asymp 1/(L+1)`$ and $`\lambda\asymp (L+1)/\sqrt n`$, the relative cost has order $`n^{3/2}4^{-n}/(L+1)^2`$. At $`L=0`$ the token has one level, $`u_0=1`$ and $`\lambda=4^{-n}\binom{2n}{n}`$. Even here the fractional loss from removing the last level is exponentially small.

## Exact optimization at this cut

Fix any pure token with normalized nonnegative amplitudes $`c_j`$ on $`0,\ldots,L`$. Let $`T`$ be the [batch matrix](exact-width.md#collective-benchmark). Set

```math
\begin{aligned}
A_r&=2^{-t}\sum_{j=0}^L c_j\binom{t}{r-j},\\
w_r&=A_r A_{r+1}\quad (0\le r\lt R).
\end{aligned}
```

The best streaming score at this token is $`c^{\mathsf T}Tc-\min_\theta E(\theta)`$, where

```math
\begin{aligned}
E(\theta)&=\tfrac12\sum_{r=0}^{R-1}w_r(1-\cos d_r),\\
d_r&=\theta_{r+1}-\theta_r,\\
0\le\theta_r&\le\pi/2,\quad
\theta_0=0,\quad\theta_R=\pi/2.
\end{aligned}
```

This is a convex minimization in the angles for fixed $`c`$ because $`|d_r|\le\pi/2`$. The token optimization remains separate.

For strictly positive weights the angle minimizer is simple to compute. Choose $`x\in[0,\min_r w_r]`$ so that

```math
\sum_r\arcsin(x/w_r)=\pi/2.
```

The left side increases continuously from zero to at least $`\pi/2`$. Set $`d_r=\arcsin(x/w_r)`$. Their partial sums are feasible angles, and $`w_r\sin d_r=x`$ makes the first variation vanish under the fixed sum of the increments. Convexity proves optimality. If any weight is zero, one can place the entire angle change there for zero loss at that token.

**Why two windows suffice.** Apply the [weighted cut inequality](reliability.md#a-weighted-bound-for-every-feedback-strategy) with one unread bit. Each refined branch has support in an interval of prefix charges of span at most $`R-1`$. Within $`0,\ldots,R`$ its support is contained in one of two windows, $`[0,R-1]`$ or $`[1,R]`$. Group the labels accordingly, assigning any ambiguity by a fixed rule. The same grouping must apply across all input charges.

Coarsening increases affinity by Cauchy–Schwarz. The two square-root probabilities for charge $`r`$ can be written as $`(\cos\theta_r,\sin\theta_r)`$. The endpoints must choose opposite windows. A charge of zero mass can receive any compatible angle. The affinity between neighbors is $`\cos d_r`$. Only neighboring charges can lose weight across this cut because $`p_1(1)=1/4`$ and larger separations have zero suffix weight. Counting both orders of the pair gives exactly the factor $`1/2`$ in the lower bound $`E(\theta)`$ on lost score.

**How to attain the bound.** Use the [coherent accumulator](exact-width.md#a-streaming-receiver-that-attains-the-benchmark) through slot $`t-1`$. It fits since $`L+t-1=W`$. At slot $`t`$ use the [two-shift sign instrument](finite-width.md#attaining-each-split) with shift probabilities $`\cos^2\theta_r`$ and $`\sin^2\theta_r`$ at total charge $`r`$. Emit the bit immediately. On the correct prefix the unnormalized retained amplitudes on the two branches are

```math
A_r\cos\theta_r\ \text{at }r,\qquad
A_r\sin\theta_r\ \text{at }r-1.
```

The endpoint constraints remove the two out-of-range terms. Keep the neutral shift label. For each branch use the one-bit sign measurement on the last signal. For a nonnegative amplitude profile $`b`$ its success contribution is

```math
\tfrac12\sum_j b_j^2+\tfrac12\sum_j b_j b_{j+1}
```

with zero padding. The two branches retain the entire diagonal sum and multiply each neighboring product by $`\cos d_r`$. Using the full profile $`A`$ instead would attain the batch score for $`c`$. Their difference is $`E(\theta)`$. All reports are issued without learning whether previous guesses were right.

## Three signals and a two-level token

Take $`n=3,L=1,W=2`$. The balanced token is optimal. Indeed the [finite recursion](finite-width.md#converse-for-arbitrary-covariant-instruments) gives concavity in token probabilities. Reflection swaps the two starting levels without changing the value, since it reverses the prefix profile and interchanges the two windows. Averaging a token with its reflection therefore suffices.

Here $`\lambda=35/64`$ and $`A=(1,3,3,1)/(4\sqrt2)`$. By convexity and reflection an optimal angle vector has entries $`0,d,\pi/2-d,\pi/2`$. Its loss is

```math
E=\frac{6(1-\cos d)+9(1-\sin(2d))}{64}.
```

The minimum satisfies $`\sin d=3\cos(2d)`$, giving $`\sin d=(\sqrt{73}-1)/12`$. The resulting score is **0.5229096603**. The choice $`d=\pi/4`$ incurs a strictly larger loss here. The [direct check](../verification/README.md) sums signal amplitudes and outcome probabilities for all eight words.

## Why the two ends control the leading loss

Take $`c=u`$. By reflection the weights on the first and last edges coincide. Their common value is

```math
w=4^{-t}u_0(tu_0+u_1)
\sim 4^{-t}t u_0^2 ,
```

taking $`u_1=0`$ when $`L=0`$. For large $`n`$ set every interior angle to $`\pi/4`$. Only those two edges contribute, giving **absolute** loss $`(1-1/\sqrt2)w`$ from $`\lambda`$.

It suffices to analyze choices within this loss of the batch optimum. The [token stability estimate](reliability.md#the-collective-token-is-stable) gives $`\|c-u\|=O(\sqrt{w/\lambda})`$, exponentially small. Since $`u_j\asymp1/\sqrt{L+1}`$ uniformly, both end weights of such a choice are $`w(1+o(1))`$.

Each interior edge satisfies, with $`M=L+1`$,

```math
w_r\gtrsim \frac{t^3}{4^t M}
\quad (1\le r\le R-2).
```

Indeed, at position $`s`$ use the token endpoint $`j=0`$ for $`s\le R/2`$ and $`j=L`$ for $`s\gt R/2`$. Then $`\binom{t}{s-j}=\binom{t}{\min(s,R-s)}`$. The lower index is at most $`t-2`$ for all sufficiently large $`n`$ because $`L=O(\sqrt n)`$. It is at least one at both ends of an interior edge and at least two at one of them. Thus the two coefficients are at least $`t`$ and $`\binom{t}{2}`$ in some order.

Consequently $`\sum_{r=1}^{R-2}w/w_r=O(1/t)`$. The inequality $`1-\cos d\ge2d^2/\pi^2`$ on this angle interval bounds $`\sum_r w_r d_r^2`$ by a constant times $`w`$. Cauchy–Schwarz now gives

```math
\sum_{r=1}^{R-2}|d_r|=O(t^{-1/2}).
```

The two end increments sum to $`\pi/2+o(1)`$. Convexity of $`1-\cos d`$ forces their contribution to be at least $`(1-1/\sqrt2-o(1))w`$. Any loss in the token's own batch value adds to this cost. Dividing by $`\lambda`$ proves the theorem. The argument explains why a balanced split is asymptotically optimal even though the exact finite solution can vary across the interior.
