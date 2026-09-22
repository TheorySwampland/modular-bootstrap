# What the angular Laplacian tower detects

Date: 2026-09-23. This note separates a qualitative completeness statement for an infinite analytic tower from the missing quantitative estimate for the finite family in [two-variable-moment.md](two-variable-moment.md). It also gives exact signed shell directions invisible to every energy test through a specified finite angular order. Neither statement identifies a small compact-operator eigenmode or supplies an actual-source energy obstruction.

## Infinite analytic tower

Let F be a real analytic function on the upper half-plane, even under x → −x. Write S for pullback by w → −1/w and use the invariant weight-zero hyperbolic Laplacian

\[
\Delta=-y^2(\partial_x^2+\partial_y^2).
\]

Then F is S-invariant if and only if

\[
(\Delta^kF)(0,y)=(\Delta^kF)(0,1/y)
\quad\text{for every }k\ge0\text{ and }y>0.
\tag{1}
\]

Necessity is immediate from SΔ = ΔS. For sufficiency put G = F − SF. Reflection commutes with S, so G is even in x. Since the coefficients of Δ depend only on y, expansion gives

\[
\Delta^k=\sum_{j=0}^k A_{k,j}(y,\partial_y)\partial_x^{2j},
\qquad A_{k,k}=(-1)^k y^{2k}.
\tag{2}
\]

Equation (1) is precisely (ΔᵏG)(0,y) = 0. The k = 0 equation sets G(0,y) to zero as a function of y. Inductively, if every lower even horizontal derivative vanishes there as a function of y, all terms with j < k in (2) vanish, including their y derivatives. Hence ∂ₓ²ᵏG(0,y) = 0. Odd horizontal derivatives vanish by reflection. Differentiating these identities in y gives every Taylor coefficient at any point of the imaginary axis equal to zero. Real analyticity first makes G zero in a neighborhood and then on the connected upper half-plane.

No finite truncation or approximation rate appears in this argument. In particular, it does not show that the selected Bessel windows exhaust the thermal tests needed to establish (1), even when all angular orders are available. It is a statement about exact imaginary-axis function identities.

## Finite tower blind direction

Fix K ≥ 0 and put m = K + 1. For integer spins −m ≤ j ≤ m define

\[
c_j=4^{-m}(-1)^j\binom{2m}{m+j}.
\tag{3}
\]

The binomial identity gives

\[
\sum_{j=-m}^m c_j e^{2\pi ijx}=\sin^{2m}(\pi x),
\qquad \sum_j|c_j|=1.
\tag{4}
\]

The zero at x = 0 has exact order 2m. Consequently

\[
\sum_j c_j j^{2r}=0\quad(0\le r\le K).
\tag{5}
\]

Choose any nonzero nonnegative smooth function h compactly supported in an energy interval with E > m. For the physical reference measure dωⱼ = dE/√(E² − j²), including dω₀ = dE/E, define the real Hilbert numerator

\[
r_j(E)=c_j\sqrt{E^2-j^2}\,h(E)\quad(|j|\le m),
\qquad r_j=0\quad(|j|>m).
\tag{6}
\]

For the spectral differential operator in the two-variable theorem,

\[
\mathsf D_J=\tfrac14-E\partial_E+(J^2-E^2)\partial_E^2,
\]

the function Dⱼᵏv(E) is a polynomial in j of degree at most 2k. This follows directly by induction under operator composition; the derivatives act on E, not on j. For every energy test v with the required derivatives on the compact support, (5) therefore implies

\[
\boxed{\langle\mathsf D^k v,r\rangle
=\int h(E)\sum_j c_j\mathsf D_j^k v(E)\,dE=0,
\qquad 0\le k\le K.}
\tag{7}
\]

This cancels every energy function at each of these angular orders, not merely a chosen Bessel band. In particular, r has zero ordinary energy pushforward. It is nonzero and changes sign between spin rows.

The reduced character sum of r is

\[
F_h(x,y)=\sqrt y\int h(E)e^{-2\pi Ey}\,dE\,
\sin^{2m}(\pi x).
\tag{8}
\]

It is real analytic, even in x and T-periodic. For k ≤ K its Laplacian trace (ΔᵏFₕ)(0,y) vanishes for every y. Thus the S-defect Fₕ − SFₕ also satisfies every truncated equation in (1), because S commutes with Δ and maps the imaginary axis to itself. Nevertheless Fₕ is not S-invariant: at w = 1 + i its value is zero, while at Sw = −1/2 + i/2 its value is strictly positive. This supplies an exact finite-tower counterexample in the class of signed pure-cone character densities; positivity of spectral coefficients is not claimed.

## Current shell and scope

At the benchmark choose the support of h inside 41a/200 < E < 21a/100 and require m ≤ a/50. The [joint shell estimate](two-variable-moment.md) then places every row in (6) strictly in Ω_C minus Ω_B. This condition holds for K = floor(a/256) when a ≥ 100. The support is compact and away from every spin opening, so r/H has finite norm and can be rescaled to any prescribed positive reserve allowance without changing (7).

This does not prove that the invisible direction has excessive energy. It also does not contradict the finite-spin obstruction, whose annihilator has a different role and whose quantifiers concern the actual deletion source. A bound on the complete energy after finite moment matching must additionally control how the full small-eigenvalue space intersects such invisible directions, or show that the actual source and chosen output avoid them with sufficient accuracy. Infinite-tower uniqueness and an O(a²) constraint count do not supply that estimate.

The exact checker [verify-laplacian-tower.py](verify-laplacian-tower.py) tests (4)–(5) through K = 12 using rational arithmetic. This finite check supports the elementary binomial proof; it does not prove analytic completeness or an energy transfer theorem.

Both statements passed [independent review](../work/laplacian-tower-review.md). Run the exact finite check from the repository root:

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-laplacian-tower.py
```
