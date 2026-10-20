# Reflected sign of the translated Laguerre family

Date: 2026-10-20. Status: an actual negative primary value is proved for the charge-growing translated Laguerre family whenever its fixed translation parameter satisfies \(\tau\ge1\). Together with the [complete vacuum decision](translated-laguerre-vacuum.md), this excludes the family at every fixed shifted-gap ratio below one. This is a restriction on a proposed functional family, not a physical spectral bound.

The [entry](../ENTRY.md) was read in full. The proof uses exact generating functions and fixed-dimensional saddle localization. No sampled optimization, previous certificate replay, or numerical sign test is used.

## Family and conclusion

Use the exact polynomial involution and complete vacuum from [Vacuum-null Fourier projection](vacuum-null-projection.md). Put
\[
A=2\pi a,\qquad \delta=2\pi,\qquad
C_A(u)=(u+A)(u+A-\delta)(u+A-2\delta).
\tag{1}
\]
Fix \(\rho>0\) and \(\tau\ge1\), and let \(N/A\to\rho\). Define
\[
r_A(u)=L_N(u-\tau A),\qquad
Q_A(u)=(b_A-u)C_A(u)^2r_A(u)^2,\qquad
P_A=TQ_A-Q_A.
\tag{2}
\]
Assume \(b_A\ge0\) and \(\limsup b_A/A<1\). Then, for every sufficiently large \(A\),
\[
\boxed{
P_A(v_A)<0,\qquad
v_A=A+\frac{4N}{\tau+1}>A>b_A.
}
\tag{3}
\]
Thus the complete primary half-line condition fails at an explicit point. In physical energy units the point is
\[
\frac{E_A}{a}
=1+\frac{4(N/A)}{\tau+1},
\qquad
E_A=\frac{v_A}{2\pi}.
\tag{4}
\]
The argument includes the full subtraction \(P_A=TQ_A-Q_A\). It does not infer a negative inverse transform from the growth of its modulus.

In what follows write \(\rho_A=N/A\), and use
\[
t_A=\sqrt{1+\frac{4\rho_A}{\tau+1}},\qquad
\zeta_A=\frac{t_A-1}{t_A+1},\qquad
y_A=t_A^2,\qquad v_A=Ay_A.
\tag{5}
\]
The exact parameter \(\rho_A\) is used at each charge, so no assumption about an integer-rounding offset is needed.

## Exact two-variable transform

For a small complex parameter \(\varepsilon\), define
\[
G_A(v;\varepsilon)
=\int_0^\infty
J_0(2\sqrt{uv})e^{-(1-\varepsilon)u}r_A(u)^2\,du.
\tag{6}
\]
All derivatives used below are justified by Gaussian decay at each finite \(A,N\). The Laguerre generating function and
\[
\int_0^\infty e^{-qu}J_0(2\sqrt{uv})\,du
={1\over q}e^{-v/q}\qquad(\operatorname{Re}q>0)
\tag{7}
\]
give the exact coefficient representation
\[
\begin{aligned}
G_A(v;\varepsilon)
=[z^Nw^N]\,
&\frac{1}{(1-z)(1-w)\,[q(z,w)-\varepsilon]}\\
&\times\exp\left[
\tau A\left(\frac z{1-z}+\frac w{1-w}\right)
-\frac{v}{q(z,w)-\varepsilon}
\right],
\end{aligned}
\tag{8}
\]
where
\[
q(z,w)=\frac{1-zw}{(1-z)(1-w)}.
\tag{9}
\]
At \(\varepsilon=0\) the prefactor in (8) is \((1-zw)^{-1}\).

On the diagonal \(z=w=\zeta\), write \(t=(1+\zeta)/(1-\zeta)\). After including the coefficient factor \(z^{-N}w^{-N}\), the phase per unit \(A\), at fixed \(v=Ay\), is
\[
\Phi_\varepsilon(t)
=\tau(t-1)-\frac{y}{t-\varepsilon}
-2\rho_A\log\frac{t-1}{t+1}.
\tag{10}
\]
At \(y=y_A\) and \(\varepsilon=0\), its stationary point is \(t=t_A\), because
\[
\tau+\frac{y_A}{t_A^2}
={4\rho_A\over t_A^2-1}
=\tau+1.
\tag{11}
\]

## Global localization of the coefficient integral

The positive real saddle in (8) controls the actual coefficient. Here is a whole-torus bound, rather than a formal stationary-point selection. For \(|z|=|w|=\zeta<1\), let
\[
h(z,w)=1-\frac1{q(z,w)}
=\frac{z+w-2zw}{1-zw}.
\]
Then
\[
\operatorname{Re}h(z,w)\le\frac{2\zeta}{1+\zeta}.
\tag{12}
\]
To verify this, put \(z=\zeta e^{i(s+d)}\), \(w=\zeta e^{i(s-d)}\). At fixed \(s\), the real part is affine in \(\cos d\). Its maximum therefore occurs at an endpoint, where \(z=w=\xi\), \(|\xi|=\zeta\), after possibly changing the sign of \(\xi\). There
\[
h(\xi,\xi)=\frac{2\xi}{1+\xi},
\]
whose real part is largest at \(\xi=\zeta\). This proves (12).

Also
\[
\operatorname{Re}\frac z{1-z}\le\frac{\zeta}{1-\zeta},
\]
strictly unless \(z=\zeta\). Since \(\tau>0\), the real part of the entire phase has a unique maximum on this torus at \(z=w=\zeta\). Every fixed angular complement has a strict exponential deficit.

The maximum is nondegenerate. In the coordinates \(s,d\) above, the two quadratic losses are
\[
\begin{aligned}
c_s&=\frac{\tau\zeta(1+\zeta)}{(1-\zeta)^3}
+\frac{y\zeta(1-\zeta)}{(1+\zeta)^3},\\
c_d&=\frac{\tau\zeta(1+\zeta)}{(1-\zeta)^3}
+\frac{y\zeta}{1-\zeta^2},
\end{aligned}
\tag{13}
\]
both strictly positive. The linear term in \(s\) cancels by the coefficient saddle equation. Consequently
\[
G_A(v_A;0)
=\frac{k_A}{A}\exp[A\Phi_0(t_A)]
\bigl(1+O(A^{-1})\bigr),
\qquad k_A\longrightarrow k>0.
\tag{14}
\]
All parameters stay in compact subsets of their admissible ranges.

The same expansion holds analytically for sufficiently small complex \(\varepsilon\), with the stationary point continued by the implicit function theorem. The coefficient contours deform within \(|z|,|w|<1\), where (8) is analytic. Nondegeneracy and the strict complementary angular deficit persist under a sufficiently small perturbation. This gives a locally uniform analytic expansion and permits the fixed number of derivatives used next.

## Negative sixth centered moment

Let \(t(\varepsilon)\) denote that continued stationary point and put
\[
\Psi_A(\varepsilon)
=\Phi_\varepsilon(t(\varepsilon))-\Phi_0(t_A).
\]
At the reflected point,
\[
\Psi_A'(0)=-1.
\tag{15}
\]
The second derivative is strictly negative. Indeed, at \(t=t_A\),
\[
\Phi_{tt}
=\frac{2(\tau t_A^2+1)}{t_A(t_A^2-1)}>0,\qquad
\Phi_{\varepsilon\varepsilon}=-\frac2{t_A},
\qquad
\Phi_{\varepsilon t}=\frac2{t_A}.
\]
The stationary-value derivative therefore gives
\[
\boxed{
\Psi_A''(0)
=\Phi_{\varepsilon\varepsilon}
-\frac{\Phi_{\varepsilon t}^2}{\Phi_{tt}}
=-\sigma_A^2,\qquad
\sigma_A^2=\frac{2t_A(\tau+1)}{\tau t_A^2+1}>0.
}
\tag{16}
\]
The negative sign is allowed because (6) is a Hankel integral, not a positive probability average.

For a polynomial \(F\), normalize its insertion by
\[
\langle F(u)\rangle_A
=\frac{\displaystyle\int_0^\infty
J_0(2\sqrt{uv_A})e^{-u}r_A(u)^2F(u)\,du}
{G_A(v_A;0)}.
\tag{17}
\]
The analytic expansion following (14), multiplied by \(e^{A\varepsilon}\), has zero leading first cumulant and second cumulant \(-A\sigma_A^2+O(1)\). Differentiating it a fixed number of times gives
\[
\begin{aligned}
\langle(u+A)^6\rangle_A
&=-15A^3(\sigma_A^2)^3+O(A^2),\\
\langle(u+A)^7\rangle_A&=O(A^3),\\
\langle(u+A)^j\rangle_A
&=O\!\left(A^{\lfloor j/2\rfloor}\right)
\qquad(0\le j\le5).
\end{aligned}
\tag{18}
\]
For the odd powers this follows because every nonzero cumulant partition either contains a block of size at least three or uses an \(O(1)\) first cumulant. These are statements about the actual normalized integrals.

Write \(w=u+A\). The three full vacuum factors give
\[
C_A(u)^2=w^6-6\delta w^5+13\delta^2w^4-12\delta^3w^3+4\delta^4w^2.
\tag{19}
\]
Since \(b_A-u=b_A+A-w\), equations (18) and (19) imply
\[
\boxed{
\frac{e^{-v_A}(TQ_A)(v_A)}{G_A(v_A;0)}
=-15(b_A+A)A^3(\sigma_A^2)^3+O(A^3)<0.
}
\tag{20}
\]
The leading term has order \(A^4\), while every null-shift correction has smaller order. Thus all three exact vacuum factors have been retained in the sign decision.

## The direct term is exponentially smaller

It remains to compare the positive compensation \(-e^{-v_A}Q_A(v_A)\) with (20). Its polynomial factor is \(O(A^7)\), so it suffices to compare
\[
e^{-Ay_A}r_A(Ay_A)^2
\quad\hbox{with}\quad G_A(v_A;0).
\tag{21}
\]
There are two exhaustive cases.

If \(y_A\le\tau\), all roots of \(r_A\) are strictly larger than \(\tau A\). Factoring \(r_A\) over its positive roots therefore gives
\[
|r_A(Ay_A)|\le r_A(-A).
\tag{22}
\]
The ordinary one-variable generating-function saddle at \(\zeta_A\) gives
\[
r_A(-A)^2
=\frac{\widetilde k_A}{A}
\exp\left\{
A\left[
\frac{2(\tau+1)\zeta_A}{1-\zeta_A}
-2\rho_A\log\zeta_A
\right]\right\}
\bigl(1+O(A^{-1})\bigr),
\tag{23}
\]
with \(\widetilde k_A\to\widetilde k>0\). Subtracting this exponent from (14) yields \(1-2t_A\). Hence (22) implies
\[
\frac{e^{-Ay_A}r_A(Ay_A)^2}{G_A(v_A;0)}
\le C\exp[-A(t_A-1)^2].
\tag{24}
\]
Its exponent has a fixed positive margin.

If \(y_A\ge\tau\), the elementary bound
\[
e^{-x}L_N(x)^2\le1\qquad(x\ge0)
\tag{25}
\]
gives \(e^{-Ay_A}r_A(Ay_A)^2\le e^{-A\tau}\). For completeness, (25) follows directly from
\[
\mathcal H[e^{-u}L_N(u)^2](x)=e^{-x}L_N(x)^2,
\]
the product identity \(T[L_N^2]=L_N^2\), the bound \(|J_0|\le1\), and Laguerre orthonormality \(\int_0^\infty e^{-u}L_N(u)^2du=1\).

At the reflected saddle,
\[
\boxed{
\Phi_0(t_A)+\tau
=(\tau-1)t_A-2\rho_A\log\zeta_A>0
\qquad(\tau\ge1).
}
\tag{26}
\]
Equations (14), (25), and (26) again give a strict exponential deficit for the direct term. Polynomial powers of \(A\) cannot remove either deficit. Combining with (20) proves (3).

## Consequence and limitation

For fixed \(\rho,\tau>0\), \(N/A\to\rho\), and \(\limsup b_A/A<1\), the translated Laguerre construction cannot have both positive complete vacuum and nonnegative primary response on the whole half-line:

* For \(0<\tau<1\), the [vacuum Rayleigh quotient](translated-laguerre-vacuum.md) tends to \(x_2A\) with \(x_2>1\), so its complete vacuum is negative eventually.
* For \(\tau\ge1\), the explicit primary value (3) is negative eventually, irrespective of the vacuum sign.

In particular, broad Laguerre bandwidth and degree proportional to charge do not by themselves repair this rank-one family. The failure is a resolved reflected sign change of the actual response, including its direct compensating term.

The result does not exclude arbitrary positive semidefinite generators in (18) of [the projection note](vacuum-null-projection.md), charge-dependent mixtures of different translated shapes, other zero distributions, or a changing number of null factors. No new bound on the physical spectrum class is claimed.

There is one immediate uniform extension. If the translation itself satisfies \(\tau_A\to1\), while \(N/A\to\rho>0\), then \(y_A>\tau_A\) eventually and the gap in (26) tends to \(-2\rho\log\zeta>0\). The coefficient saddle and all finite derivative estimates above are uniform on a compact neighborhood of these parameters. Hence the same negative primary value persists, including when \(\tau_A-1=O(A^{-1})\). This extension uses no vacuum-sign decision in that transition window.
