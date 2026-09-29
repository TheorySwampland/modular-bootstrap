# Feasible depth for the diagonal moment surrogate

Status: derived by the moment-order subagent and independently reviewed by `/root/direct_primal_route/moment_order/check_laguerre_obstruction` on 2026-09-29. The parent direct-primal-route subagent separately checked the Gaussian representation, polynomial-degree estimate, and quadrature implication.

This is an optional companion to the [moment ceiling](moment-ceiling.md). It proves finite feasibility for the diagonal positive-real-weight moment surrogate. It does not impose mixed two-variable moments, integer spin, integer multiplicity, exact first gap, or crossing.

## Gaussian representation

Set \(u=2\pi\). The isolated S-vacuum transform has the exact representation

\[
Q_a(v)=2\pi u^4v^{-3}
\int_0^1\!\int_0^1
\exp\left(\frac{u^2(a-s-t)}{v}\right)ds\,dt.
\tag{1}
\]

This follows by writing each factor \(1-e^{-u^2/v}\) as \((u^2/v)\int_0^1e^{-u^2s/v}ds\).

For \(a>2\), the normalized positive measure \(d\mu_a(E)/Q_a(u)\) is therefore a positive mixture of the laws

\[
E=|v_b+Z|^2,
\qquad |v_b|^2=b=a-s-t\ge a-2,
\qquad Z\in\mathbb R^6,
\qquad Z_j\sim\mathcal N(0,1/(4\pi)).
\tag{2}
\]

The normalized mixture weight on \((s,t)\in[0,1]^2\) is proportional to \(e^{2\pi(a-s-t)}ds\,dt\). Indeed, the Laplace transform of (2), in the convention appropriate to tilting from v=u, is

\[
\mathbb E e^{-(v-u)E}
=\left(\frac uv\right)^3
\exp\left[u^2b\left(\frac1v-\frac1u\right)\right].
\]

Integrating this formula against the stated normalized weights gives \(Q_a(v)/Q_a(u)\).

## Polynomial localization bound

For a polynomial g in the Gaussian variables of total degree at most d, the Hermite creation and annihilation formulas give

\[
\|Z_1g\|_2
\le\frac{\sqrt d+\sqrt{d+1}}{2\sqrt\pi}\|g\|_2.
\tag{3}
\]

For completeness, multiplication by \(Z_1\) is the sum of the lowering and raising operators, each multiplied by the standard deviation \(1/(2\sqrt\pi)\). On total Hermite degree at most d, their operator norms are at most \(\sqrt d\) and \(\sqrt{d+1}\), respectively. The triangle inequality proves (3).

Let p have degree at most m in E. Then \(g(Z)=p(|v_b+Z|^2)\) has degree at most \(2m\). Rotate \(v_b=\sqrt b\,e_1\); the Gaussian law is invariant under this rotation. Since \(E\ge(\sqrt b+Z_1)^2\), the reverse triangle inequality yields

\[
\frac{\mathbb E[Ep(E)^2]}{\mathbb E[p(E)^2]}
\ge\left[\sqrt b-
\frac{\sqrt{2m}+\sqrt{2m+1}}{2\sqrt\pi}\right]_+^2.
\]

Every component in (2) has \(b\ge a-2\). Integrating the unnormalized inequalities over the positive mixture therefore proves

\[
\boxed{
\frac{\int Ep(E)^2d\mu_a}{\int p(E)^2d\mu_a}
\ge L_m(a):=
\left[\sqrt{a-2}-
\frac{\sqrt{2m}+\sqrt{2m+1}}{2\sqrt\pi}\right]_+^2.
}
\tag{4}
\]

In particular, no separator \((E-\kappa a)p(E)^2\) of this degree can have negative target expectation when \(L_m(a)\ge\kappa a\).

## Positive quadrature

The \((m+1)\)-node Gaussian quadrature for \(\mu_a\) matches all moments through degree \(2m+1\) and has positive weights. Its nodes are the eigenvalues of multiplication by E compressed to the polynomial space of degree at most m, with the \(L^2(\mu_a)\) inner product. Its least node is consequently the minimum of the Rayleigh quotient on the left of (4).

Thus if \(L_m(a)>\kappa a\), this quadrature is a finite positive measure supported strictly above \(\kappa a\) that matches those diagonal target moments exactly. Gaussian quadrature applies here because \(\mu_a\) is positive with infinite support and all moments finite; the resulting finite Jacobi matrix has simple real eigenvalues and positive spectral weights.

For fixed \(0<\kappa<1\), take \(m/a\to c\). Then

\[
\frac{L_m(a)}a\longrightarrow
\left[1-\sqrt{\frac{2c}{\pi}}\right]_+^2.
\]

Every

\[
c<\frac\pi2(1-\sqrt\kappa)^2
\tag{5}
\]

therefore gives feasible positive diagonal moment matching for all sufficiently large real a. Combined with the explicit upper ceilings, the moment depth of this restricted surrogate is of order a for every fixed \(0<\kappa<1\). The lower coefficient (5) and the [near-one upper coefficient](near-one-ceiling.md) both scale as \((1-\kappa)^2\) near one. The limits here are first \(a\to\infty\) at fixed κ, then \(\kappa\uparrow1\); no uniform joint limit is asserted.

The quadrature has real positive masses and its nodes lie strictly above the requested gap. It supplies no exact atom at \(E=\kappa a\), no integer primary multiplicities, and no spin data. This result describes the surrogate's finite-dimensional behavior; it is not progress toward solving every stage of full modular crossing at fixed a.
