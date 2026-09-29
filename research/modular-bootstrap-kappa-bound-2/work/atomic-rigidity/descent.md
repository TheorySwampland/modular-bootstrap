# Entire descent for the third-unit energy grid

## Statement

Let

\[
\Theta(\tau,w)=\sum_{p,q\ge0}d(p,q)e^{2\pi i(p\tau+qw)}
\]

be a locally finite atomic kernel on \(\mathbb H^2\), with unrestricted complex coefficients and

\[
\sum_{p,q}|d(p,q)|e^{-2\pi t(p+q)}<\infty\quad(t>0).
\tag{1}
\]

Assume integer spin, the specified energy grid, and full homogeneous modular invariance:

\[
p-q\in\mathbb Z,\qquad
p+q\in\frac1{12}+\frac13\mathbb Z,
\qquad
\mathcal F(\tau)=\sqrt{\operatorname{Im}\tau}\,
\Theta(\tau,-\bar\tau)
\quad\text{is modular invariant}.
\tag{2}
\]

Set

\[
I=\int_1^\infty\eta(it)^4\,dt,
\qquad
U(\tau)=\frac1{-2iI}\int_{i\infty}^\tau\eta(s)^4\,ds,
\qquad
\zeta=e^{\pi i/3},\qquad \Lambda=\mathbb Z+\zeta\mathbb Z.
\tag{3}
\]

Then there is a unique entire function \(G\) on \(\mathbb C^2\) such that

\[
\Theta(\tau,w)=\eta(\tau)\eta(w)G(U(\tau),U(w)).
\tag{4}
\]

It satisfies

\[
G(Z+\lambda,V+\bar\lambda)=G(Z,V)
\quad(\lambda\in\Lambda),\qquad
G(\zeta Z,\zeta^{-1}V)=G(Z,V).
\tag{5}
\]

No finite-rank hypothesis, integer coefficient hypothesis, scalar condition, or Cardy estimate is needed. Purity and the exact offset of the energy grid are essential to the cusp-removal argument below. This note makes no claim for an arbitrary phase offset.

Conversely, every entire \(G\) satisfying (5) gives through (4) a kernel satisfying (1)–(2). Thus the entire-kernel representation of [construction.md](construction.md) is exhaustive for this energy grid, rather than only a construction ansatz. Real spectral coefficients are equivalent to real Taylor coefficients of \(G\). Antisymmetry of \(G\) is a sufficient scalar-free condition, but is not asserted to be necessary.

Combining this descent with the separately proved [elliptic integrality theorem](elliptic.md) gives a complete integer classification on this grid: \(\Theta=C\eta(\tau)\eta(w)\) with \(C\in\mathbb Z\). In particular, its scalar-free integer kernel is zero. The descent proof below is independent of that arithmetic theorem.

## The separate period from the energy grid

Write \(p+q=1/12+m/3\) and \(p-q=J\), with \(m,J\in\mathbb Z\). Then

\[
p=\frac1{24}+\frac r6,\qquad
q=\frac1{24}+\frac s6,
\qquad r=m+3J,\quad s=m-3J.
\tag{6}
\]

Since \(p,q\ge0\), the integers \(r,s\) are nonnegative. In particular, the chiral support is actually bounded below by \(1/24\), not merely zero.

Let \(Q=e^{2\pi i\tau/6}\), \(W=e^{2\pi iw/6}\), and

\[
E_\eta(t)=\prod_{n\ge1}(1-t^n).
\]

Using (1), the sum

\[
D(Q,W)=\sum_{r,s\ge0}d_{r,s}Q^rW^s
\]

is holomorphic on the full unit bidisk. For unequal imaginary parts, the original series is normally convergent because its absolute value is bounded by the thermal sum at their minimum. Division by the eta factors gives

\[
K(\tau,w):=\frac{\Theta(\tau,w)}{\eta(\tau)\eta(w)}
=B(Q,W),\qquad
B(Q,W)=\frac{D(Q,W)}{E_\eta(Q^6)E_\eta(W^6)}.
\tag{7}
\]

The products in the denominator are nonzero on the bidisk. Consequently \(B\) is jointly holomorphic there, including at either zero coordinate. In particular, \(K\) is separately invariant under \(T^6\) in each variable.

Let \(\Gamma=\mathrm{PSL}_2(\mathbb Z)\), with \(S\tau=-1/\tau\) and \(T\tau=\tau+1\). Let \(\sigma\) be the automorphism induced by reflection, so

\[
\sigma(S)=S,\qquad\sigma(T)=T^{-1}.
\]

Full modular invariance and invariance of \(\sqrt y\,|\eta|^2\) imply

\[
K(\gamma\tau,\sigma(\gamma)w)=K(\tau,w)
\qquad(\gamma\in\Gamma).
\tag{8}
\]

Initially this holds on \(w=-\bar\tau\). It extends to \(\mathbb H^2\) by holomorphic uniqueness: the local coordinates \((\tau,w)=(x+iy,-x+iy)\) identify that slice with an open real plane, and the one-variable identity theorem can be applied successively in \(x\) and \(y\).

Conjugating the separate \(T^6\)-periodicity by (8) shows separate invariance under every conjugate \(\gamma T^6\gamma^{-1}\). Thus \(K\) is separately invariant under

\[
N=\langle\!\langle T^6\rangle\!\rangle_\Gamma.
\tag{9}
\]

This step uses neither a finite-dimensional section space nor a finite modular image.

## The covering group

Put \(\Gamma'=[\Gamma,\Gamma]\). The presentation \(\Gamma=C_2*C_3\) gives \(\Gamma/\Gamma'\cong C_6\). More concretely,

\[
\Gamma'=\ker\chi,\qquad
\chi(T)=\zeta,\qquad\chi(S)=-1.
\tag{10}
\]

There are no elliptic elements in \(\Gamma'\): nonidentity finite-order elements of \(\Gamma\) are conjugate to nonidentity powers of \(S\) or \(ST\), and their images under \(\chi\) are nontrivial. Since the image of the cusp stabilizer \(\langle T\rangle\) generates \(C_6\), \(\Gamma'\) has one cusp, of width six. Its hyperbolic area is six times the modular area, namely \(2\pi\). The torsion-free area formula gives

\[
2\pi(2g-2+1)=2\pi,
\]

so the compactification \(X'\) of \(\Gamma'\backslash\mathbb H\) has genus one. Its punctured fundamental group is free on two generators.

The differential \(\eta(\tau)^4d\tau\) has character \(\chi\), as follows directly from its \(S,T\) transformations. It is therefore invariant under \(\Gamma'\). It has no zero on \(\mathbb H\). At its unique cusp, the local parameter is \(Q\), and

\[
\eta(\tau)^4d\tau
=\frac3{\pi i}E_\eta(Q^6)^4\,dQ.
\tag{11}
\]

Thus it extends as a nowhere-zero holomorphic differential on the compact genus-one surface \(X'\).

The normalized Abel integral (3) identifies \(X'\) with its period torus, taking the cusp to zero. Its period lattice is exactly \(\Lambda\). To check the normalization, the eta transformations give

\[
U(S\tau)=1-U(\tau),\qquad
U(T\tau)=\zeta U(\tau).
\tag{12}
\]

Every affine transformation generated by these two maps has translation part in \(\mathbb Z[\zeta]\). The linear part is \(\chi(\gamma)\), so \(\Gamma'\) acts by translations. The element \(ST^3\in\Gamma'\) translates by one, and its conjugate by \(T\) translates by \(\zeta\). These are periods, and all periods come from \(\Gamma'\). Hence the full period lattice is \(\mathbb Z+\zeta\mathbb Z\).

Removing the cusp identifies

\[
\Gamma'\backslash\mathbb H\simeq(\mathbb C/\Lambda)\setminus\{0\}.
\tag{13}
\]

The lifted Abel map is consequently a universal covering

\[
U:\mathbb H\longrightarrow\mathbb C\setminus\Lambda.
\tag{14}
\]

Its deck group is the kernel of the map from the punctured torus fundamental group to that of the compact torus. That map is abelianization, so the deck group is \([\Gamma',\Gamma']\).

This deck group equals (9). Indeed, in a once-punctured torus the peripheral loop is conjugate, up to orientation, to the commutator of free generators. Here that loop is represented by \(T^6\). Filling the puncture therefore identifies

\[
\langle\!\langle T^6\rangle\!\rangle_{\Gamma'}
=[\Gamma',\Gamma'].
\]

The latter subgroup is characteristic in \(\Gamma'\), and \(\Gamma'\) is characteristic in \(\Gamma\), so it is normal in \(\Gamma\). It contains \(T^6\), giving one inclusion in

\[
N=\langle\!\langle T^6\rangle\!\rangle_\Gamma
=[\Gamma',\Gamma'].
\tag{15}
\]

The reverse inclusion follows because normal closure inside \(\Gamma\) contains normal closure inside \(\Gamma'\). In particular, the normal closure in question is not \(\Gamma'\) itself; its quotient in \(\Gamma'\) is the rank-two translation lattice.

## Descent away from the puncture lattice

Separate invariance under \(N\), together with (14)–(15), gives a unique jointly holomorphic function

\[
G_0:(\mathbb C\setminus\Lambda)^2\longrightarrow\mathbb C,
\qquad K(\tau,w)=G_0(U(\tau),U(w)).
\tag{16}
\]

This is ordinary holomorphic descent under a product of covering maps: local inverse branches define the function, and deck invariance makes the definitions independent of the branches.

For \(\gamma\in\Gamma\), let \(A_\gamma\) be its affine action in (12). Because \(\sigma\) fixes \(S\) and inverts \(T\), the affine action of \(\sigma(\gamma)\) has the conjugate coefficients of \(A_\gamma\). Equation (8) therefore yields

\[
G_0(A_\gamma Z,\overline{A_\gamma}(V))=G_0(Z,V).
\tag{17}
\]

In particular, \(G_0\) has paired lattice periods and the rotation symmetry (5) on its initial domain. The notation \(\overline{A_\gamma}(V)\) means conjugation of the affine coefficients, not of the variable.

## Removal of every puncture

Near the cusp, (3) has expansion

\[
U(\tau)=\mathcal U(Q)=AQ+O(Q^7),
\qquad A=\frac3{2\pi I}\ne0.
\tag{18}
\]

Thus \(\mathcal U\) has a holomorphic local inverse \(Q=Q(Z)\) near zero. Fix \(V_0\notin\Lambda\), and choose a local inverse branch \(w=w(V)\) of the covering map \(U\) near \(V_0\). The formula

\[
G_{\mathrm{ext}}(Z,V)
=B\left(Q(Z),e^{2\pi i w(V)/6}\right)
\tag{19}
\]

is jointly holomorphic for \(Z\) near zero and \(V\) near \(V_0\). For nonzero \(Z\) it agrees with (16), using a sufficiently high cusp lift of \(Q(Z)\). Hence it extends \(G_0\) across \(\{0\}\times(\mathbb C\setminus\Lambda)\). Parameter-uniform holomorphy follows from the explicit formula (19); it is not inferred merely from separate pointwise boundedness.

Paired translations now extend across every vertical puncture. To extend near \((\lambda,V_0)\), use the extension near \((0,V_0-\bar\lambda)\) and set

\[
G_{\mathrm{ext}}(Z,V)
=G_{\mathrm{ext}}(Z-\lambda,V-\bar\lambda).
\]

The second coordinate stays away from the lattice because \(V_0\notin\Lambda\) and \(\bar\lambda\in\Lambda\). The analogous argument in the second variable extends across all horizontal punctures. Local extensions agree by uniqueness on their common dense open subset. We obtain a holomorphic function on

\[
\bigl(\mathbb C\times(\mathbb C\setminus\Lambda)\bigr)
\cup\bigl((\mathbb C\setminus\Lambda)\times\mathbb C\bigr)
=\mathbb C^2\setminus(\Lambda\times\Lambda).
\tag{20}
\]

The remaining set \(\Lambda\times\Lambda\) is discrete in complex dimension two. Each of its points is an isolated missing point in a sufficiently small polydisk. Hartogs' removable-point theorem extends the function across it, without a boundedness assumption at the intersection. The extensions are unique and agree, giving the entire function \(G\) in (4). Its symmetries extend from (17) by the identity theorem.

## Converse and arithmetic boundary

Given an entire \(G\) satisfying (5), compose it with \(\mathcal U(Q),\mathcal U(W)\) and multiply by the normalized eta products. The result is holomorphic on the full unit bidisk. Its Taylor series has indices \(r,s\ge0\), and the rotation symmetry forces \(r-s\in6\mathbb Z\). The corresponding labels are exactly (6); they have integer spin, satisfy purity, and obey \(p+q\in1/12+(1/3)\mathbb Z\). Bidisk Cauchy estimates give all-temperature absolute convergence. The two generators in (12), together with (5), prove full modular invariance. Local finiteness follows from the integer pair \((r,s)\).

The coordinate \(\mathcal U\) and the normalized eta factors have real Taylor coefficients and invertible leading terms. Their formal substitution is therefore invertible over \(\mathbb R\), proving the stated equivalence of the two reality conditions.

If the original spectral coefficients are integers, the coefficients of \(B(Q,W)\) in (7) are integers as well, because both reciprocal eta products lie in \(\mathbb Z[[Q,W]]\). This is a statement about the pulled-back coordinates \(Q,W\); it does not say that the Taylor coefficients of \(G(Z,V)\) are integers. The descent itself establishes that the entire-kernel representation imposes no additional ansatz restriction for the energy grid in (2).

## Integer corollary

Assume additionally \(d(p,q)\in\mathbb Z\). To match the arithmetic normalization of [elliptic.md](elliptic.md), put

\[
U_0(\tau)=\frac{\pi i}{3}\int_{i\infty}^{\tau}\eta(s)^4\,ds,
\qquad U(\tau)=A U_0(\tau),\qquad A=\frac3{2\pi I},
\]

and define the entire kernel \(\mathcal G(u,v)=G(Au,Av)\). Equation (4) becomes

\[
\Theta(\tau,w)=\eta(\tau)\eta(w)
\mathcal G(U_0(\tau),U_0(w)).
\]

The spectral pair \((r,s)\) in (6) determines \((p,q)\) injectively, so integrality of the spectrum is exactly integrality of the normalized \(Q,W\) coefficient array needed by the elliptic integrality theorem. That separately reviewed theorem makes \(\mathcal G\), and hence \(G\), a constant integer. Therefore

\[
\Theta(\tau,w)=C\eta(\tau)\eta(w),\qquad
\mathcal F(\tau)=C\sqrt y\,|\eta(\tau)|^2,
\qquad C\in\mathbb Z.
\tag{21}
\]

The scalar coefficient at \(E=1/12\) is \(C\), so identically zero scalar sector forces \(C=0\). Neither finite separation rank nor an extra positive-gap assumption is used: purity and this grid already imply \(p,q\ge1/24\). The claim remains restricted to \(E\in1/12+(1/3)\mathbb Z\); it is not a classification for arbitrary finite phase sets or offsets.

## Source and review

The group and covering facts have been derived above from the modular presentation, cusp count, the genus-one Abel map, and the punctured-torus fundamental group. As a primary reference for the same modular commutator quotient, see Knibbeler–Lombardo–Veselov, [*Automorphic Lie Algebras and Modular Forms*, Section 8](https://arxiv.org/abs/2002.09388), which identifies it as the once-punctured equianharmonic torus. The eta transformation input is stated in [DLMF §23.18](https://dlmf.nist.gov/23.18); its proof is also available in [Kong–Teo](https://arxiv.org/abs/2302.03280).

The independent [full-file review](descent-review.md) passes the descent, converse, and integer-corollary interface. It checks the index, cusp width, genus, normalized period lattice, equality of the two normal closures, and the joint puncture-removal argument including the Hartogs step. The descent proof itself invokes no finite-dimensionality or arithmetic algebraization theorem; the integer corollary uses the separately reviewed elliptic integrality theorem.
