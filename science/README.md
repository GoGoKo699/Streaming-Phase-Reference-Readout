# Science

| Question | Account |
| --- | --- |
| What is supplied, what persists between arrivals, and what counts as success? | [Model](model.md) |
| How is the unrestricted batch measurement optimized? | [Batch optimum and exact span](exact-width.md) |
| How does a hard charge cap affect approximate performance? | [Approximate width](approximate-width.md) |
| How much span buys a specified vanishing relative deficit? | [Reliability law and receiver](reliability.md) |
| What happens one level below exact equality? | [Two-window optimization and boundary loss](last-level.md) |
| How can an optimal finite causal receiver be computed? | [Finite-width optimization](finite-width.md) |

Start with the collective benchmark to see which basis histories can interfere. The approximate-width proof controls the cost of losing some of those terms. The reliability calculation weighs how often histories can meet again after a cut. At the last cut this reduces to a finite angle optimization. For other finite widths the full recursion allows feedback and has exponential size in the word length.

## A correlated bath-output instance

[Two thermal collisions with one detector token](thermal-token.md) uses the same charge resource and a Fisher-information score. It reduces the two-call causal optimization to final invariant effect budgets and gives sharp values for both caps.

## A zero-error word with terminal return

Start with the [three-copy model and exact recursion](heralded-words.md). [Free smoothing](free-smoothing.md) proves the positive limit. [A finite ladder](cube-root-span.md) attains the sharp order of charge span by controlling the cost of each shift.

## When the source phase diffuses

Suppose the first signal is aligned to the token and each later phase takes an independent Gaussian step of variance $`\kappa`$. With initial span comparable to $`\sqrt n`$ and sufficient memory, the probability of reading every sign stays bounded away from zero exactly when $`\kappa n^2`$ stays bounded. The immediate receiver still attains the collective score. [Derivation and checks](phase-diffusion.md)
