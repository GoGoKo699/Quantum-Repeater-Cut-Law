# Quantum Repeater Cut Law

**How often can one repeater turn two imperfect pure links into an exact maximally entangled pair?** The answer depends on the joint weight of the Schmidt tails. With two identical qutrit links of probabilities $`(0.8,0.1,0.1)`$, the best end-to-end success probability is **12%**. Either link on its own converts with probability **30%**, and cyclic Bell swapping followed by optimal filtering succeeds **9%** of the time.

With a passive photon-counting relay and one auxiliary photon, the exact yield for the same links lies between **3.42825%** and **10.4830%**. The [optical comparison](science/one-auxiliary-comparison.md) relates this gap to the joint cut and explains how a calibrated photon mismatch changes the fidelity ceiling. [Photonic-Swapping-Fidelity](https://github.com/GoGoKo699/Photonic-Swapping-Fidelity/blob/main/science/qutrit-one-auxiliary.md)

## The exact probability

Let $`P_{ij}`$ be the known diagonal probabilities of the two endpoint systems in a product basis. The helper holds a purification. For independent pure links with Schmidt probability vectors $`a,b`$, this table is $`P_{ij}=a_i b_j`$. The largest probability of heralding an exact maximally entangled state of Schmidt rank $`k`$ is

```math
p_k^*(P)=\min_{S,T:\; |S^c|+|T^c|\lt k}
  \frac{k\sum_{i\in S,\,j\in T}P_{ij}}{k-|S^c|-|T^c|}.
```

The sets $`S,T`$ are groups of basis labels at the two endpoints. Each successful branch must put at least a fraction $`(k-|S^c|-|T^c|)/k`$ of its ideal mass into the corresponding rectangle after appropriate local projection. The qutrit example uses the $`2\times 2`$ rectangle formed by both small Schmidt probabilities. Its mass is $`0.04`$, and each exact success must draw at least one third of its weight there.

One helper measurement attains the bound even when the converse allows all separable operations. The helper computes a capacitated bipartite flow from $`P`$, decomposes it into weighted matchings of $`k`$ coordinate pairs, and measures a Fourier phase while preserving coherence within the selected matching. The endpoints use the labels to relabel their basis states and correct the phase. Every attempt uses one copy of the supplied source. The [instrument](science/attaining-instrument.md) accounts for its outcome labels and calibrated filters.

## When fidelity can vary

At any prescribed acceptance probability $`p`$, a single helper measurement still attains the optimum for **every** table in the model, including unequal dimensions, correlations and missing cells. The [general fidelity frontier](science/general-fidelity.md) compares two tables. Choose accepted masses $`0\le x\le P`$ totaling $`p`$ and a mixture $`t`$ of size-$`k`$ matchings, with each matching represented by its zero–one matrix. The best conditional squared fidelity is

```math
 F_*(p)=\frac{1}{kp}\left(\max_{x,t}\sum_{i,j}\sqrt{x_{ij}t_{ij}}\right)^2 .
```

The helper weights the matched amplitudes using both tables, reads the Fourier phase and broadcasts the correction. Even allowing the endpoints to act before the helper gives no improvement. In the worked three-by-four example, raising acceptance from the exact yield of **18.75%** to **80%** gives optimal mean fidelity **27/32** on the accepted trials.

For two links that each have two groups of equal Schmidt probabilities, the [fidelity frontier](science/two-level-fidelity.md) gives the best conditional fidelity at every acceptance probability. The groups may have different probabilities and sizes at the two endpoints. Three tail-mass constraints certify the optimum even for adaptive local protocols, and one helper measurement attains it.

For example, the links with probabilities $`(0.7,0.1,0.1,0.1)`$ and $`(0.4,0.4,0.1,0.1)`$ give exact pairs on 24% of attempts. Accepting every attempt gives fidelity 0.73026, compared with 0.72395 for cyclic Bell swapping with local corrections. For identical spike qutrits the [closed formula](science/fidelity-frontier.md) gives the thresholds directly. At $`\eta=0.1`$ it gives 12% exact yield, and the joint tail alone determines the frontier up to 36% acceptance.

## Several bottlenecks can fluctuate together

On a fixed network with n copies of each pure link, the correction of order √n to the Bell yield depends on all minimum entropy cuts jointly. Two equal fluctuating links in series succeed with limiting probability one quarter at the leading rate. Cuts sharing a noisy link share its fluctuation. [Derivation and checks](science/network-fluctuations.md)

## Read the science

| Question | Start here |
| --- | --- |
| What are the source, the allowed operations and the success criterion? | [Model and scope](science/model.md) |
| Why can adaptive local operations achieve no higher exact yield? | [Exact rectangle-cut law](science/exact-cut-law.md) |
| How do we build the attaining measurement? | [Flow and measurement](science/attaining-instrument.md) |
| How do arbitrary spectra and correlations change the frontier? | [General fidelity theorem and measurement](science/general-fidelity.md) |
| How do two-group spectra simplify the optimization? | [Two-level fidelity frontier](science/two-level-fidelity.md) and [closed qutrit formula](science/fidelity-frontier.md) |
| How does a passive relay change the qutrit frontier? | [One-auxiliary optical comparison](science/one-auxiliary-comparison.md) |
| Which conclusions follow from earlier swapping results? | [Related work](references/RELATED_WORK.md) |

The [science map](science/README.md) connects the proof, instrument and physical examples. The model uses known pure resources, calibrated local measurements and classical communication. The probabilities count all attempts after the source state is supplied.

## Learn and reproduce

The [learning guide](learning/README.md) starts from John Watrous’s *The Theory of Quantum Information*. Its [source bridge](learning/SOURCE_BRIDGE.md), [30 milestones](learning/MILESTONES.md) and [worked tutorial](learning/TUTORIAL.md) lead from quantum instruments and separable maps to the exact and approximate bounds. The [machine-readable guide](llms.txt) points to the authoritative account for each result.

Run the [finite checks](verification/README.md) from the repository root:

```sh
python -m pip install -r verification/requirements.txt
python verification/run_all.py
python verification/check_two_level.py
python verification/check_general.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
