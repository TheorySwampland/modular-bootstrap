# Independent angular profile review

## Status

The assembled [angular compatibility note](profile.md) passes independent mathematical review. The review checked the thermal comparison, Gaussian characteristic-function limit, uniform-spin counterexample, rational-cusp normalization, and positive periodized reference. It concerns necessary conditions for finite-energy correction in the stated dominated metric; it does not establish a modular target or a sufficient reference-selection criterion.

The review read the complete note and the relevant reference construction in [variational.md](variational.md). Only this review file was edited.

## Thermal and angular comparison

The Cauchy–Schwarz estimate uses the ordinary primary transform, without an extra factor of \(\sqrt y\). Positivity and \(E\ge0\) give \(P_0(2y)\le P_0(y)\). Together with the target thermal asymptotic, the resulting quadratic inequality first proves \(P_0/P_\mu\to1\); applying it at \(2y\) gives the exact prefactor \(B\sqrt{C/2}\) and exponential rate \(\mathfrak A/(4y)\). The compact signed prefix contributes only a bounded term. The vacuum is correctly kept separate.

At \(x=u y^{3/2}\), S inversion has \(y'=1/[y(1+u^2y)]\) and \(|\tau|=y\sqrt{1+u^2y}\). The cold-vacuum estimate is uniform in its real part, including the unbounded transformed real part on this path. Dividing the transformed expression by the thermal asymptotic gives \(e^{-\mathfrak A u^2}\), uniformly for bounded \(u\). The characteristic-function convention includes \(\lambda=2\pi\), so the limiting variance of \(y^{3/2}J\) is \(2\mathfrak A/\lambda^2=a/\pi\).

## Canonical scale

The energy interpretation can be justified without differentiating an asymptotic equivalence. From \(P_0(y)\sim y^{-1}e^{\lambda a/y}\), positivity gives, for fixed small \(h>0\),
\[
\Pr_y(y^2E\ge a+\delta)
\le e^{-\lambda h(a+\delta)/y}
\frac{P_0((1-h)y)}{P_0(y)}.
\]
Its exponential rate is
\[
\frac{\lambda h}{y}\left(\frac{ah}{1-h}-\delta\right)<0
\]
when \(h\) is sufficiently small. The analogous lower-tail bound uses \(P_0((1+h)y)\) and has rate
\[
\frac{\lambda h}{y}\left(\frac{ah}{1+h}-\delta\right)<0.
\]
Thus \(y^2E\to a\) in probability. Combining this with the proved spin characteristic-function limit gives
\[
\frac{J}{E^{3/4}}
\ \Longrightarrow\
N\!\left(0,\frac1{\pi\sqrt a}\right).
\]
The coefficient \(a^{-1/4}/\sqrt\pi\) is therefore the standard deviation of this limiting Gaussian. Characteristic-function convergence alone does not assert convergence of finite-\(y\) variances; no such additional moment-convergence claim is needed.

## Uniform spin allocation

The Dirichlet-kernel normalization is \(2\lfloor E\rfloor+1\), and its absolute-value bound is correct. With \(L=a/(4y^2)\), the Chernoff comparison \(e^{\lambda yL}P(2y)/P(y)\) gives precisely \(O(e^{-\mathfrak A/(4y)})\). Above this threshold, the Dirichlet estimate at \(x=u y^{3/2}\) is \(O_u(\sqrt y)\) for each nonzero fixed \(u\). Thus the normalized transform tends to zero and contradicts the required positive Gaussian limit. Finite gap modifications do not change this comparison.

## Rational cusp

A modular matrix with lower row \((c,-p)\) maps \(p/c+iy\) to height \(1/(c^2y)\). The transformation factor for the ordinary reduced primary transform is \(1/(cy)\), giving the claimed leading coefficient. At denominator two, the target has prefactor \(1/(2y)\), whereas the finite-energy correction permits only \(O(y^{-1/2})\) at the same exponential rate. The cold-vacuum descendants, cold primaries, and original-channel vacuum are smaller than the stated error. Thus the stronger additive estimate in equation (19) is justified.

The text correctly leaves denominators at least three undecided by this comparison. It also correctly allows finite prefixes and does not require parity or integer multiplicities for the necessary condition.

## Positive periodization

The chiral density in equation (20) is positive for the stated \(a>2\). Its Gaussian-integral Laplace transform has the claimed normalization and holomorphic extension. The Jacobian \(dE\,dJ=2\,dX\,dY\) requires exactly the factor \(1/2\) in equation (22).

For each positive \(y\), the continuous-spin marginal is continuous in \(J\) and decays exponentially. Continuity follows by extending the density by zero across \(E=|J|\), where the vanishing chiral factor removes the boundary singularity; the thermal exponential supplies a dominating function. The continuous-spin transform is integrable in \(x\). Its Fourier transform is consequently the stated marginal, and the absolutely convergent periodization has the integer samples of that marginal as its Fourier coefficients. These coefficients are exponentially summable, so Fourier uniqueness gives the pointwise identity (23). No unsupported formal delta-comb manipulation is required.

A useful explicit bound for a summand, with \(w=x+n+iy\), is
\[
\frac{e^{\mathfrak A y/|w|^2}}{|w|}
\left|1-e^{-i\lambda/w}\right|^2
\le
\frac{\lambda^2e^{\mathfrak A y/|w|^2}}{|w|^3}.
\]
It follows from \(\operatorname{Re}(-i\lambda/w)\le0\). This proves the required absolute convergence and uniform boundedness of nonzero translates near the integer cusp. At \(x=1/2\), it gives the summable bound
\[
\lambda^2e^{4\mathfrak A y}
\sum_{n\in\mathbb Z}|n+1/2|^{-3}.
\]
Therefore the periodized reference has the correct thermal and angular asymptotics but a bounded half-cusp transform. The resulting finite-energy obstruction, including its persistence under bounded-energy truncation and a finite prefix, is correct.
