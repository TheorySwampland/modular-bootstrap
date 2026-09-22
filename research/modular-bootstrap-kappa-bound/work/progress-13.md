# Joint matching, energy transfer and threshold capacity

Date: 2026-09-23. The preceding goal turn made substantive progress, including commit a5d1d6e and new reviewed proofs. This continuation reread [ENTRY](../ENTRY.md) in full and inspected the current worktree. Research remains active; the optimal κ and a complete improved construction are not established.

## Joint construction

The [union theorem](../output/mixed-thermal-union.md) combines T = floor(a/16) original thermal orders with N = K = floor(a/256) angular orders. It retains T + 1 + K(N + 1) independent moments for sufficiently large a, all evaluated against the actual all-spin source, at total relative-cost rate below −3/80.

The full scalar restriction includes the high derivatives from the angular family. Its correct clearing exponent is max(T + 33, N + 65 + 6K), which equals T + 33 at the chosen slopes once a ≥ 1024. Subtracting this scalar restriction removes the old thermal component from the angular difference. The physical denominator comparison loses only the polynomial factor 4K, including both reserve and reference-measure factors. Two full audits and the five new exact constant comparisons are retained in [the review](mixed-thermal-union-review.md). This closes the low-order omission of the preceding rectangular construction.

## Complete energy

The [transfer theorem](../output/mixed-energy-transfer.md) preserves the compensated lift of every shell mode and the inverse amplification factor. For exact matching, a finite weighted cross-Gram certificate has the form Q(f) ≤ (ν_d + e_d)‖f‖². Its definitions use the whole-band Hilbert Gram matrix, the actual inverse correction weights and a proved finite lower gap. The formula remains valid for indefinite inverse correction matrices, singular cross-Gram complements and nonorthogonal starting bases.

The unevaluated term is ν_d. Neither the moment-cost theorem nor the O(a²) rank count controls it. A stronger proposed shortcut is now ruled out: the true Taylor adjoint range contains the scalar √E vector, while the finite mixed module gives a polynomial lower distance from that vector. Thus the entire Taylor range cannot have exponentially small distance from the present mixed span. This does not establish the same obstruction on the actual dangerous modes. Full independent review checked the lift, finite inverse error, scalar endpoint estimate and weighted spectrum formula; the root also read the full argument.

## Growing obstruction

The [growing-spin theorem](../output/growing-spin-obstruction.md) extends the fixed finite-row restriction to d = 2M + 1 satisfying d² log(d + 2) = o(log a), with maximum spin at most a^(1/2 − ε) for fixed ε > 0. It retains the actual root-energy lower rate 4πMγ uniformly over all allowed output amplitudes.

The proof uses exact positive Gamma integral representations for the Bessel window and its normalizer, a quantitative signed-Gaussian lower coefficient, explicit growing-degree absolute moments and the integer spin sum. The relative source error tends to zero under the stated growth condition, and the exterior energy retains its rate. Both complete independent reviews passed, and the root checked the Gamma substitution, adjacent-window cancellation, signed coefficient and limits. The DLMF integral representation was inspected directly. The result deliberately does not claim the much larger o(√a) or o(a/log a) row ranges.

## Threshold and structural result

The [augmented threshold theorem](../output/augmented-threshold-capacity.md) proves that the actual scalar threshold row is independent of every finite thermal family after the common value-one window is included. The actual row has at most polynomial physical growth; any proposed finite interior Bessel combination has an incompatible oscillatory growth along a real sequence after entire continuation. The proof fixes all parameters before taking that auxiliary energy limit and does not confuse the entire interior continuation with the decaying physical exterior window.

Its optimal moment-preserving correction has relative norm |e|/Δ⁺, with an attained weighted L¹ distance and an explicit sign profile. A Gram realization, normalized actual-source defect and energy tradeoff are also proved. The [independent review](augmented-threshold-review.md) checked the non-Hilbert threshold domain, unrestricted physical output bound, Jacobian, target endpoint term, capacity and energy scope. The root inspected the cited Bessel continuation and asymptotic sources. No usable asymptotic upper bound for the correction quotient follows merely from its positivity.

The [Laplacian tower note](../output/laplacian-tower.md) proves exact infinite-tower completeness for real analytic reflection-even functions. It separately constructs binomial signed spin profiles that annihilate every energy test through any finite angular order while failing S invariance. The [review](laplacian-tower-review.md) and thirteen exact finite-difference checks pass. These profiles have no claimed energy obstruction; they instead provide a concrete family of moment-preserving variations for further work.

## Verification and scope

All five canonical notes received full root reads and independent review before promotion. The root reran the finite tower checker and the five union comparisons, checked links and control bytes, and inspected the staged diff. No new large integration or full canonical inverse evaluation was performed. Previously certified profiles remain valid.

The fixed-M existence input, conditional golden sufficient range and universal HMR upper bound are unchanged. Main missing quantities are the actual inverse-weighted energy spectrum or a source-specific spatial estimate, and the normalized true-threshold cost. Natural follow-ups now test a scalar-rank correction preserving the full moment union, the spin-opening structure and direct spatial observation.

Only explicitly named files in this research unit enter the commit. Concurrent lean-3 development, its documentation commits and the sidecar review remain outside this task's staging scope.
