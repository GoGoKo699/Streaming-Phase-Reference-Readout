# Three copies per sign and one returned token

How long can a receiver keep reading if even a single wrong announcement is forbidden? For this question each sign arrives in three copies and the receiver may abstain. It must return the original token exactly on full success.

Let $`P(n,W)`$ be optimal whole-word success for $`n`$ signs at retained charge span $`W\ge1`$. There are absolute constants $`c,C\gt0`$ such that

```math
c\,e^{-Cn/W^3}\le P(n,W)\le
\left(1-\frac{1}{4\binom{W+3}{3}}\right)^n.
```

Consequently a sequence of budgets keeps success bounded away from zero **if and only if** $`W=\Omega(n^{1/3})`$. For the probability to converge to the positive unrestricted limit $`M_\infty`$, one needs and suffices to have $`W/n^{1/3}\to\infty`$.

The lower bound uses one ladder and neutral classical feedback. No computation-time or control-precision bound is claimed. The probability at a prescribed constant multiple of the cube-root scale is not determined here.

## Input, deadlines and accounting

The token is $`(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2`$. Each independent fair sign $`s`$ arrives as three copies of $`(|0\rangle+s e^{i\phi}|1\rangle)/\sqrt2`$. The same unknown phase rotates everything. Use [the streaming resource rules](model.md), including charge conservation, free definite-charge transfers, no extra phase source and arbitrary neutral memory. Every quantum system retained across a cut counts toward the span on that classical transcript.

Announce the sign or abstain before the next arrival. Forbid every wrong label on every input, including prefixes of runs that later fail. One may stop on the first abstention. On full success all labels must be given and the pure token must be returned at its actual phase. Use three fresh qubits per attempted sign. This experiment changes the single-copy, mandatory-guess task, whose error probabilities cannot be used as abstention probabilities.

## An exact recursion for any finite word

Use the [charge-window refinement](finite-width.md) on each conclusive history. A subnormalized pure memory has charge probabilities $`x_j`$, with phases chosen positive at orientation zero by within-sector unitaries. Its mass includes the probability of its history. Extend by zero and start at $`b=(1,1)/2`$. With convolution kernels starting at charge zero put

```math
A=(1,0,3,0)/4,\qquad B=(0,3,0,1)/4,
\qquad F(x)=\min(A*x,B*x).
```

The [heralded receiver and finite benchmarks](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/0a4bfece22fe75173778f96b8137d0ca850efa3b/science/terminal-return.md) give the following rules.

* A conclusive step can split $`F(x)`$ into any nonnegative child profiles with sum at most $`F(x)`$. Each child must fit an interval of span $`W`$ after a known charge shift. The split is on probabilities, with square roots in the coherent map.
* At the final step, pack adjacent pairs into $`y=F(x)`$. Send each pair to the two token charges. The return value is $`R(y)=2\max\sum_j f_j`$ subject to $`f_j\ge0`$ and $`f_{j-1}+f_j\le y_j`$. Signal abstention for any unpaired remainder.

Indeed the even and odd parts of the signal at fixed joint charge have squared norms $`(A*x)_q/2`$ and $`(B*x)_q/2`$. An instrument killing the opposite sign must take equal amplitudes from them, up to sign. The summed effect for both reports therefore gives the minimum above, attained by filtering the larger component and reading parity interference coherently. A neutral shift record preserves coherence across each output interval. Purity of the returned token forces equal adjacent masses on refining the discarded charge. These bounds hold for arbitrary instruments by refinement into definite shifts and averaging over each new fair sign.

For more than one slot remaining maximize the sum of the child continuation values over the splits, ending with $`R(F(x))`$. One profile per placement of a width-$`W`$ window suffices. A diagonal filter can undo pooling within one window, and all occupied sites lie in a finite range. This is a finite linear program on a tree since every minimum supplies two linear upper bounds.

For two signs the first budget is $`(1,3,1)/8`$. Two overlapping windows can use all this mass, with profiles $`(2,3)/16`$ and $`(3,2)/16`$, for a final $`5/16`$. One wider window reaches $`7/16`$. Restoring the sole token after each sign gives $`1/4`$. Requiring restoration but allowing a charged residue at span two gives $`3/8`$.

## A loss at every cut

Write $`\Delta x_j=x_j-x_{j-1}`$, $`M=\|x\|_1`$ and $`Z=\|\Delta^3x\|_1`$. The lost mass is $`M-\|F(x)\|_1=Z/8`$. Translate the input into $`0,\ldots,W`$. Three summations give

```math
x_j=\sum_{i=0}^j\binom{j-i+2}{2}\Delta^3x_i,
\qquad M\le\binom{W+3}{3}\frac Z2 .
```

For the inequality keep only positive terms, whose unweighted sum over all charges is $`Z/2`$. Apply the loss bound separately on every live branch, including the initial token. Multiplication proves the upper bound. A tighter first-step bound is $`5/8`$.

## How to survive

1. [Free smoothing](free-smoothing.md) proves that keeping the entire conclusive profile makes $`Z`$ decay as $`O(t^{-3/2})`$ after $`t`$ steps. Its positive and negative parts move on different lattices and cancel. A broad seed reachable from the small token then pays a summable loss. Adjacent pairing recovers the token with vanishing additional loss.
2. [The finite ladder](cube-root-span.md) splits the profile smoothly and translates outer branches inward. A weighted estimate keeps the cost per sign of order $`W^{-3}`$ after startup, without any uncounted charge memory.

Finally, if $`W\le K n^{1/3}`$ along a subsequence, upper-bound survival through the first half by the free mass $`M_{\lfloor n/2\rfloor}`$. Apply the per-cut loss to the remaining half. The resulting limsup is at most $`M_\infty\exp(-3/(4K^3))`$ for fixed $`K\gt0`$. This proves the strict necessity for attaining the free limit. Its sufficiency follows from the finite-ladder construction.

[Finite checks](../verification/README.md) · [Science index](README.md)
