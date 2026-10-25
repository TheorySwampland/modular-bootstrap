# Threshold projection of a balanced annulus response

Exact threshold compatibility need not be established by signing the inverse price or comparing its values on donor cells. A response with zero cold-window moment has an exponentially small threshold relative to the energy of its raw compact inverse lift. Subtracting that threshold times the compact minimum anchor enforces compatibility exactly and changes the annulus continuum by a controlled amount. A fixed positive buffer absorbs this change whenever the raw inverse lift fits the proposed reserve.

The projection preserves the raw inverse-energy exponent: its relative energy change is at most $e^{-8\pi(C-D)+o(a)}$. Thus it does not repair an expensive raw lift. In particular, the warm-donor response in [signed annulus repair](actual-signed-annulus-repair.md) remains excluded by the [window-family obstruction](window-family-redistribution.md), even though its threshold can be projected away. The result below is a constructive reduction for a future response with an affordable raw inverse cost; it does not supply that response.

The [entry](../ENTRY.md) was reread in full. The compact minimum anchor and its ordinary variation are from [intrinsic initialization](intrinsic-initialization.md). The actual all-spin exterior price bound is [minimum energy anchor](minimum-energy-anchor.md), equation (8). The finite-annulus lift is from [positive annulus completion](annulus-positive-completion.md), and the cold-window tail estimate is recorded in signed annulus repair. The full kernel, arithmetic contribution, scalar rank term, and protected atom are retained. These deductions await independent review.

## Raw lift and exact threshold

Fix $D=\kappa a$, $C=\beta a$, with $\kappa=.15$, $\beta=.36$, and put $I=\Omega_D$, $X=\Omega_C\setminus I$. Retain the actual Schur operator $S$ and interior-clearing lift $\mathcal L$. Let $y_a\in L^2(X,d\omega)$ be a real desired continuum change. Its unique compact raw lift is

$$
\xi_a=\mathcal L(S^{-1}y_a),\qquad
(P\xi_a)|_I=0,\qquad (P\xi_a)|_X=y_a,
\qquad
F_a^2=Q(\xi_a)=\langle y_a,S^{-1}y_a\rangle_X.
\tag{BTP-1}
$$

The density is supported in $\Omega_C$. The annulus has finite physical reference volume, so $y_a\,d\omega$ has finite variation. The accepted ordinary-measure inverse makes $\xi_a\,d\omega$ finite as well, including its scalar density near the origin. It has no atom. Its threshold is exactly

$$
t_a=t(\xi_a\,d\omega)=\langle\zeta_C,y_a\rangle_X.
\tag{BTP-2}
$$

Use the same untilted cold weight as in signed annulus repair,

$$
K_a(E,J)=-e^{4\pi C}U_C(E)\mathbf1_{\{E<C\}}
\quad\text{on }X,
\qquad
\Delta_a(E,J)=\mathbf1_{\{E\ge C\}}U_C(E),
\tag{BTP-3}
$$

where $U_C$ is the fixed-order $32$ unit-origin odd window. For large $a$, $K_a\ge0$. Suppose the desired response satisfies the single exact moment condition

$$
\int_XK_a y_a\,d\omega=0.
\tag{BTP-4}
$$

The full odd-window identity is $t_a+\int U_C P\xi_a\,d\omega=0$. The part with $E<C$ vanishes by (BTP-4), because it is contained in $\Omega_C$ and the response is zero on $I$. Hence

$$
t_a=-Q(\Delta_a,\xi_a),\qquad
Q(\Delta_a)\le e^{-8\pi C+o(a)},\qquad
\boxed{|t_a|\le e^{-4\pi C+o(a)}F_a.}
\tag{BTP-5}
$$

The pairing includes the direct seed on the part of $X$ with $E\ge C$, and the entire induced exterior. Only the decaying tail $\Delta_a$ enters a Hilbert or quadratic-form norm. No scalar Hilbert norm is assigned to the unit-origin window itself. Equation (BTP-5) uses the actual threshold, without any approximation to $\zeta_C$ or a sign hypothesis for it.

## Orthogonal compact projection

Write

$$
\Gamma=\mathfrak c_D-\mathfrak c_C
=e^{-8\pi D+o(a)},\qquad
\theta=\theta_{D,C},\qquad
\eta_a=\xi_a-t_a\theta.
\tag{BTP-6}
$$

The exact anchor identities give $t(\theta\,d\omega)=1$, $P\theta|_I=0$, $P\theta|_X=\zeta_D/\Gamma$, and $Q(\theta)=1/\Gamma$. Therefore

$$
t(\eta_a\,d\omega)=0,\qquad
(P\eta_a)|_I=0,\qquad
(P\eta_a)|_X=y_a-t_a\frac{\zeta_D}{\Gamma}.
\tag{BTP-7}
$$

The minimum-anchor identity $Q(\xi_a,\theta)=t_a/\Gamma$ makes the energy calculation exact:

$$
\boxed{Q(\eta_a)=F_a^2-\frac{t_a^2}{\Gamma}\le F_a^2.}
\tag{BTP-8}
$$

Together with (BTP-5), it gives the stronger relative statement, whenever $F_a>0$,

$$
0\le1-\frac{Q(\eta_a)}{F_a^2}
=\frac{t_a^2}{\Gamma F_a^2}
\le e^{-8\pi(C-D)+o(a)}.
\tag{BTP-9}
$$

Thus the projected and raw lift have the same square-root energy exponent. The threshold component is an exponentially small fraction of the raw energy. A large raw inverse cost cannot be attributed primarily to failure of the scalar compatibility condition.

## Uniform response and ordinary variation

The actual exterior price estimate holds on every physical point outside $I$, including the continuous numerator limits at spin edges:

$$
|\zeta_D(E,J)|
\le\operatorname{poly}(D,E)e^{o(D)}\sqrt{\mathfrak c_D}.
\tag{BTP-10}
$$

This is an estimate for the full price. Its proof uses the compact affine representation of $\zeta_D$, local positive-form observation bounds, and analytic continuation of that same full kernel. It is uniform in all output spins and does not require a sparse charge sequence or a lower bound on the length of newly opened annulus rows. On $X$, $E\le2C=O(a)$, so (BTP-5)--(BTP-6) imply

$$
\boxed{
\sup_X\left|t_a\frac{\zeta_D}{\Gamma}\right|
\le e^{-4\pi(C-D)+o(a)}F_a.}
\tag{BTP-11}
$$

Polynomial factors have been absorbed into $e^{o(a)}$. This controls the complete change introduced by the threshold projection, including the direct anchor density.

The compact anchor also has $\|\theta\,d\omega\|_{\rm TV}\le e^{8\pi D+o(a)}$. Thus its additional source variation satisfies

$$
\boxed{
\|t_a\theta\,d\omega\|_{\rm TV}
\le e^{-4\pi(C-2D)+o(a)}F_a.}
\tag{BTP-12}
$$

At the stated cutoffs $\beta>2\kappa$, this is exponentially smaller than $F_a$. If the raw density has variation upper rate $V$ and $F_a$ has upper rate $G$, then

$$
\limsup a^{-1}\log\|\eta_a\,d\omega\|_{\rm TV}
\le\max\{V,\ G-4\pi(\beta-2\kappa)\}.
\tag{BTP-13}
$$

An energy bound for the raw lift alone is not a variation bound for that raw lift. Equation (BTP-13) records exactly the additional variation cost of enforcing the threshold.

## A buffer preserves the full floor

Let $r_a$ be the actual compact minimum initializer continuum, and fix $0\le\varepsilon<1$. Choose a fixed buffer exponent $g$ and suppose a $K_a$-balanced response satisfies

$$
r_a+y_a\ge\varepsilon\rho_a^{(1)}+e^{ga}
\quad\text{a.e. on }X,
\qquad
\limsup a^{-1}\log F_a=G,
\qquad G<g+4\pi(\beta-\kappa).
\tag{BTP-14}
$$

Equation (BTP-11) is then $o(e^{ga})$, uniformly on $X$. The actual threshold-free projected correction consequently obeys

$$
\boxed{
r_a+(P\eta_a)|_X\ge\varepsilon\rho_a^{(1)}
\quad\text{a.e. on }X
\quad\text{for all sufficiently large }a.}
\tag{BTP-15}
$$

The buffer is positive even at canonical spin-edge zeros, so this statement does not rely on a pointwise lower bound for $\rho_a^{(1)}$ near those zeros. The protected atom and the cleared inner continuum are unchanged.

At $\kappa=.15$, $\beta=.36$, one may simply set $g=5$. The relevant strict inequalities are

$$
4\pi\sqrt\beta-4\pi(\beta-\kappa)
=4.9008845396\ldots<5<R_\kappa=5.2192057007\ldots.
\tag{BTP-16}
$$

Thus every raw root-energy rate strictly below the proposed reserve cap $4\pi\sqrt\beta$ satisfies the buffer condition. If the raw variation also has a strict cap margin, then (BTP-8), (BTP-13), and the initial source's smaller variation rate show that the final compact source retains both margins. Its exact modular completion has the desired inner atom, zero scalar threshold, and the annulus floor (BTP-15). The exterior response of the added correction is controlled by its unchanged energy through the accepted exterior estimate.

The low buffer exponent does not change the existing deficit and donor rate bookkeeping. Indeed,
$[\varepsilon\rho_a^{(1)}+e^{5a}-r_a]_+$ lies between the old deficit and that deficit plus $e^{5a}$. Its $K_a$-moment still has exact rate $H_*=R_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}$, since the buffer contributes at most rate $5+4\pi\sqrt{\beta(\beta-\kappa)}<H_*$. On the old warm scalar donor cell, the canonical rate $6.4653443422\ldots$ still dominates both the initial correction and the buffer.

This bookkeeping does not establish an affordable raw inverse lift. In particular, adding this buffer to the warm-only clipping-and-depletion response leaves it within the class excluded by the window-family obstruction. Its raw lift cannot satisfy the strict energy premise in (BTP-14) at the reserve cap: the other cold windows still force the larger rate $H_*$. Equations (BTP-5)--(BTP-9) also show why projecting its threshold cannot remove that obstruction. A viable response must arrange the required signed redistribution across the cold collar and satisfy the complete inverse-energy estimate. Once such a buffered response is found, the exact $\zeta_C$ compatibility follows from the construction here without a separate sign theorem. The [energy-only integer transfer](energy-floor-integer-transfer.md) then completes the spectrum from this ordinary compact lift and its full-annulus floor, without requiring a separate raw source-variation exponent bound.
