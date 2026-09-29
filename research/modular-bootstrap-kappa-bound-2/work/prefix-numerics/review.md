# Independent review

The [frozen-prefix certificate](frozen24-certificate.json) passes independent mathematical review and two 2,304-bit arithmetic replays. The second replay reconstructs all crossing kernels and the vacuum with complex exponentials and expands the two spin signs separately. No mathematical defect remains in the audited construction. The result is one finite positive-real-tail extension with a nontrivial integer prefix, not full modularity or an all-stage construction.

## Design

Lacia read the unit's complete entry and problem statement before reviewing this calculation. The experiment concerns a fixed finite integer prefix, a positive real tail strictly above its cutoff, a finite set of full modular-crossing samples, and the common thermal cap. A successful finite-stage witness does not establish an integer tail, all-stage extension, full modularity, an all-real-central-charge family, or a new bound on κ.

The following checks are required before certifying a witness.

* Include the fixed unique vacuum and every integer prefix atom in the exact right-hand side, including the unit scalar at shifted energy 6. The formerly unfitted point \(63/512+(1831/2048)i\) must be present in the saved sample manifest.
* Retain every original equation under an invertible row transformation. A numerical rank truncation cannot establish the requested finite system.
* Define the exact real tail weights as the solution of the original analytic linear system, and certify its nonsingularity and strictly positive solution by interval arithmetic. Floating-point LP feasibility and small residuals are support-search evidence only.
* Check rational support coordinates directly: integer spin, purity \(E\ge |J|\), and strict tail support \(E>H\). Equal opposite-spin weights make each sampled imaginary crossing equation identically zero, but parity remains an ansatz restriction rather than a property required of the target class.
* Distinguish total parity-pair weights from per-sign multiplicities. In a cosine column, a positive-spin variable representing total pair weight contributes half that weight to each sign.
* Certify the complete primary thermal sum, including the prefix, against the actual cap \(M_{30,6,2}(0)\). Because the finite samples include \(2i\), an exact positive solution with gap 6 and nonzero support above 6 also obeys this strict cap analytically.

## Dual boundary

Finite-grid infeasibility does not exclude a positive tail on continuous energies and arbitrary integer spins. A valid exclusion requires a global functional bound over the entire allowed tail.

For a cap at \(s=1/2\), normalize a crossing column by \(e^{\pi E}\). Every local sample with \(\min(y,y_S)>1/2\) then has an exponentially vanishing normalized column as \(E\to\infty\). The thermal anchor \(z=2i\) is an exception:

\[
e^{\pi E}k_{2i}(E,J)
=\sqrt2 e^{-3\pi E}-\frac1{\sqrt2}
\longrightarrow-\frac1{\sqrt2}.
\]

Consequently a compactified dual calculation that includes the anchor must include this nonzero limiting coordinate. Adjoining only the zero column loses possible thermal mass escaping to infinite energy. A theorem assuming every sample has \(\min(y,y_S)>s\) cannot be applied to the complete numerical manifest unchanged.

More explicitly, let a real functional have coefficient \(\lambda_0\) on the anchor and coefficients \(\lambda_i\) on the other real parity samples. Its cap-normalized column obeys

\[
\left|\lambda\cdot f(E,J)+\frac{\lambda_0}{\sqrt2}\right|
\le \sqrt2|\lambda_0|e^{-3\pi E}
+\sum_i |\lambda_i|(\sqrt{y_i}+\sqrt{y_{S,i}})
e^{-2\pi(\min(y_i,y_{S,i})-1/2)E}.
\]

This bound is uniform in spin. It permits a rigorous tail cutoff when the proposed support-function upper bound lies strictly above both zero and the limiting value \(-\lambda_0/\sqrt2\). Below that cutoff, only finitely many integer spins occur and every remaining continuous energy interval still requires a rigorous bound. Including the boundary \(E=H\) is a safe enlargement for an exclusion of the strict tail \(E>H\); it is not automatically equivalent for equality-only feasibility cases.

## Reserve construction

Write \(A\) for the 146-column original support matrix, \(B\) for the 146-column reserve matrix, and \(b\) for the negative crossing contribution of the fixed vacuum and unit gap pin. Every row is multiplied by the positive factor

\[
\lambda_i=\exp\!\left[-\frac{60\pi}{\min(y_i,y_{S,i})}\right],
\]

and each support column is multiplied by its positive reference weight

\[
d_0(E,J)=\exp\!\left[2\pi\sqrt{30}
\left(\sqrt{E+J}+\sqrt{E-J}\right)\right].
\]

These factors are included consistently in the solved variables, rounding corrections, thermal sum, and perturbation norm. The old support is strictly above 20, and all reserve support is strictly above 24.

The exact analytic construction is

\[
u_0=A^{-1}b,\qquad
u=u_0-\epsilon A^{-1}B\mathbf1,\qquad
\epsilon=10^{-40}.
\]

Thus \(Au+B\epsilon\mathbf1=b\) exactly. The interval solves certify nonsingularity and positivity; the resulting exact vector is defined by the analytic system, rather than by the printed decimal weight enclosures.

At each original column with \(E\le24\), divide the physical total weight \(u_jd_{0,j}\) by its spin-sign count \(m_j\in\{1,2\}\), and take its unique integer floor. The certificate proves that each discarded per-sign fractional part is strictly between zero and one. If \(r\) is the scaled crossing vector of the discarded mass, changing the reserve to

\[
v=\epsilon\mathbf1+B^{-1}r
\]

restores every original equation exactly. This correction has the required positive sign: flooring subtracts \(r\), and the reserve adds it back. The original scaled-weight perturbation is below \(3.128\times10^{-37}\) relative to \(u_0\); the second correction is below \(2.909\times10^{-101}\) relative to \(\epsilon\). Both positivity checks pass directly.

The resulting prefix has nine parity rows and 16 signed-spin support points: the unit scalar at energy 6 and eight further integer rows at energies between \(45/2\) and 24. Its smallest nonzero tail energy is \(97/4>24\). The combined positive real tail has 271 parity columns and 514 signed-spin support points, all with \(E\ge |J|\), maximum energy 120, and maximum absolute spin 23. Combining coincident original and reserve columns adds their positive physical weights; keeping those components separate when constructing the right inverse is valid.

The exact thermal cap is checked on the complete prefix and tail. Its strict slack is greater than \(5.86\times10^{139}\). Equal-spin pairing supplies every imaginary crossing equation identically, and all 146 real equations are retained. In particular, the manifest contains the former failure point \(63/512+(1831/2048)i\) and the anchor \(2i\).

## Perturbation neighborhood

Let \(t_i=d_{0,i}e^{-\pi E_i}/M\) on the reserve, where \(M=M_{30,6,2}(0)\), and let \(\ell>0\) be the unused thermal cap divided by \(M\). The augmented equation map on reserve weights and unused cap has matrix and inverse

\[
\mathcal B=
\begin{pmatrix}B&0\\t^T&1\end{pmatrix},
\qquad
\mathcal B^{-1}=
\begin{pmatrix}B^{-1}&0\\-t^TB^{-1}&1\end{pmatrix}.
\]

The code correctly uses the absolute row sums of \(B^{-1}\) for the reserve coordinates and \(1+\|t^TB^{-1}\|_1\) for the unused-cap coordinate. Dividing each positive coordinate by the relevant row norm and taking half the minimum proves the claimed simultaneous perturbation statement. A conservative explicit radius is

\[
\boxed{\|\delta\|_\infty\le6.84\times10^{-59}},
\]

where the first 146 coordinates use the stated crossing-row normalization and the last coordinate is a change of cap divided by \(M\). Every reserve coordinate and the unused cap retain at least half their prior margin. This is a finite-dimensional neighborhood at the saved support; it gives no estimate uniform in additional samples or higher prefix cutoffs.

The rounded layer's crossing error has norm below \(1.743\times10^{-144}\); its removed thermal mass divided by \(M\) is below \(2.058\times10^{-195}\). The larger error divided by the unrounded interval-certified neighborhood radius, approximately \(6.846151\times10^{-59}\), is below \(2.546\times10^{-86}\). Relative to the conservative displayed radius \(6.84\times10^{-59}\), the ratio is below \(2.549\times10^{-86}\). The calculation therefore verifies the stated finite rounding budget without extrapolating it to future layers.

## Arithmetic replay

The first replay ran the same certificate at 2,304 bits in a temporary output directory. It reproduced the integer prefix byte for byte, passed every assertion, and left every canonical file unchanged.

The second replay independently replaced the matrix builder, vacuum evaluation, and direct crossing check. Its implementation is retained in [complex_review.py](complex_review.py); it shares the reviewed reserve algebra while replacing the complete kernel-evaluation path. For each signed state it used the complex formula

\[
\phi_z(E,J)=\sqrt{\operatorname{Im}z}\,
\exp\!\left[i\pi\bigl(z(E+J)-\overline z(E-J)\bigr)\right],
\]

formed \(Sz=-1/z\) by complex division, and represented each positive-spin total weight by two separate half-weight contributions. The vacuum was computed as

\[
\sqrt{\operatorname{Im}z}\,
\exp[-30i\pi(z-\overline z)]
(1-e^{2\pi iz})(1-\overline{e^{2\pi iz}}).
\]

All imaginary enclosures contain zero. The independently rebuilt matrices, exact-floor prefix, thermal quantities, rounding budgets, and neighborhood radius agree with the canonical certificate. All 146 fitted real residual intervals contain zero, with absolute enclosure bound below \(3.39\times10^{-512}\) at the replay precision. Exact equality follows from the nonsingular linear construction above; interval containment alone would not establish it.

At the unfitted point \(95/768+(679/768)i\), the independent residual remains strictly greater than \(4.13\times10^{81}\), with vacuum-relative value approximately \(6.01832626065\times10^{-10}\). Thus the finite witness is rigorously nonmodular.

The final edits adding the precision floor, comparison of the saved and reconstructed sample manifests, and separate output directory were checked. The arithmetic content is unchanged. The audited SHA-256 values are:

| Artifact | SHA-256 |
| --- | --- |
| `primal.py` | `7a087a8cafc007efa5af74aa96ed5fa250ac498880a15791870682c650b64c74` |
| `reserve.py` | `9917b159628f4c614fe7311bf6932c14eea874eff41d27c6dcb7d9f346715f2c` |
| `pin20-active.csv` | `64c13a99965d8504301f651bc15da458a0672e2dc3023a4122f3e9dbc4f2386a` |
| `pin20-sample.json` | `657620e0e78c35042953f30e18bd5c361c15a63a2b0e984dffbf92407079d9ef` |
| `reserve-support.csv` | `abb18bcce8eeae16df5bae8985c2e1416874a57b7267e4d3df5af392b1fa7bb3` |
| `frozen24-prefix.csv` | `562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf` |
| `frozen24-tail.csv` | `abf701942f7fb4fb0205b884ce53a451f38a63bdafa18eb93ea9ab0dea8ece8e` |
| `frozen24-certificate.json` | `d7725546e036fe2b928899322396ea9c0c3b9a04b5350f0c325e019517aa3f39` |

The retained independent verifier has SHA-256 45377005fe817b630e829991e95b8c903def2d17d80685af7b97f8723a18208d. The following command was tested from the repository root and passed at its default 2,304-bit precision:

~~~sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-numerics/complex_review.py
~~~

The verifier writes to a fresh temporary directory by default. It verifies the canonical artifact hashes, reproduces the integer prefix exactly, compares all audited scalar bounds, and verifies that every bound canonical file is unchanged. An optional separate output directory can be passed with `--output-dir <directory>`.

The final [report](README.md) was also checked against the scripts, certificate, and four search summaries. Its quantitative claims, coordinate normalization, finite-grid failure qualifications, and distinction between the exact real weights and their enclosure midpoints agree with the evidence.

Only this review note and the retained independent verifier were edited by the reviewer. No canonical numerical artifact was modified and no commit was made.
