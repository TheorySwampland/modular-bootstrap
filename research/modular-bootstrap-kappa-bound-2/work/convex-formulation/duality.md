# Closed crossing cone and integral obstruction

This note gives a complete linear-functional alternative for the full positive-measure relaxation at a fixed positive gap. It also proves that the integer crossing image is genuinely nonconvex, and that any nontrivial change between two admissible positive-gap spectra must remove and add infinitely many primary states by total multiplicity. These are structural results, not a new bound on \(\kappa_*\). They do not use the former repair operator or its assumptions.

The target, including the all-real-\(a\) quantifier, is [the problem statement](../../input/problem.md). Throughout this note, \(E=\widehat E\), not the cylinder energy.

## Crossing map

Fix \(g>0\) and let

\[
\Omega_g=\{(E,J):E\ge g,\ E\ge |J|,\ J\in\mathbb Z\}.
\]

Give this space its usual topology as a closed subset of \(\mathbb R\times\mathbb Z\). Its energy sublevel sets are compact. Let \(\mathscr M_g^+\) consist of positive locally finite real measures on \(\Omega_g\) such that

\[
L_\mu(t)=\int_{\Omega_g}e^{-2\pi tE}\,d\mu<\infty
\qquad(t>0).
\]

No integrality or discreteness is imposed on this relaxed class. For \(\tau=x+iy\), put

\[
\phi_\tau(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ},
\quad k_\tau=\phi_\tau-\phi_{-1/\tau}.
\]

Choose a countable dense subset \(D\subset\mathbb H\) which includes \(iy_n\) for an unbounded sequence \(y_n>1\). Let \(A\mu\) be the vector of the real and imaginary parts of \(\int k_\tau d\mu\), \(\tau\in D\), in the product space \(X=\mathbb R^{\mathbb N}\). Repeated or identically zero coordinates do no harm.

For the central-charge parameter \(a\), define

\[
F_a^{\rm vac}(\tau)=\sqrt y\,e^{2\pi ay}
\left|1-e^{2\pi i\tau}\right|^2,
\qquad
b_a(\tau)=-\left(F_a^{\rm vac}(\tau)-F_a^{\rm vac}(-1/\tau)\right).
\]

The vector \(b_a\) uses the same real and imaginary coordinates. Then \(A\mu=b_a\) is precisely full \(S\) crossing: equality on \(D\) extends to \(\mathbb H\) by continuity and locally uniform thermal convergence. Integer spin supplies \(T\). Thus a positive measure solution yields a fully modular relaxed partition function, and an integer counting measure solution yields the actual target spectrum with gap at least \(g\).

## Closed cone theorem

**Theorem.** For every \(g>0\),

\[
C_g=\{A\mu:\mu\in\mathscr M_g^+\}
\]

is a closed convex cone in the product topology of \(X\).

**Proof.** Convexity is immediate. Suppose \(A\mu_m\to v\) coordinatewise. On an imaginary node \(iy\),

\[
-\sqrt y\,k_{iy}(E,J)
=e^{-2\pi E/y}-y e^{-2\pi yE}
\ge(1-q_g(y))e^{-2\pi E/y},
\]

where

\[
q_g(y)=y e^{-2\pi g(y-1/y)}.
\]

Since \(g>0\), \(q_g(y_n)<1\) for all sufficiently large \(n\). Coordinate convergence therefore gives, separately for each such \(n\),

\[
\sup_m L_{\mu_m}(1/y_n)<\infty.
\tag{1}
\]

As \(1/y_n\to0\), this bounds \(L_{\mu_m}(t)\) uniformly in \(m\) for every fixed \(t>0\). In particular, for every \(R<\infty\),

\[
\mu_m(E\le R)\le e^{2\pi tR}L_{\mu_m}(t)
\]

is uniformly bounded. A diagonal vague-compactness extraction on the compact energy sublevel sets gives a positive locally finite measure \(\mu\). Lower semicontinuity, or compactly supported cutoff approximations to \(e^{-2\pi tE}\), shows \(L_\mu(t)<\infty\).

To pass a crossing coordinate to the limit, let \(u=\min(\operatorname{Im}\tau,\operatorname{Im}(-1/\tau))>0\). For \(0<t<u\),

\[
\int_{E>R}|k_\tau|\,d\mu_m
\le\left(\sqrt{\operatorname{Im}\tau}+\sqrt{\operatorname{Im}(-1/\tau)}\right)
e^{-2\pi(u-t)R}L_{\mu_m}(t).
\tag{2}
\]

The tail tends to zero uniformly in \(m\). Vague convergence handles a compactly supported cutoff of \(k_\tau\), so \(A\mu=v\). Countable product space is metrizable; sequential closure proves closure. \(\square\)

The argument also shows why it is essential to retain crossing observations at arbitrarily large imaginary heights. A fixed finite collection alone does not supply bounds at every positive temperature.

## Complete relaxed alternative

**Corollary.** A measure \(\mu\in\mathscr M_g^+\) with \(A\mu=b\) exists if and only if every finite real linear combination \(f\) of real and imaginary crossing evaluations satisfies

\[
f(E,J)\ge0\quad\text{on }\Omega_g
\quad\Longrightarrow\quad
\lambda_f(b)\ge0.
\tag{3}
\]

Here \(f(E,J)=\lambda_f(A\delta_{(E,J)})\), and \(\lambda_f\) is the corresponding continuous linear functional on \(X\).

**Proof.** Necessity follows by integrating \(f\). Conversely, if \(b\notin C_g\), separation of a point from a closed convex cone in a locally convex space gives a continuous linear functional \(\lambda\) with \(\lambda(C_g)\ge0\) and \(\lambda(b)<0\). Every continuous linear functional on a product of real lines has finite coordinate support. Testing on each Dirac measure gives the required pointwise nonnegative \(f\). \(\square\)

Consequently, infeasibility of the full positive-measure relaxation at a fixed positive gap always has a finite-evaluation modular-functional certificate. This is a completeness statement for the relaxed problem, not merely a necessary-functional criterion. It does not assert that a preselected derivative order, energy grid, spin cutoff, or finite observation set finds that certificate.

For exact target gap \(g\), an actual integer spectrum must contain a unit atom at some \((g,J_0)\), where

\[
J_0\in\mathbb Z,\qquad |J_0|\le g.
\]

For each of these finitely many spins, the relaxed pinned-unit feasibility problem is

\[
A\rho=b_a-A\delta_{(g,J_0)},\qquad \rho\in\mathscr M_g^+.
\tag{4}
\]

The corollary applies to this translated source without modification. An actual exact-gap spectrum exists if and only if one of (4) has an **integer counting measure** solution. Dropping the bold requirement is a strict relaxation. Mere support at \(E\ge g\) does not pin the exact gap, and merely allowing a positive atom of arbitrarily small real weight loses the target's unit-multiplicity information.

## Finite variation rigidity

**Theorem.** Let \(\nu\) be a real signed finite-total-variation measure supported on \(E\ge|J|\), \(J\in\mathbb Z\). If

\[
H_\nu(\tau)=\int\phi_\tau\,d\nu
\]

is fully modular invariant, then \(\nu=0\).

**Proof.** Absolute convergence gives

\[
|H_\nu(x+iy)|\le\sqrt y\,\|\nu\|_{\rm TV}.
\]

For every fixed \(\tau\in\mathbb H\), the matrices

\[
\gamma_N=\begin{pmatrix}1&0\\N&1\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)
\]

satisfy \(\operatorname{Im}(\gamma_N\tau)=y/|N\tau+1|^2\to0\). Invariance forces \(H_\nu(\tau)=0\). Taking Fourier coefficients in \(x\) then gives the vanishing Laplace transform of the finite signed measure in every spin row. Laplace uniqueness gives \(\nu=0\). This last step can be seen elementarily by pushing each spin measure forward under \(r=e^{-2\pi E}\): integer Laplace parameters give all polynomial moments, the zeroth moment follows by dominated convergence as the parameter tends to zero, and polynomial density on the compact interval \([0,1]\) finishes the proof. \(\square\)

This proof uses full modular invariance. An imaginary-axis argument alone can miss cancellation between different spins at the same energy.

**Corollary.** Suppose \(\mu,\sigma\in\mathscr M_g^+\), \(g>0\), satisfy \(A\mu=A\sigma\), and \(\sigma(\Omega_g)<\infty\). Then \(\mu=\sigma\).

**Proof.** The difference is a homogeneous modular signed measure with thermal convergence. Its Laplace transform obeys

\[
L_{\mu-\sigma}(1/y)=yL_{\mu-\sigma}(y).
\]

For any fixed \(y_0>0\), the positive gap gives

\[
|L_{\mu-\sigma}(y)|
\le e^{-2\pi g(y-y_0)}\bigl(L_\mu(y_0)+L_\sigma(y_0)\bigr),
\qquad y\ge y_0.
\]

Thus \(L_\mu(t)-L_\sigma(t)\to0\) as \(t\downarrow0\). Monotone convergence for \(\mu\), and finiteness for \(\sigma\), imply \(\mu(\Omega_g)=\sigma(\Omega_g)<\infty\). Their difference has finite total variation, so the theorem applies. \(\square\)

In particular, a nonzero positive homogeneous modular measure cannot have a positive gap: apply the corollary with \(\sigma=0\). For a discrete spectrum with only finitely many primaries in every bounded-energy set, a nonzero positive homogeneous pure spectrum must therefore contain an \((E,J)=(0,0)\) atom.

More generally, if a homogeneous signed measure \(\nu\) supported on \(\Omega_g\) has thermally convergent Jordan parts and one Jordan part has finite total mass, the corollary makes both parts equal, so \(\nu=0\). Therefore two distinct actual target spectra at the same \(a\), both with positive gaps, differ by **infinitely much total multiplicity in both directions**. Any change of their low spectrum requires infinitely many removals as well as infinitely many additions somewhere in the full spectrum. Finite replacement, or finite deletion followed only by positive tail additions, cannot be an exact modular gap surgery.

## Integral image

Let \(\mathscr I_g\subset\mathscr M_g^+\) be the locally finite integer counting measures, allowing the zero measure, and write

\[
I_g=A(\mathscr I_g).
\]

These are crossing vectors of integer candidate spectra; they are not assumed already to solve the fixed vacuum equation.

The same compactness argument shows that \(I_g\) is closed: vague limits of locally bounded integer counting measures are integer counting measures. The complete integer approximation theorem and its transfer from rational to real central-charge parameters are proved in [integer compactness](../../output/integer-compactness.md). Thus integer infeasibility also has a finite-coordinate open neighborhood witnessing infeasibility, but that neighborhood generally cannot be replaced by a single linear half-space.

**Nonconvexity.** At \(p=(g,0)\), both \(A\delta_p\) and \(A(2\delta_p)\) belong to \(I_g\). Their midpoint is \(A(\tfrac32\delta_p)\). If it had an integer positive preimage \(\mu\), the finite-mass corollary would force \(\mu=\tfrac32\delta_p\), a contradiction. Thus \(I_g\) is genuinely nonconvex, including when both witness endpoints have the exact positive gap \(g\).

**Convex hull.** Nevertheless,

\[
\boxed{\overline{\operatorname{conv}(I_g)}=C_g.}
\tag{5}
\]

Indeed, truncate any real positive measure in energy, then approximate on each compact set by positive finite atomic measures. Equation (2) gives convergence of every crossing coordinate. For a finite atomic measure \(\sum_{i=1}^m c_i\delta_{p_i}\), round each \(c_i\) independently to its floor or ceiling with probabilities chosen to preserve its mean. The resulting finite probability distribution on integer counting measures has expectation equal to the original real measure. Its crossing vector is therefore a finite convex combination of elements of \(I_g\). This proves one inclusion; closed convexity of \(C_g\) proves the other.

This precisely limits linear duality. Every continuous linear inequality valid for all integer candidate crossing vectors is already valid on the entire relaxed cone. Linear functionals can exclude actual spectra by excluding the relaxation, but cannot certify the integrality obstruction exhibited above. No assumption that the particular vacuum source lies in this gap is being made: equation (5) proves a structural limitation, not failure of the target existence theorem.

For a fixed pinned unit seed \(\delta_{(g,J_0)}\), the same conclusion holds after translation. A convex combination of two fully modular normalized-vacuum solutions preserves modularity and the unique normalized vacuum, but generally produces noninteger multiplicities. Moreover its gap is the smaller of the two endpoint gaps when both combination weights are positive. It provides no interpolation of gap values.

## Research consequence

The formulation suggests two genuinely distinct numerical tasks.

* Search for finite-evaluation functionals obeying the global positivity condition in (3), optionally for each pinned spin in (4). Such a certificate gives a genuine obstruction for all actual spectra. A finite grid of energies or spins is not a global positivity certificate.
* Search directly over unit-weight atoms for finite approximate crossing systems, while keeping the coercive imaginary nodes. Compactness can turn an entire sequence of sufficiently accurate integer systems into an actual spectrum, but a positive real-weight optimizer supplies no such integer sequence by itself.

Neither the separation theorem nor finite-variation rigidity determines \(\kappa_*\). The remaining existence question is whether the vacuum source \(b_a\), with a pinned exact-gap atom, belongs to the nonconvex integral image for every sufficiently large real \(a\), throughout a larger initial interval of \(\kappa\). A proof only for the closed convex hull does not answer it.

## Review record

The homogeneous no-positive-gap statement, finite-variation rigidity theorem, and finite-mass crossing-fiber corollary were independently checked by a separate review agent. The reviewer emphasized that the crossing-fiber corollary requires \(g>0\), and that the nonconvexity claim concerns candidate crossing images rather than the singleton image of spectra already satisfying one fixed vacuum equation. A separate review of the closed cone and separation argument is recorded in [the review note](review.md).
