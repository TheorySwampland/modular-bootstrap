# Integer rigidity of entire elliptic kernels

The entire elliptic-kernel construction cannot be made integral, even by an infinite orbit mixture. The obstruction uses arithmetic algebraization and does not require finite holomorphic separation rank. It applies to every entire kernel in the two eta-integral coordinates, including kernels of arbitrary growth.

## Statement

Write

\[
Q=e^{2\pi i\tau/6},\qquad
U(\tau)=\frac{\pi i}{3}\int_{i\infty}^{\tau}\eta(s)^4\,ds
=Q\sum_{n\ge0}\frac{b_n}{6n+1}Q^{6n},
\tag{1}
\]

where \(\eta^4=Q\sum_{n\ge0}b_nQ^{6n}\). Let \(\mathcal G\) be entire on \(\mathbb C^2\), and suppose

\[
\eta(\tau)\eta(w)\mathcal G(U(\tau),U(w))
=q_\tau^{1/24}q_w^{1/24}
\sum_{r,s\ge0}d_{rs}Q^rW^s,
\qquad d_{rs}\in\mathbb Z.
\tag{2}
\]

Then \(\mathcal G\) is a constant integer. In particular, a scalar-free kernel of this form is zero.

No modular symmetry or growth bound on \(\mathcal G\) is needed for this statement. Its consequences for a general modular spectrum on the same energy grid additionally require the separate [descent argument](descent.md). The theorem directly covers all entire orbit sums in [the real construction](construction.md), and excludes integrality after every nonzero global rescaling of those nonconstant kernels.

## Arithmetic entire-function lemma

Let \(E\) be an elliptic curve over \(\mathbb Q\), let \(O\in E(\mathbb Q)\), and let \(t\) be a rational local parameter at \(O\). Choose a complex uniformization

\[
\exp_E:\mathbb C\longrightarrow E(\mathbb C),\qquad \exp_E(0)=O,
\]

with nonzero derivative at zero. Let \(\ell(t)\) be its local inverse in that parameter. Suppose that \(f\) is entire on \(\mathbb C\) and

\[
f(\ell(t))\in\mathbb Z[[t]].
\tag{3}
\]

Then \(f\) is constant. The same conclusion holds for rational coefficients with one common bounded denominator.

To prove this, consider the formal graph of (3) in \(E\times\mathbb A^1\) at \((O,f(0))\). It is a smooth formal curve over \(\mathbb Q\). At every finite place its defining series converges on a positive-radius disk; outside finitely many primes it extends to a smooth formal graph over the integral model. It is complex analytic because \(f\) and the local logarithm are analytic. Thus the formal graph is A-analytic by Bost–Chambert-Loir, Proposition 3.8.

The map

\[
\mathbb C\longrightarrow E(\mathbb C)\times\mathbb C,\qquad
u\longmapsto(\exp_E(u),f(u))
\tag{4}
\]

induces an isomorphism onto that formal graph near zero: its first component has nonzero derivative. The complex plane is Liouville in the sense used by Bost. Consequently Proposition 5.3 supplies the local condition \(L_\infty\), and Theorem 6.1 algebraizes the formal graph. This use of the theorem requires no differential equation, foliation, finite-rank condition, or bound on the order of growth of \(f\). The [source audit](elliptic-source.md) records the exact hypotheses. [Bost, *Evaluation maps, slopes, and algebraicity criteria*, Proposition 5.3 and Theorem 6.1](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf); [Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, Proposition 3.8](https://arxiv.org/pdf/math/0702593).

Algebraicity gives a nonzero polynomial relation for \(f(u)\) with coefficients in the field of elliptic functions for the period lattice \(\Lambda_E\). It holds globally by analytic continuation from the germ. For every \(\lambda\in\Lambda_E\), the translate \(f(u+\lambda)\) satisfies the same polynomial. A degree-\(d\) polynomial has at most \(d\) distinct roots in the field of meromorphic functions on \(\mathbb C\). Hence the orbit of \(f\) under lattice translation is finite. Its stabilizer is a finite-index sublattice \(\Lambda_0\subset\Lambda_E\).

Therefore \(f\) is doubly periodic. Since it is entire, it is bounded on a closed fundamental parallelogram and hence on \(\mathbb C\). Liouville's theorem makes it constant. This last argument is needed: algebraicity over an elliptic function field alone would permit nonconstant meromorphic functions with poles.

## Algebraic normalization of the eta primitive

Set

\[
X(\tau)=\frac{E_4(\tau)}{\eta(\tau)^8},
\qquad
Y(\tau)=\frac{E_6(\tau)}{\eta(\tau)^{12}}.
\]

The standard modular-form identity \(E_4^3-E_6^2=1728\eta^{24}\) gives

\[
Y^2=X^3-1728.
\tag{5}
\]

The Ramanujan differential identities and (1) give

\[
\frac{dX}{dU}=-2Y,\qquad
\frac{dY}{dU}=-3X^2.
\tag{6}
\]

Their cusp expansions are \(X=U^{-2}+O(U^4)\) and \(Y=U^{-3}+O(U^3)\). Thus \(U\) is the elliptic logarithm for the algebraic curve (5), with invariant differential \(-dX/(2Y)\). Equivalently, \(X=\wp(U)\) and \(Y=-\wp'(U)/2\), with invariants \(g_2=0\), \(g_3=6912\).

The relevant rational local parameter at the point at infinity is

\[
t=\frac XY=\frac{E_4\eta^4}{E_6}
=Q+Q^7\mathbb Z[[Q^6]].
\tag{7}
\]

All its coefficients are integers: the Eisenstein series and eta product have integer coefficients, and \(E_6\) has constant term one. A series \(Q+\sum_{n\ge2}a_nQ^n\) with integer coefficients has an integer compositional inverse, obtained recursively by solving one coefficient at a time. Hence

\[
\mathbb Z[[Q]]=\mathbb Z[[t]].
\tag{8}
\]

This is an exact arithmetic coordinate change. No transcendental period is declared algebraic or absorbed into the coefficient field.

The formal integral model near infinity can also be seen directly. With \(v=1/Y\), equation (5) becomes

\[
v=t^3-1728v^3.
\]

The derivative with respect to \(v\) at zero is one, so \(v\in\mathbb Z[[t]]\), and \(t\) is a smooth formal coordinate there. At the finitely many bad primes, these same convergent local coordinates still give positive-radius analytic germs.

## Entire column argument

Divide (2) by the two eta products after their leading monomials. Their constant terms are one and their inverses have integer coefficients, so

\[
\mathcal G(U(Q),U(W))\in\mathbb Z[[Q,W]].
\tag{9}
\]

Apply the integer coordinate change (8) separately:

\[
B(t,s):=\mathcal G(\ell(t),\ell(s))\in\mathbb Z[[t,s]].
\tag{10}
\]

For every \(n\ge0\), define

\[
f_n(u)=[s^n]\mathcal G(u,\ell(s)).
\tag{11}
\]

This is an entire function of \(u\). Only finitely many derivatives of \(\mathcal G\) in its second argument enter a fixed coefficient in (11), because \(\ell(0)=0\). Equation (10) says

\[
f_n(\ell(t))=[s^n]B(t,s)\in\mathbb Z[[t]].
\]

The lemma makes every \(f_n\) constant. Therefore \(\mathcal G\) is independent of its first variable, first near the second-variable origin and then everywhere by holomorphic uniqueness. Applying the same lemma to the remaining entire function of the second variable makes \(\mathcal G\) constant. Its value is the constant coefficient of (9), so it is an integer.

## Consequence for finite-jet integralization

The finite integer jets in [jet.md](jet.md) remain realizable. This theorem proves that no sequence of such kernels with a fixed nonzero nonconstant Taylor coefficient can converge normally on all compact subsets of \(\mathbb C^2\) to a kernel whose entire bidisk expansion is integral. In particular, an increasingly integral sequence with a fixed nonzero scalar-free leading coefficient cannot remain locally uniformly bounded on \(\mathbb C^2\): Montel compactness would produce the forbidden nonzero integral limit.

The obstruction is stronger than the failure of one normalization or one radial orbit family. It covers arbitrary entire kernels, arbitrary infinite orbit mixtures, and every nonzero scalar rescaling. It remains restricted to this elliptic uniformization unless the descent hypotheses are separately established; it does not settle unrestricted integer atomic scalar-free directions or the positive target problem.

## Review

The arithmetic source and complete application pass the [primary-source audit](elliptic-source.md) and [independent full-proof review](elliptic-review.md). The [descent theorem](descent.md) supplies the additional geometric argument needed to classify every integer homogeneous spectrum on \(E\in1/12+(1/3)\mathbb Z\), without a finite-rank hypothesis. The unrestricted integer atomic problem remains open.
