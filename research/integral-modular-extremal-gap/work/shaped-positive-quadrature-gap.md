# Positive quadrature above a shaped gap

The actual leading canonical measure admits a positive replacement above the shaped gap that matches a linear number of moments in the shaped-radius coordinate. The same degree works uniformly on every integer-spin row. A fixed positive canonical floor and one prescribed scalar unit atom at the gap can be retained. The other quadrature weights are initially positive real numbers.

For these particular moments, the admissible asymptotic degree is sharp. With $D=\kappa a$, $C=\beta a$, and $n/a\to\alpha$, matching moments through degree $2n-1$ is possible when
$\alpha<\pi(\sqrt\beta-\sqrt\kappa)$ and impossible when the reverse strict inequality holds. At $\kappa=.15$, $\beta=.36$, the critical node-degree coefficient is $.6682219893\ldots$, corresponding to moment degree $1.3364439787\ldots$ times $a$.

This is a positive-moment construction, not an affordable modular initializer. The full inverse cost of the moment residual, including its arithmetic kernel and every spin row, remains to be bounded. Positivity of quadrature alone supplies no such estimate, and no improved spectral gap follows here.

The [entry](../ENTRY.md) was reread in full. The exact canonical density and physical measure are those used in [annulus threshold budget](annulus-threshold-budget.md). The finite Jacobi-matrix characterization of Gaussian quadrature is standard; see [NIST DLMF, Gauss quadrature](https://dlmf.nist.gov/3.5#v) and its eigenvalue formulation in the following subsection. The comparisons and large-charge estimates below are elementary deductions for the actual canonical weight, rather than an assumption about an equilibrium measure. These new deductions await independent review.

## Shaped coordinate and exact weight

For a fixed row $J\in\mathbb Z$, put $j=|J|/a$ and use

$$
v=\frac{\sqrt{E+J}+\sqrt{E-J}}{2\sqrt a},\qquad
\frac Ea=v^2+\frac{j^2}{4v^2},\qquad
v\ge v_j:=\sqrt{j/2}.
\tag{SPQ-1}
$$

The physical square roots are $\sqrt{(E\pm|J|)/a}=v\pm j/(2v)$. Direct differentiation gives the exact reference measure

$$
d\omega_J(E)=\frac{2\,dv}{v}.
\tag{SPQ-2}
$$

Thus $\Omega_C$ ends at the common coordinate $L=\sqrt\beta$, and $\Omega_D$ ends at $d=\sqrt\kappa$ on every old row $v_j\le d$. Rows with $v_j>d$ are already outside the required shaped gap.

For $a>2$, define

$$
A_a=\pi a\bigl(1+\sqrt{1-2/a}\bigr),\qquad
B_a=\pi a\bigl(1-\sqrt{1-2/a}\bigr),\qquad
t_a=2A_a=4\pi a+O(1).
\tag{SPQ-3}
$$

The exact canonical numerator is $\rho_{a,J}^{(1)}(E)=2D_a(E+J)D_a(E-J)$, where
$D_a(s)=\cosh(2\pi\sqrt{as})-\cosh(2\pi\sqrt{(a-2)s})$.
Writing $v_\pm=v\pm j/(2v)$, its row measure in (SPQ-2) has density

$$
d\mu_{a,J}(v)=w_{a,J}(v)\,dv,
\qquad
w_{a,J}(v)=\frac{16}{v}
\prod_{\sigma\in\{+,-\}}
\sinh(A_av_\sigma)\sinh(B_av_\sigma),
\quad v_j<v<L.
\tag{SPQ-4}
$$

In the scalar row this is $16\sinh^2(A_av)\sinh^2(B_av)/v$. Its apparent scalar endpoint singularity is integrable; the density vanishes there.

Set $r=j/(2v^2)\in[0,1)$. Both derivatives $v_+'=1-r$ and $v_-'=1+r$ are nonnegative. Using $\coth s\ge1$ and $s\coth s\ge1$ gives

$$
\begin{aligned}
\partial_v\log w_{a,J}(v)
&\ge2A_a+
\frac{1-r}{v(1+r)}+
\frac{1+r}{v(1-r)}-\frac1v\\
&\ge t_a.
\end{aligned}
\tag{SPQ-5}
$$

Consequently $w_{a,J}(v)e^{-t_av}$ is increasing on each physical row. This estimate is uniform in $J$, including rows whose physical lower endpoint approaches the inner shaped boundary.

## A uniform finite-degree gap bound

For a positive finite measure $\mu$, let $\lambda_n(\mu)$ be the smallest node of its $n$-point Gaussian rule. Its Rayleigh characterization is

$$
\lambda_n(\mu)=
\min_{0\ne p\in\mathbb R_{n-1}[v]}
\frac{\int vp(v)^2\,d\mu(v)}{\int p(v)^2\,d\mu(v)}.
\tag{SPQ-6}
$$

If $d\mu=g\,d\nu$ with $g$ increasing, the quotient for every fixed $p$ is at least its value for $\nu$: this is the nonnegative covariance of $v$ and $g(v)$ in the probability measure proportional to $p^2d\nu$. Taking the minimum preserves the inequality. By (SPQ-5), the canonical smallest node is therefore at least that for $e^{t_av}dv$ on the same interval $[v_j,L]$.

Shift $s=L-v$. The comparison measure becomes $e^{-t_as}ds$ on $[0,L-v_j]$. For every polynomial, truncating the full exponential measure on $[0,\infty)$ lowers its mean of $s$. The largest Gaussian node for the truncated measure is consequently at most $z_n/t_a$, where $z_n$ is the largest zero of the ordinary Laguerre polynomial $L_n$.

The Laguerre Jacobi matrix has diagonal entries $2k+1$ and off-diagonal magnitudes $k+1$, for $k=0,\ldots,n-1$. Its row sums give $z_n<4n$. Hence, uniformly on every old physical row,

$$
\boxed{\lambda_n(\mu_{a,J})
\ge L-\frac{z_n}{t_a}
>L-\frac{4n}{t_a}.}
\tag{SPQ-7}
$$

In particular, if $n/a\to\alpha$ and

$$
\alpha<\alpha_{\kappa,\beta}
:=\pi(\sqrt\beta-\sqrt\kappa),
\tag{SPQ-8}
$$

all quadrature nodes lie strictly above $d=\sqrt\kappa$, with one fixed positive coordinate margin, for all sufficiently large charges. Gaussian quadrature gives positive weights and exact row moments through degree $2n-1$.

The condition refers to polynomials in $v$, not in $E$. At $\kappa=.15$, $\beta=.36$,

$$
\alpha_{\kappa,\beta}=.668221989361\ldots,
\qquad
2\alpha_{\kappa,\beta}=1.336443978723\ldots.
\tag{SPQ-9}
$$

## Sharp scalar edge without a varying-weight theorem

The scalar row makes (SPQ-8) asymptotically sharp. First consider the exponential measure $e^{t_av}dv$ on a fixed interval $[v_0,L]$. If $n/a\to\alpha<\pi(L-v_0)$, then

$$
\lambda_n\bigl(e^{t_av}dv|_{[v_0,L]}\bigr)
\longrightarrow L-\frac\alpha\pi.
\tag{SPQ-10}
$$

Here is an elementary justification of the truncation step. In the variable $x=t_a(L-v)$, the full weight is $e^{-x}dx$ and the truncation is at $T_a=t_a(L-v_0)$. For every polynomial $p$ of degree below $n$ and integer $m\ge1$, the finite Laguerre Jacobi matrix bounds give

$$
\int_{T_a}^{\infty}p(x)^2e^{-x}\,dx
\le\left[\frac{4(n+m)}{T_a}\right]^m
\int_0^\infty p(x)^2e^{-x}\,dx.
\tag{SPQ-11}
$$

Indeed, dominate the tail by $T_a^{-m}\int x^mp^2e^{-x}dx$ and evaluate the latter using multiplication by $x$ on the finite Laguerre space through degree $n+m-1$. Choosing $m$ proportional to $a$, with $\alpha+m/a<\pi(L-v_0)$, makes the bound exponentially small, uniformly over the whole degree-$n-1$ polynomial space. The first-moment tail has the same bound with an additional $O(a)$ factor. Full and truncated largest Rayleigh quotients therefore differ by $O(a)e^{-ca}$ for some $c>0$.

Finally $z_n/n\to4$: the upper bound follows from the Jacobi row sums, and a vector supported on the last $m_n$ consecutive indices, with $m_n\to\infty$ and $m_n/n\to0$, gives the matching lower Rayleigh quotient. Scaling back proves (SPQ-10).

For the scalar canonical weight, (SPQ-5) supplies the lower limit $L-\alpha/\pi$. For an upper limit, choose any fixed $0<v_0<L-\alpha/\pi$. On $[v_0,L]$, the exact logarithmic derivative also obeys
$\partial_v\log w_{a,0}\le t_a+K(v_0)$ with a constant independent of $a$. Thus $w_{a,0}e^{-(t_a+K)v}$ is decreasing there. Removing $[0,v_0)$ raises every polynomial Rayleigh mean, while the decreasing-ratio covariance comparison bounds the resulting minimum above by the exponential rule with slope $t_a+K$. Equation (SPQ-10) applies to that rule as well. Therefore

$$
\boxed{
\frac na\to\alpha<\pi L
\quad\Longrightarrow\quad
\lambda_n(\mu_{a,0})\longrightarrow L-\frac\alpha\pi.}
\tag{SPQ-12}
$$

For any measure supported on $[d,L]$ that matches the canonical moments through degree $2n-1$, every polynomial $p$ of degree below $n$ must satisfy
$\int(v-d)p^2\,d\mu_{a,0}\ge0$.
By (SPQ-6), this is impossible when $\lambda_n(\mu_{a,0})<d$. Equation (SPQ-12) consequently excludes every fixed $\alpha>\alpha_{\kappa,\beta}$ below $\pi L$. Larger degrees are excluded by applying the same obstruction to a smaller degree subsequence. This necessity allows arbitrarily many positive nodes or a continuous representing measure; it is not restricted to Gaussian rules. No assertion is made at the exact transition coefficient.

## A canonical floor and a protected unit

Choose a degree coefficient strictly below (SPQ-8). For some fixed $\delta>0$ and all sufficiently large $a$, (SPQ-7) gives, uniformly in every old row,

$$
\int(v-d)p^2\,d\mu_{a,J}
\ge2\delta\int p^2\,d\mu_{a,J}
\qquad(\deg p<n).
\tag{SPQ-13}
$$

Fix $0<\varepsilon<\min\{1,\delta/(L-d)\}$. Subtract the desired floor $\varepsilon\mathbf1_{[d,L]}\mu_{a,J}$ from each old row's moment functional. On the scalar row subtract in addition one unit evaluation at $v=d$. Denote the resulting functional by $\mathcal F_{a,J}$, through degree $2n-1$.

Its lower localizing form remains strictly positive:

$$
\mathcal F_{a,J}((v-d)p^2)
\ge\delta\int p^2\,d\mu_{a,J}>0.
\tag{SPQ-14}
$$

The unit evaluation contributes zero to this expression. The upper localizing form $\mathcal F_{a,J}((L-v)p^2)$ is positive on nonzero rows because at most the fraction $\varepsilon$ of a positive measure was removed.

The scalar unit is also harmless for the upper form. Take a fixed interval around $d$ lying strictly inside $(0,L)$. There the exact canonical density is at least $e^{ca}$ for some $c>0$ and all large $a$. The elementary polynomial point-evaluation bound on that interval gives
$|p(d)|^2\le\operatorname{poly}(n)e^{-ca}\int(L-v)p^2\,d\mu_{a,0}$.
Thus subtracting $(L-d)|p(d)|^2$ leaves the upper form strictly positive. The sum of the two localizing forms also proves $\mathcal F_{a,J}(p^2)>0$.

Construct the finite multiplication matrix on polynomials of degree below $n$ with this positive inner product. The two localizing inequalities put all its eigenvalues strictly in $(d,L)$. Its Jacobi spectral measure gives a positive $n$-node rule $\pi_{a,J}$, supported there, representing $\mathcal F_{a,J}$ through degree $2n-1$. Consequently the actual positive row target

$$
\boxed{
\widehat\mu_{a,J}
=\varepsilon\mathbf1_{[d,L]}\mu_{a,J}
+\pi_{a,J}
+\mathbf1_{J=0}\delta_d
}
\tag{SPQ-15}
$$

matches every canonical row moment of degree at most $2n-1$. It has no measure below the shaped gap, retains the fixed canonical floor above it, and has exactly the prescribed unit scalar atom at the gap; all other quadrature nodes are strictly higher. On rows with $v_j>d$, simply leave the positive canonical measure unchanged. Thus the full-band target includes every physical integer spin and has $O(a^2)$ additional positive atoms on the old rows.

## Scope of the replacement

The construction matches the actual leading canonical measure, including its exact vacuum null factors, rather than the bare exponential approximation. Its quadrature weights are positive real numbers, and the full MWK remainder has not been absorbed into the moment problem. The moment residual is a signed finite measure; no Hilbert norm is assigned to its atoms.

Rounding the $O(a^2)$ positive quadrature weights to nonnegative integers changes total variation by only $O(a^2)$, while leaving the prescribed unit untouched. This observation isolates integer weights from the principal inverse-cost question. Any subsequent modular repair must still use the complete ordinary inverse and threshold correction, and must control the resulting full exterior response.

In particular, the source-dependent inverse estimate cannot be replaced by the fact that many moments vanish. For $J\ne0$, the inverse input energy is the rational function $a(v^2+j^2/(4v^2))$; its complex behavior near $v=0$ must be retained in a quadrature-error argument. The scalar and all-spin gap-degree theorem above supplies a concrete positive target and a sharp degree allowance for this coordinate. A below-reserve estimate for its completed residual is the remaining construction problem.
