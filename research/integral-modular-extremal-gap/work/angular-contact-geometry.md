# A positive arc measure from angular contact geometry

Date: 2026-10-20. Status: the analytic construction and its new directed scalar certificate are complete. Retaining the published HMR positive-kernel premise used by the preceding upper-bound work, they give \(\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(8967/10000)<0.11638061\). The proof uses a positive continuous shape measure whose primary angular inequality follows from a logarithmic equilibrium condition. It includes an explicit removal of the real-axis endpoint, a full modular correction, a vacuum angular bound, and a global negative-vacuum bound. The finite atomic approximation is the upper-semicontinuous approximation already proved in [upper-measure.md](upper-measure.md); the removal of the mixed-real condition uses [real-phase-relaxation.md](real-phase-relaxation.md). No optimality claim or matching spectrum is asserted.

## Coordinate and normalization

Fix a vacuum parameter \(v>1/2\), and put

\[
r=\exp\!\left[-\pi\frac{K(v)}{K(1-v)}\right],
\qquad t=r^2,\qquad
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\]

\[
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{1}
\]

The coordinate \(t\) is the reflected primary nome squared. Write the modular invariant as

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,
\qquad c_n>0.
\]

Choose \(a>1\) and \(0<\rho<1\), and let \(p=\rho t\). The root curve is

\[
A(\theta)=j(pe^{i\theta}),\qquad
0\le\theta\le\theta_a:=2\arcsin(a^{-1/2}).
\tag{2}
\]

The shape associated with this root is \((J,B)=(\operatorname{Re}A,|\operatorname{Im}A|)\). The conjugate root is included automatically in the shape polynomial. The positive probability measure on the upper half of the root circle has density

\[
d\omega_a(\theta)
=\frac{2a}{\pi}\cos(\theta/2)
\sqrt{a^{-1}-\sin^2(\theta/2)}\,d\theta,
\qquad 0\le\theta\le\theta_a.
\tag{3}
\]

Its even extension to the whole circle has total mass two. Equivalently, the root measure of a shape measure of mass \(N_*\) is

\[
d\sigma(\theta)
=\frac{2aN_*}{\pi}\cos(\theta/2)
\sqrt{a^{-1}-\sin^2(\theta/2)}\,d\theta,
\qquad |\theta|\le\theta_a.
\tag{4}
\]

Thus \(\sigma\) has mass \(2N_*\). Set \(\lambda=aN_*\). The notation \(N_*\) is a strength prefactor before an endpoint is removed; the actual shape mass after removal will be denoted \(N\).

## Exact equilibrium majorant

Let \(U\) be the logarithmic potential of (4) on the unit circle. Direct substitution \(s=\sin(\theta/2)\) reduces the density to a semicircle. Its logarithmic equilibrium identity is

\[
U(\phi)-U(0)=\lambda(1-\cos\phi)
\qquad (|\phi|\le\theta_a),
\]

\[
U(\phi)-U(0)\le\lambda(1-\cos\phi)
\qquad (-\pi\le\phi\le\pi).
\tag{5}
\]

For an explicit verification, the Herglotz transform of the root measure is

\[
\mathcal C_\sigma(z)
=\int\frac{e^{i\theta}+z}{e^{i\theta}-z}\,d\sigma(\theta)
=\lambda\frac{1+z}{z}
\left[\sqrt{(1-z)^2+\frac{4z}{a}}-(1-z)\right],
\qquad |z|<1.
\]

The square root is the analytic branch taking value one at zero; the apparent factor \(1/z\) is removable. The formula follows from the semicircle Cauchy integral after the substitution above. On the support, its boundary imaginary part is \(2\lambda\sin\phi\), so \(U'(\phi)=\lambda\sin\phi\). Outside the support, the same branch gives the derivative below. In particular, the deficit

\[
D(\phi)=U(0)+\lambda(1-\cos\phi)-U(\phi)
\]

is even, vanishes on the support, and is increasing on \([0,\pi]\). Outside the support its derivative is

\[
D'(\phi)=2\lambda\cos(\phi/2)
\sqrt{\sin^2(\phi/2)-a^{-1}}\ge0.
\tag{6}
\]

Let \(P_s\) denote circular Poisson convolution. Convolution preserves the class of even functions increasing on \([0,\pi]\). Consequently \(P_sD\) has its minimum at zero. This gives the useful normalized version of (5),

\[
P_sU(\phi)-P_sU(0)
\le \lambda s(1-\cos\phi),
\qquad 0\le s\le1.
\tag{7}
\]

Subtracting the value at zero is essential here; convolving only the unnormalized inequality (5) would leave an error which cannot be divided by the angular denominator.

For a general nome radius \(R>0\), the logarithmic potential of roots on \(|q|=p\), after subtracting its value at positive real \(R\), is \(P_sU(\phi)-P_sU(0)\), with

\[
s=\min(R/p,p/R).
\]

The radial logarithm for \(R>p\) cancels in this angular difference. In the angular normalization of the upper-bound problem, \(R=r'^2\) and \(\phi=2\vartheta\). Since

\[
\frac{1-\cos(2\vartheta)}{1-\cos\vartheta}\le4,
\]

the cusp model obeys

\[
G_{\rm cusp}(r',\cos\vartheta)
\le 4\lambda\frac{(1+r')^2}{r'}
\min(r'^2/p,p/r'^2)
\le \frac{4\lambda}{A_0},
\qquad
A_0=\frac{\sqrt p}{(1+\sqrt p)^2}.
\tag{8}
\]

The last maximum occurs at \(r'=\sqrt p\). Thus this is a whole-radius and whole-angle statement, rather than a local curvature test.

## Endpoint removal and stationary strength

Remove \(0\le\theta<\varepsilon\) from (3), for a fixed \(\varepsilon>0\). Let

\[
\delta_\varepsilon=\omega_a([0,\varepsilon)),
\qquad
0\le\delta_\varepsilon\le \frac{2\sqrt a}{\pi}\varepsilon.
\tag{9}
\]

The retained measure is

\[
\nu=N_*(A_\#(\omega_a|_{[\varepsilon,\theta_a]})),
\qquad N=N_*(1-\delta_\varepsilon).
\tag{10}
\]

Its support has a positive minimum width \(B\). For the parameters below, the modular map is univalent on the relevant small nome disk, so its only real root on the original upper arc is the removed endpoint.

The removed even density is decreasing on \([0,\varepsilon]\). For each radius, its logarithmic potential is increasing in the angular distance from zero. This follows by convolving that decreasing density with the even increasing logarithmic kernel; equivalently, apply the layer-cake formula to the two symmetric decreasing functions obtained after reversing the sign of the kernel and adding a constant. Its angular increment is therefore nonnegative. Removing it can only decrease the cusp angular increment. In particular, (8) remains valid with the original \(\lambda=aN_*\), even though the actual mass is now \(N\).

The exact stationary strength is determined linearly. Put \(u=j(t)\), and define

\[
H_t(z)=\frac{1+z}{1-z}
+\frac{2tj'(t)}{j(tz)-j(t)}.
\tag{11}
\]

The apparent singularities are removable in the small disk. The shape reward \(f_v\) from [upper-measure.md](upper-measure.md) satisfies

\[
\kappa f_v(A(\theta))
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa.
\tag{12}
\]

The elementary semicircle integral gives

\[
i_\rho:=
\int(P_\rho-1)\,d\omega_a
=\frac{a(1+\rho)}{2\rho}
\left[\sqrt{(1-\rho)^2+\frac{4\rho}{a}}-(1-\rho)\right]-1.
\tag{13}
\]

For example, as \(\rho\uparrow1\), this tends to \(2\sqrt a-1\). This is a one-sided Poisson limit; it is not the pointwise reward integral obtained by setting \(\rho=1\) before integration.

For \(0<t\le1/20000\), the positive \(j\)-coefficient bounds used below give

\[
|H_t(z)-1|\le22t,\qquad |z|\le1.
\tag{14}
\]

At \(\rho=999/1000\), equation (12) also gives the convenient uniform bound

\[
\kappa f_v(A(\theta))<2000
\tag{15}
\]

when \(\kappa>4/5\). For \(a=321/100\), equation (9) gives \(\delta_\varepsilon<(6/5)\varepsilon\). Define

\[
\bar\delta=\frac65\varepsilon,\qquad
d_*=i_\rho-\kappa-22t-2000\bar\delta.
\tag{16}
\]

If \(b>0\) and \(d_*>0\), the exact integral

\[
d_{\rm exact}
=\int_{[\varepsilon,\theta_a]}\kappa f_v(A(\theta))\,d\omega_a(\theta)
\]

is positive and at least \(d_*\). Choose

\[
N_*=\frac{\kappa b}{d_{\rm exact}},
\qquad
N_*\le\bar N:=\frac{\kappa b}{d_*}.
\tag{17}
\]

This is an exact positive measure satisfying the vacuum stationarity equation. Neither \(d_{\rm exact}\) nor the measure needs numerical quadrature to obtain its upper strength bound.

## Primary modular correction

For two small nomes \(q,w\), define

\[
F(q,w)=1-qw\sum_{n\ge1}c_n
\sum_{k=0}^{n-1}q^kw^{n-1-k}.
\tag{18}
\]

Then

\[
j(q)-j(w)=\frac{w-q}{qw}F(q,w).
\]

Writing \(D(q)=q\prod_{m\ge1}(1-q^m)^{24}\), the exact shape polynomial factors as

\[
W_{A(\theta)}(q)
=\left(\frac{D(q)}q\right)^2
(1-q/w)(1-q/\bar w)F(q,w)F(q,\bar w),
\quad w=pe^{i\theta}.
\tag{19}
\]

Thus (8) differs from the full modular logarithm only by analytic, nonvanishing factors.

Here are explicit sufficient coefficient estimates. The first coefficients are

\[
c_1=196884,\quad c_2=21493760,\quad
c_3=864299970,\quad c_4=20245856256.
\tag{20}
\]

Cauchy's bound on the circle \(|q|=1/100\), using \(|qj(q)|<100\) as justified below, gives \(c_n\le100\cdot100^{n+1}\). Let \(S=1/16384\), \(T=1/20000\), and define

\[
B_d(S,T)=
\sum_{n\ge1}c_n TS
\sum_{k=0}^{n-1}(k+1)^dS^kT^{n-1-k},
\qquad d=0,1,2.
\tag{21}
\]

Using (20) for the first four coefficients and the Cauchy bound for the rest gives

\[
B_0,B_1,B_2<1/1000,
\quad
\sum_{n\ge1}n\sigma_1(n)S^n<1/16000,
\]

\[
\frac{B_2}{1-B_0}+\frac{B_1^2}{(1-B_0)^2}<1/990.
\tag{22}
\]

All are rational inequalities, using the general tail formula displayed after (31) with \(R=S\) and \(P=T\). On the diagonal, define
\[
b(T)=\sum_{n\ge1}nc_nT^{n+1}.
\]
The same coefficients give
\[
b(T)<1/1000,\qquad
\frac{\sum_{n\ge1}n(n+1)c_nT^{n+1}}{1-b(T)}<22T.
\]
The last quotient is the positive absolute majorant for \(H_T-1\); after division by \(T\), this majorant is increasing. This proves (14) for every \(0<t\le T\).

For an analytic series with real coefficients, use
\[
1-\cos(2n\vartheta)\le4n^2(1-\cos\vartheta).
\]
The discriminant and map corrections in (19) are therefore at most
\[
N\left(\frac{192\cdot131}{16000}
+\frac{8\cdot131}{990}\right)<3N
\tag{23}
\]
on the full domain \(0<r'\le1/128\). Although \((1+r')^2/r'\) is unbounded at zero, its product with each positive power \(r'^{2n}\), \(n\ge1\), is increasing. Thus its value at \(1/128\), which is less than \(131\), is the appropriate endpoint in (23).

Combining (8), (10), and (23),

\[
G_\nu-48N
\le N_*\left[\frac{4a}{A_0}
-45(1-\delta_\varepsilon)\right]
\le \bar N\left[\frac{4a}{A_0}
-45(1-\bar\delta)\right].
\tag{24}
\]

The last inequality is used when its bracket is positive. A scalar upper bound strictly below two certifies the entire primary angular domain.

## Vacuum angular estimate

At the vacuum nome write \(\tau=x+iy\), where

\[
y=\frac{K(1-v)}{K(v)},\qquad
0\le x\le\frac12.
\]

The angular variable is \(\vartheta=\pi x\). Real coefficients and reflection reduce the full angular domain to this interval when bounding positive angular increments. Under the modular transformation \(S\),

\[
Q=e^{-2\pi i/\tau},\qquad
W(q)=\tau^{-24}W(Q).
\tag{25}
\]

At \(x=0\), \(Q=t\). Put

\[
L=\log\frac{|Q|}{t}
=\frac{2\pi x^2}{y(x^2+y^2)},
\qquad
\psi=\arg Q=-\frac{2\pi x}{x^2+y^2},
\qquad
s=\frac p{|Q|}=\rho e^{-L}.
\tag{26}
\]

In particular, \(|Q|\ge t>p\). The equilibrium deficit satisfies

\[
P_sD(\psi)\ge P_sD(0)\ge P_\rho D(0).
\]

The first inequality uses angular monotonicity; the second follows from the Poisson semigroup and the fact that \(P_\rho D\) has its minimum at zero. Consequently,

\[
P_sU(\psi)-P_\rho U(0)
\le\lambda(\rho-s\cos\psi)
\le\lambda\left(L+\frac{\psi^2}{2}\right).
\tag{27}
\]

The full untruncated cusp contribution to the vacuum logarithmic increment is therefore bounded by

\[
2N_*L-12N_*\log(1+x^2/y^2)
+\lambda\left(L+\frac{\psi^2}{2}\right).
\tag{28}
\]

The negative term can be dropped for the coarse bound below.

For the retained measure, the modular weight contributes exactly \(-12N\log(1+x^2/y^2)\), which is still nonpositive and is dropped directly. Its exterior radial term is \(2NL\le2N_*L\). Thus only the Poisson-potential part of the removed interval needs the following correction; no negative modular-weight contribution of the removed measure is charged back.

For the removed interval, the absolute difference of its Poisson potentials is at most

\[
2N_*\bar\delta
\left[\frac{\rho L}{1-\rho}
+\frac{\rho\psi^2}{2(1-\rho)^2}\right].
\tag{29}
\]

Indeed, the radial derivative of \(\log|1-se^{i\theta}|\) is at most \(1/(1-\rho)\), while the even angular series has second-derivative majorant \(\sum_{n\ge1}n\rho^n=\rho/(1-\rho)^2\). These estimates are uniform in the removed root angle.

Here the larger nome \(Q\) uses the same coefficient bound as the primary certificate. On \(|q|=1/100\), write \(q_c=1/100\). The elementary Lambert-series and product estimates give
\[
|E_4(q)|
\le1+\frac{240q_c(1+4q_c+q_c^2)}{(1-q_c)^5}<4,
\qquad
|D(q)/q|\ge1-\frac{24q_c}{1-q_c}>\frac7{10}.
\]
Thus \(|qj(q)|<100\), and Cauchy's estimate gives
\[
c_n\le100\cdot100^{n+1}.
\tag{30}
\]

Set \(R=1/400\) and \(P=1/20000\). For
\[
B_d=\sum_{n\ge1}c_nPR
\sum_{k=0}^{n-1}(k+1)^dR^kP^{n-1-k},
\qquad d=0,1,2,
\]
the exact first four terms and (30) imply
\[
B_0<\frac1{25},\qquad
B_1<\frac1{20},\qquad
B_2<\frac9{100}.
\tag{31}
\]
For reproducibility, the remaining tail is bounded by
\[
\frac{10000P}{1-P/R}
\left[S_d(100R)-\sum_{n=1}^4n^d(100R)^n\right],
\]
where \(S_0(z)=z/(1-z)\), \(S_1(z)=z/(1-z)^2\), and \(S_2(z)=z(1+z)/(1-z)^3\). The resulting upper endpoints are respectively less than \(0.032856\), \(0.043936\), and \(0.077576\).

Define
\[
\ell_1=\frac{1/20}{1-1/25}=\frac5{96},
\qquad
\ell_2=\frac{9/100}{1-1/25}
+\frac{(1/20)^2}{(1-1/25)^2}.
\tag{32}
\]

The integrated map correction between \(Q\) and \(t\) is at most
\[
2N_*\left(L\ell_1+\frac{\psi^2}{2}\ell_2\right).
\tag{33}
\]
To see this, write the real-coefficient average of \(\log F\) as a power series. The radial difference in its \(n\)-th term is bounded by \(n|Q|^nL\), and its angular difference by \(n^2|Q|^n\psi^2/2\). Equations (31)–(32) bound the corresponding two coefficient sums.

The discriminant correction has a helpful sign in its radial term and is at most
\[
24N_*\psi^2
\sum_{n\ge1}n\sigma_1(n)R^n
\le24N_*\psi^2\frac{R(1+4R+R^2)}{(1-R)^4}.
\tag{34}
\]

Suppose \(31/50\le y\le16/25\). Then \(|Q|<1/400\) on the whole interval \(0\le x\le1/2\), and the vacuum normalization obeys \((1+r_v)^2/r_v<10\). Also
\[
1-\cos(\pi x)\ge4x^2,\quad
L\le\frac{2\pi x^2}{y^3},\quad
\psi^2\le\frac{4\pi^2x^2}{y^4}.
\]
Therefore the following rational expression, with \(y_0=31/50\), \(\Pi=22/7\), and \(R=1/400\), bounds the entire vacuum angular kernel:

\[
\begin{aligned}
\mathcal V(\bar N)
=\frac52\Bigg\{&
\frac{4\Pi\bar N}{y_0^3}
+a\bar N\left(\frac{2\Pi}{y_0^3}
+\frac{2\Pi^2}{y_0^4}\right)\\
&+24\bar N\left(\frac{2\Pi}{y_0^2}\right)^2
\frac{R(1+4R+R^2)}{(1-R)^4}\\
&+2\bar N\left(\frac{2\Pi}{y_0^3}\ell_1
+\frac{2\Pi^2}{y_0^4}\ell_2\right)\\
&+2\bar N\bar\delta\left(
\frac{2\Pi}{y_0^3}\frac{\rho}{1-\rho}
+\frac{2\Pi^2}{y_0^4}\frac{\rho}{(1-\rho)^2}
\right)\Bigg\}.
\end{aligned}
\tag{35}
\]

For \(\rho=999/1000\), \(a=321/100\), \(\varepsilon=10^{-8}\), and \(\bar N\le1063/10^6\), direct rational arithmetic gives \(\mathcal V(\bar N)<1.64\). This controls \(G_\nu\) itself; subtracting \(48N\) only improves it.

The proof first applies at the exact vacuum radius. Because the endpoint was removed, the support is compact with \(B>0\). The strict uniform angular margin extends to some closed vacuum nome interval around that radius by joint upper semicontinuity and angular compactness. Equivalently, one can retain \(p<t_y\) in a sufficiently narrow explicit interval. The coarse condition \(31/50\le y\le16/25\) alone is not a claim that \(p<t_y\) throughout that whole coarse interval.

## Negative real-vacuum estimate

The following elementary estimate avoids any real grid. Suppose all roots obey
\[
J\ge0,\qquad |A|\le A_{\max},\qquad
|A-j_v|\ge d_{\min}.
\]
For \(s=z(1-z)\), let
\[
H_A(s)=\left|(1-s)^3-\frac{As^2}{256}\right|^2.
\]
The endpoint maximum property established in [upper-relaxed-interface.md](upper-relaxed-interface.md) gives
\[
H_A(s)\le\max\{H_A(0),H_A(1/4)\}
\le M_H:=
\max\!\left\{1,\frac{729}{4096}
+\left(\frac{A_{\max}}{4096}\right)^2\right\}.
\tag{36}
\]
The last step uses \(J\ge0\) to discard the negative cross term.

Let
\[
g(z)=\log(16/z)-\pi K(1-z)/K(z),
\qquad
p_0(z)=-\frac1{12}\log(1-z)-\frac16g(z).
\]
The zero-mass negative-vacuum phase \(p_0\) is increasing, since
\[
p_0'(z)=
\frac{2-z-\pi^2/[2K(z)^2]}{12z(1-z)}\ge0.
\]
The last inequality follows from Jensen's bound \(K(z)\ge\pi/[2\sqrt{1-z/2}]\). Also
\[
H_A(s_v)=\frac{s_v^4}{65536}|A-j_v|^2.
\]
Combining these identities with the exact regularized negative-vacuum phase gives, uniformly for \(0\le z\le v\),
\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+
N\left[
2\log d_{\min}-2\log v+4\log(1-v)
-16\log2-\log M_H
\right].
\tag{37}
\]
When the bracket is negative, replace \(N\) by its upper bound.

For the proposed arc, \(\theta_a<\pi/2\), so the leading term \(p^{-1}e^{-i\theta}\), together with the coefficient bound \(\sum c_np^n<56\), gives \(J>0\). If
\[
\frac1{22000}<p<t<\frac1{20000},
\tag{38}
\]
then \(|A|<1/p+800<22800\), and (36) gives \(M_H<32\). The factorization (18) and \(b(T)<1/1000\), \(T=1/20000\), give
\[
|A-j(t)|
\ge\frac{t-p}{tp}(1-1/1000)
=\frac{(1-\rho)(1-1/1000)}{\rho t}>20
\tag{39}
\]
at \(\rho=999/1000\). Thus (37) is certified using only \(d_{\min}=20\), \(M_H=32\), and the scalar strength bound.

## Certified scalar instance and finite transfer

The parameter set is
\[
v=\frac{8967}{10000},\qquad
a=\frac{321}{100},\qquad
\rho=\frac{999}{1000},\qquad
\varepsilon=10^{-8}.
\tag{40}
\]
The required scalar checks are:

* \(b>0\), \(\kappa>4/5\), \(d_*>0\), and \(\bar N<1063/10^6\), using (1), (13), and (16)–(17).
* Equation (38), \(31/50< K(1-v)/K(v)<16/25\), and the accepted HMR mixing range \(G_0(v)<1/85\).
* The upper endpoint in (24) is less than \(1.99\).
* The lower endpoint in (37), with \(N=\bar N,d_{\min}=20,M_H=32\), is positive.
* The elliptic ratio \(\mu(v)=[1+K(1-v)^2/K(v)^2]/12\) is less than the desired stated rational coefficient.

The new [scalar producer](angular-contact-arc-scalar.py) and [executed certificate](angular-contact-arc-scalar.json) check these conditions with 256-bit Arb arithmetic, 24-step AGM bounds, and exact rational positive-series majorants. The record has status `PASS`, uses no shape quadrature or angular grid, and executes no earlier certificate. Its bounds include
\[
\mu(v)<0.116380601262841430321786865059682
<\frac{11638061}{10^8},
\]
\[
N_*\le\bar N<0.001062517687572<0.001063.
\]

| Interface | Certified bound |
| --- | --- |
| Full primary net angular cost \(G_\nu-48N\) | \(<1.983569955<1.99\) |
| Full vacuum raw angular cost \(G_\nu\) | \(<1.633515530<1.64\) |
| Complete negative-vacuum gap | \(>0.00873354735>0.008\) |
| Scalar negative-primary margin | \(>0.10953412160>0.1\) |
| HMR mixing parameter \(G_0(v)\) | \(<0.011066117<1/85\) |
| Minimum support real part \(J\) | \(>8860\) |
| Maximum root modulus | \(<22312<22800\) |
| Minimum distance to \(j_v\) | \(>21.54>20\) |

The scalar negative-primary margin in the table is
\[
\mu(v)-\left(\frac18+3\cdot\frac{1063}{10^6}\right)
\left[1-\frac{4vK(1-v)^2}{\pi^2}\right],
\]
so the certificate verifies the relaxed criterion directly, in addition to the simpler sufficient mass bound \(N<1/72\).

Equations (10), (17), (24), (35), and (37) therefore supply a strict positive measure satisfying the enlarged no-\(P\) sufficient theorem. Both contour inequalities have strict margins, and the vacuum stationary root is simple by the usual angular curvature argument.

The measure now lies on a compact shape rectangle with \(B_->0\). The angular approximation lemma in [upper-measure.md](upper-measure.md) says that every sufficiently fine sequence of positive rational atomic measures converging weakly to it inherits the strict full angular margins. It applies despite logarithmic negative infinities at complex zeros, by upper semicontinuous Portmanteau on the compact product of shape and angular variables. The real phases and stationary equation are continuous under this approximation; the simple nearby root and its limiting coefficient persist. This gives finite rational multipliers, integer ceiling powers, and the existing three-scale exclusion argument. It does not require a particular low-order quadrature to be feasible.

Consequently, retaining the same HMR positive-kernel premise,
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(8967/10000)<0.11638061.}
\tag{41}
\]
The limiting statement follows from successively fine finite rational approximations and successively close finite scales. It is not an assertion that a displayed finite atomic multiplier excludes at exactly the limiting coefficient.

This distinction matters numerically: a sparse quadrature can leave large angular peaks between nearby roots even when the continuous potential has a strict upper bound. Such a failed finite quadrature does not invalidate (5)–(35), nor does it supply the finite approximation needed for a direct finite numerical certificate. The present route instead proves the existence of sufficiently fine finite approximations from the strict continuous inequalities.
