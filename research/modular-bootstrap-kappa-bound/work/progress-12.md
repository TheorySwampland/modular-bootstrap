# Finite spin obstruction and joint moment construction

Date: 2026-09-23. This batch continues from 73b88a6 after a full reread of [ENTRY](../ENTRY.md). Owner's question about stopping was treated as a request to resume the existing exploration, not a change in objective. The goal remains active; no explicit resource limit or mathematical completion condition has been reached.

## Result

The strongest new restriction is the [finite-spin energy theorem](../output/finite-spin-energy.md). At the benchmark κ = 1/10, β = 1/5, γ = 1/4, every shell output on a fixed finite set of spins retains root-energy exponent at least 4πMγ = 6.407302… > 2π. The same conclusion holds for a bounded number of moving rows with maximum label o(√a). An exact differential annihilator removes every allowed output row, while the signed actual vacuum-source Gaussian is strictly nonzero. The [independent review](finite-spin-review.md) checks the entire argument, including closure, all-spin tail, moving labels and source coefficient. This restricts the current sufficient energy budget, not arbitrary spatial estimates or spectra.

The [successor calculation](../output/spinning-successor.md) gives a separate diagnosis of the specific previous bump. Its remaining angular coefficient is 11π²/15 times the former source moment and two powers of a. Adding any scalar profile cannot cancel it. The [independent review](spinning-successor-review.md) and six exact arithmetic checks agree.

Two constructive results clarify what moment matching alone can achieve.

* The [three-row angular theorem](../output/spinning-window-cost.md) matches orders 64 through 64 + floor(a/50), preserving every energy-only pairing, with relative-cost rate below −3/25. Its differential Green estimate controls arbitrary coefficient combinations. The finite-spin energy obstruction still applies.
* The [two-variable theorem](../output/two-variable-moment.md) uses N = K = floor(a/256), spins at most a/50, and starting Bessel order 64 + 4K. It matches (N + 1)(K + 1) independent genuine modular null moments at rate below −9/64. Two full independent audits are recorded in [the review](two-variable-review.md). The growing starting order is essential: applying the 33rd Laplacian power to the order-64 window creates cutoff distributions. The old low-order thermal family is not included in this theorem.

Neither construction supplies a complete inverse-energy upper bound. A count of O(a²) moments cannot be substituted for an approximation theorem for the actual small-eigenvalue space.

## Common moment and finite certificate

The [common-moment theorem](../output/common-moment-cost.md) augments the original thermal family by its value-one window. Its interpolation degree increases from 2N + 66 to 2N + 67, preserving the strict growing-family rate below −3/80. The exact Schur update gives an explicit actual-source Riesz output. The [analytic review](common-moment-review.md) checks the new endpoint target, derivative constant, error formula and threshold limitation.

At a = 200, N = 12 and target s = 6, precisely one new validated Gram integral suffices. The resulting fourteen-moment profile has relative norm less than 0.029777978. The optimal-cost enclosure lies between 1.56611885 × 10⁻⁶ and 0.034384647. These bounds neither certify nor exclude a 0.001 budget. The exact actual-source remainder is retained; the serialized coefficient vector alone is labeled as denominator-one data.

The true inverse threshold differs from the prescribed common moment by an energy-dependent tail pairing. No complete energy upper bound has been proved, so the finite amplitude certificate does not imply threshold completion. The augmentation also consumes the earlier scalar-origin independence argument; a new threshold capacity estimate is needed if this common moment is to be preserved.

## Reproduction

The canonical [common-moment verifier](../output/verify-common-moment.py) and [certificate](../output/common-moment-certificate.json) were promoted byte for byte. Their SHA-256 values are recorded in the theorem. The root replay used python-flint 0.9.0, FLINT 3.6.0, one thread and 768 bits, performed zero new integrals, and reproduced the profile bound below 0.03. Earlier independent 896-bit and 1024-bit direct-matrix reconstructions remain documented in the theorem.

The [successor checker](../output/verify-spinning-successor.py) passes six exact checks. The [two-variable checker](../output/verify-two-variable-moment.py) passes six groups of rational comparisons. These finite computations certify their stated algebraic constants; the analytic null closure, actual source and functional-analytic existence have separate reviewed proofs.

The root read all five new canonical proofs and the retained independent reviews. Relative links were adjusted during promotion, and the earlier one-angular construction now points to its successor and the general finite-spin restriction. No previous finite moment certificate was invalidated.

## Next step

The central unresolved task is a full energy bound or a spatial observation estimate that permits the known larger energy. Current bounded follow-ups examine an explicit transfer inequality from mixed moments to every small compact-operator mode, a uniform growth range for the spin-annihilator obstruction, and joint matching that retains the original low-order thermal band. Those drafts are separate from this reviewed batch.

The accepted fixed-M existence input, conditional golden sufficient range and universal HMR upper bound remain unchanged. No optimal κ, endpoint realization, final integer spectrum or new feasible κ is asserted.

## Repository scope

Only explicitly named paths under this research unit are included in the batch. Concurrent changes elsewhere, including the sidecar review and intervening documentation/Lean commits, remain outside its staging scope. No AGENTS file or other research unit was modified by this work.
