# Signed scalar sampling in a finite Eisenstein window

The actual signed scalar sample source admits a finite spectral-window estimate in the full inverse energy. In particular, the window \(|r|\le1.9a\) has inverse-energy norm at most \(e^{7.412a}\), below the required cap \(e^{4\pi\sqrt{.36}\,a}\). The estimate retains every correlation between distinct samples: its coefficient is the integral of the squared signed Mellin sum, rather than a sum of squared individual sample coefficients. It applies to all test functions in the shaped band, including their nonzero spin rows.

This is a bound for a spectrally truncated source. The high-frequency remainder of the complete scalar sample functional is still open, as are the independently required nonscalar sample contributions. Consequently this note does not prove the complete initialization bound or determine \(\gamma_{\mathbb Z}\).

The [entry](../ENTRY.md) was read in full. The inputs are the accepted full-kernel pre-trace representation in [Appendix B](../input/paper/appendices/B-inversion-repair.tex), the exact scalar scattering phase in [infinite scalar synthesis](infinite-spectrum.md), the signed source and exterior samples in [shifted response sampling](shifted-response-sampling.md), and the new [signed scalar Mellin estimate](scalar-signed-mellin.md). The argument below identifies a finite-frequency dual estimate; it does not replace the complete kernel by its denominator-one term. This deduction awaits independent review.

## Exact scalar feature

Retain the shaped band and its positive operator

$$
\begin{aligned}
\Omega_B
&=\{(E,J):E\ge |J|,\quad
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\},\\
P_B&=I+R_{\Omega_B},\qquad
Q_B(f)=\langle f,P_Bf\rangle .
\end{aligned}
\tag{1}
$$

The accepted spectral representation gives a bounded map \(\mathcal E_B\) from the band Hilbert space to \(L^2(\mathbb R,dr/(4\pi))\), for which

$$
\|\mathcal E_Bf\|_{L^2(dr/(4\pi))}^2\le Q_B(f).
\tag{2}
$$

The difference is the nonnegative cuspidal contribution. The scalar row of every cusp form vanishes, so the response to a scalar exterior source has only the Eisenstein component.

Choose the common unit phase of the Eisenstein feature so that its scalar row is

$$
\boxed{
\Phi_r(E)=E^{-ir}+K(r)E^{ir},
\qquad
K(r)=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)}.
}
\tag{3}
$$

Here \(K(0)=1\), \(|K(r)|=1\), and \(K(-r)=\overline{K(r)}\) for real \(r\). The Fourier transform and the feature for general \(L^2\) tests are understood in the Hilbert-space sense. For smooth tests with compact support in the open band, the scalar contribution to \(\mathcal E_Bf(r)\) is the ordinary integral \(\int\Phi_r(E)f_0(E)\,dE/E\).

The normalization in (3) can be derived directly from the accepted spatial representation. Divide the scalar constant term of \(\operatorname{Eis}(z,1/2+ir)\) by \(\sqrt y\); it becomes

$$
y^{ir}+\varphi(r)y^{-ir},
\qquad
\varphi(r)=\frac{\xi(2ir)}{\xi(1+2ir)}.
\tag{4}
$$

The inverse Laplace features relative to \(dE/E\) have coefficients

$$
\frac{(2\pi)^{-ir}}{\Gamma(-ir)}E^{-ir}
+\varphi(r)\frac{(2\pi)^{ir}}{\Gamma(ir)}E^{ir}.
\tag{5}
$$

The accepted pre-trace weight is \(h_{1/2}(r)=|\Gamma(ir)|^2\). Multiplying (5) by its square root therefore makes the first coefficient a unit phase. Using \(\xi(1+2ir)=\xi(-2ir)\), the ratio of the second coefficient to the first is

$$
\varphi(r)(2\pi)^{2ir}\frac{\Gamma(-ir)}{\Gamma(ir)}
=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)}
=K(r).
\tag{6}
$$

Thus no extra exponential gamma factor belongs in the normalized scalar feature.

There is also a check that fixes the conjugation convention. If \(u=\log E\), \(v=\log t\), and

$$
k(s)=\frac1{2\pi}\int_{\mathbb R}K(r)e^{irs}\,dr,
\tag{7}
$$

then, as distributions,

$$
\frac1{4\pi}\int_{\mathbb R}
\Phi_r(E)\overline{\Phi_r(t)}\,dr
=\delta(u-v)+k(u+v).
\tag{8}
$$

The existing scattering identity identifies \(k(u+v)\) with the complete scalar kernel

$$
R_{00}(E,t)
=\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\left(\frac{4\pi\sqrt{Et}}m\right)-1\right]
+12\sqrt{Et}.
\tag{9}
$$

In particular, the scalar rank term is included in (3); omitting it would change the scattering operator.

## Finite-window dual bound

Let \(E_k=E_k(B)>B\) be the actual positive zeros and let \(d_k\) be the actual real signed coefficients of the retained scalar raw transport. Write

$$
\tau_a=\sum_{k\ge1}d_k\delta_{E_k},
\qquad
A_a(s)=\sum_{k\ge1}d_kE_k^s,
\qquad
V_a(r)=A_a(-ir)+K(r)A_a(ir).
\tag{10}
$$

The polynomial degree surplus in that transport makes these sums absolutely convergent on the imaginary axis for each fixed sufficiently large \(a\). The complete source functional on the smooth band core is

$$
\mathcal L_a(f)=\sum_{k\ge1}d_k(Rf)_0(E_k).
\tag{11}
$$

For a finite \(R>0\), define its spectral truncation by

$$
\mathcal L_{a,R}(f)
=\frac1{4\pi}\int_{-R}^{R}
(\mathcal E_Bf)(r)\overline{V_a(r)}\,dr.
\tag{12}
$$

This definition also determines a band vector \(b_{a,R}\) by Riesz representation. Inequality (2) and Cauchy–Schwarz give

$$
\boxed{
|\mathcal L_{a,R}(f)|^2
\le \mathfrak C_a(R)^2 Q_B(f),
\qquad
\mathfrak C_a(R)^2
=\frac1{4\pi}\int_{-R}^{R}|V_a(r)|^2\,dr .
}
\tag{13}
$$

Equivalently,

$$
\boxed{
\|P_B^{-1/2}b_{a,R}\|
\le\mathfrak C_a(R).
}
\tag{14}
$$

This equivalence uses the actual positive invertible operator \(P_B\). No estimate for its smallest eigenvalue enters (13) or (14).

For a finite sample truncation, the expression in (13) is explicitly

$$
\mathfrak C_a(R)^2
=\sum_{k,\ell}d_kd_\ell\,G_R(E_k,E_\ell),
\qquad
G_R(E,t)=\frac1{4\pi}\int_{-R}^{R}
\Phi_r(E)\overline{\Phi_r(t)}\,dr.
\tag{15}
$$

Absolute convergence extends this identity to the actual sample sequence at fixed \(R\). Thus the estimate keeps the off-diagonal covariances that are absent from the natural diagonal Bessel criterion.

If

$$
\sup_{|r|\le\rho a}|A_a(ir)|
\le \exp[(\Lambda(\rho)+o(1))a]
\tag{16}
$$

for fixed \(\rho>0\), uniformly in \(r\), then (3) and (13) imply

$$
\|P_B^{-1/2}b_{a,\rho a}\|
\le \exp[(\Lambda(\rho)+o(1))a].
\tag{17}
$$

The integration interval and the factor two in \(V_a\) add only a subexponential factor. This directly transfers a signed Mellin estimate to the actual inverse energy of the finite-window source.

For the exact retained parameters, [the signed Mellin calculation](scalar-signed-mellin.md) proves

$$
\begin{aligned}
\Lambda(\rho)
&=\max\{T_{\rm box},\,C_{\rm cut}+\mathcal F_\mu(\rho)\},\\
T_{\rm box}&=4\pi\sqrt{.28}=6.649498305652\ldots,\\
C_{\rm cut}&=3.716289759211\ldots,\qquad \mu=.2271,\\
\mathcal F_\mu(\rho)
&=\pi\rho-\rho\arctan(\rho/\mu)
+\frac\mu2\log(1+\rho^2/\mu^2).
\end{aligned}
\tag{18}
$$

Here \(\Lambda(1)=T_{\rm box}<6.65\). At \(\rho=1.9\), the single fixed contour angle \(\theta=\arctan8\) already gives a rate \(7.4110789442\ldots<7.412\), without optimizing the angle. The strict slack absorbs every polynomial factor in (13), so for all sufficiently large \(a\),

$$
\boxed{
\|P_B^{-1/2}b_{a,a}\|\le e^{6.65a},
\qquad
\|P_B^{-1/2}b_{a,1.9a}\|\le e^{7.412a}.
}
\tag{19}
$$

The latter exponent is more than \(0.1278\) below \(4\pi\sqrt\beta=7.5398223686\ldots\). This is a bound in the full shaped inverse energy for the actual signed scalar source after spectral truncation. The sample coefficients are precisely those including the cut-cancelling integer multiplicity; no coefficientwise positivity or diagonal-norm replacement was used.

## Relation to the complete source

The full exterior source has no direct-seed contribution on the band. Consequently the spectral limit of (12), first for finite exterior source sums and then in the distributional sense appropriate to the actual convergent sample source, is (11). The scalar source has no cuspidal spectral factor, but the test function in (11) can have arbitrary allowed spin rows.

This limiting statement is not convergence in the inverse energy norm. A discrete exterior measure generally has infinite untruncated spectral norm, even though its response restricted to a disjoint band is smooth. In particular, letting \(R\to\infty\) in the right side of (13) does not supply an admissible estimate for the complete response.

The quantity still required is

$$
\sup_{f\ne0}
\frac{|\mathcal L_a(f)-\mathcal L_{a,\rho a}(f)|}
{\sqrt{Q_B(f)}}.
\tag{20}
$$

A bound for (20) has to use the physical separation of the source and the band, or an equivalent cancellation in the spectral representation. The global \(L^2\) norm of the untruncated exterior spectral vector loses precisely that information.

Finally, the exact interpolation of the full transported source also contains the separate scalar-cut coordinate and the nonscalar sample rows. The allowed integer multiplicity and the finite coordinate reproduction are already retained in the coefficients \(d_k\) of (10); this does not eliminate those other terms from the complete identity. The estimate (14) applies exactly to the scalar sample part identified here.
