# Gram reduction and finite physical certificate

The preceding threshold and geometry batch was committed as 0fe66fa. This batch makes the exact physical moment construction computable through a positive Gram matrix and certifies the selected growing-band profile at a concrete finite scale.

## Analytic reduction

The [Gram theorem](../output/physical-cost-gram.md) proves polynomial equivalence between the exact weighted L¹ dual cost and the quadratic source norm. A local positive-cardinal derivative estimate controls every physical linear combination, including exponentially accurate cancellation. The Gram norm consequently has the same logarithmic rates as the original cost.

The theorem also bounds replacement of the full source by its explicit denominator-one part in the dual norm. For finite parameters, a sharper componentwise remainder estimate uses only the inverse Gram diagonal. An explicit Riesz profile matches the actual source and has norm at most √(3M) times its quadratic norm. Because M grows polynomially, this formula retains the known N = floor(a/16) exponent below −3/80.

The complete [independent review](physical-cost-gram-review.md) covers all equations, including the actual-source coefficient correction. Eight exact rational comparisons are retained in a separate checker and certificate.

## Finite calculation

The [finite-scale result](../output/physical-cost-certificate.md) certifies actual all-spin vacuum-source moments at a = 200:

* Five moments, orders 32–36: explicit relative profile norm below 2.61133 × 10⁻¹⁴.
* Thirteen moments, orders 32–44: explicit relative profile norm below 3.2990 × 10⁻⁴.

The latter reaches N = floor(a/16). The two runs used 115 and 351 validated integrals, respectively. The source vector includes every ordinary spin row through the gap, with exact regularized endpoints and parity. The full-source remainder is bounded, not discarded.

The matrix data initially exposed a serialization problem: fifty printed digits did not preserve the thirteen-moment matrix's certified invertibility. The final run saves working precision plus guard digits, and independent 768-bit raw-data replay passes. The [computation review](physical-cost-pilot-review.md) records this correction and the final artifact hashes. The [source evaluator note](vacuum-source-evaluator.md) retains a separate normalization and endpoint audit.

## Next quantitative task

The cheap profile is now a specific finite-dimensional formula, rather than only an existence statement from duality. It has not been shown to meet the complete Schur-energy cap or the true threshold equation. The active investigation must estimate these quantities for the actual profile or find a corrected profile retaining its reserve margin.

The finite results do not improve the κ bracket and do not establish a large-a rate from two samples. The analytic growing-family result and the finite certificates remain separate evidence. No spectrum, complete modular repair or threshold evaluation was produced.

Concurrent repository documentation commits were present during this batch. All edits and staged paths remain confined to this research unit.
