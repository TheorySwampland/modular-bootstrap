# Nested threshold capacity and intrinsic initialization

The threshold capacity on a finite annulus is exactly the difference of the two intrinsic band capacities. This gives a compact minimum-energy anchor at every fixed support ratio greater than one, with ordinary variation rate at most $8\pi D$. It also identifies the complete initializers obtained from these anchors as controlled approximations to one intrinsic minimum-energy profile.

That profile is signed. The [actual negative-collar theorem](intrinsic-annulus-sign.md) proves that its low energy forces a negative part immediately outside the cleared band, and that a positive repair must have a strictly larger energy exponent. The identities here identify that additional cost without attributing it to an arbitrary window or remote-anchor choice. No improved admissible gap follows.

The [entry](../ENTRY.md) was reread in full. Use the intrinsic representer and capacity from [threshold Schur representation](threshold-schur-representer.md), the ordinary inverse and normalized price propagation from [shaped inversion](shaped-inverse.md), and the finite-annulus Schur operator from [positive annulus completion](annulus-positive-completion.md). The actual source estimates are in [compact signed initialization](threshold-dual-control.md). The new identities and estimates below have not received independent review.

## Common window and capacity difference

Let $I_B=\Omega_B$ and $P_B=1+R_{I_B}$. Use the full completed kernel. Choose any one admitted unit-origin window $U$, and use that same function at both cutoffs $0<D<C$. Define

$$
W_B=\mathbf1_{I_B^c}U,\qquad
\eta_B=W_B-P_B^{-1}R_{I_B,I_B^c}W_B.
\tag{INI-1}
$$

The second term is extended by zero outside $I_B$. The choice of $U$ does not change the resulting vector in the positive-form quotient. The accepted identities are

$$
(P\eta_B)|_{I_B}=0,\quad
(P\eta_B)|_{I_B^c}=-\zeta_B,\quad
Q(\eta_B)=\mathfrak c_B,\quad
t(\eta_Bd\omega)=-\mathfrak c_B,
\quad
\mathfrak c_B=e^{-8\pi B+o(B)}.
\tag{INI-2}
$$

For every admitted band-preserving density $v$, one also has $Q(\eta_B,v)=-t(vd\omega)$. These statements are ordinary convergent pairings or positive-form identities. They do not apply an inverse to a scalar constant in Hilbert space.

Put $X=I_C\setminus I_D$. Let $\mathcal L$ denote the finite-annulus interior-clearing lift and let $S$ be its positive invertible Schur operator:

$$
\mathcal Lw=w-P_D^{-1}R_{I_D,X}w,
\qquad
S=1+R_{X,X}-R_{X,I_D}P_D^{-1}R_{I_D,X},
\qquad
\Gamma_{D,C}=\langle\zeta_D,S^{-1}\zeta_D\rangle_X.
\tag{INI-3}
$$

The difference $k=\eta_D-\eta_C$ is supported in $I_C$, because the two tails in (INI-1) agree outside $I_C$. It has zero complete response on $I_D$ and response $-\zeta_D$ on $X$. Hence

$$
k=-\mathcal L(S^{-1}\zeta_D),\qquad
Q(k)=\Gamma_{D,C},\qquad Q(k,\eta_C)=0.
\tag{INI-4}
$$

The last equality follows because $k$ is supported in $I_C$ and $P\eta_C$ vanishes there. Therefore

$$
\boxed{\Gamma_{D,C}=\mathfrak c_D-\mathfrak c_C>0.}
\tag{INI-5}
$$

Strict positivity follows from invertibility of $S$ and the fact that $\zeta_D$ is not identically zero on the scalar annulus: its analytic continuation has value $-1$ at the scalar origin. Thus the intrinsic capacity is strictly decreasing with the cutoff. This exact difference identity concerns the actual full operator, rather than an estimate from a chosen observation interval.

## Explicit compact minimum anchor

The unique compact minimum-energy unit-threshold anchor is

$$
\boxed{\theta_{D,C}=
\frac{\eta_C-\eta_D}{\mathfrak c_D-\mathfrak c_C}.}
\tag{INI-6}
$$

Uniqueness is among Hilbert densities supported in $I_C$ with the given band and threshold constraints; $P_C$ is strictly positive. The full noncompact form may additionally contain null directions. Equations (INI-2)--(INI-5) give

$$
t(\theta_{D,C}d\omega)=1,\qquad
(P\theta_{D,C})|_{I_D}=0,\qquad
Q(\theta_{D,C})=\Gamma_{D,C}^{-1}.
\tag{INI-7}
$$

There is a useful formula containing only the two ordinary inverse prices. On $I_B$, the unit-window identity is $\zeta_B=-U-P_B^{-1}R_{I_B,I_B^c}W_B$. Subtracting it at the two cutoffs gives

$$
\theta_{D,C}(x)=\frac1{\Gamma_{D,C}}
\begin{cases}
\zeta_C(x)-\zeta_D(x),&x\in I_D,\\
\zeta_C(x),&x\in X,\\
0,&x\notin I_C.
\end{cases}
\tag{INI-8}
$$

The two constants $\zeta_B(0,0)=-1$ cancel in the first line. The expression is an ordinary density with no scalar-origin atom. Neither price restricted to a whole band is being integrated separately against $dE/E$ at zero.

Its complete positive-energy response is simpler still:

$$
(P\theta_{D,C})(x)=\frac1{\Gamma_{D,C}}
\begin{cases}
0,&x\in I_D,\\
\zeta_D(x),&x\in X,\\
\zeta_D(x)-\zeta_C(x),&x\notin I_C.
\end{cases}
\tag{INI-9}
$$

In particular, the direct annulus density is already included in this formula.

For fixed $C/D=\rho>1$, the intrinsic capacity asymptotics yield

$$
\frac{\mathfrak c_C}{\mathfrak c_D}
=e^{-8\pi(C-D)+o(D)},\qquad
Q(\theta_{D,C})
=\mathfrak c_D^{-1}
\left[1+O\!\left(e^{-8\pi(C-D)+o(D)}\right)\right].
\tag{INI-10}
$$

This extends compact near-optimal energy localization to every fixed ratio greater than one. The preceding growing-order window construction required $\rho>2$ for its particular far-tail estimate.

## Ordinary price and variation bound

For every fixed $q>4\pi$, the normalized price propagation estimate and the threshold observation bound give

$$
|\zeta_B(E,J)|
\le\operatorname{poly}_q(B)
\exp\left[-4\pi B+q\sqrt B\sqrt{\tau_J(B)-E}\right]
\quad ((E,J)\in I_B),
\tag{INI-11}
$$

where $\tau_J(B)=B+J^2/(4B)$. Indeed the observation normalization has square root at most $\operatorname{poly}_q(B)e^{-4\pi B}$ by the intrinsic representer, and the propagation bound retains that normalization. On physical input, $\sqrt{B(\tau_J(B)-E)}\le B$. Thus the price is uniformly subexponential on its whole physical band after taking $q\downarrow4\pi$.

At the scalar origin one needs the same bound with its zero retained. Let $p_B(u)=\zeta_B(u^2,0)$, entire in the scalar square-root coordinate. The ordinary inverse and complex kernel bound give $|p_B(u)|\le e^{K B}$ on $|u|\le2$, for a fixed finite $K$ and all large $B$. Taylor approximation of degree $O(B)$ has exponentially small function and derivative error on $|u|\le1$. On the real interval $[0,1]$, (INI-11) bounds that polynomial by $\operatorname{poly}_q(B)e^{(q-4\pi)B}$. Markov's inequality bounds its derivative with an additional polynomial factor. Since $p_B(0)=-1$, it follows that

$$
|\zeta_B(E,0)+1|
\le\operatorname{poly}_q(B)\sqrt E\,
e^{(q-4\pi)B},\qquad 0\le E\le1.
\tag{INI-12}
$$

This argument uses only a rough complex bound to choose the approximation degree. It does not assume that the normalized price propagation estimate covers the opposite scalar square-root branch.

Above scalar energy one, the physical reference volume of a band is polynomial in its cutoff. Below one, use (INI-12) on the difference in (INI-8). Equations (INI-11)--(INI-12) therefore imply, for every fixed $\rho>1$,

$$
\left\|
\mathbf1_{I_C}\zeta_C
-\mathbf1_{I_D}\zeta_D
\right\|_{L^1(d\omega)}
\le e^{o(D)},
\qquad
\boxed{\|\theta_{D,C}d\omega\|_{\rm TV}
\le e^{8\pi D+o(D)}.}
\tag{INI-13}
$$

The first expression is interpreted as the single integrable difference just specified. For its rate, first fix $q>4\pi$, take the charge limit with $C/D=\rho$, and then take $q\downarrow4\pi$. No window-order limit is needed in the definition of this anchor.

## Intrinsic minimum initializer

Let $\nu=\delta_{(D,0)}$, and set

$$
q_0=-P_D^{-1}\bigl(\rho_a^{\rm MWK}+R\nu\bigr)|_{I_D},
\qquad
\tau=6-t(\nu+q_0d\omega),
\qquad
\theta_D^*=-\eta_D/\mathfrak c_D,
\qquad q^*=q_0+\tau\theta_D^*.
\tag{INI-14}
$$

The density $q_0$ is extended by zero. The prescribed atom is kept outside every Hilbert norm. The full vacuum plus $\nu+q^*d\omega$ has zero threshold and precisely the prescribed atom in $I_D$.

Consider any admitted density $q$ with the same band response and threshold. Its difference $v=q-q^*$ is band-preserving and has threshold zero. Since $q_0$ is supported in $I_D$ and $\eta_D$ represents the threshold functional on band-preserving densities,

$$
Q(q_0,v)=0,\qquad Q(\theta_D^*,v)=0,
\qquad
\boxed{Q(q)=Q(q^*)+Q(v),\quad
Q(q^*)=Q(q_0)+\frac{\tau^2}{\mathfrak c_D}.}
\tag{INI-15}
$$

Thus $q^*$ is the intrinsic minimum-energy initializer, unique modulo full null directions. This is an absolute energy comparison for the final density correction, not a triangle inequality between separately chosen source and anchor bounds.

Its complete exterior continuum is

$$
r^*=\rho_a^{\rm MWK}+R\nu+Rq_0
+\frac{\tau\zeta_D}{\mathfrak c_D}
\qquad\text{on }I_D^c.
\tag{INI-16}
$$

The price term includes the full direct tail of the intrinsic anchor. It is not replaced by an induced kernel term alone.

## Compact approximation of the complete profile

Define the compact density $q_{D,C}=q_0+\tau\theta_{D,C}$. It is the unique minimum-energy density among sources supported in $I_C$ satisfying the same constraints. The orthogonality argument gives the exact excess

$$
\begin{aligned}
Q(q_{D,C})&=Q(q_0)+\frac{\tau^2}{\Gamma_{D,C}},\\
Q(q_{D,C}-q^*)&=
\frac{\tau^2\mathfrak c_C}{\mathfrak c_D\Gamma_{D,C}}.
\end{aligned}
\tag{INI-17}
$$

On the actual annulus there is an even stronger response identity:

$$
\boxed{r_{D,C}-r^*
=\frac{\tau\mathfrak c_C}{\mathfrak c_D\Gamma_{D,C}}\zeta_D
\quad\text{on }X.}
\tag{INI-18}
$$

For any finite physical observation band $A$ with cutoff $W$, form Cauchy--Schwarz against tests supported there gives

$$
\|\zeta_D\|_{L^2(A\cap I_D^c)}
\le\sqrt{\|P_W\|\mathfrak c_D}
\le\operatorname{poly}(W)\sqrt{\mathfrak c_D}.
\tag{INI-19}
$$

This remains valid for the noncompact representer by its admitted tail exhaustion. It does not require a lower bound on the length of every spin row.

At $D=\kappa a$, $C=\beta a$, $\kappa=.15$, $\beta=.36$, the existing actual-source estimates are

$$
\limsup a^{-1}\log\sqrt{Q(q_0)}\le R_\kappa,
\qquad
\limsup a^{-1}\log|\tau|\le R_\kappa-4\pi\kappa,
\quad R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}.
\tag{INI-20}
$$

They include all vacuum denominators and the unit protected atom. Combining them with (INI-13) and the existing variation bound for $\nu+q_0d\omega$ gives an actual compact family at every sufficiently large real $a$ with

$$
\limsup a^{-1}\log\|\nu+q_{D,C}d\omega\|_{\rm TV}
\le R_\kappa+4\pi\kappa<4\pi\sqrt\beta,
\qquad
\limsup a^{-1}\log\sqrt{Q(q_{D,C})}\le R_\kappa.
\tag{INI-21}
$$

More particularly, its intrinsic-profile error satisfies

$$
\begin{aligned}
\limsup a^{-1}\log\sqrt{Q(q_{D,C}-q^*)}
&\le R_\kappa-4\pi(\beta-\kappa),\\
\limsup a^{-1}\log
\|r_{D,C}-r^*\|_{L^2(X,d\omega)}
&\le R_\kappa-8\pi(\beta-\kappa).
\end{aligned}
\tag{INI-22}
$$

The second exponent is negative at the stated ratios. The compact minimum-energy initializer therefore has an absolutely exponentially small annulus-response difference from the intrinsic profile, although both profiles have much larger individual scales. This is an estimate for the complete signed response.

## Consequence for positive repair

The negative-collar theorem proves that both initializers have negative ordinary mass and physical $L^2$ norm of exact rate $R_\kappa$ in every sufficiently small fixed collar outside $I_D$. It also proves that a compact initializer with a nonnegative annulus to $I_C$ must have density root-energy rate at least

$$
R_{\rm pos}=\frac{4\pi\sqrt\kappa}{1-\kappa}
>R_\kappa.
\tag{INI-23}
$$

Equation (INI-15) therefore makes the repair cost explicit. If $q^*+v$ is any such positive initializer with the same inner response and threshold, then

$$
\liminf_{a\to\infty}a^{-1}\log\sqrt{Q(v)}
\ge R_{\rm pos}.
\tag{INI-24}
$$

The lower rate cannot be supplied by an asymptotically negligible change of minimum-energy anchor. The same conclusion holds when comparing a compact positive candidate with $q_{D,C}$, using (INI-22) or the compact minimum's exact orthogonal decomposition. At the proposed ratios, $R_{\rm pos}=5.7258051\ldots$ remains below the exterior reserve exponent $7.5398223\ldots$, so this does not exclude a larger signed redistribution within that reserve.

The new identities remove the arbitrary anchor from the remaining sign question and show that the observed negative collar is intrinsic to the low-energy initializer. They do not determine the cost of the required positive annulus repair, nor the sharp primary-gap slope.
