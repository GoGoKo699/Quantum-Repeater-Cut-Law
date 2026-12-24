# Bridge from Watrous to the repeater cut law

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, April 2018. The [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) provides the [standard-layout 2018 author manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) and errata. The table gives printed pages and links to the corresponding PDF pages in that manuscript.

| Read in Watrous | Use it here |
|---|---|
| [§2.1.3, pp. 67–72](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=75), reductions and purifications | Reducing the source to the endpoints gives the diagonal operator with cell probabilities $`P_{ij}`$. A purification stores the corresponding cell labels in orthonormal helper states. See the [source model](../science/model.md). |
| [§2.2.2, pp. 77–90](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=85), representations of channels | Apply the Kraus form to each accepted branch and the trace constraint to their sum. Kraus completeness bounds the mass of a rectangle after successful operations. See the [converse](../science/exact-cut-law.md). |
| [§§2.3.1–2.3.2, pp. 100–112](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=108), measurements and instruments | Distinguish a classical label from the conditional endpoint state. The helper combines a diagonal filter with a phase measurement and sends both labels. See the [instrument](../science/attaining-instrument.md). |
| [Exercise 2.2, p. 120](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=128), realization of an ensemble by measuring a purification | View the matching and phase branches as an ensemble of the endpoint marginal, including failure. The construction gives the helper measurement explicitly on the nonzero cell support. |
| [§3.2.3 and Theorem 3.27, pp. 155–156](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=163), fidelity and channel monotonicity | Work in the target output spaces by applying a local compression that fixes the target and cannot lower fidelity. The four-block proof then bounds the pure-target overlap using weighted Cauchy–Schwarz. See the [fidelity analysis](../science/two-level-fidelity.md). |
| [§6.1.2, pp. 324–331](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=332), separable maps and local operations with classical communication | Replace each complete local transcript by a product of local maps. The converse allows any separable operation across the three laboratories. |
| [§6.2.1, pp. 339–344](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=347), pure-state entanglement transformation | Interpret the target by its uniform Schmidt probabilities. This section treats deterministic bipartite conversion. The [related-work account](../references/RELATED_WORK.md) credits Vidal for the stochastic bipartite benchmark. |

## Notation and the steps in the project

- Watrous uses spaces such as $`\mathcal X,\mathcal Y`$ and writes the rank-one operator of a vector $`u`$ as $`uu^*`$. Here $`A,B`$ label the endpoint laboratories and $`R`$ labels the helper register. The reduced endpoint data are a table $`P`$ in the calibrated product basis. Projecting the *input* to cells in a rectangle $`S\times T`$ leaves squared norm $`P(S,T)`$.
- The target $`\lvert\Phi_k\rangle`$ has $`k`$ uniform Schmidt probabilities. With both output bases fixed by the target, its squared norm after projections $`Q_A,Q_B`$ is $`\mathrm{Tr}(Q_A^{\mathsf T}Q_B)/k`$. The project chooses these projections from each local Kraus operator to erase all input directions outside the designated rectangle.
- An instrument outcome has both a trace and a conditional state. Here $`p`$ is the sum of traces of accepted outcomes. The two endpoint operations interpret the same accepted label as a matching and a phase from one joint helper measurement.
- Watrous writes $`F`$ for root fidelity. The project's conditional fidelity to the pure target is its square, so a target fidelity of $`1-\delta`$ corresponds to a root fidelity of at least $`\sqrt{1-\delta}`$.

The elementary input-to-output relation is especially helpful. If a desired unnormalized endpoint vector has coefficient $`c_{ij}`$ on a cell with $`P_{ij}>0`$, the helper bra uses coefficient $`c_{ij}/\sqrt{P_{ij}}`$ on the corresponding cell label. Multiplication by the source amplitude cancels the denominator. A different ensemble changes this bra. The matching allocation ensures that the sum of success effects fits within the identity, so the remaining effect can be recorded as failure.

Watrous supplies the language of reductions, measurements, channels, fidelity, and local transformations. The [exact proof](../science/exact-cut-law.md) derives the rectangle inequality, the [construction](../science/attaining-instrument.md) connects it to a matching flow, and the [tutorial](TUTORIAL.md) works the allocation through one qutrit experiment.

For two-level spectra, extend the projection exercise from single coordinates to subspaces of ranks $`r,s`$. The target overlap trace $`c`$ gives the four squared norms after projecting. In the [fidelity proof](../science/two-level-fidelity.md), three aggregate cut inequalities control adaptive operations. The allocation under individual block caps reaches the same optimum because the weighted overlap bound uses only those three cuts. Exercise 2.2 then turns the phase and within-group shift ensemble into one helper measurement, including the failure outcome.

## Compare accepted labels at a fixed probability

Return to Sections 2.3.1–2.3.2 and Section 6.1.2 of Watrous for the [general frontier](../science/general-fidelity.md). In each product Kraus branch, orthogonalize the images of the input directions in a shared order. Removing a prefix at each output eliminates every input outside the corresponding tail rectangle. Check why this works simultaneously for all prefix lengths. The array of target probabilities in the branch bases has uniform marginals because the target is maximally entangled. This is where the matching constraints enter.

Exercise 2.2 gives the language for implementing an ensemble. Work backwards from the desired matched amplitudes to the helper filter. Sum the probabilities of its Fourier outcomes before normalizing the accepted state. The minimax and matching duality arguments needed to certify optimality are developed separately in the [proof](../science/general-fidelity.md).

## Follow the same source through passive optics

- [§2.3.1, pp. 100–107](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=108) gives the measurement rule. Keep the full count record, then refine the endpoint operations into their success and failure outcomes. Compare the sum of accepted traces with the fidelity conditioned on success.
- [§6.1.2, pp. 324–331](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=332) gives the product-map description of local operations. Use it after the count record to understand why the optical determinant budget survives endpoint filtering.
- [§6.2.1, pp. 339–344](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=347) develops the Schmidt spectrum description of pure-state conversion. On a matched count record, compare the deterministic rule there with the stochastic filter that caps the three unnormalized Schmidt masses. Calculate $`3\ell_3`$, where $`\ell_3`$ is the smallest such mass, and add it over records. [One-auxiliary optical comparison](../science/one-auxiliary-comparison.md)
