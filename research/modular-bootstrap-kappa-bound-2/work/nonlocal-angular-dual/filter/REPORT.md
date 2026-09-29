# Compact filter with positive primary tail

Date: 2026-09-29. This note gives an exact nonpolynomial angular functional for [the target spectral class](../../../input/problem.md). Its complete primary coefficient is strictly positive for every allowed spin and every shifted energy \(E\ge160\), including scalar, spin-one, and near-boundary large-spin labels. This removes the tail obstruction of the earlier polynomial filters. The transformed vacuum is positive at sufficiently large central charge, so the functional alone gives no new κ bound.

A subsequent [five-angle corollary](finite-angle.md) gives the simpler exact certificate \(\mathcal A(E,J)>\tfrac14e^{-\pi E}\) for every \(E\ge2\), using the same endpoint phase mechanism. It has the same positive-vacuum limitation.

The construction arose from the parent investigator's compact B-spline multiplier and endpoint-phase choice. Lacia derived the exact contour representation, uniform tail estimate, and explicit positivity threshold below. The [secondary heat-filter calculation](heat-obstruction.md) explains why the natural full-period Gaussian representation fails and why the compact representation matters.

## Filter

Use \(\rho=\pi^2\), \(A=(c-1)/24\), and write primary labels as

\[
x=h-A\ge0,\quad y=\bar h-A\ge0,\quad
E=x+y\ge|J|,\quad J=x-y\in\mathbb Z.
\]

Choose

\[
b=\frac\pi8,\qquad t=4b=\frac\pi2,\qquad c_0=\cos b,
\quad
p(J)=(\cos(bJ)-c_0)^2\left(\frac{\sin(bJ)}{bJ}\right)^2,
\tag{1}
\]

with the continuous value of the last factor at \(J=0\). This multiplier is nonnegative on every real spin and satisfies \(p(\pm1)=0\). The nonnegative physical sum uses \(p(J)\mathbf1_{J\text{ odd}}\); no parity symmetry of the spectrum is assumed.

Define the triangular density

\[
k_b(\theta)=\frac{(2b-|\theta|)_+}{4b^2},
\]

and the real, even, compactly supported signed density

\[
f(\theta)=(\tfrac12+c_0^2)k_b(\theta)
-c_0[k_b(\theta-b)+k_b(\theta+b)]
+\tfrac14[k_b(\theta-2b)+k_b(\theta+2b)].
\tag{2}
\]

Its support is \([-t,t]\). Direct Fourier transformation of a triangle gives

\[
\int_{-t}^{t}f(\theta)e^{-iJ\theta}\,d\theta=p(J)
\tag{3}
\]

for every real \(J\). The density is signed in its interior, but its outer part is positive:

\[
f(t-\delta)=\frac4{\pi^2}\delta
\quad(0\le\delta\le b).
\tag{4}
\]

The following global estimates follow directly from (2):

\[
\|f\|_1\le(1+c_0)^2<4,\qquad
|f(t-\delta)|\le\frac{64}{\pi^2}\delta
\quad(0\le\delta\le t).
\tag{5}
\]

For the second bound, each triangle is \(1/(4b^2)\)-Lipschitz, the sum of the absolute shift coefficients is \((1+c_0)^2<4\), and \(f(t)=0\).

## Exact crossing

Start from the [exact parity identity](../../angular-obstruction/parity/REPORT.md), analytically continued to the product of right half-planes. On the compact contour

\[
z=t+i\theta,\quad w=t-i\theta,\qquad -t\le\theta\le t,
\]

define

\[
G_q(E,J;\theta)=\frac\pi{\sqrt{t^2+\theta^2}}
\exp\left[-q\left(\frac{x}{t+i\theta}+\frac{y}{t-i\theta}\right)\right],
\quad
I_q(E,J)=\int_{-t}^{t}f(\theta)G_q(E,J;\theta)\,d\theta.
\tag{6}
\]

The square roots in the analytic modular prefactor are the branches positive at \(\theta=0\); their product on this contour is the positive number \(\sqrt{t^2+\theta^2}\). Conjugation at opposite angles makes \(I_q\) real. The exact complete primary coefficient is

\[
\boxed{\mathcal A(E,J)=p(J)\mathbf1_{J\text{ odd}}e^{-tE}
-I_{4\rho}(E,J)+\frac{(-1)^J}{2}I_\rho(E,J).}
\tag{7}
\]

The spectral identity is

\[
\sum_\alpha d_\alpha\mathcal A(E_\alpha,J_\alpha)=K(A),
\tag{8}
\]

where, with \(r(\theta)=\pi/\sqrt{t^2+\theta^2}\),

\[
\begin{aligned}
K(A)=\int_{-t}^{t} f(\theta)r(\theta)\bigg[&
V_0\left(\frac{4\rho}{t+i\theta},\frac{4\rho}{t-i\theta}\right)\\
&-\frac12V_\pi\left(\frac{\rho}{t+i\theta},\frac{\rho}{t-i\theta}\right)\bigg]d\theta,
\end{aligned}
\tag{9}
\]

\[
V_0(z,w)=e^{A(z+w)}(1-e^{-z})(1-e^{-w}),\quad
V_\pi(z,w)=e^{A(z+w)}(1+e^{-z})(1+e^{-w}).
\]

The original vacuum correction is \(B(z,w)=e^{A(z+w)}(e^{-z}+e^{-w})\). Equation (3) with \(J=\pm1\) annihilates it exactly. It has not been dropped as an approximation.

### Swapping

The contour is compact and

\[
\Re\frac q{t\pm i\theta}\ge\frac q{2t}>0.
\]

Consequently each original or crossed primary sum is uniformly absolutely bounded by a convergent positive-temperature spectral sum. The prefactor is bounded by two, and \(f\) is integrable. Fubini therefore permits all spectral-integral exchanges in (8). This uses the stated convergence assumption and purity and introduces no density, parity, or spectral smoothness assumption. In particular there is no unbounded angular Gaussian contour requiring a separate small-temperature growth estimate.

## Uniform positivity certificate

**Theorem.** For every real \(E\ge160\) and every integer \(J\) satisfying \(|J|\le E\),

\[
\boxed{\mathcal A(E,J)\ge p(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}
+\frac{e^{-\pi E}}{2000E^2}>0.}
\tag{10}
\]

**Proof.** Put

\[
\alpha(\theta)=\frac{\rho t}{t^2+\theta^2},\qquad
\beta(\theta)=\frac{\rho\theta}{t^2+\theta^2}.
\]

Then \(G_\rho=r e^{-E\alpha+iJ\beta}\). At the endpoint,

\[
\alpha(t)=\beta(t)=\pi,\quad \alpha'(t)=-2,\quad \beta'(t)=0.
\tag{11}
\]

Integer spin turns the crossed parity sign into a small endpoint phase:

\[
\frac{(-1)^J}{2}I_\rho(E,J)
=\int_0^t f(\theta)r(\theta)e^{-E\alpha(\theta)}
\cos[J(\beta(\theta)-\pi)]\,d\theta.
\tag{12}
\]

For \(\delta=t-\theta\in[0,t]\), direct algebra gives

\[
2\delta\le\alpha(t-\delta)-\pi\le4\delta,\qquad
0\le\pi-\beta(t-\delta)
=\frac{\pi\delta^2}{t^2+(t-\delta)^2}\le\frac4\pi\delta^2,
\tag{13}
\]

and \(\sqrt2\le r(\theta)\le2\). On \(0\le\delta\le10/E\), the assumptions imply \(10/E\le b\) and

\[
|J(\beta-\pi)|\le\frac{400}{\pi E}<1.
\]

Thus \(f\ge0\) and the cosine is at least \(1/2\) on this entire interval. The part \(0\le\delta\le1/E\), using (4) and (13), contributes at least

\[
\frac{\sqrt2e^{-4}}{\pi^2E^2}e^{-\pi E}.
\tag{14}
\]

The absolute cost of the remaining, potentially negative part \(\delta\ge10/E\), using (5) and the lower bound in (13), is at most

\[
\frac{128}{\pi^2}e^{-\pi E}
\int_{10/E}^{\infty}\delta e^{-2E\delta}\,d\delta
=\frac{672e^{-20}}{\pi^2E^2}e^{-\pi E}.
\tag{15}
\]

The elementary bounds \(\sqrt2>1\), \(\pi^2<10\), \(e<3\), \(\pi^2>9\), and \(e>2\) show

\[
\frac{\sqrt2e^{-4}}{\pi^2}>\frac1{810},\qquad
\frac{672e^{-20}}{\pi^2}<\frac{75}{2^{20}}<\frac1{10000},\qquad
\frac1{810}-\frac1{10000}>\frac1{1000}.
\]

Therefore

\[
\frac{(-1)^J}{2}I_\rho(E,J)>\frac{e^{-\pi E}}{1000E^2}.
\tag{16}
\]

Finally \(\alpha\ge\pi\), \(r\le2\), and \(\|f\|_1<4\) give

\[
|I_{4\rho}(E,J)|\le8e^{-4\pi E}
<\frac{e^{-\pi E}}{2000E^2}\qquad(E\ge160).
\tag{17}
\]

For an elementary check of the last numerical threshold, \(16000E^2e^{-3\pi E}\) decreases for \(E\ge160\); at \(E=160\), it is smaller than \(16000\cdot160^2/2^{1440}<1\). Equations (7), (16), and (17) prove (10). ∎

### Asymptotic mechanism

The stronger normalization is

\[
\frac{(-1)^J}{2}I_\rho(E,J)
=\left(\frac{\sqrt2}{\pi^2}+o(1)\right)E^{-2}e^{-\pi E},
\quad E\to\infty,
\tag{18}
\]

uniformly for all integer \(|J|\le E\). Indeed, set \(z=E\delta\). Equations (4) and (11) give the limiting endpoint integrand proportional to \(z e^{-2z}\), while \(|J(\beta-\pi)|\le4z^2/(\pi E)\) tends uniformly to zero on bounded \(z\). Equations (5) and (13) provide an integrable exponential majorant; the interior beyond the outer linear segment is exponentially small. Since \(\int_0^\infty z e^{-2z}dz=1/4\), the coefficient is \((4/\pi^2)\sqrt2/4=\sqrt2/\pi^2\).

Both the endpoint phase \(\beta(t)=\pi\) and its stationary first derivative are useful. The first cancels the parity sign at every integer spin, and the second keeps this cancellation uniform when \(|J|\) is as large as \(E\). The result therefore covers the full pure cone, rather than just a fixed-spin limit.

## Vacuum limitation

The density at the center is positive:

\[
f(0)=\frac4\pi(\tfrac12+c_0^2-c_0)>0.
\]

In (9), the ordinary \(S\)-vacuum contribution has exponential \(e^{8A\alpha(\theta)}\), and the second-cusp vacuum has \(e^{2A\alpha(\theta)}\). The unique maximum is \(\alpha(0)=2\pi\), with

\[
\alpha(\theta)=2\pi-\frac8\pi\theta^2+O(\theta^4).
\]

The center density is continuous and positive on a neighborhood of zero. Laplace's method, with the rest of the compact interval exponentially smaller, gives

\[
\boxed{K(A)\sim
(\tfrac12+c_0^2-c_0)(1-e^{-8\pi})^2
A^{-1/2}e^{16\pi A}>0\qquad(A\to\infty).}
\tag{19}
\]

The subtracted second-cusp vacuum is only of order \(A^{-1/2}e^{4\pi A}\). The piecewise-linear cusp of \(f\) at zero affects subleading terms but not the leading constant in (19). Thus the positive primary tail does not yield a contradiction to (8). A further combination would need a negative vacuum together with maintained global primary positivity; neither property follows just by negating this functional.

## Scope and verification

Equation (10) is a global analytic certificate over all real energies above 160 and all allowed integer spins. It does not rely on a finite spin scan, a derivative truncation, or a finite polynomial approximation. It is independent of the central charge, so any gap \(E\ge\kappa a\) eventually lies in its positive region for fixed \(\kappa>0\); the positive vacuum in (19) remains the obstacle.

The companion [verification script](verify.py) checks the Fourier identity, the exact inequalities used by the certificate, the uniform endpoint normalization in several spin regimes, the vacuum normalization, and the five-angle formula. It passed, with [saved output](verification.json). The [independent review](review.md) passed both analytic certificates, including swapping and the positive-vacuum limitation. Numerical integration is diagnostic; the proof of (10) is the explicit estimate above.
