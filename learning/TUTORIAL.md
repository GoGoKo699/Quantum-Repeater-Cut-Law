# Route two qutrit links through one repeater

Alice and Bob want an exact maximally entangled qutrit pair. Each has one pure qutrit link with Charlie, the repeater. Both links have known Schmidt probabilities $`(4/5,1/10,1/10)`$ in their local bases. Charlie can measure his two inward systems jointly and broadcast a herald. Alice and Bob can then correct their local outputs.

The two links are prepared independently. If the basis labels at Alice and Bob are $`i,j\in\{0,1,2\}`$, the joint probabilities are

```math
P=\frac1{100}
\begin{pmatrix}
64&8&8\\
8&1&1\\
8&1&1
\end{pmatrix}.
```

This table is the diagonal of the endpoint state if Charlie's systems are discarded. For the actual protocol Charlie keeps them and can preserve coherence among different cells until his measurement.

## The joint tail limits success

Each link has a smallest Schmidt probability of $`1/10`$. On a single link the optimal probability of an exact rank-three pair is $`3/10`$ by bipartite concentration. The extra constraint here comes from the four cells in which *both* endpoints have labels in $`\{1,2\}`$. The total mass in this rectangle is $`4/100`$.

To see why a protocol must use that mass, pick a successful branch and consider the output direction that its Alice operation could get from input label $`0`$. It spans at most one dimension. Project Alice's three-dimensional output onto the orthogonal complement of that direction. Do the same for Bob. Each complement has dimension at least two. In the basis of the target, the squared norm of the projected maximally entangled state is the overlap of two subspace projections divided by three. The overlap is at least one, since each subspace has codimension at most one in three dimensions.

The two projections have now erased any contribution from a cell with label $`0`$ at either endpoint. Summing the projected probabilities over successful branches can consume at most the original rectangular mass. At least one third of success therefore has to fit inside $`4/100`$, giving

```math
\frac{p}{3}\le \frac4{100},
\qquad
p\le \frac{12}{100}.
```

A different protocol can change the branch-dependent output projections. The dimension argument and total mass constraint hold for each product branch and survive that choice. The [exact converse](../science/exact-cut-law.md) makes this argument for arbitrary separable operations.

## Build the attaining measurement

Use four matchings. A triple gives Bob's assigned label for each successive Alice label $`0,1,2`$.

| Matching | Cells used | Cell weight allocated |
|---|---|---:|
| $`(1,0,2)`$ | $`(0,1),(1,0),(2,2)`$ | $`1/100`$ each |
| $`(1,2,0)`$ | $`(0,1),(1,2),(2,0)`$ | $`1/100`$ each |
| $`(2,0,1)`$ | $`(0,2),(1,0),(2,1)`$ | $`1/100`$ each |
| $`(2,1,0)`$ | $`(0,2),(1,1),(2,0)`$ | $`1/100`$ each |

Each tail cell appears once and each cell crossing between label zero and a tail label appears twice. The total assigned mass therefore fits within every entry of $`P`$.

1. **Coherently filter to a matching.** On a matching cell $`(i,j)`$, assign squared filter amplitude $`(1/100)/P_{ij}`$ to this matching label. Read the matching label and retain coherence between its three cells. Use a failure label for the leftover squared amplitude.
2. **Measure the phase.** Conditioned on the matching, the endpoints and Charlie share three equally weighted cell labels. Charlie measures his retained label in the three-point Fourier basis. Its three possible outcomes determine phases on the endpoints.
3. **Apply the corrections.** Alice or Bob removes the Fourier phase. Bob reindexes his labels using the matching. The endpoints share $`\lvert\Phi_3\rangle=(\lvert00\rangle+\lvert11\rangle+\lvert22\rangle)/\sqrt3`$.

The first step selects each matching with probability $`3/100`$. Every phase outcome for that matching is accepted. Four matching labels give $`12/100`$ success and the remaining $`88/100`$ is recorded as failure.

This procedure uses the same probability for every selected cell within a matching because equal amplitudes produce the uniform Schmidt probabilities of the target. Reading the full cell label before the Fourier step would lose the coherence that produces entanglement.

## Generalize the calculation

For a target of rank $`k`$, choose any row subset $`S`$ and column subset $`T`$. The two complements use at most $`|S^{\mathsf c}|+|T^{\mathsf c}|`$ output dimensions. Set $`r=k-|S^{\mathsf c}|-|T^{\mathsf c}|`$. When $`r>0`$, the exact target leaves at least a fraction $`r/k`$ in the two projections. The most restrictive rectangle gives the upper bound.

To try a success probability $`p`$, send a total flow $`p`$ through the table, with capacities $`P_{ij}`$ on cells and $`p/k`$ at each row and column. A single size-$`k`$ matching uses $`k`$ distinct rows and columns, so these marginal capacities are natural for a mixture of such matchings. The flow cut for $`S,T`$ has capacity $`P(S,T)+(p/k)(|S^{\mathsf c}|+|T^{\mathsf c}|)`$. Requiring capacity at least $`p`$ recovers the quantum rectangle bound. A decomposition of an optimal flow into matchings provides the inputs to the three measurement steps. See the [flow and measurement proof](../science/attaining-instrument.md).

The [fidelity frontier](../science/fidelity-frontier.md) relaxes the accepted pair's fidelity for these same qutrit links. Unequal Schmidt weights within the four matchings give success probability $`0.36`$ at conditional fidelity $`25/27`$. At higher acceptance the optimum starts using the previously unused $`(0,0)`$ cell and the attaining measurement changes. All probabilities here count attempts from ready, calibrated links.

## Change the two spectra independently

Use left probabilities $`(0.7,0.1,0.1,0.1)`$ and right probabilities $`(0.4,0.4,0.1,0.1)`$. Group the larger probabilities on each side. The block masses, in strong–strong through weak–weak order, are $`(0.56,0.14,0.24,0.06)`$. If the strong output spaces are orthogonal in the target basis, their overlap parameter is $`c=0`$ and the four target weights before dividing by four are $`(0,1,2,1)`$.

At acceptance $`0.30`$ the joint weak block uses its full mass $`0.06`$. The two cross blocks receive the remaining $`0.24`$ in the ratio $`1:2`$. The resulting squared fidelity is

```math
F_*(0.30)=\frac{(\sqrt{0.08}+\sqrt{2(0.16)}+\sqrt{0.06})^2}{4(0.30)}
\approx 0.99641016.
```

The cross ratios in the proof are both $`\sqrt{0.08}`$, as is the limiting strong–strong ratio. The joint weak ratio is $`\sqrt{0.06}`$. The derivative of the optimized bracket as the strong projections begin to overlap is therefore negative. Concavity certifies the maximum at zero overlap. At acceptance one, all four masses are used and the optimal projections do overlap. The [general proof](../science/two-level-fidelity.md) explains why the same bound applies even if the endpoints adapt their operations before the helper measures.

## What if two accepted labels give different fidelities?

Use the three-by-four source in the [general frontier](../science/general-fidelity.md). First sum the last two columns. Their total is $`5/80`$, so exact rank-three success costs at least one third of each accepted trial there. The maximum exact acceptance is $`15/80`$.

Now accept $`64/80`$ of all attempts. Attenuate the first cell's amplitude by $`5/\sqrt{41}`$, changing its probability from $`41/80`$ to $`25/80`$. The remaining six occupied cells split into two disjoint matchings. The corrected Schmidt amplitudes are proportional to $`(5,3,1)`$ on the first and $`(4,2,3)`$ on the second. Sum the squared entries to find the two matching probabilities, $`35/80`$ and $`29/80`$. Both amplitude sums are nine, so the respective fidelities are $`81/(3\cdot35)`$ and $`81/(3\cdot29)`$.

Conditioning on acceptance changes the weights to $`35/64`$ and $`29/64`$. They give the mean $`27/32`$. An unweighted mean would overstate performance because the more faithful outcome is less frequent. Compare the [upper certificate](../science/general-fidelity.md) with the direct measurement in [the verifier](../verification/check_general.py).
