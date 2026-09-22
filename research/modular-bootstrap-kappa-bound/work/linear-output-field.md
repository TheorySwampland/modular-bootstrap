# Direct field below a fixed small energy fraction

Date: 2026-09-23. The actual degree-\(\lfloor18a/25\rfloor\) weighted constructions, including their stated thermal and angular augmentations, have direct-field Hilbert-norm rate strictly below \(\pi-211/26250\) on every output band \(e\le\delta a\) with \(0<\delta\le1/21000\). This is a bound on the actual complete field, without a source replacement or unevaluated finite field center.

The proof optimizes the growing-input-circle estimate from [sublinear output field](../output/sublinear-output-field.md), then certifies an explicit interval by a simple fixed radius. The complementary output band and the full inverse energy remain uncontrolled by this result.

## General finite bound and its optimized rate

Assume the physical support, ordinary-moment and scalar-rank conditions (1)–(2) of the cited theorem. Thus the input is an ordinary Hilbert numerator \(f_a\), supported at \(E\le U=a/2\), with actual ordinary total variation \(T_a\), and all row moments through L and \(\langle g_C,f_a\rangle\) vanish. Write

\[
\frac La\longrightarrow\theta>0,\qquad
z_T=\limsup_{a\to\infty}\frac1a\log T_a<\infty,
\qquad C=\frac a4.
\tag{1}
\]

Fix \(0<\delta<1/4\), let \(D=\delta a\), and choose a constant \(r>1/2\) and input Cauchy radius \(R=ra\). The entire physical output band \(\mathcal B_D=\{0<e\le D,\ s\in\mathbb Z,\ |s|\le e\}\) lies in \(\Omega_C\). The complete-kernel bound and Cauchy remainder in the cited proof give, for \((e,s)\in\mathcal B_D\),

\[
\boxed{
|(R_Cf_a)_s(e)|\le e A_{a,r,\delta},\qquad
A_{a,r,\delta}=
\frac{4\pi^4}{3}a(r+1/2)T_a
\exp\{4\pi a\sqrt{\delta(r+1/2)}\}
\frac{(2r)^{-(L+1)}}{1-(2r)^{-1}}.
}
\tag{2}
\]

This applies after the exact row-mass and g cancellations: the intact cosine-bracket action is then the full \(R_Cf_a\). Every kernel denominator, input spin and physical output spin is included. The Taylor polynomial is in the input energy E; continuing the kernel to its input circle does not continue the physical numerator below a spin opening.

The output-origin factor e gives the finite norm bound

\[
\|\mathbf1_{\mathcal B_D}R_Cf_a\|
\le D\sqrt{1+2\lfloor D\rfloor}\,A_{a,r,\delta}.
\]

All factors other than the displayed exponentials and \(T_a\) have zero logarithmic rate. Therefore

\[
\boxed{
\limsup a^{-1}\log\|\mathbf1_{\mathcal B_{\delta a}}R_Cf_a\|
\le z_T+F_{\theta,\delta}(r),\qquad
F_{\theta,\delta}(r)=4\pi\sqrt{\delta(r+1/2)}-\theta\log(2r).
}
\tag{3}
\]

The same rate bound applies to the pointwise quotient \(\sup_{\mathcal B_{\delta a}}|(R_Cf_a)_s(e)|/e\).

The radius optimization is explicit. For \(0<\delta<(\theta/\pi)^2\), put

\[
q=\frac{\theta^2}{4\pi^2\delta},\qquad
r_*=\frac{q+\sqrt{q^2+2q}}2>\frac12.
\tag{4}
\]

This is the unique minimum, since the derivative vanishes exactly when \(4\pi^2\delta r^2=\theta^2(r+1/2)\), and \(r^2/(r+1/2)\) increases strictly for positive r. The derivative is negative before this point and positive after it. If \(\delta\ge(\theta/\pi)^2\), the infimum instead occurs as \(r\downarrow1/2\); it has value \(4\pi\sqrt\delta\). The radius at that boundary is only an infimum of exponential rates, not an admissible finite denominator in (2).

Equivalently, in the interior case define \(x=2r_*>1\). Then

\[
\boxed{
\delta=\frac{\theta^2(x+1)}{2\pi^2x^2},\qquad
\min_{r>1/2}F_{\theta,\delta}(r)
=2\theta(1+x^{-1})-\theta\log x.
}
\tag{5}
\]

This formula gives the best rate within this whole-total-variation Cauchy estimate. It does not identify the actual field's exponential rate or the optimal polynomial approximation error.

## Actual total variation

For the present constructions, take \(\theta=18/25\). The [weighted ordinary-plus-g profile](../output/weighted-rank-cost.md) at this degree, the [thermal augmentation](../output/weighted-thermal-dual.md), the [growing angular augmentation](../output/weighted-angular-transfer.md), and the fixed-p or diagonal families in [three thermal correction](../output/three-thermal-correction.md) retain all required ordinary and g equations. Their complete shell corrections q obey

\[
\limsup a^{-1}\log\|q/H_a\|_\infty<-c_0,
\qquad c_0=\frac1{20},
\tag{6}
\]

at their respective stated scales. Their support is physical, contained in \(\Omega_C\), and has \(E>\beta a\), \(\beta=1/5\). The different angular interval need not belong to every shifted ordinary row interval.

The cumulative measure bound and \(E\le a/2\) give

\[
\omega(\operatorname{supp}q)
\le\frac1{\beta a}\sum_J\int_{E\le a/2}E\,d\omega_J
\le\frac{15}{4}a.
\]

The shaped reserve upper bound is \(H_a\le\epsilon_0a^{-10}e^{2\pi a}\). Hence

\[
\|q\,d\omega\|_{\rm TV}
\le\frac{15\epsilon_0}{4}a^{-9}e^{2\pi a}\|q/H_a\|_\infty.
\]

The actual source obeys \(\|n_a\,d\omega\|_{\rm TV}\le3300ab^2e^{S_0a}\), where \(b=a/10\) and \(S_0=4\pi/\sqrt{10}<4\). Thus the full numerator \(f_a=n_a+q\) satisfies

\[
\boxed{z_T<2\pi-\frac1{20}.}
\tag{7}
\]

No source sign or Hilbert mass at the scalar origin is used in this total-variation estimate. The nonquantitative diagonal family has the uniform total reserve bound required in (6), even though its number of thermal windows has no specified lower growth rate.

## An explicit certified interval

Choose the admissible radius \(r=256\). For every \(0<\delta\le1/21000\),

\[
\sqrt{\delta(r+1/2)}
\le\sqrt{\frac{513}{42000}}<\frac{2211}{20000}.
\]

The positive series for \(\log2=2\operatorname{artanh}(1/3)\) gives

\[
\log2>2\left(\frac13+\frac1{81}+\frac1{1215}\right)
=\frac{842}{1215}.
\]

Using \(\log(2r)=9\log2\), \(\pi<22/7\), and (7), equations (2)–(3) yield

\[
\begin{aligned}
\pi-\bigl[z_T+F_{18/25,\delta}(256)\bigr]
&>\frac1{20}+\frac{18}{25}\,9\frac{842}{1215}
-\frac{22}{7}\left(1+4\frac{2211}{20000}\right)\\
&=\frac{211}{26250}>\frac1{125}.
\end{aligned}
\]

Consequently the actual full direct field satisfies

\[
\boxed{
0<\delta\le\frac1{21000}\quad\Longrightarrow\quad
\limsup a^{-1}\log\|\mathbf1_{\mathcal B_{\delta a}}R_Cf_a\|
<\pi-\frac{211}{26250}.
}
\tag{8}
\]

The upper endpoint \(\delta=1/21000\) is included by the strict square and logarithm comparisons. The radius 256 is chosen to certify a simple interval; (4)–(5) allow a sharper radius without changing any physical premise.

This elementary certificate can be replayed without quadrature:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
theta, c0, r, delta = F(18,25), F(1,20), F(256), F(1,21000)
root_upper = F(2211,20000)
log2_lower = 2*(F(1,3)+F(1,81)+F(1,1215))
assert r > F(1,2) and 0 < delta < F(1,4)
assert delta*(r+F(1,2)) == F(513,42000) < root_upper**2
assert log2_lower == F(842,1215)
gap = c0+theta*9*log2_lower-F(22,7)*(1+4*root_upper)
assert gap == F(211,26250) > F(1,125)
assert F(3,4)/F(1,5) == F(15,4)
print('PASS: actual direct-field rate below pi for delta <= 1/21000')
PY
```

## Scope and review

The estimate covers all physical output spins in the displayed band. It uses the complete source-plus-output total variation and exact retained equations, so it does not import the field of an old Legendre profile or assume a new signed cancellation. Thermal and angular conditions beyond their preservation of the ordinary and g equations are not needed for this conclusion.

The result leaves the field on \(e>\delta a\) uncontrolled by this certificate. It is a direct-field statement about \(R_Cf_a\), not the inverse response \(R_CP_C^{-1}f_a\), the true threshold, or full inverse energy. Therefore it supplies no complete-spectrum or new feasible-\(\kappa\) assertion.

An independent reviewer first derived the optimized radius, its boundary case and the exact rate margin, and checked the fixed-p, diagonal and angular total-variation premises against the canonical construction. The reviewer then read (1)–(8) in full and replayed the embedded rational arithmetic; both reviews passed without a mathematical correction. The root reviewer separately read the complete note and passed the physical support, total variation, finite field bound, radius optimization and included delta endpoint. The review distinguishes this direct-field estimate from a coefficient-approximation bound and from any inverse-energy statement. No integration, source approximation or finite field evaluation was performed.
