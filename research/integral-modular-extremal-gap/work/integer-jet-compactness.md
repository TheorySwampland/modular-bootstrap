# Integral completion from self-dual jets alone

For a shifted gap uniformly greater than $1/(4\pi)$ in a compact charge window, an arbitrarily accurate hierarchy of genuine crossing jets at $i$ is already complete for existence of an integral modular spectrum. No additional thermal observation is needed. Odd Laguerre moments supply both compactness and the analytic neighborhood needed to start modular continuation.

This strengthens the [local crossing limit theorem](integer-homogeneous-limit.md), which obtains its initial hot-temperature cap from one off-self-dual sample. The present argument first bounds moments at the self-dual temperature and then obtains a hotter transform for the limit itself. It does not claim uniform hot-temperature control of the approximating spectra. All-level feasibility at a higher gap remains open, and the physical gap bracket is unchanged.

The [entry](../ENTRY.md) was reread in full. Use the full vacuum and actual crossing defect from the local limit theorem, and its elementary positive-Laplace continuation lemma. The Laguerre estimates and the additional compactness argument are given below. No numerical certificate or independent review was commissioned.

## Exact hierarchy

Let $K=[a_-,a_+]\subset(0,\infty)$ be compact and let $g:K\to(0,\infty)$ be continuous, with

$$
g_0=\min_{a\in K}g(a)>\frac1{4\pi}.
\tag{IJC-1}
$$

For every positive integer $N$, consider a finite positive integer measure $\mu_N$ at charge parameter $a_N\in K$, supported on

$$
E\ge\max\{g(a_N),|J|\},\qquad J\in\mathbb Z.
\tag{IJC-2}
$$

Write $x$ for the angular coordinate and define

$$
\begin{aligned}
F_N(x,y)&=\sqrt y\left[V_{a_N}(x,y)
+\int e^{-2\pi yE+2\pi ixJ}\,d\mu_N(E,J)\right],\\
V_a(x,y)&=e^{2\pi ay}
(1-e^{-2\pi y+2\pi ix})(1-e^{-2\pi y-2\pi ix}),\\
\mathcal D_N(x,y)&=F_N(x,y)
-F_N\left(\frac{-x}{x^2+y^2},\frac{y}{x^2+y^2}\right).
\end{aligned}
\tag{IJC-3}
$$

The hypothesis at level $N$ is only

$$
\left|\partial_x^p\partial_y^q\mathcal D_N(0,1)\right|
\le N^{-1}
\qquad(p,q\ge0,\ p+q\le N).
\tag{IJC-4}
$$

**Theorem.** Under (IJC-1), the existence of such finite integer data for every $N$ is equivalent to the existence, at some $a_*\in K$, of an admissible integral modular spectrum with shifted gap at least $g(a_*)$.

Exact finite jet fits are a sufficient special case. The necessity statement uses approximate fits because truncation of an exact spectrum generally does not preserve its jets exactly. The statement concerns genuine crossing with its homogeneous freedom; it imposes no equality to the transformed vacuum alone.

## Odd Laguerre moment

Let $L_n$ be the ordinary Laguerre polynomial,

$$
L_n(u)=\sum_{k=0}^n\binom nk\frac{(-u)^k}{k!},
\qquad
\sum_{n\ge0}L_n(u)z^n
=\frac1{1-z}\exp\left(-\frac{uz}{1-z}\right).
\tag{IJC-5}
$$

For the thermal restriction $F_N(0,y)$, set $y(z)=(1+z)/(1-z)$. Its generating function obeys

$$
\frac{F_N(0,y(z))}{\sqrt{1-z^2}}
=\sum_{n\ge0}z^n
\left[A_{a_N,n}
+\int e^{-2\pi E}L_n(4\pi E)\,d\mu_N\right],
\tag{IJC-6}
$$

where the complete vacuum contribution is

$$
\begin{aligned}
A_{a,n}={}&e^{2\pi a}L_n(-4\pi a)
-2e^{2\pi(a-1)}L_n(4\pi(1-a))\\
&+e^{2\pi(a-2)}L_n(4\pi(2-a)).
\end{aligned}
\tag{IJC-7}
$$

The two null terms coincide only after thermal restriction; both are retained in (IJC-7). The prefactor in (IJC-6) is even in $z$, and $y(-z)=1/y(z)$. Consequently each fixed odd coefficient on its right is a fixed finite linear combination of the actual thermal crossing derivatives through that order. Equation (IJC-4) therefore gives, for every fixed odd $n$,

$$
\int L_n(u)\,d\lambda_N(u)=-A_{a_N,n}+o_N(1),
\qquad
d\lambda_N=(E\mapsto u=4\pi E)_*
\left(e^{-2\pi E}d\mu_N\right).
\tag{IJC-8}
$$

The error tends to zero with $N$ for each fixed $n$. Its coefficient is allowed to depend on $n$; no estimate uniform in a simultaneously growing derivative order is needed in the compactness argument.

Since $L_1(u)=1-u$ and $u\ge u_0=4\pi g_0>1$, the first equation in (IJC-8) bounds the total tilted mass:

$$
\limsup_{N\to\infty}\lambda_N([0,\infty))
\le\frac{\sup_{a\in K}|A_{a,1}|}{u_0-1}<\infty.
\tag{IJC-9}
$$

Choose a fixed $M$ larger than this bound and discard finitely many indices, so that every retained $\lambda_N$ has mass at most $M$. This gives the first compactness cap directly at $y=1$.

## Uniform factorial moment bound

Two elementary estimates suffice. First, every zero of $L_n$ lies in $(0,4n)$. Indeed, its zeros are the eigenvalues of the $n\times n$ symmetric Jacobi matrix with diagonal $2k+1$, $0\le k<n$, and off-diagonal $k+1$, $0\le k<n-1$, by the three-term recurrence. Its positivity follows from Laguerre orthogonality, or its bidiagonal factorization. Every absolute row sum is less than $4n$, so the eigenvalue bound follows. For odd $n$ and $u\ge8n$, its leading coefficient and real roots give

$$
-L_n(u)=\frac1{n!}\prod_{k=1}^n(u-r_{n,k})
\ge\frac{u^n}{2^n n!}.
\tag{IJC-10}
$$

Second, on $0\le u\le8n$, the coefficient formula gives

$$
|L_n(u)|\le\sum_{k\ge0}\frac{(nu)^k}{(k!)^2}
\le e^{2\sqrt{nu}}\le e^{6n}.
\tag{IJC-11}
$$

The middle inequality follows by comparing the even terms of $e^{2\sqrt{nu}}$: $\binom{2k}{k}\le4^k$ implies $(nu)^k/(k!)^2\le(2\sqrt{nu})^{2k}/(2k)!$. Also, Cauchy's estimate on $|z|=1/2$ in (IJC-5) gives

$$
|L_n(u)|\le2^{n+1}e^{|u|},
\qquad
\sup_{a\in K}|A_{a,n}|\le C_K2^n
\tag{IJC-12}
$$

for a finite constant depending only on the compact charge window. The signed polar arguments are included in this estimate.

Split the odd moment at $u=8n$. From (IJC-8)--(IJC-11),

$$
\begin{aligned}
\int_{u\ge8n}u^n\,d\lambda_N
&\le2^n n!\left[C_K2^n+Me^{6n}+o_N(1)\right],\\
\int_{u<8n}u^n\,d\lambda_N
&\le M(8n)^n\le M(8e)^n n!.
\end{aligned}
\tag{IJC-13}
$$

Thus, with $B_K=C_K+2M$, a convenient nonoptimal bound is

$$
\boxed{\limsup_{N\to\infty}\int u^n\,d\lambda_N
\le B_K n!1000^n\qquad(n\ge1\text{ odd}).}
\tag{IJC-14}
$$

The constant $1000$ simply exceeds $4$, $2e^6$ and $8e$. Its size is immaterial; it supplies a positive analytic radius independent of the moment order. The limit superior is taken separately for each fixed $n$.

## Integral limit and jet passage

The mass bound in (IJC-9) gives a uniform count bound below every finite energy. Pass to a subsequence with $a_N\to a_*$ and with the positive integer measures $\mu_N$ converging vaguely on every compact physical band. Only finitely many integer-spin rows meet each such band. The limit $\mu_*$ is therefore a locally finite integer counting measure, supported on $E\ge\max\{g(a_*),|J|\}$. Collisions add integer masses; escape to infinity creates no fractional or continuous mass on a bounded band.

Fatou's lemma transfers (IJC-14) to $\lambda_*$, the same thermal tilt of the limiting measure. Moreover, every fixed polynomial moment converges, not just its lower bound: choose an odd integer $n$ strictly larger than its degree $r$ and use

$$
\int_{u>R}u^r\,d\lambda_N
\le R^{r-n}\int u^n\,d\lambda_N.
\tag{IJC-15}
$$

The right side tends uniformly to zero as $R\to\infty$ along sufficiently large $N$. Since $|J|\le E$, the same argument controls mixed energy-spin moments. Every fixed crossing derivative at $i$ is a polynomial in $E,J$ times $e^{-2\pi E}$, plus its continuous vacuum term. Therefore (IJC-4) passes to the limit exactly.

The factorial bound also creates a genuine hot-temperature neighborhood for this limit. For even $r$, use $u^r\le1+u^{r+1}$ and apply (IJC-14) to the odd exponent $r+1$. Monotone convergence of the exponential series then yields

$$
\int e^{su}\,d\lambda_*<\infty
\quad(0<s<1/1000),
\qquad
P_*(0,t_*)<\infty,
\quad t_*=1-1/1000<1.
\tag{IJC-16}
$$

For the displayed choice of $t_*$, the exponential-series parameter is $s=(1-t_*)/2=1/2000$. This is a bound for the limit; no exchange of the two limits in (IJC-14) is used to assert exponential integrability of the original sequence at $t_*$.

The limiting Fourier-Laplace transform is now holomorphic on a two-variable tube with $\operatorname{Re}y-|\operatorname{Im}x|>t_*$. Its crossing defect is real analytic near $i$, and all its Taylor coefficients vanish by the moment argument. It therefore vanishes on a neighborhood of $i$. The positive-Laplace lemma in the local crossing theorem extends thermal convergence to every $y>0$: a positive convergence abscissa would be singular, whereas reciprocity would analytically continue through it. Real-analytic uniqueness then gives full $S$ invariance on the upper half-plane. Integer spin gives $T$ invariance.

The vacuum coefficient remains one, and the limit cannot be empty because the vacuum alone fails thermal reciprocity. Positive gap, local finiteness and thermal summability give all remaining admissibility conditions. This proves sufficiency. Necessity follows by truncating any exact integral spectrum far enough to approximate the finitely many derivatives at each level; all polynomial energy-spin factors are dominated by thermal convergence. The theorem follows.

## Consequence for the asymptotic problem

At every fixed candidate slope $s>1/12$, the required shifted gap is $g(a)=s(12a+1)-a$, so (IJC-1) holds on every sufficiently large compact charge window. In such a window, the mixed jet hierarchy at the single self-dual point is an exact existence criterion. If no admissible spectrum has that gap anywhere in the window, some finite approximate jet level must be infeasible. The proof supplies no bound on that exclusion order.

For a lower-slope construction, the required order of limits remains

$$
\text{all jet orders within each fixed compact charge window},
\qquad\text{then windows escaping to infinity}.
\tag{IJC-17}
$$

The existing [linear-order integer witnesses](self-dual-grid-frame.md) still do not satisfy this condition: their known charge requirement grows with observation order. Neither the new factorial moment bound nor the loss of the extra cap sample interchanges these quantifiers. The new result closes the integer and analytic limit step using only genuine local crossing data; it does not establish the all-order feasibility needed to determine $\gamma_{\mathbb Z}$.
