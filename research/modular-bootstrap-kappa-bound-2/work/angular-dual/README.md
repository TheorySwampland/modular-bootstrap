# Angular dual repair

Date: 2026-09-29. This investigation tests signed temperature combinations, cold reciprocal evaluations, and a third rational cusp as possible repairs of the angular functional in [the earlier parity calculation](../angular-obstruction/parity/REPORT.md). It uses the complete spectral class and all-real-parameter quantifiers in [the problem](../../input/problem.md).

The simple repair families fail by exact global sign obstructions. No new admissible spectrum or universal gap bound is obtained; the established upper bound on κ is unchanged. The negative test points below lie in strict pure support and above every finite gap, but are not claimed to form a modular spectrum. A failed pointwise-positive functional does not prove that a modular spectrum exists.

## Result

Let \(x=h-a/2\), \(y=\bar h-a/2\), \(J=x-y\), \(D=\partial_u-\partial_v\), and \(\rho=\pi^2\). The complete primary coefficient obtained from the odd-spin crossing equation with the filter \(D^2-1\) is denoted by \(\mathcal A_2(u,v;x,y)\). It is the coefficient after all transformed primary sums have been moved to the same side of crossing, so global positivity concerns this complete coefficient.

| Family | Exact obstruction | Evidence |
| --- | --- | --- |
| Any finite positive mixture of parity polynomial filters nonnegative on odd spins and sharing an odd null spin, arbitrary positive temperatures | At the slowest radial cusp rate, the maximum effective polynomial degree determines a negative scalar or odd-null-spin tail. This includes unequal degrees and every filter annihilating \(\pm1\). | [Filtered proof](filtered/REPORT.md) |
| Any finite positive mixture of second- and third-cusp polynomial filters with even degree, positive leading coefficient, and common null spin coprime to six, arbitrary positive temperatures | The same radial argument applies because both cusp cosines are negative at that common null spin and positive at spin zero. All vacuum-annihilating filters are covered. | [Mixed-cusp corollary](filtered/REPORT.md) |
| Two distinct parity temperature pairs with opposite coefficients; independent nonzero polynomial filters nonnegative on all odd integers | Even-spin axes force componentwise temperature ordering. On an odd-spin ray, that ordering makes every positive exponential decay faster than a negative term. | [Signed-pair proof](two-signed.md) |
| Finite arbitrary signed mixtures of paired second- and third-cusp projections, arbitrary polynomial filters, with every \(u_iv_i>4\pi^2/q_i^2\) | The slowest cusp tail is a nonzero zero-mean function of spin modulo six, hence is negative on some residue. | [Cusp proof and review](cusp/REPORT.md) |
| Raw reciprocal parity pair \((u,v)\), \((\rho/u,\rho/v)\) with the exact covariance weight | Parity cancels completely into ordinary \(S\)-crossing. The primary tail can be positive, but the exact complete-vacuum side is strictly positive for every \(c>1\). | [Reciprocal proof](cold/REPORT.md) |
| Covariantly matched nonconstant physical-spin polynomial at the reciprocal pair | A positive-leading even Hermite polynomial appears on balanced strict-purity rays and has a negative interval. Positivity of the original odd-spin filter is not preserved under covariance. | [Polynomial matching proof](cold/REPORT.md) |
| Covariant quadratic filter of the paired identity at \(u=v=\pi\) | For every \(a\ge1\), primary positivity above any gap \(G\le4a\) precludes vacuum negativity. The same filter class attains only the asymptotic slope four. | [Quadratic proof](cold/filter-note.md) |

The radial-mixture and signed-pair theorems together exclude every nonzero real combination of at most two fixed-filter kernels \(\mathcal A_2\), at arbitrary temperatures, after identical temperature pairs are merged. Positive coefficients are covered by the radial theorem; opposite coefficients at distinct pairs by the signed-pair theorem; negative coefficients by the negative even-spin high-energy tail. Coincident pairs reduce to one coefficient. This exclusion does not depend on vacuum sign or on the size of a finite gap.

The signed hot-cusp theorem allows the filter polynomial to have either sign on the original spectrum; that theorem requires no source-filter positivity. The two-pair theorem has a different scope: it permits cold pairs but requires each individual polynomial to be nonnegative on all signed odd spins. These hypotheses should not be conflated.

## Calculation and review

Each report contains a complete analytic argument. Symbolic and asymptotic checks supplement those arguments and are not substitutes for a global sign proof. The following replay commands have all exited zero:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/cold/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/filtered/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/cusp/verify.py
```

Saved output is recorded in [cold verification](cold/verification.json), [filtered verification](filtered/verification.json), and [cusp verification](cusp/verification.json). The cold pair, polynomial conjugation, quadratic filter, radial mixture, exact third-cusp identity, and signed hot-cusp theorem have received independent review. The varying-polynomial and mixed-cusp radial extensions also passed [independent review](filtered/extension-review.md). The root integration reviewer independently passed the signed two-pair proof, the fixed-filter radial-mixture proof, and the signed hot-cusp proof. A separate [signed-pair review](two-signed-review.md) records the additional independent check.

No new external conjecture or numerical spectral truncation is used. The third-cusp matrix, eta phases, residue reflection, and full null-descendant vacuum are explicitly derived in the cusp report. The earlier exact parity identity supplies the common starting point.

## Remaining route

These obstructions leave room for genuinely mixed signed functionals with at least three temperature pairs including cold evaluations, combinations with independent thermal equations, filters outside the polynomial classes proved here, and noncompact temperature integrals. A new candidate must control both high-spin tails and fixed-spin radial tails. Repairing only the high-spin sign does not suffice.

The third-cusp proof identifies a necessary mechanism for a finite hot-cusp repair: an additional contribution must occur at or below the offending cusp exponential rate and supply a nonzero constant component across spin residues. Adding further signed second- or third-cusp projections inside the same hot region cannot supply that component. Whether a mixed angular and thermal functional can meet this requirement with a useful negative complete-vacuum value remains open.
