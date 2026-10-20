# Polar obstruction in the physical trace norm

Negative-energy evaluation is unbounded in the trace norm used by the [all-angular source theorem](trace-quotient.md). A canonical vacuum at $A>ae^{2T}$ minus the vacuum obtained by a boost of width $T$ has an uncancelled leading negative-energy evaluation and is therefore unbounded as well. Adding bounded-CDF rounding error or a finite physical initialization cannot change this conclusion.

The rounding defect with the transformed vacuum is continuous because the transformed vacuum cancels against the exactly modular transformed primary measure. This statement concerns their combined defect, not continuity of the transformed polar measure by itself. Consequently the proposed finite-energy Banach correction can apply to the transformed-vacuum defect but cannot restore the stated canonical vacuum within the same chart.

The [entry](../ENTRY.md) was reread in full. The physical space and norm are those of [trace quotient](trace-quotient.md); the exact boost and polar support are those of [asymptotic transfer](asymptotic-transfer.md). The argument below is a new deduction, not independently reviewed, and gives no new bound on $\gamma_{\mathbb Z}$. The elementary negative-argument Laguerre estimate was developed with the `physical_cell` theory helper.

## Radial physical test

Let $\mathcal F_{\rm phys}$ be the finite physical crossing span and set

$$
B(f)=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
(1+E)^8|\partial_Ef(E,J)|^2\,dE,
\qquad
\|f\|_{\mathcal H}=\sqrt{B(f)}.
\tag{1}
$$

For every odd positive integer $n$, the spin-independent function

$$
f_n(E,J)=f_n(E)=e^{-2\pi E}L_n(4\pi E)
\tag{2}
$$

belongs to $\mathcal F_{\rm phys}$. This is an exact finite-span statement: the generating identity

$$
e^{s/2-2\pi Ee^s}
=\operatorname{sech}(s/2)
\sum_{m\ge0}e^{-2\pi E}L_m(4\pi E)
\tanh(s/2)^m
\tag{3}
$$

identifies the first $N+1$ odd radial derivatives with the span of $f_1,f_3,\ldots,f_{2N+1}$ by a triangular matrix with nonzero diagonal. Thus the tests below require neither an ambient Fourier extension nor an assumption about the completed physical space.

## Polynomial trace bound

Write $x=4\pi E$ and

$$
q_n(x)=L_n'(x)-\frac12L_n(x)
=-\sum_{k=0}^{n-1}L_k(x)-\frac12L_n(x).
\tag{4}
$$

The ordinary Laguerre polynomials are orthonormal in $L^2(e^{-x}dx)$, so

$$
\|q_n\|_{L^2(e^{-x}dx)}^2=n+\frac14.
\tag{5}
$$

Both (4) and the multiplication recurrence

$$
xL_k=(2k+1)L_k-(k+1)L_{k+1}-kL_{k-1}
\tag{6}
$$

follow directly from the finite polynomial formula for $L_k$; orthogonality follows from its Rodrigues formula. The matrix of multiplication by $1+x$, from polynomials of degree at most $d$ to degree at most $d+1$, has absolute row and column sums at most $4(d+1)$. Hence

$$
\|(1+x)p\|_{L^2(e^{-x}dx)}
\le4(d+1)\|p\|_{L^2(e^{-x}dx)}
\qquad(\deg p\le d).
\tag{7}
$$

There are at most $2E+1\le2(1+E)$ integer-spin rows at energy $E$. Using (7) nine times and then Cauchy–Schwarz gives

$$
\begin{aligned}
B(f_n)
&\le 8\pi\int_0^\infty(1+x)^9e^{-x}|q_n(x)|^2\,dx\\
&\le8\pi\,4^9(n+10)^9\|q_n\|_{L^2(e^{-x}dx)}^2\\
&\le\boxed{\,8\pi\,4^9(n+10)^{10}\,}.
\end{aligned}
\tag{8}
$$

The particular polynomial power is not essential; its contrast with the negative-energy growth is.

## Negative-energy growth

For $z\ge0$,

$$
L_n(-z)=\sum_{k=0}^n\binom nk\frac{z^k}{k!}.
\tag{9}
$$

All terms are positive. Put $s=\sqrt{nz}$. The inequality $\binom nk\le n^k/k!$ gives

$$
L_n(-z)\le\sum_{k\ge0}\frac{s^{2k}}{(k!)^2}
\le\left(\sum_{k\ge0}\frac{s^k}{k!}\right)^2=e^{2s}.
\tag{10}
$$

For fixed $z>0$ and $n\ge\max(z^{-1},4z)$, retain the term $k=\lfloor s\rfloor$. Then $1\le k\le n/2$ and

$$
\prod_{j=0}^{k-1}\left(1-\frac jn\right)
\ge e^{-k(k-1)/n}\ge e^{-z},
\tag{11}
$$

using $\log(1-t)\ge-2t$ for $0\le t\le1/2$. The elementary factorial bound

$$
\log k!\le k\log k-k+1+\log k
$$

therefore yields

$$
\boxed{\qquad
\frac{e^{2\sqrt{nz}-z-4}}{nz}
\le L_n(-z)\le e^{2\sqrt{nz}}.
\qquad}
\tag{12}
$$

For the lower bound, the logarithm of the retained term is at least
$2k\log(s/k)+2k-2-2\log k-z
\ge2s-4-2\log s-z$.
No parity assumption was used, so (12) applies along the odd subsequence.

For every fixed $b>0$, substituting $z=4\pi b$ proves

$$
\log f_n(-b)
=4\sqrt{\pi bn}+O_b(\log n),
\qquad n\to\infty,\quad n\ {\rm odd}.
\tag{13}
$$

Equations (8) and (13) show that

$$
\frac{f_n(-b)}{\sqrt{B(f_n)}}\longrightarrow+\infty.
\tag{14}
$$

Thus negative-energy evaluation has no continuous extension to the Hilbert completion $\mathcal H$. Positive-energy evaluation has the opposite behavior: Gaussian decay at infinity and Cauchy–Schwarz give

$$
|f(E,J)|
\le\frac{\sqrt{B(f)}}{\sqrt7(1+E)^{7/2}},
\qquad E\ge|J|.
\tag{15}
$$

This distinction is already present in the radial physical sector.

## Canonical polar difference

Use the canonical vacuum numerator

$$
v_A=\delta_{(-A,0)}
-\delta_{(1-A,1)}
-\delta_{(1-A,-1)}
+\delta_{(2-A,0)}.
\tag{16}
$$

Let $a>2$, let $\sigma$ be a positive probability measure supported on $[-T,T]$, and let $v_w=L_\sigma v_a$ be its transformed vacuum. The exact boost acts on a polar point by

$$
E_t^\pm=E\cosh(2t)
\pm\sqrt{E^2-J^2}\sinh(2t).
\tag{17}
$$

Every transformed vacuum energy is negative, and
$|E_t^\pm|\le |E|e^{2|t|}\le ae^{2T}$.
Also $\|v_w\|_{\rm TV}\le4$.

Assume the strict charge separation

$$
A>ae^{2T}.
\tag{18}
$$

Then, with

$$
B_*=\max(A-1,ae^{2T})<A,
$$

the polar difference has the decomposition

$$
\rho:=v_A-v_w
=\delta_{(-A,0)}+\rho_<,
\qquad
\|\rho_<\|_{\rm TV}\le7,\qquad
\operatorname{supp}_E\rho_<\subset[-B_*,0).
\tag{19}
$$

Since $f_n(-b)$ is positive and increasing for $b\ge0$, (10) gives

$$
\begin{aligned}
\rho(f_n)
&\ge f_n(-A)-7f_n(-B_*)\\
&\ge
\exp\!\left(4\sqrt{\pi An}-O_A(\log n)\right)
-7\exp\!\left(2\pi B_*+4\sqrt{\pi B_*n}\right).
\end{aligned}
\tag{20}
$$

The first exponential strictly dominates. In particular, $\rho(f_n)>0$ eventually and

$$
\boxed{\qquad
\frac{|\rho(f_n)|}{\sqrt{B(f_n)}}\longrightarrow\infty,
\qquad
\rho\notin\mathcal H^*.
\qquad}
\tag{21}
$$

The same proof shows that the canonical vacuum functional $v_A$ itself is unbounded. The result (21) uses only the strict support separation (18); it does not require a density for the boost measure. The equality case $A=ae^{2T}$ is not covered by the isolated-leading-atom argument.

## Scope of the correction theorem

Let $\nu_w$ be the positive primary part of an exactly modular transformed spectrum with vacuum $v_w$. Let $Q_w$ be its rowwise cumulative-floor integer measure, and let $\eta$ be any finite signed measure supported in the physical cone. Write

$$
\sigma_w=Q_w-\nu_w.
$$

The rowwise cumulative functions of $\sigma_w$ have absolute value at most one. Integration by parts and Cauchy–Schwarz, exactly as in [trace quotient](trace-quotient.md), give

$$
|\sigma_w(f)|\le C_w\sqrt{B(f)}.
\tag{22}
$$

Moreover (15) gives

$$
|\eta(f)|\le\frac{\|\eta\|_{\rm TV}}{\sqrt7}\sqrt{B(f)}.
\tag{23}
$$

The same discussion applies to any initialization already known to define a continuous functional on $\mathcal H$, even if it is not represented by a finite-total-variation measure.

Exact modularity of $v_w+\nu_w$ identifies the physical defect with the transformed vacuum as

$$
D_w(f):=v_w(f)+(Q_w+\eta)(f)
=(\sigma_w+\eta)(f)\in\mathcal H^*.
\tag{24}
$$

With the canonical vacuum at (18), the actual defect is instead

$$
D_A(f):=v_A(f)+(Q_w+\eta)(f)
=\rho(f)+(\sigma_w+\eta)(f).
\tag{25}
$$

A bounded functional cannot cancel the growth in (21). Consequently

$$
\boxed{\qquad D_A\notin\mathcal H^*.\qquad}
\tag{26}
$$

Finite physical initialization therefore preserves continuity of the transformed-vacuum defect but cannot restore continuity for the separated canonical vacuum. Equivalently, any correction whose full physical response belongs to the proposed finite-energy Banach chart cannot cancel (25). This is a failure of membership in that source space, not just a missing estimate for the chart's smallness radius.

The conclusion does not exclude canonical restoration by a response outside this chart, a different norm accommodating polar evaluation, or a sufficiently structured infinite change of the positive spectrum. It also does not obstruct rounding an exactly modular input that already has the desired canonical vacuum: in that case the vacuum cancels against its own original primary measure before the bounded-CDF error is estimated.
