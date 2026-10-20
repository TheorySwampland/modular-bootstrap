# Signed Mellin bound for the scalar sample measure

The scalar sample coefficients admit an exact complex-power identity that retains their signs across the entire infinite zero set. It expresses their Mellin sum as the ordinary Mellin moment of the actual raw source plus a negative-axis branch integral. Rotating that integral inside the right half-plane gives a uniform linear-frequency estimate.

For the actual cut-cancelling integer multiplicity and the existing scalar denominator, the result is

$$
\sup_{\substack{0\le\alpha\le1/2\\ |r|\le a}}
\left|\sum_{k\ge1}d_kE_k^{\alpha+ir}\right|
\le e^{6.65a},
\qquad
\sup_{\substack{0\le\alpha\le1/2\\ |r|\le1.9a}}
\left|\sum_{k\ge1}d_kE_k^{\alpha+ir}\right|
\le e^{7.412a}
\tag{1}
$$

for all sufficiently large \(a\). Both rates are below \(4\pi\sqrt{.36}=7.5398223686\ldots\). These bounds concern the complete signed scalar sample sum, not a norm of its individual coefficients.

The normalized Eisenstein feature and its actual energy pairing are separate from this calculation. The unit-modulus scalar scattering multiplier can be combined with (1), but a high-frequency energy estimate does not follow: at fixed charge the nonzero atomic sample measure has a nondecaying mean-square Mellin transform.

The [entry](../ENTRY.md) was read in full. Inputs are the positive-zero product and finite-coordinate interpolation in [scalar branch interpolation](scalar-branch-interpolation.md), the actual scalar denominator, multiplicity and endpoint residual estimate in [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), and the direct raw box estimate in [shifted transport box](shifted-transport-box.md). The scalar row is unchanged by that row shift. The complete scalar scattering operator is recorded in [infinite scalar synthesis](infinite-spectrum.md). The new branch identity and sector estimate below await independent review.

## Actual scalar source

Keep

$$
\begin{gathered}
\beta=.36,\qquad B=\beta a,\qquad
\kappa=.15,\qquad g=\kappa a,\qquad
\epsilon_0=.001,\\
s_{\rm L}=.23,\qquad z=.28,\qquad
c=.255,\qquad d=.025,\qquad
\xi(E)=\frac{E/a-c}{d},\\
\frac Na\longrightarrow\nu_{\rm deg}=.2272,\qquad
\frac{D_a}{a}\longrightarrow\mu=.2271.
\end{gathered}
\tag{2}
$$

Here \(N\) is the actual Legendre projection degree, and \(D_a\) is the number of growing real factors in the scalar denominator. To avoid confusing this integer with a polynomial, write that denominator as

$$
P_a(E)=F_a(E)W_a(E),\qquad
W_a(E)=\prod_{\ell=1}^{D_a}(r_{\ell,a}-E),
\qquad r_{\ell,a}\ge B.
\tag{3}
$$

The factor \(F_a\) has fixed degree. After polynomial normalization it is uniformly nonsingular on the retained source and target, and its coefficients have polynomial size. The existing even augmentation gives \(P_a(-t)\ge0\) for \(t\ge0\), while \(P_a(E)>0\) on the retained source and target.

Let \(\mu_a\) be the actual positive scalar MWK measure restricted to \((\epsilon_0a,g]\). Define

$$
\sigma_a(M)=\mu_a-M\delta_g,\qquad
\mathcal T_a f(E)=
\frac{\Pi_B(E)}{P_a(E)}
\mathsf P_N\!\left(\frac{P_af}{\Pi_B}\right)(\xi(E)),
\qquad
\nu_a=(\mathcal T_a^*-I)\sigma_a(M).
\tag{4}
$$

The measure \(\nu_a\) is supported in the retained source and the target interval. The low MWK block remains a separate term in the complete initialization. It is not included in or cancelled by (4).

The scalar-cut residual is

$$
r_a(E)=
\frac{\Pi_B(E)}{P_a(E)}
\int_0^\infty
P_a(-t)\ell_N(E,t)
\frac{\sqrt t\,dt}{\pi\Pi_B(-t)},
\qquad
\ell_N(E,t)=
\frac1{E+t}-\mathsf P_N\!\left(\frac1{E+t}\right)(\xi(E)).
\tag{5}
$$

On the retained source, \(r_a(E)>0\). Use the actual prescribed integer

$$
M_*=\frac{\int r_a(E)\,d\mu_a(E)}{r_a(g)},
\qquad |M-M_*|\le\frac12.
\tag{6}
$$

The existing multiplicity theorem proves

$$
M_*=\exp[(S_g+o(1))a],\qquad
S_g=4\pi\sqrt\kappa=4.8669344111\ldots .
\tag{7}
$$

All finite polynomial coordinates required below vanish exactly:

$$
\int\Pi_B(E)(E-E_*)^j\,d\nu_a(E)=0,
\qquad 0\le j<L,
\tag{8}
$$

where \(E_*\in(0,B)\) is regular and the fixed choice \(L=70\) is allowed by the actual degree slack. Let

$$
d_k=\int\mathcal D_{k,L}(E)\,d\nu_a(E),
\qquad
\mathcal D_{k,L}(E)=
\frac{\Pi_B(E)}{\Pi_B'(E_k)}
\frac{(E-E_*)^L}{(E_k-E_*)^L(E-E_k)}.
\tag{9}
$$

The sum

$$
A_a(s)=\sum_{k\ge1}d_kE_k^s
\tag{10}
$$

is absolutely convergent, locally uniformly in \(s\) on a strip containing \(0\le\operatorname{Re}s\le1/2\). This follows from the established polynomial tail of the cardinal functions and \(E_k\asymp_B k^2\). Its definition includes every actual positive zero; there is no spectral truncation.

More explicitly, the exceptional degree is at most \(68\), so the choice \(L=70\) gives \(|d_k|\le C_a(1+E_k)^{-71/4}\) for all sufficiently large \(k\). Thus \(\sum_k|d_k|E_k^{1/2}<\infty\), and in particular the absolute sum on the actual Mellin axis \(\operatorname{Re}s=0\) is justified. The constant may depend on fixed \(a\); the uniform large-\(a\) bound is proved from (14), not from this tail constant.

## Exact complex-power branch identity

Use the principal branch of \(E^s\). Across the negative axis,

$$
\left(\frac{z^s}{\Pi_B(z)}\right)_{z=-t+i0}
-
\left(\frac{z^s}{\Pi_B(z)}\right)_{z=-t-i0}
=
\frac{2i\sin(\pi s)t^s}{\Pi_B(-t)}.
\tag{11}
$$

The slit-contour interpolation proof for the square root therefore gives

$$
\begin{aligned}
E^s={}&
\Pi_B(E)\,T_{L-1}\!\left(\frac{E^s}{\Pi_B(E)}\right)
+\sum_{k\ge1}E_k^s\mathcal D_{k,L}(E)\\
&+\frac{(-1)^{L+1}\sin(\pi s)}{\pi}
\Pi_B(E)(E-E_*)^L
\int_0^\infty
\frac{t^s\,dt}
{\Pi_B(-t)(t+E_*)^L(t+E)}.
\end{aligned}
\tag{12}
$$

In the strip used here the small circle about zero vanishes, since its contribution is \(O(\varepsilon^{1+\operatorname{Re}s})\). The large-circle estimate is the same polynomially regularized critical-type estimate as before. For each fixed \(s\), the extra factor \(e^{\pi|\operatorname{Im}s|}\) does not affect that contour limit. Absolute convergence then gives the identity for every \(s\) in the strip.

Pairing (12) with \(\nu_a\) and using (8) removes the Taylor term and the polynomial part of division by \(E+t\). Define

$$
H_a(t)=\int\frac{\Pi_B(E)}{E+t}\,d\nu_a(E).
\tag{13}
$$

The exact result is

$$
\boxed{
A_a(s)=
\int E^s\,d\nu_a(E)
+C_a(s),\qquad
C_a(s)=
\frac{\sin(\pi s)}{\pi}
\int_0^\infty
\frac{t^sH_a(t)}{\Pi_B(-t)}\,dt.
}
\tag{14}
$$

The sign in (14) is fixed, for example, by \(s=1/2\):
\(C_a(1/2)=\int S_B\,d\nu_a\), the scalar coordinate in the earlier interpolation formula. For \(s=0\), \(C_a(0)=0\) and \(A_a(0)=\nu_a(\mathbb R)\).

Polynomial division by \(E+t\), followed by the exact raw reproduction identity, gives

$$
\boxed{
H_a(t)=
-P_a(-t)
\int\frac{\Pi_B(E)}{P_a(E)}
\ell_N(E,t)\,d\sigma_a(M)(E).
}
\tag{15}
$$

This formula retains the actual signed source and the actual multiplicity.

More explicitly, put

$$
r_{a,s}(E)=
\frac{\sin(\pi s)}{\pi}
\frac{\Pi_B(E)}{P_a(E)}
\int_0^\infty
\frac{t^sP_a(-t)\ell_N(E,t)}{\Pi_B(-t)}\,dt.
\tag{16}
$$

Then \(r_{a,1/2}=r_a\), and the tuning has the exact form

$$
\boxed{
\begin{aligned}
C_a(s)
={}&(M-M_*)r_{a,s}(g)\\
&-\int\left[
r_{a,s}(E)
-\frac{r_{a,s}(g)}{r_a(g)}r_a(E)
\right]d\mu_a(E).
\end{aligned}
}
\tag{17}
$$

At \(s=1/2\) the integral vanishes identically. This yields the already proved rounding bound \(|C_a(1/2)|\le r_a(g)/2\). No such exact cancellation is assumed for other Mellin exponents. The estimates below keep both terms, using the established endpoint size of \(M\).

## Positive Laplace representation of the Legendre residual

The key sector estimate is

$$
\boxed{
|\ell_N(E,t)|\le \ell_N(E,\operatorname{Re}t),
\qquad \operatorname{Re}t\ge0,\quad
\epsilon_0a\le E\le g.
}
\tag{18}
$$

Positivity of \(\ell_N\) alone would not prove this. It follows from its complete monotonicity in the negative-axis parameter.

For \(u>0\), write \(v=(c-E/a)/d>1\). On the target coordinate \(x\in[-1,1]\),

$$
e^{-a(c+dx)u}
=e^{-acu}
\sum_{k=0}^\infty(2k+1)(-1)^k i_k(adu)P_k(x),
\tag{19}
$$

where \(i_k(z)>0\) is the modified spherical Bessel function. Its positivity for \(z>0\) also follows directly from Rodrigues' formula:

$$
i_k(z)=
\frac12\int_{-1}^1e^{zx}P_k(x)\,dx
=
\frac{z^k}{2^{k+1}k!}
\int_{-1}^1e^{zx}(1-x^2)^k\,dx>0.
\tag{20}
$$

The series in (19) is the entire exponential's Legendre expansion, so it converges at \(x=-v\) as well. Since \(P_k(-v)=(-1)^kP_k(v)\), its extrapolated remainder is

$$
L_N(E,u):=
e^{-Eu}
-\mathsf P_N(e^{-E'u})(\xi(E))
=e^{-acu}
\sum_{k>N}(2k+1)i_k(adu)P_k(v)>0.
\tag{21}
$$

Every term is positive, and the full sum equals \(e^{-Eu}\). In particular,
\(0<L_N(E,u)\le e^{-Eu}\).
Laplace integration of the finite projection therefore gives

$$
\ell_N(E,t)=\int_0^\infty e^{-tu}L_N(E,u)\,du,
\qquad \operatorname{Re}t\ge0.
\tag{22}
$$

The interchange is justified by \(E\ge\epsilon_0a>0\), the target's positive lower endpoint, and the fact that the projection has finite degree. Equation (22) proves (18) and complete monotonicity on the positive real axis.

The canonical product supplies a second elementary sector inequality:

$$
|\Pi_B(-t)|=
\prod_k\left|1+\frac t{E_k}\right|
\ge
\prod_k\left(1+\frac{\operatorname{Re}t}{E_k}\right)
=\Pi_B(-\operatorname{Re}t),
\qquad\operatorname{Re}t\ge0.
\tag{23}
$$

Thus both analytic ingredients of the branch integral are controlled inside the whole right half-plane.

## Rotated branch estimate

Write \(s=\alpha+ir\), \(0\le\alpha\le1/2\), and fix \(0\le\theta<\pi/2\). For \(r\ge0\), rotate the integration ray in (14) to \(t=e^{i\theta}u\), \(u>0\); for \(r<0\), use the conjugate ray. There are no poles in the swept sector. The small arc vanishes as before. At infinity, (23) and the accepted lower bound for \(\Pi_B(-u\cos\theta)\) dominate every fixed-\(a\) polynomial from \(P_a\), uniformly on the arc. Hence the rotation is exact.

The factor \(t^s\,dt\) contributes \(e^{-\theta|r|}u^\alpha\,du\) in modulus, while

$$
|\sin(\pi s)|\le e^{\pi|r|}.
\tag{24}
$$

Set \(v=u\cos\theta\). Each growing denominator factor obeys

$$
\frac{|r_{\ell,a}+e^{i\theta}u|}{r_{\ell,a}-g}
\le
\sec\theta\,\frac{r_{\ell,a}+v}{r_{\ell,a}-g}
\le
\sec\theta\,
\frac{\beta}{\beta-\kappa}
\left(1+\frac vB\right).
\tag{25}
$$

The first inequality uses
\(|r+e^{i\theta}u|\le r+u\le\sec\theta(r+v)\).
The fixed factor contributes only
\(\operatorname{poly}(a)(1+v)^D\)
for some fixed \(D\), uniformly when \(\theta\) stays in a compact subinterval of \([0,\pi/2)\). Its possible zeros on the negative axis cause no division problem in this upper bound.

For the real Legendre residual at the source endpoint, the existing positive Christoffel–Darboux formula and the integral bound for \(Q_N\) give

$$
\ell_N(g,v)
\le\operatorname{poly}(a)
\exp\left[
N h(\kappa)-(N+1)\alpha_q(v)
\right],
\tag{26}
$$

where

$$
h(x)=\operatorname{arcosh}\frac{c-x}{d},
\qquad
\alpha_q(v)=\operatorname{arcosh}\frac{c+v/a}{d}.
\tag{27}
$$

Moreover,

$$
\alpha_q(v)-h(0)
=\int_0^{v/a}\frac{dx}{\sqrt{(c+x)^2-d^2}}
\ge \log(1+v/B).
\tag{28}
$$

Since \(N+1\ge D_a\), (28) absorbs the entire factor \((1+v/B)^{D_a}\) from (25). No moment of order growing with \(a\) is invoked.

The remaining cut integral is bounded by fixed moments of

$$
\frac{v^\alpha\,dv}{\Pi_B(-v)}.
\tag{29}
$$

Those moments are uniformly bounded for \(0\le\alpha\le1/2\), including at \(v=0\), by the existing positive-product estimates. Consequently the endpoint branch residual satisfies, uniformly on every fixed strip \(|r|\le\rho_*a\),

$$
\limsup_{a\to\infty}\frac1a
\log|r_{a,\alpha+ir}(g)|
\le
R_{\rm cut}
+\mu\log\sec\theta
+(\pi-\theta)\frac{|r|}{a},
\tag{30}
$$

where

$$
\begin{aligned}
R_{\rm cut}
&=
f_\beta(\kappa)
+\mu\log\frac{\beta}{\beta-\kappa}
+\nu_{\rm deg}[h(\kappa)-h(0)]\\
&=-1.150644651957\ldots,\qquad
f_\beta(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr).
\end{aligned}
\tag{31}
$$

Uniformity in (30) means that the error after multiplication by \(a\) is \(o(a)\), simultaneously in the displayed \(\alpha,r\) range. Constants may depend on a fixed upper bound for \(\theta<\pi/2\).

The same estimate controls the full source integral in (16). Indeed, for all real \(v\ge0\), the positive Christoffel–Darboux comparison gives

$$
\frac{\ell_N(ax,v)}{\ell_N(g,v)}
\le\operatorname{poly}(a)e^{N[h(x)-h(\kappa)]},
\qquad \epsilon_0\le x\le\kappa.
\tag{32}
$$

Also \(W_a(g)/W_a(ax)\le1\), and the finite-factor ratio is polynomial. Therefore the source phase after inserting the full scalar MWK envelope is

$$
4\pi\sqrt x+f_\beta(x)+\nu_{\rm deg}h(x),
\tag{33}
$$

whose derivative is positive throughout the retained interval. The maximum is at \(\kappa\), exactly as in the multiplicity theorem. Equation (7) bounds the gap atom by the same endpoint rate. Combining (15)–(16) and (30)–(33) proves

$$
\boxed{
|C_a(\alpha+ir)|
\le
\exp\left\{
a\left[
C_{\rm cut}
+\mu\log\sec\theta
+(\pi-\theta)\frac{|r|}{a}
+o(1)
\right]\right\},
}
\tag{34}
$$

uniformly for \(0\le\alpha\le1/2\), \(|r|\le\rho_*a\), where

$$
C_{\rm cut}=S_g+R_{\rm cut}
=3.716289759211\ldots .
\tag{35}
$$

In particular, the real-axis choice \(\theta=0\) is a complete fallback proof:
\(C_{\rm cut}+1.2\pi=7.4862009435\ldots<4\pi\sqrt\beta\).
The rotated estimate does not depend on improving that scalar rounding calculation.

## Explicit frequency range

For \(\rho\ge0\), minimizing the last two nonconstant terms in (34) gives

$$
\theta_\rho=\arctan(\rho/\mu),
\qquad
\mathcal F_\mu(\rho)
=
\pi\rho-\rho\arctan(\rho/\mu)
+\frac\mu2\log\left(1+\frac{\rho^2}{\mu^2}\right).
\tag{36}
$$

Thus the general branch rate is \(C_{\rm cut}+\mathcal F_\mu(\rho)\). This function increases, since
\(\mathcal F_\mu'(\rho)=\pi-\arctan(\rho/\mu)>0\).

The direct term of (14) has an easier uniform bound. The actual raw box estimate gives \(|w_0(E)|\le H_{a,0}(E)\) eventually. The target is compact in scaled energy, and the scalar source and multiplicity have the smaller rate \(S_g\). Hence

$$
\boxed{
\sup_{\substack{0\le\alpha\le1/2\\r\in\mathbb R}}
\left|\int E^{\alpha+ir}\,d\nu_a(E)\right|
\le
\exp\left[(T_{\rm box}+o(1))a\right],
\qquad
T_{\rm box}=4\pi\sqrt z=6.649498305652\ldots .
}
\tag{37}
$$

The factor \(E^\alpha\) and the target reference integral contribute only polynomial powers of \(a\). This bound uses the actual signed source's total variation, but only after the infinite signed sample sum has been converted by (14). It is not a replacement of \(\sum d_kE_k^s\) by \(\sum|d_k|E_k^\alpha\).

Equations (14), (34), and (37) yield the uniform exact-rate statement

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log
\sup_{\substack{0\le\alpha\le1/2\\ |r|\le\rho a}}
|A_a(\alpha+ir)|
\le
\max\{T_{\rm box},\,C_{\rm cut}+\mathcal F_\mu(\rho)\}.
}
\tag{38}
$$

For \(\rho=1\), the optimized branch rate is \(5.8527537470\ldots\), below \(T_{\rm box}\). This proves the first inequality in (1).

For the second inequality, even the single fixed angle \(\theta=\arctan 8\), used for the whole band, gives

$$
\begin{aligned}
C_{\rm cut}
+\frac\mu2\log65
+1.9(\pi-\arctan8)
&=7.4110789442\ldots\\
&<7.412<4\pi\sqrt\beta.
\end{aligned}
\tag{39}
$$

This supplies a strict margin greater than \(0.1278\) below the required cap, without needing uniformity in a frequency-dependent angle. The optimized value at \(\rho=1.9\) is slightly smaller, \(7.4108512941\ldots\).

Only coarse elementary comparisons are needed for the strict number in (39): \(C_{\rm cut}<3.717\), \(\log65<4.175\), \(\pi/2<1.570797\), and
\(\arctan(1/8)<1/8-(1/8)^3/3+(1/8)^5/5\).
Using \(\pi-\arctan8=\pi/2+\arctan(1/8)\) gives an upper bound smaller than \(7.411862\), hence smaller than \(7.412\). The displayed decimal approximation is not needed at its full precision.

## Scattering combination and high frequency

On the real Mellin axis the complete scalar scattering multiplier is

$$
K(r)=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)},
\qquad |K(r)|=1,\qquad K(0)=1.
\tag{40}
$$

It includes the scalar rank correction of the accepted kernel. Therefore the corresponding signed sample feature obeys

$$
\left|
A_a(-ir)+K(r)A_a(ir)
\right|
\le 2\max\{|A_a(-ir)|,|A_a(ir)|\},
\tag{41}
$$

with the same exponential bounds as (1) and (38). Formula (41) requires no zeta growth estimate: only the exact unit modulus of the complete scattering operator is used. Turning this feature bound into an actual energy estimate still requires the correct full positive-form normalization.

The present argument does not cover the entire real Mellin axis with a rate below the cap. Its optimized branch majorant behaves as

$$
\mathcal F_\mu(\rho)
=\frac\pi2\rho+\mu\log(\rho/\mu)+\mu+o(1)
\qquad(\rho\longrightarrow\infty).
\tag{42}
$$

There is also an exact fixed-charge reason not to demand decay of \(A_a(ir)\) itself. Since \(\sum_k|d_k|<\infty\), it is a uniformly convergent sum of exponentials with distinct frequencies \(\log E_k\). Dominated convergence of the double series gives

$$
\boxed{
\lim_{R\to\infty}\frac1{2R}
\int_{-R}^R|A_a(ir)|^2\,dr
=\sum_{k\ge1}|d_k|^2.
}
\tag{43}
$$

Thus a nonzero atomic sample measure has positive mean-square Mellin size and \(A_a(ir)\notin L^2(\mathbb R,dr)\). No global unweighted Cauchy–Schwarz estimate follows merely by letting a finite Mellin cutoff tend to infinity. This statement concerns \(A_a\) alone; it does not exclude cancellation in the scattering combination, coupling to other spin rows, or a source-dependent estimate on the actual physical response space.

The new conclusion is the uniform signed finite-band estimate (38), with the concrete safe range (1). The remaining high-frequency and non-scalar contributions are separate parts of the full inverse-energy problem.
