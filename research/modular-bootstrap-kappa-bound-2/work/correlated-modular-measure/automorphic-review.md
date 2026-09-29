# Independent review of distributional Eisenstein completion

Date: 2026-09-29. Reviewed artifact: [automorphic.md](automorphic.md), frozen after addition of the one-sign spin-one proposition and correction of the primary-transform terminology. Verdict: the construction, injectivity theorem, finite atomic completion, scalar inverse, and one-sign obstruction pass under their stated hypotheses. No mathematical correction remains requested.

The Fourier constants and divisor orientation received an additional independent check by a separate reviewer. The review concerns the defined even tempered rapidity class; it does not classify arbitrary Eisenstein expansions, polar completions, or cusp contributions.

## Source and Fourier normalization

BCFMP equation (A.2) gives completed cosine coefficient \(4A_j(t)\sqrt yK_{it}(2\pi jy)\), so the coefficient of the positive exponential is \(2A_j(t)\sqrt yK_{it}(2\pi jy)\). Substituting \(s=1/2+it\), \(ds=i\,dt\), and \(R^{1-2s}+R^{2s-1}=2\cos(2t\log R)\) in their equation (3.14) gives exactly the note's factor \(1/\pi\). The functional equation makes the completed Eisenstein function even. [BCFMP primary source](https://arxiv.org/html/2107.10744)

Under \(\widehat f(t)=\int e^{-itu}f(u)\,du\), equation (4) gives \(\widehat\Psi(t)=2\mathcal E_t\). For bilinear distribution pairing and even kernels,

\[
\langle\widehat\sigma,\mathcal E\rangle
=\pi\langle\sigma,\Psi\rangle.
\]

The factor \(1/(2\pi)\) in equation (9) therefore agrees with the defining factor \(1/2\) in equation (8). There is no missing Fourier normalization or complex conjugation.

DLMF equation (10.32.9) gives \(\widehat{e^{-z\cosh u}}(t)=2K_{it}(z)\) for \(z>0\). Fourier inversion gives exactly the factor \(2/\pi\) in equation (12). [DLMF primary source](https://dlmf.nist.gov/10.32.E9)

## Schwartz kernel and moderate growth

Poisson summation gives equation (6) with the factor \(R\). On compact subsets of \(\mathbb H\), the nonzero lattice quadratic form is uniformly positive definite. Subtracting \(R+R^{-1}\) leaves \(-R^{-1}\) plus a term of size \(R e^{-cR^2}\) as \(R\to\infty\); duality handles \(R\to0\). Differentiating in rapidity or the modular variable only inserts polynomial factors that the Gaussian absorbs. Thus \(u\mapsto\Psi_u\) is Schwartz, with the local uniformity needed to pair and differentiate against any tempered distribution. The Fourier identity then also identifies \(\mathcal E_t\) as a Schwartz function, including its removable value at \(t=0\).

The moderate cusp-growth argument is sound. In \(|u|\le2\log y\), both \(R\) and \(R^{-1}\) are at most \(y\). The product theta bound, also valid after absorbing fixed rapidity derivatives into a weakened Gaussian, is polynomial in \(y\). Outside this region, use radius duality to take \(R>y\); the nonzero lattice contribution is bounded by \(C R\exp(-cR^2/y)\), with fixed derivatives absorbed in the exponential, while the subtracted tail is \(-R^{-1}\). Powers of \(|u|\) do not spoil the bound. Every Schwartz seminorm used by a fixed tempered distribution is therefore polynomially bounded in \(y\).

## Spin inverse and divisor orientation

Take \(m=d\), \(n=j/d\) in the original circle theta sum. Its energy is

\[
\frac12\left(d^2e^{-u}+(j/d)^2e^u\right)
=j\cosh\left(u+\log(j/d^2)\right),
\]

exactly equation (10). The two pairs \((m,n)\) and \((-m,-n)\) account for the factor canceled by \(1/2\) in equation (8). No evenness assumption is needed for this direct summed calculation.

The displayed exponential representation of \(A_j\) reverses the phase obtained immediately from \(\sigma_{2it}(j)/j^{it}\); the two sums are equal by \(d\leftrightarrow j/d\). Fourier translation using that displayed representation can first produce \(\cosh(u-\log(j/d^2))\), but the same divisor involution turns the full sum into the displayed plus-sign formula. For an individual symmetric atom, evenness and the involution likewise yield equation (16). This is a harmless relabeling of the finite divisor sum, not an equality of unsummed terms with a fixed divisor label.

Each energy map is proper with range \([j,\infty)\). The composition map \(\phi\mapsto\phi(E_{j,d}(u))\) is continuous from energy Schwartz space to rapidity Schwartz space: derivatives of \(E_{j,d}\) are bounded by a constant times \(E_{j,d}\), while its exponential growth absorbs every rapidity polynomial. This proves the tempered pushforward and its support claim. Fourier extraction commutes with distribution pairing because the kernel is Schwartz locally uniformly in \(x,y\).

## Spin-one injectivity at the critical point

For a tempered distribution supported in \([1,\infty)\), the Laplace pairing is understood by inserting a smooth cutoff equal to one near that support. It is holomorphic in the right half-plane. Vanishing on the positive real axis implies vanishing throughout that half-plane; on a vertical line it is the Fourier transform of an exponentially damped distribution. Fourier uniqueness and local invertibility of the damping factor imply that the original distribution vanishes.

The remaining pushforward step is also injective on even distributions. Every even compactly supported smooth test function is a smooth function of \(u^2\). Since \((\operatorname{arcosh}E)^2\) extends smoothly across \(E=1\), it can be represented as \(\phi(\cosh u)\) with a smooth compactly supported extension \(\phi\) on the full energy line. This recovers every even test; an even distribution already vanishes on odd tests.

The critical point does not hide derivative nullmodes. For example, with the ordinary distribution derivative convention,

\[
(\cosh)_*\delta_0''=-\delta_1',
\qquad
(\cosh)_*\delta_0^{(4)}=-\delta_1'+3\delta_1''.
\]

These identities are consistent with the full test-function argument. At an atomic input with \(u_k=0\), the two halves in equation (15) combine into one mass, giving precisely \(b_k\delta_1\) in spin one.

## Finite atomic completion and scalar inverse

Injectivity forces the symmetric atomic lift in equation (15), and hence the finite circle formula (17). A scalar-only modular difference is constant: the relation \(G(y)=G(y/(x^2+y^2))\) makes it constant on every interval \((0,1/y]\), and these intervals overlap and exhaust the positive axis.

After dividing by \(\sqrt y\), the remaining modular constant contributes the density in equation (18), with the checked normalization

\[
\sqrt2\int_0^\infty E^{-1/2}e^{-2\pi yE}\,dE=y^{-1/2}.
\]

A nonzero multiple of this absolutely continuous density cannot be canceled by the atomic scalar part of a finite circle sum. Atomicity therefore forces equation (19). Its origin mass is \(\tfrac12\sum b_k\). After combining equal radii \(R_k\ge1\), a nonzero origin-free sum must have a largest radius \(R_*>1\). Its scalar at \(1/(2R_*^2)\) has nonzero coefficient and cannot be canceled by a smaller radius, a winding scalar, or a nonzero-spin state. The strict gap bound below \(1/2\) follows for this finite signed or complex subclass.

## One-sign obstruction

Positivity passes backward through the even \(\cosh\) pushforward. Given a nonnegative rapidity test function, its even part is \(\phi(\cosh u)\), where \(\phi\) is nonnegative on \([1,\infty)\). Values of its smooth extension below 1 do not affect the positive spin-one measure. Hence the original distribution is a positive distribution, and therefore a positive Radon measure. Temperedness implies polynomial mass growth and the integrability of \(e^{-|u|/2}\).

For \(R=e^{|u|/2}\ge1\), Poisson summation gives \(F_R(iy)\ge R\), so \(\Psi_u(iy)\ge-R^{-1}\) globally. On a compact interval of positive rapidity mass \(m\), the original theta origin gives \(\Psi_u(iy)\ge\sqrt y-(R+R^{-1})\). The latter negative term is bounded on the compact interval; the former is integrable on its complement. Pairing and inserting \(1/2\) yields exactly \(\operatorname{Re}F(iy)\ge(m/2)\sqrt y-C_0\). Applying the same reasoning to \(-F\) handles nonpositive input.

A signed homogeneous spectrum with positive shifted gap and absolute thermal convergence decays exponentially after fixing one reference temperature. It cannot satisfy this lower bound. Zero spin-one data force \(\sigma=0\), leaving only a modular constant, which also cannot represent a nonzero positive-gap atomic spectrum. Thus the corollary requiring both signs in spin one is valid within the stated real signed spectral class, even with unrestricted signs or continuous terms in the scalar sector.

## Scope and numerical check

The vacuum numerator in equation (22) has the correct signs and exponent. For every real \(a>0\), its invariant transform grows exponentially at the cusp, beyond the moderate-growth class proved above. A separately completed polar source and a general cusp contribution are outside the theorem. The finite-atomic conclusion concerns the identified remainder, not automatically the final physical spectrum.

The numerical integral check is appropriately labeled exploratory. The analytic omitted-tail bound follows from \(|A_j(t)|\le\tau(j)\) and \(|K_{it}(z)|\le e^{-\alpha t}K_0(z\cos\alpha)\); no numerical quadrature or numerical tail evaluation is used as a proof of the reviewed statements. This review did not rerun the displayed numerical script. No unrestricted bound or endpoint claim for \(\kappa_*\) follows.
