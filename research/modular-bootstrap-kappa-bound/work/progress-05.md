# Actual heat limit and growing moment model

The preceding batch was committed as `b84b707`, with exact heat-contour estimates and a uniform moving-shell obstruction. Research remains active; the attainable κ bracket and endpoint status have not changed.

## Established result

* [Actual heat-ratio limit](../output/heat-tail-lower.md): a closed contour through the two weak-heat complex saddles proves that their local coefficients contribute. The adjacent-order subtraction retains a nonzero coefficient, and averaging over a fixed energy interval avoids individual oscillatory zeros. Combined with the two previously reviewed regions, the actual single-window ratio decays exponentially for κ ≤ 1/4 at every fixed parameter choice. This is not a limitation on arbitrary combinations or scale-dependent parameters. The [independent review](heat-tail-independent-review.md) checks the exact cycle, normalization, and lower-bound direction.
* [Quantitative crossing complexity](../output/constraint-complexity.md): two explicit Vandermonde estimates replace finite-dimensional norm equivalence. With bounded positive node heights and polynomial separation, the cost loss is at most exp(CN log(N+1)). A persistent positive relative obstruction in N = o(a) therefore requires N = Ω(a/log a). The [review](constraint-complexity-review.md) includes all-spin shaped windows, orbit coefficient accounting, fixed-anchor scope, and rational-grid examples.
* [Signed shell extrapolation model](../output/shell-extrapolation-model.md): the exact limiting consecutive-moment cost is exp(ηN+o(N)), with η = 2.589698241… at the benchmark. The weighted optimum is a unique saturated density with exactly N sign switches. The choice N = floor(0.23a) lies strictly within the model reserve. The [review](shell-extrapolation-review.md) retains the missing low orders in the cost proof and checks the exact optimizer and strict benchmark certificate.

The heat and extrapolation arithmetic checkers and results are retained beside their proofs in `output/`. They certify finite rational comparisons, not the analytic theorems or an admissible spectrum.

## Constructive gap

The model density matches exact limiting functions, whereas physical windows and source moments have only fixed-order convergence so far. Orders proportional to a require a new uniform theorem; ordinary asymptotic error could be amplified by the signed variation. Exact physical-window integral representations and their determinant structure are under investigation.

Even a successful uniform moment transfer would still need full Schur-energy and threshold control. A parallel derivation now examines the exact reserve-constrained physical optimizer, including its variational equation and primal–dual gap. These are steps toward the original spectrum construction, not replacement objectives or grounds to terminate the task.
