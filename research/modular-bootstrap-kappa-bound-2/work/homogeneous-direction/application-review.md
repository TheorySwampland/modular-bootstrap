# Review of the integer transport application

**Verdict: the exact radius replacement and the stated high-band exclusion are valid under their explicit premises.** The local-to-global inverse-transform step can be made rigorous with the existing weighted coefficient condition; it does not require a second radius moment. There is also a stronger linear obstruction: no ordinary thermally summable invariant spectral measure can supply the proposed lift for a nonzero finite rounding source on the fixed band, at any allowed band energy. The circle gap theorem is not needed for this stronger conclusion.

This audit read [ENTRY.md](../../ENTRY.md), the [target problem](../../input/problem.md), [application.md](application.md), the [circle theorem](README.md), the [band construction](../analytic-integerization/band-lift.md), and [finite-variation rigidity](../convex-formulation/duality.md). The circle theorem is used with its stated first-radius-moment premise; its proof has a separate review. A further independent audit of the inverse-transform and distribution-order argument agreed with the proof below.

## Exact replacement

The antipodal involution on nonzero lattice vectors has no fixed point and preserves both energy and spin. Therefore the half origin-removed measure \(\sigma_R\) has positive integer multiplicities, including at coincident levels. Purity follows from \(E_R\ge |mn|\), with the target weights \(h=(a+E_R+J)/2\) and \(\bar h=(a+E_R-J)/2\). The parameter \(a\) does not change with radius.

For normalized \(R\ge1\), the first energy is \(1/(2R^2)\); its multiplicity in \(\sigma_R\) is one for \(R>1\) and two at \(R=1\). The origin-removed sector is not itself invariant, but its defect is independent of radius. Hence its finite radius difference is a signed integer homogeneous direction. In particular, the negative part of \(\sigma_R-\sigma_1\), for \(R>1\), starts at or above \(1/2\), while its first positive scalar has unit multiplicity below \(1/2\).

The sufficient reservoir condition \(\mu\ge\sigma_{R_0}\) gives an actual positive integer replacement \(\mu-\sigma_{R_0}+\sigma_{R_1}\). It preserves local finiteness, all-temperature convergence, purity, the vacuum, and full modularity. Its gap is exactly the minimum stated in application equation (5). For a specified signed direction the sharper necessary and sufficient positivity condition is \(\mu\ge(\sigma_{R_1}-\sigma_{R_0})^-\). An atomless relaxed seed cannot meet a nonzero atomic deletion condition. Thus this is a conditional rearrangement of integer spectra, not an integerization theorem or a supplied admissible seed.

The thermal cap in application equation (6) follows from the product Gaussian bound and is uniform on compact radius intervals. For the transport rate, the unambiguous expression at coincident levels is

\[
\frac12\sum_{(m,n)\ne(0,0)}
 |\partial_R E_R(m,n)|e^{-2\pi tE_R(m,n)}
\le -\frac1{\pi R}P_{\sigma_R}'(t).
\]

This verifies both the coefficient and sign in equation (7). Its merged-state notation is to be read with the accompanying instruction to retain antipodal vector pairs before combining coincidences: two coincident states can have different velocities. The distributional derivative has the stated minus sign because \(\partial_R\delta_{E_R}=-(\partial_R E_R)\delta'_{E_R}\). At \(R=1\) the whole tangent vanishes by momentum-winding interchange; at \(R>1\) it has a nonzero derivative term already at the first scalar. Finite radius differences are ordinary signed measures even though their nonzero infinitesimal tangents are not.

The integerization and repair limitations are correct. An integer signed atomic measure cannot change a fractional atom modulo integers or remove a diffuse component. Adding any homogeneous direction leaves an existing crossing residual unchanged. Adding a radius reservoir from scratch changes the source, so its existence cannot be inferred from knowledge of the invariant theta function.

## Averaged reservoir

The later continuous-reservoir section was also independently checked. Logarithmic averaging over \(R_0<R<R_1\) is a probability average, so it preserves the common crossing defect of \(\sigma_R\). Its scalar momentum and winding pushforwards each have Jacobian \(|d\log R/dE|=1/(2E)\), giving exactly the two sums and the factor \(1/(2LE)\) in the stated scalar density.

At spin \(J\ne0\), choosing the representative with \(m>0\) labels one antipodal pair for each positive divisor \(m\mid |J|\), with \(n=J/m\). This works for either sign of \(J\). Solving the energy equation for \(R^2\) gives precisely the two stated roots. Away from their common threshold,

\[
\left|\frac{dE}{dR}\right|=\frac{2\sqrt{E^2-J^2}}{R},
\]

so each root in the averaging interval contributes \(1/(2L\sqrt{E^2-J^2})\). The threshold preimage is a single radius and contributes no atom; its inverse-square-root density is integrable. The scalar pushforwards also have no atoms. Hence the whole average is diffuse in energy, with locally finite mass and the stated all-temperature cap \(\tfrac12(1+t^{-1/2})^2(R_1-R_0)/L\).

The conditional selection is therefore valid when the relaxed seed has the target purity, unique vacuum, modularity, and all-temperature convergence, and its remainder \(\rho\) is a nonnegative integer counting measure. These are inherited assumptions, not consequences of the density formulas. The replacement \(\sigma_R-\bar\sigma\) has negative Jordan part exactly \(\bar\sigma\), since the selected sector is atomic and the average is diffuse. Thus the assumed decomposition supplies precisely the needed domination. The endpoint has an integer spectrum and the stated exact gap. This is compatible with the integerization limitation: the direction used here has a continuous negative part and is not an integer signed atomic measure. No admissible seed with the required decomposition has been constructed, and the unavoidable selected level at or below \(1/2\) prevents a proportional-gap conclusion at large \(a\).

## Gauge and support

Circle functions must be expressed in the same symmetric gauge as the band. In particular, a full circle superposition has the form

\[
\mathcal I(p,q)=(pq)^{1/4}
 \int\!\!\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\mu_R(E,J)\,dc(R),
\qquad \int R\,d|c|(R)<\infty.
\tag{1}
\]

An origin-removed homogeneous combination is included by imposing \(c([1,\infty))=0\). One should not insert the reduced function \(\sqrt y\Theta_R\) literally into an equation written in the symmetric gauge. The application is valid with the gauge convention (1).

Let \(D_s=\{\operatorname{Re}p>s,\operatorname{Re}q>s\}\), where \(0<s<1\) is the band convergence parameter. Write the ungauged rounding and tangent distributions as

\[
\rho=\sum_{m,n}\beta_{mn}\delta_{E_{mn}}\otimes\delta_{J_{mn}},
\qquad
T=-\sum_{m,n}\alpha_{mn}\delta'_{E_{mn}}\otimes\delta_{J_{mn}}.
\tag{2}
\]

Only finitely many \(\beta_{mn}\) are nonzero, and \(\alpha_{mn}=v_{mn}e^{2\pi E_{mn}}\). The coefficient condition gives exactly

\[
\sum_{m,n}|\alpha_{mn}|e^{-2\pi sE_{mn}}
=r^{E_0}\|v\|_r<\infty.
\tag{3}
\]

Thus the tangent and finite source define holomorphic transforms on \(D_s\), while the first radius moment gives the circle measure a transform on \(D_0\). The branch \((pq)^{1/4}=\exp((\log p+\log q)/4)\) is nonzero throughout \(D_s\) and cancels from the lift equality.

Equality on an open physical patch inside \(y>s\) suffices. Set \(t=(p+q)/2\) and \(x=(q-p)/(2i)\). The physical patch is an open subset of real \((t,x)\), a maximal totally real slice. On a small rectangle the one-variable identity theorem first in \(t\) and then in \(x\) gives a complex open neighborhood of equality. Holomorphic continuation then gives equality on connected \(D_s\). Equality only at finitely many points, or only on the imaginary axis, would not suffice.

For real \(x\) and complex \(t\) with \(\operatorname{Re}t>s\), substitute \(p=t-ix,q=t+ix\) and take the Fourier coefficient over \(0\le x\le1\). Integer spin and absolute convergence isolate each spin \(j\), giving

\[
L_{\mu_{\mathcal I,j}}(t)=L_{\rho_j+T_j}(t).
\tag{4}
\]

Fix \(t_0>s\) and substitute \(t=t_0+i\zeta/(2\pi)\). The left side is the Fourier transform of the finite measure \(e^{-2\pi t_0E}\mu_{\mathcal I,j}\). The right side is the Fourier transform of a tempered distribution with absolutely summable delta and delta-derivative coefficients. Multiplication by the tilt changes a derivative term according to

\[
e^{-2\pi t_0E}\delta'_e
=e^{-2\pi t_0e}\delta'_e
 +2\pi t_0e^{-2\pi t_0e}\delta_e,
\]

so (3) controls every coefficient that occurs. Fourier injectivity for tempered distributions and removal of the nonvanishing tilt yield

\[
\boxed{\mu_{\mathcal I,j}=\rho_j+T_j\quad\text{for every }j\in\mathbb Z.}
\tag{5}
\]

This proves the application's support claim, including the absence of an origin coefficient. For \(E_0>1/2\), applying the circle gap theorem to (5) gives \(\mathcal I=0\); the nonzero finite rounding polynomial then violates the band's raw-transform coefficient condition. Thus the stated high-band exclusion is sound. The same first-moment argument also covers the endpoint \(E_0=1/2\), since the zero-origin homogeneous circle gap is strictly less than \(1/2\).

## Stronger linear obstruction

**Proposition.** On the fixed band \((E_{mn},J_{mn})=(E_0+m+n,J_0+m-n)\) with \(E_0>\max\{b,|J_0|\}\), let the rounding source be a nonzero finite polynomial and let the motion satisfy \(\|v\|_r<\infty\). There is no lift \(\dot{\mathcal G}=-\delta\mathcal G+\mathcal I\) in which \(\mathcal I\) is S invariant in the symmetric gauge and its ungauged inverse is an ordinary pure integer-spin spectral measure with finite exponentially tilted total variation in the common convergence half-plane. More generally, purity can be replaced by an explicit assumption that its Laplace-Fourier transform is holomorphic on the common tube used above.

**Proof.** The support argument above applies to any such ordinary measure, without a circle representation. For each fixed spin the band energies form a discrete lattice of spacing two, and the map \((m,n)\mapsto(E_{mn},J_{mn})\) is injective. Localizing (5) at one band energy therefore gives a measure equal to a delta plus one multiple of a delta derivative.

That derivative coefficient must be zero. Explicitly, choose a smooth test function supported near the energy \(e\) with \(\psi_\epsilon(e)=0\), \(\psi_\epsilon'(e)=1\), and \(\|\psi_\epsilon\|_\infty=O(\epsilon)\). An ordinary locally finite measure evaluates it to \(o(1)\), while a nonzero delta derivative evaluates it to a nonzero constant. Thus every \(\alpha_{mn}=0\), so \(v=0\), \(T=0\), and \(\mathcal I=\delta\mathcal G\).

The finite source \(\rho\) would consequently have to be homogeneous modular. Indeed, on the physical slice

\[
H_\rho(x+iy)=\sqrt y\,L_\rho(y-ix,y+ix)
=\frac{\sqrt y}{(pq)^{1/4}}\,\delta\mathcal G(p,q).
\]

The displayed prefactor is S invariant, so local S invariance of \(\delta\mathcal G\) gives S invariance of \(H_\rho\); since \(\rho\) is finite, real-analytic continuation extends this identity over the upper half-plane. Integer spin gives T invariance. Finite-variation rigidity now forces \(\rho=0\), contradicting the nonzero rounding polynomial and injectivity of the band parametrization.

For completeness, the rigidity step uses \(|H_\rho(x+iy)|\le\sqrt y\|\rho\|_{\mathrm{TV}}\). The modular matrices \(\left(\begin{smallmatrix}1&0\\N&1\end{smallmatrix}\right)\) send every fixed point to imaginary part tending to zero; invariance makes \(H_\rho=0\), and spinwise Fourier-Laplace uniqueness gives \(\rho=0\). This step uses full modularity, so it does not lose spin information through cancellation on the imaginary axis. \(\square\)

This stronger result concerns the exact linear lift of a finite weight change by energy motion on the specified discrete band. It does not exclude a distributional invariant lift, a different spectral response, or nonlinear finite energy motions. In particular, the exact radius replacement remains valid: its endpoint difference is an ordinary measure, while its tangent has the derivative data that the proposition forces any nonzero invariant lift to possess. Neither the radius family nor these exclusions establish an admissible seed, a new interval for \(\kappa\), or the requested endpoint attainability.
