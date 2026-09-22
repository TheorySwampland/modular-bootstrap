# Source correspondence

Historical mapping for the inherited lean-2 construction, retained as the integer model in Sections 3–8. Current declaration locations are regenerated against the pinned lean-3 baseline in [decl-map.json](decl-map.json); the new Theorem 2.2 construction is mapped in [lean3-gap-family-map.md](lean3-gap-family-map.md).

The mathematical baseline is the current `research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD` tree. The input handoff was used for navigation; the theorem statements and principal proof constructions below were checked against the actual Lean source. No Lean build or completeness audit was performed in this writing task.

## Initial reference

| TeX label | Source declaration | Proof content checked |
| --- | --- | --- |
| `lem:initial-reference` | `Construction/MarkerReferenceCanonical.lean`: `canonicalMarkerReferenceInput_total_threshold`, `vacuumLowBandMeasure_add_canonicalMarkerReferenceInput_output`, `canonicalMarkerReferenceNonthresholdOutput_singleton`, `canonicalMarkerReferenceSeed_smul`, `canonicalMarkerReferenceSeed_eq_character_output` | Actual inverse and atomless continuous anchor; open low band; unique unit marker; threshold cancellation; original vacuum character and modular function. |
| `lem:initial-vacuum` | `Analytic/Foundation/Vacuum.lean`: `vacuumLeading_eq`, `vacuumLeading_ge_exp`, `vacuumLeading_le_exp`; `FullVacuumRemainder.lean`: `exists_vacuumFullRemainder_bound` | Four-term null subtraction, exact two-factor expression, retained `E²−J²` edge factor, exponential scales `8`, `7`, and `2π`. |
| `lem:initial-reference-bound` | `Construction/MarkerReferenceDensityBound.lean`: `canonicalMarkerReferenceDensity_uniform_error`, `canonicalMarkerReferenceDensity_lower`; `MarkerReferenceDensityMass.lean`: `canonicalMarkerReferenceDensity_negativeMass_le`, `log_one_add_sum_negativeMass_canonicalMarkerReferenceDensity_le` | Actual reference density rather than only the induced kernel numerator; negative mass restricted to finitely many low-spin rows; fixed reference radius independent of the later small ratio. |
| `lem:initial-cell` | `Construction/InitialReferenceCell.lean`: `exists_initial_reference_cell`, `exists_initial_reference_cell_with_bound`; `InitialCellMoment.lean`: `initialCell_signedDensityFunctional_variation_reserve` | Chebyshev extrapolation factor `6^k`, upper-half polynomial mass, negative-mass budget, positive integer endpoint, exact unit nodes, signed total-variation estimate. |
| `lem:initial-state` | `Construction/CanonicalInitialRepairState.lean`: `canonicalInitialRepairState_cleared`, `canonicalInitialRepairState_hasThermalOutput`, `max_le_canonicalInitialRepairState_front`, `canonicalInitialRepairState_error_le_five_eighths`; `InitialReferenceRepairBudget.lean`: `exists_initialReferenceRepair_sum_le_eighth` | Common cutoff, actual complete repairs, persistence of atoms, no continuum below `T`, initial repair allowance `H/8` and combined allowance `5H/8`. |

Supporting source inspections include `MarkerReferenceSeed.lean`, `MarkerReferenceBound.lean`, `InitialReferenceCellGrowth.lean`, `InitialReferenceCellBound.lean`, `InitialCellPolynomial.lean`, `InitialCellPolynomialMoment.lean`, `InitialParameterReserve.lean`, and `InitialParameterChoice.lean`.

## Quadrature

All declarations in the first six rows below have namespace `ConjectureD.Quadrature`; the last row has namespace `ConjectureD.Construction`.

| TeX label | Source declaration | Proof content checked |
| --- | --- | --- |
| `lem:quad-unit-nodes` | `Quadrature/UnitNodes.lean`: `exists_unit_nodes_of_variation_reserve` | Exactly `Fin N` nodes for the given positive integer mass; repeated nodes allowed; hypothesis is the original functional's variation inequality with `β > 1/2`. |
| `lem:quad-interior` | `Quadrature/MomentFunctional.lean`: `translated_variationReserveBall_subset_interior` | Maximum-minus-polynomial supporting inequality; compact convex displacement set of radius `1/(2N)` in all polynomial directions. |
| `lem:quad-density` | `Quadrature/PositiveDensity.lean`: `exists_positiveDensity_with_all_moments`; `DensityFamily.lean`: `exists_positive_density_family_of_mem_interior` | Positive definite polynomial moment Gram matrix, positive local sections, approximation of point masses, open convex moment range, finite partition of unity. |
| `lem:quad-midpoint` | `Quadrature/Quantile.lean`: `quantile_midpoint_error`; `UnitNodes.lean`: `midpointQuantileNode_error`, `midpointQuantileNode_continuous` | Actual midpoint quantiles, continuous family, error `Var(p)/(2N)` in every polynomial direction. |
| `lem:quad-polynomial` | `Quadrature/MarkovBound.lean`: `polynomial_derivative_abs_le_degree_succ_cube`; `PolynomialBound.lean`: `polynomial_eval_le_integral`, `polynomial_sq_mul_integral_lower`, `polynomial_variation_le_integral` | Polynomial concentration estimate, `x²` weighted moment bound including a zero left endpoint, partition variation controlled by derivative integral. |
| `lem:quad-signed` | `Quadrature/PolynomialBound.lean`: `signedDensityFunctional_lower`, `signedDensityFunctional_variation_reserve`, `exists_unit_nodes_of_signed_density_lower_bound` | Signed lower bound `Ax²−B`; positivity of finitely many moments rather than pointwise positivity; explicit usable variation margin. |
| `lem:quad-tail` | `Construction/CellCoordinateVacuum.lean`: `cellCoordinateDensity_lower_bound_of_vacuum_error`; `TailReserve.lean`: `eventually_tail_exponential_dominates`, `eventually_tail_reserve_ge_uniform`; `TailCellExistence.lean`: `exists_threshold_scheduled_tailCell` | Correct reference-measure Jacobian, retention of the spin-opening factor, logarithmic margin monotonic for unbounded energy, integer endpoint and scheduled degree. |

The exact fixed-point step is in `Quadrature/VariationBall.lean`, theorem `exists_eq_center_of_variation_error`; `Quadrature/MomentMatching.lean` converts equality of normalized nonconstant moments and the prescribed constant mass into equality on all polynomials through the stated degree.

## Difference from the handoff

* The current Lean positive-density realization uses a polynomial Gram inverse, openness and convexity of the density moment range, and a finite partition of unity. It does not use the exponential-family minimizer described as one possible route in `input/construction.md`.
* The fixed-point domain uses radius exactly `1/(2N)`; the strict reserve `β > 1/2` places that closed domain inside the moment body's interior. The text follows this sharper direct choice.
* The current polynomial derivative proof uses Chebyshev extremality and an endpoint Markov estimate, then weakens the degree dependence to the common cubic convention. The text follows the resulting Markov argument rather than claiming a Chebyshev-coefficient derivation.
* The initial upper-half density has the stronger lower bound of order `U^(3/2) exp(4 sqrt(aU))`. The text displays it and explicitly weakens it to the handoff's sufficient `U^(-1/2)` form for a simpler exponent comparison.
* The marker threshold compensation is `7−a(μ_b)`, giving `−6−1+a(μ_b)+7−a(μ_b)=0`. No lattice theta baseline was imported from the older reference repository.
* Total variation of an atoms-minus-signed-continuum residual is bounded by twice the absolute continuum mass, not twice the signed mass or node count.

## Editorial boundary

The source's many finite-dimensional and measure-theoretic intermediate declarations are grouped into mathematical lemmas. The prose proves the grouped statements by the same main argument; source links identify the actual interfaces but do not claim that Lean checks the English text. Constants denoted by `C` or `c` suppress fixed numerical factors and polynomial losses only where the later strict exponential comparison permits this.
