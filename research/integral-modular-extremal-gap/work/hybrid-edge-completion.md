# Hybrid edge completion with an ordinary exterior response

The actual annulus deficit can be filled all the way to every nonzero-spin edge by combining the curved causal repair with a direct positive fill on a small part of the edge. The direct part has a strict subcap source moment. Its nonzero band-window profile is canceled by the actual modular exterior, including the complete threshold anchor. No sign assumption on the initializer's edge trace is needed.

The resulting annulus density is positive and has the prescribed canonical floor. The exact gap, vacuum, protected atom, and zero threshold are retained. A strict cap for the **full actual all-spin deficit moment** remains the premise needed for the exterior error envelope. That cap is not proved here. The envelope permits negative numerator on arbitrarily thin exterior edges; the final section states the accepted local integer-repair interface and what is still missing before invoking a global construction.

The [entry](../ENTRY.md) was reread in full. The actual initializer used below is the [minimum-energy-anchor initializer](minimum-energy-anchor.md). The new reserve estimate is [hybrid edge reservoir](hybrid-edge-reservoir.md). The integer-row causal operator and its inverse are [integer window repair](integer-window-repair.md). The required nonzero exterior-window coupling is identified in [full-window edge regularity](full-window-edge-regularity.md). All inverse and anchor operations use the full corrected kernel \(R\).

## Actual source and its division

Fix
\[
\kappa=.15,\quad \beta=.36,\quad H=.18,\quad
D=\kappa a,\quad C=\beta a,\quad
\lambda=4\pi,\quad \chi=.8.
\]
Let \(F_a^*\) be the minimum-energy-anchor initializer, with continuous numerator \(r_a^*\), protected positive integral scalar multiplicity \(M_a\) at \(g=D\), and zero threshold. Its complete exterior error has rate
\[
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots.
\]
The original fixed observation-anchor initializer can also be used, with its sufficiently small fixed rate loss \(\eta>0\); every strict margin below then loses \(\eta\).

Fix \(0\le\varepsilon<1\), a fixed \(L>0\), and put

$$
\begin{aligned}
X_a&=\Omega_C\setminus\Omega_D,
&\delta(E,J)&=E-|J|,\\
d_a(E,J)&=\bigl(\varepsilon\rho_a^{(1)}(E,J)-r_a^*(E,J)\bigr)_+,
&d\mu_a&=\mathbf1_{X_a}d_a\,d\omega,\\
R_C(E,J)&=\sqrt{C^2-CE+J^2/4},
&\mathcal M_a&=\int e^{\lambda R_C}\,d\mu_a .
\end{aligned}
\tag{1}
$$

This is the actual positive deficit. The protected atom is excluded from the measure. Define the direct region

$$
A_a=X_a\cap
\left(
\{\delta<e^{-\chi a}\}
\ \cup\
\{\delta<a^{-L},\ |J|\ge2Ha\}
\right),
\qquad
\mu_{\rm dir}=\mathbf1_{A_a}\mu_a,
\qquad
\mu_{\rm cau}=\mu_a-\mu_{\rm dir}.
\tag{2}
$$

Thus the causal part contains the old polynomial collar and the remaining low-spin edge strip. Its source height is at most \(Ha+o(a)\). The direct part contains every actual edge trace, however small its coefficient, on either spin orientation.

Write \(\mathcal M_{\rm dir}=\int e^{\lambda R_C}d\mu_{\rm dir}\). The shrinking-strip estimate of [actual spin edge](actual-spin-edge.md) gives

$$
\limsup a^{-1}\log\mathcal M_{\rm dir}
\le
\max\left\{
R_0+\lambda(\beta-\kappa)-\frac\chi2,\
R_0+\lambda(\beta-H)
\right\}
=7.481152411360\ldots
<4\pi\sqrt\beta.
\tag{3}
$$

The two displayed rates are \(7.458143529790\ldots\) and \(7.481152411360\ldots\). The estimate includes rows just below \(|J|=2D\) whose shaped boundary happens to lie extremely close to the physical edge.

For clarity, the estimate is applied to this initializer's actual source: its complete error bound and the sharp MWK remainder give \(d_a\le\operatorname{poly}(a)e^{R_0a+o(a)}\) throughout the annulus. On a strip of width \(\ell\), the reference mass is at most a polynomial times \(\sqrt\ell\), and \(R_C\le C-D+O(\sqrt{a\ell}+\ell)\). On the high-spin part, \(R_C\le C-|J|/2\le(\beta-H)a\). These give the two rates in (3); no deficit estimate for a different anchor is imported.

## Annulus response and actual reserve

Apply the same fixed \(K^{98}\), power \(M=R^{65}\), causal Green kernel, and canonical-height cutoff \(b<b_*a\), \(b_*=\beta/(1+\beta)\), to \(\mu_{\rm cau}\). The companion reservoir note constructs

$$
y_{\rm cau}
=M K^{98}\!\left(\mathbf1_{b<b_*a}\,
G_{98}*(M^{-1}\mu_{\rm cau})\right)
=\mu_{\rm cau}-\nu_{\rm cau}.
\tag{4}
$$

The causal source has a positive, possibly exponentially small, distance from the physical edge at every fixed charge. Thus (4) is an ordinary finite-Hilbert response and has exactly zero pairing with every full fixed-\(C\) tilted window.

The old polynomial-collar reserve margin remains \(.118481931569\ldots\). The low-spin exponential collar has two new margins: at least \(.189849246315\ldots\) away from the donor's physical edge, and \(.108947534351\ldots\) in its near-edge part. The latter includes both exponential density-conversion losses. These estimates use the actual canonical reserve of \(F_a^*\); they are not estimates for an arbitrary comparison source.

Set

$$
y_a=y_{\rm cau}+\mu_{\rm dir}
=\mu_a-\nu_{\rm cau},
\qquad Y_a=dy_a/d\omega.
\tag{5}
$$

The negative donor spends an exponentially vanishing fraction of the actual reserve. Consequently, for sufficiently large \(a\),

$$
r_a^*+Y_a\ge\varepsilon\rho_a^{(1)}
\qquad\text{almost everywhere on }X_a.
\tag{6}
$$

This includes arbitrarily thin physical-edge intervals. No new atoms are introduced. The source lies at \(E\ge D\), the donor lies at height \(b_*a+o(a)>D\), and the response is zero on \(\Omega_D\). The protected scalar atom and finite gap are therefore unchanged.

The direct positive part is essential. Only \(y_{\rm cau}\) has zero band-window moments. If an actual negative trace is filled, \(y_a\) necessarily has the nonzero band profile described in the full-window regularity note.

## Full inverse cost

The source numerator is bounded by \(\operatorname{poly}(a)e^{R_0a+o(a)}\) throughout \(X_a\), including its edges. Its ordinary measure is finite and its numerator is Hilbert. The companion donor estimates give

$$
\|Y_a\|_{L^2(d\omega)}
\le\operatorname{poly}(a)e^{D_*a+o(a)},
\qquad
D_*=6.346862410647\ldots<4\pi\sqrt\beta.
\tag{7}
$$

The old polynomial-collar donor sets this rate. The new far-edge ordinary-density bound has rate \(6.275495095901\ldots\), and the near-edge bound has rate \(5.956396807865\ldots\). Converting these ordinary densities back to numerators costs only an upper polynomial factor because the donor stays at \(R\ge c a\); no inverse edge-distance factor is introduced into (7).

The critical weighted-variation estimate remains source specific:

$$
\int e^{\lambda R_C}\,d|\nu_{\rm cau}|
\le\operatorname{poly}(a)
\int e^{\lambda R_C}\,d\mu_{\rm cau}
\le\operatorname{poly}(a)\mathcal M_a.
\tag{8}
$$

This is an ordinary-measure estimate. The fixed Green kernel and the power ratio \(R^{65}/R_s^{65}\) cost only powers of \(a\), independently of the exponentially small edge cutoff. It does not first replace the actual source by its pointwise maximum.

Let \(P_C=I+\mathcal R_C\) be the actual band operator, with \(\mathcal R_C\) the compression of the full corrected kernel, and put

$$
v_a=P_C^{-1}Y_a,\qquad
\mathcal E_a^2=\langle Y_a,P_C^{-1}Y_a\rangle.
\tag{9}
$$

The finite-measure inverse theorem applies to the ordinary Hilbert datum, including its integrable nonzero-spin edge singularities. For every fixed estimating coefficient \(q>\lambda\), the accepted complete-column estimate and (7)--(8) give

$$
\mathcal E_a
\le\operatorname{poly}_q(a)
\left[
e^{D_*a+o(a)}
+e^{(q-\lambda)\sqrt{\beta(\beta-\kappa)}a}\mathcal M_a
\right].
\tag{10}
$$

This uses \(v_a=Y_a-P_C^{-1}\mathcal R_CY_a\). It includes the direct Hilbert term. No norm is assigned to the protected raw gap atom.

## Complete threshold restoration

Let \(z_a=t(v_a\,d\omega)\). The exact untilted window identity for the compact band seed gives

$$
z_a
=-\int_{\Omega_C}U_C\,dy_a
-\int_{\Omega_C^c}U_C Rv_a\,d\omega
=-\int U_C\,d\mu_{\rm dir}
-\int_{\Omega_C^c}U_C Rv_a\,d\omega.
\tag{11}
$$

The causal part vanished in the second equality. On the direct source,
\[
|U_C(E)|\le
\operatorname{poly}(a)e^{-\lambda C}
e^{\lambda R_C(E,J)}.
\]
For the cold portion, this follows from
\(\sqrt{C(C-E)}\le R_C(E,J)\); the turning and warm portions obey the same bound. The exterior shell estimate then yields

$$
|z_a|\le\operatorname{poly}(a)e^{-\lambda C}
\left(\mathcal M_{\rm dir}+\mathcal E_a\right).
\tag{12}
$$

Use the legal minimum-energy anchor at the outer band:
\[
\theta_C^*=-\eta_C/\mathfrak c_C,\qquad
Q(\theta_C^*)=\mathfrak c_C^{-1}
=e^{2\lambda C+o(C)}.
\]
Its complete exterior numerator is \(A_C^*=\zeta_C/\mathfrak c_C\). Its direct tail, \(-U_C/\mathfrak c_C\), is included. Define

$$
\widehat v_a=v_a-z_a\theta_C^*.
\tag{13}
$$

This ordinary seed has zero threshold and exactly the band response \(Y_a\). Its weighted tails are integrable, so the completion is a genuine modular function by the truncation argument of the minimum-anchor note. The vacuum and protected atom remain unchanged.

The zero-band anchor is energy orthogonal to the compact band inverse. Hence

$$
Q(\widehat v_a)
=\mathcal E_a^2+z_a^2/\mathfrak c_C,
\qquad
\sqrt{Q(\widehat v_a)}
\le e^{o(a)}\operatorname{poly}(a)
\left(\mathcal E_a+\mathcal M_{\rm dir}\right).
\tag{14}
$$

All actual operations are independent of the estimating \(q\) in (10). Taking the charge limit and then \(q\downarrow\lambda\) proves the sufficient full-cost bound

$$
\boxed{
\limsup a^{-1}\log\sqrt{Q(\widehat v_a)}
\le
\max\left\{D_*,\,\limsup a^{-1}\log\mathcal M_a\right\}.
}
\tag{15}
$$

In particular, a strict actual moment cap
\(\limsup a^{-1}\log\mathcal M_a<4\pi\sqrt\beta\)
gives a strict inverse-and-anchor energy cap. The pure direct edge contribution already satisfies that cap by (3). No converse for the whole hybrid repair is asserted.

## The ordinary exterior supplies the required coupling

The complete exterior correction is

$$
s_a=Rv_a-z_aA_C^*
\qquad\text{on }\Omega_C^c.
\tag{16}
$$

It is an ordinary density, not a formal distribution chosen to cancel a window. The physical kernel and the anchor's weighted tail bounds give absolute thermal convergence. For each fixed real \(\theta\), the window pairing also converges absolutely. Exact modularity and the restored threshold imply

$$
\int_{\Omega_C^c}V_\theta s_a\,d\omega
=-\int_{\Omega_C}V_\theta\,dy_a
=-\int V_\theta\,d\mu_{\rm dir}.
\tag{17}
$$

Thus the actual exterior carries exactly the opposite profile required by the direct positive fill.

The geometry holds on every spin row. Outside \(\Omega_C\), weighted Cauchy--Schwarz gives
\[
E\cosh\theta\pm J\sinh\theta
\ge C/\cosh\theta.
\]
The exterior has no compact-window turn-on at any finite tilt. In particular, its physical edges beyond \(\Omega_C\) do not themselves create the interior turn-on \(u_j=j/C-1\) of an in-band row.

For any finite energy truncation of the exterior, its remaining entire-window integral is analytic near every interior tilt. The singularity in (17) is produced by the nonuniform limit of the infinite ordinary warm tail. There is no contradiction with finite physical energy. At fixed charge its numerator has a bound \(K_a\sqrt E\). On compact tilt intervals, the warm order-\(32\) kernel has derivative bound
\[
|\partial_u^k V_\theta(E,J)|
\le C_{a,k}E^{-16-3/4+k/2}
\]
at large energy. The reference volume of a dyadic energy shell is \(O(E)\), so this gives uniform derivative convergence through order \(30\), but not at order \(33\). The latter is precisely the derivative detecting a filled edge trace in the regularity theorem.

## Exterior envelope and later integer repair

The accepted exterior evaluation estimate and (12) give
\[
|s_a(E,J)|\le
\operatorname{poly}(a,E)e^{o(a)}
\left(\mathcal E_a+\mathcal M_{\rm dir}\right).
\]
Under the strict moment premise of (15), combine this with the initializer's complete exterior bound. For every fixed \(\epsilon_H>0\), eventually

$$
|r_a^*(E,J)+s_a(E,J)-\rho_a^{(1)}(E,J)|
\le
\epsilon_H(a+E+1)^{-10}
e^{\,2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
\qquad ((E,J)\notin\Omega_C).
\tag{18}
$$

The estimate is uniform down to the physical edge. It is an error envelope, not pointwise positivity there.

There is an accepted local mechanism for such edge cells. The weighted polynomial argument in [quantitative lower bound](quantitative-lower.md), equations (8)--(10), uses \(u=\sqrt{E-|J|}\) and retains the canonical \(u^2\) zero. It gives positive moment functionals with variation reserve on a cell that starts at the spin edge even when its numerator is negative on a much thinner subinterval. The accepted lemma [“Unit weights from a quantitative moment bound”](../input/paper/appendices/C-integer-moments.tex) then supplies positive integral atomic replacement once the endpoint has integral mass. The complete local inverse controls its tail.

The global tail-transfer theorem in the quantitative-lower note assumes its canonical error envelope on the whole unprocessed region above the gap. Here (18) is established only outside \(\Omega_C\); the annulus instead has the positive floor (6) and the separate upper bounds above. A global integer-repair schedule incorporating this annulus and preserving the necessary tail budgets has not been supplied in this note. Therefore annulus closure and the available exterior local mechanism are not called a completed higher-gap integral initializer. The unresolved actual moment cap and that global discretization interface remain explicit.
