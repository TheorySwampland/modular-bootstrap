# Complete theta vacuum and real-phase budget

Date: 2026-10-22. Status: uniform analytic sufficient bounds for the complete-background contact measure, including the full vacuum angular contour, the entire negative-vacuum interval, the negative-primary scalar condition, and HMR mixing. These bounds supply the physical interfaces for a fixed new directed instance; they do not independently establish its stationary strength or primary budget.

The [entry](../ENTRY.md) was reread in full. No numerical producer, parameter scan, or earlier certificate was executed. The positive equilibrium and its complete root feedback are from [complete-theta-contact.md](complete-theta-contact.md); its radius and cut conditions are supplied by [complete-theta-radius.md](complete-theta-radius.md) and [complete-theta-displacement.md](complete-theta-displacement.md).

## Parameter and mass convention

Let the vacuum parameter be \(v\), and put

\[
y=\frac{K(1-v)}{K(v)},\qquad
t=e^{-2\pi/y},\qquad p=\rho t,\qquad a=\sqrt p.
\tag{1}
\]

Solve the complete-background equilibrium at the actual root radius \(p\), then remove the fixed positive central arc \(|\theta|<\varepsilon\). If its unit positive-half mass before cutting is \(n\), the strength is \(Q\), and the removed fraction is \(\delta\), write

\[
N_0=Qn,\qquad N=N_0(1-\delta),\qquad
0\le\delta\le\bar\delta.
\tag{2}
\]

Here \(N_0\) is the uncut shape mass and \(N\) is the retained physical shape mass; the corresponding full even root measures have twice these masses. All upper mass budgets below use \(N_0\le\overline N\), so they also bound \(N\).

The following box is sufficient:

\[
\frac{897}{1000}\le v\le\frac{449}{500},\qquad
\frac{67}{10000}\le\sqrt t\le\frac{69}{10000},\qquad
\frac{61}{200}\le m\le\frac{63}{200},
\]

\[
\frac{629}{1000}\le y\le\frac{16}{25},\qquad
\frac{999}{1000}\le\rho<1,\qquad
Q\le\frac{21}{10},\qquad N_0\le\frac1{800},
\]

\[
\bar\delta\le\frac3{250}(1-\rho)^2.
\tag{3}
\]

For the real-phase bound, require that the normalized retained positive-half angular density be at most \(6/5\). If \(D\) bounds the uncut normalized density, checking \(D/(1-\bar\delta)<6/5\) suffices. This distinguishes the two normalizations explicitly.

Use \(T=1/20000\) and the accepted diagonal coefficient bound

\[
\beta_T:=\sum_{n\ge1}n c_nT^{n+1}<\frac1{1000},
\qquad
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n.
\tag{4}
\]

A new producer may retain its sharper actual constants. The estimates below deliberately leave substantial slack.

## Complete field estimate

On the folded interval \(-\pi\le\phi\le\pi\), periodically continued for Poisson convolution, define

\[
\mathcal B_a(\phi)=
\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log\frac{1+a^j}{|1+a^je^{ij\phi/2}|},
\qquad C(\phi)=1-\cos(\phi/2).
\tag{5}
\]

Every factor retains its actual angle \(j\phi/2\). Set

\[
\Lambda(a)=\sum_{j\ {\rm odd}}
\frac{j^2a^j}{(1-a^j)^2}.
\tag{6}
\]

The elementary odd geometric sum gives

\[
\Lambda(a)
\le\frac a{(1-a)^2}
\frac{1+6a^2+a^4}{(1-a^2)^3}
<\frac1{140}
\qquad\left(a\le\frac{69}{10000}\right).
\tag{7}
\]

For a single factor, direct differentiation and
\(|\sin(j\phi/2)|\le j\sin(\phi/2)\) on \([0,\pi]\) show that its first derivative is bounded in absolute value by
\(j^2a^j(1-a^j)^{-2}C'(\phi)\).
Its smooth second derivative is bounded above by
\(j^2a^j/[4(1-a^j)^2]\), either by direct differentiation or its absolutely convergent Fourier series.

The periodic derivative jump at \(\phi=\pi\) of the complete sum is

\[
-S(a),\qquad
S(a)=\sum_{j\ {\rm odd}}
\frac{j(-1)^{(j-1)/2}a^j}{1+a^{2j}}>0,
\tag{8}
\]

by the positive total cut charge proved in [complete-theta-radius.md](complete-theta-radius.md). Thus the seam contributes a negative distribution. In particular,

\[
\mathcal B_a'\le\Lambda(a)C',\qquad
\mathcal B_a''\le\frac{\Lambda(a)}4
\quad\hbox{as a periodic distribution}.
\tag{9}
\]

Let \(P_s\) be normalized circular Poisson convolution. Positivity of convolution gives

\[
P_s\mathcal B_a(\psi)-P_s\mathcal B_a(0)
\le\frac{\Lambda(a)}8\psi^2.
\tag{10}
\]

For the radial part, the symmetric Poisson interval probability
\(F_s(\phi)=\int_{-\phi}^{\phi}P_s(\theta)\,d\theta/(2\pi)\)
has \(\partial_sF_s\ge0\). Integration by parts and the first inequality of (9) imply

\[
-s\partial_sP_s\mathcal B_a(0)
\le\Lambda(a)[-s\partial_sP_sC(0)]
\le\frac{\Lambda(a)}\pi.
\tag{11}
\]

The last bound is the exact half-angle identity from [half-angle-vacuum.md](half-angle-vacuum.md). No sign of an individual higher odd factor's seam charge is assumed.

For \(s=\rho e^{-L}\le\rho\), (10)–(11) give the complete field estimate

\[
\boxed{
P_s\mathcal B_a(\psi)-P_\rho\mathcal B_a(0)
\le\Lambda(a)\left(\frac L\pi+\frac{\psi^2}{8}\right).
}
\tag{12}
\]

It also holds for an unfolded angle \(\psi\), using its folded representative on the left and the larger absolute angle on the right.

## Signed equilibrium feedback

The external field for the equilibrium solved at \(p\) is

\[
V_f(\phi)=Q\left[
\mathcal B_a(\phi)-\sum_{k\ge1}a_k p^k(1-\cos k\phi)
\right],
\qquad
a_k=2\sum_{l\ge1}b_{kl}p^lM_l(f),
\tag{13}
\]

where \(-\log F(q,w)=\sum b_{kl}q^kw^l\) and \(|M_l(f)|\le n\).
The contact theorem proves that the equilibrium deficit is even and increases outside the central arc. The Poisson deficit comparison therefore gives

\[
P_sU_f(\psi)-P_\rho U_f(0)
\le P_sV_f(\psi)-P_\rho V_f(0).
\tag{14}
\]

Use
\(1-e^{-kL}\le kL\) and \(1-\cos k\psi\le k^2\psi^2/2\).
Without imposing a sign on any cosine moment, the feedback contribution is bounded by

\[
2N_0\left[L\ell_{p,1}+\frac{\psi^2}{2}\ell_{p,2}\right],
\qquad
\ell_{p,d}=\sum_{k,l\ge1}k^d b_{kl}p^{k+l}.
\tag{15}
\]

The coarse complete-series bounds from the contact proof suffice:

\[
\ell_{p,1}<\frac1{379},\qquad
\ell_{p,2}<\frac1{379}+\frac1{379^2}.
\tag{16}
\]

Thus (12), (14), and (15) retain both the complete theta field and every analytic root-map harmonic.

## Whole vacuum angular budget

Use the exact modular decomposition of [half-angle-vacuum.md](half-angle-vacuum.md). At \(\tau=x+iy\), \(0\le x\le1/2\), put

\[
L=\frac{2\pi x^2}{y(x^2+y^2)},\qquad
\psi=-\frac{2\pi x}{x^2+y^2},\qquad
s=\rho e^{-L}.
\tag{17}
\]

The negative modular-weight term is discarded with its favorable sign. Keep the exterior radial root term, the complete discriminant term, the analytic transformed root-map term, and the central-cut error. For \(R_v=1/400\), the accepted full-series constants are

\[
\ell_{v,1}=\frac5{96},\qquad
\ell_{v,2}=\frac{889}{9216},\qquad
S_3(R_v)=\frac{R_v(1+4R_v+R_v^2)}{(1-R_v)^4}<\frac{13}{5000}.
\tag{18}
\]

Write \(y_0=629/1000\), \(\Pi=22/7\). The entire raw vacuum angular kernel satisfies

\[
\begin{aligned}
G_\nu\le\frac52\Bigg\{&
\frac{4\Pi\overline N}{y_0^3}
+Q\Lambda(a)\left(\frac2{y_0^3}+\frac{\Pi^2}{2y_0^4}\right)\\
&+\overline N\left(
\frac{4\Pi}{y_0^3}\ell_{p,1}
+\frac{4\Pi^2}{y_0^4}\ell_{p,2}\right)
+24\overline N\left(\frac{2\Pi}{y_0^2}\right)^2S_3(R_v)\\
&+2\overline N\left(
\frac{2\Pi}{y_0^3}\ell_{v,1}
+\frac{2\Pi^2}{y_0^4}\ell_{v,2}\right)\\
&+2\overline N\bar\delta\left(
\frac{2\Pi}{y_0^3}\frac\rho{1-\rho}
+\frac{2\Pi^2}{y_0^4}\frac\rho{(1-\rho)^2}\right)
\Bigg\}.
\end{aligned}
\tag{19}
\]

The height box in (3) guarantees the complete transformed contour has \(|q^\sharp|<1/400\), and the angular-denominator loss is at most \(5/2\), exactly as in the accepted vacuum decomposition. The dependence \(p=\rho t\) holds at the exact vacuum saddle.

The six contributions inside braces admit the following rational caps:

| Contribution | Upper bound |
| --- | --- |
| Exterior radial root term | \(8/125\) |
| Complete theta field | \(597/1000\) |
| Signed equilibrium feedback | \(1/800\) |
| Discriminant | \(1/50\) |
| Transformed analytic root map | \(17/500\) |
| Central cut | \(1/250\) |

For the new field cap, \(Q\Lambda<3/200\). Using
\(y_0^3>31/125\) and \(y_0^4>39/250\) gives

\[
\frac3{200}\left(\frac{250}{31}+\frac{60500}{1911}\right)
<\frac{597}{1000}.
\]

For the feedback cap, \(4\Pi/y_0^3<51\), \(4\Pi^2/y_0^4<254\), and
\(51/379+254\cdot380/379^2<1\); multiply by \(\overline N\le1/800\).
The other four caps are the same rational inequalities in the accepted vacuum lemma, with the mass and cut hypotheses (3).

Consequently

\[
\boxed{
G_\nu<\frac52\left(
\frac8{125}+\frac{597}{1000}+\frac1{800}
+\frac1{50}+\frac{17}{500}+\frac1{250}\right)
=\frac{2881}{1600}<\frac{181}{100}<2.
}
\tag{20}
\]

This is the raw kernel, before any favorable mass rebate. It controls the full vacuum angle. After the fixed positive cut, its strict margin extends to a narrow closed vacuum interval preserving \(p<t_y\); the coarse height box itself is not asserted to preserve that inequality throughout the box.

## Support and real envelope

From (3),

\[
\frac1{22500}<p<t<T,\qquad
\sum_{n\ge1}c_np^n\le\frac{\beta_T}{T}<20.
\tag{21}
\]

The retained arc has \(\varepsilon\le\theta\le\theta_m=2\arcsin\sqrt m<\pi/2\). For \(\mathcal A=j(pe^{i\theta})\),

\[
\operatorname{Re}\mathcal A
\ge\frac{1-2m}{p}+744-20>8124,
\qquad
|\mathcal A|<22500+764<23300.
\tag{22}
\]

The imaginary width and vacuum separation remain strictly positive:

\[
|\operatorname{Im}\mathcal A|
\ge\frac{(1-\beta_T)\sin\varepsilon}{p}>0,
\qquad
|\mathcal A-j(t)|
\ge\frac{(1-\rho)(1-\beta_T)}p>0.
\tag{23}
\]

The accepted endpoint maximum argument gives, for all \(0\le s\le1/4\),

\[
H_{\mathcal A}(s)
:=\left|(1-s)^3-\frac{\mathcal A s^2}{256}\right|^2
\le\max\left\{1,\left(\frac{27}{64}\right)^2
+\left(\frac{23300}{4096}\right)^2\right\}<34.
\tag{24}
\]

The normalized retained density bound and
\(|1-\rho e^{i\theta}|\ge2\sqrt\rho\,\theta/\pi\)
give the averaged chord bound

\[
\int\log|1-\rho e^{i\theta}|\,d\omega(\theta)
\ge\frac65\frac\pi2\left(\frac12\log\rho-1\right)>-2.
\tag{25}
\]

Here the logarithmic lower bound is negative throughout the containing interval \([0,\pi/2]\); integrating it against the upper density bound is therefore legitimate. The final strict inequality follows from \(\rho\ge999/1000\), \(\log\rho\ge-1/999\), and \(\pi<22/7\).

Define the real-envelope coefficient

\[
\mathfrak B=-2\log p+2\log(1-\beta_T)-2\log v
+4\log(1-v)-16\log2-\log34.
\tag{26}
\]

The exact root factorization and (25) replace the small pointwise distance in (23) by its averaged logarithm. The established real-phase argument then gives

\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+N(\mathfrak B-4)
\qquad(0\le z\le v).
\tag{27}
\]

Uniformly in (3), \(-4<\mathfrak B<0\). For the lower bound,

\[
e^{\mathfrak B}
>\frac{(999/1000)^2(51/500)^4\,20000^2}
{2^{16}\cdot34}>rac1{52}>e^{-4}.
\tag{28}
\]

These are rational inequalities apart from \(e^4>52\), which already follows by summing its Taylor series through degree eight.
For the upper bound, use \(p>1/22500\), \(v>89/100\), and \(1-v<11/100\) in (26); the resulting rational upper bound for \(e^{\mathfrak B}\) is less than one.

Since \(\mathfrak B-4<0\) and \(N\le N_0\le1/800\), replacing the retained mass by its upper bound in (27) is favorable. Thus

\[
\boxed{
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
>\frac{1-v}{4}-\frac8{800}
\ge\frac{31}{2000}>0
\qquad(0\le z\le v).
}
\tag{29}
\]

A producer retaining the sharper \(|\mathcal A|<22800\) may use \(H_{\mathcal A}<32\) and replace \(\log34\) by \(\log32\). The uniform assertion (29) does not require that sharper support bound.

## Negative primary and mixing

The exact scalar condition required by the negative-primary envelope is

\[
\mu(v)-\left(\frac18+3N\right)
\left(1-\frac{4vK(1-v)^2}{\pi^2}\right)>0,
\qquad \mu(v)=\frac{1+y^2}{12}.
\tag{30}
\]

The elementary integral bounds
\(\pi/2\le K(1-v)\le\pi/(2\sqrt v)\)
show that the second factor lies in \([0,1-v]\subset[0,103/1000]\).
Using \(N\le1/800\) and \(y\ge629/1000\), the left side of (30) is therefore greater than

\[
\frac{1+(629/1000)^2}{12}
-\frac{103}{800}\frac{103}{1000}
=\frac{1236506}{12000000}>\frac1{10}.
\tag{31}
\]

Finally,

\[
G_0(v)=\frac{v(1-v)}{4[v(1-v)+2]}
\le\frac{92391}{8369564}
<\frac9{800}<\frac1{85}.
\tag{32}
\]

This is a strict mixing margin throughout the parameter box.

## Physical use

The new directed instance must verify its exact stationary normalization, positive density, the density normalization used in (25), the parameter box (3)–(4), and the strict complete primary budget after cutting. Once these hold, (20), (23), (29), (31), and (32) supply the remaining vacuum and real-phase interfaces without an angular or real grid.

The vacuum estimate retains the actual modular weight, discriminant and analytic \(j\)-factor bookkeeping. The finite physical construction continues to act on the complete vacuum combination \(F_0-2F_1+F_2\), with its factor \((1-q)^2\); no leading-vacuum replacement is made. The positive saddle, full angular damping and negative-vacuum gap are precisely the inputs used by the accepted two-channel HMR transfer. All cuts, finite positive approximations, strength scales and contours must be fixed before the large-charge limit.
