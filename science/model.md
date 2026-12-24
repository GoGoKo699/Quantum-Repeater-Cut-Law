# Model and resources

## Two pure links at one repeater

Alice and the repeater share one pure state of Schmidt rank $`m`$. The repeater and Bob share one independent pure state of Schmidt rank $`n`$. Use the Schmidt bases on all four registers, and write the input as

```math
\begin{aligned}
|\psi_a\rangle_{A R_A}&=\sum_{i=1}^m \sqrt{a_i}\,|i\rangle_A|i\rangle_{R_A},\\
|\psi_b\rangle_{B R_B}&=\sum_{j=1}^n \sqrt{b_j}\,|j\rangle_B|j\rangle_{R_B}.
\end{aligned}
```

The entries of $`a`$ and $`b`$ are probabilities, with $`\sum_i a_i=\sum_j b_j=1`$. The repeater holds both registers $`R_A,R_B`$ and can measure them jointly. No quantum system travels between the three laboratories during the protocol.

The receiver marginal is diagonal in the product Schmidt basis. Its probability table is $`P_{ij}=a_i b_j`$. The label of the basis vector $`|i,j\rangle_{R_A R_B}`$ identifies the two receiver indices coherently.

## Correlated probability tables

The [exact cut law](exact-cut-law.md) and the [fidelity theorem](general-fidelity.md) hold for a general pure shared state whose receiver marginal is diagonal in some product basis. Write

```math
|\Psi_P\rangle_{ABR}
=\sum_{i,j:P_{ij}>0}\sqrt{P_{ij}}\,|i\rangle_A|j\rangle_B|z_{ij}\rangle_R,
\qquad P_{ij}\geq0,\quad\sum_{i,j}P_{ij}=1.
```

The helper vectors $`|z_{ij}\rangle`$ on the support of $`P`$ are orthonormal. This follows by taking the partial trace over $`R`$ in the product basis and using diagonality. The table can have zeros, unequal dimensions or correlations. We assume the table and relevant bases are known. Unsupported basis labels can be dropped locally, or left in the table with zero probabilities.

The helper must have coherent access to the purifying register. A preparation that samples $`(i,j)`$ and distributes a classical record of the draw is separable across the laboratories. The pure state above retains the relative amplitudes that the [attaining instrument](attaining-instrument.md) uses to create receiver entanglement.

## Exact heralded outcome

Fix an integer $`1\leq k\leq\min(m,n)`$. Each success branch must prepare the designated output registers in the same canonical state

```math
|\Phi_k\rangle=\frac{1}{\sqrt{k}}\sum_{t=0}^{k-1}|t\rangle|t\rangle.
```

The public outcome may specify local relabelings and phases. Include the prescribed corrections before testing success. When the success flag is read and the rest of the transcript is discarded, the unnormalized receiver state is $`p|\Phi_k\rangle\langle\Phi_k|`$. The number $`p`$ is the probability per supplied input. Each failure consumes that input. The exact output can therefore serve as the entanglement resource for teleportation of a $`k`$-dimensional system, including one correlated with a reference.

The protocol may use local ancillas, measurements and unlimited classical communication. In particular, the receivers can act before the helper or exchange arbitrarily many messages. The converse also allows a larger mathematical class in which the success map has product Kraus operators across $`A:R:B`$. This class contains every success map implementable by local operations and classical communication (LOCC). The attaining protocol uses one helper measurement, one broadcast and local receiver corrections.

## Rectangle weights

For receiver index sets $`S\subseteq[m]`$ and $`T\subseteq[n]`$, define

```math
P(S,T)=\sum_{i\in S,j\in T}P_{ij},\qquad
h=m-|S|,\qquad g=n-|T|,\qquad r=k-h-g.
```

Only rectangles with $`r>0`$ constrain the exact yield. For independent links, $`P(S,T)=a(S)b(T)`$. This factorization lets us search only the rectangles formed by the smallest Schmidt probabilities on each side.

## Conditional fidelity

For fixed $`0\lt p\le1`$, let $`\sigma`$ be the corrected unnormalized receiver output obtained by summing all accepted branches, with $`\mathrm{Tr}(\sigma)=p`$. The [general frontier](general-fidelity.md) optimizes $`\langle\Phi_k|\sigma|\Phi_k\rangle/p`$ in the same model. This scores the average over accepted labels and retains every failure in the acceptance budget.

Continue to the [converse and cut formula](exact-cut-law.md), the [measurement construction](attaining-instrument.md), or the [general fidelity frontier](general-fidelity.md). The [project README](../README.md) summarizes the result.
