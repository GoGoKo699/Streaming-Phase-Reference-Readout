# Project understanding map

These 30 milestones take the reader from a two-charge pulse to the optimal
finite-width streaming receiver and the charge range required for high accuracy. The first 12 establish the physical model,
score and causal cut. The remaining 18 develop the joint benchmark, the
exact and approximate streaming laws, the finite optimization and the loss from one missing level. Each
application is a way to connect its target to the next proof step.

The [educational bridge](ANCHOR_BRIDGE.md) maps the verified review sections
to this route. The [science index](../science/README.md) links the statements,
proofs and calculations.

| Phase | Milestones | Connection |
|---|---|---|
| Background | [M01](#m01-one-sign-in-one-pulse)–[M04](#m04-averaging-over-phase) | The pulse, total charge and the common phase average |
| Background | [M05](#m05-the-finite-token)–[M08](#m08-the-causal-interface) | The token, invariant measurement, score and causal interface |
| Background | [M09](#m09-charge-shift-branches)–[M12](#m12-the-complete-operational-comparison) | Kraus offsets, sign symmetry and the complete model |
| Innovation | [M13](#m13-counting-basis-words-by-charge)–[M19](#m19-a-streaming-receiver-attaining-equality) | The collective benchmark and the exact streaming threshold |
| Innovation | [M20](#m20-a-single-guess-span-bound)–[M24](#m24-the-charge-cut-penalty) | Complete-word bounds and approximation |
| Innovation | [M25](#m25-a-finite-correct-branch-state)–[M26](#m26-the-finite-bellman-recursion) | Finite optimization and feedback |
| Innovation | [M27](#m27-meeting-paths-and-reflection)–[M30](#m30-the-complete-resource-picture) | Reliability, one missing level, checks and synthesis |

## Background and preliminaries

### M01 One sign in one pulse

**Central question.** What does a single pulse encode?

**Understanding target.** Read an equatorial sign state as a coherent superposition of zero and one charge. The unknown bit determines the relative sign of the amplitudes.

**Prerequisites.** None within this map.

**Application.** For the negative bit, write the amplitudes before and after a phase shift of π.

**Sources.** [Operating model](../science/model.md).

### M02 A common phase rotation

**Central question.** Which systems share the unknown phase?

**Understanding target.** Describe the source orientation by applying the same angle to the token and every signal. The total generator is the sum of their charges.

**Prerequisites.** [M01](#m01-one-sign-in-one-pulse).

**Application.** For a token basis state at charge two and a signal at charge one, identify the phase multiplier for a rotation of angle φ.

**Sources.** [Operating model](../science/model.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M03 Charge sectors

**Central question.** How can two different basis configurations transform in the same way?

**Understanding target.** Group joint basis states by total charge and recognize that different allocations of that charge can occupy the same sector.

**Prerequisites.** [M02](#m02-a-common-phase-rotation).

**Application.** With a token on charges zero and one, list the two token–signal configurations of total charge one.

**Sources.** [Operating model](../science/model.md).

### M04 Averaging over phase

**Central question.** What coherence survives an unknown common orientation?

**Understanding target.** Average over the common phase and retain matrix entries between basis states with the same total charge. Recognize why separate averages on the inputs would change the problem.

**Prerequisites.** [M02](#m02-a-common-phase-rotation), [M03](#m03-charge-sectors).

**Application.** Check the phase factors of the entries between the two configurations from M03 and between a charge-zero and a charge-one configuration.

**Sources.** [Operating model](../science/model.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M05 The finite token

**Central question.** What does the initial span buy?

**Understanding target.** Describe a pure reference by one amplitude per occupied charge and connect its adjacent coherences to comparisons with a charge-one signal.

**Prerequisites.** [M01](#m01-one-sign-in-one-pulse), [M04](#m04-averaging-over-phase).

**Application.** Compare the one-signal charge sectors obtained using a charge eigenstate and an equal superposition of charges zero and one.

**Sources.** [Operating model](../science/model.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M06 Inference inside one sector

**Central question.** Where is the sign visible to an invariant receiver?

**Understanding target.** Recognize measurements within a common total-charge block as phase invariant. Relate the relative sign of two amplitudes in that block to the transmitted bit.

**Prerequisites.** [M03](#m03-charge-sectors), [M04](#m04-averaging-over-phase), [M05](#m05-the-finite-token).

**Application.** For an equal token on charges zero and one, write the two normalized states in the total-charge-one block and check their overlap.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M07 Word and marginal scoring

**Central question.** Which event counts as a successful trial?

**Understanding target.** Separate the intersection of all correct guesses from the success of one guess. Identify the extra assumptions needed to multiply unconditional marginal probabilities.

**Prerequisites.** [M01](#m01-one-sign-in-one-pulse), [M06](#m06-inference-inside-one-sector).

**Application.** Construct two two-guess error distributions with the same individual success probabilities and different all-right probabilities. Explain why a test of individual bits cannot distinguish these error distributions.

**Sources.** [Operating model](../science/model.md).

### M08 The causal interface

**Central question.** What crosses a cut just before the next pulse?

**Understanding target.** Identify the fixed previous guesses, neutral classical information and retained quantum memory. Charge every retained quantum subsystem in the memory span.

**Prerequisites.** [M05](#m05-the-finite-token), [M07](#m07-word-and-marginal-scoring).

**Application.** For a memory with charges one and three that keeps an extra register on charges zero and one, compute the span of their joint charge.

**Sources.** [Operating model](../science/model.md).

### M09 Charge-shift branches

**Central question.** How can a covariant instrument discard charge?

**Understanding target.** Follow one fixed-offset Kraus branch from an input charge to its output charge. The common offset preserves charge differences within that branch.

**Prerequisites.** [M03](#m03-charge-sectors), [M04](#m04-averaging-over-phase), [M08](#m08-the-causal-interface).

**Application.** Take two supported input charges differing by three. Find their separation after a shared two-unit charge transfer.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M10 Optimization over reference profiles

**Central question.** Why can the batch model begin with a pure token?

**Understanding target.** Use linearity of success for a fixed measurement and reduce each occupied charge component of a pure state to one effective vector.

**Prerequisites.** [M05](#m05-the-finite-token), [M06](#m06-inference-inside-one-sector).

**Application.** Express the success of an equal mixture of two tokens in terms of their separate scores under the same receiver.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M11 Classical relabeling symmetry

**Central question.** Why can the receiver be symmetrized before analysis?

**Understanding target.** Use independent sign flips that commute with charge and relabel outputs while preserving the prior, the causal schedule and the memory cap.

**Prerequisites.** [M01](#m01-one-sign-in-one-pulse), [M07](#m07-word-and-marginal-scoring), [M08](#m08-the-causal-interface).

**Application.** For a two-pulse mask that flips the second sign, track both the physical input and the announced labels.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M12 The complete operational comparison

**Central question.** Which changes between the joint and streaming receivers?

**Understanding target.** Hold the ensemble, reference budget and scoring rule fixed while moving the reporting deadlines and capping retained charge. Explain the two-pulse charge-eigenstate example.

**Prerequisites.** [M04](#m04-averaging-over-phase), [M06](#m06-inference-inside-one-sector), [M07](#m07-word-and-marginal-scoring), [M08](#m08-the-causal-interface), [M11](#m11-classical-relabeling-symmetry).

**Application.** Derive the joint score of three eighths and the width-zero streaming score of one quarter by resolving total charges zero, one and two. Compare the absolute and relative losses.

**Sources.** [Operating model](../science/model.md).

## Narrative and innovation

### M13 Counting basis words by charge

**Central question.** Where do binomial coefficients enter the joint problem?

**Understanding target.** Count the computational words of a given weight in each sector for each token charge.

**Prerequisites.** [M03](#m03-charge-sectors), [M10](#m10-optimization-over-reference-profiles), [M12](#m12-the-complete-operational-comparison).

**Application.** With three pulses and token charges zero and one, count the two groups of histories in the total-charge-two sector.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M14 The positive seed bound

**Central question.** Why does invariant joint readout have a simple optimum?

**Understanding target.** Use sign covariance to fix all seed diagonals and use positivity to bound the magnitude of each off-diagonal. Identify the block where all allowed entries can be simultaneously saturated.

**Prerequisites.** [M06](#m06-inference-inside-one-sector), [M11](#m11-classical-relabeling-symmetry), [M13](#m13-counting-basis-words-by-charge).

**Application.** For two pulses, apply the positive two-by-two minor test to a symmetrized seed pair with diagonal entries one quarter.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M15 The collective Toeplitz matrix

**Central question.** How can the initial reference be optimized?

**Understanding target.** Expand the squared sector sums. Summing over sectors gives a matrix on token charges whose entries depend only on their difference. A top eigenvector chooses its optimum profile.

**Prerequisites.** [M10](#m10-optimization-over-reference-profiles), [M13](#m13-counting-basis-words-by-charge), [M14](#m14-the-positive-seed-bound).

**Application.** For two pulses and initial span one, compute the two diagonal entries and the adjacent off-diagonal from the centered binomial coefficients. Compare a token concentrated at the lower endpoint with the balanced token to see the score cost of changing the profile.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M16 Equality at the joint optimum

**Central question.** What does exact attainment demand from every total-charge block?

**Understanding target.** Combine the positivity of the optimal token amplitudes with termwise saturation of the matrix-element bound. The occupied portion of every seed block has rank one.

**Prerequisites.** [M14](#m14-the-positive-seed-bound), [M15](#m15-the-collective-toeplitz-matrix).

**Application.** Explain what happens to the success sum if one off-diagonal with strictly positive weight falls below its aligned upper bound.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M17 The charge-offset refinement

**Central question.** How can a final measurement constrain an earlier cut?

**Understanding target.** Decompose a final positive effect by prefix transcript and fixed Kraus charge offset. Each positive summand of a rank-one effect has support within its one-dimensional range.

**Prerequisites.** [M09](#m09-charge-shift-branches), [M11](#m11-classical-relabeling-symmetry), [M16](#m16-equality-at-the-joint-optimum).

**Application.** Apply the positive summand statement to a rank-one projector on a two-dimensional space and a vector orthogonal to its range.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M18 Connecting adjacent prefix charges

**Central question.** Why must one branch carry an entire interval of charges?

**Understanding target.** Sum future outcomes and compare adjacent prefix totals by supplying future computational strings of weight zero and one. The unread suffix cannot modify a past branch probability.

**Prerequisites.** [M08](#m08-the-causal-interface), [M13](#m13-counting-basis-words-by-charge), [M17](#m17-the-charge-offset-refinement).

**Application.** For prefix charges two and three, choose the two future weights that make their full input charges equal.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M19 A streaming receiver attaining equality

**Central question.** How can the receiver emit a bit and keep the needed coherence?

**Understanding target.** Follow the coherent accumulator from a token charge and current signal basis bit to a new memory charge and a neutral output. At the last arrival the receiver can consume the memory.

**Prerequisites.** [M06](#m06-inference-inside-one-sector), [M09](#m09-charge-shift-branches), [M18](#m18-connecting-adjacent-prefix-charges).

**Application.** Trace the available retained charge interval on the first two cuts with initial span one and at least three signals.

**Sources.** [Exact width and collective benchmark](../science/exact-width.md).

### M20 A single-guess span bound

**Central question.** What can one fresh sign reveal from a capped memory?

**Understanding target.** Use adjacent charge blocks for one-sign Helstrom discrimination. Bound their trace norms by the square roots of neighboring charge probabilities and use the top eigenvalue of the path matrix.

**Prerequisites.** [M05](#m05-the-finite-token), [M08](#m08-the-causal-interface), [M10](#m10-optimization-over-reference-profiles).

**Application.** At span one, bound the adjacent coherence using equal charge weights and evaluate the best next-guess probability.

**Sources.** [Approximate width](../science/approximate-width.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M21 Whole-word upper bounds

**Central question.** Why does a marginal bound constrain the intersection of successes?

**Understanding target.** Condition each fresh sign on the event that the previous guesses were correct. Its independent uniform prior and the same memory cap give a valid bound on the conditional chance of extending the correct prefix.

**Prerequisites.** [M07](#m07-word-and-marginal-scoring), [M08](#m08-the-causal-interface), [M20](#m20-a-single-guess-span-bound).

**Application.** For two causal guesses with initial and retained span one, multiply the two single-slot upper bounds and compare with the joint upper benchmark from M15.

**Sources.** [Approximate width](../science/approximate-width.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M22 Alternating translations

**Central question.** How can the receiver limit charge drift without resetting its reference?

**Understanding target.** Track the updates from alternating truncated upward and downward translations. Count overflow attempts even though the lower bound only uses the nonoverflow correct branch.

**Prerequisites.** [M09](#m09-charge-shift-branches), [M19](#m19-a-streaming-receiver-attaining-equality), [M21](#m21-whole-word-upper-bounds).

**Application.** Track the sign-correct branch of two alternating updates applied to a state at the lower edge of a three-rung ladder.

**Sources.** [Approximate width](../science/approximate-width.md).

### M23 A fixed-ratio separation

**Central question.** What survives when the initial token and retained span grow together?

**Understanding target.** Match the exponent of the alternating receiver with the conditional single-slot converse when initial and retained spans are equal. Compare the resulting complete-word limit to the uniform-token collective bound.

**Prerequisites.** [M15](#m15-the-collective-toeplitz-matrix), [M21](#m21-whole-word-upper-bounds), [M22](#m22-alternating-translations).

**Application.** At span asymptotic to the square root of the word length, compare the limit about 0.0848 with the joint liminf about 0.4861.

**Sources.** [Approximate width](../science/approximate-width.md).

### M24 The charge-cut penalty

**Central question.** What changes when the goal is to come close to the joint score?

**Understanding target.** Remove pairs of histories whose charge separation at a cut exceeds the memory span. Recognize their missing weights as a tail of a binomial difference bridge. A buffered receiver controls the converse task of keeping paths inside a fixed interval.

**Prerequisites.** [M13](#m13-counting-basis-words-by-charge), [M17](#m17-the-charge-offset-refinement), [M19](#m19-a-streaming-receiver-attaining-equality), [M23](#m23-a-fixed-ratio-separation).

**Application.** Choose two prefix charges farther apart than the span and an unread suffix pair that can make their full totals equal. Decide whether either history, or just their cross term, may survive.

**Sources.** [Approximate width](../science/approximate-width.md).

### M25 A finite correct-branch state

**Central question.** What information is sufficient to optimize a finite receiver?

**Understanding target.** For a token fitting the retained ladder, propagate the unnormalized charge mass profile on a correct branch. The total sector of the memory plus one pulse has phase-aligned weight proportional to the squared sum of its two amplitudes.

**Prerequisites.** [M06](#m06-inference-inside-one-sector), [M09](#m09-charge-shift-branches), [M16](#m16-equality-at-the-joint-optimum), [M20](#m20-a-single-guess-span-bound).

**Application.** For two equally occupied memory charges and a new pulse, compute the three available correct-branch sector masses before splitting offsets.

**Sources.** [Finite-width optimization](../science/finite-width.md).

### M26 The finite Bellman recursion

**Central question.** How can the optimal current instrument depend on the remaining horizon?

**Understanding target.** Split each sector mass among admissible shifts, retaining the shift record for future decisions. Optimize the sum of the continuation values of the unnormalized output profiles.

**Prerequisites.** [M08](#m08-the-causal-interface), [M09](#m09-charge-shift-branches), [M25](#m25-a-finite-correct-branch-state).

**Application.** On a two-rung ladder, identify the unique shift at each endpoint. For two pulses at this width, compare the best split of the middle charge with the best choice of a single shift. Explain how the first recorded shift affects a three-pulse strategy.

**Sources.** [Finite-width optimization](../science/finite-width.md).

**Changing the rule.** In [three-copy readout](../science/heralded-words.md), replace correct-guess weights by twice the smaller parity mass. Check that a terminal edge uses two adjacent sites and that a neutral record can tell the next instrument which profile to use.

### M27 Meeting paths and reflection

**Central question.** How does the charge walk determine the loss of the centered receiver?

**Understanding target.** Pair binary paths with the same final charge before bounding the omitted score. Join one path to the reverse of the other. A reflection at the first wall visit counts pairs that can overflow without adding a factor for the number of possible crossing times.

**Prerequisites.** [M13](#m13-counting-basis-words-by-charge), [M15](#m15-the-collective-toeplitz-matrix), [M22](#m22-alternating-translations), [M24](#m24-the-charge-cut-penalty).

**Application.** Start both paths at charge zero and use four signals with span one. Draw the joined walk for 1100 and 0011. Locate the two walls in doubled coordinates and explain why adding their hit counts can overestimate the loss.

**Sources.** [Reflected walk](../science/reliability.md#a-centered-receiver-and-a-reflected-walk), [enumeration](../verification/README.md).

### M28 Weighing a feedback record

**Central question.** Why can a bound based on neighboring charges detect a much larger missing separation?

**Understanding target.** Use the overlap between square roots of conditional transcript distributions to bound interference. A sequence of nearby charges must connect orthogonal end vectors. Averaging the squared steps over bins keeps enough signal weight to recover the exponent even for slowly increasing spans. Moving the initial token away from its optimal shape also costs score.

**Prerequisites.** [M15](#m15-the-collective-toeplitz-matrix), [M17](#m17-the-charge-offset-refinement), [M18](#m18-connecting-adjacent-prefix-charges), [M27](#m27-meeting-paths-and-reflection).

**Application.** For three consecutive vectors with orthogonal ends, use Cauchy–Schwarz to bound the sum of the two squared distances. Repeat for a path with many steps. Explain why the bins are centered on the mean of the entire prefix charge interval, including the token.

**Sources.** [Token stability and weighted cuts](../science/reliability.md), [bridge](ANCHOR_BRIDGE.md).

### M29 One missing charge level

**Central question.** Which part of the token determines the loss nearest exact equality?

**Understanding target.** Encode the two possible charge windows by an angle at each total charge. Neighboring angle differences reduce coherence. The small products of amplitudes at the ends let the receiver change the split there at the least cost.

**Prerequisites.** [M19](#m19-a-streaming-receiver-attaining-equality), [M26](#m26-the-finite-bellman-recursion), [M28](#m28-weighing-a-feedback-record).

**Application.** At three signals and initial span one, compute the three edge weights. Compare the balanced interior choice with the exact minimizing angles. Check the predicted score against the explicit probabilities of all eight reported words for each input.

**Sources.** [Boundary optimization](../science/last-level.md), [receiver checks](../verification/README.md).

### M30 The complete resource picture

**Central question.** How does a requested accuracy translate into a charge budget?

**Understanding target.** Distinguish exact attainment, a fixed ratio of width to the square root of length, a shrinking relative tolerance and finite numerical optimization. Relate the inherited joint polynomial and phase-reference framework to the mandatory immediate decisions. Explain why allowing unlimited neutral records leaves the reliability exponent unchanged.

**Prerequisites.** [M19](#m19-a-streaming-receiver-attaining-equality), [M23](#m23-a-fixed-ratio-separation), [M26](#m26-the-finite-bellman-recursion), [M28](#m28-weighing-a-feedback-record), [M29](#m29-one-missing-charge-level).

**Application.** With initial span of order the square root of the length, compare the span for relative loss one over the length, the span for exact equality, and the cost of removing one level from the latter. Identify an unequal-width regime where the exact limiting score remains open. Explain why a marginal lifetime bound cannot answer any of these whole-word questions.

**Sources.** [Science index](../science/README.md), [target inversion](../science/reliability.md#designing-for-a-target), [related work](../references/RELATED_WORK.md).

**Thermal application.** Use [the two-call calculation](../science/thermal-token.md) to trace how a complete effect decomposition changes when width one splits the middle charge between windows. Compare the full-record result with the binary parity score.

**Zero-error application.** Compare the one-copy target with the [three-copy word](../science/heralded-words.md). Derive the inverse-cubic loss bound by summing third differences. Use [walk cancellation](../science/free-smoothing.md) to explain summability and [smooth translations](../science/cube-root-span.md) to explain why a finite ladder can last a cubic number of rounds. Distinguish positive success from attaining the unrestricted limit.

**Further synthesis.** Compute the two-step weights for two histories with equal terminal charge but opposite order of occupations. Locate the phase increment that distinguishes them. Then show why reversing the increments of the conditioned walk controls tightness at the terminal time. [Derivation](../science/phase-diffusion.md)
