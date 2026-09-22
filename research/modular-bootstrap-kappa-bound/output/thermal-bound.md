# Elementary universal thermal bound

## Statement

For the complete pure torus spectra in the [problem](../input/statement.md), for every δ > 0 and every sufficiently large a = (c − 1)/12, the first primary satisfies Δ₁ ≤ (2 + δ)a. Consequently κ₍*₎ ≤ 1 for every permitted construction class. This is a deliberately elementary bound, weaker than the published analytic functional bound discussed in [the literature route](universal-bound.md). It is proved here directly from the contract, independently of every MWK inverse or discretization premise.

The proof uses the odd thermal derivative method of [Hellerman, arXiv:0902.2790v2](https://arxiv.org/abs/0902.2790v2), but the normalization and argument below are derived for this unit's character convention. No finite-central-charge additive constant is asserted.

## Reduced partition function

Set D = y∂y and X = 2πa. The eta transformation and S invariance imply that

\[
F(y)=\sqrt y\,|\eta(iy)|^2 Z(iy)
=V_a(y)+\sum_\alpha d_\alpha\sqrt y e^{-2\pi yE_\alpha},
\quad
V_a(y)=\sqrt y e^{Xy}(1-e^{-2\pi y})^2
\]

satisfies F(y) = F(1/y). All odd powers of D annihilate F at y = 1. Thermal convergence at y = 1/2 bounds every fixed energy moment near y = 1 by a convergent majorant, so differentiating term by term is valid. Here E ≥ 0 by purity. Local finiteness and positivity then ensure any nonempty spectrum has a least energy.

For x = 2πE the first and third derivative polynomials are

\[
P_1(x)=\tfrac12-x,
\qquad
P_3(x)=\tfrac18-\tfrac{13}4x+\tfrac92x^2-x^3.
\]

They follow by repeatedly applying p ↦ xp′ + (1/2 − x)p to p = 1.

Let v₁ = DVₐ(1) and v₃ = D³Vₐ(1). Writing Vₐ(y) = e^{Xy}g(y), with g(y) = √y(1 − e^(−2πy))² independent of a and g(1) > 0, gives

\[
v_1=e^X[g(1)X+O(1)]>0,
\qquad
v_3=e^X[g(1)X^3+O(X^2)].
\]

In particular Rₐ = v₃/v₁ satisfies Rₐ/X² → 1. The constants here depend only on g and its first three derivatives at one, never on a or the chosen spectrum.

## Positive functional

The functional −D³ + RₐD kills the vacuum exactly. Its nonvacuum polynomial is

\[
Q_a(x)=-P_3(x)+R_aP_1(x)
=x^3-\tfrac92x^2+(\tfrac{13}4-R_a)x+\tfrac12R_a-\tfrac18.
\]

Fix δ > 0. Uniformly for x ≥ (1 + δ)X,

\[
\frac{Q_a(x)}{x^3}
=1-\frac{9}{2x}+\frac{13}{4x^2}
-\frac{R_a}{x^2}+\frac{R_a}{2x^3}-\frac1{8x^3}
\ge 1-\frac{1+o(1)}{(1+\delta)^2}-o(1)>0.
\]

The positive Rₐ/(2x³) and 13/(4x²) terms were discarded only after Rₐ > 0, which holds at sufficiently large a. Thus all nonvacuum terms are strictly positive if all Eα ≥ (1 + δ)a. They cannot sum to zero as required by modularity. An empty spectrum is separately impossible because DF(1) = v₁ > 0 would contradict modularity. Hence some Eα < (1 + δ)a and Δ₁ < (2 + δ)a.

For any fixed κ > 1, choose 0 < δ < κ − 1. The required gap Δ₁ ≥ (1 + κ)a is impossible at every sufficiently large a. This proves the assertion about the supremum with the quantifiers in the problem. It does not exclude κ = 1 itself and does not use spin parity, OPE, or higher genus consistency.
