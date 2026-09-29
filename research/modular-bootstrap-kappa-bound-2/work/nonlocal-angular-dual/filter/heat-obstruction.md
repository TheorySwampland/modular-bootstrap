# Compact angular filter obstruction

Date: 2026-09-29. This note derives exact, convergent nonpolynomial spin-filtered crossing equations for the spectral class in [the problem](../../../input/problem.md). The natural full-period Fourier implementation of every nonnegative, sufficiently summable odd-spin multiplier has a negative scalar tail or an oscillating scalar tail, at every positive temperature pair. This includes Gaussian spin smoothing and finite nonnegative spin projectors. The half-period implementation of the proposed Gaussian filter also fails. These are obstructions to the stated dual functional families; they establish no new κ bound and do not construct a modular spectrum.

## Exact representation

Use the [parity identity](../../angular-obstruction/parity/REPORT.md), with \(A=(c-1)/24\), \(\rho=\pi^2\), and \(x,y\ge0\), \(J=x-y\in\mathbb Z\). For complex \(z,w\) with positive real parts, set

\[
r(z,w)=\frac{\pi}{\sqrt z\sqrt w},\qquad
G_b(x,y;z,w)=r(z,w)e^{-b(x/z+y/w)}.
\]

Each square root is the analytic branch positive on the positive real axis. The exact identity is

\[
O(z,w)=K(z,w)+\sum_\alpha d_\alpha
\left[G_{4\rho}(x_\alpha,y_\alpha;z,w)
-\frac{(-1)^{J_\alpha}}2G_\rho(x_\alpha,y_\alpha;z,w)\right],
\tag{1}
\]

where \(O=\sum_{J_\alpha\text{ odd}}d_\alpha e^{-zx_\alpha-wy_\alpha}\),

\[
K(z,w)=r(z,w)V_0(4\rho/z,4\rho/w)
-\frac{r(z,w)}2V_\pi(\rho/z,\rho/w)+B(z,w),
\]

\[
V_0(z,w)=e^{A(z+w)}(1-e^{-z})(1-e^{-w}),\quad
V_\pi(z,w)=e^{A(z+w)}(1+e^{-z})(1+e^{-w}),\quad
B(z,w)=e^{A(z+w)}(e^{-z}+e^{-w}).
\]

Equation (1) holds throughout this product of right half-planes by analytic continuation of the real-temperature modular identities. There are no modular branch crossings on the contours below.

Let \(p(n)\) be an even, nonnegative function on odd integers, not identically zero, with

\[
p(1)=p(-1)=0,\qquad \sum_{n\ge3,\ n\text{ odd}}n^2p(n)<\infty.
\tag{2}
\]

Define the real, even, \(C^2\) density

\[
f_p(\theta)=\frac1\pi\sum_{n\ge3,\ n\text{ odd}}p(n)\cos(n\theta),
\qquad -\pi\le\theta\le\pi.
\tag{3}
\]

Its Fourier coefficient at an odd integer \(J\) is exactly \(p(J)\); it is zero at every even integer. In particular,

\[
\int_{-\pi}^{\pi}f_p(\theta)O(u+i\theta,v-i\theta)\,d\theta
=\sum_{J_\alpha\text{ odd}}p(J_\alpha)d_\alpha e^{-ux_\alpha-vy_\alpha}\ge0.
\tag{4}
\]

The same integral annihilates \(B\), because its two angular frequencies are precisely \(\pm1\). Define

\[
I_{b,p}(x,y;u,v)=\int_{-\pi}^{\pi}f_p(\theta)G_b(x,y;u+i\theta,v-i\theta)\,d\theta,
\tag{5}
\]

\[
\mathcal A_p(x,y;u,v)=p(J)\mathbf1_{J\text{ odd}}e^{-ux-vy}
-I_{4\rho,p}(x,y;u,v)+\frac{(-1)^J}{2}I_{\rho,p}(x,y;u,v).
\tag{6}
\]

Every quantity in (5) is real: the values at opposite angles are complex conjugates. The exact filtered crossing equation is

\[
\sum_\alpha d_\alpha\mathcal A_p(x_\alpha,y_\alpha;u,v)=K_p(u,v),
\quad
K_p=\int_{-\pi}^{\pi}f_p(\theta)[K-B](u+i\theta,v-i\theta)\,d\theta.
\tag{7}
\]

### Convergence

All exchanges in (4)–(7) are absolutely justified. On a compact interval \(|\theta|\le L\),

\[
\Re\frac b{u+i\theta}\ge\frac{bu}{u^2+L^2}>0,\qquad
\Re\frac b{v-i\theta}\ge\frac{bv}{v^2+L^2}>0.
\]

The prefactor \(r\) is bounded, and the spectral convergence assumption bounds each crossed sum uniformly by a positive-temperature primary partition sum. The original sum has the same uniform bound at \((u,v)\). The density is integrable and the vacuum is analytic on the compact contour, so Fubini and dominated convergence apply. This also justifies any fixed angular derivative needed here.

An unbounded Gaussian integral over \(\theta\in\mathbb R\) is not interchangeable with the crossed spectral sum merely from its Gaussian appearance: the crossed real temperatures approach zero as \(|\theta|\to\infty\), and the absolute spectral bound can grow exponentially in \(\theta^2\). The compact construction avoids this issue for every \(p\) in (2), every central charge, and every positive \(u,v\).

## Scalar-tail theorem

**Theorem.** For every multiplier satisfying (2) and every \(u,v>0\), the coefficient (6) is negative at allowed scalar primary labels \(x=y=T\) of arbitrarily large dimension. If \(u=v\), it is negative for all sufficiently large \(T\). If \(u\ne v\), its scalar tail changes sign infinitely often. Consequently no single functional (6) is nonnegative on all allowed primary labels above any finite dimension gap.

**Proof.** The direct term vanishes identically at spin zero. Write \(L=\pi\),

\[
\phi(\theta)=\rho\left(\frac1{u+i\theta}+\frac1{v-i\theta}\right),\quad
R(\theta)=\frac\pi{\sqrt{u+i\theta}\sqrt{v-i\theta}},\quad
\phi(L)=a+ib.
\]

For \(0<\theta\le L\),

\[
\frac{d}{d\theta}\Re\phi(\theta)
=-2\rho\theta\left[\frac u{(u^2+\theta^2)^2}+\frac v{(v^2+\theta^2)^2}\right]<0.
\tag{8}
\]

Thus the two endpoints are the unique minima of the real decay rate, \(a>0\), and \(\phi'(L)\ne0\). The endpoint amplitude is strictly negative:

\[
f_p(L)=-\frac1\pi\sum_{n\ge3,\ n\text{ odd}}p(n)<0.
\tag{9}
\]

Expanding in the inward coordinate \(t=L-\theta\), integrating the resulting decaying exponential, and combining the conjugate endpoints gives

\[
I_{\rho,p}(T,T)
=-\frac{2f_p(L)}T\Re\left[
\frac{R(L)}{\phi'(L)}e^{-T\phi(L)}\right]
+O(T^{-2}e^{-aT}).
\tag{10}
\]

The remainder follows by a first-order endpoint Taylor expansion and (8); the portion a fixed distance from the endpoints has a strictly larger real decay rate. The same argument with \(4\rho\) shows \(I_{4\rho,p}=O(T^{-1}e^{-4aT})\). Hence

\[
\mathcal A_p(T,T)
=-\frac{f_p(L)}T\Re\left[
\frac{R(L)}{\phi'(L)}e^{-T\phi(L)}\right]
+O(T^{-2}e^{-aT}).
\tag{11}
\]

If \(u=v=z\), then

\[
a=\frac{2\rho z}{z^2+L^2},\quad b=0,\quad
R(L)=\frac\pi{\sqrt{z^2+L^2}}>0,\quad
\phi'(L)=-\frac{4\rho zL}{(z^2+L^2)^2}<0.
\]

The leading coefficient in (11) is strictly negative. If \(u\ne v\), then

\[
b=\rho L\left[\frac1{v^2+L^2}-\frac1{u^2+L^2}\right]\ne0.
\]

The leading term in (11) is a nonzero sinusoid times \(T^{-1}e^{-aT}\). Taking a sequence of positive real \(T\) at its negative extrema gives strict negativity, and its positive extrema give positivity, because the relative error there is \(O(T^{-1})\). Scalar dimensions are continuous allowed labels, so no integer restriction on \(T\) interferes. Each ray has strict purity and eventually exceeds every finite gap. ∎

This proof is a nonlocal contour argument. It does not use a finite polynomial approximation to the multiplier.

## Gaussian filter

The proposed multiplier

\[
p_s(J)=(J^2-1)e^{-s(J^2-1)},\qquad s>0,
\tag{12}
\]

is nonnegative on odd integers and annihilates \(J=\pm1\). It satisfies (2) for every \(s>0\), so the theorem excludes its full-period implementation at every positive temperature pair, independently of the transformed-vacuum sign. Any nonzero finite projector with weights \(p(J)\ge0\) on finitely many odd spins other than \(\pm1\) also satisfies (2), including selection of a single absolute spin.

There is a useful check that the endpoint defect is not removed by folding the odd angular series to its shorter interval. Put \(L=\pi/2\) and

\[
\widetilde f_s(\theta)=\frac2\pi
\sum_{n\ge3,\ n\text{ odd}}(n^2-1)e^{-s(n^2-1)}\cos(n\theta).
\tag{13}
\]

Orthogonality on \([-L,L]\) shows that (13) has the same multiplier (12) on every odd spin. Its endpoints now vanish. Nevertheless,

\[
\widetilde f_s'(L)
=\frac2\pi\frac d{ds}\prod_{k=1}^{\infty}(1-e^{-8sk})^3
=\frac{48}\pi\prod_{k=1}^{\infty}(1-e^{-8sk})^3
\sum_{k=1}^{\infty}\frac{k}{e^{8sk}-1}>0.
\tag{14}
\]

To verify (14), differentiate the absolutely convergent odd Fourier series and use

\[
\sum_{k=0}^{\infty}(-1)^k(2k+1)e^{-s(2k+1)^2}
=e^{-s}\prod_{k=1}^{\infty}(1-e^{-8sk})^3.
\]

This is the theta Fourier series combined with the first derivative product at zero; see [DLMF 20.2.1](https://dlmf.nist.gov/20.2.E1) and [DLMF 20.4.2](https://dlmf.nist.gov/20.4.E2). Differentiation is valid locally uniformly for \(s>0\).

Using (5)–(7) on \([-L,L]\) with \(\widetilde f_s\), the first nonzero endpoint term gives instead

\[
\widetilde{\mathcal A}_s(T,T)
=-\frac{\widetilde f_s'(L)}{T^2}
\Re\left[\frac{R(L)}{\phi'(L)^2}e^{-T\phi(L)}\right]
+O(T^{-3}e^{-aT}).
\tag{15}
\]

At symmetric temperatures the coefficient is strictly negative; at asymmetric temperatures it oscillates with nonzero frequency exactly as above. Thus the half-period Gaussian implementation also fails all-primary positivity for every \(s,u,v>0\).

## Scope

The representation and obstruction are exact for the specified compact contour kernels. A physical odd-spin multiplier does not uniquely determine its action on each separate crossed summand. For example, adding an angular density with every odd Fourier coefficient zero leaves (4) unchanged but can alter both the crossed primary kernel and the vacuum functional in (7); its difference is an additional valid modular identity. Moving the integration interval or mixing temperature pairs likewise creates different kernels. The theorem therefore does not exclude every conceivable realization of a heat multiplier, signed or infinite temperature mixtures, or noncompact contours with separately established convergence.

The results isolate a concrete design constraint: Gaussian suppression of large physical spin does not by itself suppress the scalar crossed tail. A successful modification must cancel or change the slow contour-endpoint contribution, while preserving physical positivity and proving absolute swapping. The exact compact formula (5) supplies a starting point for testing such modifications.

## Verification

This secondary analytic derivation has not received independent review. The companion verifier and the independent review concern the positive compact filter in [the main report](REPORT.md), not the additional obstruction statements in this note.
