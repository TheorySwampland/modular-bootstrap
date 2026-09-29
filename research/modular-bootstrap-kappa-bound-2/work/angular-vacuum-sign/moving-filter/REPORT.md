# Moving Gaussian vacuum filter

Date: 2026-09-29. The exact continuous transformed-vacuum density permits a nonpolynomial, real-spin-positive filter with negative vacuum at every fixed symmetric temperature, including the endpoint-circle temperatures of the previous stage. This is a genuine escape from the positive vacuum of the fixed compact filters. Its natural noncompact realization nevertheless has a negative spin-one primary tail, and the large-width limit exceeds a sharp absolute spectral-swapping threshold. It therefore supplies no new κ bound.

The [density derivation](density.md) contains the exact vacuum representation, the negative logarithmic singularity responsible for this result, and a fully explicit central-charge-dependent choice of filter width. This report checks the primary kernel and swapping. The separate [moving-endpoint calculation](endpoint.md) treats a different, compact two-filter family.

## Negative vacuum

Write \(A=(c-1)/24\ge1\), \(\rho=\pi^2\), \(x,y\ge0\), \(E=x+y\), and \(J=x-y\in\mathbb Z\). Fix a symmetric positive temperature \(t\). Let

\[
p_s(J)=(J^2-1)^2e^{-sJ^2},\qquad s>0.
\tag{1}
\]

It is nonnegative on every real spin and annihilates the original vacuum-null frequencies \(J=\pm1\). The continuous vacuum density at fixed spin is

\[
W_{A,t}(J)=2\log|J|+O_{A,t}(1)\quad(J\to0).
\]

Consequently the exact vacuum action is

\[
\boxed{K_s(A,t)=\int_{\mathbb R}p_s(J)W_{A,t}(J)\,dJ
=-\frac{\sqrt\pi\log s}{\sqrt s}+O_{A,t}(s^{-1/2})<0}
\tag{2}
\]

for all sufficiently large \(s\). The explicit choice in the density note makes \(s\) depend on every real \(A\), rather than only a subsequence of central charges. Thus positivity on the continuous spin axis does not itself force positive transformed vacuum. No condition restricting positivity to integer spin is needed for this escape.

## Noncompact representation

Put

\[
g_s(\theta)=\frac1{\sqrt{4\pi s}}e^{-\theta^2/(4s)},\qquad
w_s(\theta)=(\partial_\theta^2+1)^2g_s(\theta).
\]

Fourier transformation on the full real line gives

\[
\int_{\mathbb R}w_s(\theta)e^{-iJ\theta}\,d\theta=p_s(J).
\tag{3}
\]

The exact angular density is

\[
w_s(\theta)=g_s(\theta)\left[
\frac{\theta^4}{16s^4}
+\left(\frac1{2s^2}-\frac3{4s^3}\right)\theta^2
+1-\frac1s+\frac3{4s^2}\right].
\tag{4}
\]

It is positive for all sufficiently large \(|\theta|\), for every fixed \(s>0\). Define the individual crossed kernel

\[
I_{q,s}(E,J)=\int_{\mathbb R}w_s(\theta)
\frac\pi{\sqrt{t^2+\theta^2}}
\exp\left[-\frac{qtE}{t^2+\theta^2}
+i\frac{q\theta J}{t^2+\theta^2}\right]d\theta.
\tag{5}
\]

For each allowed primary label and each \(s,t,q>0\), this is an absolutely convergent real integral. The candidate complete coefficient, before any claim about spectral interchange, is

\[
\mathcal A_s(E,J)=p_s(J)\mathbf1_{J\text{ odd}}e^{-tE}
-I_{4\rho,s}(E,J)+\frac{(-1)^J}{2}I_{\rho,s}(E,J).
\tag{6}
\]

The vacuum integral of this noncompact representation is exactly (2). Its interchange with the continuous vacuum densities is valid: those densities are positive for each separate \(S\) or cusp term, their integrals at \((t,t)\) are finite, and \(w_s\in L^1\). The same reasoning does not apply to the discrete crossed primary spectrum, since its real inverse temperatures tend to zero as \(|\theta|\to\infty\).

## Sharp absolute-swapping threshold

Suppose a spectrum in the target class exists at this \(A\). Write \(P(v,v)=\sum_\alpha d_\alpha e^{-vE_\alpha}\). The exact ordinary-\(S\) identity and purity imply

\[
P(v,v)\sim\frac{2\pi}{v}e^{8\pi^2A/v}\qquad(v\to0^+).
\tag{7}
\]

To check this directly, the crossed inverse temperature is \(4\pi^2/v\). Its primary sum is bounded as that temperature tends to infinity, since \(E_\alpha\ge0\) and \(P(v_0,v_0)<\infty\) at any fixed \(v_0>0\). Its vacuum grows as \(e^{8\pi^2A/v}\). The original vacuum is negligible on this scale. The same argument gives the ratio in (7), not just a lower envelope.

For the individual \(q\)-crossed spectral term, the absolute sum under the angular integral is exactly

\[
\frac\pi{\sqrt{t^2+\theta^2}}
P\left(\frac{qt}{t^2+\theta^2},\frac{qt}{t^2+\theta^2}\right).
\tag{8}
\]

Equations (4), (7), and (8) show that its product with \(|w_s(\theta)|\) has, up to a positive constant, the large-angle behavior

\[
|\theta|^5\exp\left[
\left(\frac{8\pi^2A}{qt}-\frac1{4s}\right)\theta^2\right].
\tag{9}
\]

Therefore absolute Fubini interchange for this term holds **if and only if**

\[
s<\frac{qt}{32\pi^2A}.
\tag{10}
\]

Equality diverges by the polynomial factor in (9). The parity-cusp term has \(q=\rho\), so the complete termwise absolute interchange requires

\[
\boxed{s<\frac{t}{32A}.}
\tag{11}
\]

The ordinary-\(S\) term alone permits \(s<t/(8A)\). The same sharp threshold holds for absolute interchange of the combined crossed remainder: the reverse triangle inequality gives the lower bound \(r[\tfrac12P(v,v)-P(4v,4v)]\), where \(v=\rho t/(t^2+\theta^2)\), and the triangle inequality gives the corresponding upper bound with a plus sign. Equation (7) implies \(P(4v,4v)/P(v,v)\to0\). Thus cancellation between the two crossed terms does not change the absolute threshold. These statements concern absolute spectral-integral interchange for the natural representation (5); they do not assert that every conditional summation prescription fails.

### Vacuum sign inside the absolute window

There is a uniform converse on the symmetric temperature range used by the endpoint-circle construction:

\[
\boxed{A\ge4,\quad0<t\le\pi/2,\quad0<s\le t/(32A)
\quad\Longrightarrow\quad K_s(A,t)>0.}
\tag{11a}
\]

Here is an explicit estimate, using the continuous densities in [the density note](density.md). Write \(K_s=S_s-C_s\), with both filtered parts positive, and put \(R=\rho A/t\), \(x_0=\rho A/t^2\). On the continuous-spin rectangle described by \(2\le J\le3\), \(x_0+3\le x\le x_0+4\), and \(y=x-J\), one has

\[
p_s(J)\ge9e^{-9\pi/64},\quad
D_A(x),D_A(y)\ge\tfrac14e^{4\pi\sqrt{A x_0}},\quad
\sqrt{xy}\le x_0+4,\quad x+y\le2x_0+6.
\]

For the bound on \(D_A\), the two exponential arguments differ by at least \(2\pi^2/t\ge4\pi\), so \(\cosh U-\cosh V\ge e^U/4\). The region has unit area in \((x,J)\), with unit Jacobian to \((x,y)\). Consequently

\[
S_s\ge\frac9{16}e^{-9\pi/64-6t}\frac{e^{6R}}{x_0+4}.
\tag{11b}
\]

For the negative cusp density, purity of its continuous labels gives \(|J|\le E\), so

\[
p_s(J)\le(E^2+1)^2,\qquad
(E^2+1)^2e^{-tE/2}\le\frac{4240}{t^4}\quad(0<t\le\pi/2).
\]

This follows by maximizing the separate fourth and second moments, then using \(t<2\). Lowering both inverse temperatures to \(t/2\) gives

\[
C_s\le\frac{4240}{t^4}C(t/2,t/2)
\le\frac{16960\pi}{t^5}e^{4R}.
\tag{11c}
\]

To verify uniformly that (11b) exceeds (11c), use \(R\ge2\pi A\), \(R+4t\le2R\), and the monotonicity of \(e^{2R}/R^7\) for \(R\ge7/2\). The elementary inequalities \(3<\pi<4\), \(2<e<3\), and \(9\pi/64+6t<13\) yield

\[
\frac{S_s}{C_s}
>\frac{2187}{4096\cdot67840\cdot3^{13}}
\frac{2^{12A}}{A}>1\qquad(A\ge4).
\tag{11d}
\]

The last expression increases for \(A\ge4\), and its value at four exceeds one by an exact integer comparison. This proves (11a). Therefore, in the large-central-charge endpoint temperature range, negative vacuum requires leaving the absolute-swapping window, rather than merely arising somewhere unspecified along the large-\(s\) limit.

## Spin-one tail

There is an independent pointwise obstruction even if an alternative summation argument could recover a modular identity. For every fixed \(s,t>0\) and fixed integer \(J\),

\[
I_{q,s}(E,J)>0\quad\text{for all sufficiently large }E,
\]

\[
\boxed{\lim_{E\to\infty}\frac{\log I_{q,s}(E,J)}{\sqrt E}
=-\sqrt{\frac{qt}{s}}.}
\tag{12}
\]

Here is a direct saddle argument with the sign retained. At large \(|\theta|\), the density in (4) is positive and the phase cosine in (5) tends to one for fixed \(J\). Hence every possible negative contribution is confined to a fixed compact interval. Its magnitude decays as \(e^{-cE}\) for some \(c>0\). On the positive tail, the competing real exponents are

\[
\frac{\theta^2}{4s}+\frac{qtE}{t^2+\theta^2}.
\]

Set \(\theta=(4sqtE)^{1/4}z\). Dividing by \(\sqrt E\), the exponent tends locally uniformly for \(z>0\) to

\[
\frac12\sqrt{\frac{qt}{s}}(z^2+z^{-2}),
\]

whose unique minimum is \(\sqrt{qt/s}\) at \(z=1\). The exact exponent has the same limit and polynomial prefactors do not alter the logarithmic rate. Bounds outside a fixed neighborhood of the minimizer follow from the positive growth of \(z^2+z^{-2}\); its neighborhood gives a strictly positive lower bound with the same rate. This proves both eventual positivity and (12), while the compact negative part is exponentially smaller.

For reference, retaining the Gaussian prefactor yields the more precise normalization

\[
I_{q,s}(E,J)\sim
\frac{\pi(qtE)^{3/4}}{4\sqrt2\,s^{13/4}}
\exp\left(\frac{t^2}{4s}-\sqrt{\frac{qtE}{s}}\right)
\quad(E\to\infty, J\text{ fixed}).
\tag{13}
\]

In particular \(I_{4\rho,s}/I_{\rho,s}\to0\). At \(J=1\), the physical coefficient vanishes exactly because \(p_s(1)=0\), and therefore

\[
\boxed{\mathcal A_s(E,1)
=-I_{4\rho,s}(E,1)-\tfrac12I_{\rho,s}(E,1)<0}
\tag{14}
\]

for every sufficiently large real \(E\). These are strict-purity primary labels \(x=(E+1)/2,y=(E-1)/2\), lying above every finite gap. Allowing any finite central-charge-dependent value \(s(A)\) does not remove this tail: the conclusion applies at each instantiated central charge. A finite repair whose fixed-spin tail decays exponentially in \(E\), such as the earlier compact filter, cannot dominate this stretched-exponential negative term.

## Result

The moving filter removes the previous positive-vacuum obstacle in an exact, quantified way. It simultaneously exposes two distinct requirements for a successful extension: an angular implementation with justified spectral swapping at the moving scale, and a correction to the negative spin-one tail on a matching stretched-exponential scale. The vacuum counterexample alone cannot be promoted to a gap bound.

The [verification script](verify.py) passed, with [saved output](verification.json). It checks the exact Gaussian polynomial and swapping threshold, inverse-Laplace normalizations, the bounded-temperature vacuum comparison, and the stretched-exponential saddle normalization. The [independent review](../review.md) passed the analytic statements, including the stated bounded-temperature scope of (11a). Every conclusion here concerns the natural noncompact implementation; the same integer multiplier represented by a compact wrapped density can give different individual crossed kernels and a different continuous vacuum action.
