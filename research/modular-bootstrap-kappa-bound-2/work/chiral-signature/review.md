# Independent signature review

Date: 2026-09-29. Reviewer: `/root/direct_primal_route`. The full [signature manuscript](REPORT.md) was read independently and compared with the stated [chiral-density input](../chiral-spectrum/REPORT.md). Verdict: all mathematical claims pass under the recorded target hypotheses.

## Selection and support

The lightcone result gives infinitely many distinct occupied left exponents in every nonempty open interval, after any fixed opposite-chiral cutoff. Choosing the interval inside \((0,b/2)\), with length less than one, therefore supplies arbitrarily many distinct \(x_i\) with \(M_{x_i y_i}>0\) and arbitrarily large \(y_i\).

Increasing the cutoff beyond the interval's upper endpoint makes every selected \(y_i\) distinct from every selected \(x_j\). Integer spin gives \(y_i\equiv x_i\pmod1\), while distinct points in this short interval have distinct fractional classes. Hence different pairs have no common coordinate and every cross-pair entry of both \(M\) and \(M^T\) vanishes. This checks the full block decomposition, including entries between two high-weight coordinates.

## Inertia and parity

The positive gap gives \(M_{x_i x_i}=0\). The symmetric block has off-diagonal coefficient \(s_i=(M_{x_i y_i}+M_{y_i x_i})/2>0\), irrespective of whether the reversed primary exists. Its determinant is exactly \(-s_i^2\), so it has one positive and one negative eigenvalue. The 2N-coordinate compression consequently has exactly N of each sign and no zero eigenvalue.

No parity hypothesis enters. Symmetrization is only an algebraic diagnostic, and the manuscript does not claim that it gives another integer spectrum. Integer multiplicity implies \(s_i\ge1/2\), but does not bound the negative eigenvalue away from zero when the other diagonal coefficient grows. The distinction between infinite index and a uniform eigenvalue bound is correctly retained.

## Gram consequence

On any finite coordinate set, a positive semidefinite kernel of rank at most r has a kernel of codimension at most r. Therefore \(G_+-G_-\), with \(G_-\) positive semidefinite of finite rank r, cannot have more than r negative directions. The same argument with signs exchanged treats finite-rank \(G_+\). A general finite-rank signed correction also leaves a nonnegative form on a subspace of bounded codimension. These facts verify the stated exclusion of positive Gram, finite-negative-index, and finite-rank-correction constructions.

Adding a vacuum coordinate cannot remove the already exhibited nonvacuum compressions. Infinite positive and negative feature spaces, or asymmetric constructions without such a Gram representation, remain outside the theorem. Negative directions of this coefficient form are not negative physical multiplicities or norms.

No source modification was needed. This review establishes the construction restriction only; it gives no new κ interval or endpoint conclusion.
