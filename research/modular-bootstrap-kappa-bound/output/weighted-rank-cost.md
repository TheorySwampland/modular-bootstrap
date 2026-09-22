# Weighted moment cost with the scalar rank equation

Date: 2026-09-23. A weighted exterior inequality for polynomials augmented by one square-root row preserves the ordinary construction’s exponential rate. Applied to the actual all-spin source, it matches every ordinary row through degree floor(21a/25) and the scalar rank equation, with relative reserve-cost rate strictly below −13/1000. The profiles are specified by attained finite-dimensional dual problems; their coefficients have not been numerically evaluated.

## Statement

Let L ≥ 1 be an integer, A ≥ 0, and z > 1. Put

\[
r=z-\sqrt{z^2-1},\qquad \frac1{20}<r<\frac1{16},
\qquad f(x)=P(x)+c\sqrt{z+x},\quad \deg P\le L,
\]
\[
M=\max_{-1\le x\le1}e^{Ax}|f(x)|,\qquad T=L+A+1.
\tag{1}
\]

The coefficients are real and the square root is positive on the interval. For −z ≤ x < −1, let R(x) = −x + sqrt(x²−1) and η = 1/R(x). Thus r ≤ η < 1. Then

\[
\boxed{
|f(x)|\le M R(x)^L e^{A/R(x)}
\left(\frac1{1-1/R(x)}+\frac{2(L+1)}r\right).
}
\tag{2}
\]

The endpoint x = −z is included by continuity. The corresponding weighted integral bound is

\[
\boxed{
\int_{-1}^{1}e^{Ax}|f(x)|\,dx\ge\frac{M}{3072T^3}.
}
\tag{3}
\]

In particular, on any source interval with R(x) ≥ 2, the factor in parentheses in (2) is smaller than 2 + 40(L+1). The exponential term is exactly the one for ordinary polynomials with the same degree and weight.

## A cut inside the unit disk

For ζ inside the unit disk away from the real segment [−r,0], define

\[
\mathcal F(\zeta)=\zeta^L
f\!\left(\frac{\zeta+\zeta^{-1}}2\right)e^{A\zeta}.
\tag{4}
\]

Choose the analytic square-root branch using

\[
z+\frac{\zeta+\zeta^{-1}}2
=\frac{(\zeta+r)(\zeta+r^{-1})}{2\zeta}.
\tag{5}
\]

The branch is positive for positive real ζ. On the unit circle it equals the positive square root of z + cos(t). The two interior branch points are −r and 0; the other zero −r⁻¹ lies outside the closed disk. The polynomial part of (4) is analytic at zero. The square-root part is O(|ζ|^(L−1/2)) there, so its contribution to a small contour about zero tends to zero. At −r it is continuous and bounded. These observations justify contour deformation to the two banks of the cut.

The boundary value satisfies |F| ≤ M. Up to one fixed sign and the factor i, the difference of its two cut values at ζ = −u is

\[
2c K(u),\qquad
K(u)=\frac1{\sqrt2}u^{L-1/2}
\sqrt{(r-u)(r^{-1}-u)}\,e^{-Au}>0,
\quad 0<u<r.
\tag{6}
\]

The phase is constant along the cut because (−u)^L has the fixed sign (−1)^L. Integrating F itself around the boundary, rather than its absolute value along the cut, therefore gives

\[
2|c|\int_0^rK(u)\,du
=\left|\oint_{|\zeta|=1}\mathcal F(\zeta)\,d\zeta\right|
\le2\pi M.
\tag{7}
\]

Set J = integral K, which is strictly positive. Applying Cauchy's formula on the slit disk at a point ζ outside the cut gives the bound

\[
|\mathcal F(\zeta)|
\le\frac{M}{1-|\zeta|}
 +\frac{|c|}{\pi}\int_0^r\frac{K(u)}{|u+\zeta|}\,du
\le\frac{M}{1-|\zeta|}
 +\frac{M}{J}\int_0^r\frac{K(u)}{|u+\zeta|}\,du.
\tag{8}
\]

There is no contribution from a pole at zero. The factor ζ^L removes the polynomial pole and leaves an integrable square-root branch.

## Exterior evaluation

At ζ = −η, η > r, the last denominator in (8) is η−u. It decreases to r−u as η decreases to r. Write the positive density K as the beta density u^(L−1/2)(r−u)^(1/2) times the decreasing factor sqrt(r⁻¹−u) exp(−Au). Multiplication by a positive decreasing factor cannot increase the expectation of an increasing function: this follows by integrating the nonpositive product of their two differences against the product measure.

Apply this fact to 1/(r−u). The beta integral evaluates exactly, giving

\[
\frac1J\int_0^r\frac{K(u)}{\eta-u}\,du
\le\frac1J\int_0^r\frac{K(u)}{r-u}\,du
\le\frac{B(L+1/2,1/2)}{r B(L+1/2,3/2)}
=\frac{2(L+1)}r.
\tag{9}
\]

The integral at the endpoint is finite. At ζ = −η one has x = (ζ+ζ⁻¹)/2 and |F(ζ)| = η^L e^(−Aη)|f(x)|. Combining (8) and (9) proves (2), including the limit η = r. The proof keeps the coefficient c inside its exact signed jump; no separate exponentially large bound for c is substituted.

## Weighted integral

Put δ = 1/(4T), ρ = 1−δ, and R = ρ⁻¹. Since T ≥ 2, in particular δ ≤ 1/4 and ρ ≥ 3/4. For |ζ| = ρ, the distance from ζ to every point −u of the cut is at least ρ−r ≥ 11/16. Equation (8) implies

\[
|\mathcal F(\zeta)|\le
M\left(\delta^{-1}+(\rho-r)^{-1}\right)\le6TM.
\tag{10}
\]

These ζ map to the Bernstein ellipse with semiaxes (R+R⁻¹)/2 and (R−R⁻¹)/2. On this ellipse, q(x) = e^(Ax)f(x) satisfies

\[
|q(x)|\le6TM
\exp\left\{L\log R+\frac A2(R-R^{-1})\right\}
\le12TM.
\tag{11}
\]

Indeed, −log(1−δ) ≤ 4δ/3 and (R−R⁻¹)/2 ≤ 4δ/3, so the exponent is at most (4δ/3)(L+A) < 1/3 and exp(1/3) < 2. The square root in q is analytic throughout the ellipse: its real semiaxis is at most 25/24, whereas z > 8. The positive branch agrees with the one used on the interval. The maximum-modulus principle extends (11) to the ellipse's interior.

The distance from the whole segment [−1,1] to this ellipse's boundary is at least its real semiaxis minus one,

\[
\frac{R+R^{-1}}2-1=\frac{\delta^2}{2\rho}>\frac{\delta^2}2.
\tag{12}
\]

For example, the disk of this radius centered at each endpoint lies inside the ellipse: the squared distance from +1 to an ellipse point with cosine t is t²−2aₑt+1+bₑ², minimized at t = 1 since the real semiaxis aₑ exceeds one. Reflection treats −1, and convexity treats every center between them.

Cauchy's derivative estimate on a circle of radius δ²/4 about any point of [−1,1] now gives

\[
\max_{[-1,1]}|q'|\le\frac{48TM}{\delta^2}
=768T^3M.
\tag{13}
\]

At a point attaining |q| = M, choose an interval of length 1/(1536T³) toward an endpoint at distance at least one. Throughout that interval |q| ≥ M/2 by (13). Integrating proves (3). The case M = 0 is immediate from analytic independence.

## Application to the scalar rank equation

For the current scalar shell, α = 2001/10000, v = 2499/10000, m = 9/40, h = 249/10000, and z = m/h = 750/83. Thus 1/20 < r < 1/16 as already proved in [spin shell rank](spin-shell-rank.md). The affine coordinate x = (E/a−m)/h turns the space of ordinary degree-L tests together with sqrt(E) into precisely (1), with a rescaled square-root coefficient. The source interval 0 ≤ E ≤ a/10 maps to −z ≤ x ≤ (1/10−m)/h, where the minimum R is the established R₀ > 2.

A chord lower bound for the physical reserve has the form H(E) ≥ H_* exp(Ax) on this shell, with H_* containing only the known common exponential and polynomial factors. Equations (2) and (3) therefore replace the ordinary weighted polynomial estimate with only additional polynomial factors in a and L when L is proportional to a. They give the same exponential degree ceiling for the scalar ordinary-plus-g moment dual. No previous Legendre rank lift is reused.

For completeness, at fixed a the dual maximizer exists because the test space is finite dimensional and its weighted L¹ integral is a norm. A nonzero augmented test has at most L+1 zeros on the shell: if its square-root coefficient is nonzero, its (L+1)st derivative has constant nonzero sign, so Rolle's theorem applies; if the coefficient is zero, the polynomial bound is stronger. The zero set has measure zero. Differentiating the weighted L¹ norm at a maximizing dual test consequently recovers the exact bounded primal density proportional to H times its sign. This attains every prescribed ordinary and square-root moment simultaneously, with at most L+1 sign changes. The actual target functional must be retained in the dual maximization; selecting a polynomial from its degree alone does not specify the actual-source correction.

## All-row ordinary matching with the rank equation

Use the actual source, shaped row intervals, physical measures and reserve in [weighted row cost](weighted-row-cost.md). In particular, its common chord parameters are

\[
c_*=\frac{1249}{5000},\qquad
A_*=2\pi(\sqrt\alpha+\sqrt{c_*}),\qquad
s_*=2\pi(\sqrt{c_*}-\sqrt\alpha),
\]
\[
R_0=\frac{1250+\sqrt{1500499}}{249}>2,\qquad
\Delta_*^{\rm wt}=A_*-4\pi\sqrt{1/10}-s_*/R_0.
\tag{14}
\]

Assume a ≥ 100 and 1 ≤ L ≤ a. Apply (1)–(3) to the scalar affine coordinate with A = as_* and T = L+as_*+1. The physical source functional on a scalar test p(E)+c sqrt(E) is bounded using (2) exactly as in the ordinary proof. Its source coordinate has R ≥ R₀, so the extra evaluation factor is at most 2+40(L+1). The coupled source phase remains 4π sqrt(x)+(L/a)log R(x)+s_*/R(x), whose positive derivative was proved there for every L ≤ a. Thus

\[
\left|\int f(E)n_{a,0}(E)\,d\omega_0\right|
\le110a^2[2+40(L+1)]M R_0^L
e^{a(4\pi\sqrt{1/10}+s_*/R_0)}.
\tag{15}
\]

This uses the actual source bound |n_(a,0)(E)| ≤ 1100aE exp(4π sqrt(aE)); the factor E cancels the scalar reference denominator before integration, including the endpoint at zero. On the output interval, the common chord and physical measure give

\[
\int_IH_{a,0}|f|\,d\omega_0
\ge\frac{\epsilon_0}{(127a/100)^{10}}
e^{A_*a}\frac hv\frac{M}{3072T^3}.
\tag{16}
\]

Here v/h < 12. Combining (15)–(16), define

\[
\boxed{\mathcal B^+_{a,L}=
\frac{4055040(127/100)^{10}}{\epsilon_0}
a^{12}T^3[2+40(L+1)]R_0^L e^{-\Delta_*^{\rm wt}a}.}
\tag{17}
\]

The scalar source functional is at most B⁺ times its weighted output L¹ norm on the whole augmented space. The constant is 110·12·3072 = 4055040. Every nonzero-spin ordinary functional also obeys this bound: its existing constant is 5280(1+as_*)(1+6L²), and

\[
(1+as_*)(1+6L^2)\le7T^3,\qquad
5280\cdot7<4055040[2+40(L+1)].
\tag{18}
\]

At each fixed a, maximize the actual negative source functional on the unit weighted L¹ sphere, using the augmented scalar test space and the ordinary polynomial space separately on each nonzero row. Let the resulting optimum and maximizing test be B_J and f_J^*. If the source functional vanishes on a row, choose its output to be zero. Otherwise set

\[
r_{a,J}(E)=B_JH_{a,J}(E)
\operatorname{sgn}(f_J^*(E))\mathbf1_{I_{a,J}}(E).
\tag{19}
\]

The attained-duality argument above proves that (19) exactly cancels every actual ordinary source moment through L on every row and also cancels the actual scalar square-root moment. It does not add a correction to a previously fixed scalar density. The even source and reserve permit identical choices on opposite spin rows, so the full profile may be chosen even. Only finitely many rows |J| ≤ a/10 occur at each scale; each output is bounded and supported away from its opening. The scalar sign profile has at most L+1 switches; each other row has at most L. Formula (19) specifies the actual-source optimizing problem, without numerically evaluating its coefficients.

Consequently

\[
\boxed{\|r_a/H_a\|_\infty\le\mathcal B^+_{a,L},\qquad
\int E^k(n_a+r_a)_J\,d\omega_J=0\ (0\le k\le L),
\qquad \langle g_C,n_a+r_a\rangle=0.}
\tag{20}
\]

For L = floor(21a/25), the previously certified strict inequality
Δ_*^(wt) − (21/25)log R₀ > 13/1000 and the polynomial prefactor in (17) give

\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
<-\frac{13}{1000}.}
\tag{21}
\]

Thus the larger degree floor(0.84a) is compatible with the scalar rank equation at the same certified exponential rate. The square-root term has not doubled the polynomial degree. This is a new variationally specified profile; it does not inherit thermal or angular pairings proved for the earlier Legendre densities. No optimizer coefficient, true inverse-response moment, inverse energy, field center, finite onset or spectral-feasibility conclusion has been evaluated here.

## Review

A separate researcher independently derived the cut-disk estimate and the beta-integral comparison, then checked the written inequality and its coupling to the physical source and common reserve chord. Another independent reviewer read equations (1)–(21) in full, read the complete ordinary-row dependency and replayed its exact rational degree certificate. Both reviews passed without mathematical corrections. They checked the cut phase and factor of π, the endpoint at source energy zero, the ellipse geometry, the weighted L¹ constant, the physical dE/E conversion, the finite constant 4055040, ordinary-row domination and attainment of the actual-source dual. The root derivation retained every endpoint and normalization explicitly. No quadrature, optimizer coefficient, inverse matrix or finite field center was evaluated.
