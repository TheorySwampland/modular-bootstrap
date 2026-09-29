# Growing Gram bound for one fixed output spin

Date: 2026-09-23. Fix one nonzero output spin j. For positive Taylor orders \(1\le n\le N=\lfloor\alpha a\rfloor\), the actual canonical coefficient vectors have a full-spin Gram lower bound \(a^{-2N}e^{-O(a)}I\). Consequently ordinary matching through \(L=\lfloor\eta a\rfloor\) approximates their normalized growing span at rate

\[
\exp\!\left[-(\eta-\alpha)a\log a+O(a)\right],
\qquad 0<\alpha<\eta.
\tag{1}
\]

This improves an absolute-column bound to a normalized subspace bound for this specified family. It also holds for its spin-even symmetrization. It does not cover the zero-order coefficient, unions of different positive output spins, their spin-odd combinations, or the full near-null spectral space. No new inverse-energy estimate is inferred.

## Family and exact dependency

Use \(C=a/4\), \(a\ge4\), the full shaped Hilbert space \(\mathcal H_C\), and the actual regular-kernel coefficients

\[
a_{j,n}(E,J)=[e^n]Q_{jJ}(e,E)
\tag{2}
\]

from [constrained frame transfer](constrained-frame-transfer.md), equations (12)–(17). Fix \(j\in\mathbb Z\setminus\{0\}\), \(0<\alpha<\eta\le1\), and put \(N=\lfloor\alpha a\rfloor\), \(L=\lfloor\eta a\rfloor\). Statements about the growing family start after \(N\ge1\) and \(C>|j|/2\). Let \(Q_{a,\eta}\) project onto a finite matched Hilbert space containing the ordinary polynomials through degree L on every input spin row, with the scalar constant omitted. Additional matched rows may be present.

The canonical continued central term is independent of output energy, so it contributes only to \(a_{j,0}\). It is absent throughout the positive-order family studied here. On scalar input the central term vanishes even at order zero.

Reflection gives \(a_{-j,n}(E,J)=a_{j,n}(E,-J)\). The two signs have identical scalar-input traces. They are not generally identical on the full space, but have identical restrictions as functionals on spin-even inputs. The argument below also applies to

\[
a^+_{j,n}=\frac12(a_{j,n}+a_{-j,n}),
\tag{3}
\]

whose scalar trace is unchanged. It supplies no lower bound for the antisymmetric difference, whose scalar trace vanishes.

Output spin zero is special: the total degree in \((e,j)\) of each chiral Taylor term shows that \(a_{0,n}(E,J)\) is a polynomial of input energy degree at most n on every fixed J row. Thus \(n\le L\) is already matched exactly. This fact does not make the positive-j family a controlled union with those columns; normalization of a union is a separate Gram problem.

Nor is the full kernel triangular in the two energy Taylor degrees. For example,

\[
[e^2E^0]Q_{0,J}(e,E)
=-\frac{(2\pi)^4}{3}J^2 Z_{0,J}(5/2)\ne0
\quad(J\ne0).
\tag{4}
\]

The exact joint parity \(Q_{jJ}(-e,-E)=Q_{jJ}(e,E)\) follows by exchanging the two cosine factors; hence joint Taylor coefficients with odd \(n+m\) vanish. This does not impose \(m\ge n\) on a nonzero input row. The triangular structure used below belongs specifically to the scalar-input trace, which still gives a valid lower bound for the full Hilbert norm.

## Scalar trace and physical normalization

Let

\[
A_m(j)=\frac{\sigma_{-2m}(|j|)}{\zeta(2m+1)},\qquad m\ge1.
\]

The exact Ramanujan denominator sum and the cosine-product identity give

\[
Q_{j,0}(e,E)=
2\sum_{m\ge1}
\frac{(-8\pi^2E)^m}{(2m)!}\,
A_m(j)\,j^mT_m(e/j),
\tag{5}
\]

where \(T_m\) is the Chebyshev polynomial. This is the scalar-input version of the denominator-summed identity in [scalar row field](scalar-row-field.md); it also follows directly from the symmetric canonical kernel. The series converges locally normally in its complex energy variables.

The coefficient of \(e^nE^m\) vanishes unless \(m\ge n\) and \(m-n\) is even. For \(n\ge1\), the leading scalar coefficient is

\[
[E^n]a_{j,n}(E,0)
=b_n:=\frac{(-16\pi^2)^n}{(2n)!}A_n(j)\ne0.
\tag{6}
\]

Uniform elementary bounds are

\[
A_-:=\zeta(3)^{-1}\le A_m(j)\le\zeta(2)=:A_+,
\qquad \kappa_A=A_+/A_-.
\tag{7}
\]

Indeed \(\sigma_{-2m}(|j|)\ge1\), while its divisor sum is at most \(\zeta(2m)\le\zeta(2)\).

Set \(E=Cx\), \(0<x<1\), and normalize the scalar trace by its physical leading coefficient:

\[
\phi_n(x)=\frac{a_{j,n}(Cx,0)}{b_nC^n}
=x^n\sum_{\ell\ge0}t_{n,\ell}x^{2\ell},
\qquad t_{n,0}=1.
\tag{8}
\]

The exact Chebyshev coefficients give

\[
t_{n,\ell}
=\frac{A_{n+2\ell}(j)}{A_n(j)}\,u_{n,\ell},
\]
\[
u_{n,\ell}
=(-1)^\ell(8\pi^2jC)^{2\ell}
\frac{(n+2\ell)(n+\ell-1)!}{\ell!\,n!}
\frac{(2n)!}{(2n+4\ell)!}.
\tag{9}
\]

In particular \(u_{n,0}=1\). Its absolute ratio is

\[
\frac{|u_{n,\ell+1}|}{|u_{n,\ell}|}
=
\frac{32\pi^4j^2C^2(n+\ell)}
{(n+2\ell)(\ell+1)
(2n+4\ell+1)(2n+4\ell+2)(2n+4\ell+3)}
\le
\frac{K_ja^2}{(\ell+1)(n+2\ell+1/2)^3},
\]
\[
K_j=\frac{\pi^4j^2}{4}.
\tag{10}
\]

Iterating gives

\[
|u_{n,\ell}|
\le\frac{(K_ja^2)^\ell}
{\ell!\prod_{h=0}^{\ell-1}(n+2h+1/2)^3}
\le\frac{(K_ja^2)^\ell}{(\ell!)^4}.
\tag{11}
\]

The last inequality uses \(n+2h+1/2\ge h+1\) for \(n\ge1\).

## Finite triangular inverse

Let \(T_N\) send the coefficients \(c=(c_1,\ldots,c_N)\) of \(\sum_{n=1}^Nc_n\phi_n\) to its first N positive Taylor coefficients in x. It is lower triangular, with

\[
(T_N)_{m,n}=
\begin{cases}
t_{n,(m-n)/2},&m\ge n,\ m-n\text{ even},\\
0,&\text{otherwise}.
\end{cases}
\]

Writing \(D_A=\operatorname{diag}(A_1(j),\ldots,A_N(j))\), one has \(T_N=D_AU_ND_A^{-1}\), where \(U_N\) has the same entries with t replaced by u. Let \(B_N\) be the positive weighted shift with its only nonzero entries

\[
(B_N)_{n+2,n}=\frac{K_ja^2}{(n+1/2)^3}.
\tag{12}
\]

Equation (11), before discarding the product, gives the entrywise estimate

\[
|U_N-I|\le e^{B_N}-I.
\]

All matrices here are finite triangular matrices. Their strictly lower triangular parts are nilpotent, so finite geometric expansion yields

\[
|U_N^{-1}|
\le\sum_{k\ge0}(e^{B_N}-I)^k
=(2I-e^{B_N})^{-1}.
\tag{13}
\]

This equality is a terminating power-series identity in \(B_N\); it requires no smallness condition on \(\|B_N\|\).

The Taylor coefficients of \(h(z)=(2-e^z)^{-1}\) are nonnegative, because formally \(h(z)=\sum_{k\ge0}(e^z-1)^k\). On \(|z|\le1/4\),

\[
|h(z)|\le\frac1{2-e^{1/4}}\le\frac32,
\]

using \(e^{1/4}\le\sum_{k\ge0}(1/4)^k=4/3\). Hence its \(\ell\)-th Taylor coefficient is at most \((3/2)4^\ell\). For any fixed row or column of (13), at most one entry occurs for each shift length \(\ell\), and its modulus is bounded by

\[
\frac32\frac{(4K_ja^2)^\ell}{(\ell!)^3}.
\]

The positive diagonal terms in the cube of an exponential series give \(\sum_{\ell\ge0}z^{3\ell}/(\ell!)^3\le e^{3z}\). Row and column sums, followed by the Schur norm estimate and (7), therefore prove

\[
\boxed{
\|T_N^{-1}\|
\le H_a:=
\frac32\kappa_A
\exp\!\left(3(4K_j)^{1/3}a^{2/3}\right).
}
\tag{14}
\]

This bound is uniform in the finite truncation N. It is an actual inverse estimate for the coefficient matrix, rather than just a nonzero diagonal or formal jet-independence argument.

## From jets to the real Hilbert norm

For \(R\ge1\), (7) and (11) imply

\[
\sup_{|x|\le R}|\phi_n(x)|
\le\kappa_A R^n
\sum_{\ell\ge0}\frac{(K_ja^2R^2)^\ell}{(\ell!)^4}
\le\kappa_A R^n
\exp\!\left(4K_j^{1/4}\sqrt{aR}\right).
\tag{15}
\]

Fix \(\|c\|_2=1\), put \(F(x)=\sum_{n=1}^Nc_n\phi_n(x)\), and let \(p_M\) be its Taylor polynomial of degree

\[
M=N+\lceil a\rceil.
\]

The choice \(R=a\) in (15) and Cauchy's estimate give the origin-preserving remainder

\[
|F(x)-p_M(x)|\le\varepsilon_a x^{M+1}
\quad(0\le x\le1),
\qquad
\varepsilon_a=
\frac{\kappa_A\sqrt N}{1-a^{-1}}
e^{4K_j^{1/4}a}a^{N-M-1}.
\tag{16}
\]

Thus its \(L^2(dx/x)\) norm is at most \(\varepsilon_a/\sqrt{2(M+1)}\), a superexponentially small quantity.

The first N coefficients of \(p_M\) are \(T_Nc\), so their Euclidean norm is at least \(H_a^{-1}\). A polynomial of degree M on \([0,1]\) satisfies

\[
\|\operatorname{coeff}(p_M)\|_2
\le(M+1)6^M\|p_M\|_{L^2(0,1)}.
\tag{17}
\]

For completeness, the shifted Legendre polynomial has coefficients \((-1)^{k+\ell}\binom{k}{\ell}\binom{k+\ell}{\ell}\). Their absolute sum is at most \(\sum_{\ell=0}^k\binom{k}{\ell}2^{k+\ell}=6^k\). Expanding in the orthonormal basis \(\sqrt{2k+1}P_k(2x-1)\), then using Cauchy–Schwarz and \(\sum_{k=0}^M(2k+1)=(M+1)^2\), proves (17).

Since \(dx/x\) dominates dx on \((0,1)\), equations (14), (16) and (17) give the finite lower bound

\[
\|F\|_{L^2(dx/x)}
\ge
\frac1{H_a(M+1)6^M}
-\frac{\varepsilon_a}{\sqrt{2(M+1)}}.
\tag{18}
\]

The second term is eventually less than half the first, uniformly over \(\|c\|_2=1\): it has exponent \(-a\log a+O_j(a)\), while the first is \(e^{-O_{j,\alpha}(a)}\). Therefore the normalized scalar-trace Gram obeys

\[
\boxed{
\left[\int_0^1\overline{\phi_m(x)}\phi_n(x)\,\frac{dx}{x}\right]_{m,n=1}^N
\succeq e^{-O_{j,\alpha}(a)}I.
}
\tag{19}
\]

This step prevents a small-coefficient or formal-triangularity argument from being mistaken for a real-interval Hilbert lower bound.

## Raw Gram and normalized angle

The actual physical diagonal is

\[
|b_nC^n|=\frac{(4\pi^2a)^n}{(2n)!}A_n(j).
\]

For \(1\le n\le N\le\alpha a\) and \(\alpha<1<\pi\), the elementary bound \((2n)!\le(2n)^{2n}\) gives

\[
|b_nC^n|\ge A_-
\left(\frac{\pi^2}{\alpha^2a}\right)^n
\ge A_-a^{-N}.
\tag{20}
\]

The full Hilbert norm is at least its scalar-row norm, and \(dE/E=dx/x\). Combining (19)–(20) proves the actual full-spin Gram bound

\[
\boxed{
G_{a,j}:=
\bigl[\langle a_{j,m},a_{j,n}\rangle_{\mathcal H_C}\bigr]_{m,n=1}^N
\succeq a^{-2N}e^{-O_{j,\alpha}(a)}I.
}
\tag{21}
\]

In particular the growing columns are independent. The same reasoning proves (21) for the even columns (3), since their scalar traces are exactly the same.

For this fixed j, the full-spin coefficient approximation theorem gives, uniformly for every positive n,

\[
\|(I-Q_{a,\eta})a_{j,n}\|
\le a^{-L}e^{O_j(a)}.
\tag{22}
\]

This is the exact bound (17) of constrained frame transfer with degree L substituted before taking its asymptotic estimate. If \(Q_{V_{a,j}}\) projects onto the span of the N columns, the finite Gram formula now yields

\[
\boxed{
\|(I-Q_{a,\eta})Q_{V_{a,j}}\|
\le\frac{\sqrt N\,a^{-L}e^{O_j(a)}}
{\sqrt{\lambda_{\min}(G_{a,j})}}
\le a^{N-L}e^{O_{j,\alpha,\eta}(a)}.
}
\tag{23}
\]

Since \(N-L=-(\eta-\alpha)a+O(1)\), this proves (1). For the symmetrized columns, the triangle inequality applies to their raw errors and their Gram lower bound is unchanged, giving the same rate.

## Scope of the remaining problem

The scalar trace at order zero starts at \(E^2\), so it has no nonzero zeroth diagonal to enter \(T_N\). This proof omits that column rather than treating its leading term as an independent triangular pivot. Distinct fixed positive output spins also have coincident leading scalar energy degrees. Their union requires another joint Gram lower bound; individual estimates (21) cannot be combined by taking their maximum or by counting columns.

In particular, adjoining already matched scalar-output columns or forward polynomial directions may create normalized cancellations. Their individual distance to the matched space is zero, but that does not automatically preserve (23) for the enlarged span. Spin-odd combinations require nonzero input rows because the scalar witness vanishes.

The result resolves the normalization problem for one explicit growing family and its even version. It does not identify that family with the complete symmetric Taylor range or any spectral subspace of \(P_C\). The missing coupling and full-spin range requirements in constrained frame transfer remain in force.

## Review

An independent derivation and a full assembled read-only review checked the exact scalar Chebyshev coefficients and parity, physical normalization, weighted-shift majorant, nilpotent inverse expansion, coefficient-to-real-norm step, full-spin Gram implication and normalized angle rate. The explicit constants, even symmetrization and exclusions passed review. Local checks verified both links, all 23 consecutive equation tags and paired display delimiters. The argument uses no matrix scan, quadrature or numerical inverse.

The root review independently checked equations (1)–(23), including the Chebyshev coefficient formula, ratio cancellation, weighted-shift row and column sums, the inverse generating-function bound, the real-interval Legendre estimate and the physical diagonal lower bound. No mathematical correction was required.
