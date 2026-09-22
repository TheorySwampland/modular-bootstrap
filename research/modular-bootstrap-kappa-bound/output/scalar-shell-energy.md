# Angular obstruction to scalar shell energy

Date: 2026-09-22. Every family of scalar-only shell outputs at the benchmark has an asymptotic total compact-seed energy rate above the sufficient remote-observation budget. This includes the actual-source Riesz profile in [physical-cost-gram.md](physical-cost-gram.md), regardless of how many thermal moments it matches. The obstruction comes from an exact modular null functional that vanishes identically on the scalar row and retains the full leading all-spin source action.

The result concerns a specified energy budget. It is not a universal upper bound on κ, does not exclude spinning shell output, and does not prove that a scalar-output construction with a larger energy must fail a sharper spatial observation test. The previously certified moment and reserve bounds remain valid.

## Statement and inherited input

Fix

\[
0<\kappa<\frac{\gamma}{1+\gamma},\qquad 0<\gamma<1,
\qquad \kappa<\beta<\gamma,
\qquad b=\kappa a,\ B=\beta a,\ C=\gamma a.
\tag{1}
\]

Use the canonical positive compression \(P_C=I+\mathcal R_C\) on the shaped physical band

\[
\Omega_C=\{(E,J):E>0,\ |J|\le E,
\ \sqrt{E+J}+\sqrt{E-J}\le2\sqrt C\}.
\]

The Hilbert measure is \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) for \(J\ne0\). Let

\[
n_a=-\mathbf1_{0<E\le b}q^{\rm vac}_a
\]

be the actual vacuum-only deletion numerator, including every spin. Let \(r_a\) be any real Hilbert numerator supported in the scalar part of \(\Omega_C\setminus\Omega_B\). No reserve bound or moment condition on r is assumed. Set

\[
F_a=(n_a,r_a),\qquad
Q_a=\langle F_a,P_C^{-1}F_a\rangle,
\qquad
M_\gamma=\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}.
\tag{2}
\]

Then

\[
\boxed{\liminf_{a\to\infty}\frac1a\log\sqrt{Q_a}
\ge4\pi M_\gamma.}
\tag{3}
\]

All constants used below are independent of r. The exact Schur identity from [spatial-construction.md](../work/spatial-construction.md) is

\[
Q_a=Q_B^{\rm seed}+\langle r_a-g,S^{-1}(r_a-g)\rangle,
\qquad Q_B^{\rm seed}=\langle n_a,P_B^{-1}n_a\rangle.
\tag{4}
\]

Here the full inherited source maximum is

\[
M(\kappa,\beta)=\max_{0\le y\le\kappa}
\left(\sqrt y+\sqrt{\beta(\beta-y)}\right).
\]

The pointwise cutoff dependence is strictly increasing for \(\beta>y\). Consequently \(M(\kappa,\beta)<M_\gamma\), even when the β maximum is interior. Since the inherited base-energy rate is \(4\pi M(\kappa,\beta)\), the same lower rate in (3) holds for the square root of the Schur correction term alone.

At \((\kappa,\beta,\gamma)=(1/10,1/5,1/4)\),

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}>\frac12=\sqrt\gamma.
\tag{5}
\]

For example, the two summands exceed \(79/250\) and \(193/1000\), respectively, so their sum exceeds \(509/1000\). Thus no scalar-only r attains a root-energy exponent at most \(4\pi\sqrt\gamma=2\pi\). This excludes such r from the sufficient remote-observation energy budget, even before imposing the threshold equation.

The proof uses the canonical compact-column modular identity, kernel symmetry, positive compression, and the absolute kernel/measure bounds stated in [inverse-rate.md](inverse-rate.md). In particular,

\[
\int_0^R E\,d\mu(E)\le3R^2\quad(R\ge2),
\qquad d\mu=\sum_Jd\omega_J,
\]

\[
|\mathcal R_{jJ}(e,E)|\le D_0eE\quad(e,E\ge2),
\qquad D_0=345895983.
\tag{6}
\]

The source input is the exact denominator-one vacuum factorization and the bounds (V2), (V5), (V6) in the inherited [vacuum constants](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md). All are mathematical inputs, not consequences of finite numerical checks.

## A scalar-zero modular null

Write

\[
\mathsf A=E\partial_E+\frac12,
\qquad
\mathsf D_J=\frac14-E\partial_E-E^2\partial_E^2+J^2\partial_E^2
=-\mathsf A^2+\mathsf A+J^2\partial_E^2.
\tag{7}
\]

For a reduced character \(\chi_{E,J}(x,y)=\sqrt y\,e^{-2\pi Ey+2\pi iJx}\), choose the hyperbolic Laplacian convention

\[
\Delta=-y^2(\partial_x^2+\partial_y^2).
\]

Direct differentiation gives \(\Delta\chi_{E,J}=\mathsf D_J\chi_{E,J}\), with E derivatives acting on the character. The Laplacian preserves modular invariance and commutes with these parameter derivatives.

Let \(H\) be the auxiliary order-zero Hankel involution,

\[
(Hv)(e)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})v(E)\,dE.
\]

Writing \(\phi_n(E)=e^{-2\pi E}L_n(4\pi E)\), the exact recurrence \(\mathsf A\phi_n=((n+1)/2)\phi_{n+1}-(n/2)\phi_{n-1}\) proves on finite Laguerre sums

\[
H\mathsf A H=-\mathsf A.
\tag{8}
\]

The half-shift is essential. The scalar part \(-\mathsf A^2+\mathsf A\) of (7) does not itself preserve Hankel oddness.

Suppose first that v is a finite sum of odd Laguerre functions \(e^{-2\pi E}L_n(4\pi E)\), with \(v(0)=0\). By the thermal functional construction in the inverse theorem, v defines a differential functional \(T_v\) annihilating every reduced modular-invariant function. The same is true of \(\mathsf A^2v\) and \((\mathsf A^4-\mathsf A^2)v\): they remain finite Hankel-odd sums by (8), and their values at zero are multiples of \(v(0)=0\).

Apply these three thermal functionals to \(\Delta^2 Z\), \(\Delta Z\), and Z, respectively. Every term in

\[
T_v(\Delta^2Z)+2T_{\mathsf A^2v}(\Delta Z)
+T_{(\mathsf A^4-\mathsf A^2)v}(Z)
\tag{9}
\]

vanishes. Its positive-energy spectral row is

\[
\bigl[\mathsf D_J^2+2\mathsf D_J\mathsf A^2
+\mathsf A^4-\mathsf A^2\bigr]v.
\]

Using \([\mathsf A,\partial_E^2]=-2\partial_E^2\), the scalar terms cancel and the remaining operator simplifies exactly to

\[
\boxed{\Psi_J(E)=J^2\left[J^2v^{(4)}(E)+6Ev^{(3)}(E)+9v''(E)\right].}
\tag{10}
\]

In particular \(\Psi_0\equiv0\). A scalar threshold is annihilated because each relevant thermal test has zero origin value; equivalently \(\Delta\sqrt y=\sqrt y/4\). A constant reduced modular term is killed by Δ when differentiated and by the odd thermal functional in the remaining term. Thus (9) applies to the canonical compact-column completions, including their threshold and constant pieces. It proves the exact all-spin null identity

\[
(I+\mathcal R)\Psi=0
\tag{11}
\]

for these finite tests. With the opposite Laplacian sign convention, the middle term of (9) changes sign and the same row (10) results.

## Compact window and closure

Fix the order \(\nu=64\). This order is independent of a and is unrelated to the orders selected for moment matching. Put \(\lambda=4\pi C\), and use the explicit window from the inverse theorem,

\[
f_{\nu,C}(E)=\mathbf1_{[0,C]}(E)
 (1-E/C)^{\nu/2}I_\nu(\lambda\sqrt{1-E/C}),
\]

\[
d_\nu=I_\nu(\lambda)-I_{\nu+1}(\lambda),\qquad
v_C=\frac{f_{\nu,C}-Hf_{\nu,C}}{d_\nu}
-\frac{f_{\nu+1,C}-Hf_{\nu+1,C}}{d_{\nu+1}}.
\tag{12}
\]

Then \(Hv_C=-v_C\) and \(v_C(0)=0\). The denominators are positive, and their fixed-order expansion is

\[
d_\nu=\frac{(\nu+1/2)e^\lambda}{\sqrt{2\pi}\lambda^{3/2}}
 (1+O(\lambda^{-1})).
\tag{13}
\]

Here is a domain justification for passing (11) to this window. Let

\[
\mathcal L=-(E\partial_E^2+\partial_E)+4\pi^2E.
\]

The compact seed vanishes to order 64 at C. Twenty integrations by parts against the Laguerre equation have no boundary term: derivatives through order 39 vanish at C, and the factor E removes the boundary at zero. The twentieth differential iterate is square integrable. Consequently the seed belongs to \(\operatorname{Dom}\mathcal L^{20}\); H preserves that domain, and so does the finite combination (12). Its Laguerre coefficients satisfy

\[
\sum_n(1+n)^{40}|a_n|^2<\infty.
\tag{14}
\]

The Laguerre sup bound and recurrence used in the inverse theorem extend by repeated differentiation to

\[
\sup_{E\ge0}(1+E)^m|\phi_n^{(j)}(E)|
\le C_{m,j}(1+n)^{m+j},\qquad 0\le j\le4.
\tag{15}
\]

Indeed the three-term recurrence controls multiplication by E, while \(L_n'=-\sum_{k<n}L_k\) costs at most one further power of n for each derivative. With \(m=12\), Cauchy–Schwarz and (14) make the differentiated series absolutely convergent: at the worst derivative order the remaining scalar series is \(\sum_n(1+n)^{-8}\).

Truncate the odd Laguerre expansion and subtract its coefficient sum times \(\phi_1\). The resulting finite tests have zero value at the origin and converge to \(v_C\) in weighted \(C^4\) with weight \((1+E)^{12}\). Under (10), their errors obey

\[
|\Psi_J^{(m)}(E)-\Psi_J(E)|
\le\delta_m(1+E)^{-8},\qquad |J|\le E,
\qquad\delta_m\longrightarrow0.
\tag{16}
\]

Here the superscript m labels the approximant, not an E derivative. The scalar row of every approximant and limit is identically zero; in fact all physical rows of Ψ vanish for \(E<1\). Hence no scalar-origin Hilbert or ordinary-mass singularity enters this passage.

The cumulative measure bound (6), the fixed-column polynomial kernel bound, and (16) give dominated convergence in every column pairing, and in pairings with degree-two polynomially bounded repair outputs. Thus (11) holds exactly for (12). The Laguerre approximation is taken separately at each C. No uniform approximation constant in C or exchange of limits is required.

## Small truncated energy

For \(E\ge C\), the compact seeds in (12) vanish. The exact transform is

\[
(Hf_{\nu,C})(E)=\lambda^{\nu+1}
\frac{J_{\nu+1}(s)}{s^{\nu+1}},
\qquad s=\lambda\sqrt{E/C-1}.
\tag{17}
\]

The quotient has its entire continuation at \(s=0\). For every fixed integer \(k\ge0\),

\[
\partial_E^k\left(\frac{J_m(s)}{s^m}\right)
=\left(-\frac{\lambda^2}{2C}\right)^k
 \frac{J_{m+k}(s)}{s^{m+k}}.
\tag{18}
\]

This follows by differentiating the convergent quotient series. Combine it with (13), \(|J_m(s)|\le1\), and \(|J_m(s)/s^m|\le1/(2^m m!)\). For a fixed constant K and sufficiently large \(C\ge2\), one obtains the convenient loose bounds

\[
|\Psi_J(E)|\le K e^{-\lambda}C^{\nu+23/2}
\quad(C\le E\le2C),
\]

\[
|\Psi_J(E)|\le K e^{-\lambda}C^{\nu/2+9/2}
 E^{(3-\nu)/2}
\quad(E\ge2C),\qquad |J|\le E.
\tag{19}
\]

In the first region, use the quotient bound at zero, derivatives through order four, and \(J^4\le(2C)^4\). In the second, use \(s\ge c\sqrt{CE}\), the bound \(|J_m|\le1\), and \(J^4\le E^4\). These estimates also control the limits at the cutoff.

Dyadic integration using (6) gives

\[
\int_{E>C}E|\Psi|\,d\omega
\le K C^{\nu+27/2}e^{-4\pi C},
\qquad
\int_{E>C}|\Psi|^2\,d\omega
\le K C^{2\nu+24}e^{-8\pi C}.
\tag{20}
\]

Every point outside the shaped cutoff has \(E>C\). Put

\[
U_C=\mathbf1_{\Omega_C}\Psi,\qquad
W_C=\mathbf1_{\Omega_C^c}\Psi.
\]

All kernel-form pairings are absolute by (19)–(20). Symmetry and the global null identity (11) give

\[
\langle U_C,P_CU_C\rangle
=\langle W_C,(I+\mathcal R)W_C\rangle.
\]

The right side is nonnegative because it equals the positive compact form on the left. Its absolute value is bounded using (6) and (20), so

\[
\boxed{0\le\langle U_C,P_CU_C\rangle
\le K C^{2\nu+27}e^{-8\pi C}.}
\tag{21}
\]

The witness is a genuine coupled-spin direction. Its scalar component is exactly zero, rather than merely small.

## Signed all-spin source asymptotic

For \(0<x<1\), define the positive fixed-order function

\[
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2}>0.
\tag{22}
\]

Its positivity and the exact window expansion are proved in the inverse theorem. On compact subintervals of \(0<y<\gamma\), fixed-order Bessel asymptotics, including their first four derivatives, give

\[
v_C(ay)=aA_\nu(y)e^{a f_\gamma(y)}(1+O(a^{-1})),
\]

\[
A_\nu(y)=4\pi\gamma(1-y/\gamma)^{-1/4}G_\nu(1-y/\gamma),
\qquad
f_\gamma(y)=4\pi\gamma\bigl(\sqrt{1-y/\gamma}-1\bigr),
\]

\[
v_C^{(k)}(ay)=
\left(-\frac{2\pi}{\sqrt{1-y/\gamma}}\right)^k
 aA_\nu(y)e^{a f_\gamma(y)}(1+O(a^{-1})),
\quad 0\le k\le4.
\tag{23}
\]

These derivative expansions follow from the exact Bessel recurrences at fixed orders, not by differentiating an uncontrolled error term.

The exact denominator-one vacuum numerator is

\[
q^{(1)}_{a,J}(E)=2d_a(E+J)d_a(E-J),
\qquad d_a(v)=2\sinh(A_a\sqrt v)\sinh(A_a'\sqrt v),
\]

where \(A_a=\pi(\sqrt a+\sqrt{a-2})\) and \(A_aA_a'=2\pi^2\). Put

\[
\tau=1-\kappa/\gamma,\quad
\alpha=\frac{2\pi}{\sqrt\tau},\quad
\sigma^2=\frac{\kappa^{3/2}}\pi,\quad
\rho=2\pi\left(\kappa^{-1/2}-\tau^{-1/2}\right)>0.
\tag{24}
\]

The source action

\[
\Phi(y)=4\pi\sqrt y+f_\gamma(y)
\]

is strictly increasing on \([0,\kappa]\), by (1). Its endpoint value is \(\Phi(\kappa)=4\pi(M_\gamma-\gamma)\).

Use \(E=\kappa a-s\), \(J=\sqrt a\,t\). For fixed s and t, the exact vacuum formula gives

\[
q^{(1)}_{a,J}(E)=
B_\kappa\exp\left(4\pi\sqrt\kappa a
-\frac{2\pi}{\sqrt\kappa}s-\frac{t^2}{2\sigma^2}\right)(1+o(1)),
\qquad B_\kappa=\frac12(1-e^{-2\pi\sqrt\kappa})^2.
\tag{25}
\]

Equation (23) gives the signed angular multiplier

\[
\frac{\Psi_J(E)}{a^2v_C(E)}
\longrightarrow\alpha^3t^2(\alpha t^2-6\kappa).
\tag{26}
\]

The term \(9J^2v''\) is one power of a smaller on this scale. The reference measure is \(dE/(\kappa a)(1+o(1))\), and the integer spin sum becomes a Riemann sum with spacing \(a^{-1/2}\). Thus the candidate leading source integral, divided by \(a^{5/2}e^{a\Phi(\kappa)}\), is

\[
\frac{A_\nu(\kappa)B_\kappa}{\kappa}
\int_0^\infty e^{-\rho s}ds
\int_{\mathbb R}e^{-t^2/(2\sigma^2)}
 \alpha^3t^2(\alpha t^2-6\kappa)dt.
\tag{27}
\]

Here the signed spin average is essential: a single positive spin contribution would not justify the result. The Gaussian integral equals

\[
3\alpha^3\sigma^2(\alpha\sigma^2-2\kappa)
 \sqrt{2\pi\sigma^2},
\qquad \alpha\sigma^2-2\kappa=-\sigma^2\rho<0.
\tag{28}
\]

The factor \(\rho\) cancels the endpoint integral, leaving a strictly negative coefficient.

To justify (27), first discard \(E\le(\kappa-\delta)a\) for a fixed small δ and then \(|J|\ge\varepsilon a\) near the endpoint. Exact fixed-order formulas bound the derivatives in (23) globally on \(0\le E\le\kappa a\) by a polynomial in a times \(e^{a f_\gamma(E/a)}\). Also

\[
q^{(1)}_{a,J}(E)\le\frac12e^{2\pi\sqrt a\,\mathcal S(E,J)},
\qquad
\mathcal S(E,J)\le2\sqrt E-\frac{J^2}{4E^{3/2}}.
\tag{29}
\]

Strict increase of Φ makes the first discarded region exponentially smaller. The Gaussian deficit in (29) makes the second exponentially smaller; its spin-edge singularities are controlled by the cumulative measure bound (6), not by a pointwise density estimate. For \(E\ge(\kappa-\delta)a\) and \(|J|\le\varepsilon a\), choose \(\varepsilon<\kappa-\delta\). Then \(d\omega_J\le KdE/a\). The scaled summands and their Riemann sums are bounded by

\[
K(1+t^4)e^{-c s-c t^2},
\]

using the uniform versions of (23), the positive endpoint derivative \(\rho\), and (29). This is integrable in s and t. Dominated Riemann-sum convergence proves (27), including its sign.

Finally the vacuum remainder satisfies

\[
|q^{\rm vac}_{a,J}-q^{(1)}_{a,J}|
\le512aE e^{2\pi\sqrt{aE}}.
\tag{30}
\]

For nonzero spin this is the inherited bound; scalar origin issues are absent because \(\Psi_0=0\). The remainder action \(2\pi\sqrt y+f_\gamma(y)\) has a strictly smaller maximum on \([0,\kappa]\) than \(\Phi(\kappa)>0\). Pointwise it is smaller for \(y>0\), while both actions vanish at zero; compactness gives a strict gap. Polynomial derivative and measure factors cannot close that gap.

Consequently the actual full signed source satisfies

\[
\boxed{
\sum_J\int_0^{\kappa a}q^{\rm vac}_{a,J}(E)\Psi_J(E)\,d\omega_J(E)
=-K_\nu a^{5/2}e^{4\pi(M_\gamma-\gamma)a}(1+o(1)),}
\tag{31}
\]

where

\[
\boxed{K_\nu=
48\sqrt2\,\pi^2\gamma\kappa^{11/4}\tau^{-7/4}
 G_\nu(\tau)(1-e^{-2\pi\sqrt\kappa})^2>0.}
\tag{32}
\]

The endpoint condition in (1) is used both for localization and for the nonzero coefficient in (28). No result at the critical or interior-maximizer regime is asserted here.

## Energy consequence for the actual Riesz profile

Because \(\Psi_0\equiv0\), every scalar-only output r has the exact pairing

\[
\langle U_C,F_a\rangle
=\langle\Psi,n_a\rangle
=K_\nu a^{5/2}e^{4\pi(M_\gamma-\gamma)a}(1+o(1)).
\tag{33}
\]

There is no remainder depending on the size, sign changes, order count, or coefficients of r. Energy Cauchy–Schwarz for the positive invertible operator \(P_C\) gives

\[
|\langle U_C,F_a\rangle|^2
\le\langle U_C,P_CU_C\rangle
 \langle F_a,P_C^{-1}F_a\rangle.
\]

Together with (21) and (33), this yields

\[
\sqrt{Q_a}\ge\operatorname{poly}(a)^{-1}
 e^{4\pi M_\gamma a},
\tag{34}
\]

and proves (3). Only a lower polynomial prefactor is suppressed here; every exponential factor has been retained.

The bound is sharp for scalar freedom at this exponential scale. For each a, let \(\mathcal A_a\) be any set of scalar-only shell outputs containing zero, with no prescribed threshold that excludes zero. For example, it may be any critical reserve box. The lower estimate (34) is uniform over every r in that set, while r = 0 is admissible and the inherited zero-shell source energy has root rate \(4\pi M_\gamma\). Therefore

\[
\boxed{
\lim_{a\to\infty}\frac1a\log
\inf_{r\in\mathcal A_a}\sqrt{\langle(n_a,r),P_C^{-1}(n_a,r)\rangle}
=4\pi M_\gamma.}
\tag{34a}
\]

This uses a uniform lower bound and the single zero-output upper competitor, so no interchange of an uncontrolled infimum and limit occurs. An additional threshold constraint retains the lower bound but need not retain the zero competitor or the matching upper rate.


For the explicit Riesz profile, the coefficient vector \(G^{-1}b\) and the reserve estimates in the Gram theorem are therefore compatible with an unavoidable large full Schur energy. Matching additional energy-only thermal moments cannot change (33). The argument identifies a concrete angular direction missed by those scalar-output constraints; it does not infer failure merely from a dimension count or from the worst inverse eigenvalue.

At the benchmark, the difference between the forced root-energy exponent and the sufficient observation cap is

\[
4\pi\left(\frac1{\sqrt{10}}+\sqrt{\frac3{80}}-\frac12\right)>0.
\tag{35}
\]

The base energy at B has a strictly smaller exponent. Hence the Schur term in (4), rather than merely the fixed low source energy, is forced above the cap. This is the requested obstruction beyond \(\|S^{-1}\|\,\|r-g\|^2\).

The separate threshold equation cannot remove this obstruction while the output remains scalar-only. A spinning correction can pair with Ψ and may change the conclusion; its reserve, threshold, and energy costs require a new analysis. Likewise, energy above this sufficient budget does not by itself prove that the actual remote relative output is large. Any such assertion would require a necessary spatial observation bound, which is not supplied here.

## Review and unresolved continuation

The angular operator identity was independently derived by two routes, with both Laplacian sign conventions checked. Independent reviews confirmed the half-shift, weighted Laguerre closure, exterior derivative estimates, the signed Gaussian coefficient and exact constant, and the scope of the total-energy conclusion. The proof above uses order 64 to make the domain passage explicit; it does not depend on the selected moment orders beginning at 32. The [exact checker](verify-scalar-shell.py) and [certificate](scalar-shell-certificate.json) verify the differential-operator identity and four related finite comparisons. The complete [independent review](../work/scalar-shell-energy.md) separately checks modular closure, the signed integer-spin source asymptotic and the tail-energy argument.

This closes the scalar-only Riesz route within the stated energy-budget architecture. The moment interpolation and finite-a reserve certificates remain correct. The next construction would need spinning output that controls this angular functional as well as the other low-energy directions, together with the full threshold equation. No complete repair or improved feasible κ is established by the present theorem.
