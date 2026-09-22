# Self-review and verification boundaries

This record is not a claim of independent mathematical review or proof-assistant verification.

## Substantive changes requiring review

1. **Different compression.** The shaped domain is a subset of the rectangular `2B` band, but `T_Omega` is not the restriction of `T_{2B}`. Coercivity passes to the compression, and the new inverse and ordinary-measure transfer are then constructed. Its finite constant is deliberately worse (`50.6B`, then `50.8B`) than the original rectangular bound.
2. **Different normalization.** The new threshold row uses that new inverse. Its normalization is proved from its own scalar row with value -1 at zero. No old scalar normalization for another inverse is reused.
3. **Shape in the exponential.** Only polynomial norm estimates are overbounded by the `2B` rectangular band. In the complex exponential estimate, the low input must retain `S(e,j)<=2sqrt(B)`. Losing that fact would invalidate the claimed gain.
4. **Closed edge inputs.** The row `|J|=2B` can contain an ordinary edge atom even though its low Hilbert interval is empty. It is included in the threshold observation and anchor. Continuous high seeds have no atom at the boundary.
5. **Scalar exception.** Only the analytic part is approximated. The square-root term is eliminated exactly and reconstructed from the right endpoint as in round 10.
6. **Observation above a nonrectangular domain.** For the exterior of a low Hilbert vector, the observing rectangular band must be `D=max(2B,e+1)`, not `e+1`. Another row can extend to 2B even when the observed point has e<2B. Self-review caught this coefficient issue before delivery. The local L2 coefficient was enlarged to 200000; the stated final polynomial constants and numerical family still pass unchanged.
7. **Source spin maximization.** The repair weight increases with spin while the vacuum action decreases. Both contributions are optimized together by a concavity calculation. Neither their maxima nor the source's endpoint mass are silently substituted.
8. **Pointwise output.** Schur and energy estimates are L2 statements. Each use of pointwise output includes a separate local analytic approximation with explicit remainder.
9. **Spin-dependent short-cell positivity.** The old uniform-majorant positivity statement is not invoked. The new proof uses `S(V,j)-S(L,j)<=2`, an explicit sufficiently large lower front, and the retained endpoint factor. The infinite-energy and infinite-K arguments are separate.
10. **Full exterior and limit.** Direct anchor terms are included. The gap exterior is the complement of Omega; its polynomial factor is controlled in both B<e<=2B and e>=2B. Later cutoffs protect atom endpoints, not previous continuous anchor supports.

## Executed checks

The new verifier's 128 numerical comparisons pass at 128-bit and 256-bit square-root enclosure settings. The round-10 verifier and its nested preceding verifiers replay successfully. The original archive entries are compared byte for byte. These verify arithmetic and preservation, not every analytical premise.

The finite example has a negative full logarithmic gap-error bound, and its all-larger-a coefficient exceeds the correct 15 log(r) prefactor growth. Both source monotonicity inequalities, the new tail-domain lower endpoint, integer reserve, endpoint mass growth and all-energy derivatives are checked.

The limiting endpoint is bracketed by exact signs of `kappa^2+11 kappa-1`, not by a float-only root finder. The fixed-beta endpoint is independently bracketed by rational-interval bisection of its scalar sufficient rate. These are different endpoints with different quantifiers.

## Remaining limitations

The canonical continuation, arithmetic kernel estimate, positive-compression/Gram identity, prior rectangular coercivity and prescribed-count quadrature remain explicit assumptions. New operator arguments need independent scrutiny; successful arithmetic is not proof of those functional-analytic implications. No exact mass ceiling, node, spectrum, effective all-m algorithm, OPE or higher-genus completion is evaluated. No necessary obstruction or sharp bound above the sufficient endpoint is proved.
