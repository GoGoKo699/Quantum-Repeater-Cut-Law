# The fidelity frontier for identical qutrit spike links

Consider two independent pure qutrit links, each with squared Schmidt coefficients `(1−2η, η, η)` for `0 < η ≤ 1/3`. The task is to produce

```math
|\Phi_3\rangle=\frac{|00\rangle+|11\rangle+|22\rangle}{\sqrt 3}
```

at the endpoints of the two links. Let `p` be the probability of a public success flag. Fidelity means the overlap with `|Φ₃⟩` after the announced local corrections, conditional on that flag. The average over every successful outcome determines this overlap. There is one supplied copy of each link per attempt, with no added shared entanglement.

The optimum below holds among all tripartite separable operations, so it bounds any adaptive LOCC strategy. A single helper measurement and a broadcast attain it. Those instruments use known Schmidt bases and coefficients, and the analysis assumes ideal control.

For different link spectra or larger dimensions with two groups of equal Schmidt probabilities per link, see the [two-level fidelity frontier](two-level-fidelity.md). The present page provides the closed-form identical-qutrit specialization.

## Exact frontier

Write

```math
m=2\eta,\qquad b=m^2,\qquad d=m(1-m),\qquad
p_s=b+2d=2m-b,\qquad
p_0=\min\{3b,3\eta\}.
```

The probabilities `b` and `d` are the input weights of the weak-row by weak-column block and either off-diagonal block. The [rectangle cut law](exact-cut-law.md) gives the exact-target limit `p₀`. The weakest individual Schmidt coefficient gives the term `3η`. The rectangle with both weak indices at each end gives `3b`. The remaining nontrivial rectangles repeat the single-link term or give the normalization bound `1`. The optimal fidelity for a prescribed `0 < p ≤ 1` is

```math
F_*(p)=
\begin{cases}
1, & 0\lt p\le p_0,\\[3pt]
\frac{(\sqrt b+\sqrt{2(p-b)})^2}{3p}, & p_0\lt p\le p_s,\\[9pt]
\frac{\bigl(\sqrt{(p-p_s)c}+2\sqrt{d(1-c)}+\sqrt{b(1+c)}\bigr)^2}{3p},
& p>\max\{p_0,p_s\}.
\end{cases}
```

The middle interval occurs for `η < 1/4`. In the last line `c∈(0,1)` is the unique solution of

```math
\sqrt{\frac{p-p_s}{c}}+\sqrt{\frac{b}{1+c}}
=2\sqrt{\frac{d}{1-c}} .
```

The bracketed expression defining the last line is strictly concave as a function of `c`. Its derivative goes from positive to negative across `(0,1)`, so bisection suffices to evaluate the optimum. The frontier decreases strictly above `p₀` whenever `p₀<1`. For a required fidelity `f`, the maximum success probability is the largest `p` with `F_*(p)≥f`. Randomly discarding some successes preserves conditional fidelity and costs the same resources per input attempt.

For `η=0.1`, the two thresholds are `p₀=0.12` and `p_s=0.36`. The fidelity at `p_s` is `25/27`. Increasing the acceptance above `0.36` uses weight from the block with both strong Schmidt indices. It also changes the optimal local correction, reflected by the solution `c>0`. At `p=1`, the optimum conditional fidelity is approximately `0.6340469058`. The cyclic generalized Bell measurement with branchwise local unitary correction yields approximately `0.6287580567` on the same input. This benchmark follows from the qutrit average pure-state entanglement formula in Eq. (59), using `F=(1+E_l)/3`. [Starke, Basso, Céleri and Maziero (2026)](https://doi.org/10.1002/qute.202500674) · [Related work](../references/RELATED_WORK.md)

## Converse for arbitrary separable operations

Refine a success operation into product Kraus branches. Local output work registers can be traced by adding the corresponding basis labels to this mathematical refinement. The resulting endpoint vectors `v_l` are unnormalized and satisfy `Σ_l ||v_l||²=p`. The unnormalized fidelity is `Σ_l |⟨Φ₃|v_l⟩|²` since fidelity with a pure target is linear in the state. It suffices to use qutrit output spaces. If they are larger, each endpoint can apply a trace-preserving compression that acts identically on the target subspace and replaces support outside it by a fixed qutrit state. This joint local channel fixes the target and cannot lower fidelity.

On branch `l`, choose a rank-one output projection at each endpoint containing the image of the strong input Schmidt basis vector under that branch's local map. If the image is zero, choose any rank-one projection. The complementary projections have rank two and annihilate the strong input. Label these local projections by `0` and `1`, respectively. Let `x_{l,ij}` be the squared norm of the projection of `v_l` onto branch block `ij` and `x_{ij}=Σ_l x_{l,ij}`. The product Kraus completeness inequality gives

```math
\begin{aligned}
x_{00}+x_{01}+x_{10}+x_{11}&=p,\\
x_{11}&\le b,\\
x_{10}+x_{11}&\le m,\\
x_{01}+x_{11}&\le m.
\end{aligned}
```

For example, the `11` projectors kill all input components except those with both weak Schmidt indices. The sum of squared branch norms is therefore at most the squared norm of that input component, which is `b`. Summing over the right output projections instead gives the `x₁₀+x₁₁` bound. These conclusions require only the successful Kraus completeness inequality, and allow any number of rounds and outcomes.

The ideal vector has squared norms `(c_l,1−c_l,1−c_l,1+c_l)/3` in the four branch blocks. Here `c_l∈[0,1]` is the squared overlap of the endpoints' strong-image directions after complex conjugating one of them in the target Schmidt basis. Set `t(c)=(c,1−c,1−c,1+c)` and

```math
G(x):=\max_{0\le c\le1}\sum_{ij}\sqrt{x_{ij}t_{ij}(c)}.
```

Block Cauchy–Schwarz gives `3|⟨Φ₃|v_l⟩|²≤G(x_l)²`. The sum of square roots is jointly concave in `(x,c)`, since each term is a geometric mean of nonnegative affine functions. Maximizing over `c` preserves concavity in `x`: at a convex combination of two `x` values, use the corresponding convex combination of two maximizing `c` values. Also, `G` is homogeneous of degree one half. Thus for `0<t<1`,

```math
G(x+y)\ge \sqrt{t}\,G(x)+\sqrt{1-t}\,G(y).
```

Optimizing over `t` gives `G(x+y)^2≥G(x)^2+G(y)^2`. Iteration proves `3p F≤G(x)^2`. The same inequality holds for countable branch refinements by continuity and bounded total branch mass. This step accommodates branch-dependent corrections and projections.

### The middle interval

The `11` block has ideal normalized mass at least `1/3`. If `p>p₀=3b`, the actual aggregate mass `x₁₁/p` is at most `b/p<1/3`. Grouping the other three blocks gives the upper bound

```math
F\le
\left(\sqrt{\frac{x_{11}}{3p}}+
\sqrt{\frac{2}{3}\left(1-\frac{x_{11}}p\right)}\right)^2
\le \frac{(\sqrt b+\sqrt{2(p-b)})^2}{3p}.
```

For the first inequality, apply Cauchy–Schwarz to the three terms outside `11` in `G(x)`. For fixed actual `11` mass at most `1/3`, the resulting bound is largest at the smallest allowed ideal mass `1/3`. The last bound is increasing in `x₁₁` for `x₁₁≤p/3`.

### The high-probability interval

Use the feasible point

```math
x^*=(p-p_s,d,d,b).
```

At its optimizing `c_*`, write

```math
R_0=\sqrt{(p-p_s)/c_*},\qquad
R_1=\sqrt{d/(1-c_*)},\qquad
R_2=\sqrt{b/(1+c_*)}.
```

Stationarity is `R₀+R₂=2R₁`. Also `R₁≥R₂`. For `η≤1/4`, this follows from `d≥b`. For `η>1/4`, at the exact boundary `p₀=3η` the maximizing value is `c=4η−1`, with `R₀=R₁=R₂=√η`. Increasing `p` increases the derivative in `c` at that point. Strict concavity places the new maximum at a larger `c`, where `R₁` is larger and `R₂` smaller.

For any feasible `x` and any `c` the weighted Cauchy–Schwarz inequality gives

```math
\left(\sum_{ij}\sqrt{x_{ij}t_{ij}(c)}\right)^2
\le
\left(\frac{x_{00}}{R_0}+\frac{x_{01}+x_{10}}{R_1}
        +\frac{x_{11}}{R_2}\right)
\left(cR_0+2(1-c)R_1+(1+c)R_2\right).
```

The second factor is constant in `c` by stationarity. The first factor can be written

```math
\frac{p}{R_0}
+\left(\frac1{R_1}-\frac1{R_0}\right)
  ((x_{01}+x_{11})+(x_{10}+x_{11}))
+\left(\frac1{R_0}+\frac1{R_2}-\frac2{R_1}\right)x_{11}.
```

The coefficient of the sum of row and column masses is nonnegative because `R₀≥R₁`. The coefficient of `x₁₁` is nonnegative by the arithmetic–harmonic mean inequality and `R₁=(R₀+R₂)/2`. Both constraints are simultaneously saturated at `x^*`, and the first Cauchy–Schwarz bound is an equality there with `c=c_*`. This proves the final line of the frontier. To see strict decrease in this interval, let `B` denote its optimized bracket. The stationary equation gives `dB/dp=1/(2R₀)`, so the derivative of `B²/(3p)` has the sign of `p/R₀−B`. At the optimum, `B=x₀₀*/R₀+(x₀₁*+x₁₀*)/R₁+x₁₁*/R₂`, and `R₀≥R₁≥R₂` with at least one strict inequality above `p₀`. Since all four block masses are positive, this derivative is negative. The middle line decreases strictly with `p` because `b/p` decreases below `1/3`.

## Attaining helper measurement

The theorem for exact conversion gives `F=1` for every `p≤p₀` by thinning. In the middle interval, choose

```math
x=(0,(p-b)/2,(p-b)/2,b),\qquad c=0.
```

In the high-probability interval, use `x=x^*` and `c=c_*`. Choose a real orthogonal `3×3` matrix `U` that rotates the strong index and one weak index with `|U_{00}|²=c` and fixes the other weak index. View its four blocks in the input Schmidt basis. For each block `ij`, multiply the block of `U` by `√(xᵢⱼ/tᵢⱼ(c))` to obtain a matrix `M`. Set a zero block to zero if both its target and original weights vanish. By construction `||M||_F²=p`, and the overlap of its vectorization with `vec(U)/√3` has squared modulus

```math
\frac1{3}\left(\sum_{ij}\sqrt{x_{ij}t_{ij}(c)}\right)^2.
```

A local correction maps `vec(U)/√3` to `|Φ₃⟩`. Measuring and counting the phases or permutations described below does not change the attainable fidelity because their local action can be corrected.

Form 36 equally weighted matrices by independently choosing one of three diagonal Fourier phases on each endpoint and deciding whether to swap the two weak indices at each endpoint. The diagonal phases have entries `(1,ωʲ,ω²ʲ)` for `j=0,1,2` and `ω=e^{2πi/3}`. Regard each matrix divided by six as an unnormalized target ensemble vector. Averaging the outer products removes every off-diagonal entry and distributes each block mass evenly within its block. The resulting subensemble covariance is bounded entrywise by the input diagonal: `x₁₁≤b`, `x₁₀,x₀₁≤d`, and `x₀₀≤(1−m)^2`. The middle interval obeys these because `p≤p_s`. The high interval obeys them because `p≤1`.

The helper can produce this subensemble by one measurement. For each unnormalized ensemble vector `w`, the effect vector has components `overline(w_{ij})/√P_{ij}` on the occupied purification basis. The effect vectors' outer products sum to at most the identity by the covariance bound. Use the positive remainder for failure. Each successful branch has the same conditional fidelity after the helper announces the phases and permutations and the endpoints apply their corrections. At `p=1`, the diagonal covariance is exactly the full input table and the failure probability vanishes.

## Trace-distance formulation

The same frontier gives the minimum conditional half trace norm to the pure target once the parties may apply an isotropic twirl. Measuring the two-outcome projection onto the target gives the lower bound `D≥1−F` for every corrected state. Random bilateral operations `U⊗overline(U)` fix the target and map the remainder to the uniform state on its orthogonal complement. The resulting conditional state is separated from the target by exactly `1−F` in half trace norm. The calculation also holds for the average distance over successful branches when the original branch label is retained and the twirl label is discarded. The twirl needs shared classical randomness or communication of the random label. At `η=0.1`, the deterministic optimum distance is approximately `0.3659530942`.

## Scope

The full frontier here concerns two identical qutrit links with one strong Schmidt component. The rectangle cut theorem applies more broadly to exact maximally entangled targets. The approximate-output result requires the specific four-block symmetry used above. It assumes known link coefficients, exact local operations and no variation between input attempts. Finite statistical calibration, mixed input links and imperfect physical gates are separate problems.
