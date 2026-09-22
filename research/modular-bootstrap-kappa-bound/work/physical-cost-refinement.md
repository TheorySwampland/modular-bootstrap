# Physical moment cost refinement

Date: 2026-09-22. This note sharpens the exact shell-to-source interpolation step in [physical-moment-cost.md](physical-moment-cost.md). It retains the actual all-spin vacuum source and changes neither the physical Bessel span nor the moment-matching interpretation. The sharper bound admits the explicit growing family \(N(a)=\lfloor a/16\rfloor\).

## Statement

Use the benchmark, physical span, and phase-removed function of the base note:

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14,
\qquad \lambda=\pi a,
\]

\[
f\in\operatorname{span}_{\mathbb R}\{v_{32},\ldots,v_{32+N}\},
\qquad h(x)=e^{-\lambda\sqrt x}f(x),
\qquad D=2N+66.
\]

The source and shell intervals in x are \([3/5,1]\) and \(I=[4/25,1/5]\). Then, uniformly in \(\lambda>0\), N, and every coefficient of f,

\[
\boxed{\|h\|_{L^\infty[3/5,1]}
\le5000D^4\,82^D\|h\|_{L^1[I]}.}
\tag{1}
\]

Consequently, for every \(a\ge100\), the actual vacuum-only all-spin source moments can be matched exactly by a real scalar numerator with

\[
\boxed{
\left\|r_a/H_a\right\|_\infty
\le\frac{165000\,3^{10}}{\epsilon_0}
 a^{13}D^4\,82^D e^{-w_{\min}a}.}
\tag{2}
\]

Here \(\epsilon_0=(2^{20}66^6)^{-1}\) and \(w_{\min}>3/5\) are as in the base note. The numerator vanishes outside the open scalar shell \(E/a\in(1/5,21/100)\); its topological support lies in the closed shell and may contain its endpoints. The induced measure has no endpoint atom. The exact matched orders are \(32\le n\le32+N\).

For \(N(a)=\lfloor\theta a\rfloor\), the upper relative-cost rate is

\[
\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
\le2\theta\log82-w_{\min}.
\tag{3}
\]

In particular,

\[
\boxed{N(a)=\lfloor a/16\rfloor,\qquad
\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
<-\frac3{80}.}
\tag{4}
\]

This is a bound for exact finite-a physical moments. It does not establish a complete Schur-energy bound, the threshold equation, or a feasible modular repair.

## Perturbed Chebyshev interpolation

The base note proves the exact cardinal comparison, for any distinct shell nodes \(\xi_0<\cdots<\xi_D\),

\[
|h(x)|\le\sum_{j=0}^D|\ell_j(x)|\,|h(\xi_j)|,
\qquad 1/5\le x\le1,
\tag{5}
\]

where \(\ell_j\) are ordinary polynomial Lagrange cardinal functions. Its proof retains the physical zeros in the positive Stieltjes interpolation determinant, so (5) is uniform in \(\lambda\), including arbitrarily accurate cancellation in f. We use (5) directly; no polynomial approximation of h is made.

Put \(A=4/25\), \(B=1/5\), and \(\ell=B-A=1/25\). Choose the increasing Chebyshev extremal nodes

\[
u_j=A+\frac\ell2\left(1-\cos\frac{j\pi}{D}\right),
\qquad 0\le j\le D.
\tag{6}
\]

For every adjacent pair,

\[
u_{j+1}-u_j
=\ell\sin\frac{(2j+1)\pi}{2D}\sin\frac\pi{2D}
\ge\frac\ell{D^2}.
\tag{7}
\]

Indeed the first sine is at least the second, and concavity gives \(\sin(\pi/(2D))\ge1/D\). Set

\[
\delta=\frac\ell{100D^4}=\frac1{2500D^4}.
\tag{8}
\]

Around each interior node choose an interval of length \(\delta\) centered at that node. At A and B take the one-sided intervals into I. These intervals lie in I, are pairwise disjoint, and every point of the jth interval lies within \(\delta\) of \(u_j\). Since h is continuous, each interval contains a point \(\xi_j\) satisfying

\[
|h(\xi_j)|\le\delta^{-1}\|h\|_{L^1[I]}
=2500D^4\|h\|_{L^1[I]}.
\tag{9}
\]

The selected nodes remain strictly ordered. Write \(\ell_j^0\) for the ideal cardinal functions at \(u_j\). For every source point \(x\in[3/5,1]\), every ideal numerator distance is at least \(2/5\). Thus

\[
\prod_{k\ne j}\frac{|x-\xi_k|}{|x-u_k|}
\le\left(1+\frac{5\delta}2\right)^D
\le\exp\frac1{1000D^3}.
\tag{10}
\]

For denominator distances, (7) gives

\[
|\xi_j-\xi_k|\ge|u_j-u_k|-2\delta
\ge|u_j-u_k|\left(1-\frac1{50D^2}\right).
\]

It follows that

\[
\prod_{k\ne j}\frac{|u_j-u_k|}{|\xi_j-\xi_k|}
\le\left(1-\frac1{50D^2}\right)^{-D}
\le\exp\frac1{49D}.
\tag{11}
\]

The final step uses \(-\log(1-q)\le q/(1-q)\) with \(q=1/(50D^2)\). Combining (10) and (11),

\[
|\ell_j(x)|\le
\exp\left(\frac1{1000D^3}+\frac1{49D}\right)|\ell_j^0(x)|
<2|\ell_j^0(x)|.
\tag{12}
\]

For example, the exponent is less than \(1/10\) already for \(D\ge1\), and \(e^{1/10}\le\sum_{k\ge0}(1/10)^k=10/9<2\).

For \(x>B\), the signs of \(\ell_j^0(x)\) alternate as \((-1)^{D-j}\). The polynomial interpolating these values at \(u_j\) is \(T_D(50x-9)\). Therefore

\[
\sum_{j=0}^D|\ell_j^0(x)|
=T_D(50x-9)\le T_D(41)<82^D.
\tag{13}
\]

The last inequality follows from

\[
T_D(41)=\frac{(41+\sqrt{1680})^D+(41-\sqrt{1680})^D}{2},
\qquad 1<41+\sqrt{1680}<82.
\]

Insert (9), (12), and (13) into (5). This proves (1), with a polynomial factor in D and no additional exponential factor in a.

## Actual source and reserve

The base note uses the inherited all-spin vacuum bound (V5), with its explicit regime \(a\ge100\), and the cumulative measure estimate (V7) for \(R\ge2\). Its two exact estimates are

\[
|\mathcal L_a(f)|\le33a^3e^{4\pi M_\gamma a}
 \|h\|_{L^\infty[3/5,1]},
\]

\[
\mathcal D_a(f)\ge
\frac{\epsilon_0}{3^{10}a^{10}}
 e^{4\pi F_\gamma(21/100)a}\|h\|_{L^1[I]}.
\tag{14}
\]

Here \(\mathcal L_a\) is the actual all-spin vacuum-source functional, while \(\mathcal D_a\) uses only the scalar reserve. Inserting (1) in (14) gives (2) with \(33\cdot5000=165000\). The same weighted Hahn–Banach duality as in the base note gives an exact matching density, and its moment-only norm minimizer may be chosen with at most D switches. No replacement of the distributed source by endpoint evaluation is used.

Since \(D=2N+66\), its polynomial factor has zero exponential rate for \(N=\lfloor\theta a\rfloor\), proving (3). For the explicit case (4), the exact arithmetic

\[
\sum_{k=0}^{7}\frac{(9/2)^k}{k!}
=\frac{1178747}{14336}
=82+\frac{3195}{14336}>82
\tag{15}
\]

implies \(\log82<9/2\). Together with \(w_{\min}>3/5\), this gives

\[
2\left(\frac1{16}\right)\log82-w_{\min}
<\frac9{16}-\frac35=-\frac3{80}.
\]

## Review scope

The perturbed-node estimate, endpoint intervals, exact constants, and rate calculation were independently checked before this draft was written. The inherited positive Stieltjes determinant and physical source estimate remain the substantive inputs from the base note. This refinement improves a sufficient moment-matching cost bound; it is not a lower bound on the optimal cost at larger slopes, and it does not resolve the complete energy or threshold condition.
