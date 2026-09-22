# Round 16 self-audit

This file records an internal mathematical and implementation audit. It is not an independent review or a proof-assistant verification.

## Claim boundary

The new theorem is an upper bound for the actual **scalar** compression on the whole Hilbert space, uniform for B >= 1000. It inherits the scalar Mellin realization of rounds 14–15 and the unconditional reciprocal-zeta theorem explicitly identified in the note. No all-spin inverse improvement or new kappa is claimed. The full-spin rate reduction additionally inherits all-spin positivity and bounded coupling.

## Analytic checks

1. The arithmetic phase's unitary conjugation still does not commute with a physical cutoff. The proof instead uses the nonunitary inverse multiplier and explicitly proves its upper-support preservation for the regularity class of the eigenvectors to which it is applied.
2. Neither the arithmetic multiplier nor its inverse is asserted bounded on all unweighted L2. Both lose 1/64 of a Mellin-Sobolev derivative, with an explicit bound. The new reciprocal-zeta input is unconditional, not an RH hypothesis.
3. The real-space inverse formula is initially identified on Re(s)>0 by absolutely convergent Dirichlet summation. Its L2 boundary is justified with uniform right-half-plane logarithmic growth and integration by parts of the upper-supported input. The removable value at s=0 is retained.
4. An eigenfunction extended by zero has a jump at the upper cutoff. The regularity proof retains that boundary term and uses H^(1/4), below the half-derivative threshold. It does not assert an H^1 zero extension.
5. The entire Hankel function divided by z^3 has a removable singularity at zero. Its low weighted norm uses the factor z^3, rather than integrating an unweighted constant estimate against a singular weight.
6. The Hankel argument is a full-space observability/coercivity proof. A polynomial approximation is a proof device with a retained analytic remainder, not a replacement of the operator by a finite matrix.
7. The scalar eigenvalue case lambda=0 is handled before division. A contradiction excludes it. If the spectral minimum is >=1/2 the upper bound is immediate; otherwise compactness provides the eigenvector used in the proof.
8. Duality gives a lower bound on the norm of the support-preserving transformed vector. The residual norm is controlled by interpolation using the exact global involution identity. These inequalities have the correct direction to give an inverse upper bound.
9. The previous explicit null seed supplies the inverse lower bound only. Combining it with the new upper bound yields a growth scale, not a sharp leading constant.
10. The coupled block convention is consistent: C maps spinning inputs to the whole scalar axis. The lower-right block of the full inverse is the inverse Schur residual. Positivity alone is not used to claim a new quantitative gap for that residual.

## Numeric and provenance checks

Both final precision runs completed with 44 passed rational comparisons. Pi is rounded outward before long rational logarithm operations, and displayed enclosures are rounded outward to a dyadic grid. All pass/fail decisions remain interval inequalities; decimal fields are only displays.

The prior null-witness certificate (11 comparisons) and prior B=2 full scalar inverse certificate were replayed and retained their results. The inherited archive is compared byte-for-byte against its source ZIP. No claim is made that these arithmetic replays independently verify the inherited analytic proofs or that every older verifier was executed in this round.

## Remaining research question

A quantitative bound on the coupled residual

\[
\mathscr S_B=\mathcal G_B+\tfrac12 C^*(I-Q_B)C
\]

or a direct source-specific repair estimate is still needed for a genuine new kappa. The scalar square-root rate removes a possible linear-exponential scalar bottleneck; it does not by itself bound the normalized full-spin threshold functional.
