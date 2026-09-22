# A computable compressed integer quadrature selector

Status: **proved abstract component; not yet instantiated on a modular-construction cell**. The missing application input is a certified moment oracle, exact positive integer mass, and the numerical reserve bound (1) for each actual signed cell. No numerical modular kernel, inverse constant, or counterexample is certified by this note.

This note extends the imported review's signed-cell lemma without changing the baseline. The only existence input from outside this note is Kane, *Small Designs for Path Connected Spaces and Path Connected Homogeneous Spaces*, [arXiv:1112.4900v3, Proposition 20](https://arxiv.org/html/1112.4900v3#S6), with the prescribed count and repeated-node convention in Section 2. The primary source was read on 2026-09-13. The reservation, compression, strict certificate, and algorithmic proofs below are supplied here.

## 1. Input contract and strengthened reserve

An actual spin-j cell has computable endpoints x_-<x_+ in the square-root coordinate x=sqrt(E-|j|). Put t=(x-x_-)/(x_+-x_-). The input consists of:

* an integer k>=1 and the **exact integer** M=L(1)>0;
* rational enclosing oracles for ell_r=L(t^r), 1<=r<=k, of any requested absolute accuracy;
* a proof, valid for every nonnegative polynomial p of degree at most k on [0,1], that

  L(p) >= beta Var(p; [0,1]),  beta > k+1/2.                 (1)

Affine change of variable preserves degree and total variation. The functional may originate from a signed measure. No positivity of that measure is assumed. Scalar zero-energy atoms, modular constants, and retained theta atoms are not included in this functional.

The stronger beta bound is deliberate. The imported lemma only needs beta>1/2 for existence. Its displayed initial and tail estimates are exponential divided by fixed powers of k and the energy, and imply beta/k tends to infinity in the required large-a ranges. Thus (1) is compatible with that argument, but its **finite-a** verification remains an obligation. The bare assertion beta tends to infinity with growing k is insufficient.

The k=0 case is immediate: use one chosen computable point with multiplicity M. A zero-width cell would need a separate consistency check and is excluded here.

## 2. Reserving a nonsingular interior block

Set s_i=i/(k+1), i=1,...,k, and define R=L-sum_i ev_(s_i). Applying (1) to t and 1-t gives M>=2 beta, hence N=M-k is a positive integer. For p>=0, let a=min p and q=p-a. Since 0<=q(s_i)<=Var(p),

  R(p) >= (M-k)a + (beta-k) Var(p).                        (2)

This is strictly positive for every nonzero nonnegative p: a positive constant has the first positive term; a nonconstant polynomial has positive variation and the second term is positive. In particular R/N has a positive representing probability measure on [0,1]. To prove this last fact, separate its normalized moment vector from the compact convex hull of the moment curve if it were outside; the separating polynomial contradicts positivity. Caratheodory supplies a finite positive representing measure, used only for this existence argument.

Equation (2) gives the interval-design variation ratio at most N/(beta-k)<2N. Kane Proposition 20 therefore supplies exactly N unit nodes representing R. Appending the k reserved nodes supplies a design for L. The derivative with respect to the reserved nodes is

  J_(r,i)=r s_i^(r-1),  1<=r,i<=k.                         (3)

Its determinant is k! times the nonzero Vandermonde determinant of the distinct s_i. The actual signed-cell reserve has therefore produced the rank and interior hypotheses; these are not presumed from a floating-point fit.

## 3. Compression of an equal-weight design

**Lemma.** If a degree-k moment vector has a representation by N unit nodes on [0,1], it has one with at most k+2 distinct locations, each with a positive integer multiplicity.

**Proof.** The set of representing N-tuples is a nonempty compact subset of [0,1]^N. Minimize sum_i z_i^(k+1) on it. Freeze all coordinates of a minimizer that equal 0 or 1. If there were more than k distinct interior locations, the degree-1,...,k moment map on the remaining coordinates would have rank k by the Vandermonde determinant. In a sufficiently small open neighborhood none of these remaining coordinates reaches the boundary. The Lagrange multiplier rule therefore applies. For each interior coordinate z,

  (k+1) z^k - sum_(r=1)^k lambda_r r z^(r-1) = 0.

This nonzero polynomial of degree k cannot have more than k distinct roots. That is a contradiction. There are at most k interior locations and the two endpoints. Grouping repeated coordinates proves the lemma. QED.

The minimizer is used **only to prove existence of compressed certificates**. The algorithm does not select or compute an arbitrary minimizer. Apply the lemma to the residual R from Section 2, retaining at most k+2 locations z_h with integer counts n_h and sum n_h=N. Their multiplicities can be stored in binary even when N is astronomical.

## 4. A fixed rational contraction certificate

Compute the rational inverse A=J^(-1), D=||A||_infinity, H=k^2(k-1), and

  rho = min(1/[4(k+1)], 1/[4DH]) if H>0,
  rho = 1/[4(k+1)]                         if H=0,
  q = DH rho <= 1/4.                                           (4)

The cube C={u: ||u-s||_infinity<=rho} lies strictly inside (0,1)^k; its coordinate intervals are disjoint. For rational residual locations v_h in [0,1] and positive integer counts n_h summing to N, put

  F_r(u) = sum_(i=1)^k u_i^r + sum_h n_h v_h^r - ell_r.

Accept the candidate if an enclosing computation proves

  ||A F(s)||_infinity < rho/2.                                (5)

Every quantity in this test apart from the input moments is rational. For u in C the infinity norm of the difference between F'(u) and J is at most H rho: each row is bounded by k r(r-1)rho, using |v^(r-1)-w^(r-1)|<=(r-1)|v-w| on [0,1]. Thus T(u)=u-AF(u) has derivative norm at most q. Also

  ||T(u)-s|| <= ||AF(s)|| + q rho < 3rho/4.

The cube is complete and T is a contraction from C into C. Iteration proves existence and uniqueness of a zero u* in C, with all k coordinates strictly interior and distinct. The resulting exact quadrature is

  Q = sum_(i=1)^k delta_(u_i*) + sum_h n_h delta_(v_h).          (6)

Its mass is exactly k+N=M. It has at most 2k+2 distinct locations. Coincidences with rational locations simply add positive integer multiplicities; deciding equality is unnecessary for storing or evaluating this finite list. No noninteger weight appears in (6).

## 5. Explicit finite search and termination

This is a total algorithm on inputs satisfying Section 1, not a compact-choice instruction. Set

  Qgrid = max(1, ceil(8 D N k/rho)).                            (7)

Enumerate, in a fixed lexicographic order, t=1,...,min(k+2,N,Qgrid+1), strictly increasing t-tuples of integers in [0,Qgrid], and positive integer compositions n_1+...+n_t=N. Set v_h to its integer divided by Qgrid. Test (5), using moment intervals whose half-width is at most rho/(16D), and accept only if their propagated upper bound is strictly less than rho/2.

For termination, take the compressed residual design proved in Section 3 and round its locations to the nearest grid point. Coincidences merge counts; there remain at most k+2 locations. Since |v^r-z^r|<=r|v-z|, the exact moment error at the reserved center is bounded by Nk/Qgrid. Consequently ||AF(s)||<=DNk/Qgrid<=rho/8. The oracle enclosure contributes at most rho/16 to this bound. This candidate is accepted with room to spare. Every failed test may be rejected at the stated **fixed precision**; no equality decision or endlessly refined unsuccessful candidate is required. The enumeration is finite and contains a successful candidate.

Rounding is only an initializer. Its moment error is corrected exactly by the unique zero in Section 4. The proof covers computable transcendental target moments; no algebraic-number assumption has been used.

A practical deterministic implementation can try cheap initializers before the exhaustive fallback. Every initializer must pass precisely the same certificate. The fallback is expensive, but cannot hang on an equality test. The supplied code exposes a lazy finite candidate enumeration and avoids allocating an array of M nodes.

## 6. Arbitrary-precision representation of the exact nodes

Store the moment-oracle identity, exact mass and degree, rational s,A,rho, rational residual locations and binary counts, and strict certificate (5). This is a defining-equation representation of u*.

Here is an enclosure algorithm with a convergence proof. Starting at c_0=s, e_0=rho, evaluate the moments to errors epsilon_n and round each approximate T(c_n) to dyadic rationals with error delta_n. Choose

  D epsilon_n + delta_n <= rho 2^(-n)/16,
  e_(n+1) = q e_n + D epsilon_n + delta_n.

The approximate iterates stay inside C because the exact map lands in its central 3/4 and the arithmetic perturbation is at most rho/16. Induction gives ||c_n-u*||<=e_n. As q<=1/4 and the additive error decays geometrically, e_n tends effectively to zero. Stop when 2e_n is smaller than the requested interval width. Rounding intermediate iterates avoids uncontrolled growth of exact-rational denominators.

An independent a posteriori enclosure check is also available. For any rational c in C, use interval moments to bound b>=||AF(c)||. Contraction and the known zero imply

  ||c-u*|| <= b/(1-q).                                       (8)

Equation (8), together with the original cube certificate, verifies a printed enclosure without trusting the iteration history. It is not a residual-only existence claim: existence, uniqueness, interior containment, and the derivative bound have already been proved on C.

Returning to an actual cell, x_i=x_-+(x_+-x_-)u_i and E_i=|j|+x_i^2 are computable with arbitrary-precision enclosures. At a query cutoff intersecting an enclosure, this selector returns an explicit **boundary-undecided** entry and continues refinement on request. Exact equality of a general computable node with an arbitrary computable cutoff is not decidable in general. A caller promising a complete strict prefix must provide a separation certificate or accept such boundary entries; the global scheduler and output protocol must handle this explicitly.

## 7. Cost before allocation

All bounds below concern this selector, not the still-uncomputed modular moments. The naive expanded design has M coordinates and costs at least Omega(M) storage. Formula (6) needs at most 2k+2 locations, k nonlinear unknowns, and at most k+2 binary integer counts.

The inverse has the coefficient formula A_(i,r)=[t^(r-1)] prod_(j!=i)(t-s_j)/(s_i-s_j), divided by r. Hence

  D <= [2(k+1)]^(k-1),
  log(1/rho) = O(k log(k+1)),
  log Qgrid = log(N+1) + O(k log(k+1)).

These are deliberately loose bounds. The code computes D exactly. A search candidate stores O(k log(N+1)+k log Qgrid) bits for locations and counts, plus the polynomial-size exact matrix. Arithmetic with powers costs additional factors of k in bit lengths. The moment oracle needs absolute precision with O(k log(k+1)) fractional bits for the initial search; because moments can have magnitude M, representing them also needs O(log M) integer bits. Refined node enclosures need O(p+k log(k+1)) fractional bits for p-bit output, with moment magnitudes and actual oracle cost treated separately.

A crude candidate bound is

  sum_(t=1)^(k+2) binom(Qgrid+1,t) binom(N-1,t-1)
  <= (k+2)(Qgrid+1)^(k+2)(N+1)^(k+1).

This can be infeasible. Binary multiplicity compression solves the storage and noncomputable-choice obstacles; it does **not** establish a practical polynomial-time solver. Estimating actual k, log M, and moment-oracle cost is mandatory before running the fallback. Interior-grid initializers, rational approximation of auxiliary quadrature, and local numerical fitting can accelerate the search, but never replace its rational certificate.

## 8. Reproducible signed-moment exercise and limits

`src/integer_selector.py` implements rational certificate checks, exact matrix inversion, a lazy finite-grid search, and enclosure refinement. Its default demonstration uses the signed continuous measure

  dL(t)=64[1+2 cos(2 pi t)] dt, 0<=t<=1,  k=2.

This density is negative near t=1/2. Its moments are ell_0=64, ell_1=32 and ell_2=64(1/3+1/pi^2). Integration by parts gives these formulas. They equal the moments through degree two of the positive auxiliary measure

  64(1-6/pi^2) dt + (192/pi^2)(delta_0+delta_1).

For every nonnegative quadratic p, Simpson's identity and the quadratic interpolation derivative give Var(p)<=(15/2) int_0^1 p(t)dt. Indeed the integrals of the absolute derivative basis functions at 0,1/2,1 are 5/4,2,5/4; Simpson gives p(0)+4p(1/2)+p(1)=6 int p. Since pi^2>9, the reserve exceeds 128/45>5/2. Thus the demonstration meets **the actual signed-functional hypothesis of the theorem**, including its stronger rank reserve, but its moments are **not from the modular construction**.

The cheap initializer uses rational residual locations 64437/1000000 and 935563/1000000, each of multiplicity 31. The two reserved nodes each have multiplicity one and are corrected exactly via their defining moment equations. Pi is enclosed with rational alternating-series bounds and Machin's identity. The identity follows directly by the tangent addition formula: tan(4 arctan(1/5)-arctan(1/239))=1, with that angle in (0,pi/2).

Commands (from the repository root):

```
python3 notes/research/conjecture-d/construction/src/integer_selector.py --demo --bits 80 --output notes/research/conjecture-d/construction/certificates/integer-selector-demo.json
python3 notes/research/conjecture-d/construction/src/integer_selector.py --verify notes/research/conjecture-d/construction/certificates/integer-selector-demo.json
python3 notes/research/conjecture-d/construction/src/integer_selector.py --independent-verify notes/research/conjecture-d/construction/certificates/integer-selector-demo.json --output notes/research/conjecture-d/construction/certificates/integer-selector-independent-verification.json
python3 notes/research/conjecture-d/construction/src/integer_selector.py --self-test
```

The demonstration certificate, its replay, and a small finite-search test are implementation checks. A second verifier independently eliminates the two unknown nodes using their sum and a quadratic discriminant, encloses the square root by rational bisection, and proves containment in the published 80-bit intervals. It does not use the contraction iteration. The general termination proof is Sections 2-5. Applying it to Conjecture D still requires the certified kernel/inverse/anchor pipeline, endpoint and moment oracles, numerical reserve constants, finite-a parameter bounds, effective scheduling, and a complete modular-output tail. This note alone is not an explicit counterexample.

## 9. Eventual reserve for the displayed construction estimates

This section establishes a growth implication of the imported estimates; it does not certify their unknown constants or applicability threshold.

For initial cells, write U=R_init kappa a and d0=sqrt(R_init kappa)>0. With k=floor(a d0), the review's lower bound gives

  beta/(k+1) >= c exp[(4-log 6)a d0]/(1+a d0)^5 -> infinity.

Here 4-log 6>0. Once the underlying estimate is valid, a sufficient numerical inequality is c exp[(4-log 6)a d0]>(1+a d0)^5. This implies beta>k+1>k+1/2. Its left-to-right log ratio is increasing once (4-log 6)d0>5d0/(1+a d0).

For tail cells, k=ceil(K_*(a+L)), L>=T=R0 kappa a. The review gives

  beta/(k+1) >= c exp[8sqrt(aL)]/[(L+1)(k+1)^11].

Assume a+L>=1 and L>=1. Then k+1<=C_K(a+L), C_K=K_*+2, and a+L<=(1+1/(R0 kappa))L. Hence

  beta/(k+1) >= c' exp[8sqrt(aL)]/L^12,
  c'=c/[2 C_K^11 (1+1/(R0 kappa))^11].

The logarithmic derivative in L is (4sqrt(aL)-12)/L. It is positive on L>=T once a sqrt(R0 kappa)>3. The uniform lower bound is therefore c' exp[8a sqrt(R0 kappa)]/(R0 kappa a)^12, which tends to infinity. A sufficient explicit check, conditional on the certified tail-estimate constants and threshold, is that this last quantity exceed one. No comparison of infinitely many cells is needed.

## 10. Selecting an integer-mass endpoint without a floor oracle

Let f(V) be the computable cumulative signed-cell mass on a movable endpoint interval [u,v]. Suppose the construction has certified that f is continuous and strictly increasing there, f(v)-f(u)>1, and f(u)>0. The density may have integrable jumps; strict increase is what matters. These are the precise endpoint hypotheses used here.

Compute shrinking rational enclosures [a_-,a_+] for f(u) and [b_-,b_+] for f(v). Search their rational interior interval (a_+,b_-) for a positive integer M. Its width eventually exceeds one, so such an M is eventually found, and the strict inequalities f(u)<M<f(v) are certified. The floor of a rational endpoint is ordinary integer arithmetic and harmless; the algorithm never asks for the floor of an unknown computable real. One can equally enumerate positive integers and retain the first strict certified bracket.

There is a unique V* in (u,v) with f(V*)=M. To compute V*, enumerate rational pairs l<r strictly inside (u,v), of width below 2^(-p), and certify f(l)<M<f(r). Strict comparisons are semidecidable using the moment/integration oracle. Dovetail the comparison tests; do not wait forever on one pair whose endpoint may equal V*. Strict monotonicity and continuity guarantee arbitrarily small successful rational brackets around V*, so the dovetail terminates for every p. Intersect accepted brackets with earlier brackets if nested output is desired. This supplies a computable exact endpoint even when V* is transcendental or rational and equal to an obvious bisection midpoint.

The positivity hypothesis f(u)>0 follows in actual cells from a strict positive-functional bound at the left endpoint of the movable interval. More quantitatively, a reserve bound for both affine polynomials t and 1-t gives f(u)>=2 beta>0 before making the mass integer. If only non-strict monotonicity were available, the unique-root proof above would not apply; it must not be silently assumed.
