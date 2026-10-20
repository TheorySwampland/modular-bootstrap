# Vacuum control for the half-angle equilibrium

Date: 2026-10-20. Status: the full modular vacuum lemma is proved, and the new [half-angle scalar record](half-angle-scalar.json) verifies its hypotheses for the construction in [half-angle.md](half-angle.md). This note treats the exact half-angle equilibrium of [arc-variation.md](arc-variation.md), including a finite radial offset and a central endpoint cut. The key estimate uses the half-angle field itself:
\[
P_sC(\psi)-P_\rho C(0)
\le\frac{\log(\rho/s)}{\pi}+\frac{\psi^2}{8},
\qquad
C(\phi)=1-\cos(\phi/2),\quad |\phi|\le\pi.
\tag{1}
\]
The field is extended periodically. With the explicit hypotheses below, the entire raw vacuum angular kernel satisfies \(G_\nu<1.7\). This is a vacuum lemma; stationarity, primary control, support positivity, and the real-phase condition must be supplied by the corresponding primal construction. No earlier certificate is executed here.

## Exact Poisson field

Let \(P_s\) denote normalized circular Poisson convolution, \(0\le s<1\). The branch-free analytic function
\[
B(z)=\frac2\pi(1+z)\int_0^1\frac{du}{1+zu^2},
\qquad |z|<1,
\]
has the equivalent expression
\[
B(z)=\frac2\pi
\left(\sqrt z+\frac1{\sqrt z}\right)\arctan\sqrt z,
\tag{2}
\]
with the removable value at zero understood. Its real part is the Poisson extension of \(\cos(\phi/2)\) on the folded interval. Consequently
\[
P_sC(\psi)=1-\operatorname{Re}B(se^{i\psi}).
\tag{3}
\]
In particular, writing \(A(s)=P_sC(0)\),
\[
A(s)=1-\frac2\pi
\left(\sqrt s+\frac1{\sqrt s}\right)\arctan\sqrt s.
\tag{4}
\]
Direct differentiation gives
\[
-sA'(s)=\frac1\pi\left[
1-\left(\frac1{\sqrt s}-\sqrt s\right)\arctan\sqrt s
\right].
\tag{5}
\]
This lies in \([0,1/\pi]\) for \(0\le s\le1\). The upper bound is immediate. For the lower bound, use \(\arctan w\le w\) for \(0\le w\le1\). Hence, whenever \(0<s\le\rho<1\),
\[
0\le A(s)-A(\rho)\le\frac{\log(\rho/s)}{\pi}.
\tag{6}
\]

The angular bound has an equally direct proof. As a periodic distribution,
\[
C''(\phi)=\frac14\cos(\phi/2)-\delta_\pi\le\frac14.
\]
Poisson convolution is positive, so
\[
(P_sC)''\le\frac14.
\]
The function \(P_sC\) is even, and its first derivative at zero vanishes. Integrating the second-derivative bound twice gives
\[
P_sC(\psi)-P_sC(0)\le\frac{\psi^2}{8}
\qquad(-\pi\le\psi\le\pi).
\tag{7}
\]
For any unfolded real angle \(\psi\), apply the estimate to its representative in \([-\pi,\pi]\), whose absolute value is no larger. Combining (6) and (7) proves (1) for every real \(\psi\).

The more precise whole-angle estimate involving \(g(s)C(\psi)\) in [arc-variation.md](arc-variation.md) remains available. It is not needed for the vacuum constants here.

## Equilibrium comparison

Let the untruncated root measure have total mass \(2N_*\), and suppose its circular logarithmic potential \(U_*\) has the half-angle external field \(Q_*C\). Thus
\[
D(\phi)=U_*(0)+Q_*C(\phi)-U_*(\phi)
\]
is even, vanishes on the central support arc, and increases on \([0,\pi]\). These properties are proved for the positive half-angle equilibrium in [arc-variation.md](arc-variation.md).

Poisson convolution preserves even angular monotonicity. Therefore \(P_sD\) is minimized at zero. The semigroup identity gives, for \(s\le\rho\),
\[
P_sD(\psi)\ge P_sD(0)
=P_{s/\rho}(P_\rho D)(0)
\ge P_\rho D(0).
\]
It follows that
\[
P_sU_*(\psi)-P_\rho U_*(0)
\le Q_*\left[P_sC(\psi)-P_\rho C(0)\right]
\le Q_*\left[\frac{\log(\rho/s)}{\pi}
+\frac{\psi^2}{8}\right].
\tag{8}
\]
This comparison uses both the change of angle and the change of Poisson radius. Bounding only \(P_sC(\psi)-P_sC(0)\) would omit the radial contribution.

## Finite radius and endpoint cut

Put the root arc at nome radius \(p=\rho t\), with \(0<\rho<1\). Remove a symmetric central arc from the root measure. Let its mass be \(2N_*\delta\), with
\[
0\le\delta\le\bar\delta,
\qquad
N=N_*(1-\delta)
\tag{9}
\]
the retained shape mass. For a cut of angular width \(\varepsilon\), a normalized density bound by \(6/5\) gives \(\bar\delta=(6/5)\varepsilon\).

The vacuum cut estimate needs only the removed mass and symmetry. It does not require monotonicity of the removed density. Let \(U_{\rm cut}\) be its circular potential. For \(s=\rho e^{-L}\le\rho\), its Fourier expansion and the coefficient bound by its total mass give
\[
\left|P_sU_{\rm cut}(\psi)-P_\rho U_{\rm cut}(0)\right|
\le2N_*\bar\delta
\left[
\frac{\rho L}{1-\rho}
+\frac{\rho\psi^2}{2(1-\rho)^2}
\right].
\tag{10}
\]
Indeed, \(\rho^n-s^n\le nL\rho^n\) and \(1-\cos n\psi\le n^2\psi^2/2\), after which the sums are \(\rho/(1-\rho)\) and \(\rho/(1-\rho)^2\).

Equations (8) and (10) therefore control the retained root potential uniformly for all angles. They retain the explicit dependence on \(\rho\) and \(\bar\delta\), so they apply to an arbitrarily small fixed radial offset once the endpoint cut is chosen accordingly.

## Modular vacuum decomposition

At the exact vacuum radius write
\[
\tau=x+iy,\qquad 0\le x\le\frac12,\qquad
y=\frac{K(1-v)}{K(v)},\qquad
t=e^{-2\pi/y}.
\]
The angular variable is \(\vartheta=\pi x\). The restriction to this interval suffices for a positive upper bound on the full angular domain: reflection leaves the logarithmic numerator unchanged and increases its denominator on the other half.

Under the modular transformation \(S\), set
\[
q^\sharp=e^{-2\pi i/\tau},\qquad
L=\log\frac{|q^\sharp|}{t}
=\frac{2\pi x^2}{y(x^2+y^2)},
\]
\[
\psi=\arg q^\sharp=-\frac{2\pi x}{x^2+y^2},
\qquad
s=\frac p{|q^\sharp|}=\rho e^{-L}\le\rho.
\tag{11}
\]
The angle in (11) may be left unfolded, because (7) and (10) hold with that larger absolute angle as well.

The exact modular factorization for each conjugate root pair is
\[
W(q)=\tau^{-24}W(q^\sharp),
\]
\[
W_{j(w)}(q)
=\left(\frac{D(q)}q\right)^2
(1-q/w)(1-q/\bar w)F(q,w)F(q,\bar w),
\]
\[
F(q,w)=1-qw\sum_{n\ge1}c_n
\sum_{k=0}^{n-1}q^kw^{n-1-k},
\qquad |w|=p.
\tag{12}
\]
Here \(j(q)=q^{-1}+744+\sum c_nq^n\), with \(c_n>0\).

After integrating over the retained shapes, the modular weight contributes
\[
-12N\log(1+x^2/y^2)\le0.
\]
It is dropped directly. The exterior radial root term is \(2NL\le2N_*L\). There is no need to charge back the negative modular weight of the removed measure. The remaining root term is bounded by (8) and (10).

For the two analytic factors in (12), use the full-series bounds already derived in [angular-contact-geometry.md](angular-contact-geometry.md):
\[
R=\frac1{400},\qquad p\le T=\frac1{20000},
\qquad
B_0<\frac1{25},\quad B_1<\frac1{20},\quad B_2<\frac9{100},
\]
\[
\ell_1=\frac5{96},\qquad
\ell_2=\frac{889}{9216}.
\tag{13}
\]
For completeness, the positive majorants are
\[
B_d(R,T)=\sum_{n\ge1}c_nTR
\sum_{k=0}^{n-1}(k+1)^dR^kT^{n-1-k},
\qquad d=0,1,2.
\]
The first four coefficients are \(196884,21493760,864299970,20245856256\), and the omitted coefficients satisfy \(c_n\le100\cdot100^{n+1}\) by Cauchy on \(|q|=1/100\). The two logarithmic derivative sums are bounded by
\(B_1/(1-B_0)\) and
\(B_2/(1-B_0)+B_1^2/(1-B_0)^2\), respectively. Equations (13) bound these by the stated rational constants \(\ell_1,\ell_2\).

For \(|q^\sharp|\le R\), the integrated root-map correction is at most
\[
2N_*\left(L\ell_1+\frac{\psi^2}{2}\ell_2\right).
\tag{14}
\]
The discriminant correction is at most
\[
24N_*\psi^2 S_3(R),\qquad
S_3(R)=\frac{R(1+4R+R^2)}{(1-R)^4}.
\tag{15}
\]
In (15), the radial part of the discriminant logarithm has the helpful sign because \(|q^\sharp|\ge t\), so only its angular difference needs an upper estimate.

Combining (8), (10), and (12)–(15), the full integrated logarithmic increment is at most
\[
\begin{aligned}
\mathcal B(x)={}&
2N_*L+Q_*\left(\frac L\pi+\frac{\psi^2}{8}\right)
+24N_*\psi^2S_3(R)\\
&+2N_*\left(L\ell_1+\frac{\psi^2}{2}\ell_2\right)\\
&+2N_*\bar\delta
\left[\frac{\rho L}{1-\rho}
+\frac{\rho\psi^2}{2(1-\rho)^2}\right].
\end{aligned}
\tag{16}
\]
Thus (16) includes the complete modular vacuum correction and endpoint removal, without an angular discretization.

## Explicit scalar majorant

Assume
\[
\frac{629}{1000}\le y\le\frac{16}{25},
\qquad p\le\frac1{20000}.
\tag{17}
\]
On the whole interval \(0\le x\le1/2\), these conditions imply
\[
|q^\sharp|<\frac1{400},\qquad
\frac{(1+r_v)^2}{r_v}<10,\qquad
1-\cos(\pi x)\ge4x^2,
\]
where \(r_v=e^{-\pi y}\). The first bound follows by maximizing \(|q^\sharp|\) at \(x=1/2,y=16/25\); the second follows from \(2+2\cosh(\pi y)<10\) in the stated range.

Let \(y_0=629/1000\), \(\Pi=22/7\), and suppose \(Q_*\le\overline Q\), \(N_*\le\overline N\). Dividing (16) by the angular denominator gives the whole-angle bound
\[
\boxed{\begin{aligned}
G_\nu\le\mathcal V_{1/2}:=\frac52\Bigg\{&
\frac{4\Pi\overline N}{y_0^3}
+\overline Q\left(\frac2{y_0^3}
+\frac{\Pi^2}{2y_0^4}\right)\\
&+24\overline N
\left(\frac{2\Pi}{y_0^2}\right)^2S_3(R)\\
&+2\overline N\left(
\frac{2\Pi}{y_0^3}\ell_1
+\frac{2\Pi^2}{y_0^4}\ell_2\right)\\
&+2\overline N\bar\delta\left(
\frac{2\Pi}{y_0^3}\frac{\rho}{1-\rho}
+\frac{2\Pi^2}{y_0^4}\frac{\rho}{(1-\rho)^2}
\right)\Bigg\}.
\end{aligned}}
\tag{18}
\]
The cancellation of \(\pi\) in the field's radial term is exact: \((L/\pi)/x^2\le2/y_0^3\). This is stronger than replacing the entire half-angle field by a first cosine harmonic.

Here is a convenient uniform sufficient version. Suppose
\[
\overline Q\le\frac7{500},\qquad
\overline N\le\frac1{800},\qquad
\rho\ge\frac{999}{1000},\qquad
\bar\delta\le\frac3{250}(1-\rho)^2.
\tag{19}
\]
Then the five terms inside braces in (18) have the following rational upper bounds:

| Contribution inside braces | Upper bound |
| --- | --- |
| Exterior radial root term | \(8/125\) |
| Half-angle field | \(557/1000\) |
| Discriminant | \(1/50\) |
| Analytic root map | \(17/500\) |
| Endpoint cut | \(1/250\) |

These are direct rational comparisons. For simple intermediate bounds one may use
\[
y_0^2>\frac{79}{200},\qquad
y_0^3>\frac{31}{125},\qquad
y_0^4>\frac{39}{250},\qquad
S_3(1/400)<\frac{13}{5000}.
\]
For the cut term, (19) gives
\[
\frac{\bar\delta\rho}{1-\rho}\le\frac3{250000},
\qquad
\frac{\bar\delta\rho}{(1-\rho)^2}\le\frac3{250}.
\]
Therefore
\[
\boxed{
G_\nu<\frac52\left(
\frac8{125}+\frac{557}{1000}+\frac1{50}
+\frac{17}{500}+\frac1{250}\right)
=\frac{679}{400}<\frac{17}{10}.
}
\tag{20}
\]
This bounds the raw kernel. The mass rebate \(-48N\) and the discarded negative modular weight only improve the net vacuum inequality.

## Parameter scope

For the proposed endpoint width \(\varepsilon=10^{-14}\), the estimate \(\bar\delta\le(6/5)\varepsilon\) satisfies (19) at both
\[
\rho=\frac{9999}{10000}
\quad\text{and}\quad
\rho=\frac{99999}{100000}.
\]
More generally, the choice \(\varepsilon\le(1-\rho)^2/100\) suffices. Equation (18) remains available with the actual cut error when this convenient uniform condition is not imposed.

The executed full construction uses
\[
v=\frac{179433}{200000}=0.897165,\qquad
m=\frac{7789}{25000},\qquad
\rho=\frac{999999}{1000000},\qquad
\varepsilon=10^{-20}.
\tag{21}
\]
The new [scalar producer](half-angle-scalar.py) and [executed record](half-angle-scalar.json) have status `PASS`. Their certified bounds include
\[
Q_*<0.013750750808653<0.014,\qquad
N_*<0.001227918991577<0.00125,
\]
\[
0.6291348429524217<y<0.6291348429524218,\qquad
p<0.000045992794<1/20000.
\]
The normalized central density is less than \(1.09<6/5\), so
\[
\bar\delta=\frac65\,10^{-20}
\le\frac3{250}(1-\rho)^2.
\]
Thus the coarse uniform estimate (20) applies.

Using the actual certified strength bounds in (18), the same record proves the sharper result
\[
\boxed{G_\nu<1.646235157031<1.65.}
\tag{22}
\]
It includes the exterior radial term, exact half-angle field bound, discriminant, analytic root-map correction, and endpoint cut. The negative modular-weight contribution is still discarded, so no cancellation with an unverified term is used.

The separate primary and real-phase calculations in [half-angle.md](half-angle.md) give the new full upper coefficient
\[
\mu(v)=0.11631755421806403369\ldots<0.11631756.
\]
That conclusion uses those additional interfaces; the independent contribution of this note is the complete vacuum inequality (22).

The proof first applies at the exact vacuum radius with \(p=\rho t<t\). After a positive endpoint cut, the support is a fixed compact shape set with \(B_->0\). Joint upper semicontinuity and angular compactness extend the strict margin to some closed vacuum nome interval containing that radius. Alternatively, choose a narrow interval preserving \(p<t_y\) and apply (18) with its endpoint constants. The coarse height interval (17) supplies numerical constants; it is not by itself a claim that \(p<t_y\) throughout that entire interval.
