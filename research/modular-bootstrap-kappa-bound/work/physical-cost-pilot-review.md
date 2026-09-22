# Physical cost pilot review

Date: 2026-09-22. This is an independent mathematical audit of [verify-physical-cost.py](../output/verify-physical-cost.py) against [physical-cost-gram.md](../output/physical-cost-gram.md). A second reviewer independently checked the special-function formula, transformed source integration, endpoint, and complex analyticity requirements. The final reviewed canonical script SHA-256 is `ac22a9eec3db264777d749771211ae9c33ec64c317ba5d8f14819a01d285b124`; the runtime was python-flint 0.9.0 with FLINT 3.6.0.

## Verdict

The mathematical pipeline is accepted, subject to the analytic premises explicitly recorded in its output. In particular, the script computes a rigorously enclosed denominator-one source vector, encloses its norm for the exact positive Gram matrix, and transfers that norm to the actual vacuum source by a valid componentwise remainder estimate. The published cost bounds follow from the previously proved physical \(L^1/L^2\) comparison. No normalization, spin multiplicity, endpoint, or callback analyticity defect was found.

The first result, [physical-cost-4-certificate.json](../output/physical-cost-4-certificate.json), certifies the safe rounded statement

\[
2.00\times10^{-18}<W_{4,200}<3.02\times10^{-14}.
\tag{1}
\]

This is the critical relative reserve for matching the five exact physical moments of the actual vacuum-only, all-spin low source by a scalar shell profile. It is not a threshold, full Schur-energy, modular-repair, or spectrum certificate, and one finite value of \(a\) does not prove a growing-degree asymptotic statement.

The later run [physical-cost-12-certificate.json](../output/physical-cost-12-certificate.json), with \(a=200\), \(N=12=\lfloor a/16\rfloor\), also reports rigorously separated final balls, giving

\[
1.77063\times10^{-8}<W_{12,200}<3.80929\times10^{-4}<1.
\tag{2}
\]

The format-2 reruns retain full working precision in the saved balls. Independent replay of the saved Gram matrix and source data reproduces both certificates. An initial serialization limitation was detected and corrected before acceptance; the details are recorded below.

## Exact integrand

For \(\lambda=\pi a\), \(c=\lambda/2\), and nonnegative integer order \(n\), the script uses

\[
Q_n(x)=\frac{c^n}{n!}\,{}_0F_1(n+1;c^2x),\qquad
P_n(x)=x^nQ_n(x),\qquad d_n=I_n(\lambda)-I_{n+1}(\lambda).
\]

These are exactly the entire continuation of \(x^{-n/2}I_n(\lambda\sqrt x)\) and its \(x^n\) multiple. The returned window is

\[
f_n(x)=\frac{P_n(x)-Q_{n+1}(x)}{d_n}
-\frac{P_{n+1}(x)-Q_{n+2}(x)}{d_{n+1}}.
\]

The order range supplies every Bessel function needed in this formula and its uniform bound. Positivity of all normalizers is checked by strict Arb interval comparison. Direct Bessel evaluations independently overlap this hypergeometric formula at representative shell, source, and endpoint arguments, including the exact cancellation at \(x=1\).

Under \(E=a(1-x)/4\), the scalar measure satisfies \(|d\omega_0|=dx/(1-x)\). Therefore

\[
k_n(x)=\frac{\epsilon_0 e^{2\pi a\sqrt{1-x}}}
{(1-x)[a(5-x)/4+1]^{10}}f_n(x)
=\rho_a(x)h_n(x).
\]

There is no missing \(a/4\) Jacobian. The integrand for the Gram matrix is \(k_i k_j\), so it contains the square of the physical weight, as required by equation (1) of the Gram note. Computing one triangular half and copying it preserves symmetry of the enclosures.

Set

\[
\chi(v)={}_0F_1(3/2;\alpha_a^2v/4)
{}_0F_1(3/2;(\alpha_a')^2v/4).
\]

Since \(\alpha_a\alpha_a'=2\pi^2\), the denominator-one numerator is exactly

\[
q^{(1)}_{a,J}(E)=32\pi^4(E^2-J^2)\chi(E+J)\chi(E-J).
\]

On the scalar row, division by \(E\) leaves \(32\pi^4E\chi(E)^2\,dE\), regular at zero. For \(J>0\), the change of variable \(E=\sqrt{J^2+t^2}\) gives \(d\omega_J=dt/E\), hence the script's \(32\pi^4t^2\chi(E+J)\chi(E-J)/E\). The endpoint \(t=0\) is regular. The row \(J=b=a/10\) has zero length and zero continuous mass. The positive-spin multiplicity two is correct because this source and the energy-only windows are even in \(J\). Thus every source row is accounted for once.

## Validated integration and inverse

The callback contract requires branch operations to honor `analytic=True` on complex balls, even when the real integration path does not cross a branch cut. Both variable square roots, in the shell weight and nonzero-spin energy, explicitly forward that flag. The window and χ expressions are entire; their powers are integer powers. Their fixed positive hypergeometric denominator parameters cannot hit a parameter pole. Ordinary division returns nonfinite balls when an integration disk meets a pole. The source endpoint square root is evaluated as an enclosing ball outside the callback, and the FLINT integrator propagates endpoint uncertainty. These uses agree with the [official callback documentation](https://python-flint.readthedocs.io/en/latest/acb.html#flint.acb.integral) and the [pinned wrapper implementation](https://github.com/flintlib/python-flint/blob/0.9.0/src/flint/types/acb.pyx).

The exact integrals are real by their displayed real formulas. Accordingly, taking the real component of a finite complex enclosure is sound. The additional check that the imaginary ball contains zero is a consistency check; it would not by itself establish mathematical reality.

The pinned wrapper discards the FLINT convergence-status return. Thus `tolerance_bits` is a requested target, not a guarantee that every returned ball attained that accuracy. This does not invalidate a finite enclosure. The actual ball widths and subsequent strict interval inequalities control validity of the result.

`arb_mat.inv()` is the validated inverse operation, with its default failure on a matrix whose invertibility cannot be certified; no approximate inverse or midpoint solve is used. See the [official inverse documentation](https://python-flint.readthedocs.io/en/latest/arb_mat.html#flint.arb_mat.inv). The exact matrix is positive definite by the physical independence theorem. Positive diagonal entries of the interval inverse are useful diagnostics, but they do not independently prove positive definiteness. The script correctly lists the analytic Gram positivity premise.

## Remainder and cost bound

Let \(G\) denote the exact Gram matrix, \(b^{(1)}\) the exact denominator-one vector, and \(b=b^{(1)}+\delta b\) the actual vacuum vector. For source arguments \(0\le x\le1\), positivity of the defining series gives

\[
|f_n(x)|\le K_n:={I_n+I_{n+1}\over d_n}
+{I_{n+1}+I_{n+2}\over d_{n+1}}.
\]

The inherited pointwise remainder estimate and cumulative spin measure bound imply

\[
|\delta b_i|\le T K_{32+i},\qquad
T=1536ab^2e^{2\pi\sqrt{ab}}.
\]

Crucially, the scalar remainder retains its factor \(E\) before integration against \(dE/E\). There is no artificial logarithmic divergence at the scalar origin. The exact coefficient \(1536=512\cdot3\) uses the stated all-spin cumulative bound.

Applying the triangle inequality in the positive norm \(\|z\|_{G^{-1}}\) to the coordinate vectors gives

\[
\|\delta b\|_{G^{-1}}
\le T\sum_{i=0}^N K_{32+i}\sqrt{(G^{-1})_{ii}}
=:\mathcal E.
\tag{3}
\]

This includes arbitrary off-diagonal cancellation; entrywise positivity of \(G^{-1}\) is not assumed. With \(B_1=\|b^{(1)}\|_{G^{-1}}\), it follows that

\[
(B_1-\mathcal E)_+\le\|b\|_{G^{-1}}\le B_1+\mathcal E.
\]

The comparison in the Gram note therefore proves exactly the quantities used by the script:

\[
5(B_1-\mathcal E)\le W_{N,a}
\le2\sqrt{M_{N,a}}(B_1+\mathcal E),
\qquad M_{N,a}=6(D+1)(5D+a+4)(1+D^2),\quad D=2N+66.
\tag{4}
\]

The lower bound is asserted only after its whole ball is strictly positive. This argument is a componentwise application of the remainder estimate; it does not depend on assuming that the higher-denominator source has the same direction as \(b^{(1)}\).

## Explicit profile addition

The subsequent explicit-output corollary (34)–(39) of the Gram note and the corresponding profile upper-bound calculation have also been checked. For the actual source vector \(b\), set \(u=G^{-1}b\) and \(z=\sum_i u_i k_i\). Then

\[
\int_I z k_j\,dx=b_j,\qquad \|z\|_2^2=b^{\mathsf T}G^{-1}b.
\]

Thus the scalar output \(r(E)=H_{a,0}(E)z(1-4E/a)\), zero off the specified scalar shell, matches the required actual moments exactly. It is not necessary to recover a weighted \(L^1\) dual optimizer. If \(P=\|z\|_\infty\), the derivative bound \(\|z'\|_\infty\le M P\) implies \(|z(x_0\pm t)|\ge P(1-Mt)\) on one side of a maximizer for \(0\le t\le1/M\). Such a side exists because \(M>2/\ell\). Integrating its square gives

\[
\|z\|_2^2\ge P^2/(3M),\qquad
\|r/H\|_\infty\le\sqrt{3M}(B_1+\mathcal E).
\]

This improves the certified upper bound for this particular explicit construction by a factor \(\sqrt3/2\) compared with (4). Using \(G^{-1}b^{(1)}\) alone would match only the denominator-one target; the stated actual-source correction has relative norm at most \(\sqrt{3M}\mathcal E\). Neither the construction nor that small correction establishes the full threshold or Schur-energy requirements.

## Serialization and independent replay

`ball_data` initially used `value.str(50, more=True)`. This is an enclosing decimal representation with the radius retained, rather than a midpoint cast to an ordinary float. The official [Arb string documentation](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.str) explicitly permits the binary-decimal round trip to enlarge the enclosure. Consequently `relative_accuracy_bits` describes the original internal ball, not necessarily the weaker ball reconstructed from its 50-digit string.

Each saved `actual_cost_lower_bound` or `actual_cost_upper_bound` is a ball enclosing a bound expression in (4), not a small ball containing \(W\) itself. The safe statement uses the lower endpoint of the former and upper endpoint of the latter. Similarly, `quadratic_remainder_norm_upper` encloses the upper-bound expression \(\mathcal E\). The boolean `actual_cost_below_one` uses a strict comparison of the entire upper-bound ball and is rigorous.

For the \(N=4\) artifact, independent parsing and inversion of the serialized Gram balls at 512-bit precision succeeded. All serialized row sums overlap their source totals, the stored Gram strings are symmetric, and a fresh calculation of \(B_1\), \(\mathcal E\), and both bounds overlaps the reported intervals. In particular,

\[
B_1\approx4.0083615575957581\times10^{-19},\qquad
\mathcal E\approx4.8473176996711334\times10^{-120},
\]

and the replay independently certifies (1). A second replay of the precision-preserving format-2 rerun at 512 bits also passes. The accepted format-2 artifact has SHA-256 `7f0cdd4ac941835adb5f7c534aee73c204a046b676a637618a2f8fd4185a2de6`.

For the initial \(N=12\) artifact, reconstructing its 50-digit Gram entries and requesting an inverse at 768 bits failed certification. Increasing arithmetic precision could not restore discarded input information. The script was consequently changed to serialize at the working decimal precision plus 20 guard digits, record the FLINT backend version, distinguish internal accuracy metadata, and explain the requested integration tolerance. It was then rerun, producing a format-2 artifact.

The revised \(N=12\) artifact passed two independent arithmetic replays at 768 bits: the script's new replay mode, and a separate calculation rebuilding the inverse, source norm, componentwise remainder, and all three final bounds directly from the saved matrix/source balls. Every recomputed expression overlaps the corresponding stored ball; source row sums and Gram symmetry also pass. The source norm retains about 49 accuracy bits after this reconstruction. In particular, the stored data independently certify

\[
1.77063\times10^{-8}<W_{12,200}<3.80929\times10^{-4},
\qquad
\|r/H\|_\infty<3.2990\times10^{-4}<10^{-3}.
\tag{5}
\]

The accepted format-2 \(N=12\) artifact has SHA-256 `264b7a8e31635c27eed648e84df4bdacda2dc0083a80faf1636dfc5bcc506890`. This resolves the raw-data replay limitation. The replay rechecks interval linear algebra and remainder transfer; its integral input balls remain certified by the audited validated quadrature run rather than being reintegrated during replay.

The reported integral counts also match the loops: 115 for \(N=4\) and 351 for \(N=12\), namely the independent Gram entries plus 20 nonzero-length source integrals per moment. These checks do not constitute a proof of any asymptotic degree regime or of feasibility of the full repair problem.
