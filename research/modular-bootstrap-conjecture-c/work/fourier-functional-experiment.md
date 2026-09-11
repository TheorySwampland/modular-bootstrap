# Full-\(S\) polynomial experiment

Date: 11 September 2026. The [bounded script](fourier-functional-experiment.py) and [raw output](fourier-functional-experiment.json) record five sampled linear programs in the parity-even finite-jet space at the modular \(S\) fixed point. This is a different functional space from the earlier elliptic-point plus thermal-anchor experiment.

No target candidate survives validation. At \(c=48,96\), degree 15 returns the zero optimizer. Degree 25 produces positive sampled vacuum objectives, but both reconstructed polynomials have large negative values at fresh physical points. Independent 100-digit real-polynomial evaluation confirms those negative signs. Neither a zero optimizer nor a rank-restricted numerical search proves exact infeasibility.

## Exact basis and physical domain

Put

\[
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\]

With the Fourier convention \(e^{-2\pi i x\xi}\), the even Hermite function

\[
e^{-\pi v^2}L_p^{-1/2}(2\pi v^2)
\]

has eigenvalue \((-1)^p\). Rotate \(r=(x+y)/\sqrt2\), \(t=(x-y)/\sqrt2\). Then

\[
\{r^2,t^2\}=\{z_+,z_-\},\qquad
z_\pm=E\pm\sqrt{E^2-J^2}.
\]

The experiment uses

\[
B_{pq}(E,J)=\frac12\left[
L_p^{-1/2}(2\pi z_+)L_q^{-1/2}(2\pi z_-)
+L_q^{-1/2}(2\pi z_+)L_p^{-1/2}(2\pi z_-)
\right],
\qquad p<q,\quad p+q\le D,\quad p+q\ {\rm odd}.
\tag{1}
\]

The corresponding Fourier-odd function is \(e^{-2\pi E}B_{pq}\). Symmetrization makes it separately even in \(x,y\); the rotated even functions are also invariant under \(x\leftrightarrow y\). Thus the polynomial action is even in \(J\). This is functional symmetrization, not an assumed parity symmetry of the spectrum. Rotation preserves the finite oscillator-level space, so (1) spans the parity-even finite-\(S\)-jet space through degree \(D\).

When \(E<|J|\), \(z_+\) and \(z_-\) are complex conjugates. The symmetric expression remains a real polynomial in \(E,J^2\); these allowed points are included rather than discarded. The sign domain is

\[
E\ge E_0=\varepsilon c+\frac1{12},
\qquad J\in\mathbb Z,\qquad |J|<E+a.
\tag{2}
\]

For \(P=\sum b_{pq}B_{pq}\), the vacuum row after dividing out the common positive Gaussian \(e^{2\pi a}\) is

\[
V(P)=P(-a,0)-2e^{-2\pi}P(1-a,1)
+e^{-4\pi}P(2-a,0).
\tag{3}
\]

The two null-state terms have been combined using evenness in \(J\). No additional Gaussian is inserted into (3). Exact finite-\(S\) crossing gives the vacuum contribution plus the positive-degeneracy primary sum of \(e^{-2\pi E}P(E,J)\) equal to zero. A genuine certificate would therefore require \(V(P)>0\) and \(P\ge0\) on all of (2). The basis and vacuum dictionary were independently checked with the source investigator before the numerical runs.

## Bounded numerical design

The main energy cutoff is \(\max(6a,3D)\). For each integer spin meeting that cutoff, training samples include the lowest allowed energy, a point \(10^{-3}\) above it, and a 29-point Chebyshev-shaped energy grid. The strict chiral boundary is approached to \(10^{-7}\) in energy. Separate geometric energy samples extend to ten times the main cutoff, using scalar, mixed-spin and near-boundary integer spins. These are finite samples, with no analytic tail certificate.

Each basis row is divided by its positive Euclidean norm. Column scales and an SVD of the augmented training/vacuum matrix then produce solver coordinates. Singular directions below \(10^{-12}\) times the largest singular value are discarded. The solver maximizes the normalized vacuum row under nonnegative sampled primary rows and coordinate bounds \([-1,1]\). Those bounds fix the homogeneous scale. In exact arithmetic they would not exclude a nonzero feasible direction within the retained subspace; floating-point reconstruction still has to be checked.

The displayed vacuum objectives use this numerical normalization and are not directly comparable across cases. Rank removal restricts the searched subspace. These numerical results do not certify the optimum of the full sampled problem or positivity on the continuous physical domain.

Validation uses a distinct shifted 47-point energy grid at each integer spin and larger-energy samples reaching forty times the main cutoff. Eight one-dimensional local searches refine the worst fresh points while preserving integer spin and the physical domain. BLAS and HiGHS use one thread; each solve has a 12-second limit. The script caps the training matrix at 500,000 entries, permits degree at most 25, and rejects a requested gap above its bounded training cutoff.

## Recorded result

The target gap is \(\Delta_1\ge c/12+0.01c\). The degree-three case at the larger gap \(8.8\) is a normalization control.

| \(c\) | \(D\) | Gap | Retained rank | Training / fresh point count | Vacuum objective | Outcome |
| --- | --- | --- | --- | --- | --- | --- |
| 48 | 3 | 8.8 | 3 / 3 | 1304 / 2099 | 0.197051 | Positive control; no fresh negative value found. |
| 48 | 15 | 4.48 | 36 / 36 | 1942 / 3121 | 0 | Zero optimizer; no candidate. |
| 48 | 25 | 4.48 | 89 / 91 | 2846 / 4537 | 2.93337 | Rejected by fresh and reconstructed training values. |
| 96 | 15 | 8.96 | 36 / 36 | 2153 / 3453 | 0 | Zero optimizer; no candidate. |
| 96 | 25 | 8.96 | 88 / 91 | 2966 / 4726 | 0.0121262 | Rejected by fresh and reconstructed training values. |

The full augmented condition numbers at degree 25 are approximately \(4.83\times10^{13}\) and \(7.95\times10^{13}\). Although their transformed training minima are only about \(-7\times10^{-12}\) and \(-6\times10^{-13}\), the reconstructed row-normalized minima are \(-3.07\times10^{-5}\) and \(-1.65\times10^{-5}\). The largest training reconstruction differences are \(8.52\times10^{-5}\) and \(2.31\times10^{-5}\). These discrepancies already invalidate an interpretation of the returned coordinates as certified feasible polynomials.

Fresh violations are much larger. To report them without dependence on an overall coefficient scale, define

\[
\mathcal R(E,J)=
\frac{\sum b_{pq}B_{pq}(E,J)}
{\sum |b_{pq}B_{pq}(E,J)|}.
\tag{4}
\]

The following values are recomputed from the stored rounded coefficients using 100-digit arithmetic:

| \(c,D\) | \(E\) | \(J\) | \(\mathcal R(E,J)\) |
| --- | --- | --- | --- |
| 48, 25 | 3.1680130389084318 | 0 | \(-0.5547411047259802\) |
| 48, 25 | 3.2387955902388614 | 1 | \(-0.4939584847673923\) |
| 96, 25 | 1.6075046799935588 | 0 | \(-0.3216432530747028\) |
| 96, 25 | 3.6269569353096847 | 1 | \(-0.1778518151651521\) |

Every listed point is in (2). Since the stripped Gaussian is positive, these are negative primary actions as well. The high-precision check uses a separate real-polynomial evaluation: with \(s_k=z_+^k+z_-^k\),

\[
s_0=2,\qquad s_1=2E,\qquad
s_k=2E\,s_{k-1}-J^2s_{k-2},
\]

and

\[
\frac{z_+^iz_-^j+z_-^iz_+^j}{2}
 =\frac{(J^2)^{\min(i,j)}s_{|i-j|}}2.
\]

It does not reuse the complex square-root evaluation or the SVD rows. This is high-precision verification of the rounded candidate, not interval arithmetic or coefficient repair. A separate reviewer also computed \(\pi\) from Machin's arctangent series and used a direct 125-digit Laguerre recurrence at \(0\) and \(4\pi E\) for the scalar points. Both negative ratios agreed with the stored output beyond 90 digits. That reviewer checked the numerical design, recorded statistics and scope; an identified custom-parameter edge case was repaired by rejecting gaps above the training cutoff. The five recorded cases were unaffected.

The control's vacuum action and three near-gap positive points also agree at 100 digits. The control is still recorded as a finite diagnostic, not a global positivity certificate. Zero solutions have no substantive validation content, even though the raw diagnostic records their zero residuals.

The five recorded case runtimes sum to about 1.02 seconds, excluding interpreter startup. The cumulative process peak RSS was 231,555,072 bytes on macOS. Each solve finished below its limit. No further search or constraint-generation campaign was performed.

## Reproduction and remaining gap

From the repository root:

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/modular-bootstrap-c-pycache uv run --with numpy==2.5.3 --with scipy==1.18.1 research/modular-bootstrap-conjecture-c/work/fourier-functional-experiment.py --suite --seconds 12 --output research/modular-bootstrap-conjecture-c/work/fourier-functional-experiment.json

The experiment exposes severe conditioning and sampling problems at degree 25 in this rotated basis. It does not establish a limitation of the exact full-\(S\) space, an asymptotic bound, or an admissible high-gap spectrum. A subsequent search would need stable access to the omitted directions and continuous-domain positivity control before any positive vacuum action could be used. Conjecture C remains unresolved.
