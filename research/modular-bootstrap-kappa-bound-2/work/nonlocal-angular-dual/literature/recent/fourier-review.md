# Independent Fourier certificate review

Date: 2026-09-29. Reviewed [fourier-cone.md](../fourier-cone.md), equations (1)–(10), against the unit's exact spectrum definition. Verdict: **PASS for the compact Gaussian measure class and its finite-order distribution extension**. No new gap bound follows until the two signs in (10) are proved for a concrete family. No blocking error was found.

## Variable and crossing check

The map is correctly normalized:

\[
p^2=2(h-A),\quad q^2=2(\bar h-A),\quad
J=(p^2-q^2)/2,\quad
\widehat E=(p^2+q^2)/2,\quad A=(c-1)/24.
\]

Thus purity makes both momenta real; integer spin selects the stated hyperbolas; the threshold \(\widehat E\ge\kappa a\) is \(p^2+q^2\ge4\kappa A\). Extending to both signs of each momentum does not duplicate physical multiplicities in the sum rule: the kernels are even, and one representative per primary suffices. Interchanging the two momentum coordinates would instead reverse physical spin; no such symmetry is assumed.

For \(\tau=iz\) the nome contribution is \(e^{-2\pi z(h-A)}=e^{-\pi zp^2}\). The second chiral coordinate is \(-\bar\tau=iw\), so the physical slice is \(w=\bar z\), not \(w=z\). The eta identity gives

\[
\eta(i/z)=\sqrt z\,\eta(iz),\qquad
\eta(i/w)=\sqrt w\,\eta(iw).
\]

Each factor uses the branch analytic in the right half-plane and positive on its positive real axis. Consequently the reduced crossing equation has multiplier \(1/(\sqrt z\sqrt w)\), as written. There is no extra modular phase.

The series is normally convergent on compact subsets of the product half-plane: a positive lower bound on \(\Re z,\Re w\) gives a Gaussian spectral majorant. The crossing difference is therefore holomorphic in both variables. Around a physical pair, its Taylor series vanishes on \((\zeta,\bar\zeta)\); uniqueness of the real-analytic expansion in \(\zeta,\bar\zeta\) sets every coefficient to zero. Connectedness then establishes complex-temperature crossing everywhere in the stated domain. This step does not need spectral parity.

## Fourier and vacuum check

With transform kernel \(e^{-2\pi i(pk+ql)}\), the one-dimensional complex Gaussian integral yields

\[
\mathcal F[e^{-\pi zp^2}](k)=z^{-1/2}e^{-\pi k^2/z}.
\]

Taking the product gives equation (4). Applying Fourier transformation twice reflects both momentum coordinates, which fixes every Gaussian here. Hence \(G-\widehat G\), with exactly the note's sign, is Fourier odd.

The four vacuum exponents are \(h,\bar h\in\{0,1\}\). They correspond to

\[
\xi_0^2=-2A,\qquad \xi_1^2=2(1-A).
\]

The signed combination \(+,-,-,+\) is precisely

\[
e^{2\pi A(z+w)}(1-e^{-2\pi z})(1-e^{-2\pi w}).
\]

It includes both level-one vacuum null subtractions and their intersection. The formula also works at \(c=25\), where \(\xi_1=0\), and below \(25\), where \(\xi_1\) is real. Entire evenness makes choices of square-root signs immaterial.

The conjugation condition on the measure ensures that \(f\) has real Taylor coefficients. At the four vacuum arguments both squared momenta are real, so \(\mathcal V_A[f]\) is real even when the momenta themselves are imaginary. Integrating reduced crossing gives \(\mathcal V_A[f]+\sum d_\alpha f_\alpha=0\). Thus nonnegative primary action and strictly positive vacuum action really do contradict the sum rule. The strict vacuum sign is essential.

A separate floating-point sanity check at \(A=1/12,1,2.3\) and \(z=0.7+1.2i,\ w=1.1-0.4i\) compared the four Gaussian-difference evaluations with \(V_A(z,w)-(\sqrt z\sqrt w)^{-1}V_A(1/z,1/w)\); relative errors were below \(10^{-12}\). The conclusion rests on the exact algebra above.

## Swapping check

For compact parameter support strictly inside the product half-plane, both direct and reciprocal real parts have a strictly positive minimum \(\delta\). Thus

\[
|K_{z,w}(p,q)|\le C_K e^{-\pi\delta(p^2+q^2)}.
\]

This bounds the Lebesgue Fourier integral and the physical spectral sum. The conversion to the assumed Boltzmann norm is exact:

\[
\sum_\alpha d_\alpha e^{-\pi\delta(p_\alpha^2+q_\alpha^2)}
=e^{2\pi\delta a}\sum_\alpha d_\alpha e^{-2\pi\delta\Delta_\alpha}.
\]

Finite total variation of the measure now gives absolute Fubini for each interchange. Entire continuation follows by locally uniform parameter integration on compact complex-momentum sets. No estimate uniform in \(c\) is needed for this fixed-\(c\) identity. A central-charge-dependent measure remains admissible provided its support is compact inside the domain for each fixed \(c\).

For completeness, the distribution extension can be stated precisely. Let \(T\) be a compactly supported distribution of order \(N<\infty\) on the four real parameter coordinates. Choose a compact neighborhood \(K'\) of its support within the domain. Parameter derivatives satisfy

\[
\sup_{K'}|\partial^\alpha K_{z,w}(p,q)|
\le C_N(1+p^2+q^2)^N e^{-\pi\delta(p^2+q^2)}
\le C'_N e^{-\pi\delta(p^2+q^2)/2},
\qquad |\alpha|\le N.
\]

The distribution seminorm bound, with a cutoff equal to one near its support, proves the same Fourier and spectral swapping statements. Derivatives of the crossing identity give the sum rule. This also preserves entire analyticity. To retain real-valuedness and the sign criterion, the same conjugation symmetry must be imposed on \(T\). It is naturally inherited from the measure statement but should remain explicit in any application. This argument supplies no bound for an unrestricted infinite-order derivative series.

## Schwartz and scope check

The warning is justified. Schwartz regularity only ensures rapid polynomial decay on real momentum space; it does not ensure entire continuation. Even an even smooth Schwartz function such as \(e^{-(1+p^2+q^2)^{1/4}}\) decays too slowly to dominate exponential growth in momentum. Boltzmann convergence by itself therefore does not justify swapping every Schwartz function.

The source [2006.04839v2, Section 3.2](https://arxiv.org/html/2006.04839v2#S3.SS2) explicitly uses a compact-support convolution term and then a Schwartz mollification. That term has no entire extension agreeing with its real values: a nonzero entire function cannot vanish on a real open set. Its \(c=1\) current-algebra certificate cannot be evaluated at the Virasoro imaginary vacuum points without a new construction.

The reviewed note claims only a sufficient, swappable design class. It neither proves global positivity on the integer-spin support nor asserts that nonlocal measures separate more spectra than finite evaluations. These limitations are stated correctly. No target-note edit was made during this review.
