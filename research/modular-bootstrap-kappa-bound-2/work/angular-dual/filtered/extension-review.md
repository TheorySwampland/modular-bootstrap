# Independent review of the polynomial extension

Date: 2026-09-29. Reviewer: `cold_pair/raw_review`. Reviewed the complete [report](REPORT.md), including its final polynomial and third-cusp extensions, against the defining [third-cusp kernel](../cusp/REPORT.md).

**Verdict: the theorem and both extensions pass.** The final verifier was independently replayed with exit zero, including its supplementary exact diagonal Bell-polynomial checks at degrees two, four, six, and eight. The general extensions were checked analytically; these finite-degree checks do not replace the arbitrary-degree proof.

## Proof check

* For the parity extension, each nonzero real polynomial nonnegative on every signed odd integer and having the common odd root has even degree at least two and positive leading coefficient. The physical coefficient vanishes at the common-root spin; it also vanishes at spin zero because the projector vanishes.
* At an asymmetric pair, the unique highest radial degree is the full polynomial degree, with positive coefficient as in equation (6). At a symmetric pair, every odd logarithmic derivative is bounded in the radial parameter and every even logarithmic derivative has degree at most one. The unique degree-`k` contribution to derivative order `2k` is the product of `k` second logarithmic derivatives, with multiplicity `(2k - 1)!!`. This proves equation (7), including its sign and stated remainder; lower derivative orders cannot change the leading term.
* Among the terms at the minimum cusp rate, every coefficient of maximal effective degree `M` has sign `(-1)^M`. Asymmetric effective degrees are even; diagonal effective degrees can have either parity. Positive weights and positive constant exponential offsets prevent cancellation. The common-root spin supplies a negative cusp sign when `M` is even; spin zero supplies a positive cusp sign when `M` is odd. The resulting coefficient is strictly negative in either case.
* Different finite polynomial degrees cannot defeat exponential dominance: nonminimal cusp rates are strictly faster, and every zero-cusp rate is at least four times the minimum cusp rate. Negative common-root spins are allowed after taking the radial parameter sufficiently large to preserve strict purity.
* In the mixed second-/third-cusp extension, replace each cusp scale by its positive `rho_q`. The derivative signs remain unchanged, and the cusp prefactors are positive. A common root coprime to six has cosine `-1` at the second cusp and `-1/2` at the third cusp. At spin zero both cosines equal one and both physical projectors vanish. Thus the same effective-degree argument applies, with no temperature-product restriction. A root divisible by three is correctly excluded from this corollary.

The conclusion concerns failure of pointwise primary positivity above any finite gap, not the existence of modular spectra. Finite positive mixtures, the common-root condition, and the specified two cusp identities are essential to the stated scope.

An introductory wording issue was reported and resolved in the reviewed current report: the scalar-or-spin-one description is now explicitly confined to the fixed second-order case, while the general extension uses scalar spin or the common-root spin, which need not equal one. No outstanding issue remains from this review.
