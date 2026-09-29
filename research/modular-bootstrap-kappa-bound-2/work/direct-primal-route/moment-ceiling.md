# A quantitative ceiling for isolated-vacuum moment matching

Status: derived by the direct-primal-route/moment-order subagent on 2026-09-29; algebra checked by the parent subagent and independently reviewed by the direct-primal-route/review-primal-obstruction subagent. No mathematical defect was found; two scope and quantifier wording suggestions were incorporated.

The [finite derivative construction](../universal-obstruction/finite-jet-barrier.md) matches the entire finite jet of the nonvacuum sum to the isolated S transform of the vacuum. That is stronger than imposing only the crossing equations. The stronger matching problem necessarily becomes infeasible at derivative order proportional to a, even before integer multiplicity or integer spin is imposed. Thus its large-a fixed-order feasibility cannot be upgraded to all orders at a fixed a by controlling its quadrature constants better.

This result is specific to that stronger target. It does **not** obstruct the finite crossing hierarchy from the [compactness theorem](../../output/integer-compactness.md), and it is not an upper bound on \(\kappa_*\).

## Statement

Fix \(0<\kappa\le1\), write \(k=\sqrt\kappa\), and suppose

\[
a\ge a_0(\kappa):=
\frac{\log(10^4/\kappa^2)}{\pi\sqrt\kappa}.
\tag{1}
\]

Set

\[
N=\left\lceil\frac{4\pi a}{\sqrt\kappa}\right\rceil.
\tag{2}
\]

There is no positive measure supported on \([\kappa a,\infty)\) whose moments through degree \(2N-1\) equal those of the positive target measure

\[
d\mu_a(E)=e^{-2\pi E}h_a(E)\,dE,
\qquad
\int_0^\infty e^{-uE}h_a(E)\,dE
=Q_a(u):=\frac{2\pi}{u}e^{4\pi^2a/u}(1-e^{-4\pi^2/u})^2.
\tag{3}
\]

In particular, a nonvacuum primary sum with gap at least \(\kappa a\) cannot match the full jet of \(\mathsf S V_a\) through total order \(2N-1<(8\pi/\sqrt\kappa)a+1\). This follows already by restricting the independent-temperature variables to the diagonal \(u=v\); derivatives there give the E moments in (3). The conclusion permits arbitrary positive real multiplicities and arbitrary real spins, so both required integrality conditions only make the feasible set smaller.

There is an explicit quantifier consequence. If \(A_d\) is a threshold such that this stronger moment-matching problem is feasible for every real \(a\ge A_d\) at derivative order d, then, for all sufficiently large integers d,

\[
A_d>\frac{\sqrt\kappa}{8\pi}d.
\tag{3a}
\]

Indeed, take \(a=\sqrt\kappa d/(8\pi)\ge a_0(\kappa)\). Then \(N=\lceil d/2\rceil\) and \(2N-1\le d\), so the obstruction applies at that very a. Thus the threshold in the fixed-order construction must grow at least linearly; its dependence on the order cannot be removed by a better estimate.

## Positive target and majorant

The convolution density from the finite-jet construction has the explicit form

\[
h_a(E)=2\pi\bigl[
I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E})
\bigr].
\tag{4}
\]

For \(a\ge2\), the power series of \(I_0(4\pi\sqrt{aE})\) is a sum of nonnegative multiples of \(a^m\). Its backward second difference is nonnegative. Monotonicity also bounds the bracket above by its first term. The elementary bound \(I_0(x)\le e^x\), followed by \(4\sqrt{aE}\le4a+E\), gives

\[
0\le h_a(E)\le2\pi e^{4\pi\sqrt{aE}}
\le2\pi e^{4\pi a+\pi E}.
\tag{5}
\]

The threshold in (1) is larger than two, so these inequalities apply throughout the stated range. Formula (4) follows directly by expanding I₀ and integrating each nonnegative series term; alternatively it follows by Laplace inversion of the three exponentials in (3). No completion theorem is used.

## Explicit separating polynomial

Let \(L_j\) denote the ordinary Laguerre polynomial, normalized by

\[
\int_0^\infty e^{-x}L_j(x)L_\ell(x)\,dx=\delta_{j\ell}.
\]

Set

\[
\begin{aligned}
u_1&=\frac{4\pi}{k},&
t&=\frac{u_1-2\pi}{2},&
r&=1-\frac{k}{2},\\
f(E)&=e^{-tE},&
p(E)&=(1-r)\sum_{j=0}^{N-1}r^jL_j(\pi E),&
R(E)&=f(E)-p(E).
\end{aligned}
\tag{6}
\]

The generating identity

\[
\sum_{j\ge0}r^jL_j(x)
=\frac1{1-r}\exp\left(-\frac{rx}{1-r}\right)
\]

shows that R is exactly the tail of this convergent Laguerre series. Orthogonality gives

\[
\int_0^\infty e^{-\pi E}R(E)^2\,dE
=\frac{(1-r)^2r^{2N}}{\pi(1-r^2)}.
\tag{7}
\]

The recurrence

\[
xL_j(x)=(2j+1)L_j(x)-(j+1)L_{j+1}(x)-jL_{j-1}(x)
\]

also gives the exact weighted identity

\[
\int_0^\infty E e^{-\pi E}R(E)^2\,dE
=\frac{(1-r)^2r^{2N}}{\pi^2}
\left[\frac{2N}{1+r}+\frac1{(1+r)^2}\right].
\tag{8}
\]

All series used here converge in both weighted norms, since their coefficients decay geometrically and the recurrence has only linear growth.

## Error bound

Put \(b=\kappa a\), \(Q_1=Q_a(u_1)\), and

\[
J_R=\int(E+b)R(E)^2\,d\mu_a(E).
\]

Equations (5), (7), and (8) imply

\[
\frac{J_R}{Q_1}
\le K_\kappa e^{(4\pi-\pi k)a}r^{2N}
\left[
\frac{\kappa a}{\pi(1-r^2)}
+\frac1{\pi^2}\left(\frac{2N}{1+r}+\frac1{(1+r)^2}\right)
\right],
\quad
K_\kappa=\frac{\pi k}{(1-e^{-\pi k})^2}.
\tag{9}
\]

The constants can be bounded explicitly, without an asymptotic argument. Since \(-\log r\ge k/2\) and \(N\ge4\pi a/k\),

\[
e^{(4\pi-\pi k)a}r^{2N}\le e^{-\pi ka}.
\]

For \(a\ge1\), \(N\le4\pi a/k+1\), and \(0<k\le1\), the square bracket in (9) is at most \(aL_\kappa\), where

\[
L_\kappa=\frac{4k}{3\pi}+\frac8{\pi k}+\frac3{\pi^2}<\frac4k.
\]

Concavity gives \(1-e^{-\pi k}\ge k(1-e^{-\pi})>k/2\), so \(K_\kappa<16/k\). Consequently

\[
\frac{J_R}{Q_1}
<\frac{64a}{\kappa}e^{-\pi ka}
\le\frac{64}{10^4}\kappa a
<\frac{b}{96}.
\tag{10}
\]

## Negative expectation

The normalized target tilted by \(f^2\) has mean

\[
m_1=-\frac{Q_a'(u_1)}{Q_a(u_1)}
=\frac{\kappa a}{4}
+\frac{k}{4\pi}
+\frac{\kappa}{2(e^{\pi k}-1)}.
\tag{11}
\]

The last two terms are at most \(3k/(4\pi)\). Since (1) implies \(a\ge3/(\pi k)\), this gives \(m_1\le b/2\). Therefore

\[
I_f:=\int(E-b)f^2\,d\mu_a\le-\frac{bQ_1}{2},
\qquad
J_f:=\int(E+b)f^2\,d\mu_a\le\frac{3bQ_1}{2}.
\]

Using \(p=f-R\), \(|E-b|\le E+b\), and Cauchy–Schwarz,

\[
\begin{aligned}
\int(E-b)p(E)^2\,d\mu_a
&\le I_f+2\sqrt{J_fJ_R}+J_R\\
&<\left(-\frac12+\frac14+\frac1{96}\right)bQ_1
=-\frac{23}{96}bQ_1<0.
\end{aligned}
\tag{12}
\]

But \((E-b)p(E)^2\) is nonnegative on \([b,\infty)\) and has degree \(2N-1\). Equality of moments through that degree would force a positive measure supported there to give the same strictly negative expectation, a contradiction. This proves the statement.

## Research implication

The finite-jet theorem remains valid for every fixed order and sufficiently large a. Equation (12) explains quantitatively why the stronger isolated-vacuum full-jet matching construction cannot hold uniformly in the order at fixed a: the isolated S-vacuum target has a real positive low-energy component, and a polynomial of degree proportional to a resolves it.

A genuine direct construction must match the anti-invariant crossing combinations while allowing its invariant part to change. Requiring all derivatives of the primary sum to equal those of the isolated S-vacuum is an incompatible surrogate for the required hierarchy. The obstruction supplies an explicit polynomial witness, so the failure is structural rather than an unknown quadrature condition number. It leaves the all-real-a problem and endpoint attainability unresolved.
