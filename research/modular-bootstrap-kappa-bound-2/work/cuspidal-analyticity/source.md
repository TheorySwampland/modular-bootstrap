# Crown-domain source audit

The crown argument proves every subcritical exponential moment of the orthonormal Maaß coefficients. It does not, by itself, prove a critical moment. The exact missing input is quantitative growth of the orbital \(L^2\) norm as the imaginary geodesic reaches the crown boundary.

## Primary source

* Bernhard Krötz, [Crown theory for the upper halfplane](https://arxiv.org/abs/0705.1243), version 2: §3 identifies the crown with \(\mathbb H\times\overline{\mathbb H}\), where the second factor is the lower half-plane; Proposition 4.1 gives its imaginary-geodesic parametrization; equation (5.6) is the doubled spherical-function norm identity. Section 7.2, especially Theorem 7.2, concerns \(G/K\), not an automorphic quotient. Its function space explicitly requires a **supremum of orbital \(L^2\) norms** over the prescribed strip. Mere holomorphic extension is a weaker hypothesis. The displayed strip parametrization in §7.2 appears to contain an extra \(\pi/4\); use the unambiguous definition of \(\Omega\) and Proposition 4.1 instead.
* Bernhard Krötz and Robert J. Stanton, [Holomorphic extension of representations: (I) automorphic functions](https://arxiv.org/abs/math/0210111), Annals of Mathematics 159 (2004): equations (7.3)–(7.4), printed p. 698, continue an infinite automorphic expansion in \(L^2(\Gamma\backslash G)\) and take its norm. Equations (8.10)–(8.12), printed p. 707, do the same for a noncompact finite-volume quotient, including continuous spectrum. Their input in those formulas is the square of an automorphic form. The generalization needed here follows from the bounded-projection argument below once the physical formula establishes a holomorphic map with values in \(L^2\).
* Joseph Bernstein and Andre Reznikov, [Analytic continuation of representations and estimates of automorphic forms](https://arxiv.org/abs/math/9907202), Annals of Mathematics 150 (1999): the theorem in §0.2 concerns triple-product coefficients of the **square of a fixed Maaß eigenfunction**, with a critical weighted partial sum bounded by \(C(\log T)^3\). Krötz–Stanton Theorem 7.6 improves the corresponding \(SL_2\) bound to \(C(\log T)^2\) in the compact case. These are consequences of additional estimates for that particular product, not general consequences of crown holomorphy.

## Normalization

Set \(G=SL_2(\mathbb R)\), \(K=SO(2)\), \(H_0=\operatorname{diag}(1/2,-1/2)\), and \(a_z=\exp(zH_0)\). Then \(a_t\cdot i=ie^t\) and

\[
\Xi=G\exp\bigl(i(-\pi/2,\pi/2)H_0\bigr)\cdot(i,-i)
=\mathbb H\times\overline{\mathbb H}.
\]

Krötz uses \(h=2H_0=\operatorname{diag}(1,-1)\), so his parameter \(t\in(-\pi/4,\pi/4)\) equals our \(\phi/2\). His principal-series parameter \(\lambda\in\mathbb R\), defined by equation (5.2), equals \(2r\) when the Maaß eigenvalue is \(1/4+r^2\). Bernstein–Reznikov instead write the eigenvalue as \((1-\lambda^2)/4\), so their principal-series parameter is \(\lambda=2ir\). Thus their \(e^{\pi|\lambda|/2}\) is precisely \(e^{\pi r}\).

For an \(L^2\)-normalized spherical vector \(u_j\) of eigenvalue \(1/4+r_j^2\), the doubled identity becomes

\[
\|R_j(a_{i\phi})u_j\|_2^2
=\mathsf P_{-1/2+ir_j}(\cos 2\phi),
\qquad 0<\phi<\pi/2.
\]

Here \(\mathsf P\) is the Ferrers function on \((-1,1)\), obtained by analytic continuation of the hyperbolic spherical function. The factor \(2\phi\) and the factor \(2\) relating \(\lambda\) to \(r_j\) are both essential.

## Interior bound and quotient identity

Write \(P_{\rm abs}(s)=\sum_{E,J}|d(E,J)|e^{-2\pi sE}<\infty\) for every \(s>0\). In two upper-half-plane variables, the atomic formula extends to

\[
F^{\rm hol}(z_1,z_2)
=\left(\frac{z_1+z_2}{2i}\right)^{1/2}
\sum_{E,J}d(E,J)
e^{\pi i(E+J)z_1+\pi i(E-J)z_2}.
\]

The physical slice is \(z_1=x+iy,\ z_2=-x+iy\). The square root has a single holomorphic branch since the real part of \((z_1+z_2)/(2i)\) is positive. The cone condition \(E\geq|J|\) and absolute thermal convergence give normal convergence on every compact subset. The conversion to the conventional crown model is \((z,w)=(z_1,-z_2)\); the modular group acts diagonally on \((z,w)\).

For \(g=n_xa_{\log y}k\) in an automorphic fundamental set, the two chiral heights of \(ga_{i\phi}\cdot(i,-i)\) are bounded below by

\[
m_\phi y,
\qquad
m_\phi=\frac{\cos\phi}{1+|\sin\phi|}>0.
\]

This follows directly from the real Möbius transformation formula and compactness of \(K\); the displayed value is a valid uniform bound. The square-root prefactor is bounded by \(C_\phi\sqrt y\). Consequently

\[
|F^{\rm hol}(ga_{i\phi})|
\leq C_\phi\sqrt y\,P_{\rm abs}(m_\phi y).
\]

A positive gap \(E\geq b>0\) gives exponential decay as \(y\to\infty\), uniformly when \(\phi\) ranges over a compact subinterval of \((-\pi/2,\pi/2)\). The same estimate on small complex neighborhoods proves that

\[
U(z):=F^{\rm hol}(\,\cdot\,a_z)
\]

is an \(L^2(\Gamma\backslash G)\)-valued holomorphic map for \(|\operatorname{Im}z|<\pi/2\). This step supplies a hypothesis that scalar-valued holomorphy alone would not supply on a noncompact quotient.

Assume the scalar Fourier coefficient vanishes, so the original \(F=\sum_jc_ju_j\) lies in the cuspidal spherical subspace. Decompose its \(G\)-span into orthogonal irreducible cuspidal copies, allowing multiplicities, and let \(Q_j\) be the bounded projection onto one copy. For real \(t\), equivariance gives \(Q_jU(t)=c_jR_j(a_t)u_j\). Both sides have \(L^2\)-valued holomorphic continuations, so the identity theorem gives the same equality for complex \(t\) throughout the strip. The orthogonal complement of the cuspidal spherical \(G\)-span likewise annihilates \(U(z)\). Parseval therefore proves

\[
\boxed{\quad
\mathcal N_F(\phi)
:=\int_{\Gamma\backslash G}|F^{\rm hol}(ga_{i\phi})|^2\,dg
=\sum_j|c_j|^2\mathsf P_{-1/2+ir_j}(\cos 2\phi).
\quad}
\]

This proves the needed infinite quotient version directly. It does not assume pointwise or absolute convergence of an analytically continued spectral expansion. Haar measure on \(K\) is normalized to one. Finitely many possible exceptional parameters do not affect the large-\(r_j\) conclusions below.

## Critical boundary

The [Mehler–Dirichlet formula, DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1), specialized to order zero, gives

\[
\mathsf P_{-1/2+ir}(\cos\theta)
=\frac{\sqrt2}{\pi}\int_0^\theta
\frac{\cosh(rt)}{\sqrt{\cos t-\cos\theta}}\,dt,
\qquad 0<\theta<\pi.
\]

Elementary Laplace asymptotics at the upper integration endpoint imply, for fixed \(0<\phi<\pi/2\),

\[
\mathsf P_{-1/2+ir}(\cos2\phi)
\sim\frac{e^{2\phi r}}{\sqrt{2\pi r\sin2\phi}}
\qquad(r\to\infty).
\]

Choose \(2\phi>\pi-\varepsilon\) and absorb every fixed polynomial into the remaining exponential margin. The quotient identity then proves

\[
\sum_j|c_j|^2e^{(\pi-\varepsilon)r_j}(1+r_j)^q<\infty
\qquad\text{for every }\varepsilon>0\text{ and every fixed }q\in\mathbb R.
\]

For fixed \(r\), the same integral gives a different limiting regime:

\[
\mathsf P_{-1/2+ir}\bigl(\cos2(\pi/2-\delta)\bigr)
=\frac{2\cosh(\pi r)}{\pi}\log(1/\delta)+O_r(1),
\qquad\delta\downarrow0.
\]

In particular, even a single nonzero Maaß form has an unbounded orbital norm at the boundary. Fatou's lemma gives one direction of the following exact extended-real identity. For the other, the Mehler–Dirichlet integrand gives \(W_r(\phi)\leq\cosh(\pi r)W_0(\phi)\) for \(r\geq0\), where \(W_r(\phi)=\mathsf P_{-1/2+ir}(\cos2\phi)\), so dominated convergence applies whenever the sum is finite. Any exceptional parameters can be handled individually:

\[
\frac2\pi\sum_j|c_j|^2\cosh(\pi r_j)
=\lim_{\delta\downarrow0}
\frac{\mathcal N_F(\pi/2-\delta)}{\log(1/\delta)}.
\]

Thus an \(O(\log(1/\delta))\) bound on the **squared** orbital norm is equivalent to the critical unweighted \(\ell^2\) moment. Corresponding bounds after applying powers of the Casimir supply polynomially weighted critical moments. A polynomial boundary bound instead generally supplies only a polynomial estimate for critical weighted partial sums; it does not imply arbitrarily strong critical summability. The full theorem and endpoint argument belong in the [independent review](review.md) and main report; the source distinction here is that this boundary bound is extra information.

The thermal estimate above contains \(P_{\rm abs}(m_\phi y)\), with \(m_\phi\to0\) at the boundary. All-temperature finiteness provides no uniform quantitative bound on this expression as its argument tends to zero. It therefore gives no bound on the normalized orbital boundary norm.

Krötz's Proposition 6.1 and Theorem 7.3 give logarithmic norm growth for **one fixed irreducible representation/eigenfunction**; their constants depend on that representation. Theorem 6.6 expressly allows dependence on \(\pi\). Applying these statements to an unrestricted infinite cusp sum would require precisely the spectral summability under investigation.

## Scope of the obstruction

At the level of cuspidal spectral data, take an orthonormal Maaß sequence with \(r_j\to\infty\) and coefficients \(c_j=e^{-\pi r_j/2+\sqrt{r_j}}\). Weyl's polynomial counting bound shows that every subcritical weighted square sum is finite, whereas every critical sum \(\sum_j|c_j|^2e^{\pi r_j}(1+r_j)^q\) diverges, for any fixed \(q\). The spherical-vector norm formula makes the corresponding direct-sum orbit map holomorphic with finite norm on every smaller crown domain. Standard local Sobolev evaluation, using a slightly larger interior domain to bound derivatives, also gives a scalar-valued holomorphic automorphic cusp function on the full crown. This construction demonstrates that crown extension and interior orbital \(L^2\) control alone cannot imply the proposed endpoint estimate.

This spectral example has no asserted pure-point physical inverse Laplace transform. It refutes the proposed general analytic implication, not the more restrictive atomic uniqueness statement. A successful proof for the atomic class would need additional use of atomicity or another quantitative boundary estimate.
