# Finite canonical source with a controlled remainder

The exact denominator-one canonical source can be truncated at total chiral degree \(N_a=\lceil5a\rceil\) before applying the full inverse. For the same minimum-energy anchor and the same protected integer multiplicity, this changes the complete exterior response at rate at most \(2.983228\), and changes its weighted all-spin annulus deficit at rate at most \(6.438409\). The latter is strictly below the required cap \(7.539822\ldots\).

The threshold coefficient is thereby reduced to a finite positive sum of explicitly specified, signed full-inverse moments. All of those moments can be obtained from the single affine threshold solve already defining \(\zeta_D\). Their signs remain unresolved. This is a truncation of the canonical source, not of the full operator or its inverse.

The [entry](../ENTRY.md) was reread in full. The actual canonical source and full inverse are those of [screened vacuum deficit](screened-vacuum-deficit.md). The fixed anchor throughout this note is the [minimum-energy anchor](minimum-energy-anchor.md), including its complete density and endpoint column estimates. No earlier numerical producer is replayed.

## Exact positive source expansion

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\qquad C=\beta a,\qquad
I=\Omega_D,\qquad P_I=I+R_I.
\tag{1}
$$

Take \(a>2\). For a physical input \(z=(E,J)\), put \(u=(E+J)/a\), \(v=(E-J)/a\), and define

$$
\alpha_p(a)=\frac{(2\pi a)^{2p}}{(2p)!}
\left[1-\left(1-\frac2a\right)^p\right]>0
\qquad(p\ge1).
\tag{2}
$$

The exact vacuum null factor gives the absolutely convergent expansion

$$
\begin{aligned}
\rho_a^{(1)}(E,J)
&=2D_a(E+J)D_a(E-J)\\
&=2\sum_{p,q\ge1}\alpha_p(a)\alpha_q(a)u^pv^q,\\
D_a(s)&=\cosh(2\pi\sqrt{as})
-\cosh(2\pi\sqrt{(a-2)s}).
\end{aligned}
\tag{3}
$$

Set

$$
\begin{aligned}
N_a&=\lceil5a\rceil,\qquad h_{pq,a}(E,J)=u^pv^q,\\
H_a(E,J)&=2\sum_{\substack{p,q\ge1\\p+q\le N_a}}
\alpha_p(a)\alpha_q(a)h_{pq,a}(E,J),\\
T_a(E,J)&=\rho_a^{(1)}(E,J)-H_a(E,J)\ge0.
\end{aligned}
\tag{4}
$$

There are \(N_a(N_a-1)/2\) ordered monomials. Every retained term preserves both exact physical-edge null factors: it vanishes when either \(E+J\) or \(E-J\) is zero. On the scalar row it vanishes at least quadratically at the origin. The difference \(a^p-(a-2)^p\) in every coefficient is retained exactly.

Weighting each omitted term by \(4^{p+q}\) gives the elementary pointwise tail estimate

$$
\begin{aligned}
0\le T_a(E,J)
&\le 4^{-N_a}\,2D_a\bigl(4(E+J)\bigr)
                         D_a\bigl(4(E-J)\bigr)\\
&\le C_0 a^2(E^2-J^2)
\exp\!\left[8\pi\sqrt{ab(E,J)}-N_a\log4\right],\\
b(E,J)&=\frac{E+\sqrt{E^2-J^2}}2.
\end{aligned}
\tag{5}
$$

For the second line use \(D_a(4s)\le\cosh(4\pi\sqrt{as})-1\le8\pi^2as\,e^{4\pi\sqrt{as}}\). The identity \(\sqrt{E+J}+\sqrt{E-J}=2\sqrt b\) then gives its exponent. The factor \(E^2-J^2\) makes the estimate integrable at every spin edge and at the scalar origin with the actual reference measure \(d\omega_J=dE/\sqrt{E^2-J^2}\).

## Finite signed coefficient of the same full inverse

Retain the full inverse and the minimum-anchor data

$$
\begin{aligned}
K_D(x,z)&=R(x,z)-R_{xI}P_I^{-1}R_{Iz},\\
\zeta_D(z)&=c_{J_z}-t(P_I^{-1}R_{Iz}\,d\omega),\\
A_D^*(x)&=\frac{\zeta_D(x)}{\mathfrak c_D},\qquad
K_D^*(x,z)=K_D(x,z)
-\frac{\zeta_D(x)\zeta_D(z)}{\mathfrak c_D},\\
\mathfrak c_D&=e^{-8\pi D+o(D)}.
\end{aligned}
\tag{6}
$$

Here \(c_0=-1\), \(c_J=2d(|J|)\) for \(J\ne0\). Formula (6) is also used with a band input \(z\in I\), while the output \(x\) is exterior. Every arithmetic term and the scalar rank term remain in \(R\).

For each retained monomial, define the exact full-inverse coefficient

$$
\begin{aligned}
v_{pq,a}&=P_I^{-1}h_{pq,a},\\
\mu_{pq}(a)&=t(v_{pq,a}\,d\omega),\\
k_{pq}(x;a)&=R_{xI}v_{pq,a}
-\frac{\zeta_D(x)}{\mathfrak c_D}\mu_{pq}(a).
\end{aligned}
\tag{7}
$$

These coefficients are real but are not asserted to have one sign. The canonical threshold coefficient and its finite approximation are

$$
\begin{aligned}
\tau_a&=t(P_I^{-1}\rho_a^{(1)}|_I\,d\omega),\\
\tau_{a,N}
&=2\sum_{\substack{p,q\ge1\\p+q\le N_a}}
\alpha_p(a)\alpha_q(a)\mu_{pq}(a),\\
\tau_a-\tau_{a,N}
&=t(P_I^{-1}T_a|_I\,d\omega).
\end{aligned}
\tag{8}
$$

Thus (8) is a finite positive sum of signed full-inverse coefficients, with a remainder quantified below.

There is no need to solve a new inverse problem for every \(\mu_{pq}\). The accepted affine threshold representation defines

$$
u_c=c-P_I^{-1}(R_Ic),\qquad
\mu_{pq}(a)=\int_I u_c(z)h_{pq,a}(z)\,d\omega(z).
\tag{9}
$$

The scalar constant in \(c\) is not a Hilbert vector; \(R_Ic\) is a well-defined Hilbert input. Equation (9) follows by cutting off that scalar constant near zero, using \(P_I^{-1}=I-P_I^{-1}R_I\), and passing to the limit. The monomials in (7) vanish quadratically there, so the resulting moments are ordinary absolutely convergent integrals. This is the same affine solve used to define \(\zeta_D\), not a replacement of \(P_I\) by a finite matrix.

For a fixed exterior output \(x\), the coefficients \(k_{pq}\) can likewise be obtained from moments of the single function

$$
P_I^{-1}R_{Ix}-\frac{\zeta_D(x)}{\mathfrak c_D}u_c
\quad\text{on }I.
\tag{10}
$$

This follows from symmetry of the full inverse and the band identity \(K_{D;xI}=R_{xI}P_I^{-1}\).

## Quantitative remainder through the complete anchor

The minimum-anchor column estimates hold for the same anchor for every fixed \(q>4\pi\). With \(\tau_J=D+J^2/(4D)\), they give

$$
\begin{aligned}
\frac{|\zeta_D(z)|}{\sqrt{\mathfrak c_D}}
&\le\operatorname{poly}_q(a)
e^{q\sqrt D\sqrt{\tau_J-E}},\qquad z\in I,\\
|K_D^*(x,z)|
&\le\operatorname{poly}_q(a,E_x)
e^{q\sqrt D\sqrt{\tau_J-E}+o(a)},\qquad x\notin I.
\end{aligned}
\tag{11}
$$

The raw physical kernel is absorbed in the second line. Its anchored term includes the complete density \(A_D^*=\zeta_D/\mathfrak c_D\), so (11) does not omit the threshold correction.

Write \(r=b/a\) and \(s=J^2/(4a^2r)\). Inside \(I\), \(0\le s\le r\le\kappa\), and

$$
\frac{D(\tau_J-E)}{a^2}
=(\kappa-r)(\kappa-s)\le\kappa(\kappa-r).
\tag{12}
$$

Combining (5), (11), and (12), the relevant action is bounded by

$$
\begin{aligned}
&\max_{0\le r\le\kappa}
\left[8\pi\sqrt r+q\sqrt{\kappa(\kappa-r)}\right]
-5\log4\\
&\hspace{2em}=
\sqrt\kappa\sqrt{(8\pi)^2+q^2\kappa}-5\log4.
\end{aligned}
\tag{13}
$$

The scalar origin, all integer rows, and their spin-edge integrals contribute only polynomial factors because of the explicit prefactor in (5). Neither the truncated source nor the resulting anchor depends on the estimating \(q\). Taking the charge limit and then \(q\downarrow4\pi\) proves

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log|\tau_a-\tau_{a,N}|
&\le L_{\rm cut}-4\pi\kappa,\\
\left|\int_I K_D^*(x,z)T_a(z)\,d\omega(z)\right|
&\le\operatorname{poly}(a,E_x)
e^{L_{\rm cut}a+o(a)},\\
L_{\rm cut}
&=4\pi\sqrt{\kappa(4+\kappa)}-5\log4\\
&=\frac{\pi\sqrt{249}}5-10\log2
=2.983227374651\ldots .
\end{aligned}
}
\tag{14}
$$

The threshold-coefficient error rate in the first line is \(1.098271782497\ldots\). Its factor \(\sqrt{\mathfrak c_D}\) comes from the first line of (11). Multiplication by the actual exterior anchor \(A_D^*\) restores precisely the full-response rate \(L_{\rm cut}\), since \(|A_D^*|\le\operatorname{poly}(a,E_x)e^{4\pi\kappa a+o(a)}\). Thus the small error for \(\tau\) has not been substituted directly for the larger error in its anchored response.

## Same protected column and deficit cap

Keep the protected integer \(M_a\), \(g=(D,0)\), and the exterior direct canonical density exactly. Define the finite-source comparison by

$$
\begin{aligned}
r_{a,N}^*(x)=\rho_a^{(1)}(x)
&-2\sum_{\substack{p,q\ge1\\p+q\le N_a}}
\alpha_p(a)\alpha_q(a)k_{pq}(x;a)\\
&+M_aK_D^*(x,g).
\end{aligned}
\tag{15}
$$

This is a comparison density; no independent modularity is asserted for it. The actual canonical comparison from the minimum-anchor construction is
\[
r_a^{[1],*}
=\rho_a^{(1)}-R_{\cdot I}P_I^{-1}\rho_a^{(1)}
+\frac{\zeta_D}{\mathfrak c_D}\tau_a
+M_aK_D^*(\cdot,g).
\]
The protected column cancels exactly in their difference. Equations (7)–(8) therefore give

$$
\boxed{
r_a^{[1],*}(x)-r_{a,N}^*(x)
=-\int_I K_D^*(x,z)T_a(z)\,d\omega(z).
}
\tag{16}
$$

For either density \(r\), form the same weighted all-spin annulus deficit

$$
\mathcal M_a[r]=
\sum_J\int_{\Omega_C\setminus\Omega_D}
e^{4\pi R_C(E,J)}
\bigl(\varepsilon\rho_a^{(1)}(E,J)-r(E,J)\bigr)_+
\,d\omega_J(E),
\quad
R_C=\sqrt{C^2-CE+J^2/4},
\tag{17}
$$

with the same fixed floor fraction \(0\le\varepsilon<1\). The annulus has polynomial reference volume, including its integrable spin edges, and \(R_C\le a\sqrt{\beta(\beta-\kappa)}\). Positive part is 1-Lipschitz. Thus (14) and (16) imply

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\left|\mathcal M_a[r_a^{[1],*}]
-\mathcal M_a[r_{a,N}^*]\right|
&\le L_{\rm cut}+4\pi\sqrt{\beta(\beta-\kappa)}\\
&=6.438408047721\ldots\\
&<\frac{12\pi}{5}
=7.539822368615\ldots .
\end{aligned}
}
\tag{18}
$$

Consequently the strict desired cap holds for \(r_a^{[1],*}\) if and only if it holds for the finite-source comparison (15). An attained rate at or above the cap also transfers. Combining (18) with the separate full-MWK-to-canonical comparison in the minimum-anchor note gives a difference of rate at most \(6.533301\) from the actual full-MWK initializer's moment, still below the cap.

The finite sum in (15) retains the same full inverse, minimum anchor, vacuum null factors, integer-spin sampling, and protected column. The unresolved task is now the signed action of its explicit finite set of coefficients, or an equivalent evaluation through (9)–(10). Positivity of the expansion coefficients does not establish positivity of those full-inverse coefficients, and no sign of the actual initialized density is claimed.

The companion [canonical deficit polynomial](canonical-deficit-polynomial.md) combines this source reduction with a finite output profile, retaining three actual full-operator solves and a total weighted comparison error below the deficit cap.
