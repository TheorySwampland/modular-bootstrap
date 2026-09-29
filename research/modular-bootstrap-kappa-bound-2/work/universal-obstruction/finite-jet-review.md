# Independent finite-jet review

Date: 2026-09-29. Reviewed artifact: [finite-jet-barrier.md](finite-jet-barrier.md). This review attempted to falsify the construction, particularly the integer-multiplicity correction. Result: no mathematical defect found in the stated fixed-\(N\), fixed-\(0<\kappa<1\), sufficiently-large-real-\(a\) theorem. The result remains a finite-jet feasibility theorem, not a construction in \(\mathcal U_c\).

## Normalization

Set \(u_0=2\pi\). The elementary identity

\[
\int_0^\infty x^{-1/2}e^{-ux}\cosh(B\sqrt x)\,dx
=\sqrt{\frac\pi u}\,e^{B^2/(4u)}
\]

follows by \(x=s^2\) and Gaussian integration. Substitution of \(B=2\pi\sqrt{2a}\) and \(B=2\pi\sqrt{2(a-2)}\) proves exactly the displayed density formula and the factor \(\sqrt{2\pi/u}\). For \(a>2\), positivity follows from the strict monotonicity of \(\cosh\) on the positive real axis.

The eta transformation is \(\eta(i2\pi/u)=\sqrt{u/(2\pi)}\eta(iu/(2\pi))\), so the reduced modular operator has prefactor \(2\pi/\sqrt{uv}\), as stated. Applying it twice gives identity. Its isolated vacuum image is \(W_a(u)W_a(v)\). At \(u=v=2\pi\), its value is

\[
M_a=e^{2\pi a}(1-e^{-2\pi})^2,
\]

with no missing power of \(2\pi\).

## Moment limit and cubature

Writing \(u=2\pi-t/\sqrt a\), expansion gives

\[
-\frac{t\sqrt a}{2}+\frac{2\pi^2a}{u}-\pi a
=\frac{t^2}{4\pi}+O(a^{-1/2})
\]

locally uniformly for complex \(t\). The square-root prefactor and the vacuum-subtraction factor have logarithmic changes \(O(a^{-1/2})\). Thus the centered MGF tends to \(e^{t^2/(4\pi)}\), confirming variance \(1/(2\pi)\) and convergence of every fixed moment.

The product Gauss–Hermite grid has enough distinct nodes to make evaluation injective on \(\mathcal P_N\); the selected square submatrix is invertible. Spin rounding changes rescaled nodes by at most \(1/(2\sqrt a)\), so the matrix remains uniformly invertible for all sufficiently large real \(a\), even at discontinuities of the rounding function. Solved weights converge to the positive quadrature weights. The reserved gap atom contributes only a polynomial in \(\sqrt a\) times \(e^{-2\pi(1+\kappa)a}\) to normalized moments, hence does not affect positivity in the limit.

## Integer correction

For every bulk node, \(E_i=a+O_N(\sqrt a)\) and

\[
d_i^*=M_a p_i(a)e^{2\pi E_i}
=\exp(4\pi a+O_N(\sqrt a)).
\]

An integer rounding error of absolute size at most one therefore contributes at most \(\exp(-4\pi a+O_N(\sqrt a))\) to normalized moments. The number of nodes is fixed.

For the selected energy-shift variables, direct differentiation yields

\[
G'_{i,a}(0)=\frac{d_i e^{-2\pi E_i}}{M_a}
\left[-2\pi p(z_i(a))+\frac{(\partial_1+\partial_2)p(z_i(a))}{2\sqrt a}\right].
\]

The prefactor tends to \(w_i\). Therefore the Jacobian tends to an invertible matrix with columns \(-2\pi w_i p(z_i^0)\). On any fixed small ball in shift space the rescaled nodes remain bounded, the prefactors remain bounded, and the exponential factors \(e^{-2\pi t_i}\) and polynomial derivatives give uniform first and second derivative bounds. A quantitative inverse-function or contraction argument consequently has an image radius independent of large \(a\), and the exponentially small residual can be corrected with shifts of the same order.

Discontinuous dependence of the rounded integers on \(a\) causes no difficulty: the theorem requires a solution for each sufficiently large real \(a\), not a continuous family. Every estimate above is uniform after a threshold. Equal shifts of \(x\) and \(y\) preserve integer spin exactly. They also preserve positivity of both coordinates, separation of the finitely many grid nodes, and their positive distance in energy from \(\kappa a\).

## Physical derivative

For physical \(\tau=s+it\), the independent complexified inverse temperatures satisfy

\[
u=2\pi t-2\pi i s,\qquad v=2\pi t+2\pi i s.
\]

Accordingly,

\[
\partial_s=-2\pi i\partial_u+2\pi i\partial_v,
\qquad
\partial_t=2\pi\partial_u+2\pi\partial_v.
\]

The matrix is invertible. Thus vanishing of every complexified \((u,v)\)-derivative up to total order \(N\) implies vanishing of the complete physical real \((s,t)\)-jet, and conversely for a holomorphic germ. Matching the rescaled polynomial moments is equivalent to matching the \((x,y)\) moments at each fixed \(a\), which is equivalent to matching derivatives of the nonvacuum Laplace sum.

If the difference between that sum and \(\mathsf SV_a\) is \(R\) with zero \(N\)-jet, then the full reduced crossing defect is \(R-\mathsf SR\), also with zero \(N\)-jet. Finally,

\[
Z(\tau,\bar\tau)-Z(-1/\tau,-1/\bar\tau)
=\frac{F(u,v)-(\mathsf SF)(u,v)}{\eta(iu/(2\pi))\eta(iv/(2\pi))},
\]

locally near the physical fixed point, with the analytic branches fixed there. The denominator is nonzero, preserving the jet statement. The expression \(\eta(iv/(2\pi))\) represents the antiholomorphic eta factor in the independent-temperature continuation.

## Scope

Integer spin makes every character-product contribution \(T\)-invariant. The reserved scalar is the unique point at the prescribed gap, since the other energies approach \(a\) with \(O_N(\sqrt a)\) fluctuations and \(\kappa<1\). A finite character sum cannot satisfy full \(S\): its reduced sum stays finite as \(u=v\to0\), whereas the transformed vacuum grows exponentially. The proof correctly maintains this distinction.

No conclusion for \(\kappa=1\), for order growing with \(a\), or for other modular fixed points follows. Within its stated scope, the theorem rules out exclusions based only on a fixed finite \(S\)-jet even when exact spin and multiplicity integrality are imposed.

## Numerical adjustment

The numerical illustration now adjusts real cubature weights by a weighted right inverse instead of changing only a selected square subset. This is an equally valid local correction. If \(V\) is the full evaluation matrix and \(D=\operatorname{diag}(w_i)>0\), then

\[
\delta w=DV^\top(VDV^\top)^{-1}(b-Vw)
\]

satisfies \(V\delta w=b-Vw\). Full row rank makes \(VDV^\top\) positive definite. As \(a\to\infty\), the residual tends to zero and this inverse stays bounded, so \(w+\delta w\to w>0\). The subsequent selected-node energy correction is unchanged. Direct numerical differentiation of the crossing defect is a useful implementation check; floating-point residuals remain an illustration rather than an exact certificate.
