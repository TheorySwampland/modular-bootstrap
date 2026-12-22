# Constrained canonical frame and coefficient alignment

Date: 2026-09-23. For the actual canonical operator, ordinary degree-\(\lfloor18a/25\rfloor\) matching together with the scalar rank equation removes the forward Taylor range exactly. It also approximates every fixed finite sector of the actual adjoint coefficient range at a rate faster than every fixed exponential in a. The latter assertion holds in the full spin Hilbert norm, not only on a scalar input row. A uniform absolute-column version covers output spins \(o(a)\).

These facts do not yet bound the inverse on the whole matched complement. The remaining problem is a quantitative lower frame bound after quotienting by the matched spectral image. A route through coefficient-space alignment additionally requires quantitative control of the growing Gram matrix. The canonical spectral frame includes a cuspidal sector that is invisible to scalar-output concentration. No new inverse-energy bound or feasible κ is concluded.

## Object and required rate

Put

\[
C=a/4,\qquad D=2C=a/2,\qquad L=\lfloor18a/25\rfloor,\qquad a\ge4,
\]
\[
\mathcal H_C=\bigoplus_{|J|<2C}
L^2\!\left((|J|,C+J^2/(4C)),d\omega_J\right),
\qquad
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}},
\tag{1}
\]

where the scalar measure is \(dE/E\). Let \(P=P_C=I+R_C\) be the canonical positive invertible operator. All physical row energies are at most D. The Hilbert vectors are numerators, not Lebesgue densities.

The restriction \(a\ge4\) suffices for the analytic kernel estimates. Statements involving the constructed profile and its thermal or angular matches start only for sufficiently large a beyond the inherited positive-probe and construction onset in the cited profile theorem.

Let \(\mathcal M_a\) be a finite span of Hilbert rows actually annihilated by the compact profile \(f_a\) in [weighted angular energy](weighted-angular-energy.md), with orthogonal projections \(Q_a\) onto \(\mathcal M_a\) and \(W_a=I-Q_a\). It contains the ordinary row polynomials through degree L, the scalar vector \(g_C=\mathbf1_{J=0}\sqrt E\), the matched thermal row and the matched angular rows. Scalar ordinary constants must be omitted: they do not belong to \(\mathcal H_C\). Positive scalar powers and all nonzero-spin row constants do belong.

For the assertions below about the entire forward Taylor range, include ordinary row polynomials on every physical spin row. On rows where the actual profile vanishes identically these are additional exact matches at no output cost. If the original matched span lists only occupied rows, this enlarges it and gives a sufficient estimate for the actual profile; it does not identify the two compressed inverse norms.

The existing construction proves

\[
\limsup_{a\to\infty}\frac1a\log\|f_a\|<2\pi-\frac1{20}.
\]

Thus the precise target is

\[
\Gamma_a=\|W_aP_C^{-1}W_a\|,
\qquad
\boxed{\limsup_{a\to\infty}a^{-1}\log\Gamma_a\le\frac1{10}.}
\tag{2}
\]

It would imply a strict root-energy rate below \(2\pi\). The sharp unrestricted inverse instead has rate \(2\pi\) in this normalization. Equations (22)–(26) of the cited energy note give this comparison and the corresponding sufficient low-spectrum angle condition. Equation (2) is not assumed or proved here.

## The actual spectral factorization

The canonical positivity proof supplies more than an abstract square root. Its [archived complete proof](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/proof-review.tex), labels eq:cusp-feature, eq:scalar-feature and eq:gram, gives the cusp and Eisenstein analysis map. Write

\[
w(r)=\frac{\pi}{r\sinh\pi r},\qquad
v_{u,J}(E)=\rho_u(J)\cos\!\left(r_u\operatorname{arcosh}(E/|J|)\right)
\quad(J\ne0),\qquad v_{u,0}=0.
\tag{3}
\]

The nonzero-spin Eisenstein feature has the same form with its Eisenstein Fourier coefficient. Its scalar feature is

\[
v_{r,0}(E)=\frac{(2\pi E)^{-ir}}{\Gamma(-ir)}
+\varphi(1/2+ir)\frac{(2\pi E)^{ir}}{\Gamma(ir)}.
\tag{4}
\]

On smooth compact interior tests the analysis map is

\[
\mathcal A_C f=
\left(
\{\sqrt{w(r_u)}\,\langle v_u,f\rangle\}_u,\,
\sqrt{\frac{w(r)}{4\pi}}\,\langle v_r,f\rangle
\right)
\in\ell^2(\text{cusp})\oplus L^2(\mathbb R,dr).
\]

The exact continued pretrace identity gives

\[
\boxed{P_C=\mathcal A_C^*\mathcal A_C.}
\tag{5}
\]

Here the map on all of \(\mathcal H_C\) is the bounded extension from the dense test space, using \(\|\mathcal A_Cf\|^2=\langle f,P_Cf\rangle\). In particular, (4) is not asserted to be a Hilbert vector on the scalar interval: its separate pointwise pairing with an arbitrary scalar \(L^2(dE/E)\) vector need not exist. The continuous component is the Hilbert-space limit of the tested transforms. Its endpoint at \(r=0\) combines the vanishing Eisenstein feature with the singular weight before taking a limit.

The factorization uses the inherited continued pretrace and distributional inverse-Laplace identity, including scalar endpoint distributions. It is not deduced merely from \(P_C\ge0\). The original proof first gives it on a rectangular bounded energy band; zero extension of shaped inputs yields (5). The correction \(+12g_C\otimes g_C\) is already part of (5), coming from moving the spatial constant term to the left. It cannot be removed while preserving a positive frame, as [scalar rank positivity](scalar-rank-positivity.md) shows.

This is a reuse of the archived common analytic proof, with the provenance qualification in [the input description](../input/README.md). It is not a claim that a missing historical review filename is byte-identical to that archive.

## Quotient frame, not a restriction of the form

At each fixed a let \(\mathcal E_a\) be the orthogonal projection in the spectral target space onto \(\mathcal A_C\mathcal M_a\). This image is finite dimensional and closed. Put \(\mathcal A_W=\mathcal A_C|_{\operatorname{ran}W_a}\). The block Schur formula gives

\[
\boxed{
(W_aP_C^{-1}W_a)|_{\operatorname{ran}W_a}
=\left[\mathcal A_W^*(I-\mathcal E_a)\mathcal A_W\right]^{-1}.
}
\tag{6}
\]

Indeed, the quadratic form of the bracket is

\[
\begin{aligned}
\langle w,\mathcal A_W^*(I-\mathcal E_a)\mathcal A_Ww\rangle
&=\inf_{m\in\mathcal M_a}\|\mathcal A_C(w+m)\|^2\\
&=\inf_{m\in\mathcal M_a}\langle w+m,P_C(w+m)\rangle.
\end{aligned}
\tag{7}
\]

Invertibility follows at fixed a from the positive lower bound for \(P_C\). Consequently (2) is equivalent to a lower frame bound with some \(c_a>0\) satisfying \(\liminf a^{-1}\log c_a\ge-1/10\):

\[
\boxed{
\inf_{m\in\mathcal M_a}\|\mathcal A_C(w+m)\|^2
\ge c_a\|w\|^2
\quad\text{for all }w\perp\mathcal M_a.
}
\tag{8}
\]

Equivalently \(P_C\succeq c_aW_a\). A lower bound only for \(\langle w,P_Cw\rangle\) on \(w\perp\mathcal M_a\) does not imply (8), because it leaves the minimization in (7) untreated. The spectral image in (8) is the actual modular cusp-plus-Eisenstein frame; it is not a scalar finite Hankel transform.

For a source supported in a smaller set, the exact support-restricted variant uses the orthogonal projection onto supported vectors satisfying the moments. Its orthogonal complement includes all vectors outside that support, in addition to matched rows. One must then minimize over this larger complement. Dropping its coupling is not justified; [support energy transfer](support-energy-transfer.md) already gives the corresponding supported projection and cross-Gram formula.

## Exact forward alignment and the available operator error

Use precisely the Taylor operator \(F_d\) of [operator compression](operator-compression.md), with transformed variable \(z=\sqrt{e/D}\) and the restored scalar factor z. The actual range calculation in [spin opening module](spin-opening-module.md), equations (11)–(14), gives

\[
\operatorname{ran}F_{2L}\subset\mathcal M_a,
\qquad
W_aF_{2L}=0.
\tag{9}
\]

This uses the scalar rank equation as well as ordinary moments. There is no non-Hilbert scalar constant in the range. Selfadjointness of \(R_C\) then gives the concrete implication

\[
\|R_CW_a\|=\|W_aR_C\|
\le\|R_C-F_{2L}\|\le\tau_{2L},
\]
\[
\tau_d=\frac{\sqrt{1+2D\log(2D)}}{999}
e^{12700D}1000^{-d}.
\tag{10}
\]

However,

\[
\lim_{a\to\infty}\frac1a\log\tau_{2L}
=6350-\frac{36}{25}\log1000>6340.
\tag{11}
\]

Thus this inherited operator bound does not certify useful smallness at the available degree. Its growth is a failure of this upper certificate, not a lower bound for the actual remainder. Increasing d sufficiently makes (10) small but no longer preserves the established inclusion (9).

The symmetric compression space contains both \(\operatorname{ran}F_d\) and \(\operatorname{ran}F_d^*\). The adjoint range has genuinely nonpolynomial coefficient functions, so (9) cannot simply be applied to that full space. The following estimate treats actual adjoint coefficients rather than replacing them by a polynomial envelope.

## Uniform approximation of an actual coefficient

Write the exact canonical kernel as

\[
R_{jJ}(e,E)=Q_{jJ}(e,E)+12\mathbf1_{j=J=0}\sqrt{eE}.
\]

For \(\mathcal C(z)=\cos\sqrt z\), the regular part is

\[
Q_{jJ}(e,E)=2\mathbf1_{jJ\ne0}Z_{j,J}(1/2)
+2\sum_{q\ge1}\frac{S(j,J;q)}q
\left[
\mathcal C\!\left(\frac{4\pi^2(E+J)(e+j)}{q^2}\right)
\mathcal C\!\left(\frac{4\pi^2(E-J)(e-j)}{q^2}\right)-1
\right].
\tag{12}
\]

Define the actual adjoint coefficient

\[
a_{j,r}(E,J)=[e^r]Q_{jJ}(e,E),\qquad r\ge0.
\tag{13}
\]

The continued central term occurs only when \(r=0\) and \(jJ\ne0\). It is constant in the input energy, so its contribution is already in the matched nonzero-row polynomial space. It will be retained exactly, not bounded by an uncontinued denominator series.

Let \(j_*\ge0\), \(J_*=j_*+1\), and take a radius \(R>D\). Uniformly for \(|j|\le j_*\), physical input spins \(|J|<D\), complex \(|e|\le1\), and complex \(|E|\le R\), the noncentral part of (12) has modulus at most

\[
M_a(R,J_*)=
8\pi^2\zeta(2)J_*(R+D)
\exp\!\left(4\pi\sqrt{J_*(R+D)}\right).
\tag{14}
\]

To prove this, choose either square root in each cosine argument and write them as \(z_+\) and \(z_-\). Their moduli obey

\[
|z_\pm|\le\frac{2\pi\sqrt{J_*(R+D)}}q.
\]

The elementary entire-function inequalities \(|\cos z|\le e^{|z|}\) and \(|\cos z-1|\le|z|^2e^{|z|}/2\) imply

\[
|\cos z_+\cos z_--1|
\le\frac{|z_+|^2+|z_-|^2}{2}e^{|z_+|+|z_-|}.
\]

Use \(|S(j,J;q)|\le q\), sum \(q^{-2}\), and bound the exponential by its \(q=1\) value. This proves (14), and also locally normal convergence. It does not use a Kloosterman cancellation estimate.

Cauchy's coefficient estimate on \(|e|=1\) bounds each raw coefficient (13), after subtracting the retained central constant, by the same \(M_a\) on \(|E|\le R\). The bound is uniform in r. Taylor truncation in E through degree L therefore gives a matched row polynomial \(p_{j,r,L}\) with

\[
|a_{j,r}(E,J)-p_{j,r,L}(E,J)|\le\delta_a,\qquad
\delta_a=M_a(R,J_*)\frac{(D/R)^{L+1}}{1-D/R}.
\tag{15}
\]

The exact scalar zero \(Q_{j0}(e,0)=0\) makes the scalar-input Taylor constant vanish. Retaining the E dependence of the same tail gives the stronger scalar bound

\[
|a_{j,r}(E,0)-p_{j,r,L}(E,0)|
\le\delta_a(E/D)^{L+1}.
\tag{16}
\]

Thus the approximant belongs to the matched Hilbert space, including at the scalar origin. Each nonzero row has reference mass at most \(\log(2D)\), and there are at most \(2D\) such rows. Integrating (15)–(16) on the larger rectangular band yields

\[
\boxed{
\|(I-Q_a)a_{j,r}\|
\le\|a_{j,r}-p_{j,r,L}\|
\le\delta_a
\left(\frac1{2(L+1)}+2D\log(2D)\right)^{1/2}.
}
\tag{17}
\]

The formula includes all physical input spins and the full shaped energy interval. It holds at each fixed a for every r. In particular, the coefficient extraction is at the entire numerator's output center \(e=0\), even when that center is outside the physical nonzero-spin row; the reference measure is not analytically continued.

For fixed \(j_*\), choose \(R=a^2\). Equations (14)–(17) prove

\[
\sup_{\substack{|j|\le j_*\\r\ge0}}
\|(I-Q_a)a_{j,r}\|
\le \exp\!\left[-\frac{18}{25}a\log a+O_{j_*}(a)\right].
\tag{18}
\]

More generally let \(j_*(a)=o(a)\), set \(J_*(a)=j_*(a)+1\), and choose \(R=a^2/J_*\). Eventually \(R>D\), and

\[
J_*(R+D)=a^2+\frac{J_*a}{2}=a^2(1+o(1)).
\]

Consequently the uniform absolute-column bound becomes

\[
\boxed{
\sup_{\substack{|j|\le j_*(a)\\r\ge0}}
\|(I-Q_a)a_{j,r}\|
\le
\exp\!\left[-L\log\frac{2a}{J_*(a)}+O(a)\right].
}
\tag{19}
\]

Here the \(O(a)\) may be chosen uniformly once \(J_*/a\le1\). Its displayed exponent divided by a tends to \(-\infty\). This is an absolute bound on the raw coefficients \([e^r]Q\). In particular, it does not say that a normalized high-order coefficient, or a sum with large coefficients, has this distance.

## A fixed normalized sector and the growing Gram gap

Fix a finite collection of the coefficient functions in (13), with j and r independent of a, and remove any linear dependencies as functions on the union of shaped domains. There exists one fixed domain \(\Omega_{C_0}\) on which their Gram matrix is positive definite. Indeed, if no finite domain witnessed independence, the nested kernels of their finite-dimensional Gram matrices would have a nonzero common kernel, giving a global dependence.

Let \(V_a:\mathbb C^m\to\mathcal H_C\) synthesize this fixed collection, and let \(G_a=V_a^*V_a\). Nestedness of the domains gives

\[
G_a\succeq G_{C_0},\qquad
\lambda_0:=\lambda_{\min}(G_{C_0})>0
\quad(C\ge C_0).
\]

With \(Q_{V_a}\) the projection onto their actual span, (18) implies

\[
\boxed{
\|(I-Q_a)Q_{V_a}\|
\le\frac{\sqrt m}{\sqrt{\lambda_0}}
\max_{1\le i\le m}\|(I-Q_a)a_i\|
\le e^{-(18/25)a\log a+O(a)}.
}
\tag{20}
\]

This is normalized operator alignment for a genuine fixed adjoint sector. It uses no global inverse bound. Exact directions already in \(\mathcal M_a\), such as \(g_C\), require no approximation.

For a growing collection the same finite-dimensional calculation instead contains its actual smallest nonzero Gram eigenvalue:

\[
\|(I-Q_a)Q_{V_a}\|
\le
\frac{\sqrt{m(a)}\,\max_i\|(I-Q_a)a_i\|}
{\sqrt{\lambda_{\min}^{+}(G_a)}}.
\tag{21}
\]

For a redundant family use the positive spectrum and the corresponding pseudoinverse; equivalently choose an independent family first. Equation (21) displays the quantitative premise that raw-column bounds do not supply. High-order coefficient columns can themselves be extremely small. Rescaling them by the physical Taylor factor \(D^r\) adds \(r\log D\) to a raw logarithmic error, so uniformity in r in (18)–(19) is not an assertion of uniform normalized control.

The complete canonical compression also contains output spins of order a, for which the gain \(\log(2a/J_*)\) in (19) need not diverge. No sufficiently small full operator remainder at the matched degree, and no lower bound for the growing coefficient Gram eigenvalue strong enough for the target low-spectrum angle, has been established here. The thermal and angular matches can only decrease the left sides, but their precise improvement for these remaining directions has not been evaluated.

## A forward-kernel certificate for the remaining finite block

There is an alternative exact reduction requiring forward kernel data, not entries of the inverse. Let U be an isometry onto the finite matched span, let \(W=I-UU^*\), and define

\[
A=U^*PU,\qquad
H=U^*P^2U-A^2=U^*PWP U\succeq0,
\]
\[
\rho=\|WRW\|,\qquad
\eta=\|A^{-1/2}HA^{-1/2}\|.
\tag{22}
\]

Since \(A\succ0\), the Schur complement on \(\operatorname{ran}W\) is

\[
WPW-WPUA^{-1}U^*PW
\succeq(1-\rho-\eta)I.
\]

Thus

\[
\boxed{
1-\rho-\eta>0
\quad\Longrightarrow\quad
\Gamma_a\le(1-\rho-\eta)^{-1}.
}
\tag{23}
\]

Both finite matrices in (22) are forward canonical-kernel Gram matrices. The number \(\eta\) retains the coupling with the matched subspace; bounding \(\rho\) alone is insufficient. A proof that \(1-\rho-\eta\ge e^{-a/10-o(a)}\) would suffice for (2). No such matrix estimate or kernel evaluation is performed in this note. In particular (11) does not provide the required estimate of \(\rho\).

## Why the cuspidal part cannot be omitted

The exact scalar/spinning decomposition in [round 17](../input/source/round-17/analysis.md), equations (3.7) and (4.2)–(4.3), follows from the same continued pretrace premise. After eliminating the scalar block, the spinning Schur form is

\[
\langle h,\mathscr S_Bh\rangle
=\sum_{\alpha\ {\rm even}}w(r_\alpha)|L_\alpha(h)|^2
+\frac12\|(I-Q_B^{\rm sc})\mathsf C h\|^2
\tag{24}
\]

in the even sector. Here \(\mathsf C\) is the actual mixed scalar-output map, and \(Q_B^{\rm sc}\) is the projection onto the range of that scalar block's analysis operator. It is not a physical energy cutoff or the matched projection \(Q_a\).

The same input gives an exact infinite-dimensional family with \(\mathsf C h=0\). Fix a prime p, set \(U_p=\log p\), and take an even function \(v\in L^2([-U_p,U_p])\), extended by zero. In rapidity coordinates define

\[
h_{\pm p}(p\cosh u)=v(u),\qquad
h_{\pm1}(\cosh u)=-v(u+U_p)-v(u-U_p),\qquad u\ge0.
\tag{25}
\]

All other rows vanish. If \(F(t)=\int_0^\infty v(u)\cos(tu)\,du\), the Eisenstein observations cancel because

\[
p^{-it}\sigma_{2it}(p)=2\cos(t\log p),\qquad
F_{\pm1}(t)=-2\cos(t\log p)F(t).
\]

The support lies in the fixed shaped domain \(\Omega_{p^2/2}\). The map from v to h is injective and bounded. For any fixed a large enough to contain this domain, imposing all the finitely many matched Hilbert equations on (25) still leaves an infinite-dimensional subspace. The scalar rank equation is automatic because h has no scalar row. Hence even after the current ordinary, rank, thermal and finite angular matching, there are nonzero directions on which the entire continuous/Eisenstein frame contribution vanishes.

For a simultaneous Hecke eigenbasis, normalized by \(\rho_\alpha(p)=\lambda_\alpha(p)\rho_\alpha(1)\), their remaining observation is explicitly cuspidal:

\[
L_\alpha(h)=2\overline{\rho_\alpha(1)}
\left[\lambda_\alpha(p)-2\cos(r_\alpha\log p)\right]F(r_\alpha).
\tag{26}
\]

Thus an estimate based solely on a scalar Hankel or prolate frame cannot prove (8) for the actual matched complement. One must control the cuspidal contribution, or obtain the needed full-kernel estimate without splitting the frame. This packet argument does not show that \(\Gamma_a\) violates (2), that these fixed-support packets are asymptotically near-null, or that the actual source has a large projection onto them. Positivity on their fixed domain already gives a fixed-domain coercivity constant. What it rules out is discarding the cuspidal component of the proposed uniform frame lower bound.

Nor may the high cuspidal spectrum be dropped merely because \(w(r)\) decays. The canonical proof has Fourier coefficients with an \(e^{\pi|r|/2}\) normalization factor, whose two copies compensate that decay in the Gram kernel; the complete tested spectrum produces the identity part of P.

## Status and verification scope

The new proved alignment is (17)–(20), with the absolute sublinear-output-spin extension (19). The exact quotient frame (6)–(8) and forward-kernel criterion (22)–(23) identify ways to reach the required inverse estimate without substituting the unrestricted sharp inverse norm. Neither criterion has yet been satisfied at the growing matched degree.

The outstanding quantitative objects are the full growing adjoint coefficient geometry, its Gram conditioning or a direct forward operator remainder at degree \(18a/25\), and the retained cuspidal contribution in the quotient frame. A count of near-null modes, positivity alone, or scalar concentration spectra supplies none of those estimates.

All displayed kernel estimates are analytic and use the exact denominator sum with its continued central term retained separately. No large quadrature, spectral truncation, finite matrix evaluation, numerical inverse, or new external concentration theorem is used.

An independent full read-only review passed the kernel constant, both scalar endpoint estimates, fixed and sublinear-spin coefficient bounds, fixed-sector normalization, quotient-frame equivalence, forward Gram criterion and arithmetic packet scope. Its clarification separating the analytic range \(a\ge4\) from the eventual constructed-profile onset is incorporated. Local checks verified all eight links, the 26 consecutive equation tags, paired display delimiters and trailing whitespace.

The root review checked equations (1)–(26), including the algebra, full-spin coefficient norm, Gram normalization and Hecke packet argument. Its separate dependency cross-check confirmed the archived cusp and scalar features, full Gram identity and scalar rank correction, and the round-17 Schur identity and shaped-support packet formulas against the cited sources.
