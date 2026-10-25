# Fixed cold-window polynomials do not lower the entry cost

A positive multiplicative deformation of the canonical profile can add cold mass and deplete neighboring canonical mass, yet still retain the full canonical-floor energy rate. This occurs for every fixed-degree polynomial in one sufficiently concentrated cold window. A finite combination of the exact physical soft-window tests annihilates the proposed redistribution and detects the missing inner canonical mass.

The result excludes this specific comparison family, including a positive window-square profile. It does not obstruct unrestricted canonical redistribution or prove a lower bound for the zero-floor obstacle. A degree growing with charge or a different spatial family remains outside the statement.

The [entry](../ENTRY.md) was reread in full. The forcing reduction is [homogeneous canonical obstacle reduction](homogeneous-canonical-obstacle-reduction.md); the endpoint calculation and exact soft tests are from [canonical-floor entry obstruction](canonical-floor-entry-obstruction.md). The inverse upper bound uses [canonical comparison](canonical-comparison-obstacle-envelope.md) and the full directional bound in [shaped inversion](shaped-inverse.md). No spin, scalar rank, arithmetic or threshold term is removed. These new deductions await independent review. No numerical work or old certificate was repeated.

## A positive family allowing both signs of redistribution

Fix

$$
\kappa=\frac3{20},\qquad d=\frac14,\qquad\beta=\frac9{25},
\qquad D=\kappa a,\quad B=da,\quad C=\beta a,
\qquad A=\Omega_B\setminus\Omega_D.
\tag{CWP-1}
$$

Use the rescaled, cold-truncated order-32 window $K_{a,b}$ of the canonical-floor note. Choose $\ell=4/25$, so
$\kappa<\ell<\kappa/(1-\kappa)$, and define on $A$

$$
W_a(E)=\frac{K_{a,\ell}(E)}{K_{a,\ell}(D)},
\qquad
c_0=2\pi\sqrt{\frac\ell{\ell-\kappa}}=8\pi,
\qquad
A_\kappa=\frac{2\pi}{\sqrt\kappa}<c_0.
\tag{CWP-2}
$$

For all sufficiently large charges, $0\le W_a\le1$ on $A$; it decreases on $D\le E<\ell a$ and vanishes thereafter. Fix a degree bound $N$, independent of charge. Consider

$$
p_a=\rho_a^{(1)}P_a(W_a),
\qquad
P_a(z)=1+\sum_{k=1}^N\alpha_{a,k}z^k,
\qquad P_a(z)\ge0\quad(0\le z\le1).
\tag{CWP-3}
$$

Thus $p_a\ge0$ on the entire constrained annulus. In particular, $P(z)=(1-tz)^2$ with fixed $t>2$ adds canonical mass near $E=D$ and removes it where $0<tW_a<2$. It satisfies the qualitative addition-and-depletion requirement of the canonical-floor obstruction.

Let $\eta[p_a]$ be the minimum admitted ordinary correction giving exactly this retained profile, for either the actual problem or its homogeneous canonical reduction. The claim is

$$
\boxed{
\liminf_{a\to\infty}a^{-1}\log\sqrt{Q(\eta[p_a])}
\ge\Lambda,
\qquad
\Lambda=4\pi\left[\sqrt\kappa+\sqrt{d(d-\kappa)}\right]>2\pi.}
\tag{CWP-4}
$$

The lower bound allows arbitrary charge dependence of the coefficients. If $\max_k|\alpha_{a,k}|\le e^{o(a)}$, the upper bound matches (CWP-4), so the rate is exactly $\Lambda$. Positivity is used to make this an admissible comparison family; the lower-bound test actually applies to every profile of the algebraic form (CWP-3).

## Endpoint transform of the redistribution

For a test cutoff $b\in(b_*,d)$, where $b_*=\kappa/(1-\kappa)$, set

$$
c_b=2\pi\sqrt{\frac b{b-\kappa}}<A_\kappa,
\qquad
\Psi(c)=\frac{c^{-1/2}}{A_\kappa-c},
\qquad
\Phi(t)=\frac{t^{-1/2}}{t-A_\kappa}\quad(t>A_\kappa).
\tag{CWP-5}
$$

Let $C_\kappa>0$ be the common endpoint constant in the canonical-floor note and put
$N_a=C_\kappa a^{-1/2}e^{4\pi\sqrt\kappa\,a}$.
That note proves, with the full spin sum retained,

$$
I_a(b):=\int_{\Omega_D}K_{a,b}\rho_a^{(1)}\,d\omega,
\qquad
\frac{I_a(b)}{N_aK_{a,b}(D)}\longrightarrow\Psi(c_b).
\tag{CWP-6}
$$

The corresponding annulus moments of the proposed redistribution obey

$$
M_{a,k}(b):=
\frac{\int_AK_{a,b}\rho_a^{(1)}W_a^k\,d\omega}
{N_aK_{a,b}(D)}
\longrightarrow\Phi(c_b+kc_0),
\qquad 1\le k\le N.
\tag{CWP-7}
$$

To derive (CWP-7), use the physical shaped coordinate $r=(E+\sqrt{E^2-J^2})/2$, and set $r=D+u$, $J=\sqrt a\,v$. The dominant endpoint has $u\ge0$, and

$$
\begin{aligned}
\rho_a^{(1)}(E,J)&\sim q_\kappa e^{4\pi\sqrt\kappa\,a+A_\kappa u},\\
\frac{K_{a,b}(E)}{K_{a,b}(D)}
&\longrightarrow e^{-c_b[u+v^2/(4\kappa)]},\\
W_a(E)^k&\longrightarrow e^{-kc_0[u+v^2/(4\kappa)]}.
\end{aligned}
\tag{CWP-8}
$$

The $u$ integral gives $(c_b+kc_0-A_\kappa)^{-1}$, the Gaussian spin integral gives $(c_b+kc_0)^{-1/2}$, and the remaining constant is the same $C_\kappa$. There is an integrable uniform majorant: $c_0>A_\kappa$, and the logarithmic action becomes strictly more decreasing with increasing energy. Outside a fixed endpoint neighborhood there is a strict action gap. The physical spin sum is therefore treated by the same Gaussian Riemann-sum argument as (CWP-6), without a scalar-row replacement.

## An exact finite separator

The $N$ functions $\Phi(c+kc_0)$ are linearly independent. For example, their expansions at large positive $c$ have coefficients that are polynomials in $k$ of successive degrees, with nonzero leading coefficients; the first $N$ equations reduce to a Vandermonde system. Their span cannot contain $\Psi(c)$ on any open interval in $(0,A_\kappa)$: each shifted $\Phi$ is analytic at $c=A_\kappa$, while $\Psi$ has a pole there.

Consequently, in every interval of cutoffs immediately below $d$, one can select $N+1$ fixed values $b_i$ such that the augmented evaluation matrix with columns $\Phi(c_{b_i}+kc_0)$ and $\Psi(c_{b_i})$ is nonsingular. By (CWP-6)--(CWP-7), for all sufficiently large charges there are bounded real coefficients $\lambda_{a,i}$, converging to a fixed vector, such that

$$
\sum_{i=1}^{N+1}\lambda_{a,i}M_{a,k}(b_i)=0
\quad(1\le k\le N),
\qquad
\sum_{i=1}^{N+1}\lambda_{a,i}
\frac{I_a(b_i)}{N_aK_{a,b_i}(D)}\longrightarrow1.
\tag{CWP-9}
$$

These are exact finite-charge annihilation equations. Thus the test

$$
V_a(E)=\sum_{i=1}^{N+1}
\lambda_{a,i}\frac{K_{a,b_i}(E)}{K_{a,b_i}(D)}
\tag{CWP-10}
$$

has $\langle V_a,p_a-\rho_a^{(1)}\rangle_A=0$ for every coefficient vector in (CWP-3), even when its entries grow with charge. No asymptotic expansion has been multiplied by uncontrolled polynomial coefficients.

Write $h_b(\kappa)=4\pi\sqrt{b(b-\kappa)}$ and $h_{\min}=\min_i h_{b_i}(\kappa)$. The exact full-operator soft-window estimate gives, for every admitted correction $\eta$,

$$
|\langle V_a,P\eta\rangle_A|
\le e^{-h_{\min}a+o(a)}\sqrt{Q(\eta)}.
\tag{CWP-11}
$$

The complete forcing identity in the canonical-floor note, including its threshold and protected atom, gives

$$
\langle V_a,f-\rho_a^{(1)}\rangle_A
=N_a(1+o(1))
+O\!\left(e^{[R_\kappa-h_{\min}]a+o(a)}\right).
\tag{CWP-12}
$$

Choose the cutoffs close enough to $d$ that $4\pi\sqrt\kappa+h_{\min}>R_\kappa$. The error is then smaller than the displayed leading term. Since $p_a=f+P\eta[p_a]$ and (CWP-10) annihilates its canonical deviation, (CWP-11)--(CWP-12) imply a root-energy lower rate $4\pi\sqrt\kappa+h_{\min}$. The cutoffs can approach $d$ after the charge limit, proving (CWP-4). The same conclusion for the reduced problem follows either from its own forcing identity or from the exact restoration bound, whose rate is $\pi\sqrt2<\Lambda$.

The test $V_a$ is signed. It annihilates this comparison family and is not a nonnegative separator of the unrestricted positive cone. This is why the argument is not a zero-floor entry obstruction.

## Matching upper bound and consequence

Suppose the polynomial coefficients are subexponential. The profile $\rho_a^{(1)}$ itself has correction root-energy upper rate $\Lambda$. Each additional term $\rho_a^{(1)}W_a^k$ is supported where $D\le E\le\ell a$. In the complete directional inverse estimate its action is at most

$$
4\pi\sqrt s
+k[h_\ell(s)-h_\ell(\kappa)]
+4\pi\sqrt{d(d-s)},
\qquad \kappa\le s\le\ell.
\tag{CWP-13}
$$

Its derivative is strictly negative: the derivative of the canonical term is at most $A_\kappa$, whereas the first window factor alone has derivative at most $-c_0<-A_\kappa$; the inverse term also decreases. Hence its maximum occurs at $s=\kappa$ and equals $\Lambda$. The normalized threshold price obeys the same bound after the compact anchor is included. The finite sum therefore has root-energy upper rate $\Lambda$, proving equality for the stated family.

The window square is a concrete positive redistribution satisfying both required signs, but it does not lower the entry cost. More generally, fixed polynomial complexity in this concentrated window cannot reproduce the continuum of removed-head endpoint moments. A successful construction needs additional asymptotic freedom, such as growing degree or a different distribution over the annulus; the present argument gives no sufficient estimate for either possibility.
