# Constraint growth and contour change

The previous goal turn made concrete progress: commit `6017ca6` added the reviewed relative duality, compact shell criterion, fixed- and growing-order heat analysis, and their reproduction records. This continuation re-read the complete entry and revalidated the working tree. A concurrent task committed the lean-2 deliverable separately as `dce5d78`; this unit retains its own scope and does not alter those files.

## Established result

Three new results have passed independent review and are now canonical mathematical arguments in `output/`.

* [Heat-family limit](../output/heat-family-limit.md): for every fixed \(0<\kappa\le1/4\), \(\kappa<\beta<1\), heat parameter, and nonnegative growing-order parameter, the existing vertical-contour relative rate is strictly negative. The proof covers all parameters analytically. It concerns that specific exterior upper envelope; it does not prove a limitation of the actual witness under sharper estimates.
* [Finite-crossing limit](../output/finite-crossing-limit.md): every fixed finite set of full modular crossing values has relative minimax cost at most \(Ca^{p+4}e^{-2\pi(1-\sqrt\kappa)^2a}\) for \(\kappa<\beta<1\), even when coefficients depend arbitrarily on a. A finite-dimensional norm argument retains the full continuous all-spin exterior. Above the HMR cap, the complete minimax stays bounded below conditionally, so the two limit orders differ.
* [Finite shell interpolation](../output/finite-shell-moment.md): m explicit signed scalar bumps solve m consecutive thermal-window constraints exactly and have exponentially small relative shell norm. Strict total positivity proves invertibility and alternating signs. The next unmatched window nevertheless retains the enlarged source-energy exponent, excluding this fixed-m prescription from the cheaper energy budget.

The review records are [heat-family-review.md](heat-family-review.md), [finite-crossing-review.md](finite-crossing-review.md), and [finite-shell-review.md](finite-shell-review.md). These are analytic results, not finite numerical optimizations. No new feasible κ or matching construction upper bound has been obtained.

## Consequence for the next calculation

Further scanning of the old heat-contour formula below κ = 1/4 is unnecessary. The active analytic replacement deforms the exact Bromwich contour across the zero singularity while keeping the negative singularity outside. Preliminary calculations suggest an improved upper envelope from a circle contribution and a shifted vertical line. The complete argument, integer-order bookkeeping, and any surviving family obstruction require review before they enter the canonical result.

The finite theorems identify a quantifier issue. A growing number of constraints or evaluation points that move with a may be useful, but constants and starting scales that are harmless for every fixed finite system can become exponential when that system grows. The complete threshold equation and Schur-energy upper bound must be controlled together. Exact solution of selected moments supplies neither automatically.

The objective remains the attainable fixed κ range for complete pure torus spectra. These results redirect the investigation; they do not redefine completion as classifying unsuccessful methods.
