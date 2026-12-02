# A passive optical relay with one auxiliary photon

The [repeater cut law](exact-cut-law.md) gives 12% exact acceptance for two pure qutrit links with squared Schmidt weights $`(0.8,0.1,0.1)`$. Its attaining helper can select matchings in the full logical input and measure their relative phases. Each link supplies one signal photon in three rails to the passive optical relay. The relay receives one independent auxiliary photon, and the detectors count photons without resolving hidden modes. The endpoint filters depend on the complete count record. Both figures count all supplied attempts, including failed filters. [Photonic-Swapping-Fidelity](https://github.com/GoGoKo699/Photonic-Swapping-Fidelity/blob/main/science/qutrit-one-auxiliary.md)

## Matched photons

Each count record prepares an unnormalized pure endpoint state. For a collision-free record, the determinant of its coefficient matrix factors into determinants of the two signal blocks and the product of three auxiliary amplitudes. Bunched records have Schmidt rank at most two. The sum of the resulting degree-two entanglement measure $`G(M)=3|\det M|^{2/3}`$ is at most $`0.1048296558`$. This follows by applying Hölder to the record probabilities of two virtual three-fermion inputs and a virtual three-boson auxiliary input. The normalization argument also allows adaptive passive counting at the relay. Since exact accepted branches have $`G=p_r`$ for their unconditional success probability $`p_r`$, and endpoint filters cannot increase the sum of $`G`$, this gives a **10.4830%** exact acceptance bound. The unrestricted helper attains **12%**. The optical proof shows that the entanglement-measure budget itself is sharp in the adaptive limit. Exact heralded acceptance is a separate optimization.

For a fixed matched analyzer, the count record gives three unnormalized Schmidt masses $`\ell_1\ge\ell_2\ge\ell_3`$. At a chosen accepted mass $`p_r`$, cap each mass at a common threshold $`t`$ so that $`\sum_i\min(\ell_i,t)=p_r`$. The best fidelity numerator on that record is

```math
\frac{1}{3}\left(\sum_{i=1}^3\sqrt{\min(\ell_i,t)}\right)^2.
```

Summing the numerators and imposing the desired average fidelity gives the exact frontier of the specified analyzer. At unit fidelity the accepted mass is $`3\ell_3`$, summed across the records. This yields 1.0000% for the W baseline, 1.2203% for the seven-mode Fourier analyzer, and 2.9198% for the fixed nine-mode analyzer. A twelve-mode construction certifies at least 3.42825% at unit fidelity. The unrestricted comparison retains its full [qutrit fidelity frontier](fidelity-frontier.md).

## One calibrated mismatch

Let $`\mu`$ be the squared hidden-mode overlap of signal A with signal B and the auxiliary, which share the common mode. In the private component of A, each possible occupied slot of that photon prepares a product endpoint branch. Hidden-mode-blind counts preserve coherence between these alternatives in the common component. This gives the ceiling $`F_c=(1+2\mu)/3`$. For $`0<\mu<1`$, reaching the ceiling requires equal common- and private-component success probabilities and three aligned rank-one contributions in orthonormal local bases. A fixed analyzer's maximum acceptance at the ceiling is therefore independent of $`\mu`$ over this open interval. The ceiling fidelity itself still varies with $`\mu`$.

| Analyzer | Matched exact acceptance | Acceptance at the mismatch ceiling |
| --- | ---: | ---: |
| W | 1.0000% | 1.0000% |
| Seven-mode Fourier | 1.2203% | 0.6653% |
| Fixed nine-mode | 2.9198% | 0.8248% |

At $`\mu=0.8`$, the ceiling is $`13/15`$. The nine-mode analyzer has the best matched exact yield of these three. The W baseline has the largest exact-ceiling acceptance of the three, and keeps that lead for fidelity deficits up to $`10^{-5}`$. Tailoring the W auxiliary rail probabilities to the source raises ceiling acceptance to 2.4000%, and a twelve-mode analyzer certifies at least 2.8395%. The gain upon relaxing the fidelity requirement starts at order $`\sqrt{F_c-F}`$ for the three fixed baselines. The global optimum over all optical analyzers remains open. [Optical proof and verification](https://github.com/GoGoKo699/Photonic-Swapping-Fidelity/blob/main/science/qutrit-one-auxiliary.md)
