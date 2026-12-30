# Project understanding map

These 30 milestones trace one question from the calibrated source to the exact limit and its attaining measurement. The first 11 milestones connect source states, heralded operations, output projections, and matchings. The next 19 develop the joint cut, turn an optimal allocation into a measurement, and examine examples and conditional fidelity.

| Milestones | Focus |
|---|---|
| M01–M06 | Prepare the source, track the helper outcome, and define the exact target |
| M07–M11 | Connect local branches, output dimension, and cell allocations |
| M12–M17 | Derive the cut converse and inspect its limiting cases |
| M18–M23 | Build an attaining flow and implement the matching measurement |
| M24–M30 | Calculate examples, extend to fidelity, and synthesize the result |

The [source bridge](SOURCE_BRIDGE.md) maps the textbook to the prerequisite facts. The [worked tutorial](TUTORIAL.md) follows M12–M24 through one qutrit experiment.

## Background and preliminaries

### M01 Ready pure links

**Central question.** What does one repeater attempt consume?

**Understanding target.** Identify one pure shared state on each link, with the helper holding the two inward systems. Separate ready-link attempts from source-generation and memory schedules.

**Dependencies and conceptual connection.** Start here. Draw the two endpoint registers and the joint helper register that the protocol may measure.

**Sources.** [Model](../science/model.md), [Worked tutorial](TUTORIAL.md).

### M02 Schmidt probabilities and the target

**Central question.** How does a link spectrum specify its usable entanglement?

**Understanding target.** Write a pure link in its Schmidt bases and identify a rank-$`k`$ maximally entangled target by its $`k`$ equal Schmidt probabilities.

**Dependencies and conceptual connection.** From M01, distinguish a single basis label, a local dimension, and the rank of a desired pair.

**Sources.** [Model](../science/model.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M03 The endpoint probability table

**Central question.** What information about the input remains at the endpoints when the helper is traced out?

**Understanding target.** Derive $`P_{ij}=a_i b_j`$ for independent links with Schmidt probability vectors $`a,b`$. Interpret the same table for a correlated product-basis-diagonal marginal.

**Dependencies and conceptual connection.** From M01–M02, connect independent physical preparation to a product table and reserve the more general table for a pure helper state.

**Sources.** [Model](../science/model.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M04 Purification on the nonzero support

**Central question.** Why can the helper act coherently on cell labels?

**Understanding target.** Express the source as a sum with amplitudes $`\sqrt{P_{ij}}`$ and orthonormal helper kets. Identify where the measurement may act if some cells have zero probability.

**Dependencies and conceptual connection.** From M03, pair each supported diagonal term with a distinct helper vector. The orthogonality explains why tracing out the helper gives the table.

**Sources.** [Model](../science/model.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M05 Outcomes and conditional states

**Central question.** What does a herald certify?

**Understanding target.** Distinguish a measurement effect, its outcome probability, and the corresponding unnormalized endpoint state. Normalize only after selecting an outcome.

**Dependencies and conceptual connection.** From M04, keep the label associated with the remote state it prepares. This makes success probability and conditional output different observables.

**Sources.** [Model](../science/model.md), [Attaining instrument](../science/attaining-instrument.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M06 Local corrections to the same pair

**Central question.** What information does the helper have to broadcast?

**Understanding target.** Identify phase and basis adjustments that convert a pure branch with $`k`$ equal Schmidt weights to the specified target.

**Dependencies and conceptual connection.** From M02 and M05, interpret a successful label as instructions for local corrections. The target can then be common to all accepted branches.

**Sources.** [Model](../science/model.md), [Attaining instrument](../science/attaining-instrument.md).

### M07 Product Kraus branches

**Central question.** How can an adaptive protocol be described branch by branch?

**Understanding target.** Represent a refined transcript by one product of local Kraus operators. Recognize that the successful terms obey a trace-nonincreasing completeness inequality.

**Dependencies and conceptual connection.** From M05–M06, replace a network of conditionally chosen local operations by the branch products to which the converse applies.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M08 Ranks of output projections

**Central question.** How many dimensions remain after removing the image of some input directions?

**Understanding target.** Use the rank bound on a linear map restricted to a subspace to lower-bound the dimension of its image's orthogonal complement.

**Dependencies and conceptual connection.** From M02 and M07, move a count of deleted local input labels to a lower bound on retained output directions.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M09 Overlap of projected target components

**Central question.** How does the maximally entangled target turn output dimensions into mass?

**Understanding target.** Derive the squared projected norm $`\mathrm{Tr}(Q_A^{\mathsf T}Q_B)/k`$. Bound it in terms of the two retained dimensions.

**Dependencies and conceptual connection.** From M02 and M08, see why local projectors can change with a branch while the dimension-only lower bound still applies.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M10 Matchings and cell capacities

**Central question.** What table allocation can consist of distinct endpoint labels?

**Understanding target.** Interpret a size-$`k`$ matching as $`k`$ cells with different row labels and different column labels. Relate the row and column sums of a mixture to its total matching weight.

**Dependencies and conceptual connection.** From M02–M04, connect distinct local labels to orthogonal Schmidt directions and each cell to an available probability mass.

**Sources.** [Attaining instrument](../science/attaining-instrument.md).

### M11 The full single-attempt question

**Central question.** What criterion must a claimed optimum satisfy?

**Understanding target.** State the allowed source, local operations, successful target and failure accounting. Identify the need for a protocol and a bound valid even for adaptive operations.

**Dependencies and conceptual connection.** From M01–M10, combine calibrated input, herald, local correction, branch decomposition and label constraints into one physical task.

**Sources.** [Model](../science/model.md), [Exact cut law](../science/exact-cut-law.md), [Worked tutorial](TUTORIAL.md).

## The repeater result

### M12 Select a rectangle

**Central question.** How does an arbitrary rectangle isolate a joint subset of source amplitudes?

**Understanding target.** For row and column sets $`S,T`$, express the source projection onto $`S\times T`$ and identify its squared norm $`P(S,T)`$.

**Dependencies and conceptual connection.** From M03–M04 and M11, choose a rectangle small in probability but wide enough that the exact output must use it.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M13 Erase the images of both complements

**Central question.** How can projections make only this rectangle contribute after a chosen successful operation?

**Understanding target.** For each branch, project the endpoint outputs away from the two images of the excluded input subspaces. Verify the resulting product annihilates every source cell outside $`S\times T`$.

**Dependencies and conceptual connection.** From M07–M09 and M12, connect operator order on the output side with the restriction to rectangular input support.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M14 Count the retained part of the target

**Central question.** What fraction of every exact success must survive those projections?

**Understanding target.** Compute $`r=k-|S^{\mathsf c}|-|T^{\mathsf c}|`$. When $`r>0`$, show that the selected projections retain probability at least $`r/k`$ in the ideal output of the branch.

**Dependencies and conceptual connection.** From M09 and M13, the retained fraction depends on dimensions and the common maximally entangled target.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M15 Sum the branch inequalities

**Central question.** Why does the probability bound survive branch-dependent projectors and classical feedback?

**Understanding target.** Bound the sum of the projected branch norms by completeness on the rectangular input vector. Infer $`p\,r/k\le P(S,T)`$.

**Dependencies and conceptual connection.** From M07 and M12–M14, use the same input rectangle across all branches even though output projectors vary.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M16 Read the probability bounds

**Central question.** When does the strongest bound use both endpoints?

**Understanding target.** Read all eligible rectangle inequalities, recognize the one-endpoint and joint-tail cases, and identify the full rectangle as the normalization bound.

**Dependencies and conceptual connection.** From M15, see how deleting directions at both ends introduces constraints absent from either bipartition alone.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Worked tutorial](TUTORIAL.md).

### M17 Rank two and deterministic output

**Central question.** When do row and column marginals settle the task?

**Understanding target.** For $`k=2`$, only rectangles with at most one excluded label can constrain success. For arbitrary $`k`$, identify determinism with a largest row marginal and largest column marginal each at most $`1/k`$.

**Dependencies and conceptual connection.** From M16, compare rank two with higher rank and identify the row and column capacities that allow using the entire table.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Attaining instrument](../science/attaining-instrument.md).

### M18 A flow for a proposed probability

**Central question.** What does the intended probability prescribe on the table?

**Understanding target.** Put capacity $`P_{ij}`$ on cell arcs and $`p/k`$ on every row and column interface. Require total flow $`p`$.

**Dependencies and conceptual connection.** From M10 and M16, turn the desired rate and the source table into one finite flow instance.

**Sources.** [Attaining instrument](../science/attaining-instrument.md).

### M19 Identify the flow cuts

**Central question.** Why does the flow face the same constraint as the quantum protocol?

**Understanding target.** Identify each cut with its source-side rows and sink-side columns. Verify its capacity is $`P(S,T)+(p/k)(|S^{\mathsf c}|+|T^{\mathsf c}|)`$.

**Dependencies and conceptual connection.** From M12 and M18, connect the cells that cross a graph cut to the modes that remain after the quantum output projections.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Attaining instrument](../science/attaining-instrument.md).

### M20 Decompose a feasible allocation

**Central question.** How does a real-valued flow produce finitely many implementable matching labels?

**Understanding target.** Scale a positive flow by $`k/p`$ to obtain a size-$`k`$ fractional matching. Use the integral fixed-cardinality matching polytope to represent it by ordinary size-$`k`$ matchings.

**Dependencies and conceptual connection.** From M10 and M18–M19, pass from probability allocations to the finite instructions used in the helper measurement.

**Sources.** [Attaining instrument](../science/attaining-instrument.md).

### M21 Filter without revealing the cell

**Central question.** How does the helper keep the required quantum coherence?

**Understanding target.** Translate the allocated weight into a diagonal filter factor on every matching cell. Check the sum of squared factors at each cell, and place the unused probability in the failure effect.

**Dependencies and conceptual connection.** From M04–M05 and M20, realize the flow as a physical branching operation that retains coherence within each chosen matching.

**Sources.** [Attaining instrument](../science/attaining-instrument.md), [Worked tutorial](TUTORIAL.md).

### M22 Read the phase and correct

**Central question.** How does the chosen matching become the target pair?

**Understanding target.** Measure the helper label within the chosen matching in a Fourier basis. Show that the outcome changes phases but leaves the endpoint Schmidt probabilities uniform.

**Dependencies and conceptual connection.** From M06 and M21, use the matching label to reindex the two supports and the Fourier label to remove the relative phases.

**Sources.** [Attaining instrument](../science/attaining-instrument.md), [Worked tutorial](TUTORIAL.md).

### M23 The optimal protocol and its resource use

**Central question.** What operations achieve the bound, and what do they consume?

**Understanding target.** Describe one source attempt, finite classical flow computation, a joint helper measurement, one broadcast, local corrections, and a counted failure outcome.

**Dependencies and conceptual connection.** From M15 and M18–M22, put the separable converse and the local construction together. Identify exactness and calibration in the final guarantee.

**Sources.** [Exact cut law](../science/exact-cut-law.md), [Attaining instrument](../science/attaining-instrument.md).

### M24 Work the qutrit example

**Central question.** Where do the probabilities $`0.09`$, $`0.12`$ and $`0.30`$ come from?

**Understanding target.** Compute the four-cell joint tail and the single-link concentration bound. Allocate four weighted matchings to attain the middle value and identify the lowest value as cyclic Bell swapping followed by filtering.

**Dependencies and conceptual connection.** From M16 and M20–M23, compare three probabilities in one calibrated source model and tie the gap to joint use of rare labels.

**Sources.** [Worked tutorial](TUTORIAL.md), [Exact cut law](../science/exact-cut-law.md).

### M25 Joint correlations at fixed marginals

**Central question.** How can two source tables with the same local spectra have different success probabilities?

**Understanding target.** Compare independent, diagonal, and zero-tail tables with matching marginals. Point to the joint rectangle whose mass separates their rank-three yields.

**Dependencies and conceptual connection.** From M03 and M16, read probability data that neither endpoint marginal alone records.

**Sources.** [Exact cut law](../science/exact-cut-law.md).

### M26 Allow conditional infidelity

**Central question.** What is fixed when the accepted state is only approximately the target?

**Understanding target.** Define target fidelity on the corrected, flag-conditioned state and keep it separate from overall acceptance probability. Translate textbook root fidelity to the squared fidelity convention.

**Dependencies and conceptual connection.** From M05–M06 and M23, identify what changes in the outcome condition while keeping one-copy accounting.

**Sources.** [Two-level fidelity frontier](../science/two-level-fidelity.md), [qutrit specialization](../science/fidelity-frontier.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M27 Four output blocks and the target overlap

**Central question.** How can the approximate converse track more than the joint tail?

**Understanding target.** Separate the outputs into four blocks using the branch's images of the strong input subspaces. Derive all four target weights from the ranks and projection overlap. Pull the three tail constraints back to the input and use weighted Cauchy–Schwarz to bound the total fidelity.

**Dependencies and conceptual connection.** From M13–M15 and M26, replace the exact retained fraction by an overlap bound that also tracks row and column mass.

**Sources.** [Two-level fidelity frontier](../science/two-level-fidelity.md), [Watrous bridge](SOURCE_BRIDGE.md).

### M28 Allocate mass at a fixed acceptance

**Central question.** How can the helper trade conditional fidelity for a larger acceptance probability when the links have unequal spectra?

**Understanding target.** Allocate mass in proportion to the four target weights until a block cap binds. Work the unequal four-dimensional example at 30% acceptance. In the identical qutrit case, identify the threshold above which the optimum uses the strong–strong block.

**Dependencies and conceptual connection.** From M21–M24 and M26–M27, treat the ideal amplitudes as one endpoint of a controlled acceptance tradeoff.

**Sources.** [Two-level fidelity frontier](../science/two-level-fidelity.md), [qutrit specialization](../science/fidelity-frontier.md), [worked tutorial](TUTORIAL.md).

### M29 Certify the frontier for an arbitrary source

**Central question.** Why can a single helper match a protocol with adaptive endpoint operations?

**Understanding target.** Build a weighted Fourier measurement from accepted masses and a fractional matching. Use nested output bases to bound every tail rectangle. Explain how the additive matching weights turn these bounds into a fidelity certificate. Verify the three-by-four example and distinguish its weighted fidelity from an equal average over labels.

**Dependencies and conceptual connection.** From M23–M28, use the calculations to inspect specific examples and failure modes while retaining the proof as the basis of the general claim.

**Sources.** [General theorem](../science/general-fidelity.md), [worked example](TUTORIAL.md), [Verification](../verification/README.md), [Exact cut law](../science/exact-cut-law.md), [Attaining instrument](../science/attaining-instrument.md), [Two-level fidelity frontier](../science/two-level-fidelity.md).

### M30 The complete scientific story

**Central question.** Why can the weakest-link probability fail, and how can a repeater reach the joint optimum?

**Understanding target.** Explain the source diagonal, rectangle projection, flow cut, matching filter, and correction in one chain of reasoning. Recover the exact plateau of the [general frontier](../science/general-fidelity.md) by proportionality of the two tables. State where the calibrated-source assumptions enter. Compare the 12% unrestricted result with the 10.4830% passive optical upper bound on the same input. For one tagged signal, explain why the matched and private success probabilities must agree at the optical fidelity ceiling.

**Dependencies and conceptual connection.** From M11–M29, connect the joint constraint and constructive remedy to the original physical task and its scope. Use the instrument and Schmidt-spectrum exercises in the [Watrous bridge](SOURCE_BRIDGE.md#follow-the-same-source-through-passive-optics) to compare the same input under a restricted helper.

**Sources.** [Model](../science/model.md), [Exact cut law](../science/exact-cut-law.md), [Attaining instrument](../science/attaining-instrument.md), [Two-level fidelity frontier](../science/two-level-fidelity.md), [Worked tutorial](TUTORIAL.md).

**Further synthesis.** Keep the Schmidt rank argument from the one-shot cut. How does a shared link change the probability that two cuts simultaneously clear the target? Compare the series and triangle examples and identify why a bad type can choose its own cut. [Derivation](../science/network-fluctuations.md)
