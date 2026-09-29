# Vacuum interpolation and the signed chiral grid obstruction

Date: 2026-09-29. Status: derived from the primary interpolation formulas and passed [independent proof review](vacuum-interpolation-review.md), including the complex continuation, coefficient normalization, tensor residual, and signed support obstruction. This note gives an exact affine interpolation identity and an obstruction to converting it into a pure two-variable spectrum on a fixed chiral grid. It proves no new bound on κ.

The interpolation construction accommodates the imaginary vacuum momenta and absolute Gaussian convergence at every positive temperature. Its direct tensor extension leaves an explicit partial-S defect. A separate argument proves that no correction confined to finitely many chiral lattice cosets can remove that defect, even with signed coefficients. This last obstruction uses full S crossing, purity, and absolute convergence; it does not require T invariance or positivity.

## Normalization

Use the Fourier transform

\[
\widehat f(\xi)=\int_{\mathbb R}f(p)e^{-2\pi i p\xi}\,dp,
\qquad e_z(p)=e^{\pi i z p^2},\quad z\in\mathbb H.
\]

Then \(\widehat e_z=(-iz)^{-1/2}e_{-1/z}\). All half-powers use the holomorphic branch that is positive for \(-iz>0\). For holomorphic functions of z define

\[
(Rf)(z)=(-iz)^{-1/2}f(-1/z).
\]

Thus \(R^2=1\).

In the problem's notation, write

\[
x=h-a/2=p_L^2/2,\qquad
y=\bar h-a/2=p_R^2/2.
\]

The nonvacuum purity condition is \(x,y\ge0\), shifted energy is \(\widehat E=x+y\), and spin is \(J=x-y\). After removing the eta denominator, the chiral vacuum numerator is

\[
u_a(z)=e^{-\pi iaz}(1-e^{2\pi iz})
=e^{-\pi iaz}-e^{-\pi i(a-2)z}.
\tag{1}
\]

The independent right variable is \(w=-\bar\tau\in\mathbb H\); the physical locus is \((z,w)=(\tau,-\bar\tau)\). The two-variable vacuum numerator is \(V_a(z,w)=u_a(z)u_a(w)\), and its full S equation is invariance under \(R_1R_2\). Physical T acts as \((z,w)\mapsto(z+1,w-1)\).

## Interpolation input

The canonical functions \(b_n^\epsilon\), \(\epsilon\in\{+1,-1\}\), are those of Radchenko–Viazovska, [*Fourier interpolation on the real line*](https://arxiv.org/pdf/1701.00265), Section 4. Equation (22) defines them by

\[
b_n^\epsilon(p)=\frac12\int_{-1}^{1}
g_n^\epsilon(\zeta)e^{\pi i p^2\zeta}\,d\zeta,
\tag{2}
\]

on a bounded contour in the upper half-plane meeting its endpoints orthogonally. Their Proposition 1 gives the Fourier eigenvalue \(\epsilon\) and the cardinal values

\[
b_m^\epsilon(\sqrt n)=\delta_{mn}\quad(n\ge1),
\qquad b_m^+(0)=\delta_{m0}.
\tag{3}
\]

The convention is \(b_0^-=0\). The remark immediately after Proposition 1 gives \(b_m^-(0)=-2\) for positive square m and zero otherwise.

Equations (24)–(26) and Proposition 2 provide a 2-periodic generating function

\[
F_\epsilon(z,p)=\sum_{n\ge0}b_n^\epsilon(p)e^{\pi inz}
\]

and the identity, initially stated for real p,

\[
F_\epsilon(z,p)+\epsilon(-iz)^{-1/2}F_\epsilon(-1/z,p)
=e_z(p)+\epsilon(-iz)^{-1/2}e_{-1/z}(p).
\tag{4}
\]

In the linked 24-page preprint these statements are on PDF pages 9–12, numbered pages 9–12 in the paper. The extension to complex p and its use below are the present derivation.

## Complex continuation

Equation (2) makes each \(b_n^\epsilon\) an even entire function of p. Indeed, the modular input decays exponentially at the endpoints, whereas \(e^{\pi i p^2\zeta}\), and its p derivatives, are uniformly bounded for p in a compact set and \(\zeta\) on this bounded contour. Differentiation under the integral is therefore justified.

The same argument applies to the generating-kernel integral in RV equation (24), on its initial z domain. It gives a function holomorphic jointly in z and p, with p unrestricted in \(\mathbb C\). For \(\operatorname{Im}z>1\), its Fourier series agrees with the series of the entire coefficient functions in (2); convergence there is uniform on compact p sets.

The contour continuation in the proof of RV Proposition 2 remains valid for complex p. Its extra factors are \(e^{\pi i p^2\zeta}\) and \(e^{\pi i p^2(-1/\zeta)}\), along fixed bounded arcs separated from zero. The endpoint estimates remain uniform on compact p sets. At the possible special point \(\zeta=i\), the cancellation used for \(\epsilon=-1\) still holds: the two exponential terms coincide for every complex p. Continuation to subsequent z patches uses (4) and 2-periodicity, introducing only entire functions of p. Patch identities hold for real p by the original theorem, and hence hold for every complex p by the one-variable identity theorem.

Consequently \(F_\epsilon\) is jointly holomorphic on \(\mathbb H\times\mathbb C\), 2-periodic in z, and satisfies (4) for every complex p. Its Fourier series has no negative index: this is true in the initial neighborhood of the cusp and is preserved by uniqueness of Laurent coefficients on the punctured disk \(q_{1/2}=e^{\pi iz}\).

This also supplies precisely the convergence estimate needed here. For any compact \(K\subset\mathbb C\) and \(\delta>0\), set \(\eta=\delta/\pi\). Fourier coefficient extraction on \(z\in[-1,1]+i\eta\) gives

\[
b_n^\epsilon(p)=\frac{e^{\pi n\eta}}2
\int_{-1}^{1}F_\epsilon(v+i\eta,p)e^{-\pi inv}\,dv,
\]

so

\[
\boxed{\sup_{p\in K}|b_n^\epsilon(p)|\le C_{K,\delta}e^{\delta n}}
\qquad(n\ge0).
\tag{5}
\]

In particular, imaginary evaluation does not need a tempered-distribution extension of the Fourier transform. The identities here are holomorphic Gaussian identities, and (5) proves absolute convergence at every \(\operatorname{Im}z>0\). This argument applies to both signs.

For comparison, a sharper estimate for the plus family follows from [Berghaus–Bondarenko–Radchenko–Seip–Sun, Theorem 1.4](https://arxiv.org/html/2512.18677v1): for a>0 and n≥1,

\[
|b_n^+(i\sqrt a)|
\ll n^{1/4}(1+\log^2 n)e^{2\pi\sqrt{na}}.
\tag{6}
\]

The proof of the affine identity only needs (5).

## Affine vacuum identity

For real b, let \(\xi_b\) be any square root of \(-b\). Evenness removes the choice of sign. Define

\[
c_n^\epsilon(a)=b_n^\epsilon(\xi_a)-b_n^\epsilon(\xi_{a-2}),
\qquad
C_a^\epsilon(z)=\sum_{n\ge0}c_n^\epsilon(a)e^{\pi inz}.
\tag{7}
\]

All coefficients are real: an even entire function real on \(\mathbb R\) has a power series with real coefficients in \(p^2\), and both squared arguments in (7) are real. Equation (5) gives

\[
\sum_{n\ge0}|c_n^\epsilon(a)|e^{-\pi tn}<\infty
\qquad\text{for every }t>0.
\tag{8}
\]

Subtracting (4) at \(p=\xi_a\) and \(p=\xi_{a-2}\) proves

\[
\boxed{(1+\epsilon R)C_a^\epsilon=(1+\epsilon R)u_a.}
\tag{A}
\]

Equivalently, with \(H_a^\epsilon=u_a-C_a^\epsilon\),

\[
RH_a^\epsilon=-\epsilon H_a^\epsilon.
\tag{9}
\]

In particular, \(H_a^-\) is a signed chiral S-invariant completion for every real a. For a>2, both terms of the prescribed vacuum numerator have imaginary momentum, and all terms of its real tail have \(p^2=n\ge1\).

The zero index must be treated asymmetrically. Since \(b_0^-=0\),

\[
c_0^-(a)=0.
\]

But \(c_0^+(a)\) need not vanish and is retained in every formula. There is no freedom to discard its contribution when using (A).

This particular chiral completion does not provide a growing gap. To check this without a numerical estimate, use the source identities (3) and the following remark:

\[
c_1^-(0)=b_1^-(0)-b_1^-(\sqrt2)=-2-0=-2.
\tag{10}
\]

Because (7) is entire in a, \(c_1^-(a)\) is not identically zero. Its real zeros are isolated. Therefore, away from a discrete exceptional set, the real tail of \(H_a^-\) has a nonzero coefficient already at \(p^2=1\), or \(x=1/2\). This statement concerns the displayed signed chiral construction and is not a bound on another completion or on κ.

## Two-variable defect

Suppress a and write \(u=u_a\), \(C^\pm=C_a^\pm\), and \(V=u\otimes u\). Define the two real-real series

\[
D=\frac12(C^+\otimes C^-+C^-\otimes C^+),
\qquad
A=\frac12(C^+\otimes C^--C^-\otimes C^+).
\tag{11}
\]

Their double sums converge absolutely at every pair of positive temperatures by (8). Their coefficients are respectively

\[
d_{nm}=\frac12(c_n^+c_m^-+c_n^-c_m^+),
\qquad
a_{nm}=\frac12(c_n^+c_m^--c_n^-c_m^+).
\tag{12}
\]

Here \(d_{00}=a_{00}=0\), but the boundary coefficients involving exactly one zero index can be nonzero because \(c_0^+\) is retained.

Equation (A) gives \((1+R)C^+=u+Ru\) and \((1-R)C^-=u-Ru\). Expand

\[
\begin{aligned}
(1-R_1R_2)V
&=\frac12\big[(u+Ru)\otimes(u-Ru)
+(u-Ru)\otimes(u+Ru)\big]\\
&=\frac12\big[(1+R_1)(1-R_2)(C^+\otimes C^-)
+(1-R_1)(1+R_2)(C^-\otimes C^+)\big].
\end{aligned}
\]

This proves the exact identity

\[
\boxed{(1-R_1R_2)V=(1-R_1R_2)D+(R_1-R_2)A.}
\tag{B}
\]

Thus the pure real-grid trial numerator \(V-D\) leaves the explicit defect \((R_1-R_2)A\). The partial transformations are essential; they are not the full two-dimensional Fourier transform.

The other immediate construction, \(H_a^-\otimes H_a^-\), is invariant under \(R_1R_2\), but expands as

\[
V-u\otimes C^- -C^-\otimes u+C^-\otimes C^-.
\]

For a>2 the middle terms have one imaginary and one real momentum and violate purity. Equation (B) exposes the defect left by trying to retain only real-real terms.

Every real-real node in (11) has

\[
p_L^2=n,\quad p_R^2=m,\quad
x=n/2,\quad y=m/2,\quad J=(n-m)/2.
\tag{13}
\]

T invariance would in addition require matching parity of n and m. Projecting onto matching parity does not establish S invariance. The next result is stronger: no pure signed completion restricted to this grid can satisfy full S, regardless of parity.

## Signed chiral support obstruction

Fix a>0. Suppose a candidate primary numerator has the prescribed vacuum (1) and a pure signed nonvacuum series

\[
P(s,t)=\sum_\alpha d_\alpha
e^{-2\pi(sx_\alpha+ty_\alpha)},\qquad x_\alpha,y_\alpha\ge0,
\tag{14}
\]

where coefficients may be real or complex, and

\[
\sum_\alpha |d_\alpha|e^{-\lambda(x_\alpha+y_\alpha)}<\infty
\qquad\text{for every }\lambda>0.
\tag{15}
\]

Assume full S crossing for this numerator. Then neither chiral projection can be contained in a finite union of lattice cosets with positive spacings, even after finitely many exceptional states.

Here s and t are independent inverse temperatures. Condition (15) gives normal convergence for \(\Re s,\Re t>0\), since both real parts bound a positive multiple of \(x_\alpha+y_\alpha\). If S invariance is assumed first on the physical upper half-plane, it extends to the independent variables by holomorphic uniqueness on the physical totally real locus. One can verify that uniqueness locally by expanding in powers of a complex displacement and its conjugate. This is the same continuation used in the existing [chiral spectral report](../chiral-spectrum/REPORT.md), with absolute values providing all required convergence bounds.

For

\[
H(s,t)=u_a(is)u_a(it)+P(s,t),
\]

the independent-temperature equation is

\[
H(s,t)=(st)^{-1/2}H(1/s,1/t).
\tag{16}
\]

Fix complex s with \(\Re s>0\), and let positive real t tend to zero. Since \(\Re(1/s)>0\), purity and (15) give

\[
|P(1/s,1/t)|
\le P_{\mathrm{abs}}(\Re(1/s),1)<\infty
\qquad(0<t\le1).
\tag{17}
\]

Multiply (16) by \(\sqrt t\,e^{-\pi a/t}\). The original-channel vacuum vanishes in this normalization, and (17) removes the transformed nonvacuum term. The transformed vacuum gives

\[
\boxed{
\lim_{t\downarrow0}\sqrt t\,e^{-\pi a/t}P(s,t)
=K_a(s)
=s^{-1/2}\left[e^{\pi a/s}-e^{\pi(a-2)/s}\right].
}
\tag{C}
\]

This is a pointwise limit at each \(\Re s>0\). No positivity or bounded variation of the normalized family is being asserted.

For the particular grid \(x_\alpha\in\frac12\mathbb Z_{\ge0}\), the left side of (14) obeys \(P(s+2i,t)=P(s,t)\). Thus (C) would make \(K_a\) 2i-periodic. But, for any positive real s,

\[
K_a(s+2ik)=2\pi(s+2ik)^{-3/2}
+O_a(|s+2ik|^{-5/2})\longrightarrow0
\]

as \(|k|\to\infty\), whereas \(K_a(s)>0\). This contradiction already excludes the RV grid.

For the finite-coset statement, suppose

\[
x_\alpha\in\bigcup_{j=1}^r(\beta_j+h_j\mathbb Z),
\qquad h_j>0.
\tag{18}
\]

Let \((T_{i/h}f)(s)=f(s+i/h)\). The commuting operator

\[
\mathcal D=\prod_{j=1}^r
\left(T_{i/h_j}-e^{-2\pi i\beta_j/h_j}\right)
\tag{19}
\]

annihilates every summand of P: for each allowed x at least one factor vanishes. Taking the finite linear combination of limits in (C) implies \(\mathcal D K_a=0\).

An elementary Gaussian integral, subtracting its parameters a and a−2, gives

\[
K_a(s)=\int_0^\infty e^{-2\pi sx}\rho_a(x)\,dx,
\quad \Re s>0,
\]

\[
\rho_a(x)=\frac{\sqrt2}{\sqrt x}
\left[\cosh(2\pi\sqrt{2ax})
-\cosh(2\pi\sqrt{2(a-2)x})\right].
\tag{20}
\]

When a<2 the second cosh is interpreted as the corresponding cosine. For every a>0, \(\rho_a(x)>0\) for x>0; it behaves as \(8\sqrt2\pi^2\sqrt x\) at zero and has at most exponential growth in \(\sqrt x\) at infinity. Thus every positive exponential tilt is integrable. Formula (20), including its normalization, agrees with the existing [chiral spectral report](../chiral-spectrum/REPORT.md).

Applying (19) under this convergent integral gives

\[
\mathcal D K_a(s)=\int_0^\infty e^{-2\pi sx}\rho_a(x)
\prod_{j=1}^r
\left(e^{-2\pi ix/h_j}-e^{-2\pi i\beta_j/h_j}\right)\,dx.
\tag{21}
\]

The product in (21) vanishes only on the union of the cosets in (18), a countable set. Hence its product with \(\rho_a\) is not zero almost everywhere. Its Laplace transform cannot vanish identically: for a fixed positive tilt, holomorphic continuation of a vanishing transform to a vertical line would give a vanishing Fourier transform of an integrable, nonzero function, contradicting Fourier uniqueness. This contradicts \(\mathcal D K_a=0\).

Finitely many exceptional states do not change the argument. Their contribution to \(\sqrt t e^{-\pi a/t}\mathcal D P(s,t)\) tends to zero, because each exceptional exponential remains bounded as t tends to zero. Exchanging the two chiralities proves the other projection statement.

## Consequence and scope

The pure real-grid candidate \(V-D\) satisfies the absolute convergence hypotheses (15). Therefore (B)'s defect \((R_1-R_2)A\) is not identically zero for any a>0. No absolutely Gaussian-convergent signed correction supported on that grid, or on finitely many chiral lattice cosets, can turn it into a pure full-S completion. Allowing an origin coefficient, matching parity, changing multiplicities, or adding finitely many exceptional real states does not evade the obstruction.

This result sharpens the finite-coset arithmetic consequence of the positive chiral density theorem to signed absolutely convergent spectra. It does not infer dense support for arbitrary signed spectra: the proof uses exact translation annihilators, not a weak-convergence theorem for signed measures.

The affine chiral identity (A) remains valid and gives a concrete source representation with every-positive-temperature convergence. The obstruction concerns converting it into a pure two-variable completion while retaining a finite collection of chiral grids. It leaves open correlated supports with unrestricted chiral phases, conditionally convergent constructions outside (15), and methods that introduce other censored terms. The latter two classes do not by themselves satisfy the target problem. No positivity theorem, integerization theorem, growing-gap construction, or new κ bound is claimed.
