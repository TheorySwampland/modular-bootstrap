# Gap obstruction for the augmented Bessel moment

The new Bessel-order Chebyshev design has a concrete allowed-gap obstruction. For the fixed canonical source subband ending at $.27a$, cutoff $B=.36a$, and desired scalar gap $.15a$, a positive replacement cannot match every moment in $V_M=\operatorname{span}\{1,H_{-M},\ldots,H_M\}$ whenever

$$
\frac Ma\longrightarrow c>c_\dagger,
\qquad
c_\dagger=\frac{\pi(12\sqrt{15}-10\sqrt6)}{125}
=.5524403402027056\ldots.
\tag{BGO-1}
$$

The separating function is explicit and nonnegative on the entire scalar allowed band $[.15a,.36a]$. Its moment against the actual canonical source on $[0,.27a]$ is strictly negative for every sufficiently large real charge. The proof uses the exact order recurrence, a positive-series logarithmic derivative bound, and an ordinary Laguerre polynomial; it requires no numerical degree search or varying-weight asymptotic theorem.

This is an obstruction for the augmented $H_m$ moment design. It is not a sharp feasibility threshold, does not settle smaller degrees or equality in (BGO-1), and does not exclude a positive design matching only the actual odd combinations $U_{n,B}$. No inverse estimate is used.

The [entry](../ENTRY.md) was reread in full. The underlying Chebyshev design is [positive quadrature for the full Bessel window](bessel-order-chebyshev-quadrature.md). The exact canonical scalar density and the elementary truncated-Laguerre comparison come from [positive quadrature above a shaped gap](shaped-positive-quadrature-gap.md). The proof below makes the resulting separating function and its sign explicit. These deductions await independent review.

## Fixed support and exact polynomial module

Use

$$
\kappa=\frac3{20},\qquad b=\frac{27}{100},\qquad
\beta=\frac9{25},\qquad B=\beta a,
\qquad
S_a=\Omega_{ba}\cap\{|J|\le2\kappa a\}.
\tag{BGO-2}
$$

The scalar source interval is $0\le E\le ba$. On all changed rows, the largest source energy is $a(b+\kappa^2/b)=53a/150<B$, so the original full-spin source remains strictly cold. Only its scalar row is needed for the obstruction. Let $\mu_a$ denote the actual positive leading canonical scalar measure restricted to $[0,ba]$.

Differentiating the generating function with respect to its coefficient variable gives the exact recurrence

$$
EH_k=B(H_k-H_{k-2})+\frac{k-1}{2\pi}H_{k-1},
\qquad
H_{k-2}=\left(1-\frac EB\right)H_k
+\frac{k-1}{2\pi B}H_{k-1}.
\tag{BGO-3}
$$

For $M\ge1$, triangular elimination consequently gives

$$
\boxed{
\operatorname{span}\{H_{-M},\ldots,H_M\}
=H_M\,\mathbb P_M(E)\oplus H_{M-1}\,\mathbb P_{M-1}(E).}
\tag{BGO-4}
$$

Here $\mathbb P_d$ denotes polynomials of degree at most $d$. To check the degree count, put $t=1-E/B$. The successive orders $H_{M-2r}$ and $H_{M-(2r+1)}$ introduce respectively $t^rH_M$ and $t^rH_{M-1}$ with coefficient one; the other terms precede them in this interlaced basis. Continue to $H_{-M}$. Linear independence follows from the established Chebyshev property. The two degrees in (BGO-4) differ by one.

In particular, every polynomial $p$ with $2\deg p+1\le M$ gives an available test

$$
g(E)=\left(\frac Ea-\kappa\right)H_M(B,E)
p(E/a)^2\in V_M(B),\qquad
g(E)\ge0\quad(\kappa a\le E\le B).
\tag{BGO-5}
$$

The Bessel factor is positive below $B$ and has the positive endpoint value $(2\pi B)^M/M!$ at $B$. Thus the test permits the new positive measure to extend above the original subband all the way to $B$.

Equivalently, a necessary condition for any positive moment match above the gap is that the least nodes of the ordinary Gaussian rules for $H_M\mu_a$ and $H_{M-1}\mu_a$ satisfy

$$
\lambda_{\lfloor(M+1)/2\rfloor}(H_M\mu_a)\ge\kappa a,
\qquad
\lambda_{\lfloor M/2\rfloor}(H_{M-1}\mu_a)\ge\kappa a.
\tag{BGO-6}
$$

This follows from the Rayleigh characterization applied to (BGO-5) and its second-block counterpart. These separate necessary conditions are not a sufficient condition for the joint moment cone. The construction below violates the first one by an explicit polynomial.

## Elementary logarithmic derivative

Work in $x=E/a\in[0,b]$. Write $\widetilde w_a(x)\,dx=H_M(B,ax)\,d\mu_a(ax)$. If $M/a\to c>0$, then on every fixed interval $[x_0,b]$ with $x_0>0$,

$$
\frac1a\partial_x\log\widetilde w_a(x)
\longrightarrow
s_c(x):=\frac{2\pi}{\sqrt x}-\frac{2\pi}{z_c(x)},
\qquad
z_c(x)=\frac{c+\sqrt{c^2+16\pi^2\beta(\beta-x)}}{4\pi\beta},
\tag{BGO-7}
$$

uniformly. Moreover $s_c$ is strictly decreasing: $z_c'(x)<0$, so both terms in its derivative are negative.

Here is a direct proof of the uniform Bessel estimate. Its positive coefficient series is

$$
H_M(B,ax)=(2\pi\beta a)^M
\sum_{\ell\ge0}\frac{\theta^\ell}{(M+\ell)!\,\ell!},
\qquad \theta=4\pi^2\beta(\beta-x)a^2.
\tag{BGO-8}
$$

Normalize the summands to a probability law for $L$, and put $m=\mathbb E L$. Shifting the series index gives

$$
m^2+Mm+\operatorname{Var}(L)=\theta,
\qquad
\operatorname{Var}(L)
=m+\theta\operatorname{Cov}\!\left(L,\frac1{M+L+1}\right)
\le m.
\tag{BGO-9}
$$

The covariance is nonpositive because its second argument decreases. Therefore, with $r=(\sqrt{M^2+4\theta}-M)/2$,

$$
r-\frac12\le m\le r,
\qquad
\partial_x\log H_M=-\frac m{\beta-x}
=-\frac{2\pi a}{z_{M/a}(x)}+O(1).
\tag{BGO-10}
$$

For the first inequality, (BGO-9) also gives $m\ge(\sqrt{(M+1)^2+4\theta}-(M+1))/2$, which differs from $r$ by less than $1/2$. The error in (BGO-10) is uniform because $b<\beta$.

The exact scalar canonical density in the $x$ coordinate is
$8\sinh^2(A_a\sqrt x)\sinh^2(B_a\sqrt x)/x$, with $A_a=2\pi a+O(1)$ and $B_a=\pi+O(a^{-1})$. Its logarithmic derivative on $[x_0,b]$ is $2\pi a/\sqrt x+O(1)$. This proves (BGO-7) without a large-order saddle assumption.

## Explicit separating polynomial

Suppose

$$
c>\frac{b-\kappa}{2}s_c(\kappa).
\tag{BGO-11}
$$

By continuity choose fixed $0<x_0<\kappa$, $t>s_c(x_0)>0$, and $\alpha>0$ so that

$$
\frac{t(b-\kappa)}4<\alpha
<\min\left\{\frac c2,\frac{t(b-x_0)}4\right\}.
\tag{BGO-12}
$$

Put $n=\lfloor\alpha a\rfloor$, let $\zeta_n$ be the largest zero of the ordinary Laguerre polynomial $L_n$, and define the polynomial

$$
p_a(x)=
\frac{L_n(at(b-x))}{at(b-x)-\zeta_n}.
\tag{BGO-13}
$$

The quotient has its removable factor canceled and has degree $n-1$. On the full Laguerre half-line, orthogonality gives the exact Rayleigh mean $\zeta_n$ for $L_n(s)/(s-\zeta_n)$. Also $\zeta_n=4n+o(n)$: the Laguerre Jacobi row sums give the upper bound $4n$, while a vector on a growing but $o(n)$-length block at the high-index end gives the matching lower bound.

Truncating the exponential measure to $x\in[x_0,b]$ retains that mean to exponentially small relative accuracy. For completeness, if $q$ has degree below $n$ and $T=at(b-x_0)$, the finite Jacobi matrix gives

$$
\int_T^\infty q(s)^2e^{-s}\,ds
\le\left(\frac{4(n+r)}T\right)^r
\int_0^\infty q(s)^2e^{-s}\,ds.
\tag{BGO-14}
$$

Choose $r$ proportional to $a$ but small enough that $4(n+r)<T$ with a fixed margin; this is possible by (BGO-12). The same estimate with one extra power controls the first moment. Consequently

$$
\frac{\int_{x_0}^b x p_a(x)^2e^{atx}\,dx}
{\int_{x_0}^b p_a(x)^2e^{atx}\,dx}
=b-\frac{4\alpha}t+o(1)<\kappa.
\tag{BGO-15}
$$

By (BGO-7), $\widetilde w_a(x)e^{-atx}$ is decreasing on $[x_0,b]$ for all sufficiently large $a$. Its covariance with $x$ in the probability measure proportional to $p_a(x)^2e^{atx}dx$ is nonpositive. Thus replacing $e^{atx}$ by $\widetilde w_a$ cannot increase the quotient in (BGO-15). It follows that
$\int_{x_0}^b(x-\kappa)p_a(x)^2\widetilde w_a(x)dx<0$.
The omitted interval $[0,x_0)$ contributes nonpositively. Hence the actual function

$$
g_a(E)=\left(\frac Ea-\kappa\right)H_M(B,E)p_a(E/a)^2
\quad\text{satisfies}\quad
g_a\in V_M(B),\qquad
g_a|_{[\kappa a,B]}\ge0,\qquad
\int g_a\,d\mu_a<0.
\tag{BGO-16}
$$

The membership follows from $2n-1\le M$, which holds eventually by (BGO-12). All sign statements concern the exact functions and exact canonical measure at each sufficiently large charge.

## Threshold and scope

For the fixed parameters (BGO-2), the equality case of (BGO-11) has the unique positive solution

$$
z_\dagger=\frac{\sqrt{15}+5\sqrt6}{18},\qquad
c_\dagger=\pi(b-\kappa)
\left(\frac1{\sqrt\kappa}-\frac1{z_\dagger}\right)
=\frac{\pi(12\sqrt{15}-10\sqrt6)}{125}.
\tag{BGO-17}
$$

Indeed $z=z_c(\kappa)$ satisfies $c=2\pi\beta z-2\pi(\beta-\kappa)/z$. Combining it with $c=(b-\kappa)s_c(\kappa)/2$ gives
$2\beta z^2-(b-\kappa)z/\sqrt\kappa+b+\kappa-2\beta=0$.
Uniqueness also follows directly: the derivative of $c-(b-\kappa)s_c(\kappa)/2$ is
$1-(b-\kappa)/(2[\beta z_c(\kappa)^2+\beta-\kappa])>0$.
It is negative at $c=0$ and tends to infinity. Thus every strict $c>c_\dagger$ admits the construction (BGO-12)–(BGO-16).

Any positive measure $Q_a$ supported on $[\kappa a,B]$ has $Q_a(g_a)\ge0$, contradicting exact equality with $\mu_a(g_a)<0$. Atomicity is unnecessary. A retained protected unit at $E=\kappa a$ contributes zero to this test. Ordinary mass matching is also unnecessary for the contradiction, since $g_a$ lies in the $H_M\mathbb P_M$ block alone.

For the all-spin rule that matches each changed row, this scalar contradiction suffices. Keeping the canonical outer annulus unchanged cancels it from the moment equations and does not affect the obstruction. The theorem allows new scalar nodes anywhere up to $B$, but does not address a different target measure obtained by also replacing the canonical scalar source above $ba$.

By nesting of the spaces $V_M$, any eventually feasible sequence for this fixed source must satisfy $\limsup M/a\le c_\dagger$. This is a necessary bound supplied by the present separating test, not a sharp converse. The full joint moment cone below it and the complete inverse cost remain open. Changing the high-spin source cutoff while keeping its scalar endpoint $b=.27$ cannot remove this scalar constraint; matching a smaller space of actual odd windows is a distinct remaining possibility.
