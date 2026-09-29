# Infinite chiral coefficient signature

Every exact target spectrum with a positive shifted gap has infinitely many positive and negative directions in the symmetric part of its chiral coefficient matrix. This excludes a positive Gram construction and, more generally, a Gram construction with only finitely many negative channels. The proof uses the positive lightcone density, the gap, and integer spin; it does not assume parity or a finite-dimensional modular representation.

This is a restriction on a construction mechanism. Negative directions of this auxiliary coefficient matrix do not mean negative primary multiplicities or negative physical norms. No target spectrum, improved κ bound, or endpoint claim follows.

## Coefficient form

Fix an exact spectrum from [the problem](../../input/problem.md), at a>0, with shifted gap b>0. Write

\[
x=h-a/2\ge0,\qquad y=\bar h-a/2\ge0,
\qquad E=x+y\ge b,\qquad x-y\in\mathbb Z.
\]

Let X be the union of its left and right shifted chiral weights. It is countable, although it need not be locally finite. Collect coincident primaries and define the nonvacuum coefficient matrix

\[
M_{xy}=\sum_{\alpha:\,(x_\alpha,y_\alpha)=(x,y)}d_\alpha
\quad(x,y\in X),
\]

with value zero at an absent pair. Each entry is finite and nonnegative. Integer spin implies

\[
M_{xy}=0\quad\text{if }x-y\notin\mathbb Z.
\tag{1}
\]

No symmetry of M is presumed. Define its real symmetric part and quadratic form on finitely supported real vectors by

\[
S_{xy}=\frac{M_{xy}+M_{yx}}2,
\qquad
Q(v)=\sum_{x,y\in X}S_{xy}v_xv_y
=\sum_{x,y\in X}M_{xy}v_xv_y.
\tag{2}
\]

Only finitely many summands occur for each such v. No bounded-operator realization on an infinite Hilbert space is needed. The positive and negative indices mean the suprema of those indices over all finite coordinate compressions, equivalently the largest dimensions of positive-definite and negative-definite subspaces of this algebraic form.

## Lightcone input

The independently reviewed [chiral-density theorem](../chiral-spectrum/REPORT.md) proves the following property of every exact target:

> For every nonempty open interval I contained in (0,∞), and every finite Y₀, the projection onto x of primaries with x in I and y>Y₀ is dense in I.

The theorem follows from the actual vacuum's strictly positive inverse lightcone Laplace density. It holds at each fixed a>0, requires no parity, and allows the pure boundary. Its [source note](../chiral-spectrum/literature-note.md) relates the density to the established lightcone result; the [independent review](../chiral-spectrum/review.md) verifies the derivation. The argument below uses only this density property, not its quantitative counting asymptotic.

## Signature theorem

**Theorem.** For every positive integer N and every finite Y₀, a 2N-coordinate compression of S has exactly N positive and N negative eigenvalues. Its coordinates can be chosen as pairs (xᵢ,yᵢ), with all xᵢ in any prescribed nonempty open interval I⊂(0,b/2) of length less than one, and all yᵢ>Y₀. In particular, both indices of Q are infinite.

**Proof.** Increase Y₀ if necessary so that it exceeds the upper endpoint of I. The density input supplies N distinct occupied left chiral weights x₁,…,x_N in I, each with an incident primary (xᵢ,yᵢ) satisfying yᵢ>Y₀. Thus

\[
M_{x_i y_i}>0,\qquad y_i-x_i\in\mathbb Z.
\tag{3}
\]

Distinct xᵢ in an interval of length less than one are inequivalent modulo integers. The 2N selected coordinates are all distinct: the yᵢ lie outside I, and equality of two yᵢ would force equality modulo integers of their xᵢ. Equation (1) also makes every matrix entry between different selected pairs vanish, since each pair belongs to its own fractional class.

The gap gives M_{xᵢxᵢ}=0, because 2xᵢ<b. The compression is therefore block diagonal with blocks

\[
B_i=
\begin{pmatrix}
0&s_i\\
s_i&d_i
\end{pmatrix},
\qquad
s_i=\frac{M_{x_i y_i}+M_{y_i x_i}}2>0,
\quad d_i=M_{y_i y_i}\ge0.
\tag{4}
\]

Each block has determinant −sᵢ²<0. Its two eigenvalues

\[
\frac{d_i\pm\sqrt{d_i^2+4s_i^2}}2
\]

have opposite signs. Summing the block inertias proves the assertion. The choices of N and Y₀ were arbitrary. ∎

For a target with integer multiplicities, sᵢ≥1/2. There is no asserted uniform lower bound on the magnitude of the negative eigenvalue: dᵢ can grow without bound. The theorem concerns index, not a uniform spectral gap for Q.

The proof also applies to positive real coefficients whenever the same chiral-density and positive-gap hypotheses hold. Integrality is used only for the optional bound sᵢ≥1/2, while integer spin is essential to the disjoint-block argument.

## Consequence for a Gram construction

A positive semidefinite kernel G on X has nonnegative quadratic form on every finite coordinate set. Suppose a proposed construction represents

\[
S=G_+-G_-,
\tag{5}
\]

where both kernels are positive semidefinite and G₋ has finite rank r. On every finite compression, its null space has codimension at most r, and the form of S is nonnegative there. Hence S has at most r negative directions, contradicting the theorem. Similarly, G₊ cannot have finite rank.

In particular, neither a positive Hilbert-space Gram kernel nor a representation with finitely many negative feature coordinates can produce the target's symmetric chiral coefficient form, even if the positive feature space is infinite-dimensional. Equivalently, a Pontryagin-space construction of finite negative index is excluded. A finite-rank signed correction to a positive Gram kernel is excluded for the same reason. Including the unique vacuum as one additional character coordinate cannot eliminate the nonvacuum negative compressions.

These statements do not assume that parity averaging preserves integer multiplicities. The form S is an algebraic diagnostic computed from the original integer spectrum; the proof does not treat S as a new integer spectrum. For a parity-invariant target, M=S directly. For a general target, the antisymmetric part drops out of Q, and the same diagnostic still applies.

An indefinite pairing with infinitely many negative directions remains outside the obstruction. So do general asymmetric left/right coefficient constructions without a Gram representation. Entrywise positivity and positive semidefiniteness are different requirements; the target imposes the first and does not impose the second.

## Scope and review

The theorem is a direct consequence of an already established physical lightcone property and elementary finite matrix inertia. It strengthens the positive-Gram screening by requiring infinitely many negative directions, visible at arbitrarily large opposite-chiral weight. It does not improve the κ interval, constrain a to an arithmetic set, or settle existence.

The [independent review](review.md) checks the fractional-class decomposition, both inertia statements, and the parity distinction.
