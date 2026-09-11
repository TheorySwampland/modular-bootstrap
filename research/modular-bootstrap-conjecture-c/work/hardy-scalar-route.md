# Smooth scalar annihilator and Fourier self-duality

Date: 11 September 2026. This note follows the exact noncompact construction in [the theta functional](theta-functional-route.md). It proves a converse under explicit smooth endpoint bounds: a scalar height weight annihilating the full Eisenstein packet space determines a radial Fourier-self-dual function on \(\mathbb R^4\). Hardy's uncertainty principle then prohibits a large-height exponential envelope faster than \(e^{-\pi y}\).

The result concerns exact universal annihilators in the stated regularity class. It does not identify physical torus remainders with all Eisenstein packets, or rule out every conditionally defined or absolutely convergent functional. It proves no instance of the large-\(c\) conclusion in Conjecture C.

## Hypothesis and conclusion

Write \(D=y\,d/dy\). Let \(\psi\in C^\infty(0,\infty)\). Assume there are fixed \(A,B>0\) such that for every integer \(j\geq0\), some \(C_j,N_j<\infty\) satisfy

\[
\begin{aligned}
|D^j\psi(y)|&\leq C_j y^{N_j}e^{-Ay},
&&y\geq1,\\
|D^j\psi(y)|&\leq C_j y^{-N_j}e^{-B/y},
&&0<y\leq1.
\end{aligned}
\tag{1}
\]

Increasing the constants or integer powers is harmless. The same positive \(A,B\) work for all derivatives. Complex-valued weights are allowed.

Define

\[
W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy,\qquad
\zeta^*(z)=\pi^{-z/2}\Gamma(z/2)\zeta(z),
\qquad
\varphi(s)=\frac{\zeta^*(2s-1)}{\zeta^*(2s)}.
\tag{2}
\]

The endpoint bounds make \(W\) entire. Suppose

\[
W(s)+\varphi(s)W(1-s)=0
\quad\text{for }s=\tfrac12+it.
\tag{3}
\]

At removable points the relation is interpreted by continuation. Equivalently, the height functional \(\int\psi(y)f(y)y^{-2}dy\) vanishes on the scalar parts of all smooth compact spectral Eisenstein packets. The equivalence and scattering convention are proved in [the integral-functional note](scalar-functional-route.md#compact-height-functional).

**Theorem.** Under (1)–(3), there is an \(L^1(\mathbb R^4)\) radial function \(g\), smooth away from the origin, such that

\[
\widehat g=g,\qquad
\widehat g(\xi)=\int_{\mathbb R^4}g(x)e^{-2\pi i x\cdot\xi}\,dx.
\tag{4}
\]

It is recovered explicitly from \(\psi\) by

\[
g(r)=r^{-3}\sum_{n=1}^\infty\frac{\mu(n)}n
\psi(n^2r^2),\qquad r>0,
\tag{5}
\]

where \(\mu\) is the number-theoretic Möbius function. In particular,

\[
\boxed{A>\pi\quad\Longrightarrow\quad \psi=0.}
\tag{6}
\]

Annihilation of the constant function follows automatically: at \(s=1\), the pole of \(\varphi(s)\) and the entire identity (3) force \(W(0)=0\). It need not be imposed as an extra hypothesis.

## Möbius transform and its initial domain

For each fixed \(r>0\), (5) and all its Euler derivatives converge normally. Large \(n\) are controlled by the large-height Gaussian in (1). For \(r\geq1\),

\[
|(r\partial_r)^j g(r)|
\leq C'_j(1+r)^{M_j}e^{-Ar^2}.
\tag{7}
\]

For \(0<r\leq1\), the same derivatives are \(O(r^{-3})\). To check uniformity of the sum, every derivative reduces to a linear combination of terms

\[
r^{-3}\sum_{n\geq1}\frac1n F(n^2r^2),
\]

where \(F\) has the two endpoint bounds in (1). The function \(q(x)=|F(x^2)|/x\) can be bounded by a smooth integrable function of bounded variation. Consequently \(r\sum_{n\geq1}q(nr)\) is uniformly bounded for \(0<r\leq1\). This proves the asserted \(O(r^{-3})\) estimate.

Since radial volume in four dimensions is \(2\pi^2r^3dr\), these estimates give \(g\in L^1(\mathbb R^4)\). No distribution supported at the origin has been introduced.

Its ordinary radial Mellin transform

\[
\mathcal M g(u)=\int_0^\infty g(r)r^{u-1}\,dr
\]

converges absolutely for \(\Re u>3\). Absolute Fubini in that region, followed by \(y=n^2r^2\), gives

\[
\boxed{
\mathcal M g(u)
=\frac{W((u-1)/2)}{2\zeta(u-2)}.
}
\tag{8}
\]

Indeed the coefficient sum is \(\sum\mu(n)n^{2-u}=1/\zeta(u-2)\), in its domain of absolute convergence. On each fixed line \(\Re u>3\), repeated integration by parts in \(\log r\) makes \(\mathcal M g(u)\) decrease faster than every inverse power of \(|\Im u|\).

## Analytic continuation supplied by exact cancellation

Equation (3) continues meromorphically to all \(s\). If \(\rho\) is a nontrivial zero of \(\zeta\), of multiplicity \(m\), set \(s_\rho=(1+\rho)/2\). At this point the numerator of \(\varphi\) has a zero of order \(m\), while its denominator is finite and nonzero:

\[
\zeta^*(2s_\rho)=\zeta^*(1+\rho)\ne0,
\qquad \Re(1+\rho)>1.
\]

Thus \(W\) has a zero of at least order \(m\) at \(s_\rho\). All nontrivial zeros in the denominator of (8) are canceled. Its trivial zeros occur only at \(u=0,-2,-4,\ldots\), while the pole of \(\zeta(u-2)\) at \(u=3\) becomes a zero or removable point of the quotient. Therefore (8) continues holomorphically throughout

\[
\Re u>0.
\tag{9}
\]

A growth bound is essential for the contour argument below. Set

\[
H(s)=\frac{W(s)}{\zeta^*(2s-1)}.
\tag{10}
\]

The just-proved zero multiplicities show that \(H\) is entire; the poles of \(\zeta^*\) give zeros of \(H\). Endpoint integration in (1) bounds \(W\) on \(|s|\leq R\) by \(\exp(O(R\log(2+R)))\), so its entire order is at most one.

The entire completed zeta function

\[
\Xi(z)=\tfrac12 z(z-1)\zeta^*(z)
\]

also has order one. In \(H(s)=(2s-1)(2s-2)W(s)/(2\Xi(2s-1))\), all denominator zeros cancel. Hadamard factorization of the numerator and denominator, using their genus-one canonical products, shows that the entire quotient \(H\) has order at most one. In particular, for every fixed \(\delta>0\),

\[
|H(s)|\leq \exp\!\bigl(C_\delta(1+|s|)^{1+\delta}\bigr).
\tag{11}
\]

This is a finite-order conclusion, not an unsupported boundedness assertion about an arbitrary entire function. From (8) and (10),

\[
\mathcal M g(u)
=\frac12\,\pi^{-(u-2)/2}
\Gamma((u-2)/2)\,H((u-1)/2).
\tag{12}
\]

Stirling's estimate therefore gives subquadratic exponential growth on every fixed vertical strip as \(|\Im u|\to\infty\), for example \(\exp(O(|\Im u|^{3/2}))\). The apparent gamma pole at \(u=2\) is removable by (9).

The functional equation of completed zeta changes (3) into

\[
H(s)+H(1-s)=0.
\]

Define

\[
Q(u)=\frac{2\pi^{u/2}}{\Gamma(u/2)}\,\mathcal M g(u).
\]

Equation (12) gives

\[
H((u-1)/2)=\frac{u-2}{2\pi}Q(u),
\qquad
\boxed{Q(u)=Q(4-u).}
\tag{13}
\]

The relation extends through \(u=2\). This is the normalized Mellin symmetry of the four-dimensional radial Fourier transform.

## An absolutely convergent Fourier calculation

Because \(g\in L^1(\mathbb R^4)\), its Fourier transform is bounded and continuous. Angular integration gives, for \(r>0\),

\[
\widehat g(r)=\frac{2\pi}{r}\int_0^\infty
g(t)t^2J_1(2\pi rt)\,dt.
\tag{14}
\]

For \(0<\sigma<1\), the absolute double integral needed to Mellin transform (14) is finite. Near zero \(J_1(v)=O(v)\), and at infinity \(J_1(v)=O(v^{-1/2})\), so

\[
\int_0^\infty v^{\sigma-2}|J_1(v)|\,dv<\infty
\quad(0<\sigma<3/2).
\]

The remaining radial integral is \(\int_0^\infty |g(t)|t^{3-\sigma}dt\). It is finite at zero because \(g(t)=O(t^{-3})\), and finite at infinity by (7). Hence Fubini is absolute for \(0<\Re u<1\), and also proves existence of the ordinary Mellin transform of \(\widehat g\) in that strip.

The Bessel Mellin identity, [DLMF equation 10.22.43](https://dlmf.nist.gov/10.22.E43), then gives

\[
\begin{aligned}
\mathcal M\widehat g(u)
&=\pi^{2-u}
\frac{\Gamma(u/2)}{\Gamma(2-u/2)}
\mathcal M g(4-u)\\
&=\mathcal M g(u),
\qquad 0<\Re u<1.
\end{aligned}
\tag{15}
\]

The first equality uses \(\mathcal M g(4-u)\) in its original absolute-convergence domain. The second uses (13) and refers to the continuation of (8). No inverse transform of an exponentially growing counting measure is involved.

On \(\Re u=1/2\), the right side of (15) decreases faster than every inverse power of \(|\Im u|\): the reflected Mellin transform lies on \(\Re(4-u)=7/2\), and the gamma ratio grows only polynomially there. The original transform has the same rapid decrease on \(\Re u=7/2\).

## Justified contour shift

Here the finite-order bound closes a possible converse-theorem gap. On the strip \(1/2\leq\Re u\leq7/2\), multiply \(u^N\mathcal M g(u)\) by \(e^{\delta u^2}\), for fixed \(N\geq0\), \(\delta>0\). The two vertical boundaries are bounded by their rapid decrease. On the horizontal sides at imaginary height \(\pm T\), the factor \(e^{-\delta T^2}\) dominates the subquadratic bound following (12).

The maximum principle on these rectangles, followed by \(T\to\infty\), bounds the product throughout the strip. Letting \(\delta\downarrow0\) at each fixed point gives a bound for \(u^N\mathcal M g(u)\) uniform on the strip. Since \(N\) was arbitrary,

\[
\mathcal M g(\sigma+it)
=O_N((1+|t|)^{-N}),
\qquad 1/2\leq\sigma\leq7/2.
\tag{16}
\]

There are no poles in this strip. The Mellin inversion contour can therefore be moved from \(\Re u=7/2\), where it reconstructs the original \(g\), to \(\Re u=1/2\), where (15) reconstructs \(\widehat g\). This proves \(g(r)=\widehat g(r)\) for \(r>0\). Both are ordinary functions, and equality away from a single point is equality as \(L^1(\mathbb R^4)\) functions. No origin delta or other residual distribution can be hidden in this conclusion.

## Hardy obstruction and its scope

If \(A>\pi\), choose \(\pi<A'<A\). Polynomial factors in (7) are absorbed into \(e^{-(A-A')r^2}\). Equation (4) and continuity at the origin then give global bounds

\[
|g(x)|+|\widehat g(x)|
\leq C e^{-A'|x|^2}.
\]

For the Fourier convention in (4), Hardy's uncertainty principle forces zero when the product of the two Gaussian coefficients exceeds \(\pi^2\). Here that product is \(A'^2>\pi^2\), so \(g=0\). Equation (8) gives \(W=0\) on a half-plane and hence everywhere; ordinary Mellin uniqueness then gives \(\psi=0\).

The Gaussian normalization can be checked against [Cowling–Escauriaza–Kenig–Ponce–Vega, Theorem 2, author copy](https://web.math.ucsb.edu/~ponce/co-es-ke-po-ve.pdf), associated with [arXiv:1005.1543v1, 10 May 2010](https://arxiv.org/abs/1005.1543v1). That paper uses the equivalent \(e^{-i x\cdot\xi}\) convention; replacing \(\xi\) by \(2\pi\xi\) gives the threshold above. The theorem applies to complex functions as well, or separately to their real and imaginary parts in the present even radial setting.

The bound \(A\leq\pi\) is attained in this smooth class. The [explicit theta weight](theta-functional-route.md) has

\[
W(s)=\zeta^*(2s-1)s(s-1)(s-\tfrac12),
\]

and all its Euler derivatives have polynomial envelopes times \(e^{-\pi y}\) and \(e^{-\pi/y}\). It is nonzero and also has \(W(0)=0\).

For \(a=(c-1)/12\), strict endpoint envelopes \(A,B>2\pi a\) suffice for ordinary absolute pairing with the full Virasoro vacuum growth at the two ends. If \(c\geq7\), these include \(A>\pi\), so a nonzero exact annihilator satisfying (1) cannot have those envelopes. The strict margins matter at \(c=7\). The explicit theta example diverges there, but this note does not extend its endpoint-divergence statement to every conceivable weight at equality.

The hypotheses are stronger than finite absolute vacuum action. Integrability alone does not supply pointwise exponential envelopes or uniform bounds for every Euler derivative. The conclusion also does not cover conditional spectral summation, arbitrary complex contours, or functionals that use an inequality on physical overlap data instead of annihilating every Eisenstein packet. In particular, the bounded gap functionals in [scalar positivity](scalar-positivity-route.md) are outside the exact-cancellation premise.

## Verification and remaining question

The lead derived the Möbius transform and four-dimensional Mellin symmetry. A separate source investigator independently checked the absolute Fourier-Mellin calculation and supplied the damped-rectangle argument. A further independent reviewer checked zero multiplicities, the finite-order quotient, Fourier normalization, contour shift, origin behavior and the Hardy constant.

The research consequence is a restriction on one broad smooth class of exact scalar eliminators. A proof of C still needs additional information about physical scalar overlaps, a functional outside the hypotheses above, or a different route coupling the complete spin spectrum. The original conjecture remains unresolved.
