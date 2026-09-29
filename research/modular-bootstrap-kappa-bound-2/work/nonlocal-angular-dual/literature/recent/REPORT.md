# Recent literature audit

Date: 2026-09-29. Target: all sufficiently large real \(c_L=c_R=c\), with the positive discrete pure Virasoro spectrum in [the problem](../../../../input/problem.md). Here \(\Delta=h+\bar h\), \(a=(c-1)/12\), and an asymptotic bound \(\Delta_1\le\gamma c+o(c)\) would imply \(\kappa_*\le12\gamma-1\). This targeted search found no established improvement to the unit's certified \(\gamma=0.116837\). This is not an exhaustive absence theorem.

## Geometry

[Chiang et al., 2308.11692v2](https://arxiv.org/html/2308.11692v2), Sections 4.1–4.3 and 5.3, uses the same per-chiral central charge and physical \(\Delta\). Its positive character cone is broader than purity and does not require parity. The useful representation is a positive bivariate moment measure: derivatives at the \(S\)-fixed point become moments after a triangular change of basis. For any finite monomial vector \(v\),

\[
M_g=\int g(h,\bar h)v(h,\bar h)v(h,\bar h)^T\,d\mu\succeq0,
\]

with nonnegative support factors such as \(g=1,h,\bar h\) and \(g=(J-\ell)(J-\ell-1)\), \(\ell\in\mathbb Z\). Keeping finitely many integer-spin factors weakens necessary conditions; it does not discard high-spin states. Certified infeasibility could therefore give a global exclusion.

The reported gap study reaches derivative order 43; the analytic order-three result retains slope \(1/6\). Section 4.3's threshold between \((c-1)/12\) and \(c/12\) marks boundedness of partition-function coefficients, not an upper bound on the first primary. The integrality discussion explicitly makes no large-\(c\) claim. No uniform all-large-real-\(c\) certificate improving the present slope is supplied.

## Harmonic analysis

[Benjamin–Chang, 2208.02259v2](https://arxiv.org/html/2208.02259v2), Section 4, provides the most concrete alternative representation encountered. Define

\[
\sum_{n\ge0}a_c(n)q^n=\prod_{m\ge1}(1-q^m)^{c-1}.
\]

The angular average of \(|\eta|^{2c}Z\) assigns a primary of physical dimension \(\Delta\), \(j=|J|\), the block

\[
K_{c,y}(\Delta,j)=\sum_{n\ge0}a_c(n)a_c(n+j)e^{-2\pi y(\Delta+j+2n)}.
\]

This representation allows real \(c>1\) and includes all spins. The vacuum null subtraction is retained through formal multiplicities \(-2\) at \((\Delta,j)=(1,1)\) and \(+1\) at \((2,0)\).

Three limitations prevent importing a bound. Below equation (4.3), the authors leave a Dirichlet-series convergence step in the Virasoro harmonic crossing derivation unresolved. Their subsequent zeta-eliminating kernels decay as \(e^{-2\pi\sqrt{2\Delta}}\), which does not ensure summability against Virasoro Cardy growth for \(c\ge7\). Their equation (4.6) also has spin-dependent asymptotic signs at every fixed derivative order. The scalar-only continuation, equations (4.7)–(4.12), is numerical evidence restricted by \(c<7\), not a large-\(c\) theorem. The certified positivity argument would need a new kernel and justified swapping.

## Integrality

[Fitzpatrick–Li, 2308.08725](https://arxiv.org/abs/2308.08725), published in [JHEP 07 (2024) 058](https://doi.org/10.1007/JHEP07(2024)058), improves numerical bounds near \(c=1\), excludes portions of extremal families, and treats a \(U(1)^c\), \(c=3\) problem with an additional hypothesis. Section 2.1 assumes parity. These results supply no universal large-\(c\) coefficient. For this unit, parity cannot simply be imposed by averaging when the argument needs integer multiplicities: the average can have half-integer coefficients.

## 2026 check

[Benjamin et al., 2604.01275v1](https://arxiv.org/html/2604.01275v1), equation (1), focuses on \(1<c<8/7\). Its method optimizes finite primary spectra and estimates truncation error; Section 6 uses \(\Delta_{\max}=4\) and 60 primaries. Its proposed primal/dual discrepancy motivates improved integrality constraints at small \(c\). It is neither an exact modular construction nor a uniform upper-gap theorem at large \(c\).

## Scope

The already audited BOSW/Tierz claims and fixed-spin Tauberian results were not reopened; see [the earlier audit](../../../universal-obstruction/literature-audit.md). Enhanced-current-algebra and holomorphic classification results do not supply the required Virasoro-only bound. A useful next step from this audit would be an actual infeasibility certificate with purity localizers, or a new harmonic kernel with both absolute summability and positivity on every admissible spin. Neither has been produced here.

The inspected primary HTML versions are preserved in [source](source/), with retrieval date and SHA-256 recorded in [manifest.json](source/manifest.json). All new files are confined to this audit directory; no canonical result or bound has been changed.
