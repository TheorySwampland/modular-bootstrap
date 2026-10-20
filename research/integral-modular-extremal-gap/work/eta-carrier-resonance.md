# Eta carrier near the source resonance

Date: 2026-10-20. Status: a uniform local estimate for the actual joint eta-carrier and signed-dilation transform. For the source law and all sufficiently small fixed \(\epsilon\), the carrier suppresses the resonant amplification at \(t=2\pi/B\), and throughout a frequency interval of width proportional to \(\epsilon\). This does not control the complementary frequencies and is not yet a vacuum-sign theorem.

The [entry](../ENTRY.md) was read in full. The source law, its vacuum saddle, and the signed resonance are established in [Signed source dilation at the vacuum saddle](source-dilation-tilt.md). The complete dressed integral is defined in [Mellin transfer and the complete Virasoro vacuum](mellin-transfer-obstruction.md). All charge asymptotics below keep \(\epsilon\) fixed.

## Exact carrier

Set
\[
L(\beta)=\log\prod_{n\ge1}(1-e^{-n\beta}),
\qquad
\Phi_0(\sigma)=\sigma+2L(2\pi e^{2\sigma}),
\]
\[
a_v(\beta)=e^{-2L(\beta)}(1-e^{-\beta})^2
=\prod_{n\ge2}(1-e^{-n\beta})^{-2}.
\tag{1}
\]
The complete vacuum carrier is
\[
H_c(\zeta)=
\int_{\mathbb R}
e^{-\zeta s}e^s
D_c(e^{-\beta(s)})(1-e^{-\beta(s)})^2\,ds,
\qquad \beta(s)=2\pi e^{2s/c}.
\tag{2}
\]
For \(c>1\), it is holomorphic on \(\operatorname{Re}\zeta>1\). Its exact Mellin form is
\[
\boxed{
\begin{aligned}
H_c(\zeta)
={}&\frac c2(2\pi)^{c(\zeta-1)/2}\\
&{}\times
\int_0^\infty
\beta^{-c(\zeta-1)/2-1}
D_c(e^{-\beta})(1-e^{-\beta})^2\,d\beta.
\end{aligned}
}
\tag{3}
\]
Equivalently,
\[
H_c(\zeta)=
c\int_{\mathbb R}
a_v(2\pi e^{2\sigma})
e^{c[\Phi_0(\sigma)-\zeta\sigma]}\,d\sigma.
\tag{4}
\]
The hot endpoint has exponential decay in \(1/\beta\), and the cold endpoint has the integrable power \(\beta^{-c(\operatorname{Re}\zeta-1)/2-1}\). These facts also justify holomorphic differentiation on compact subsets of the stated halfplane.

Write
\[
A(\beta)=1+4\beta\sum_{n\ge1}\frac{n}{e^{n\beta}-1}.
\tag{5}
\]
The source saddle satisfies
\[
z_v=A(\beta_v),\qquad
\sigma_v=\frac12\log\frac{\beta_v}{2\pi}=m'(z_v).
\]
From the source-saddle estimate,
\[
\frac{\epsilon}{4}<z_v-1<\frac{\epsilon}{2},
\qquad
\beta_v=\log(1/\epsilon)+\log\log(1/\epsilon)+O(1).
\tag{6}
\]
The vacuum curvature is
\[
\kappa_v=-\Phi_0''(\sigma_v)=-2\beta_v A'(\beta_v)>0.
\tag{7}
\]
Using \(A(\beta)-1=4\beta e^{-\beta}(1+O(e^{-\beta}))\),
\[
\boxed{
\kappa_v
=2(z_v-1)(\beta_v-1)(1+o(1))
\asymp \epsilon\log(1/\epsilon).
}
\tag{8}
\]

## Uniform local transform

There are absolute constants \(\epsilon_0,\rho>0\) such that, for \(0<\epsilon<\epsilon_0\), the equation
\[
A(\beta_\zeta)=\zeta,\qquad \beta_{z_v}=\beta_v
\tag{9}
\]
has an analytic solution on a disk \(|\zeta-z_v|<4\rho\epsilon\). Define there
\[
\sigma_\zeta=\frac12\log\frac{\beta_\zeta}{2\pi},
\qquad
k(\zeta)=\Phi_0(\sigma_\zeta)-\zeta\sigma_\zeta,
\qquad
\kappa(\zeta)=-2\beta_\zeta A'(\beta_\zeta),
\tag{10}
\]
with the branches agreeing with their real values at \(z_v\).

For \(|\zeta-z_v|\le2\rho\epsilon\),
\[
\boxed{
H_c(\zeta)
=\sqrt{2\pi c}\,
\frac{a_v(\beta_\zeta)}{\sqrt{\kappa(\zeta)}}
e^{ck(\zeta)}
\left(1+O_\epsilon(c^{-1})\right).
}
\tag{11}
\]
The error is uniform on this complex disk.

Here are quantitative details ensuring that this is an actual carrier estimate. On a fixed sufficiently small disk \(|\beta-\beta_v|\le r_0\), the convergent cold-nome series gives
\[
|A'(\beta)|\asymp\epsilon,\qquad
|A''(\beta)|\le C\epsilon,\qquad
|\beta|\asymp\log(1/\epsilon).
\tag{12}
\]
Choose the absolute \(r_0\) small enough that the linear term \(A'(\beta_v)(\beta-\beta_v)\) dominates its Taylor remainder on the boundary. The inverse-function argument then supplies (9) on a disk of radius proportional to \(\epsilon\). It also gives
\[
|\kappa(\zeta)|\asymp
\epsilon\log(1/\epsilon),
\qquad
\operatorname{Re}\kappa(\zeta)>0
\tag{13}
\]
after reducing the disk by an absolute factor.

For real \(x\) in that disk, \(\Phi_0(\sigma)-x\sigma\) is strictly concave, has its unique maximum at \(\sigma_x\), and tends to \(-\infty\) at both endpoints. The curvature and the inverse estimates imply a uniform real phase loss of order
\[
\frac{\epsilon}{\log(1/\epsilon)}
\]
outside a neighborhood \(|\beta-\beta_x|<r_0\). For a complex \(\zeta=x+it\) in a sufficiently smaller disk, the displacement of the saddle in \(\beta\) is \(O(|t|/\epsilon)\), and
\[
\operatorname{Re}k(x+it)-k(x)
=O\!\left(\frac{t^2}{\epsilon\log(1/\epsilon)}\right).
\]
Thus the original contour outside that neighborhood remains exponentially smaller than the complex saddle.

Inside the neighborhood, the eta product, logarithm, and amplitude are analytic because \(\operatorname{Re}\beta>0\). The contour can be deformed through \(\beta_\zeta\) along the local analytic quadratic coordinate of the nondegenerate saddle. Its endpoints connect to the original contour within the region of strict phase loss. Expanding the amplitude in that coordinate gives its Gaussian integral and an \(O_\epsilon(c^{-1})\) relative error; the odd first correction integrates to zero, and the remaining contour is exponentially smaller. The uniform bounds (12)–(13) make the deformation and the error uniform on the closed smaller \(\zeta\)-disk. This proves (11), rather than merely a stationary-point identity.

## Carrier damping

Differentiation of (10) gives
\[
k'(\zeta)=-\sigma_\zeta,
\qquad
k''(\zeta)=\frac1{\kappa(\zeta)}.
\tag{14}
\]
Cauchy's estimate applied to \(k''\) on the inverse-function disk yields
\[
\sup_{|\zeta-z_v|\le2\rho\epsilon}|k^{(4)}(\zeta)|
\le\frac{C}{\epsilon^3\log(1/\epsilon)},
\tag{15}
\]
after choosing \(\rho\) smaller than the original disk radius. Since the derivatives of \(k\) at \(z_v\) are real,
\[
\operatorname{Re}[k(z_v+it)-k(z_v)]
=-\frac{t^2}{2\kappa_v}
+O\!\left(\frac{t^4}{\epsilon^3\log(1/\epsilon)}\right).
\tag{16}
\]
Choose the absolute \(\rho\) sufficiently small. Equations (8) and (16) then give
\[
\boxed{
\operatorname{Re}[k(z_v+it)-k(z_v)]
\le-\frac{t^2}{4\kappa_v}
\qquad(|t|\le\rho\epsilon).
}
\tag{17}
\]
The prefactor in (11) and its reciprocal stay bounded on this disk. Consequently there are \(C_\epsilon,c_0(\epsilon)<\infty\) such that
\[
\left|\frac{H_c(z_v+it)}{H_c(z_v)}\right|
\le C_\epsilon
\exp\!\left(-\frac{ct^2}{4\kappa_v}\right)
\quad
(c\ge c_0(\epsilon),\ |t|\le\rho\epsilon).
\tag{18}
\]
In particular, this estimate concerns fixed nonzero frequencies followed by \(c\to\infty\), as well as the shrinking central-limit scale.

## Joint damping at the signed resonance

For the actual source law, put
\[
D_m(t)=m(z_v)-\operatorname{Re}m(z_v+it).
\]
The remote positive shell contributes nonnegatively. The negative shell obeys
\[
D_m(t)
\ge-\frac{t^2}{2}
\int_{a_0}^{A}|w_s(u)|u^2\cosh(z_vu)\,du
\ge-Ct^2,
\tag{19}
\]
where \(C\) is absolute for sufficiently small \(\epsilon\). The integral is uniformly bounded by the same integrable majorant used in the source-saddle curvature estimate.

Because \(\kappa_v\to0\), (17) and (19) imply, after decreasing \(\epsilon_0\),
\[
\operatorname{Re}\!\left[
m(z_v+it)-m(z_v)+k(z_v+it)-k(z_v)
\right]
\le-\frac{t^2}{8\kappa_v}.
\tag{20}
\]
Combining this with the actual carrier asymptotic proves
\[
\boxed{
\left|
e^{c[m(z_v+it)-m(z_v)]}
\frac{H_c(z_v+it)}{H_c(z_v)}
\right|
\le C_\epsilon
\exp\!\left(-\frac{ct^2}{8\kappa_v}\right)
}
\tag{21}
\]
for \(c\ge c_0(\epsilon)\) and every \(|t|\le\rho\epsilon\).

The problematic source resonance is \(t_B=2\pi/B=2\pi\epsilon^3\), which lies in this interval for every sufficiently small \(\epsilon\). At that frequency, the exponential rate in (21) is
\[
\frac{t_B^2}{8\kappa_v}
=\frac{\pi^2}{2\kappa_v B^2}
\asymp
\frac1{\epsilon\log(1/\epsilon)B^2}.
\tag{22}
\]
This dominates the signed-measure amplification rate of order \(B^{-2}\). Thus the previously exhibited resonance is suppressed by the complete eta carrier.

The conclusion is local in frequency. To infer a sign for the full dressed vacuum integral, one must still control \(|t|>\rho\epsilon\), justify the global inverse-transform contour, and show that no additional contribution dominates the central saddle. None of these remaining steps is asserted here.
