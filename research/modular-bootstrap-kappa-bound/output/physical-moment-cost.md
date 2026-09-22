# Physical moment cost

Date: 2026-09-22. This note proves a quantitative transfer to the actual finite-a compact Bessel windows. A linearly growing family of their exact all-spin vacuum-source moments can be matched by a signed scalar shell density with exponentially small critical relative norm. The argument controls arbitrary linear combinations, without assuming positivity of the physical bordered minors from [physical-window-moment.md](physical-window-moment.md).

## Statement

Fix the benchmark

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14,
\qquad C=\gamma a.
\]

Let \(\nu_a=-\mathbf1_{0<E\le\kappa a}\mu_a^{\rm vac}\) be the actual vacuum-only deletion source, including all spins. For every \(a\ge100\), use the inherited bound

\[
|d\nu_{a,J}(E)|\le1100aE
 e^{4\pi\sqrt{aE}}\,d\omega_J(E),
\tag{1}
\]

and \(\sum_J\int_0^R E\,d\omega_J(E)\le3R^2\) for \(R\ge2\). These are (V5) and (V7) of the inherited [vacuum global constants](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md). Here \(\kappa a\ge10\), so the cumulative estimate applies. The source is vacuum-only; the separate theta addition is excluded. Let

\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a\,\mathcal S(E,J)},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]

Here \(\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J}\).

Define

\[
F_\gamma(y)=\sqrt y+\sqrt{\gamma(\gamma-y)},\qquad
M_\gamma=F_\gamma(\kappa)
=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},
\]

\[
w_{\min}=4\pi\left[\frac{\sqrt{21}}{10}+\frac1{10}-M_\gamma\right]
>\frac35.
\tag{2}
\]

The strict rational certificate for the last inequality is recorded below and in [the shell model](shell-extrapolation-model.md).

For every nonnegative integer N, there is a real signed scalar numerator \(r_a\), vanishing outside \(E/a\in(1/5,21/100)\), such that

\[
\boxed{\left\langle v_{n,C},\nu_a+r_a\,d\omega\right\rangle=0
\quad(32\le n\le32+N),}
\tag{3}
\]

and, for every \(a\ge100\),

\[
\boxed{
\left\|\frac{r_a}{H_a}\right\|_\infty
\le\frac{165000\,3^{10}}{\epsilon_0}\,
 a^{13}(2N+66)^4\,82^{2N+66}e^{-w_{\min}a}.}
\tag{4}
\]

Its topological support is contained in the closed shell \([1/5,21/100]\), and may include its endpoints; the induced measure has no endpoint atom. The constant and starting scale in this statement do not depend on N. In particular, if \(N(a)=\lfloor\theta a\rfloor\),

\[
\limsup_{a\to\infty}\frac1a\log\left\|r_a/H_a\right\|_\infty
\le2\theta\log82-w_{\min}.
\tag{5}
\]

Every fixed

\[
0<\theta<\frac{w_{\min}}{2\log82}
\tag{6}
\]

therefore admits exact matching of this linearly growing number of physical moments with a strictly negative relative-cost exponent. A simple explicit choice is

\[
\boxed{N(a)=\lfloor a/16\rfloor,\qquad
\limsup a^{-1}\log\|r_a/H_a\|_\infty<-\frac3{80}.}
\tag{7}
\]

The source in (3) is not replaced by point evaluation or its limiting leading term. The conclusion concerns the signed continuous shell output and these exact thermal moments. It does not bound the complete Schur energy, impose the separate threshold equation, or construct a final positive integer spectrum.

## Exact Bessel module

Put \(\lambda=4\pi C=\pi a\), \(c=\lambda/2\), and

\[
x=1-E/C.
\]

The shell corresponds to \(I=[4/25,1/5]\), whereas the source has \(x\in[3/5,1]\). Use the exact notation

\[
P_n(x)=x^{n/2}I_n(\lambda\sqrt x),\qquad
Q_n(x)=x^{-n/2}I_n(\lambda\sqrt x),
\]

\[
A_n=P_n-Q_{n+1},\qquad
 d_n=I_n(\lambda)-I_{n+1}(\lambda)>0,
\qquad v_n=A_n/d_n-A_{n+1}/d_{n+1}.
\tag{8}
\]

Thus \(v_n(x)=v_{n,C}(C(1-x))\) below the cutoff. The exact series and positive normalization proof are in the physical-window note.

The order recurrence is

\[
P_{n+1}=xP_{n-1}-\frac n c P_n.
\tag{9}
\]

Write \(P_n=U_n I_0(\lambda\sqrt x)+V_n\sqrt x I_1(\lambda\sqrt x)\). Then U and V are polynomials satisfying (9), with

\[
U_0=1,\quad U_1=0,\qquad V_0=0,\quad V_1=1,
\]

\[
\deg U_n\le\lfloor n/2\rfloor,\qquad
\deg V_n\le\lfloor(n-1)/2\rfloor.
\tag{10}
\]

Moreover \(U_n\) is divisible by x whenever \(n\ge1\), by the same recurrence. Thus both coefficients of \(P_n/I_0\), when expressed in the basis \(1,S_\lambda\) below, contain x for \(n\ge1\).

Set

\[
S_\lambda(x)=\frac{I_1(\lambda\sqrt x)}{\sqrt x I_0(\lambda\sqrt x)}.
\]

The Bessel product [DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15), inspected on 2026-09-22, and \(I_0(z)=J_0(iz)\) give

\[
I_0(\lambda\sqrt x)=\prod_{j\ge1}
 \left(1+\frac{\lambda^2x}{j_{0,j}^2}\right),
\qquad
\boxed{S_\lambda(x)=\frac2\lambda\sum_{j\ge1}
\frac1{x+j_{0,j}^2/\lambda^2}.}
\tag{11}
\]

The derivative identity \(I_0'=I_1\) follows directly from the power series, and logarithmic differentiation gives the second formula. The product also gives \(\sum_jj_{0,j}^{-2}<\infty\). Thus \(S_\lambda\) is a positive Stieltjes transform

\[
S_\lambda(x)=\int_{(-\infty,0)}\frac{d\mu_\lambda(t)}{x-t},
\qquad
\mu_\lambda=\frac2\lambda\sum_{j\ge1}
\delta_{-j_{0,j}^2/\lambda^2},
\tag{12}
\]

with \(\int(1+|t|)^{-1}d\mu_\lambda(t)<\infty\) and infinitely many support points. Its total mass is infinite, which will be allowed explicitly below.

Take any

\[
f\in\operatorname{span}_{\mathbb R}\{v_{32},\ldots,v_{32+N}\},
\qquad L=N+33.
\]

The largest Bessel index appearing is \(N+34=L+1\). Nevertheless, divisibility by x in (10) permits the reduced clearing power L:

\[
\boxed{
 g(x):=\frac{x^L f(x)}{I_0(\lambda\sqrt x)}
 =p(x)+q(x)S_\lambda(x),
\quad
\deg p\le\lfloor3L/2\rfloor,
\quad
\deg q\le\lceil3L/2\rceil.}
\tag{13}
\]

For the largest \(Q\) term, \(x^LQ_{L+1}=x^{-1}P_{L+1}\), and the stated divisibility clears this apparent denominator. For all other terms the bounds follow directly from (10). The largest polynomial contribution is \(x^LP_L\), giving precisely the degrees in (13).

Every physical f is entire in x and vanishes at \(x=1\). Since \(I_0(0)=1\), its Markov representative therefore satisfies

\[
g^{(j)}(0)=0\quad(0\le j<L),\qquad g(1)=0.
\tag{14}
\]

These exact constraints improve the interpolation dimension. No order asymptotic enters (9)–(14).

## Positive interpolation determinant

Here is the needed interpolation fact with a proof. Let

\[
M(x)=\int_{(-\infty,0)}\frac{d\mu(t)}{x-t},
\qquad \mu\ge0,\qquad
\int\frac{d\mu(t)}{1+|t|}<\infty,
\]

with infinitely many support points, and let

\[
\mathcal M_{p,q}=\{P+QM:\deg P\le p,\ \deg Q\le q\},
\qquad p\ge q-1.
\]

At \(p+q+2\) distinct positive nodes \(X=(x_i)\), its basis evaluation determinant has, up to a constant sign independent of X, the formula

\[
\boxed{
\det\mathcal B(X)=
\pm\frac{\Delta(X)}{(q+1)!}
\int_{(-\infty,0)^{q+1}}
\frac{\Delta(T)^2}{\prod_{i,j}(x_i-t_j)}
\prod_{j=1}^{q+1}d\mu(t_j).}
\tag{15}
\]

The basis is \(1,x,\ldots,x^p,M,xM,\ldots,x^qM\); \(\Delta\) denotes the Vandermonde product.

First prove (15) for a finite measure with compact support. Expand the last \(q+1\) columns as integrals and use column operations to replace \(x^j/(x-t)\) by \(t^j/(x-t)\), since the discarded polynomial has degree at most \(q-1\le p\). Antisymmetrizing in the t variables produces one Vandermonde in T. The Cauchy–Vandermonde determinant of the remaining polynomial and reciprocal columns supplies \(\Delta(X)\Delta(T)/\prod(x_i-t_j)\), proving (15).

For the stated possibly infinite measure, truncate it first. The individual functions M converge at the nodes by dominated convergence. The positive integral on the right increases to its limit. It is finite: the squared Vandermonde is bounded by a constant times \(\prod_j(1+|t_j|)^{2q}\), while the denominator has power \(p+q+2\) in each variable; \(p\ge q-1\) leaves at least one integrable inverse power. Passing to the limit proves the formula. The integral is strictly positive because the measure has at least \(q+1\) distinct support points.

In the Bessel application, the support is bounded away from zero for each fixed \(\lambda>0\). Hence the formula also has confluent limits at zero: coalescing nodes yields derivative rows, divided by the corresponding factorials. The same positive integral remains, with the repeated factor \((-t_j)^{-1}\) in the denominator. Local domination near zero and the preceding tail bound justify the limit. This use of confluence is at each fixed \(\lambda\); no uniform distance between the Bessel poles and zero is assumed.

## Interpolation with the physical zeros retained

Apply (15) to (13), whose full Markov dimension is \(3L+2\). Fix L confluent nodes at zero and one node at one. Their constraints (14) are independent: adding any \(2L+1\) distinct nodes in I gives a nonzero confluent determinant by (15). The constrained Markov space consequently has dimension \(2L+1\).

Let \(\xi_0<\cdots<\xi_{2L}\) be arbitrary distinct shell nodes. Its cardinal function \(\psi_j\) satisfies the constraints (14) and \(\psi_j(\xi_i)=\delta_{ij}\). Replacing the row at \(\xi_j\) by evaluation at \(x\in[1/5,1]\), the positive integral in (15) decreases: its integrand is multiplied by

\[
\prod_{k=1}^{q+1}\frac{\xi_j-t_k}{x-t_k}\le1.
\tag{16}
\]

The Vandermonde ratio gives

\[
\boxed{
|\psi_j(x)|\le
\left(\frac{x}{\xi_j}\right)^L
\frac{1-x}{1-\xi_j}\,|\ell_j(x)|,}
\tag{17}
\]

where \(\ell_j\) is the ordinary polynomial Lagrange cardinal function for the \(2L+1\) shell nodes. The endpoint \(x=1\) follows by continuity; both sides vanish. The factors in (17) are exactly those supplied by the prescribed zeros at zero and one, not an assumed sign property of the physical window matrix.

Now define the phase-removed physical function

\[
h(x)=e^{-\lambda\sqrt x}f(x).
\]

In terms of g,

\[
h(x)=x^{-L}e^{-\lambda\sqrt x}I_0(\lambda\sqrt x)g(x).
\]

The power factor cancels the first factor in (17). The function \(e^{-z}I_0(z)\) is positive decreasing for \(z>0\), because \(I_1(z)<I_0(z)\), as follows from the positive integral for \(d_0\). The second factor in (17) is at most one. Therefore the interpolation identity gives the exact comparison

\[
\boxed{|h(x)|\le\sum_{j=0}^{2L}|\ell_j(x)|\,|h(\xi_j)|
\qquad(1/5\le x\le1).}
\tag{18}
\]

This inequality is uniform in \(\lambda>0\), N, and every coefficient of the physical linear combination. It is the step that controls cancellation.

## Exact shell-to-source norm bound

Put \(D=2L=2N+66\), \(A=4/25\), \(B=1/5\), and \(|I|=1/25\). We claim

\[
\boxed{
\|h\|_{L^\infty[3/5,1]}
\le50(84e)^D\|h\|_{L^1[I]}.}
\tag{19}
\]

If h is zero, the result is immediate. Otherwise the closed set

\[
E=\{x\in I:|h(x)|\le50\|h\|_{L^1[I]}\}
\]

has measure at least \(1/50\), by the integral bound on its complement. Choose \(D+1\) ordered quantile nodes of E. Since its distribution function is 1-Lipschitz, they can be chosen in E with

\[
\xi_j-\xi_i\ge\frac{|E|}{D}(j-i)
\ge\frac{j-i}{50D}.
\]

For \(x\in[3/5,1]\), each numerator factor in a Lagrange cardinal is at most \(1-A=21/25\). Hence

\[
\sum_{j=0}^D|\ell_j(x)|
\le\left(42D\right)^D\sum_{j=0}^D\frac1{j!(D-j)!}
=\frac{(84D)^D}{D!}\le(84e)^D.
\]

Insert the node bound into (18) to prove (19). Quantile nodes at the boundary of a zero-measure gap are selected in the closed set E; the distribution-function argument remains valid.

For comparison, using Chebyshev extremal nodes in I gives the sharper sup-to-sup estimate

\[
\|h\|_{L^\infty[3/5,1]}
\le T_D(41)\|h\|_{L^\infty[I]}<82^D\|h\|_{L^\infty[I]}.
\]

Only (19) is needed for the physical weighted dual. Neither estimate contains an independent \(e^{Ca}\) loss.

## Perturbed Chebyshev interpolation

Equation (18) proves the exact cardinal comparison, for any distinct shell nodes \(\xi_0<\cdots<\xi_D\),

\[
|h(x)|\le\sum_{j=0}^D|\ell_j(x)|\,|h(\xi_j)|,
\qquad 1/5\le x\le1,
\tag{19a}
\]

where \(\ell_j\) are ordinary polynomial Lagrange cardinal functions. Its proof retains the physical zeros in the positive Stieltjes interpolation determinant, so (19a) is uniform in \(\lambda\), including arbitrarily accurate cancellation in f. We use (19a) directly; no polynomial approximation of h is made.

Put \(A=4/25\), \(B=1/5\), and \(\ell=B-A=1/25\). Choose the increasing Chebyshev extremal nodes

\[
u_j=A+\frac\ell2\left(1-\cos\frac{j\pi}{D}\right),
\qquad 0\le j\le D.
\tag{19b}
\]

For every adjacent pair,

\[
u_{j+1}-u_j
=\ell\sin\frac{(2j+1)\pi}{2D}\sin\frac\pi{2D}
\ge\frac\ell{D^2}.
\tag{19c}
\]

Indeed the first sine is at least the second, and concavity gives \(\sin(\pi/(2D))\ge1/D\). Set

\[
\delta=\frac\ell{100D^4}=\frac1{2500D^4}.
\tag{19d}
\]

Around each interior node choose an interval of length \(\delta\) centered at that node. At A and B take the one-sided intervals into I. These intervals lie in I, are pairwise disjoint, and every point of the jth interval lies within \(\delta\) of \(u_j\). Since h is continuous, each interval contains a point \(\xi_j\) satisfying

\[
|h(\xi_j)|\le\delta^{-1}\|h\|_{L^1[I]}
=2500D^4\|h\|_{L^1[I]}.
\tag{19e}
\]

The selected nodes remain strictly ordered. Write \(\ell_j^0\) for the ideal cardinal functions at \(u_j\). For every source point \(x\in[3/5,1]\), every ideal numerator distance is at least \(2/5\). Thus

\[
\prod_{k\ne j}\frac{|x-\xi_k|}{|x-u_k|}
\le\left(1+\frac{5\delta}2\right)^D
\le\exp\frac1{1000D^3}.
\tag{19f}
\]

For denominator distances, (19c) gives

\[
|\xi_j-\xi_k|\ge|u_j-u_k|-2\delta
\ge|u_j-u_k|\left(1-\frac1{50D^2}\right).
\]

It follows that

\[
\prod_{k\ne j}\frac{|u_j-u_k|}{|\xi_j-\xi_k|}
\le\left(1-\frac1{50D^2}\right)^{-D}
\le\exp\frac1{49D}.
\tag{19g}
\]

The final step uses \(-\log(1-q)\le q/(1-q)\) with \(q=1/(50D^2)\). Combining (19f) and (19g),

\[
|\ell_j(x)|\le
\exp\left(\frac1{1000D^3}+\frac1{49D}\right)|\ell_j^0(x)|
<2|\ell_j^0(x)|.
\tag{19h}
\]

For example, the exponent is less than \(1/10\) already for \(D\ge1\), and \(e^{1/10}\le\sum_{k\ge0}(1/10)^k=10/9<2\).

For \(x>B\), the signs of \(\ell_j^0(x)\) alternate as \((-1)^{D-j}\). The polynomial interpolating these values at \(u_j\) is \(T_D(50x-9)\). Therefore

\[
\sum_{j=0}^D|\ell_j^0(x)|
=T_D(50x-9)\le T_D(41)<82^D.
\tag{19i}
\]

The last inequality follows from

\[
T_D(41)=\frac{(41+\sqrt{1680})^D+(41-\sqrt{1680})^D}{2},
\qquad 1<41+\sqrt{1680}<82.
\]

Insert (19e), (19h), and (19i) into (19a). Thus the refined norm bound is
\[
\boxed{\|h\|_{L^\infty[3/5,1]}
\le5000D^4\,82^D\|h\|_{L^1[I]}.}
\tag{19j}
\]
It has a polynomial factor in D and no additional exponential factor in a.

## Actual all-spin source bound

For the same arbitrary physical linear combination f, define

\[
\mathcal L_a(f)=-\sum_J\int_{0<E\le\kappa a}
 f(1-E/C)\,d\nu_{a,J}(E).
\]

Since \(f(x)=e^{\pi a\sqrt x}h(x)\), (1) and the full spin-measure bound give

\[
\begin{aligned}
|\mathcal L_a(f)|
&\le1100a\,\|h\|_{L^\infty[3/5,1]}
 e^{4\pi M_\gamma a}
 \sum_J\int_0^{\kappa a}E\,d\omega_J(E)\\
&\le33a^3e^{4\pi M_\gamma a}
 \|h\|_{L^\infty[3/5,1]}.
\end{aligned}
\tag{20}
\]

The exponent is valid because

\[
\pi\sqrt{1-4y}+4\pi\sqrt y=4\pi F_\gamma(y),
\]

and \(F_\gamma\) is increasing on \([0,\kappa]\). Its global maximum occurs at \(y=\gamma/(1+\gamma)=1/5\), so its maximum restricted to the source interval is \(F_\gamma(\kappa)=M_\gamma\). Absolute values in (20) retain the entire source, including any signed vacuum remainder. The factor E in (1) also keeps the scalar threshold integral finite. No concentration theorem or replacement by evaluation at \(y=\kappa\) is used.

## Physical shell denominator

The scalar shell alone has \(\mathcal S(E,0)=2\sqrt E\). Define

\[
\mathcal D_a(f)=\int_{a/5}^{21a/100}
 |f(1-E/C)|H_{a,0}(E)\,\frac{dE}{E}.
\]

For \(a\ge1\), one has \(a+E+1\le3a\) on this interval. Under \(x=1-4E/a\), the measure becomes \(dx/(1-x)\), which is at least dx on I. Since \(F_\gamma\) decreases on the shell,

\[
\boxed{
\mathcal D_a(f)\ge
\frac{\epsilon_0}{3^{10}a^{10}}
 e^{4\pi F_\gamma(21/100)a}\|h\|_{L^1[I]}.}
\tag{21}
\]

Combining (19)–(21) proves the exact physical dual estimate

\[
\boxed{
\sup_{0\ne f\in\operatorname{span}\{v_{32},\ldots,v_{32+N}\}}
\frac{|\mathcal L_a(f)|}{\mathcal D_a(f)}
\le\frac{1650\,3^{10}}{\epsilon_0}
 a^{13}(84e)^{2N+66}e^{-w_{\min}a}.}
\tag{22}
\]

The target and denominator are the actual finite-a objects. The estimate holds simultaneously for all coefficients, which is essential when cancellations are exponentially accurate.

Using the sharper bound (19j) instead yields
\[
\boxed{\sup_{0\ne f}
\frac{|\mathcal L_a(f)|}{\mathcal D_a(f)}
\le\frac{165000\,3^{10}}{\epsilon_0}
a^{13}D^4\,82^D e^{-w_{\min}a},\qquad D=2N+66.}
\tag{22a}
\]
Both estimates bound the same exact dual value.

## Exact matching and interpretation

On the finite-dimensional physical span, \(\mathcal D_a\) is a norm: its weight is positive and a nonzero analytic function cannot vanish on the whole shell. The exact independence theorem from the physical-window note ensures that the prescribed moments are consistent linear data. Hahn–Banach extension in the weighted \(L^1\) space, followed by \((L^1)^*=L^\infty\), gives a scalar function \(r_a/H_a\) with norm equal to the common dual value in (22) and (22a) and

\[
\int_{a/5}^{21a/100}f(1-E/C)r_a(E)\,\frac{dE}{E}
=\mathcal L_a(f)
\]

for every f in the span. Set the output to zero at all other spins and energies. Endpoint values and exceptional null sets may be set to zero without changing any moment. Using (22a) proves (3)–(4), with the numerator vanishing outside the open scalar shell and its topological support contained in the closed shell. The induced measure has no endpoint atom. The same essential bound can be converted to a pointwise representative by modifying a null set.

There is also a finite-complexity representative of the norm-minimizing output. When the target functional is nonzero, the exact dual differentiation argument in the physical-window note gives \(r_a=W_aH_a\operatorname{sgn}f_*\) almost everywhere for a maximizing dual function. The constrained Markov interpolation determinant shows that every nonzero physical combination has at most \(2N+66\) distinct zeros on the shell: otherwise its prescribed L-fold zero at zero, zero at one, and \(2L+1\) shell zeros would contradict the nonzero confluent determinant. Thus this representative has at most \(2N+66\) switches. No claim of exactly N switches or of total positivity of the original physical sequence is needed.

The elementary arithmetic for the two cost estimates is strict. The bounds

\[
\frac{\sqrt{21}}{10}>\frac{1833}{4000},\qquad
M_\gamma<\frac{12747}{25000},\qquad\pi>\frac{157}{50}
\]

imply \(w_{\min}>759409/1250000>3/5\). Also \(e<3\), while

\[
\sum_{k=0}^{7}\frac{6^k}{k!}=\frac{10505}{35}>252,
\]

so \(84e<252<e^6\) and \(\log(84e)<6\). Hence for \(N=\lfloor a/24\rfloor\), the coarser bound (22) has upper rate strictly less than \(12/24-3/5=-1/10\).

For the sharper rate (7),
\[
\sum_{k=0}^{7}\frac{(9/2)^k}{k!}
=\frac{1178747}{14336}>82
\]
gives \(\log82<9/2\). With \(N=\lfloor a/16\rfloor\), the polynomial factor \(a^{13}(2N+66)^4\) has zero logarithmic rate, and
\[
2(1/16)\log82-w_{\min}<9/16-3/5=-3/80.
\]

The result strengthens fixed finite interpolation to a growing physical family. It leaves the enlarged-cutoff Schur-energy bound and the threshold equation unresolved. Exact cancellation of these thermal moments, even with the bound (4), is not by itself a complete modular repair or a new feasible κ.

## Review dependency

Two independent derivations obtained the positive Markov interpolation bound. One used the Cauchy–Vandermonde integral in (15); another used orthogonality of the denominator polynomial in the corresponding multipoint Padé cardinal function. Both checked the infinite discrete measure, the degree reduction, the prescribed zeros, and the cancellation of the clearing power. The physical source estimate in (20) uses only the inherited absolute vacuum bound and cumulative all-spin measure; it is independent of the limiting source-evaluation model.


The complete base proof passed [independent review](../work/physical-moment-cost-review.md), including the refined perturbed-node argument. The [exact checker](verify-physical-moment-cost.py) and [certificate](physical-moment-cost-certificate.json) retain 30 rational comparisons for the constants, both order slopes, and the explicit source scale. They do not replace the analytic interpolation, source, or duality arguments.

Run the checker from the repository root:

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-physical-moment-cost.py
```
