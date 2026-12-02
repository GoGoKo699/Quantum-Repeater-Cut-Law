# Related work

[Project overview](../README.md) · [Model](../science/model.md) · [Exact cut law](../science/exact-cut-law.md) · [Bibliography](references.bib)

## One-shot assistance

Hughston, Jozsa and Wootters proved that a measurement on a purification can realize any pure-state ensemble of the reduced state. The [attaining instrument](../science/attaining-instrument.md) uses this correspondence explicitly, with an ensemble built from matchings in the endpoint probability table. [Hughston, Jozsa and Wootters, *Physics Letters A* **183**, 14–18 (1993)](https://doi.org/10.1016/0375-9601(93)90880-9)

DiVincenzo et al. introduced entropy of assistance as the largest average entanglement entropy of such an ensemble. For two qubits with a product-basis-diagonal marginal, their diagonal lower bound pairs the two diagonal cells and the two antidiagonal cells, each with opposite phases. Applying Vidal's bipartite filter to those branches gives twice the sum of the two pairwise minima. This is the two-qubit case of the matching protocol. The entropy average and the probability of a fixed maximally entangled output generally take different values. [DiVincenzo et al., §2.2, Eqs. (19)–(20)](https://arxiv.org/pdf/quant-ph/9803033) · [Vidal, *Phys. Rev. Lett.* **83**, 1046–1049 (1999)](https://doi.org/10.1103/PhysRevLett.83.1046)

Gour, Meyer and Sanders formulate fixed-target assistance as optimization of Vidal's conversion probability over ensembles of the endpoint marginal. Their Eqs. (12)–(14) give that optimization, and their Theorem 6 evaluates it for a class of tripartite pure states with two qubit endpoints. The rectangle formula solves the optimization when the endpoint marginal is diagonal in a product basis, for rectangular input dimensions and any allowed target rank. [Gour, Meyer and Sanders, *Phys. Rev. A* **72**, 042329 (2005)](https://doi.org/10.1103/PhysRevA.72.042329)

Gour and Spekkens give examples where letting the endpoints act before the helper's measurement improves the achievable entanglement. The product-basis-diagonal source family here admits a converse even for separable operations. Its optimal probability is therefore attainable with one helper measurement followed by local corrections. [Gour and Spekkens, *Phys. Rev. A* **73**, 062331 (2006)](https://doi.org/10.1103/PhysRevA.73.062331)

## Swapping two links

For two pure qubit links, Perseguers et al. obtain the smaller of the two links' singlet-conversion probabilities. The rank-two rectangle formula reproduces that result. The two-sided cuts first become possible at target rank three. In that case a successful branch must retain some amplitude where both endpoints are in their Schmidt tails. [Perseguers et al., §III A 3, Result 3 and Eq. (17)](https://arxiv.org/abs/0708.1025)

Hardy and Song analyze generalized Bell measurements followed by concentration for pure links of arbitrary dimension. They identify a class of spectra for which the weakest link determines the full output distribution. With the cyclic Bell basis on two identical qutrit links of Schmidt probabilities (0.8, 0.1, 0.1), the minimum probability on each shift's support is 0.01. Summing the full-rank Vidal filtering yields over all shifts gives 0.09. The [attaining instrument](../science/attaining-instrument.md) gives 0.12 for the same links, and the joint-tail cut proves that value optimal even with adaptive endpoint operations. This benchmark uses the cyclic Bell measurement as the baseline. [Hardy and Song, §§III–IV and Eq. (10)](https://arxiv.org/pdf/quant-ph/0006132)

Meng et al. optimize generalized concurrence for deterministic series and parallel constructions. Alimuddin et al. characterize full-Schmidt-rank projective measurements with locally equivalent outputs for every pure input pair and optimize the average G-concurrence. Zangi et al. and Starke et al. study high-dimensional Bell swapping using average entanglement measures. Those objectives quantify the entanglement of swap outputs. A heralded fixed-rank target instead sets the required output spectrum in advance and counts the total probability of obtaining it. [Meng et al. (2023)](https://doi.org/10.1103/PhysRevResearch.5.013225) · [Alimuddin et al. (2026)](https://doi.org/10.1088/2058-9565/ae9b3e) · [Zangi et al. (2026)](https://doi.org/10.1007/s11128-026-05289-9) · [Starke et al. (2026)](https://doi.org/10.1002/qute.202500674)

## Many-copy rates

Smolin, Verstraete and Winter show that the asymptotic entropy of assistance equals the smaller endpoint marginal entropy. Vrana gives deterministic, direct and strong-converse rates for tripartite-to-bipartite transformations, including a joint obstruction to bipartite cut saturation when success probability is exponentially small. The [exact cut law](../science/exact-cut-law.md) gives a finite probability and an explicit instrument for a single pure helper state with a product-basis-diagonal endpoint marginal. Its joint rectangle mass can bind already for two independent qutrit links. [Smolin, Verstraete and Winter (2005)](https://doi.org/10.1103/PhysRevA.72.052317) · [Vrana, §3 and §§4–5 (2025)](https://arxiv.org/html/2507.13778v1)

## Flow and related projects

The classical part of the construction uses the max-flow min-cut theorem and integral fixed-cardinality bipartite matching. The quantum converse supplies the same cut inequalities by projecting each successful branch. This identifies which constraints on a classical allocation also bound arbitrary local protocols. [Ford and Fulkerson (1956)](https://doi.org/10.4153/CJM-1956-045-5) · [Schrijver (2003), Parts I–II](https://link.springer.com/book/9783540443896)

- A hub can use phase readings and coherent allocation to localize a multipartite GHZ state from calibrated qubit links. The two-endpoint problem developed here uses bipartite matching and treats variable target rank. [Quantum-Star-GHZ-Heralding](https://github.com/GoGoKo699/Quantum-Star-GHZ-Heralding)
- Scheduling, buffering and noisy memories determine success rates for long chains with specified Bell swaps. The present model resolves the optimal single swap given the ready input links. [Quantum-Repeater-Memory-Limits](https://github.com/GoGoKo699/Quantum-Repeater-Memory-Limits)
