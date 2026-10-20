# Genuine-window overlap for the wider weighted transport

The wider weighted Legendre transport has an exact overlap formula against every genuine compressed Bessel window. Its full MWK source and unit atom remain in that formula. Replacing the actual compressed-kernel ratios by the raw Bessel ratios produces an error with energy-normalized rate at most $6.570006\ldots$, uniformly over the macroscopic window family. This is strictly below the cap $7.539822\ldots$.

The last section gives an exact simple-pole projection formula. For the present reflected geometry, a pole just beyond the Bessel turning point has no exponential attenuation after extrapolation to the source endpoint. That is a statement about one pole contribution; it does not establish dominance over the remaining meromorphic contributions.

## Fixed transport and genuine test

Set

$$
 \kappa=\frac3{20},\qquad
 \beta=\frac9{25},\qquad
 s=\frac{23}{100},\qquad z=\frac7{25},\qquad
 N=\left\lfloor\frac9{50}a\right\rfloor,
 \qquad n=\frac9{50}.
 \tag{1}
$$

Use the full signed source

$$
 \sigma=\mu_L^{\mathrm{MWK}}-\delta_{(\kappa a,0)},
 \qquad
 \nu=-\sigma+w\,d\omega.
 \tag{2}
$$

The scalar threshold is handled separately from the continuous MWK measure. The compensator has the same exact definition as in [the weighted transport](window-transport.md), now with the wider target (1):

$$
 \xi(E)=\frac{2E/a-s-z}{z-s},\qquad
 K_N(u,v)=\sum_{\ell=0}^{N}\frac{2\ell+1}{2}P_\ell(u)P_\ell(v),
 \tag{3}
$$

$$
 w_J(E)=
 \frac{2\sqrt{E^2-J^2}}{a(z-s)q_{\beta,J}(E)}
 \int_{|J|}^{\kappa a}
 K_N(\xi(E),\xi(y))q_{\beta,J}(y)\,d\sigma_J(y),
 \tag{4}
$$

for $sa<E<za$ and $|J|\le\kappa a$, and zero elsewhere. The scalar atom is included in the endpoint integral.

For every $\gamma\in[0.30,\beta]$, compress the genuine fixed-order window to the unchanged domain:

$$
 G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a},
 \qquad W_\gamma=V_{\gamma a}-G_\gamma,
 \qquad q_\gamma=-RG_\gamma=v_{\gamma a}+RW_\gamma.
 \tag{5}
$$

All constants below may be chosen uniformly for $\gamma$ in this compact interval. The exterior is entirely beyond every compact seed, so the inherited oscillatory-tail estimates give

$$
 Q(G_\gamma)\le\operatorname{poly}(a)e^{-8\pi\gamma a},
 \qquad
 |\delta_{\gamma,J}(E)|
 :=|q_{\gamma,J}(E)-v_{\gamma a}(E)|
 \le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\gamma a}
 \tag{6}
$$

for physical rows and $0\le E\le za$. These are the same-domain estimates proved in [the smaller-window test](window-family-obstruction.md).

Write

$$
 f_\gamma(x)=4\pi\left[\sqrt{\gamma(\gamma-x)}-\gamma\right],
 \qquad
 \Phi_\beta(x)=4\pi\sqrt x+f_\beta(x),
 \tag{7}
$$

$$
 g(x)=\operatorname{arcosh}\frac{s+z-2x}{z-s},
 \qquad 0\le x\le\kappa.
 \tag{8}
$$

The target remains uniformly below the smallest window scale. Hence the positive Bessel asymptotic is uniform there:

$$
 v_{\gamma a}(ax)
 =a\,c_\gamma(x)e^{af_\gamma(x)}(1+O(a^{-1})),
 \qquad
 \inf_{\gamma\in[.30,\beta],\,x\in[s,z]}c_\gamma(x)>0.
 \tag{9}
$$

In particular $q_{\beta,J}$ is positive on the target for all large $a$, uniformly in the used rows. Absolute bounds with the same exponential factors hold throughout the low source; no ratio estimate at the scalar origin is required.

## Exact projection identity

Let $\Pi_N$ be the ordinary Legendre projection on $[-1,1]$, expressed in the scaled target coordinate and then evaluated as a polynomial outside the target. Thus, for a target function $F$,

$$
 (\Pi_NF)(y)=
 \int_{-1}^{1}K_N(u,\xi(y))
 F\!\left(a\frac{s+z+(z-s)u}{2}\right)\,du.
 \tag{10}
$$

The projection acts separately in each row when $F$ depends on $J$. Define only on the target

$$
 r_{\gamma,J}(E)=\frac{q_{\gamma,J}(E)}{q_{\beta,J}(E)}.
 \tag{11}
$$

Substitution of (4), followed by finite-band interchange, gives the exact identity

$$
 \int_Tq_{\gamma,J}w_J\,d\omega_J
 =
 \int_Lq_{\beta,J}(y)(\Pi_Nr_{\gamma,J})(y)\,d\sigma_J(y).
 \tag{12}
$$

Therefore the actual inverse-energy overlap is

$$
 \boxed{
 \mathcal I_\gamma
 :=\langle G_\gamma,R_\Omega\nu\rangle
 =
 \sum_J\int_L
 \left[q_{\gamma,J}(y)-
 q_{\beta,J}(y)(\Pi_Nr_{\gamma,J})(y)\right]d\sigma_J(y).
 }
 \tag{13}
$$

The sum includes every source row and the signed scalar atom. At $\gamma=\beta$, the ratio in (11) is one and (13) vanishes exactly.

## Actual transport variation and tail correction

The elementary kernel bound is

$$
 |K_N(u,\xi(ax))|
 \le\frac{(N+1)^2}{2}e^{Ng(x)}
 \qquad(-1\le u\le1,\ 0\le x\le\kappa).
 \tag{14}
$$

Integration of (4) on the target gives

$$
 \sum_J\int_Tq_{\beta,J}|w_J|\,d\omega_J
 \le(N+1)^2
 \sum_J\int_L|q_{\beta,J}(y)|e^{Ng(y/a)}\,d|\sigma_J|(y).
 \tag{15}
$$

The accepted full MWK bounds, including the scalar origin and nonzero-spin edge estimates, imply

$$
 \sum_J\int_L|q_{\beta,J}(y)|e^{Ng(y/a)}\,d|\sigma_J|(y)
 \le\operatorname{poly}(a)e^{M a},
 \tag{16}
$$

where

$$
 M=\Phi_\beta(\kappa)+ng(\kappa)
 =4.178696344635\ldots.
 \tag{17}
$$

For completeness, the scalar source density is bounded by
$CaE e^{4\pi\sqrt{aE}}$, which removes its $dE/E$ singularity. The nonzero-spin reference mass is at most $\log(2\kappa a)$ in each row, and there are only polynomially many rows. The MWK remainder has the smaller numerator bound
$CaE e^{2\pi\sqrt{aE}}$.
The atom contributes below the rate in (17).

The source phase in (16) is maximized at $\kappa$. Its derivative is

$$
 \frac{d}{dx}[\Phi_\beta(x)+ng(x)]
 =
 \frac{2\pi}{\sqrt x}
 -\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
 -\frac{n}{\sqrt{(s-x)(z-x)}}>0
 \tag{18}
$$

on $0<x\le\kappa$. The first two terms are greater than $7\pi/3$, while the last has absolute value less than $1.8$.

Dividing (15) by the positive target lower bound for $q_\beta$ proves, for every fixed $m$,

$$
 \boxed{
 \sum_J\int_T(1+E)^m|w_J(E)|\,d\omega_J(E)
 \le\operatorname{poly}_m(a)e^{L_w a},
 }
 \tag{19}
$$

$$
 L_w=M-f_\beta(z)
 =6.570005955488\ldots.
 \tag{20}
$$

This improves the bound obtained merely from the full box, whose target volume has rate
$4\pi\sqrt z=6.649498305652\ldots$.
Equations (6) and (19), together with the full low-source total variation bound, give

$$
 e^{4\pi\gamma a}
 \left|\int(q_\gamma-v_{\gamma a})\,d\nu\right|
 \le\operatorname{poly}(a)e^{L_w a}.
 \tag{21}
$$

The normalized tail error is below
$4\pi\sqrt\beta=7.539822368615\ldots$
by $0.969816413126\ldots$ in the exponent.

## Replacement by the raw Bessel ratio

On the target define the spin-independent ratio

$$
 R_\gamma(E)=\frac{v_{\gamma a}(E)}{v_{\beta a}(E)},
 \qquad
 \Delta_\gamma(x)=f_\gamma(x)-f_\beta(x).
 \tag{22}
$$

For $\gamma\le\beta$, $\Delta_\gamma$ is nonpositive and decreasing in $x>0$. Consequently

$$
 \|R_\gamma\|_{L^\infty(T)}
 \le\operatorname{poly}(a)e^{a\Delta_\gamma(s)}.
 \tag{23}
$$

Using (6) and the target lower bound for $q_\beta$ gives uniformly

$$
 \|r_{\gamma,J}-R_\gamma\|_{L^\infty(T)}
 \le\operatorname{poly}(a)
 e^{[-4\pi\gamma-f_\beta(z)]a}.
 \tag{24}
$$

Indeed,
$r_\gamma-R_\gamma=\delta_\gamma/q_\beta-
R_\gamma\delta_\beta/q_\beta$.
The second numerator term has no larger exponential rate than the first, because

$$
 4\pi(\gamma-\beta)+\Delta_\gamma(x)
 =
 4\pi\left[
 \sqrt{\gamma(\gamma-x)}-\sqrt{\beta(\beta-x)}
 \right]\le0.
 \tag{25}
$$

The target bound (24) does not extend a ratio through the scalar origin.

Define the raw projected overlap, still with the full signed source,

$$
 \mathcal T_\gamma=
 \sum_J\int_L
 \left[v_{\gamma a}(y)-
 v_{\beta a}(y)(\Pi_NR_\gamma)(y)\right]d\sigma_J(y).
 \tag{26}
$$

Subtracting (26) from (13) gives the exact error decomposition

$$
 \mathcal I_\gamma-\mathcal T_\gamma
 =
 \sum_J\int_L
 \left[
 \delta_{\gamma,J}
 -\delta_{\beta,J}\Pi_NR_\gamma
 -q_{\beta,J}\Pi_N(r_{\gamma,J}-R_\gamma)
 \right]d\sigma_J.
 \tag{27}
$$

For any target function $F$, (14) bounds its extrapolated projection by
$\operatorname{poly}(a)e^{Ng(x)}\|F\|_\infty$.
The three terms in (27), after multiplication by $e^{4\pi\gamma a}$, have rates bounded respectively by

$$
 4\pi\sqrt\kappa,\qquad
 4\pi\sqrt\kappa+ng(\kappa),\qquad
 M-f_\beta(z).
 \tag{28}
$$

For the second bound, use (23) and (25). For the third, use (16) and (24). Thus

$$
 \boxed{
 e^{4\pi\gamma a}|\mathcal I_\gamma-\mathcal T_\gamma|
 \le\operatorname{poly}(a)e^{L_w a},
 \qquad .30\le\gamma\le.36.
 }
 \tag{29}
$$

At $\gamma=\beta$, both overlaps vanish exactly; the error estimate is merely an upper bound.

## Separation of the arithmetic remainder and atom

Although (13), (26), and (29) retain the full source, its smaller parts can be bounded independently. Write
$\sigma=\mu_L^{(1)}+\mu_L^{\rm rem}-\delta_{(\kappa a,0)}$
and let $\mathcal T_\gamma^{(1)}$ denote (26) with only $\mu_L^{(1)}$.

The direct raw-window overlap of the MWK remainder, after energy normalization, has rate at most

$$
 \max_{0\le x\le\kappa}
 \left[2\pi\sqrt x+
       4\pi\sqrt{\gamma(\gamma-x)}\right]
 =
 2\pi\sqrt{\gamma(1+4\gamma)}
 \le5.888789521087\ldots.
 \tag{30}
$$

The maximum occurs at $x=\gamma/(1+4\gamma)<\kappa$. For its projected part, (23), (25), and (14) give the upper rate

$$
 4\pi\beta+
 \max_{0\le x\le\kappa}
 \left[2\pi\sqrt x+f_\beta(x)+ng(x)\right].
 \tag{31}
$$

A simple strict bound suffices. Concavity of the square root gives
$f_\beta(x)\le-2\pi x$; the function $\sqrt x-x$ is increasing on this source interval, while $g(x)\le g(0)$. Hence (31) is at most

$$
 4\pi\beta+2\pi(\sqrt\kappa-\kappa)+ng(0)
 =6.557245019511\ldots<6.558.
 \tag{32}
$$

The normalized direct unit-atom rate is at most
$4\pi\sqrt{\beta(\beta-\kappa)}=3.455180673070\ldots$.
Its projected part has rate at most

$$
 4\pi\beta+f_\beta(\kappa)+ng(\kappa)
 =3.835655354636\ldots.
 \tag{33}
$$

Combining these bounds with (29) gives the useful uniform reduction

$$
 \boxed{
 e^{4\pi\gamma a}
 \left[\mathcal I_\gamma-\mathcal T_\gamma^{(1)}\right]
 =O\!\left(\operatorname{poly}(a)e^{6.571a}\right).
 }
 \tag{34}
$$

The full MWK remainder and unit atom have not been discarded from the exact initialization; their contributions have been estimated below the cap.

## Consequence for the actual quadratic objective

Set $\widetilde G_\gamma=e^{4\pi\gamma a}G_\gamma$. Equation (6) gives
$Q(\widetilde G_\gamma)\le\operatorname{poly}(a)$.
Energy Cauchy–Schwarz therefore yields

$$
 \|P^{-1/2}R_\Omega\nu\|
 \ge
 \operatorname{poly}(a)^{-1}
 \left|e^{4\pi\gamma a}\mathcal I_\gamma\right|.
 \tag{35}
$$

These estimates are uniform, so $\gamma=\gamma_a$ may vary in $[.30,.36]$. In particular, if the denominator-one projected overlap in (34) has a lower exponential rate strictly above the cap, the actual inverse energy has the same lower-rate obstruction. The error in (34) cannot cancel it.

For orientation, the direct source term alone has normalized rate

$$
 E_\gamma=
 4\pi\left[\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}\right],
 \tag{36}
$$

which exceeds the cap precisely for
$\gamma>0.300537133206\ldots$.
The projected term in (26) may cancel that direct term; (36) is not a lower bound for the full overlap without further work.

The exact fixed-anchor objective has the form

$$
 \mathcal J_{\beta a}(w)
 =\|P^{-1/2}R_\Omega\nu\|^2
  +Q(\theta)|6-z_\nu|^2.
 \tag{37}
$$

Its anchor term is nonnegative. Therefore any lower bound established through (35) survives in the full objective. No upper bound on the full inverse energy or anchor follows from the weighted moment identities.

## Derivative-window corollary

Differentiate the genuine family in its scale parameter while keeping the compression domain fixed:

$$
 \dot G=
 \left.\partial_\gamma
 \left[\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\right]
 \right|_{\gamma=\beta^-},
 \qquad
 \dot W=
 \left.\partial_\gamma W_\gamma\right|_{\gamma=\beta^-},
 \qquad
 \dot q=-R\dot G=\dot v+R\dot W.
 \tag{37a}
$$

This is $a$ times a derivative with respect to the physical window parameter $B$. No derivative of the indicator is taken. The fixed-order identities in [the derivative-window note](window-derivative.md) show that the differentiated compact seed still belongs to the twelfth Laguerre domain: one derivative lowers its endpoint vanishing order only to $31$. Its origin value remains zero, and Hankel oddness is preserved.

On the fixed exterior $E\ge\beta a$, the compact seed and its first scale derivative vanish; the differentiated transform and normalizers have the same oscillatory exponential factor, with additional polynomial powers only. Thus the same integrated tail proof gives

$$
 Q(\dot G)\le\operatorname{poly}(a)e^{-8\pi\beta a},
 \qquad
 |(R\dot W)_J(E)|
 \le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\beta a}.
 \tag{37b}
$$

This uses direct bounds on the fixed-order differentiated formulas, rather than differentiating an inequality for the undifferentiated family.

The target function

$$
 D_\beta(E)=
 \left.\partial_\gamma\log v_{\gamma a}(E)
 \right|_{\gamma=\beta}
 =\frac{\dot v(E)}{v_{\beta a}(E)}
 \tag{37c}
$$

is well-defined and has polynomial size there. Apply the exact projection identity to $\dot q/q_\beta$, then repeat (27) with the differentiated tail bound (37b). The result is

$$
 \boxed{
 \langle\dot G,R_\Omega\nu\rangle
 =
 \sum_J\int_L
 \left[\dot v(y)-v_{\beta a}(y)(\Pi_ND_\beta)(y)\right]
 d\sigma_J(y)
 +O\!\left(\operatorname{poly}(a)e^{(L_w-4\pi\beta)a}\right).
 }
 \tag{37d}
$$

Equivalently, the integrand is
$v_{\beta a}(D_\beta-\Pi_ND_\beta)$
where the source ratio is defined; the product $v_{\beta a}D_\beta$ is interpreted as $\dot v$ at an origin zero. This convention avoids an unnecessary source ratio estimate.

Energy normalization of $\dot G$ again makes its quadratic energy polynomial. Thus (37d) reduces an actual inverse-energy test to the Legendre projection residual of the finite-$a$ logarithmic derivative, with the same subcap tail error. It does not assert a lower bound for that residual.

If the analytic continuation has a simple zero at a differentiable scaled location $\xi=p_a(\gamma)$, local factorization gives the exact logarithmic-derivative residue

$$
 \operatorname*{Res}_{\xi=p_a(\beta)}D_\beta(\xi)
 =-\partial_\gamma p_a(\beta).
 \tag{37e}
$$

Consequently any proved collection of real zeros moving in the same direction has same-sign residues. The simple-pole lemma below controls that finite collection's projection contributions. It does not bound the remaining zeros or the analytic remainder.

## Exact simple-pole projection

In this section $x$ denotes the Legendre coordinate, not scaled energy. For a real $p>1$, let

$$
 F_p(x)=\frac1{x-p},\qquad
 Q_\ell(p)=\frac12\int_{-1}^{1}\frac{P_\ell(t)}{p-t}\,dt.
 \tag{38}
$$

Here $Q_\ell$ is the Legendre function of the second kind. The projection coefficients give

$$
 (\Pi_NF_p)(x)=
 -\sum_{\ell=0}^{N}(2\ell+1)P_\ell(x)Q_\ell(p).
 \tag{39}
$$

Using the three-term recurrences, including
$Q_1(p)=pQ_0(p)-1$, telescoping yields the exact residual

$$
 \boxed{
 F_p(x)-(\Pi_NF_p)(x)=
 \frac{N+1}{x-p}
 \left[P_{N+1}(x)Q_N(p)-P_N(x)Q_{N+1}(p)\right].
 }
 \tag{40}
$$

At a source point $x=-u<-1$, parity gives

$$
 \boxed{
 F_p(-u)-(\Pi_NF_p)(-u)=
 (-1)^N\frac{N+1}{u+p}
 \left[P_{N+1}(u)Q_N(p)+P_N(u)Q_{N+1}(p)\right].
 }
 \tag{41}
$$

Both terms in brackets are positive. Thus the residual of one real pole has one fixed parity sign throughout the entire low-source interval.

Put $u=\cosh g$ and $p=\cosh\rho$, with $g,\rho$ in fixed compact positive intervals. The elementary positive integral representations

$$
 P_N(\cosh g)
 =\frac1\pi\int_0^\pi
      (\cosh g+\sinh g\cos\theta)^N\,d\theta,
 $$

$$
 Q_N(\cosh\rho)
 =\int_0^\infty
      (\cosh\rho+\sinh\rho\cosh t)^{-N-1}\,dt
 $$

give by endpoint Gaussian expansion

$$
 P_N(\cosh g)=
 \frac{e^{(N+1/2)g}}{\sqrt{2\pi N\sinh g}}
 (1+O(N^{-1})),
 \qquad
 Q_N(\cosh\rho)=
 \sqrt{\frac{\pi}{2N\sinh\rho}}\,
 e^{-(N+1/2)\rho}(1+O(N^{-1})).
 \tag{42}
$$

Substitution into (41) gives the uniform asymptotic

$$
 \begin{aligned}
 F_p(-\cosh g)-(\Pi_NF_p)(-\cosh g)
 ={}&(-1)^N
 \left[
 \frac{e^g+e^{-\rho}}
 {2(\cosh g+\cosh\rho)\sqrt{\sinh g\,\sinh\rho}}
 +O(N^{-1})
 \right]\\
 &\hspace{15mm}\cdot e^{(N+1/2)(g-\rho)}.
 \end{aligned}
 \tag{43}
$$

At the exact reflected point $u=p$, this becomes

$$
 F_p(-p)-(\Pi_NF_p)(-p)
 =(-1)^N\left[\frac1{2\sinh\rho}+O(N^{-1})\right].
 \tag{44}
$$

The residual does not decay there. Its parity alternates with the truncation degree.

## Reflected pole and source integration

The wider target has the exact geometric relation

$$
 \xi(\kappa a)=-\frac{21}{5},\qquad
 \xi(\beta a)=\frac{21}{5},\qquad
 g(\kappa)=\operatorname{arcosh}\frac{21}{5}
 =2.113748230923\ldots.
 \tag{45}
$$

Suppose the meromorphic continuation of the raw target ratio contains a real simple pole contribution

$$
 R_\gamma(E)\supset
 \frac{\varrho_a}{\xi(E)-p_a},
 \qquad
 p_a=\frac{21}{5}+O(a^{-2}).
 \tag{46}
$$

A pole at $E=\beta a+O(a^{-1})$ has precisely this scaled location. If its residue is first specified in the energy variable, it must be divided by $a(z-s)/2$ to obtain $\varrho_a$; this changes no exponential rate.

Let $\mathcal T_{\gamma,\mathrm{pole}}^{(1)}$ be its contribution to the denominator-one overlap (26). Equations (40)–(43) imply

$$
 \mathcal T_{\gamma,\mathrm{pole}}^{(1)}
 =
 \varrho_a
 \sum_J\int_Lv_{\beta a}(E)
 \left[
 F_{p_a}(\xi(E))-(\Pi_NF_{p_a})(\xi(E))
 \right]d\mu_J^{(1)}(E).
 \tag{47}
$$

Its source exponential phase, apart from the residue, is

$$
 \Phi_\beta(x)+ng(x)-n\operatorname{arcosh}p_a.
 \tag{48}
$$

By (18), it is strictly maximized at $x=\kappa$. Moreover,
$N[\operatorname{arcosh}p_a-g(\kappa)]=O(a^{-1})$.
The scalar denominator-one measure on a fixed physical interval just below $\kappa a$ supplies a positive lower bound, and (43) has fixed sign there and throughout the source. A possible small-energy sign change of the raw Bessel window is exponentially below this endpoint contribution. Consequently,

$$
 \frac1a\log
 \left|\frac{\mathcal T_{\gamma,\mathrm{pole}}^{(1)}}{\varrho_a}\right|
 \longrightarrow\Phi_\beta(\kappa),
 \qquad
 \operatorname{sgn}
 \frac{\mathcal T_{\gamma,\mathrm{pole}}^{(1)}}{\varrho_a}
 =(-1)^N
 \quad\text{eventually}.
 \tag{49}
$$

The same rate and eventual sign hold if the full source $\sigma$ replaces $\mu^{(1)}$. Its remainder phase is strictly smaller: the coarse bound (32), after subtracting $ng(\kappa)$ and the common $4\pi\beta$, is already below the denominator-one rate. The atom has rate $f_\beta(\kappa)$ instead of $\Phi_\beta(\kappa)$.

In particular, if a residue satisfies

$$
 \log|\varrho_a|
 =4\pi(\beta-\gamma_a)a+o(a),
 \tag{50}
$$

then the energy-normalized single-pole contribution has rate

$$
 \Phi_\beta(\kappa)+4\pi\beta
 =
 4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
 =8.322115084238\ldots.
 \tag{51}
$$

Equation (51) is conditional on the residue size and concerns that pole contribution. Other poles and the analytic part of the ratio can cancel it after projection. Neither the reflected ellipse geometry nor (49) proves that they are smaller. Establishing a noncanceling total overlap remains necessary before applying the actual-energy consequence (35).
