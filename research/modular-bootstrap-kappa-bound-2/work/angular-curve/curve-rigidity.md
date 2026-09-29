# Horizontal crossing and analytic propagation

Crossing on an open interval of one horizontal line extends to the whole line by holomorphic continuation. It does not propagate to full modularity from analyticity, purity, integer spin, thermal convergence, and the modular group relations alone: the explicit signed ordinary-measure construction below satisfies all those properties and crossing on the whole line, but fails full S invariance.

The counterexample has a continuous energy component and signed coefficients. It is not a positive discrete integer spectrum and does not settle whether that stronger class admits a nonmodular solution with the exact target vacuum. This distinction is essential for the [research problem](../../input/problem.md).

## Continuation along the curve

Fix \(v>0\). For a primary measure with pure support \(E\ge|J|\), integer spin, and absolute thermal convergence at every positive temperature, its chiral transform is holomorphic on \(\mathbb H\times\mathbb H\):

\[
\Theta(z,w)=\int
e^{\pi i[z(E+J)+w(E-J)]}\,d\mu(E,J).
\]

Indeed, the integrand is bounded in absolute value by
\(e^{-2\pi E\min(\operatorname{Im}z,\operatorname{Im}w)}\).
The reduced transform

\[
\mathcal F(z,w)=
\left(\frac{z+w}{2i}\right)^{1/2}\Theta(z,w)
\]

uses the holomorphic square-root branch on the right half-plane. Adding the finite actual-vacuum expression preserves holomorphy. The physical slice is \((z,w)=(x+iy,-x+iy)\).

Consequently

\[
\mathcal R_v(\zeta)=
\mathcal F(\zeta+iv,-\zeta+iv)
-
\mathcal F\!\left(
-\frac1{\zeta+iv},-\frac1{-\zeta+iv}
\right)
\tag{1}
\]

is holomorphic on \(|\operatorname{Im}\zeta|<v\). If the physical crossing residual vanishes on any nonempty open real interval, the one-variable identity theorem gives \(\mathcal R_v=0\) throughout that strip and, in particular, on the entire real line.

This is an identity on one complex curve in a two-variable holomorphic domain. The identity theorem by itself does not give a two-dimensional open set. The counterexample below also retains global T invariance, so invoking the relations \(S^2=(ST)^3=1\) cannot bridge that gap in the signed ordinary-measure class.

## A circle kernel

Define the real analytic, T-periodic function

\[
B_v(x,y)=
\cosh\!\left(2\pi\sqrt{y^2-y/v}\right)-\cos(2\pi x).
\tag{2}
\]

The first term means its entire power series
\[
\sum_{k\ge0}\frac{(2\pi)^{2k}(y^2-y/v)^k}{(2k)!},
\]
so no square-root branch choice is involved.

The S image of \(x+iv\) has coordinates

\[
x'=-\frac{x}{x^2+v^2},\qquad
y'=\frac{v}{x^2+v^2},\qquad
(x')^2+(y')^2=y'/v.
\tag{3}
\]

Thus \(B_v(x',y')=0\): on that circle the first term in (2) is \(\cos(2\pi x')\). Periodicity also makes it vanish on every integer translate of that circle.

## Ordinary measure inverse

Put \(c=1/(2v)\). The first term of (2) is the Laplace transform of the finite real signed measure

\[
\begin{aligned}
d\sigma_v(E)
={}&\frac12e^{-\pi/v}\delta_{-1}
+\frac12e^{\pi/v}\delta_1\\
&-\mathbf1_{(-1,1)}(E)\,
\frac{\pi}{2v}e^{\pi E/v}
\frac{J_1((\pi/v)\sqrt{1-E^2})}{\sqrt{1-E^2}}\,dE.
\end{aligned}
\tag{4}
\]

In particular,

\[
\int_{-1}^1e^{-2\pi yE}\,d\sigma_v(E)
=\cosh\!\left(2\pi\sqrt{y^2-y/v}\right).
\tag{5}
\]

The continuous density has finite limits at both endpoints, since \(J_1(t)/t\to1/2\) as \(t\to0\). No derivative of a delta or other distributional spectrum is used.

Here is a direct derivation. For \(L>0\), spherical integration and analytic continuation give

\[
\int_{-L}^L e^{su}
J_0\!\left(c\sqrt{L^2-u^2}\right)\,du
=\frac{2\sinh(L\sqrt{s^2-c^2})}{\sqrt{s^2-c^2}}.
\tag{6}
\]

One can see this by integrating
\(\exp(Ls\,\omega_3+iLc\,\omega_1)\) over the unit two-sphere. Integration in the azimuthal angle gives the left side times \(2\pi/L\); integration after aligning a real exponent vector gives the right side times the same factor, with complex vectors then covered by analyticity. All apparent square-root singularities are removable in the displayed power series.

Differentiate (6) in \(L\), using \(J_0'=-J_1\). The endpoint terms give \(2\cosh(Ls)\), so

\[
\cosh(L\sqrt{s^2-c^2})
=\cosh(Ls)
-\frac{Lc}{2}\int_{-L}^L
e^{su}\frac{J_1(c\sqrt{L^2-u^2})}{\sqrt{L^2-u^2}}\,du.
\tag{7}
\]

Set \(L=2\pi\), \(s=y-c\), and \(E=-u/(2\pi)\). Equation (7) becomes exactly (4)–(5), including the endpoint coefficients.

Define a finite signed measure with only three spin sectors by

\[
\nu_v=
\sigma_v(dE)\,\delta_0(dJ)
-\frac12\delta_{(0,1)}
-\frac12\delta_{(0,-1)}.
\tag{8}
\]

Its transform is \(B_v\). It is not yet pure because its scalar energy interval includes negative energies and its nonzero spins have energy zero. A translation in energy will fix both issues.

## Counterexample with any positive signed gap

Fix any \(b>0\) and \(d>0\), and put

\[
A=b+1,\qquad q=e^{-2\pi dv}\in(0,1).
\]

Let \(T_h\) translate energy by \(h\), leaving spin unchanged, and set

\[
\mu=(T_{A+d})_*\nu_v-q(T_A)_*\nu_v.
\tag{9}
\]

Its primary transform and reduced transform are

\[
\Theta_\mu(x,y)
=e^{-2\pi Ay}\bigl(e^{-2\pi dy}-q\bigr)B_v(x,y),
\qquad
F_\mu(x+iy)=\sqrt y\,\Theta_\mu(x,y).
\tag{10}
\]

The measure has the following exact properties.

* It is a finite real signed ordinary measure supported on a compact energy interval, with only \(J=0,\pm1\), and is even in spin.
* Its support is pure. Scalar energies are at least \(A-1=b>0\), while nonzero-spin energies are \(A\) and \(A+d\), both greater than one.
* Its exact signed gap is \(b\). The atom at \((b,0)\) has coefficient \(-q e^{-\pi/v}/2\), which cannot be canceled by the translated measure with lower endpoint \(b+d\).
* It has absolute thermal convergence for every positive temperature, and its primary chiral transform is entire in both variables.
* It is globally T invariant.
* It has a nonzero continuous component and negative coefficients. It therefore fails discreteness, positive multiplicity, and integer multiplicity as required by the actual target class.

At \(y=v\), the scalar prefactor in (10) vanishes. At the S image of that line, \(B_v\) vanishes by (3). Hence

\[
F_\mu(x+iv)=F_\mu(S(x+iv))=0
\qquad(x\in\mathbb R).
\tag{11}
\]

Nevertheless, full S invariance fails. At \(x=0\), expansion of (2) at \(y=0\) gives

\[
B_v(0,y)=-\frac{2\pi^2}{v}y+O(y^2),
\]

and therefore

\[
F_\mu(iy)
=-\frac{2\pi^2}{v}(1-q)y^{3/2}+O(y^{5/2}).
\tag{12}
\]

Its positive gap and finite total variation instead imply

\[
|F_\mu(i/y)|
\le \|\mu\|_{\rm TV}\,y^{-1/2}e^{-2\pi b/y}.
\tag{13}
\]

The nonzero polynomial leading term in (12) cannot equal (13) for all sufficiently small \(y\). This proves nonmodularity.

## Fifth thermal derivative

At \(v=1/2\), the modular group relations and horizontal crossing force the first and third log-temperature derivatives at \(i\) to vanish; the [positive-spectrum bound](low-bulk.md) proves this local consequence and applies it to the actual vacuum. The present signed example shows that the same analytic and group assumptions do not force the fifth derivative to vanish.

For this value of \(v\), retain \(q=e^{-\pi d}\) and define

\[
P(y)=\sqrt y\,e^{-2\pi Ay}(e^{-2\pi dy}-q).
\tag{14}
\]

Near \(y=1\),

\[
\begin{aligned}
B_{1/2}(0,y)
&=\cos\!\left(2\pi\sqrt{1-(y-1)^2}\right)-1\\
&=-\frac{\pi^2}{2}(y-1)^4+O((y-1)^6).
\end{aligned}
\tag{15}
\]

Writing \(R_\mu(z)=F_\mu(z)-F_\mu(Sz)\) and \(y=e^t\), equations (10) and (15) give

\[
R_\mu(ie^t)
=-\pi^2\bigl[P'(1)+2P(1)\bigr]t^5+O(t^7).
\tag{16}
\]

The odd remainder follows also from \(R_\mu(ie^{-t})=-R_\mu(ie^t)\). Its leading coefficient is nonzero. Indeed,

\[
P(1)=e^{-2\pi A}q(q-1)\ne0,\qquad
\frac{P'(1)+2P(1)}{P(1)}
=\frac52-2\pi A+\frac{2\pi d}{e^{\pi d}-1}.
\tag{17}
\]

Since \(A=b+1>1\) and \(2\pi d/(e^{\pi d}-1)<2\), the last expression is strictly less than \(9/2-2\pi A<0\). Thus the first and third odd thermal derivatives vanish in this example, while the fifth does not. This sharpens the limit of propagation in the signed ordinary-measure class; it makes no assertion that fifth-order rigidity fails for the positive discrete integer class.

## Consequence and remaining question

The signed construction proves that an entire horizontal crossing identity, global T invariance, pure support, positive gap, integer spin, thermal absolute convergence, and full chiral analyticity do not alone force full S invariance. A proof for the physical class must use additional information such as positivity or discrete integer multiplicities in an essential way.

The example is homogeneous and does not contain the prescribed vacuum. Adding it to any available fully modular background preserves that background's vacuum and horizontal crossing but creates a signed continuous spectral perturbation. This observation does not produce a positive discrete counterexample.

The fixed-\(a\), positive integer question remains unresolved here: either a construction of an actual-vacuum spectrum satisfying the entire angular curve but failing full modularity, or a rigidity theorem using the missing physical hypotheses, would be new. No finite-\(M\) limit or numerical angular fit is used in the counterexample.

As a supplementary normalization check, direct 60-digit numerical quadrature of (4) was compared with (5) at \(v=1/2,1.3\) and \(y=0.1,0.8,2\), with absolute discrepancies below \(6\times10^{-57}\). The S-circle identity was checked at \(x=0,0.3,5\). These calculations are only sanity checks; equations (3) and (6)–(7) give the analytic proof.
