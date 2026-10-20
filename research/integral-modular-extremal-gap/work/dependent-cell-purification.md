# Dependent purification of actual unit cells

For any finite full-angular physical feature family, the actual unit cells admit a globally correlated rounding in which at most the number of features remain random after a moment-preserving reduction. Its selected-feature covariance is carried entirely by those exceptional cells. A deterministic variant using the continuous cell hulls leaves one fewer exceptional cell.

These are constructive finite-family results. The covariance statement does not control physical features omitted from the reduction. The all-order coupled mechanism is instead recorded in [cell collapse](cell-collapse-homotopy.md).

The [entry](../ENTRY.md) was reread in full. The `polar_lift` helper supplied the kernel-pushing and connected-hull arguments. The input cells and thermal conventions are those of [actual rounding covariance](source-covariance.md).

## Actual feasible product

Let \(\mu_i\) be the consecutive actual unit-mass cells on integer-spin rows \(J_i\). Their bounded hulls are denoted \(I_i\). Fix \(m\) independent real physical kernels and write

$$
\Phi(E,J)=(\phi_1(E,J),\ldots,\phi_m(E,J)).
\tag{1}
$$

Every feature is an exponentially decaying polynomial. Its sum over arbitrary probability measures supported in the original cell hulls converges uniformly: such a measure has row CDF discrepancy at most one from the original input, hence the same uniform thermal tail bound. The set of families \(\lambda=(\lambda_i)\) satisfying

$$
\lambda_i(I_i)=1,\qquad
\sum_i\int\Phi(E,J_i)\,d\lambda_i(E)
=\sum_i\int\Phi(E,J_i)\,d\mu_i(E)
\tag{2}
$$

is therefore a nonempty compact convex subset of the product of the cell probability spaces.

The moment equalities include the actual canonical crossing budgets because the original input is modular. No modularity is imposed on an invented comparison spectrum.

## Finite support excess

**Theorem 1.** There is a feasible family in (2) with

$$
\sum_i\bigl(\#\operatorname{supp}\lambda_i-1\bigr)\le m.
\tag{3}
$$

In particular, at most \(m\) cells are non-Dirac.

Choose an extreme point of the feasible compact convex set. If its total support excess exceeded \(m\), choose finitely many cell support pieces with more than \(m\) independent mass-preserving weight variations. Their feature variations lie in \(\mathbb R^m\), so a nonzero linear combination preserves every feature as well. A sufficiently small positive and negative perturbation preserves nonnegativity, contradicting extremality.

For a non-atomic cell, use disjoint positive-measure support pieces and vary their normalized restrictions. The same argument forces finite support. Thus the finite-support perturbation proof applies without assuming that the original measure is atomic.

For a finite atomic collection, the proof is an algorithm. Form the matrix of cell-mass and feature constraints. A nonzero kernel direction permits two opposite feasible steps; take one until a support weight becomes zero, remove that support point, and continue. Termination occurs when (3) holds.

## Unbiased dependent rounding

For the locally finite discrete input, each bounded original cell has finite atomic support. The preceding algorithm can retain the original cell marginals in expectation.

At a kernel-pushing step, let the largest feasible positive and negative steps be \(t_+\) and \(t_-\). Choose the positive endpoint with probability \(t_-/(t_++t_-)\) and the negative endpoint with probability \(t_+/(t_++t_-)\). The conditional expected weight vector is unchanged, while every cell mass and every selected physical moment is preserved pathwise.

Apply this procedure to the first \(N\) cells, leaving the remaining original cells real. Then pass to a weakly convergent subsequence of the resulting laws on the product of the finite cell simplices. Uniform thermal tails pass the moment equations to the limit. For every finite prefix, the property of support excess at most \(m\) is closed. Therefore the limiting random feasible family has

$$
\mathbb E\lambda_i=\mu_i,\qquad
\sum_i\bigl(\#\operatorname{supp}\lambda_i-1\bigr)\le m
\quad\text{almost surely},
\tag{4}
$$

and satisfies (2) pathwise.

Finally, sample one point independently from each of the at most \(m\) non-Dirac \(\lambda_i\); all other cells are already single points. The resulting \(Q\) has one unit integer atom per original cell, the original spin and gap, uniform thermal tightness, and

$$
\mathbb E Q=\nu.
\tag{5}
$$

The selected-feature defect \(b=\Phi(Q)-\Phi(\nu)\) has conditional mean zero given \(\lambda\). Consequently its exact covariance is

$$
\boxed{
C_\Phi
=\mathbb E\sum_{i:\lambda_i\ {\rm non\text{-}Dirac}}
\operatorname{Cov}_{\lambda_i}(\Phi).
}
\tag{6}
$$

For any fixed real matrix \(W\), put

$$
d_i=\operatorname{diam}
\{W\Phi(E,J_i):E\in\operatorname{supp}\mu_i\}.
\tag{7}
$$

The actual atomic supports are sufficient here. The elementary identity
\(\operatorname{tr}\operatorname{Cov}X
=\frac12\mathbb E\|X-X'\|^2\) gives

$$
\boxed{
\operatorname{tr}(W C_\Phi W^{\mathsf T})
\le\frac12
\sup_{\#S\le m}\sum_{i\in S}d_i^2.
}
\tag{8}
$$

Thus the covariance uses at most \(m\) actual cell diameters, in place of the sum over all independently rounded cells. The locations of the exceptional cells are part of the dependent construction; they are not assumed to be remote or uniformly small.

If the final random derivative Gram has a deterministic lower matrix \(G_-\le G_Q\), then

$$
\mathbb E[b^{\mathsf T}G_Q^{-1}b]
\le
\operatorname{tr}(G_-^{-1}C_\Phi).
\tag{9}
$$

This retains the actual node dependence of \(G_Q\); it does not replace a random inverse by the inverse of its expectation.

## Connected-hull improvement

If nodes may move continuously inside the original cell hulls, the deterministic existence bound improves to

$$
\sum_i\bigl(\#\operatorname{supp}\lambda_i-1\bigr)\le m-1
\qquad(m\ge1).
\tag{10}
$$

Start with the feasible representation from Theorem 1. If its support excess is already below \(m\), there is nothing to do. Otherwise, retain its finitely many exceptional cells. Eliminate any kernel of their cell-mass and moment matrix; either this reduces the excess or leaves a square invertible matrix.

Choose two support points in one exceptional cell and move one continuously along the cell interval toward the other. Solve the square constraint system for its weights along this path. Until a weight first reaches zero or the matrix becomes singular, all weights stay nonnegative and bounded by their cell masses. At a zero weight, remove that point. At a singularity, take the limiting feasible weights and push along a kernel direction until a weight becomes zero. The feature entries are analytic in the moving energy, so bounded weights have a limit at the first singular parameter. At the final collision two columns coincide, so one of these events must occur.

This removes one unit of support excess while preserving every cell mass, hull and selected physical moment. It proves (10). In the scalar case \(m=1\), all cells can therefore be pure while matching that one physical constraint exactly.

The connected-hull reduction need not preserve \(\mathbb E\lambda_i=\mu_i\). It is separate from the unbiased randomized construction in (4)--(8).

## Scope

The scheme gives actual correlated unit-mass choices and preserves any selected finite full-angular block before the last exceptional-cell sampling. Its covariance formula is exact for that selected family.

For an omitted future feature \(\psi\), the conditional mean
\(\sum_i\int\psi\,d\lambda_i\) can itself fluctuate. Its variance must be added to the exceptional-cell covariance, so (6) cannot be reused for all future directions without a new estimate.

Hull confinement also has a concrete limitation: a unit cell lying entirely inside one original atom has a singleton hull. Large multiplicity at that atom supplies many fixed cells, not translation capacity within their hulls. The coupled collapse theorem permits additional admissible center translations and treats their actual derivative frame explicitly.
