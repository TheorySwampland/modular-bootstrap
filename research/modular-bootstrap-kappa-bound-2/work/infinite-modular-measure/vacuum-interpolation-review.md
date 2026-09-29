# Vacuum interpolation review

Date: 2026-09-29. Independent reviewer: `/root/direct_primal_route/review_vacuum_interpolation`.

Scope: audit the analytic vacuum evaluation, the two-variable residual, and the finite chiral lattice-coset obstruction in [the interpolation note](vacuum-interpolation.md). These are scoped statements; they do not construct an admissible spectrum or determine κ.

## Analytic check

The original [Radchenko–Viazovska paper](https://arxiv.org/html/1701.00265), Section 4, defines \(b_n^\varepsilon\) by equation (22), sets \(b_0^-=0\), and gives the generating identity in Proposition 2, equations (24)–(26). Its stated parameter is real. Extending that parameter to the complex plane requires an argument; treating Schwartz interpolation at an imaginary point as an automatic consequence would be insufficient.

The extension is valid. In the defining contour integral, the contour is bounded and the kernel has exponential decay at its endpoints. The factor \(e^{i\pi x^2z}\), together with each of its x derivatives, is bounded for x in a compact set and z on this contour. Hence the initial generating function is jointly holomorphic in the upper-half-plane variable and x. The contour deformation in Proposition 2 has the same compact-uniform endpoint control. Its residues are entire in x. At the elliptic point \(i\), the Gaussian difference in the minus case still vanishes for every complex x. The source's continuation across adjacent theta-group domains therefore remains jointly holomorphic for complex x.

Fixing any \(\delta>0\), Fourier coefficient extraction on the horizontal segment at height \(\delta/\pi\) gives

\[
\sup_{x\in K}|b_n^\varepsilon(x)|\le C_{K,\delta}e^{\delta n}
\]

for each compact \(K\subset\mathbb C\). Thus the generating series converges normally for all upper-half-plane arguments, also at imaginary x. This conclusion needs no unproved polynomial bound at imaginary x.

For real a, choose \(\xi_b^2=-b\). The even entire functions \(b_n^\varepsilon\) have real Taylor coefficients, so

\[
c_n^\varepsilon(a)=b_n^\varepsilon(\xi_a)-b_n^\varepsilon(\xi_{a-2})
\]

is real and independent of square-root choice. With \(\mathcal Rf(z)=(-iz)^{-1/2}f(-1/z)\), \(u_a(z)=e^{-\pi iaz}(1-e^{2\pi iz})\), and \(C_a^\varepsilon(z)=\sum_{n\ge0}c_n^\varepsilon(a)e^{\pi inz}\), the source's generating identity gives exactly

\[
(1+\varepsilon\mathcal R)C_a^\varepsilon=(1+\varepsilon\mathcal R)u_a.
\]

In particular, \(u_a-C_a^-\) is S invariant in weight \(1/2\), and its correction has no n=0 term. The complex bound in [Berghaus–Bondarenko–Radchenko–Seip–Sun, Theorem 1.4](https://arxiv.org/html/2512.18677v1) independently supports the plus case. That theorem concerns the plus basis; its fixed-n asymptotic at a large negative argument does not establish positivity at fixed real a as n tends to infinity.

The companion note's check \(c_1^-(0)=-2\) follows from the source's origin value and its cardinal value at \(\sqrt2\). Since this coefficient is entire in a and is not identically zero, its zeros are isolated. The resulting fixed low node belongs to the displayed chiral completion; it is not a bound on other completions.

## Algebra check

Write \(p=C_a^+\), \(m=C_a^-\), \(\alpha=(p+m)/2\), and \(\beta=(p-m)/2\). The two generating identities imply

\[
u_a=\alpha+\mathcal R\beta,
\qquad \mathcal Ru_a=\mathcal R\alpha+\beta.
\]

Define

\[
D=\tfrac12(p\otimes m+m\otimes p)=\alpha\otimes\alpha-\beta\otimes\beta,
\]

\[
A=\tfrac12(p\otimes m-m\otimes p)=\beta\otimes\alpha-\alpha\otimes\beta.
\]

Expanding the two products gives

\[
(1-\mathcal R_1\mathcal R_2)(u_a\otimes u_a)
=(1-\mathcal R_1\mathcal R_2)D+(\mathcal R_1-\mathcal R_2)A.
\]

The sign and factor \(1/2\) in the proposed residual are correct. The identity alone does not show that the last term vanishes. For \(a>2\), tensoring the chiral S-invariant completion instead introduces mixed vacuum-primary terms, which violate the specified purity condition.

## Signed lattice-coset check

This obstruction requires absolute thermal convergence of the signed primary sum. Set

\[
P(p,t)=\sum_\alpha d_\alpha e^{-2\pi(px_\alpha+ty_\alpha)},
\qquad x_\alpha,y_\alpha\ge0,
\]

where \(\sum|d_\alpha|e^{-2\pi(px_\alpha+ty_\alpha)}<\infty\) for real \(p,t>0\). Assume the unique specified vacuum and the independent-variable S identity. For \(\Re p>0\), the same vacuum projection as in [the chiral-density proof](../chiral-spectrum/REPORT.md) yields

\[
\sqrt t\,e^{-\pi a/t}P(p,t)\longrightarrow
K_a(p)=p^{-1/2}\big(e^{\pi a/p}-e^{\pi(a-2)/p}\big).
\]

The convergence is locally uniform: on each compact set in \(\Re p>0\), the absolute dual primary sum is bounded uniformly for \(t\le1\), because \(\Re(1/p)\) has a positive lower bound. Multiplication by \(e^{-\pi a/t}\) kills that sum. The original vacuum also vanishes after this normalization. Positivity of the coefficients is not used.

Suppose the chiral support lies in \(\bigcup_{j=1}^r(\beta_j+s_j\mathbb Z)\), with \(s_j>0\). Let \(T_hf(p)=f(p+h)\). The commuting operator

\[
L=\prod_{j=1}^r\left(T_{i/s_j}-e^{-2\pi i\beta_j/s_j}\right)
\]

annihilates every primary exponential, so \(LP=0\). Taking the complex lightcone limit gives \(LK_a=0\). The known Laplace representation of \(K_a\) then gives the transform of

\[
\rho_a(x)\prod_{j=1}^r
\left(e^{-2\pi ix/s_j}-e^{-2\pi i\beta_j/s_j}\right)\,dx
\]

equal to zero. After any positive exponential tilt this is a finite complex measure; Fourier uniqueness implies that it vanishes. Yet \(\rho_a(x)>0\) for every \(x>0\), while the multiplier vanishes only on the stated finite union of lattice cosets. This is impossible. Finitely many exceptional states disappear in the normalized limit and do not change the result.

The argument also applies with left and right exchanged. It excludes fixed chiral grids even with signed coefficients and without using T invariance. It does not exclude correlated support with dense chiral projections, conditional sums, or spectra outside the purity assumption.

## Verdict

The complete companion note was read after its placement in the correct unit directory. Its analytic continuation, generating normalization, tensor residual, and signed finite-coset obstruction pass independent proof review under the stated assumptions. In particular, the latter obstruction proves that the displayed tensor residual is nonzero for every \(a>0\). No positivity, integrality, exact-gap construction, or interval of admissible κ follows from these checks.
