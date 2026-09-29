# Selected injection

This batch tests ways to select an extendable source for the common-frame recursion of [cumulative-jet](../cumulative-jet/README.md). It gives an exact positive variational criterion and rules out two concrete reference choices and a universal local filtering mechanism. It does not construct an infinite positive integer target or establish a new interval for \(\kappa_*\).

## Result

* [variational.md](variational.md) proves an exact clipped physical dual for a specified integer prefix and a positive real tail with finite weighted energy. At a fixed cutoff, bounded dual values give strong Galerkin convergence and allow a free finite integer prefix to be selected by compact minimization. The shell comparison requires the old prefix to have a comparator at the new depth. For growing cutoffs, the relevant quantity is the augmented action including energy already frozen into the prefix; a bound on the current tail alone does not control the sum of new-row injection energies.
* [profile.md](profile.md) gives target-specific necessary conditions on a finite-energy reference. If the reserve measure is dominated by the positive reference, finite-energy correction forces the canonical Gaussian spin distribution and the full leading polar term at the denominator-two cusp. Uniform allocation of a correct thermal Bessel density over the allowed spins fails the first test. Positive integer-spin periodization of the two-chiral S-vacuum density passes the first and fails the second. Compact gap truncation and a finite prefix do not fix either failure.
* [filter.md](filter.md) proves that a universally thermal-S commuting positive energy kernel must be the identity if it fixes every atom in an open energy interval and has exponentially small incoming influence in the square root of energy. This covers ordinary local energy smoothing and bounded transport as proposed universal selection tools. A nonlinear choice on one source fiber, a filter fixing just one finite prefix, and a general spin-mixing operator remain outside the theorem.

The angular theorem identifies a missing feature of a reference chosen only from Cardy growth. Matching the identity cusp, even with the correct two-chiral spin profile, is insufficient for finite energy in a dominated reserve metric: the denominator-two cusp has the same exponential rate as the correction bound but a strictly larger power prefactor. The estimate does not determine the status of higher-denominator cusps.

## Remaining premise

An exact positive real completion is not by itself a finite-energy comparator for an arbitrary frozen integer prefix. The vacuum's bare source functional already has infinite energy in natural reserve metrics. A successful variational construction must therefore choose a suitable asymptotic reference and quantitatively bound its centered, positivity-constrained integer-prefix dual along increasing cutoffs. No such bound is proved here.

The fixed-cutoff theorem is an exact test, and the angular and cusp theorems are explicit necessary conditions that exclude two plausible choices. The growing-prefix selection problem, compatibility of its augmented action with a positive Cardy reserve, and the existence of the target spectrum remain unresolved.

## Review

The variational note and filter note each record a complete independent proof review. Their assembled arguments were also read by the coordinating agent. The separate [profile review](profile-review.md) records the independent check of the thermal comparison, angular concentration, and rational-cusp obstruction, including the two-chiral density normalization.

All results use the shifted primary energy and the spectrum convention in [the problem](../../input/problem.md). No canonical research file was edited by this batch.
