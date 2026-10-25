# Forced depletion of the positive inner collar

Any positive annulus repair within the proposed exterior budget must remove the actual initializer's positive continuum immediately above the protected gap, at the same exponential scale as its negative continuum. This holds even when the repair adds arbitrary extra positive response elsewhere. Drawing only on a warmer reservoir cannot preserve the leading positive inner collar.

More precisely, one fixed cold window shows that almost all of the original positive weighted mass must be removed: its retained fraction is at most $\exp[-(.0372395302\ldots+o(1))a]$. In every sufficiently small fixed energy collar above the gap, the removed positive ordinary mass and its physical $L^2$ norm both have exact rate $R_\kappa=5.2192057007\ldots$. The theorem allows final annulus atoms and does not assign them a Hilbert norm.

The [entry](../ENTRY.md) was reread in full. The admitted source and local form estimates are in [intrinsic annulus sign](intrinsic-annulus-sign.md). The cold window identity is from [actual signed repair](actual-signed-annulus-repair.md), its complete family of actual moments is developed in [window-family redistribution](window-family-redistribution.md), and the measure/form cost convention is from [response concentration](response-concentration.md). The new deductions retain the full vacuum and completed kernel and await independent review.

## Actual floor deficit and one probe

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\qquad C=\beta a,\qquad
X=\Omega_C\setminus\Omega_D.
\tag{LRN-1}
$$

Let $r_a$ be either the intrinsic or compact minimum initializer's actual continuum, with the unit atom at $(D,0)$ retained separately. For a fixed $0\le\varepsilon<1$, put

$$
f_a=r_a-\varepsilon\rho_a^{(1)}\quad\text{on }X,
\qquad
R=4\pi\sqrt{\kappa(1+\kappa)}=\frac{\pi\sqrt{69}}5.
\tag{LRN-2}
$$

Use the fixed probe cutoff $b=3/10$ and the order-$32$ unit-origin odd window $U_{ba}$. On $X$, define

$$
K_a(E,J)=
\begin{cases}
-e^{4\pi ba}U_{ba}(E),&E<ba,\\
0,&E\ge ba.
\end{cases}
\qquad
k_b(x)=4\pi\sqrt{b(b-x)}.
\tag{LRN-3}
$$

This weight is nonnegative for all sufficiently large $a$. Its maximum has rate $k_b(\kappa)$, and on a fixed cold interval its pointwise rate is $k_b(E/a)$. Set

$$
\begin{aligned}
H&=R+k_b(\kappa)
=\frac{\pi}{5}\bigl(\sqrt{69}+3\sqrt2\bigr),\\
V&=4\pi\sqrt{b(1+b)}=\frac{2\pi\sqrt{39}}5,\\
T&=4\pi\sqrt\beta=\frac{12\pi}{5}.
\end{aligned}
\qquad
H>V>T.
\tag{LRN-4}
$$

These are strict algebraic inequalities. For example, $V>T$ follows from $39>36$. Squaring the positive sides of $\sqrt{69}+3\sqrt2>2\sqrt{39}$ reduces it to $\sqrt{138}>23/2$, which follows from $138>529/4$. Their values are $H=7.8849354636\ldots$, $V=7.8476959333\ldots$, and $T=7.5398223686\ldots$.

The actual negative and signed moments satisfy

$$
\begin{aligned}
N_a&:=\int_XK_a(f_a)_-\,d\omega=e^{Ha+o(a)},\\
M_a&:=\int_XK_af_a\,d\omega=e^{Va+o(a)}>0
\quad\text{eventually},\\
P_a&:=\int_XK_a(f_a)_+\,d\omega=N_a+M_a
=N_a(1+o(1)).
\end{aligned}
\tag{LRN-5}
$$

For the negative moment, the attained negative mass in every fixed collar above $D$, followed by the collar width tending to zero after the charge limit, gives the lower rate $R+k_b(\kappa)$. The local form bound
$\|r_a-\rho_a^{(1)}\|_{L^2(X)}\le e^{Ra+o(a)}$
and the maximum of $K_a$ give the matching upper bound. Replacing $r_a$ by $f_a$ preserves that argument.

For the signed moment, apply the full odd-window source identity and pair the vacuum only with its compact cold part. The leading vacuum action is $V$, with scalar saddle $E/a=b/(1+b)=3/13>\kappa$. The source-tail error has upper rate $R$, the threshold term has rate $4\pi b$, and the protected atom term has rate $k_b(\kappa)$; all are smaller than $V$. The full vacuum remainder also has smaller rate. Since the saddle is strictly outside the cleared band, subtracting $\varepsilon\rho_a^{(1)}$ removes the fraction $\varepsilon$ of the leading canonical term and leaves the positive fraction $1-\varepsilon$. This proves the middle line of (LRN-5), not just an absolute upper estimate.

## Allowed correction and window budget

Let an admitted source correction have the decomposition

$$
\eta_a=\alpha_a+v_a\,d\omega,\qquad
\operatorname{supp}\alpha_a\subset\Omega_C,\qquad
\Lambda_a=\|\alpha_a\|_{\rm TV}+\sqrt{Q(v_a)}.
\tag{LRN-6}
$$

The measure $\alpha_a$ is an ordinary finite signed physical measure. The density $v_a$ may have an admitted noncompact tail. Suppose the correction has threshold zero and zero complete response on the cleared inner band, including no change to the protected unit. Write $y_a=(P\eta_a)|_X$ as a signed measure on $X$, and assume

$$
\limsup_{a\to\infty}\frac1a\log(1+\Lambda_a)\le T.
\tag{LRN-7}
$$

This hypothesis includes either a root-energy budget or a compact source-variation budget. It also applies when the final compact source has variation rate at most $T$: subtract the compact minimum initializer, whose variation has smaller rate. Relative to the intrinsic initializer, instead put the final compact measure in $\alpha_a$ and the negative of the intrinsic density in $v_a$; its root-energy rate is $R<T$, and the protected atom is subtracted separately.

The odd-window identity and the tail estimates give

$$
\left|\int_XK_a\,dy_a\right|
\le e^{o(a)}\Lambda_a
\le e^{Ta+o(a)}.
\tag{LRN-8}
$$

Indeed, only the tail $\mathbf1_{\{E\ge ba\}}U_{ba}$ enters the positive form. Its root energy and weighted ordinary variation have rate at most $-4\pi b$. Pair it separately with $\alpha_a$ through the physical kernel bound and with $v_a$ through form Cauchy--Schwarz, then multiply by $e^{4\pi ba}$. The compact cold part inside $\Omega_D$ pairs with zero correction response. No Hilbert norm is assigned to the full unit-origin window or to $\alpha_a$.

## Almost complete removal of the positive cold moment

Assume the repaired annulus attains the chosen floor:

$$
f_a\,d\omega+y_a\ge0\quad\text{on }X.
\tag{LRN-9}
$$

The negative part of $y_a$ must then be absolutely continuous. Write $(y_a)_-=z_a\,d\omega$. Measure positivity implies

$$
0\le z_a\le(f_a)_+,\qquad
(y_a)_+\ge(f_a)_-\,d\omega.
\tag{LRN-10}
$$

Define the nonnegative retained and additional measures

$$
\mathcal R_a=((f_a)_+-z_a)\,d\omega,\qquad
\mathcal S_a=(y_a)_+-(f_a)_-\,d\omega.
\tag{LRN-11}
$$

Their sum is exactly the final excess above the floor. By (LRN-5), (LRN-8), and $T<V$,

$$
\int_XK_a\,d(\mathcal R_a+\mathcal S_a)
=M_a+\int_XK_a\,dy_a
=M_a(1+o(1))
=e^{Va+o(a)}.
\tag{LRN-12}
$$

Both summands on the left are nonnegative. Consequently,

$$
\boxed{
\frac{\int_XK_a((f_a)_+-z_a)\,d\omega}{P_a}
\le e^{-(H-V)a+o(a)},\qquad
\int_XK_a\,d\mathcal S_a\le e^{Va+o(a)}.}
\tag{LRN-13}
$$

Here

$$
H-V=\frac{\pi}{5}
\bigl(\sqrt{69}+3\sqrt2-2\sqrt{39}\bigr)
=.0372395302\ldots>0.
\tag{LRN-14}
$$

Thus the repair must remove almost the entire positive cold moment already present in the initializer. Arbitrary extra positive response cannot avoid this conclusion; its weighted amount beyond the minimum deficit fill is itself bounded by the smaller rate $V$. This is a statement about the physical response change, not the signs of its source coefficients.

## Removal in every fixed inner collar

Fix $0<\delta\le\kappa^2$ and put

$$
A_{a,\delta}=X\cap
\{\kappa a<E<(\kappa+\delta)a\}.
\tag{LRN-15}
$$

The original positive moment outside this collar has strictly smaller rate than $H$. To see this, split $f_a=(1-\varepsilon)\rho_a^{(1)}+(r_a-\rho_a^{(1)})$. The canonical weighted integral over the whole cold region has upper rate $V$. On the exterior of the collar, the weight has maximum rate $k_b(\kappa+\delta)$, while the absolute correction has ordinary mass rate at most $R$. Polynomial physical volume and the local $L^2$ estimate therefore give

$$
\int_{X\setminus A_{a,\delta}}K_a(f_a)_+\,d\omega
\le
\exp\!\left\{
a\max\bigl(V,R+k_b(\kappa+\delta)\bigr)+o(a)
\right\}
=o(P_a).
\tag{LRN-16}
$$

Both inequalities in the strict exponent comparison use $\delta>0$: $V<H$ and $k_b(\kappa+\delta)<k_b(\kappa)$. Combining (LRN-13), (LRN-16), and $z_a\le(f_a)_+$ yields

$$
\int_{A_{a,\delta}}K_az_a\,d\omega
=P_a(1+o(1))=e^{Ha+o(a)}.
\tag{LRN-17}
$$

Dividing by the maximum weight gives an ordinary removed-mass lower rate $H-k_b(\kappa)=R$. For the upper bound, on this collar the canonical $L^2$ rate is at most $4\pi\sqrt{\kappa+\delta}\le R$, because $\delta\le\kappa^2$. The actual correction's local $L^2$ rate is also at most $R$. Thus $z_a\le(f_a)_+$ has an $L^2$ upper rate $R$, and the polynomial reference volume transfers this to ordinary mass. Cauchy--Schwarz gives the matching $L^2$ lower rate. Hence

$$
\boxed{
\begin{aligned}
\lim_{a\to\infty}\frac1a
\log\int_{A_{a,\delta}}z_a\,d\omega&=R,\\
\lim_{a\to\infty}\frac1a
\log\|z_a\|_{L^2(A_{a,\delta},d\omega)}&=R.
\end{aligned}}
\tag{LRN-18}
$$

The collar width is fixed before the charge limit. Neither a fixed spin row nor a prescribed shrinking collar is asserted. The result holds along any charge family satisfying the admitted source hypotheses and budget.

## Consequence for a construction

The actual initializer has leading positive and negative mass in arbitrarily small fixed collars above the gap. An affordable positive repair must replace almost all of that positive cold moment as well as filling the negative part. In particular, a correction whose negative response is supported above $(\kappa+\delta)a$ for any fixed $\delta>0$ cannot meet the proposed budget, even if it adds arbitrary extra positive response. A purely warm donor strategy cannot be repaired by adding further positive packets while leaving the cold positive continuum intact.

The theorem leaves open a local redistribution that removes both leading signs and retains a much smaller positive net response. The source-sensitive contact construction and the exact threshold projection address parts of that problem, but no complete annulus repair with the required variation has been established. This is an obstruction within the specified initializer and source-budget framework, not a new upper bound on the full class of integral modular spectra.
