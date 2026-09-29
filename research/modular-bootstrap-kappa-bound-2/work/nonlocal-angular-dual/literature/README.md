# Angular and nonlocal literature audit

Date: 2026-09-29. This targeted primary-source audit found no theorem that can currently improve the unit's established \(\Delta_1<0.116837c\), hence \(\kappa_*\le0.402044\). It does produce a usable full-angular functional representation, including a sufficient swapping theorem. This is not an exhaustive theorem about the absence of other bounds.

Throughout, \(c_L=c_R=c\), so the total central charge is \(2c\). The physical dimension is \(\Delta=h+\bar h\), while \(\widehat E=\Delta-(c-1)/12\). A proved bound \(\Delta_1\le\gamma c+o(c)\) for all sufficiently large real \(c\) would imply \(\kappa_*\le12\gamma-1\). Neither a numerical extrapolation nor an enhanced-current-algebra result supplies that theorem for the spectrum in [the problem](../../../input/problem.md).

## Directly usable representation

[The Fourier certificate note](fourier-cone.md) gives a concrete angular positivity problem. For

\[
p^2=2(h-A),\qquad q^2=2(\bar h-A),\qquad A=(c-1)/24,
\]

find a Fourier-odd entire function that is nonnegative on

\[
p^2-q^2\in2\mathbb Z,\qquad p^2+q^2\ge2g,
\]

and whose four-term Virasoro vacuum evaluation is positive. The note derives such functions from compact signed or complex Gaussian superpositions and proves absolute swapping through every target spectrum. It retains spin information and both vacuum null subtractions. Global positivity and a favorable vacuum sign have not been established for a new candidate.

The design idea comes from [Afkhami-Jeddi–Cohn–Hartman–Tajdini, 2006.04839v2](https://arxiv.org/html/2006.04839v2), but the note derives the changed Virasoro vacuum and convergence conditions explicitly. Its normalization check is reproducible with

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/literature/verify_fourier.py
```

The [recorded check](verify_fourier.json) passes at 80 decimal digits. This checks Fourier normalization, momentum shifts, and vacuum subtraction; it does not certify positivity or a gap bound. A separate [independent review](recent/fourier-review.md) records the analytic checks.

## Bound that does not transfer

[Hartman–Mazáč–Rastelli, 1905.01319v2](https://arxiv.org/html/1905.01319v2), establishes the Virasoro asymptotic coefficient \(1/8.503\) using spinless analytic functionals. Its Fourier formulation is the starting point above; the unit's existing audited coefficient is already stronger. The same paper labels \(c/9.08\) as a numerical extrapolation, corresponding to the unproved target \(\kappa\approx0.321586\), not a certified universal improvement.

[Afkhami-Jeddi et al., 2006.02560v2](https://arxiv.org/html/2006.02560v2), Section 1.1, reports the analytic Kabatyanskii–Levenshtein coefficient \(1/9.79674646\ldots\) and numerically extrapolates a possible coefficient near \(1/\pi^2\). These refer to the \(U(1)^c\times U(1)^c\) spinless bootstrap, with \(c\) again per chiral sector. The proposed \(\pi^2\) value is explicitly conjectural. The current-algebra characters have denominator \(\eta^{2c}\); Virasoro characters have denominator \(\eta^2\) and a shifted, subtracted vacuum. The target forbids the extra chiral currents themselves. These are not bounds on the target class.

[Mukhametzhanov–Pal, 2003.14316v2](https://arxiv.org/html/2003.14316v2), supplies band-limited majorants and minorants for high-energy windows, with fixed-spin and Virasoro extensions. Its primary limit is \(\Delta\to\infty\), and the dimension-window bounds are expressed as liminf and limsup. That rigorous nonlocal construction does not give a theory-independent first-state threshold at \(\Delta=O(c)\) for all large \(c\). The newer fixed-spin results have already been scoped in [the earlier audit](../../universal-obstruction/literature-audit.md).

## Additional claimed no-go

[The independent Gliozzi audit](gliozzi-review.md) checks [2007.00684v3](https://arxiv.org/html/2007.00684v3) and its predecessor. The finite-support alternating-moment contradiction is correct. Applying it requires simultaneously controlled moments through an order growing with the number of retained dimensions. The displayed Cardy estimate is only for each fixed order; its saddle moves beyond the proposed cutoff once the order exceeds a constant times central charge. The precursor also drops a weighted squared-spin term without the needed estimate. Accordingly the claimed universal near-BTZ conclusion cannot be imported here. The audit preserves the finite algebraic lemma and does not assert that a modular counterexample exists.

## Recent check

[The recent primary-source audit](recent/REPORT.md) covers four additional candidates. Geometry-based moment positivity offers a legitimate global-support relaxation, but its near-\(c/12\) threshold concerns coefficient boundedness. Harmonic-analysis kernels have unresolved convergence and high-spin sign issues for the desired large-\(c\) Virasoro application. Recent integrality and primal searches concern small central charge and supply no uniform large-\(c\) certificate.

The sources retained for the Fourier and packing discussion have [retrieval metadata and hashes](source/manifest.json); the recent audit has its own source manifest. No canonical result, bound, endpoint claim, or repository commit is changed by this audit.
