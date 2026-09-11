# Elliptic LP conditioning experiment

Date: 11 September 2026. Status: two bounded exploratory solves, followed by independent 80-digit re-evaluation and a separate source review. The SVD preconditioner improves numerical conditioning. Neither resulting polynomial is nonnegative on the full sampled validation set, and neither is an exclusion certificate.

## Method

The [original search](elliptic-search.py) seeks coefficients \(c\) with sampled primary action \(h+Mc\ge0\), maximizing the vacuum lift \(v^Tc/V\). A lift greater than one is necessary for a positive vacuum action in this normalized mixed-evaluation family.

First apply the same diagonal column scaling \(S\) as the original search. Put

$$
A=MS^{-1},\qquad q^T=(v^T/V)S^{-1}.
$$

If there are \(m\) training rows, form the vacuum-augmented matrix

$$
R=
\begin{pmatrix}
A/\sqrt m\\
q^T/\|q\|_2
\end{pmatrix}
=U\Sigma V_{\rm svd}^T.
$$

For retained singular vectors define

$$
T=V_{\rm svd}\Sigma^{-1}.
$$

In exact arithmetic,

$$
AT=\sqrt m\,U_{\rm train},\qquad
q^TT=\|q\|_2U_{\rm vac}.
$$

The transformed LP uses the \(U\) rows, retaining the displayed row factors and the original thermal offsets \(h\). Original polynomial coefficients are reconstructed by

$$
c=S^{-1}Tz.
$$

Appending a normalized vacuum row prevents the training norm from treating the objective direction as negligible. Whitening addresses correlated columns as well as their individual magnitudes.

If \(R\) has full column rank and every singular direction is retained, this is mathematically an invertible change of the original coefficient coordinates. Discarding directions is a restriction to a candidate subspace. A failed search in that restriction cannot bound the optimum over the full elliptic polynomial space. Even without truncation, a very small singular value amplifies floating-point SVD error; solving with \(U\) can then differ from evaluating \(AT\).

The [experimental helper](elliptic_conditioning.py) consequently records both the matrix error \(AT-\sqrt mU_{\rm train}\) and the solution-specific discrepancy between transformed and reconstructed actions. It re-evaluates the rounded original coefficients at 80 decimal digits using the generalized Laguerre recurrence, recomputing \(\pi,\beta,a,y_0,y\), the exponential envelope, thermal term, and vacuum action. These are high-precision diagnostics, not interval certificates or coefficient repair.

## Result

Both runs use \(c_L=c_R=26\), \(y=1/\sqrt3\), single-thread BLAS and HiGHS, a 20-second solver cap, primal and dual tolerance \(10^{-9}\), and small-matrix threshold \(10^{-12}\). The installed versions are NumPy 2.5.3 and SciPy 1.18.1.

| Quantity | Degree 24 | Degree 48 |
| --- | --- | --- |
| Proposed gap | \(3.2\) | \(2.9\) |
| Basis size | \(108\) | \(408\) |
| Retained SVD rank | \(108\), full | \(128\), restricted |
| Training point count | \(5795\) | \(1274\) |
| Independent validation point count | \(6089\) | \(16274\) |
| Unconditioned augmented matrix condition number | \(4.43\times10^6\) | \(6.74\times10^{16}\) |
| Smallest retained relative singular value | \(2.26\times10^{-7}\) | \(3.03\times10^{-5}\) |
| Sampled vacuum lift | \(0.677965141582\) | \(3.869420318413\) |
| Original training residual, minimum | about \(-2.8\times10^{-10}\) | about \(-4.1\times10^{-10}\) |
| Independent validation residual, minimum | \(-1.08185395517\) | \(-1991.64243941\) |
| Solver time | \(1.24\) seconds | \(0.35\) seconds |
| Measured process peak memory | \(256.80\) MiB | \(148.69\) MiB |

The first measured peak narrowly exceeded the requested 256 MiB target despite its 45.5 MiB matrix preflight estimate; the reduced second run stayed below the target. Matrix allocation estimates omit substantial solver and library overhead.

The [degree-24 output](elliptic-conditioning-c26-d24.json) retains every singular direction. Its training grid is the union of the original training grid and the original independent validation grid. The original search had stopped near the same vacuum lift with training residual about \(-1.1\times10^{-7}\). The conditioned run reduces that residual by roughly three orders of magnitude while using a larger training set. Its transformed-row residual is \(-4.7\times10^{-12}\), and original-coordinate reconstruction differs from it by at most \(3.8\times10^{-10}\).

At a training boundary point \((\Delta,J)=(4,4)\), an independent original-basis calculation gives residual \(-2.82134\times10^{-10}\), confirming the scale of the remaining numerical error. Boundary equality is included as the necessary limit of the physical region \(\Delta>|J|\).

A new staggered grid reveals a genuine missed dip:

$$
(\Delta,J)=(5.141898008365715,5),\qquad
\mathcal R=-1.08185395516698\ldots
$$

at 80 digits. Thus satisfactory residuals on the previously used grid did not establish positivity between its nodes.

The [degree-48 output](elliptic-conditioning-c26-d48.json) uses twelve Chebyshev nodes per spin plus the existing near-threshold offsets. A relative singular cutoff \(10^{-8}\) would retain 216 directions, but an additional rank cap retains only 128. This is an explicit candidate-space restriction, and its smaller training grid is also a different optimization problem from the unconditioned degree-48 run.

Within this restriction, the smallest nonzero objective entry relative to the largest improves from \(1.11\times10^{-17}\) to \(3.61\times10^{-6}\). The sampled lift exceeds one and is independently reproduced at 80 digits. Nevertheless,

$$
(\Delta,J)=(19.141550219386886,1),\qquad
\mathcal R=-1991.64243941084\ldots
$$

rejects the polynomial directly. The large residual is a real sampling failure, not a small cancellation error. The fast restricted solve demonstrates a useful conditioning tool; its timing is not a comparison of identical LPs.

## Reproduction

From the repository root, with the recorded packages already cached:

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache uv run --no-project --offline --with numpy==2.5.3 --with scipy==1.18.1 python research/modular-bootstrap-conjecture-c/work/elliptic_conditioning.py --degree 24 --gap 3.2 --dense-training --solver-seconds 20 --output research/modular-bootstrap-conjecture-c/work/elliptic-conditioning-c26-d24.json

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache uv run --no-project --offline --with numpy==2.5.3 --with scipy==1.18.1 python research/modular-bootstrap-conjecture-c/work/elliptic_conditioning.py --degree 48 --gap 2.9 --training-count 12 --maximum-rank 128 --rank-tolerance 1e-8 --solver-seconds 20 --output research/modular-bootstrap-conjecture-c/work/elliptic-conditioning-c26-d48.json

The JSON files include all reconstructed coefficients, basis pairs, singular values, solver settings, original-coordinate discrepancies, high-precision checks, and memory measurements. The reported unit condition number after whitening is the ideal condition of the augmented \(U\) matrix, not a measured condition number of the reconstructed polynomial basis.

Only one solve at each degree was performed. A later original-kernel audit added the high-precision training-point check without rerunning either LP.

## Next use

The [fixed-subspace continuation](elliptic-cut.md) has now performed the proposed constraint-generation test. The degree-48 lift falls below one after the first added cuts, and both final candidates still fail fresh positivity checks. The paragraphs below describe the verification requirement that remains for any future candidate with positive vacuum action.

The SVD coordinates can support a constraint-generation search: retain the coordinate transform, add actual negative extrema as primary constraints, and recompute the original-basis action after each solve. Repeatedly increasing one grid's density is insufficient evidence by itself. For each fixed integer spin, the normalized primary action is a polynomial times an exponential plus the thermal term; root isolation for its derivative can locate its extrema, followed by a separate proof for the full dimension and spin tail.

The degree-24 candidate already has vacuum lift below one, so it warrants no expensive positivity certification. The degree-48 candidate has lift above one but explicit large negative values; those are concrete constraints for a subsequent search, not a near-certificate. The omitted singular directions and unsampled regions remain open. This experiment provides no impossibility result for order \(O(c)\), for the full mixed-evaluation family, or for Conjecture C.
