# Conditional theta review

The [conditional circle-theta note](conditional-theta.md) was derived by `/root/direct_primal_route/conditional_theta` and independently reviewed on 2026-09-29 by `/root/direct_primal_route/moment_order`. The reviewer read the complete note and returned the following report without changing the file.

> Lacia independently read conditional-theta.md in full; audit PASSES with no mathematical correction needed. Heat-kernel equality at z=0 suffices because U,W are even entire in z, smooth for t>0, and heat PDE turns every ∂_t^k central value into every even z derivative; Gaussian integrability provides the needed domination without temperedness. Fourier normalization (17) is correct: period T=1/R means Fourier density coefficient is R times cell measure coefficient, matching W's R b_l. Möbius bound and n>16B² threshold check. Arbitrary R>0 extension is valid: all T-dual spin-one coincidences have nm=1/R² and thus involve only finitely many indices. Primorial coefficientwise cancellation, divergent continuum product, retained Gμ gap, and nonzero Aμ all check. One scope reminder only: finite support for R<1 does not imply individual half-integrality before combining T-dual radii; text already states this correctly.

The parent `/root/direct_primal_route` also independently read and passed the main note, including the positive-base extension and the Möbius example. The author separately checked Gaussian domination for complex spatial arguments, distributional convergence of the heat kernel against compactly supported test functions, the factor of \(R\) in the periodic Fourier coefficient, and the smallest-energy statement after the radius combination becomes finite.

## Square-root addition

The short square-root-radius section was added during the first audit and received a separate final check from the same reviewer:

> Final added Square-root radius section independently PASSES as currently written. (24) follows by l=nm² in Poisson scalar sum and inversion of square-divisor convolution; (25) has correct weights/frequencies. Explicit Σ|c_n|e^{-tn}<∞ justifies heat series and all derivatives, including entire z on compact sets. With 0<ε<1/2, inversion gives |c_n|≤O(n^{-ε}τ(n))=O(n^{-ε/2})→0, so half-integrality forces eventual zero. No correction needed; safe to record completed review and freeze.

Before the final audit, the author made the elementary growth estimate explicitly decrease \(\epsilon\) to \(0<\epsilon<1/2\). The parent independently passed the coefficient algebra and growth bound, and requested the explicit thermal condition \(\sum_n|c_n|e^{-tn}<\infty\); this was added to distinguish the square-root family from (6). Both changes are included in the reviewed version.

## Scope

The established theorem classifies discrete integral homogeneous modular completions of the nonzero-spin circle prescription at radii \(nR\). It assumes absolute thermal convergence of the final signed spectral total variation. It does not assume absolute radius summability, a convergent unrenormalized theta series, or a particular conditional summation order.

The radius-finiteness conclusion extends to every fixed \(R>0\), and hence to rational-multiple radii with bounded denominators. The sharp bound \(g\le1/(8R^2)\) is stated only for the normalized fixed family \(R\ge1\) with zero origin coefficient. Before applying finite-radius gap statements for smaller bases, combine T-dual radii.

The theorem does not classify unbounded-denominator rational radius families, square-root radii with unrestricted dual weights, arbitrary homogeneous modular spectra, or affine vacuum completions. It gives no new admissible target spectrum, \(\kappa\) interval, or endpoint conclusion. No numerical approximation or divergent-series rearrangement is used in its proof.
