# Research status

Research is continuing. Owner challenged the earlier stop on 2026-09-22. The previous interpretation of the fallback deliverable as sufficient grounds to terminate was premature: the optimal κ remains open, no explicit resource limit was reached, and the spatial relative-error routes had not been investigated. The prior completion audit is retained as a record of that decision, not as the current completion status.

## Scope

The root [entry](../ENTRY.md), [problem](../input/statement.md), [background](../input/research.md), [source guide](../input/README.md), and [tool guide](../MATH-TOOL.md) were read in full on 2026-09-22. The task concerns a fixed positive κ before an unbounded central-charge family is chosen. Every claimed feasible family must satisfy the complete pure torus spectrum contract. This unit does not undertake Lean formalization.

The initial repository commit was `bdf2804`. Concurrent untracked files were present under `research/modular-bootstrap-conjecture-d-lean-2/work/`; those files and that unit are outside this task's write and commit scope.

## Route

* Audit the golden sufficient range and endpoint against the full construction, especially the new shaped protection region and the exact first scalar marker.
* Investigate source-specific repair costs independently of the norm of the complete inverse.
* Audit the all-spin thermal null-vector obstruction and investigate optimization over its higher-order family.
* Establish precisely applicable universal spectral upper bounds, separating published analytic results from numerical extrapolation.
* Independently derive a basic thermal upper bound and build reproducible checks for new algebraic rate calculations.

Each route has a separate working note. Important new claims will receive an independent review before they enter `output/`. Published or imported analysis and finite arithmetic certificates will retain distinct dependency labels.

## Evidence

The accepted existence input is the current lean-2 public theorem: one fixed integer M > 100 gives exact gap (M + 1)n at c = 12Mn + 1 for every sufficiently large n. Its existence is an input, not a new theorem of this unit. The golden sufficient interval is a separate quantitative construction whose changed estimates must be audited; the imported verifier does not certify its analytic premises.

The canonical [interim result](../output/RESULT.md) supplies new effective necessary conditions and sharp exponential rates while leaving the unrestricted optimum and endpoints open. The principal new proof is [inverse-rate.md](../output/inverse-rate.md). Under the enumerated canonical premises, the full/even/Schur inverse rate is 8π; a uniform degree-two exterior repair bound requires q ≥ 4π; the actual gap-source inverse energy has exact rate 4πM(κ,β). Its complete exterior correction has the corresponding lower rate. These are progress toward the exploration objective, not grounds by themselves to stop it.

The [rate analysis](../output/rate.md) computes the full source extremum and golden certificate ceiling. The [universal bound](../output/universal-bound.md), using the explicitly identified published HMR theorem, gives κ ≤ 0.411209376108679245… for every admissible construction class. The golden lower bound remains an inherited quantitative construction under its stated premises. The accepted lean-2 fixed-M existence input is separate.

No new feasible κ above the golden range, actual spectral optimum, or endpoint attainment is claimed. No spectrum or node list was computed. The new [relative duality](../output/relative-duality.md) gives an exact complete-S/T minimax, and [relative control](../output/relative-control.md) gives a convergent heat dual and a compact shell criterion. The remaining gap is quantitative control of the complete signed correction: the heat bound is still too weak, and the signed shell criterion has not been solved.

## Review and reproduction

Independent reviews are retained in [inverse-review.md](inverse-review.md), [rate-review.md](rate-review.md), and [universal-review.md](universal-review.md). Review of the elementary thermal proof checked its character normalization, derivative domination, polynomial positivity, and uniform quantifiers. Review of the rational checker confirmed directed square roots and AGM enclosures. The Bessel-window review found a potentially misleading fixed-energy cancellation and avoided it by holding E/B fixed before taking its subsequent small-fraction limit. It also restricted functional closure to the degree-two exterior class actually used.

The [historical replay](replay/README.md) passes 228 comparisons. The new rational [checker](../output/verify-rate.py) passes ten checks; the pinned mpmath [window check](../output/verify-window.py) passes 24 finite normalization comparisons. These computations have narrower evidence scopes than the analytic theorems, recorded in each artifact.

## Next question

The resumed parallel investigation studies noncompact heat-regularized thermal windows, a weighted minimax formulation of complete repair, spin-sensitive pure-spectrum functionals, and spatially resolved construction variants. The immediate objective is to turn the sharp global cost into useful information about the actual positivity budget, or obtain a construction that benefits from where that cost is located.

The relative-repair stage is recorded in [progress-02.md](progress-02.md). The exact full-S/T weighted minimax duality and its finite-constraint hierarchy have passed independent review; a Gaussian-ring family and fixed-degree spin-sensitive tests have been delimited. The compact-shell criterion, its uniform nonnegative-profile obstruction, and both fixed- and growing-order heat-window analyses also passed review. Nine exact shell rate comparisons, 86 fixed-order heat records, and 42 growing-order records were checked; the nested numerical minimax remains uncertified.

The preceding record is [progress-03.md](progress-03.md). Three further reviewed theorems prove the old heat-contour rate is insufficient throughout κ ≤ 1/4, every fixed finite crossing set has exponentially small large-scale repair cost, and exact fixed finite shell interpolation still leaves an expensive next mode. That stage motivated the subsequent contour change and the need to address growing constraints, threshold, and energy simultaneously. No κ = 0.1 feasibility or matching upper bound is established.

The contour-and-shape record is [progress-04.md](progress-04.md). Reviewed contour deformation improves the exterior envelope and directly limits the actual heat witness in two parameter regions. The reviewed moving-shell theorem excludes every bounded aggregate sign-block count, uniformly over moving and coalescing profiles; this extends beyond the benchmark to the stated general geometry. Its remaining questions motivated the subsequent growing-grid and weak-heat analyses.

The growing-model record is [progress-05.md](progress-05.md). A contributing complex-cycle proof now limits the actual single heat-window ratio throughout κ ≤ 1/4 at every fixed parameter choice. The quantitative crossing-grid theorem requires at least order a/log a nodes under its controlled geometry. A limiting shell model supports linearly many matched moments and has an exact saturated alternating optimizer; its physical transfer is still open. Exact finite-a window structure and the threshold-constrained Schur optimizer are the active constructive tasks.

The physical-optimizer record is [progress-06.md](progress-06.md). Exact physical windows are uniformly positive through the proposed linear order band, and their actual finite-dimensional moment dual is now established. The full shell optimizer has been characterized with exact threshold, energy, and a primal–dual certificate. Higher determinant costs and actual feasible optimizer bounds remain open. The active extension compresses the complete canonical operator with controlled threshold errors and investigates which full-spin modes must be controlled.

The operator record is [progress-07.md](progress-07.md). Full operator compression and singular-threshold error control have passed review, giving an exact finite-coefficient proxy and complementary feasibility/exclusion conditions. A separate reviewed argument counts at most O(a²) actual dangerous shell modes. The operator count alone does not solve their reserve constraints.

The physical cost record is [progress-08.md](progress-08.md), committed as 3b86387. The actual physical moments now admit exact matching through order 32 + floor(a/16), with a relative cost exponent below −3/80; the complete proof and 30 exact arithmetic checks passed independent review. Growing compact windows have separately reviewed source, tail, and residual-energy bounds, with ten directed checks. The matched band exceeds the single-window comparison range for the remote-tail budget, though it does not reproduce the smaller base energy. No complete energy upper bound follows.

The threshold-and-geometry record is [progress-09.md](progress-09.md), committed as 0fe66fa. The true threshold is compatible with every finite physical moment family at each fixed scale; its exact correction cost isolates a normalized defect that is not yet quantitatively controlled. Spin-balanced corrections preserve every thermal moment and offer a separate threshold-capacity route. A geometry theorem also proves that arbitrary bounded protection shapes cannot improve the original fixed-source global-energy/minimum-vacuum objective beyond its golden exponent. Both results passed independent review.

The Gram record is [progress-10.md](progress-10.md), committed as 5c8e489. The physical Gram theorem and its explicit actual-source Riesz profile passed independent review. Polynomial norm comparison retains the known growing-family rate. At a = 200, validated integrals certify a five-moment profile below 2.61133 × 10⁻¹⁴ and a thirteen-moment profile below 3.2990 × 10⁻⁴ in relative norm. Both saved matrices and source vectors pass replay; an initial insufficient-precision serialization was corrected and independently checked at 768 bits.

The scalar-energy record is [progress-11.md](progress-11.md), committed as 73b88a6. Its angular null witness proves the exact energy exponent of scalar shell freedom. Finite omitted-moment and true-threshold diagnostics were independently replayed. A three-row correction cancels the first angular witness at exponentially small reserve cost while retaining all thermal matches.

The finite-spin and joint-moment record is [progress-12.md](progress-12.md), committed as a5d1d6e. The finite-spin obstruction covers every fixed finite set and bounded row count with maximum spin o(√a). A successor witness diagnoses the explicit three-row bump. A larger three-row family matches a linear angular band cheaply but still fails the same energy budget. Growing spin support permits approximately a²/65536 independent genuine modular null moments at relative rate below −9/64. The common thermal moment can separately be added to the original family at unchanged exponent, with an explicit fourteen-moment profile below 0.03 at a = 200.

The preceding record is [progress-13.md](progress-13.md), committed as d0ab71a. The union theorem now retains the complete original thermal band alongside the quadratic angular family at total rate below −3/80. Exact full-energy transfer reduces the missing estimate to an inverse-weighted cross-Gram spectrum; a scalar square-root direction rules out exponentially accurate approximation of the entire Taylor range by that original mixed span. A conservative slowly growing spin obstruction has also been proved with uniform signed-source estimates. After the common thermal moment is added, true-threshold independence follows from entire continuation, giving an attained finite correction capacity but no adequate asymptotic cost bound. Infinite analytic tower uniqueness and an explicit finite-tower invisible spin profile clarify why qualitative completeness cannot replace the required estimate.

The preceding record is [progress-14.md](progress-14.md), committed as 4732390. The complete containing Markov space can be matched at the same cost rate, with approximately fourteen times the earlier quadratic dimension. Its Hilbert tests are zero-extended interior functions, not asserted global modular null rows; support retains every old pairing. A binomial lift imposes the scalar square-root moment while preserving the whole enlarged space and the cost rate. At a = 200, its finite thirteen-moment total remains below 0.001, while the common-moment variant remains below 0.09; canonical 896-bit generation and independent 1024-bit replay use zero new integrals. The row's Hilbert independence and residual Gram update are explicit, without an upper bound on the remaining inverse-weighted spectrum.

The opening analysis proves that the rank row is the only fractional numerator direction, but also identifies a genuinely nonpolynomial adjoint Taylor row. Removing the scalar positive rank term does not leave a positive operator: an exact interval test gives Rayleigh quotient below −23/240, and the rank-removed operator has exactly one negative direction at each C ≥ 3/8. The spatial transfer note instead keeps the actual signed field, gives finite observation and approximation errors, and controls the far region E ≥ 2a for the constructed profiles. No finite observation maximum or true-threshold cost has yet been bounded sufficiently.

The current record is [progress-15.md](progress-15.md). Energy transfer now uses the known input support, with singular restricted Gram matrices and a fixed-source quadratic candidate handled explicitly. The actual scalar response is a distinct row P_C⁻¹g_C, strictly independent of the old union plus g_C on the selected patch. Independent Legendre interpolation on each source spin row gives a new family with approximately a²/20 conditions and cost rate below −3/4; its square-root variant gives approximately a²/40 conditions and rate below −23/40. The scalar constant remains an ordinary constraint. Both families have explicit input-size and far-region bounds, but do not preserve the earlier thermal-angular union automatically. Their actual response can also be completed on the scalar shell with a positive finite capacity, whose asymptotic cost is unbounded.

Active follow-up studies the direct kernel residual of these explicit row profiles, retaining the actual source plus Legendre projection before taking absolute values. It also examines the growth of ⟨g_C,P_C⁻¹g_C⟩ separately from the complete inverse norm. A bounded primary-literature audit is retained without changing the universal bound. The κ bracket is unchanged. Owner again challenged stopping on 2026-09-23; a stage report is not a completion condition, and the research goal remains active.

1. Study the complete correction's energy/spin profile relative to the actual vacuum numerator; decreasing its already-sharp global polynomial norm or inverse energy cannot supply the desired improvement.
2. Construct a modular dual with sufficiently rapid noncompact tails to pair with the critical relative majorant, or show that a large repair response is forced into a region where the vacuum budget is small.
3. Reassess these obstructions for a genuinely changed protection region, initialization, or repair operator. Their current proof does not give a universal golden upper bound.

The original route notes remain historical working records. In particular the hypothetical q near 2π benefit in `weighted-route.md` is now excluded for the same uniform polynomial-norm repair class by the new q ≥ 4π theorem. Its weaker cubic source-energy lower bound is superseded by the exact rate in `output/inverse-rate.md`.

## Commit policy

Commits stage explicitly named paths inside this unit. Before committing, inspect both worktree and index so that concurrent work is not included. No repository-wide staging, reset, cleanup, or changes to `AGENTS.md` are authorized by this exploration.
