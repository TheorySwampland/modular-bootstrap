# A complete spectral shell beyond the imaginary-axis cutoff

The current complete shifted sample source admits a further signed estimate beyond $2.4a$. Rotating its exact branch integrals to angle $2\pi/3$, while retaining the complex Legendre decay and physical spin entropy, gives a uniform row estimate

$$
\sup_{|r|\le3a}|A_a(ir)|\le e^{7.479a},\qquad
\sup_{\substack{0<|J|\le\kappa a\\|r|\le3a}}|A_J(r)|\le e^{7.479a}
\tag{1}
$$

for all sufficiently large $a$. Consequently the complete Eisenstein and cuspidal shell $2.4a<|r|\le3a$, and indeed the complete window through $3a$, have actual shaped inverse-energy norm at most $e^{7.479a}$. This is below $4\pi\sqrt{.36}=7.5398223686\ldots$ with a margin greater than $.0608$.

The bound uses the same raw source, denominator and cut-cancelling integer multiplicity as the preceding construction. It changes the analytic representation used to estimate their signed sample sum. No global scalar $L^2$ claim or high-frequency Sobolev estimate is used. Frequencies above $3a$ remain unresolved.

The [entry](../ENTRY.md) was read in full. The inputs are the exact complex-power identity in [signed scalar Mellin sampling](scalar-signed-mellin.md), the actual scalar source in [multiplicity cancellation](scalar-multiplicity-cancellation.md), the [nonscalar cosine representation](nonscalar-spectral-sampling.md), the existing [complete window through $2.4a$](complete-spectral-window.md), and the positive-form normalization in those spectral notes. The new contour and analytic enclosure below await independent review.

## Fixed actual source

Retain

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad B=\beta a,\quad g=\kappa a,
\quad\epsilon_0=.001,\\
[s,z]=[.23,.28],\quad c=.255,\quad d=.025,
\quad h(x)=\operatorname{arcosh}\frac{c-x}{d},\\
N/a\longrightarrow\nu=.2272,\qquad
D_a/a\longrightarrow\mu=.2271.
\end{gathered}
\tag{2}
$$

The actual scalar denominator is

$$
P_a(E)=F_a(E)W_a(E),\qquad
W_a(E)=\prod_{\ell=1}^{D_a}(r_{\ell,a}-E),
\qquad r_{\ell,a}\ge B.
\tag{3}
$$

Here $F_a$ is the existing fixed even augmentation, and $W_a$ contains the actual positive Padé roots and the turning factors. The actual common projection degree has bounded finite surplus beyond its displayed linear part. On the retained source and target, $F_a$ is nonsingular and its ratios are polynomially controlled. Fixed-degree polynomial norm equivalence then bounds its complex ratios on the contour below by $\operatorname{poly}(a)(1+u)^{d_0}$ for a fixed $d_0$.

Let $\mu_a$ be the complete scalar MWK measure on $(\epsilon_0a,g]$, including its actual remainder. The integer $M(a)$ is exactly the cut-cancelling choice from the multiplicity theorem. Write

$$
\sigma_a=\mu_a-M(a)\delta_g,
\qquad
\nu_a=(\mathcal T_a^*-I)\sigma_a,
\qquad
A_a(s)=\sum_{k\ge1}d_kE_k^s.
\tag{4}
$$

The coefficients $d_k$ are the actual regularized cardinal coefficients of $\nu_a$. Their degree surplus gives $\sum_k|d_k|E_k^{1/2}<\infty$ at every fixed sufficiently large charge. The complete signed source in (4), including the allowed multiplicity of rate $4\pi\sqrt\kappa$, is retained in all estimates. The omitted low MWK block is separate.

## Exact tilted representation

The established complex-power identity is

$$
\begin{aligned}
A_a(s)&=\int E^s\,d\nu_a(E)+C_a(s),\\
C_a(s)&=\frac{\sin\pi s}{\pi}
\int_0^\infty t^sG_a(t)\,dt,\\
G_a(t)&=\frac{H_a(t)}{\Pi_B(-t)},\qquad
H_a(t)=\int\frac{\Pi_B(E)}{E+t}\,d\nu_a(E),\\
H_a(t)&=-P_a(-t)
\int\frac{\Pi_B(E)}{P_a(E)}
\ell_N(E,t)\,d\sigma_a(E).
\end{aligned}
\tag{5}
$$

All singularities of $G_a$ lie on the negative real axis. It is regular at zero because the retained source is separated from zero. Thus the ray can be rotated to any fixed angle $0<\theta<\pi$. For $r\ge0$, the exact formula at $s=ir$ is

$$
C_a(ir)=\frac{i\sinh(\pi r)}\pi
e^{i\theta(1+ir)}
\int_0^\infty u^{ir}G_a(e^{i\theta}u)\,du.
\tag{6}
$$

For $r<0$, use the conjugate ray. At fixed $a,r$, the outer connecting arc vanishes because the product has positive square-root exponential growth uniformly on this fixed closed sector, which dominates every polynomial in the numerator. The inner arc vanishes since its length tends to zero. The concrete uniform estimates needed below are proved next.

Fix henceforth

$$
\theta=\frac{2\pi}{3},\qquad
t=au e^{i\theta},\qquad u\ge0.
\tag{7}
$$

The frequency factor in (6) is bounded by $e^{(\pi/3)|r|}$. The remaining issue is the entire unbounded contour integral, including the growing denominator and projection degree.

## Actual product on the tilted ray

Define

$$
R(u)=|\beta+ue^{i\theta}|,
\qquad
T(u)=\operatorname{Re}\sqrt{\beta(\beta+ue^{i\theta})}.
\tag{8}
$$

The actual positive zeros satisfy

$$
E_k(B)=E_k^0(B)+O((k+1)/B),\qquad
E_k^0(B)=B+\frac{k^2}{16B}.
\tag{9}
$$

For a positive intermediate energy $x$ on the segment joining the actual and model zeros,

$$
|x+t|\ge\tfrac12(x+|t|),\qquad
\left|\frac{d}{dx}\log\left(1+\frac tx\right)\right|
\le\frac{2|t|}{x(x+|t|)}.
\tag{10}
$$

The zero perturbation is a uniformly small relative error for large $B$. Summing (10) over (9) therefore gives

$$
\left|
\log|\Pi_B(-t)|
-\sum_{k\ge1}\log\left|1+\frac t{E_k^0(B)}\right|
\right|
\le C\log(2+u).
\tag{11}
$$

For example, after the change $v=k/B$, the main estimating integral is a constant times

$$
\int_0^\infty
\frac{vu}{(1+v^2)(1+u+v^2)}\,dv
=\frac12\log(1+u).
\tag{12}
$$

The extra $1$ in $k+1$ and the first finitely many terms have a uniform bound. Constants in (11) are independent of the entire ray parameter $u$ and of large $a$.

The exact model product is

$$
\prod_{k\ge1}\left(1+\frac t{E_k^0(B)}\right)
=\sqrt{\frac B{B+t}}
\frac{\sinh(4\pi\sqrt{B(B+t)})}{\sinh(4\pi B)}.
\tag{13}
$$

At the chosen angle,

$$
R(u)^2=\beta^2-\beta u+u^2,
\qquad
T(u)^2=\frac\beta2\left(R(u)+\beta-\frac u2\right).
\tag{14}
$$

The inequality $R(u)\ge(u+\beta)/2$ follows by squaring; its difference is $3(u-\beta)^2/4$. Consequently

$$
T(u)\ge T_{\min}:=\frac{\sqrt3}{2}\beta,
\tag{15}
$$

with equality at $u=\beta$. The real part in the numerator of (13) is uniformly bounded below by a positive multiple of $a$. Combining (11)–(15) and $|\sinh w|\ge\sinh(\operatorname{Re}w)$ proves

$$
\boxed{
\frac1{|\Pi_B(-au e^{i\theta})|}
\le C(1+u)^C
\exp\{-4\pi a[T(u)-\beta]\}.
}
\tag{16}
$$

This is a bound for the actual product on the whole ray, rather than a continuous replacement of its zeros.

## Complex Legendre decay

Let

$$
q(u)=\frac{c+ue^{i\theta}}d,
\qquad
\eta(u)=\operatorname{Re}\operatorname{arcosh}q(u),
\qquad
C(u)=|c+ue^{i\theta}|.
\tag{17}
$$

The ellipse identity and the triangle inequality give

$$
\cosh\eta(u)
=\frac{|q(u)+1|+|q(u)-1|}{2}
\ge|q(u)|=\frac{C(u)}d.
\tag{18}
$$

Since $C(u)\ge c\sqrt3/2$, this last quantity is greater than $8$ uniformly.

The exact Legendre integral, continued from real $q>1$, is

$$
Q_N(\cosh\alpha)=
\int_0^\infty
(\cosh\alpha+\sinh\alpha\cosh v)^{-N-1}\,dv,
\qquad\operatorname{Re}\alpha>0.
\tag{19}
$$

Factor its denominator as

$$
e^\alpha\left[
1+\tfrac12(1-e^{-2\alpha})(\cosh v-1)
\right].
\tag{20}
$$

The real part of the second coefficient is at least
$[1-e^{-2\operatorname{Re}\alpha}]/2>0$.
Because (18) supplies a fixed positive lower bound for $\operatorname{Re}\alpha$, (19)–(20) imply uniformly

$$
|Q_N(q(u))|
\le C(N+1)^{-1/2}e^{-(N+1)\eta(u)}.
\tag{21}
$$

The complex Christoffel–Darboux identity for $\ell_N$ then yields, uniformly for $\epsilon_0\le x\le\kappa$,

$$
\boxed{
|\ell_N(ax,au e^{i\theta})|
\le\operatorname{poly}(a)
e^{N h(x)-(N+1)\eta(u)}.
}
\tag{22}
$$

Its denominator causes no near-pole loss: $|x+ue^{i\theta}|\ge(x+u)/2\ge\epsilon_0/2$. Formula (22) retains the complex projection decay that was lost in a bound using only the real part of $t$.

For later use, a coarse explicit version of (18) is

$$
\boxed{
\eta(u)\ge\log\frac{2C(u)}d-\varepsilon,
\qquad \varepsilon=.0042.
}
\tag{23}
$$

Indeed, for $X\ge8$,

$$
\operatorname{arcosh}X
=\log(2X)+\log\frac{1+\sqrt{1-X^{-2}}}{2}
\ge\log(2X)-\frac1{239},
\tag{24}
$$

and $1/239<.0042$. To obtain the rational error in (24), put $v=X^{-2}\le1/64$, use $\sqrt{1-v}\ge7/8$, then bound $1-\sqrt{1-v}=v/(1+\sqrt{1-v})$ and $-\log(1-x)\le x/(1-x)$.

## Coupled denominator estimate

For any growing root $r_\ell\ge B$ and any retained source $E\le g$,

$$
\frac{|r_\ell+t|}{r_\ell-E}
\le\max\left\{1,\frac{|B+t|}{B-g}\right\}.
\tag{25}
$$

This follows because $(r_\ell+t)/(r_\ell-g)$ is a convex combination of $1$ and $(B+t)/(B-g)$. On the chosen ray, $R(u)\ge\beta\sqrt3/2>\beta-\kappa$, so the second entry is always larger. Therefore

$$
\frac{|W_a(-t)|}{W_a(E)}
\le\left(\frac{R(u)}{\beta-\kappa}\right)^{D_a}.
\tag{26}
$$

The source phase $\Phi_0(x)+\nu h(x)$ is increasing on the retained interval, where

$$
\Phi_0(x)=4\pi\left[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right].
\tag{27}
$$

The complete MWK source and actual gap atom thus give the common endpoint constant

$$
B_0=\Phi_0(\kappa)+\nu h(\kappa)
=4.278465261135\ldots .
\tag{28}
$$

Combining (5), (16), (22), and (26) gives

$$
|G_a(au e^{i\theta})|
\le\operatorname{poly}(a)(1+u)^C
\exp\{a[\mathcal V(u)+o(1)]\},
\tag{29}
$$

where the uniform leading phase is

$$
\mathcal V(u)=
B_0+\mu\log\frac{R(u)}{\beta-\kappa}
-4\pi[T(u)-\beta]-\nu\eta(u).
\tag{30}
$$

All bounded finite-degree and floor effects in (29) can be absorbed in the displayed polynomial factors in $a,1+u$. No continuous Padé root distribution is used in (26) or (30).

The logarithmic denominator and Legendre terms can be bounded together. Directly,

$$
\frac{R(u)}{C(u)}\le\frac32.
\tag{31}
$$

After squaring, (31) is equivalent to

$$
5u^2-.855u+.066825\ge0,
\tag{32}
$$

whose discriminant is negative. Since $\mu-\nu=-.0001<0$ and $C(u)\ge c\sqrt3/2$, (23) and (31) imply the global enclosure

$$
\boxed{
\mathcal V(u)\le U-4\pi[T(u)-T_{\min}],
}
\tag{33}
$$

where

$$
\begin{aligned}
U={}&B_0+4\pi\beta(1-\sqrt3/2)
+\mu\log\frac{3/2}{\beta-\kappa}
-\nu\log\frac2d\\
&+(\mu-\nu)\log(c\sqrt3/2)+\nu\varepsilon\\
={}&4.336565107119\ldots<4.337.
\end{aligned}
\tag{34}
$$

This is an analytic enclosure of the entire infinite ray. For example, upper bounds for its six terms are respectively

$$
4.2785,\quad .6061,\quad .44651,\quad
-.99559,\quad .000152,\quad .000955,
\tag{35}
$$

whose sum is $4.336627<4.337$. No numerical maximization is used.

The remaining decay in (33) makes the ray integral finite uniformly at large charge. Besides (15), one has

$$
T(u)^2\ge\frac\beta4(u+\beta),
\tag{36}
$$

because $R(u)\ge u-\beta/2$. Hence $T(u)-T_{\min}$ grows like a positive multiple of $\sqrt u$, and every fixed power of $1+u$ is integrable against $e^{-4\pi[T(u)-T_{\min}]}$. Equations (29)–(36) therefore prove

$$
\int_0^\infty|G_a(au e^{i\theta})|\,du
\le\exp[(U+o(1))a].
\tag{37}
$$

## Signed scalar shell in the actual energy

The direct source moment in (5) still has the uniform rate

$$
\sup_{r\in\mathbb R}\left|\int E^{ir}\,d\nu_a(E)\right|
\le e^{(T_{\rm box}+o(1))a},\qquad
T_{\rm box}=4\pi\sqrt{.28}=6.649498305652\ldots .
\tag{38}
$$

Using (6) and (37), the exact signed infinite sample sum consequently satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{|r|\le\rho a}|A_a(ir)|
\le\max\left\{T_{\rm box},\ U+\frac\pi3\rho\right\}.
}
\tag{39}
$$

For $\rho=3$,

$$
U+\pi=7.478157760709\ldots<7.479
<4\pi\sqrt\beta.
\tag{40}
$$

This proves (1). The coarser rational enclosure $U<4.337$ and $\pi<3.141593$ already suffice for the strict $7.479$ bound.

The complete normalized scalar Eisenstein sample feature is

$$
V_a(r)=A_a(-ir)+K(r)A_a(ir),\qquad |K(r)|=1.
\tag{41}
$$

Let $b^{\rm sc}_{a;(2.4,3]}$ represent the source with this feature restricted to $2.4a<|r|\le3a$. The accepted positive-form duality gives

$$
\|P_B^{-1/2}b^{\rm sc}_{a;(2.4,3]}\|^2
\le\frac1{4\pi}
\int_{2.4a<|r|\le3a}|V_a(r)|^2\,dr.
\tag{42}
$$

The interval length and the factor two in (41) are polynomial costs. The strict gap in (40) therefore yields, for all sufficiently large $a$,

$$
\boxed{
\|P_B^{-1/2}b^{\rm sc}_{a;(2.4,3]}\|
\le e^{7.479a}.
}
\tag{43}
$$

The same argument bounds the scalar window $|r|\le3a$. The test function may have arbitrary allowed spin rows, because (42) uses the full shaped form. The following extension treats the remaining spin rows in this shell.

## Current nonscalar member

For every $J\ne0$, retain the fixed shifted member

$$
P_J(E)=(\tau_J-E)^KQ_{J,a}(\xi(E)),
\qquad
K=\lfloor .0001a\rfloor,\qquad
m=\lfloor .227a\rfloor.
\tag{44}
$$

Here $Q_{J,a}$ is the actual positive Padé denominator from the exactly translated positive measure, with the original common scalar target weight $\rho_{0,a}=L_a(q_a-x)$. All its energy roots lie above $\tau_J$. There is no extra finite factor on a nonzero row. On $J=0$, keep the original even finite augmentation and the actual integer multiplicity already used in (3)–(4). The common degree is $N=m+k_a+2K+208$, with bounded $k_a$; its linear rate is the one in (2).

The actual retained row source and its transported measure are those in [nonscalar spectral sampling](nonscalar-spectral-sampling.md), with the complete MWK remainder and finite-coordinate reproduction. The physical row variable is $q=|J|$, and its normalized version below is $j=q/a\in(0,\kappa]$. Put

$$
\delta=\frac{j^2}{4\beta},\qquad b=\beta+\delta,
\qquad
\Pi_J(E)=\Pi_B(E-a\delta).
\tag{45}
$$

The exact cosine sum has the branch representation

$$
\begin{aligned}
A_J(r)&=\int\cos(r\operatorname{arcosh}(E/q))\,d\nu_J(E)+C_J(r),\\
C_J(r)&=-\frac{\sinh(\pi r)}\pi
\int_q^\infty\sin(r\operatorname{arcosh}(t/q))G_J(t)\,dt,\\
G_J(t)&=\frac{H_J(t)}{\Pi_J(-t)},\qquad
H_J(t)=-P_J(-t)
\int\frac{\Pi_J(E)}{P_J(E)}\ell_N(E,t)\,d\sigma_J(E).
\end{aligned}
\tag{46}
$$

These are identities for the actual signed infinite sample coefficients. The source $\sigma_J$ includes its full retained MWK row; its low block remains separate.

The function $q\sinh w\,G_J(q\cosh w)$ is analytic throughout every closed strip $0\le\operatorname{Im}w\le\theta<\pi$. Its only possible negative-axis source singularities have energy at most $-q$, whereas at $\operatorname{Re}w=0$ one has $q\cos\theta>-q$. The growing ends lie in fixed sectors away from that cut, so the same product growth as before makes the vertical connecting sides vanish. Thus the hyperbolic shift may also be taken to $\theta=2\pi/3$.

Parameterize the shifted contour by

$$
u=j\sinh w,\qquad
v=\sqrt{u^2+j^2},\qquad
z_j(u)=-\frac v2+i\frac{\sqrt3}{2}u,
\qquad t=az_j(u).
\tag{47}
$$

Its Jacobian satisfies $|z'_j(u)|\le1$. The exact shifted Fourier representation therefore bounds (46) by a constant times

$$
e^{(\pi/3)|r|}
a\int_\mathbb R|G_J(az_j(u))|\,du.
\tag{48}
$$

No singularity is crossed. The small positive source-to-contour distance is uniform after scaling: for $x\ge j$, minimization over $v\ge j$ gives

$$
|x+z_j(u)|\ge x/2\ge\epsilon_0/2.
\tag{49}
$$

Hence the complex Legendre estimate (22) applies on the whole contour, with the appropriate complex $q=(c+z_j(u))/d$.

## Uniform hyperbolic geometry

Define

$$
R_j=|b+z_j(u)|,\qquad
C_j=|c+z_j(u)|,\qquad
T_j=\operatorname{Re}\sqrt{\beta(b+z_j(u))}.
\tag{50}
$$

The product estimate (16) has the uniform shifted version

$$
|\Pi_J(-az_j(u))|^{-1}
\le C(2+|u|)^C
e^{-4\pi a(T_j-\beta)}.
\tag{51}
$$

To justify that this still uses the actual zeros, let $e$ be an intermediate actual/model zero and put $r=e/a+\delta\ge\beta\ge2j$. Then

$$
|r+z_j(u)|^2
=r^2-rv+v^2-3j^2/4
\ge(r+v)^2/6.
\tag{52}
$$

Thus the logarithmic derivative comparison in (10) has the same integrable majorant as before, with constants uniform in $j$. Its sum is $O(\log(2+|u|))$. Applying the exact shifted model product gives (51).

Several useful geometric bounds are exact. First,

$$
R_j^2=b^2-bv+v^2-3j^2/4,
\qquad
R_j^2-\left(\frac{v+\beta-2\delta}{2}\right)^2
=\frac34(v-\beta)^2.
\tag{53}
$$

Consequently

$$
T_j\ge T_{\min}=\frac{\sqrt3}{2}\beta,
\qquad
T_j^2\ge\frac\beta4(v+b).
\tag{54}
$$

The first minimum is independent of the spin. The second inequality follows from $R_j\ge v-b/2$ and supplies uniform integrability at infinity.

Second, since $v\ge j$ and $j\le\kappa$,

$$
C_j\ge c-\kappa/2=.18.
\tag{55}
$$

For $v\le\kappa$, use $j^2\le v^2$ in $C_j^2=v^2-cv+c^2-3j^2/4$. For $v\ge\kappa$, use $j^2\le\kappa^2$ and monotonicity of the resulting quadratic, since $\kappa>c/2$. Thus $|q|\ge7.2$, and the same ellipse argument as (18) gives

$$
\operatorname{Re}\operatorname{arcosh}\frac{c+z_j(u)}d
\ge\log\frac{2C_j}d-.005.
\tag{56}
$$

For an elementary strict check, if $X\ge7.2$ then $X^{-2}\le25/1296$ and $\sqrt{1-X^{-2}}>.99$. The resulting logarithmic loss is at most $1250/256654<.005$.

The minimum of $R_j$ over $v\ge j$ is

$$
\frac{\sqrt3}{2}\sqrt{b^2-j^2}
=\frac{\sqrt3}{2}(\beta-\delta)>b-\kappa.
\tag{57}
$$

Thus the convex-combination root bound (25), now with root threshold $ab$, gives

$$
\frac{|W_J(-az_j(u))|}{W_J(E)}
\le\left(\frac{R_j}{b-\kappa}\right)^{D_a}
\le\left(\frac{R_j}{\beta-\kappa}\right)^{D_a}.
\tag{58}
$$

## Spin entropy offsets the complex denominator change

It is possible to use a rough uniform bound $R_j/C_j\le7/4$, but the actual physical source gives a stronger comparison. Let

$$
R_0(v)=\sqrt{\beta^2-\beta v+v^2},\qquad
C_0(v)=\sqrt{c^2-cv+v^2}.
\tag{59}
$$

Then

$$
\begin{aligned}
R_j^2-R_0(v)^2
&=j^2\left[-\frac14-\frac{v}{4\beta}
+\frac{j^2}{16\beta^2}\right]\le0,\\
C_0(v)^2-C_j^2&=3j^2/4.
\end{aligned}
\tag{60}
$$

Using (55),

$$
\nu\log\frac{C_0(v)}{C_j}
\le\frac{3\nu}{8(.18)^2}j^2
<2.63j^2.
\tag{61}
$$

On the other hand, the exact source entropy and shifted product satisfy the uniform strict spin penalty

$$
\boxed{
\Phi_j(x)\le\Phi_0(x)-21j^2,
\qquad j\le x\le\kappa.
}
\tag{62}
$$

Indeed, the derivative in $j^2$ is at most

$$
-\frac\pi{2x^{3/2}}
+\frac\pi{2\sqrt{\beta(\beta-x)}}
\le-\frac\pi2(17.2-3.64)<-21.
\tag{63}
$$

This retains the full spin entropy rather than replacing it prematurely by a scalar absolute envelope. It more than compensates for (61).

Combining (51), (56), (58), and (60)–(63), the whole-source phase is bounded by

$$
\boxed{
\mathcal V_j(u)
\le U_{\rm all}-18.37j^2
-4\pi[T_j-T_{\min}],
\qquad
U_{\rm all}=U+\nu(.005-.0042).
}
\tag{64}
$$

In deriving (64), apply the scalar ratio bound $R_0(v)/C_0(v)\le3/2$ and $C_0(v)\ge c\sqrt3/2$ to the remaining logarithmic terms. Both hold for every $v\ge0$. The full retained MWK remainder and the integrable spin-edge measure contribute only polynomial factors, uniformly in the integer row. Equation (54) makes the unbounded contour tail integrable just as in (36)–(37).

Numerically,

$$
U_{\rm all}=4.336746867119\ldots,
\qquad
U_{\rm all}+\pi=7.478339520709\ldots<7.479.
\tag{65}
$$

The coarse enclosure (35) also proves strictness without those decimals: its sum is $4.336627$, and adding $\nu\cdot.0008=.00018176$ and $\pi<3.141593$ gives a number smaller than $7.479$.

Hence the exact nonscalar signed sums satisfy

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{0<|J|\le\kappa a\\|r|\le\rho a}}
|A_J(r)|
\le\max\left\{T_{\rm box},\ U_{\rm all}+\frac\pi3\rho\right\}.
}
\tag{66}
$$

Together with (39), this proves the full row statement (1).

## Complete shell in the shaped inverse metric

Use the exact normalized Eisenstein and cuspidal features and their positive-form coefficient bound from [nonscalar spectral sampling](nonscalar-spectral-sampling.md). For a single row that bound is

$$
\sum_{r_\ell\le R}|c_{\ell,J}|^2
+\frac1{4\pi}\int_{-R}^{R}|\gamma_J(r)|^2\,dr
\le C|J|^3(R+1).
\tag{67}
$$

The scalar feature is (41), while nonzero rows contribute $\gamma_J(r)A_J(r)$ and $c_{\ell,J}A_J(r_\ell)$. Cauchy–Schwarz over the $O(a)$ source rows, followed by (67), costs only a polynomial in $a$ at $R=3a$. All signed correlations within each infinite row sum are retained.

Let $b_{a;\le3a}$ represent the complete sample source with both continuous and discrete spectral parameters restricted to this window. Let $b_{a;(2.4,3]}$ be its complete shell above the earlier cutoff. Full positive-form duality and (39), (66), (67) give

$$
\boxed{
\|P_B^{-1/2}b_{a;\le3a}\|\le e^{7.479a},\qquad
\|P_B^{-1/2}b_{a;(2.4,3]}\|\le e^{7.479a}
}
\tag{68}
$$

for all sufficiently large $a$. The strict leading margin in (65) absorbs every polynomial factor. These statements use the actual full shaped operator and all cusp and continuous columns; no inverse-coercivity penalty is inserted.

The new controlled shell is a proper part of the remaining high-frequency contribution. Its extension does not provide convergence of the spectral truncation in the inverse metric as the cutoff tends to infinity. Frequencies above $3a$, together with the separately retained low block and scalar-cut coordinate of the full interpolation formula, remain the outstanding obligations.
