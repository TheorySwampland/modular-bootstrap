# Independent review and source

Review date: 2026-09-29. The work tests Fourier eigenmeasures as a direct homogeneous construction mechanism. It found two scoped obstructions, without claiming a universal κ bound or a new target spectrum.

## Finite completion

The complete original proof of [finite-weil-obstruction.md](finite-weil-obstruction.md) was read independently by `/root/direct_primal_route/review_finite_weil`. The reviewer found no mathematical defect and confirmed:

* Bieker's invariant-vector theorem applies to every discriminant form with a self-dual isotropic subgroup; its scope is not restricted to the paper's later signature-(2,2) application.
* The Weil representation has finite image, permitting averaging even when theta functions are dependent.
* For the original coefficient convention, \(F_c=c^T\Theta\), the averaged vector is \(\bar c=P^Tc\), where \(P=|G|^{-1}\sum_{g\in G}g\). Right invariance of P and symmetry of the S and T matrices show that \(\bar c\) is an ordinary invariant vector. This point received an additional delegated check.
* A self-dual isotropic subgroup lifts to an even unimodular overlattice. The binary Gram determinant is −1, which supplies a primitive rational null line and then an integral null basis, proving the circle parametrization.
* \(L=2\sqrt n\mathbb Z^2\) embeds every BSS periodic coefficient array, including odd n: its dual is \((2\sqrt n)^{-1}\mathbb Z^2\), and the original momentum grid occupies even residue classes.
* The largest normalized radius has a unique first scalar. A nonzero function with zero origin coefficient therefore has exact signed gap \(1/(2R_*^2)<1/2\).

The review requested two wording fixes, both incorporated: the hyperbolic U(n) example is identified as a separate lattice choice, and the gap application explicitly retains its nonzero and zero-origin hypotheses. The BSS introduction was also qualified to sufficiently large n.

After this review, the duplicate finite averaging and null-basis proof was condensed into references to the independently developed [canonical unary-theta proof](../cuspidal-discreteness/theta-note.md). That note also proves the mixed-rational-level case. The present construction application retains the arbitrary real Lorentz-boost extension and the explicit periodic-grid embeddings; condensation added no mathematical claim.

## Separable tensor

The independent reviewer `/root/direct_primal_route/eigenmeasure_gap/tensor_audit` derived the eta rigidity in [tensor-rigidity.md](tensor-rigidity.md) and checked the finite Weil reduction as a separate subtask. Its scalar argument uses the quotient \(g=f/\eta\): the modular character has order dividing six, while the cusp bound \(g^6=O(|q|^{-1/4})\) excludes every possible integer-order pole. Compactness makes g constant.

The parent subagent separately checked removal of quotient singularities at zeros of f, the character relations, the eta expansion, the factor one-half in the even momentum measure, and the shifted gap E=1/12. No tensor factor positivity or periodicity is assumed. Evenness is required only to recover the momentum measure uniquely from its Gaussian transform.

## Primary source

* [Baake–Spindeler–Strungaru, *On eigenmeasures under Fourier transform*, arXiv:2104.06812v2](https://arxiv.org/abs/2104.06812v2), Corollary 7.4: finite periodic Fourier eigenmeasures with growing central holes. The present proofs use this finite result; they do not depend on the infinite-series statement in Theorem 7.5.
* [Bieker, *Invariants for the Weil representation and modular units for orthogonal groups of signature (2,2)*, arXiv:2108.08107v2](https://arxiv.org/html/2108.08107v2), §2.1, Theorem 3.1, and Corollary 4.3: the finite representation, invariant span, and explicit U(n) subgroup basis.
* [Gannon, *WZW commutants, lattices, and level 1 partition functions*, arXiv:hep-th/9209043](https://arxiv.org/pdf/hep-th/9209043), Theorem 2(a), was independently located as an older lattice-spanning result for the theta commutant. It is corroborating context; the recorded proof uses the cleaner Bieker statement.
* [NIST DLMF §23.18](https://dlmf.nist.gov/23.18): Dedekind eta's modular transformation. The tensor-rigidity conclusion is deduced in full in the note.

All source pages were inspected during this task. No computation or truncated numerical search is a premise of either obstruction. No novelty claim is made for the cited classification theorems.
