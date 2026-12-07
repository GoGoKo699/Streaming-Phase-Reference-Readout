# Exact finite-width streaming optimization

Two charge shifts suffice in each slot once the token and retained memory fit the same ladder. The optimization below allows arbitrary retained charge degeneracy, classical feedback and invariant ancillas. The word is scored on every trial, including branches on which an explicit overflow flag occurs.

## State and next slot

Let $`W\geq L`$ be the retained charge span. On a refined branch on which all previous guesses are correct, represent the subnormalized memory by its per-charge masses $`p_j`$, $`0\leq j\leq W`$. For a pure branch, one vector in each occupied charge sector suffices to represent the state. A unitary within each charge sector makes these vectors the designated ladder basis, with nonnegative amplitudes $`c_j=\sqrt{p_j}`$. Extend this profile by zero at missing charges. The mass $`\sum_jp_j`$ includes the probability of reaching the branch with every earlier guess correct.

A known charge translation of a profile does not change its value wherever the translated support fits in the allowed ladder. A charge eigenstate can supply or absorb the definite translation. Equivalently, one can isometrically relabel each occupied charge within the charge-conserving dilation and send the complementary fixed charge to a discarded register. The map can be completed on unused inputs by other definite-charge shifts. This permits the initial token to occupy charges $`0,\ldots,L`$ without loss of generality. Choosing a different embedding does not provide a resource.

For the next sign, define the mass available at total input charge $`q`$ by

```math
B_q(p) = \frac{(\sqrt{p_q}+\sqrt{p_{q-1}})^2}{4},\qquad 0\leq q\leq W+1.
```

Split each $`B_q`$ between shifts $`d=0,1`$, with a shift allowed only if $`0\leq q-d\leq W`$. The child mass $`p^{(d)}_{q-d}`$ is the part assigned to shift $`d`$. At $`q=0`$ the entire mass has shift zero. At $`q=W+1`$ it has shift one. If $`V_m(p)`$ is the best unnormalized probability that the next $`m`$ guesses are all right, the recursion is

```math
V_0(p)=\sum_{j=0}^{W}p_j,\qquad
V_m(p)=\max_{p^{(0)},p^{(1)}}\bigl[V_{m-1}(p^{(0)})+V_{m-1}(p^{(1)})\bigr],
```

where the maximum uses the splits above. The streaming optimum is the maximum of $`V_n(p)`$ over normalized initial profiles with $`p_j=0`$ for $`j\gt L`$. The recursion can also stop one slot earlier and use $`V_1(p)=\sum_q B_q(p)`$. The last slot needs no persistent output memory.

## Attaining each split

For a total input charge $`q`$, choose fractions $`\lambda_{q,d}\geq0`$ with $`\sum_d\lambda_{q,d}=1`$. Assign zero to unavailable shifts. Denote the signal's charge basis by $`b\in\{0,1\}`$ and the announced bit by $`g\in\{0,1\}`$. Use the Kraus maps

```math
K_{g,d}|q-b,b\rangle
=\frac{(-1)^{gb}\sqrt{\lambda_{q,d}}}{\sqrt{2}}|q-d\rangle .
```

The maps have a definite shift $`d`$. The two sign outcomes cancel the off-diagonal terms in the normalization, and the fractions sum to one on every computational-basis input. They therefore form a complete covariant instrument. Announce $`g`$ immediately and retain the neutral shift label $`d`$ for the next choice. When the guess is correct, each input sign gives the same memory vector for each $`d`$, with amplitude $`\sqrt{\lambda_{q,d}}(c_q+c_{q-1})/2`$ at charge $`q-d`$. Averaging over the two equally likely signs gives exactly $`p^{(d)}_{q-d}=\lambda_{q,d}B_q`$. The receiver uses the recorded shift and the hypothetical all-correct profile determined by its earlier choices. It never needs to learn whether an earlier guess was correct. All incorrect histories still receive every requested report.

## Converse for arbitrary covariant instruments

First refine each past classical branch into definite-charge-shift Kraus outcomes. These refinements can be recorded in neutral registers and can only help the receiver. Conditioning on a fixed refined transcript and all earlier guesses being right gives a pure subnormalized memory. The fresh sign is still independent and uniform. An initial mixed token cannot beat the best pure term, since its performance for any fixed receiver is linear in the token state.

At the current slot, symmetrize the instrument by a neutral random sign mask, applying $`Z`$ for the nonzero mask and relabeling the guess accordingly. Equivalently, the refined Kraus maps in each output $`g`$ have form $`J_\alpha Z^g/\sqrt{2}`$, where $`Z`$ acts on the signal, and $`\alpha`$ labels a shift and any other refined outcomes. Indeed, if the original maps are $`M_{h,\beta}`$, take $`J_{h,\beta}=M_{h,\beta}Z^h`$ and include $`h`$ with the refined outcomes. The mask does not change whole-word success. The future statistical problem on each correct branch is the same for either reported sign. In particular the per-input normalization is

```math
\sum_\alpha \|J_\alpha |q-b,b\rangle\|^2=1.
```

For each refined outcome, the unnormalized correct-branch vector at its output charge has norm no greater than

```math
\frac{c_q\|J_\alpha|q,0\rangle\|+c_{q-1}\|J_\alpha|q-1,1\rangle\|}{2}.
```

The factor of two comes from the equal input-charge amplitudes of the signal and the symmetrized instrument. The two possible correct signs have identical conditional maps in this representation, with each sign weighted by its prior $`1/2`$.

An original shift $`a\leq0`$ can act only on total input charges in $`[0,W]`$, since the output charge must lie in $`[0,W]`$ and equals $`q-a`$. Translate that branch to the canonical shift $`d=0`$. An original shift $`a\geq1`$ similarly has its input support in $`[1,W+1]`$ and translates to canonical shift $`d=1`$. If a branch uses a different allowed spectral interval, its lower endpoint first sets the charge origin for this argument. Translating a branch does not change the continuation value. Sparse charge supports and additional degeneracy only restrict the original vectors inside the permitted interval.

For each $`q`$, add the squared masses of all original outcomes within each canonical class, obtaining two numbers $`r_{q,0},r_{q,1}`$. Triangle inequality in the direct sum of refined output spaces gives

```math
\sum_{d=0}^{1}r_{q,d}
\leq \frac{1}{4}\left(
  c_q\sqrt{\sum_\alpha\|J_\alpha|q,0\rangle\|^2}
  +c_{q-1}\sqrt{\sum_\alpha\|J_\alpha|q-1,1\rangle\|^2}
\right)^2
=B_q(p).
```

Pooling the original branches cannot decrease the achievable continuation value. For each $`d`$, prepare a pure profile with masses $`p^{(d)}_{q-d}\geq r_{q,d}`$. A diagonal covariant instrument can recover each original pure profile $`\alpha`$ from this profile. Its diagonal coefficient at charge $`j`$ is the square root of the original branch mass at $`j`$ divided by $`p^{(d)}_j`$, with coefficient zero if the denominator vanishes. The sum of squared coefficients is at most one. A complementary outcome completes the instrument. The original future protocol can then be simulated on each recovered label. Phase and degeneracy differences within each sector can be restored by known block-diagonal unitaries. This argument also proves coordinatewise monotonicity and concavity of $`V_m`$ in the mass profile through charge-diagonal splitting. It applies to refinements with many outcomes by replacing sums by integrals and using the same diagonal probability kernels. The attainable two-shift instrument can realize the padded masses whenever they sum to $`B_q`$. Applying this step at every slot proves the upper bound and the exact recursion.

## A finite second-order cone program

Use a binary tree with one mass vector at each node and one child for each retained shift. Give each node auxiliary variables $`z_q\geq0`$ with

```math
z_q^2\leq p_q p_{q-1},\qquad
4\sum_{d=0}^1 p^{(d)}_{q-d}\leq p_q+p_{q-1}+2z_q.
```

Use zero for out-of-range charges. The first constraint is a rotated second-order cone. Impose root normalization and support, and maximize the sum of terminal masses. Using inequalities in place of exact splitting is harmless. A feasible split below $`B_q`$ can be padded and then filtered to its designated child profiles, with a complementary flag that still emits every bit. Conversely every exact split is feasible by taking $`z_q=\sqrt{p_qp_{q-1}}`$. This is an exact finite optimization with $`O(2^n(W+1))`$ scalar variables. Its tree has exponential size in the word length and the formulation gives no efficient representation in the joint large-$`n,W`$ regime.

## When the supplied token exceeds the interarrival span

The first slot can accept a token with $`L\gt W`$ because the cap applies after it reports. For that slot use input total charges zero through $`L+1`$ and allow every integer shift from zero to $`L+1-W`$. Each shift still receives mass only where $`q-d`$ lies between zero and $`W`$. In the converse, an original shift below zero has its input support contained in the canonical first interval. A shift above $`L+1-W`$ has input support contained in the canonical last interval. Send these two classes to the endpoints and keep the intermediate shifts as their own classes. The pooling proof and conic constraint apply to this enlarged set of first children. All subsequent slots again use two shifts.

## Exact one-rung-width checks

At $`W=L=1`$, write the initial amplitudes as $`a,b\geq0`$. For just two remaining slots the interior total charge yields a split amplitude pair $`(t_0,t_1)`$ with $`t_0^2+t_1^2=(a+b)^2`$. The two correct-branch profiles have amplitudes $`(a,t_0)/2`$ and $`(t_1,b)/2`$. Substituting the last-slot law gives

```math
V_2(a^2,b^2)
=\frac{a^2+b^2+(a+b)^2+(a+b)\sqrt{a^2+b^2}}8.
```

The maximizing split is $`(t_0,t_1)=(a+b)(a,b)/\sqrt{a^2+b^2}`$ on a nonzero input, by Cauchy–Schwarz. The optimized initial token is balanced, giving $`(3+\sqrt{2})/8\approx0.551777`$. If the first slot assigns the whole interior charge sector to a single shift, its best value over initial profiles and either shift is $`(5+\sqrt{10})/16\approx0.510142`$. This latter restriction still allows both guesses on every trial and unrestricted last-slot readout.

For three slots, reflection of the charge ladder swaps the two shift labels and preserves the objective. Concavity in the profile therefore gives a balanced optimal token. The first split can also be chosen balanced by reflection and concavity. This produces amplitudes $`(1/(2\sqrt{2}),1/2)`$ or their reflection. The split that maximizes $`V_2`$ then depends on the recorded shift. Substitution gives the exact three-slot value

```math
\max_p V_3(p)=\frac{6+2\sqrt{2}+\sqrt{3}+\sqrt{6}}{32}\approx0.406561.
```

These examples quantify the gain from splitting a total-charge sector and give a concrete branch-dependent optimal policy. The general asymptotic optimum at independently prescribed positive ratios $`L/\sqrt{n}`$ and $`W/\sqrt{n}`$ remains a separate question.
