# A physical Laguerre quadrature frame

The radial odd crossing space has an exact positive derivative frame from shifted Gauss–Laguerre nodes. At a fixed lower cutoff, its lower bound loses only two powers of the derivative order. The physical sampling weights also have a polynomial bound. This replaces an exponential monomial interpolation cost for a finite radial block; it does not provide an all-level controller family.

The [entry](../ENTRY.md) was reread in full. The radial Fourier convention is that of [physical innovation](physical-innovation.md). The only asymptotic input below is the accepted positive Hermite-square Airy bound (MTL-7) in [moving-temperature truncation](moving-temperature-laguerre-truncation.md). Actual donor availability uses the prescribed-node reserve recorded in [integer circuit reserve](integer-jet-circuit-reserve.md). No old certificate was replayed.

## Exact derivative Gram

Put \(u=4\pi E\) and \(\phi_n(u)=e^{-u/2}L_n(u)\). These functions are orthonormal in \(L^2(du)\). For odd \(N\), let

$$
f=\sum_{j=0}^{(N-1)/2}a_j\phi_{2j+1},
\qquad \|f\|_2^2=\sum_j|a_j|^2.
\tag{PLQ-1}
$$

The identity \(L_n'=-\sum_{k<n}L_k\) gives

$$
\phi_n'=-\tfrac12\phi_n-\sum_{k<n}\phi_k,
\qquad
\langle\phi_{2i+1}',\phi_{2j+1}'\rangle
=2\min(i,j)+\tfrac32-\tfrac14\delta_{ij}.
\tag{PLQ-2}
$$

In particular this Gram matrix is at least \(I/4\). To see this, add \(I/4\) and write the resulting matrix as \(C=L\operatorname{diag}(3/2,2,\ldots,2)L^{\mathsf T}\), where \(L\) is the lower triangular cumulative-sum matrix. The tridiagonal inverse of \(C\) has absolute row sums at most two. Thus \(C\ge I/2\), proving the claim. Derivatives throughout this note are in \(u\); an energy derivative contributes the additional factor \(4\pi\).

## Fixed cutoff

Fix \(u_0>0\). The unitary radial Hankel involution in this normalization is

$$
(Hf)(v)=\frac12\int_0^\infty J_0(\sqrt{uv})f(u)\,du,
\qquad H\phi_n=(-1)^n\phi_n.
\tag{PLQ-3}
$$

Let \(\chi\) restrict to \([0,u_0]\), and set

$$
\kappa_{u_0}=\|\chi H\chi\|<1,
\qquad c_{u_0}=\frac{1-\kappa_{u_0}}2>0.
\tag{PLQ-4}
$$

The strict inequality follows directly. The compression is a compact selfadjoint integral operator. An eigenvector of modulus-one eigenvalue would extend by zero to a compactly supported Fourier eigenfunction. Its Hankel transform is entire in \(v\), yet vanishes for \(v>u_0\), forcing that eigenvector to vanish.

Since \(f\) lies in the negative eigenspace of \(H\), the projection \(P_-=(I-H)/2\) gives

$$
\int_{u_0}^\infty|f|^2\,du
\ge c_{u_0}\|f\|_2^2.
\tag{PLQ-5}
$$

Indeed \(\|\chi P_-\|^2=\|\chi P_-\chi\|\le(1+\kappa_{u_0})/2\).

Integration by parts followed by Cauchy–Schwarz gives the half-line Hardy estimate

$$
\int_{u_0}^\infty|f|^2
\le4\int_{u_0}^\infty(u-u_0)^2|f'|^2.
\tag{PLQ-6}
$$

Write \(f'(u_0+x)=e^{-(u_0+x)/2}Q(x)\), where \(\deg Q\le N\). Multiplication by \(x\) on Laguerre polynomials of degree at most \(N\) has norm at most \(4N+4\): use its Jacobi matrix through degree \(N+1\), whose absolute row sums are at most that number. Thus (PLQ-5)–(PLQ-6) imply

$$
\boxed{
\int_{u_0}^\infty|f'(u)|^2\,du
\ge\frac{c_{u_0}}{64(N+1)^2}\sum_j|a_j|^2.}
\tag{PLQ-7}
$$

The constant is independent of \(N\) at fixed cutoff. No charge-uniform lower bound for \(c_{u_0}\) is asserted when \(u_0\) grows with charge.

## Positive physical quadrature

Take \(M=N+1\), which is even. Let \(x_i\) be the zeros of \(L_M\), and \(w_i>0\) the Gauss–Laguerre weights. Gaussian quadrature is exact for polynomials through degree \(2M-1\); see [DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v). Consequently

$$
\boxed{
\sum_{i=1}^M\lambda_i|f'(u_0+x_i)|^2
=\int_{u_0}^\infty|f'|^2,
\qquad \lambda_i=w_i e^{x_i}>0.}
\tag{PLQ-8}
$$

There is an absolute constant \(C_w\) such that

$$
\boxed{\lambda_i\le C_w(M+1)^2\quad(1\le i\le M).}
\tag{PLQ-9}
$$

Here is a proof retaining the physical exponential factor. Define \(A_M(u)=\sum_{k=0}^M(-1)^kL_k(u)\). The exact MTL Hermite-square identity reads

$$
e^{-u/2}A_M(u)
=\sqrt\pi\sum_{j=0}^{M/2}
\frac{\binom{2j}{j}}{4^j}
\psi_{M-2j}(\sqrt{u/2})^2,
\tag{PLQ-10}
$$

where \(\psi_m\) is the normalized Hermite function. Uniformly on \(0\le u\le4M\), its right side is at least \(c(M+1)^{-1/2}\). For bounded \(u\), retain the term with Hermite index zero. For large \(u\), retain the even indices

$$
u/4-2u^{1/3}\le m\le u/4-u^{1/3}.
\tag{PLQ-11}
$$

There are at least \(c u^{1/3}\) such indices once \(u\) exceeds a fixed threshold. They lie between zero and \(M\), and \(u/2-(2m+1)\) lies between fixed positive multiples of \(m^{1/3}\). The positive-Airy lower bound (MTL-7) gives \(\psi_m(\sqrt{u/2})^2\ge c u^{-1/6}\); each binomial weight is at least \(c(M+1)^{-1/2}\). Their sum proves the claimed bound. Finitely many remaining small orders are absorbed into the constant.

Every node satisfies \(x_i<4M\) and \(L_M(x_i)=0\). Cauchy–Schwarz therefore gives

$$
e^{-x_i}\sum_{k=0}^{M-1}L_k(x_i)^2
\ge\frac{[e^{-x_i/2}A_M(x_i)]^2}{M}
\ge\frac{c}{M(M+1)}.
\tag{PLQ-12}
$$

The reciprocal of the left side is \(w_i e^{x_i}\), by the quadrature Christoffel identity. This proves (PLQ-9). The weights in (PLQ-8) are sampling weights, not proposed real spectral multiplicities.

## Actual finite donor interpretation

Put \(D\) identical integer copies at each scalar node \(E_i=(u_0+x_i)/(4\pi)\). Moving these groups in \(u\) has Jacobian \(B_{ji}=D\phi_{2j+1}'(u_0+x_i)\). Equations (PLQ-7)–(PLQ-9) give, after enlarging the absolute constant,

$$
\boxed{\sigma_{\min}(B)
\ge\frac{D\sqrt{c_{u_0}}}{8\sqrt{C_w}(N+2)^2}.}
\tag{PLQ-13}
$$

The actual radial energy Jacobian is \(4\pi B\), so its order loss is polynomial at fixed cutoff. Each node has positive gap inset when \(u_0\) is chosen strictly above the protected head. Fixing earlier radial moments means assigning zero to their target coordinates in this same finite full-rank map. No estimate for an inherited nonlinear source is inferred just from (PLQ-13).

The algebraic frame exists for every finite \(N\), but installation as actual atoms needs a separate capacity certificate. For each actual scalar design cell \(I\), let \(B_{a,0}(I)\) be its accepted variation reserve and \(M_I\) its positive integer mass. The [prescribed-node construction](prescribed-tail.md) installs the finite grid if

$$
D\,\#\{i:E_i\in I\}\le B_{a,0}(I)-1,
\qquad D\,\#\{i:E_i\in I\}<M_I,
\qquad M_I\in\mathbb Z_{>0}.
\tag{PLQ-14}
$$

This is a sufficient installation test using the actual cells and their masses. For fixed \(C,R>0\), take \(N\le Ca\), \(u_0=4\pi Ra\) above the canonical gap, and integer \(D\) bounded by a fixed power of \(a\). There are only polynomially many prescribed copies in every design cell, whereas the accepted canonical cell reserve at energies at least \(Ra\) is exponential in \(a\). Thus (PLQ-14) holds for sufficiently large charge. This is preparation inside the established canonical construction; it does not assume or produce an independently higher-gap modular spectrum. The resulting conditioning still contains \(c_{4\pi Ra}\), for which no charge-uniform lower bound or target radius has been proved here.

At fixed charge and fixed cutoff, even a single arbitrarily large grid cannot be installed in a host with fixed finite band capacity. Indeed

$$
y(x)=\sqrt{x}\,e^{-x/2}L_M(x),
\qquad
y''+\left(\frac{M+1/2}{x}+\frac1{4x^2}-\frac14\right)y=0.
\tag{PLQ-15}
$$

For any fixed \(L>0\), the coefficient is at least \(M/(2L)\) on \([L/2,L]\) for all sufficiently large \(M\). Sturm comparison with a sine of frequency \(\sqrt{M/(2L)}\) gives at least \(c_L\sqrt M-2\) zeros in that interval, where \(c_L=\sqrt L/(2\sqrt2\pi)\). If the actual host has at most \(K\) copies in the corresponding fixed energy band \([(u_0+L/2)/(4\pi),(u_0+L)/(4\pi)]\), installation necessarily requires

$$
D(c_L\sqrt M-2)\le K,
\qquad
M\le c_L^{-2}(K/D+2)^2.
\tag{PLQ-16}
$$

Increasing the cutoff with \(N\) can change the available capacity, but also changes \(c_{u_0}\); the fixed-cutoff estimate alone does not control that tradeoff.

The all-level caveat is essential. At fixed \(u_0\), the smallest Gauss node tends to zero as \(M\to\infty\), so separate grids accumulate at \(u_0\). For example, the finite Laguerre series gives \(L_M(z/M)\to J_0(2\sqrt z)\) uniformly on compact \(z\)-intervals; a negative value of the latter brackets a zero at \(O(M^{-1})\). Interlacing makes these smallest nodes distinct. One locally finite spectrum cannot contain every such grid simultaneously. Reusing an actual sampling frame or controlling how donors change with the order remains necessary. Neither the positive quadrature identity nor its polynomial finite-block conditioning supplies that all-level step.

## Finite nonlinear radius

Assume the grid has actually been installed subject to (PLQ-14), and write \(u_i=u_0+x_i\). Choose \(r_*>0\) so that moving any group by at most \(r_*\) in \(u\) preserves its physical and gap insets. For a vector of group movements \(z\), define the odd-moment change by \(F_j(z)=D\sum_i[\phi_{2j+1}(u_i+z_i)-\phi_{2j+1}(u_i)]\). Its derivative at zero is \(B\).

The Fejér bound \(|\phi_n(u)|\le1\) for \(u\ge0\) follows, for example, from \(\phi_n(u)=\int_{\mathbb R}e^{i\sqrt{2u}\,x}|\psi_n(x)|^2\,dx\): Mehler's generating identity and a Gaussian integral give this identity coefficient by coefficient. Differentiating (PLQ-2) once more therefore gives

$$
\phi_n''=\tfrac14\phi_n+\sum_{k<n}(n-k)\phi_k,
\qquad |\phi_n''|\le\tfrac12(n+1)^2,
\qquad \|D^2F(z)\|_{\ell^2\times\ell^2\to\ell^2}
\le H_N:=\tfrac12D(N+1)^{5/2}.
\tag{PLQ-17}
$$

For the last inequality, each group has a curvature vector of norm at most \(H_N\), and \(\sum_i|h_i k_i|\le\|h\|_2\|k\|_2\). Let \(R_N\) be the Euclidean right inverse of \(B\). Equation (PLQ-13) permits

$$
\|R_N\|\le\kappa_N:=\frac{8\sqrt{C_w}(N+2)^2}{D\sqrt{c_{u_0}}},
\qquad
\rho_N:=\min\!\left\{r_*,\frac1{4\kappa_NH_N}\right\},
\qquad
\varepsilon_N:=\frac{\rho_N}{2\kappa_N}.
\tag{PLQ-18}
$$

Every target \(b\) with \(\|b\|_2\le\varepsilon_N\) is realized exactly by a movement \(\|z\|_2\le\rho_N\). Indeed \(z\mapsto R_Nb-R_N(F(z)-Bz)\) maps that closed ball into itself and has Lipschitz constant at most \(\kappa_NH_N\rho_N\le1/4\). Its fixed point obeys \(F(z)=b\). Every group retains its positive integer multiplicity \(D\), and its physical energy shift is \(z_i/(4\pi)\).

At fixed cutoff and fixed positive physical inset, for sufficiently large \(N\), the explicit radii satisfy

$$
\rho_N\gtrsim\sqrt{c_{u_0}}(N+2)^{-9/2},
\qquad
\varepsilon_N\gtrsim D c_{u_0}(N+2)^{-13/2}.
\tag{PLQ-19}
$$

Setting the lower odd-moment coordinates of \(b\) to zero preserves those earlier radial jets exactly. This is a finite nonlinear controller conditional on actual donor capacity. It does not bound an inherited source by \(\varepsilon_N\), control the charge dependence of \(c_{u_0}\), or supply an all-level construction.

For a concrete source budget, let \(\sigma\) be an actual compact head replacement supported at nonnegative \(u\), with total variation \(V\). Its radial correction target \(b_j=-\int\phi_{2j+1}(u)\,d\sigma(u)\) obeys \(\|b\|_2\le V\sqrt{(N+1)/2}\). Thus an integer \(D\ge C V\max\{c_{u_0}^{-1}(N+2)^7,\ r_*^{-1}c_{u_0}^{-1/2}(N+2)^{5/2}\}\), for a sufficiently large absolute \(C\), puts this target inside (PLQ-18). The first term pays for nonlinear curvature and the second for the allowed physical movement. This repairs the finite radial block provided that the actual cell-capacity test (PLQ-14) holds for that \(D\). It makes no claim about mixed jets or all-level completion.
