# Round-14 self-review and boundaries

This is an author self-review, not an independent external review.

## Analytic checks

- The scalar rank correction is kept before going to the Mellin boundary. The raw Mellin strip is `-1<Re(s)<-1/2`; the combined kernel strip is `-1/2<Re(s)<-1/4`. Neither separate rank integral nor imaginary-axis kernel integral is claimed absolutely convergent.
- The residue of the continued raw transform at s=-1/2 is 12, matching exactly the stated rank correction.
- The zeta quotient is unimodular on the imaginary axis and has removable value one at zero. No Riemann hypothesis is invoked.
- The unitary extension is obtained after the compact-test Mellin argument, not by inserting arbitrary L2 functions into a possibly nonabsolute integral.
- The mixed-spin intertwining is stated after smooth compact output smearing. An unsmoothed column is not assumed to belong to scalar L2.
- Compression does not preserve unitarity. The exact leakage identity explains why the compressed inverse may still be large.
- The scalar inverse cannot be substituted for the full spin-coupled inverse. The Schur-complement inequality is recorded in the correct direction.

## Numerical checks

- Both stored witnesses are interpreted as exact rationals. The mpmath generation/eigenvalue output is not an input to any sign decision.
- The Rayleigh witness is one-sided; it supplies an upper, not lower, bound on the smallest eigenvalue.
- The separate inverse certificate bounds the omitted Jacobi directions and the complete infinite Taylor tail. It uses a full operator residual, not just a finite matrix residual.
- Jacobi basis Gram weights are retained in the Frobenius bounds; nonorthonormal coordinates are not treated as Euclidean ones.
- Taylor remainders use a real derivative bound and the complete totient Dirichlet coefficient, not an assumed decreasing alternating series.
- Integer zeta intervals use an absolute periodic-Bernoulli remainder. Dyadic rounding is outward.
- The concrete operator certificate is scalar cutoff B=2. No extrapolation of it to large B or to all spins is made.
- All prior package files were compared with the input ZIP after replay. Prior arithmetic replay is not a verification of the earlier analytical conclusions.

## What was not achieved

There is no new kappa value, no new asymptotic endpoint, no all-spin inverse improvement, and no evaluated spectrum. The scalar factorization and mixed-spin range identity provide additional actual-kernel structure relevant to the outstanding problem; the quantitative coupled bound remains open in this round.
