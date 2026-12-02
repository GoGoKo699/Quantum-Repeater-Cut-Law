# Exact rectangle cut law

Let $`P`$ be the probability table of a [pure helper state](model.md). For each $`S\subseteq[m]`$ and $`T\subseteq[n]`$, let $`r(S,T)=k-(m-|S|)-(n-|T|)`$. The maximum probability of heralding an exact rank-$`k`$ maximally entangled pair is

```math
\boxed{\displaystyle
p_k^*(P)=\min_{S,T:\,r(S,T)>0}\frac{k\,P(S,T)}{r(S,T)}.}
```

The optimum holds for separable success maps and is reached by a single helper measurement with local receiver corrections. The full rectangle gives $`p_k^*(P)\leq1`$. For $`k=1`$ it is the only contributing rectangle, and a rank-one target is a product state. The [attaining instrument](attaining-instrument.md) proves the lower bound, including for tables with zeros.

## Converse for separable operations

Represent the success map as a sum of product Kraus branches

```math
K_x=A_x\otimes B_x\otimes R_x,
\qquad \sum_x K_x^\dagger K_x\preceq I.
```

The order of factors here follows the register order $`A,B,R`$. Include the prescribed local output corrections and trace out auxiliary systems. Refining each product Kraus operator by local basis vectors of every discarded output gives product operators with endpoint outputs of dimension $`k`$ and a scalar helper output. In this refined representation, the exact success requirement reads

```math
\sum_x|\chi_x\rangle\langle\chi_x|
=p\,|\Phi_k\rangle\langle\Phi_k|,
\qquad |\chi_x\rangle=K_x|\Psi_P\rangle.
```

The right side has rank one, so every nonzero $`|\chi_x\rangle`$ is proportional to $`|\Phi_k\rangle`$. Write $`p_x=\|\chi_x\|^2`$. Trace nonincrease gives the same Kraus completeness inequality after refinement. Finite-dimensional separability gives a finite product Kraus decomposition, covering finite-round LOCC and any limits of these success maps.

Fix a rectangle with $`r>0`$ and let $`P_S,P_T`$ be the projectors onto its two coordinate spans. For branch $`x`$, let $`Q_{A,x}`$ project onto the orthogonal complement of $`A_x\operatorname{ran}(I-P_S)`$ in Alice's $`k`$-dimensional output. Define $`Q_{B,x}`$ from $`B_x,P_T`$ in the same way. Their ranks satisfy

```math
\operatorname{rank}Q_{A,x}\geq k-h,\qquad
\operatorname{rank}Q_{B,x}\geq k-g.
```

These projections discard all images of the corresponding omitted input subspaces. Consequently $`Q_{A,x}A_x=Q_{A,x}A_xP_S`$ and $`Q_{B,x}B_x=Q_{B,x}B_xP_T`$. On the ideal pair,

```math
\langle\Phi_k|Q_{A,x}\otimes Q_{B,x}|\Phi_k\rangle
=\frac{1}{k}\operatorname{Tr}\bigl(Q_{A,x}^{\mathsf T}Q_{B,x}\bigr)
\geq\frac{r}{k}.
```

Here the transpose uses the canonical basis of $`|\Phi_k\rangle`$. For projections $`Q,Q'`$, the trace of their product is at least $`\operatorname{rank}Q+\operatorname{rank}Q'-k`$, since $`\operatorname{Tr}(Q(I-Q'))\leq\operatorname{Tr}(I-Q')`$.

Apply the projections within each branch. Using the pullback identities and the fact that projections are contractions,

```math
\begin{aligned}
\frac{r}{k}p
&\leq \sum_x\| (Q_{A,x}\otimes Q_{B,x})K_x|\Psi_P\rangle\|^2\\
&\leq \sum_x\|K_x(P_S\otimes P_T\otimes I_R)|\Psi_P\rangle\|^2\\
&\leq \|(P_S\otimes P_T\otimes I_R)|\Psi_P\rangle\|^2
=P(S,T).
\end{aligned}
```

The output projections may depend on the branch. The input rectangle is fixed during the sum, which permits the use of Kraus completeness even when earlier messages or measurements determine $`A_x`$ and $`B_x`$. The same argument for arbitrary input subspaces gives upper bounds on any pure shared state. Diagonality of the receiver marginal supplies the matching construction that makes the coordinate cuts sufficient here.

## Independent links and rank dependence

For a probability vector $`a`$, use $`a^\downarrow`$ for its nonincreasing ordering and define $`A_h=\sum_{i=h+1}^m a^\downarrow_i`$. Define $`B_g`$ for $`b`$ in the same way. For a given $`h,g`$, the smallest rectangle product occurs on the two smallest-coordinate tails. Hence

```math
p_k^*(P)=\min_{h,g\geq0:\,h+g\lt k}\frac{k\,A_h B_g}{k-h-g}.
```

There are $`k(k+1)/2`$ candidate values after sorting the spectra. The terms with $`h=0`$ or $`g=0`$ recover the two single-link tail bounds for conversion to $`|\Phi_k\rangle`$. At $`k=2`$ these and the full rectangle exhaust the formula, yielding $`\min\{1,2(1-\max a_i),2(1-\max b_j)\}`$. The same rank-two formula applies to correlated tables with the two largest marginal probabilities in place of $`\max a_i,\max b_j`$.

A two-sided cut first becomes possible at $`k=3`$. For identical qutrit links $`a=b=(1-2\eta,\eta,\eta)`$ and $`0\lt \eta\leq1/3`$, we find

```math
p_3^*(P)=3\min\{\eta,4\eta^2\}.
```

The two-sided cut discards the leading Schmidt mode on each link, with weight $`4\eta^2`$ and $`r=1`$. At $`\eta=1/10`$, it gives $`p_3^*(P)=3/25`$, below the weakest-link upper bound $`3/10`$. Standard cyclic Bell swapping followed by optimal conditional bipartite concentration gives $`9/100`$. The [explicit measurement](attaining-instrument.md#qutrit-certificate) reaches $`3/25`$.

More generally consider identical rank-$`d`$ links, $`d\geq3`$, with spectrum $`(1-\epsilon,\epsilon/(d-1),\ldots,\epsilon/(d-1))`$ and $`0\lt \epsilon\leq(d-1)/d`$. At target rank $`d`$, each two-sided cut has unnormalized mass proportional to $`s t`$, where $`s,t\leq d-1`$ are its two tail sizes. The ratio $`st/(s+t-d)`$ decreases as either tail size increases with the other fixed on its allowed range. The best such rectangle therefore takes both complete tails. The formula reduces to

```math
p_d^*(P)=d\min\!\left\{\frac{\epsilon}{d-1},\frac{\epsilon^2}{d-2}\right\}.
```

Thus the exact rank-$`d`$ yield can scale quadratically in the total tail weight, even when each one-link concentration bound scales linearly.

## Endpoints of the formula

The yield is positive exactly when the graph of positive cells has a matching of size $`k`$. Such a matching supports a positive common edge weight in the [flow construction](attaining-instrument.md). Conversely, a positive feasible flow decomposes into such matchings. The yield equals one exactly when both largest marginal probabilities of $`P`$ are at most $`1/k`$. In this case the full table itself is a feasible flow of value one, and a value-one flow necessarily uses the full table.

The [fidelity frontier](fidelity-frontier.md) analyzes the fate of the same cuts when the accepted output may have a prescribed infidelity.
