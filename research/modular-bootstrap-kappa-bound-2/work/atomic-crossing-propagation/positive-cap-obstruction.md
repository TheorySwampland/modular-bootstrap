# Positive horizontal crossing with a finite thermal abscissa

A positive ordinary spectral measure can obey exact crossing on an accessible open segment of the height-\(1/2\) line, have one finite thermal cap, and still diverge at every temperature \(y\le1/4\). The construction below has pure support and integer spin. It also has an \(E=0\) atom, nonzero continuous components, and a noninteger coefficient at the origin. These exclusions are essential to its scope: it is not a counterexample in the [actual target class](../../input/problem.md), and it does not preserve a prescribed positive gap.

The mechanism is explicit. Convolving the existing compact signed line-and-circle kernel with an exponentially growing scalar density produces a signed measure whose negative part is confined to a compact energy interval. A sufficiently large positive circle-radius average absorbs that negative part. The resulting positive spectrum and its modular circle-average background have exactly the same warm trace.

## Statement

For a measure \(\eta\) on energy and spin, use

\[
\Theta_\eta(x,y)
=\int e^{-2\pi yE+2\pi iJx}\,d\eta(E,J),
\qquad
F_\eta(x+iy)=\sqrt y\,\Theta_\eta(x,y),
\]

\[
P_\eta(y)=\int e^{-2\pi yE}\,d\eta(E,J)
\quad\text{when }\eta\ge0.
\]

**Proposition.** There are positive locally finite ordinary measures \(\lambda,\rho\), a constant \(C>0\), and

\[
v=\frac12,\qquad r=\frac14,
\]

with the following properties.

* Both measures have support in \(E\ge|J|\), with \(J\in\mathbb Z\).
* The measure \(\rho\) has absolute thermal convergence at every positive temperature, and \(F_\rho\) is fully \(S,T\) invariant.
* The thermal convergence set of \(\lambda\) is exactly \(y>r\).
* Their warm traces agree:
  \[
  F_\lambda(x+iv)=C F_\rho(x+iv)
  \qquad(x\in\mathbb R).
  \]
* The defining spectral integrals satisfy
  \[
  F_\lambda(x+iv)=F_\lambda\!\left(-\frac1{x+iv}\right)
  \qquad
  \left(|x|<\frac{\sqrt7}{2}\right).
  \tag{1}
  \]
  This interval contains the entire fundamental segment \([-1/2,1/2]\).
* The measure \(\lambda\) has an atom at \((E,J)=(0,0)\) of noninteger mass \(C\), and has strictly positive continuous exponential tails in spins \(0,\pm1\).

Thus, for example, \(P_\lambda(1/3)<\infty\), but \(P_\lambda(y)=\infty\) for \(0<y\le1/4\).

## Compact null measure

Specialize the [compact signed kernel](../angular-curve/curve-rigidity.md) to \(v=1/2\). Define the finite signed scalar measure

\[
\begin{aligned}
d\sigma(E)={}&
\frac12e^{-2\pi}\delta_{-1}
+\frac12e^{2\pi}\delta_1\\
&-\mathbf1_{(-1,1)}(E)\,
\pi e^{2\pi E}
\frac{J_1(2\pi\sqrt{1-E^2})}{\sqrt{1-E^2}}\,dE.
\end{aligned}
\tag{2}
\]

The continuous density has finite endpoint limits. The cited Bessel-integral calculation gives the exact identity

\[
\int e^{-2\pi yE}\,d\sigma(E)
=\cosh\!\left(2\pi\sqrt{y^2-2y}\right).
\tag{3}
\]

The right side is interpreted by its entire power series, so the square root introduces no branch ambiguity. Set

\[
\xi=\sigma\otimes\delta_0
-\frac12\delta_{(0,1)}
-\frac12\delta_{(0,-1)},
\qquad
q=e^{-\pi},
\]

\[
\mu=(T_4)_*\xi-q(T_3)_*\xi,
\tag{4}
\]

where \(T_h\) adds \(h\) to energy. Then \(\mu\) is finite, real signed, and supported in \([2,5]\times\{0,\pm1\}\). Its nonzero-spin energies are \(3,4\), so its support is pure.

Write

\[
h(y)=e^{-6\pi y}(e^{-2\pi y}-q),
\qquad
B(x,y)=\cosh\!\left(2\pi\sqrt{y^2-2y}\right)-\cos(2\pi x).
\]

Equations (2)–(4) give

\[
\Theta_\mu(x,y)=h(y)B(x,y).
\tag{5}
\]

At \(y=v=1/2\), \(h(v)=0\). On the circle

\[
\mathcal C=\{(x,y):x^2+y^2=2y,\ y>0\},
\tag{6}
\]

one has \(y^2-2y=-x^2\), and consequently \(B(x,y)=0\). This circle is the \(S\)-image of the height-\(1/2\) line.

## Exponential convolution

Let \(\gamma\) be the positive scalar measure

\[
d\gamma(E,J)=e^{2\pi rE}\mathbf1_{\{E\ge0\}}\,dE\,\delta_0(dJ),
\qquad r=\frac14,
\]

and define the ordinary signed energy convolution

\[
\nu=-\mu *_E\gamma.
\tag{7}
\]

Convolution with this scalar measure preserves spin and can only increase energy. Thus \(\nu\) is pure and supported in \(E\ge2\), with spins \(0,\pm1\). It is locally finite and absolutely continuous in energy in each of these sectors. If \(\mu_J\) is the spin-\(J\) part of \(\mu\), a density is

\[
f_J(E)
=-\int_{\{u\le E\}}e^{2\pi r(E-u)}\,d\mu_J(u).
\tag{8}
\]

Endpoint values of these densities have no effect on the measure. For \(y>r\), absolute Fubini is justified by

\[
\int e^{-2\pi yE}\,d|\nu|(E,J)
\le
\frac{\displaystyle\int e^{-2\pi yu}\,d|\mu|(u,J)}
{2\pi(y-r)}
<\infty.
\tag{9}
\]

It follows that

\[
\Theta_\nu(x,y)
=-\frac{\Theta_\mu(x,y)}{2\pi(y-r)}
\qquad(y>r).
\tag{10}
\]

In particular, \(\Theta_\nu\) vanishes on the whole warm line and on the part of \(\mathcal C\) above height \(r\).

For every \(E>5\), the integral in (8) includes all of \(\mu_J\). Define

\[
\ell_J(r)=\int e^{-2\pi ru}\,d\mu_J(u).
\]

Then

\[
f_J(E)=-\ell_J(r)e^{2\pi rE}
\qquad(E>5).
\tag{11}
\]

The three coefficients are explicit:

\[
\ell_0(r)=h(r)\cos\!\left(\frac{\pi\sqrt7}{2}\right),
\qquad
\ell_1(r)=\ell_{-1}(r)=-\frac12h(r).
\tag{12}
\]

Here \(h(r)>0\), because \(r<v\), and

\[
\pi<\frac{\pi\sqrt7}{2}<\frac{3\pi}{2}.
\]

Therefore all three numbers \(-\ell_J(r)\) are strictly positive. Thus \(\nu\) has positive exponential densities above energy \(5\); its negative part is confined to \([2,5]\times\{0,\pm1\}\).

There is also a uniform bound on that compact interval. With

\[
K=e^{3\pi/2}\|\mu\|_{\mathrm{TV}}<\infty,
\tag{13}
\]

equation (8) gives

\[
|f_J(E)|\le K
\qquad(2\le E\le5,\ J=0,\pm1).
\tag{14}
\]

Indeed, every contributing \(u\) lies between \(2\) and \(E\), so \(e^{2\pi r(E-u)}\le e^{2\pi r(5-2)}=e^{3\pi/2}\).

## Positive circle average

For \(R>0\), let

\[
\rho_R
=\sum_{m,n\in\mathbb Z}
\delta_{\left((m^2/R^2+n^2R^2)/2,\;mn\right)}.
\tag{15}
\]

Each summand is pure, since

\[
\frac{m^2/R^2+n^2R^2}{2}\ge|mn|.
\]

Its primary transform is the circle theta sum

\[
\Theta_R(x,y)
=\sum_{m,n\in\mathbb Z}
\exp\!\left[-\pi y(m^2/R^2+n^2R^2)+2\pi imnx\right].
\tag{16}
\]

This is \(T\) invariant term by term. For clarity, its \(S\) law follows directly from two-dimensional Poisson summation. The Gaussian matrix is

\[
Q=
\begin{pmatrix}
y/R^2&-ix\\
-ix&yR^2
\end{pmatrix},
\qquad \det Q=x^2+y^2.
\]

The real part of \(Q\) is positive definite. Its inverse, followed by interchanging the two integer summation coordinates, is the Gaussian matrix at \(S(x+iy)\). Hence

\[
\Theta_R(S\tau)=|\tau|\,\Theta_R(\tau),
\]

and \(F_{\rho_R}=\sqrt y\,\Theta_R\) is \(S\) invariant.

Use the explicit probability average

\[
\rho=\frac25\int_{3/2}^{4}\rho_R\,dR.
\tag{17}
\]

It is a positive locally finite ordinary measure. On this compact radius interval,

\[
\frac{m^2}{R^2}+n^2R^2
\ge\frac{m^2}{16}+\frac94n^2,
\]

so the Gaussian sum converges uniformly in \(R\) at every positive temperature. Thus \(P_\rho(y)<\infty\) for every \(y>0\), and integrating the preceding identities proves full \(S,T\) invariance of \(F_\rho\). Local finiteness also follows directly: only finitely many pairs \((m,n)\) can contribute below any fixed energy, uniformly over these radii.

The atom \((m,n)=(0,0)\) gives \(\rho(\{(0,0)\})=1\). No other pair can contribute to that atom.

For each of the three sectors \(J=0,\pm1\), the measure \(\rho_J\) dominates Lebesgue measure on \([2,5]\) with the same explicit lower bound:

\[
\rho_J(dE)\ge\frac15\mathbf1_{[2,5]}(E)\,dE.
\tag{18}
\]

For \(J=0\), retain only \((m,n)=(0,\pm1)\). Their energy is \(E=R^2/2\), and the inverse radii \(\sqrt{2E}\), for \(2\le E\le5\), lie strictly inside \([3/2,4]\). Their combined density is

\[
\frac{4/5}{R}\ge\frac15,
\]

since \(R\le4\).

For \(J=1\), retain \((m,n)=(1,1),(-1,-1)\); for \(J=-1\), retain \((1,-1),(-1,1)\). Their energy is

\[
E=\frac{R^2+R^{-2}}2.
\]

The inverse branch \(R(E)=\sqrt{E+\sqrt{E^2-1}}\) maps \([2,5]\) strictly inside \([3/2,4]\). Its derivative satisfies

\[
\frac{dE}{dR}=R-R^{-3}\in(0,4),
\]

so the combined density in either sector is

\[
\frac{4/5}{R-R^{-3}}\ge\frac15.
\]

All omitted contributions to \(\rho\) are positive, proving (18).

## Positive spectrum and exact abscissa

Choose the explicit half-integer

\[
C=\lceil5K\rceil+\frac12,
\qquad
\lambda=C\rho+\nu.
\tag{19}
\]

On \([2,5]\) in spins \(0,\pm1\), equations (14) and (18) give a density at least \(C/5-K>0\), apart from additional positive measure. Outside that region, \(\nu\ge0\). Every other spin sector comes entirely from \(C\rho\). Therefore \(\lambda\ge0\).

The measure is locally finite and pure. Since \(\nu\) is supported above energy \(2\),

\[
\lambda(\{(0,0)\})=C.
\tag{20}
\]

This is a noninteger coefficient, and the exact nonvacuum gap is zero.

For \(y>r\), equations (9) and (17) imply \(P_\lambda(y)<\infty\). Conversely, in each of the three occupied tail sectors, (11) supplies a strictly positive multiple of \(e^{2\pi rE}\,dE\) for \(E>5\). Hence

\[
P_\lambda(y)\ge
(-\ell_J(r))
\int_5^\infty e^{-2\pi(y-r)E}\,dE
=\infty
\qquad(0<y\le r).
\tag{21}
\]

Thus the thermal abscissa is exactly \(r=1/4\), with divergence also at the boundary.

## Accessible crossing and identical trace

The warm line lies inside the convergence region. By (5) and (10),

\[
\Theta_\nu(x,v)=0
\qquad(x\in\mathbb R),
\]

and therefore

\[
F_\lambda(x+iv)=C F_\rho(x+iv)
\qquad(x\in\mathbb R).
\tag{22}
\]

The equality is spin resolved as well:

\[
\int e^{-2\pi vE}\,d\lambda_J(E)
=C\int e^{-2\pi vE}\,d\rho_J(E)
\qquad(J\in\mathbb Z).
\tag{23}
\]

This follows directly from the common factor \(h(v)=0\) in each occupied spin transform of \(\mu\), followed by (10); absolute convergence also permits Fourier uniqueness.

If \(\tau=x+iv\), its transformed height is

\[
\operatorname{Im}(S\tau)
=\frac{v}{x^2+v^2}.
\]

This exceeds \(r=1/4\) precisely when \(|x|<\sqrt7/2\). For those \(x\), the transformed point lies on (6), both spectral integrals converge absolutely, and \(\Theta_\nu(S\tau)=0\). Combining this with the modularity of \(F_\rho\) proves (1).

No all-\(x\) spectral crossing assertion is made. At \(|x|\ge\sqrt7/2\), the transformed height is at most \(r\), so the defining primary integral for \(\lambda\) is not absolutely convergent there. Analytically continuing the zero restricted expression in (10) does not turn it into a convergent spectral integral. Indeed, if one assumed absolute spectral crossing at every real \(x\) on a horizontal line, the transformed heights approaching zero would already imply all-temperature convergence.

## Prescribed-vacuum scope

The construction is homogeneous: \(\lambda\) contains only pure nonvacuum spectral mass and does not supply the prescribed vacuum.

Suppose a positive prescribed-vacuum spectrum is already available with a finite cap at some \(s>1/4\) and horizontal crossing on an interval where the construction above is accessible. Adding \(\varepsilon\lambda\), for any \(\varepsilon>0\), keeps its vacuum term unchanged, preserves positivity, purity, integer spin, and crossing on that common interval, and leaves a finite cap at \(s\). The added positive tail forces divergence for every \(y\le1/4\). If a specified numerical cap has strict slack, \(\varepsilon\) can be chosen sufficiently small to retain it.

This is a conditional preservation statement, not an existence proof for the prescribed-vacuum baseline. The addition also introduces an \(E=0\) primary and continuous mass, so it destroys any positive exact gap and does not preserve an integer atomic spectrum.

Consequently, positivity, purity, integer spin, one thermal cap, and accessible horizontal crossing alone do not propagate thermal convergence in the broader ordinary-measure class. The example does not settle propagation with the actual target's discrete positive integer multiplicities and positive exact gap. It also does not contradict the [atomic-circle uniqueness theorem](../curve-propagation/atomic-curve.md), because the continuous component is nonzero.
