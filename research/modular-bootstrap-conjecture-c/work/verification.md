# Verification record

Date: 11 September 2026. This record separates mathematical checking from numerical and repository checking. It is not a formal proof-assistant certificate.

## Independent mathematical review

| Result | Review performed | Qualification retained |
| --- | --- | --- |
| Thermal first moment, vacuum bound, elliptic absolute mass | Independent derivation of the differentiated crossing identity, signs, constants, and dominated-convergence step | Requires the stipulated large gap for the ensuing inequalities; does not contradict that gap. |
| Thermal polynomial tail | Independent check of the maximizer, optimized exponent, cutoff, and order quantifiers | For every prescribed \(N(c)=o(c)\); zero exponential rate at \(c/3\) is inconclusive. |
| Finite \(i,\rho\) derivative obstruction | Route-level checker, lead review, and separate integration reviewer | A restriction on termwise nonnegative dual certificates, not primal redundancy. |
| Exact integer second-order elliptic witness | Route-level checker and integration reviewer checked the uniform \(C^1\) limit, Jacobian, stable inversion, and integer grid | Only elliptic constraints through order two; thermal crossing fails. |
| Mixed thermal/elliptic evaluation | Independent checker verified the exact ratio criterion and global positivity | One fixed evaluation pair, with stated derivative restrictions. |
| Sublinear-degree extension | Lead proposed the explicit interpolation estimate; route author and independent checker verified it | The \(\exp(O(D))\) loss is subexponential only for \(D=o(c)\). |
| Product and orbifold chiral states | Independent mode-action and Gram-matrix calculations | Only the indicated automorphism families and undeformed constructions. |
| Finite character obstruction | Independent asymptotic calculation and integration review of vacuum coefficient extraction | Weight-zero \(S\)-closed finite spans with discrete, locally finite, bounded-below real exponents. |
| Integer-measure closure | Independent review of compact mass bounds, continuity intervals, uniform Laplace tails, and uniqueness | Fixed normalization and a locally finite target; not a normalized semiclassical density. |

The source audit separately checked primary versions, formulas, and selected proof dependencies. It is not a full independent proof audit of the HMR theorem and does not certify absence of other literature.

A final synthesis review made the \(c\ge13\) hypothesis of the exact integer truncation construction explicit in the summary, and replaced an ambiguous reference to polynomial moments with the specific normalized powers actually bounded. Both corrections are incorporated in the canonical result.

## Numerical experiment

The reproducible [script](elliptic-witness.py) and [saved JSON](elliptic-witness.json) use the Python standard-library decimal module at 90-digit precision. The [experiment note](elliptic-witness.md) gives the invocation, derivative normalization, and scope.

One run at \(c=13\), initial dimensions \(10\) and \(11\), converged after two Newton updates. The script uses an analytic Jacobian and recomputes every spectral moment from the fixed integer multiplicities. An independent reviewer checked those formulas and the thermal crossing calculation by reading the script and output.

The maximum normalized elliptic residual is approximately \(1.15\times10^{-86}\). The normalized thermal defect at \(y=2\) is approximately \(-0.999999772743\). These are numerical diagnostics, not rigorous error enclosures. Existence of exact integer solutions for sufficiently large dimensions is established separately in the analytic note; this particular computed root has not been interval certified.

## Repository verification

The lead compared all 11 fixed input files against the SHA-256 values in [source-manifest.json](../input/source-manifest.json). All matched. A standard-library check inspected 10 Markdown documents for control bytes, balanced inline and display math delimiters, and 48 existing relative link targets. Python syntax and the saved JSON's positive integer multiplicities, positive chiral weights, and reported residual thresholds also passed. Git whitespace checking was performed before commits.

All created or modified research material lies in this unit. The root AGENTS.md, ENTRY.md, and fixed input are unchanged. Commits use explicit path lists with git commit --only, so unrelated staged files are excluded. No recursive deletion, external message, dependency installation, large computation, or global Git configuration change was needed.

## Limit

Independent agent review and high-precision residuals can detect mistakes but do not replace a complete proof for the full class. The canonical result therefore retains the unresolved status of Conjecture C and does not treat any truncated example as a torus spectrum.
