# Quantitative full-spin derivative barrier

Date: 2026-10-20. Status: derived in this exploration; the new quantitative argument has not had an independent proof review.

The accepted universal upper bound remains

\[
\gamma_{\mathbb Z}\le \frac{116837}{10^6}=0.116837.
\]

This follows directly from the [accepted upper-bound report](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md), including its stated HMR positive-kernel premise. Nothing below improves that number. Instead, the result below extends the earlier [fixed finite-jet barrier](../../modular-bootstrap-kappa-bound-2/work/universal-obstruction/finite-jet-barrier.md) to an explicit derivative order growing logarithmically with central charge. It applies to the full two-variable jet, retains exact integer multiplicities and spins, and gives one charge threshold uniform over the stated range of derivative orders.

The subsequent [linear-order construction](linear-jet.md) strengthens this derivative range to $N\le\epsilon(\kappa)a$, with the explicit range $N\le a/50$ at $\kappa=1/2$. The Gaussian argument here is retained as a separate, simpler quantitative mechanism.

## Statement

Write \(a=(c-1)/12\), and let \(0<\kappa<1\) be fixed. There is \(a_0(\kappa)\) such that, for every real \(a\ge a_0(\kappa)\) and every integer

\[
1\le N\le \frac{\log a}{40},
\tag{1}
\]

there is a finite Virasoro character sum with these properties:

* The vacuum has multiplicity one.
* Every nonvacuum primary has positive integer multiplicity, integer spin, and \(h,\bar h\ge a/2\).
* The first primary has exactly \(\Delta_1=(1+\kappa)a\), with multiplicity one at the gap.
* The sum is exactly invariant under \(T\).
* Every partial derivative of total order at most \(N\) of its \(S\)-crossing defect vanishes at \(\tau=i\).

There are \((N+1)^2+1\) nonvacuum weight pairs before any optional merging. The sum is not fully \(S\)-invariant and is not an admissible spectrum in \(\mathcal U_c\).

Consequently, an exclusion using only that finite jet and the listed arithmetic and support constraints cannot prove any asymptotic gap slope below \(1/6\) throughout the order range (1). This remains true for nonlinear processing of the finite-jet constraints: an exact integral feasible point exists. The coefficient \(1/40\) is deliberately conservative, not an optimal threshold.

The extension is quantitative. The earlier fixed-order theorem supplies an unspecified threshold separately for each \(N\); it does not by itself imply (1).

## Exact positive moment model

Set

\[
x=h-a/2,\qquad y=\bar h-a/2,\qquad E=x+y,\qquad J=x-y.
\]

For independent positive inverse temperatures \(u,v\), the reduced vacuum and modular transform are

\[
V_a(u,v)=e^{a(u+v)/2}(1-e^{-u})(1-e^{-v}),
\]

\[
(\mathsf SF)(u,v)=\frac{2\pi}{\sqrt{uv}}F(4\pi^2/u,4\pi^2/v).
\]

For \(a>2\), define

\[
W_a(u)=\sqrt{\frac{2\pi}{u}}e^{2\pi^2a/u}(1-e^{-4\pi^2/u}),
\]

\[
\rho_a(x)=\sqrt2\,x^{-1/2}
\left[\cosh(2\pi\sqrt{2ax})-\cosh(2\pi\sqrt{2(a-2)x})\right]>0.
\]

The elementary Gaussian integral gives

\[
W_a(u)=\int_0^\infty e^{-ux}\rho_a(x)\,dx,
\qquad \mathsf SV_a=W_a(u)W_a(v).
\tag{2}
\]

Let \(X,Y\) be independent random variables of density \(e^{-2\pi x}\rho_a(x)/W_a(2\pi)\), and put

\[
\xi=\frac{X-a/2}{\sqrt a},\quad
\eta=\frac{Y-a/2}{\sqrt a},\quad
M_a=W_a(2\pi)^2=e^{2\pi a}(1-e^{-2\pi})^2.
\]

The exact generating function is

\[
L_a(t)=\mathbb E e^{t\xi}
=e^{-t\sqrt a/2}\frac{W_a(2\pi-t/\sqrt a)}{W_a(2\pi)}.
\tag{3}
\]

Uniformly on \(|t|\le\sqrt N\), expansion of this explicit expression yields

\[
\log L_a(t)=\frac{t^2}{4\pi}
+O\!\left(\frac{\sqrt N+N^{3/2}}{\sqrt a}\right).
\tag{4}
\]

Here and below, constants are absolute unless marked otherwise; (4) holds uniformly for (1) once \(a\) is sufficiently large. The logarithm is well defined on that disc because its argument in (3) remains near \(2\pi\), and \(1-e^{-4\pi^2/u}\) stays nonzero there. Expanding \((1-t/(2\pi\sqrt a))^{-1}\) shows that the linear term is exactly canceled by the prefactor in (3), the quadratic term is \(t^2/(4\pi)\), and the remaining exponent has the bound in (4).

Let \(G_1,G_2\) be independent with density \(e^{-\pi z^2}\,dz\), so their variance is \(1/(2\pi)\). Applying the two-variable Cauchy estimate on \(|t|=|s|=\sqrt N\) to (4) gives

\[
\max_{0\le r,s\le N}
\left|
\mathbb E\left[\left(\frac\xi{\sqrt N}\right)^r
\left(\frac\eta{\sqrt N}\right)^s\right]
-\mathbb E\left[\left(\frac{G_1}{\sqrt N}\right)^r
\left(\frac{G_2}{\sqrt N}\right)^s\right]
\right|
\le C\frac{N^{3/2}}{\sqrt a}e^{N/(2\pi)}.
\tag{5}
\]

Indeed the generating-function difference is bounded by the right side on this polydisc, while the derivative and normalization factors are \(r!s!N^{-r-s}\le1\). Using normalized monomials and a growing Cauchy contour is what avoids an unnecessary \(N\log N\) loss.

## Cubature estimate

Take the \((N+1)\)-point Gauss–Hermite rule for \(e^{-\pi z^2}\,dz\). Its nodes \(z_i\) and weights \(w_i\), indexed by \(0\le i\le N\), satisfy

\[
|z_i|\le\sqrt{\frac{2N}{\pi}},\qquad
z_{i+1}-z_i\ge\sqrt{\frac{\pi}{2N+3}},\qquad
w_i\ge(16e)^{-(N+1)}.
\tag{6}
\]

For the normalized monomial matrix \(H_{ir}=(z_i/\sqrt N)^r\),

\[
\|H^{-1}\|_1,\ \|H^{-1}\|_\infty\le16^N.
\tag{7}
\]

For completeness, these estimates need no uniform quadrature theorem. The monic orthogonal polynomials satisfy

\[
p_{m+1}=zp_m-\frac{m}{2\pi}p_{m-1},\quad
p_m'=mp_{m-1},\quad
\int p_m^2e^{-\pi z^2}\,dz=\frac{m!}{(2\pi)^m}.
\]

The Jacobi matrix gives the node-radius bound. The function \(e^{-\pi z^2/2}p_m(z)\) satisfies

\[
u''+[\pi(2m+1)-\pi^2z^2]u=0.
\]

The Dirichlet Poincaré inequality between adjacent zeros gives their spacing. The quadrature formula gives

\[
w_i=\frac{m!}{(2\pi)^{m-1}p_m'(z_i)^2}.
\]

Bounding \(|p_m'(z_i)|\) by the product of \(m-1\) node diameters gives the weight bound in (6).

For (7), the normalized nodes have absolute value below one and spacing at least \(1/(\sqrt2N)\). The sum of absolute coefficients of the \(i\)-th Lagrange cardinal polynomial is at most

\[
\frac{2^N(\sqrt2N)^N}{i!(N-i)!}.
\]

Summing over \(i\) bounds the sum of absolute values of all entries of \(H^{-1}\) by

\[
\frac{(4\sqrt2N)^N}{N!}\le(4\sqrt2e)^N<16^N.
\]

Take the product rule. Its \(D=(N+1)^2\) normalized nodes are \((z_i/\sqrt N,z_j/\sqrt N)\), its weights are \(w_iw_j\), and its square moment matrix \(B_0\), with rows indexed by \(0\le r,s\le N\), has

\[
\|B_0^{-1}\|_\infty\le16^{2N},\qquad
\min_{i,j}w_iw_j\ge(16e)^{-2(N+1)}.
\tag{8}
\]

## Integer spin and positive real weight

Place preliminary physical nodes at

\[
(x_{ij},y_{ij})=(a/2+\sqrt a\,z_i,\ a/2+\sqrt a\,z_j).
\]

Move only \(x_{ij}\), by at most \(1/2\), to make \(x_{ij}-y_{ij}\) an integer. In normalized coordinates

\[
\left(\frac{x-a/2}{\sqrt{aN}},\frac{y-a/2}{\sqrt{aN}}\right),
\]

this moves a node by at most \(1/(2\sqrt{aN})\). All normalized coordinates stay in \((-1,1)\). The perturbed moment matrix \(B_a\) therefore satisfies

\[
\|B_a-B_0\|_\infty\le \frac{(N+1)^2\sqrt N}{2\sqrt a}.
\]

Equations (1) and (8) imply a uniformly convergent Neumann inversion, and hence

\[
\|B_a^{-1}\|_\infty\le2\,16^{2N}.
\tag{9}
\]

Reserve a scalar primary at \(x_g=y_g=\kappa a/2\), with multiplicity one. Subtract its normalized moment vector from the target moments in (5), and call the resulting vector \(b_a\). The largest entry removed has absolute value at most

\[
C_\kappa\exp[-2\pi(1+\kappa)a+N\log a+O_\kappa(N)],
\tag{10}
\]

which is exponentially small uniformly in (1).

Solve \(B_ap=b_a\). If \(w\) denotes the product Gaussian weight vector, (5), (9), and the node-perturbation estimate give

\[
\|p-w\|_\infty
\le C\frac{N^{3/2}}{\sqrt a}
\exp[(2\log16+1/(2\pi))N]
+e^{-c_\kappa a}.
\tag{11}
\]

After division by the lower weight bound in (8), the relevant exponential coefficient is

\[
2\log16+2\log(16e)+\frac1{2\pi}<13.25.
\]

Since \(13.25/40<1/2\), (11) is smaller than half the minimum Gaussian product weight for all sufficiently large \(a\), uniformly for every \(N\) in (1). Thus all solved weights \(p_{ij}\) are strictly positive. This is the decisive uniform positivity estimate.

Convert them to real multiplicities by

\[
d^*_{ij}=M_ap_{ij}e^{2\pi E_{ij}}.
\]

The bulk energies satisfy

\[
E_{ij}=a+O(\sqrt{aN}),\qquad
\log d^*_{ij}=4\pi a+O(\sqrt{aN}+N).
\tag{12}
\]

## Integer multiplicity

Round each \(d^*_{ij}\) to a positive integer \(d_{ij}\). Because all normalized monomials have absolute value at most one, the error in the normalized moment vector is

\[
\varepsilon_a\le C(N+1)^2
\exp[-4\pi a+O(\sqrt{aN})]
=\exp[-4\pi a+o(a)]
\tag{13}
\]

uniformly in (1).

Allow an independent total-energy shift \(t_{ij}\) at each bulk node, replacing \((x,y)\) by \((x+t_{ij}/2,y+t_{ij}/2)\). This preserves integer spin. Let \(P(z)\) be the vector of normalized monomials with bidegree at most \((N,N)\), and write

\[
q_{ij}=\frac{d_{ij}e^{-2\pi E_{ij}}}{M_a}.
\]

The corrected normalized moment map is

\[
\mathcal G(t)=\sum_{i,j}q_{ij}e^{-2\pi t_{ij}}
P\!\left(z_{ij}+\frac{t_{ij}}{2\sqrt{aN}}(1,1)\right).
\]

The coordinate-derivative matrix \(D_P\), defined by \((\partial_1+\partial_2)P=D_PP\), has \(\|D_P\|_\infty\le2N\). Hence the Jacobian factors exactly as

\[
\mathcal G'(0)=
\left[-2\pi I+\frac{D_P}{2\sqrt{aN}}\right]
B_a\operatorname{diag}(q).
\tag{14}
\]

The first factor has uniformly bounded inverse. Equations (8), (9), and the negligible rounding error give

\[
\|\mathcal G'(0)^{-1}\|_\infty
\le C\exp[(4\log16+2)N]=a^{O(1)}.
\tag{15}
\]

On \(\|t\|_\infty\le1\), all node coordinates remain strictly inside the unit square, \(\sum q_{ij}\) stays bounded, and the first two derivatives of \(\mathcal G\) have at most polynomial bounds in \(a\) and \(N\). The quantitative inverse function theorem, using (13) and (15), therefore corrects the rounded error by shifts

\[
\|t\|_\infty=\exp[-4\pi a+o(a)].
\tag{16}
\]

This invocation is uniform: the inverse-Jacobian and second-derivative bounds cost only powers of \(a\), whereas the residual in (13) is exponentially small. Equivalently, Newton's contraction condition \(\|\mathcal G'(0)^{-1}\|^2\|\mathcal G''\|\varepsilon_a\ll1\) holds uniformly. No integer multiplicity is adjusted after rounding; only continuously allowed energies move.

## Transfer to crossing

Moments of bidegree at most \((N,N)\) include every moment of total degree at most \(N\). The resulting finite nonvacuum sum therefore has the same \(N\)-jet at \((2\pi,2\pi)\) as \(\mathsf SV_a\). Since \(V_a+\mathsf SV_a\) is exactly \(\mathsf S\)-invariant, the original character sum has zero \(S\)-crossing jet through order \(N\). Analytic changes of temperature variables and the nonvanishing eta factors preserve this assertion. Derivatives in independent left/right temperatures and real derivatives on the physical upper half-plane are related by an invertible complex linear change of variables.

The bulk support obeys \(x,y=a/2+O(\sqrt{aN})>0\) and \(E=a+O(\sqrt{aN})>\kappa a\). The tiny shifts (16) preserve these strict inequalities and keep the nodes distinct. The reserved scalar is therefore the exact gap state. Every spin is an integer, so \(T\) invariance is exact.

Full \(S\) invariance is absent. As \(u=v\downarrow0\), the finite reduced sum stays bounded, while its \(S\)-transform has the exponentially growing transformed vacuum. Thus the constructed spectra cannot supply a lower bound on \(\gamma_{\mathbb Z}\).

## Consequence for the exploration

Choose any \(s<1/6\). There is \(0<\kappa<1\) with \((1+\kappa)/12>s\). The theorem then gives, at every sufficiently large charge, exact feasible integral data through order \(\lfloor\log a/40\rfloor\) with gap slope approaching \((1+\kappa)/12\). An algorithm confined to those data cannot certify the desired upper bound \(s\), even if it enforces the full uncensored support and every spin-integrality condition at its nodes.

The present proof does not settle orders larger than a constant times \(\log c\), functionals using other modular points, or nonlocal full-spin functionals. Improving the existing \(0.116837\) upper bound therefore still needs information outside this proved finite-jet range. The arithmetic integrality constraint does not remove this particular growing-order obstruction.
