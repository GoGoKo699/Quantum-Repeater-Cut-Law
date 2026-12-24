# Fidelity frontier for unequal two-level links

Two links can give their largest Schmidt probabilities to different numbers of modes. Their optimal acceptance–fidelity tradeoff still reduces to four masses. One helper measurement attains the optimum, including deterministic delivery, and the converse allows all separable operations across the two endpoints and the helper.

The [general frontier](general-fidelity.md) covers arbitrary link spectra and correlations. The direct argument here exploits uniformity within groups to reduce the number of variables.

## Source and optimum

Use one ready, calibrated copy of each independent pure link in dimension $`d\geq 2`$. On the left, $`r`$ strong modes each have Schmidt probability $`(1-u)/r`$, and the other modes each have probability $`u/(d-r)`$. On the right the corresponding quantities are $`s`$ and $`v`$. Assume $`1\leq r,s\leq d-1`$ and order each link by its per-mode probabilities, so $`0\leq u\leq(d-r)/d`$ and $`0\leq v\leq(d-s)/d`$. The upper limits permit flat spectra and the lower limits allow absent weak modes. The Schmidt bases, group ranks and probabilities are known. The two probabilities and the two ranks may differ across the links.

Label each strong group by $`0`$ and weak group by $`1`$. The input masses over blocks $`00,01,10,11`$ are

```math
w=((1-u)(1-v),\ (1-u)v,\ u(1-v),\ uv).
```

Within each block the input probabilities are uniform. For a pair of output projections of ranks $`r,s`$, write $`c`$ for the trace overlap of the projections in the target basis, transposing one of them. The squared projection norms of $`|\Phi_d\rangle`$ onto the four blocks are $`t_i(c)/d`$, where

```math
t(c)=(c,\ r-c,\ s-c,\ d-r-s+c),
\qquad c_- = \max(0,r+s-d),\quad c_+ = \min(r,s).
```

Both bounds on the overlap are attained by coordinate projections. Independent rotations between coordinates lying in both projections and coordinates lying in neither fill the interval $`[c_-,c_+]`$.

At a fixed success probability $`0\lt p\leq 1`$, the maximum conditional squared fidelity with $`|\Phi_d\rangle`$ after announced corrections is

```math
F_*(p)=\frac{1}{dp}
\max_{\substack{c_-\leq c\leq c_+\\0\leq x_i\leq w_i,\ \sum_i x_i=p}}
\left(\sum_i\sqrt{x_i t_i(c)}\right)^2.
```

For positive target weights and $`p\lt 1`$, choose the level $`\lambda`$ with $`\sum_i\min(w_i,\lambda t_i(c))=p`$, then use $`x_i=\min(w_i,\lambda t_i(c))`$. This follows by equating the derivatives on the unsaturated blocks. The remaining maximization of the bracket is one-dimensional and concave. At $`p=1`$ the masses are $`x=w`$. At an endpoint where some target weights vanish, first assign mass to positive-weight blocks. Any excess mass may go into the zero-weight blocks up to their caps when evaluating this endpoint.

Equality $`F_*(p)=1`$ holds exactly when $`x_i=p t_i(c)/d`$ is feasible for some $`c`$. This uses Cauchy–Schwarz and agrees with the [exact rectangle-cut law](exact-cut-law.md), which also evaluates the end of the exact plateau. The largest fidelity is well defined even if several values of $`c`$ attain it. Swapping the two links exchanges the $`01`$ and $`10`$ blocks and preserves the formula.

## Converse from three cuts

Refine the accepted separable operation into product Kraus branches, with traced work registers refined into local basis outcomes. This gives unnormalized endpoint vectors $`z_\ell`$ of total squared norm $`p`$. Output dimensions larger than $`d`$ may first be compressed locally by channels that act identically on the target subspaces and replace orthogonal support by fixed states. Fidelity to the target cannot decrease under such a compression.

For each branch choose rank-$`r`$ and rank-$`s`$ output projections containing the images of the input strong groups under the branch's endpoint maps. The complementary projections erase the strong input components. Let $`X_{\ell,i}`$ be the squared norms of the projected vector in the four blocks, and set $`X_i=\sum_\ell X_{\ell,i}`$. The successful Kraus sum is bounded by identity. Applying it to the source component in both weak groups, or to the source component in just one weak group, gives

```math
\sum_i X_i=p,\qquad
X_{11}\leq uv,\qquad
X_{10}+X_{11}\leq u,\qquad
X_{01}+X_{11}\leq v.
```

These inequalities retain the branch-dependent output projections. For example, the joint weak output is obtained by applying the successful branch map to the input restricted to both weak groups and then projecting. Dropping the final projection can only increase each squared norm. The sum of the larger norms is at most the squared norm $`uv`$ of that restricted input. For a single weak group, sum over the two mutually orthogonal outcomes of the other endpoint before bounding the norm. The inequalities allow general aggregate block masses, including masses above an individual block's original input weight.

### Ratios at the maximizing overlap

Write $`G(c)=\max_x\sum_i\sqrt{x_i t_i(c)}`$ for the maximum using the original caps $`w`$. Each geometric mean in this expression is jointly concave in $`x,c`$. Mixing feasible optimizers at two values of $`c`$ proves concavity of $`G`$. At interior $`c`$ the optimizing allocation is unique. For its ratios $`R_i=\sqrt{x_i/t_i(c)}`$, the derivative is

```math
2G'(c)=R_{00}+R_{11}-R_{01}-R_{10}.
```

For $`p\lt1`$, the ratios equal $`\sqrt{w_i/t_i(c)}`$ clipped at $`\sqrt{\lambda}`$. At $`p=1`$ use the original ratios. Define

```math
c_0=\max\bigl(c_-,\ s-(1-v)(d-r),\ r-(1-u)(d-s)\bigr).
```

For $`c\geq c_0`$, the original joint-tail ratio is at most each cross ratio. The inequalities remain after clipping. A maximum can be chosen at or above $`c_0`$. If $`c_0\gt c_-`$ and the first tail threshold controls, then $`R_{11}=R_{10}`$ at $`c_0`$, and $`R_{00}\geq R_{01}`$ there because $`s\leq d(1-v)`$. If the second threshold controls, exchange the endpoints. Thus the derivative at this threshold is nonnegative. The per-mode ordering places both thresholds below $`c_+`$. Concavity completes the argument. When the lower endpoint controls, the whole interval already has the required tail order.

Let $`c_*`$ be a maximizing overlap chosen this way. At an interior maximum, stationarity and the tail order give

```math
R_{00}\geq \max(R_{01},R_{10}),\qquad
R_{11}\leq \min(R_{01},R_{10}),\qquad
R_{00}+R_{11}=R_{01}+R_{10}.
```

First take full-rank links. At an endpoint maximum, an optimal allocation assigns zero mass to each zero-target block. A positive mass there would yield a square-root gain under an inward change of $`c`$, exceeding the linear loss from blocks whose target weights are positive. For $`p=1`$ every input block is populated, so the maximum is interior. For $`p\lt 1`$, the caps of positive-target blocks at an endpoint maximum already cover $`p`$. The levels $`\lambda`$ approached from the interior are at least $`p/d`$ and are bounded above by the largest $`w_i/t_i(c)`$ among these blocks. Take any subsequential limit of the ratios, including a ratio of $`\sqrt{\lambda}`$ for a block whose target weight tends to zero. This definition supplies $`x_i=R_i^2 t_i(c_*)`$ on every block. The one-sided derivative is given by the same signed combination of limiting ratios. Indeed, the geometric-mean maximum is continuous there, and the interior derivative is monotone by concavity.

At a lower endpoint maximum, $`c_-=0`$ and $`t_{00}=0`$. If $`r+s\geq d`$, positive weak masses give $`c_0\gt c_-`$. The limiting $`R_{00}=\sqrt{\lambda}`$ is a largest ratio. The one-sided derivative gives $`R_{00}+R_{11}\leq R_{01}+R_{10}`$. At an upper endpoint maximum, a cross block has zero target weight, so its limiting ratio is $`\sqrt{\lambda}`$. The largest possible $`R_{00}`$ is this ratio, and $`R_{11}`$ is bounded by the other cross ratio. The nonnegative one-sided derivative forces equality in both comparisons. In either case the two ratio orders hold and $`c_*`$ maximizes the affine function $`\sum_i R_i t_i(c)`$.

### Weighted overlap bound

At the maximizing overlap, the three coefficients below are nonnegative:

```math
A_{10}=\frac{1}{R_{10}}-\frac{1}{R_{00}},\qquad
A_{01}=\frac{1}{R_{01}}-\frac{1}{R_{00}},\qquad
A_{11}=\frac{1}{R_{00}}+\frac{1}{R_{11}}-\frac{1}{R_{01}}-\frac{1}{R_{10}}.
```

For $`A_{11}`$, the more extreme pair has equal or smaller sum. With equal sum the reciprocal inequality follows from convexity. Decreasing the smaller extreme only increases its reciprocal. At $`p\lt1`$ some cap is slack and $`R_{00}=\sqrt{\lambda}`$, including at the boundaries. If $`A_{10}\gt0`$, both the $`10`$ and $`11`$ caps are saturated, so $`x_{10}+x_{11}=u`$. The same argument gives $`x_{01}+x_{11}=v`$ if $`A_{01}\gt0`$. When the $`11`$ cap is slack all four ratios equal $`\sqrt{\lambda}`$ and $`A_{11}=0`$. At $`p=1`$ every cut is saturated by $`x=w`$.

Use ordinary Cauchy–Schwarz inside each branch block, followed by weighted Cauchy–Schwarz over its four blocks. If $`c_\ell`$ is the branch overlap parameter, this gives

```math
 d|\langle\Phi_d|z_\ell\rangle|^2
 \leq \left(\sum_i\sqrt{X_{\ell,i} t_i(c_\ell)}\right)^2
 \leq\left(\sum_i X_{\ell,i}/R_i\right)\left(\sum_i R_i t_i(c_\ell)\right).
```

The second factor is at most its value at $`c_*`$. After summing branches, the first factors sum to $`p/R_{00}+A_{10}(X_{10}+X_{11})+A_{01}(X_{01}+X_{11})+A_{11}X_{11}`$. By the three cuts and the saturation conditions this is at most $`\sum_i x_i/R_i`$. Both factors at the optimizing allocation equal $`\sum_i\sqrt{x_i t_i(c_*)}`$, which proves the upper bound. The same bound applies when the classical success record is discarded after correction because squared fidelity with a pure target is linear in the state.

## One attaining helper measurement

Choose a unitary $`U`$ with squared block Frobenius norms $`t_i(c_*)`$, using the projection rotation above. Multiply its blocks by $`\sqrt{x_i/t_i(c_*)}`$ to obtain a matrix $`M`$ of squared norm $`p`$, using zero for a zero-weight block. The overlap of the corresponding unnormalized state with $`\mathrm{vec}(U)/\sqrt d`$ has squared magnitude $`(\sum_i\sqrt{x_i t_i(c_*)})^2/d`$. One local unitary brings that target to $`|\Phi_d\rangle`$.

Form an equally weighted orbit of $`M`$ using independent diagonal Fourier phases at each endpoint and independent cyclic shifts within each strong and weak group. Average the phases after the shifts. The phase average erases off-diagonal entries of the orbit's subnormalized covariance. The shifts spread each block mass uniformly over that block. Thus the sum of the success ensembles' covariances is dominated by the calibrated diagonal source, since $`x_i\leq w_i`$ for each block. With these cyclic shifts the number of success labels is at most $`d^2r(d-r)s(d-s)`$.

For each orbit vector $`m`$, including its ensemble weight, the helper effect vector has entry $`\overline{m_{ab}}/\sqrt{P_{ab}}`$ on the occupied source cells and zero on the others. The covariance inequality bounds the sum of success effects by identity, and the positive remainder is failure. The helper broadcasts the outcome and the endpoints apply the known local corrections from the corresponding orbit action and $`U`$. The resulting conditional fidelity is the claimed value at acceptance $`p`$. At $`p=1`$ the success effects sum to identity on the occupied source support. This protocol charges one joint helper measurement, one broadcast and calibrated endpoint corrections per supplied attempt. Source generation, storage, native gate synthesis and passive optics are separate resources.

For a link with absent weak modes, the same attaining construction uses its occupied cells. For the converse, apply each fixed operation to full-rank input links tending to the specified source. Its success probability and unnormalized target overlap converge to their values on that source. The optimizing allocations for the full-rank bounds have convergent subsequences on the compact mass and overlap domain, and any limiting allocation satisfies the caps and prescribed mass of the limiting source. This passes the upper bound to zero masses for every $`p\gt 0`$.

## An asymmetric four-dimensional example

Let the left probabilities be $`(0.7,0.1,0.1,0.1)`$ and the right probabilities $`(0.4,0.4,0.1,0.1)`$. The stronger groups have ranks $`1`$ and $`2`$. The exact joint cut permits success at $`p=0.24`$. At higher success probabilities the optimized overlaps give the following tradeoff.

| Acceptance | Conditional fidelity |
| ---: | ---: |
| 0.24 | 1 |
| 0.30 | 0.99641016 |
| 0.60 | 0.87904623 |
| 1 | 0.73025551 |

Cyclic Bell swapping with branchwise local unitary correction gives deterministic fidelity $`0.72394767`$ on the same links. This value comes from summing the squared sums of Schmidt amplitudes on the four cyclic diagonals, divided by $`d`$. The [finite verifier](../verification/README.md) checks the effects and their failure complement and recovers the [identical qutrit formula](fidelity-frontier.md). The [related-work comparison](../references/RELATED_WORK.md#conditional-fidelity-at-a-fixed-acceptance) distinguishes the fixed Bell measurement and G-concurrence settings.
