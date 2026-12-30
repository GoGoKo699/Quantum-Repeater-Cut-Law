# Scientific account

A repeater receives two known pure links and tries to produce an exact maximally entangled state at the endpoints. A single-link concentration bound checks each side separately. When the target has three or more Schmidt coefficients, one cut can constrain both sides at once. The same cut law applies to correlated sources specified by a product-basis-diagonal endpoint marginal.

1. [Operational model](model.md) defines the source, success flag, target and operation classes.
2. [Exact cut law](exact-cut-law.md) proves the converse by projecting the output of every successful product Kraus operator and pulling that projection back to the input rectangle.
3. [Attaining instrument](attaining-instrument.md) uses capacitated flow to allocate the diagonal probabilities. A coherent Fourier measurement of the matched alternatives prepares a maximally entangled pair with a known phase.
4. [Qutrit fidelity frontier](fidelity-frontier.md) gives the optimal conditional fidelity at every success probability for identical links of spectrum $`(1-2\eta,\eta,\eta)`$. Its construction interpolates from exact heralding to deterministic delivery.
5. [Two-level fidelity frontier](two-level-fidelity.md) proves a four-block optimization for arbitrary dimension and unequal Schmidt probabilities and group ranks. Three tail cuts bound adaptive local operations and a single helper measurement attains the bound.
6. [General fidelity theorem](general-fidelity.md) optimizes the accepted average fidelity for every table and target rank in the model, including rectangular and sparse sources. The proof uses nested output subspaces and dual weights for fractional matchings.
7. [One-auxiliary optical comparison](one-auxiliary-comparison.md) compares the unrestricted helper with passive photon counting for the identical qutrit links.

## What the cuts measure

For the target rank $`k`$`, excluding one coordinate from either side removes at most one dimension from the forced overlap after projection. At rank two, a nonzero overlap survives only when the total number of excluded coordinates is zero or one. At rank three, a cut can exclude one coordinate at each endpoint and still demand a positive overlap. For the qutrit example with `$`\eta=0.1`$`, this cut sees a joint probability `$`(2\eta)^2=0.04`$` and limits exact success to `$`0.12`$. The same pure-link probabilities at the two endpoints admit different yields if the diagonal source is correlated. The [finite examples](exact-cut-law.md) display this dependence.

The exact result covers separable operation bounds and an attaining one-way local protocol from the helper. The general fidelity result has the same source and operation scope as the exact cut law. The two-level and qutrit formulas give smaller optimizations for structured independent links. A source's generation time and memory decoherence require a separate repeater model.

[Project overview](../README.md) · [Related work](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md)

## Several bottlenecks can fluctuate together

On a fixed network with n copies of each pure link, the correction of order √n to the Bell yield depends on all minimum entropy cuts jointly. Two equal fluctuating links in series succeed with limiting probability one quarter at the leading rate. Cuts sharing a noisy link share its fluctuation. [Derivation and checks](network-fluctuations.md)
