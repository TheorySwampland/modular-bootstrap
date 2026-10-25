# Signed redistribution required by the actual annulus

The actual negative collar rules out every repair that raises the complete annulus continuum everywhere while retaining the proposed exterior budget. Such a repair must have square-root energy and source variation exponent at least $8.6743863738\ldots$, above the cap $7.5398223686\ldots$. This closes the previously conditional deficit premise in [monotone annulus cost](annulus-monotone-cost.md).

A repair within either budget must instead remove existing positive continuum of a specified weighted mass. This is a condition on the sign of the complete response, not on the sign of the source coefficients. The actual initialized continuum has a larger positive reservoir at a warmer scalar saddle. An explicit response can use an exponentially small fraction of this reservoir to cancel the single window moment while attaining every fixed floor $\varepsilon\rho_a^{(1)}$, $0\le\varepsilon<1$. The later [window-family theorem](window-family-redistribution.md) proves that this response's complete inverse lift still costs at least $8.6743863738\ldots$. Its floor and single-moment identities remain valid, but this warm-donor family cannot meet the proposed budget.

The [entry](../ENTRY.md) was reread in full. The new input is the attained negative collar and local energy estimate in [intrinsic annulus sign](intrinsic-annulus-sign.md). The actual compact minimum initializer, its ordinary variation, and the exact compatibility mode are in [intrinsic initialization](intrinsic-initialization.md). The window formula and its physical sign are in [monotone annulus cost](annulus-monotone-cost.md); the complete finite-annulus response formulation is in [positive annulus completion](annulus-positive-completion.md). These deductions await independent review.

## Actual initializer and cold moment

Fix

$$
\kappa=.15,\qquad \beta=.36,\qquad D=\kappa a,\quad C=\beta a,
\qquad X=\Omega_C\setminus\Omega_D.
\tag{SAR-1}
$$

Let $r_a$ be the actual intrinsic or compact minimum initializer continuum. The protected atom is retained separately. The admitted source identities and energy bound of the negative-collar theorem imply

$$
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)},\qquad
\limsup a^{-1}\log\sqrt{Q(q_a)}\le R_\kappa,
\qquad
\|r_a-\rho_a^{(1)}\|_{L^2(X)}\le e^{R_\kappa a+o(a)}.
\tag{SAR-2}
$$

The last bound includes the full vacuum remainder and the protected column. It follows from local form duality, not a pointwise inverse estimate. The shaped-band remainder has smaller rate $2\pi\sqrt\beta<R_\kappa$. All reference norms and integrals use the physical measure $d\omega$.

Use the fixed-order $32$ unit-origin odd window $U_C(E)$, on every spin row, and define the nonnegative annulus weight

$$
K_a(E,J)=
\begin{cases}
-e^{4\pi C}U_C(E),&(E,J)\in X,\ E<C,\\
0,&(E,J)\in X,\ E\ge C.
\end{cases}
\tag{SAR-3}
$$

For all sufficiently large $a$, the window is negative on $D\le E\le C$, so this is nonnegative. Its cold action and maximum are

$$
\frac1a\log K_a(ax,J)
=4\pi\sqrt{\beta(\beta-x)}+o(1),
\qquad
\|K_a\|_\infty\le e^{H_\kappa a+o(a)},
\quad H_\kappa=4\pi\sqrt{\beta(\beta-\kappa)}.
\tag{SAR-4}
$$

The first statement is uniform on fixed compact cold intervals; polynomial factors do not affect the rates. The weight is untilted and depends only on energy. It differs from the spin-dependent propagation weight used in the preceding deficit theorem.

Nevertheless its actual negative moment has the same exact rate:

$$
\boxed{
N_a:=\int_XK_a(r_a)_-\,d\omega,
\qquad
\lim_{a\to\infty}\frac1a\log N_a
=H_*:=R_\kappa+H_\kappa
=8.6743863738\ldots.}
\tag{SAR-5}
$$

For the upper bound use (SAR-2), the polynomial annulus volume, positivity of $\rho_a^{(1)}$, and (SAR-4). For the lower bound use the actual negative mass on $S_{a,b}=\Omega_D^c\cap\{\kappa a<E<ba\}$, where $\kappa<b<\kappa/(1-\kappa)$. Its lower exponent is
$M_\kappa(b)=4\pi[\sqrt{b(1+b)}-\sqrt{b(b-\kappa)}]$.
On this set $K_a\ge e^{4\pi a\sqrt{\beta(\beta-b)}+o(a)}$. Take the charge limit first and then $b\downarrow\kappa$. This argument includes all spins and does not assume a scalar negative cell.

## A small moment for every allowed correction

Let $\eta_a$ be an admitted density correction with

$$
t(\eta_a\,d\omega)=0,\qquad
(P\eta_a)|_{\Omega_D}=0,\qquad
y_a=(P\eta_a)|_X.
\tag{SAR-6}
$$

Thus $y_a$ is the complete continuum change, including the direct seed. The protected atom is unchanged. Put $\Delta_a(E,J)=\mathbf1_{\{E\ge C\}}U_C(E)$. Its turning and oscillatory estimates give

$$
Q(\Delta_a)\le e^{-8\pi C+o(a)}.
\tag{SAR-7}
$$

The complete odd-window identity, (SAR-6), and the inclusion $\{E<C\}\subset\Omega_C$ yield

$$
\int_XK_a y_a\,d\omega
=e^{4\pi C}Q(\Delta_a,\eta_a),
\qquad
\boxed{
\left|\int_XK_a y_a\,d\omega\right|
\le e^{o(a)}\sqrt{Q(\eta_a)}.}
\tag{SAR-8}
$$

Only the exterior tail $\Delta_a$ enters the form norm. The non-Hilbert unit-origin window does not. The estimate holds for compact corrections and for admitted noncompact corrections for which the full ordinary identity and form exhaustion apply.

For an ordinary signed correction supported in $\Omega_C$, the full physical kernel bound and the weighted tail estimate instead give

$$
\boxed{
\left|\int_XK_a y_a\,d\omega\right|
\le e^{o(a)}\|\eta_a\,d\omega\|_{\rm TV}.}
\tag{SAR-9}
$$

Indeed, the direct tail is bounded by $e^{-4\pi C+o(a)}$ times the variation; the induced tail uses the full kernel's polynomial source-energy factor and the integrable weighted moment of $U_C$. Multiplication by $e^{4\pi C}$ cancels that exponential. This retains the arithmetic term and scalar rank contribution.

## Monotone repair is actually over budget

Suppose $r_a+y_a\ge0$ on $X$ and also $y_a\ge0$ there. Then $y_a\ge(r_a)_-$, so (SAR-5), (SAR-8), and (SAR-9) imply

$$
\boxed{
\liminf a^{-1}\log\sqrt{Q(\eta_a)}\ge H_*,
\qquad
\liminf a^{-1}\log\|\eta_a\,d\omega\|_{\rm TV}\ge H_*.}
\tag{SAR-10}
$$

The variation conclusion uses compact support. No particular sign of the source density is assumed or needed. In particular, allowing signed source coefficients does not avoid this obstruction when their complete annulus response is nonnegative.

For the compact minimum initializer the existing source variation rate is at most
$R_\kappa+4\pi\kappa=7.1041612929\ldots<H_*$.
The triangle inequality therefore makes the final source variation of any such monotone repair at least $H_*$ as well. Its square-root energy has the same lower bound, either by subtracting the initial lower-rate energy or by the compact minimum's exact orthogonal decomposition. Both exceed the proposed cap

$$
G_{\rm cap}=4\pi\sqrt\beta=7.5398223686\ldots<H_*.
\tag{SAR-11}
$$

This applies directly to the explicit deficit-filling responses in positive annulus completion. It rules out their use within this budget for the actual initialized continuum, rather than for a hypothetical canonical-size scalar deficit.

## Mandatory removal of positive continuum

Now permit both signs of $y_a$, while still requiring $r_a+y_a\ge0$. On the original negative set, $(y_a)_+\ge(r_a)_-$; on the set where $y_a<0$, one has $(y_a)_-\le(r_a)_+$. Define

$$
A_a^+=\int_XK_a(y_a)_+\,d\omega,
\qquad A_a^-=\int_XK_a(y_a)_-\,d\omega.
\tag{SAR-12}
$$

Thus $A_a^+\ge N_a$. If either applicable correction norm in (SAR-8)--(SAR-9) has upper rate $G<H_*$, then

$$
|A_a^+-A_a^-|\le e^{Ga+o(a)},
\qquad
\boxed{\liminf a^{-1}\log A_a^-\ge H_*.}
\tag{SAR-13}
$$

Every repair within the proposed cap must remove at least this much weighted positive continuum. In ordinary mass it must remove exponent at least $R_\kappa$, by (SAR-4). The statement also applies when only the final compact source has the variation cap: the initial compact source has a smaller rate, so their difference inherits that cap.

A location-dependent version is useful. If all the negative response lies at $E\ge sa$, for a fixed $\kappa\le s<\beta$, then

$$
\liminf a^{-1}\log\int_X(y_a)_-\,d\omega
\ge H_*-4\pi\sqrt{\beta(\beta-s)}.
\tag{SAR-14}
$$

Local form duality and polynomial annulus volume give the same lower bound for the correction's square-root energy. Thus a putative root-energy budget $G$ cannot draw its entire removal from arbitrarily close to the outer energy boundary. Equation (SAR-14) is a necessary condition, not a sufficient construction.

## A positive reservoir and an explicit moment-balanced response

The negative moment does not exhaust the actual positive reservoir. Let

$$
x_\beta=\frac\beta{1+\beta}=.2647058823\ldots,
\qquad
R_\beta=4\pi\sqrt{\beta(1+\beta)}
=8.7928683054\ldots.
\tag{SAR-15}
$$

Let $B_a$ be a fixed positive energy-length interval centered at $x_\beta a$ on the scalar row. It lies strictly in $X$ for all large $a$. The canonical density on that cell has exponent $4\pi\sqrt{x_\beta}=6.4653443422\ldots>R_\kappa$. The local $L^2$ bound (SAR-2) and the polynomial cell measure therefore show that its actual positive mass has exactly that canonical rate. Consequently

$$
P_{B,a}:=\int_{B_a}K_a(r_a)_+\,d\omega,
\qquad
\lim a^{-1}\log P_{B,a}=R_\beta>H_*.
\tag{SAR-16}
$$

The same rate holds for the full positive $K_a$-moment. The canonical weighted action is
$4\pi[\sqrt{x}+\sqrt{\beta(\beta-x)}]$, whose maximum is $R_\beta$ at $x=x_\beta$; nonzero spin only lowers the canonical action. The correction's total weighted absolute mass has upper rate $H_*<R_\beta$ by (SAR-2)--(SAR-4).

Set

$$
\lambda_a=\frac{N_a}{P_{B,a}},\qquad
\widetilde y_a=(r_a)_-
-\lambda_a\mathbf1_{B_a}(r_a)_+.
\tag{SAR-17}
$$

For all large $a$, $0<\lambda_a<1$, and this explicit signed response satisfies

$$
r_a+\widetilde y_a\ge0,
\qquad
\int_XK_a\widetilde y_a\,d\omega=0,
\qquad
\lim a^{-1}\log\lambda_a
=H_*-R_\beta=-.1184819315\ldots.
\tag{SAR-18}
$$

The ordinary mass removed from $B_a$ has exact rate

$$
H_*-4\pi\sqrt{\beta(\beta-x_\beta)}
=6.3468624106\ldots<G_{\rm cap}.
\tag{SAR-19}
$$

Thus the leading cold window budget can be paid by an exponentially small fractional depletion of actual positive continuum, at an ordinary removal scale below the reserve cap. No positivity reserve on spin-edge zero sets is inferred from this scalar-cell statement.

## Fixed positive floor

The same explicit redistribution attains every fixed floor $\varepsilon\rho_a^{(1)}$, with $0\le\varepsilon<1$. Put

$$
f_{a,\varepsilon}=r_a-\varepsilon\rho_a^{(1)},\qquad
N_{a,\varepsilon}=\int_XK_a(f_{a,\varepsilon})_-\,d\omega,
\qquad
P_{B,a,\varepsilon}=\int_{B_a}K_a(f_{a,\varepsilon})_+\,d\omega.
\tag{SAR-20}
$$

The inequalities $(r_a)_-\le(f_{a,\varepsilon})_-\le|r_a-\rho_a^{(1)}|$ and the existing local energy estimate give the same negative-moment rate $H_*$. On the donor cell, $f_{a,\varepsilon}=(1-\varepsilon)\rho_a^{(1)}+(r_a-\rho_a^{(1)})$, so its positive moment still has rate $R_\beta$. The fixed positive coefficient $1-\varepsilon$ does not alter the exponent. Define

$$
\lambda_{a,\varepsilon}
=\frac{N_{a,\varepsilon}}{P_{B,a,\varepsilon}},
\qquad
\widetilde y_{a,\varepsilon}
=(f_{a,\varepsilon})_-
-\lambda_{a,\varepsilon}\mathbf1_{B_a}(f_{a,\varepsilon})_+.
\tag{SAR-21}
$$

For all sufficiently large $a$, $0<\lambda_{a,\varepsilon}<1$, and therefore

$$
\begin{aligned}
r_a+\widetilde y_{a,\varepsilon}
&=\varepsilon\rho_a^{(1)}
+(1-\lambda_{a,\varepsilon}\mathbf1_{B_a})(f_{a,\varepsilon})_+
\ge\varepsilon\rho_a^{(1)},\\
\int_XK_a\widetilde y_{a,\varepsilon}\,d\omega&=0,\\
\lim a^{-1}\log\lambda_{a,\varepsilon}
&=H_*-R_\beta=-.1184819315\ldots,\\
\lim a^{-1}\log\int_X(\widetilde y_{a,\varepsilon})_-\,d\omega
&=6.3468624106\ldots.
\end{aligned}
\tag{SAR-22}
$$

The floor is attained on the entire annulus almost everywhere. Its canonical zeros remain zeros of the prescribed floor; no additional positivity there is asserted. The parameter $\varepsilon$ is fixed before the charge limit, and no uniform claim as $\varepsilon\uparrow1$ is needed.

These are explicit annulus responses. The exact compact threshold-free compatibility is
$\langle\zeta_C,\widetilde y_a\rangle_X=0$, because the inverse threshold mode equals $S^{-1}\zeta_D=\zeta_C|_X$.
Equations (SAR-18) and (SAR-22) only balance the specified window moment and do not prove that compatibility, with the same condition required for $\widetilde y_{a,\varepsilon}$. The raw source is $\mathcal L(S^{-1}\widetilde y_a)$ and its energy is $\langle\widetilde y_a,S^{-1}\widetilde y_a\rangle$, or the corresponding expressions for $\widetilde y_{a,\varepsilon}$.

The later [window-family theorem](window-family-redistribution.md) settles this cost negatively. Comparing all smaller cold windows proves that every pure deficit fill whose depletion stays above a fixed warmer energy has inverse root-energy rate at least $H_*=8.6743863738\ldots$. This includes the raw lift here, because its exact $K_a$ balance controls the otherwise nonzero threshold term. Every threshold-free compact lift also has source-variation rate at least $H_*$. A [buffered threshold projection](buffered-threshold-projection.md) can enforce exact compatibility at controlled extra cost if a raw lift is affordable, but the present family fails that premise.

More generally, [local redistribution necessity](local-redistribution-necessity.md) shows that a budget-admissible repair must remove almost all of the original positive cold-window mass in every sufficiently small fixed inner collar, even if it adds arbitrary extra positive response elsewhere. The remaining constructive target therefore requires leading depletion near the gap itself; the warm scalar reservoir alone cannot supply it.
