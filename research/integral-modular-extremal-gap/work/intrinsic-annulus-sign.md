# Negative annulus of the intrinsic initializer

The actual intrinsic minimum-energy initializer is not nonnegative near its protected gap. Its continuum has negative mass of exact exponential rate

$$
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}
=5.2192057007\ldots,\qquad \kappa=3/20,
\tag{IAS-1}
$$

in every fixed exterior energy collar immediately above $E=\kappa a$. The same conclusion holds for the actual compact initializer in [compact signed initialization](threshold-dual-control.md), at all sufficiently large charges covered by its energy theorem. Neither a sparse charge sequence nor a pointwise inverse estimate is needed.

The complete weighted annulus deficit at outer cutoff $C=.36a$ consequently has exact rate $8.6743863738\ldots$, above the sufficient reserve cap $7.5398223686\ldots$. Thus the previously unresolved deficit cap fails for these specified initializer families. This is not an obstruction to other initializers: positivity requires a larger complete density energy, and that larger energy has not been excluded under the source variation budget.

The [entry](../ENTRY.md) was reread in full. The new argument applies the actual sign-compatible window of [positive annulus variation](neutral-dual-bound.md) in the positive quadratic form, instead of bounding its removed tail by source variation. The intrinsic initializer and its energy are from [minimum-energy anchoring](minimum-energy-anchor.md) and [threshold Schur representation](threshold-schur-representer.md). The compact family is the fixed source in [threshold dual control](threshold-dual-control.md). All kernel terms, vacuum terms, spin rows and the protected atom are retained. These new deductions await independent review.

## Admitted source and density energy

Write $I=\Omega_D$, $D=\kappa a$, and let the ordinary physical seed be

$$
\chi_a=\nu_a+q_a\,d\omega,
\qquad \nu_a=\delta_{(D,0)},\qquad t(\chi_a)=6.
\tag{IAS-2}
$$

Assume its complete positive-energy measure, after adding the full canonical vacuum, is

$$
\Phi_a=\nu_a+r_a\,d\omega,
\qquad
r_a=\rho_a^{\rm MWK}+Pq_a+R\nu_a,
\qquad
r_a|_I=0,
\tag{IAS-3}
$$

where the continuum equation on $I$ excludes the separately retained protected atom. Here $P=1+R$ is the accepted full positive completed operator. The density is an admitted vector of its positive form, with convergent ordinary threshold and kernel pairings. Compact density seeds and the intrinsic anchor's decaying tails both satisfy these hypotheses. The protected atom is never assigned a Hilbert norm.

Put $\mathcal E_a=\sqrt{Q(q_a)}$. Both actual families obey

$$
\limsup_{a\to\infty}\frac1a\log\mathcal E_a\le R_\kappa.
\tag{IAS-4}
$$

For the compact family this is the exact orthogonal decomposition in threshold dual control. For the intrinsic family the same interior source and threshold coefficient are used, with $Q(\theta_D^*)=\mathfrak c_D^{-1}$, so the identical orthogonal decomposition proves (IAS-4).

## A tail with small quadratic energy

Fix

$$
\kappa<b<\frac{\kappa}{1-\kappa},\qquad
u_b(x)=4\pi[\sqrt{b(b-x)}-b],\qquad
L(b)=4\pi[\sqrt{b(1+b)}-b].
\tag{IAS-5}
$$

Use the fixed-order odd window $U_{ba}$ and choose $\lambda$ strictly between $L'(b)$ and $\partial_bu_b(\kappa)$. The [sign-compatible construction](neutral-dual-bound.md) supplies

$$
W_a=a\lambda U_{ba}-\partial_bU_{ba},
\qquad W_a(0)=a\lambda,
\qquad W_a=w_a+\delta_a.
\tag{IAS-6}
$$

The compact test $w_a$ agrees with $W_a$ up to $E=ba-1$, is zero above $ba$, and is nonnegative at every physical point with $E\ge D$. The tail $\delta_a$ vanishes below $ba-1$. The actual full-vacuum pairing is

$$
\mathcal L_a=-\int w_a\rho_a^{\rm MWK}\,d\omega>0,
\qquad
\frac1a\log\mathcal L_a\longrightarrow L(b).
\tag{IAS-7}
$$

Its saddle $E/a=b/(1+b)$ lies strictly inside the cleared band. The fixed window order may remain $32$ throughout this proof.

The new norm observation is

$$
0\le Q(\delta_a)\le e^{-8\pi ba+o(a)}.
\tag{IAS-8}
$$

Indeed, the turning region has width at most a constant and amplitude $e^{-4\pi ba+O(\sqrt a)}$ times a polynomial. Above $2ba$, the cutoff derivative has power at most $(E/(ba))^{-16-1/4}$, with polynomial charge factors. The all-spin measure of a dyadic energy shell is polynomial in its endpoint. Thus its Hilbert norm and its ordinary variation weighted by $1+\sqrt E\log(2+E)$ are each at most $e^{-4\pi ba+o(a)}$. The full physical kernel bound controls the double integral in $Q$ by the square of these norms. Positivity and all cross pairings follow by truncating the tail in that form. In particular, no Hilbert norm is assigned to the unit-origin function $W_a$ itself.

Cauchy–Schwarz in the positive form, together with a separate physical-column estimate for the atom, gives

$$
\begin{aligned}
\left|\int\delta_a(Pq_a)\,d\omega\right|
&=|Q(\delta_a,q_a)|\le e^{-4\pi ba+o(a)}\mathcal E_a,\\
\left|\int\delta_a\,d[P\nu_a]\right|
&\le e^{-4\pi ba+o(a)}.
\end{aligned}
\tag{IAS-9}
$$

The direct atom is absent from the second integral because $\delta_a(D)=0$; its induced full column is polynomially bounded. These estimates include all output spins and the infinite tail.

## Necessary energy for positivity

The exact ordinary odd-window identity is

$$
\int W_a\,d[P\chi_a]=-6a\lambda.
\tag{IAS-10}
$$

Only the physical source completion is paired with the full window. The exponentially growing vacuum is paired solely with compact $w_a$. Equations (IAS-3), (IAS-7), and (IAS-10) yield

$$
\int w_a\,d\Phi_a
=-\mathcal L_a-6a\lambda-\int\delta_a\,d[P\chi_a].
\tag{IAS-11}
$$

If the continuum is nonnegative on $\Omega_{\beta a}\setminus I$, where $b<\beta$, the left side is nonnegative. Its protected atom contributes with the same nonnegative sign. Hence (IAS-9) proves

$$
\mathcal E_a+1\ge
\exp\{4\pi\sqrt{b(1+b)}\,a+o(a)\}.
\tag{IAS-12}
$$

Taking $b$ upward to $b_*:=\min\{\beta,\kappa/(1-\kappa)\}$ gives the necessary density-energy bound

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log(1+\sqrt{Q(q_a)})
\ge4\pi\sqrt{b_*(1+b_*)}.}
\tag{IAS-13}
$$

At $\kappa=.15$, $\beta=.36$, this lower rate is

$$
\frac{4\pi\sqrt\kappa}{1-\kappa}
=5.7258051896\ldots>R_\kappa.
\tag{IAS-14}
$$

Unlike the earlier variation bound, this is a bound on the full quadratic energy of the actual density correction. It applies also to admitted noncompact sources; compact support was not used in (IAS-8)--(IAS-13). It does not imply that source variation must exceed the exterior cap.

## Actual negative witness

For either specified initializer, (IAS-4) makes the error in (IAS-11) exponentially smaller than $\mathcal L_a$, since

$$
R_\kappa-4\pi b<L(b)\qquad(b>\kappa).
\tag{IAS-15}
$$

Consequently

$$
\boxed{\int w_a\,d\Phi_a
=-\mathcal L_a(1+o(1))<0.}
\tag{IAS-16}
$$

The continuum vanishes in $I$, and $w_a$ is nonnegative everywhere outside $I$. Moreover the protected unit atom contributes $w_a(D)>0$. Thus the negative continuum is attained on

$$
S_{a,b}=\Omega_{\kappa a}^{\,c}\cap\{\kappa a<E<ba\}.
\tag{IAS-17}
$$

This is a statement about the actual full signed density. It identifies negative measure in at least one physical spin row, without claiming that this row must be scalar.

The fixed-order Bessel bounds also give

$$
\sup_{S_{a,b}}w_a\le e^{a u_b(\kappa)+o(a)}.
\tag{IAS-18}
$$

On the cold interval its exponential action decreases with $E/a$; the turning region has the smaller action $-4\pi b+o(1)$. Thus (IAS-16), including its nonnegative atom contribution, implies

$$
\int_{S_{a,b}}(r_a)_-\,d\omega
\ge e^{aM_\kappa(b)+o(a)},
\qquad
M_\kappa(b)=4\pi[\sqrt{b(1+b)}-\sqrt{b(b-\kappa)}].
\tag{IAS-19}
$$

Here $(r_a)_-=\max\{-r_a,0\}$. As $b\downarrow\kappa$, the lower rate tends to $R_\kappa$.

If $b<2\kappa$, every point of $S_{a,b}$ also satisfies $|J|/a<2\sqrt{\kappa(b-\kappa)}$: outside the shaped band one has $E>D+J^2/(4D)$, while rows $|J|\ge2D$ cannot occur below $ba$. Thus the macroscopic witness approaches the scalar gap location as $b\downarrow\kappa$, but it need not occupy a fixed spin row.

## Exact collar rate in ordinary mass and Hilbert norm

Fix $\delta>0$ with $\kappa+\delta<4\kappa(1+\kappa)$, and define

$$
A_{a,\delta}=\Omega_{\kappa a}^{\,c}
\cap\{\kappa a<E<(\kappa+\delta)a\}.
\tag{IAS-20}
$$

In particular every fixed $0<\delta\le\kappa^2=.0225$ is allowed. For each fixed $b$ sufficiently close to $\kappa$, $S_{a,b}\subset A_{a,\delta}$. Taking the charge limit first and then $b\downarrow\kappa$ in (IAS-19) proves a negative-mass lower exponent $R_\kappa$ on this fixed collar.

Its physical reference volume is polynomial in $a$. For example, on $D\le E\le\gamma a$, division by $D$ and the elementary row integral $\int E\,d\omega_J=\sqrt{E^2-J^2}$ give volume at most $3\gamma^2a/\kappa$ for large $a$. Cauchy–Schwarz therefore transfers the same lower exponent to the physical $L^2(d\omega)$ norm.

For the matching upper bound, let $B_W$ be a rectangular physical band of cutoff $W=O(a)$ containing the collar. For every Hilbert test $v$ supported there,

$$
|\langle v,Pq_a\rangle|=|Q(v,q_a)|
\le \sqrt{\|P_{B_W}\|}\,\|v\|_2\sqrt{Q(q_a)}.
\tag{IAS-21}
$$

The accepted polynomial bound on $\|P_{B_W}\|$ yields a local $L^2$ bound of rate $R_\kappa$. This argument also holds for the intrinsic noncompact source by its admitted form truncations; $q_a$ need not be supported in the observation band. The protected column has only polynomial size. Since $\rho_a^{(1)}\ge0$, the negative part of $r_a$ is bounded by the absolute complete correction plus the MWK remainder. The latter has $L^2$ rate at most $2\pi\sqrt{\kappa+\delta}<R_\kappa$ on this collar, including all integrable spin edges.

Combining these upper bounds, the polynomial volume, and (IAS-19) proves

$$
\boxed{
\begin{aligned}
\lim_{a\to\infty}\frac1a\log\int_{A_{a,\delta}}(r_a)_-\,d\omega
&=R_\kappa,\\
\lim_{a\to\infty}\frac1a\log\|(r_a)_-\|_{L^2(A_{a,\delta},d\omega)}
&=R_\kappa.
\end{aligned}}
\tag{IAS-22}
$$

These statements use only the admitted source identities (IAS-2)--(IAS-3), the energy bound (IAS-4), and the complete vacuum estimates. They therefore apply to any other initializer satisfying those same hypotheses, in addition to the actual intrinsic and fixed compact families. They hold along every charge family on which those hypotheses hold. The limit $b\downarrow\kappa$ is taken after the charge limit; no conclusion about a prescribed shrinking collar is asserted. No pointwise limiting profile or particular negative spin is needed.

## Actual weighted annulus deficit

Set $C=\beta a$, $\beta=.36$, $X=\Omega_C\setminus\Omega_D$, and use the existing propagation weight

$$
\mathcal R_C(E,J)=\sqrt{C(\tau_J(C)-E)},
\qquad \tau_J(C)=C+\frac{J^2}{4C}.
\tag{IAS-23}
$$

On $X$ its maximum is $a\sqrt{\beta(\beta-\kappa)}$. On $S_{a,b}$ it is at least $a\sqrt{\beta(\beta-b)}$. Thus (IAS-19), followed by $b\downarrow\kappa$, gives a lower exponent $R_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}$ for the weighted negative mass.

For any fixed $0\le\varepsilon<1$, define the actual floor deficit

$$
\mathcal M_a(\varepsilon)=
\int_X e^{4\pi\mathcal R_C(E,J)}
(\varepsilon\rho_a^{(1)}(E,J)-r_a(E,J))_+\,d\omega.
\tag{IAS-24}
$$

It dominates that weighted negative mass. Conversely, its integrand before weighting is at most $|r_a-\rho_a^{(1)}|$. The same local form bound (IAS-21) applies throughout $X$. The full shaped-band MWK remainder has rate at most $2\pi\sqrt\beta<R_\kappa$, and the physical annulus volume is polynomial. Multiplying the resulting $L^1$ upper bound by the maximum weight proves

$$
\boxed{
\lim_{a\to\infty}\frac1a\log\mathcal M_a(\varepsilon)
=R_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}
=8.6743863738\ldots.}
\tag{IAS-25}
$$

The same argument gives this exact exponent for $\|e^{4\pi\mathcal R_C}(r_a)_-\|_{L^2(X,d\omega)}$. This convention places the weight on the function, not on the reference measure.

The rate in (IAS-25) exceeds $4\pi\sqrt\beta=7.5398223686\ldots$. It is therefore an attained failure of the actual weighted-deficit cap for the intrinsic initializer and its fixed compact approximation, rather than a large generic upper estimate or a kernel sign warning. Any successful change must alter the actual leading response and meet the larger positive-annulus energy requirement (IAS-13). The existence and cost of such a change remain open.
