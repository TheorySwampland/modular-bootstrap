# Energy test for the wider weighted transport

The actual inverse energy of the wider transport reduces to a one-dimensional Legendre projection error, with exponentially smaller errors from the canonical kernel, all spin rows, and the prescribed atom. The new interval has an exact mirror geometry: its source endpoint and the turning point of the denominator window lie on opposite sides of the same Bernstein ellipse. Consequently, the first actual poles of the finite-parameter window ratio have no exponential attenuation after source extrapolation.

This is not yet a lower or upper bound of the required size for the full inverse energy. A single pole has an explicit nonvanishing contribution, but the remaining meromorphic part can cancel it. The logarithmic parameter derivative provides a more structured test: every fixed finite group of its turning-point poles has the same residue sign. Controlling the rest of that derivative is a precise remaining analytic problem.

The [entry](../ENTRY.md) was read in full. This note uses the accepted shaped inverse, the exact window formulas in the [upstream inverse-rate theorem](../../modular-bootstrap-kappa-bound/output/inverse-rate.md), and the [wider transport](window-saddle.md). The companion [overlap derivation](wide-window-overlap.md) supplies the complete row estimates and the simple-pole projection identity. No finite-charge pilot, numerical search, or independent review was performed.

## Actual energy interface

Fix

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad z=\frac7{25},\qquad
N=\left\lfloor\frac9{50}a\right\rfloor .
\tag{1}
$$

Let \(B=\beta a\), \(P=I+R_{\Omega_B}\), and retain the actual compensator \(w\) of the wider transport. Its signed source is

$$
\nu=-\sigma+w\,d\omega,\qquad
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
       -\delta_{(\kappa a,0)}.
\tag{2}
$$

Thus the full MWK density, its arithmetic remainder, and the unit atom are included. Set

$$
h=\mathbf1_{\Omega_B}R\nu,\qquad
\mathcal E_a=\langle h,P^{-1}h\rangle .
\tag{3}
$$

For \(.30\le\gamma\le\beta\), let

$$
G_\gamma=\mathbf1_{\Omega_B}V_{\gamma a},\qquad
q_{\gamma,J}(E)=-(RG_\gamma)_J(E).
\tag{4}
$$

The compression remains \(\Omega_B\) as \(\gamma\) varies. Let \(\Pi_N\) be ordinary Legendre projection on the target interval \([s,z]\), continued as a polynomial to the source interval. The exact weighted transport gives

$$
\begin{aligned}
\langle G_\gamma,h\rangle
={}&\sum_J\int
\left[
q_{\gamma,J}(E)
-q_{\beta,J}(E)
\left(\Pi_N\frac{q_{\gamma,J}}{q_{\beta,J}}\right)(E/a)
\right]d\sigma_J(E).
\end{aligned}
\tag{5}
$$

Only target values of the ratio enter its projection, where \(q_{\beta,J}>0\) uniformly for large \(a\). No division at a source zero is required.

Write

$$
\begin{aligned}
f_\beta(x)&=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\\
\Phi_\beta(x)&=4\pi\sqrt x+f_\beta(x),\\
g(x)&=\operatorname{arcosh}\frac{s+z-2x}{z-s},\\
L_w&=\Phi_\beta(\kappa)+\frac9{50}g(\kappa)-f_\beta(z)
     =6.57000595549\ldots .
\end{aligned}
\tag{6}
$$

The actual compensator has the sharper total-variation estimate
\(\|\nu\|_{\mathrm{TV}}\le\operatorname{poly}(a)e^{L_wa}\).
Applying the complete row bounds before taking an absolute value in (5) gives

$$
\boxed{
\langle G_\gamma,h\rangle=T_a(\gamma)
 +O\!\left(\operatorname{poly}(a)
 e^{(L_w-4\pi\gamma)a}\right),
}
\tag{7}
$$

uniformly in the indicated \(\gamma\)-interval, where

$$
\boxed{
T_a(\gamma)=\sum_J\int
\left[
v_{\gamma a}(E)
-v_{\beta a}(E)
\left(\Pi_N\frac{v_{\gamma a}}{v_{\beta a}}\right)(E/a)
\right]d\sigma_J(E).
}
\tag{8}
$$

The ratio in (8) is independent of spin. Thus the remaining projection analysis is one-dimensional, while its integration still uses the complete all-spin signed source.

The exact null identity and the absolute exterior window bound give

$$
0<\langle G_\gamma,PG_\gamma\rangle
\le\operatorname{poly}(a)e^{-8\pi\gamma a}.
\tag{9}
$$

Energy Cauchy–Schwarz therefore yields a polynomial \(P_1\), independent of \(\gamma\), such that

$$
\boxed{
\sqrt{\mathcal E_a}\ge
\frac{e^{4\pi\gamma a}}{P_1(a)}
\left(
|T_a(\gamma)|
-P_1(a)e^{(L_w-4\pi\gamma)a}
\right)_+ .
}
\tag{10}
$$

The comparison rate required by the initialization is

$$
R_*=4\pi\sqrt\beta=7.53982236862\ldots .
\tag{11}
$$

The normalized error in (10) has rate \(L_w<R_*\), with margin greater than \(0.96\). Thus canonical-kernel replacement does not obscure an above-cap lower rate if one is proved for the actual raw remainder (8). Equation (10) is a sufficient obstruction test, not a computation of \(\mathcal E_a\).

## Mirror geometry

Use the target coordinate

$$
t=\frac{x-c}{d},\qquad
c=\frac{s+z}{2}=\frac{51}{200},\qquad
d=\frac{z-s}{2}=\frac1{40}.
\tag{12}
$$

Then

$$
t(\kappa)=-\frac{21}{5},\qquad
t(\beta)=\frac{21}{5},\qquad
g(\kappa)=\operatorname{arcosh}\frac{21}{5}.
\tag{13}
$$

For a simple pole \(F_p(t)=(t-p)^{-1}\), \(p>1\), its exact Legendre remainder is

$$
F_p(t)-\Pi_NF_p(t)
=\frac{(N+1)\bigl[
P_{N+1}(t)Q_N(p)-P_N(t)Q_{N+1}(p)
\bigr]}{t-p}.
\tag{14}
$$

Here \(Q_n(p)=\tfrac12\int_{-1}^1P_n(u)/(p-u)\,du\) is the real Legendre function of the second kind. At a left source point \(t=-u<-1\),

$$
F_p(-u)-\Pi_NF_p(-u)
=(-1)^N
\frac{(N+1)\bigl[
P_{N+1}(u)Q_N(p)+P_N(u)Q_{N+1}(p)
\bigr]}{u+p}.
\tag{15}
$$

Every term in brackets is positive. If \(u=\cosh g\), \(p=\cosh\rho\), with \(g,\rho\) in fixed positive compact intervals, this is

$$
(-1)^N
\left[
\frac{e^g+e^{-\rho}}
{2(u+p)\sqrt{\sinh g\,\sinh\rho}}
 +O(N^{-1})
\right]e^{(N+1/2)(g-\rho)}.
\tag{16}
$$

At the exact mirror \(u=p\), its magnitude tends to
\((2\sinh\rho)^{-1}\). More generally, for

$$
p_a=\frac{21}{5}+O(a^{-2}),\qquad N=\lfloor .18a\rfloor ,
\tag{17}
$$

the source endpoint remainder remains bounded away from zero and infinity. A pole at this distance therefore receives no exponentially small extrapolation factor.

The source integration also preserves this rate for one pole. The phase
\(\Phi_\beta(x)+.18g(x)\) is strictly increasing on \([0,\kappa]\), as proved in the wider transport. The positive denominator-one scalar density on a fixed physical interval immediately below \(\kappa a\) supplies the lower bound. Equation (15) fixes the sign on the entire source interval; the full MWK remainder and the unit atom have smaller exponential rates. Consequently,

$$
\lim_{a\to\infty}\frac1a
\log\left|
\sum_J\int v_{\beta a}(E)
\bigl[F_{p_a}-\Pi_NF_{p_a}\bigr](t(E/a))
\,d\sigma_J(E)
\right|
=\Phi_\beta(\kappa).
\tag{18}
$$

This statement concerns an actual simple-pole summand. It does not identify that summand with the full ratio in (8).

## Actual finite-parameter zero

The pole location in (17) is not merely the branch point of a limiting asymptotic expression. It occurs at actual zeros of the analytic continuation of the denominator window.

Let \(\nu_0=32\), \(\lambda=4\pi B\), and
\(d_m(\lambda)=I_m(\lambda)-I_{m+1}(\lambda)\).
Remove the compact-support indicator from the seed

$$
f_{m,B}(E)=(1-E/B)^{m/2}
 I_m\bigl(\lambda\sqrt{1-E/B}\bigr)
\tag{19}
$$

by its entire power series. Denote the resulting entire continuation of the window by \(\widetilde v_B\). It agrees with the physical \(v_B\) for \(0<E<B\), so it is the correct analytic continuation of every target and source value used in (8). Above \(B\), it need not agree with the physical window whose compact seed has vanished.

Set

$$
E=B+\frac{\zeta^2}{16\pi^2B}.
\tag{20}
$$

The exact entire formulas give

$$
\widetilde f_{m,B}(E)
=(-1)^m(\zeta/\lambda)^mJ_m(\zeta),\qquad
(Hf_{m,B})(E)
=(\lambda/\zeta)^{m+1}J_{m+1}(\zeta).
\tag{21}
$$

On every compact \(\zeta\)-set away from zero, including complex neighborhoods, they imply

$$
\frac{d_{33}(\lambda)}{\lambda^{34}}
\widetilde v_B(E)
=
\frac{J_{34}(\zeta)}{\zeta^{34}}
-\frac{\alpha_B}{\lambda}
 \frac{J_{33}(\zeta)}{\zeta^{33}}
 +O(B^{-66}),
\qquad
\alpha_B=\frac{d_{33}(\lambda)}{d_{32}(\lambda)}
=\frac{67}{65}+O(B^{-1}).
\tag{22}
$$

The error and its fixed derivatives are uniform there. In fact the two omitted seed terms are explicitly
\(\alpha_B\lambda^{-66}\zeta^{32}J_{32}(\zeta)\) and
\(\lambda^{-67}\zeta^{33}J_{33}(\zeta)\).

For each fixed \(m\ge1\), let \(j_m=j_{34,m}\) be the \(m\)-th positive zero of \(J_{34}\). These zeros are simple, and
\(J_{34}'(j_m)=J_{33}(j_m)\ne0\). The positive-zero and simplicity facts are recorded in [DLMF §10.21(i)](https://dlmf.nist.gov/10.21#i). The implicit-function theorem applied to (22) gives a simple real zero

$$
\zeta_{m,B}
=j_m+\frac{\alpha_Bj_m}{\lambda}+O(B^{-2}).
\tag{23}
$$

Therefore the corresponding energy zero satisfies

$$
\boxed{
E_m(B)
=B+\frac{j_m^2}{16\pi^2B}+O(B^{-2}),
\qquad
E_m'(B)=1-\frac{j_m^2}{16\pi^2B^2}+O(B^{-3}).
}
\tag{24}
$$

The derivative estimate follows by differentiating the same local implicit equation. The fixed-order expansion of \(d_m\), together with its differentiated version, is sufficient; it is the ordinary large-positive-argument expansion in [DLMF §10.40](https://dlmf.nist.gov/10.40).

For \(B=\beta a\), the target coordinate of this zero is

$$
p_{m,a}
=\frac{21}{5}
+\frac{40j_m^2}{16\pi^2\beta a^2}+O(a^{-3}).
\tag{25}
$$

Thus every fixed one of these actual denominator zeros lies at precisely the scale in (17).

## A nonzero ratio residue

For each fixed \(\gamma_*\in(.30,.35)\), there is a choice
\(\gamma_a=\gamma_*+O(a^{-1})\) for which the ratio
\(\widetilde v_{\gamma_a a}/\widetilde v_{\beta a}\) has a nonzero simple pole at \(p_{1,a}\), with residue \(A_a\) satisfying

$$
\lim_{a\to\infty}
\left[
\frac1a\log|A_a|-4\pi(\beta-\gamma_a)
\right]=0.
\tag{26}
$$

Here the residue is taken in the target coordinate \(t\). To check that its numerator does not vanish, put
\(r=(E_1(B)-\gamma a)/(\gamma a)\). Uniformly near \(\gamma_*\), \(r\) remains in a compact subset of \((0,1/5)\). The standard fixed-order oscillatory Bessel expansion, [DLMF 10.17.3](https://dlmf.nist.gov/10.17#E3), gives the numerator in the form

$$
a\,C(\gamma,r)e^{-4\pi\gamma a}
\left[
A(r)\cos\theta+B(r)\sin\theta+O(a^{-1})
\right],
\tag{27}
$$

where \(C\) is bounded above and below by positive constants,

$$
\begin{aligned}
A(r)&=\frac{r^{16}}{65/2}
       -\frac{r^{-17}}{67/2}<0,\\
B(r)&=-\frac{r^{-33/2}}{65/2}
       +\frac{r^{33/2}}{67/2},\\
\theta&=4\pi\sqrt{\gamma a(E_1(B)-\gamma a)}-\frac{\pi}{4}.
\end{aligned}
\tag{28}
$$

The derivative of \(\theta\) with respect to \(\gamma\) has size comparable to \(a\) and is nonzero on this interval. Moving \(\gamma\) by \(O(a^{-1})\) therefore permits \(\theta\) to be an integer multiple of \(2\pi\). Equation (27) then gives a polynomial lower bound times \(e^{-4\pi\gamma_a a}\). Meanwhile (22)–(24) give

$$
|\widetilde v_{\beta a}'(E_1(B))|
=\operatorname{poly}(a)e^{-4\pi\beta a}
$$

with both upper and lower polynomial bounds. Dividing, including the factor \(ad\) from the target coordinate, proves (26).

By linearity, the contribution of this pole alone to the normalized expression \(e^{4\pi\gamma_a a}T_a(\gamma_a)\) has logarithmic rate

$$
\boxed{
\Phi_\beta(\kappa)+4\pi\beta
=4\pi\left[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}
\right]
=8.32211508423\ldots>R_*.
}
\tag{29}
$$

This is an exact rate for the isolated principal part after subtracting it from the meromorphic ratio. The subtraction also leaves a remainder. No inequality replaces the modulus of their sum by the modulus of this principal part, and no such inequality is used here.

## Logarithmic derivative test

There is a genuine window test whose first turning-point residues have a common sign. Differentiate the window parameter while keeping the compression fixed:

$$
\dot G_\beta=
\left.\partial_\gamma G_\gamma\right|_{\gamma=\beta}.
\tag{30}
$$

Only one parameter derivative is used. The fixed seed order \(32\) supplies the required regularity and all-spin exterior estimates; the moving-boundary obstruction to derivatives of order \(33\) is irrelevant here. The genuine first derivative and its exterior bound were established in [window-derivative.md](window-derivative.md).

Let

$$
\ell_a(t)=
\left.
\partial_\gamma
\log \widetilde v_{\gamma a}\bigl(a(c+dt)\bigr)
\right|_{\gamma=\beta}.
\tag{31}
$$

On the target interval the logarithm is real. Its derivative defines a meromorphic continuation independently of any logarithm branch. Differentiating the exact overlap identity, using the differentiated exterior bounds, gives

$$
\begin{aligned}
\langle\dot G_\beta,h\rangle
={}&
\sum_J\int v_{\beta a}(E)
\bigl[\ell_a-\Pi_N\ell_a\bigr](t(E/a))\,d\sigma_J(E)\\
&+O\!\left(\operatorname{poly}(a)
 e^{(L_w-4\pi\beta)a}\right),
\end{aligned}
\tag{32}
$$

and

$$
\langle\dot G_\beta,P\dot G_\beta\rangle
\le\operatorname{poly}(a)e^{-8\pi\beta a}.
\tag{33}
$$

A simple zero moving with the parameter contributes minus its velocity to a logarithmic parameter derivative. Equations (24)–(25) therefore give

$$
\boxed{
\operatorname*{Res}_{t=p_{m,a}}\ell_a(t)
=-\frac{E_m'(\beta a)}{d}
=-40+O(a^{-2})
}
\tag{34}
$$

for every fixed \(m\). Combining (15), (18), and (34), the principal parts of any fixed finite collection of these poles all contribute with the same parity sign. Their combined normalized source rate is again (29), without selecting \(\gamma_a\) to avoid an oscillatory numerator zero.

This reduces one possible proof of an energy obstruction to a definite question: can the rest of the logarithmic derivative cancel those principal parts at the exponential scale? The local zero theorem does not answer it. It does not classify all zeros of \(\widetilde v_B\), control a number of zeros growing with \(a\), or supply a signed partial-fraction representation of the full logarithmic derivative.

In particular, a sufficient further result would be a convergent partial-fraction representation, modulo polynomials of degree at most \(N\), with every contributing real pole to the right of the target and every residue of one sign, together with control of any remaining analytic term. The simple-pole formula would then preserve that sign under source integration. Such a global representation is not asserted for these windows.

## Remaining comparison

The exact wider compensator still has its proved positive amplitude reserve and exact \(\beta\)-window cancellation. The new energy reduction retains the full signed source and makes every canonical-kernel error exponentially smaller than the relevant cap. The finite-parameter pole theorem shows why the mirror geometry cannot be treated as a strictly favorable analytic-continuation gap.

Neither the isolated pole nor a finite group of logarithmic-derivative poles settles the complete overlap. The current unresolved task is the full finite-\(a\), degree-proportional-to-\(a\) Legendre remainder in (8) or (32), including cancellation among its meromorphic contributions. The threshold-anchor energy is also not bounded above here. No higher-gap initialization or change to the established spectral bracket follows from this note.
