# Odd-spin product limit review

Date: 2026-09-29. The unit's `ENTRY.md` and [problem](../../../input/problem.md) were reread. This is an independent review of the local-limit and angular-measure claims in [the odd-null report](REPORT.md). Those claims pass. In fact, the total-variation lower bound is an exact finite-product identity, and its exponential growth rate is an equality. This review does not audit the separate finite-window separation theorem or establish a new κ bound.

## Local limit

Fix \(0<L<\pi\), let \(m\ge1\), and put

\[
a=\frac{L}{2m},\qquad
Q_{m,L}(J)=\prod_{k=0}^{m-1}
\frac{\cos(aJ)-\cos(a(2k+1))}{1-\cos(a(2k+1))},\qquad
P_{m,L}(J)=Q_{m,L}(J)^2.
\tag{1}
\]

The denominator is strictly positive. Every factor of the unsquared product is

\[
1-\frac{\sin^2(LJ/(4m))}{\sin^2(L(2k+1)/(4m))}.
\tag{2}
\]

On a fixed compact complex \(J\)-set, the absolute value of the ratio in (2) is bounded by \(C/(2k+1)^2\), uniformly in \(m\). Indeed, the numerator is \(O(m^{-2})\), while \(\sin u\ge2u/\pi\) for real \(0\le u\le\pi/2\). For every fixed \(k\), that ratio tends to \(J^2/(2k+1)^2\), locally uniformly. Splitting the product after a fixed number of factors and bounding the remaining product by \(\exp(\sum C/(2k+1)^2)\) proves locally uniform convergence; the limit is independent of \(L\).

The same argument allows \(L=\pi\). At that value, the \(m\) roots are exactly those of \(T_m\), and normalization at \(J=0\) gives the entire-function identity

\[
Q_{m,\pi}(J)
=T_m\!\left(\cos\frac{\pi J}{2m}\right)
=\cos\frac{\pi J}{2}.
\tag{3}
\]

Thus

\[
\boxed{P_{m,L}(J)\longrightarrow\cos^2(\pi J/2)}
\tag{4}
\]

locally uniformly on the complex plane. This proof includes compact sets containing odd-integer zeros; it does not divide by the limiting function. A quantitative check is also possible: uniformly for bounded complex \(J\), each ratio in (2) differs from \(J^2/(2k+1)^2\) by \(O(m^{-2})\). Comparing the \(L\) and \(\pi\) products by telescoping then gives an \(O(m^{-1})\) error in (4), with a constant depending on the compact set and fixed \(L\).

## Exact total variation

Write

\[
P_{m,L}(J)=\sum_{\ell=-2m}^{2m}w_\ell e^{i\ell aJ},\qquad
\nu_{m,L}=\sum_{\ell=-2m}^{2m}w_\ell\delta_{\ell a}.
\tag{5}
\]

Here \(\nu_{m,L}\) is the normalized measure: its total signed mass is \(P_{m,L}(0)=1\), and its support is contained in \([-L,L]\). The coefficient signs satisfy the stronger statement

\[
\boxed{(-1)^\ell w_\ell>0\quad(-2m\le\ell\le2m).}
\tag{6}
\]

This is true even when some \(\cos(a(2k+1))\) are negative; checking the signs of the separate squared factors is insufficient in that case.

For a proof, set \(n=2m\), \(h=L/m\), and \(z=e^{iaJ}\). The ordinary polynomial underlying the unsquared Laurent polynomial has the roots

\[
\zeta_j=e^{i(j-(n-1)/2)h},\qquad 0\le j\le n-1.
\]

The \(s\)-th elementary symmetric sum of these roots is

\[
B_s=\prod_{q=1}^s
\frac{\sin((n-q+1)h/2)}{\sin(qh/2)}>0,
\qquad 0\le s\le n,
\tag{7}
\]

with the empty product equal to one. Every sine argument lies in \((0,L]\subset(0,\pi)\).

For completeness, (7) follows from the finite algebraic identity

\[
\prod_{j=0}^{n-1}(1+\xi q^j)
=\sum_{s=0}^n \xi^s q^{s(s-1)/2}
\prod_{v=1}^s\frac{1-q^{n-v+1}}{1-q^v}.
\tag{8}
\]

Identity (8) follows by induction on \(n\), comparing coefficients after multiplying by \(1+\xi q^{n-1}\). Apply it with \(q=e^{ih}\) and \(\xi\) replaced by \(\xi e^{-i(n-1)h/2}\). Writing each ratio of \(1-e^{i\alpha}\) as a sine ratio times its phase, the total ratio phase is \(e^{ihs(n-s)/2}\), whereas the centering and prefactor contribute \(e^{ihs(s-n)/2}\). They cancel, leaving (7). No denominator vanishes because \(0<vh/2\le L<\pi\).

Let \(d=\prod_{k=0}^{m-1}(1-\cos(a(2k+1)))>0\). Then

\[
Q_{m,L}(J)=\frac{z^{-m}}{2^m d}
\prod_{j=0}^{n-1}(z-\zeta_j)
=\frac1{2^m d}\sum_{s=0}^{2m}(-1)^sB_s z^{m-s}.
\tag{9}
\]

The coefficient at \(z^k\) has sign \((-1)^{m-k}\). Every term in the convolution producing the coefficient of \(z^\ell\) in its square consequently has sign \((-1)^\ell\), proving (6). Therefore

\[
\begin{aligned}
\|\nu_{m,L}\|_{\rm TV}
&=\sum_\ell(-1)^\ell w_\ell
=P_{m,L}\!\left(\frac{2\pi m}{L}\right)\\
&=\boxed{\prod_{k=0}^{m-1}
\cot^4\!\left(\frac{L(2k+1)}{4m}\right)}.
\end{aligned}
\tag{10}
\]

In particular the test point in the report attains the global maximum of \(P_{m,L}\) on the real axis: the Fourier triangle inequality gives the opposite bound at every real \(J\). No stronger exponential lower bound can arise by evaluating this same normalized multiplier at another real spin.

Taking logarithms of (10) gives an improper midpoint Riemann sum. To justify its limit, subtract \(-\log u\) from \(\log\cot u\); the remaining function \(\log(u\cot u)\) is continuous at zero. The logarithmic part has its usual convergent improper midpoint sums, as follows directly by comparison with the integral of the monotone function \(-\log u\). Hence

\[
\boxed{\lim_{m\to\infty}\frac1m\log\|\nu_{m,L}\|_{\rm TV}
=c_L:=\frac8L\int_0^{L/2}\log\cot u\,du>0.}
\tag{11}
\]

For positivity, \(\int_0^{\pi/2}\log\cot u\,du=0\) by reflection. The integrand is positive before \(\pi/4\) and negative after it, so every partial integral ending strictly between zero and \(\pi/2\) is positive. Equations (10) and (11) strengthen the report's lower bound to an exact norm and an exact exponential rate. They concern fixed \(L<\pi\); no uniform rate is claimed as \(L\uparrow\pi\).

## Limit and domination scope

The limiting multiplier in (4) is represented by

\[
\nu_\infty=\tfrac12\delta_0+\tfrac14\delta_\pi+\tfrac14\delta_{-\pi}.
\tag{12}
\]

If any subsequence of \(\nu_{m,L}\) had bounded total variation, weak compactness on the fixed compact interval \([-L,L]\) would give a further weakly convergent subsequence. Its limit would be supported there and have Fourier transform (4). Uniqueness of Fourier transforms of finite compactly supported measures contradicts (12). This qualitative support argument agrees with the exact exponential divergence (11).

The divergence excludes a common finite measure dominating all \(|\nu_{m,L}|\). It also obstructs the direct absolute-integral argument for each fixed crossed primary term. At fixed \(t>0\), \(E=x+y\ge0\), and \(b>0\), the elementary crossed kernel is

\[
G_b(\theta)=\frac\pi{\sqrt{t^2+\theta^2}}
\exp\left[-\frac{btE}{t^2+\theta^2}
+i\frac{b\theta(x-y)}{t^2+\theta^2}\right].
\]

On \([-L,L]\) its modulus obeys the positive lower bound

\[
|G_b(\theta)|\ge
\frac\pi{\sqrt{t^2+L^2}}e^{-bE/t}.
\]

Consequently

\[
\int |G_b|\,d|\nu_{m,L}|
\ge\frac\pi{\sqrt{t^2+L^2}}e^{-bE/t}
\|\nu_{m,L}\|_{\rm TV}\longrightarrow\infty.
\tag{13}
\]

Thus even a fixed crossed primary exponential has no uniform absolute angular bound along this fixed-support hierarchy. Signed cancellations could nevertheless produce convergence for a particular analytic kernel; (13) does not rule that out. It also does not rule out a different norm, a different limiting construction, or a separate proof controlling the complete spectral sum.

At \(L=\pi\), (3) holds for every \(m\), and the measure is already (12), of total variation one. This endpoint does not contradict (11), whose hypothesis is fixed \(L<\pi\). On the report's endpoint circle \(t^2+L^2=\pi L\), it forces \(t=0\). The preceding fixed-positive-temperature domination argument therefore cannot be replaced by that endpoint identity. Limits with \(L=L_m\uparrow\pi\) require their own estimates.

## Verification

The local-product and support arguments were recomputed independently from the report. A separate read-only subagent independently derived the centered coefficient identity (7), the alternating coefficient signs, and the exact total variation (10), agreeing with this review.

A 90-digit coefficient-convolution check at \(L/\pi=0.3,0.7,0.95\) and \(m=2,5,20\) compared the actual sum of absolute Fourier coefficients with the cotangent product; every relative discrepancy was below \(5\times10^{-88}\). Evaluating at \(J=0.3+0.2i\) and \(m=20,100,400\) also confirmed the expected \(O(m^{-1})\) local error. These are normalization checks; (3), (7), and (10) are exact algebraic identities, and (11) is proved by the convergent improper Riemann sum.
