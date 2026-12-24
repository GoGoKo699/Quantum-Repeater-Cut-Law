# Optimal fidelity at a prescribed acceptance probability

A helper holds a purification of a known endpoint state diagonal in a product basis. The [model](model.md) allows any rectangular probability table $`P`$, including correlations and zeros. Two independent pure links give the special case $`P_{ij}=a_i b_j`$. Fix the target rank $`1\le k\le\min(m,n)`$ and an acceptance probability $`0\lt p\le1`$ per supplied copy. Score the corrected state conditioned on acceptance by its **squared fidelity** with $`|\Phi_k\rangle`$. This averages over accepted labels in proportion to their probabilities. A minimum fidelity on each label would be a different task.

## Two tables determine the optimum

* Choose accepted masses $`0\le x_{ij}\le P_{ij}`$ totaling $`p`$.
* Choose a nonnegative table $`t`$ totaling $`k`$, with each row and column sum at most one. These are exactly the [mixtures of size-k matchings](attaining-instrument.md).

Write $`e=(i,j)`$ for a cell. The optimum is

```math
\begin{aligned}
 H&=\max_{x,t}\sum_e\sqrt{x_e t_e},\\
 F_*(p)&=\frac{H^2}{kp}.
\end{aligned}
```

One helper measurement, one broadcast and local endpoint corrections attain this value. The upper bound allows **all separable success maps** across the three laboratories, including adaptive local operations with classical communication. In particular, letting the endpoints act first cannot improve the frontier for these sources.

The expression measures how closely the normalized accepted table $`x/p`$ can resemble a table $`t/k`$ with both marginal probabilities capped at $`1/k`$. For numerical optimization one may maximize the sum of nonnegative variables $`u_e`$ under $`u_e^2\le x_e t_e`$ and the linear constraints above. This is a second-order cone program on the explicit table. The mathematical optimum assumes exact calibration and ideal operations.

Cauchy–Schwarz gives fidelity one precisely when $`x=pt/k`$ is feasible. This is the flow feasibility test for the [exact cut law](exact-cut-law.md). For two groups of equal probabilities on each link and $`k=m=n`$, average both tables within the groups. Joint concavity preserves optimality. The four block totals of $`t`$ have the prescribed row and column totals, so one overlap parameter suffices, recovering the [two-level formula](two-level-fidelity.md).

## Build the measurement

At an optimum, every cell with $`x_e\gt0`$ has $`t_e\gt0`$. Otherwise mixing a fraction $`\delta`$ of the uniform feasible table $`t^{\mathrm{unif}}_{ij}=k/(mn)`$ into $`t`$ gains a positive constant times $`\sqrt{\delta}`$ at such a cell, while all old terms retain at least a fraction $`\sqrt{1-\delta}`$ of their value.

Decompose $`t=\sum_M q_M\mathbf{1}_M`$ into size-$`k`$ matchings with probabilities $`q_M`$. Set $`a_e=\sqrt{x_e/t_e}`$ where $`t_e\gt0`$, zero elsewhere. Here $`a_e`$ is a filter parameter indexed by a cell, distinct from the link probabilities $`a_i`$. On the helper basis vector for a supported cell $`e`$, the filter for matching $`M`$ has diagonal amplitude

```math
 \mathbf{1}_M(e)\sqrt{q_M}\,a_e/\sqrt{P_e}.
```

The squared amplitudes sum over matchings to $`x_e/P_e\le1`$. The remaining effect heralds failure. Unsupported cells have zero amplitude and need no physical input mode. Follow the filter by a Fourier measurement on the matching, padding missing directions locally with zeros. The helper broadcasts the matching and the Fourier label. The receivers relabel the matched directions and remove the Fourier phase. Each of the $`k`$ labels for matching $`M`$ gives the unnormalized vector with coefficients $`\sqrt{q_M/k}\,a_e`$ on its matched diagonal. The total acceptance equals $`\sum_e x_e=p`$. The [matching decomposition](attaining-instrument.md) uses at most $`(m+n-k)^2`$ matchings, so at most $`1+k(m+n-k)^2`$ labels suffice including failure.

Write $`F`$ for the conditional squared fidelity delivered by this protocol. Each label contributes its unnormalized squared overlap. Summing the $`k`$ labels of each matching and using Jensen's inequality gives

```math
\begin{aligned}
 kpF&=\sum_M q_M\left(\sum_{e\in M}a_e\right)^2\\
 &\ge\left(\sum_e t_e a_e\right)^2=H^2.
\end{aligned}
```

The converse forces equality. The individual normalized fidelities may still differ.

## Why adaptive operations cannot improve it

The obstacle is that an endpoint operation can move weight into a single output cell. For example, both endpoints can discard their inputs and always prepare their first basis state. Even a uniform source table then yields unit weight in one cell. A direct cellwise comparison to $`P`$ would fail. We first obtain simultaneous bounds on nested rectangles and then show that those are exactly the bounds needed for the objective.

### A choice of weights

For a strictly positive array $`r`$, put

```math
\begin{aligned}
 A(r)&=\max_x\sum_e x_e/r_e,\\
 B(r)&=\max_t\sum_e t_e r_e.
\end{aligned}
```

The domains are the two feasible sets above. The scalar identity $`2\sqrt{xt}=\inf_{r\gt0}(x/r+tr)`$ holds even when either nonnegative argument vanishes. [Sion’s minimax theorem, corollary following Theorem 3.4](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf) gives

```math
 2H=\inf_{r\gt0}\bigl[A(r)+B(r)\bigr].
```

Indeed the feasible pair set is compact and convex. For any fixed pair, summing the scalar identity uses one independent positive weight per cell. The function $`\sum_e(x_e/r_e+t_e r_e)`$ is continuous, affine in the pair and convex in the positive array. Only the pair set needs compactness. Using an infimum avoids any assumption that optimal weights stay strictly positive at boundary data.

For fixed $`r`$, the linear programming dual for the row caps, column caps and total mass of $`t`$ supplies potentials

```math
\begin{aligned}
 \alpha_i,\beta_j&\ge0,\quad \gamma\in\mathbb{R},\\
 R_{ij}&=\alpha_i+\beta_j+\gamma\ge r_{ij},\\
 B(r)&=\sum_i\alpha_i+\sum_j\beta_j+k\gamma.
\end{aligned}
```

Every feasible $`t`$ obeys $`\sum_e t_e R_e\le B(r)`$ by the row and column bounds. Since $`R\ge r`$, it follows that $`B(R)=B(r)`$ and $`A(R)\le A(r)`$. Order the rows by decreasing $`\alpha`$ and columns by decreasing $`\beta`$, moving the entries of $`P`$ with their labels. This order depends on the test weights and is common to all branches.

### Output bases and rectangle bounds

Refine a separable success map into product Kraus branches as in the [exact converse](exact-cut-law.md). Write $`z_\ell`$ for the unnormalized corrected endpoint vector in branch $`\ell`$. We can use local outputs of dimension $`k`$ by tracing work registers and refining their basis outcomes. In each branch choose an orthonormal basis at Alice so the first $`h`$ basis vectors contain in their span the images of her first $`h`$ input directions, for every $`h\le k`$. Construct it in order, adding the next image's orthogonal component when nonzero, or an arbitrary unused direction otherwise. Make the corresponding choice at Bob. Pad the coefficient arrays with zeros to size $`m\times n`$.

Let $`X_e=\sum_\ell |z_{\ell,e}|^2`$ in these bases. Then $`\sum_e X_e=p`$, and for all prefix lengths $`h,g`$,

```math
 \sum_{i\gt h,\ j\gt g}X_{ij}
 \ \le\ \sum_{i\gt h,\ j\gt g}P_{ij}.
```

In each branch project off both output prefixes. The surviving vector is unchanged if the input is restricted first to the indicated rectangle. Drop the final projections to increase or preserve the squared norms, then sum using Kraus completeness on that single restricted input. For a prefix of length at least $`k`$ the left side is zero. This argument includes empty prefixes.

### Pay only for the largest reciprocal weights

For any real threshold $`\mu`$, define $`W_{ij}=(1/R_{ij}-\mu)_+`$. Here $`y_+=\max(y,0)`$. These weights increase weakly down and to the right. Each adjacent mixed difference is nonnegative,

```math
 W_{ij}-W_{i-1,j}-W_{i,j-1}+W_{i-1,j-1}\ge0,
```

where missing boundary entries are zero. For interior cells this follows from convexity of $`s\mapsto(1/s-\mu)_+`$ for positive $`s`$. Each step down or right subtracts a fixed nonnegative increment from the additive argument, and subtracting one increment increases the gain from subtracting the other. The boundary cases use monotonicity and nonnegativity. Summing the differences recovers $`W`$ as a nonnegative combination of the rectangle indicators above. Consequently,

```math
\begin{aligned}
 \sum_e X_e/R_e
 &\le \mu p+\sum_e X_e W_e\\
 &\le \mu p+\sum_e P_e W_e.
\end{aligned}
```

The minimum of the right side over thresholds is exactly $`A(R)`$. Allocate $`p`$ units of mass to the largest reciprocals first, up to each capacity $`P_e`$, choosing the last used reciprocal as threshold and splitting ties as needed.

### Sum the overlaps

In the two branch bases the squared coefficients of the target, multiplied by $`k`$, form a feasible $`t^\ell`$. Both target marginals are maximally mixed on the first $`k`$ directions. The output and target must be expressed in the same two branch bases. With $`D_\ell=\sum_e |z_{\ell,e}|^2/R_e`$, weighted Cauchy–Schwarz gives

```math
 k|\langle\Phi_k|z_\ell\rangle|^2
 \le D_\ell\sum_e R_e t^\ell_e.
```

The second factor is at most $`B(R)`$. Summing the first factors gives at most $`A(R)`$. Thus for every positive $`r`$ the achieved conditional fidelity satisfies

```math
\begin{aligned}
 kpF&\le A(R)B(R)\le A(r)B(r),\\
 2\sqrt{kpF}&\le A(r)+B(r).
\end{aligned}
```

The second line uses the arithmetic–geometric mean inequality. Taking the infimum finishes the proof.

## A rectangular source with unequal accepted fidelities

Take $`k=3`$ and

```math
 P=\frac{1}{80}\begin{pmatrix}41&16&0&0\\0&9&0&4\\9&0&1&0\end{pmatrix}.
```

The exact yield is $`3/16`$. Removing the first two columns leaves mass $`5/80`$. Matching the rows to columns $`(1,2,3)`$ with weight $`1/80`$ per edge and to $`(2,4,1)`$ with weight $`4/80`$ per edge saturates the resulting cut.

At $`p=4/5`$, reduce only the first cell from $`41/80`$ to $`25/80`$ and mix those same two matchings equally for $`t`$. A certificate is

```math
 R=\begin{pmatrix}5&4&3&3\\4&3&2&2\\3&2&1&1\end{pmatrix}.
```

Here $`R_{ij}=1+\alpha_i+\beta_j`$ with $`\alpha=(2,1,0)`$ and $`\beta=(2,1,0,0)`$. Both matchings use the first two columns, so $`B(R)=9`$. Discarding mass only from the largest entry of $`R`$ gives $`A(R)=9/40`$. Their product bounds $`kpF`$ by $`81/40`$. The helper attenuates the first amplitude by $`5/\sqrt{41}`$ and uses the two Fourier triples. The resulting normalized branch fidelities are $`27/35`$ and $`27/29`$, weighted on acceptance by $`35/64`$ and $`29/64`$. Their mean is **$`27/32`$**, attaining the certificate.

See the [finite checks](../verification/README.md) and [prior work](../references/RELATED_WORK.md).
