# Protection geometry and the golden certificate

Date: 2026-09-22. This note audits non-homothetic protection sets while retaining the canonical kernel, the original gap-removal source, and the existing method of bounding a global correction coefficient before comparing it with the minimum exterior vacuum action. It uses the analytic premises of [the sharp inverse theorem](inverse-rate.md), including its source-specific overlap and energy argument, and the [rate calculation](rate.md). No additional modular-completion theorem for arbitrary sets is assumed.

Within this class, the shaped set is already optimal on the exponential scale. Asymmetric spin cutoffs, holes, and energy-dependent boundaries cannot improve the golden sufficient exponent through this global estimate. The result does not prohibit a better spatially varying relative-error bound for the same repair, nor a different initialization or prescribed source.

## Object and certificate class

Write

\[
u(E,J)=\frac{E+\sqrt{E^2-J^2}}2,
\qquad S(E,J)=2\sqrt{u(E,J)},
\qquad \Omega_B=\{u\le B\}.
\tag{1}
\]

Thus the leading vacuum action at a point is \(4\pi\sqrt{au(E,J)}\). All sets lie in the pure cone \(E>0\), \(E\ge|J|\), with integer J and the inherited reference measures \(d\omega_0=dE/E\), \(d\omega_J=dE/\sqrt{E^2-J^2}\).

Fix \(\kappa>0\), \(b=\kappa a\), and the original signed gap-removal source

\[
\nu_a=-\mathbf1_{0<E\le b}\mu_a^{\mathrm{base}}.
\]

This is the source in equations (35)–(43) of the sharp inverse theorem; its vacuum formula, smaller remainder, and polynomial theta mass are inherited. The source is held fixed when the protection set changes. Let \(K_a\) be any measurable protection set containing the entire rectangle \(\mathcal E_b=\{0<E\le b\}\), including the source atoms, and suppose \(K_a\subset\mathcal E_{La}\) for some finite L fixed in a but allowed to depend on the protection family. No symmetry, row convexity, or homothety is required. On its Hilbert space set

\[
P_{K_a}=I+\mathbf1_{K_a}\mathcal R\mathbf1_{K_a},
\quad h_{K_a}=\mathbf1_{K_a}\mathcal R\nu_a,
\quad Q_{K_a}=\langle h_{K_a},P_{K_a}^{-1}h_{K_a}\rangle.
\tag{2}
\]

The inherited positive coercive compression on the enclosing finite energy band gives positivity and invertibility of \(P_{K_a}\). Kernel smoothing puts \(h_{K_a}\) in the Hilbert space even when the source has atoms. The scalar threshold remains separate. Writing \(f_K=P_K^{-1}h_K\), Q is \(\langle f_K,P_Kf_K\rangle\), the energy of the low solve driven by \(\mathcal R\nu_a\). It is not the total compact-seed quadratic form \(\langle\nu_a,P_K^{-1}\nu_a\rangle\); the latter may not even be a Hilbert pairing for an atomic source. A complete seed can also include the direct prescribed source, anchor, and high-region components. No identification of these energies, or monotonicity for the complete seed energy, is asserted.

Define the normalized exterior action floor

\[
\beta_a=\operatorname*{ess\,inf}_{(E,J)\notin K_a}\frac{u(E,J)}a,
\qquad \beta_a\longrightarrow\beta>0.
\tag{3}
\]

The essential infimum is appropriate for a continuum numerator. A pointwise condition at omitted boundary atoms can only impose an additional restriction. Since \(E/2\le u\le E\), the stated class has \(\kappa/2\le\beta\le L\). Equation (3) means that every \(\Omega_{(\beta-\eta)a}\), with fixed \(0<\eta<\beta\), is contained in \(K_a\) modulo reference-null sets for sufficiently large a. Closed-boundary inclusion is not asserted.

The optimistic global-energy objective is

\[
\mathfrak F(K)=
\liminf_{a\to\infty}\frac{\log\sqrt{Q_{K_a}}}{4\pi a}
-\sqrt\beta.
\tag{4}
\]

This is a relaxation of a certificate that first bounds the complete correction by a single global coefficient \(A_a(E+2)^m\), with \(A_a\ge e^{-o(a)}\sqrt{Q_{K_a}}\), and then compares that coefficient with the minimum exterior vacuum action. Fixed powers and the reserve's polynomial factors do not change (4). An anchor amplitude may carry an additional exponential cost; any such nonnegative contribution to the absolute estimate can only worsen this relaxed objective. The class includes the absolute energy/anchor estimate used for the shaped construction. It excludes an estimate that keeps the correction's output dependence sufficiently precisely to avoid paying its largest coefficient at the weakest vacuum point.

## Variational monotonicity

For a fixed source and two protection sets \(K_1\subset K_2\) modulo reference-null sets,

\[
Q_{K_1}\le Q_{K_2}.
\tag{5}
\]

Indeed, the positive quadratic variational formula is

\[
Q_K=\sup_{f\in\mathcal H_K}
\left(2\operatorname{Re}\langle f,\mathcal R\nu_a\rangle
-\langle f,(I+\mathcal R)f\rangle\right).
\tag{6}
\]

Extending f by zero identifies the smaller admissible space with a subspace of the larger one, and both the linear term and quadratic form are unchanged. This proof uses the actual source energy; it does not compare two possibly loose upper bounds. It is also why changing the source while changing K would invalidate the comparison.

## Rectangle energy lemma

For every fixed \(0<\kappa\le\alpha<\infty\), let \(B=\alpha a\). Then the rectangular and shaped source energies have the same rate:

\[
\boxed{
\lim_{a\to\infty}\frac{\log\sqrt{Q_{\mathcal E_B}}}{a}
=\lim_{a\to\infty}\frac{\log\sqrt{Q_{\Omega_B}}}{a}
=4\pi M(\kappa,\alpha),}
\tag{7}
\]

where

\[
M(\kappa,\alpha)=\max_{0\le x\le\kappa}
\left(\sqrt x+\sqrt{\alpha(\alpha-x)}\right).
\tag{8}
\]

The source-specific theorem was stated for \(0<\kappa<\alpha<1\). Two extensions and the rectangle comparison justify (7).

First, the restriction \(\alpha<1\) was used in the source-overlap proof only to obtain \(M-\alpha>0\). For arbitrary fixed \(\alpha\ge\kappa>0\), choose \(0<x<\min(\kappa,1)\). Then

\[
\sqrt{\alpha(\alpha-x)}\ge\alpha-x,
\qquad M-\alpha\ge\sqrt x-x>0.
\tag{9}
\]

All other estimates in that proof use fixed positive ratios, the vacuum formula, and polynomial mass bounds. The shaped energy upper estimate from round 11 also has no condition \(B<a\).

Second, the endpoint \(\kappa=\alpha\) does not put the source saddle at the Bessel transition. Its maximizer is

\[
x_* =\frac{\alpha}{1+\alpha}<\alpha,
\qquad M(\alpha,\alpha)=\sqrt{\alpha(1+\alpha)}.
\tag{10}
\]

For completeness the explicit witness \(v_B\) from the sharp inverse theorem obeys the uniform bound

\[
|v_B(E)|\le\operatorname{poly}(B)
\exp\!\left[-4\pi B+4\pi\sqrt{B(B-E)}\right]
\quad(0\le E\le B).
\tag{11}
\]

To check the endpoint, use \(I_k(z)/z^k\le e^z/(2^k k!)\) for integer \(k\ge0\), \(z\ge0\), with the quotient continued at zero. The power series bounds that quotient by \(I_0(z)/(2^k k!)\), and \(I_0(z)\le e^z\). Apply this to both terms in the witness's exact Hankel-transform formula, and use its normalization \(d_k(4\pi B)^{-1}=\operatorname{poly}(B)e^{-4\pi B}\). Thus (11) holds through \(E=B\). On a fixed macroscopic neighborhood of (10), the witness has the strictly positive leading coefficient already proved in the sharp inverse theorem. The endpoint and near-zero portions have strictly smaller rates after choosing sufficiently small neighborhoods. The nonleading vacuum remainder has a strict exponent deficit, while the theta term is polynomial. Consequently the same signed-source cancellation argument gives

\[
\lim_{a\to\infty}\frac1a
\log|\langle V_B,\nu_a\rangle|
=4\pi\bigl(M(\kappa,\alpha)-\alpha\bigr)
\quad(0<\kappa\le\alpha),
\tag{12}
\]

where \(V_{B,J}(E)=v_B(E)\) on every spin row.

Finally truncate this witness on the rectangle: \(U=\mathbf1_{\mathcal E_B}V_B\), \(W=V_B-U\). The exact null identity and the all-spin tail bounds give

\[
0\le\langle U,P_{\mathcal E_B}U\rangle
=\langle W,(I+\mathcal R)W\rangle
\le e^{-8\pi\alpha a+O(\log a)}.
\tag{13}
\]

The proof of the inherited tail bound uses only \(E\ge B\), not the shape of \(\Omega_B^c\), so it applies to this rectangle. Kernel symmetry gives

\[
\langle U,h_{\mathcal E_B}\rangle
=-\langle V_B,\nu_a\rangle-\langle W,\mathcal R\nu_a\rangle.
\]

The second term has rate at most \(4\pi(\sqrt\kappa-\alpha)\), by the same weighted all-spin tail estimate as equation (41) of the sharp inverse theorem. It is strictly smaller than (12): \(M>\sqrt\kappa\) when \(\kappa<\alpha\), and (10) proves it at equality. Energy Cauchy–Schwarz with (13) proves the lower rate in (7). Since \(\mathcal E_B\subset\Omega_B\), (5) and the inherited all-q shaped upper estimate prove the matching upper rate when \(\kappa<\alpha\). At \(\kappa=\alpha\), use instead \(\Omega_{\alpha a}\subset\Omega_{(\alpha+\eta)a}\) for fixed \(\eta>0\), apply the strict-inequality upper result, and let η decrease to zero. Taking fixed \(q>4\pi\) down to \(4\pi\) after the large-a limit is legitimate for this energy, which does not depend on the auxiliary proof geometry or anchor.

The rectangle lemma and both parameter extensions were independently checked. No new contour asymptotic or finite spin truncation is involved.

## Geometry optimization

**Theorem.** For every protection family in the class above,

\[
\liminf_{a\to\infty}\frac{\log\sqrt{Q_{K_a}}}{4\pi a}
\ge
\begin{cases}
M(\kappa,\beta),&\beta>\kappa,\\
\sqrt{\kappa(1+\kappa)},&\beta\le\kappa.
\end{cases}
\tag{14}
\]

For \(\beta>\kappa\), take \(0<\eta<\beta-\kappa\). The inclusion \(\Omega_{(\beta-\eta)a}\subset K_a\) holds almost everywhere for sufficiently large a. Apply (5) and (7), then let η decrease to zero using continuity of M. For \(\beta\le\kappa\), use \(\mathcal E_{\kappa a}\subset K_a\), (5), and (7) at \(\alpha=\kappa\). This also deals with the important case in which an asymmetric set protects the complete gap but its weakest exterior vacuum action is below the scalar gap action.

In particular, the exact optimization of the relaxed objective is

\[
\boxed{
\inf_K\mathfrak F(K)
=\inf_{\alpha\ge\kappa}
\left[M(\kappa,\alpha)-\sqrt\alpha\right].}
\tag{15}
\]

For \(\beta\le\kappa\), (14) gives at least
\(\sqrt{\kappa(1+\kappa)}-\sqrt\kappa\), which is the expression on the right at \(\alpha=\kappa\). For \(\beta>\kappa\), it gives the same expression at \(\alpha=\beta\). Conversely every shaped family \(K_a=\Omega_{\alpha a}\), \(\alpha\ge\kappa\), belongs to the class, has exterior floor α, and attains that expression by (7). No existence of a minimizing arbitrary set is needed.

The scalar maximization and golden calculation in the rate theorem now give

\[
\inf_K\mathfrak F(K)<0
\quad\Longleftrightarrow\quad
0<\kappa<\kappa_g,
\qquad
\kappa_g=\frac{5\sqrt5-11}{2}.
\tag{16}
\]

Indeed the \(\alpha=\kappa\) value is strictly positive. For \(\alpha>\kappa\), an interior source saddle gives \(M=\sqrt{\alpha(1+\alpha)}>\sqrt\alpha\). In the endpoint branch put \(t=\sqrt{\kappa/\alpha}\); negativity is equivalent to

\[
\kappa<\frac{t^2(1-t)}{1+t},\qquad0<t<1.
\]

The unique maximizing t is \((\sqrt5-1)/2\), with maximum \(\kappa_g\). At the limiting equality the shaped parameter is \(\alpha=\sqrt5-2\). The existing fixed-q family approaches this value from \(q>4\pi\); this does not assert an endpoint repair estimate or endpoint spectrum.

## Scope of the obstruction

The theorem optimizes a functional geometry problem for the actual canonical source energy. It is stronger than observing that one chosen pointwise majorant fails on an asymmetric domain. Nevertheless it only excludes improving the leading exponent of the stated global-energy/minimum-vacuum certificate.

It does not show that an actual complete correction is too large at the weakest exterior point. Its large energy could appear where the vacuum is stronger, and the inverse and anchor terms could cancel in the final output. The spatially varying relative norm studied in [relative control](relative-control.md) is a different objective. Estimates retaining that spatial information, or changing the fixed source through shell prescription or initialization, lie outside (15). So does a repair estimate that avoids paying \(\sqrt{Q_K}\) as its global coefficient. No construction or universal spectral upper bound follows from (16).

The result is analytical. It uses all integer spins and the inherited cumulative reference-measure bounds; there is no numerical shape search or finite-dimensional optimization to mistake for a proof.


A separate [root review](../work/threshold-geometry-review.md) records the domain, quantifier, and objective checks for this result.
