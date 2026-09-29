# Extreme point and unit-mass transport

The generic extreme-point route to integerization fails even for an infinite, thermally convergent reservoir with a fixed unit atom at the exact gap. This note proves a rigidity statement for the full crossing map and uses it to construct a singleton positive crossing fiber whose unique element is continuous. In an equivalent transport formulation, every source row has mass one, but the unique extreme feasible plan splits every row. The construction can have Cardy-type growth.

The counterexample source is **not** the prescribed Virasoro vacuum source. It does not prove failure of the target existence problem or change a κ bound. Its consequence is more specific: positivity, exact full crossing data, an infinite reservoir, a common thermal cap, and extremality do not supply a source-independent integerization theorem. A successful argument for [the problem](../../input/problem.md) must exploit additional structure of its particular vacuum source.

## Crossing fiber

Fix a positive shifted gap \(b>0\), and write

\[
X_b=\{(E,J):E\ge\max(b,|J|),\ J\in\mathbb Z\},
\qquad
P_\mu(t)=\int_{X_b}e^{-2\pi tE}\,d\mu.
\]

All positive measures below are locally finite and satisfy \(P_\mu(t)<\infty\) for every \(t>0\). For a signed measure, thermal convergence always means absolute convergence against its total variation at every positive temperature. Set

\[
F_\mu(x+iy)=\sqrt y\int e^{-2\pi yE+2\pi ixJ}\,d\mu,
\qquad
A\mu(z)=F_\mu(z)-F_\mu(-1/z).
\tag{1}
\]

Equality of crossing images on a dense set in the upper half-plane is equivalent to equality everywhere. With the thermal hypotheses here, equality on any nonempty open patch also suffices by real analyticity. Integer spin supplies \(T\) invariance, so \(A\nu=0\) makes \(F_\nu\) fully modular.

The full positive fiber with a pinned unit gap atom \(\pi=\delta_{(b,J_0)}\) and prescribed crossing source \(v\) is

\[
\mathcal F_{v,\pi}=\{\rho\ge0:A\rho=v-A\pi\}.
\tag{2}
\]

The actual physical source is \(v_a(z)=-[F_a^{\rm vac}(z)-F_a^{\rm vac}(Sz)]\). Thus its equation is \(A(\pi+\rho)=v_a\), with the prescribed unique Virasoro vacuum.

If (2) is nonempty, the thermal coercivity argument in [the closed-cone note](../convex-formulation/duality.md) bounds every positive-temperature transform uniformly throughout the fiber. Hence the fiber is compact and convex in the vague topology. Krein–Milman supplies extreme points, but their exact criterion is only

\[
\boxed{
\rho\text{ is extreme}
\iff
\nexists\,0\ne f\in L^\infty(\rho;\mathbb R)
\text{ with }A(f\rho)=0.
}
\tag{3}
\]

Indeed, rescale a nonzero \(f\) to \(\|f\|_\infty\le1\) and use the two positive measures \((1\pm f)\rho\). Conversely, a nontrivial midpoint representation gives such a bounded Radon–Nikodym density. This criterion concerns a dominated homogeneous modular direction; it has no arithmetic condition on an atom's weight. The fixed pin is removed before applying it, so the two perturbations preserve that unit atom.

Finite-total-variation rigidity further shows that a nonzero direction in (3) must have infinite positive and negative total mass. In particular, changing finitely many fractional weights cannot certify nonextremality. The usual finite moment argument, which perturbs a finite list of weights in a matrix kernel, does not extend to infinitely many exact crossing equations.

## Rational-cusp cancellation

**Lemma.** Suppose \(\nu\) is a thermally convergent signed measure on \(X_b\) with \(A\nu=0\). For any integer \(q\ge1\) and residue \(r\) modulo \(q\), define

\[
L_{\nu,r;q}(t)
=\sum_{J\equiv r\ (q)}\int e^{-2\pi tE}\,d\nu_J(E).
\]

Then, as \(t\downarrow0\),

\[
\boxed{
L_{\nu,r;q}(t)
=O_{\nu,b,q}\!\left(t^{-1}e^{-2\pi b/(q^2t)}\right).
}
\tag{4}
\]

In particular, if the restriction of \(\nu\) to one spin residue class is nonnegative or nonpositive, that restriction vanishes.

**Proof.** For a reduced rational \(h/k\), a modular transformation taking its cusp to infinity sends \(h/k+it\) to a point with imaginary part \(Y=1/(k^2t)\). For \(Y\ge1\), the positive gap and absolute thermal convergence imply

\[
|F_\nu(h/k+it)|
\le \sqrt Y\,P_{|\nu|}(Y)
\le {e^{2\pi b}P_{|\nu|}(1)\over k\sqrt t}
e^{-2\pi b/(k^2t)}.
\tag{5}
\]

The residue projector is the finite Fourier sum

\[
L_{\nu,r;q}(t)
={1\over q\sqrt t}
\sum_{h=0}^{q-1}e^{-2\pi ihr/q}F_\nu(h/q+it).
\tag{6}
\]

Each reduced denominator divides \(q\) and is at most \(q\). Substitution of (5) proves (4). For a nonnegative restriction, its thermal transform is nonnegative and increases as \(t\downarrow0\), while (4) tends to zero. Thus the measure is zero. Apply the same argument to its negative in the nonpositive case. ∎

The lemma gives a necessary condition for an actual correction between two target spectra at the same \(a\): in each spin residue class, either the spectra agree as measures or their difference contains both signs. A correction cannot remove states only in one residue class while adding states in a disjoint class. This is a full modular constraint, not an assumption about a preferred repair method.

## Scalar fiber rigidity

**Theorem.** Let \(\sigma\ge0\) be supported on \(J=0\) and \(E\ge b>0\), with convergence at every positive temperature. If a positive pure integer-spin measure \(\mu\) has the same thermal convergence and

\[
A\mu=A\sigma,
\tag{7}
\]

then \(\mu=\sigma\). The measure \(\sigma\) may have infinite total mass, fractional atoms, or a continuous part.

**Proof.** Put \(\nu=\mu-\sigma\). It is homogeneous, and every nonzero-spin row of \(\nu\) is nonnegative. For a fixed nonzero \(J\), choose \(q>|J|\) and \(r\equiv J\pmod q\). Then \(r\ne0\), and the whole residue class excludes the scalar row. The last assertion of the lemma forces its restriction to vanish. Hence \(\nu\) has only spin zero.

Now \(F_\nu(x+iy)=G(y)\) is independent of \(x\). Its \(S\) invariance gives

\[
G(y)=G\!\left({y\over x^2+y^2}\right).
\]

For fixed \(y\), the right-hand argument ranges over \((0,1/y]\). Any two positive heights share a height in these ranges, so \(G\) is constant. The positive gap and absolute thermal convergence give \(G(y)\to0\) as \(y\to\infty\). Thus \(G=0\), and uniqueness of the Laplace transform after one finite exponential tilt proves \(\nu=0\). ∎

Equivalently, a nonzero homogeneous signed positive-gap direction must have both positive and negative mass outside the scalar row. Arbitrary scalar redistribution plus a one-sided addition or deletion of spinning states cannot preserve crossing. This strengthens the earlier finite-total-mass fiber rigidity: here the scalar source may have infinitely much mass.

The scalar image

\[
C_b^{(0)}=\{A\sigma:\sigma\ge0,\ \operatorname{supp}\sigma\subset\{J=0\}\}
\]

is a closed face of the full positive crossing cone. For the face assertion, if a convex combination of two positive crossing images equals \(A\sigma\), the corresponding positive average measure equals \(\sigma\) by the theorem, so each measure is scalar. Closure follows from the same coercive compactness proof as the full cone, retaining the closed support condition \(J=0\). The crossing map is injective on this face's positive preimages. Thus an entire infinite-dimensional positive-measure cone survives intact within the exact crossing geometry.

## Extreme transport counterexample

Take any \(b>0\), fix \(\pi=\delta_{(b,0)}\), and set

\[
\sigma=\pi+\mathbf 1_{[b+1,\infty)}(E)\,dE\otimes\delta_{J=0}.
\tag{8}
\]

This measure has a unit atom at its exact gap, infinite total mass, pure support, and

\[
P_\sigma(t)
=e^{-2\pi tb}+{e^{-2\pi t(b+1)}\over2\pi t}<\infty.
\tag{9}
\]

Its positive fiber \(\{\mu\ge0:A\mu=A\sigma\}\) is the singleton \(\{\sigma\}\). It is consequently a compact convex set with a unique extreme point, which is not an integer counting measure. Intersecting with any cap \(P_\mu(s)\le M\), where \(M\ge P_\sigma(s)\), changes nothing. The same statement holds after removing and fixing \(\pi\).

To put unit masses into the transport formulation explicitly, let

\[
C_n=[b+n,b+n+1],\qquad n\ge1,
\]

and place one labelled source atom in each \(C_n\). Allow its mass to be distributed according to an arbitrary probability measure \(\theta_n\) on \(C_n\). The candidate marginal is

\[
\mu_\theta=\pi+\sum_{n\ge1}\theta_n\otimes\delta_{J=0}.
\tag{10}
\]

Every such family has the uniform all-temperature bound

\[
P_{\mu_\theta}(t)
\le e^{-2\pi tb}+\sum_{n\ge1}e^{-2\pi t(b+n)}<\infty.
\tag{11}
\]

The product of the compact probability-measure spaces \(\mathcal P(C_n)\) is compact. The uniform tail bound in (11) makes every crossing coordinate continuous on it. Impose the exact linear constraint

\[
A\mu_\theta=A\sigma.
\tag{12}
\]

Scalar fiber rigidity forces \(\mu_\theta=\sigma\), and therefore

\[
\boxed{\theta_n=\mathbf1_{C_n}(E)\,dE\qquad(n\ge1).}
\tag{13}
\]

Shared cell endpoints create no ambiguity: the forced marginal has no atoms there, and all component measures are positive. Equation (13) is the unique feasible transport plan, hence an extreme plan for every linear objective for which the cost is defined. It splits every source atom continuously. No feasible plan sends each unit source atom to one destination.

The unit-mass transport relaxation therefore need not purify when the target marginal is constrained by full crossing instead of prescribed integer column sums. Finite-dimensional network integrality cannot be imported without verifying the structure of these additional constraints.

For a discrete variant, replace the continuous tail in (8) by

\[
{1\over2}\sum_{n\ge1}\delta_{(b+n,0)}.
\tag{14}
\]

The same theorem gives a singleton extreme fiber with an infinite discrete spectrum and half-integer multiplicities. Thus continuity of the example is not the source of the failure.

## Cardy growth variant

The counterexample also persists for

\[
\sigma_\gamma=\pi+
\mathbf1_{[b+1,\infty)}(E)
e^{\gamma\sqrt{E-b-1}}\,dE\otimes\delta_{J=0},
\qquad \gamma>0.
\tag{15}
\]

This has Cardy-type \(e^{\gamma\sqrt E}\) density growth and converges at every positive temperature. Partition the tail into consecutive cells of \(\sigma_\gamma\)-mass one. Since the density is at least one, each cell has width at most one. If \(\ell_n\) is its left endpoint, then

\[
\sum_n e^{-2\pi t\ell_n}
\le e^{2\pi t}P_{\sigma_\gamma-\pi}(t)<\infty.
\tag{16}
\]

Thus the compact transport argument and all-temperature uniform bound apply unchanged. The unique feasible law in each cell is the original continuous unit-mass law. Large high-energy density alone does not give a deterministic plan satisfying the exact crossing constraints.

## Scope for the vacuum problem

The physical Virasoro vacuum source has not been shown to belong to one of the counterexample fibers, and no such claim is made. In fact it lies outside the scalar face for \(a>0\): a scalar primary measure would make the full reduced function's difference between \(it\) and \(1/q+it\) only the vacuum's \(O(\sqrt t)\) difference. Modular covariance instead makes the two values grow respectively like

\[
t^{-1/2}e^{2\pi a/t}
\quad\text{and}\quad
q^{-1}t^{-1/2}e^{2\pi a/(q^2t)}
\qquad(q\ge2),
\]

which is incompatible. Positive-gap primaries are exponentially smaller at the corresponding cold images. Hence the theorem does not reduce the physical problem to scalar uniqueness.

The concrete next requirement for an extremal proof is a vacuum-specific reason why every noninteger member of its exact pinned fiber admits a **dominated, genuinely spinning, two-sided homogeneous direction**. Formula (3) shows exactly why that would remove it from the extreme boundary; the counterexample proves that infinite mass, unit transport rows, thermal bounds, and full crossing cannot establish that premise by themselves. No such vacuum-specific direction has been constructed here.

The [prefix criterion](../transport-lift/prefix-reduction.md) remains the usable constructive alternative: its integer prefix is an additional constraint, rather than a consequence of extremality of the real tail. This note supplies neither an all-stage feasible prefix construction nor a new existence interval.
