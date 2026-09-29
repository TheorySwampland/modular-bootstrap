# Joint Gram bound for two fixed output spins

Date: 2026-09-23. For output spins \(j=1,2\) and positive orders \(1\le n\le N=\lfloor a^{1/3}\rfloor\), the actual full-spin coefficient Gram matrix has an eventual lower bound \(e^{-O(a)}I\). Ordinary matching through \(L=\lfloor\eta a\rfloor\), with fixed \(\eta>0\), therefore approximates the normalized joint span with error \(e^{-\eta a\log a+O(a)}\).

The proof includes the joint determinant, every physical coefficient scale, and a complex-tail-to-real-Hilbert estimate. It does not combine the two individual Gram bounds. More generally it works when \(N^2\log(N+2)=o(a\log a)\). It does not establish linear growth \(N\sim\alpha a\), include order zero or spin-odd combinations, or identify the controlled span with the full near-null spectrum.

## Actual coefficient and parity

Use \(C=a/4\), \(a\ge5\), the canonical shaped Hilbert space \(\mathcal H_C\), and

\[
a_{j,n}(E,J)=[e^n]Q_{jJ}(e,E)
\]

from [constrained frame transfer](../output/constrained-frame-transfer.md). Let \(G_{a,N}\) be the full Hilbert Gram of the \(2N\) columns

\[
\mathcal V_N=\{a_{j,n}:j=1,2,\ 1\le n\le N\}.
\tag{1}
\]

All scalar-input traces below use the physical energy E, not the rescaled variable \(E/C\). The fixed interval \(0<E<1\) is contained in the scalar row of \(\mathcal H_C\). Restricting to it gives a lower bound for the full Hilbert norm without discarding any factor in a column normalization.

Write

\[
A_m(j)=\frac{\sigma_{-2m}(j)}{\zeta(2m+1)},\qquad
c_m=\frac{2(-8\pi^2)^mA_m(1)}{(2m)!},\qquad m\ge1.
\]

The exact scalar expansion in [fixed spin Gram](../output/fixed-spin-gram.md), equation (5), and \(A_m(2)=(1+2^{-2m})A_m(1)\) give

\[
[E^m]a_{1,n}(E,0)=c_m\beta_{m,n},
\qquad
[E^m]a_{2,n}(E,0)
=c_m\,2^{1-n}f(m^2)\beta_{m,n},
\]
\[
\beta_{m,n}=[x^n]T_m(x),\qquad
f(X)=\cosh((\log2)\sqrt X).
\tag{2}
\]

Equivalently the complete scalar traces obey the exact Hecke dilation

\[
a_{2,n}(E,0)=2^{-n}\left[a_{1,n}(2E,0)+a_{1,n}(E/2,0)\right].
\tag{3}
\]

The continued central term is absent on scalar input and also absent from the positive output orders under consideration.

The Chebyshev differential equation implies

\[
T_m^{(n+2)}(0)=-(m^2-n^2)T_m^{(n)}(0).
\tag{4}
\]

Consequently \(\beta_{m,n}=0\) for opposite parities. On odd m and positive odd n, remove the common row factor \(T_m'(0)=m\sin(m\pi/2)\). On even m and positive even n, remove the common row factor \(m^2T_m(0)\). The remaining polynomial columns, after the factors \(\pm1/n!\), are monic Newton polynomials in \(X=m^2\), of successive degrees starting at zero.

Put \(d_o=\lceil N/2\rceil\), \(d_e=\lfloor N/2\rfloor\), and select the \(2N\) jet orders

\[
\mathcal I_N=
\{1,3,\ldots,4d_o-1\}
\cup
\{2,4,\ldots,4d_e\}.
\tag{5}
\]

An empty even set is omitted. The largest selected order K is at most \(2N+1\), and

\[
\sum_{m\in\mathcal I_N}m\le4N^2.
\]

When N is even, \(K=2N\); when N is odd, \(K=2N+1\). The first \(2N\) consecutive jets do not suffice in the odd case: the odd block has one fewer row than column.

## Positive joint determinant

After the nonzero factors in (2)–(4) and the monic Newton basis change, each parity block is the evaluation matrix

\[
\mathcal E_d(X_1,\ldots,X_{2d})
=\left[X_i^k\ \middle|\ f(X_i)X_i^k\right]_
{\substack{1\le i\le2d\\0\le k\le d-1}},
\qquad 0<X_1<\cdots<X_{2d},
\tag{6}
\]

with nodes \(X_i=m_i^2\) of that parity. The empty-block determinant is one.

The primary product formula [DLMF 4.36.2](https://dlmf.nist.gov/4.36.E2), version 1.2.8 of 2026-09-15, gives

\[
f(X)=\prod_{\ell\ge0}(1+t_\ell X),\qquad
t_\ell=\frac{4(\log2)^2}{\pi^2(2\ell+1)^2}>0.
\tag{7}
\]

Here f is entire in X; the square root in its notation produces no branch. The coefficient Toeplitz matrix of each factor is a lower bidiagonal matrix \(I+t_\ell S\), whose minors are nonnegative. Finite products preserve this property by Cauchy–Binet. Coefficientwise limits therefore give a totally nonnegative Toeplitz coefficient matrix for f.

In the full coefficient matrix of the columns (6), any nonzero maximal minor must contain rows \(0,\ldots,d-1\) from the polynomial block. Expanding that identity block leaves a Toeplitz minor of f, hence a nonnegative number. The minor of the first \(2d\) coefficient rows is strictly positive: retain the first d factors of (7). On rows \(d,\ldots,2d-1\) and columns \(0,\ldots,d-1\), their coefficient matrix is upper triangular with diagonal \(\prod_{\ell<d}t_\ell\). The remaining factors contribute a nonnegative Cauchy–Binet sum containing this same term.

Generalized Vandermonde minors at positive increasing nodes are positive. Thus evaluation Cauchy–Binet gives the quantitative lower bound

\[
\boxed{
\det\mathcal E_d(X_1,\ldots,X_{2d})
\ge
\prod_{u<v}(X_v-X_u)
\left(\prod_{\ell=0}^{d-1}t_\ell\right)^d>0.
}
\tag{8}
\]

One may apply this argument first to a finite product in (7), then pass to the limit on the finite node set. No unproved interchange of infinite determinants is needed.

## Raw physical jet bound

Let D be the square matrix of the physical coefficients \([E^m]a_{j,n}(E,0)\), with \(m\in\mathcal I_N\) and columns (1). Stripping the factors above gives exactly, in absolute value,

\[
|\det D|=
\left(\prod_{m\in\mathcal I_N}|c_m r_m|\right)
2^{-N(N-1)/2}
\left(\prod_{n=1}^N(n!)^{-2}\right)
\det\mathcal E_{d_o}\det\mathcal E_{d_e},
\tag{9}
\]

where \(|r_m|=m\) on odd rows and \(m^2\) on even rows. The Newton-to-monomial basis changes have determinant one. In particular every physical factorial and arithmetic scale is retained.

For an explicit coarse bound, \(A_m(1)=1/\zeta(2m+1)>1/2\) implies

\[
|c_m|\ge\frac1{(2m)!}.
\]

Since \(2m\le6N\) and \(\sum m\le4N^2\), the row-factor product is at least \((6N)^{-8N^2}\). The spin-column factor is at least \(2^{-N^2}\), and the factorial-column product is at least \(N^{-2N^2}\). The inequalities \(\log2>2/3\), \(\pi^2<10\), and \(\ell<N\) give

\[
t_\ell\ge(24N^2)^{-1}.
\]

The integer-node Vandermonde in (8) is at least one, and \(d_o^2+d_e^2\le N^2\). Thus

\[
|\det D|\ge
(6N)^{-8N^2}\,2^{-N^2}\,
N^{-2N^2}(24N^2)^{-N^2}
\ge(N+2)^{-23N^2}.
\tag{10}
\]

For the last inequality use \(6N\le(N+2)^2\), \(2,N\le N+2\), and \(24N^2\le(N+2)^4\).

There is also a simple entry bound. The Chebyshev recurrence gives coefficient absolute sum at most \(3^m\). Further, \(|c_m|\le2\cdot80^m\), and the spin-two multiplier \(2^{1-n}\cosh(m\log2)\) is at most \(2^m\) for \(n\ge1\). Therefore, using \(m\le2N+1\le3N\),

\[
\|D\|_2\le4N\cdot480^{3N}\le(N+2)^{20N}.
\]

For example \(480<3^6\) and \(4N\le3^{2N}\) imply the final comparison. The determinant and norm bounds now yield

\[
\boxed{
\sigma_{\min}(D)
\ge s_N:=(N+2)^{-64N^2}.
}
\tag{11}
\]

Indeed division by \(\|D\|_2^{2N-1}\) already gives exponent \(-63N^2+20N\); (11) is a weaker uniform choice. The bound contains no a because these are raw physical jets on a fixed scalar interval, not columns normalized at energy C.

## Actual Hilbert lower bound

For a complex input disk \(|E|\le R\) on the scalar row and \(|e|\le1\), the exact cosine-product kernel and \(|S(j,0;q)|\le q\) give

\[
|Q_{j,0}(e,E)|
\le B(R):=24\pi^2\zeta(2)R
\exp(4\pi\sqrt{3R}),\qquad j=1,2.
\tag{12}
\]

This follows by bounding the two cosine arguments by \(2\pi\sqrt{3R}/q\), using \(|\cos z\cos w-1|\le(|z|^2+|w|^2)e^{|z|+|w|}/2\), and summing \(q^{-2}\). The scalar-input central term is zero. Cauchy's estimate on the output circle implies the same B(R) bound for every \(a_{j,n}(E,0)\), uniformly in n.

Let \(\|c\|_2=1\) in the \(2N\) coefficient coordinates, and set

\[
F(E)=\sum_{j=1}^2\sum_{n=1}^N c_{j,n}a_{j,n}(E,0).
\]

Take

\[
M=\lceil a\rceil,\qquad M\ge2N+1,\qquad
\varepsilon_{a,N}
=\frac{\sqrt{2N}\,B(a)\,a^{-M-1}}{1-a^{-1}}.
\tag{13}
\]

Taylor truncation on \(|E|=a\) gives a degree-M polynomial \(p_M\) with

\[
|F(E)-p_M(E)|\le\varepsilon_{a,N}E^{M+1}
\quad(0\le E\le1).
\tag{14}
\]

Every selected jet (5) is retained, so \(\|\operatorname{coeff}(p_M)\|_2\ge s_N\). The shifted-Legendre coefficient estimate proved in fixed spin Gram, equation (17), gives

\[
\|p_M\|_{L^2(0,1)}
\ge\frac{s_N}{(M+1)6^M}.
\]

The scalar origin in (14) is retained when integrating against \(dE/E\). Since this weighted norm dominates the ordinary \(L^2(0,1)\) norm, and the full Hilbert norm dominates its restriction to this scalar subinterval, one obtains the finite bound

\[
\boxed{
G_{a,N}\succeq
\left[
\max\!\left(
0,\,
\frac{s_N}{(M+1)6^M}
-\frac{\varepsilon_{a,N}}{\sqrt{2M+2}}
\right)
\right]^2 I.
}
\tag{15}
\]

This is the step from formal jets to the actual Hilbert Gram. It applies to every complex coefficient vector c; there is no positivity or sign restriction on its coefficients.

An explicit sufficient onset condition is

\[
\frac{\varepsilon_{a,N}}{\sqrt{2M+2}}
\le\frac{s_N}{2(M+1)6^M}.
\tag{16}
\]

When it holds,

\[
\boxed{
G_{a,N}\succeq
\frac{(N+2)^{-128N^2}}
{4(M+1)^2\,36^M}I.
}
\tag{17}
\]

No finite numerical onset is asserted. Equations (13) and (16) specify what must be checked at a chosen finite a.

## Growing normalized joint span

Suppose \(N=N(a)\ge1\) satisfies

\[
N^2\log(N+2)=o(a\log a).
\tag{18}
\]

Then \(2N+1\le M\) eventually. The logarithm of the left side of (16) is \(-a\log a+O(\sqrt a+\log a+\log N)\). The negative logarithm of its right side is \(O(a+N^2\log(N+2))=o(a\log a)\). Hence (16) holds for all sufficiently large a, and

\[
\lambda_{\min}(G_{a,N})
\ge\exp[-O(a+N^2\log(N+2))].
\tag{19}
\]

For \(N=\lfloor a^{1/3}\rfloor\), \(N^2\log(N+2)=o(a)\), so (19) is simply \(e^{-O(a)}\).

Let \(Q_{a,\eta}\) project onto the actually matched Hilbert span containing every ordinary input-row polynomial through \(L=\lfloor\eta a\rfloor\), with fixed \(\eta>0\). Scalar constants are omitted. The full-spin raw coefficient bound from constrained frame transfer, applied at this L, is uniform in both \(j=1,2\) and n:

\[
\|(I-Q_{a,\eta})a_{j,n}\|\le a^{-L}e^{O(a)}.
\]

For \(Q_{\mathcal V_N}\) the projection onto the actual joint span, the finite Gram inequality and (19) prove

\[
\boxed{
\|(I-Q_{a,\eta})Q_{\mathcal V_N}\|
\le
\exp\!\left[-\eta a\log a+
O(a+N^2\log(N+2))\right].
}
\tag{20}
\]

For \(N=\lfloor a^{1/3}\rfloor\), the final term is \(O(a)\). More generally (18) makes it \(o(a\log a)\), so (20) remains superexponentially small.

The same theorem holds for the columns \((a_{j,n}+a_{-j,n})/2\), \(j=1,2\): their scalar traces, joint jets and lower bound are identical, while the triangle inequality controls their full-spin approximation error.

## Scope and review

The result is for the stated positive-order two-spin family or its spin-even version. Adding order zero, other output spins, scalar-output columns or forward polynomial directions requires a new joint Gram argument. In particular, adding directions already matched exactly does not automatically preserve a normalized angle estimate.

The determinant estimate here is deliberately coarse. Condition (18) excludes \(N\sim\alpha a\), and no assertion for \(\alpha<\eta/2\) follows. Nor does (20) identify the joint family with the full low spectrum or bound the matched inverse on its whole complement.

An independent derivation and a full assembled read-only review verified the adapted jet set, physical determinant factorization, explicit exponent bounds, complex remainder, positive-part Hilbert bound, onset condition, both growth regimes, normalized angle and even symmetrization. The cited product and its version were checked against the primary source. Local checks verified the references, consecutive equation tags and paired display delimiters. The proof uses no matrix scan, quadrature or numerical inverse. The only external formula used is the explicitly cited cosh product.
