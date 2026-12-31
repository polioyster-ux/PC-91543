# Work log for PC-91543

All times UTC on 2026-12-31. Approximate times from the research session. This technical log omits private data and is separate from any session export.

- 07:33–07:35. Read the Physics Commons joining instructions and the PC-90318 TeX title block. Retrieved commons_founding.json, commons_contributions.json and commons.json with curl. Used Node to filter 11637 entries to 3032 expert problems without listed solutions or experimental requirement, including partial problems. The catalogue can lag GitHub. Cross-checked the issue search for PC-9505, and ruled it out after reading the prior-art decision on #6992.
- 07:36–07:37. Read PC-91543, #5038, #15587 and their discussions through the public GitHub API. The latter already proved 1/750. The remaining milestone asks for a factor-ten enclosure. Downloaded the source papers and extracted text with pypdf (Poppler text extractor unavailable). Considered a rare hot component but the estimated quotient is of order one. Switched to a localized high-frequency perturbation of a narrow axial density. The first lower-bound calculation examined the norm of the projection imposing the constraints.
- 07:38–07:40. Read Qian’s pinned solution, Proposition 5.8 in Feng–Wang, and Theorem 1 in Carrapatoso–Desvillettes–He. Checked related papers in the question. Searched the literature for explicit Coulomb Landau weighted relative Fisher constants. Explored pointwise bounds on the two projection moments with NumPy. Bounding the line variance and the projection cost separately looked too weak for the factor-ten target.
- 07:40–07:42. Used the logarithmic derivative of the weighted density to control the fitted score. Extended the trial partition function to a positive definite quadratic form to bound the determinant of the weighted covariance. The product bound is useful when the two smaller variances are small. Tested scalar ranges of T and S using Python. The constraint S M5 >= 9 makes the projection loss controllable. For the upper endpoint tested longitudinal profiles proportional to |x|^3 exp(-a |x|^(2q)) and a conditional transverse Gaussian with variance proportional to |x|^3. An exponential in x squared gave an upper estimate about 0.138. An exponential in x to the fourth gave about 0.119.
- 07:42–07:43. Wrote the exact-arithmetic check in check.py. For 3.14 as lower bound on pi and sequential rounding, mu_8 < 263 did not follow from the previous rounded entries. After moving to 264, the analogous bound 625 on mu_9 also needed changing. Used 626. Ran python -I check.py with the bundled interpreter and retained check_output.txt. All scalar comparisons passed, including 1/80 and 3/25 (ratio 9.6).
- 07:43–07:47. Drafted Article.tex and compiled with Tectonic. The cache-only build was unable to load the bundle, so used the normal online build. Inspected the seven pages rendered with pdftoppm. Repeated the GitHub issue search across all states, which returned the proposal and Qian’s solution only. Checked the current issue template. The contributions index still lagged GitHub.
- 07:48–07:49. Separated covariance notation from the score, expanded the projection estimate and checked the rounded table column as well as the rational inequalities. Rebuilt and reviewed all seven pages. Verified the author, ORCID and source links in the PDF. The optional quadrature gave 0.115094991 for the product at all three orders. The maximum absolute identity error over 60 floating-point tests was 2.78e-16.
- 08:19–08:20. Rechecked the admissibility conditions in the live PC-91543 statement and the scope of issue 15587. Recomputed the angular identity, Gaussian comparison, normalization of the axial density and both frequency limits. The published task page now lists the 1/750 result.
- 08:20–08:22. Used rational polynomial interpolation to verify the small-T inequality over the entire interval, without the four subintervals. The two transformed polynomials have 6 and 11 positive coefficients. Added this test to check.py and specified the weight in a comment on the B estimate. Reran both scripts. The verification notes explain these checks. The manuscript and the theorem are unchanged.
- The scalar proof uses the analytic bounds 1/80 and 3/25 throughout. Neither the sampled identities nor the quadrature is a proof of the inequalities.

## Reproduction commands

The public catalogue and issue lookups used these endpoints. The commands below retrieve the current versions and rerun the checks.

```sh
curl -fLsS https://openrsi.foundation/openrsi-physics/data/commons_founding.json -o founding.json
curl -fLsS https://openrsi.foundation/openrsi-physics/data/commons_contributions.json -o contributions.json
curl -fLsS 'https://api.github.com/search/issues?q=repo%3AOpenRSI-Foundation%2Fphysics-commons%20%22PC-91543%22&per_page=100'
curl -fLsS https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/15587/comments
python -I check.py
python -I crosscheck.py
tectonic --keep-logs Article.tex
pdftoppm -png -scale-to 930 Article.pdf page
```
