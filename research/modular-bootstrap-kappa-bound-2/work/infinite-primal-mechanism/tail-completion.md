# Positive tail completion

A finite candidate that fits finitely many crossing equations need not be a prefix of any exact spectrum. This note gives a quantitative obstruction to keeping all existing atoms fixed and adding only positive atoms above a prescribed energy. It applies even to infinite positive real-weight additions, so its force does not depend on integrality. The two saved integer candidates at κ = 1/5 both fail this necessary condition by a large margin at the unfitted thermal point 5i.

The argument concerns the [full target problem](../../input/problem.md), with E equal to the shifted primary energy. It does not give a new bound on κ₍*₎ and does not exclude a construction that revises existing atoms. Unlike [finite variation rigidity](../convex-formulation/duality.md), the starting finite candidate here is not assumed modular.

## Thermal budget

Use the vacuum Vₐ, crossing kernel k_z, and residual Rₐ,μ from [integer compactness](../../output/integer-compactness.md). For a positive thermally convergent measure ν supported on E ≥ H > 0, write

\[
P_\nu(u)=\int e^{-2\pi uE}\,d\nu,
\qquad
B_t(\nu)=-\int k_{it}\,d\nu
=t^{-1/2}P_\nu(1/t)-t^{1/2}P_\nu(t).
\]

Fix t > 1 such that

\[
q_H(t)=t e^{-2\pi H(t-1/t)}<1.
\]

Equivalently H > log(t)/[2π(t − 1/t)]. Positivity and the support condition give

\[
\boxed{
\frac{1-q_H(t)}{\sqrt t}P_\nu(1/t)
\le B_t(\nu)\le\frac1{\sqrt t}P_\nu(1/t).
}
\tag{1}
\]

The lower bound follows from Pν(t) ≤ exp[−2π(t − 1/t)H]Pν(1/t). In particular B_t(ν) is strictly positive whenever ν is nonzero.

Suppose a fixed candidate μ can be completed to an exact spectrum by such an addition ν. The identity

\[
R_{a,\mu+\nu}(it)=R_{a,\mu}(it)-B_t(\nu)
\]

forces

\[
R_{a,\mu}(it)=B_t(\nu)\ge0,
\tag{2}
\]

with strict inequality for a nonzero addition. Thus a negative residual at one such thermal node forbids any positive completion. Exact fitting of that node also forbids every nonzero positive continuation that eventually restores the same equation. This remains true if later steps add an infinite sequence of atoms: every fixed nonzero addition decreases this residual by a strictly positive amount which later positive additions cannot undo.

## Effect away from the anchor

Let z = x + iy and z′ = −1/z = x′ + iy′, with min(y, y′) ≥ 1/t. The support condition yields

\[
\begin{aligned}
\left|\int k_z\,d\nu\right|
&\le\sqrt y\,P_\nu(y)+\sqrt{y'}\,P_\nu(y')\\
&\le C_{z,t,H}B_t(\nu),\\
C_{z,t,H}
&=\frac{\sqrt t}{1-q_H(t)}
\left[
\sqrt y\,e^{-2\pi(y-1/t)H}
+\sqrt{y'}\,e^{-2\pi(y'-1/t)H}
\right].
\end{aligned}
\tag{3}
\]

If min(y, y′) > 1/t, this constant tends exponentially to zero as H increases. For exact positive completion, (2) and (3) give the necessary residual constraint

\[
\boxed{|R_{a,\mu}(z)|\le C_{z,t,H}R_{a,\mu}(it).}
\tag{4}
\]

For 1 < s < t with q_H(s) < 1, thermal positivity sharpens the generic complex estimate:

\[
0\le B_s(\nu)
\le\frac{\sqrt{t/s}}{1-q_H(t)}
e^{-2\pi(1/s-1/t)H}B_t(\nu).
\tag{5}
\]

This follows by dropping the negative term in B_s and using Pν(1/s) ≤ exp[−2π(1/s − 1/t)H]Pν(1/t). No ratio is taken when ν = 0. Equation (5) describes a necessary exponential hierarchy between thermal residuals of an extendable prefix.

## Finite tolerance

Suppose instead the completed candidate obeys

\[
|R_{a,\mu+\nu}(it)|\le\varepsilon_t,
\qquad
|R_{a,\mu+\nu}(z)|\le\varepsilon_z.
\]

Put r_t = Rₐ,μ(it), a real number. Then

\[
\max(0,r_t-\varepsilon_t)
\le B_t(\nu)\le r_t+\varepsilon_t,
\tag{6}
\]

so existence requires r_t + ε_t ≥ 0, and

\[
\boxed{
|R_{a,\mu}(z)|
\le\varepsilon_z+C_{z,t,H}(r_t+\varepsilon_t).
}
\tag{7}
\]

For a common tolerance ε, this gives the explicit necessary floor

\[
\varepsilon\ge
\max\left\{
0,-r_t,
\frac{|R_{a,\mu}(z)|-C_{z,t,H}r_t}{1+C_{z,t,H}}
\right\}.
\tag{8}
\]

In particular, if an old thermal equation has |r_t| ≤ η and must stay within ε_t, then all future positive additions have B_t(ν) ≤ η + ε_t. Their total possible correction at z is at most C_{z,t,H}(η + ε_t), no matter how many states or how large their multiplicities are. A growing energy threshold makes this budget smaller at every fixed point whose two imaginary heights exceed 1/t.

## Certified candidate obstruction

The [saved finite candidates](../direct-primal-numerics/README.md) have gaps b = 6 and b = 241/40. The independent script [check_tail_completion.py](check_tail_completion.py) reads their exact rational energies and integer multiplicities, evaluates their thermal transforms at 4,096-bit Arb precision, and checks q_b(3), q_b(5) < 1. It writes [the certificate](tail-completion-certificate.json), including the input CSV SHA-256 digests. The full intervals are retained there; their leading values are

| a | Rₐ,μ(3i) | Rₐ,μ(5i) |
| --- | ---: | ---: |
| 30 | −7.78124759549 × 10⁻³⁶ | −1.04290864814 × 10⁴¹⁷ |
| 241/8 | −1.14366985976 × 10⁻³⁵ | −5.02316106911 × 10⁴¹⁸ |

Both values in each row are strictly negative with certified interval separation from zero. Therefore neither finite candidate is a submeasure of any exact spectrum with the same a and gap at least b. Arbitrary positive additions throughout E ≥ b, including an infinite tail, only worsen these thermal defects. The obstruction at 5i is a large failure already present away from the fitted sample; it does not rely on the tiny integer-rounding residual at 3i.

There is also a quantitative necessary deletion. If a signed change μ′ = μ + ν₊ − ν₋, with both positive parts supported in E ≥ b, restores crossing at it, then

\[
0=R_{a,\mu}(it)-B_t(\nu_+)+B_t(\nu_-).
\]

For Rₐ,μ(it) < 0, (1) implies

\[
\boxed{
P_{\nu_-}(1/t)\ge\sqrt t\,|R_{a,\mu}(it)|.
}
\tag{9}
\]

When ν₋ is the negative Jordan part of μ′ − μ, it is a submeasure of μ and describes actual removed states. At t = 5, division of (9) by the saved candidate's Pμ(1/5) gives the certified necessary removed fractions

\[
\begin{array}{c|c}
a& P_{\nu_-}(1/5)/P_\mu(1/5)\text{ is at least}\\\hline
30&0.999999955929815692\ldots\\
241/8&0.999999953560827472\ldots
\end{array}
\]

In both cases more than 99.99999% of the current primary thermal weight at inverse temperature 1/5 must be removed. This is a statement about weighted mass, not the fraction of distinct levels or raw multiplicity. Moving an existing atom counts as removing its old contribution and adding a new one.

Replay with

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/infinite-primal-mechanism/check_tail_completion.py
```

## Consequence for iteration

The result does not prohibit all nested positive constructions. If an exact spectrum already exists, its finite energy truncations give such a sequence. It instead restricts what can be frozen: every frozen prefix must leave positive thermal residuals at coercive nodes, and these residuals must permit every remaining defect through (4) or its finite-tolerance version. An algorithm that fits old thermal equations exactly and then appends positive tail atoms has no correction budget. The two saved finite witnesses cannot seed such an iteration even approximately to arbitrarily small error while preserving their atoms.

No feasible ordering of atoms has been constructed here. A successful direct method must either produce prefixes with these extension properties from the outset or retain the freedom to reduce and move previously chosen atoms. The compactness theorem permits such revision and remains applicable.

## Review

An independent review agent checked (1)–(8), including the residual signs, the zero-tail case, the approximate thermal interval, and the separate-exponential constant in (3). The review found no mathematical flaw and supplied the sharper tolerance floor (8). A follow-up audit checked the signed-deletion estimate (9), the Jordan-part interpretation, exact rational CSV parsing, parity multiplicities, vacuum normalization, and Arb sign checks. The reviewer independently replayed both `certify()` calls without writing files and reproduced the saved hashes and interval strings exactly, including both strict removal-fraction bounds. No mathematical, normalization, or scope defect was found.
