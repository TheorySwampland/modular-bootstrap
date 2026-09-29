# Atomic boundary review

The root entry and complete problem were read before this analysis. The following arguments concern homogeneous, signed, pure, gapped, scalar-free modular spectra with locally finite atomic support and absolute thermal convergence, as in the [cuspidal review](../cuspidal-discreteness/review.md). They do not establish existence or nonexistence of unrestricted atomic cusp spectra.

The almost periodic boundary gives an exact obstruction to exchanging the spectral limit with a long-time mean. A stronger, independently checked argument using a resonant cusp-strip test and the critical local Sobolev space proves that the unweighted critical condition

\[
\sum_j|c_j|^2e^{\pi r_j}<\infty
\]

already forces the atomic cusp spectrum to vanish. A further windowed transform argument removes this summability assumption from the quantitative obstruction: every hypothetical nonzero atomic cusp has positive critical mass in every sufficiently large half-open dyadic annulus, cumulative critical mass bounded below by a positive multiple of \(\log R\), and orbital norm bounded below by a positive multiple of the squared boundary logarithm. Ordinary mixing is not needed for these results.

## Almost periodic transform

Fix a nonzero spin \(n\), combine equal energy atoms, and write

\[
\mu_n=\sum_E d(E,n)\delta_E,\qquad
L_n(s)=\int e^{-2\pi sE}\,d\mu_n(E),\qquad \Re s>0.
\]

For any fixed \(y>0\),

\[
L_n(y+it)=\sum_E d(E,n)e^{-2\pi yE}e^{-2\pi itE}
\]

converges absolutely and uniformly in real \(t\). It is a Bohr almost periodic function. Dominated convergence in its absolutely convergent double coefficient sum gives the exact Wiener mean

\[
\boxed{
\lim_{T\to\infty}\frac1{2T}\int_{-T}^T
|L_n(y+it)|^2\,dt
=\sum_E|d(E,n)|^2e^{-4\pi yE}.
}
\]

The mean is positive precisely when that aggregated spin measure is nonzero.

For a finite Maass sum, the corresponding normalized spin transform is

\[
L_{n,R}(s)=\sum_{r_j\le R}a_jK_{ir_j}(2\pi|n|s),
\qquad a_j=c_j\rho_j(n).
\]

Each summand tends to zero as \(|t|\to\infty\) at \(s=y+it\). One can see this without an order-uniform Bessel asymptotic: its inverse energy density is

\[
\mathbf1_{E>|n|}
\frac{\cos(r_j\operatorname{arcosh}(E/|n|))}
{\sqrt{E^2-n^2}},
\]

whose positive-temperature tilt is integrable. The Riemann–Lebesgue lemma applies. Finitely many exceptional imaginary parameters have the same property with a hyperbolic cosine in the density.

Every finite normalized Maass spin sum consequently has zero Besicovitch mean-square seminorm. In fact, for each fixed truncation,

\[
\lim_{T\to\infty}\frac1{2T}\int_{-T}^T
|L_n(y+it)-L_{n,R}(y+it)|^2\,dt
=\sum_E|d(E,n)|^2e^{-4\pi yE}.
\]

The cross term vanishes by Cauchy–Schwarz and the zero mean-square of the finite sum. Thus a nonzero atomic spin is separated by a fixed positive mean-square distance from every finite Maass spin sum, even though physical automorphic \(L^2\) convergence holds. Convergence in this boundary seminorm would force the spin measure to vanish; it is an additional assertion, not a consequence of the physical spectral expansion.

## Mixing gap

There are two distinct obstacles to using ordinary decay of unitary matrix coefficients here. Put

\[
s=y+it,\qquad R=|s|,\qquad
\phi=\arg s,\qquad \zeta_\phi=ie^{i\phi}.
\]

The complexified Fourier coefficient obeys the exact geometric formula

\[
L_n(s)=s^{-1/2}\int_0^1
\mathcal F(x+is,-x+is)e^{-2\pi inx}\,dx
=s^{-1/2}\int_0^1
F_\phi(n_xa_{\log R})e^{-2\pi inx}\,dx.
\]

Here \(F_\phi(g)=\mathcal F(g\zeta_\phi,g^\#\zeta_\phi)\), as in the [crown review](../cuspidal-analyticity/review.md). Along \(|t|\to\infty\), the group parameter escapes, but simultaneously \(|\phi|\to\pi/2\) and \(\cos\phi=y/R\). The vector undergoing real translation is therefore itself approaching the crown boundary. Its norm and Sobolev norms need not remain bounded.

Moreover, the Fourier integral over one horocycle is a trace functional, not a bounded functional on automorphic \(L^2\). Smooth functions concentrated in successively thinner neighborhoods of that curve exhibit this directly. A matrix coefficient theorem for fixed Hilbert vectors does not cover either feature. Smoothing the trace introduces another limit requiring uniform estimates. This identifies the missing norm control in the direct mixing proposal; it does not rule out a more quantitative argument that actually proves that control.

## Block criterion

There is a useful intermediate weakening of absolute coefficient summability. For a fixed spin define

\[
B_m=\sum_{r_j\in[m,m+1)}|a_j|,
\qquad m=0,1,\ldots.
\]

If \(\sum_mB_m^2<\infty\), the cosine series \(A_n(u)=\sum_ja_j\cos(r_ju)\) converges in \(L^2_{\mathrm{loc}}\), with its \(L^2\) norm uniformly bounded on unit intervals. To prove this, dominate a unit-interval integral by a translated Gaussian integral. The Gaussian Gram entries are proportional to \(e^{-(r_j-r_k)^2/4}\). Grouping the two signs of the cosine frequencies into unit blocks leaves a convolution kernel bounded by
\(e^{-\max(0,|m-\ell|-1)^2/4}\), which is summable. Discrete Young's inequality proves the bound, including the same bound for every tail.

Push \(A_n(u)\,du\), \(u\ge0\), forward by \(E=|n|\cosh u\). The resulting inverse measure is absolutely continuous, including the absence of a threshold atom. The uniform unit-interval bound gives finite thermal total variation at every positive temperature. The \(L^2\) strip projection and Laplace uniqueness argument from the earlier review identifies it with \(\mu_n\). Hence an atomic nonzero spin must fail this block criterion.

This is strictly weaker than \(\sum_j|a_j|<\infty\): separated frequencies with coefficients \(1/j\) satisfy the block condition. The continuous cusp counterexample realizes exactly this distinction. The sharper argument below replaces the block \(L^2\) criterion by an endpoint negative Sobolev condition.

## Resonant cluster bound

For each fixed nonzero \(n\), the norm one Fourier coefficients obey

\[
\boxed{
\sum_{r_j\in[R,R+1]}
e^{-\pi r_j}|\rho_j(n)|^2
\le C_n(1+R).
}
\]

This estimate needs no spectral simplicity, Hecke eigenbasis, or local Weyl remainder. Choose a nonnegative, nonzero \(\chi\in C_c^\infty((0,\log2))\), and use the automorphic test function

\[
f_R(x+iy)=\sqrt y\,e^{2\pi inx}
\chi(\log y)e^{iR\log y}
\]

on the cusp strip \(1<y<2\), extended by zero below its support. Its \(L^2\) norm is independent of \(R\). Its pairing with \(u_j\) is, up to conjugation,
\(\rho_j(n)\int\chi(s)e^{iRs}K_{ir_j}(2\pi|n|e^s)\,ds\).

The previously derived uniform large-order expansion on this fixed argument interval is

\[
K_{ir}(2\pi|n|e^s)
=-\left(\frac{\pi}{r\sinh\pi r}\right)^{1/2}
\left[\sin(rs+\vartheta_{r,n})+O_n(r^{-1})\right].
\]

For \(r-R\in[0,1]\), one exponential branch is resonant. Its integral has modulus bounded below uniformly: after centering the support, the real part of \(\widehat\chi(r-R)\) is at least
\(\cos((\log2)/2)\int\chi>0\). The other branch is \(O_\chi(R^{-1})\) by integration by parts, and the displayed remainder contributes \(O_n(r^{-1})\). Thus, for all sufficiently large \(R\),

\[
\left|\int\chi(s)e^{iRs}
K_{ir}(2\pi|n|e^s)\,ds\right|
\ge c_n\,\frac{e^{-\pi r/2}}{\sqrt r}
\quad(R\le r\le R+1).
\]

Bessel's inequality for the orthonormal cusp forms proves the boxed estimate. Bounded \(R\) is covered by finitely many eigenvalues and an enlarged constant. The compact support in \(1<y<2\) lies wholly inside the fundamental cusp strip, and the factor \(dy/y=d(\log y)\) in the inner product is essential to the normalization.

## Endpoint synthesis

Assume the real-spectrum critical norm is finite, and write

\[
b_j=c_je^{\pi r_j/2},
\qquad
v_j=e^{-\pi r_j/2}\rho_j(n),
\qquad a_j=b_jv_j.
\]

Put \(C_m^2=\sum_{r_j\in[m,m+1)}|b_j|^2\). The cluster bound and Cauchy–Schwarz give

\[
B_m\le C_n\sqrt{1+m}\,C_m,
\qquad \sum_mC_m^2<\infty.
\]

This first shows that \(A_n=\sum_ja_j\cos(r_ju)\) exists as a tempered distribution: for every Schwartz test function, its rapidly decaying Fourier transform makes the block sum absolutely convergent.

More precisely,

\[
\boxed{A_n\in H^{-1/2}_{\mathrm{loc}}(\mathbb R).}
\]

To check the endpoint rather than a weaker exponent, localize by any \(\psi\in C_c^\infty(\mathbb R)\). Rapid decay of \(\widehat\psi\) gives

\[
|\widehat{\psi A_n}(\xi)|
\le C_N\sum_{m\ge0}\sqrt{1+m}\,C_m
\left[(1+|\xi-m|)^{-N}+(1+|\xi+m|)^{-N}\right].
\]

The elementary inequality
\[
\frac{\sqrt{1+m}}{\sqrt{1+|\xi|}}
\le \sqrt{1+|\xi-m|}
\]
and its negative-frequency analogue absorb the Sobolev factor. The resulting rapidly decaying translate kernel maps \(\ell^2_m\) boundedly into \(L^2_\xi\), by discrete Young's inequality after partitioning the real line into unit intervals. Therefore
\(\|\psi A_n\|_{H^{-1/2}}\le C_{\psi,n}\|b\|_{\ell^2}\).
The same estimate for tails proves convergence in the stated local Sobolev space. No strict loss in the exponent \(1/2\) occurs.

## Distributional inverse

For the real-parameter part, define an energy distribution by

\[
\langle\nu_n,f\rangle
=\frac12\langle A_n(u),f(|n|\cosh u)\rangle.
\]

Composition with \(|n|\cosh u\) maps the Schwartz space in \(E\) continuously to the Schwartz space in \(u\). Derivatives introduce only powers of \(\cosh u,\sinh u\); the rapid decay of \(f\) at the exponentially growing argument absorbs those powers and every polynomial in \(u\). Thus \(\nu_n\) is tempered and supported on \(E\ge|n|\).

Finite exceptional terms require a small distinction: \(\cosh(\sigma u)\) is not a tempered distribution on the whole \(u\) line. Push those terms separately using their explicit locally integrable energy densities
\[
\mathbf1_{E>|n|}
\frac{\cosh(\sigma\operatorname{arcosh}(E/|n|))}
{\sqrt{E^2-n^2}},
\]
which have polynomial growth and hence are tempered in \(E\). They are smooth in \(u\) locally, so adding them preserves the local \(H^{-1/2}\) conclusion.

For \(\Re s>0\), the function \(e^{-2\pi s|n|\cosh u}\) is a Schwartz function, holomorphic in \(s\) in that topology. Its pairing with \(A_n/2\) is the convergent Maass spin transform \(\sum_ja_jK_{ir_j}(2\pi|n|s)\). Finite spectral partial sums agree with the original Fourier coefficient in the limit by automorphic \(L^2\) projection on \(1\le y\le2\); the distributional convergence supplies locally uniform convergence of these Laplace transforms. Holomorphic uniqueness extends their equality to the full right half-plane.

This does not require the original atomic measure to be tempered. For a fixed \(y>0\), the measure \(e^{-2\pi yE}\mu_n\) is finite, while \(e^{-2\pi yE}\nu_n\) is a tempered distribution. The two have identical Fourier transforms by the equality of Laplace transforms at \(y+it\). Fourier uniqueness gives equality of the exponentially tilted distributions, and then equality locally after removing the tilt:

\[
\mu_n=\nu_n.
\]

## Atomic endpoint

The cosine distribution, including any finite exceptional smooth terms, is even. Away from \(u=0\), the map \(E=|n|\cosh u\) is a diffeomorphism on each half-line. Evenness and the factor \(1/2\) in the pushforward therefore identify its positive-half-line restriction with the inverse lift of the atomic measure \(\mu_n\).

If \(E_0>|n|\) is an atom, local finiteness allows a neighborhood isolating it. In the corresponding positive \(u\) neighborhood the distribution is exactly a nonzero multiple of \(\delta_{u_0}\). But a delta distribution is not in \(H^{-1/2}\): its Fourier transform has constant modulus, and the Sobolev norm has a logarithmically divergent integral. Thus every atom above threshold vanishes.

The threshold does not escape this argument. Once all atoms at \(E>|n|\) have vanished, the even lift is supported at \(u=0\). Every distribution supported at a point is a finite sum of derivatives of a delta distribution. None of these, except zero, belongs to \(H^{-1/2}_{\mathrm{loc}}\), because its Fourier transform is a nonzero polynomial. Hence the lift vanishes and there is no threshold atom either. This avoids any unjustified distributional pullback through a map with zero derivative.

Applying the argument at every nonzero spin and using the zero scalar component proves

\[
\boxed{
\sum_j|c_j|^2e^{\pi r_j}<\infty
\quad\Longrightarrow\quad F=0
\quad\text{for the atomic class}.
}
\]

Combining this with the already proved exact crown boundary identity yields the stronger necessary behavior for every hypothetical nonzero atomic direction:

\[
\boxed{
\frac{\mathcal N_F(\phi)}{\log(1/\cos\phi)}
\longrightarrow+\infty
\qquad(\phi\uparrow\pi/2).
}
\]

The derivative \((1+\Delta)F\) is no longer needed in this conditional criterion. The existence of all subcritical norms remains compatible with divergence at the critical endpoint. Neither the almost periodic observation nor this endpoint theorem proves the missing critical bound for an arbitrary atomic cusp spectrum.

## Thermal window

A further argument avoids assuming the critical norm finite and makes the necessary divergence quantitative. Fix \(N=|n|>0\), a temperature \(t>0\), and \(B=2\pi tN\). Define the thermally weighted cosine transform of the atomic measure in the variable \(u=\operatorname{arcosh}(E/N)\):

\[
M_t(\xi)=\int e^{-2\pi tE}
\cos\!\left(\xi\operatorname{arcosh}(E/N)\right)d\mu_n(E).
\]

It has the exact spectral window identity

\[
\boxed{
M_t(\xi)=\frac12\sum_j a_j
\left[K_{i(r_j-\xi)}(B)+K_{i(r_j+\xi)}(B)\right],
}
\]

with the finite exceptional terms interpreted by analytic continuation in \(r_j\). The identity holds without an a priori distributional inverse of the full raw cosine series.

Here is a convergent derivation. For \(v\ge1\) and \(\xi>0\), let \(C_\xi=\xi\sinh(\pi\xi)/\pi\). Then

\[
\cos(\xi\operatorname{arcosh}v)
=1-C_\xi\int_0^\infty
\left[e^{-z}-e^{-vz}\right]K_{i\xi}(z)\,\frac{dz}{z}.
\]

The constants can be checked by differentiation in \(v\). Indeed

\[
\int_0^\infty e^{-vz}K_{i\xi}(z)\,dz
=\int_0^\infty\frac{\cos(\xi u)}{v+\cosh u}\,du
=\frac{\pi\sin(\xi\operatorname{arcosh}v)}
{\sinh(\pi\xi)\sqrt{v^2-1}}.
\]

The last Fourier integral follows by closing a height-\(2\pi i\) rectangular contour and summing the poles at \(u=\pm\operatorname{arcosh}v+i\pi\). The differentiated expression agrees with the cosine derivative, and both original expressions equal one at \(v=1\).

Multiply the identity by \(e^{-2\pi tE}\), put \(v=E/N\), and integrate. Absolute thermal summability justifies the interchange: the bracket is \(O(z)\) at zero with an integrable first energy moment, while at infinity \(E/N\ge1\) supplies exponential damping. This gives

\[
M_t(\xi)=L_n(t)-C_\xi\int_0^\infty
K_{i\xi}(z)
\left[e^{-z}L_n(t)-L_n\!\left(t+\frac z{2\pi N}\right)\right]
\frac{dz}{z}.
\]

Every subcritical coefficient norm proved earlier implies
\[
\sum_j|a_j|e^{-\alpha r_j}<\infty
\qquad(\alpha>0).
\]
For example, combine the fixed-spin bound
\(|\rho_j(n)|\le C_n\sqrt{1+r_j}e^{\pi r_j/2}\)
with a subcritical square sum and Cauchy–Schwarz. A sufficiently small positive exponential margin absorbs the remaining spectral count.

For \(0<\alpha<\pi/2\), shifting the Bessel integral gives
\[
|K_{ir}(B)|\le e^{-\alpha r}K_0(B\cos\alpha),
\qquad
|\partial_BK_{ir}(B)|\le e^{-\alpha r}K_1(B\cos\alpha).
\]
It follows that
\[
|e^{-z}K_{ir}(B)-K_{ir}(B+z)|
\le C_{\alpha,B}e^{-\alpha r}\min(z,1).
\]
Since \(K_0(z)\min(z,1)/z\) is integrable, these bounds justify inserting the spectral expansion and interchanging its infinite sum with the \(z\)-integral for every fixed \(\xi\). For a finite summand, multiplication of the two cosines in its inverse Bessel integral gives exactly the displayed spectral window. The final series is locally uniformly convergent in \(\xi\). In particular, the large factor \(C_\xi\) is used only to establish an identity at fixed \(\xi\); it is not used as an estimate when \(\xi\) grows.

## Dyadic mass

The function \(M_t\) is an absolutely convergent almost periodic cosine series. Its mean-square on every interval whose length tends to infinity converges uniformly in the location of the interval to

\[
V_t=
|d(N,n)|^2e^{-4\pi tN}
+\frac12\sum_{E>N}|d(E,n)|^2e^{-4\pi tE}.
\]

The first term is zero when there is no threshold atom. This follows directly by integrating each pair of cosine frequencies and using absolute convergence. If the spin measure is nonzero, \(V_t>0\).

Use the interior frequency interval \(I_R=[5R/4,7R/4]\). Split the spectral window into \(R\le r_j<2R\) and its complement. For the inner part, the resonant cluster estimate gives
\[
\sum_{r_j\in[m,m+1)}|a_j|
\le C_n\sqrt{1+m}
\left(\sum_{r_j\in[m,m+1)}|c_j|^2e^{\pi r_j}\right)^{1/2}.
\]
Together with
\(|K_{i(r-\xi)}(B)|\le C_{\alpha,B}e^{-\alpha|r-\xi|}\),
discrete Young's inequality gives

\[
\|M_t^{\mathrm{in}}\|_{L^2(I_R)}^2
\le C_{n,t}R
\sum_{R\le r_j<2R}|c_j|^2e^{\pi r_j}.
\]

The outer terms are exponentially small on \(I_R\), even when the full critical square sum diverges. To verify this without circularity, fix \(0<\alpha<\pi/2\), set \(\eta=\alpha/16\), and use
\(S_\eta=\sum_j|a_j|e^{-\eta r_j}<\infty\).
For \(r_j<R\),
\[
\sum_{r_j<R}|a_j|e^{-\alpha(\xi-r_j)}
\le S_\eta e^{-\alpha\xi+(\alpha+\eta)R}
=O(e^{-\alpha R/8}).
\]
For \(r_j\ge2R\),
\[
\sum_{r_j\ge2R}|a_j|e^{-\alpha(r_j-\xi)}
\le S_\eta e^{\alpha\xi-2(\alpha-\eta)R}
=O(e^{-\alpha R/8}).
\]
The bounds hold uniformly for \(\xi\in I_R\). The \(r_j+\xi\) branch decays exponentially as well. The finitely many exceptional terms have the same decay after the corresponding contour shift.

Since \(\int_{I_R}|M_t(\xi)|^2d\xi\sim V_tR/2\), the inner norm bound and negligible outer contribution imply

\[
\boxed{
\sum_{R\le r_j<2R}|c_j|^2e^{\pi r_j}\ge c_{n,t,\mu}>0
\quad\text{for every sufficiently large }R,
}
\]

whenever the atomic spin measure is nonzero. The half-open interval avoids double counting endpoint eigenvalues. Summing disjoint dyadic annuli gives

\[
\boxed{
\sum_{r_j\le R}|c_j|^2e^{\pi r_j}\ge c\log R
\quad\text{for sufficiently large }R.
}
\]

These are necessary conditions for a hypothetical nonzero atomic cusp, not estimates for arbitrary continuous cusp measures.

## Quadratic boundary growth

The cumulative lower bound strengthens the orbital conclusion. Put \(\phi=\pi/2-\delta\) and change variables \(v=\pi-u\) in the Mehler integral. For \(r\ge1\) and \(4\delta<1/r\), restrict the integral to \(4\delta\le v\le1/r\). Since
\[
\cos(2\delta)-\cos v\le v^2/2,\qquad
e^{-\pi r}\cosh(r(\pi-v))\ge\tfrac12e^{-rv},
\]
one obtains
\[
e^{-\pi r}W_r(\pi/2-\delta)
\ge c\log\frac1{4r\delta}.
\]
For \(1\le r\le\delta^{-1/2}\), this is at least a positive constant times \(\log(1/\delta)\) once \(\delta\) is sufficiently small. The cumulative critical mass through \(\delta^{-1/2}\) is itself at least a positive constant times \(\log(1/\delta)\). Therefore

\[
\boxed{
\mathcal N_F(\phi)\ge
c\left[\log\frac1{\cos\phi}\right]^2
\quad\text{as }\phi\uparrow\pi/2
}
\]

for every hypothetical nonzero atomic direction. The constants and the starting scale may depend on a chosen nonzero spin and its thermally weighted atomic mass. This leaves a substantial gap to the known thermal upper bound for an actual target-pair difference; no contradiction or universal uniqueness follows.

## Main report audit

The complete [main report](REPORT.md) has been independently read and checked, including its final forward-series clarification. No substantive correction is required. The cusp-strip Bessel test uses the stated unit-\(L^2\) normalization and works with eigenvalue multiplicity. The residue calculation, its continuous threshold limit, and the integrated identity have the correct sign and constant. The cancellation at the origin in the real-temperature integral is essential; together with the thermal first moment and \(\sum_j|a_j|e^{-\alpha r_j}<\infty\), it justifies both the measure integral and the spectral interchange.

For complex temperatures in a compact subset of \(\Re t>0\), a sufficiently small positive contour angle makes the real part of \(2\pi Nt\cosh(u+i\alpha)\) uniformly positive and comparable to \(\cosh u\). Thus the forward Bessel series converges locally uniformly there. Its agreement with the physical Fourier coefficient first holds by the automorphic \(L^2\) projection on a strip above height one, and holomorphic uniqueness then gives agreement on the whole half-plane. This step does not presume an inverse spectral distribution.

The window estimate uses the actual spectral annulus \([R,2R)\) and the interior frequency interval \([5R/4,7R/4]\). Weighted Schur bounds control its inner contribution, while a strictly subcritical exponential weight makes the outer, reflected, and exceptional contributions exponentially small. No finite critical norm is assumed in this estimate. The half-open convention makes the subsequent dyadic summation disjoint. The Wiener limit has exactly the stated half-mass factor away from the threshold and full mass at the threshold; it also permits an additional continuous measure because the diagonal contributes only atomic mass.

The final Mehler lower bound yields the squared logarithm with the stated orbital normalization. Finitely many exceptional eigenvalues do not affect the high-parameter conclusion. These are necessary conditions on a nonzero atomic cusp direction, including an atomic component in a thermally finite mixed measure. They do not prove unrestricted atomic uniqueness, the existence of such a direction, or a new bound on the original optimization problem.
