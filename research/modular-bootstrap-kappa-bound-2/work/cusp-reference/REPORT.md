# A positive reference carrying the first two vacuum cusps

## Result and boundary

Fix \(a>2\) and a cutoff \(b>0\). This note constructs an explicit positive pure continuous reference on every integer spin, supported in \(E\ge b\), which has the correct vacuum thermal growth, canonical Gaussian spin profile, and complete denominator-two polar expression. Positivity is obtained by changing the signed second image only in quantified intervals next to odd-spin pure edges. Adding its absolute value everywhere would not have the same thermal behavior.

The resulting positive density is also a usable Hilbert weight for every third and higher vacuum image, and for their absolutely convergent constant-subtracted sum. A precise bound below proves this directly. The whole centered vacuum dual is not proved bounded: the edge positivity correction itself has infinite raw energy in this natural weight. A different explicit Hilbert weight gives that correction finite energy, but is not a retained positive reserve. Neither observation resolves the remaining quotient by homogeneous crossing directions or supplies a positive modular completion.

The exact second-image normalization and scalar regularization are proved in [second-image.md](second-image.md). All statements concern real continuous reference measures, not integer spectra.

## Density and positive correction

Write

\[
\lambda=2\pi,\quad \mathfrak A=\lambda a,\quad
\alpha=\pi\sqrt{2a},\quad \beta=\pi\sqrt{2(a-2)},
\quad X=\frac{E+J}{2},\quad Y=\frac{E-J}{2}.
\tag{1}
\]

For \(u\ge0\), define

\[
F(u)=\cosh(\alpha\sqrt u)-\cosh(\beta\sqrt u),
\qquad
S(u)=\cosh(\alpha\sqrt u)+\cosh(\beta\sqrt u).
\tag{2}
\]

On \(E>|J|\), the first vacuum image and the absolute density of the second image are

\[
m_1(E,J)=\frac{4F(X)F(Y)S(X)S(Y)}{\sqrt{XY}},
\qquad
q_2(E,J)=\frac{S(X)S(Y)}{2\sqrt{XY}}.
\tag{3}
\]

The signed second image is \((-1)^Jq_2\). In particular,

\[
\frac{m_1}{q_2}=8F(X)F(Y).
\tag{4}
\]

The identity follows from
\(\cosh(2u)-\cosh(2v)=2(\cosh u-\cosh v)(\cosh u+\cosh v)\), and fixes the relative normalization.

Restrict all following densities to

\[
\Omega_b=\{(E,J):E\ge b,\ E>|J|,\ J\in\mathbb Z\}.
\]

Define the odd-spin repair band and correction

\[
\mathcal B=\{(E,J)\in\Omega_b:J\text{ odd},\ m_1(E,J)<2q_2(E,J)\},
\qquad
R(E,J)=2q_2(E,J)\mathbf1_{\mathcal B}.
\tag{5}
\]

Our positive reference is

\[
\boxed{m(E,J)=m_1(E,J)+(-1)^Jq_2(E,J)+R(E,J).}
\tag{6}
\]

It obeys the global pointwise comparison

\[
\frac13(m_1+q_2)\le m\le m_1+q_2.
\tag{7}
\]

Indeed at even spin and on the repaired odd band, \(m=m_1+q_2\). Outside that odd band \(m_1\ge2q_2\), and
\(m=m_1-q_2\ge(m_1+q_2)/3\).
In particular \(m\ge m_1/2>0\). The reference keeps a definite positive fraction of the first-image density at every interior point. It is pure, locally finite, and thermally finite at every positive height. The scalar cutoff is essential here: \(q_2(E,0)=4/E+O_a(1)\) near zero.

This is an ordinary measurable continuous-spectrum density; it can jump at the boundary of \(\mathcal B\). No differentiability of the density is needed for its Laplace transform or the estimates below.

## Size of the repair

Consider positive odd \(J\), write \(E=J+2u\), and initially omit the fixed cutoff \(b\), which is irrelevant for all sufficiently large \(J\). The band has a unique endpoint \(u_J\), determined by

\[
F(J+u_J)F(u_J)=\frac14.
\tag{8}
\]

Both factors are increasing, so this defines the whole interval \(0<u<u_J\). The elementary estimates

\[
F(u)\ge2\pi^2u,\qquad
F(v)\sim\tfrac12 e^{\alpha\sqrt v},\qquad
S(v)\sim\tfrac12 e^{\alpha\sqrt v}
\quad(v\to\infty)
\tag{9}
\]

give

\[
u_J\sim\frac{e^{-\alpha\sqrt J}}{4\pi^2}.
\tag{10}
\]

For example (8) first implies \(u_J\le[8\pi^2F(J)]^{-1}\to0\); substituting the small-\(u\) expansion
\(F(u)=2\pi^2u+O_a(u^2)\) then proves (10). Uniformly on this interval,
\(F(J+u)/F(J)\to1\), \(S(J+u)/S(J)\to1\), and \(S(u)\to2\). Since \(dE=2\,du\),

\[
I_J:=\int_{J}^{J+2u_J}q_2(E,J)\,dE
\sim\frac1\pi J^{-1/2}e^{\alpha\sqrt J/2}.
\tag{11}
\]

The cutoff removes only parts of finitely many such bands. Reflection gives the same formula at negative spin.

Let \(H_\nu(x,y)=\sum_J\int e^{-\lambda yE+i\lambda xJ}\nu(E,J)\,dE\) and \(P_\nu(y)=H_\nu(0,y)\). Equations (10)–(11), followed by the Gaussian saddle after \(J=v^2\), imply

\[
P_R(y)\sim
\frac4{\sqrt{\pi\lambda}}\,y^{-1/2}
\exp\left(\frac{\mathfrak A}{32y}\right)
\qquad(y\downarrow0).
\tag{12}
\]

For clarity, the two spin signs cancel the density-one-half restriction to odd positive integers. Thus
\(\sum_{J\ne0,\ J\ {\rm odd}}f(|J|)\) has the same leading saddle integral as \(\int_0^\infty f(v)\,dv\). The replacement of \(E\) by \(|J|\) in the thermal factor is valid because the band widths in (10) are exponentially small at that saddle. The usual Gaussian integral then uses
\(\alpha^2/(16\lambda)=\mathfrak A/32\).
An upper bound with the same exponential rate and a polynomial prefactor would suffice for all conclusions below.

## Cusp matching

Write \(H_{1,b}\) for the first-image density truncated to \(\Omega_b\), and \(H_{2,b}\) for the signed second-image density there. The first-image periodization and the exact finite-cutoff second-image formula give

\[
\begin{aligned}
H_{1,b}(0,y)&=
y^{-1}e^{\mathfrak A/y}(1-e^{-\lambda/y})^2+O_{a,b}(1),\\
H_{2,b}(0,y)&=O_{a,b}(1),\\
H_{1,b}(1/2,y)&=O_{a,b}(1),\\
H_{2,b}(1/2,y)&=
(2y)^{-1}e^{\mathfrak A/(4y)}
(1+e^{-\lambda/(4y)})^2+O_{a,b}(1).
\end{aligned}
\tag{13}
\]

At the half cusp all repaired spins are odd, so \(H_R(1/2,y)=-P_R(y)\). Therefore our positive reference satisfies the exact asymptotic decompositions

\[
\begin{aligned}
P_m(y)&=
y^{-1}e^{\mathfrak A/y}(1-e^{-\lambda/y})^2
+P_R(y)+O_{a,b}(1),\\
H_m(1/2,y)&=
(2y)^{-1}e^{\mathfrak A/(4y)}
(1+e^{-\lambda/(4y)})^2
-P_R(y)+O_{a,b}(1).
\end{aligned}
\tag{14}
\]

The correction rate \(\mathfrak A/32\) is strictly below the allowed finite-energy scale \(\mathfrak A/4\) from [the profile test](../selected-injection/profile.md). In particular both necessary leading cusp profiles pass, including the denominator-two prefactor.

For \(x=u y^{3/2}\), bounded \(u\), the second-image transform stays uniformly bounded because this path stays away from its half-integer cusps. The correction has modulus at most \(P_R(y)\). Hence the first image gives

\[
\frac{H_m(u y^{3/2},y)}{P_m(y)}
\longrightarrow e^{-\mathfrak A u^2}
\tag{15}
\]

uniformly for bounded \(u\). This is the required canonical Gaussian spin profile.

For every fixed \(t>0\), \(P_m(t)<\infty\), so the reference supplies a finite thermal cap at that height. Formula (6) makes this cap an explicit convergent sum of one-dimensional integrals. Adding a finite positive integer pin at \((b,0)\), if desired, changes (13)–(15) only by bounded terms; it does not turn the reference into a modular solution or an integer spectrum.

## A finite-energy space for the remaining images

Equip densities with the natural norm

\[
\|k\|_m^2=\sum_{J\in\mathbb Z}
\int_{\max(b,|J|)}^\infty\frac{|k(E,J)|^2}{m(E,J)}\,dE.
\tag{16}
\]

**Theorem.** Suppose, for fixed \(N\ge0\) and \(0\le\kappa<3\alpha/4\),

\[
|k(E,J)|\le
C(1+E)^N\frac{\exp\{\kappa(\sqrt X+\sqrt Y)\}}{\sqrt{XY}}.
\tag{17}
\]

Then \(\|k\|_m<\infty\). In particular the exponent \(\kappa=2\alpha/3\), which controls every third and higher vacuum image, is admissible.

**Proof.** Since \(S(v)\ge\tfrac12e^{\alpha\sqrt v}\), (3)–(4) and (7) give

\[
\frac{|k|^2}{m}
\le C(1+E)^{2N}
\frac{\exp\{(2\kappa-\alpha)(\sqrt X+\sqrt Y)\}}
{\sqrt{XY}\,[1+8F(X)F(Y)]}.
\tag{18}
\]

By symmetry it suffices to use \(J\ge0\), \(X=J+u\), \(Y=u\). Fix a small \(\epsilon>0\). For \(u\ge\epsilon\), positivity and (9) imply
\(F(v)\ge c_\epsilon e^{\alpha\sqrt v}\) for every \(v\ge\epsilon\).
The right side of (18) is then bounded by a polynomial times
\(\exp[-2(\alpha-\kappa)(\sqrt X+\sqrt Y)]\), which is integrable and summable over spins.

For large \(J\ge1\) and \(0<u<\epsilon\), use
\(F(J+u)\ge c e^{\alpha\sqrt J}\) and \(F(u)\ge2\pi^2u\).
The remaining exponential factors in \(u\) are bounded, while
\(\sqrt{J+u}-\sqrt J\) is bounded. The contribution of this interval is at most

\[
C(1+J)^{2N}J^{-1/2}e^{(2\kappa-\alpha)\sqrt J}
\int_0^\epsilon
\frac{u^{-1/2}}{1+c e^{\alpha\sqrt J}u}\,du
\le C(1+J)^{2N}J^{-1/2}
e^{(2\kappa-3\alpha/2)\sqrt J}.
\tag{19}
\]

The integral inequality follows from
\(\int_0^\epsilon u^{-1/2}/(1+Lu)\,du
=2L^{-1/2}\arctan\sqrt{L\epsilon}\le\pi L^{-1/2}\).
The final exponent is negative by hypothesis. The finitely many remaining nonzero spins have only integrable square-root singularities. At \(J=0\), \(E\ge b>0\) removes the simultaneous origin. This proves the theorem. \(\square\)

This is an estimate on actual spectral densities. For each vacuum seed and denominator \(c\ge3\), its finite Kloosterman sum has modulus at most \(c\), and its density is bounded by a constant times
\(\exp[(2\alpha/c)(\sqrt X+\sqrt Y)]/\sqrt{XY}\).
It therefore satisfies (17).

There is also a convergent version uniform in the denominator. Subtract the constant term from each product of the two chiral coshes before summing \(c\ge3\). Their arguments are at most \(2\alpha\sqrt X/c\) and \(2\alpha\sqrt Y/c\), and

\[
|\cosh A_c\cosh B_c-1|
\le \tfrac12(A_c^2+B_c^2)e^{|A_c|+|B_c|}
\le C_a E c^{-2}
e^{(2\alpha/c)(\sqrt X+\sqrt Y)}.
\tag{20}
\]

The image prefactor \(1/c\) and the trivial Kloosterman bound cancel. Summing \(c^{-2}\) proves that the absolute sum of these constant-subtracted densities obeys (17) with \(N=1\) and \(\kappa=2\alpha/3\). It consequently defines a finite-energy vector in (16), without cancellation between denominators. The omitted constant/Kloosterman sector and any threshold atom are not included in this statement. No modularity of this subtracted sum is asserted.

## What is and is not bounded

The positive reference itself is a genuine reserve weight: retaining a fixed fraction of \(m\) has the usual pointwise meaning, and all its thermal integrals converge. The next-image theorem supplies finite-energy physical-row functionals: for any density \(k\) covered above and any physical feature \(f\),

\[
\left|\sum_J\int kf\right|
\le\|k\|_m\left(\sum_J\int m|f|^2\right)^{1/2}.
\tag{21}
\]

However the correction \(R\) in (5) is not a finite-energy vector for this same weight. On \(\mathcal B\), \(m=m_1+q_2\le3q_2\), so

\[
\|R\|_m^2
\ge\frac43\sum_{J\ {\rm odd}}\int_{\mathcal B_J}q_2\,dE
=\infty
\tag{22}
\]

by (11). This is a raw-density statement. It does not prove that the crossing functional of \(R\), after quotienting by homogeneous directions, has infinite norm.

An explicit alternative Hilbert metric makes \(R\) finite energy. Set

\[
\gamma=\frac{3\alpha}{4},\qquad
W(E,J)=e^{\gamma\sqrt{|J|}}q_2(E,J)\mathbf1_{\mathcal B},
\qquad \rho=m_1+W.
\tag{23}
\]

Then

\[
\|R\|_\rho^2
\le4\sum_{J\ {\rm odd}}e^{-\gamma\sqrt{|J|}}I_{|J|}
<\infty,
\tag{24}
\]

and (11) gives

\[
P_W(y)\sim
\frac2{\sqrt{\pi\lambda}}y^{-1/2}
\exp\left(\frac{25\mathfrak A}{128y}\right).
\tag{25}
\]

Thus \(\rho\) is thermally finite and its extra hot growth is below even the scale \(\mathfrak A/4\). The same next-image estimate applies to \(\rho\), since \(\rho\ge c(m_1+q_2)\) with an absolute positive \(c\): outside \(\mathcal B\), odd spins have \(m_1\ge2q_2\), while at even spins the weight in (23) has no edge addition. Accordingly this last comparison would fail at even-spin edges, and no such comparison is used here for those spins.

The weight \(\rho\) is not dominated pointwise by \(m\); their ratio is unbounded on \(\mathcal B\). It is an independent Hilbert metric, not a retained positive reserve. If it is used in the clipped variational criterion, its actual obstacle is \(m/\rho\), which tends to zero in those bands. Adding \(W\) to the physical reference would restore domination by that heavier weight and preserve the two cusp asymptotics, but introduces a new physical residual; indeed \(\int W^2/(m_1+W)=\infty\) by the same band estimates. It is not a free positivity repair.

The full centered physical dual remains to be tested after accounting for the positivity correction, the omitted constant sector, and any compact gap modification. The present result is a concrete positive reference with verified cusp normalization and an explicit finite-energy class for all later nonconstant image terms. It does not assume the regularized infinite image sum is positive, atomic, or a complete target spectrum.

## Verification

Independent checks have confirmed the second-image normalization and scalar cutoff, the band width and mass constants, the auxiliary-metric estimate, and the next-image energy theorem. A full assembled-file review is pending; no completed review file accompanies this batch. No prior certified or canonical file is modified.
