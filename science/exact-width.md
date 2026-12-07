# Exact peak charge span

The word score compares the whole correct string in both access models. For $`n\ge2`$, the minimum interarrival charge span that attains the collective optimum is exactly $`L+n-1`$. Arbitrary covariant adaptive processing, neutral records, and memory degeneracy are allowed in the converse. See the [receiver model](model.md) for the resource and scoring conventions.

## Collective benchmark

We may take the reference pure when optimizing its performance. For a fixed receiver the score is linear in the reference density operator, and at least one pure component attains the optimum of any given optimal mixture. For a pure token the input uses only one vector in each represented charge sector. Absorb the phases of $`c_j`$ into these vectors, so the coefficients are nonnegative.

Let $`b\in\{0,1\}^n`$ denote a computational string of the signals and $`|b|`$ its weight. In total charge $`q`$ the input for word $`x`$ has the subnormalized vector

```math
|v_x^q\rangle=2^{-n/2}\sum_{j+|b|=q} c_j(-1)^{x\cdot b}|j,b\rangle.
```

Sign flips are neutral operations. An invariant receiver can therefore randomize by one uniformly chosen sign-flip mask, flip the signal signs, and undo the mask in the reported word. The resulting whole-word POVM is covariant under the sign-flip group. In particular, its outcome-zero effect $`E_0^q`$ in the relevant space has diagonal $`2^{-n}`$. Indeed, all $`2^n`$ output effects have the same diagonal in this basis and sum to the identity. Positivity then bounds each matrix entry in magnitude by $`2^{-n}`$.

For each $`q`$, the bound on contributions from positive amplitudes is attained by choosing $`E_0^q`$ as $`2^{-n}`$ times the all-ones matrix and generating the other effects by sign flips. Two distinct basis vectors in charge sector $`q`$ have distinct $`b`$ because $`j`$ is determined by $`q-|b|`$. Consequently character orthogonality makes these effects sum to the identity on this space. Their joint score is

```math
4^{-n}\sum_q \left(\sum_{j=0}^L\binom{n}{q-j}c_j\right)^2.
```

Take out-of-range binomial coefficients to be zero. The convolution identity gives the collective optimum

```math
P_{\mathrm{batch}}(n,L)=\lambda_{\max}(T),
\qquad T_{jk}=4^{-n}\binom{2n}{n+j-k},\qquad 0\le j,k\le L.
```

The matrix is nonnegative, with strictly positive entries between adjacent charges, so for $`n\ge1`$ its leading normalized vector has strictly positive entries across the entire interval. For $`L=0`$ there is one entry. At an optimized collective score every effective measurement block is forced on this full-support basis. Equality in the entrywise bound requires every real part in $`E_0^q`$ to equal $`2^{-n}`$, which fixes the whole block. All output blocks are therefore rank one. Each has constant positive diagonal.

## A streaming receiver that attains the benchmark

The receiver maintains a register with charge basis $`|j\rangle`$. In each slot it applies the binary instrument

```math
K_g|j,b\rangle=\frac{(-1)^{gb}}{\sqrt2}|j+b\rangle,
\qquad g,b\in\{0,1\}.
```

Both Kraus operators preserve charge. The pair is complete because the two opposite-sign cross terms cancel on each two-dimensional input block of fixed charge. One-dimensional edge blocks also sum to the identity. The receiver emits $`g`$ immediately. After $`t`$ signals the register need only contain charges $`0,\ldots,L+t`$. On the last slot the new charge may be discarded, since there is no later input.

Given $`n`$ outcomes $`g=(g_1,\ldots,g_n)`$, the composed Kraus action is

```math
|j,b\rangle\longmapsto 2^{-n/2}(-1)^{g\cdot b}|j+|b|\rangle.
```

Its effects are the collective effects in the previous section. Using the Perron token gives the full collective score with peak interarrival span $`L+n-1`$.

For example, with no token coherence ($`L=0`$) and two signals, the benchmark is $`\binom{4}{2}/16=3/8`$. A span-one memory reaches it. At span zero the first slot starts in a definite token charge, and every retained state is in one charge sector conditional on its record. Each fresh sign then has best single-slot success $`1/2`$, giving whole-word success $`1/4`$.

## Converse at an interarrival cut

Suppose a streaming receiver attains the collective optimum. The same random sign-flip procedure works causally by applying a prechosen neutral mask as each signal arrives. The receiver retains the mask as classical information. The symmetrized protocol has the same score and respects the same cap. Its output effect in each charge $`q`$ is therefore the rank-one effect found above, including for mixed input tokens after passing to any pure component achieving the score.

Fix a cut after $`t\lt n`$ signals. Refine the prefix instrument by its retained classical transcript and by its net Kraus charge shift $`d`$. Such a resolution is possible for every covariant map. A charge-mode Kraus operator takes an input basis vector of charge $`r`$ only into retained memory charge $`r+d`$. This follows, for example, by resolving the environment of a covariant dilation into charge eigenspaces. Several Kraus operators of the same shift may be grouped. The proof uses the shift label as an auxiliary record.

For any chosen classical transcript and shift, follow its prefix subchannel by the original suffix receiver. For each full output word, the resulting global effect is positive, and including all prefix subchannels recovers the unrefined global effect. A positive summand dominated by a rank-one effect is proportional to that effect. This holds within every fixed full charge $`q`$ on the effective input space. Thus the diagonal weight of each refined full-word effect is constant across all $`|j,b\rangle`$ in that full-charge sector. The weights can depend on $`q`$ and on the output word.

Now sum over all full output words extending the announced prefix. Their future quantum maps form a trace-preserving instrument, so the diagonal weight is the probability of the chosen prefix subchannel on the basis input. It is independent of which suffix computational basis state is provided. The sum still has constant diagonal across each full-charge sector. For any two prefix basis states of charge $`r`$, adjoining the same suffix basis state shows they have equal subchannel probability. To compare successive charges $`r`$ and $`r+1`$, adjoin suffix charges $`1`$ and $`0`$, respectively. These basis vectors have the same full charge, and both suffix charges are available because $`t\lt n`$. The subchannel probability is therefore the same for all prefix charges from $`0`$ to $`L+t`$.

At least one refined subchannel has positive probability. Its fixed charge shift sends every prefix charge with positive probability into the retained spectrum of that transcript, so the retained charge span is at least $`L+t`$. The same argument can use the diagonal probability measures if records are continuous. Equality of their finitely many prefix-basis evaluations gives equal records and a single charge shift with support at every prefix charge almost everywhere on that branch. Taking the last interarrival cut, $`t=n-1`$, proves the lower bound. Classical feedforward, charge degeneracy, and the freedom to discard charge cannot reduce it.

## Strict gap below the threshold

The exact-width statement also holds if the streaming optimum is defined as a supremum over growing memory degeneracy or progressively finer records. To see this, set $`t=n-1`$ and $`R=L+t`$. Randomize by sign masks drawn only in their respective slots. For a prefix computational basis input $`\alpha`$, its chance of the reported prefix being all zero is $`2^{-t}`$. Condition on that reported prefix. Let $`p(v\mid\alpha)`$ be the probability distribution of its refined branches $`v`$, which record the classical transcript and one fixed charge shift.

Given a branch and any fixed suffix computational basis state, the sign mask for the final slot makes the chance of its report being zero equal to $`1/2`$ on every memory input. For a full effect matrix element between two basis histories $`(\alpha,\beta)`$ and $`(\alpha',\beta')`$ of the same total charge, positivity bounds the absolute value of each refined contribution by the geometric mean of its diagonals. Summing over refined branches gives

```math
\left|\langle\alpha,\beta|E_0|\alpha',\beta'\rangle\right|
\le 2^{-n} H(\alpha,\alpha'),\qquad
H(\alpha,\alpha')=\sum_v\sqrt{p(v\mid\alpha)p(v\mid\alpha')}.
```

Use an integral for continuous records. Choose one prefix basis state $`\alpha_r`$ of each charge $`r=0,\ldots,R`$. If $`W\lt R`$, the branch distributions at charges $`0`$ and $`R`$ have disjoint supports. A common branch would keep both charges under the same shift and violate the span cap. The Hellinger distance $`\sqrt{1-H}`$ is a metric, so the triangle inequality and Cauchy–Schwarz give

```math
\sum_{r=0}^{R-1} \bigl(1-H(\alpha_r,\alpha_{r+1})\bigr)\ge \frac{1}{R}.
```

Pair each $`\alpha_r`$ with suffix charge one and each $`\alpha_{r+1}`$ with suffix charge zero. Each pair has a common full charge. Their contribution and its transpose give a loss from the collective score at the same token of at least $`2\,4^{-n}(\min_j c_j)^2/R`$. The reference's leading Perron vector $`c_*`$ is unique and strictly positive, so the loss is bounded away from zero near $`c_*`$. On the closed set where any coefficient falls below half of $`\min_j(c_*)_j`$, the collective score already has a uniform deficit by compactness of the nonnegative unit sphere and uniqueness of its maximum. This proves a strict supremum gap. A mixed token is a convex mixture of pure inputs, and the same uniform bound applies.
