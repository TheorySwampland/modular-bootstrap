# A collision minimum and a nonlinear unit insertion

Moving all existing atoms is a real improvement over freezing a prefix, but their number alone does not prevent a least-squares trap. The following example uses the actual prescribed vacuum and every full crossing derivative through degree three. It has arbitrarily many independently movable unit atoms and several spin sectors. Its obstruction is collision, not a square inverse estimate.

Fix \(0<\kappa<1/2\). For every sufficiently large real \(a\), put \(b=\kappa a\), \(\lambda=2\pi\), and hold a unit scalar gap atom at \(b\). Let \(r\) be a real vector containing all actual full mixed crossing derivatives through degree three, with real and imaginary parts split. The choice may contain redundant rows.

## A thermal potential with a strict minimum

The [thermal Laguerre identity](../observation-geometry/jet-frame.md#laguerre-identity) makes the first and third odd moments linear combinations of these rows, including their vacuum contributions. Write

\[
\phi_j(E)=e^{-\lambda E}L_j(2\lambda E),
\qquad E_*=a/2,\qquad z=2\lambda E_*=\lambda a.
\]

Set

\[
\beta(z)=\frac{z^3-15z^2+54z-42}{6(z-3)},
\qquad
\psi(E)=\phi_3(E)-\beta(z)\phi_1(E).
\tag{1}
\]

The parameter \(z\) in \(\beta\) is held fixed when \(E\) is differentiated. Direct polynomial calculation gives

\[
\psi'(E_*)=0,
\qquad
\psi(E_*)=-\frac{2(z^3-6z^2+9z-6)}{3(z-3)}e^{-z/2}<0,
\tag{2}
\]

\[
\psi''(E_*)=(2\lambda)^2e^{-z/2}
\frac{z^3-12z^2+45z-60}{6(z-3)}>0
\tag{3}
\]

for \(z\ge24\). Both signs follow directly from the displayed cubics. Let \(c\) be the real row-functional vector for the thermal combination \(\mathcal M_3-\beta\mathcal M_1\); its primary column at any spin is \(\psi(E)\).

The vacuum-plus-pin contribution to this functional is

\[
B=\psi(-a)-2\psi(1-a)+\psi(2-a)+\psi(b).
\tag{4}
\]

It is positive for every sufficiently large \(a\). Indeed, with \(\kappa\) fixed,

\[
B=e^{\lambda a}(\lambda a)^3
\left[(1-e^{-\lambda})^2+O(a^{-1})\right]
+O_\kappa(a^3e^{-\lambda\kappa a}).
\tag{5}
\]

Put \(u=-\psi(E_*)>0\), and choose the positive integer

\[
N=\left\lfloor\frac Bu\right\rfloor-1.
\tag{6}
\]

For large \(a\), \(N\ge25\) and

\[
d:=B-Nu\in[u,2u)>0.
\tag{7}
\]

Place all \(N\) bulk unit atoms at energy \(E_*\). Give five units to each of spins \(-2,-1,1,2\), and the remaining \(N-20\) to spin zero. All levels are strictly above their gap and purity bounds for large \(a\). Coincident units may move independently; they represent ordinary integer multiplicities at the collision point.

For the actual full residual vector \(r\) of this state, \(c^Tr=d>0\), so \(r\ne0\). Define one fixed positive definite row metric

\[
\boxed{W=\frac{cc^T}{d}+I-\frac{rr^T}{r^Tr}.}
\tag{8}
\]

It satisfies \(Wr=c\). Positivity follows from
\(v^TWv=(c^Tv)^2/d+\|P_{r^\perp}v\|^2\): a vector in both nullspaces would be parallel to \(r\) and orthogonal to \(c\), hence zero. After (8) is chosen, \(W\) stays fixed during optimization.

## Strict minimum in every existing energy coordinate

Consider \(\mathcal E=\tfrac12r^TWr\) with all \(N\) existing bulk energies independently variable and the gap pin held fixed. Choose a cap with strict slack at this state. Its loss is \(d/2>0\). The gradient in each energy coordinate is

\[
\partial_{E_i}\mathcal E=c^Tk'_i(E_*)=\psi'(E_*)=0.
\]

For any displacement vector \(h\in\mathbb R^N\), the Hessian is

\[
\boxed{D^2\mathcal E[h,h]
=\left(\sum_i k'_ih_i\right)^TW
\left(\sum_i k'_ih_i\right)
+\psi''(E_*)\sum_i h_i^2>0\quad(h\ne0).}
\tag{9}
\]

Thus this is a strict local minimum with nonzero actual full-jet residual. It remains one after changing to the thermal coordinates of these positive atoms, since that is a local diffeomorphism. The minimum-norm Gauss–Newton and Levenberg–Marquardt steps are both zero: their right-hand side \(J^TWr\) vanishes. A position regularizer centered at the current state also has zero first derivative there.

There are nearby states with many distinct free energies in every displayed spin. In a sufficiently small neighborhood the loss is strongly convex, so its ordinary local gradient flow converges to this collision minimum. Distinct levels can therefore disappear asymptotically even when they were initially more than numerous enough for the [finite stationary certificate](stationary.md). The certificate itself remains correct: its distinct-level hypothesis fails at the limit.

This is not caused by infeasibility of the full third-jet equations. The proved [finite-jet theorem](../universal-obstruction/finite-jet-barrier.md) supplies an exact integer third-order solution at the same \(a,b\) for sufficiently large real \(a\). Enlarge the common cap to include that solution as well as the collision state, with slack. The exact solution may use a different number of atoms. The constructed row metric is explicit but deliberately chosen; this does not prove that every natural row metric has such a trap.

## Nonlinear insertion escapes the trap

Now enlarge the state by one scalar unit atom at energy \(E\), retaining all old atoms. The exact loss difference is

\[
\mathcal E_{\rm new}-\mathcal E
=\psi(E)+\tfrac12k(E,0)^TWk(E,0).
\tag{10}
\]

At fixed \(a\) and \(W\), every degree-three primary row is \(e^{-\lambda E}\) times a polynomial of degree at most three. Hence

\[
\psi(E)=-\frac{(2\lambda E)^3}{6}e^{-\lambda E}
+O_a(E^2e^{-\lambda E}),
\qquad
k^TWk=O_{a,W}(E^6e^{-2\lambda E}).
\]

The difference (10) is strictly negative for all sufficiently large \(E\). The added atom has integer multiplicity one, respects purity and the exact gap, and costs only \(e^{-\sigma E}\) in thermal transport and cap. Because the initial cap has slack, this supplies feasible descent at arbitrarily small transport cost.

For \(s=1/3\), let \(q=e^{-\lambda E/3}\). The precise leading behavior is

\[
\boxed{\mathcal E_{\rm new}-\mathcal E
=-36q^3\log^3(1/q)
+O_a(q^3\log^2(1/q))
+O_{a,W}(q^6\log^6(1/q)).}
\tag{11}
\]

Its first and second derivatives at the empty coordinate \(q=0\) are zero. Thus the cheap unit insertion is invisible to a first- or second-order step computed at that empty slot. The existing-coordinate strict minimum is not a local minimum in the larger thermal transport space, where unit insertions are allowed.

This is an explicit nonlinear operation a global method can use: inspect the actual adjoint potential and insert a unit where its negative value dominates the quadratic column cost in (10). It preserves integrality exactly and does not use an inverse estimate. It is not yet a complete selection rule; the potential need not have the same sign for every residual, and no summable all-stage sequence is established.

## General finite-jet insertion test

The operation has a finite, residual-dependent certificate beyond this example. At any current integer state, fix a spin \(J\) and write the degree-\(D\) column as

\[
k(E,J)=e^{-\lambda E}p_J(E),\qquad
P_J(E)=r^TWp_J(E).
\]

Suppose \(P_J\) has negative leading coefficient:

\[
P_J(E)=-A E^d+\sum_{j<d}a_jE^j,\qquad A>0.
\]

Choose \(B\) so that \(\|p_J(E)\|_W\le BE^D\) for \(E\ge1\); the sum of the coefficient-vector norms is one explicit choice. An energy satisfying

\[
E\ge\max\left(1,\frac{2\sum_{j<d}|a_j|}{A}\right),
\qquad
B^2E^{2D-d}e^{-\lambda E}\le A/2
\tag{12}
\]

obeys

\[
\boxed{\mathcal E_{\rm new}-\mathcal E
\le-\frac A4 E^de^{-\lambda E}<0.}
\tag{13}
\]

The first inequality in (12) bounds the lower polynomial terms; the second bounds the exact quadratic column cost. Also choose \(E>\max(b,|J|)\) and \(e^{-\sigma E}\) below the cap slack. Every sufficiently large energy passes these tests, so no inverse, differential approximation, or noninteger intermediate weight is needed. If \(d=0\), the empty coefficient sum is zero and the same conservative estimate holds.

This certificate uses the actual residual. It need not apply when all relevant adjoint polynomials have nonnegative leading terms, though a direct check of (10) at a finite energy can still succeed. Repeated sufficiently cold insertions also need not remove a fixed loss: their progress per thermal cost tends to zero like a polynomial times \(e^{-(\lambda-\sigma)E}\).

A fixed thermal-mass penalty \(\varepsilon\sum q_i\), with \(\varepsilon>0\), suppresses these arbitrarily cold birth directions. Its added cost \(\varepsilon q\) dominates the loss decrease of order \(q^{\lambda/\sigma}\) times a logarithmic polynomial. In example (11), a fixed positive quadratic transport penalty likewise dominates the cubic-logarithmic decrease near \(q=0\). These statements concern the penalized objective; a hard cap with slack permits the certified unpenalized descent.

The example concerns actual vacuum residuals and an actual feasible finite-jet problem. It does not construct or round a proved exact positive modular real seed. It therefore identifies a failure of derivative-only global motion and a concrete remedy for that failure, while leaving the exact-seed all-accuracy problem open.
