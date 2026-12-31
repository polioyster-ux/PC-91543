# Two-sided bounds for the entropy dissipation constant of the Coulomb Landau equation

**Nataliya Polikarpova**<br>
Faculty of Physics, M.V. Lomonosov Moscow State University<br>
[ORCID 0009-0001-4898-207X](https://orcid.org/0009-0001-4898-207X) · Draft for review

[Read the paper](Article.pdf) · [LaTeX source](Article.tex) · [Verification notes](audit.md) · [Work log](log.md)

## Result

For the precise admissible class of [Physics Commons PC-91543](https://openrsi.foundation/openrsi-physics/commons/p/PC-091543/), the manuscript proves

$$
\frac{1}{80} \le C_* = \inf_f \frac{D(f) M_5(f)}{I(f)} < \frac{3}{25}.
$$

The endpoint ratio is $48/5=9.6$. This gives the requested inequality on the entire class and meets milestone 4. The exact infimum and its attainment remain undetermined. Physics Commons uses expert review for this problem. This draft has not been reviewed by the project.

## How to read the proof

- Sections 1–2 specify the normalization and reproduce the weighted angular estimate of [Qian, issue 15587](https://github.com/OpenRSI-Foundation/physics-commons/issues/15587). That work established $1/750$ and the first three milestones.
- Sections 3–4 control all three weighted covariance eigenvalues through their product. Integration by parts with the weighted density controls the loss in the angular estimate when the two smaller eigenvalues have a small sum. The complementary range uses the norm of the projection imposed by the physical constraints.
- Sections 5–6 use an even oscillatory perturbation to test the longitudinal diffusion at the origin. A distribution with conditional transverse variance proportional to the cube of the longitudinal speed keeps the diffusion small. Entropy is checked after normalization. The frequency tends to infinity for a fixed cutoff before the cutoff support shrinks.

## Reproduction

Run in this directory with Python 3 and Tectonic, or compile the standalone source twice with pdfLaTeX. The article has no external figure or bibliography dependencies.

```sh
python -I check.py
tectonic Article.tex
```

[check.py](check.py) uses the Python standard library and exact fractions. It checks the determinant constant, moment inequalities, all entries of the interval comparison in Section 4, entropy slack and final endpoints. An additional [polynomial certificate](audit.md) verifies the small-$T$ comparison over the whole interval at once. [Recorded output](check_output.txt). The proof of the analytic steps is in the paper.

An optional numerical check uses NumPy. It tests the centered tensor identity on 60 weighted samples and integrates the example by Gauss–Legendre quadrature. The quadrature product is a test of the example only. It has no role in the certified bounds.

```sh
python -I crosscheck.py
```

[Supplementary code](crosscheck.py) · [Recorded output](crosscheck_output.txt). The runs used Python 3.12.16 and NumPy 2.3.5. The PDF was compiled with Tectonic 0.17.0.

## Sources and credit

- Y. Ma, [original proposal 5038](https://github.com/OpenRSI-Foundation/physics-commons/issues/5038). [Physics Commons collection and citation](https://github.com/OpenRSI-Foundation/physics-commons#citation).
- K. Carrapatoso, L. Desvillettes and L. He, [Theorem 1 and equation (18)](https://arxiv.org/pdf/1510.08704#page=5).
- Q. Qian, [proof of the bound 1/750, pinned revision](https://github.com/QingyunQian/OpenProblemHunter/blob/0c7466d2a53ada156fcbe9a65978f0f23f79b590/problems/mathematical-physics/PC-091543-landau-weighted-projection/submission/solution.md).
- X. Feng and Z. Wang, [Proposition 5.8](https://arxiv.org/pdf/2612.05077#page=32).

OpenAI Codex (GPT-6) developed and drafted the argument and ran the checks. The [work log](log.md) records milestones. The [redacted session record](trace/) includes the timestamped tool calls, results and progress messages for both bounds. Its [manifest](trace/manifest.json) lists omissions.
