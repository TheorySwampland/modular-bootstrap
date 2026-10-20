# Equilibrium variation and a matched angular dual

Date: 2026-10-20. Status: the two-harmonic variation gives the new full modular bound
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(8971/10000)<0.11632638,}
\tag{1}
\]
under the published HMR positive-kernel premise already used in this research unit. The proof and its executed directed certificate are [arc-two-harmonic.md](arc-two-harmonic.md), [arc-two-harmonic-scalar.py](arc-two-harmonic-scalar.py), and [arc-two-harmonic-scalar.json](arc-two-harmonic-scalar.json). Integrality is not needed for this upper bound.

There is also an exact primal–dual solution of the associated **ideal conformal primary problem**. Its limiting coefficient is
\[
\mu_{\rm ideal}
=0.11631462121087598273746967337365669\ldots.
\tag{2}
\]
This second result omits the full modular correction and the other contour conditions. It is not a spectral bound or an optimality theorem for the full multiplier method. Its purpose is to identify the limiting equilibrium shape and the matching continuous angular price, rather than to infer sharpness from a finite angular grid.

## Full modular improvement

The preceding cosine arc had a quadratic external field in the coordinate \(x=\sin(\phi/2)\). The new field adds a negative second harmonic:
\[
V(\phi)=\lambda_1(1-\cos\phi)
-\frac h4\lambda_1(1-\cos2\phi).
\]
It changes both the root density and the active angular constraint. With
\[
v=\frac{8971}{10000},\qquad
c=\frac{779}{2500},\qquad h=\frac{143}{625},\qquad
\rho=\frac{999}{1000},\qquad\varepsilon=10^{-8},
\]
the exact positive density, the finite radial offset, and the endpoint removal satisfy every strict interface of the enlarged positive-measure exclusion theorem. The primary angular maximum occurs at an interior angular cosine near \(0.91885977\). A whole-radius analytic argument controls it; it is not a sampled angular maximum.

The new scalar record verifies the following outward bounds:

| Interface | Certified bound |
| --- | --- |
| Reflected coefficient | \(\mu(v)<0.116326372499619933\) |
| Strength prefactor | \(N_*<0.001211069216368\) |
| Full primary net angular cost | \(G_\nu-48N<1.994953683\) |
| Full vacuum raw angular cost | \(G_\nu<1.968008567\) |
| Entire negative-vacuum gap | \(>0.006005534723\) |
| Scalar negative-primary margin | \(>0.10948354383\) |
| HMR mixing parameter | \(<0.011029857<1/85\) |

The certificate includes the infinite positive-series tails of the modular corrections. The cut gives a fixed positive minimum shape width. Finite positive rational approximation, the existing three-scale endpoint argument, and integer ceiling powers then give (1). The old cosine-arc value \(0.11638061\) is improved by more than \(5.4\times10^{-5}\).

The rest of this note treats a separately defined ideal problem. Equation (1) does not depend on its numerical optimization or its limiting interpretation.

## Ideal primary problem

Fix \(v>1/2\) and define
\[
\begin{aligned}
t&=\exp\!\left[-2\pi\frac{K(v)}{K(1-v)}\right],
&r&=\sqrt t,
&A&=\frac r{(1+r)^2},
&L&=\frac A\pi,\\
\kappa&=\frac{4(2v-1)K(1-v)^2}{\pi^2},
&b&=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},
&\mu(v)&=\frac{1+[K(1-v)/K(v)]^2}{12}.
\end{aligned}
\tag{3}
\]
Here \(K\) and \(E\) use the elliptic parameter, rather than the elliptic modulus.

An ideal shape is a nonreal root coordinate \(z=w/t\), together with its conjugate. Its stationary reward is
\[
h_z=\operatorname{Re}\frac{1+z}{1-z}-1-\kappa.
\tag{4}
\]
Its angular increment on the circle of nome radius \(t\) is
\[
B_z(\phi)
=\log|e^{i\phi}-z|+\log|e^{i\phi}-\bar z|
-2\log|1-z|,
\qquad -\pi\le\phi\le\pi.
\tag{5}
\]
Put
\[
C(\phi)=1-\cos(\phi/2),\qquad
\mathcal G_z(r,\phi)=\frac{B_z(\phi)}{A\,C(\phi)}.
\tag{6}
\]
The value at zero is the angular limit when it exists. At another radius \(r'\), replace \(A\) by \(r'/(1+r')^2\) and \(z\) by \(w/r'^2\). The folded interval in (5) suffices for an upper bound on the full primary angle: the other representative has the same numerator and a larger positive denominator.

The ideal feasibility conditions for a finite positive shape measure \(\nu\), of mass \(N\), are
\[
\int h_z\,d\nu(z)=\kappa b,\qquad
\mathcal G_\nu(r',\phi)-48N\le2
\tag{7}
\]
throughout the primary radial domain. Pairings are required to be finite; in particular, any finite collection of nonreal shapes is admissible. The continuous arcs below also have finite pairings at every fixed \(\rho<1\).

This model retains the exact scalar parameters (3) and the mass rebate \(48N\). It replaces the modular root map by its conformal logarithmic factor: the \(H_t-1\) stationary correction and the discriminant and analytic root-map angular corrections are absent. It also imposes no vacuum or real-phase condition. Thus an exact solution of (7) concerns this defined model only.

## Half-angle equilibrium

The angular normalization in (6) suggests the external field
\[
V(\phi)=Q\,C(\phi),\qquad Q>0.
\tag{8}
\]
In the line coordinate \(x=\sin(\phi/2)\), it becomes
\[
F(x)=Q\bigl(1-\sqrt{1-x^2}\bigr).
\]
Choose \(0<m<1\), with support \(|x|\le\sqrt m\). The positive equilibrium density on the line is
\[
\eta_m(x)=
\frac{\sqrt{m-x^2}}{\pi^2}
\operatorname{PV}\!\int_{-\sqrt m}^{\sqrt m}
\frac{F'(s)}
{(s-x)\sqrt{m-s^2}}\,ds.
\tag{9}
\]
The principal value of \(1/[(s-x)\sqrt{m-s^2}]\) vanishes inside the support. One may therefore replace \(F'(s)\) in the numerator by \(F'(s)-F'(x)\). Since \(F'\) is strictly increasing, the resulting integrand is positive. This proves positivity directly.

Its Cauchy transform is
\[
\mathcal R_m(z)=
\frac{\sqrt{z^2-m}}{\pi}
\int_{-\sqrt m}^{\sqrt m}
\frac{F'(s)}
{(z-s)\sqrt{m-s^2}}\,ds,
\tag{10}
\]
where the square root is asymptotic to \(z\) at infinity. The real boundary value on the support is \(F'\), and the jump gives (9). Expansion at infinity and evaluation at zero give
\[
\int\eta_m(x)\,dx=2Q\,n(m),\qquad
n(m)=\frac{K(m)-E(m)}{\pi},
\tag{11}
\]
\[
\eta_m(0)=\frac{2Q\sqrt m\,K(m)}{\pi^2}.
\tag{12}
\]

Push this measure back to the symmetric root arc
\[
|\theta|\le\theta_m:=2\arcsin\sqrt m.
\]
Let \(\sigma_m\) denote the resulting full root measure, of mass \(2N=2Qn(m)\); its positive half is the shape measure. Paired circular distances obey
\[
|e^{i\phi}-e^{i\theta}|\,
|e^{i\phi}-e^{-i\theta}|=4|x^2-s^2|,
\]
so the circular potential \(U\) differs from the line potential only by a constant. Consequently
\[
U(\phi)-U(0)=Q\,C(\phi)
\qquad (|\phi|\le\theta_m).
\tag{13}
\]
The deficit \(D=U(0)+QC-U\) is even and increasing on \([0,\pi]\). To see this outside the support, differentiate in the line coordinate:
\[
\frac{d^2}{dx^2}\bigl(F(x)-U_{\rm line}(x)\bigr)
=F''(x)+\int\frac{\eta_m(s)}{(x-s)^2}\,ds>0.
\]
The first derivative vanishes at the endpoint by (10). Thus \(D\) increases outside the arc and vanishes inside it.

Let \(P_s\) denote Poisson convolution. It preserves even functions increasing with angular distance from zero. Hence
\[
P_sU(\phi)-P_sU(0)
\le Q\,[P_sC(\phi)-P_sC(0)].
\tag{14}
\]

## Whole-radius lemma

The exact half-angle field has a useful uniform Poisson estimate:
\[
0\le P_sC(\phi)-P_sC(0)
\le g(s)C(\phi)\le\sqrt s\,C(\phi),
\qquad 0\le s\le1,
\tag{15}
\]
where
\[
g(s)=\frac2\pi\left[
\frac{s-1}{s+1}
+\left(\sqrt s+\frac1{\sqrt s}\right)\arctan\sqrt s
\right],
\tag{16}
\]
with its continuous value at zero.

Here is a proof that includes all angles. The periodic distributional identity is
\[
C''+\frac14C=\frac14-\delta_\pi.
\]
For \(u_s(\phi)=P_sC(\phi)-P_sC(0)\), it gives
\[
u_s''+\frac14u_s
=\frac{1-P_sC(0)}4-\frac{P_s(\phi-\pi)}{2\pi}.
\tag{17}
\]
The right side decreases for \(0\le\phi\le\pi\). Since \(u_s(0)=u_s'(0)=0\), the positive sine kernel for this initial-value problem yields
\[
u_s(\phi)\le4u_s''(0)[1-\cos(\phi/2)].
\]
The elementary Poisson integral of \(\cos(\phi/2)\) evaluates \(4u_s''(0)\) as (16). Finally, for \(w=\sqrt s\),
\[
\frac{d}{dw}\frac{g(w^2)}w
=\frac{4}{\pi w^2}
\left[\frac{1+3w^2}{(1+w^2)^2}
-\frac{\arctan w}{w}\right]\ge0
\quad(0<w\le1).
\]
The first term in brackets is at least one and the second at most one. Since \(g(1)=1\), equation (15) follows. Its lower bound also follows from Poisson preservation of the angular minimum.

Place the root arc at nome radius \(p\), and write \(r_0=\sqrt p\) and \(A_0=r_0/(1+r_0)^2\). At another radius \(r'\), take
\[
s=\min(r'^2/p,p/r'^2).
\]
Equations (14)–(15) give
\[
\mathcal G_\nu(r',\phi)
\le Q\frac{(1+r')^2}{r'}\sqrt s
\le\frac Q{A_0}.
\tag{18}
\]
For \(r'\le r_0\), the middle factor is \((1+r')^2/r_0\); for \(r'\ge r_0\), it is \(r_0(1+1/r')^2\). Both are maximized at \(r'=r_0\). Thus (18) controls the entire radial domain, not only the support circle. At that circle, equality holds for every nonzero angle inside the support arc.

## One-sided stationary limit

Set \(p=\rho t\), \(0<\rho<1\). For the positive half of the equilibrium measure, the ideal stationary integral is
\[
\int h_z\,d\nu
=Q\,J_\rho(m)-(1+\kappa)Qn(m).
\tag{19}
\]
The Poisson integral \(QJ_\rho(m)=\int P_\rho\,d\nu\) has the exact expression
\[
J_\rho(m)=
\frac{1+\rho}{2\pi\sqrt\rho}
\sqrt{d^2+m}
\left[
K(m)-\Pi\!\left(-\frac m{d^2}\,\middle|\,m\right)
\right],
\qquad
d=\frac{1-\rho}{2\sqrt\rho}.
\tag{20}
\]
It follows by evaluating (10) at \(z=id\):
\[
\mathcal R_m(id)
=-\frac{2iQ\sqrt{d^2+m}}{\pi}
\left[K(m)-\Pi\!\left(-\frac m{d^2}\,\middle|\,m\right)\right].
\]
The positive-half Poisson integral is
\((1+\rho)(-\operatorname{Im}\mathcal R_m(id))/(4\sqrt\rho)\).

The one-sided limit of (20) is
\[
J_\rho(m)\longrightarrow
r(m):=\frac{\sqrt m\,K(m)}{\pi}.
\tag{21}
\]
Equivalently, the limiting reward is \(\pi\) times the central circular density, as (12) shows. It is essential to take this limit after integration. Substituting \(\rho=1\) pointwise in the Poisson kernel would lose the central contribution.

In this limiting problem, stationarity and the whole-radius primary budget are therefore
\[
\kappa b
=Q\,R_v(m),\qquad
R_v(m)=r(m)-(1+\kappa)n(m),
\tag{22}
\]
\[
Q\left[\frac1A-48n(m)\right]\le2.
\tag{23}
\]
When these inequalities have strict slack, continuity in (19)–(20) gives an actual \(\rho<1\) arc satisfying (7). Equality at the limiting threshold is not claimed to be attained by a finite positive atomic measure.

## Positive continuous dual

The exact counterpart of this equilibrium is a mixed boundary solution of the obstacle system in [angular-variational-structure.md](angular-variational-structure.md). Let \(dm=d\phi/(2\pi)\), and define
\[
K_0(\phi)=\frac1{1-\cos\phi},\qquad
\Lambda=|D_\phi|.
\]
For \(0<m<1\), set
\[
\begin{aligned}
\mathcal H_m(z)&=
\frac{\sqrt{(1-z)^2+4mz}}{\sqrt m(1-z)},\\
\mathcal J(z)&=\frac{1+z}{1-z},\\
\mathcal G_m(z)&=\mathcal H_m(z)-\mathcal J(z),\\
M_m&=\frac1{\sqrt m}-1,\qquad
\mathcal F_m(z)=M_m-\mathcal G_m(z).
\end{aligned}
\tag{24}
\]
The square root is chosen to equal one at zero. Its branch points lie on the arc endpoints. The apparent pole of \(\mathcal G_m\) at \(z=1\) cancels, and \(\mathcal F_m(0)=0\).

The boundary slack \(g_m=\operatorname{Re}\mathcal G_m\) is
\[
g_m(\phi)=
\begin{cases}
0,&\sin^2(\phi/2)\le m,\\[1mm]
\dfrac{\sqrt{\sin^2(\phi/2)-m}}
{\sqrt m\,|\sin(\phi/2)|},
&\sin^2(\phi/2)>m.
\end{cases}
\tag{25}
\]
It is nonnegative, so
\[
\operatorname{Re}\mathcal F_m(z)\le M_m
\qquad(|z|\le1).
\tag{26}
\]
The cap is attained throughout the central arc.

Let \(f_m=\operatorname{Re}\mathcal F_m|_{\mathbb T}\). The angular kernel
\[
K_m=K_0+\Lambda f_m
=-\operatorname{Re}\!\left[z\mathcal H_m'(z)\right]_{\mathbb T}
\tag{27}
\]
is explicitly
\[
K_m(\phi)=
\begin{cases}
\dfrac{\sqrt m\cos(\phi/2)}
{2\sin^2(\phi/2)\sqrt{m-\sin^2(\phi/2)}},
&0<|\phi|<\theta_m,\\[3mm]
0,&\theta_m<|\phi|\le\pi.
\end{cases}
\tag{28}
\]
It is positive precisely on the interior of the pricing-contact arc. Although \(K_m\) has a quadratic pole at zero, \(C K_m\,dm\) is a finite positive measure. Its endpoint singularities are integrable square roots.

The exact cost of this measure is
\[
\boxed{
\mathfrak c_m:=\pi\int C K_m\,dm
=\frac{E(m)-(1-m)K(m)}{\sqrt m}.
}
\tag{29}
\]
For example, substitute \(x=\sin(\phi/2)\) in (28) to obtain
\[
\mathfrak c_m
=\sqrt m\int_0^{\sqrt m}
\frac{1-\sqrt{1-x^2}}
{x^2\sqrt{m-x^2}}\,dx.
\]
The substitution \(x=\sqrt m\sin u\), followed by integration by parts, gives (29). This also verifies its normalization relative to \(K_0\).

## Global ideal pricing

For a shape with \(|z|<1\), the Fourier expansion of (5) gives
\[
B_z(\phi)
=2\sum_{n\ge1}\frac{\operatorname{Re}z^n}{n}
(1-\cos n\phi).
\]
Consequently
\[
\begin{aligned}
\mathcal I_m(z)
&:=\int B_z(\phi)K_m(\phi)\,dm\\
&=\operatorname{Re}\frac{1+z}{1-z}-1
-\operatorname{Re}\mathcal F_m(z)\\
&\ge h_z+\kappa-M_m.
\end{aligned}
\tag{30}
\]
The identity uses
\(\int(1-\cos n\phi)K_0\,dm=n\) and
\(\int B_z\Lambda f_m\,dm=-\operatorname{Re}\mathcal F_m(z)\).
These pairings are justified either directly from the integrable kernel (28) or by radial regularization and passage to the limit.

For \(|z|>1\), put \(\zeta=1/\bar z\). Then \(B_z=B_\zeta\), while
\[
\operatorname{Re}\frac{1+z}{1-z}
=-\operatorname{Re}\frac{1+\zeta}{1-\zeta}.
\]
The difference between the left side of (30) and \(h_z+\kappa-M_m\) becomes
\[
2\operatorname{Re}\frac{1+\zeta}{1-\zeta}
+M_m-\operatorname{Re}\mathcal F_m(\zeta)\ge0.
\]
Boundary shapes away from \(z=1\) follow by the same integrable boundary limit. Thus the price holds for every admissible nonreal shape, on both sides of the circle, rather than only for shapes on a chosen arc.

Multiply the primary inequality at the radius \(r=\sqrt t\) by the finite positive angular measure
\[
d\lambda=A\,C K_m\,dm,\qquad
\lambda(\mathbb T)=L\mathfrak c_m.
\]
Equations (7) and (30) yield the global ideal dual inequality
\[
\boxed{
\kappa b+
\left[\kappa-M_m-48L\mathfrak c_m\right]N
\le2L\mathfrak c_m.
}
\tag{31}
\]
This is an exact continuum price. It contains no discrete angular approximation, shape box, or finite Fourier truncation.

## Matched condition

The dual mass coefficient vanishes when
\[
q_v(m):=\kappa-M_m-48L\mathfrak c_m=0.
\tag{32}
\]
At such an \(m\), the remaining dual condition is
\[
\kappa b\le2L\mathfrak c_m.
\tag{33}
\]
It matches the primal exactly. The useful identities are
\[
r(m)-\frac{n(m)}{\sqrt m}=\frac{\mathfrak c_m}{\pi},
\qquad
n'(m)=\frac{E(m)}{2\pi(1-m)},
\qquad
r'(m)=\frac{n'(m)}{\sqrt m}.
\tag{34}
\]
Substitution of (32) into (22) gives
\[
R_v(m)=\frac{\mathfrak c_m}{\pi}
\left[1-48A n(m)\right].
\tag{35}
\]
Thus the stationary primal arc has limiting net cost
\[
\frac{\kappa b}{R_v(m)}
\left[\frac1A-48n(m)\right]
=\frac{\kappa b}{L\mathfrak c_m}.
\tag{36}
\]
Its feasibility threshold is exactly (33). In particular, strict inequality in (33) gives nearby finite-\(\rho\) feasible arcs, and its reverse excludes every shape measure by (31).

The same equation is the equilibrium stationarity condition. Differentiating the reward per budget gives
\[
\frac{d}{dm}
\frac{R_v(m)}{1-48A n(m)}
=-\frac{n'(m)\,q_v(m)}
{[1-48A n(m)]^2}.
\tag{37}
\]
The matched price therefore explains the optimum of the one-parameter equilibrium family and simultaneously rules out improvement by arbitrary admissible ideal shapes.

The limiting threshold is specified by the two equations
\[
\boxed{
\kappa(v)-\left(\frac1{\sqrt m}-1\right)
-48L(v)\mathfrak c_m=0,\qquad
\kappa(v)b(v)=2L(v)\mathfrak c_m.
}
\tag{38}
\]
The first equation has a unique root in the certified range. Indeed,
\[
\partial_m q_v(m)
=\frac{1-48L(v)[K(m)-E(m)]}{2m^{3/2}}>0.
\tag{39}
\]
On \(0.897\le v\le0.8973\), \(0.31\le m\le0.313\), the elementary integral bound
\[
K(m)-E(m)\le\frac{\pi m}{4\sqrt{1-m}}<\frac12
\]
and \(L<1/100\) already make the numerator positive. The latter bound follows, for example, from
\[
\frac{K(v)}{K(1-v)}
\ge\sqrt v\,(1+v/4),
\]
which makes \(r<1/32\) on this interval.

Furthermore, \(\kappa\) increases with \(v\), \(b\) increases, and \(L\) decreases. For the first assertion, \(K'(u)/K(u)\le1/[2(1-u)]\) gives
\[
\frac{d}{dv}\log\kappa
\ge\frac2{2v-1}-\frac1v>0.
\]
The other two assertions follow directly from (3) and the monotonicity of \(K\). Hence \(q_v(m)\) increases with \(v\), its root \(m(v)\) decreases, and
\[
\kappa(v)b(v)-2L(v)\mathfrak c_{m(v)}
\]
increases wherever \(b>0\), because \(\mathfrak c_m\) increases with \(m\). The identity
\[
\mathfrak c_m'=\frac{K(m)-E(m)}{2m^{3/2}}>0
\]
makes this last step explicit.

This obstruction continues above the certified root: \(0<\kappa<1\) gives \(q_v(1/4)<0\), while \(q_v(0.313)>0\) persists as \(v\) increases. The root remains in \((1/4,0.313)\), the bound (39) remains positive because \(L\) decreases, and the residual remains increasing. Since \(b>0\) at the certified root, every larger \(v<1\) is excluded in the ideal model. Together with the feasible arcs approaching from below, this identifies the supremal ideal vacuum parameter. It does not assert attainment at \(\rho=1\).

## Directed scalar record and scope

The new producer [arc-variation-scalar.py](arc-variation-scalar.py) uses 256-bit Arb elliptic integrals and nested rational bisection of (38). Its [executed record](arc-variation-scalar.json) has status `PASS_IDEAL_MODEL_ONLY`. The final endpoint residuals have strict opposite signs; equations (34)–(36) are also checked numerically with directed balls. Its own run took approximately \(0.229\) seconds.

The enclosures are
\[
\begin{aligned}
v_*&=0.89718661654660966459475891396398306
\ \pm7.55\times10^{-36},\\
m_*&=0.31155999819481846878236534888388505
\ \pm4.71\times10^{-36},\\
\mu(v_*)&=0.11631462121087598273746967337365669
\ \pm4.99\times10^{-36}.
\end{aligned}
\]
At this point,
\[
M_{m_*}\simeq0.7915509090610,\qquad
\mathfrak c_{m_*}\simeq0.4578601976145,
\]
\[
Q\simeq0.0137734750809971,\qquad
N\simeq0.00122994822271783.
\]
The primal net cost encloses exactly two, and the primal reward encloses \(\kappa b\).

The separate [small search](arc-variation-search.py) and [diagnostic record](arc-variation-search.json) use floating arithmetic to explore (20) and a conservative corrected primary expression. They are explicitly diagnostic and are not used to certify either (1) or (38). No old certificate was replayed for these results.

There are therefore two distinct conclusions in this batch. The full modular theorem improves the actual upper bound to (1). The half-angle equilibrium and its positive dual solve the specified ideal primary model, locating a nearby structural limit and explaining the alternating contact pattern of the earlier finite Fourier prices. The full modular optimum and the sharp spectral constant remain unresolved.
