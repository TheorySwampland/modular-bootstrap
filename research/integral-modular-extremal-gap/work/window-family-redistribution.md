# Window-family obstruction and the cold positive reservoir

The actual initialized continuum has positive mass as well as negative mass of exact exponent $R_\kappa$ in every sufficiently small fixed collar above its protected gap. This remains true for the excess above every fixed floor $\varepsilon\rho_a^{(1)}$, $0\le\varepsilon<1$. The leading response is therefore a large cancellation between both signs near the gap.

The explicit warm-donor response in [actual signed annulus repair](actual-signed-annulus-repair.md) cannot have an affordable inverse lift. Balancing its single cold window leaves a continuum of neighboring window moments uncompensated. More generally, clipping the whole deficit and removing continuum only at energies bounded a fixed distance above the gap forces root-energy and compact source-variation exponent at least $8.6743863738\ldots$. This exceeds the proposed reserve $7.5398223686\ldots$, even though the ordinary donor mass can have a smaller exponent.

The $8.6743863738\ldots$ cost bound concerns the specified clipping-and-depletion response form. The broader [local redistribution necessity](local-redistribution-necessity.md) shows that every repair within the proposed reserve must remove leading positive mass from every small fixed cold collar, even when arbitrary extra positive additions are allowed. The cold positive reservoir identifies an actual supply for that required removal. No useful inverse upper bound for a full-annulus repair follows here.

The [entry](../ENTRY.md) was reread in full. Use the full-kernel source identities and negative-collar estimate in [intrinsic annulus sign](intrinsic-annulus-sign.md), the normalized window moment argument and fixed-floor response in [actual signed annulus repair](actual-signed-annulus-repair.md), and the actual compact initializer in [intrinsic initialization](intrinsic-initialization.md). These new deductions await independent review.

## A family of actual cold moments

Fix $\kappa=.15$, $\beta=.36$, $D=\kappa a$, $C=\beta a$, and $X=\Omega_C\setminus\Omega_D$. Let $r_a$ be an actual intrinsic or compact initializer satisfying the admitted identities and root-energy bound $R_\kappa$ from the negative-collar theorem. For a fixed $0\le\varepsilon<1$, put

$$
f_a=r_a-\varepsilon\rho_a^{(1)},\qquad
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}.
\tag{WFR-1}
$$

For every fixed $\kappa<b\le\beta$, define on $X$

$$
K_{a,b}(E,J)=
\begin{cases}
-e^{4\pi ba}U_{ba}(E),&E<ba,\\
0,&E\ge ba,
\end{cases}
\qquad
h_b(x)=4\pi\sqrt{b(b-x)}\quad(\kappa\le x<b).
\tag{WFR-2}
$$

Here $U_{ba}$ is the actual order-$32$ unit-origin odd window. It is negative throughout the physical cold interval $D\le E\le ba$ for all large charges, so $K_{a,b}\ge0$. On fixed compact cold intervals its action is $h_b(E/a)$, and its maximum is at most $e^{a h_b(\kappa)+o(a)}$.

Exactly as for the outer window, the negative moment has the attained rate

$$
N_{a,b}:=\int_XK_{a,b}(f_a)_-\,d\omega,
\qquad
\boxed{\lim a^{-1}\log N_{a,b}
=H(b):=R_\kappa+h_b(\kappa).}
\tag{WFR-3}
$$

For the upper bound, $(f_a)_-\le|r_a-\rho_a^{(1)}|$ and the actual local $L^2$ estimate has rate $R_\kappa$. For the lower bound, $(f_a)_-\ge(r_a)_-$; integrate the known negative collar on $E<da$ for fixed $\kappa<d<b$ and then let $d\downarrow\kappa$ after the charge limit. All spin rows remain present.

The signed moment is also evaluated, rather than bounded by its positive and negative parts separately:

$$
M_{a,b}:=\int_XK_{a,b}f_a\,d\omega,
\qquad
\boxed{M_{a,b}>0\ \text{eventually},\qquad
\lim a^{-1}\log M_{a,b}
=R(b):=4\pi\sqrt{b(1+b)}.}
\tag{WFR-4}
$$

To prove this, pair the ordinary identity for $-U_{ba}$ with the full seed $\chi_a=\delta_{(D,0)}+q_a\,d\omega$, whose threshold is $6$. The exact continuum equation on $\Omega_D$ gives

$$
\begin{aligned}
M_{a,b}
={}&-e^{4\pi ba}\int_{\{E<ba\}}U_{ba}
\bigl[\rho_a^{\rm MWK}-\varepsilon\mathbf1_X\rho_a^{(1)}\bigr]\,d\omega
+6e^{4\pi ba}\\
&+e^{4\pi ba}\int_{\{E\ge ba\}}U_{ba}\,d[P\chi_a]
+e^{4\pi ba}U_{ba}(D).
\end{aligned}
\tag{WFR-5}
$$

The canonical scalar saddle is $x_b=b/(1+b)$, and the normalized compact vacuum action is
$4\pi[\sqrt{x}+\sqrt{b(b-x)}]$.
Its maximum is $R(b)$. The canonical coefficient is $1$ inside $\Omega_D$ and $1-\varepsilon>0$ outside, so the saddle retains its positive sign and rate whether it lies inside, outside, or on the cleared boundary. The microscopic positive lobe of $U_{ba}$ and the full vacuum remainder have smaller action. The latter's largest normalized action is at most $4\pi\sqrt{b(b+1/4)}<R(b)$.

The normalized tail term in (WFR-5) has upper rate $R_\kappa<R(b)$, using form Cauchy--Schwarz and the separate protected column. The threshold constant has rate $4\pi b<R(b)$, and the protected atom term has rate $h_b(\kappa)<R(b)$. This proves (WFR-4) without omitting the atom, direct seed, arithmetic terms, or infinite output tail.

## Both signs in every small collar

For $0<\kappa<1/3$, direct algebra gives

$$
H(b)>R(b)
\quad\Longleftrightarrow\quad
\kappa<b<b_0,
\qquad
b_0=\frac{\kappa(1+\kappa)}{1-3\kappa}.
\tag{WFR-6}
$$

At $\kappa=.15$, $b_0=.3136363636\ldots$. In that range, the positive moment satisfies

$$
\int_XK_{a,b}(f_a)_+\,d\omega
=N_{a,b}+M_{a,b}
=N_{a,b}\bigl(1+e^{-[H(b)-R(b)]a+o(a)}\bigr).
\tag{WFR-7}
$$

Thus the positive and negative cold moments have the same leading size, while their signed difference has a strictly smaller exponential rate.

Let $0<\delta\le\kappa^2=.0225$ be fixed and set
$A_{a,\delta}=\Omega_D^c\cap\{\kappa a<E<(\kappa+\delta)a\}$.
Choose a fixed $b$ with $\kappa<b<\kappa+\delta$. The support of $K_{a,b}$ lies in this collar. Dividing (WFR-7) by its maximum weight proves a positive ordinary-mass lower exponent $R_\kappa$. The matching upper bound follows from
$(f_a)_+\le(1-\varepsilon)\rho_a^{(1)}+|r_a-\rho_a^{(1)}|$:
the canonical collar rate is at most $4\pi\sqrt{\kappa+\delta}\le R_\kappa$, and the correction has local $L^2$ rate at most $R_\kappa$. Polynomial reference volume transfers the lower mass exponent to the physical $L^2$ norm. Together with the known negative-part result,

$$
\boxed{
\begin{aligned}
\lim a^{-1}\log\int_{A_{a,\delta}}(f_a)_+\,d\omega
&=\lim a^{-1}\log\int_{A_{a,\delta}}(f_a)_-\,d\omega=R_\kappa,\\
\lim a^{-1}\log\|(f_a)_+\|_{L^2(A_{a,\delta})}
&=\lim a^{-1}\log\|(f_a)_-\|_{L^2(A_{a,\delta})}=R_\kappa.
\end{aligned}}
\tag{WFR-8}
$$

These are actual positive and negative excesses over the fixed floor, not just an unsigned correction estimate. The collar width is fixed before taking the charge limit. Neither sign is assigned to a particular spin row.

## Every window constrains an admitted lift

Let $\eta_a$ be any admitted density correction with zero threshold and zero complete response on $\Omega_D$, and let $y_a=(P\eta_a)|_X$. For every fixed $\kappa<b\le\beta$, the same removed-tail argument gives

$$
\left|\int_XK_{a,b}y_a\,d\omega\right|
\le e^{o(a)}\sqrt{Q(\eta_a)}.
\tag{WFR-9}
$$

If the source is supported in $\Omega_C$, the full physical kernel estimate also gives

$$
\left|\int_XK_{a,b}y_a\,d\omega\right|
\le e^{o(a)}\|\eta_a\,d\omega\|_{\rm TV}.
\tag{WFR-10}
$$

The source cutoff may exceed $ba$: the ordinary identity is global, and its entire omitted region $E\ge ba$ is retained in the tail estimate. Thus balancing only the $b=\beta$ moment does not remove the constraints at nearby fixed $b$.

## Warm-only clipping and depletion cannot fit the budget

Consider a floor-attaining response of the form

$$
y_a=(f_a)_--z_a,\qquad
0\le z_a\le(f_a)_+,\qquad
\operatorname{supp}z_a\subset\{E\ge sa\}\cap X,
\tag{WFR-11}
$$

where $s>\kappa$ is fixed. It clips the deficit and only removes continuum elsewhere; it adds nothing beyond the clipped deficit. The SAR warm-cell construction is of this form. The allowed $z_a$ here can occupy many cells and spin rows with arbitrary charge-dependent weights.

Suppose first that $\kappa<s<\beta$. For each fixed $s<b<\beta$, the Bessel estimates give uniformly on $E\ge sa$

$$
K_{a,b}(E,J)
\le e^{a[h_b(s)-h_\beta(s)]+o(a)}K_{a,\beta}(E,J).
\tag{WFR-12}
$$

For $E\ge ba$ the left side is zero. On $sa\le E<ba$, the denominator window stays a fixed distance inside its cold region. Its lower estimate and the uniform upper estimate for the numerator, including its turning point, reduce the comparison to the maximum of $h_b(x)-h_\beta(x)$. This difference strictly decreases with $x$ for $x>0$, so its maximum is at $x=s$. No spin-dependent comparison is used.

Assume along an unbounded charge sequence that either applicable correction norm in (WFR-9)--(WFR-10) has upper rate $G<H(\beta)$. The outer moment then forces

$$
\int_XK_{a,\beta}z_a\,d\omega
=N_{a,\beta}+O(e^{Ga+o(a)}),
\qquad
\lim a^{-1}\log\int_XK_{a,\beta}z_a\,d\omega=H(\beta).
\tag{WFR-13}
$$

Using (WFR-12), its neighboring donor moment has upper rate
$H(\beta)+h_b(s)-h_\beta(s)$.
This is strictly below the required negative moment $H(b)$, because

$$
\begin{aligned}
H(b)-[H(\beta)+h_b(s)-h_\beta(s)]
&=[h_b(\kappa)-h_b(s)]-[h_\beta(\kappa)-h_\beta(s)]>0,\\
\partial_bh_b(x)
&=\frac{2\pi(2b-x)}{\sqrt{b(b-x)}},\qquad
\partial_x\partial_bh_b(x)>0\quad(x>0).
\end{aligned}
\tag{WFR-14}
$$

Consequently $\int_XK_{a,b}y_a$ is eventually positive and has exact rate $H(b)$. Equations (WFR-9)--(WFR-10) require $G\ge H(b)$ for every fixed $s<b<\beta$. Sending $b\uparrow\beta$ contradicts $G<H(\beta)$. If $s\ge\beta$, the outer donor moment is zero and (WFR-3) gives the obstruction directly.

The subsequence argument proves the actual necessary bounds

$$
\boxed{
\liminf a^{-1}\log\sqrt{Q(\eta_a)}\ge H(\beta),
\qquad
\liminf a^{-1}\log\|\eta_a\,d\omega\|_{\rm TV}\ge H(\beta),
\quad H(\beta)=8.6743863738\ldots.}
\tag{WFR-15}
$$

The variation assertion uses compact support. The low-energy initial compact source has smaller energy and variation rates, so the same obstruction applies to the final source after adding such a response. This result is conditional on the existence of an admitted lift; a response failing exact threshold compatibility is already unavailable for that separate reason.

## Consequence for the explicit warm donor

The SAR response takes $z_a=\lambda_{a,\varepsilon}\mathbf1_{B_a}(f_a)_+$ at the scalar saddle $x_\beta=\beta/(1+\beta)$. Its ordinary removal rate $6.3468624106\ldots$ is below the exterior cap, and its $K_{a,\beta}$ moment vanishes exactly. Nevertheless (WFR-15) proves that an exact threshold-free lift of that profile is over budget.

The same lower bound holds for its raw compact inverse lift $\xi_a=\mathcal L(S^{-1}y_a)$, without assuming zero threshold. Indeed, write $t_a=t(\xi_a\,d\omega)$. The exact zero outer moment and the ordinary window identity give

$$
|t_a|\le e^{-4\pi\beta a+o(a)}\sqrt{Q(\xi_a)},
\qquad
\left|\int_XK_{a,b}y_a\,d\omega\right|
\le e^{o(a)}\sqrt{Q(\xi_a)}
+e^{4\pi ba}|t_a|.
\tag{WFR-16}
$$

For $b\le\beta$, the second term is no larger in exponent than the first. The preceding neighboring-window proof therefore applies unchanged and forces root-energy exponent at least $H(\beta)$ for the raw inverse itself. Adding a lower-rate positive floor buffer also leaves all rates in that proof unchanged, provided its weighted negative-moment contribution is smaller than $H(b)$.

The [buffered threshold projection](buffered-threshold-projection.md) can remove the exact threshold constraint cheaply from a genuinely affordable balanced raw lift; it cannot turn this over-budget raw inverse into such a lift. A viable next response must change the leading redistribution, rather than merely correct the scalar compatibility of the warm-donor profile.

Equation (WFR-8) supplies an actual cold positive reservoir for that task. Using it requires control of signed cancellations across the window family, or a source-sensitive inverse estimate such as the restricted contact-band construction. Matching the exponential sizes of the two cold parts alone does not supply either result.
