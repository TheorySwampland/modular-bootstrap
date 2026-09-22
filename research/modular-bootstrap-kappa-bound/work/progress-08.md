# Physical growing moments and energy comparison

This batch turns the growing moment construction into a theorem about the actual finite-a windows and all-spin vacuum source. It also identifies which energy target a growing-window comparison tests. The original full-spectrum problem remains active; no new feasible κ or endpoint result is claimed.

## Exact construction

The [physical moment cost theorem](../output/physical-moment-cost.md) proves an estimate simultaneously for every finite N and every a ≥ 100. The proof represents any physical window combination in a polynomial module over a positive Stieltjes transform. An exact confluent interpolation determinant retains the physical zeros at zero and threshold. Its positive integral ratio controls arbitrary coefficients, including exponentially accurate cancellation.

Perturbing Chebyshev extrema inside small intervals gives the uniform shell-to-source bound 5000D⁴82ᴰ, where D = 2N + 66. The actual all-spin source and scalar reserve then give a relative moment cost bounded by a constant times a¹³D⁴82ᴰ exp(−w_min a), with w_min > 3/5. Taking N = floor(a/16) has upper logarithmic rate below −3/80. The coarser estimate also retains the stronger decay rate below −1/10 at N = floor(a/24). A norm-minimizing output can be chosen with at most D internal switches.

This is exact matching of the distributed vacuum-only source. It is not a replacement by endpoint evaluation, a positivity theorem for the complete spectral output, or a full energy estimate. Its [review](physical-moment-cost-review.md) includes the perturbed-node refinement and the explicit inherited source regime. The [checker](../output/verify-physical-moment-cost.py) passes 30 exact rational comparisons.

## Distinct energy target

The [growing compact-window theorem](../output/growing-compact-window.md) derives the exact source and all-spin exterior tail rates when n/a tends to a positive θ. Its tail proof is uniform in the growing order; fixed-order polynomial constants are not reused. The resulting upper bound on the truncated window energy gives a necessary relative-residual accuracy under any proposed energy cap.

Two comparisons matter at κ = 1/10, β = 1/5, γ = 1/4:

* Reproducing the smaller base energy requires cancellation through the single-window comparison slope 0.24873612077….
* The available remote-tail upper estimate allows a root-energy exponent below 2π. Its comparison slope is only 0.02547931154…. Both actual matched bands a/24 and a/16 exceed that range, with strict comparison margins.

The second observation is useful for construction, but it is not an energy upper bound. Unmatched moments could exceed the source, and linear combinations or other spin directions could dominate. The number 0.248736 must not be read as a universal requirement for feasible repair. The [independent review](growing-compact-window-review.md) checks this distinction. The [directed checker](../output/verify-growing-compact.py) passes ten rational checks, including both critical-root enclosures.

## Remaining task

The next construction step is simultaneous control of the full energy and true threshold. Separate working derivations now characterize moment-preserving threshold corrections through the true inverse-response row and audit protection geometry for the original global certificate. They do not yet bound the needed threshold defect or source projections. The full operator compression remains available for a source-specific variational estimate.

The current changes are confined to this research unit. Concurrent modifications to repository guidance, documentation, and the lean-2 review sidecar are excluded from this batch.
