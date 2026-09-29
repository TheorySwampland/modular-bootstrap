# Independent unary-theta review

**Verdict: passed within the stated finite rational unary-theta ansatz.** The proof in [theta-note.md](theta-note.md) establishes that every fully modular invariant finite sum of rational unary-theta bilinears is a finite complex linear combination of circle Narain theta functions. Mixed left and right levels, complex coefficients, and function-level theta identities are included. No positivity, integrality, or classification of general discrete modular spectra is assumed.

## Invariant reduction

For a block with levels \(N,M\), the discriminant module is \(D_{N,M}=D_N\oplus(-D_M)\), where \(D_N=\mathbb Z/(2N)\) has quadratic form \(r^2/(4N)\). Its signature is zero. The factor \(\sqrt y\) cancels the theta product's modular weight. Finitely many such blocks factor through a common finite quotient, so averaging their coefficient vectors projects onto invariant coefficients and preserves the represented function whenever that function is already invariant. This argument uses equivariance, not injectivity, and therefore remains valid when dependencies occur within or between blocks.

Every prime-primary component of \(D_{N,M}\) has at most two generators and even signature. For odd primes, the local signature of a finite quadratic module is even. At the prime 2, each \(D_N\) contributes a cyclic odd-type component: writing \(N=2^a n\) with \(n\) odd, its quadratic form on a generator is \(n/2^{a+2}\), of odd signature. The difference of the two local signatures is consequently even. Thus the local hypotheses of Müller–Scheithauer apply.

The table preceding their Theorem 7.9 lists nontrivial fundamental modules with at least three generators at odd primes and four at the prime 2. An isotropic subquotient \(H^\perp/H\) of a finite abelian prime-power group with at most two generators still has at most two generators. None of those nontrivial fundamental modules can therefore occur. The only possible lifts are from the trivial module, which requires \(H^\perp=H\). Prime-by-prime factorization then gives precisely the span of characteristic vectors of self-dual isotropic subgroups; if there are none, the invariant space vanishes. This checks the mixed-level extension directly against [Müller–Scheithauer, Theorem 7.9 and its preceding table](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/invariants.pdf).

## Lattice normalization

The inverse image of such a subgroup in \(L_N^*\oplus L_M^*\) is an even unimodular lattice of signature \((1,1)\). The note's elementary null-basis argument is correct: the Gram discriminant is one, a primitive integral null vector has an integral pairing-one partner by unimodularity, and subtracting half that partner's norm times the null vector makes the partner null. The resulting determinant is \(-1\), so the two vectors form the whole lattice.

With the fixed left and right axes, the resulting basis can be written

\[
v=\frac{(1,1)}{\sqrt2R},\qquad w=\frac{R(1,-1)}{\sqrt2},\qquad (v,w)=1.
\]

For \(mv+nw\), the conventions \(E=(p_L^2+p_R^2)/2\) and \(J=(p_L^2-p_R^2)/2\) give exactly

\[
E=\frac{m^2/R^2+n^2R^2}{2},\qquad J=mn.
\]

There is no missing factor in the circle theta function. The necessary mixed-level condition \(NM\) square also follows from \(|H|^2=4NM\).

## Scalar injection

Normalize radii by \(R\leftrightarrow1/R\) and combine duplicates. In a nonzero finite combination whose largest radius is \(R_*>1\), the scalar at \(E=1/(2R_*^2)\) has coefficient \(2\lambda_{R_*}\ne0\). Every smaller radius starts its momentum scalar tower above that energy, and winding scalar energy is at least \(1/2\). If only radius 1 remains, the scalar at \(E=1/2\) has coefficient \(4\lambda_1\ne0\). Hence vanishing of all positive-energy scalar coefficients forces the whole combination to vanish, even without an origin condition.

Each circle has origin coefficient one. An origin-free nonzero combination has coefficient sum zero and necessarily includes a radius greater than 1; its exact signed gap is therefore strictly below \(1/2\). Parity invariance follows termwise from reversing either integer circle coordinate. These conclusions hold for complex coefficients as well as real signed coefficients.

## Scope check

The periodic rational-unary embedding is exact. For a period multiple \(K\) with \(\alpha K\in\mathbb Z\), put \(N=\alpha K^2\) and \(r=2\alpha K n\). Then

\[
\frac{(r+2N\ell)^2}{4N}=\alpha(n+K\ell)^2,
\]

so each residue-class series is the claimed theta component. A rational shift is handled by clearing its denominator and restricting the resulting integer variable to a residue class.

The proof does not establish a unary-theta representation for arbitrary homogeneous modular spectra, does not address arbitrary infinite theta sums, and does not settle the general scalar-free discrete-spectrum question. Small-level commutant computations supplied an additional consistency check only; the theorem and this review do not depend on them or on a representation-dimension formula.
