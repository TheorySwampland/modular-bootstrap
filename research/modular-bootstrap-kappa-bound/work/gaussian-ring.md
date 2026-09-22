# Gaussian-ring dual test

## Scope

This note studies a concrete scalar Hankel model for a noncompact dual witness. It proves that a finite family of rings with one fixed Gaussian width cannot produce a nonnegative source-to-exterior relative exponent for \(0<\kappa<\beta<1\). The coefficients may depend arbitrarily on the large parameter and may impose an exact zero at the threshold. The number of rings, their positive radii, and their common width remain fixed before \(a\to\infty\).

This is a limitation of the specified test family. It is not a lower bound on an actual correction, a theorem about the full spin kernel, or an obstruction to spectra with \(\kappa<1\). A scalar Fourier-odd function has not thereby been proved to give an admissible full modular dual functional. Different widths within one combination, radii depending on \(a\), and a number of rings growing with \(a\) are outside the finite-family theorem below.

## Transform

Use

\[
(Hf)(E)=2\pi\int_0^\infty J_0(4\pi\sqrt{Ee})f(e)\,de.
\]

For \(s>0\), \(d\ge0\), set

\[
f_{s,d,a}(E)=e^{-2\pi s(E+da)}I_0(4\pi s\sqrt{daE}),
\qquad v_{s,d,a}=f_{s,d,a}-Hf_{s,d,a}.
\]

The exact transform is

\[
\boxed{Hf_{s,d,a}(E)=s^{-1}e^{-2\pi E/s}J_0(4\pi\sqrt{daE}).}
\tag{1}
\]

To check the normalization, identify \(E=|x|^2/2\) in \(\mathbb R^2\) and use the Fourier kernel \(e^{-2\pi i x\cdot\xi}\). The function \(f\) is the angular average of \(e^{-\pi s|x-y|^2}\) over \(|y|^2=2da\). The planar Gaussian transform is \(s^{-1}e^{-\pi|\xi|^2/s}\); averaging its translation phase gives the displayed \(J_0\). Polar measure is \(2\pi\,de\), precisely the stated Hankel operator. Fourier inversion on radial Schwartz functions gives \(H^2f=f\), hence \(Hv=-v\).

At the origin,

\[
v_{s,d,a}(0)=e^{-2\pi sda}-s^{-1}.
\tag{2}
\]

For two distinct positive radii, the combination

\[
v_{s,d_1,a}-
\frac{e^{-2\pi sd_1a}-s^{-1}}{e^{-2\pi sd_2a}-s^{-1}}
v_{s,d_2,a}
\tag{3}
\]

vanishes exactly at zero for all sufficiently large \(a\). Both coefficients tend in magnitude to one. The finite-family result permits this choice and much more general coefficient dependence.

## Single ring

Write \(r=\sqrt d\), \(y=\sqrt{E/a}\). After multiplying by the critical scalar majorant \(e^{4\pi\sqrt{aE}}\), the exponential profiles, normalized by \(2\pi a\), are

\[
F_r(y)=2y-s(y-r)^2
=B_r-s(y-y_r)^2,
\quad B_r=2r+s^{-1},\quad y_r=r+s^{-1},
\]

\[
G(y)=2y-y^2/s=s-(y-s)^2/s.
\tag{4}
\]

For \(d>0\), the positive-real Bessel asymptotics [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1) and [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3) show that polynomial prefactors do not change these rates. Absolute-value integration of \(f-Hf\) cannot lose a leading exponential through cancellation: on the negative lobes of \(J_0\), its two contributions add in absolute value. Such lobes occupy a fixed fraction of a small interval about any fixed \(y>0\) as \(a\to\infty\).

For \(k=\sqrt\kappa\), \(b=\sqrt\beta\), and \(u_+=\max(u,0)\), the exact logarithmic rates of the absolute source and exterior integrals are respectively

\[
\max\{B_r-s(y_r-k)_+^2,\ s-(s-k)_+^2/s\},
\tag{5}
\]

\[
\max\{B_r-s(b-y_r)_+^2,\ s-(b-s)_+^2/s\}.
\tag{6}
\]

The DLMF version consulted is 1.2.8, released 2026-09-15, accessed 2026-09-22. The integrals use \(dE\) and the critical majorant. Fixed polynomial factors positive and bounded above and below by powers of \(a\) near the relevant saddle do not change the rates. The formulas also hold for \(d=0,s\ne1\), by direct comparison of two Gaussians. For \(d=0,s=1\), the witness is identically zero and both rates are \(-\infty\).

A global dominant saddle always lies at \(y\ge1\). If \(s<1\), then \(B_r\ge1/s>s\) and \(y_r>1\). If \(s\ge1\) and \(s\ge B_r\), the Hankel saddle is \(y=s\ge1\). If \(B_r\ge s\), then

\[
r\ge\frac{s-s^{-1}}2,
\qquad y_r\ge\frac{s+s^{-1}}2\ge1.
\tag{7}
\]

Thus the exterior \(E\ge\beta a\), with \(\beta<1\), contains a dominant global saddle, whereas the source \(E\le\kappa a\), with \(\kappa<1\), has strictly smaller rate. Balancing the unrestricted shell and Hankel maxima gives \(r=(s-s^{-1})/2\), possible only for \(s\ge1\), and places the shell saddle at \(E/a=(s+s^{-1})^2/4\ge1\).

## Finite combination

Fix \(s>0\), distinct \(r_1,\ldots,r_m>0\), and \(0<\kappa<\beta<1\). For arbitrary real or complex coefficients depending on \(a\), normalize

\[
V_a(E)=\sum_{i=1}^m c_i(a)v_{s,r_i^2,a}(E),
\qquad\max_i|c_i(a)|=1.
\]

Define

\[
N_a=\int_0^{\kappa a}|V_a(E)|e^{4\pi\sqrt{aE}}\,dE,
\qquad
D_a=\int_{\beta a}^\infty|V_a(E)|e^{4\pi\sqrt{aE}}\,dE.
\tag{8}
\]

**Proposition.** There are \(C,A,\delta>0\), depending only on the fixed parameters, such that every coefficient choice and every \(a\ge A\) obey

\[
\boxed{\frac{N_a}{D_a}\le C a^{3/2}e^{-2\pi\delta a}.}
\tag{9}
\]

Thus cancellations among finitely many rings, including exact threshold cancellation, cannot produce a nonnegative relative exponent.

### Cancellation estimate

Fix \(y_0>0\) and examine \(E=ay_0^2+t\), \(-1\le t\le1\). Bessel asymptotics uniformly in this fixed window give

\[
e^{4\pi\sqrt{aE}}f_{s,r_i^2,a}(E)
=a^{-1/2}C_i^f e^{2\pi aF_{r_i}(y_0)}
\bigl(e^{\lambda_i t}+O(a^{-1})\bigr),
\]

\[
e^{4\pi\sqrt{aE}}Hf_{s,r_i^2,a}(E)
=a^{-1/2}C_i^H e^{2\pi aG(y_0)}
\bigl(e^{\lambda_Ht}\cos(\theta_{i,a}+\omega_i t)+O(a^{-1})\bigr),
\tag{10}
\]

where \(C_i^f,C_i^H>0\) depend only on the fixed parameters and

\[
\lambda_i=\frac{2\pi}{y_0}(1-sy_0+sr_i),\qquad
\lambda_H=\frac{2\pi}{y_0}-\frac{2\pi}{s},\qquad
\omega_i=\frac{2\pi r_i}{y_0}>0,
\]

\[
\theta_{i,a}=4\pi ar_i y_0-\pi/4.
\]

The \(3m\) complex exponents \(\lambda_i\), \(\lambda_H+i\omega_i\), and \(\lambda_H-i\omega_i\) are all distinct. Their exponentials are linearly independent on \([-1,1]\). Norm equivalence in this fixed finite-dimensional space supplies a constant lower bound on the \(L^1\) norm in terms of the largest coefficient. Splitting each cosine into two exponentials absorbs every phase into its coefficients without changing their magnitude. The total error in (10) is at most \(C/a\) times the largest coefficient, and is absorbed uniformly for sufficiently large \(a\). Consequently

\[
\int_{ay_0^2-1}^{ay_0^2+1}
|V_a(E)|e^{4\pi\sqrt{aE}}\,dE
\ge c a^{-1/2}
\max_i\left\{
|c_i|e^{2\pi aF_{r_i}(y_0)},
|c_i|e^{2\pi aG(y_0)}\right\}.
\tag{11}
\]

This permits exponentially small coefficients and arbitrary phases. Excluding zero radii matters: a zero frequency could collide with a real exponential in (10).

### Exterior estimate

Put \(w_i=-\log|c_i|/(2\pi a)\), taking \(w_i=+\infty\) when \(c_i=0\), and set

\[
L_a=\max\left\{s,\max_i(B_{r_i}-w_i)\right\}.
\tag{12}
\]

Some coefficient has magnitude one, so \(L_a\ge\max(s,s^{-1})\). If \(s<1\), the maximum in (12) is achieved by a shell and every shell center exceeds one. Using (11) at that shell center gives

\[
D_a\ge c a^{-1/2}e^{2\pi aL_a}.
\tag{13}
\]

If \(s\ge1\) and \(L_a=s\), use (11) at \(y_0=s\). Otherwise choose a shell with \(B_{r_i}-w_i=L_a>s\). Since \(w_i\ge0\), (7) places its center above one, and (11) again proves (13). Only finitely many centers are used, giving uniform constants. Each chosen window eventually lies in the exterior because \(\beta<1\).

### Source estimate

Set

\[
A_i=B_{r_i}-s(y_{r_i}-k)_+^2,
\qquad A_H=s-(s-k)_+^2/s,
\qquad k=\sqrt\kappa<1.
\]

Using \(I_0(x)\le e^x\) and \(|J_0(x)|\le1\),

\[
N_a\le Ca\exp\left(2\pi a\max\{A_H,\max_i(A_i-w_i)\}\right).
\tag{14}
\]

The constants

\[
\delta_i=\max(s,B_{r_i})-A_i,
\qquad
\delta_H=\max(s,s^{-1})-A_H
\]

are strictly positive. For \(\delta_i\), if \(B_{r_i}<s\) this is immediate; otherwise (7) and its \(s<1\) counterpart put the shell maximum beyond \(k<1\). For \(\delta_H\), use \(s\ge1>k\) when \(s\ge1\), and \(s^{-1}>s\) when \(s<1\).

Since \(L_a\ge s\) and \(L_a\ge B_{r_i}-w_i\),

\[
L_a-(A_i-w_i)
\ge\max(s+w_i,B_{r_i})-A_i\ge\delta_i.
\]

Also \(L_a-A_H\ge\delta_H\). Taking \(\delta=\min(\delta_H,\delta_1,\ldots,\delta_m)>0\), equations (13) and (14) prove (9).

## Interpretation

Positive polynomial factors in (8) change only the polynomial prefactor in (9), provided they have polynomial upper bounds on the source and polynomial lower bounds on every selected exterior window. The result therefore applies to a scalar source dominated by the critical majorant up to polynomial factors, with the corresponding polynomially weighted relative-error denominator. A signed source overlap is bounded by \(N_a\), so source cancellations cannot improve the conclusion.

This rules out the specified noncompact extension of fixed-order thermal tests as a way to obtain a positive relative exponent below \(\kappa=1\). It does not rule out a width or radius varying with \(a\), a growing number of rings, a different Hankel-odd family, or a full-spin functional with additional information.

## Review

The transform and the single-ring source/exterior rates were independently checked by the `ring_single` subagent. That reviewer subsequently audited the saved finite-combination proof and confirmed the local exponents, uniform error absorption for arbitrary coefficient phases and magnitudes, exterior saddle selection, and strictly positive rate gap. A separate child of that reviewer independently confirmed the local finite-dimensional estimate. No substantive gap was found. No numerical sampling or computation is used in the proof.
