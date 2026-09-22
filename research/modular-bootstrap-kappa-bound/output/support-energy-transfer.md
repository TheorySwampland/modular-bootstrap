# Energy transfer on the actual support

The inverse-energy certificate can use the actual support of the compact output, rather than every vector in the full moment-null space. This replaces the whole-space cross-Gram matrix by an explicit smaller compression. Its energy constant cannot increase when the support shrinks, even though the finite inverse correction is indefinite. The inverse approximation error is unchanged.

For a fixed low source, a further affine reduction retains the source–shell cross term. It gives both a finite upper bound for every reserve-feasible moment fit and a concrete finite quadratic minimizer whose pointwise reserve can be checked separately. These are exact fixed-parameter certificates. No matrix value or new asymptotic energy estimate is asserted here.

## Physical support and domain

Use the benchmark \(b=a/10\), \(B=a/5\), \(C=a/4\), with \(a\ge100\), and the physical space \(\mathcal H_C=L^2(\Omega_C,d\omega)\) from [operator compression](operator-compression.md). The actual vacuum-only source in [the two-variable moment theorem](two-variable-moment.md) is

\[
n_a=-\mathbf1_{0<E\le b}q_a^{\mathrm{vac}}.
\]

Let \(F_0\) contain its support, and let S contain the chosen shell output's support. One available choice is

\[
\begin{aligned}
F_0&=\{(E,J)\in\Omega_C:0<E\le a/10\},\\
S&=\{(E,J)\in\Omega_C:41a/200<E<21a/100,
\ J\in\mathcal J_a\},
\end{aligned}
\tag{1}
\]

where \(\mathcal J_a\) is the actual selected integer-spin set, contained in \(|J|\le a/50\). Using all those integer spins is a valid larger support if the selected set is not retained. Put \(F=F_0\cup S\). Then \(F_0\cap S=\varnothing\), \(S\subset\Omega_C\setminus\Omega_B\), and all of F lies below \(21a/100<C\), up to null endpoints. The output \(f=n_a+r\) belongs to \(\mathcal H_C\) and satisfies \(f=J_Ff\), where \(J_F\) denotes multiplication by \(\mathbf1_F\).

The narrow S in (1) applies to the original mixed rectangle. For the later union or ambient construction whose scalar output is allowed on \(B<E<U\), replace it by \(S\cup\{(E,0):B<E<U\}\), with the actual endpoint U of that construction. The separate scalar rank lift is already supported inside the narrow shell. The general formulas below use the chosen actual support and are unchanged by this enlargement.

For the source, Hilbert membership follows from the proved bound \(|n_a(E,J)|\le1100aE e^{4\pi\sqrt{aE}}\), including its scalar zero. A reserve-bounded shell output is Hilbert because the reserve is bounded on S, which has finite reference mass and lies away from the scalar origin. The theorem below also applies to any measurable support F and any actual source for which these membership conditions hold.

Let \(\Phi:\mathbb R^p\to\mathcal H_C\) synthesize the chosen real Hilbert test rows. Linear dependence and repeated rows are allowed. The growing-start mixed family is one such choice. Additional Hilbert rows may be included only when their moments are actually imposed. Restricting to F does not make a value-one scalar test Hilbert: F contains a scalar interval down to zero, so its \(dE/E\) norm is still infinite. Such a common moment or the threshold must retain its separate ordinary-domain treatment. The scalar row \(g_C=\mathbf1_{J=0}\sqrt E\), by contrast, is Hilbert.

For the supported certificate itself, only the restrictions of the tests to F need to be Hilbert; tests defined there can be extended by zero to fit this notation. This does not establish a global modular null identity or an additional moment match. Comparisons with the full-space certificate use the same globally Hilbert test family when such an extension is already specified.

All results may be restricted to the spin-even sector when F and S are symmetric under \(J\mapsto-J\). The support projection then preserves that sector.

## Restricted moment projection

Define

\[
\Psi_F=J_F\Phi,\qquad G_F=\Psi_F^*\Psi_F,
\qquad
Q_F=\Psi_FG_F^\dagger\Psi_F^*,\qquad
W_F=J_F-Q_F,
\tag{2}
\]

where \(\dagger\) denotes the Moore–Penrose inverse. The finite-dimensional range of \(\Psi_F\) is closed. Its Gram matrix has \(\ker G_F=\ker\Psi_F\), so \(Q_F\) is its orthogonal range projection, including when some restricted rows vanish or coincide. In particular, \(Q_FJ_F=J_FQ_F=Q_F\), and

\[
\boxed{
W_F=P_{\mathcal V_F},\qquad
\mathcal V_F=\{f\in\mathcal H_C:J_Ff=f,\ \Phi^*f=0\}.}
\tag{3}
\]

For supported f, \(\Phi^*f=\Psi_F^*f\). Thus the original moment condition is exactly the restricted one. Removing dependent restricted rows leaves \(Q_F\) unchanged; it is not necessary to assume an invertible restricted Gram matrix. Every Gram integral in (2) uses the physical Hilbert measure on F. A reserve-weighted shell Gram matrix is a different object and cannot be substituted.

For an imperfect moment vector \(\ell=\Phi^*f\) of a supported f, automatically \(\ell\in\operatorname{ran}G_F\), and

\[
\|Q_Ff\|^2=\ell^*G_F^\dagger\ell,
\qquad f=W_Ff+Q_Ff
\tag{4}
\]

is an orthogonal decomposition within the support.

## Finite inverse coefficient

Retain the full canonical operator \(P_C\succeq mI\) and its actual symmetric Taylor inverse from [mixed energy transfer](mixed-energy-transfer.md):

\[
\widetilde P_d^{-1}=I+UM_dU^*,\qquad U^*U=I,
\qquad \operatorname{ran}U=\mathcal U_d,
\]

\[
\|P_C^{-1}-\widetilde P_d^{-1}\|\le e_d
=\frac{\tau_d}{m(m-\tau_d)},\qquad \tau_d<m.
\tag{5}
\]

Here \(\mathcal U_d=\operatorname{ran}F_d+\operatorname{ran}F_d^*\) is the actual Taylor space, including its adjoint coefficient functions, as distinguished in [the spin-opening calculation](spin-opening-module.md). The finite matrix \(M_d\) is symmetric and can be indefinite; the complete proxy inverse is positive. At a fixed scale, m is a proved finite lower bound, such as \(e^{-51000(2C)}\). The asymptotic inverse exponent alone cannot replace it in (5).

Define finite matrices

\[
H_{d,F}=U^*J_FU,\qquad B_{d,F}=U^*\Psi_F,
\]

\[
\boxed{
C_{d,F}=U^*W_FU
=H_{d,F}-B_{d,F}G_F^\dagger B_{d,F}^*\succeq0.}
\tag{6}
\]

The first term is \(H_{d,F}\), not I: a Taylor basis vector need not be supported on F. Put

\[
\boxed{
\nu_{d,F}=1+\max\left\{0,
\lambda_{\max}\bigl(C_{d,F}^{1/2}M_dC_{d,F}^{1/2}\bigr)\right\}.}
\tag{7}
\]

If the finite Taylor space is zero, take \(\nu_{d,F}=1\). For every supported exactly matched f,

\[
\boxed{
Q_{\mathrm{total}}(f)=\langle f,P_C^{-1}f\rangle
\le(\nu_{d,F}+e_d)\|f\|^2.}
\tag{8}
\]

To prove (7)–(8), let \(L_F=W_FU\). The quadratic compression of the proxy inverse to \(\mathcal V_F\) is \(I_{\mathcal V_F}+L_FM_dL_F^*\), with \(L_F^*L_F=C_{d,F}\). Polar decomposition on \(\operatorname{ran}C_{d,F}\) identifies its nonzero correction eigenvalues with those of \(C_{d,F}^{1/2}M_dC_{d,F}^{1/2}\). Zero eigenvalues of \(C_{d,F}\) cause no difficulty, and no positivity of \(M_d\) is used. For the continuum support in (1), \(\mathcal V_F\) is infinite dimensional and the finite-rank correction leaves an eigenvalue one. Thus (7) is the exact largest proxy Rayleigh quotient on that subspace. For a finite-dimensional supported space the same formula remains a safe upper bound, even when the extra value one is not attained. Equation (5) then adds at most \(e_d\|f\|^2\).

This compresses the full inverse. It does not replace \(P_C^{-1}\) by the inverse of the smaller operator \(J_FP_CJ_F\) on its range. The solved compact seed can have support outside F, and that coupling remains encoded in \(M_d\) and \(e_d\).

If \(F\subset F'\) and the imposed tests are the same, then \(\mathcal V_F\subset\mathcal V_{F'}\). The Rayleigh characterization therefore gives

\[
\boxed{\nu_{d,F}\le\nu_{d,F'}\le\nu_{d,\Omega_C}.}
\tag{9}
\]

This is a variational monotonicity statement. Although \(C_{d,F}\preceq C_{d,F'}\), one must not infer a Loewner comparison between their conjugations of an indefinite \(M_d\). The moment projectors \(Q_F\) themselves need not be monotone. No strict improvement is asserted before the matrices are evaluated or bounded.

For imperfect moments, (4), (8), and the triangle inequality in the true inverse norm give the support version of the existing error formula:

\[
\boxed{
\sqrt{Q_{\mathrm{total}}(f)}
\le\sqrt{\nu_{d,F}+e_d}
\sqrt{\|f\|^2-\ell^*G_F^\dagger\ell}
+m^{-1/2}\sqrt{\ell^*G_F^\dagger\ell}.}
\tag{10}
\]

## Supported small-mode remainder

The support restriction also applies directly to the compensated lift T and small Schur projection \(\Pi=\mathbf1_{(0,\varepsilon)}(S_{B,C})\), with \(0<\varepsilon<1\), from the transfer theorem. For \(f\in\mathcal V_F\) and \(h=T^*f\),

\[
\langle\eta,h\rangle=\langle W_FT\eta,f\rangle.
\]

Hence the sufficient remainder is

\[
\delta_{w,F}=\|W_FT\Pi S_{B,C}^{-1/2}\|,
\qquad
\langle\Pi h,S_{B,C}^{-1}\Pi h\rangle
\le\delta_{w,F}^2\|f\|^2.
\tag{11}
\]

Writing \(\alpha_{d,F}=\|W_FU\|=\sqrt{\lambda_{\max}(C_{d,F})}\), the same Taylor lift estimate gives

\[
\delta_{w,F}\le
\frac{\alpha_{d,F}+\tau_d}{\sqrt m}+\sqrt\varepsilon.
\tag{12}
\]

Only the restriction of a lift to F enters (11). Directions outside the actual output support do not need to be matched as direct pairings, although they still affect the full inverse. Neither (11) nor (12) estimates the resulting finite coefficient; the inverse-weighted certificate (7) can be substantially less demanding than this unweighted sufficient route.

## Fixed source and shell freedom

Retain the disjoint support in (1), fix \(n=n_a\), and require \(r=J_Sr\). Define

\[
\Psi_S=J_S\Phi,\qquad G_S=\Psi_S^*\Psi_S,
\qquad t=-\Phi^*n.
\]

The support-and-moment equation \(\Psi_S^*r=t\) has a Hilbert solution exactly when

\[
t\in\operatorname{ran}G_S.
\tag{13}
\]

This condition must be checked if restricted tests become dependent: a shell-zero combination with a nonzero source target would make matching impossible. Assuming (13), the minimum-norm moment solution and residual projection are

\[
r_0=\Psi_SG_S^\dagger t,\qquad
W_S=J_S-\Psi_SG_S^\dagger\Psi_S^*,
\qquad r=r_0+s,\quad s\in\operatorname{ran}W_S.
\tag{14}
\]

Here \(r_0\perp s\), and n is orthogonal to both shell terms. Put

\[
\begin{aligned}
N_0^2&=\|n\|^2+t^*G_S^\dagger t,\\
z_0&=U^*(n+r_0),\qquad
q_0=N_0^2+z_0^*M_dz_0,\\
L_S&=W_SU,\qquad C_S=L_S^*L_S,\\
K_S&=C_S^{1/2}M_dC_S^{1/2},\qquad
h_S=C_S^{1/2}M_dz_0.
\end{aligned}
\tag{15}
\]

These quantities are finite matrices, finite vectors, finite-rank synthesis maps, and identified source norms. In particular, \(z_0=U^*n+(U^*\Psi_S)G_S^\dagger t\). No arbitrary variation of the low source is included. The exact proxy identity and true upper bound are

\[
\begin{aligned}
\langle n+r,P_C^{-1}(n+r)\rangle
\le{}&q_0+e_dN_0^2
+2\langle s,L_SM_dz_0\rangle\\
&+(1+e_d)\|s\|^2
+\langle s,L_SM_dL_S^*s\rangle.
\end{aligned}
\tag{16}
\]

Before adding \(e_d(N_0^2+\|s\|^2)\), the right side is exactly the proxy energy. This retains the fixed-source offset and its shell cross term, rather than applying one homogeneous constant to every possible source.

## Finite bound for a reserve-feasible fit

Suppose an actual moment fit also satisfies \(|r|\le w\) on S, where \(w\in L^2(S,d\omega)\), for example \(w=\epsilon H_a\). Orthogonality in (14) gives

\[
\|s\|^2\le R^2:=\|w\|^2-t^*G_S^\dagger t.
\tag{17}
\]

Thus \(R^2<0\) rules out reserve feasibility. The converse is not claimed: a Hilbert norm bound does not imply the pointwise reserve. Nor need \(r_0\) itself satisfy the reserve.

Polar decomposition \(L_S=V_SC_S^{1/2}\), with \(V_S=L_SC_S^{\dagger/2}\), gives \(V_S^*V_S=P_{\operatorname{ran}C_S}\). For \(x=V_S^*s\), one has \(\|x\|\le R\), and the last two finite-rank terms of (16) become \(2h_S^*x+x^*K_Sx\). Therefore

\[
\boxed{
Q_{\mathrm{total}}(n+r)
\le q_0+e_dN_0^2
+\bigl(1+e_d+\max\{0,\lambda_{\max}(K_S)\}\bigr)R^2
+2R\|h_S\|.}
\tag{18}
\]

A sharper one-parameter certificate retains the cross term's orientation. For every
\(\lambda>\max\{0,\lambda_{\max}(K_S)\}\), completing the square gives

\[
x^*K_Sx+2h_S^*x
\le\lambda\|x\|^2
+h_S^*(\lambda I-K_S)^{-1}h_S.
\]

Consequently

\[
\boxed{
Q_{\mathrm{total}}(n+r)
\le q_0+e_dN_0^2+(1+e_d+\lambda)R^2
+h_S^*(\lambda I-K_S)^{-1}h_S.}
\tag{19}
\]

The right side is convex in this scalar parameter \(\lambda\), as follows by diagonalizing \(K_S\) and differentiating the positive-denominator terms. Any chosen value is a certificate; optimization is optional. It applies uniformly to every reserve-feasible fit with the stated fixed source and moments. It can be combined with (8) by taking the smaller validated upper bound. No claim that one of them is always strictly smaller is needed.

## A concrete finite quadratic candidate

Equation (16) also gives a constructive finite candidate. Set

\[
A_S=(1+e_d)I+K_S\succ0,\qquad
x_*=-A_S^{-1}h_S,\qquad
r_*=r_0+V_Sx_*.
\tag{20}
\]

Positivity follows from positivity of the full proxy inverse on \(\operatorname{ran}V_S\), plus the \(e_d\) term; on \(\ker C_S\), the matrix is \((1+e_d)I\). Since \(h_S\in\operatorname{ran}C_S\) and \(K_S\) preserves that subspace, \(x_*\) lies there as well. The candidate has the exact shell support and moment target. Its full true compact energy obeys

\[
\boxed{
Q_{\mathrm{total}}(n+r_*)
\le q_0+e_dN_0^2-h_S^*A_S^{-1}h_S.}
\tag{21}
\]

Indeed, on \(s=V_Sx\), the conservative upper quadratic in (16) is
\(q_0+e_dN_0^2+2h_S^*x+x^*A_Sx\). Its unique minimizer on \(\operatorname{ran}C_S\) is (20). Any component of s perpendicular to \(\operatorname{ran}V_S\) only adds \((1+e_d)\|s_\perp\|^2\), so no omitted infinite-dimensional variable lowers this upper quadratic.

Formula (21) becomes a reserve-and-energy certificate only after checking the concrete continuum profile \(|r_*(E,J)|\le w(E,J)\) on every selected shell row. The finite quadratic minimization does not establish that pointwise inequality, nor the separate threshold equation. It supplies an explicit candidate and an exact list of quantities to validate, without a large matrix computation in this note.

## Scope

The support restriction changes what must be approximated: the matrix is \(U^*(J_F-Q_F)U\), and the fixed-source refinement uses only shell freedom together with the actual source vector \(z_0\). Whole-range behavior above the output support is not an independent matching requirement. Its influence on the canonical solution is retained through the full inverse.

All residual matrix spectra, inverse errors, source pairings, and pointwise inequalities remain to be bounded for the proposed growing families. The present formulas do not establish a new energy exponent, remove a threshold condition, or imply a new feasible κ.

## Verification

The support projection and inverse-weighted spectral formula were derived independently, including singular restricted Gram matrices and indefinite inverse correction. A separate derivation checked the fixed-source affine formula, reserve radius, one-parameter upper bound, and explicit quadratic candidate. A full independent read-only review then checked the assembled equations (1)–(21) against the inherited operator and moment theorems, including the supported Schur remainder and the distinction between moment feasibility and pointwise reserve feasibility. No matrix integral or numerical optimization was performed.
