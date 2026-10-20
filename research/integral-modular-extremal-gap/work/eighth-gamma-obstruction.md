# The fixed signed law fails below one eighth

Date: 2026-10-20. Status: a proved extension of the positive-average obstruction to the useful threshold \(g=1/8\). Every fixed nonzero odd polynomial multiplier of the fixed signed law with \(\epsilon=1/100\) fails the simultaneous complete-vacuum and whole-primary-halfline signs below this threshold. The result concerns this functional family, not a bound on the physical spectrum class.

The [entry](../ENTRY.md) was read in full during this continuing batch. The exact law and functional remain those in [Actual sign of the signed eta family](signed-eta-sign.md). The positive-average identity and the treatment of multiplier zeros are established in [A positive energy average obstructs the fixed signed law](gamma-average-obstruction.md). This note changes the average's support and supplies the prefactor estimate needed with its smaller shape parameter. The new global phase estimate is proved in [The one-eighth gamma envelope](eighth-gamma-envelope.md); all previous proofs are unchanged.

## Statement

Let \(F_{c,p}\) and \(V_{c,p}\) denote the exact dressed primary and complete-vacuum actions for the fixed law, with \(p\) a fixed nonzero real odd polynomial. For every sufficiently large real \(c\), either
\[
V_{c,p}<0
\]
or
\[
F_{c,p}(\Delta)<0
\quad\text{for some real }\Delta>\frac c8.
\tag{1}
\]
Consequently no such fixed multiplier can satisfy both
\[
V_{c,p}>0,\qquad
F_{c,p}(\Delta)\ge0\quad(\Delta\ge\Delta_*(c))
\tag{2}
\]
when
\[
\boxed{
\limsup_{c\to\infty}\frac{\Delta_*(c)}c<\frac18.
}
\tag{3}
\]
The exact halfline beginning at \(c/8\) is excluded as well. In particular this covers \(7/60\), the \(1/12\) target, and the currently competitive upper-threshold range near \(0.1163\). It closes the remaining fixed shifted-cubic window for those thresholds.

The strict inequality in (3) ensures that the requested halfline eventually contains \([c/8,\infty)\). No assertion is made about a sequence approaching \(1/8\) from above.

## Exact average and parameter

Keep the cumulant \(m\), vacuum saddle \(z_v\), and temperature \(\beta_v\):
\[
\beta_v=2\pi e^{2m'(z_v)},\qquad
z_v=1+4\beta_v S(\beta_v),\qquad
S(\beta)=\sum_{n\ge1}\frac n{e^{n\beta}-1}.
\tag{4}
\]
The new scalar bracket used by the envelope proof is
\[
1.00373<z_v<1.00374,\qquad
9.19<\beta_v<9.20.
\tag{5}
\]
Choose
\[
g=\frac18,\qquad h=4\pi^2\left(g-\frac1{12}\right)=\frac{\pi^2}{6},
\]
\[
a=\frac{\beta_v}{12}-\frac h{\beta_v},
\qquad
q=a+\frac{1-z_v}{2},
\qquad
\alpha=z_v+1.
\tag{6}
\]
These are fixed independently of the central charge, and obey
\[
1.644<h<1.645,\qquad
0.584<q<0.587,\qquad
\alpha>2,\qquad a>0.
\tag{7}
\]
In particular
\[
b:=\sqrt{q^2+h/3}<0.945.
\tag{8}
\]
The positivity of \(a\) makes the following an ordinary positive-weight average:
\[
\mathcal N_c
=\int_{c/8}^{\infty}(\Delta-c/8)^{ac-1}
F_{c,p}(\Delta)\,d\Delta.
\tag{9}
\]
The exact identity proved previously gives
\[
\frac{\mathcal N_c}{\Gamma(ac)}
=2\pi^{c/2}\int p(\partial_s)
\left[
e^s\beta^{-ac}\mathcal D(\beta)^{2(c-1)}
e^{-c\beta/8}
\right]\nu_c(ds).
\tag{10}
\]
Here \(\beta=2\pi e^{2s/c}\), \(\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta})\), and
\(\int e^{zs}\nu_c(ds)=e^{cm(z)}\). The convergence and exchanges in (9)–(10) are absolute by the same fixed-charge endpoint estimates as before. Raising \(g\) preserves those endpoint bounds.

On the vertical line \(z_0=-z_v\), the inverse representation is
\[
\frac{\mathcal N_c}{\Gamma(ac)\,2\pi^{c/2}}
=\frac1{2\pi}\int_{\mathbb R}
p(z_0+it)e^{cm(z_0+it)}J_c(z_0+it)\,dt.
\tag{11}
\]
The modular change of temperature gives the exact carrier
\[
J_c(z_0+it)
=c(2\pi)^{-ac}
\int_{\mathbb R}A_*(\beta)
e^{c[\Psi(\sigma)+it\sigma]}\,d\sigma,
\qquad \beta=2\pi e^{2\sigma},
\tag{12}
\]
\[
\Psi(\sigma)
=q\log\frac{\beta}{2\pi}
-\frac{\beta}{12}-\frac h\beta+2L(\beta),
\qquad L=\log\mathcal D,
\]
\[
A_*(\beta)
=\left(\frac{\beta}{2\pi}\right)^{-1}
\exp\!\left(\frac{\beta-4\pi^2/\beta}{12}\right)
e^{-2L(\beta)}.
\tag{13}
\]
The positive real amplitude is unchanged by the new \(h\).
The phase is strictly concave on the real \(\sigma\) axis. Its unique maximum remains at \(\beta_v\), because
\[
q=\frac{\beta_v}{12}-\frac h{\beta_v}
-2\beta_v S(\beta_v).
\]
Put
\[
\sigma_v=\frac12\log\frac{\beta_v}{2\pi},\qquad
k=\Psi(\sigma_v),\qquad
v=m''(z_v)>0,
\]
\[
\kappa=-\Psi''(\sigma_v)
=\kappa_v+\frac{\beta_v}{3}+\frac{4h}{\beta_v}>0,
\qquad
\kappa_v=-2\beta_v\mathcal A'(\beta_v).
\tag{14}
\]
The joint exponent in (11) is stationary because \(m'(-z_v)=-\sigma_v\).

## Global carrier estimate

For \(t\ge0\), take
\[
\theta=\arctan(t/\alpha),\qquad
D_\alpha(t)=\frac{t\theta}{2}+\frac\alpha2\log\cos\theta.
\]
The unchanged signed source satisfies
\[
\operatorname{Re}[m(-z_v+it)-m(-z_v)]
\le\frac{49}{50}D_\alpha(t).
\tag{15}
\]
Let \(K_\theta\) be the supremum of the real part of the phase in (13) on \(\beta=\rho e^{i\theta}\), before its frequency term:
\[
K_\theta=\sup_{\rho>0}
\left[
q\log\frac{\rho}{2\pi}
-\frac{\rho\cos\theta}{12}
-\frac{h\cos\theta}{\rho}
+2\operatorname{Re}L(\rho e^{i\theta})
\right].
\tag{16}
\]
The [new envelope proof](eighth-gamma-envelope.md) gives a strictly positive function \(\ell(t)\) for \(t\ne0\), with
\[
K_\theta-k-\frac{t\theta}{2}
+\frac{49}{50}D_\alpha(t)\le-\ell(t),
\tag{17}
\]
where \(\ell(t)\) is bounded below by a positive multiple of \(t^2\) near zero, has a positive lower bound on every closed bounded interval avoiding zero, and grows at least linearly for \(|t|\ge\alpha\).

The new comparison retains the inverse-temperature term in the real maximization. If
\[
K(H)=\max_{x>0}
\left[q\log\frac{x}{2\pi}-\frac x{12}-\frac Hx+2L(x)\right],
\]
then
\[
K(h\cos^2\theta)+q\log\sec\theta-K(h)
\le b\log\sec\theta.
\tag{18}
\]
Its coefficient \(b<0.945\) leaves room below the source coefficient
\(0.49\alpha>0.98\). The small-angle difference
\[
2\operatorname{Re}L(x+iy)-2L(x)\le y^2T(x),
\qquad
T(x)=\sum_{n\ge1}n\sigma_1(n)e^{-nx},
\tag{19}
\]
then controls the remaining angular eta contribution in the cold region. The modular height bound and two fixed intermediate intervals complete the other regions. Thus (17) is a global estimate for this larger \(h\), rather than an extrapolation of the earlier small-\(h\) result.

## A larger fixed exponent split

Because \(q<3/4\), the earlier split with exponent \(2\) no longer gives a convenient uniform bound after discarding the hot exponential. Use the fixed split
\[
c=(c-8)+8
\tag{20}
\]
instead. On a rotated ray, the absolute residual amplitude is
\[
|A_*(\beta)e^{8\Psi(\beta)}|
=
\left(\frac{\rho}{2\pi}\right)^{8q-1}
\exp\!\left[
-\frac{7x}{12}
-\left(\frac{\pi^2}{3}+8h\right)
\frac{\cos^2\theta}{x}
\right]
|\mathcal D(\beta)|^{14},
\quad x=\rho\cos\theta.
\tag{21}
\]
For \(0<x\le1\), the established eta-height estimate
\[
|\mathcal D(\beta)|^2
\le\frac35\sqrt{\frac{2\pi}{x}}e^{x/12}
\tag{22}
\]
cancels the cold exponential after its seventh power is taken. Including \(d\rho/(2\rho)=dx/(2x)\), the remaining power is
\[
x^{8q-11/2}.
\]
It is integrable at zero because
\[
8q-\frac{11}{2}>8(0.584)-\frac{11}{2}>-1.
\tag{23}
\]
For \(x\ge1\), the elementary product bound and \(e^{-7x/12}\) are integrable at infinity. Hence
\[
\int_{\text{ray}}|A_*(\beta)e^{8\Psi(\beta)}|\,|d\sigma|
\le C(\cos\theta)^{-(8q-1)}.
\tag{24}
\]
All constants depend only on the fixed parameters.

The trial point \(x=12q\) gives
\[
K_\theta\ge-C+q\log\sec\theta.
\tag{25}
\]
Thus the factor \(e^{-8K_\theta}\) from (20) cancels the possible power growth in (24), leaving even an extra factor \(\cos\theta\le1\).
The real carrier has the positive Laplace asymptotic of size
\(\sqrt c(2\pi)^{-ac}e^{ck}\). Combining (15), (17), and (20)–(25) therefore gives the actual normalized estimate
\[
\boxed{
\left|
e^{c[m(z_0+it)-m(z_0)]}
\frac{J_c(z_0+it)}{J_c(z_0)}
\right|
\le C\sqrt c\,e^{-c\ell(t)}
}
\tag{26}
\]
for all real \(t\) and all sufficiently large \(c\).
Conjugation covers negative frequencies.
This controls the entire inverse integral, including every fixed polynomial multiplier and the unbounded frequency tail.

## Actual sign and multiplier zero

The local analytic expansion of (12) has carrier variance \(1/\kappa\); the joint variance is \(v+1/\kappa>0\). The global bound (26) permits localization and Gaussian expansion in the actual inverse representation. If \(p(z_v)\ne0\), it gives
\[
\boxed{
\frac{\mathcal N_c}
{\Gamma(ac)\,2\pi^{c/2}(2\pi)^{-ac}}
\sim
\frac{A_*(\beta_v)p(-z_v)}
{\sqrt{1+v\kappa}}\,
e^{c[m(z_v)+k]}.
}
\tag{27}
\]
Every factor except \(p(-z_v)\) is positive. The complete vacuum has the established asymptotic sign \(p(z_v)\). Oddness therefore makes the actual vacuum and positive-average signs opposite. A negative average in (9) forces a negative primary action at some \(\Delta>c/8\).

The two multiplier-zero cases from the earlier average theorem continue to apply, for the following explicit reasons.

If \(p\) has even order \(2j\) at \(z_v\), write
\[
p(z_v+\xi)=r\,\xi^{2j}+O(\xi^{2j+1}),\qquad r\ne0.
\]
The first nonzero local Gaussian term has sign
\((-1)^jr\) for the vacuum and its negative for the average. Its positive magnitude contains
\[
c^{-j}(2j-1)!!
\left(\frac{K}{1+vK}\right)^j
\]
with \(K=\kappa_v\) or \(\kappa\), respectively.
Neither coefficient vanishes. This uses the actual localization (26), not a formal polynomial substitution.

If the order is odd, choose \(u\) on one side of \(z_v\), arbitrarily close but fixed before the charge limit. Put
\[
\beta(u)=2\pi e^{2m'(u)},\qquad
q(u)=\frac{\beta(u)}{12}-\frac h{\beta(u)}
-2\beta(u)S(\beta(u)),
\]
\[
a(u)=q(u)+\frac{u-1}{2},\qquad z=-u.
\tag{28}
\]
Keep \(g=1/8\) and \(h=\pi^2/6\). The average with shape \(a(u)c\) now has its joint real saddle at this tilt. Every strict parameter bound in (7)–(8), the source estimate (15), and the prefactor condition (23) remains valid in a sufficiently small fixed neighborhood of \(z_v\). Also \(a(u)>0\) and \(m''(u)>0\) there.
The averaged action consequently has sign \(p(-u)\).
An odd-order zero changes that sign across \(u=z_v\), so one side gives a strictly negative average. This argument does not require knowing the vacuum's lower-order sign.

These cases exhaust all fixed nonzero odd polynomials and prove (1)–(3).

## Consequence

The lower-support theorem at \(1/12+10^{-5}\) clarified the mechanism but lay below the established physical lower construction. The present theorem reaches \(1/8\), so the fixed-law obstruction now applies throughout the relevant upper-threshold range as well. In particular, changing only a fixed odd polynomial multiplier cannot rescue this signed-law family as a competitive physical upper certificate.

The proof gives existence of a negative primary action above \(c/8\) without locating its energy. It leaves open the reflected point-primary sign, laws depending on \(c\), multipliers or degrees depending on \(c\), and other fixed signed laws. It does not change the established numerical bounds for \(\gamma_{\mathbb Z}\).

The only new finite calculations are the explicitly displayed scalar inequalities in the companion envelope proof. No earlier certificate was replayed and no broad scan was used.
