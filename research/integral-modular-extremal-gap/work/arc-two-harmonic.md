# A two-harmonic equilibrium arc

Date: 2026-10-20. Status: the analytic measure and its new directed scalar certificate establish
\[
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(8971/10000)<0.11632638,
\]
retaining the published HMR positive-kernel premise used in the preceding upper-bound work. A negative second harmonic changes the positive root density and moves the active primary angle away from zero. This improves the preceding cosine-arc bound \(0.11638061\). The construction does not require the former mixed-real \(P>0\) condition. No optimality claim or matching spectrum is asserted.

The full modular and finite-measure framework is [angular-contact-geometry.md](angular-contact-geometry.md), with the real-phase replacement from [real-phase-relaxation.md](real-phase-relaxation.md). The new [scalar producer](arc-two-harmonic-scalar.py) and [executed record](arc-two-harmonic-scalar.json) have status `PASS`. They use exact rational series majorants and 256-bit Arb arithmetic, without shape quadrature, an angular grid, or execution of an earlier certificate.

## External field and positive density

Choose \(0<c<1\), \(h>0\), and a strength \(\lambda_1>0\). Put
\[
\lambda_2=-\frac h4\lambda_1,\qquad
V(\phi)=\lambda_1(1-\cos\phi)+\lambda_2(1-\cos2\phi),
\]
\[
h_0=1-h+hc,\qquad
n=c\left(1-h+\frac32hc\right),\qquad
N_*=\lambda_1n.
\tag{1}
\]
Assume \(h_0>0\), so \(n>0\). The support is the symmetric arc
\[
|\theta|\le\theta_c:=2\arcsin\sqrt c.
\]
Its root measure is
\[
d\sigma(\theta)
=\frac{2\lambda_1}{\pi}
\left[h_0+2h\sin^2(\theta/2)\right]
\cos(\theta/2)\sqrt{c-\sin^2(\theta/2)}\,d\theta.
\tag{2}
\]
It is positive and has mass \(2N_*\). A positive shape corresponds to one root in the upper half-plane together with its conjugate; hence the positive half of (2) has shape mass \(N_*\).

There is an elementary polynomial derivation. Let \(x=\sin(\phi/2)\) and \(z=\sin(\theta/2)\). For paired roots,
\[
|e^{i\phi}-e^{i\theta}|\,
|e^{i\phi}-e^{-i\theta}|=4|x^2-z^2|.
\tag{3}
\]
Thus the circular logarithmic potential differs by a constant from the line potential of the pushforward measure
\[
d\sigma_{\rm line}(z)
=\frac{4\lambda_1}{\pi}(h_0+2hz^2)
\sqrt{c-z^2}\,dz,\qquad |z|\le\sqrt c.
\tag{4}
\]
The external field becomes the quartic polynomial
\[
V_{\rm line}(x)
=2\lambda_1\bigl[(1-h)x^2+hx^4\bigr].
\tag{5}
\]
The Cauchy transform of (4) is explicitly
\[
\begin{aligned}
\mathcal R(z)
&=\int\frac{d\sigma_{\rm line}(u)}{z-u}\\
&=4\lambda_1\left[
(1-h)z+2hz^3
-(h_0+2hz^2)\sqrt{z^2-c}\right],
\end{aligned}
\tag{6}
\]
where the square root is asymptotic to \(z\) at infinity. Its \(1/z\) coefficient is \(2\lambda_1n\), which checks the mass.

On the support, the real boundary value of (6) is \(V_{\rm line}'\). If \(U\) is the circular potential of (2), it follows that
\[
U(\phi)-U(0)=V(\phi)\qquad (|\phi|\le\theta_c).
\]
The deficit
\[
D(\phi)=U(0)+V(\phi)-U(\phi)
\]
is even and vanishes on this support. Outside the support, (6) gives
\[
D'(\phi)=2\lambda_1
\left[h_0+2h\sin^2(\phi/2)\right]\cos(\phi/2)
\sqrt{\sin^2(\phi/2)-c}\ge0
\tag{7}
\]
for \(\theta_c\le\phi\le\pi\). Therefore
\[
U(\phi)-U(0)\le V(\phi)
\tag{8}
\]
on the whole circle, and the deficit is increasing with angular distance from zero.

## Whole-radius primary budget

Let \(P_s\) be circular Poisson convolution. As in the cosine construction, it preserves even functions increasing on \([0,\pi]\). Thus \(P_sD\) is minimized at zero, and
\[
P_sU(\phi)-P_sU(0)
\le\lambda_1s(1-\cos\phi)
+\lambda_2s^2(1-\cos2\phi).
\tag{9}
\]
This remains valid with the negative coefficient \(\lambda_2\); the inequality is obtained from the monotone deficit, without replacing that coefficient by its absolute value.

Put the root circle at the nome radius \(p\). At an arbitrary nome radius \(R=r'^2\), set
\[
s=\min(R/p,p/R),\qquad r_0=\sqrt p,\qquad
A_0=\frac{r_0}{(1+r_0)^2}.
\]
For the primary angular variable \(\vartheta\), use \(\phi=2\vartheta\) in (9) and write \(x=\cos\vartheta\). The normalized cusp contribution is at most
\[
2\lambda_1\frac{(1+r')^2}{r'}s
(1+x)(1-hs x^2).
\tag{10}
\]
Define the explicit scalar function
\[
M(k)=\max_{0\le x\le1}(1+x)(1-kx^2),\qquad k\ge0.
\tag{11}
\]
The maximum over the full interval \([-1,1]\) is the same: if the bracket is nonnegative, replacing \(x\) by \(|x|\) increases the expression; if it is negative, the expression cannot exceed its value one at \(x=0\).

The maximizing point is
\[
x_k=
\begin{cases}
1,&0\le k\le1/5,\\[2mm]
\dfrac{-1+\sqrt{1+3/k}}3,&k>1/5,
\end{cases}
\qquad
M(k)=(1+x_k)(1-kx_k^2).
\tag{12}
\]
In either case \(kx_k^2\le1/5\). The envelope derivative therefore satisfies
\[
\frac{d\log M(k)}{d\log k}
=-\frac{kx_k^2}{1-kx_k^2}\ge-\frac14.
\tag{13}
\]
The statement extends across \(k=1/5\) by continuity.

It remains to maximize over radius, because negative Fourier coefficients prevent a termwise monotonicity argument. For \(r'\le r_0\),
\[
\frac{(1+r')^2}{r'}s
=\frac{\sqrt s}{r_0}(1+r_0\sqrt s)^2,
\]
and for \(r'\ge r_0\),
\[
\frac{(1+r')^2}{r'}s
=\frac{\sqrt s}{r_0}(\sqrt s+r_0)^2.
\]
Both expressions have logarithmic derivative with respect to \(s\) at least \(1/2\). After multiplication by \(M(hs)\), equation (13) leaves a strictly positive derivative, at least \(1/4\). Consequently the maximum is attained at \(s=1\), namely at the root radius \(r'=r_0\). Equations (10)–(13) prove the global bound
\[
\boxed{
G_{\rm cusp}(r',\cos\vartheta)
\le\frac{2\lambda_1M(h)}{A_0}
=\frac{2N_*M(h)}{nA_0}
}
\tag{14}
\]
for every positive radius and every angle. The negative second harmonic is therefore compatible with a complete primary radial bound.

## Endpoint removal

Normalize the positive half of (2) to a probability measure:
\[
d\omega(\theta)=
\frac{2}{\pi n}
\left[h_0+2h\sin^2(\theta/2)\right]
\cos(\theta/2)\sqrt{c-\sin^2(\theta/2)}\,d\theta.
\tag{15}
\]
If
\[
4hc\le h_0(1+c),
\tag{16}
\]
this density is decreasing on its whole interval. Indeed, with \(z=\sin^2(\theta/2)\), its logarithmic derivative has the sign of
\[
\frac{2h}{h_0+2hz}
-\frac{1}{2(1-z)}
-\frac{1}{2(c-z)}.
\]
This expression is decreasing in \(z\), and (16) makes its value at zero nonpositive.

Remove \(0\le\theta<\varepsilon\), and push the remaining measure onto
\[
A(\theta)=j(pe^{i\theta}),\qquad
(J,B)=(\operatorname{Re}A,|\operatorname{Im}A|).
\tag{17}
\]
The resulting shape measure is
\[
\nu=N_*A_\#(\omega|_{[\varepsilon,\theta_c]}),
\quad
N=N_*(1-\delta_\varepsilon),
\quad
\delta_\varepsilon=\omega([0,\varepsilon)).
\tag{18}
\]
It has compact support with a positive minimum width \(B\). The normalized density maximum is
\[
\frac{2h_0\sqrt c}{\pi n},
\qquad
\delta_\varepsilon\le
\frac{2h_0\sqrt c}{\pi n}\varepsilon.
\tag{19}
\]

The removed even density is decreasing. Its logarithmic potential has its angular minimum at zero at every radius, by the circular convolution argument in [angular-contact-geometry.md](angular-contact-geometry.md). Removing it can only decrease the primary cusp angular increment. Thus (14) holds for the retained measure with the original prefactor \(N_*\), while its actual mass is \(N\).

## Exact radial reward and strength

Fix a vacuum parameter \(v>1/2\), and use
\[
t=\exp\!\left[-2\pi\frac{K(v)}{K(1-v)}\right],
\qquad p=\rho t,\quad 0<\rho<1,
\]
\[
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\qquad
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{20}
\]
The shape reward identity is the same exact modular identity as before:
\[
\kappa f_v(A(\theta))
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa,
\]
\[
H_t(z)=\frac{1+z}{1-z}
+\frac{2tj'(t)}{j(tz)-j(t)}.
\tag{21}
\]

The Poisson integral of the new density is still elementary. Write \(e=1-\rho\), and set
\[
J_\rho=
\frac{1+\rho}{2\rho}
\left\{
\left[h_0-\frac{he^2}{2\rho}\right]
\left[\sqrt{e^2+4\rho c}-e\right]
+hce
\right\}.
\tag{22}
\]
Then
\[
\int P_\rho\,d\sigma=2\lambda_1J_\rho,\qquad
\int(P_\rho-1)\,d\omega=\frac{J_\rho}{n}-1.
\tag{23}
\]
For example, (22) follows by applying
\[
\int_{-\sqrt c}^{\sqrt c}
\frac{\sqrt{c-z^2}}{z^2+d^2}\,dz
=\pi\left(\frac{\sqrt{c+d^2}}d-1\right),
\qquad d=\frac{1-\rho}{2\sqrt\rho},
\]
and reducing the numerator \(z^2\) by polynomial division. As \(\rho\uparrow1\), one obtains
\[
\frac{J_\rho}{n}-1
\longrightarrow\frac{2h_0\sqrt c}{n}-1.
\tag{24}
\]
This is the stationary central-density reward before the full modular correction.

For \(t\le1/20000\), the analytic series bound remains
\[
|H_t(z)-1|\le22t.
\]
For \(\rho=999/1000\), \(\kappa>4/5\), and the chosen density, the removed reward has the bounds
\[
\kappa f_v<2000,\qquad
\delta_\varepsilon\le\bar\delta:=\frac65\varepsilon.
\]
Define
\[
d_*=\frac{J_\rho}{n}-1-\kappa-22t-2000\bar\delta.
\tag{25}
\]
If \(d_*>0\), the exact retained stationary denominator
\[
d_{\rm exact}
=\int_{[\varepsilon,\theta_c]}\kappa f_v(A(\theta))\,d\omega(\theta)
\]
is positive and at least \(d_*\). The exact positive strength
\[
N_*=\frac{\kappa b}{d_{\rm exact}}
\le\bar N:=\frac{\kappa b}{d_*}
\tag{26}
\]
therefore satisfies the vacuum stationarity equation. This construction needs no quadrature of the \(j\)-image arc.

## Full modular primary bound

The analytic factorization and the positive-series bounds from [angular-contact-geometry.md](angular-contact-geometry.md) depend only on \(p<1/20000\), the mass, and the primary radial endpoint. They apply to the new density without change. In particular, the complete modular correction is less than \(3N\) on \(0<r'\le1/128\).

For clarity, the new scalar record checks these series bounds directly from
\[
c_1=196884,\quad c_2=21493760,\quad
c_3=864299970,\quad c_4=20245856256,
\qquad
c_n\le100\cdot100^{n+1}.
\]
The last inequality follows from Cauchy on \(|q|=1/100\). It includes the infinite tail, and the new record does not replay an earlier angular certificate.

Combining this correction with (14), the full net primary cost is at most
\[
G_\nu-48N
\le N_*\left[\frac{2M(h)}{nA_0}
-45(1-\delta_\varepsilon)\right]
\le \bar N\left[\frac{2M(h)}{nA_0}
-45(1-\bar\delta)\right].
\tag{27}
\]
The last bracket is positive in the certified instance. This is uniform over both primary variables.

## Vacuum angular bound

The negative second harmonic also behaves well under the modular vacuum transformation. At the exact vacuum radius let
\[
\tau=x+iy,\qquad
y=\frac{K(1-v)}{K(v)},\quad 0\le x\le1/2,
\quad Q=e^{-2\pi i/\tau},
\]
\[
L=\log(|Q|/t),\qquad \psi=\arg Q,\qquad
s=p/|Q|=\rho e^{-L}\le\rho.
\]
The monotone deficit (7) gives
\[
\begin{aligned}
P_sU(\psi)-P_\rho U(0)
&\le\lambda_1(\rho-s\cos\psi)
+\lambda_2(\rho^2-s^2\cos2\psi)\\
&\le\lambda_1(\rho-s\cos\psi)
\le\lambda_1\left(L+\frac{\psi^2}{2}\right).
\end{aligned}
\tag{28}
\]
The second step is valid because \(\lambda_2<0\) and
\(\rho^2-s^2\cos2\psi\ge0\).

Thus the previous explicit vacuum majorant applies with its cosine-field coefficient \(aN_*\) replaced by
\[
\lambda_1=\frac{N_*}{n}.
\]
The exterior radial term is \(2NL\le2N_*L\). The retained modular weight contributes \(-12N\log(1+x^2/y^2)\le0\), which is dropped directly. The endpoint-removal correction depends only on \(N_*\bar\delta\) and \(\rho\), so it is unchanged. The discriminant and analytic root-map corrections also depend only on the mass.

For an explicit expression, let
\[
y_0=\frac{629}{1000},\quad
\Pi=\frac{22}{7},\quad
R=\frac1{400},\quad
\ell_1=\frac5{96},\quad
\ell_2=\frac{889}{9216}.
\]
For \(y_0\le y\le16/25\), one has \(|Q|<R\), the vacuum normalization less than ten, and \(1-\cos(\pi x)\ge4x^2\). The raw vacuum kernel is at most
\[
\begin{aligned}
\mathcal V_2(\bar N)=\frac52\Bigg\{&
\frac{4\Pi\bar N}{y_0^3}
+\frac{\bar N}{n}
\left(\frac{2\Pi}{y_0^3}+\frac{2\Pi^2}{y_0^4}\right)\\
&+24\bar N\left(\frac{2\Pi}{y_0^2}\right)^2
\frac{R(1+4R+R^2)}{(1-R)^4}\\
&+2\bar N\left(
\frac{2\Pi}{y_0^3}\ell_1+
\frac{2\Pi^2}{y_0^4}\ell_2\right)\\
&+2\bar N\bar\delta\left(
\frac{2\Pi}{y_0^3}\frac{\rho}{1-\rho}
+\frac{2\Pi^2}{y_0^4}\frac{\rho}{(1-\rho)^2}
\right)\Bigg\}.
\end{aligned}
\tag{29}
\]
Every coefficient in this expression is rational. The series bounds underlying \(\ell_1,\ell_2\) are the exact positive-series estimates reproduced in the new scalar record.

The comparison is first proved at the exact vacuum radius. Its strict uniform margin extends to a closed vacuum nome interval around that radius because the retained shape support is compact with \(B>0\). One can equivalently choose a sufficiently narrow interval preserving \(p<t_y\). The coarse range \(y_0\le y\le16/25\) supplies numerical constants; it does not by itself assert \(p<t_y\) throughout that whole range.

## Real phase and support

The retained shapes satisfy \(J>0\), \(|A|<22800\), and \(|A-j_v|>20\). The first two follow from \(c<1/2\), \(p>1/22000\), and the positive \(j\)-series. The third follows from \(\rho=999/1000\), \(t<1/20000\), and the analytic root-map factor bound. These are all checked for the new parameter set.

The endpoint maximum estimate for \(H_A(s)\), \(J\ge0\), gives \(H_A(s)<32\) on \(0\le s\le1/4\). Therefore the entire negative real-vacuum interval obeys
\[
\begin{aligned}
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+
N\bigl[
2\log20-2\log v+4\log(1-v)
-16\log2-\log32
\bigr],
\quad 0\le z\le v.
\end{aligned}
\tag{30}
\]
Its mass coefficient is negative, so replacing \(N\) by an upper bound gives a uniform certified lower bound. This uses the monotone zero-mass phase and the exact identity \(H_A(s_v)=s_v^4|A-j_v|^2/65536\), as proved in [angular-contact-geometry.md](angular-contact-geometry.md).

The scalar negative-primary condition is checked directly as well:
\[
\mu(v)-\left(\frac18+3\bar N\right)
\left[1-\frac{4vK(1-v)^2}{\pi^2}\right]>0.
\tag{31}
\]
No mixed-real \(P\)-positivity inequality is imposed.

## Certified instance and consequence

The parameters are fixed as
\[
v=\frac{8971}{10000},\qquad
c=\frac{779}{2500},\qquad
h=\frac{143}{625},\qquad
\rho=\frac{999}{1000},\qquad
\varepsilon=\frac1{10^8}.
\tag{32}
\]
In particular,
\[
n=0.273628772992,\qquad
h_0=0.84249408,\qquad
\bar\delta=\frac3{250000000}.
\]
The density condition (16) is strict, and the normalized density maximum is less than \(1.095<6/5\).

The new scalar record has status `PASS`, with 256-bit precision and 24 AGM steps. Its own computation took approximately \(0.002\) seconds. It verifies the full positive-series bounds and the following margins:

| Interface | Certified bound |
| --- | --- |
| Reflected coefficient \(\mu(v)\) | \(<0.116326372499619933<0.11632638\) |
| Strength prefactor \(N_*\) | \(<0.001211069216368<0.001212\) |
| Full primary net angular cost \(G_\nu-48N\) | \(<1.994953683<1.996\) |
| Full vacuum raw angular cost \(G_\nu\) | \(<1.968008567<1.97\) |
| Entire negative-vacuum gap | \(>0.006005534723>0.006\) |
| Scalar negative-primary margin | \(>0.10948354383>0.1\) |
| HMR mixing parameter \(G_0(v)\) | \(<0.011029857<1/85\) |

The maximizing primary angular cosine in (12) is about \(0.91885977\), while the budget \(M(h)\) is about \(1.54818098\). These values are enclosed in the same directed record.

The exact measure (18), with strength (26), consequently satisfies every strict condition of the enlarged positive-measure exclusion theorem. The endpoint removal makes its support a fixed compact rectangle with \(B_->0\). The upper-semicontinuous angular approximation lemma from [upper-measure.md](upper-measure.md) supplies finite positive rational atomic approximations preserving both angular margins; the real phases and the simple vacuum root persist under this approximation. The existing three-scale endpoint argument and integer ceiling powers then apply. Hence
\[
\boxed{
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(8971/10000)<0.11632638.
}
\tag{33}
\]
This is a limiting consequence of finite rational multipliers. It does not assert that a displayed finite atomic quadrature excludes at exactly the limiting coefficient.

## Structural diagnostic

The benefit of the second harmonic is visible before numerical optimization. In the ideal \(\rho\uparrow1\) limit, the stationary equation becomes
\[
\kappa b=\lambda_1
\left[2h_0\sqrt c-(1+\kappa)n\right],
\]
while the primary net cost is
\[
\frac{\kappa b}
{2h_0\sqrt c-(1+\kappa)n}
\left[\frac{2M(h)}A-48n\right],
\qquad
A=\frac{\sqrt t}{(1+\sqrt t)^2}.
\tag{34}
\]
The negative second harmonic lowers the curvature cost at zero and shifts the active angular constraint to an interior angle. It also changes the central density reward, which is kept exactly in (34). This is a change in the equilibrium measure and its active constraint, rather than a change of the scale or vacuum parameter of the old cosine measure.

A small two-variable floating diagnostic of (34) found an ideal threshold near \(v=0.8971687992\), \(\mu=0.1163170387\), with \(c\) near \(0.31154\) and \(h\) near \(0.22882\). This is an exploratory diagnostic of the ideal model, not a certified bound or an optimality theorem. The actual result (33) instead uses the fixed rational parameters (32), a positive endpoint cut, finite \(\rho<1\), the complete modular corrections, and independently positive margins for the other phases.
