# Vacuum seed and the purity-edge reserve

## Result

A positive real modular seed with the requested extensive gap and a usable density reserve is not supplied by the upstream initialization alone. That initialization controls a generally signed continuum, and its pointwise positivity estimate explicitly excludes a neighborhood of the purity edge. The ordinary-density and reference-density conventions also differ by a singular factor there.

There are rigorous restrictions on any proposed positive seed, independently of that construction. A fixed exact modular seed has a quantitative Cardy upper bound on every positive reserve and cannot support persistent unit-width reserves growing as \(e^{\theta H}\), \(\theta>0\). At the critical lightcone Cardy rate, a spin-uniform reserve cannot remain bounded below by a positive constant as the shifted chiral energy tends to zero. Its ordinary-density coefficient is bounded above by a function vanishing as \(4\pi^2\sqrt x\). In the upstream reference measure, the corresponding coefficient must vanish as \(8\pi^2x\). A larger exponential rate, or the critical rate with an overly large power of spin, is impossible even on a fixed strip away from the edge.

This does not exclude a weaker subcritical reserve. Moreover, the actual upstream density estimates give a useful conditional reserve on shifted shells \(E\ge H+1\), \(|J|\le H\), where every affected spin stays away from its purity threshold. This local reserve is available in the signed initialization under its stated inputs; it is not a proof that the whole seed is positive. The distinction matters for a new scheme requiring a positive measure at every stage.

## Density convention

Write \(E=\widehat E\). For positive spin \(J\), use

\[
x={E-J\over2},\qquad y={E+J\over2}=J+x.
\tag{1}
\]

Here \(x\) is the small shifted chiral weight, and purity means \(x\ge0\). Interchanging chiralities handles the other sign of spin. Let \(r_J(E)\) denote the density of an absolutely continuous part of the positive primary measure with respect to \(dE\); additional positive atomic or singular parts are allowed.

The upstream convention is instead

\[
d\omega_J(E)={dE\over\sqrt{E^2-J^2}},
\qquad
d\mu_J(E)=\rho_J(E)d\omega_J(E),
\qquad
r_J(E)={\rho_J(E)\over\sqrt{E^2-J^2}}.
\tag{2}
\]

At \(E=J+2x\), the conversion factor is

\[
\sqrt{E^2-J^2}=2\sqrt{x(J+x)}.
\tag{3}
\]

A lower bound for \(\rho_J\) therefore cannot be used as the same lower bound for \(r_J\), or conversely. See the exact definition in [the local repair source](../../input/upstream/paper/sections/03-local-repair.tex), equation `repair-reference-measure`.

## Total reserve ceiling

For any exact positive real modular seed at fixed \(a>0\), set

\[
P(t)=\int e^{-2\pi tE}\,d\mu,
\qquad
V(t)=e^{2\pi at}(1-e^{-2\pi t})^2,
\qquad
N(L)=\mu\{E\le L\}.
\tag{3a}
\]

Imaginary-axis modularity is

\[
V(t)+P(t)=t^{-1}\bigl(V(1/t)+P(1/t)\bigr).
\tag{3b}
\]

For \(0<t\le1\), positivity and \(E\ge0\) give \(P(1/t)\le P(1)\). Dropping the subtracted positive vacuum then yields

\[
P(t)\le{1+P(1)\over t}\,e^{2\pi a/t}.
\tag{3c}
\]

Since \(N(L)\le e^{2\pi tL}P(t)\), the choice \(t=\sqrt{a/L}\), valid for \(L\ge a\), proves the explicit bound

\[
\boxed{N(L)\le(1+P(1))\sqrt{L\over a}\,e^{4\pi\sqrt{aL}}.}
\tag{3d}
\]

For example, if every spin \(|J|\le H\) has ordinary density at least \(A_H\) throughout the unit-width shell \([H+1,H+2]\), then

\[
\boxed{A_H\le
{1+P(1)\over2\lfloor H\rfloor+1}
\sqrt{H+2\over a}\,e^{4\pi\sqrt{a(H+2)}}
\qquad(H+2\ge a).}
\tag{3e}
\]

This follows by adding the mass of the disjoint spin rows, each of which contributes at least \(A_H\). With only one reserved spin, omit the denominator. Thus even one unit-width reserve of size \(e^{\theta H}\), \(\theta>0\), at arbitrarily large \(H\) is incompatible with a single exact positive modular seed at fixed \(a\). The fixed constant \(P(1)\) cannot absorb an exponential linear in \(H\).

A family of finite approximate stages with only one hotter thermal cap can temporarily admit such reserves, as discussed in [the observation schedule](../prefix-extension/schedule.md). It does not follow that a fixed exact modular seed can carry them persistently. Bound (3e) also quantifies the allowed square-root exponential scale, beyond what all-temperature convergence alone would say.

## Lightcone identity for positive real measures

Fix \(a>0\). Suppose a positive real primary measure has integer spins, pure support, all-temperature thermal convergence, the fixed unique vacuum, and full modularity. Thermal convergence implies local finiteness of this positive measure on every bounded-energy set. Neither integer weights nor a discrete spectrum is assumed in this section. Then the positive-measure lightcone limit is

\[
\sqrt t\,e^{-\pi a/t}
\int_{x\in I}e^{-2\pi ty}\,d\mu(x,y)
\longrightarrow\int_I\varrho_a(x)\,dx
\tag{4}
\]

for every bounded interval \(I\subset[0,\infty)\), where

\[
\varrho_a(x)={\sqrt2\over\sqrt x}
\left[\cosh(2\pi\sqrt{2ax})
-\cosh(2\pi\sqrt{2(a-2)x})\right].
\tag{5}
\]

For \(0<a<2\), the second cosh denotes its cosine continuation. In particular,

\[
\varrho_a(x)=8\sqrt2\,\pi^2\sqrt x+O_a(x^{3/2})
\quad(x\downarrow0).
\tag{6}
\]

This is the [existing chiral limit](../chiral-spectrum/REPORT.md), with the two chiralities interchanged in the notation. Its proof extends to positive real measures without an integrality premise. To check the extension, all-temperature convergence and purity give normal convergence of the double Laplace integral at independent positive chiral temperatures \(p,t\). The physical S identity extends to those variables by the same holomorphic identity argument. The dual nonvacuum integral obeys

\[
P(1/p,1/t)\le P(1/p,1)\quad(0<t\le1),
\]

so the vacuum dominates and gives

\[
\sqrt t\,e^{-\pi a/t}P(p,t)
\longrightarrow
p^{-1/2}\left(e^{\pi a/p}-e^{\pi(a-2)/p}\right).
\tag{7}
\]

The right side is the positive Laplace transform of (5). Apply the exponential tilt \(e^{-2\pi p_0x}\), push forward by \(e^{-2\pi x}\), and approximate continuous functions on \([0,1]\) by polynomials, exactly as in the chiral proof. This proves weak convergence of the finite tilted measures and then (4). These steps use positivity and convergent integrals, not a state-counting interpretation. The limiting density has no atoms at interval endpoints, including zero.

## Necessary reserve envelope

Set

\[
C_a=2\pi\sqrt{2a}.
\tag{8}
\]

**Proposition.** Assume the positive modular measure above has an absolutely continuous component satisfying, for every sufficiently large positive integer \(J\),

\[
r_J(J+2x)\ge A(x)J^{-p}e^{C\sqrt J}
\tag{9}
\]

for almost every \(x\) in a fixed bounded interval \(I\) of positive length. Here \(A\ge0\) is integrable with \(\int_I A>0\), \(p\) is fixed, and the lower threshold in \(J\) is uniform over \(I\).

* If \(C>C_a\), this lower bound is impossible, for every fixed \(p\).
* If \(C=C_a\) and \(p<1/2\), it is also impossible.
* If \(C=C_a\) and \(p=1/2\), then

    \[
    2\sqrt2\int_I A(x)\,dx\le\int_I\varrho_a(x)\,dx.
    \tag{10}
    \]

If (9) holds on a bounded domain in \(x\), the same inequality applies to every subinterval. Hence, at the critical rate and power,

\[
\boxed{A(x)\le{\varrho_a(x)\over2\sqrt2}
=4\pi^2\sqrt x+O_a(x^{3/2})
\quad\text{for almost every }x.}
\tag{11}
\]

The pointwise inequality concerns the hypothesized lower envelope \(A\), not a pointwise asymptotic theorem for every actual density \(r_J\).

**Proof.** The elementary saddle estimate, for fixed \(C>0\), \(p\in\mathbb R\), and any fixed integer \(J_0\ge1\), is

\[
\sum_{J\ge J_0}J^{-p}e^{C\sqrt J-2\pi tJ}
\sim\sqrt2\left({C\over4\pi}\right)^{1-2p}
t^{2p-3/2}e^{C^2/(8\pi t)}
\quad(t\downarrow0).
\tag{12}
\]

For completeness, its integral approximation follows on putting \(u=\sqrt J\):

\[
\int_{J_0}^\infty J^{-p}e^{C\sqrt J-2\pi tJ}\,dJ
=2e^{C^2/(8\pi t)}
\int_{\sqrt{J_0}}^\infty
u^{1-2p}e^{-2\pi t(u-C/(4\pi t))^2}\,du.
\tag{13}
\]

The center is \(u_*=C/(4\pi t)\), the width is of order \(t^{-1/2}\), and the relative width tends to zero. Replacing the power by \(u_*^{1-2p}\) in a growing Gaussian window and controlling its complement gives the displayed leading term. The sum has the same asymptotic: outside a fixed bounded interval its summand is unimodal, and the sum-integral discrepancy is bounded by a constant times its maximum plus a bounded initial contribution. Its maximum is \(O(t^{2p}e^{C^2/(8\pi t)})\), smaller than the integral by \(O(t^{3/2})\). Removing finitely many initial spins does not affect the result.

At spin \(J\), the change of variables \(E=J+2x\) gives \(dE=2dx\). Positivity and (9) therefore imply

\[
\int_{x\in I}e^{-2\pi ty}\,d\mu
\ge2\int_I A(x)e^{-2\pi tx}\,dx
\sum_{J\ge J_0}J^{-p}e^{C\sqrt J-2\pi tJ}.
\tag{14}
\]

Multiply by \(\sqrt t e^{-\pi a/t}\) and use (4), (12), and boundedness of \(I\). If \(C>C_a\), the lower bound diverges exponentially. At \(C=C_a\), it is proportional to \(t^{2p-1}\), and so diverges if \(p<1/2\). Both contradict the finite limit in (4). For \(p=1/2\), the sum's normalized limit is exactly \(\sqrt2\), giving (10). Applying (10) to each subinterval and using Lebesgue differentiation proves (11). ∎

In particular, no constant \(A_0>0\) can satisfy

\[
r_J(J+2x)\ge A_0J^{-1/2}e^{C_a\sqrt J}
\tag{15}
\]

uniformly for \(0<x<\epsilon_0\) and all sufficiently large \(J\). Applying (10) to \((0,\epsilon)\) would require

\[
A_0\le{8\pi^2\over3}\sqrt\epsilon+O_a(\epsilon^{3/2})
\quad\text{for every }0<\epsilon<\epsilon_0.
\tag{16}
\]

This forces \(A_0=0\). If a shell proposal has an ordinary-density lower bound \(A_0e^{C_a\sqrt H}\) with no \(H^{-1/2}\) factor, and covers fixed-width near-edge strips with \(J=H\to\infty\), the second case of the proposition already excludes it away from the edge.

## Reference-density version

Suppose the proposed lower reserve is expressed in the upstream reference convention as

\[
\rho_J(J+2x)\ge A_\omega(x)e^{C_a\sqrt J}.
\tag{17}
\]

On any fixed bounded interval away from \(x=0\), conversion by (3), followed by (11), gives

\[
\boxed{A_\omega(x)\le
{\sqrt x\over\sqrt2}\varrho_a(x)
=D_a(2x)=8\pi^2x+O_a(x^2),}
\tag{18}
\]

where

\[
D_a(z)=\cosh(2\pi\sqrt{az})
-\cosh(2\pi\sqrt{(a-2)z}).
\tag{19}
\]

To justify the harmless \(J+x\) factor, for every fixed \(\delta>0\) and every bounded interval the ordinary density is eventually at least \((1-\delta)A_\omega(x)J^{-1/2}e^{C_a\sqrt J}/(2\sqrt x)\). Apply (11), then let \(\delta\downarrow0\). Intervals bounded away from zero exhaust \((0,\epsilon_0)\). Thus a constant positive critical reserve fails in this convention as well, with a linear rather than square-root edge factor.

The envelope is sharp at the level of the positive reference density. The actual \(m=1\) S-vacuum reference in [the global-consistency source](../../input/upstream/paper/sections/05-global-consistency.tex) is

\[
\rho^{(1)}_{a,J}(E)=2D_a(E+J)D_a(E-J).
\tag{20}
\]

For every fixed \(x>0\), direct expansion as \(J\to\infty\) gives

\[
\begin{aligned}
\rho^{(1)}_{a,J}(J+2x)&\sim D_a(2x)e^{C_a\sqrt J},\\
r^{(1)}_{a,J}(J+2x)&\sim
{\varrho_a(x)\over2\sqrt2}J^{-1/2}e^{C_a\sqrt J}.
\end{aligned}
\tag{21}
\]

This checks both constants and the density conversion against the supplied vacuum reference. The reference alone is not the complete modular measure; matching its leading behavior does not produce a positive modular seed.

## Upstream seed audit

The [setup source](../../input/upstream/paper/sections/02-setup.tex), equation `mwk-spectrum`, explicitly separates the vacuum, the negative scalar threshold atom of weight \(-6\), and the signed MWK continuum. Cancelling that atom alone does not establish continuum positivity. Its initialized modular function is

\[
F_0=F_b^{\mathrm{clear}}+\operatorname{Repair}_b[\nu_{\mathrm{first}}],
\tag{22}
\]

with the required gap pin and no other support below \(b=\kappa a\). The [construction source](../../input/upstream/paper/sections/04-construction.tex), under “Data for the recursion,” says that the continuous anchor and repair contributions can have either sign. Its integer moment step requires positivity only on a movable endpoint interval, and explicitly allows sign changes elsewhere in the cell.

The inherited pointwise invariant in [global consistency](../../input/upstream/paper/sections/05-global-consistency.tex) is

\[
|\rho_{0,J}(E)-\rho^{(1)}_{a,J}(E)|
\le\tfrac12 e^{7\sqrt{aE}}
\qquad(E\ge T,\ E>|J|).
\tag{23}
\]

It is a reference-density estimate, not an ordinary-density estimate. The same source explicitly notes that the reference's zero at the spin threshold prevents a pointwise positivity argument throughout every cell. Its solution is positivity of polynomial moments of a signed cell. This does not supply the everywhere-positive measure premise of a density-dominated correction scheme.

The current unit's [input assessment](../../input/reference-assessment.md) retains P1–P4 for the quantitative upstream construction. In particular, the canonical spectral identity, the shaped inverse, and its all-spin exterior estimate are not silently promoted to newly proved inputs here. Even if those inputs are all granted, the displayed initialization and invariant do not alone imply a globally positive continuous seed. The eventual integer spectrum also has no continuous density reserve merely by virtue of being positive.

## A usable shifted shell

The same estimates do give a concrete positive reserve away from the edge, conditional only on the inherited initialization estimates just stated. For \(a\ge100\), [the global-estimate source](../../input/upstream/paper/appendices/D-global-estimates.tex), equation `global-leading-bounds`, gives

\[
\rho^{(1)}_{a,J}(E)\ge c_*(E^2-J^2)e^{8\sqrt{aE}},
\qquad c_*={2\pi^4\over625}.
\tag{24}
\]

Combining (23) and (24), whenever

\[
E\ge T,\qquad
E^2-J^2\ge c_*^{-1}e^{-\sqrt{aE}},
\tag{25}
\]

one obtains the ordinary-density lower bound

\[
\boxed{r_{0,J}(E)\ge{c_*\over2}
\sqrt{E^2-J^2}\,e^{8\sqrt{aE}}>0.}
\tag{26}
\]

Indeed, (25) makes the reference at least \(e^{7\sqrt{aE}}\), so subtracting the error in (23) removes at most half of it; then divide by the factor in (2).

A simple sufficient clearance from the purity edge is

\[
E-|J|\ge{1\over c_*E}e^{-\sqrt{aE}}.
\tag{27}
\]

In particular, for sufficiently large \(H\), the whole shifted shell

\[
H+1\le E\le H+1+W,\qquad |J|\le H,
\tag{28}
\]

for any \(W>0\), satisfies (25) once \(E\ge T\). Since \(E^2-J^2\ge E\), a uniform ordinary reserve on this shell is

\[
r_{0,J}(E)\ge {c_*\over2}\sqrt E\,e^{8\sqrt{aE}}.
\tag{29}
\]

This identifies a precise improvement to a reserve placement that touched \(E=|J|\): moving a shell one unit above all affected spins avoids the edge degeneracy. The exponent \(8\sqrt a\) is strictly below \(C_a=2\pi\sqrt{2a}\), so this lower bound is consistent with the lightcone restriction. Neither (26) nor (29) removes possible negative density elsewhere, or proves that corrections preserve these bounds at later stages. The source's sufficient \(\kappa\) range and its large-real-\(a\) threshold must remain attached to (23); no numerical enlargement of that range follows here.

## What cannot be added independently

A positive reserve cannot simply be supplied as a separate modular-invariant addition supported above the positive gap. This remains true for continuous real measures. If such a nonzero measure \(\nu\ge0\) were supported on \(E\ge b>0\), with convergent thermal transform \(P_\nu\), its vacuum-free modularity would give

\[
P_\nu(t)=t^{-1}P_\nu(1/t).
\tag{30}
\]

For fixed \(t_0>0\), positivity and the gap imply

\[
P_\nu(1/t)\le P_\nu(t_0)e^{-2\pi b(1/t-t_0)}
\quad(1/t\ge t_0).
\]

Thus (30) forces \(P_\nu(t)\to0\) as \(t\downarrow0\), whereas positivity gives \(P_\nu(t)\ge P_\nu(t_0)>0\) for \(t<t_0\). This is impossible. It is the positive-addition obstruction from [the theta analysis](../new-construction/theta-obstruction.md), now without any discreteness requirement because the gap is explicitly positive. A reserve must be part of the vacuum completion or a signed redistribution whose total stays positive.

## Consequence

The inherited-jet route can use (29) as a local conditional density resource on a shifted shell, but the upstream initialization cannot be cited as an already-positive modular seed on the whole pure domain. A proposed replacement seed must address its signed remainder globally, supply the actual common thermal cap, and retain positivity under subsequent corrections.

The unconditional restriction is narrower and precise: critical all-spin Cardy reserves require the chiral edge factors in (11) or (18). Subcritical growth \(C<C_a\), a weaker spin power \(p>1/2\) at the critical rate, reserves away from the edge, and support-dependent reserves are not excluded by the lightcone argument. Density domination is sufficient for some correction estimates; it is not a necessary condition for target-spectrum existence or for an integerization method.

## Review

The route's lead reviewer checked the full manuscript and the fixed source references on 2026-09-29. This review covered the Cardy counting bound, the positive-real extension of the chiral limit, the saddle asymptotic and spin powers, the factor from \(dE=2dx\), both critical reserve envelopes, the density-convention conversion, and the shifted-shell estimate. A separate reviewer independently checked the saddle constant and the \(2\sqrt2\) factor, and confirmed that the chiral argument does not require integer weights. The thermal-to-local-finiteness implication was made explicit. No mathematical issue remained in these reviews; a further review of the surrounding batch may add checks.

The source audit used the fixed local upstream files and the unit's existing positive lightcone proof. No claim of an unconditionally constructed positive continuous seed or all-stage inherited-jet feasibility is made.
