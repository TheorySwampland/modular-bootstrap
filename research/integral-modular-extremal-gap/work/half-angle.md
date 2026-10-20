# Half-angle equilibrium with full modular correction

Date: 2026-10-20. Status: the positive half-angle equilibrium, with a fixed radial offset and a fixed central cut, satisfies the complete modular exclusion theorem. Retaining its published HMR positive-kernel premise,
\[
\boxed{
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(179433/200000)
<0.11631756.
}
\tag{1}
\]
The exact reflected coefficient is enclosed by
\[
\mu(179433/200000)
=0.1163175542180640336907874337099697868898\ldots.
\]
This improves the preceding full modular value \(0.11632638\). Integrality is not needed for the upper bound.

The new [scalar producer](half-angle-scalar.py) and [executed record](half-angle-scalar.json) have status `PASS`. The separate [vacuum proof](half-angle-vacuum.md) supplies its whole-angle estimate. The half-angle equilibrium and its whole-radius cusp inequality were derived in [arc-variation.md](arc-variation.md); here they are used with finite \(\rho<1\), a positive central cut, and every full modular correction. Thus (1) is an actual consequence of the multiplier theorem, distinct from the ideal-model threshold \(0.11631462121087598\ldots\).

## Positive equilibrium density

Use the elliptic parameter convention
\[
\begin{aligned}
K(m)&=\int_0^{\pi/2}\frac{du}{\sqrt{1-m\sin^2u}},\\
E(m)&=\int_0^{\pi/2}\sqrt{1-m\sin^2u}\,du,\\
\Pi(a\mid m)&=\int_0^{\pi/2}
\frac{du}{(1-a\sin^2u)\sqrt{1-m\sin^2u}}.
\end{aligned}
\]
For \(0<m<1\), put
\[
n(m)=\frac{K(m)-E(m)}{\pi},\qquad
\theta_m=2\arcsin\sqrt m.
\tag{2}
\]
The external field is \(Q_*[1-\cos(\phi/2)]\) on the periodic circle \(-\pi\le\phi\le\pi\), with \(Q_*>0\). Its symmetric root measure has the explicit density
\[
\boxed{
\frac{d\sigma}{d\theta}
=\frac{Q_*}{\pi^2}
\sqrt{(1-x^2)(m-x^2)}\,\Pi(x^2\mid m),
\qquad
x=\sin(\theta/2),\quad |\theta|\le\theta_m.
}
\tag{3}
\]
It is positive and has mass \(2N_*=2Q_*n(m)\). The positive half is one shape measure, whose normalized probability density is
\[
\omega'(\theta)=
\frac{\sqrt{(1-x^2)(m-x^2)}\,\Pi(x^2\mid m)}
{\pi^2n(m)},\qquad 0\le\theta\le\theta_m.
\tag{4}
\]

For completeness, (3) also gives an explicit form of the principal-value density in the preceding ideal analysis. In the line coordinate \(x=\sin(\theta/2)\), set
\[
F(x)=Q_*\bigl(1-\sqrt{1-x^2}\bigr).
\]
The line density is
\[
\eta(x)=
\frac{\sqrt{m-x^2}}{\pi^2}
\operatorname{PV}\!\int_{-\sqrt m}^{\sqrt m}
\frac{F'(s)}{(s-x)\sqrt{m-s^2}}\,ds
=\frac{2Q_*}{\pi^2}\sqrt{m-x^2}\,\Pi(x^2\mid m).
\tag{5}
\]
One direct derivation expands
\[
\frac{F'(s)}{Q_*}
=\sum_{k\ge0}a_k s^{2k+1},
\qquad
a_k=\frac{\binom{2k}{k}}{4^k}.
\]
The arcsine moments give
\[
\frac{\eta(x)}{Q_*\sqrt{m-x^2}/\pi}
=\sum_{j,\ell\ge0}a_{j+\ell}a_\ell m^\ell x^{2j}
=\frac2\pi\Pi(x^2\mid m).
\]
All series converge absolutely on the support because \(m<1\). Multiplying by \(dx/d\theta=\sqrt{1-x^2}/2\) proves (3). The mass formula follows from the same Cauchy-transform expansion used in the equilibrium proof.

The density decreases strictly with \(\theta\). Indeed, write \(u=x^2\). Since \(\partial_u\log\Pi(u\mid m)\) is a weighted average of \(\sin^2s/(1-u\sin^2s)\),
\[
\partial_u\log\Pi(u\mid m)\le\frac1{1-u}.
\]
Therefore
\[
\frac{d}{du}\log\!\left[
\sqrt{(1-u)(m-u)}\,\Pi(u\mid m)\right]
\le\frac1{2(1-u)}-\frac1{2(m-u)}<0.
\tag{6}
\]
This holds for every \(0<m<1\), without a numerical density check. Its maximum is
\[
\omega'(0)=\frac{\sqrt m\,K(m)}{\pi^2n(m)}.
\tag{7}
\]
For the certified value \(m=7789/25000\), it is less than \(1.089774<6/5\).

## Finite radial offset and central cut

Fix \(v>1/2\), and define
\[
\begin{aligned}
y&=\frac{K(1-v)}{K(v)},&
t&=e^{-2\pi/y},&
p&=\rho t,\qquad 0<\rho<1,\\
r_0&=\sqrt p,&
A_0&=\frac{r_0}{(1+r_0)^2},&
\mu(v)&=\frac{1+y^2}{12},\\
\kappa&=\frac{4(2v-1)K(1-v)^2}{\pi^2},&
b&=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\end{aligned}
\tag{8}
\]
Remove \(0\le\theta<\varepsilon\) from (4), with \(\varepsilon>0\), and push the retained measure through
\[
\mathcal A(\theta)=j(pe^{i\theta}),\qquad
(J,B)=(\operatorname{Re}\mathcal A,|\operatorname{Im}\mathcal A|).
\]
The shape measure is
\[
\nu=Q_*n(m)\,\mathcal A_\#
\bigl(\omega|_{[\varepsilon,\theta_m]}\bigr),
\qquad
N=N_*(1-\delta),\qquad
N_*=Q_*n(m),
\tag{9}
\]
where
\[
\delta=\omega([0,\varepsilon))
\le\bar\delta:=\frac65\varepsilon.
\tag{10}
\]

The removed symmetric angular density is even and decreases away from zero. Its logarithmic potential has its angular minimum at zero at every radius, by the circular convolution argument in [angular-contact-geometry.md](angular-contact-geometry.md). Removing it can therefore only lower the cusp angular increment. The whole-radius half-angle estimate remains valid with the original strength \(Q_*\):
\[
\boxed{G_{\nu,\mathrm{cusp}}(r',\cos\vartheta)\le Q_*/A_0.}
\tag{11}
\]
This holds throughout the primary radial domain, including radii on either side of the root circle.

Here is the relevant radial mechanism. If \(U\) is the full circular equilibrium potential and \(C(\phi)=1-\cos(\phi/2)\), its deficit \(U(0)+Q_*C-U\) is even and increasing. For
\[
s=\min(r'^2/p,p/r'^2),
\]
Poisson convolution consequently gives
\[
P_sU(\phi)-P_sU(0)
\le Q_*[P_sC(\phi)-P_sC(0)]
\le Q_*\sqrt s\,C(\phi).
\]
The last inequality is the whole-angle lemma proved in [arc-variation.md](arc-variation.md), including its corrected additive formula for \(g(s)\). Finally,
\[
\frac{(1+r')^2}{r'}\sqrt s\le\frac1{A_0}.
\]
The central cut justifies using the same estimate for (9).

## Exact stationary strength

The exact modular stationary identity is
\[
\kappa f_v(\mathcal A(\theta))
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa,
\tag{12}
\]
\[
H_t(z)=\frac{1+z}{1-z}
+\frac{2tj'(t)}{j(tz)-j(t)}.
\]
For \(t\le1/20000\), the full positive-series majorant gives
\[
|H_t(z)-1|\le22t\qquad(|z|\le1).
\tag{13}
\]
This estimate includes every coefficient of \(j\).

The finite-\(\rho\) Poisson integral of (3) is exact. With
\[
d=\frac{1-\rho}{2\sqrt\rho},
\]
put
\[
J_\rho(m)=
\frac{1+\rho}{2\pi\sqrt\rho}\sqrt{d^2+m}
\left[
K(m)-\Pi\!\left(-\frac m{d^2}\,\middle|\,m\right)
\right].
\tag{14}
\]
Then
\[
\int P_\rho\,d\omega=\frac{J_\rho(m)}{n(m)}.
\]
Formula (14) follows from the explicit Cauchy transform evaluated at \(id\); no shape quadrature is used. The negative characteristic in \(\Pi\) has no singularity in its defining real integral.

The stationary reward on the removed interval is bounded above by
\[
\kappa f_v<P_{\max}:=\frac{1+\rho}{1-\rho},
\]
since \(1+\kappa-22t>0\) for the certified parameters. Thus the retained denominator per unit external-field strength obeys
\[
\begin{aligned}
D_{\rm exact}
&:=n(m)\int_{[\varepsilon,\theta_m]}
\kappa f_v(\mathcal A(\theta))\,d\omega(\theta)\\
&\ge D_*:=
J_\rho(m)-(1+\kappa)n(m)-22tn(m)
-P_{\max}\bar\delta\,n(m).
\end{aligned}
\tag{15}
\]
The scalar record proves \(D_*>0\). Define the exact strength by
\[
Q_*=\frac{\kappa b}{D_{\rm exact}}
\le\bar Q:=\frac{\kappa b}{D_*},
\qquad
N_*=Q_*n(m)\le\bar N:=\bar Qn(m).
\tag{16}
\]
The exact measure (9) then satisfies the vacuum stationarity equation. Only an upper strength bound is needed to verify the remaining inequalities.

## Full primary correction

The root-map factorization is
\[
F(q,w)=1-qw\sum_{n\ge1}c_n
\sum_{k=0}^{n-1}q^kw^{n-1-k},
\qquad
j(q)-j(w)=\frac{w-q}{qw}F(q,w),
\tag{17}
\]
\[
W_{\mathcal A(\theta)}(q)
=\left(\frac{D(q)}q\right)^2
(1-q/w)(1-q/\bar w)F(q,w)F(q,\bar w),
\quad w=pe^{i\theta}.
\]
The first four positive coefficients are
\[
c_1=196884,\quad c_2=21493760,\quad
c_3=864299970,\quad c_4=20245856256.
\]
On \(|q|=1/100\), elementary positive-series estimates give \(|qj(q)|<100\), so
\[
c_n\le100\cdot100^{n+1}
\tag{18}
\]
bounds every omitted coefficient. The new scalar producer checks this Cauchy bound from the \(E_4\) upper bound and the discriminant-product lower bound.

Let \(S=1/16384\), \(T=1/20000\), and
\[
B_d(S,T)=\sum_{n\ge1}c_nTS
\sum_{k=0}^{n-1}(k+1)^dS^kT^{n-1-k},
\qquad d=0,1,2.
\]
Write \(\bar B_d\) for its rational upper bound obtained from the first four coefficients and (18). Define
\[
\ell_{\rm p}
=\frac{\bar B_2}{1-\bar B_0}
+\frac{\bar B_1^2}{(1-\bar B_0)^2},
\qquad
\mathcal K_{\rm p}
=\frac{(1+1/128)^2}{1/128},
\]
\[
\boxed{
C_{\rm mod}
=192\mathcal K_{\rm p}
\frac{S(1+4S+S^2)}{(1-S)^4}
+8\mathcal K_{\rm p}\ell_{\rm p}
<2.170169535.
}
\tag{19}
\]
The infinite tails in these expressions are rational geometric moments, recorded exactly in the certificate.

The complete primary modular correction is at most \(C_{\rm mod}N\). This is the same analytic estimate as the preceding \(3N\) bound, retaining its exact rational values. The discriminant term uses \(n\sigma_1(n)\le n^3\); the map term uses the second logarithmic derivative majorant \(\ell_{\rm p}\). The angular inequality \(1-\cos(2n\vartheta)\le4n^2(1-\cos\vartheta)\) yields the constants in (19).

The radial endpoint is legitimate even though \((1+r')^2/r'\) diverges at zero. Every true absolute majorant has only positive powers \(r'^{2n}\), \(n\ge1\), and
\[
\frac{(1+r')^2}{r'}r'^{2n}
=(1+r')^2r'^{2n-1}
\]
increases with \(r'\). Expanding the logarithmic denominators into positive series preserves this property. Evaluation at \(r'=1/128\) therefore bounds the full interval \(0<r'\le1/128\).

Combining (11), (16), and (19),
\[
\begin{aligned}
G_\nu-48N
&\le Q_*\left[
\frac1{A_0}-(48-C_{\rm mod})n(m)(1-\delta)
\right]\\
&\le\bar Q\left[
\frac1{A_0}-(48-C_{\rm mod})n(m)(1-\bar\delta)
\right]
<1.998915874.
\end{aligned}
\tag{20}
\]
The bracket is positive for the certified parameters. This proves a strict primary margin over both angular variables.

## Whole-angle vacuum estimate

At the exact vacuum radius, let
\[
\tau=x+iy,\qquad
\mathfrak q=e^{-2\pi i/\tau},\qquad
\mathcal L=\log(|\mathfrak q|/t),\qquad
\psi=\arg\mathfrak q,\qquad
s=p/|\mathfrak q|=\rho e^{-\mathcal L}.
\]
The deficit of the half-angle equilibrium yields
\[
P_sU(\psi)-P_\rho U(0)
\le Q_*\,[P_sC(\psi)-P_\rho C(0)].
\]
The exact radial Poisson formula and a distributional curvature inequality give
\[
\boxed{
P_sC(\psi)-P_\rho C(0)
\le\frac{\mathcal L}{\pi}+\frac{\psi^2}{8}.
}
\tag{21}
\]
The detailed proof is [half-angle-vacuum.md](half-angle-vacuum.md). In particular, this is a whole-angle estimate, not a small-angle expansion.

For \(y_0=629/1000\), \(\Pi_0=22/7\), \(R=1/400\), \(\ell_1=5/96\), and \(\ell_2=889/9216\), its full raw vacuum majorant is
\[
\begin{aligned}
\mathcal V(\bar Q,\bar N)=\frac52\Bigg\{&
\frac{4\Pi_0\bar N}{y_0^3}
+\bar Q\left(\frac2{y_0^3}+
\frac{\Pi_0^2}{2y_0^4}\right)\\
&+24\bar N\left(\frac{2\Pi_0}{y_0^2}\right)^2
\frac{R(1+4R+R^2)}{(1-R)^4}\\
&+2\bar N\left(
\frac{2\Pi_0}{y_0^3}\ell_1+
\frac{2\Pi_0^2}{y_0^4}\ell_2\right)\\
&+2\bar N\bar\delta\left(
\frac{2\Pi_0}{y_0^3}\frac{\rho}{1-\rho}
+\frac{2\Pi_0^2}{y_0^4}\frac{\rho}{(1-\rho)^2}
\right)\Bigg\}.
\end{aligned}
\tag{22}
\]
It retains the exterior radial term, the discriminant and root-map corrections, and the central-cut loss. The nonpositive modular-weight term is dropped directly for the retained mass.

The certified parameters give
\[
G_{\nu,\mathrm{vac}}\le\mathcal V(\bar Q,\bar N)
<1.646235158<2.
\tag{23}
\]
This is proved first at the exact vacuum radius, where \(p<t\). The support after cutting is compact with \(B>0\), so its strict uniform margin extends to a sufficiently narrow closed vacuum interval preserving \(p<t_y\). The coarse height range \(y_0\le y\le16/25\) supplies constants only; it does not assert that \(p<t_y\) holds on the entire coarse range.

## Mean root distance and the real phase

A pointwise lower root-distance bound deteriorates as \(\rho\uparrow1\). The real-vacuum comparison instead needs only its logarithmic average.

The retained arc has \(J>0\) and \(|\mathcal A|<22800\). Hence the existing endpoint maximum argument gives
\[
H_{\mathcal A}(s)<32,\qquad 0\le s\le1/4.
\tag{24}
\]
The exact real-phase identity and the monotone zero-mass vacuum phase then imply, uniformly for \(0\le z\le v\),
\[
\begin{aligned}
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge{}&-\frac14\log v\\
&+\int\left[
2\log|\mathcal A-j(t)|-2\log v+
4\log(1-v)-16\log2-\log32
\right]d\nu.
\end{aligned}
\tag{25}
\]

Let \(\beta_T\) be the recorded rational majorant satisfying
\[
\sum_{n\ge1}nc_nT^{n+1}\le\beta_T<1/1000.
\]
The same diagonal root-map factor used in (13) gives
\[
|\mathcal A(\theta)-j(t)|
\ge\frac{|1-\rho e^{i\theta}|}{p}(1-\beta_T).
\tag{26}
\]
For \(0\le\theta\le\theta_m<\pi/2\),
\[
|1-\rho e^{i\theta}|
\ge2\sqrt\rho\sin(\theta/2)
\ge\frac{2\sqrt\rho\,\theta}{\pi}.
\]
The logarithm of the final expression is negative on this interval. Since \(\omega'\le6/5\), extension of its integral to \([0,\pi/2]\) gives
\[
\begin{aligned}
\int_{\varepsilon}^{\theta_m}
\log|1-\rho e^{i\theta}|\,d\omega
&\ge\frac65\int_0^{\pi/2}
\log\frac{2\sqrt\rho\,\theta}{\pi}\,d\theta\\
&=\frac65\frac\pi2
\left(\frac12\log\rho-1\right)>-2
\end{aligned}
\tag{27}
\]
for the certified \(\rho\). The bound even holds uniformly for \(\rho\ge99/100\), using \(\log\rho\ge-(1-\rho)/\rho\).

It follows from (26)–(27) that
\[
\int2\log|\mathcal A-j(t)|\,d\nu
\ge-4N_*+2N[-\log p+\log(1-\beta_T)].
\]
Define
\[
\mathcal B=
-2\log p+2\log(1-\beta_T)-2\log v+
4\log(1-v)-16\log2-\log32.
\]
The new scalar record proves \(\mathcal B<0\). Equations (16) and (25) therefore give the full real-interval margin
\[
\boxed{
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+\bar N(\mathcal B-4)
>0.01796304394.
}
\tag{28}
\]
This estimate stays finite as the radial offset approaches one. It removes the artificial loss from taking the smallest root distance along the entire arc.

The other scalar condition is verified directly:
\[
\mu(v)-
\left(\frac18+3\bar N\right)
\left[1-\frac{4vK(1-v)^2}{\pi^2}\right]
>0.10947665884.
\tag{29}
\]
No mixed-real \(P>0\) condition is imposed.

## Certified parameter and finite approximation

The fixed parameters are
\[
\boxed{
v=\frac{179433}{200000},\qquad
m=\frac{7789}{25000},\qquad
\rho=\frac{999999}{1000000},\qquad
\varepsilon=\frac1{10^{20}}.
}
\tag{30}
\]
In particular,
\[
\bar\delta=\frac{6}{5\cdot10^{20}},\qquad
n(m)=0.08929832331805013655\ldots,
\]
\[
\bar Q<0.013750750808653,\qquad
\bar N<0.001227918991577.
\]
The small cut is a fixed mathematical parameter. The argument uses the existence of sufficiently fine finite rational approximations, rather than a displayed finite quadrature at this width.

The positive-series bounds give the support estimates
\[
J>8928,\qquad |\mathcal A|<22497<22800,\qquad
B>2.1731\times10^{-16}>0.
\tag{31}
\]
For the last estimate, use
\[
|\operatorname{Im}j(pe^{i\theta})|
\ge\frac{\sin\theta}{p}
\left[1-\sum_{n\ge1}nc_np^{n+1}\right]
\ge\frac{\sin\varepsilon}{p}(1-\beta_T).
\]
Here \(|\sin n\theta|\le n\sin\theta\) and \(\theta_m<\pi/2\). Thus the retained support lies in a fixed compact shape rectangle with strictly positive width, despite its small lower bound.

The record verifies all required interfaces:

| Interface | Certified bound |
| --- | --- |
| Reflected coefficient | \(\mu(v)<0.116317554218065<0.11631756\) |
| Full primary net angular cost | \(G_\nu-48N<1.998915874\) |
| Full vacuum raw angular cost | \(G_\nu<1.646235158\) |
| Entire negative-vacuum phase gap | \(>0.01796304394\) |
| Scalar negative-primary margin | \(>0.10947665884\) |
| HMR mixing parameter | \(<0.011023961<1/85\) |

These inequalities are strict. The positive-measure approximation theorem in [upper-measure.md](upper-measure.md) therefore gives finite positive rational atomic measures preserving both angular margins. The real phases and the simple vacuum saddle persist. The existing three-scale endpoint construction and integer ceiling powers complete the exclusion theorem. Taking the approximation limit proves (1); it does not assert that a specified finite atomic multiplier reaches the limiting coefficient exactly.

## Computation and remaining limitation

The producer uses 256-bit Arb complete elliptic integrals, including the exact finite-\(\rho\) third-kind expression (14), and rational geometric tail sums. It uses no angular grid, shape quadrature, or old certificate execution. Its successful computation took approximately \(0.0014\) seconds.

A single preceding new instance at \(v=0.897175\) is retained in [half-angle-probe.json](half-angle-probe.json), with status `FAIL_NEW_INSTANCE`. Its primary net majorant was \(2.0012454211\), while its vacuum and real-phase conditions passed. The final instance makes one conservative change to \(v\); no parameter scan was performed. The failed record identifies its parameters and producer hash and is not a certificate for (1).

The half-angle equilibrium has now crossed from the ideal model into the full modular theorem. Its vacuum conditions have substantial slack. The remaining difference from the matched ideal value is concentrated in the complete modular primary and stationary corrections and the chosen strict primary margin. The ideal matched dual still does not certify the optimum of the full modular method, and neither result determines the sharp spectral constant.
