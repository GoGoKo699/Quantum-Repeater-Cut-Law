# Joint fluctuations of competing network cuts

The [one-helper theorem](exact-cut-law.md) controls a single supplied source. Here several repeaters may cooperate. The network is a fixed finite undirected graph with terminals s and t. Edge e supplies n independent copies of a known pure bipartite state with positive Schmidt probabilities $`p_e`$ on its finite support. Different edges are independent. Laboratories may perform local quantum operations and communicate classically without limit. There is no other shared resource.

Let $`P_n(B)`$ denote optimal success probability for **exactly** B Bell pairs on accepted branches. Let $`F_n(B)`$ be optimal unconditional squared fidelity to B Bell pairs, allowing imperfect delivery. Discard other outputs after local corrections. Write

```math
H_e=\mathbb E[-\log_2 p_e(X_e)],\qquad
V_e=\mathrm{Var}[-\log_2 p_e(X_e)],\qquad X_e\sim p_e .
```

Minimize the sum of H over edges of an s–t cut. Call the minimum C and the set of minimizing cuts A. Use one independent centered normal $`G_e`$ of variance $`V_e`$ per edge, taking zero for zero variance. Define

```math
Z=\min_{a\in A}\sum_{e\in a}G_e .
```

For nonnegative integral $`B_n=nC+x\sqrt n+o(\sqrt n)`$ at any continuity point x of Z, both optima tend to $`\Pr(Z\ge x)`$. In particular, to guarantee a fixed success strictly between zero and one, use the corresponding upper-tail quantile when the tail crosses that level strictly and continuously. This follows by bracketing x and monotonicity in B.

## A finite sandwich

Project each edge into its Schmidt count type. The resulting rank $`D_e`$ is the multinomial number of words of that type and the conditioned state is maximally entangled. The joint type has the law of independent empirical counts. Define

```math
R=\min_{a}\sum_{e\in a}\log_2 D_e,\quad
J=\prod_e(n+1)^{|\mathrm{supp}(p_e)|}.
```

The minimum here runs over **all** terminal cuts. With E the number of edges and any positive margin u,

```math
\Pr(R\ge B+E)\le P_n(B)\le F_n(B)
\le \left(\sqrt{\Pr(R\ge B-u)}+\sqrt{J\,2^{-u}}\right)^2.
```

For the lower bound each edge can deterministically give $`\lfloor\log_2 D_e\rfloor`$ Bell pairs. For example, measure one half with uniformly weighted projectors onto equal-sized subsets of the Schmidt basis of the desired power-of-two size. Each coordinate belongs to the same number of subsets, so a single normalization gives completeness. Communicate the subset and relabel locally. Integer max flow with these capacities gives at least R−E paths counted with multiplicity. Opposing flows cancel, and Bell swaps along the decomposed paths complete the protocol. Exact success contributes its probability to unconditional fidelity even with arbitrary output on failure.

## Coherence across types does not evade the upper bound

Do **not** assume an optimal scheme reads the types. Expand its pure input into orthogonal normalized type vectors with amplitudes the square roots of the type probabilities. There are at most J terms. Refine the operation into product Kraus maps including local ancillary preparations, classical leaves and traces of discarded outputs. The sum of squared output norms is the input squared norm.

For each type with $`R\lt B-u`$, choose its own failing cut. On that type the input Schmidt rank across this cut is the product of the crossing ranks, below $`2^{B-u}`$. Every leaf preserves that upper bound. A coefficient matrix M of rank r has squared overlap with the normalized rank-K Bell vector at most $`r\|M\|_F^2/K`$ by the singular value sum bound. Here $`K=2^B`$. Stack the resulting Bell amplitudes across leaves. For the unit type vector this stack has norm at most $`2^{-u/2}`$, regardless of which cut failed.

For the entire bad component the triangle and Cauchy–Schwarz inequalities give at most $`\sqrt{J\,2^{-u}}`$. The good component as one coherent vector contributes at most its norm by channel completeness and projection. Adding the two bounds before squaring proves the upper bound even for separable channels. This argument also applies to limits of protocols in finite dimension.

## From random ranks to the limit

For an edge type with probability w, each string in that type has the same surprisal S, the sum of the n individual surprisals. Thus $`\log_2 D_e=S+\log_2 w`$. Each type with w below $`(n+1)^{-|\mathrm{supp}(p_e)|-2}`$ contributes at most this much probability. Summing over types makes the logarithmic correction $`O(\log n)`$ with probability tending to one. Jointly on the fixed graph, the centered ranks divided by √n therefore have independent Gaussian limits by the central limit theorem. Nonminimum entropy cuts have linear slack. The minimum of finitely many linear forms is continuous. Taking $`u=\log_2 J+2\log_2(n+1)`$ now proves the claim.

## Which noise counts twice?

With two identical nonuniform links in series the tail is the square of one Gaussian tail. In a triangle with the same direct link in parallel with that two-edge path, the two equal cuts each contain the direct link. For three identical fluctuating links their correlation is one half. At x=0 the probability is one third, since the two half-space normals meet at angle π/3 in isotropic Gaussian coordinates. Treating the cuts as independent would give one quarter. In general the covariance is the sum of variances on their intersection.

A flat bottleneck can create an atom. One perfectly entangled qubit pair per copy transmits n pairs exactly, whereas n+1 pairs have zero exact success and unconditional fidelity one half. Both sequences have x=0, so a continuity qualification matters.

## Sources and verification

[Bennett, Bernstein, Popescu and Schumacher](https://arxiv.org/abs/quant-ph/9511030) supply Schmidt projection. [Perseguers et al.](https://arxiv.org/abs/0708.1025) study routing and conversion with pure links. The joint converse here combines type-specific failing cuts before taking a Gaussian limit. This is an operational Bell delivery problem, distinct from the tensor contraction rank question in [Cui et al.](https://arxiv.org/abs/1508.04644).

Run `python3 verification/check_network_fluctuations.py` from the repository root with Python 3.10 or later. It compares enumeration of three edge types with the squared conditional tail given the shared edge. Independent cut resampling disagrees. Successful completion prints PASS. These are finite diagnostics for the [derivation](network-fluctuations.md).

[Check script](../verification/check_network_fluctuations.py) · [Science map](README.md) · [Overview](../README.md)
