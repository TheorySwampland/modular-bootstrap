# Null-seed concentration

Date: 13 September 2026. Scope: scalar input seeds that vanish under the full integer-spin canonical Poincaré completion of the [low-band kernel](low-band-kernel.md#exact-null-seed-and-conditioning).

The fixed null seed in that note proves a Hilbert-space inverse lower bound of order a polynomial times \(e^{2\pi\sqrt{2b}}\). This note investigates whether choosing the null seed as a function of the cutoff can strengthen that conditioning estimate to \(e^{cb}\), using the same absolute omitted-tail estimate. It constructs an exact Laguerre family and proves that this mechanism cannot give such a strengthening when the Laguerre degree grows subexponentially in \(b\). The conclusion includes cutoff-dependent even differential corrections to the original Bose seed.

This is a restriction on the absolute-tail estimate. It does not lower-bound the actual residual after cancellations in the oscillatory output kernel, supply an inverse upper bound, or determine the inverse applied to the vacuum source in the [continuous reference construction](gapped-continuous-reference.md). It neither proves nor disproves Conjecture C.

The subsequent [fixed angular thermal theorem](low-band-kernel.md#fixed-angular-window-and-exponential-conditioning) proves exponential conditioning of both full Hilbert inverses, with lower logarithmic rate at least \(4\pi\) in the cutoff. Its null vectors have nonzero input spin components and lie outside the scalar Laguerre family treated here. Thus this note's restricted absolute-tail obstruction remains valid alongside that stronger full-spin construction.

The [linear-degree thermal source theorem](low-band-kernel.md#exponential-actual-source-amplification) likewise uses nonzero input-spin components: adjacent Laguerre functions form the shifted energy profile of a full-spin thermal null. Its positive exponential lower rates for actual inverse energy and ordinary inverse-vector squared norm do not alter the scalar-family estimate proved in this note.

## Arithmetic Hankel factorization

Set \(A=2\pi\sqrt2\), \(H_0=L^2((0,\infty),de/e)\), and \(\mathcal M f(s)=\int_0^\infty f(e)e^sde/e\). The scalar multiplier from the [Mellin identity](low-band-kernel.md#mellin-identity) factors exactly as

\[
m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)}
=-A^{-4s}\frac{\Gamma(1+2s)}{\Gamma(1-2s)}
\frac{\zeta(1+2s)}{\zeta(1-2s)}.
\tag{1}
\]

Write \(H\) for the self-adjoint unitary Mellin reflection with multiplier

\[
m_H(s)=-A^{-4s}\frac{\Gamma(1+2s)}{\Gamma(1-2s)}.
\]

Here reflection means \(\mathcal M(Hg)(s)=m_H(s)\mathcal Mg(-s)\), initially on the imaginary Mellin line. Its kernel on a dense smooth test domain is

\[
(Hg)(e)=-\frac A2\int_0^\infty(eE)^{1/4}J_1(2A(eE)^{1/4})g(E)\frac{dE}{E}.
\tag{2}
\]

To check the constant, substitute \(u=2At^{1/4}\) in its Mellin transform. The result is \(-(2A)^{-4s}\int_0^\infty u^{4s}J_1(u)du=m_H(s)\). Equivalently, under \(r=e^{1/4}\) and \(v(r)=2g(r^4)/r\), (2) becomes minus the unitary order-one Hankel transform with scale \(2A\):

\[
v\longmapsto-2A\int_0^\infty J_1(2Art)v(t)t\,dt.
\tag{3}
\]

Define the arithmetic dilation operator and its Möbius inverse by

\[
(\mathscr Dg)(e)=\sum_{n\ge1}\frac{g(n^2e)}n,
\qquad
(\mathscr D^{-1}f)(e)=\sum_{n\ge1}\frac{\mu(n)}n f(n^2e).
\tag{4}
\]

For \(\delta>0\), both series define bounded inverse operators on

\[
H_\delta=L^2((0,\infty),e^{2\delta}de/e),
\qquad
\|\mathscr D\|,\|\mathscr D^{-1}\|\le Z_\delta:=\zeta(1+2\delta).
\tag{5}
\]

Indeed dilation by \(n^2\) has norm \(n^{-2\delta}\), and the weighted coefficient sum is absolutely convergent. The inverse identity follows from the Möbius divisor identity in this operator-norm convergent product. The same bounds hold for the tail maps restricted to \(e>b\), because each dilation samples only larger energies. On Mellin lines in this half-plane, \(\mathscr D\) multiplies by \(\zeta(1+2s)\), so (1) is the exact conjugation of the Hankel reflection by these dilation factors wherever the Mellin identities apply. No boundedness of \(\mathscr D\) on unweighted \(H_0\) is asserted. These identities also do not conjugate the finite-band compressions: arithmetic dilation can move input energy above the cutoff into output energy below it.

## Exact Laguerre family

Let

\[
g_n(e)=\sqrt e\,e^{-A\sqrt e}L_n^1(2A\sqrt e),\qquad n\ge0.
\tag{6}
\]

Then

\[
Hg_n=-(-1)^ng_n,
\qquad
\langle g_m,g_n\rangle_{H_0}=\frac{n+1}{2A^2}\delta_{mn}.
\tag{7}
\]

The norm follows by \(x=2A\sqrt e\) and Laguerre orthogonality. The sign and scale follow directly from the generating function: the series \(\sum z^ng_n\) equals

\[
\frac{\sqrt e}{(1-z)^2}
\exp\left[-A\sqrt e\frac{1+z}{1-z}\right],
\]

and the Gaussian Bessel integral in (3) sends it to minus the same series with \(z\) replaced by \(-z\).

For any nonzero finite coefficient vector \(c_0,\ldots,c_N\), put

\[
g=\sum_{k=0}^Nc_kg_{2k},\qquad f=\mathscr Dg.
\tag{8}
\]

Then \(Hg=-g\). For the ordinary null-seed class used in the accepted proof, impose the two linear conditions

\[
\sum_{k=0}^Nc_k=0,
\qquad
\sum_{k=0}^N(2k+1)c_k=0.
\tag{9}
\]

The coefficients \((1,-2,1)\) on indices \(0,2,4\) give a nonzero example. To see the endpoint meaning, put \(p(x)=\sum c_kL_{2k}^1(x)\). Then

\[
f(e)=\sqrt e\sum_{n\ge1}e^{-An\sqrt e}p(2An\sqrt e).
\tag{10}
\]

The generating function gives \(\int_0^\infty e^{-x}L_{2k}^1(2x)dx=1\), and \(L_{2k}^1(0)=2k+1\). For \(r(x)=e^{-x}p(2x)\), Euler summation in (10) gives

\[
f(e)=\frac1A\int_0^\infty r(x)dx-\frac{\sqrt e}{2}r(0)+O(e).
\]

Thus (9) cancels the constant and square-root terms, and \(f(e)=O(e)\) at zero. At infinity, it is bounded by a polynomial times \(e^{-A\sqrt e}\), with constants and polynomial degree depending on the finite combination; the full arithmetic sum need not equal a single such expression.

If \(G=\mathcal Mg\), then \(m_H(s)G(-s)=-G(s)\). The first condition in (9) gives \(G(0)=0\); differentiating this relation at zero gives \(G'(0)=0\). The second condition removes the potential pole at \(s=-1/2\), so the same identity gives \(G(1/2)=0\). Hence \(F(s)=\zeta(1+2s)G(s)\) obeys

\[
m(s)F(-s)=-F(s),\qquad F(0)=F(1/2)=0.
\tag{11}
\]

The absolutely convergent Mellin argument and [ordinary incomplete-Eisenstein lift](low-band-kernel.md#full-spin-null-seed) apply to every such \(f\): the endpoint estimate, all absolute positive moments, and both vanishing Mellin moments required there have just been verified. In particular,

\[
\int_0^\infty Q_{j0}(e,E)f(E)\frac{dE}{E}=-\mathbf1_{j=0}f(e),\qquad e>|j|.
\tag{11a}
\]

These are exact full-spin null seeds, including when the finite degree and coefficients are selected as functions of the cutoff.

## Uniform concentration bound

[Philippe Jaming, *Nazarov’s uncertainty principles in higher dimension*, arXiv:math/0612367v1, 13 December 2006, the theorem on PDF page 2](https://arxiv.org/pdf/math/0612367v1), inspected 12 September 2026, bounds a Fourier function's total squared norm by its spatial and Fourier exterior squared norms times \(C\exp[C\min(|S||\Sigma|,|S|^{1/d}w(\Sigma),w(S)|\Sigma|^{1/d})]\). For equal balls in dimension four, the exponent is a constant times the squared radius.

The order-one Hankel transform is the radial Fourier transform in dimension four, after multiplying or dividing by the radius. In (3), rescaling the radius by \(\sqrt{A/\pi}\) gives the Fourier convention with phase \(2\pi x\cdot\xi\). The energy cutoff \(e=b\) is therefore a ball radius \(\sqrt{A/\pi}\,b^{1/4}\). For every \(Hg=-g\), Jaming's theorem gives

\[
\|\mathbf1_{(b,\infty)}g\|_{H_0}
\ge\epsilon_b\|g\|_{H_0},
\qquad \epsilon_b=c e^{-C\sqrt b},\quad b\ge1.
\tag{12}
\]

This bound is uniform over all anti-invariant functions; in particular it permits arbitrary cutoff-dependent degree or reciprocal rescaling. It is not a statement restricted to one fixed Gaussian.

For every fixed \(\delta>0\), (12) transfers to \(f=\mathscr Dg\) in the weighted norm without an unweighted boundedness assumption on \(\mathscr D\). In fact,

\[
\|g_{\le b}\|_{H_\delta}
\le b^\delta\|g\|_{H_0}
\le\epsilon_b^{-1}b^\delta\|g_{>b}\|_{H_0}
\le\epsilon_b^{-1}\|g_{>b}\|_{H_\delta}.
\]

Thus (5), including its tail version, implies

\[
\|f\|_{H_\delta}
\le C Z_\delta\epsilon_b^{-1}\|g_{>b}\|_{H_\delta}
\le C Z_\delta^2\epsilon_b^{-1}\|f_{>b}\|_{H_\delta}.
\]

Consequently,

\[
\boxed{\|f_{>b}\|_{H_\delta}\ge c_\delta e^{-C\sqrt b}\|f\|_{H_\delta}.}
\tag{13}
\]

This conclusion is uniform in all finite combinations (8), and more generally in the domain where \(g\in H_0\cap H_\delta\), \(Hg=-g\), and \(f=\mathscr Dg\).

For the ordinary null families satisfying (9), set \(\delta=1/4\). The multiplier \(m(-1/4+it)\) is bounded. At large \(|t|\), Euler summation at a truncation of order \(|t|\) gives \(\zeta(1/2+it)=O(|t|^{1/2})\). The functional equation and the absolutely convergent reciprocal Euler product at real part \(3/2\) give \(|\zeta(-1/2+it)|\ge c|t|\). The remaining compact interval has no denominator zero. Equation (11) and Mellin Plancherel therefore imply

\[
\|f\|_{H_{-1/4}}\le C\|f\|_{H_{1/4}},
\qquad
\|f\|_{H_0}^2\le\|f\|_{H_{-1/4}}\|f\|_{H_{1/4}}
\le C\|f\|_{H_{1/4}}^2.
\tag{14}
\]

So the right side of (13), with \(\delta=1/4\), also controls \(e^{-C\sqrt b}\|f\|_{H_0}\).

## The absolute tail budget for finite Laguerre degree

The [full-spin conditioning estimate](low-band-kernel.md#conditioning-bound) uses

\[
T_b(f)=\int_b^\infty E^{-1/2}|f(E)|dE.
\]

For the family (8), (9), its size cannot be \(e^{-cb}\) relative to the full norm when the degree grows subexponentially in \(b\). Here is a quantitative bound.

Use \(D_E=E\,d/dE\), distinguished from the arithmetic dilation operator. In the norm \(H_{1/4}\), the expression \(g(E)=\sqrt E e^{-A\sqrt E}p(2A\sqrt E)\) is a polynomial of degree at most \(2N\) with Laguerre weight \(x^2e^{-x}dx\), up to a fixed constant. Under this identification,

\[
D_Eg\longleftrightarrow
\left(\frac12-\frac x4\right)p(x)+\frac x2p'(x).
\]

The multiplication and derivative recurrences are

\[
\begin{aligned}
xL_n^2(x)&=(2n+3)L_n^2(x)-(n+1)L_{n+1}^2(x)-(n+2)L_{n-1}^2(x),\\
x(L_n^2)'(x)&=nL_n^2(x)-(n+2)L_{n-1}^2(x),
\end{aligned}
\]

where \(L_{-1}^2=0\). Their squared norms in the weight \(x^2e^{-x}dx\) are \((n+1)(n+2)\). In the orthonormal basis, both matrices have a bounded number of entries per row and column, of size \(O(N+1)\) on input degree at most \(2N\). Thus the displayed differential map has norm at most \(C(N+1)\), and

\[
\|D_Eg\|_{H_{1/4}}\le C(N+1)\|g\|_{H_{1/4}}.
\]

Arithmetic dilation commutes with \(D_E\), and both operators in (5) are bounded, so

\[
\|D_Ef\|_{H_{1/4}}
\le C(N+1)\|f\|_{H_{1/4}}.
\tag{15}
\]

Apply the one-dimensional Sobolev inequality in \(v=\log E\) to \(e^{v/4}f(e^v)\). Equation (15) gives

\[
\sup_{E>0}E^{1/4}|f(E)|
\le C\sqrt{N+1}\|f\|_{H_{1/4}}.
\tag{16}
\]

Since the squared weighted tail norm is at most this supremum times \(\int_b^\infty E^{-3/4}|f(E)|dE\), (13), (14), and \(E^{-1/2}\ge b^{1/4}E^{-3/4}\) on \(E>b\) yield

\[
\boxed{
T_b(f)\ge
c\,b^{1/4}(N+1)^{-1/2}e^{-C\sqrt b}\|f\|_{H_0}.
}
\tag{17}
\]

The constants are independent of the degree and coefficients. If \(v_b\) is the scalar truncation \(\mathbf1_{(0,b)}f\) in the full low-band space, then \(0<\|v_b\|\le\|f\|_{H_0}\), since \(f\ne0\) is real analytic on positive energy. The same lower bound therefore holds for \(T_b(f)/\|v_b\|\). This addresses the normalization used in the residual certificate \(\|(I+K_b)v_b\|\le CbT_b(f)\). Therefore a family with \(\log(N_b+1)=o(b)\) cannot satisfy \(T_b(f_b)/\|f_b\|_{H_0}\le e^{-cb}\) for a fixed \(c>0\) at all sufficiently large \(b\). The conclusion includes every polynomial or subexponential degree choice. It concerns the omitted-tail absolute moment used in the accepted upper estimate; a cancellation in \(\int_b^\infty Q_{j0}(e,E)f_b(E)dE/E\) can make the actual residual smaller, and is not excluded by (17).

For \(a=(c-1)/12\) and the proportional cutoff \(b=a/400\), the direct consequence is

\[
\frac{T_{a/400}(f_a)}{\|f_a\|_{H_0}}\ge\exp[-o(a)]
\qquad\text{whenever}\qquad \log(N_a+1)=o(a).
\tag{17a}
\]

Thus this null-seed family cannot certify a residual of size \(e^{-\gamma a}\), for fixed \(\gamma>0\), by making the accepted absolute omitted-tail bound exponentially small. This says nothing against a separate estimate exploiting cancellations in the actual residual.

## Explicit differential realization

The even differential products acting on the [original Bose seed](low-band-kernel.md#mellin-identity) have an exact beta-profile form. Define

\[
h(E)=\frac{A\sqrt E}{e^{A\sqrt E}-1},\qquad
P(s)=s^2(s^2-1/4),\qquad
f_{\rm base}=-\frac{P(D_E)h}{2\pi},\qquad
f_N=\prod_{k=1}^N\left(1-\frac{D_E^2}{k^2}\right)f_{\rm base}.
\]

Put

\[
R_N(D_E)=D_E\prod_{k=1}^N\left(1-\frac{D_E^2}{k^2}\right),
\qquad C_N=\frac{(2N+1)!}{(N!)^2}.
\]

Expansion in powers of \(t\) gives

\[
R_N(t\partial_t)\frac{t}{1+t}
=C_N\frac{t^{N+1}}{(1+t)^{2N+2}}.
\tag{18}
\]

Using

\[
\frac{A\sqrt E}{e^{A\sqrt E}-1}
=1-\frac A2\sqrt E+2\sum_{n\ge1}\frac{2E/n^2}{1+2E/n^2},
\]

the constant term is killed by \(D_E\), and the square-root term by \(D_E^2-1/4\). Consequently, with \(t_n=2E/n^2\),

\[
f_N(E)=-\frac1\pi D_E(D_E^2-1/4)
\sum_{n\ge1}C_N\frac{t_n^{N+1}}{(1+t_n)^{2N+2}}.
\]

The positive profiles in this sum are centered at \(E=n^2/2\). The Mellin transform of \(f_N\) is that of \(f_{\rm base}\) multiplied by \(\prod_{k=1}^N(1-s^2/k^2)\), equivalently

\[
\mathcal M f_N(s)=2^{-s}\zeta(-2s)P(s)
\frac{\Gamma(N+1+s)\Gamma(N+1-s)}{\pi s(N!)^2}.
\tag{19}
\]

This is an exact implementation of cutoff-dependent differential null seeds, not a degree-asymptotic estimate. More explicitly, the Bose seed equals \(A\mathscr Dg_0\), and arithmetic dilation commutes with \(D_E\). The indicated even differential polynomial applied to \(g_0\) is \(\sqrt E e^{-A\sqrt E}\) times a polynomial in \(\sqrt E\) of degree at most \(2N+4\). Since \(HD_E=-D_EH\), it remains Hankel anti-invariant; its Laguerre expansion contains only even indices. The factors \(D_E^2\) and \(D_E^2-1/4\) impose the two conditions (9). Thus (17) applies to this differential family with the degree parameter replaced by \(N+2\).

## Scope and verification

The weighted tail estimate (13) is uniform over the stated arithmetic images of all Hankel anti-invariant functions. Its conversion to the absolute moment (17) uses the explicit finite Laguerre degree bound. Exponentially large degrees, or a proof that uses cancellations in the actual residual, are not excluded. None of these estimates establishes a pointwise sign for an exterior continuum or controls the response to the particular vacuum and spinning-pair source.

The arithmetic Hankel factorization, kernel normalization, Laguerre eigenvalues, two endpoint conditions, weighted dilation and tail estimates, Mellin comparison at real part \(\pm1/4\), finite-degree derivative bound, Sobolev conversion and differential realization were independently reconstructed and checked. The lead read and accepted the full derivation and directly inspected the stated Jaming version, its Fourier convention and its four-dimensional ball scaling. The proportional-cutoff implication was checked separately. A final independent reading accepted the complete durable note, including the explicit differential normalization and truncation-norm comparison. The scoped artifact check verified six relative links, five heading-anchor occurrences, balanced math delimiters and absence of trailing whitespace. No numerical cutoff, spectral truncation or conjectural zeta estimate is used.
