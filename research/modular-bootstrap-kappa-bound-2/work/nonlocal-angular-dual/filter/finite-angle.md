# Five-angle positive primary kernel

Date: 2026-09-29. This simpler corollary of the endpoint phase mechanism in [the main report](REPORT.md) replaces the compact density by five angular evaluations and improves its explicit positive region to every \(E\ge2\). The parent investigator supplied the filter and exact kernel; Lacia checked the representation and estimates. Its vacuum remains positive at large central charge, so it yields no new κ bound.

Put \(t=\pi/2\), \(\rho=\pi^2\), and

\[
p(J)=\left(\cos\frac{\pi J}{4}-\frac1{\sqrt2}\right)^2,\qquad
d\mu=\delta_0-\frac{\delta_{\pi/4}+\delta_{-\pi/4}}{\sqrt2}
+\frac{\delta_{\pi/2}+\delta_{-\pi/2}}4.
\tag{1}
\]

Its Fourier transform is exactly \(p(J)\). It is nonnegative at every real spin and vanishes at \(J=\pm1\). On odd integer spins, \(p(J)=2\) for \(J\equiv3,5\pmod8\) and zero for \(J\equiv1,7\pmod8\). Thus the physical sum is positive and the original vacuum correction is annihilated exactly.

Use the exact contour kernel (6) of the main report, replacing \(f(\theta)d\theta\) by \(d\mu\), and call its integral \(I_q\). The same crossing equation holds, with complete primary coefficient

\[
\mathcal A(E,J)=p(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}
-I_{4\rho}(E,J)+\frac{(-1)^J}2I_\rho(E,J).
\tag{2}
\]

Only five fixed temperatures are evaluated, each with positive crossed real temperatures, so swapping with the absolutely convergent spectral sum is immediate. Direct substitution gives

\[
I_\rho(E,J)=2e^{-2\pi E}
-4\sqrt{\frac25}e^{-8\pi E/5}\cos\frac{4\pi J}{5}
+\frac{\sqrt2}{2}(-1)^Je^{-\pi E}.
\tag{3}
\]

Also \(\|\mu\|_{\mathrm{TV}}=3/2+\sqrt2<3\), the modular prefactor is at most two, and every ordinary-\(S\) rate is at least \(4\pi\). Hence

\[
|I_{4\rho}(E,J)|<6e^{-4\pi E}.
\tag{4}
\]

For every integer spin and every real \(E\ge2\), equations (2)–(4) imply

\[
\begin{aligned}
\mathcal A(E,J)
&\ge p(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}\\
&\quad+e^{-\pi E}\left[\frac{\sqrt2}4
-2\sqrt{\frac25}e^{-3\pi E/5}-e^{-\pi E}-6e^{-3\pi E}\right]\\
&>p(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}+\frac14e^{-\pi E}>0.
\end{aligned}
\tag{5}
\]

One entirely elementary check of the last strict inequality is

\[
\frac{\sqrt2}4>\frac13,\quad
2\sqrt{\frac25}<\frac43,\quad
e^{3\pi E/5}>32,\quad e^{\pi E}>400,\quad e^{3\pi E}>20^6,
\]

and

\[
\frac13-\frac1{24}-\frac1{400}-\frac6{20^6}>\frac14.
\]

For the exponential bounds, \(E\ge2\), \(\pi>3\), \(e^3>20\), and \(e^{3/5}>8/5\) suffice; the last two follow directly by keeping enough positive terms of the exponential Taylor series. The proof is uniform over every allowed integer \(|J|\le E\); in fact its kernel inequality uses only integer spin and \(E\ge2\).

The vacuum functional has the same definition as (9) of the main report with \(d\mu\). Its center atom has weight one and gives

\[
K(A)\sim2(1-e^{-8\pi})^2e^{16\pi A}>0.
\tag{6}
\]

All other ordinary-\(S\) atoms have smaller real exponents, at most \(64\pi A/5\); all subtracted second-cusp atoms have exponent at most \(4\pi A\). This positive vacuum prevents a contradiction. The finite-angle functional is a useful explicit kernel for further combinations, not a bound on κ.

The [independent review](review.md) passed the exact identity, global certificate, swapping, and vacuum asymptotic. The [verification script](verify.py) also passed its exact-coefficient and rational-certificate checks; numerical diagnostics are saved in [verification.json](verification.json).
