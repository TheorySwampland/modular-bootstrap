# Positive depletion for a growing odd-window block

The positive warm-strip construction extends to an explicit unbounded number of actual odd windows. With fixed base order $32$, it matches all orders $32,\ldots,31+N(a)$ whenever

$$
N(a)^2\log(N(a)+1)=o(\log a).
\tag{GOD-1}
$$

For example, one may take $N(a)=\lfloor\sqrt{\log a}/\log\log a\rfloor$ for sufficiently large $a$. The exact correction is uniform over the changed integer-spin rows, retains a positive canonical annulus floor and the scalar unit, and includes genuine canonical depletion. Its raw variation retains the strict reserve margin of the fixed-width construction. No complete inverse estimate follows.

The [entry](../ENTRY.md) was reread in full. This is a quantitative extension of [positive depletion matching an actual odd-window block](odd-window-positive-depletion.md), with its geometry, exact moment equations and actual compact-minus-Hankel functions unchanged. The [positive-series coefficient estimate](bessel-order-gap-obstruction.md) supplies the uniform order-dependent error. This note proves the new width and conditioning bounds; it does not invoke a diagonal existence argument. The deductions await independent review.

## Uniform leading matrix

Retain $\kappa=.15$, $b=.27$, $\beta=.36$, $d=\sqrt\kappa$, $\eta=1/200$, and $B=\beta a$. Put

$$
v_i=d+\eta+\frac{i\eta}{N+1},\qquad
I_{a,i}=[v_i-a^{-1},v_i+a^{-1}],\qquad
K_a=H_{33}(B,\cdot),\qquad 1\le i\le N.
\tag{GOD-2}
$$

Condition (GOD-1) implies that the strips are disjoint for all sufficiently large $a$. On row $j=|J|/a\in[0,.3]$, set $x_j(v)=v^2+j^2/(4v^2)$,
$q(x)=\sqrt{\beta/(\beta-x)}$, $q_i=q(x_j(v_i))$, and $s_i=\log q_i$.
There are constants independent of $a,N,j$ such that
$0<s_-\le s_i\le s_+$ and $s_k-s_i\ge c_0(k-i)/N$ for $k>i$. Indeed $x_j'(v)$ has a strictly positive lower bound on the common warm interval $[d+\eta,d+2\eta]$, even at $j=.3$.

The leading normalized moment matrix is

$$
F_{ri}=q_i^r-q_i^{-65-r}
=2q_i^{-65/2}\sinh((32+r+1/2)s_i),
\qquad 0\le r<N.
\tag{GOD-3}
$$

Its inverse has the quantitative uniform bound

$$
\|F^{-1}\|_\infty
\le\exp\{C N^2\log(N+1)\}.
\tag{GOD-4}
$$

To prove this, put $\nu_r=32+r+1/2$. In the Cauchy–Binet expansion of the positive series for $\det[\sinh(\nu_r s_i)]$, keep only powers $1,3,\ldots,2N-1$. This gives the lower bound

$$
\det[\sinh(\nu_r s_i)]
\ge
\frac{\bigl(\prod_r\nu_r\bigr)\bigl(\prod_i s_i\bigr)
\prod_{r<t}(\nu_t^2-\nu_r^2)
\prod_{i<k}(s_k^2-s_i^2)}
{\prod_{\ell=0}^{N-1}(2\ell+1)!}
\ge e^{-C N^2\log(N+1)}.
\tag{GOD-5}
$$

All other terms are nonnegative generalized Vandermonde products. The displayed lower bound uses $s_k^2-s_i^2\ge c(k-i)/N$ and the elementary factorial bound; discarding the factors $k-i\ge1$ already suffices. The column factors in (GOD-3) change this by at most $e^{CN}$. Entries of $F$ have size at most $e^{CN}$, so Hadamard's bound on its cofactors proves (GOD-4).

## Exact Bessel error

Uniformly for $x\in[0,.31]$ and $0\le m\le N+34$, the coefficient mean bounds give

$$
\left|\frac{H_{m+1}(B,ax)}{H_m(B,ax)}-q(x)\right|
\le\frac{C(m+1)}a.
\tag{GOD-6}
$$

Indeed the coefficient mean differs by less than $1/2$ from
$(\sqrt{m^2+16\pi^2\beta(\beta-x)a^2}-m)/2$; divide by $2\pi a(\beta-x)$ and expand at $m/a=0$. The interval stays a fixed distance below $\beta$.

Multiplying at most $N+1$ adjacent ratios in (GOD-6), and retaining the exact identity $H_{-m}=(1-x/\beta)^mH_m$, bounds the error in the actual odd quotient by $C N^2a^{-1}e^{CN}$. This uses $N^2/a\to0$, a consequence of (GOD-1). Variation of (GOD-3) across a strip contributes at most $CNa^{-1}e^{CN}$ as well.

Let $\mu_{a,J}$ be the actual positive canonical row measure and $W_{a,J,i}=\int_{I_{a,i}}K_a\,d\mu_{a,J}$. The exact normalized matrix therefore satisfies

$$
M_{ri}:=-\frac{\int_{I_{a,i}}u_{32+r,B}\,d\mu_{a,J}}
{W_{a,J,i}},\qquad
\|M-F\|_\infty\le a^{-1}e^{CN}.
\tag{GOD-7}
$$

The factor from the row sum and the polynomial factors in $N$ have been absorbed into $e^{CN}$. The estimate is uniform in all changed rows. Normalizing by $W_{a,J,i}$ makes the estimate independent of how strongly the canonical weight varies across the strip.

Combining (GOD-1), (GOD-4) and (GOD-7) gives

$$
\|F^{-1}(M-F)\|_\infty
\le a^{-1}\exp\{C N^2\log(N+1)\}=a^{-1+o(1)},
\qquad
\|M^{-1}\|_\infty\le a^{o(1)}.
\tag{GOD-8}
$$

Thus the exact growing moment system is invertible for every sufficiently large real charge. Both compact and Hankel terms have been retained in this perturbation estimate.

## Positive head and cost

Solve the exact moment system from the preceding note for $r=0,\ldots,N(a)-1$, including the scalar unit term. The absolute cold right-hand side is at most $e^{CN}$ times the cold $K_a$-weighted canonical mass. The same bound applies to the unit term relative to $K_a(D)$. The uniform warm reserve estimate remains $Ce^{-\delta_0 a}$, because every strip center is at least $\eta$ above the cleared coordinate and its width is still $2/a$.

Equation (GOD-8) therefore gives, for some fixed $\delta>0$,

$$
\max_{J,i}|\alpha_{a,J,i}|\le e^{-\delta a},\qquad
\int U_{32+r,B}\,d\sigma_{a,J}=0
\quad(0\le r<N(a)),
\qquad
\limsup_{a\to\infty}\frac1a\log\|\sigma_a\|_{\rm TV}
\le4\pi\sqrt\kappa+.14<4\pi\sqrt\beta.
\tag{GOD-9}
$$

The source and positive head are exactly those in (OWD-9): remove the cold canonical band, modify its allowed warm strips by relative factors $\alpha_{a,J,i}$, and retain one scalar unit at $D$. Hence the final annulus density is at least half canonical. The additional $N(a)$ strips, the factor $e^{CN}$ and the matrix inverse contribute only $e^{o(a)}$ to the raw cost estimate.

Once $N(a)\ge2$, the scalar corrections contain both signs. The first two exact moment ratios still converge uniformly over all strips, and every strip retains a fixed coordinate separation from the cold endpoint. The ratio argument of the preceding note therefore proves actual canonical depletion for this growing family as well.

This is an explicit unbounded-width positivity theorem for the actual odd span, with uniform all-spin control. It proves neither logarithmic or linear width nor a bound on the complete inverse, threshold restoration or ordinary exterior correction. In particular, exact radial moment matching is not a substitute for the missing full source-energy estimate.
