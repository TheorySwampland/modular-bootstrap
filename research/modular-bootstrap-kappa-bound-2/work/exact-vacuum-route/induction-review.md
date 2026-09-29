# Independent induction review

PASS. Lacia independently read [induction.md](induction.md) in full and checked the claims below. The review covers the stated coefficient-covariant vacuum-orbit ansatz; it does not assert nonexistence of a conditionally regularized construction or of target spectra.

* The complete vacuum character transforms under \(T\) by \(e^{-\pi ia-\pi i/12}\). This is a unit-modulus parabolic character for every real \(a\); no finite-order assumption enters.
* The right-coset cocycle, monomial unitary representation, and coefficient covariance are consistent. In the quadratic-form convention \(Q=M^{\mathsf T}\), covariance is exactly \(U_g^*QU_g=Q\).
* A simultaneous finite noninteger limiting cusp always exists. The explicit choice \(p=2/N\), with odd \(N\) sufficiently large, makes each relevant reduced denominator \(2c+Nd\) have absolute value at least two. If \(d=0\), unimodularity gives \(c=\pm1\), so that denominator is already \(\pm2\).
* The [eta transformation formula](https://dlmf.nist.gov/23.18#E5) gives the exact denominator \(|\gamma(\tau+n)+\delta|\,|\eta(\tau)|^2\). The null factor has a nonzero limit at the chosen cusp. Therefore

\[
n|v_a(A(\tau+n))|^2
\longrightarrow
\frac{|1-e^{2\pi i\alpha/\gamma}|^2}
{|\gamma|\,|\eta(\tau)|^2}>0.
\]

* The lower row \((\gamma,\gamma n+\delta)\) proves that the chosen cosets, hence the ordered matrix pairs, are distinct. Covariance keeps their coefficient moduli constant. The resulting absolute subseries is a positive constant times \(1/n\), which proves divergence for every nonzero invariant kernel, regardless of signature or row size.
* The parabolic action fixes the identity coset and has infinite orbits on every other coset. A \(c_0\) identity row consequently has zero off-diagonal entries. Transitivity propagates this to a scalar diagonal matrix.
* A bounded operator has square-summable columns, so the scalar-commutant conclusion follows in the stated transpose convention. An equivariant self-adjoint operator has a bounded commuting resolvent; the scalar-resolvent argument is valid and also rules out an unbounded self-adjoint metric in this Hilbert realization.

The source distinguishes coefficient covariance from invariance only after functional identities. It also distinguishes absolute orbit summability from absolute convergence of a final primary expansion. These scope restrictions are necessary and are retained. No numerical truncation is used in this review.
