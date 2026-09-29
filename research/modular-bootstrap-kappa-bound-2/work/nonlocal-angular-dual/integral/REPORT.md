# Signed noncompact temperature integral

Date: 2026-09-29. This note studies genuinely continuous signed temperature averages of the exact parity functional, using the full spectrum and quantifiers in [the problem](../../../input/problem.md). The diagonal theorem below applies to arbitrary measurable weights with a fixed eventual sign; it is not a finite polynomial or finite temperature theorem. It gives no new universal bound on κ.

## Diagonal transform

Write \(A=(c-1)/24>0\), \(\rho=\pi^2\), \(E=x+y\), and \(J=x-y\in\mathbb Z\). The admissible primary domain is \(E\ge|J|\), with an optional finite gap \(E\ge G\). Let \(\mathcal A_2(u,v;x,y)\) be the complete kernel in [the parity calculation](../../angular-obstruction/parity/REPORT.md), after all transformed primary sums have been moved to the same side of crossing. The differential filter \(D^2-1\), \(D=\partial_u-\partial_v\), acts before setting \(u=v=t\).

For a real measurable weight \(w\), assume

\[
\int_0^\infty |w(t)|e^{\alpha t+\beta/t}\,dt<\infty
\quad\text{for some}\quad \alpha>8A,\quad\beta>8\rho A.
\tag{1}
\]

This convenient sufficient condition is deliberately stronger than mere convergence of the vacuum. It ensures absolute swapping for every individual \(Z\in\mathcal U_c\), including the complete differentiated primary sums. Define

\[
\begin{aligned}
\Phi(E)&=\int_0^\infty w(t)e^{-tE}\,dt,\\
L(E)&=\pi\int_0^\infty \frac{w(t)}t e^{-\rho E/t}\,dt,\\
Q_J(E)&=\pi\int_0^\infty\frac{w(t)}t e^{-\rho E/t}
\left[\frac{\rho^2J^2}{t^4}+\frac1{t^2}-\frac{2\rho E}{t^3}-1\right]dt.
\end{aligned}
\tag{2}
\]

The exact integrated primary coefficient is

\[
\boxed{F(E,J)=(J^2-1)\mathbf1_{J\text{ odd}}\Phi(E)
-Q_{4J}(4E)+\frac{(-1)^J}{2}Q_J(E).}
\tag{3}
\]

In particular,

\[
F(E,0)=\frac12Q_0(E)-Q_0(4E),\qquad
F(E,1)=-\frac12Q_1(E)-Q_4(4E).
\tag{4}
\]

These are equalities at a common continuous energy variable \(E\); each spin sector is allowed once \(E\ge|J|\). The same \(L\) determines every crossed quantity:

\[
\boxed{Q_J(E)=\rho^{-2}\big[J^2L^{(4)}(E)+L''(E)+2E L'''(E)\big]-L(E).}
\tag{5}
\]

Thus (3) is an exact one-variable transform formulation of the signed diagonal design problem. The functions \(\Phi\) and \(L\) come from the same weight and cannot be chosen independently.

For any signed weight satisfying (1), scalar positivity above \(G\) forces the stronger necessary condition

\[
Q_0(E)\ge2Q_0(4E)\ge0\qquad(E\ge\max(G,0)).
\tag{5a}
\]

Indeed, iterate the first inequality and use the rapid decay proved below to obtain \(Q_0(E)\ge\lim_{n\to\infty}2^nQ_0(4^nE)=0\) for \(E>0\). Continuity covers an included endpoint at zero. Combining spin-one positivity with (5) then requires

\[
L^{(4)}(E)+32L^{(4)}(4E)
\le-\rho^2[Q_0(E)+2Q_0(4E)]\le0
\qquad(E\ge\max(G,1)).
\tag{5b}
\]

These are necessary inequalities for the oscillatory signed weights not covered by the theorem below; they retain the relation between the scalar and spin-one sectors.

The complete vacuum value is also explicit. By applying the same coefficient to the four signed vacuum terms,

\[
\boxed{K_w=-F(-2A,0)+2F(1-2A,1)-F(2-2A,0).}
\tag{6}
\]

The physical part of (3) vanishes at all four terms in (6), because their spins are zero or \(\pm1\). Formula (1) permits all the negative arguments occurring in (6), including the ordinary-S argument \(-8A\). Consequently

\[
\sum_\alpha d_\alpha F(E_\alpha,J_\alpha)=K_w
\tag{7}
\]

is a convergent identity on the stated class. A useful dual certificate would require \(K_w<0\) and \(F(E,J)\ge0\) on every integer-spin primary above the proposed gap.

### Swapping

For any fixed admissible spectrum, diagonal ordinary-S crossing and positivity give

\[
P(t,t)\le C_Z t^{-1}e^{8\rho A/t}\quad(0<t\le1),
\qquad P(t,t)\le P(1,1)\quad(t\ge1).
\]

Here the first estimate follows by bounding the transformed nonvacuum sum at \(4\rho/t\ge1\) and the complete transformed vacuum by \(e^{8\rho A/t}\). For \(0<\epsilon<1\), any fixed energy moment can be absorbed by replacing a temperature \(z\) with \((1-\epsilon)z\), at a polynomial cost in \(z^{-1}\). In the direct part this costs an exponential no larger than \(e^{8\rho A/((1-\epsilon)t)}\). The slow crossed part costs no more than \(e^{8At/(1-\epsilon)}\); the ordinary-S part is smaller on this scale. Choose \(\epsilon\) so that both exponent coefficients are strictly below \(\beta\) and \(\alpha\) in (1). The remaining polynomial factors are absorbed by that strict margin. This proves absolute integrability of the spectral sum of the absolute complete kernel, and justifies (2)–(7) by Tonelli and Fubini. No uniform bound in \(Z\) is needed to apply the same functional to each spectrum.

## Eventual-sign obstruction

**Theorem.** Assume (1), unbounded essential support of \(w\), and an eventual nonzero sign: for some \(R_0>0\) and \(\sigma\in\{+1,-1\}\), \(\sigma w(t)\ge0\) almost everywhere for \(t\ge R_0\), and \(\int_R^\infty |w(t)|dt>0\) for every \(R\). Then the coefficient (3) is negative at admissible strict-purity points above every finite gap.

If \(\sigma=-1\), \(F(E,1)<0\) for every sufficiently large \(E\). If \(\sigma=+1\), there are arbitrarily large scalar energies with \(F(E,0)<0\). The scalar assertion is not strengthened to eventual negativity.

**Proof.** First establish two properties for every fixed real \(J\):

\[
\operatorname{sign}Q_J(E)=-\sigma\quad\text{eventually},
\qquad Q_J(E)=O_N(E^{-N})\quad\text{for every }N>0.
\tag{8}
\]

For the sign, choose \(R>R_0\) sufficiently large that \(\rho^2J^2/R^4+R^{-2}<1/2\). The bracket in (2) is then strictly below \(-1/2\) throughout \(t\ge R\), for every \(E\ge0\). On \((0,R)\), the absolute integral is bounded by \(C(1+E)e^{-\rho E/R}\), because (1) gives all positive and negative moments of \(|w|\). By unbounded essential support, choose \(S>R\) and a finite \(T>S\) with positive weight mass on \([S,T]\). This part of the integral has sign \(-\sigma\) and magnitude at least \(c e^{-\rho E/S}\). It dominates the bounded-temperature contribution. The rest of the tail has the same sign, proving the first claim in (8).

For the second claim, apply \(e^{-z}\le C_N z^{-N}\) to each term of (2), using one additional power for the term carrying \(E\). The resulting bounds involve only moments of \(|w|\), all finite by (1). This gives the stated decay for every fixed \(J\).

If \(\sigma=-1\), both \(Q_1(E)\) and \(Q_4(4E)\) are eventually positive, so the spin-one formula in (4) is strictly negative.

If \(\sigma=+1\), write \(a(E)=-Q_0(E)>0\) for sufficiently large \(E\). Suppose, contrary to the assertion, that the scalar coefficient were nonnegative above some finite energy. Equation (4) would give

\[
a(4E)\ge\frac12a(E)
\]

for all sufficiently large \(E\). Fix such an \(E_0\). Iteration yields \(a(4^nE_0)\ge2^{-n}a(E_0)\), contradicting even the \(O(E^{-1})\) case of (8). Thus scalar negativity recurs above every finite energy. Taking \(x=(E+J)/2\), \(y=(E-J)/2\) makes every sufficiently large test point strictly pure. ∎

The theorem permits the weight, its sign-change location, and its endpoint decay rates to depend on a fixed central charge or gap. It applies separately after those parameters are chosen. An eventual-sign diagonal average therefore cannot repair the finite-mixture obstruction. A diagonal signed candidate outside this theorem must have genuine positive and negative weight arbitrarily far out in temperature, or use a weaker convergence regime requiring a separate swapping argument. The theorem does not exclude rapidly oscillating signed tails, non-diagonal temperature support, or additional crossing identities.

## Two-variable integration by parts

The following exact formulation records what a broader signed-density search must solve. Let \(W(u,v)\) be a real density with enough endpoint decay to justify the displayed integrals; for example,

\[
\iint |W(u,v)|e^{\alpha(u+v)+\beta(u^{-1}+v^{-1})}\,du\,dv<\infty,
\qquad\alpha>8A,\quad\beta>8\rho A
\tag{9}
\]

is sufficient, with strict margins absorbing all fixed derivatives. Let \(\mathscr L W(x,y)=\iint W(u,v)e^{-ux-vy}\,du\,dv\). The crossed density operators are

\[
\begin{aligned}
(CW)(u,v)&=\pi^3(uv)^{-3/2}W(\rho/u,\rho/v),\\
(SW)(u,v)&=8\pi^3(uv)^{-3/2}W(4\rho/u,4\rho/v).
\end{aligned}
\tag{10}
\]

Both satisfy \(C^2=S^2=I\). A change of variables in each crossed term gives the integrated unfiltered complete coefficient

\[
\boxed{F_W(x,y)=\frac12\mathscr L[(I-S)W](x,y)
+\frac{(-1)^J}{2}\mathscr L[(C-I)W](x,y).}
\tag{11}
\]

Equivalently, the even-spin density is \((C-S)W/2\) and the odd-spin density is \(W-(C+S)W/2\). These identities include arbitrary real signs in \(W\).

For a smooth density \(\phi\) whose boundary values and first derivatives vanish sufficiently rapidly, integration by parts gives

\[
\iint \phi\,\mathcal A_2\,du\,dv
=\iint [(D^2-1)\phi]\,\mathcal A_0\,du\,dv.
\tag{12}
\]

Thus the filtered problem is exactly the raw signed-density problem with \(W=(D^2-1)\phi\). This operation creates a signed weight even when \(\phi\ge0\). The physical odd-spin coefficient is \((J^2-1)\mathscr L\phi\), but the complete sign still requires (11).

### Density-sign obstruction

A tempting sufficient certificate would demand both transformed parity densities in (11) to be pointwise nonnegative. No nonzero absolutely integrable density satisfying (9) can meet that stronger requirement.

To prove this, use the positive common invariant functional

\[
\ell(W)=\iint (uv)^{-1/4}W(u,v)\,du\,dv,
\qquad \ell(CW)=\ell(SW)=\ell(W).
\tag{13}
\]

The two proposed nonnegative densities both have zero \(\ell\), hence both vanish almost everywhere. It follows that \(CW=SW=W\). Direct composition of (10) gives

\[
CSW(u,v)=8W(4u,4v),
\]

so \(W(4u,4v)=W(u,v)/8\). Each scale annulus \(4^n\le\sqrt{uv}<4^{n+1}\) then contributes the same amount to \(\ell(|W|)\). Absolute integrability forces that amount to vanish; the annuli partition the quadrant, so \(W=0\) almost everywhere.

This last obstruction concerns positivity of the *inverse Laplace densities*, which is stronger than the desired positivity of (11) only on integer-spin support above a gap. It does not rule out signed densities whose Laplace transforms are positive there. A successful integration-by-parts construction must retain and estimate such cancellations, or collapse to a different representation; assigning a separate nonnegative density to each parity sector cannot work in this integrable class.

## Status

The exact convergent representation (3)–(7), the general eventual-sign theorem, and the density formulation (10)–(13) passed [independent review](bessel/parent-review.md). The reviewer checked the absolute swapping constants, vacuum arguments, coefficient 32 in (5b), reciprocal Jacobians, common invariant functional, and the narrower scope of the density-sign obstruction.

The [explicit Bessel family](bessel/REPORT.md) provides a closed-form example, with stronger eventual scalar or spin-one asymptotics for gamma weights times a finite Laurent polynomial. Its [verification script](bessel/verify.py) was independently replayed with exit zero at 70-digit precision. The [saved output](bessel/verification.json) records Bessel-versus-quadrature relative errors below \(6\times10^{-44}\), the crossed spin rescaling, and convergence of the tail normalization. These checks verify the formulas; the analytic proofs establish the infinite-tail claims.

No useful negative-vacuum, all-primary-positive kernel is established, and κ is unchanged. The diagonal route is reduced to an oscillatory signed Laplace problem with necessary inequalities (5a)–(5b); non-diagonal support remains a separate possibility.
