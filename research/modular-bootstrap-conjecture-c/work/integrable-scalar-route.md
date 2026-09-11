# Ordinarily integrable scalar annihilator

Date: 11 September 2026. Scope: the complete torus class in the [authoritative statement](../input/statement.md). This note extends the [smooth scalar converse](hardy-scalar-route.md) to measurable weights with ordinary absolute action. Pointwise envelopes, derivative bounds and a chosen theta representation are no longer hypotheses.

## Result

Let \(Z\) be any admissible spectrum at fixed \(c\geq7\), and let \(F_0(y)\) be the scalar Fourier coefficient of \(F=\sqrt y\,|\eta|^2Z\). There is no measurable weight \(\psi\), nonzero modulo null sets, such that both

\[
\int_0^\infty |\psi(y)|F_0(y)\frac{dy}{y^2}<\infty
\tag{1}
\]

and exact annihilation of every scalar Eisenstein mode hold. Equivalently, it cannot annihilate every smooth compact spectral Eisenstein packet. Constant annihilation follows automatically.

The hypothesis is absolute action on the full physical scalar function. Absolute action on the vacuum alone is weaker and is not enough for the argument. The conclusion concerns universal packet cancellation; it does not identify physical remainders with all packets, exclude inequalities on physical overlaps, or settle Conjecture C.

Here is the analytic theorem used. For fixed \(A,B>0\), define

\[
\begin{aligned}
M_+&=\int_1^\infty|\psi(y)|y^{-3/2}e^{Ay}\,dy,\\
M_-&=\int_0^1|\psi(y)|y^{-1}e^{B/y}\,dy.
\end{aligned}
\tag{2}
\]

Let \(M_++M_-<\infty\), and set

\[
W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy,\qquad
\zeta^*(z)=\pi^{-z/2}\Gamma(z/2)\zeta(z),\qquad
\varphi(s)=\frac{\zeta^*(2s-1)}{\zeta^*(2s)}.
\tag{3}
\]

Suppose

\[
W(s)+\varphi(s)W(1-s)=0,\qquad
s=\tfrac12+it,
\tag{4}
\]

with removable points understood by continuation. Then

\[
\boxed{A\geq\pi\quad\Longrightarrow\quad\psi=0
\text{ almost everywhere}.}
\tag{5}
\]

The value of \(B\) may be any positive number. The polynomial powers in the weighted integrals (2) matter at \(A=\pi\). This theorem does not say that an exponential envelope with rate exactly \(\pi\) is impossible: the explicit theta annihilator has such envelopes, but fails (2) at that rate.

## Entire Mellin transform from integral bounds

Every polynomial moment of \(|\psi|\) is finite by (2), including moments containing any fixed power of \(|\log y|\). Dominated differentiation therefore makes \(W\) entire. For \(\sigma\in\mathbb R\),

\[
|W(\sigma+it)|
\leq
M_+\sup_{y\geq1}y^{\sigma-1/2}e^{-Ay}
+M_-\sup_{v\geq1}v^{1-\sigma}e^{-Bv}.
\tag{6}
\]

For \(p>0\), the unrestricted maximum of \(x^pe^{-Ax}\) occurs at \(x=p/A\); the restriction \(x\geq1\) adds only the boundary case. It follows that

\[
\log\max_{|s|\leq R}(1+|W(s)|)
=O(R\log(2+R)).
\tag{7}
\]

In particular, its entire order is at most one. This estimate uses integral bounds directly; it makes no inference about pointwise values of \(\psi\).

Equation (4) extends meromorphically to the plane after clearing its scattering factors. At \(s=1\), the simple pole of \(\varphi(s)\) forces \(W(0)=0\). The packet equivalence follows by Fubini against compact spectral support: the mode kernels there have an absolute majorant \(C\sqrt y\), and \(\int|\psi|y^{-3/2}dy<\infty\). Scattering symmetry then gives the same mode-to-packet argument as in the [compact-height proof](scalar-functional-route.md#compact-height-functional).

## An integrable radial Möbius transform

Define for almost every \(r>0\)

\[
g(r)=r^{-3}\sum_{n\geq1}\frac{\mu(n)}n\psi(n^2r^2).
\tag{8}
\]

The sum is absolutely convergent almost everywhere. Indeed, for every real \(\sigma>3\), Tonelli and \(y=n^2r^2\) give

\[
\begin{aligned}
\int_0^\infty r^{\sigma-1}
\left[r^{-3}\sum_{n\geq1}\frac{|\mu(n)|}{n}
|\psi(n^2r^2)|\right]dr
&\leq
\frac{\zeta(\sigma-2)}2
\int_0^\infty|\psi(y)|y^{(\sigma-5)/2}\,dy\\
&<\infty.
\end{aligned}
\tag{9}
\]

Changing the representative of \(\psi\) on a null set changes (8) only on a countable union of null sets. Regard \(g(x)=g(|x|)\) as a function on \(\mathbb R^4\), whose radial volume measure is \(2\pi^2r^3dr\). The case \(\sigma=4\) in (9) proves \(g\in L^1(\mathbb R^4)\).

Its radial Mellin transform, in the absolute-convergence region \(\Re u>3\), is

\[
G(u)=\int_0^\infty g(r)r^{u-1}\,dr
=\frac{W((u-1)/2)}{2\zeta(u-2)}.
\tag{10}
\]

The Möbius Dirichlet series here is absolutely convergent. On each fixed vertical line in this region, \(G\) is bounded. No rapid decay or differentiability is assumed.

## Continuation and Fourier symmetry

The cancellation of denominator zeros in (10) is algebraic and does not use smoothness. If \(\rho\) is a nontrivial zeta zero, then \(\varphi(s)\) has a zero of the same multiplicity at \(s=(1+\rho)/2\); its denominator there is \(\zeta^*(1+\rho)\ne0\). Equation (4) forces the corresponding zero of \(W\). All nontrivial denominator zeros of (10) are therefore canceled. The trivial zeros occur at \(u=0,-2,\ldots\), and the pole of zeta at \(u=3\) is harmless. Thus \(G\) extends holomorphically to \(\Re u>0\).

Put

\[
H(s)=\frac{W(s)}{\zeta^*(2s-1)}.
\tag{11}
\]

The same multiplicities make \(H\) entire; the poles of completed zeta give zeros of \(H\). The entire function \(\Xi(z)=z(z-1)\zeta^*(z)/2\) has order one. Writing

\[
H(s)=\frac{(2s-1)(2s-2)W(s)}{2\Xi(2s-1)}
\]

and canceling its denominator zeros in the genus-one Hadamard products shows that \(H\) has order at most one. This is the quotient argument in the [smooth converse](hardy-scalar-route.md#analytic-continuation-supplied-by-exact-cancellation), now justified by (7) in place of derivative envelopes. Consequently

\[
G(u)=\frac12\pi^{-(u-2)/2}
\Gamma((u-2)/2)H((u-1)/2)
\tag{12}
\]

has, on every fixed vertical strip in \(\Re u>0\), a bound of the form \(\exp(C(1+|\Im u|)^{3/2})\). Its apparent pole at \(u=2\) is removable.

The completed-zeta functional equation gives \(H(1-s)=-H(s)\). The normalized radial Mellin symmetry is therefore

\[
G(u)=
\pi^{2-u}\frac{\Gamma(u/2)}{\Gamma(2-u/2)}G(4-u),
\qquad 0<\Re u<4.
\tag{13}
\]

Use the Fourier convention

\[
\widehat g(\xi)=\int_{\mathbb R^4}g(x)e^{-2\pi i x\cdot\xi}\,dx.
\]

The radial formula is

\[
\widehat g(r)=\frac{2\pi}{r}
\int_0^\infty g(t)t^2J_1(2\pi rt)\,dt.
\tag{14}
\]

For \(0<\sigma<1\), Fourier-Mellin Fubini is absolute: the Bessel integral \(\int_0^\infty v^{\sigma-2}|J_1(v)|\,dv\) is finite, and the remaining radial moment is \(\int|g(t)|t^{3-\sigma}dt<\infty\) by (9). The ordinary Bessel Mellin identity then gives

\[
\mathcal M\widehat g(u)=
\pi^{2-u}\frac{\Gamma(u/2)}{\Gamma(2-u/2)}G(4-u)
=G(u),
\qquad 0<\Re u<1.
\tag{15}
\]

The normalization is the same as [DLMF 10.22.43](https://dlmf.nist.gov/10.22.E43). On \(\Re u=1/2\), the reflected transform lies on \(\Re(4-u)=7/2\), where it is bounded. The gamma quotient is \(O((1+|\Im u|)^{-3/2})\). Thus \(G\) is integrable on the line \(\Re u=1/2\).

## Damped Mellin inversion without derivative bounds

For each \(\delta>0\), the factor \(e^{\delta u^2}\) permits a contour shift between \(\sigma_+=7/2\) and \(\sigma_-=1/2\). On the horizontal sides at imaginary height \(T\), the product is bounded by a constant times \(\exp(-\delta T^2+O(|T|^{3/2}))\), which tends to zero. There are no enclosed poles.

To remove the damping, write \(x=\log r\) and

\[
h(x)=e^{\sigma_+x}g(e^x)\in L^1(\mathbb R),\qquad
K_\delta(x)=\frac{e^{-x^2/(4\delta)}}{\sqrt{4\pi\delta}}.
\]

The inverse on the right-hand line is exactly

\[
\frac1{2\pi i}\int_{\sigma_+-i\infty}^{\sigma_++i\infty}
G(u)e^{\delta u^2}r^{-u}\,du
=
e^{-\sigma_+x+\delta\sigma_+^2}
(K_\delta*h)(x-2\delta\sigma_+).
\tag{16}
\]

Gaussian convolution and the translation by \(2\delta\sigma_+\) converge to \(h\) in \(L^1\). Hence (16) converges to \(g(e^x)\) locally in \(L^1(dx)\). One may also take an almost-everywhere convergent subsequence.

On the left-hand line, the just-proved integrability of \(G\) permits dominated convergence as \(\delta\downarrow0\). Equation (15) and ordinary Mellin inversion identify the limit with \(\widehat g(r)\), locally uniformly for \(r>0\). Both boundary inverses agree before this limit, so

\[
\boxed{g=\widehat g\quad\text{almost everywhere on }\mathbb R^4.}
\tag{17}
\]

The continuous Fourier transform supplies a representative through the origin. In particular, \(g\) is bounded and \(g\in L^2\), because it was already in \(L^1\). No distribution at the origin or derivative hypothesis is introduced.

## Critical uncertainty bound

Assume \(A\geq\pi\). The weight in (2) transfers through the Möbius sum with precisely the polynomial loss needed at the critical Gaussian rate:

\[
I_g=\int_{\mathbb R^4}
\frac{|g(x)|e^{\pi|x|^2}}{1+|x|^2}\,dx<\infty.
\tag{18}
\]

Indeed, Tonelli gives

\[
I_g\leq\pi^2\sum_{n\geq1}\frac1{n^2}
\int_0^\infty
|\psi(y)|y^{-1/2}
\frac{e^{\pi y/n^2}}{1+y/n^2}\,dy.
\tag{19}
\]

For \(y\geq1\), the ratio to the \(M_+\) integrand is

\[
\frac{y\,e^{-(A-\pi/n^2)y}}{1+y/n^2}.
\]

For \(n=1\) this is at most one. For \(n\geq2\), it is bounded uniformly by \(y e^{-3\pi y/4}\). For \(0<y<1\), comparison with the \(M_-\) integrand gives a uniformly bounded ratio \(y^{1/2}e^{\pi y/n^2-B/y}/(1+y/n^2)\). Summing \(n^{-2}\) proves (18).

By (17), the same bound holds for \(\widehat g\). For \(r=|x|\), \(s=|\xi|\),

\[
2|x\cdot\xi|\leq r^2+s^2,\qquad
(1+r+s)^4\geq(1+r^2)(1+s^2).
\]

Consequently

\[
\iint_{\mathbb R^4\times\mathbb R^4}
\frac{|g(x)|\,|\widehat g(\xi)|e^{2\pi|x\cdot\xi|}}
{(1+|x|+|\xi|)^4}\,dx\,d\xi
\leq I_g^2<\infty.
\tag{20}
\]

[Bonami–Demange–Jaming, arXiv:math/0102111v1, 14 February 2001, Theorem 1.1, printed page 2](https://arxiv.org/pdf/math/0102111v1) proves that an \(L^2(\mathbb R^d)\) function with this weighted Fourier product integral is zero when the denominator power \(N\) satisfies \(N\leq d\). Its Fourier convention is exactly the one above. Here \(N=d=4\), so \(g=0\). Equation (10) then gives \(W=0\), and Mellin uniqueness gives \(\psi=0\) almost everywhere. This proves (5), including the equality case.

## Application to the full torus scalar function

Put \(a=(c-1)/12\). The fixed-\(c\) calculation in [scalar cusp control](scalar-cusp-route.md) proves

\[
\begin{aligned}
F_0(y)&\sim \sqrt y\,e^{2\pi ay},
&&y\to\infty,\\
F_0(y)&\sim \frac{y}{\sqrt{2a}}e^{2\pi a/y},
&&y\downarrow0.
\end{aligned}
\tag{21}
\]

The first asymptotic uses the isolated vacuum; the second uses the dominant modular \(S\) arc and a strict exponential bound on every other arc. Both are at fixed \(c\) and fixed spectrum, without parity or a positive uniform twist gap.

The scalar coefficient \(F_0\) is positive and continuous. Thus (1) is equivalent to (2) with \(A=B=2\pi a\), including local integrability on compact height intervals. When \(c\geq7\), one has \(A\geq\pi\), and (5) proves the stated ordinary-action obstruction.

For \(1<c<7\), the [explicit theta weight](theta-functional-route.md) is nonzero, obeys exact cancellation, and satisfies (2) with \(A=B=2\pi a<\pi\). Thus \(c=7\) is the precise transition for this class of measurable exact annihilators with absolute full-scalar action.

This does not justify splitting a conditionally convergent or analytically continued formula. It does not exclude distributions that are not represented by measurable height weights, or functionals based on a physical inequality rather than cancellation of every packet. The [bounded scalar gap functional](growing-scalar-route.md) is outside the exact-annihilation premise. No conclusion that the torus spectrum class is empty, and no proof of C, follows.

## Verification

The lead derived the weighted Möbius estimates and damped inversion. An independent reviewer checked the measurable representative, absolute Mellin and Bessel domains, quotient growth, contour damping, approximate identity and equality through the origin. The scalar cusp asymptotic and weighted-action equivalence received a separate derivation and review.

The critical uncertainty theorem was inspected in its primary PDF by the lead and source investigator. Two independent checks verified \(L^2\) membership, the product majorant and the exact \(N=d=4\) application. The direct theorem avoids an unnecessary Gaussian smoothing and polynomial-Hardy argument. The result is a restriction on ordinary exact scalar elimination, with the full Conjecture C objective still unresolved.
