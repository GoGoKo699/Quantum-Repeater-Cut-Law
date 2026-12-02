# Attaining instrument

The [cut law](exact-cut-law.md) reduces the design of a heralding measurement to a capacitated flow. The input is the known probability table $`P`$ and the helper basis from the [model](model.md). The output is a specification of one helper POVM and its local receiver corrections. For independent links, the helper basis is the product Schmidt basis of its two local registers.

## 1. Find a flow of value $`kq`$

For $`q\geq0`$, give each arc from the source to a left vertex capacity $`q`$, each arc from left vertex $`i`$ to right vertex $`j`$ capacity $`P_{ij}`$, and each arc from a right vertex to the sink capacity $`q`$. A flow of value $`kq`$ induces the table $`X`$ with

```math
0\leq X_{ij}\leq P_{ij},\qquad
\sum_jX_{ij}\leq q,\qquad
\sum_iX_{ij}\leq q,\qquad
\sum_{i,j}X_{ij}=kq.
```

For a source–sink cut, choose $`S`$ as the left vertices on the source side and $`T`$ as the right vertices on the sink side. Its capacity is $`(m-|S|+n-|T|)q+P(S,T)`$. The max-flow/min-cut theorem says that a flow of value $`kq`$ exists exactly when these capacities all reach $`kq`$. A cut with $`r(S,T)>0`$ therefore imposes $`q\leq P(S,T)/r(S,T)`$.

For the optimum, choose $`q=p_k^*(P)/k`$. Equivalently, use the linear constraints above to maximize $`q`$. This formulation constructs an optimal flow in polynomial time in the explicit table size and the bit length of rational input entries. For product tables the [sorted-tail formula](exact-cut-law.md#independent-links-and-rank-dependence) also gives $`q`$ directly. When $`q=0`$, a failure-only instrument attains the optimum.

## 2. Decompose the flow into size-$`k`$ matchings

Assume $`q>0`$. The matrix $`Y=X/q`$ has row and column sums at most one and total mass $`k`$. To decompose it, add $`n-k`$ dummy rows and $`m-k`$ dummy columns. Fill the upper-right block so the original row deficits are met and each dummy column sums to one. Fill the lower-left block so the original column deficits are met and each dummy row sums to one. The two deficit totals are $`m-k`$ and $`n-k`$, respectively, so each block can be filled by distributing nonnegative mass. Keep the dummy-to-dummy block zero.

The result is a square doubly stochastic matrix of order $`m+n-k`$. Apply the Birkhoff–von Neumann decomposition. Every positive-weight permutation uses exactly $`m-k`$ original rows for dummy columns and $`n-k`$ original columns for dummy rows. Its restriction to the original block is a matching of size $`k`$. Thus

```math
X=\sum_M c_M\,\mathbf{1}_M,
\qquad c_M\geq0,\qquad\sum_M c_M=q.
```

Here $`\mathbf{1}_M`$ has a one at each cell of $`M`$, with at most one such cell in any row or column. At each iteration of the usual constructive Birkhoff decomposition, subtract the smallest residual weight along a supported permutation. At least one entry disappears from the support, so at most $`(m+n-k)^2`$ positive-weight matchings are needed. The matching graph and the cut graph have vertices for basis labels, so their edges represent table entries available to one helper measurement.

## 3. Measure the helper and broadcast the corrections

Order the cells of every matching as $`(i_t,j_t)`$ for $`0\leq t\lt k`$ and put $`\omega=e^{2\pi\mathrm{i}/k}`$. For $`0\leq\ell\lt k`$, form the helper effect $`E_{M,\ell}=|e_{M,\ell}\rangle\langle e_{M,\ell}|`$ with

```math
|e_{M,\ell}\rangle
=\sqrt{\frac{c_M}{k}}
\sum_{t=0}^{k-1}\frac{\omega^{-\ell t}}{\sqrt{P_{i_t j_t}}}\,|z_{i_t j_t}\rangle.
```

Each cell of a positive-weight matching has positive $`P_{ij}`$. Fourier orthogonality makes the success effects sum to a diagonal operator,

```math
\sum_{M,\ell} E_{M,\ell}
=\sum_{i,j:P_{ij}>0}\frac{X_{ij}}{P_{ij}}\,|z_{ij}\rangle\langle z_{ij}|\preceq I_R.
```

The remaining effect is failure. The same POVM can be implemented by a diagonal filter with outcomes $`M`$ and failure, followed on outcome $`M`$ by a $`k`$-point Fourier-basis measurement on its matching subspace. The filter's Kraus operator for $`M`$ multiplies $`|z_{ij}\rangle`$ by $`\sqrt{c_M/P_{ij}}`$ on its matching cells and vanishes elsewhere. Its squared coefficients sum over $`M`$ to $`X_{ij}/P_{ij}`$, leaving an admissible failure operator. Both steps take place at the helper, with no intervening receiver action.

A success outcome $`(M,\ell)`$ gives the unnormalized receiver vector

```math
(\langle e_{M,\ell}|_R)|\Psi_P\rangle
=\sqrt{\frac{c_M}{k}}\sum_{t=0}^{k-1}\omega^{\ell t}|i_t\rangle_A|j_t\rangle_B.
```

Its squared norm is $`c_M`$. The helper announces the matching and phase labels. The receivers map their distinct local labels to $`t`$ and one removes the phases. The normalized output is $`|\Phi_k\rangle`$ and the total success probability is $`\sum_M k c_M=kq`$. A shared description of the measurement makes the broadcast length at most $`\lceil\log_2(1+k(m+n-k)^2)\rceil`$ bits, counting failure as one label.

## Qutrit certificate

For $`a=b=(4/5,1/10,1/10)`$ use labels $`0,1,2`$. Choose four full matchings, each with weight $`c_M=1/100`$ per edge. In the second column, $`\pi(i)`$ gives the matched column for row $`i`$.

| Matching | $`(\pi(0),\pi(1),\pi(2))`$ | Cell with two tail indices |
| --- | --- | --- |
| 1 | $`(2,1,0)`$ | $`(1,1)`$ |
| 2 | $`(1,2,0)`$ | $`(1,2)`$ |
| 3 | $`(2,0,1)`$ | $`(2,1)`$ |
| 4 | $`(1,0,2)`$ | $`(2,2)`$ |

Each tail–tail cell is used once, consuming its full probability $`1/100`$. Each cell with one leading and one tail index appears twice, consuming $`2/100`$ of its $`8/100`$ capacity. The leading–leading cell is unused. Each matching produces three Fourier outcomes, giving twelve outcomes of probability $`1/100`$ each and a total yield of $`3/25`$.

Cyclic Bell swapping groups receiver cells by $`j-i\bmod3`$. Every shift group contains at least one tail–tail cell, so the smallest cell probability in each group is $`1/100`$. The unnormalized squared Schmidt coefficients in a particular Fourier outcome are those cell probabilities divided by three. Exact bipartite concentration to $`|\Phi_3\rangle`$ succeeds with unconditional probability three times their minimum. Summing over the nine outcomes gives $`9/100`$. In each branch the matching filter that attenuates larger Schmidt amplitudes to the minimum attains the conditional concentration bound.

The [fidelity frontier](fidelity-frontier.md) reuses the four matchings with unequal within-matching amplitudes when approximate accepted states are allowed.
