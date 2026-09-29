# Continuum tail review

The mathematical reduction and stated numerical inequalities in [dual.md](dual.md) pass independent review. No continuum exclusion or positive 151-row continuation follows from this review. The reviewed source SHA-256 is `966ba39d08e0207c46a87898ff81545b9c0f1f20f7b2d144f5bf4affc37374db`.

Reviewer: `/root/adaptive_crossing/scaling_review`, 2026-09-29. This review used the exact saved integer prefix, rational sample manifest, and rational dual coefficients. Their three SHA-256 values agree with the source note. The numerical replay below used independently written formulas at 1,280-bit Arb precision and did not import a repository implementation.

## Formula verification

The anchor kernel is exactly $-q(E)/\sqrt2$, with $q(E)=e^{-\pi E}(1-2e^{-3\pi E})$. Multiplying the $2i$ crossing equation by $-\sqrt2$ gives the stated positive tail mass $A$. Since $d_E=1-2e^{-3\pi E}$ increases and lies in $(0,1)$ on $E\ge28$, the bound $A\le P_\nu(1/2)\le A/d_{28}$ follows. Neither endpoint needs to be attained for this bound to be valid.

Writing $Q_I=\sum_I d q(E)$, the source identity

\[
\frac{D}{d_6}-P_I(1/2)-\frac{A}{d_{28}}
=\frac{Q_I}{d_6}-P_I(1/2)
+A\left(\frac1{d_6}-\frac1{d_{28}}\right)
\]

has the correct sign and normalization. Its first term is nonnegative because every frozen energy is at least $6$; its second is strictly positive because $A>0$ and $28>6$. Thus the common cap has a uniform strict margin throughout the anchor-compatible positive-tail class. Adding that cap does not reduce this class.

The probability change of measure and positive row scaling preserve every remaining equation. Taking real parts gives the cosine equations for any signed-spin positive tail; symmetrization preserves the fixed prefix, purity, anchor, and sampled equations. A cosine solution conversely gives a parity-symmetric real tail. This argument does not preserve integer multiplicities under averaging, so it is appropriately used as a real-weight relaxation.

The distinction between the ordinary convex hull and its closure is correct. For an actual probability barycenter of bounded features, a supporting hyperplane at a boundary barycenter forces the probability onto that face: its nonnegative distance to the hyperplane has zero expectation. Restricting to that full-measure set lowers the affine dimension. Repetition terminates with a barycenter in the relative interior of the closed convex hull, which is contained in the ordinary convex hull. Carathéodory then needs at most $151$ nodes. This proves the claimed finite real-tail reduction for an actual probability measure on strict finite nodes; it does not convert an arbitrary point of the closed outer hull into such a measure.

For the closed outer hull, bounded-energy sequences have subsequences with fixed integer spin and convergent energy. Unbounded-energy sequences have feature limit zero uniformly in spin. Consequently the feature image with the zero point is compact, and so is its finite-dimensional convex hull. Every added energy-$28$ point is a limit of allowed strict nodes; the zero point is a limit at unbounded energy. This establishes the asserted closure relation while retaining both possible failures of strict realization.

The exterior estimate uses the increasing denominator $d_E$ and decreasing exponentials with exponents $2\pi(y-1/2)>0$. The derivative formula includes the derivative $d'_E=6\pi e^{-3\pi E}$ and the correct shifted exponents. Its bound remains valid at $E=J$; the physical kernel has no square-root singularity there. Midpoint evaluation plus half-width times the left-endpoint derivative bound therefore encloses each full energy cell.

The outer polytope must contain the convex hull of all cell boxes and the exterior box; the proposed extended formulation does exactly this. Enumerating $0\le J\le\lfloor L\rfloor$ with energy interval $[\max(28,J),L]$, and covering all higher energies by the exterior box, leaves no spin or energy gap. The rational interval enclosure of the target enlarges the feasible set, so a verified infeasibility result would be safe. The proposed support-function inequality has the correct orientation.

As the cutoff grows and all cell, evaluation, and target errors shrink, the polytopes approach the compact hull. A point outside that hull has positive separation distance and is eventually excluded by a finite rational computation. This argument gives no exclusion procedure for an unrealizable strict target that still lies on the closed hull. The source explicitly preserves this limitation.

The conditional capacity compares tails satisfying all old moments. A finite-tail capacity above one yields the asserted exact convex interpolation with the previous tail. A finite-pool capacity below one supplies no continuum upper bound. The two one-atom tests later in the note are support-function witnesses, not conditional-capacity witnesses; the note makes this distinction correctly.

The stronger closed-capacity implication also passes review. The existing positive 150-node reserve makes the matrix with columns $(1,g_{\rm old})$ invertible, by the same nonzero row and column scalings that turn the anchor into the mass row. Approximate a closed-fiber overshoot by strict finite-node probability measures, with old-moment error $e_n\to0$. Mixing in $t_n$ of the old probability, where $t_n\to0$ and $\|e_n\|/t_n\to0$, leaves a positive reserve of order $t_n$. The proposed inverse-matrix correction has size $O(\|e_n\|)=o(t_n)$ and restores both the exact old moments and mass one. Its new-feature effect vanishes. Thus a closed capacity strictly above one does imply an actual strict finite real tail fitting the new target after a final convex interpolation. A closed capacity equal to one still requires an attainment argument. Monotone convergence of finite-support lower capacities requires nested or cumulative support pools; merely preserving the reserve does not ensure monotonicity.

## Independent numerical replay

The replay parsed all integer multiplicities and rational coordinates directly, counted a nonzero spin with twice its per-sign multiplicity, and rebuilt the vacuum, crossing kernels, normalization, and full rational dual independently. It verified that the manifest has $151$ observations, that $2i$ is the sole critical-height row, and that both transformed heights of every other row lie in $[7/8,8/7]$.

The following comparisons passed on Arb balls before decimal formatting:

| Quantity | Verified comparison |
| --- | --- |
| Anchor mass $A$ | $A>0$ |
| Uniform cap margin | $M-P_I(1/2)-A/d_{28}>5.86739132121\times10^{139}$ |
| Relative cap margin | $(M-P_I(1/2)-A/d_{28})/M>5.5240\times10^{-25}$ |
| Allowed thermal-mass width | $A(d_{28}^{-1}-1)<5.244\times10^{49}$ |
| Largest coordinate exterior bound | $\max_iU_i(128)<2.883\times10^{-61}$ |
| Analytic exterior envelope | $6.594677663703832\ldots\times10^{-61}<6.60\times10^{-61}$ |
| Old dual on atom $(147/4,19)$ | Greater than the exact old dual source |
| Old dual on atom $(225/8,0)$ | Greater than the exact old dual source |

The independently reproduced dual source is approximately $0.13985829249968150636$. The two anchor-normalized atom values are approximately $1.5086166434741168939\times10^{25}$ and $2.0693519646184752481\times10^{43}$. Both atoms lie strictly above the cutoff and satisfy purity. Since each already obeys the anchor and the stronger cap, neither an anchor shift nor the redundant cap can turn this fixed local-row direction into an excluding separator.

A separate 1,280-bit check of [the generation-three pricing functional](pricing-functional-generation3.csv), interpreting each saved decimal coefficient as an exact rational, gives the positive Cardy-scaled column response

\[
464716.180996345898337843373706402649790950510160667\ldots
\]

at $(E,J)=(273/8,2)$. The pricing CSV SHA-256 is `3b0e6d11f1a2201643c5ce18dca14af26285a1d3b7a2967c3e7be99800c6a3c6`. A further independent replay gives source $9690052.82554121489166015\ldots$ and anchor-exact one-atom value $5.11590177678372503247340\ldots\times10^{41}$, with the latter strictly greater in interval arithmetic. This disproves continuum separation by that fixed direction even after including the anchor and shared cap. It supplies no continuum capacity upper bound.

No numerical or mathematical discrepancy was found. A second subagent independently checked compactness, the unbounded-spin exterior box, and the ordinary-convex-hull barycenter argument. No excluding continuum dual, finite outer-LP infeasibility result, actual fourth-stage continuation, infinite sequence, or new bound on $\kappa_*$ is certified here.
