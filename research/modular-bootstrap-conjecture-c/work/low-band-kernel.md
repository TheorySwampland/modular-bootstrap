# The low-band kernel

Date: 12 September 2026. Scope: the full integer-spin, uncensored energy kernel used in the [continuous reference construction](gapped-continuous-reference.md). The kernel is independent of the central charge. Its canonical zeroth terms are included throughout.

This note proves that the low-band equation is a rank-one subtraction from a strictly positive operator. There is exactly one exceptional cutoff, already in the scalar band,

\[
\sqrt{\frac{\zeta(3)}{4\pi^2\zeta(2)}}<b_*<\frac14.
\]

Every cutoff \(b\ge1/4\) is consequently invertible. The constant-response denominator \(\mathfrak a_b(P_b^{-1}g_b)\) has only locally finitely many zeros, so a proportional cutoff can also avoid those zeros. An explicit full-spin null seed also shows that the Hilbert-space inverse cannot have a polynomial bound as \(b\to\infty\), even after choosing cutoffs. These results do not determine the sign of the repair continuum or prove Conjecture C.

## Convention

Use \(e=\Delta-a\), integer spin \(j\), and

\[
w_0(e)=e,\qquad w_j(e)=\sqrt{e^2-j^2}\ (j\ne0),\qquad
\mathcal H_b=\bigoplus_{|j|<b}L^2((|j|,b),de/w_j(e)).
\]

A continuous primary density \(\rho_j\) is represented by \(f_j=w_j\rho_j\). Let \(Q_{jJ}\) be the exact entire numerator kernel in equation (2) of the [reference construction](gapped-continuous-reference.md#convention), and define

\[
(K_bf)_j(e)=\sum_{|J|<b}\int_{|J|}^bQ_{jJ}(e,E)f_J(E)\frac{dE}{w_J(E)},\qquad A_b=I+K_b.
\tag{1}
\]

The [compact-operator argument](gapped-continuous-reference.md#compact-low-band-operator) proves that \(K_b\) is self-adjoint and Hilbert–Schmidt. Its output is entire in energy; its scalar component is \(O(e)\) at zero. It also identifies the \(-1\) eigenspace with that on the finite signed-measure space \(X_b\). Thus a conclusion about invertibility of \(A_b\) below applies to the total-variation formulation used for exact gap cancellation. The quantitative norm bound at the end is specifically a Hilbert-space bound.

Write

\[
(g_b)_0(e)=\sqrt e,\qquad (g_b)_j=0\ (j\ne0),\qquad
P_b=I+K_b+12|g_b\rangle\langle g_b|.
\tag{2}
\]

The inner product is antilinear in its first argument, and \(|g\rangle\langle g|f=g\langle g,f\rangle\). In particular \(\|g_b\|^2=b\). Scalar threshold atoms remain separate; none is an element of \(\mathcal H_b\).

## Canonical point-pair identity

Let \(u(z,w)=|z-w|^2/(4yy')\), \(k_s(u)=\frac14(1+u)^{-s}\), and \(\mathcal A_s(z,w)=\sum_{\gamma\in\Gamma}k_s(u(z,\gamma w))\), where \(\Gamma=PSL(2,\mathbb Z)\). For \(\Re s>1\), all the following operations are absolutely convergent. Horizontal Fourier transformation of the translation sum gives the exact formula

\[
\mathcal A_s(z,w)=C_s(y')^s\sum_{J\in\mathbb Z}e^{-2\pi iJx'}\int_{|J|}^{\infty}(E^2-J^2)^{s-1}e^{-2\pi Ey'}\mathcal P_{E,J}(z;s)\,dE,
\qquad C_s=\frac{2^{2s-1}\pi^{2s}}{\Gamma(s)^2}.
\tag{G1}
\]

In particular \(C_{1/2}=1\). To check constants, the Fourier transform in the horizontal difference of \(4^{s-1}(yy')^s(X^2+(y+y')^2)^{-s}\) equals the Laplace integral in (G1) multiplied by \(C_s(yy')^s\). For nonzero \(J\), this follows from the standard integral representation of \(K_{s-1/2}\). The scalar case follows directly from the Gamma integral and agrees with the \(J\to0\) limit.

The point of (G1) is that its Poincaré family is exactly the canonical family fixed in the [seed note](spinning-seed-route.md#seed-and-regularization), with the same parameter \(s\); no guess about compatibility between two regularizations is needed.

For each fixed \(J\), the nonconstant part of the seed can also be written

\[
\mathcal P_{E,J}(z;s)=\mathcal P_{0,J}(z;s)+\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}y_\gamma^s e^{2\pi iJx_\gamma}\bigl(e^{-2\pi E y_\gamma}-1\bigr).
\tag{G2}
\]

The second series is locally normal for \(\Re s>0\), for complex \(E\) in compact sets. For real \(E\ge0\), it grows at most linearly in \(E\), locally in \(s,z\), by \(|1-e^{-t}|\le t\). Thus continuation of (G1) can be done at each fixed input Fourier mode without a problematic large-energy remainder. The only endpoint pole near \(s=1/2\) is the scalar factor \(E^{2s-2}\).

Write \(s=1/2+\epsilon\). In the sense of distributions on the closed positive half-line,

\[
E_+^{-1+2\epsilon}=\frac{\delta_0}{2\epsilon}+\operatorname{FP}\frac1E+O(\epsilon).
\]

Since \(\mathcal P_{0,0}(z;s)=\mathcal E(z,s)\), \(\mathcal E(z,1/2)=0\), and \(\mathcal P_{E,0}(z,1/2)=O(E)\), the product has finite limit

\[
\lim_{\epsilon\to0}E_+^{-1+2\epsilon}\mathcal P_{E,0}(z;1/2+\epsilon)
=\frac12\mathcal E_s'(z,1/2)\delta_0(E)+\frac{\mathcal P_{E,0}(z;1/2)}E\,dE.
\tag{G3}
\]

This proves that the scalar endpoint correction is confined to the input zero-energy axis. There is no remaining pole, so the factor \((y')^{s-1/2}\) tends to one without creating an off-axis logarithmic correction. The continuation therefore introduces no additional kernel on positive input energy.

After restricting to positive input energy and then positive output energy, the double primary inverse of \(\mathcal A_{1/2}\) is therefore exactly the identity plus the full kernel \(K\) from equation (2) of the [reference construction](gapped-continuous-reference.md#convention), including all nonzero-spin continued Kloosterman constants. The output scalar atoms \(c_J\delta_0\) are deliberately discarded by the restriction to positive output energy. In the coordinates of that note, the identity kernel is \(w_j(e)\delta_{jJ}\delta(e-E)\).

## Spectral representation

We use the noncompact automorphic spectral expansion with continuous measure \(dr/(4\pi)\), as recorded in [Huang–Xu, arXiv:1508.02799v2, §2.3, immediately after (2.27)](https://arxiv.org/pdf/1508.02799v2), inspected on 12 September 2026. The transform and its continuation to the present parameter are derived here.

The Selberg transform can be checked by integrating against \(y^{1/2+ir}\) at the base point \(i\). Integrating over \(x\) first and then applying the beta integral gives

\[
h_s(r)=\pi\frac{\Gamma(s-1/2+ir)\Gamma(s-1/2-ir)}{\Gamma(s)^2}.
\tag{G4}
\]

The duplication formula cancels the intermediate factors \(4^{s-1}\sqrt\pi\Gamma(s-1/2)/\Gamma(2s-1)\). At the target parameter,

\[
h_{1/2}(r)=\frac\pi{r\sinh(\pi r)}>0\quad(r\in\mathbb R\setminus\{0\}),
\qquad h_{1/2}(i/2)=-2\pi.
\tag{G5}
\]

Here \(\mathcal E(z,s)=\mathcal P_{0,0}(z;s)\) is normalized with constant term \(y^s+\varphi(s)y^{1-s}\), where \(\varphi(s)=\xi(2s-1)/\xi(2s)\) and \(\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)\). The normalized constant eigenfunction has squared value \(3/\pi\), so its kernel contribution is exactly \(-6\).

There are no nonconstant complementary-series eigenfunctions for this group. One can avoid reliance on numerical spectral certification: if \(S=\{|x|\le1/2,\ y\ge\sqrt3/2\}\) and \(\mathcal F\) is the standard domain, inversion injects \(S\setminus\mathcal F\) into \(\mathcal F\). Conformal invariance of Dirichlet energy gives \(\mathcal D_S(f)\le2\mathcal D_{\mathcal F}(f)\). A cusp eigenfunction has zero horizontal mean, so the circle Poincaré inequality gives

\[
2\lambda\|f\|_{L^2(\mathcal F,d\mu)}^2\ge4\pi^2\int_S|f|^2\,dxdy\ge3\pi^2\|f\|_{L^2(\mathcal F,d\mu)}^2.
\]

Thus every cuspidal eigenvalue is at least \(3\pi^2/2>1/4\). Nonconstant residual spectrum is absent because \(\varphi(s)=\xi(2s-1)/\xi(2s)\) has no pole on \((1/2,1)\); the denominator has no zero there, and the numerator is finite.

The continuous integrand at \(r=0\) is regular after pairing: \(\mathcal E(z,1/2+ir)=O(r)\) by the functional equation and \(\varphi(1/2)=-1\), whereas \(h_{1/2+\epsilon}(r)=O((\epsilon^2+r^2)^{-1})\). The product of the two Eisenstein factors is \(O(r^2)\). This justifies the limiting continuous contribution locally in the spatial variables, including the endpoint \(r=0\). After subtracting the constant term, the continued spectral expansion has nonnegative multipliers. The passage to the energy quadratic form requires the test-domain argument below.

### Energy test domain

It is insufficient to say merely that inverse Laplace transformation preserves positivity. Use first the dense domain

\[
\mathcal D_b=\bigoplus_{|j|<b}C_c^\infty((|j|,b))\subset\mathcal H_b.
\tag{G6}
\]

For a Maass form with expansion \(u(z)=\sqrt y\sum_{j\ne0}\rho_u(j)K_{ir}(2\pi|j|y)e^{2\pi ijx}\), the primary inverse numerator on \(e>|j|\) is

\[
v_{u,j}(e)=\rho_u(j)\cos\!\left(r\operatorname{arcosh}(e/|j|)\right),\qquad v_{u,0}=0.
\tag{G7}
\]

For \(\mathcal E(z,1/2+ir)\), the nonzero-spin numerator has the same cosine with the usual Eisenstein Fourier coefficient. Its scalar numerator is

\[
v_{r,0}(e)=\frac{(2\pi e)^{-ir}}{\Gamma(-ir)}+\varphi(1/2+ir)\frac{(2\pi e)^{ir}}{\Gamma(ir)}.
\tag{G8}
\]

The generalized inverse at \(e=0\) is not an ordinary finite measure; (G8) is asserted only on \(e>0\). This is sufficient on (G6). Every spectral pairing with \(f\in\mathcal D_b\) decays faster than any power of \(r\), after extracting the standard Gamma/Fourier-coefficient exponential factors. In (G7), integrate repeatedly in \(t=\operatorname{arcosh}(e/|j|)\); the test is supported away from \(t=0\). In (G8), integrate repeatedly in \(\log e\).

For completeness, the required fixed-spin Maass coefficient estimate \(|\rho_u(j)|\ll_j e^{\pi r/2}(1+r)^N\) need not be a conjectural arithmetic estimate. Integrate the fixed Fourier mode over the cusp strip \(1\le y\le2\), whose norm is bounded by \(\|u\|_2=1\). The identity relating \(K_{ir}\) to \(I_{\pm ir}\), together with the latter's power series, gives on a fixed compact positive argument interval an amplitude comparable to \(e^{-\pi r/2}r^{-1/2}\) times \([\cos(\mathrm{phase})+O_j(r^{-1})]\). Its squared integral in \(dy/y\) is bounded below by a positive multiple of \(e^{-\pi r}/r\). Hence one may take a polynomial bound of order \(r^{1/2}\). The polynomial counting bound \(\#\{u:|r_u|\le T\}=O(T^2)\) follows from [Miller, arXiv:math/0006058v1, Theorem 1.1](https://arxiv.org/pdf/math/0006058v1), inspected on 12 September 2026. Together with (G5), it gives absolute convergence after testing. The analogous Eisenstein estimate follows from its explicit Gamma and zeta factors and the standard bound for \(1/\zeta(1+2ir)\).

Termwise inverse on this test domain is consequently justified in distributions. It yields

\[
\langle f,(I+K_b)f\rangle+12|\langle g_b,f\rangle|^2
=\sum_u h_{1/2}(r_u)|\langle v_u,f\rangle|^2+\frac1{4\pi}\int_{\mathbb R}h_{1/2}(r)|\langle v_r,f\rangle|^2\,dr\ge0,
\tag{G9}
\]

where \((g_b)_0(e)=\sqrt e\) and \((g_b)_j=0\) otherwise. The rank-one constant is checked directly: the inverse of \(y^{-1/2}\) under the convention \(e^{-2\pi ey}\) is \(\sqrt2 e^{-1/2}\), so the inverse of the modular constant \(-6\) has scalar numerator \(-12\sqrt{eE}\).

The left side is bounded on \(\mathcal H_b\), since \(K_b\) is Hilbert–Schmidt and \(g_b\in\mathcal H_b\), with \(\|g_b\|^2=b\). Density extends its positivity to every \(f\in\mathcal H_b\).

## Positive compression

**Theorem 1.** For every finite \(b>0\), \(P_b\) is strictly positive and boundedly invertible on \(\mathcal H_b\).

The Gram identity (G9) proves nonnegative quadratic form. Suppose \(\langle f,P_bf\rangle=0\), and extend \(f\) by zero to any larger band \(B>b\). The operators and \(g_b\) are consistent under compression, so \(\langle f,P_Bf\rangle=0\). Positivity implies \(P_Bf=0\).

For each old nonzero spin, the equation on the new energy interval gives \((K_Bf)_j=0\) on \((b,B)\). Entire dependence on energy makes this component identically zero. For the scalar component, put \(m=\langle g_b,f\rangle\). Its exterior equation is

\[
(K_Bf)_0(e)=-12m\sqrt e,\qquad b<e<B.
\]

Both sides are real analytic on \(e>0\), so the equation holds on that whole interval. The left side is \(O(e)\) at zero. Dividing by \(\sqrt e\) and taking \(e\downarrow0\) gives \(m=0\), and then the scalar component also vanishes identically. Returning to the equation inside the old band proves \(f=0\).

Thus \(P_b\) is positive and injective. Since it is identity plus compact, it has a bounded inverse and a strictly positive coercivity constant for this fixed \(b\). No uniform lower bound on that constant is asserted.

### Rank-one formula

Set

\[
C_b=\langle g_b,P_b^{-1}g_b\rangle>0.
\]

Conjugating \(A_b=P_b-12|g_b\rangle\langle g_b|\) by \(P_b^{-1/2}\) gives identity minus one rank-one operator. It follows that \(A_b\) has at most one negative eigenvalue and at most a one-dimensional kernel. It is invertible exactly when \(12C_b\ne1\), in which case

\[
A_b^{-1}=P_b^{-1}
+\frac{12}{1-12C_b}
|P_b^{-1}g_b\rangle\langle P_b^{-1}g_b|.
\tag{3}
\]

This formula is a quadratic-form statement. It does not say that \(P_b^{-1}\) preserves pointwise nonnegativity.

The variational identity

\[
C_b=\sup_{f\in\mathcal H_b}
\left(2\operatorname{Re}\langle g_b,f\rangle-\langle f,P_bf\rangle\right)
\tag{4}
\]

shows that \(C_b\) is nondecreasing under extension of the band. The unique optimizer is \(P_b^{-1}g_b\). We need no growth rate for \(C_b\) below.

## Unique exceptional cutoff

**Theorem 2.** There is exactly one \(b_*>0\) for which \(A_b\) fails to be invertible. It satisfies

\[
\boxed{\sqrt{\frac{\zeta(3)}{4\pi^2\zeta(2)}}<b_*<\frac14.}
\tag{5}
\]

At \(b=b_*\) the kernel is one-dimensional. Below \(b_*\), \(A_b\) is strictly positive; above \(b_*\), it has exactly one negative eigenvalue and no kernel. This conclusion holds when arbitrarily many integer-spin sectors have entered the band.

First recall why negative eigenvalue branches of \(K_b\) strictly decrease with \(b\). Compression and min–max give nonincrease. Equality for the \(k\)-th negative branch would produce a nonzero vector in the span of the first \(k\) old eigenvectors, orthogonal to the first \(k-1\) new ones, whose old and new Rayleigh bounds coincide. It would be a new eigenvector supported in the old band. The exterior equation and entire kernel would make every old spin component vanish identically, a contradiction. The Hilbert–Schmidt compression is norm-continuous, including at integer thresholds, where the new reference mass is \(O(\sqrt{b-|j|})\). This proves the strict monotonicity and continuity needed here.

Theorem 1 allows at most one eigenvalue of \(K_b\) below \(-1\). If the \(k\)-th negative branch with \(k\ge2\) reached \(-1\), strict decrease would put at least \(k\) eigenvalues below \(-1\) at a larger cutoff. Hence only the lowest branch can reach \(-1\), and it can do so at most once.

Existence and the bracket require only the scalar region \(b<1\). There,

\[
Q_{00}(e,E)=\sum_{s\ge1}\frac{\phi(s)}s
\left[\cos\!\left(\frac{4\pi\sqrt{eE}}s\right)-1\right],
\tag{6}
\]

with \(\phi\) the Euler totient. The quadratic cosine estimate gives

\[
|Q_{00}(e,E)|<8\pi^2\frac{\zeta(2)}{\zeta(3)}eE,\qquad e,E>0.
\]

Consequently,

\[
\|K_b\|\le\|K_b\|_{\rm HS}
<4\pi^2\frac{\zeta(2)}{\zeta(3)}b^2.
\tag{7}
\]

This proves the strict lower endpoint in (5). At \(b=1/4\), the denominator-one cosine argument belongs to \([0,\pi]\). The inequality \(1-\cos x\ge2x^2/\pi^2\), strict for \(0<x<\pi\), gives \(Q_{00}(e,E)<-32eE\); all other denominators are nonpositive. Testing with \(f(e)=e\) yields

\[
\frac{\langle f,K_bf\rangle}{\|f\|^2}
<-\frac{32(b^2/2)^2}{b^2/2}=-16b^2=-1.
\tag{8}
\]

Thus the lowest eigenvalue crosses \(-1\) between the stated endpoints. The rank-one form gives its nullity, and strict monotonicity gives the asserted inertia on either side.

In particular, a proportional cutoff such as \(b=a/400\) is automatically invertible for all sufficiently large \(a\). The formerly generic-cutoff step in the signed construction requires no avoidance of further exceptional energies. This removes an existence restriction but does not estimate the solved seed or its exterior continuum.

## Constant-response zero

Let \(P_b\) and \(g_b\) be as in (2), and let \(\mathfrak a_b\) be the scalar-threshold functional in equation (30) of the [continuous reference construction](gapped-continuous-reference.md#exact-signed-cancellation). In weighted density coordinates,

\[
(g_b)_0(e)=\sqrt e,
\qquad
(g_b)_j=0\quad(j\ne0),
\]

and

\[
\mathfrak a_b(f)
=-\int_0^b f_0(e)\frac{de}{e}
+2\sum_{0<|j|<b}d(|j|)
\int_{|j|}^b f_j(e)\frac{de}{\sqrt{e^2-j^2}}.
\]

Define the real response

\[
d_b=\mathfrak a_b(P_b^{-1}g_b).
\tag{D1}
\]

Its mass integrals converge: the equation for \(P_b^{-1}g_b\) gives scalar coordinate \(O(\sqrt e)\), while every nonzero coordinate is bounded at its lower endpoint. The following result concerns the actual full set of spins \(|j|<b\).

**Theorem 3.** The zero set of \(d_b\) in \((0,\infty)\) is locally finite. The response is real analytic between integer spin openings and is real analytic in \(\sqrt{b-N}\) on the upper side of each integer \(N\ge1\), including its endpoint value. No global sign or effective separation from zero is asserted.

In particular, for every interval \([\kappa_1a,\kappa_2a]\) with fixed \(\kappa_2>\kappa_1>0\), there are cutoffs outside this zero set. For sufficiently large \(a\), these also lie above the unique exceptional cutoff of \(A_b\), so the [threshold-compatible Schur formula](research-log.md#threshold-compatible-limiting-source) can be used there without an additional nonvanishing assumption. This does not justify a preassigned cutoff such as \(b=a/400\).

For the allowed sequence \(a_K=100K/31\), one can also choose a single real \(\kappa\in[1/400,1/200]\) for which \(d_{\kappa a_K}\ne0\) for every \(K\). Indeed the locally finite zero set is countable, so the union of its rescaled copies \(\{z/a_K:d_z=0\}\) over all \(K\) is countable. Every \(\kappa\) outside that union works, and \(A_{\kappa a_K}\) is invertible for all sufficiently large \(K\). This existence statement does not specify a value or guarantee a rational choice. It permits the fixed-ratio source asymptotics to be combined with nonzero threshold denominators along the same sequence.

### Fixed finite spin system

Fix an integer \(N\ge0\), keep the spin set \(|j|\le N\), and initially take real \(b>N\). For \(n=|j|\ge1\), use rapidity coordinates

\[
L_n(b)=\operatorname{arcosh}(b/n),
\qquad
e_j(t;b)=n\cosh(tL_n(b)),
\qquad 0\le t\le1.
\tag{D2}
\]

Then \(de/w_j(e)=L_n(b)dt\). In the scalar sector use \(e=bt\) and \(de/e=dt/t\).

Work on the fixed complex Banach space

\[
\mathcal Y_N=C([0,1])\oplus\bigoplus_{0<|j|\le N}C([0,1]),
\]

where the first coordinate \(F_0(t)\) represents the weighted scalar density \(f_0(bt)=\sqrt t\,F_0(t)\), and each other coordinate is simply \(f_j(e_j(t;b))\). This scalar normalization supplies ordinary finite mass and does not claim that scalar mass is bounded on the full Hilbert space.

Use the exact numerator kernel \(Q_{jJ}\), including its continued zeroth terms, to define an operator \(\mathcal P_N(b)\) on this fixed space. Its kernel part is the identity plus the continued version of \(K\), and in the scalar block it also includes

\[
12b\int_0^1F_0(s)\,ds.
\tag{D3}
\]

Equation (D3) is the scalar coordinate of the kernel \(12\sqrt{eE}\) after dividing the output by \(\sqrt t\). Outside the real axis this is a holomorphic kernel continuation; it is not formed by conjugating the complex parameter inside a Hilbert-space bra.

The scalar kernel zeros

\[
Q_{00}(e,E)=O(eE),\qquad
Q_{0J}(e,E)=O(e),\qquad
Q_{j0}(e,E)=O(E)
\tag{D4}
\]

make all scalar integrals norm-convergent on \(\mathcal Y_N\). For example the scalar-input integrand is \(Q_{j0}(e,bs)F_0(s)/\sqrt s\), and division of a scalar output kernel by \(\sqrt t\) leaves a continuous function at \(t=0\). Every kernel is continuous on its fixed compact parameter square after these factors are extracted. Thus \(\mathcal P_N(b)\) is identity plus compact.

### Continuation to a reversed censored interval

Continue \(b\) from the real region \(b>N\) through the upper half-plane, taking the branch of \(L_n\) that is positive on \((n,\infty)\). On the open first quadrant these functions and the operator \(\mathcal P_N\) are holomorphic. They also continue to a neighborhood of \(b=0\) on this branch, where

\[
L_n(0)=\frac{i\pi}{2},
\qquad
e_j(t;0)=n\cos(\pi t/2).
\tag{D5}
\]

The nonzero-spin energy interval has become the real censored interval from \(n\) down to zero, while its continued integration weight is imaginary:

\[
L_n(0)dt=\frac{i\pi}{2}dt
=i\frac{|de|}{\sqrt{n^2-e^2}}.
\]

There is no singularity in the energy kernel on this interval. Each cosine in its defining formula is an entire even power series, so \(Q_{jJ}(e,E)\) is real for real energies even when they are censored. Reciprocity remains

\[
Q_{jJ}(e,E)=Q_{Jj}(E,e).
\]

The continued Kloosterman constants are real as well: they are real in their original real domain of absolute convergence and retain Schwarz reflection under continuation.

At \(b=0\), (D4) kills both mixed scalar blocks and the scalar kernel block; (D3) also vanishes. The remaining nonzero-spin block is

\[
I+iT_N,
\]

where \(T_N\) has kernel

\[
\frac\pi2 Q_{jJ}\!\left(n\cos(\pi t/2),\,|J|\cos(\pi s/2)\right)
\tag{D6}
\]

on the finite direct sum of ordinary \(L^2([0,1],dt)\) spaces. It is a real symmetric bounded kernel, hence compact self-adjoint. Therefore \(I+iT_N\) is invertible on that Hilbert space: its quadratic pairing has real part \(\|f\|^2\).

It is also invertible on the corresponding finite sum of continuous-function spaces. The operator is identity plus compact there. A continuous null vector is an \(L^2\) null vector and is zero, so the Fredholm alternative gives surjectivity and a bounded inverse. Consequently

\[
\mathcal P_N(0)=I\oplus(I+iT_N)
\tag{D7}
\]

is invertible on \(\mathcal Y_N\). When \(N=0\), the second summand is absent and the same conclusion is immediate.

All complex continuations in this argument concern an auxiliary finite-spin operator. They make no positivity assertion about censored seed measures or about a physical spectrum.

### A nonzero germ

Let \(G\in\mathcal Y_N\) have scalar coordinate one and all other coordinates zero. It represents \(g_b/\sqrt b\). Near \(b=0\), the scalar block of \(\mathcal P_N(b)\) is \(I+O(b)\), both mixed blocks are \(O(b)\), and its nonzero-spin block is \(I+iT_N+O(b)\). These estimates follow directly from (D3), (D4), and the analyticity of (D2). Hence

\[
V_N(b):=\mathcal P_N(b)^{-1}G
\]

is holomorphic near zero and satisfies, in the fixed Banach norm,

\[
(V_N(b))_0=1+O(b),
\qquad
(V_N(b))_j=O(b)\quad(j\ne0).
\tag{D8}
\]

The mass functional in these coordinates is holomorphic and bounded:

\[
\mathcal A_N(b)F
=-\int_0^1F_0(t)\frac{dt}{\sqrt t}
+2\sum_{0<|j|\le N}d(|j|)L_{|j|}(b)\int_0^1F_j(t)dt.
\tag{D9}
\]

Thus the normalized response

\[
D_N(b)=\mathcal A_N(b)\mathcal P_N(b)^{-1}G
\]

has the exact nonzero germ

\[
D_N(b)=-2+O(b),\qquad b\to0
\tag{D10}
\]

on the continued branch. For real \(b>N\), it equals \(d_b^{(N)}/\sqrt b\), where the superscript denotes the fixed spin set.

The analytic Fredholm theorem applies on the connected first quadrant, with the above neighborhood of zero and real intervals adjoined. The compact family is invertible near zero, so its inverse is meromorphic, with isolated poles. Equation (D10) proves that its response cannot vanish identically on any real interval \(b>N\).

For these real cutoffs, the compact Banach inverse agrees with the inverse of the corresponding Hilbert principal compression. This principal compression is strictly positive by the full \(P_b\) theorem, even if \(b>N+1\) and additional physical spins have deliberately been omitted in the auxiliary system. Every vector in \(\mathcal Y_N\) defines a Hilbert vector; any Banach null vector is therefore zero by positivity, and Fredholm index zero gives the inverse. The solution to input \(g_b\) lies in this Banach class by its equation and (D4). In particular, when \(N<b<N+1\), it is precisely the physical full-spin response (D1).

It follows that \(d_b\) is real analytic and has isolated zeros on each open interval \((N,N+1)\).

### Integer opening

It remains to exclude accumulation at an integer \(N\ge1\). On the upper side put \(s=\sqrt{b-N}\). The new-channel length has expansion

\[
L_N(N+s^2)=\sqrt{2/N}\,s+O(s^3).
\]

Its energy coordinate in (D2) is analytic in \(s^2\), and every old channel is analytic in \(b=N+s^2\). Therefore the full fixed-space operator and the mass functional are holomorphic in \(s\) near zero.

At \(s=0\), the new input-channel integration weights vanish. The operator has block form

\[
\begin{pmatrix}
P_{\rm old}&0\\
B&I
\end{pmatrix}.
\tag{D11}
\]

The lower-left block records the evaluation of old inputs at the new energy endpoint; it need not vanish. The old block is invertible because it is the positive compression at cutoff \(N\), with spins \(|j|<N\). Hence (D11) is invertible, and the response is holomorphic in \(s\) through zero. It cannot be identically zero in that neighborhood, since that would contradict the fixed-spin nonzero germ just proved for \(N\).

On the lower side the old spin system is analytic in \(b\) through \(N\), and its response likewise cannot vanish identically. Thus zeros cannot accumulate at an integer from either side. Combining this with the open-interval result proves the theorem.

### Consequence for the Schur limit

The relation between the two constant responses is exact wherever \(A_b\) is invertible:

\[
\mathfrak a_b(A_b^{-1}g_b)
=\frac{d_b}{1-12\langle g_b,P_b^{-1}g_b\rangle}.
\]

Therefore the only zeros of the earlier \(L_b=-\mathfrak a_b(A_b^{-1}g_b)\) are the locally finite zeros of \(d_b\), away from the unique exceptional cutoff of \(A_b\). The theta-reserve argument remains a valid way of handling those zeros, but the constant-compatible exterior formula is available at every other cutoff, including generic cutoffs proportional to \(a\).

The theorem gives no sign of \(d_b\) at large cutoff and no lower bound on its magnitude. It also gives no pointwise positivity of the exterior Schur response. Those estimates remain separate from the established zero control.

## Exact null seed and conditioning

The next construction explains why invertibility at every large cutoff does not imply a polynomial inverse estimate. It is a full-spin statement, although the input seed has spin zero.

### Mellin identity

For scalar input and output, write

\[
q(t)=\sum_{n\ge1}\frac{\phi(n)}n\left[\cos\left(\frac{4\pi\sqrt t}{n}\right)-1\right],
\qquad Q_{00}(e,E)=q(eE).
\tag{N1}
\]

The original cosine-product formula reduces to (N1) by \(2(\cos^2x-1)=\cos2x-1\). Summing the quadratic bound at small argument and the uniform bound at large argument gives

\[
|q(t)|\le C\min(t,\sqrt t).
\tag{N2}
\]

With \(\mathcal Mg(s)=\int_0^\infty g(e)e^sde/e\), absolute integration in \(-1<\operatorname{Re}s<-1/2\) gives

\[
\begin{aligned}
m(s):=\mathcal Mq(s)
&=2(4\pi)^{-2s}\Gamma(2s)\cos(\pi s)
\frac{\zeta(-2s)}{\zeta(1-2s)}\\
&=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)}.
\end{aligned}
\tag{N3}
\]

Here \(\sum\phi(n)n^{-1+2s}=\zeta(-2s)/\zeta(1-2s)\); the final simplification is the zeta functional equation and gamma reflection/duplication. The standard functional equation is recorded in [DLMF §25.4](https://dlmf.nist.gov/25.4), version 1.2.7, released 15 June 2026, inspected 12 September 2026. There is no contour shift to a boundary containing a reciprocal-zeta problem.

Put

\[
A=2\pi\sqrt2,\quad x=A\sqrt e,\quad h(e)=\frac{x}{e^x-1},
\quad D=e\frac d{de},\quad P(s)=s^2(s^2-1/4),
\quad f(e)=-\frac{P(D)h(e)}{2\pi}.
\tag{N4}
\]

The expansion \(h=1-A\sqrt e/2+A^2e/12+O(e^2)\) shows that

\[
f(e)=-\frac{A^2}{32\pi}e+O(e^2),\qquad e\downarrow0.
\]

Thus \(f\ne0\). Differentiating \(h=x\sum_{n\ge1}e^{-nx}\) gives

\[
f(e)=O(e^{5/2}e^{-A\sqrt e}),\qquad e\to\infty.
\tag{N5}
\]

The Bose integral, integration by parts, and the same functional equation give

\[
\begin{aligned}
\mathcal Mh(s)&=2(8\pi^2)^{-s}\Gamma(2s+1)\zeta(2s+1)
=-2\pi\,2^{-s}\frac{\zeta(-2s)}{\sin\pi s},\\
F(s):=\mathcal Mf(s)&=2^{-s}\frac{\zeta(-2s)P(s)}{\sin\pi s}.
\end{aligned}
\tag{N6}
\]

The calculation first holds for \(\operatorname{Re}s>0\); the second identity continues to \(\operatorname{Re}s>-1\), where the actual Mellin integral of \(f\) is analytic. All apparent poles there are removable. Since \(P\) is even,

\[
m(s)F(-s)=-F(s),\qquad F(0)=F(1/2)=0.
\tag{N7}
\]

For \(-1<\operatorname{Re}s<-1/2\), the double integral for the Mellin transform of \(\int q(eE)f(E)dE/E\) is absolutely convergent: its absolute value factors into the finite weighted integrals of \(|q|\) and \(|f|\), using (N2) and (N5). Ordinary Mellin uniqueness proves

\[
\boxed{\int_0^\infty Q_{00}(e,E)f(E)\frac{dE}{E}=-f(e),\qquad e>0.}
\tag{N8}
\]

This exact identity requires no distributional contour shift.

### Full-spin null seed

Let \(d\nu(E)=f(E)dE/E\), a real signed measure with finite absolute moments of every nonnegative order. Its total mass is \(F(0)=0\). Define the scalar seed

\[
\psi(y)=\sqrt y\int_0^\infty e^{-2\pi Ey}d\nu(E).
\tag{N9}
\]

The zero mass and finite first absolute moment give \(\psi(y)=O(y^{3/2})\) as \(y\downarrow0\). Since \(f(E)=O(E)\) at zero, \(\psi(y)=O(y^{-1/2})\) as \(y\to\infty\). Therefore its ordinary incomplete Eisenstein sum

\[
U(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash PSL(2,\mathbb Z)}\psi(\operatorname{Im}\gamma\tau)
\tag{N10}
\]

is absolutely convergent, smooth, modular, and \(O(y^{-1/2})\) in the cusp. To bound its nonidentity part directly, for \(y\ge1\) all nonidentity heights are at most \(1/y\), and

\[
\sum_{c\ge1}\sum_{d\in\mathbb Z}
\frac{y^{3/2}}{((cx+d)^2+c^2y^2)^{3/2}}
\le C\sum_{c\ge1}\frac1{c^2\sqrt y}
\le Cy^{-1/2}.
\]

Dropping the coprimality restriction only enlarges this bound. Thus \(U\in L^2(\Gamma\backslash\mathbb H)\), and \(U\) is globally bounded by modularity and cusp decay.

For completeness, the canonical primary inverse of (N10) agrees with the integrated canonical kernel. Fix \(M>0\), put \(m_R=\nu((0,R))\), and approximate by the compact mean-zero measures

\[
\nu_R=\mathbf1_{(0,R)}\nu-m_R\delta_M.
\tag{N11}
\]

Each combined seed has \(O(y^{3/2})\) small-height decay. In the half-plane where the regularized individual Poincaré series converge absolutely, integration against \(\nu_R\) agrees with the combined series. The latter is already absolutely convergent at the canonical parameter and in a neighborhood of it, so analytic continuation identifies its ordinary sum with the canonical compact-seed completion.

The differences \(\delta\nu_R=\nu_R-\nu\) have zero mass and \(\int(1+E)d|\delta\nu_R|\to0\). Once \(R>M\), their support lies in \(\{M\}\cup[R,\infty)\); hence their scalar seeds are bounded by

\[
\epsilon_R\min(y^{3/2},y^{-1/2}),\qquad\epsilon_R\to0.
\]

The preceding orbit bound then shows convergence of the ordinary completions, locally uniformly and in \(L^2\). On the primary-inverse side, the canonical kernel estimate

\[
|Q_{j0}(e,E)|\le C\sqrt{eE},\qquad e\ge|j|,
\tag{N12}
\]

holds uniformly in all output spins because the continued zeroth term vanishes for scalar input. It makes the induced measures of \(\delta\nu_R\) converge in absolute thermal variation at every positive temperature. Indeed \(\int\sqrt E\,d|\delta\nu_R|\to0\), and the remaining sum of \(\int_{|j|}^\infty\sqrt e\,e^{-2\pi ye}de/w_j(e)\) is finite. Scalar threshold atoms vanish because all these seed measures have zero mass. This proves the claimed identification without exchanging an unregularized individual seed sum with a noncompact signed integral.

In particular, (N8) says that the constant Fourier term of \(U\) is identically zero. Its scalar direct and induced continua cancel, and its scalar threshold atom is zero. Absolute self-unfolding now gives

\[
\|U\|_2^2
=\int_0^\infty\int_0^1\psi(y)\overline{U(x+iy)}\,\frac{dx\,dy}{y^2}
=0.
\tag{N13}
\]

The interchange is justified by global boundedness of \(U\): near zero the absolute integrand is \(O(y^{-1/2})\), and near infinity it is \(O(y^{-3})\). Thus \(U=0\). The uniqueness of Fourier and Laplace transforms of the ordinary thermally convergent inverse measures gives the full null-seed identity

\[
\boxed{
\int_0^\infty Q_{j0}(e,E)f(E)\frac{dE}{E}
=-\mathbf1_{j=0}f(e),\qquad e>|j|.
}
\tag{N14}
\]

This also explains why simply treating the scalar principal block as the full operator would have been insufficient: the vanishing of the other spin outputs is a separately proved Poincaré identity.

### Conditioning bound

Regard \(v_b\in\mathcal H_b\) as having only scalar component \(\mathbf1_{(0,b)}f\). It obeys \(\|v_b\|\to\|f\|_{L^2(de/e)}>0\). By (N14), the residual is entirely the omitted tail:

\[
((I+K_b)v_b)_j(e)
=-\int_b^\infty Q_{j0}(e,E)f(E)\frac{dE}{E}.
\]

Equations (N5) and (N12) imply

\[
|((I+K_b)v_b)_j(e)|
\le C\sqrt e\,T_b,
\qquad
T_b=\int_b^\infty E^{-1/2}|f(E)|dE
\le Cb^{5/2}e^{-A\sqrt b}.
\]

For nonzero \(j\),

\[
\int_{|j|}^b\frac{e\,de}{\sqrt{e^2-j^2}}=\sqrt{b^2-j^2},
\]

while the scalar integral equals \(b\). Summing over the \(O(b)\) included integer spins proves

\[
\|(I+K_b)v_b\|_{\mathcal H_b}
\le Cb\,T_b
\le Cb^{7/2}e^{-2\pi\sqrt{2b}},\qquad b\ge1.
\tag{N15}
\]

Self-adjointness now gives, for all sufficiently large \(b\),

\[
\boxed{
\operatorname{dist}(-1,\operatorname{spec}K_b)
\le Cb^{7/2}e^{-2\pi\sqrt{2b}}.
}
\tag{N16}
\]

At every such nonexceptional cutoff,

\[
\boxed{
\|(I+K_b)^{-1}\|_{\mathcal H_b\to\mathcal H_b}
\ge c b^{-7/2}e^{2\pi\sqrt{2b}}.
}
\tag{N17}
\]

Thus a polynomial Hilbert-space inverse bound is impossible even after selecting generic large cutoffs. The lower bound remains subexponential in \(b\); it supplies no contradiction to a desired upper bound \(e^{o(b)}\), no quantitative total-variation inverse estimate, and no conclusion about the inverse applied to the particular low-band source. This conditioning estimate alone gives no sign information for a direct anchor or for the finite energy continuum. The [reference construction](gapped-continuous-reference.md#positive-scalar-anchor) separately obtains a positive anchor by adding a positive modular reserve. Its proportional-cutoff continuum signs remain unresolved.

The [cutoff-dependent null-family analysis](null-seed-concentration.md) tests a stronger estimate using the same absolute moment \(T_b\). For exact Laguerre null seeds of degree at most \(2N\), it proves \(T_b(f)\ge c b^{1/4}(N+1)^{-1/2}e^{-C\sqrt b}\|f\|\). Thus subexponential degree growth cannot produce an \(e^{-\gamma b}\) residual certificate by making the right side of the absolute-tail estimate (N15) that small. This is a lower bound on the omitted absolute moment, not on the actual residual after oscillatory cancellations. The finite-band compressions are not conjugated by the arithmetic dilation used in that proof.

## Scope and verification

The subsequent [cutoff-response note](cutoff-response.md) derives exact finite transfer and boundary evolution for the actual threshold-compatible source, including integer-spin openings and low-atom jumps. Its generally nonsymmetric kernel has mixed signs. Fixed-source Gram energy controls a sum of squared responses and does not supply a positive continuum flow.

The operator results isolate the remaining issue for a proportional positive gap. The rank-one formula (3) isolates the indefinite part of \(A_b\), and no large cutoff is exceptional. Theorem 3 also permits choosing a proportional cutoff with nonzero constant-response denominator; it supplies neither its sign nor a quantitative lower bound. However, the positive operator \(P_b\) can become poorly conditioned, and the estimate (N17) shows that polynomial control of the full Hilbert inverse is impossible. An upper estimate compatible with the growing positive baseline, or an estimate of the inverse applied to the particular vacuum and spinning-pair source, remains necessary. Quadratic positivity supplies no pointwise sign for that solution or for the exterior continuum. The full torus-class discreteness and integrality requirements remain separate as well.

The full-spin constant-response proof was independently reconstructed and reviewed, including its regular Banach domain, real reciprocal kernel on reversed energy intervals, common imaginary integration weight, nonzero continued germ and triangular operator at each integer opening. The lead independently accepted the complete derivation, and a separate review accepted its full integration into this note. The exact parameterized point-pair identity, scalar endpoint continuation, spectral test domain, constant residue and strict-compression argument were independently reconstructed and accepted. The scalar cutoff bracket was independently checked from its cosine inequalities. The explicit Mellin null seed and its lift by ordinary incomplete Eisenstein summation were separately derived and reviewed in full, including the all-spin residual bound. The author read and checked both complete derivations before combining them. A final independent review accepted the complete combined file, including every-spin conditioning and all domain qualifications; it corrected the large-order Bessel estimate to state an additive error relative to its amplitude, without asserting relative control at cosine zeros. The lead independently read and accepted the complete note. After the constant-response addition, the scoped artifact check verified 11 input hashes, one Markdown file, eight relative links, seven Python syntax parses and 13 JSON parses. A separate check verified all seven heading anchors and found no trailing whitespace. No numerical spectral or positivity truncation is used.
