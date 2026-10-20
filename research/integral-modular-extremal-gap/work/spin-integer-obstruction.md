# Integer-spin quadrature and the limit of a global Weil projection

Date: 2026-10-20. Status: analytic theorem and obstruction, with no numerical search. For every fixed polynomial degree in \(J^2\), integer-spin positivity implies positivity of the complete vacuum-weighted angular average throughout \(E\ge \kappa a\), once \(a\) is sufficiently large. The threshold may depend on the degree and on \(\kappa>0\). A growing degree is not covered; an explicit counterexample shows that no degree-independent assertion is possible. A separate Weil identity rules out simultaneous global \(S\)-oddness and \(T\)-invariance, including approximate \(T\)-invariance in \(L^2\). It does not rule out a functional represented in the quotient by \(T-1\).

The notation and complete vacuum weight are those of [spin-functional.md](spin-functional.md). No new spectral bound, global positive Fourier eigenfunction, or large-degree asymptotic certificate is claimed here.

## Exact moment criterion

Fix \(a>2\) and \(E>0\). Set \(m=\lfloor E\rfloor\), and normalize the positive angular measure

\[
d\mu_{a,E}(J)=
\frac{D_a(E+J)D_a(E-J)}
{Z_{a,E}\sqrt{E^2-J^2}}\,dJ,\qquad -E<J<E,
\]

\[
D_a(v)=\cosh(2\pi\sqrt{av})-\cosh(2\pi\sqrt{(a-2)v}).
\tag{1}
\]

Its density is positive in the open interval. For a fixed nonnegative integer \(d\), the following statements are equivalent:

* Every real polynomial \(P\) of degree at most \(d\) with \(P(j^2)\ge0\) for \(j=0,\ldots,m\) satisfies \(\int P(J^2)\,d\mu_{a,E}\ge0\).
* There are weights \(w_j\ge0\) with
  \[
  \sum_{j=0}^m w_j j^{2k}
  =\int J^{2k}\,d\mu_{a,E}(J),
  \qquad k=0,\ldots,d.
  \tag{2}
  \]

Indeed, the first assertion is the dual-cone condition for the moment vector to belong to the finitely generated cone of the evaluation vectors \((1,j^2,\ldots,j^{2d})\). Finite-dimensional separation proves necessity, and (2) proves sufficiency. The equation for \(k=0\) makes the weights a probability distribution.

For \(d=1\), this reduces to the condition that the weighted second moment lies in \([0,m^2]\), exactly the mechanism used for the affine spin lift. For \(d=2\), write \(M_k=\int J^{2k}\,d\mu_{a,E}\). When \(m\ge1\), the complete condition is

\[
0\le M_1\le m^2,\qquad M_2\le m^2M_1,
\]

\[
M_2\ge \bigl(j^2+(j+1)^2\bigr)M_1-j^2(j+1)^2
\quad(0\le j<m).
\tag{3}
\]

These are the lower and upper edges of the convex hull of \((j^2,j^4)\). Thus higher-degree angular lifting has an exact finite moment test; positivity at the integer nodes alone is not a general interpolation principle.

## Uniform fixed-degree theorem

**Theorem.** Fix \(\kappa>0\) and a nonnegative integer \(d\). There exists \(a_0(\kappa,d)\) such that, for every \(a\ge a_0(\kappa,d)\) and every real \(E\ge\kappa a\), the measure (1) has an exact positive quadrature (2), using at most \(d+1\) allowed integer spins.

Consequently, for any family

\[
K_a(E,J)=\sum_{k=0}^d A_{k,a}(E)J^{2k},
\tag{4}
\]

integer-spin positivity at every allowed \(J\) implies

\[
\int K_a(E,J)\,d\mu_{a,E}(J)\ge0
\quad\text{for every }E\ge\kappa a,\quad a\ge a_0(\kappa,d).
\tag{5}
\]

The coefficients in (4) may depend arbitrarily on \(a\) and \(E\). Their sizes do not enter the theorem, because the quadrature is exact.

### Uniform Gaussian limit

Put

\[
L=\sqrt{aE},\qquad s=\frac{E}{\sqrt L}
=E^{3/4}a^{-1/4},\qquad J=su,\qquad y=\frac{u}{\sqrt L}.
\tag{6}
\]

The interval \(|J|<E\) becomes \(|u|<\sqrt L\). Factoring the hyperbolic-cosine difference gives the exact identity

\[
D_a(E(1+y))
=\frac12 e^{2\pi L\sqrt{1+y}}
\bigl(1-e^{-d_{a,E}\sqrt{1+y}}\bigr)
\bigl(1-e^{-b_{a,E}\sqrt{1+y}}\bigr),
\]

\[
d_{a,E}=2\pi L\bigl(1-\sqrt{1-2/a}\bigr),\qquad
b_{a,E}=2\pi L\bigl(1+\sqrt{1-2/a}\bigr).
\tag{7}
\]

Here \(d_{a,E}\) is a scalar parameter and is unrelated to the fixed polynomial degree \(d\). On \(E\ge\kappa a\),

\[
L\ge a\sqrt\kappa,\qquad
d_{a,E}\ge2\pi\sqrt\kappa,\qquad
b_{a,E}\ge2\pi L.
\tag{8}
\]

After removing a positive common constant, the pushforward of (1) has density

\[
e^{\Psi_L(u)}
\frac{B_{a,E}(u)}{\sqrt{1-u^2/L}}\,
\mathbf 1_{\{|u|<\sqrt L\}}\,du,
\]

\[
\Psi_L(u)=2\pi L\!
\left(\sqrt{1+u/\sqrt L}+\sqrt{1-u/\sqrt L}-2\right),
\]

\[
B_{a,E}(u)=
\prod_{\epsilon=\pm1}
\bigl(1-e^{-d_{a,E}\sqrt{1+\epsilon u/\sqrt L}}\bigr)
\bigl(1-e^{-b_{a,E}\sqrt{1+\epsilon u/\sqrt L}}\bigr).
\tag{9}
\]

The elementary inequality

\[
\sqrt{1+y}+\sqrt{1-y}\le2-\frac{y^2}{4},
\qquad |y|\le1,
\tag{10}
\]

implies \(\Psi_L(u)\le-\pi u^2/2\). For example, the second derivative of the left side is at most \(-1/2\), which proves (10) by integration from zero. On each compact \(u\)-interval,

\[
\Psi_L(u)\longrightarrow-\frac{\pi u^2}{2}
\tag{11}
\]

uniformly for all \(E\ge\kappa a\) as \(a\to\infty\).

The null factors have the same uniformity. For \(t>0\) and \(|y|\le1/2\),

\[
\left|\frac{d}{dy}\log(1-e^{-t\sqrt{1+y}})\right|
=\frac{t}{2\sqrt{1+y}(e^{t\sqrt{1+y}}-1)}
\le\frac{1}{2(1+y)}\le1.
\tag{12}
\]

Thus \(B_{a,E}(u)/B_{a,E}(0)\to1\) uniformly on compact \(u\)-intervals, regardless of the size of \(E/a\). Also, (8) bounds \(B_{a,E}(0)\) below by a positive constant depending only on \(\kappa\), for \(a\ge4\).

For a uniform moment bound, split the domain at \(|u|=\sqrt L/2\). On the inner part, the arcsine denominator is bounded below by \(\sqrt3/2\), and (10) supplies Gaussian domination. On the outer part, \(B_{a,E}\le1\), and for every fixed \(k\ge0\),

\[
\int_{\sqrt L/2<|u|<\sqrt L}
\frac{|u|^{2k}e^{\Psi_L(u)}}{\sqrt{1-u^2/L}}\,du
\le \pi L^{k+1/2}e^{-\pi L/8}.
\tag{13}
\]

Since \(L\ge a\sqrt\kappa\), this tends to zero uniformly. Equations (11)–(13), including the normalization integral, prove

\[
\sup_{E\ge\kappa a}
\left|
\int (J/s)^{2k}\,d\mu_{a,E}(J)
-\frac{(2k-1)!!}{\pi^k}
\right|\longrightarrow0
\tag{14}
\]

for every fixed \(k\), with the value \(1\) at \(k=0\). The limiting real variable is Gaussian with variance \(1/\pi\). This is a limit for the complete weight (1), including both null factors.

### Positive quadrature on the spin grid

Let \(\xi_0,\ldots,\xi_d>0\) be the \(d+1\) Gauss–Laguerre nodes for the square of that Gaussian, and let \(\omega_i>0\) be their normalized weights. More explicitly, if \(\chi_i\) are the roots of \(L_{d+1}^{(-1/2)}\), take \(\xi_i=2\chi_i/\pi\). These weights match all moments through degree \(2d+1\), hence in particular through degree \(d\):

\[
\sum_{i=0}^d\omega_i\xi_i^k
=\frac{(2k-1)!!}{\pi^k},
\qquad k=0,\ldots,d.
\tag{15}
\]

Only the usual finite Gaussian-quadrature construction is needed: divide by the degree-\(d+1\) orthogonal polynomial to prove exactness; the weight at a node equals the positive integral of the square of its Lagrange cardinal polynomial. Its roots are positive and distinct because the squared-Gaussian measure has positive density on \((0,\infty)\).

Round \(s\sqrt{\xi_i}\) to the nearest integer \(j_i\), and put

\[
\xi_{i,a,E}=\frac{j_i^2}{s^2}.
\tag{16}
\]

The convergence \(\xi_{i,a,E}\to\xi_i\) is uniform on the whole exterior region because

\[
s\ge\kappa^{3/4}\sqrt a.
\tag{17}
\]

For sufficiently large \(a\), the rounded nodes are distinct and allowed:

\[
0\le j_i\le\lfloor E\rfloor,
\qquad
\frac{j_i}{E}
\le\frac{\sqrt{\xi_i}}{\sqrt L}+\frac{1}{2E}
\longrightarrow0
\tag{18}
\]

uniformly. Solve the square Vandermonde system

\[
\sum_{i=0}^d w_{i,a,E}\xi_{i,a,E}^k
=\int (J/s)^{2k}\,d\mu_{a,E}(J),
\qquad k=0,\ldots,d.
\tag{19}
\]

The matrix converges uniformly to the fixed invertible matrix in (15), while the right side converges uniformly by (14). Therefore \(w_{i,a,E}\to\omega_i\) uniformly. All weights are strictly positive for sufficiently large \(a\). Multiplying the \(k\)-th identity by \(s^{2k}\) gives (2) and proves the theorem.

This argument gives existence of \(a_0(\kappa,d)\), not an effective estimate useful when \(d\) grows with \(a\). Nevertheless it closes the full exterior angular-positivity step, rather than only a compact range of \(E/a\), for every fixed polynomial spin degree. A reflected-rate theorem still needs its separate interior contour estimate and an explicit hypothesis about the retained vacuum exponential rate.

## Failure with unrestricted degree

Fix \(E_0>0\), set \(m=\lfloor E_0\rfloor\), and let \(\mu\) be any probability measure on \([-E_0,E_0]\) with positive density in its interior. The actual measure (1) is one example. Define

\[
R(u)=u\prod_{j=1}^m(u-j^2)^2.
\tag{20}
\]

This polynomial is nonnegative on \([0,E_0^2]\), vanishes at every allowed integer-spin node, and has positive \(\mu\)-average. Choose

\[
0<\varepsilon<\int R(J^2)\,d\mu(J),\qquad
P(u)=\varepsilon-R(u).
\tag{21}
\]

Then \(P(j^2)=\varepsilon>0\) at every allowed integer spin, whereas

\[
\int P(J^2)\,d\mu(J)<0.
\tag{22}
\]

The degree in \(J^2\) is \(2m+1\). If \(E_0=m\) is a positive integer, the nonnegative polynomial

\[
R(u)=u(m^2-u)\prod_{j=1}^{m-1}(u-j^2)^2
\tag{23}
\]

has the same property with degree \(2m\).

There is even a polynomial that is strictly positive at every integer \(J\), including integers outside the chosen circle, while its angular average on that circle is negative. Take

\[
P_{\rm grid}(u)
=\varepsilon+
u\bigl(u-(m+1)^2\bigr)\prod_{j=1}^m(u-j^2)^2
\tag{24}
\]

with sufficiently small \(\varepsilon>0\). Its nonconstant term is zero at \(J=0,\ldots,m+1\), positive at larger integer \(|J|\), and strictly negative at almost every \(|J|<E_0\). This observation concerns the spin sign condition; it does not make the resulting function Fourier odd.

### Fourier-odd realization on one energy circle

The counterexample (21) can also be realized on the chosen circle by a real, entire, Schwartz Fourier-odd function with the required coordinate symmetries. This shows that Fourier oddness alone cannot restore a pointwise angular implication at unrestricted degree.

Use the Fourier convention \(\widehat f(y)=\int f(x)e^{-2\pi i x\cdot y}\,dx\), polar coordinates \(x=(r\cos\theta,r\sin\theta)\), and

\[
H_\ell(x)=r^\ell\cos(\ell\theta).
\]

The Laguerre–Gaussian eigenfunction identity is

\[
\widehat{\left[
H_\ell(x)L_n^{(\ell)}(2\pi r^2)e^{-\pi r^2}
\right]}
=(-i)^\ell(-1)^n
H_\ell(y)L_n^{(\ell)}(2\pi|y|^2)e^{-\pi|y|^2}.
\tag{25}
\]

This is the rescaled real-harmonic form of the standard Laguerre–Gaussian Fourier basis; see [Pei and Liu, Section 1.3](https://systems.caltech.edu/dsp/students/clliu/Files/EigFT.pdf). It also follows directly by applying Fourier transformation to

\[
\sum_{n\ge0}z^nL_n^{(\ell)}(2\pi r^2)e^{-\pi r^2}
=(1-z)^{-\ell-1}
\exp\!\left[-\pi r^2\frac{1+z}{1-z}\right]
\tag{26}
\]

and using the Fourier transform of a harmonic polynomial times a Gaussian.

On \(r^2=2E_0\), every degree-\(d\) polynomial \(P(J^2)\) has the finite expansion

\[
P(E_0^2\cos^2 2\theta)=\sum_{k=0}^d c_k\cos(4k\theta).
\tag{27}
\]

For each \(k\), put \(\ell=4k\). Choose \(n=1\), unless \(4\pi E_0=\ell+1\), in which case choose \(n=3\). The relevant radial factor is nonzero, because

\[
L_1^{(\ell)}(z)=\ell+1-z,\qquad
L_3^{(\ell)}(\ell+1)=-\frac{2(\ell+1)}3.
\tag{28}
\]

Scale the chosen function in (25) so that its restriction to the circle is \(c_k\cos(4k\theta)\), and sum. Every summand has Fourier eigenvalue \(-1\), is even in each coordinate, and is invariant under coordinate exchange. The resulting function agrees exactly with \(P(J^2)\) on that circle. Gaussian decay also permits the exponentially weighted Fourier interchange used for the complete vacuum identity.

This is a fixed-circle construction. It does **not** prove integer-spin positivity at every other energy, and therefore is not a spectral certificate. Together with the uniform fixed-degree theorem, it separates two issues: fixed degree has an eventual positive quadrature throughout the exterior; unrestricted degree can violate the angular implication even within the analytic Fourier-odd class.

## Global Weil projection

Define the split Fourier and chirp operators

\[
(Sf)(y)=
\int_{\mathbb R^2}f(x)e^{-2\pi i(x_1y_1-x_2y_2)}\,dx,
\qquad
(Tf)(x)=e^{\pi i(x_1^2-x_2^2)}f(x)
=e^{2\pi iJ(x)}f(x).
\tag{29}
\]

On functions even in the second coordinate, \(S\) agrees with the ordinary two-dimensional Fourier transform. Both operators act continuously on Schwartz functions and tempered distributions and are unitary on \(L^2\). If \(Rf(x)=f(-x)\), then

\[
S^2=R,\qquad (ST)^3=R.
\tag{30}
\]

For completeness, in one dimension the operators \(F_+\) with kernel \(e^{-2\pi ixy}\) and \(T_+\) with multiplier \(e^{\pi ix^2}\) satisfy

\[
(F_+T_+)^3=e^{i\pi/4}R.
\]

The Fresnel integral, interpreted by Gaussian regularization, gives this identity directly. The second coordinate in (29) is its complex conjugate and has phase \(e^{-i\pi/4}\); the two phases cancel. This proves (30), including its distributional extension.

### Exact and quantitative obstruction

If a tempered distribution satisfies

\[
Sf=-f,\qquad Tf=f,
\tag{31}
\]

then \((ST)^3f=-f\), whereas \(S^2f=f\). Equation (30) therefore forces \(f=0\). More generally a simultaneous scalar eigenvector with \(Sf=-f\) and \(Tf=\zeta f\) must have \(\zeta^3=-1\).

There is a uniform quantitative version. If \(f\in L^2\) satisfies \(Sf=-f\), then

\[
\boxed{\ \|(T-I)f\|_2\ge\|f\|_2.\ }
\tag{32}
\]

Indeed, \(Rf=f\). The unitary operator \(U=ST\) preserves this even subspace and has \(U^3=I\) there. Its possible eigenvalues are \(1,e^{2\pi i/3},e^{-2\pi i/3}\), so

\[
\operatorname{Re}\langle f,Uf\rangle\ge-\frac12\|f\|_2^2.
\]

Since \(S^*f=-f\), one has \(\langle f,Uf\rangle=-\langle f,Tf\rangle\). Expanding \(\|(T-I)f\|_2^2\) proves (32). Thus a nonzero globally \(S\)-odd \(L^2\) representative cannot approach global \(T\)-invariance in relative \(L^2\) norm.

The finite averages

\[
P_M=\frac1{2M+1}\sum_{n=-M}^{M}T^n
\tag{33}
\]

converge strongly to zero on \(L^2\): their multiplier tends pointwise to zero except on the measure-zero union of integer-spin level sets, and its absolute value is at most one. Distributional \(T\)-fixed objects can exist, but (31) excludes a simultaneous \(S\)-odd one.

### Quotient and sector route

The obstruction concerns simultaneous global identities. It does not forbid \(T\)-averaging a valid crossing functional and using the result on an integer-spin spectrum.

If a physical spectral distribution \(\rho\) is \(T\)-invariant, then, whenever the pairing is justified,

\[
\langle\rho,P_M f\rangle=\langle\rho,f\rangle
\tag{34}
\]

for every finite \(M\). Thus an \(S\)-odd representative can be replaced in the pairing by \(P_M f\), even though \(P_M f\) generally ceases to be \(S\)-odd. Strong \(L^2\) convergence in (33) does not control pairing against a singular distribution supported on the spin lattice.

Equivalently, one may work with a class modulo the image of \(T-I\), retaining an \(S\)-odd representative rather than demanding that a single representative satisfy both global equations. Coupled cusp or vector-valued sector constructions are another possibility. These routes must establish their own positivity, convergence, and complete vacuum action. The theorem above neither constructs them nor excludes them.
