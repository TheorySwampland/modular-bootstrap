# Gap source and sufficient rate model

## Scope

Use the [problem's conventions](../input/statement.md): c is the one-sided central charge, a = (c − 1)/12, E = Δ − a, integer spin J, b = κa with fixed κ > 0. The full admissible spectrum requirements are not replaced by the estimates in this document. We distinguish an actual weighted source norm, a sufficient error envelope, and the eventual spectrum.

The construction input is the shaped repair of [round 11](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md), with the critical vacuum comparison of [round 13](../input/source/round-19/inputs/round13/analysis.md). Their canonical modular completion, Gram positivity, inverse/anchor identities, vacuum formulas, and signed prescribed-count quadrature remain explicit analytic dependencies. This unit rederived the rate calculations below. Replaying their finite arithmetic does not verify those analytic inputs.

## Full source extremum

Write

\[
S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E>0,\ E\ge |J|,\ S(E,J)\le2\sqrt B\},
\]

\[
W_{B,q}(\nu)=\sum_J\int_{\Omega_B}
 e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E).
\]

Here q > 0 is a repair rate, not the character nome. Set b = κa, B = βa, 0 < κ < β, and r = q/(4π).

**Proposition 1.** The exact extremum over the entire low source cone is

\[
\sup_{0<E\le b,\ J\in\mathbb Z,\ |J|\le E}
\left[2\pi\sqrt a S(E,J)+q\sqrt{B^2-BE+J^2/4}\right]
=4\pi a M_r(\kappa,\beta),
\]

where

\[
x_0=\frac{\beta}{1+r^2\beta},\qquad
M_r(\kappa,\beta)=
\begin{cases}
\sqrt\kappa+r\sqrt{\beta(\beta-\kappa)},&\kappa\le x_0,\\
\sqrt{\beta(1+r^2\beta)},&\kappa\ge x_0.
\end{cases}
\tag{1}
\]

**Proof.** Put u = (E + √(E² − J²))/2 and v = (E − √(E² − J²))/2. Then u ≥ v ≥ 0, E = u + v, J² = 4uv,

\[
S(E,J)=2\sqrt u,\qquad
B^2-BE+J^2/4=(B-u)(B-v)\le B(B-u).
\]

Thus every source exponent is no larger than that at the allowed scalar source (u, 0), with 0 ≤ u ≤ b. Every scalar point in that range belongs to the source cone, so the supremum is exactly scalar. This compares different energies and does not assume the maximum at each fixed E occurs at J = 0. After dividing by 4πa, maximize √x + r√(β(β − x)) over 0 ≤ x ≤ κ. Its derivative changes sign once, at x₀; its unrestricted maximum follows also from Cauchy–Schwarz. This proves (1). ∎

No finite spin cutoff or source grid is used. This removes the additional spin monotonicity hypothesis from the historical source-extremum argument.

**Proposition 2.** For the actual negative MWK gap source ν_b = −1_(0,b] μ_base, with the vacuum formula and polynomial theta mass bound of round 11, one has

\[
\lim_{a\to\infty}\frac1a\log W_{\beta a,q}(\nu_{\kappa a})
=4\pi M_r(\kappa,\beta).
\tag{2}
\]

The same statement holds for the vacuum-only source and after addition of a fixed unit scalar marker at b.

**Proof.** The source numerator bound is 1100aE exp(2π√a S(E,J)); the sum of ∫E dω_J through b is at most 3b². Thus Proposition 1 gives the upper rate with only polynomial loss. The factor E at scalar zero must be retained: dω₀ = dE/E has infinite total mass there. Optional theta atoms have polynomial total multiplicity and weight at most exp(qB), whose rate does not exceed (1). The marker has rate q√(β(β − κ)), strictly smaller than the vacuum source rate.

For the reverse bound take a fixed-width, one-sided interval in the scalar row near E = a min(κ, x₀). This energy is a fixed positive multiple of a. The exact denominator-one term is 2Dₐ(E)², where

\[
D_a(E)=\tfrac12e^{2\pi\sqrt{aE}}
 (1-e^{-2\pi(\sqrt a-\sqrt{a-2})\sqrt E})
 (1-e^{-2\pi(\sqrt a+\sqrt{a-2})\sqrt E}).
\]

On this interval the first bracket tends to a strictly positive constant and the second to one. The nonleading vacuum remainder has only half the leading exponent and cannot cancel this contribution. The reference measure dE/E and the interval width contribute subexponential factors. Isolated atoms do not cancel the continuous measure's total variation. This gives the reverse rate in (2). ∎

Consequently, sharper integration of this same absolute weighted source norm cannot improve its leading exponent. Any improvement must occur elsewhere in the complete correction or construction.

## Exact rate ceiling

The critical exterior vacuum action at the shaped boundary is 4π√β a. Therefore the sufficient model's leading relative-error rate is

\[
4\pi[M_r(\kappa,\beta)-\sqrt\beta].
\tag{3}
\]

**Proposition 3.** For fixed q > 0, there is a β > κ with negative rate (3) if and only if

\[
0<\kappa<K(q),\qquad
K(q)=\left(\frac{4\pi}{q}\right)^2\kappa_g,
\quad \kappa_g=\frac{5\sqrt5-11}{2}.
\tag{4}
\]

Its limiting optimal geometry is

\[
\beta_*(q)=\left(\frac{4\pi}{q}\right)^2(\sqrt5-2).
\]

**Proof.** The interior-saddle branch of (1) strictly exceeds √β. Moreover, the endpoint expression on x ∈ [x₀, β] is strictly above √β for x < β: it is concave, above √β at x₀, and equal to √β at β. Thus endpoint negativity automatically puts κ in the correct endpoint branch.

With t = √(κ/β), negativity is r√β√(1 − t²) < 1 − t, or

\[
\kappa<r^{-2}\frac{t^2(1-t)}{1+t}.
\]

The positive square root of the function on the right has derivative with the sign of 1 − 2t + t³ = (t − 1)(t² + t − 1). Its unique interior maximum is t_g = (√5 − 1)/2, with value t_g⁵ = κ_g. Every smaller positive κ is obtained with strict inequality. At equality β = r⁻²t_g³. ∎

The historical family of complete repair estimates permits every fixed q > 4π, with geometry chosen first and then a sufficiently large starting scale. Together with its remaining analytic construction, this supplies the open sufficient range 0 < κ < κ_g. Equation (4) alone is not a construction theorem and is not an upper bound on spectra.

## Golden endpoint of the displayed envelope

Round 13 and the no-lattice comparison use the sufficient envelope

\[
U=\frac{3301\,10^{280}}{\epsilon}
ab^2B^{10}(2B+2)^2(a+2B+1)^{10}e^{a\Phi},
\quad
\Phi=4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta,
\]

with ε = (2²⁰66⁶)⁻¹ and require U < 1/4.

**Proposition 4.** For κ ≥ κ_g, β > κ, q ≥ 4π, Φ ≥ 0. Equality holds only at κ = κ_g, β = √5 − 2, q = 4π. In particular,

\[
U\ge\frac{13204\,10^{280}}\epsilon\kappa^{14}a^{25}.
\tag{5}
\]

The first assertion follows from the same maximization as Proposition 3, applied to the endpoint expression. Increasing q strictly increases Φ. The second follows from B ≥ κa, (2B + 2)² ≥ 4B², and (a + 2B + 1)¹⁰ ≥ a¹⁰.

Even choices β = β(a) and q = q(a) ≥ 4π cannot make this particular displayed envelope pass its budget at the golden endpoint. This is a lower bound on an *upper estimate*. It does not establish that the actual correction fails, nor that the golden endpoint is impossible. The critical vacuum exponent enabled by polynomial factors in round 13 is a separate endpoint issue: after division by that comparison the gap prefactor has degree 25 rather than 15. Its growth remains fatal to a zero-rate certificate of this form.

## Limitation of a fixed derivative order

Fix 0 < κ < β < 1 and a degree d independent of a. Consider any polynomial thermal test

\[
v_a(E)=p_a(E/a)e^{-2\pi E},\qquad
\deg p_a\le d,\qquad \max_m|[x^m]p_a|=1,
\]

allowing a-dependent coefficients. This class contains the normalized fixed-order self-dual thermal tests, although not every polynomial in the class is a modular null test. For

\[
H_{a,J}(E)=\frac\epsilon{(a+E+1)^{10}}e^{2\pi\sqrt a S(E,J)},
\quad D_a(p)=\sum_J\int_{\Omega_{\beta a}^c}|v_a(E)|H_{a,J}(E)d\omega_J(E),
\]

there are polynomial factors, uniform over normalized pₐ, such that

\[
\frac{|\langle v_a,\nu_{\kappa a}\rangle|}{D_a(p)}
\le\operatorname{poly}(a)e^{-2\pi(1-\sqrt\kappa)^2a}.
\tag{6}
\]

Indeed, the numerator is at most a polynomial times exp[(4π√κ − 2πκ)a], since 4π√x − 2πx increases on [0, κ]. For the denominator keep only the scalar interval E = a + √a z, |z| ≤ 1. It lies outside Ω_(βa) for all sufficiently large a, and −2πE + 4π√(aE) = 2πa + O(1) uniformly there. If Pₐ(z) = pₐ(1 + z/√a), finite-dimensional norm equivalence and the inverse coefficient change pₐ(x) = Pₐ(√a(x − 1)) give

\[
\int_{-1}^1|P_a(z)|dz\ge c_d a^{-d/2}.
\]

The Jacobian, dE/E, and H's denominator have only polynomial cost. Therefore Dₐ(p) ≥ poly(a)⁻¹exp(2πa), proving (6). The cubic null test in round 18 attains that leading rate. Fixed increases of derivative order can improve finite constants but cannot improve this exponential scale; growing-order tests are a materially different route.

## Verification

[verify-rate.py](verify-rate.py) performs ten exact arithmetic checks: thermal derivative identities, the golden algebraic value, the elliptic universal-cap enclosure discussed separately, and comparisons of those constants. It uses Python standard-library rational arithmetic and directed square-root bounds; displayed floats are not used for decisions. [rate-certificate.json](rate-certificate.json) records its output.

Run from this research unit:

```sh
uv run --no-project python -B output/verify-rate.py
```

The source extremum, rate optimization, Laplace-rate argument, and fixed-degree limitation are analytical proofs above, not consequences of those ten checks. The original 124 round-13, 44 round-18, and 60 round-19 arithmetic checks were also replayed; their logs are in [work/replay](../work/replay/). No spectral nodes were enumerated.
