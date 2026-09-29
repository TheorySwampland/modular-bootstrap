# Independent review

Both continuation stages pass independent mathematical review and a retained 2,304-bit replay using independently reconstructed complex kernels. The original integer prefix is preserved exactly, and the second stage adds the three specified integer rows while retaining all 147 equations and a positive real tail. No mathematical defect was found.

## Initial scope

Lacia reread the complete unit entry and problem statement for this continuation task. The test is whether the already frozen integer prefix through shifted energy 24 admits a positive real tail satisfying all previous crossing samples and one additional equation. A successful second freezing stage must extend that same integer prefix exactly.

The immutable starting prefix is [frozen24-prefix.csv](../prefix-numerics/frozen24-prefix.csv), with SHA-256 562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf. The previous 146-sample manifest is [pin20-sample.json](../prefix-numerics/pin20-sample.json), with SHA-256 657620e0e78c35042953f30e18bd5c361c15a63a2b0e984dffbf92407079d9ef. All source and data bindings in the existing frozen-prefix certificate were rechecked before this review.

The new required sample is

\[
z_{\mathrm{new}}=\frac{95}{768}+i\frac{679}{768},
\]

where the previous exact finite witness has a certified nonzero residual. The new manifest must retain all 146 previous samples and include this point exactly.

## Preservation check

The extension must retain every original energy, integer spin, and integer per-sign multiplicity in the fixed prefix. Equality means equality of the complete restriction to \(E\le24\), not merely preservation of the unit gap pin or a similar low-energy density. Loading exact rational energies and arbitrary-precision integers, binding the immutable input hash, and comparing the final restricted tuple list provide direct checks.

A first extension witness requires strictly positive real tail weights at \(E>24\), with integer spins and purity \(E\ge |J|\). If a second cutoff \(H_2>24\) is frozen, the new prefix must contain at least one additional positive integer atom in \(24<E\le H_2\), while its restriction through 24 remains identical to the old prefix. A layer with no added integer atom does not establish the proposed nontrivial extension.

The complete final primary thermal sum must satisfy the same fixed cap \(P(1/2)<M_{30,6,2}(0)\), including the original and newly frozen prefix. The exact unit scalar at shifted energy 6, unique fixed vacuum, and all 147 crossing equations must remain unchanged during reserve insertion and flooring.

## Rank and reserve check

The previous 146-dimensional reserve neighborhood cannot be used to infer feasibility of a new independent 147th equation. The extended system needs its own positive solution and rank certificate. A full-rank reserve used to freeze the second layer must lie strictly above \(H_2\), retain all 147 rows under invertible transformations, and have its own positivity and rounding correction bounds.

With a 147-column reserve matrix \(B\), reference-normalized reserve thermal row \(t^T\), and positive unused normalized cap, the augmented system has matrix

\[
\begin{pmatrix}B&0\\t^T&1\end{pmatrix}.
\]

Its dimension is 148. The inverse-row positivity argument from the preceding review remains valid after substituting the new exact matrix and margins; old numerical constants cannot be transferred without recomputation. Equal opposite-spin weights enforce imaginary crossing identically, but parity remains a search restriction.

The anchor \(2i\) again has a nonzero cap-normalized limit at infinite energy. Direct finite-support primal certification is unaffected. A future continuum infeasibility claim would require a global dual bound respecting that limit; a failed bounded-grid LP does not provide it.

## First continuation

The saved rational support gives a 147 by 147 matrix \(A\). Every entry is the physical parity crossing kernel multiplied by

\[
\lambda_i=\exp\!\left[-\frac{60\pi}{\min(y_i,y_{S,i})}\right],
\qquad
C_j=\exp\!\left[2\pi\sqrt{30}
\left(\sqrt{E_j+J_j}+\sqrt{E_j-J_j}\right)\right].
\]

The exact right-hand side includes the unique fixed vacuum and all nine immutable prefix rows, using their full exact integer multiplicities. The interval inverse certifies that \(u_0=A^{-1}b\) exists uniquely and has every component greater than 0.0026649. Each positive-spin variable represents total physical pair weight \(C_ju_{0,j}\), split equally between the signs.

The support lies at \(99/4\le E\le120\), strictly above 24, and obeys purity. All old samples remain and the previously failing point is the 147th exact equation. Direct thermal summation proves the complete cap with strict slack greater than \(5.8673\times10^{139}\).

The new matrix supplies its own augmented crossing-and-cap inverse. In the normalization above, with the cap coordinate divided by \(M=M_{30,6,2}(0)\), the resulting neighborhood contains the closed infinity-norm ball of radius \(1.6179\times10^{-25}\). This radius was recomputed from the new 147-row system.

## Second frozen layer

The new 147-column reserve \(B\) has rational support strictly above 25. With \(\epsilon=10^{-40}\), the construction first sets

\[
u=u_0-\epsilon A^{-1}B\mathbf1.
\]

The relative changes in this adjustable real tail are below \(4.386\times10^{-36}\), and all \(u_j\) remain positive. The added reserve \(\epsilon\mathbf1\) restores every equation exactly. These changes affect only the real tail; the old integer prefix is held fixed throughout.

There are exactly three columns in \(24<E\le25\):

\[
(E,|J|)=(99/4,8),\quad(25,8),\quad(25,9).
\]

For each, the full interval enclosure determines one unique positive integer floor of the exact per-sign physical weight. With \(d_j\) the removed total weight divided by \(C_j\), the reserve becomes

\[
v=\epsilon\mathbf1+B^{-1}\sum_{24<E_j\le25}A_jd_j.
\]

Flooring subtracts the displayed crossing vector, and the reserve correction restores it with the correct sign. The correction vector itself may have either component sign; the certified final reserve vector is strictly positive. Its relative change from \(\epsilon\mathbf1\) is below \(4.677\times10^{-107}\).

The final exact prefix contains 12 parity rows and 22 signed support points. Its complete restriction to \(E\le24\) equals the original tuple list exactly. The remaining positive real tail has 268 parity columns and 513 signed support points, with \(101/4\le E\le120\), \(|J|\le23\), and \(E\ge|J|\). The unit gap pin remains unchanged.

The rank-148 augmented matrix, its inverse-row norm bounds, and the direct cap were all recomputed. They certify a closed normalized neighborhood of radius \(5.25\times10^{-58}\), retaining at least half every reserve margin and half the unused normalized cap. The crossing rounding error is below \(6.146\times10^{-150}\), and the removed thermal mass divided by \(M\) is below \(4.412\times10^{-198}\). Their combined norm is below \(1.171\times10^{-92}\) times either the unrounded certified radius or the displayed conservative radius. No reserve bound for a later stage is inferred.

## Independent replay

[complex_review.py](complex_review.py) reuses the immutable, independently implemented complex kernel path from the [preceding review](../prefix-numerics/complex_review.py). That kernel source is checked against SHA-256 45377005fe817b630e829991e95b8c903def2d17d80685af7b97f8723a18208d before use. It reconstructs

\[
\phi_z(E,J)=\sqrt{\operatorname{Im}z}\,
\exp\!\left[i\pi\bigl(z(E+J)-\overline z(E-J)\bigr)\right],
\qquad Sz=-1/z,
\]

expands the two spin signs separately, and constructs the vacuum from complex exponentials. The shared certificate algebra was reviewed separately above. Replacing both scripts' complete matrix, vacuum, and direct-crossing paths verifies their trigonometric implementation and scaling independently.

The retained replay passed at 2,304 bits. Both stages reproduce all audited thermal and neighborhood quantities. The first fitted residual enclosure is below \(1.75\times10^{-526}\), and the second is below \(5.46\times10^{-514}\). All 147 real intervals contain zero, and imaginary crossing vanishes by exact pairing. Exact equality follows from the nonsingular analytic linear systems and exact reserve identities; interval containment is a supplementary check.

The final integer prefix reproduces byte for byte, including the three newly frozen multiplicities. A separate exact tuple comparison verifies that its restriction through 24 equals the immutable old prefix. The verifier also confirms that every bound new canonical artifact and every file in the preceding artifact directory remains unchanged.

At \(z=31/256+(359/384)i\), which is outside the sample list, the independent replay confirms

\[
R(z)>9.6349\times10^{73},\qquad
\frac{R(z)}{\max(V(z),V(Sz))}>7.1632\times10^{-13}.
\]

The final witness therefore remains rigorously nonmodular. No broader holdout scan was run for this review.

The tested replay command, from the repository root, is:

~~~sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-continuation/complex_review.py
~~~

The default precision is 2,304 bits, and output goes to a fresh temporary directory. Optional arguments select another precision or a separate output directory.

## Artifact binding

The final audited SHA-256 values are:

| Artifact | SHA-256 |
| --- | --- |
| [continue.py](continue.py) | b819a43be364d98581c668fc861200d901f9c3530f4ba8e44fbc9f3b4e8950af |
| [layer.py](layer.py) | e0f03595d3bcf92506a2178c5b480e762856dc0a478c2bcc83dd62ea305fed57 |
| [stage147-active.csv](stage147-active.csv) | 664e9fb0a3d401dc5eba07227a298226dfc6463d1515cfe2d62bd23cb6dcd8f6 |
| [stage147-sample.json](stage147-sample.json) | 7ff46e0e18f468f4f238fe246dfa183a49965de8746043d31d558c4f8d7e4859 |
| [layer25-reserve-support.csv](layer25-reserve-support.csv) | 4bbe6440b67554b667e09be6d6b8dd19e773e8b054a86c507b908bdb6dd108a0 |
| [stage147-certificate.json](stage147-certificate.json) | e7dc52e7a50d0102794ed05576289bfe48603d010dcc7cb86e24027ca0663f78 |
| [frozen25-prefix.csv](frozen25-prefix.csv) | af10935ae4f9df0878b0a9284d048e0eced2e01211018ee35ad3cc3f981f6748 |
| [frozen25-tail.csv](frozen25-tail.csv) | 464826d62d466b4387355bb3d60c16fef5ed8766b62bdbdbb464aec4be5419cf |
| [frozen25-certificate.json](frozen25-certificate.json) | 9368e9bf7bb4b6a8026def32150a19f7adbce3c257aaff6270caece465568f12 |
| [complex_review.py](complex_review.py) | c084726576384100cf03a31c4f2ccb87bff594f7e146d7de6aff8aed44902b6e |

The imported earlier primal source retains SHA-256 7a087a8cafc007efa5af74aa96ed5fa250ac498880a15791870682c650b64c74. Both complete certificate hash maps were checked before independent execution.

The [report](README.md) was checked against the source and numerical evidence. A wording correction distinguishes a positive final reserve from a componentwise-positive reserve correction; no numerical or mathematical change was needed.

This is an independently verified compatible pair of finite prefix stages. Arbitrary-stage continuation, full modularity, the all-real-\(a\) quantifier, and the determination of \(\kappa_*\) remain unresolved. Only this review note and its retained verifier were edited by the reviewer; no numerical artifact was modified and no commit was made.
