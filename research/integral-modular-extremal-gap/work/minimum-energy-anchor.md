# Minimum energy anchor and its initializer

The intrinsic threshold representer defines a legal modular anchor with decaying tails and the minimum possible quadratic energy. Using this anchor removes the fixed observation anchor's exponent loss: the actual initialized density differs from MWK by at most
\[
\operatorname{poly}(a,E)\exp[(R_0+o(1))a],
\qquad R_0=4\pi\sqrt{\kappa(1+\kappa)},
\]
for the single resulting initializer family. This includes the complete anchor density and every physical output spin.

A compact anchor can approximate this family closely enough to preserve the unresolved weighted-deficit cap. One explicit support cutoff is \(L_D=D e^D\). The induced difference of the actual all-spin positive moments has rate at most \(6.574387\), below the desired \(7.539822\ldots\).

These are legality and cost improvements, not a proof of the required positive moment. At \(\kappa=.15\), its available absolute envelope still has rate \(8.674386\ldots\). Moreover, the actual symmetric anchored kernel has both signs in every exterior row, as proved in [minimum anchor kernel sign](minimum-anchor-kernel-sign.md). Its positive quadratic form does not settle the canonical source's sign.

The [entry](../ENTRY.md) was reread in full. The intrinsic representer and capacity are [threshold Schur representer](threshold-schur-representer.md). The accepted physical kernel, finite-measure inverse, and compact-band exterior evaluation estimate are those of [shaped inversion](shaped-inverse.md). The exact source and positive-moment convention are [screened vacuum deficit](screened-vacuum-deficit.md), including its full operator. No prior fixed-anchor estimate is transferred to the new anchor without the argument below.

## Definition and modular legality

Let \(I=\Omega_D\), \(P_I=I+R_I\), and retain the order-\(32\) unit-origin odd window \(U_D\). Set

$$
W=\mathbf1_{I^c}U_D,\qquad
h=-P_I^{-1}R_{I,I^c}W,\qquad
\eta=W+h,\qquad
\mathfrak c_D=Q(\eta).
\tag{1}
$$

The preceding representer theorem proves

$$
\begin{gathered}
(I+R)\eta|_I=0,\qquad
t(\eta\,d\omega)=-\mathfrak c_D,\qquad
(I+R)\eta|_{I^c}=-\zeta_D,\\
\mathfrak c_D=e^{-8\pi D+o(D)},\qquad
Q(\eta,\theta)=-1
\end{gathered}
\tag{2}
$$

for every unit-threshold anchor \(\theta\) with zero band response. Define

$$
\boxed{
\theta_D^*=-\eta/\mathfrak c_D,\qquad
A_D^*=\zeta_D/\mathfrak c_D.
}
\tag{3}
$$

The second expression is its **complete** exterior density. Its direct exterior seed is instead \(-U_D/\mathfrak c_D\), present on every exterior spin row. The former observation anchor's absence of a direct term on rows \(|J|>2D\) therefore does not apply to (3).

The seed has no atom. Its compact-band part is an integrable inverse density, with scalar behavior \(O_D(\sqrt E)\) near zero. Its exterior tail obeys
\[
|W(E,J)|\le\operatorname{poly}(D)e^{-4\pi D}
(E/D)^{-16-3/4}\qquad(E\ge2D).
\]
Consequently its total variation and the weighted variations

$$
\sum_J\int
\left(1+\sqrt E\log(2+E)+|c_J|\right)
|\theta_D^*(E,J)|\,d\omega_J(E)<\infty
\tag{4}
$$

are finite for each \(D\). Here \(c_0=-1\), \(c_J=2d(|J|)\), and \(d(|J|)\le2\sqrt{|J|}\) suffices.

To define its modular completion, truncate the seed at finite energy and use the accepted compact-seed completion. The physical kernel bound
\[
|R(x,z)|\le C\log(2+E_z)\sqrt{E_xE_z}
\]
and (4) make the induced densities converge absolutely in every thermal norm. The direct measures and threshold coefficients converge as well. On a compact set of \(\tau\), the corresponding spectral series converge uniformly, because its imaginary part has a positive lower bound. The limit is modular and has spectral measure
\[
\theta_D^*\,d\omega+(R\theta_D^*)\,d\omega+\delta_{(0,0)}.
\]
All terms are uncensored. Thus (3) is a legal unit-threshold anchor, has exactly zero positive-energy response on \(I\), and satisfies

$$
Q(\theta_D^*)=\mathfrak c_D^{-1}=e^{8\pi D+o(D)}.
\tag{5}
$$

It is used as this new anchor, rather than identified with the old normalized observation seed.

## Complete exterior bound

The decaying seed alone does not justify a complex-energy integral over its entire tail. Instead use a compact-band representation of the same residual \(\zeta_D\).

Let \(c(E,J)=c_J\) on \(I\). Although its scalar component is not Hilbert, \(k=R_Ic\) is well defined and Hilbert, since the scalar input column vanishes as \(O(\sqrt E)\). Put \(u_c=c-P_I^{-1}k\). Cut off \(c_0\) on \((0,\epsilon)\), apply \(P_I^{-1}=I-P_I^{-1}R_I\), and pass to the limit. The omitted kernel integral is \(O_D(\sqrt\epsilon)\) in Hilbert norm. This gives

$$
\zeta_D(z)=c_{J_z}-\int_I R(z,y)u_c(y)\,d\omega(y).
\tag{6}
$$

The input support in (6) is compact. Its weighted variation is at most \(\operatorname{poly}(D)e^{C D}\), by finite-band coercivity. The scalar origin remains integrable against the kernel. This supplies rowwise analytic continuation, including the explicitly retained scalar square-root term.

For a unit exterior observation interval \(X\) near a physical point \((E,J)\), positivity against compact test vectors gives

$$
\|\zeta_D\|_{L^2(X,d\omega)}^2
\le\operatorname{poly}(D,E)\mathfrak c_D.
\tag{7}
$$

Indeed, \(\zeta_D=-(I+R)\eta\) outside \(I\), and the test band's operator norm is polynomial. This use of the quadratic form is valid for \(\eta\) by tail truncation.

Every exterior point has \(E\ge D\). In a complex disk of radius \(D^{1/2}\) about it, (6), the compact input shape, and the scalar branch separated from zero give the rough bound
\[
|\zeta_D(z,J)|\le\operatorname{poly}(D,E)e^{C D}
\sqrt{\mathfrak c_D}.
\]
The estimate is uniform at spin openings: the imaginary square root costs \(O(D^{1/4})\), hence at most \(e^{O(D^{3/4})}\) before the rough coercivity factor. The energy-independent arithmetic term contributes only a polynomial.

Approximate the analytic row on \(X\) and the target point by a polynomial of degree \(O(D/\log D)\). Its normalized remainder is exponentially small. Propagating that polynomial a bounded distance from the unit interval costs \(e^{O(D/\log D)}\), while (7) controls its real norm. This is the compact-band exterior evaluation argument applied to (6), not to a complex integral of the infinite tail. It proves

$$
\boxed{
|\zeta_D(E,J)|\le\operatorname{poly}(D,E)e^{o(D)}
\sqrt{\mathfrak c_D},
\qquad
|A_D^*(E,J)|\le\operatorname{poly}(D,E)e^{4\pi D+o(D)}.
}
\tag{8}
$$

The remainder is uniform in the physical exterior after the fixed polynomial output factor has been extracted. There is no direct-anchor jump in \(\zeta_D\).

## Input column and actual initialization

For every fixed estimating coefficient \(q>4\pi\), directional propagation applied to \(\zeta_D\) gives

$$
\frac{|\zeta_D(z)|}{\sqrt{\mathfrak c_D}}
\le\operatorname{poly}_q(D)
e^{q\sqrt D\sqrt{\tau_{J_z}-E_z}},
\qquad z\in I.
\tag{9}
$$

Use the auxiliary observation interval selected for that \(q\). Its \(\zeta_D\) norm is at most \(\operatorname{poly}_q(D)\sqrt{\mathfrak c_D}\) by (7), and the normalized propagation proof applies unchanged. These auxiliary intervals estimate the same residual; they do not define or alter \(\theta_D^*\).

Combine (8)–(9) with the inverse-column energy bound and compact-band exterior evaluation. For \(f_z=P_I^{-1}R_{Iz}\), the complete zero-threshold input column has nonraw exterior part

$$
\begin{aligned}
N_D^*(x,z)&=-R_{xI}f_z-\zeta_D(z)A_D^*(x),\\
|N_D^*(x,z)|
&\le\operatorname{poly}_q(D,E_x)
e^{q\sqrt D\sqrt{\tau_{J_z}-E_z}+o(D)}.
\end{aligned}
\tag{10}
$$

The same new anchor satisfies (10) for every fixed \(q>4\pi\). This differs from choosing a new observation anchor for each target coefficient.

Now let \(D=\kappa a\), \(\kappa=.15\), and keep the prescribed positive integer \(M_a\) with rate at most \(S_\kappa=4\pi\sqrt\kappa\). Use the full MWK clearing source

$$
\begin{aligned}
\nu_a&=M_a\delta_{(D,0)}-\rho_a^{\rm MWK}|_I\,d\omega,\\
w_a&=\nu_a-P_I^{-1}(R\nu_a)|_I\,d\omega,
\qquad z_a=t(w_a).
\end{aligned}
\tag{11}
$$

The new initializer is

$$
F_a^*=F_a^{\rm MWK}+\mathscr C[w_a]
+(6-z_a)\mathscr C[\theta_D^*].
\tag{12}
$$

It is exactly modular, retains the original vacuum, has positive-energy band measure exactly \(M_a\delta_{(D,0)}\), and has scalar threshold \(-6+z_a+6-z_a=0\). The added seeds are ordinary densities apart from the protected atom, so no further atoms are introduced.

Writing \(r_a^*\) for its complete exterior density, integrate (10) against the actual full source. For canonical height
\[
b=\frac{E+\sqrt{E^2-J^2}}2,
\]
the source action is \(4\pi\sqrt{ab}\), and the shaped propagation action is bounded by \(q\sqrt{D(D-b)}\). Their maximum is
\[
R_\kappa(q)=\sqrt\kappa\sqrt{(4\pi)^2+q^2\kappa}.
\]
The MWK remainder, endpoint gap column, and six unit anchors have smaller rates. Since (12) is independent of the estimating \(q\), take the charge limit and then \(q\downarrow4\pi\). This proves

$$
\boxed{
|r_a^*(E,J)-\rho_a^{\rm MWK}(E,J)|
\le\operatorname{poly}(a,E)e^{R_0a+o(a)},
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots .
}
\tag{13}
$$

The estimate is uniform in the full physical exterior after the polynomial output factor is removed. The estimating choices can equivalently be made by a diagonal sequence of bounds; they do not change the initializer. Integrating (9) also gives

$$
|6-z_a|\le e^{(R_0-4\pi\kappa)a+o(a)}.
\tag{14}
$$

This is an upper bound and does not determine that coefficient's sign.

## Actual reserve and remaining positive moment

On any fixed polynomial spin-edge collar and \(E=O(a)\), (13) and the exact canonical lower bound imply
\[
r_a^*=\rho_a^{(1)}(1+o(1))
\]
uniformly wherever \(b/a\ge\kappa(1+\kappa)+\delta=.1725+\delta\), for any fixed \(\delta>0\). Thus the new initializer has the corresponding actual positive reserve with no fixed anchor loss.

Its complete exterior error also satisfies the canonical tail envelope outside \(\Omega_C\), \(C=\beta a\), \(\beta=.36\). For every fixed \(\epsilon_H>0\), eventually

$$
|r_a^*(E,J)-\rho_a^{(1)}(E,J)|
\le\epsilon_H(a+E+1)^{-10}
e^{\,2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
\qquad (E,J)\notin\Omega_C.
\tag{15}
$$

The leading action there is at least \(4\pi\sqrt\beta\,a>R_0a\), and increases as \(E\to\infty\); the direct MWK remainder has half that chiral action. These strict gaps absorb the polynomial factors uniformly in the whole exterior. Equation (15) is an error envelope, not pointwise positivity on arbitrarily thin spin-edge regions where the canonical numerator vanishes.

For \(0\le\varepsilon<1\), define the actual all-spin annulus moment

$$
\begin{aligned}
\mathcal M_a^*
&=\sum_J\int_{\Omega_C\setminus\Omega_D}
e^{4\pi R_C(E,J)}
\bigl(\varepsilon\rho_a^{(1)}(E,J)-r_a^*(E,J)\bigr)_+
\,d\omega_J(E),\\
R_C(E,J)&=\sqrt{C^2-CE+J^2/4}.
\end{aligned}
\tag{16}
$$

The reference volume is \(O(a)\), including its integrable spin edges, and \(R_C\le a\sqrt{\beta(\beta-\kappa)}\). Equation (13) therefore yields only

$$
\boxed{
\limsup a^{-1}\log\mathcal M_a^*
\le R_0+4\pi\sqrt{\beta(\beta-\kappa)}
=8.674386373845\ldots .
}
\tag{17}
$$

This remains above \(T_\beta=4\pi\sqrt\beta=7.539822368615\ldots\). Removing the old fixed-anchor loss does not close that gap.

Replacing the full MWK source by its exact denominator-one source through the same new anchor changes (16) at rate at most
\[
4\pi\sqrt{\beta(\beta-\kappa)}
+\sqrt\kappa\sqrt{(2\pi)^2+(4\pi)^2\kappa}
=6.533300265459\ldots<T_\beta.
\]
This follows from the all-spin source-tail proof and (10), now with \(q\downarrow4\pi\) for one anchor family. The comparison retains the full arithmetic inverse.

## Compact realization preserving the cap question

For \(L\ge2D\), set \(W_L=\mathbf1_{E\le L}W\), and define

$$
\eta_L=W_L-P_I^{-1}R_{I,I^c}W_L,\qquad
t_L=t(\eta_L),\qquad
\theta_{D,L}=\eta_L/t_L.
\tag{18}
$$

Whenever \(t_L\ne0\), this is a compact unit-threshold anchor with zero band response. It contains only densities and has cutoff \(L\). The normalization is the actual \(t_L\), not its limit.

For \(V_L=W-W_L\), the order-\(32\) tail and the all-spin shell estimate give

$$
\begin{aligned}
\sqrt{Q(V_L)}
&+\sum_J\int
\left(1+\sqrt E\log(2+E)+|c_J|\right)
|V_L|\,d\omega_J\\
&\le\operatorname{poly}(D)e^{-4\pi D}(L/D)^{-14}.
\end{aligned}
\tag{19}
$$

The weighted \(L^1\) shell power before absorbing logarithms is \(-16-3/4+3/2=-15-1/4\), stronger than (19). The direct pointwise tail has the same conservative bound with a fixed polynomial output weight.

Let \(\eta_{\rm tail}=V_L-P_I^{-1}R_{I,I^c}V_L\). Its energy is at most \(Q(V_L)\). The exact threshold representer gives
\[
|t(\eta_{\rm tail})|
=|Q(\eta,\eta_{\rm tail})|
\le\sqrt{\mathfrak c_D}\sqrt{Q(V_L)}.
\]
Since \(t_L=-\mathfrak c_D-t(\eta_{\rm tail})\),

$$
\frac{|t_L+\mathfrak c_D|}{\mathfrak c_D}
\le e^{o(D)}(L/D)^{-14}.
\tag{20}
$$

For the exterior response of \(\eta_{\rm tail}\), bound \(R V_L\) directly by its weighted variation and the compact-band inverse term by its energy. This avoids complex continuation through the distant cutoff. For the normalization error, use the exact decomposition
\[
A_{D,L}-A_D^*
=(I+R)\eta\left(\frac1{t_L}+\frac1{\mathfrak c_D}\right)
-\frac{(I+R)\eta_{\rm tail}}{t_L}.
\]
Equations (8), (19), and (20) then give

$$
|A_{D,L}(E,J)-A_D^*(E,J)|
\le\operatorname{poly}(D,E)
e^{4\pi D+o(D)}(L/D)^{-14},
\tag{21}
$$

provided the right side of (20) is smaller than \(1/2\). Here \(A_{D,L}\) includes the compact anchor's direct density.

Choose the charge-dependent finite cutoff

$$
L_D=D e^D.
\tag{22}
$$

Then \(t_{L_D}<0\) for large \(D\), the normalized seed is legal, and
\[
Q(\theta_{D,L_D})=(1+o(1))\mathfrak c_D^{-1}.
\]
Use this anchor in (12), keeping \(w_a,z_a,M_a\) fixed, and call the resulting density \(r_a^{\rm cmp}\). Equations (14) and (21) give

$$
|r_a^{\rm cmp}(E,J)-r_a^*(E,J)|
\le\operatorname{poly}(a,E)
e^{(R_0-14\kappa)a+o(a)}.
\tag{23}
$$

Vacuum, scalar threshold, and the exact protected band measure are preserved. The support multiplier grows exponentially with \(a\). The estimate (23) is obtained from the special tail construction, rather than from a general compact-seed bound with that large cutoff.

Define \(\mathcal M_a^{\rm cmp}\) by (16) with \(r_a^{\rm cmp}\) in place of \(r_a^*\). The 1-Lipschitz property of positive part and the annulus volume now show

$$
\boxed{
\limsup a^{-1}\log
|\mathcal M_a^{\rm cmp}-\mathcal M_a^*|
\le R_0+4\pi\sqrt{\beta(\beta-\kappa)}-14\kappa
=6.574386373845\ldots<T_\beta.
}
\tag{24}
$$

Thus the unknown strict positive-moment cap is equivalent for the minimum-energy anchor and this explicit compact approximation. The legality of the decaying tail does not hide an additional obstruction at the requested cap scale.

The remaining issue is the actual canonical-source sign in
\[
r_a^{[1],*}
=\rho_a^{(1)}-R_{\cdot I}P_I^{-1}\rho_a^{(1)}
+\frac{\zeta_D}{\mathfrak c_D}\,
t(P_I^{-1}\rho_a^{(1)})
+M_a\left(K_D(\cdot,(D,0))
-\frac{\zeta_D\,\zeta_D(D,0)}{\mathfrak c_D}\right).
\]
Its threshold coefficient still has the exact positive-main-term plus equal-rate-error identity of the representer note. Symmetry now makes the anchored Schur form positive, but the companion's two-sign theorem prevents promoting this to a pointwise kernel sign. No higher-gap initializer is claimed.
