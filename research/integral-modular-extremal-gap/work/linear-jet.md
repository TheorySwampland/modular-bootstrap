# Exact integral crossing jets at linear order

Date: 2026-10-20. Status: new derivation, not independently reviewed. This is a finite-information obstruction theorem, not a modular spectrum construction.

The positive periodized S-vacuum used in [relative crossing](relative-crossing.md), the quantitative [moment reserve](moment-reserve.md), and energy motion after rounding give exact integral solutions of the full crossing jet at derivative order proportional to central charge. This strengthens the logarithmic-order result in [the upper-bound note](upper-bound.md).

The [constant checker](verify-constant.py) records exact rational and Taylor-series checks of the strict scalar margins used below. It checks those constants, not the analytic proof.

## Statement

Put \(a=(c-1)/12\). For every sufficiently large real \(a\) and every integer

\[
1\le N\le a/50,
\tag{1}
\]

there is a finite Virasoro character sum with the following properties:

* The vacuum has multiplicity one.
* Every nonvacuum primary has positive integer multiplicity, integer spin, and \(h,\bar h\ge a/2\).
* Its exact primary gap is \(\Delta_1=3a/2\), supplied by one scalar of multiplicity one.
* Every nonvacuum shifted energy \(E=\Delta-a\) lies in \([a/2,4a]\).
* The function is exactly \(T\)-invariant.
* Every partial derivative of **total order at most \(N\)** of its \(S\)-crossing defect vanishes at \(\tau=i\).

There are \(O(a(N+1)+(N+1)^2)\) nonvacuum weight pairs, before optional merging. The finite character sum is not fully \(S\)-invariant.

In particular, the gap slope approaches \(1/8\), which exceeds the accepted universal upper bound \(0.116837\). Exact integer feasibility of the full self-dual jet through \(N\le(c-1)/600\) is therefore insufficient to exclude a gap slope already known to be impossible for exact spectra.

More generally, for every fixed \(0<\kappa<1\), there is \(\epsilon(\kappa)>0\) for which the same conclusion holds with exact gap \((1+\kappa)a\), finite cutoff \(L(\kappa)a\), and every \(N\le\epsilon(\kappa)a\). Thus any fixed improvement on slope \(1/6\), when obtained solely from the full self-dual jet together with these support and arithmetic constraints, requires derivative order at least proportional to \(c\). Neither statement excludes higher-order derivative methods or nonlocal functionals.

## Moment target and complex estimate

Write

\[
x=h-a/2,\quad y=\bar h-a/2,\quad E=x+y,\quad J=x-y.
\]

For independent complex inverse temperatures with positive real parts, set

\[
V_a(u,v)=e^{a(u+v)/2}(1-e^{-u})(1-e^{-v}),
\]

\[
(\mathsf SF)(u,v)=\frac{2\pi}{\sqrt{uv}}F(4\pi^2/u,4\pi^2/v),
\qquad
W_a(u)=\sqrt{\frac{2\pi}{u}}e^{2\pi^2a/u}(1-e^{-4\pi^2/u}).
\]

Then \(\mathsf SV_a=W_a(u)W_a(v)\). The positive integer-spin reference measure has row density

\[
\rho_a(E,J)=\frac12w_a((E+J)/2)w_a((E-J)/2),\qquad E>|J|,
\]

\[
w_a(X)=\sqrt2X^{-1/2}
\left[\cosh(2\pi\sqrt{2aX})-\cosh(2\pi\sqrt{2(a-2)X})\right].
\]

Its transform is the absolutely convergent periodization

\[
P_{\mu_a}(u,v)=
\sum_{n\in\mathbb Z}W_a(u-2\pi in)W_a(v+2\pi in).
\tag{2}
\]

This is the complex-temperature form of the positive reference in the linked note. It follows either by Fourier periodization of the product density or by analytic continuation of that absolutely convergent identity. Let \(\mu_a^{\mathrm{cut}}\) retain only \(a/2<E\le4a\).

Consider the closed bidisc

\[
|u-2\pi|,\ |v-2\pi|\le2\pi/100.
\tag{3}
\]

For \(n\ne0\), writing \(z=u/(2\pi)\),

\[
\operatorname{Re}\frac1{z-in}
\le\frac{1.01}{0.99^2+(|n|-0.01)^2}<0.516.
\]

The corresponding factors in (2) have a summable \(O((1+|n|)^{-3})\) product prefactor, because each \(1-e^{-4\pi^2/(u-2\pi in)}\) contributes \(O((1+|n|)^{-1})\). Thus the total contribution from \(n\ne0\), divided by \(e^{2\pi a}\), is \(O(e^{-2\pi(1-0.516)a})\), uniformly on (3).

The global density estimate from the reference construction is

\[
\sum_{J\in\mathbb Z}\rho_a(E,J)
\le C(E+1)^2e^{4\pi\sqrt{aE}}.
\tag{4}
\]

On (3), the modulus of the Laplace kernel is at most \(e^{-2\pi(0.99)E}\). The discarded low-energy band therefore has normalized magnitude at most a polynomial in \(a\) times

\[
\exp\{-2\pi[1-\sqrt2+0.99/2]a\},
\]

whose decay exponent exceeds \(0.5a\). The discarded high tail has normalized magnitude at most a polynomial times \(e^{-2\pi(1-4+3.96)a}\). These estimates follow by monotonicity of the exponent below \(a/2\) and a strictly negative derivative above \(4a\). Consequently, for fixed constants \(C,d\),

\[
\sup_{(3)}
\frac{|P_{\mu_a^{\mathrm{cut}}}(u,v)-W_a(u)W_a(v)|}{e^{2\pi a}}
\le C a^d e^{-0.44a}.
\tag{5}
\]

The conservative exponent \(0.44\) leaves a strict margin. No derivative estimate is inferred merely from a real-temperature error bound: (5) is a complex-neighborhood estimate.

Introduce common and difference variations by \(u=2\pi-\alpha-\beta\), \(v=2\pi-\alpha+\beta\). On \(|\alpha|,|\beta|\le r=\pi/100\), these points lie in (3). Cauchy's estimate gives, for \(0\le p,q\le N\),

\[
\left|e^{-2\pi a}\left[
\int e^{-2\pi E}(E/a)^p(J/a)^q\,d\mu_a^{\mathrm{cut}}
-m_{pq}^{S\mathrm{vac}}\right]\right|
\le C a^d e^{-0.44a}
\frac{p!q!}{(ar)^{p+q}}.
\tag{6}
\]

Here \(m_{pq}^{S\mathrm{vac}}\) is the corresponding moment of the positive continuous product density representing \(\mathsf SV_a\). Because \(N/a\le1/50<r\), the factorial factor is at most one. Thus (6) controls an entire **linear-order** moment rectangle with the same exponential rate.

Subtract a scalar unit atom at \((E,J)=(a/2,0)\) from the target before matching. Its normalized moment contribution is at most \(e^{-3\pi a}\), so the required correction still obeys (6).

## Positive exact moment matching

Set \(\rho=1/20\), and use centered core coordinates

\[
s=\frac{E/a-1}{\rho},\qquad t=\frac{J}{\rho a}.
\]

The [moment-reserve lemma](moment-reserve.md) gives, for \(|E/a-1|\le\rho\), \(|J|/a\le\rho\),

\[
e^{-2\pi E}\rho_a(E,J)
\ge\frac1{40a}e^{(2\pi-4\pi\rho^2)a}.
\tag{7}
\]

Select \(N+1\) integer rows nearest to \(\rho a(-1/2+k/N)\). They are distinct, lie in the core, and their normalized spacing is at least \(|k-l|/(2N)\), since \(N\le\rho a/2\).

On each selected row carve out the constant thermal density

\[
r_a=\frac1{80a}e^{(2\pi-4\pi\rho^2)a}
\]

on the core energy interval. Replace it by the \((N+1)\)-node Gauss–Legendre rule. Its energies are \(E_i=a(1+\rho s_i)\), where \(s_i\in(-1,1)\), and its thermal weights are \(a\rho r_aw_i\). The positive remainder keeps at least half the original density.

Proposition 3 of the reserve note adjusts only these anchor weights to realize the required moment correction exactly. Its positivity condition is satisfied because

\[
4\pi\rho^2+\frac1{50}\log\frac{48\mathrm e}{\rho^2}
<0.249<0.44.
\tag{8}
\]

Every adjusted anchor therefore retains at least half its initial weight. Upon normalization by \(e^{2\pi a}\),

\[
q_{ki}\ge\frac{\rho}{80(N+1)^2}e^{-4\pi\rho^2a}.
\tag{9}
\]

The resulting positive measure, together with the scalar unit atom, matches every target thermal moment of bidegree at most \((N,N)\) in \((E/a,J/a)\) exactly. The continuous remainder is confined to \(a/2<E\le4a\), on at most \(8a+1\) integer spin rows.

Compress this remainder by positive Gaussian quadrature separately on each spin row, applied to its **thermal measure** \(e^{-2\pi E}d\mu\). At most \(N+1\) nodes per row suffice to integrate every polynomial in \(E\) through degree \(N\), hence every required mixed moment. All nodes lie strictly inside the row's support interval, above \(a/2\). The reference density is positive throughout each open row interval and stays positive after carving. Positivity and compact support guarantee the ordinary Gaussian rule; piecewise continuity at the core endpoints is sufficient.

Together with the \((N+1)^2\) anchors, this gives a finite positive **real** solution of all the prescribed moments, with \(O(a(N+1)+(N+1)^2)\) atoms. Converting thermal weights \(q\) to physical multiplicities means multiplying by \(e^{2\pi E}\), with the normalization factor \(e^{2\pi a}\) when \(q\) is normalized as in (9).

## Rounding and energy correction

Round every physical multiplicity except the pinned scalar to the nearest nonnegative integer, and delete zero counts. The anchor counts are exponentially large, so their rounded counts remain positive. Coincident components can be kept separately during this construction and merged after correction.

Use the moment vector \(P(s,t)=(s^pt^q)_{0\le p,q\le N}\). On the entire support, \(|s|\le60\) and \(|t|\le80\). Since every rounded atom has \(E>a/2\), the normalized rounding error is bounded by

\[
\varepsilon_a^{\mathrm{round}}
\le C a^2\,80^{2N}e^{-3\pi a}
\le e^{-9.24a}
\tag{10}
\]

for all sufficiently large \(a\), uniformly in (1).

Only the anchor energies will move. Let \(B\) be the square matrix whose columns are \(P(s_i,t_k)\). The reserve note gives the following elementary bounds:

* The energy inverse has norm at most \((N+1)^2 3^N\), using the Legendre reproducing kernel and \(\|P_l\|_{\mathrm{coef}}\le3^l\).
* The integer-row inverse has norm at most a polynomial in \(N\) times \((8\mathrm e)^N\), by its ordered spacing and Lagrange interpolation.

Thus, in the maximum-row-sum norm,

\[
\|B^{-1}\|_\infty\le\operatorname{poly}(N)(24\mathrm e)^N.
\tag{11}
\]

Let \(q_{ki}\) now denote the normalized thermal anchor weights after integer rounding; (9) continues to hold with an extra factor \(1/2\). A physical energy shift \(z_{ki}\) changes its contribution to

\[
q_{ki}e^{-2\pi z_{ki}}
P\left(s_i+\frac{z_{ki}}{a\rho},t_k\right).
\]

If \(D_sP=\partial_sP\), the Jacobian of the summed moment map at zero factors exactly as

\[
\mathcal J=
\left[-2\pi I+\frac{D_s}{a\rho}\right]
B\operatorname{diag}(q).
\tag{12}
\]

Since \(\|D_s\|_\infty\le N\) and \(N/(a\rho)\le0.4\), the first factor has inverse norm at most \((2\pi-0.4)^{-1}\). Equations (9) and (11) then give

\[
\|\mathcal J^{-1}\|_\infty
\le\operatorname{poly}(a)
\exp\{4\pi\rho^2a+N\log(24\mathrm e)\}
\le e^{0.12a}.
\tag{13}
\]

For \(\|z\|_\infty\le1\), all anchor polynomial values and their first two physical energy derivatives remain uniformly bounded: \((1+1/(a\rho))^N\le e^{0.4}\), and each derivative costs at most \(N/(a\rho)\le0.4\). The sum of normalized anchor weights is bounded by the matched zeroth moment plus a negligible rounding error. Hence the second derivative of the summed moment map is bounded in the corresponding multilinear norm by a constant independent of \(a,N\).

The quantitative inverse function theorem now corrects (10) exactly. Its contraction condition is bounded by a constant times

\[
\|\mathcal J^{-1}\|^2\varepsilon_a^{\mathrm{round}}
\le e^{0.24a-9.24a},
\]

and the required shifts satisfy

\[
\max_{k,i}|z_{ki}|\le e^{-8a}.
\tag{14}
\]

The shifts preserve integer spin, positive integer multiplicity, the uncensored support, and the strict distance of every anchor from the gap and cutoff. The reserve note also gives polynomial lower bounds on anchor separation; (14) is much smaller. The gap state remains the prescribed scalar of multiplicity one.

## Crossing and scope

The resulting nonvacuum sum has exactly the same thermal moments through bidegree \((N,N)\) in \((E/a,J/a)\) as \(\mathsf SV_a\). In particular, it matches every derivative of total order at most \(N\) in independent left/right temperatures. Because \(V_a+\mathsf SV_a\) is exactly invariant under the analytic involution \(\mathsf S\), the full \(S\)-crossing defect has zero jet through that total order. Multiplication by the nonvanishing eta factors and the invertible change to physical real coordinates at \(\tau=i\) preserve the conclusion.

This argument proves total-order \(N\) crossing vanishing. It does not assert that every crossing derivative of bidegree \((N,N)\) vanishes: nonlinear composition with \(S\) can mix orders.

Integer spin gives exact \(T\) invariance. A finite character sum cannot be fully \(S\)-invariant here: its reduced high-temperature limit is bounded, while the transformed vacuum grows exponentially. It follows independently from the accepted upper bound that the gap slope \(1/8\) cannot be completed to a spectrum in \(\mathcal U_c\) at these large charges.

For general fixed \(0<\kappa<1\), the normalized low-cutoff rate at the central point is \(2\pi(1-\sqrt\kappa)^2>0\). Choose a sufficiently small complex neighborhood and a sufficiently large fixed upper cutoff so that an estimate like (5) has rate \(\delta>0\). Then choose \(\rho>0\) with \(1-\rho>\kappa\) and \(4\pi\rho^2<\delta/4\), followed by \(\epsilon(\kappa)>0\) small enough for the Cauchy factorial bound, the integer-row spacing, and

\[
4\pi\rho^2+\epsilon(\kappa)\log(48\mathrm e/\rho^2)<\delta.
\]

Shrinking these parameters further if needed makes the inverse-Jacobian cost smaller than the rounding decay \(2\pi(1+\kappa)a\). The same construction and contraction proof then give the general statement.

The obstruction established here is stronger than a failure of a particular linear functional: the entire finite system has exact positive integer feasible spectra at these derivative orders. It remains consistent with the accepted \(0.116837\) universal bound and supplies no matching construction for \(\gamma_{\mathbb Z}\).

## Compatible patch accuracy

The same spectra can have exponentially accurate crossing on a fixed open patch as well as exact linear-order jets. Take \(N=\lfloor a/50\rfloor\), and let

\[
H_a(\alpha,\beta)=e^{-2\pi a}
\left[P(2\pi-\alpha-\beta,2\pi-\alpha+\beta)
-W_a(2\pi-\alpha-\beta)W_a(2\pi-\alpha+\beta)\right].
\]

Every Taylor coefficient with both coordinate orders at most \(N\) vanishes. Positivity, the cutoff \(E\le4a\), and the matched zeroth moment give

\[
|H_a|\le C e^{8aR},\qquad
|\alpha|,|\beta|\le R=1/800.
\]

For the finite primary sum this follows from \(|J|\le E\le4a\). For the continuous S-vacuum term it follows directly from the displayed expression for \(W_a\): its normalized exponential is bounded by \(\exp[2aR/(1-R/\pi)]\), with a bounded prefactor.

Summing the Cauchy coefficient bound outside the vanished coefficient rectangle yields

\[
\sup_{|\alpha|,|\beta|\le1/3200}|H_a|
\le C e^{a/100}4^{-N}
\le C e^{-a/60}.
\tag{15}
\]

The last inequality uses \(\log4>4/3\), which follows from the positive series for \(\log2=2\operatorname{arctanh}(1/3)\). Thus the bound in (15) is at most \(e^{-a/64}\) for sufficiently large \(a\).

In the notation of [relative crossing](relative-crossing.md), take

\[
K=\{x+iy:|x|\le10^{-5},\ |y-1|\le10^{-5}\}.
\]

Both \(\tau\) and \(-1/\tau\) have \(|x|,|y-1|\le2\cdot10^{-5}\), so their common/difference temperature coordinates lie inside the smaller bidisc in (15). The vacuum normalization costs at most \(e^{4\pi10^{-5}a}\), apart from a fixed constant. Consequently these same finite integer spectra satisfy

\[
\sup_{\tau\in K}
\frac{|F_{a}(\tau)-F_{a}(-1/\tau)|}
{\widehat V_a(\tau)+\widehat V_a(-1/\tau)}
\le e^{-a/100}
\tag{16}
\]

for all sufficiently large real \(a\). Here \(F_a=\sqrt{\operatorname{Im}\tau}(V_a+P)\), and \(\widehat V_a=\sqrt{\operatorname{Im}\tau}V_a\). The exactly invariant pair \(\widehat V_a(\tau)+\widehat V_a(-1/\tau)\) cancels from the crossing defect, leaving the two errors controlled by (15).

Thus adding a fixed open-patch relative-error requirement to the exact linear-order jet still permits the excluded gap slope \(1/8\). The charge-dependent absolute error remains uncontrolled; no exact modular limit at a fixed charge follows.
