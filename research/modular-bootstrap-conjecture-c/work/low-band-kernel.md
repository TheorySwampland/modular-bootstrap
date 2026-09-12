# The low-band kernel

Date: 12 September 2026. Scope: the full integer-spin, uncensored energy kernel used in the [continuous reference construction](gapped-continuous-reference.md). The kernel is independent of the central charge. Its canonical zeroth terms are included throughout.

This note proves that the low-band equation is a rank-one subtraction from a strictly positive operator. There is exactly one exceptional cutoff, already in the scalar band,

\[
\sqrt{\frac{\zeta(3)}{4\pi^2\zeta(2)}}<b_*<\frac14.
\]

Every cutoff \(b\ge1/4\) is consequently invertible. An explicit full-spin null seed also shows that the Hilbert-space inverse cannot have a polynomial bound as \(b\to\infty\), even after choosing cutoffs. Neither result determines the sign of the repair continuum or proves Conjecture C.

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

## Scope and verification

The operator results isolate the remaining issue for a proportional positive gap. The rank-one formula (3) isolates the indefinite part of \(A_b\), and no large cutoff is exceptional. However, the positive operator \(P_b\) can become poorly conditioned, and the estimate (N17) shows that polynomial control of the full Hilbert inverse is impossible. An upper estimate compatible with the growing positive baseline, or an estimate of the inverse applied to the particular vacuum and spinning-pair source, remains necessary. Quadratic positivity supplies no pointwise sign for that solution or for the exterior continuum. The full torus-class discreteness and integrality requirements remain separate as well.

The exact parameterized point-pair identity, scalar endpoint continuation, spectral test domain, constant residue and strict-compression argument were independently reconstructed and accepted. The scalar cutoff bracket was independently checked from its cosine inequalities. The explicit Mellin null seed and its lift by ordinary incomplete Eisenstein summation were separately derived and reviewed in full, including the all-spin residual bound. The author read and checked both complete derivations before combining them. A final independent review accepted the complete combined file, including every-spin conditioning and all domain qualifications; it corrected the large-order Bessel estimate to state an additive error relative to its amplitude, without asserting relative control at cosine zeros. The lead independently read and accepted the complete note. The scoped artifact check verified 11 input hashes, one Markdown file, six relative links, seven Python syntax parses and 13 JSON parses. A separate check verified all five heading anchors and found no trailing whitespace. No numerical spectral or positivity truncation is used.
