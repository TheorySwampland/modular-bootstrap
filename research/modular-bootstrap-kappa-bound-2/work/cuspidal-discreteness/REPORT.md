# Atomic cuspidal direction

Date: 2026-09-29. This note concerns signed homogeneous modular directions in the [target spectral coordinates](../../input/problem.md). It does not construct a positive partition function or establish scalar determination without an extra hypothesis.

## Status

The unrestricted question remains unresolved in this investigation. A related obstruction is explicitly identified in Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, [*Harmonic analysis of 2d CFT partition functions*, §4.4](https://arxiv.org/html/2107.10744v3): after matching light and scalar spectra, the remaining discrete spectral difference lies in the Maass cuspidal subspace, and excluding such a difference would strengthen their conditional spectral-determinacy result. Their argument does not exclude arbitrary infinite cuspidal sums with atomic inverse spectral data. Their setting allows spectra beyond the pure cone, so this open statement does not itself classify the narrower question here. The [source audit](source.md) records the precise boundary.

An additional, explicit coefficient condition does exclude them. The proof below identifies the inverse Laplace density and justifies every interchange under that condition. A convenient sufficient condition on orthonormal spectral coefficients is

\[
\sum_k |c_k|^2 e^{\pi r_k}(1+r_k)^{3+\epsilon}<\infty
\quad\text{for some }\epsilon>0.
\tag{1}
\]

The exponential factor matters. Smoothness and ordinary Sobolev bounds do not supply (1), and this note does not infer it from the original spectral assumptions. The polynomial exponent in (1) is a convenient sufficient bound, not an optimality claim. The [independent review](review.md) checks the normalization and proof.

## Hypothesis and cuspidal expansion

Let

\[
F(x+iy)=\sqrt y\sum_{(E,J)}d(E,J)e^{-2\pi yE+2\pi ixJ},
\tag{2}
\]

where the support is locally finite, coefficients are real signed or complex, \(J\in\mathbb Z\), \(E\ge|J|\), \(E\ge b>0\), and

\[
\sum_{(E,J)}|d(E,J)|e^{-2\pi tE}<\infty
\quad(t>0).
\tag{3}
\]

Assume full modular invariance and identically vanishing scalar Fourier coefficient:

\[
\int_{-1/2}^{1/2}F(x+iy)\,dx=0\quad(y>0).
\tag{4}
\]

Coincident spectral points are combined in (2). Condition (3), together with \(|J|\le E\), permits termwise differentiation of every order on compact subsets. At the cusp, the positive gap makes F and its derivatives decay exponentially, up to polynomial factors. Thus F is a smooth square-integrable automorphic function and belongs to the domain of every power of the hyperbolic Laplacian.

Condition (4) puts F in the cuspidal subspace. One direct check is to unfold its pairing with an Eisenstein series for real parameter s>1. Absolute convergence follows from cusp decay at infinity and global boundedness near the lower end of the unfolded strip. The integral vanishes by (4); continuation and the residue at s=1 remove both the continuous and constant spectral components. Standard automorphic spectral resolution then gives an L² expansion

\[
F=\sum_k c_k u_k,
\qquad \|u_k\|_{L^2(\Gamma\backslash\mathbb H)}=1,
\]

\[
\Delta u_k=(1/4+r_k^2)u_k,
\qquad
u_k(x+iy)=\sqrt y\sum_{n\ne0}\rho_k(n)
K_{ir_k}(2\pi|n|y)e^{2\pi inx}.
\tag{5}
\]

No simplicity or Hecke normalization is assumed. Spectral multiplicity is allowed. The finitely many possible exceptional eigenvalues have imaginary \(r_k\); they will be treated separately. All sums and norms involving r below concern the real nonnegative parameters unless stated otherwise.

## Direct regularity criterion

**Theorem.** Fix an integer n≠0. If

\[
\sum_{r_k\in\mathbb R}|c_k\rho_k(n)|<\infty,
\tag{6}
\]

then the atomic spin-n spectral measure in (2) vanishes. Consequently, if (6) holds for every n≠0, then F=0.

For real r and z>0, the [Bessel integral](https://dlmf.nist.gov/10.32.E9) is

\[
K_{ir}(z)=\int_0^\infty e^{-z\cosh u}\cos(ru)\,du.
\]

Writing \(N=|n|\) and changing variable \(E=N\cosh u\) gives

\[
K_{ir}(2\pi Ny)
=\int_N^\infty e^{-2\pi yE}
\frac{\cos(r\operatorname{arcosh}(E/N))}{\sqrt{E^2-N^2}}\,dE.
\tag{7}
\]

Under (6), the cosine series

\[
A_n(u)=\sum_{r_k\in\mathbb R}c_k\rho_k(n)\cos(r_ku)
\]

converges uniformly to a bounded continuous function. It produces the absolutely continuous inverse measure

\[
g_n(E)\,dE,
\qquad
g_n(E)=\mathbf1_{E>N}
\frac{A_n(\operatorname{arcosh}(E/N))}{\sqrt{E^2-N^2}}.
\tag{8}
\]

The threshold singularity is integrable, and (8) has finite absolute Boltzmann integral at every positive temperature. Each exceptional imaginary parameter contributes the same formula with a hyperbolic cosine; there are only finitely many such terms, their growth at infinity is polynomial, and they are also atomless with all positive Boltzmann integrals finite.

The spectral identity supplies this inverse for the actual Fourier coefficient, not merely a formal series. Indeed, (7) gives \(|K_{ir}(2\pi Ny)|\le K_0(2\pi Ny)\), so (6) yields uniform convergence on every compact interval of y>0. On a strip above y=1, the L² expansion (5) also converges after taking its spin-n Fourier coefficient. The uniform sum therefore agrees there with the spin-n coefficient of F. Both are holomorphic Laplace transforms for positive real part of y, so equality extends to all y>0.

On the other hand, (2) makes the same coefficient, after division by \(\sqrt y\), the Laplace transform of the locally finite pure-point signed measure

\[
\sigma_n=\sum_E d(E,n)\delta_E.
\]

Equation (3) gives its absolute thermal convergence. Laplace uniqueness now identifies \(\sigma_n=g_n(E)\,dE\), including the exceptional terms. For example, exponentially tilt their difference to a finite measure and use holomorphic continuation of its Laplace transform followed by Fourier uniqueness. A pure-point measure that is absolutely continuous must vanish. This proves the theorem.

In particular, any nonzero atomic cuspidal direction must violate (6) at every spin where its spectral measure is nonzero. A finite linear combination of Maass cusp forms is excluded as a special case. An infinite sum cannot be excluded by inspecting each summand separately.

## Orthonormal coefficient bound

A direct norm estimate explains the critical exponential weight. For every fixed n≠0, the orthonormal coefficients in (5) satisfy

\[
|\rho_k(n)|\le C_n\sqrt{1+r_k}\,e^{\pi r_k/2}
\quad(r_k\ge0).
\tag{9}
\]

To prove this without a Hecke normalization, integrate the squared norm on the rectangle \(-1/2\le x\le1/2\), \(1\le y\le2\), which lies inside the standard modular fundamental domain. Parseval gives

\[
1\ge |\rho_k(n)|^2
\int_1^2 |K_{ir_k}(2\pi|n|y)|^2\frac{dy}{y}.
\tag{10}
\]

For fixed n and large r, the power series of \(I_{ir}\), uniformly for \(z\in[2\pi|n|,4\pi|n|]\), gives

\[
I_{ir}(z)=\frac{(z/2)^{ir}}{\Gamma(1+ir)}
\left(1+O_n(r^{-1})\right).
\]

The error follows by bounding the m-th series denominator \(|(1+ir)\cdots(m+ir)|\ge r^m\). Using

\[
K_{ir}(z)=\frac{\pi}{2i\sinh(\pi r)}(I_{-ir}(z)-I_{ir}(z)),
\qquad
|\Gamma(1+ir)|^2=\frac{\pi r}{\sinh(\pi r)},
\]

one obtains, for a real phase \(\vartheta_r\),

\[
K_{ir}(2\pi|n|y)
=\left(\frac{\pi}{r\sinh(\pi r)}\right)^{1/2}
\left[\sin(\vartheta_r-r\log y)+O_n(r^{-1})\right].
\]

The sign can be absorbed in \(\vartheta_r\). Since

\[
\int_1^2\sin^2(\vartheta_r-r\log y)\frac{dy}{y}
=\frac{\log2}{2}+O(r^{-1}),
\]

the integral in (10) is bounded below by \(c_n e^{-\pi r}/r\) for all sufficiently large r. The finitely many remaining eigenvalues are absorbed into \(C_n\), proving (9).

The standard [cuspidal Weyl law](https://annals.math.princeton.edu/2007/165-1/p07), in particular \(\#\{k:r_k\le R\}=O(R^2)\) with multiplicity, implies

\[
\sum_k(1+r_k)^{-2-\epsilon}<\infty.
\]

Combining (9), Cauchy–Schwarz, and (1) now gives (6) for every fixed n:

\[
\sum_k|c_k\rho_k(n)|
\le C_n
\left(\sum_k|c_k|^2e^{\pi r_k}(1+r_k)^{3+\epsilon}\right)^{1/2}
\left(\sum_k(1+r_k)^{-2-\epsilon}\right)^{1/2}.
\]

Thus (1) forces F=0. In particular, so does the stronger analytic-vector condition

\[
\sum_k |c_k|^2e^{(\pi+\delta)r_k}<\infty
\quad\text{for any }\delta>0.
\]

Conversely, a nonzero atomic cuspidal direction, if one exists, must have infinite norm in (1) for every \(\epsilon>0\). This is a regularity obstruction, not a proof that such a direction is impossible.

## Remaining boundary

The original assumptions do give ordinary smooth spectral decay: repeated integration by parts against Laplace eigenfunctions supplies arbitrarily high polynomial weights on \(c_k\). They do not, by that argument, compensate for the \(e^{\pi r_k/2}\) factor in (9). Primary-source normalizations likewise display this exponential factor explicitly; treating Fourier coefficients as polynomially bounded in the spectral parameter would silently change normalization.

The uncontrolled case is therefore an infinite cuspidal expansion outside the stated weighted summability class. Such a series may converge perfectly well as an automorphic function while its inverse-Laplace cosine series converges only distributionally. Distributional limits of continuous functions can be atomic, so the summandwise inverse formula alone does not settle this case. No assumption excluding it has been imported.

The [finite unary-theta analysis](theta-note.md) treats a separate explicit ansatz. Its scope must not be enlarged to all pure-point directions or all finite holomorphic factorizations. Together with the [circle scalar sieve](../homogeneous-direction/README.md), it tests available constructions while leaving the general scalar-free pure-point question unresolved.
