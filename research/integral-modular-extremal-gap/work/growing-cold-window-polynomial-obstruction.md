# A quantitative degree range for the cold-window obstruction

The fixed-degree obstruction extends to every explicitly specified degree sequence

$$
N(a)^2\log(N(a)+1)=o(\log a).
\tag{GCW-1}
$$

For example, $N(a)=\lfloor(\log a)^{1/3}\rfloor$ is allowed. Every nonnegative profile $p_a=\rho_a^{(1)}P_a(W_a)$ from the cold-window construction, with $P_a(0)=1$ and degree at most $N(a)$, still has correction root-energy lower rate $\Lambda>2\pi$. Arbitrary charge dependence of its coefficients is allowed in the lower bound. Subexponential coefficients give the matching upper rate $\Lambda$.

This is a quantitative extension for the same restricted family, not an obstruction to the unrestricted zero-floor problem. The test remains signed. The [entry](../ENTRY.md) was reread in full; the notation and physical identities are those of [the cold-window polynomial obstruction](cold-window-polynomial-obstruction.md), whose full-spin endpoint calculation uses [the canonical-floor note](canonical-floor-entry-obstruction.md). Only new matrix and uniform-error estimates are proved here. No helper, numerical run or old certificate was used. These deductions await independent review.

## Fixed parameter interval

Retain $\kappa=.15$, $d=.25$, $\ell=.16$, $c_0=8\pi$, and put

$$
A=2\pi/\sqrt\kappa,
\qquad c_d=\pi\sqrt{10},
\qquad
\Phi_k(c)=\frac{(c+kc_0)^{-1/2}}{c+kc_0-A},
\qquad
\Psi(c)=\frac{c^{-1/2}}{A-c}.
\tag{GCW-2}
$$

Choose a fixed small interval $I=[m-r,m+r]\subset(c_d,A)$. It may be chosen arbitrarily close to $c_d$, and we require $m>A/2$. Under $c=c_b$, this corresponds to a fixed interval of test cutoffs strictly below $d$ and above $b_*$. All constants below can depend on this fixed interval; none depend on $N$ or charge.

## Quantitative conditioning of the shifted columns

For $t>A$, the elementary Laplace representation is

$$
\frac{t^{-1/2}}{t-A}
=\int_0^\infty w(s)e^{-ts}\,ds,
\qquad
w(s)=\frac1{\sqrt\pi}\int_0^s(s-u)^{-1/2}e^{Au}\,du>0.
\tag{GCW-3}
$$

For $N\ge2$, choose equispaced $c_i=c_-+(i-1)\Delta/(N-1)$ in $I$, and let $A_N=(\Phi_k(c_i))_{i,k=1}^N$. Andréief's determinant identity writes its determinant as an integral of two Vandermonde determinants, in $x_j=e^{-\Delta s_j/(N-1)}$ and $z_j=e^{-c_0s_j}$, with positive weight $w(s_j)e^{-c_-s_j}z_j$. Their signs agree on ordered $s_j$.

Restrict the ordered integral to disjoint cells of width $1/(4N)$ centered at $1+j/N$, $j=1,\ldots,N$. All weights are bounded below by a fixed positive constant. For $i<j$, the mean-value theorem gives $|x_i-x_j|\ge c(j-i)/N^2$ and $|z_i-z_j|\ge c(j-i)/N$. Integrating this one positive region proves

$$
\boxed{
|\det A_N|\ge e^{-C_I N^2\log(N+1)},
\qquad
\|A_N^{-1}\|_\infty\le e^{C'_I N^2\log(N+1)}.}
\tag{GCW-4}
$$

The cofactor bound for the second inequality uses only the uniform boundedness of the entries and $N!$ determinant expansion. The case $N=1$ is absorbed by increasing the constants. In particular, no sign assertion about the augmented matrix containing $\Psi$ is needed.

## A quantitative separator for the pole

Let $\mathcal C_j$ be the degree-$j$ Chebyshev coefficient functional on $I$, normalized so that $\|\mathcal C_j\|\le2$ in the supremum norm. The pole $c=A$ has Bernstein parameter $\rho_p>1$. Since $m>A/2$, that pole is closer to $I$ than the branch point $c=0$. All shifted $\Phi_k$ are analytic on a still larger common ellipse: their closest pole is $A-c_0<0$ and $\operatorname{Re}(c+kc_0)>A$ on a suitable fixed ellipse.

Consequently fixed parameters $\rho_p<\rho_0<\rho_1$ can be chosen such that

$$
|\mathcal C_j\Phi_k|\le C\rho_1^{-j}\quad(k\ge1),
\qquad
\mathcal C_j\Psi=C_p\rho_p^{-j}+O(\rho_0^{-j}),
\quad C_p>0.
\tag{GCW-5}
$$

For the second formula, subtract $A^{-1/2}/(A-c)$ from $\Psi$. The difference is analytic at $A$ and on the smaller ellipse of parameter $\rho_0$. The remaining simple pole has its explicit positive Chebyshev coefficient, obtained by expanding $(A-m-r\cos\theta)^{-1}$ as a geometric Fourier series. This proves a quantitative separation, rather than inferring one from qualitative analytic continuation.

Set $j=\lceil C_1N^2\log(N+1)\rceil$, with $C_1$ sufficiently large. Let $b_j=(\mathcal C_j\Phi_k)_{k=1}^N$, set $t_j=b_jA_N^{-1}$, and define

$$
L_N=\mathcal C_j-\sum_{i=1}^N(t_j)_i\operatorname{ev}_{c_i}.
\tag{GCW-6}
$$

Then $L_N\Phi_k=0$ exactly. Equations (GCW-4)--(GCW-5), with $C_1$ enlarged if necessary, imply

$$
\boxed{
\|L_N\|\le3,
\qquad |L_N\Psi|\ge e^{-C_2N^2\log(N+1)}.}
\tag{GCW-7}
$$

Indeed the correction term is bounded by $e^{C'_IN^2\log(N+1)}O(N\rho_1^{-j})$, whereas the pole coefficient has size $C_p\rho_p^{-j}$. Their ratio tends to zero after choosing $C_1$ using $\rho_1/\rho_p>1$. The analytic remainder is smaller for the same reason.

This also gives a quantitative ordinary augmented evaluation determinant: integrating its final row against the Chebyshev coefficient measure gives $\det A_N\,L_N\Psi$. Therefore at some point of $I$ its absolute determinant is at least $\tfrac12e^{-C_3N^2\log(N+1)}$. The bounded functional (GCW-6) is more convenient for the physical test and avoids choosing that extra point.

## Uniform finite-charge endpoint error

Let $M_{a,k}(c)$ and $\Psi_a(c)$ denote the exact normalized annulus and inner-head moments in CWP-6--7, with $b=b(c)$. Uniformly for $c\in I$ and $1\le k\le\sqrt{\log a}$,

$$
\sup_I|\Psi_a-\Psi|
+\max_{k\le\sqrt{\log a}}\sup_I|M_{a,k}-\Phi_k|
\le C_Ia^{-1/4}
\quad\text{for all sufficiently large }a.
\tag{GCW-8}
$$

Here is a quantitative version of the endpoint argument. In the scaled coordinates $r=D\pm u$, $J=\sqrt a\,v$, first restrict to $u+v^2\le K\log a$. The fixed-order Bessel expansions, the canonical null factors and the physical Jacobian have relative errors bounded by $a^{-1/2}$ times a fixed power of $\log a$ on this region. Raising the normalized fast-window ratio to the $k$th power adds at most another polynomial factor in $k$ and $\log a$; specifically its logarithmic Taylor error is $O(k(1+u+v^2)^2/a)$. Thus these errors are still $a^{-1/2}$ times a fixed power of $\log a$ for the stated range of $k$.

The spin Riemann sum has mesh $a^{-1/2}$. Its error is bounded by this mesh times the integrated first derivative in $v$; the Gaussian weights and their first derivatives have only polynomial dependence on $k$. This again gives $a^{-1/2}$ times a fixed power of $\log a$. Outside the displayed region, the strict endpoint slope and Gaussian decay are uniform in $c\in I$ and $k\ge1$, since $c_0>A$; for the inner head use the fixed margin $A-\max I>0$. Choose the fixed $K$ large enough that these tails are $O(a^{-2})$. Regions a fixed macroscopic distance from the endpoint have an exponential action gap. The same estimates for the inner head use $k=0$ and the opposite sign of $u$. Combining these bounds yields (GCW-8), with room in the power $1/4$. Arbitrarily short physical top rows lie outside this dominant region and do not affect the uniform estimate.

## Exact annihilation with growing degree

Replace every $\Phi_k$ in (GCW-6), including the evaluation matrix and Chebyshev coefficients, by its exact finite-charge function $M_{a,k}$; call the resulting functional $L_{a,N}$. By (GCW-1), the matrix perturbation in (GCW-8) times the inverse bound in (GCW-4) is $a^{-1/4+o(1)}$. Therefore the finite matrix is invertible for all sufficiently large charges. The same estimates and (GCW-7)--(GCW-8) give

$$
L_{a,N}M_{a,k}=0\quad(1\le k\le N),
\qquad
\|L_{a,N}\|\le4,
\qquad
|L_{a,N}\Psi_a|\ge e^{-C_4N^2\log(N+1)}=a^{-o(1)}.
\tag{GCW-9}
$$

The error $a^{-1/4+o(1)}$ is smaller than the displayed separation. Exact annihilation is performed before pairing with the polynomial coefficients, so those coefficients need no uniform bound for the lower-bound argument.

Apply this bounded signed measure in $c$ to the physical windows $K_{a,b(c)}(E)/K_{a,b(c)}(D)$. The resulting test annihilates $p_a-\rho_a^{(1)}$ exactly. Its full physical form norm is at most $e^{-h_{\min}a+o(a)}$, where $h_{\min}=\min_{c\in I}h_{b(c)}(\kappa)$; the uniform soft-window estimate and bounded total variation justify the integral of tests. Its forcing pairing has magnitude at least
$C_\kappa a^{-1/2}e^{4\pi\sqrt\kappa\,a-C_4N^2\log(N+1)}$,
up to the smaller complete-source error already retained in CWP-12. The correction root-energy lower rate is therefore $4\pi\sqrt\kappa+h_{\min}$. Taking fixed intervals $I$ successively closer to $c_d$ after the charge limit gives $\Lambda$.

For subexponential polynomial coefficients, the upper action estimate in CWP-13 remains uniform: powers of its fixed window prefactors cost at most $e^{O(N\log a)}=e^{o(a)}$, and the maximum action stays at the cold endpoint. Thus the attained rate is still $\Lambda$ in the explicit degree regime (GCW-1). This leaves substantially faster degree growth and different positive redistribution families unresolved.
