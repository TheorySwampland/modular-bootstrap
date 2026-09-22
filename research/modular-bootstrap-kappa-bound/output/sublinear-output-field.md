# Superexponential direct field on a sublinear output band

Date: 2026-09-23. Linear ordinary moment matching, together with the scalar rank equation and finite exponential ordinary total variation, makes the complete direct field superexponentially small on every output band \(e\le D_a=o(a)\). The statement is uniform in every physical output spin and does not depend on the detailed shell geometry or a particular interpolation formula. It therefore survives the already constructed angular corrections when their ordinary moments and rank equation are retained.

The proof uses the actual complete arithmetic kernel. It makes no source replacement, does not infer small full-band inverse energy, and does not evaluate a finite field center. Output energies proportional to a remain outside this conclusion.

## Statement and domain

Let \(a\to\infty\), \(C=a/4\), and \(U=a/2\). Let \(f_a\in\mathcal H_C\) be an ordinary numerator with physical support

\[
0<E\le U,\qquad J\in\mathbb Z,\qquad |J|\le E.
\]

Its reference measures are \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) on nonzero rows. Assume its actual ordinary total variation obeys

\[
T_a:=\sum_J\int |f_{a,J}(E)|\,d\omega_J(E)<\infty,
\qquad
\limsup_{a\to\infty}\frac1a\log T_a<\infty.
\tag{1}
\]

Let \(L=L(a)\ge0\) be integral with \(\liminf L/a>0\), and assume

\[
\int E^k f_{a,J}(E)\,d\omega_J(E)=0
\quad(0\le k\le L,\ J\in\mathbb Z),
\qquad
\langle g_C,f_a\rangle=0,
\quad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\tag{2}
\]

All ordinary moments exist by (1) and the bounded input energy. The scalar constant equation in (2) is an ordinary mass condition, not a Hilbert test at the origin.

For any real \(D_a\ge0\) with \(D_a/a\to0\), let

\[
\mathcal B_{D_a}=\{(e,s):0<e\le D_a,\ s\in\mathbb Z,\ |s|\le e\}.
\]

For sufficiently large a, \(D_a<C\), so this entire physical band lies in \(\Omega_C\). Then

\[
\boxed{
\lim_{a\to\infty}\frac1a
\log\|\mathbf1_{\mathcal B_{D_a}}R_Cf_a\|_{\mathcal H_C}
=-\infty.
}
\tag{3}
\]

Here and below \(\log0=-\infty\). In fact the same conclusion holds for \(\sup_{(e,s)\in\mathcal B_{D_a}}|(R_Cf_a)_s(e)|/e\), with the supremum over an empty band defined as zero. The conclusion permits shrinking, bounded, or growing sublinear bands; their eventual starting scales can depend on the chosen function \(D_a\).

## Exact kernel reduction

Use the canonical decomposition in [row kernel residual](row-kernel-residual.md), (3):

\[
R_{sJ}(e,E)=12\mathbf1_{s=J=0}\sqrt{eE}
+2\mathbf1_{sJ\ne0}Z_{s,J}(1/2)+K_{sJ}(e,E),
\]
\[
K_{sJ}(e,E)=2\sum_{q\ge1}\frac{S(s,J;q)}q
\left[
\cos\frac{2\pi\sqrt{(e+s)(E+J)}}q
\cos\frac{2\pi\sqrt{(e-s)(E-J)}}q-1
\right].
\tag{4}
\]

The individual cosines mean their entire even power series. The row mass equations remove the continued central term, and the g equation removes the scalar rank term. Therefore \(R_Cf_a=K_Cf_a\) exactly. The scalar rank term could not be bounded by the output factor e used below without this cancellation.

For fixed physical output \(e\ge|s|\) and input row \(|J|\le U\), the intact bracket series is entire in the complex input energy z. Indeed, on \(|z|\le R\),

\[
|z\pm J|\le R+U,\qquad
\sum_{\pm}\left|\operatorname{Im}
\frac{2\pi\sqrt{(e\pm s)(z\pm J)}}q\right|
\le\frac{4\pi\sqrt{e(R+U)}}q.
\]

This follows from \(\sqrt{e+s}+\sqrt{e-s}\le2\sqrt e\) and \(|\operatorname{Im}\sqrt z|\le\sqrt{|z|}\); no branch is needed for the entire cosine series. The inequalities \(|\cos z|\le e^{|\operatorname{Im}z|}\) and \(|\cos z-1|\le|z|^2e^{|\operatorname{Im}z|}/2\) bound the intact product bracket by

\[
\frac{4\pi^2e(R+U)}{q^2}
\exp\left\{\frac{4\pi\sqrt{e(R+U)}}q\right\}.
\]

Using \(|S(s,J;q)|\le q\), the canonical factor 2, and \(\sum q^{-2}=\pi^2/6\), gives local normal convergence and the exact finite bound

\[
\boxed{
\sup_{|z|\le R}|K_{sJ}(e,z)|
\le C_K e(R+U)\exp\{4\pi\sqrt{e(R+U)}\},
\qquad C_K=\frac{4\pi^4}{3}.
}
\tag{5}
\]

The argument retains the entire arithmetic sum and the output factor e. The complex input circle may pass through values below a nonzero row's physical opening. This is legitimate analytic continuation of the kernel; the actual numerator is integrated only on its physical row.

## Growing input circle and ordinary moments

For a scale with \(D=D_a>0\), set

\[
R=\frac{a^2}{D+1},\qquad
\chi=\frac UR=\frac{D+1}{2a},\qquad N=L+1.
\tag{6}
\]

Since \(D=o(a)\), eventually \(\chi\le1/2\). For every output in \(\mathcal B_D\),

\[
e(R+U)\le\frac{D}{D+1}a^2(1+\chi)
\le\frac32a^2.
\]

Let \(P_{sJ,L}(e,E)\) be the degree-L Taylor polynomial at E=0 of the entire kernel \(K_{sJ}(e,E)\). Cauchy's coefficient estimate on the input circle R and the geometric tail imply, for every physical \(0<E\le U\),

\[
|K_{sJ}(e,E)-P_{sJ,L}(e,E)|
\le C_K e(R+U)e^{4\pi\sqrt{3/2}\,a}
\frac{\chi^N}{1-\chi}.
\]

The input row and output point may change the coefficients, but (2) annihilates this polynomial on each row. Pairing the remainder against the actual ordinary measure therefore proves

\[
\boxed{
|(R_Cf_a)_s(e)|\le e\,A_a,
\qquad
A_a=C_K(R+U)T_a e^{4\pi\sqrt{3/2}\,a}
\frac{\chi^{L+1}}{1-\chi}
\quad((e,s)\in\mathcal B_D).
}
\tag{7}
\]

The only input norm in (7) is the finite total variation in (1). No finite total Hilbert reference mass at scalar E=0 is assumed. Local normal convergence justifies the kernel estimates and Taylor coefficients before the ordinary pairing; no divergent constant term from the arithmetic sum is integrated separately.

## Output norm and rate

The scalar contribution to \(\|e\|_{\mathcal B_D}^2\) is \(D^2/2\). For each nonzero integer s with \(|s|\le D\),

\[
\int_{|s|}^{D}\frac{e^2}{\sqrt{e^2-s^2}}\,de
\le D\int_{|s|}^{D}\frac e{\sqrt{e^2-s^2}}\,de
=D\sqrt{D^2-s^2}\le D^2.
\]

Thus, including bands with \(D<1\),

\[
\|e\|_{\mathcal B_D}\le D\sqrt{1+2\lfloor D\rfloor},\qquad
\boxed{
\|\mathbf1_{\mathcal B_D}R_Cf_a\|
\le D\sqrt{1+2\lfloor D\rfloor}\,A_a.
}
\tag{8}
\]

An estimate by a constant times \(D^{3/2}\) would not be valid for all shrinking bands, so it is not used here.

For large a, \(R+U\le(3/2)a^2\), \(D\le a\), and \((1-\chi)^{-1}\le2\). All factors in (7)–(8), other than \(T_a\), the displayed exponential and \(\chi^{L+1}\), have polynomial upper bounds even if D tends to zero. Therefore

\[
\frac1a\log A_a
\le O(1)+\frac{L+1}{a}\log\frac{D_a+1}{2a}
+O(\log a/a)\longrightarrow-\infty.
\tag{9}
\]

The positivity of \(\liminf L/a\) and \((D_a+1)/a\to0\) prove this limit. Equation (8) proves (3). If \(D_a=0\) on any scales, both asserted field quantities are zero there and the same conclusion holds.

For example, if \(L=\lfloor\theta a\rfloor\), \(\theta>0\), the finite formula gives

\[
\begin{array}{ll}
D_a=a^\rho,\ 0\le\rho<1:
&\log\|\mathbf1_{\mathcal B_{D_a}}R_Cf_a\|
\le-\theta(1-\rho)a\log a+O(a),\\[2mm]
D_a=a/\log a:
&\log\|\mathbf1_{\mathcal B_{D_a}}R_Cf_a\|
\le-\theta a\log\log a+O(a).
\end{array}
\tag{10}
\]

These are upper bounds, not asymptotic equalities for the particular profile.

## Application and scope

The [weighted ordinary-plus-g profile](weighted-rank-cost.md), its [one-window thermal augmentation](weighted-thermal-dual.md), and the [growing angular augmentation](weighted-angular-transfer.md) satisfy the required moment and rank equations at degree \(\lfloor18a/25\rfloor\). Their input energies stay below a/2. Their output shells stay away from zero, have polynomially bounded reference mass, and have proved relative reserve bounds of finite exponential rate. Since \(H\le\epsilon_0a^{-10}e^{2\pi a}\) on \(\Omega_C\), and the actual source has finite total variation bounded by a polynomial times \(e^{4\pi a/\sqrt{10}}\), they satisfy (1). Thus (3) applies to the completed ordinary-plus-g-plus-thermal-plus-stated-angular profiles, at their respective eventual scales.

This application does not require the common angular interval to lie inside every shifted ordinary row interval. Only physical support, the upper input energy, actual total variation and the retained equations (2) enter the theorem. The same argument also applies to other previously constructed profiles when those precise hypotheses have been verified.

In particular it covers the fixed-p and nonquantitative diagonal scalar families in [three thermal correction](three-thermal-correction.md), including their stated angular augmentation: the same physical support, ordinary and g equations, and total relative reserve bound supply the hypotheses above. No quantitative growth law for the diagonal number of thermal windows is added.

The result concerns \(R_Cf_a\), not \(R_CP_C^{-1}f_a\). A small sublinear-band field does not control the complementary proportional-energy band, the inverse threshold, the full inverse energy, or spectral feasibility. In particular it does not upgrade the full-band upper rates in [weighted direct field](weighted-direct-field.md) to a rate below \(\pi\). It isolates a sector in which no additional thermal or angular equation is needed for this strong direct-field decay.

## Review

An independent reviewer first rederived the complete arithmetic-kernel constant, growing-circle remainder, and output norm factor, including the scalar-only range \(D<1\). The reviewer then read (1)–(10) in full and checked the canonical growing angular correction's support, rowwise moment preservation, rank cancellation and reserve bound. Both reviews passed without a correction. The full review also checked \(\liminf L/a>0\), zero and shrinking bands, all polynomial prefactors, both quantitative examples, and the distinction between this direct-field conclusion and an inverse-energy estimate. No numerical integration, source replacement, parameter scan or finite field evaluation was performed.

The root reviewer separately read (1)–(10) and the application boundary in full and passed the proof. At canonical promotion, the fixed-p and diagonal thermal applications were checked against their proved support, preserved moment equations and total relative reserve bounds. Promotion changes only local links and these application and review records.
