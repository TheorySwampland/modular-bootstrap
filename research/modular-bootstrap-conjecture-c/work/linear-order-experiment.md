# Linear-order mixed-polynomial experiment

Date: 11 September 2026. Status: exploratory numerical evidence, with independently reviewed kernel formulas. No result here is a modular exclusion certificate or an asymptotic bound.

## Question

The [exact basis](elliptic-basis.md) makes it possible to test genuinely mixed elliptic polynomials at derivative order comparable to \(c\). The [analytic investigation](linear-order-route.md) excludes radial and separable shortcuts, so this experiment retains all symmetric allowed products through the chosen order. It combines those products with one thermal evaluation pair at \(y=1/\sqrt3\).

The intended next step is a functional that approaches \(g/c=1/12\) and can be verified over the complete primary domain. The present finite-\(c\) computations test the search machinery and candidate feasibility. They neither supply such a family nor establish impossibility of finding one.

## Reproduction and environment

The [script](elliptic-search.py) uses Python 3.14.6, NumPy 2.5.3, and SciPy 1.18.1. Dependencies were fetched into a temporary uv cache after the sandbox rejected the initial network attempt; the authorized network escalation succeeded. No repository-external source or configuration was changed.

From the repository root, a representative invocation is:

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/modular-bootstrap-c-pycache OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run --offline --no-project --with numpy==2.5.3 --with scipy==1.18.1 python research/modular-bootstrap-conjecture-c/work/elliptic-search.py --central-charge 26 --gap 3.2 --degree 24 --round 6 --output <result.json>

The current script limits its estimated matrix working set to 256 MiB, caps each HiGHS solve at 45 seconds, requests one HiGHS thread, and diagnoses nonfinite kernels before interpreting solver output. Earlier smoke runs preceded these diagnostic-only additions; their saved arithmetic and basis conventions remain the same.

## Exact optimization represented by the samples

Write \(a=(c-1)/12\), \(y_0=\sqrt3/2\), \(\beta=2\pi y_0\), \(E=\Delta-a\), \(\kappa=2\pi(y_0-y)\), and \(k=2\pi(1/y-y)\). With the symmetric basis \(S_{pq}\) defined in the basis note, the functional is

\[
H_y+\sum_{p,q}b_{pq}C^{\mathrm{sym}}_{pq}.
\]

Dividing its primary action by the positive \(\sqrt y\,e^{-2\pi yE}\) gives the exact positivity condition

\[
1-y^{-1}e^{-kE}
+(-1)^J\sqrt{y_0/y}\,e^{-\kappa E}
\sum_{p,q}b_{pq}S_{pq}(E,J)\ge0.
\tag{1}
\]

The vacuum contribution of the elliptic part, divided by \(\sqrt{y_0}e^{\beta a}\), is \(\sum b_{pq}v_pv_q\). The negative thermal vacuum in the same normalization has magnitude

\[
B_{\mathrm{vac}}=
\frac{e^{2\pi a(1/y-y_0)}(1-e^{-2\pi/y})^2}{\sqrt{yy_0}}
-\sqrt{y/y_0}\,e^{2\pi a(y-y_0)}(1-e^{-2\pi y})^2.
\]

The reported vacuum lift ratio is

\[
\frac{\sum b_{pq}v_pv_q}{B_{\mathrm{vac}}}.
\tag{2}
\]

It must exceed one, together with complete positivity in (1), to yield an exclusion. A large ratio on a finite sampled problem is insufficient.

The sampler includes every nonnegative integer spin through its cutoff, with dimension at least \(\max(g,J)\). The boundary \(\Delta=J\) is included as a necessary limit of physical states with \(\Delta>J\). Negative spins have identical actions because the functional has been symmetrized. Each successful LP is evaluated on a separate denser staggered dimension grid; negative points are added to the next solve.

## Observed run

The table reports the final saved iterate, not a certified optimum.

| \(c\) | \(g\) | \(D\) | Reported lift | Smallest independent-grid residual | Record |
| --- | --- | --- | --- | --- | --- |
| 13 | 5.0 | 1 | 0.990530 | 0 | [Initial control](elliptic-search-smoke.json) |
| 13 | 5.1 | 1 | 1.157890 | \(1.1\times10^{-16}\) | [Positive control](elliptic-search-control.json) |
| 13 | 3.0 | 12 | 16.72655 | \(-5.6\times10^{-13}\) | [Mixed low-order trial](elliptic-search-d12.json) |
| 13 | 2.0 | 24 | 0.995123 | \(-5.7\times10^{-5}\) | [Linear-order trial](elliptic-search-c13-d24.json) |
| 26 | 3.2 | 24 | 0.677948 | \(-6.3\times10^{-5}\) | [Initial matrix threshold](elliptic-search-c26-d24.json) |
| 26 | 3.2 | 24 | 0.677965 | \(-1.1\times10^{-7}\) | [Tighter matrix threshold](elliptic-search-c26-d24-tight.json) |
| 26 | 2.9 | 48 | No candidate returned | Not evaluated | [45-second solver limit](elliptic-search-c26-d48.json) |

The degree-one controls agree with the exact two-generator criterion in [mixed-evaluation-route.md](mixed-evaluation-route.md). This checks signs and normalization. At \(D=12,c=13,g=3\), the first sampled solution had a separate-grid violation of about \(-1.86\), despite a large vacuum lift. Adding the violating points removed those sampled failures. Its finite-grid success still leaves continuum interpolation and part of the tail unchecked.

At \(D=24\), some negative residuals persisted even on the training grid. HiGHS treats sufficiently small matrix entries as zero; its [documented option](https://ergo-code.github.io/HiGHS/dev/options/definitions/#small_matrix_value) has default threshold \(10^{-9}\) and minimum \(10^{-12}\). Tightening this threshold and rescaling the objective reduced the observed residuals, but did not eliminate the numerical issue. These two changes were made together, so this experiment does not isolate their individual effects.

The \(D=48\) process terminated at its explicit solver time limit without a candidate. Its rescaled objective entries still span about 17 orders of magnitude. This is a limitation of the attempted numerical solve, not evidence of infeasibility of the exact problem. A conditioned basis with independent high-precision reconstruction is the next computational test.

## Conditioned follow-up

The [SVD conditioning experiment](elliptic-conditioning.md) performed that next test. At \(D=24,c=26,g=3.2\), retaining the full numerical column space improved the reconstructed training residual from about \(10^{-7}\) to \(10^{-10}\), while the vacuum lift remained about \(0.677965\). A new, denser grid nevertheless found a residual near \(-1.08185\), confirmed by an independent 80-digit recurrence evaluation. Agreement on the earlier validation grid had not established positivity between its points.

At \(D=48,c=26,g=2.9\), a declared 128-direction subspace of the 408-dimensional basis solved quickly and returned a sampled lift of about \(3.86942\). This polynomial failed at \((\Delta,J)\approx(19.14155,1)\), with residual about \(-1991.64244\), also confirmed at 80 digits. The subspace restriction can produce candidates but cannot bound the full-space optimum.

The improvement is a more reliable way to generate and reject high-order candidates. The next search should keep a fixed transformed subspace while adding the independently rejected points, then locate continuous dimension extrema for any candidate that retains positive vacuum action. Changing or truncating the numerical subspace must remain explicit; none of these finite searches supplies a theorem for all central charges.

That [fixed-subspace search](elliptic-cut.md) has since been carried out. The degree-48 lift falls below one after its first cut batch, and the degree-24 lift remains below one throughout. These rejected candidates do not warrant expensive positivity certification; the additional coefficient directions and the full asymptotic problem remain open.

## Exact tail envelope

The script also evaluates a sufficient analytic tail inequality. For \(\Delta\ge R\), \(|J|\le\Delta\), and \(p+q\le D\), positivity of the coefficients of \(L_n^{(-1/2)}(-u)\), \(u\ge0\), gives

\[
|S_{pq}(\Delta-a,J)|
\le\left(\frac{\Delta}{R}\right)^D
L_p^{(-1/2)}[-\beta(2R+a)]
L_q^{(-1/2)}[-\beta(2R+a)].
\]

Consequently, if \(R\ge D/\kappa\), the absolute elliptic contribution to (1) for all \(\Delta\ge R\) is bounded by its conservative envelope at \(R\):

\[
\sqrt{y_0/y}\,e^{-\kappa(R-a)}
\sum_{p,q}|b_{pq}|
L_p^{(-1/2)}[-\beta(2R+a)]
L_q^{(-1/2)}[-\beta(2R+a)].
\tag{3}
\]

If (3) is smaller than \(1-y^{-1}e^{-k(R-a)}\), the whole tail is positive. This inequality is exact, but its present evaluation uses floating-point numbers and has no outward rounding. When \(R\) exceeds the sampled cutoff, the intervening interval remains explicitly unvalidated in the JSON. Even when they coincide, positivity between sampled dimensions is not established.

## Review and remaining requirement

An independent reviewer checked the basis products, vacuum factorization, objective normalization, spin domain, LP signs, and tail derivation. The reviewer identified the matrix-size growth, overflow risk, and tiny objective entries; the script now records or guards these numerical issues.

No candidate from this campaign is promoted to a rigorous certificate. Conditioning improved, but the stable high-order candidates still fail between sampled points. If a candidate with lift above one survives the strengthened search, its coefficients, every intermediate dimension interval, all integer spins, and the final tail still need independent rigorous verification before it can contribute an upper bound. A finite-\(c\) certificate would remain distinct from the required uniform asymptotic family.
