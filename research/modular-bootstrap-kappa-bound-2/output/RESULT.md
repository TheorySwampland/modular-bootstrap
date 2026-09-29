# Research result

The optimization problem remains open. No new admissible infinite spectrum, larger existence interval, or sharper universal κ bound has been proved in this unit. The current inherited statements remain

\[
\kappa_*\ge0.142351\quad\text{under P1–P4},\qquad
\kappa_*\le0.411209376108679245\ldots
\]

The lower statement includes its displayed feasible value and has the full real-a and exact-gap quantifiers. The upper statement retains the published HMR functional theorem and the old unit's spectrum-class transfer. Neither determines κ₍*₎ or its attainability. See the [reference assessment](../input/reference-assessment.md) and [prior assessment](../input/prior-assessment.md) for the exact assumptions and evidence. The harmonic-envelope ceiling near 0.142356 constrains the old sufficient criterion only.

## New direct route

[Integer spectrum compactness](integer-compactness.md) proves a construction criterion without a modular completion or repair operator. At fixed a>0 and b>0, a target spectrum with exact shifted gap b exists if and only if finite integer spectra with a retained atom at b solve increasingly many full S-crossing samples with errors tending to zero. Positive gap and the thermal crossing samples supply all needed tail bounds automatically; integrality and the exact first level survive the limit.

The same theorem proves closedness of the feasible \((a,b)\) locus, attainment of the largest positive gap at each finite a where such spectra exist, and a useful density reduction: existence for every sufficiently large rational a at a fixed κ extends to all sufficiently large real a. A sparse central-charge sequence is insufficient. Finite-a attainment does not give asymptotic endpoint attainment when the existence threshold depends on κ.

The [independent review](../work/compactness-review.md) found no gap in the limiting and parameter arguments. The [finite grid criterion](../work/finite-grid.md) makes the reduction entirely finite at each stage: explicit cutoff, mesh, multiplicity cap, and rational coefficient margins give a bounded-integer linear feasibility problem. Exact existence is equivalent to feasibility of every stage. No stage has yet been solved in this formulation. The unsolved constructive step is to produce all stages at each fixed sufficiently large a. Letting a increase with the stage does not prove this criterion.

The complementary [crossing-cone theorem](../work/convex-formulation/duality.md), with [independent review](../work/convex-formulation/review.md), proves that the positive-real-measure relaxation has a closed crossing image and a complete finite-evaluation separating-functional alternative. The integer crossing image is closed but genuinely nonconvex; its closed convex hull is exactly the relaxed cone. Linear inequalities therefore cannot detect the additional integrality obstruction. The same note proves that a nontrivial modular change between two positive-gap spectra requires infinitely many removals and additions by total multiplicity. Finite spectral surgery cannot adjust the exact gap while preserving full modularity.

## Local crossing criterion

The [local criterion](../work/uniform-crossing-control/local-criterion.md) strengthens the direct route. At fixed a,b, it is enough to retain the exact gap, bound one positive thermal sum at a temperature s<1, and drive the full crossing residual to zero on a dense subset of one nonempty open patch where both modular images have height greater than s. This is again an equivalence with existence, with an explicit thermal cap supplied by the vacuum and gap.

One thermal bound gives compactness and convergence on that patch. Real analyticity propagates the limiting crossing identity to an imaginary-axis interval. Positivity of the Laplace transform then rules out a positive convergence abscissa, giving all-temperature convergence and full crossing. The [independent review](../work/uniform-crossing-control/review.md) and root review checked this continuation step in detail. Thus a finite-stage construction can stay on one compact patch; observations approaching arbitrarily hot temperatures are unnecessary. The approximants themselves may still have uncontrolled hot tails. No sequence meeting the criterion at every accuracy has been constructed.

The same result gives an equivalent all-mixed-derivative criterion at the self-dual point, provided one thermal cap is uniform over derivative order. The [analytic interpolation bound](../work/uniform-crossing-control/interpolation.md) gives a finite sample hierarchy on the patch, with sample count \(O((a+\log(1/\varepsilon))^2)\) at fixed geometry and proportional gap. Its [replayed Arb budget](../work/uniform-crossing-control/certificate.json) gives 358,801 sufficient node values for uniform absolute error below \(10^{-18}\) in one conservative example at a=30. This certifies the implication from node bounds to a uniform bound; no spectrum satisfying those node bounds is supplied, and no polynomial-time integer solver is claimed.

## Certified finite crossing witness

The [direct primal calculation](../work/direct-primal-numerics/README.md) produced explicit finite integer candidates at \(\kappa=1/5\), \(a=30\) and \(a=241/8\). They have exact shifted gaps 6 and 241/40, positive integer multiplicities, integer spins, uncensored support, and exact T invariance. An [Arb verifier](../work/direct-primal-numerics/certify.py) evaluates the full saved integers and exact rational parameters, certifying absolute reduced S-crossing residual below \(10^{-18}\) at all 18 specified points, including off-axis points. [Independent review](../work/direct-primal-numerics/review.md) and root replay both confirmed the certificates.

| a | Explicit integer data | Maximum absolute residual upper bound |
| --- | --- | --- |
| 30 | [CSV](../work/direct-primal-numerics/a-30_0-integer.csv), [certificate](../work/direct-primal-numerics/a-30_0-arb-certificate.json) | \(7.006\times10^{-19}\) |
| 241/8 | [CSV](../work/direct-primal-numerics/a-30_125-integer.csv), [certificate](../work/direct-primal-numerics/a-30_125-arb-certificate.json) | \(6.695\times10^{-19}\) |

The same verifier proves \(|R(1/2+6i/5)|>10^{115}\) for both candidates. They therefore fail full S invariance and are **not** elements of the target class. Positive real-weight LP discovery and 1250-digit refinement precede integer rounding, but the final finite-sample certificates depend only on the saved integer data and interval arithmetic. This is a concrete finite-stage result; it proves neither a new κ interval nor feasibility of every stage at either fixed a.

The [positive-tail test](../work/infinite-primal-mechanism/tail-completion.md) further proves that neither candidate can be completed by retaining its atoms and adding positive states. At the unfitted point 5i, both have strictly negative thermal crossing residuals. An exact repair must remove more than 99.99999% of their current primary thermal weight at inverse temperature 1/5; this fraction concerns thermal weight, not the number of levels. The [Arb certificate](../work/infinite-primal-mechanism/tail-completion-certificate.json) was independently replayed. Later finite candidates must be allowed to revise existing atoms substantially.

## Finite derivative barrier

The [finite-jet theorem](../work/universal-obstruction/finite-jet-barrier.md) gives a sharp warning about that order of quantifiers. For every fixed derivative order N and every fixed \(0<\kappa<1\), finite spectra with exact gap κa, positive integer multiplicities, integer spins, uncensored support, and all S-crossing derivatives through order N equal to zero exist for every sufficiently large real a. The threshold may depend on N. These spectra fail full S invariance and are not target objects.

The proof matches the positive S-transform of the vacuum by finite cubature, rounds the large multiplicities to integers, and corrects the tiny error by moving energies at fixed spin. [Independent review](../work/new-construction/finite-jet-review.md) checks the uniform inverse-function argument and all target properties retained by this partial construction. A [reproducible calculation](../work/universal-obstruction/check_finite_jet.py) and [saved output](../work/universal-obstruction/finite-jet-check.json) illustrate N=2,3 at a=30 and 30.125 with κ=1/2. The numerical errors are not rigorous certificates; the existence statement rests on the analytic proof.

The [isolated-vacuum moment ceiling](../work/direct-primal-route/moment-ceiling.md) shows why this particular construction cannot be extended to all orders at fixed a. An explicit nonnegative-on-support polynomial of degree less than \((8\pi/\sqrt\kappa)a+1\) has negative expectation in the isolated S-vacuum target. Beyond that order, even positive real measures with the desired gap cannot match all of its moments. Full modular crossing constrains only particular combinations of moments, so this ceiling does not bound κ for the actual problem.

The [thermal escape estimate](../work/direct-primal-route/thermal-escape.md) supplies a separate necessary cost for the actual finite crossing hierarchy. At fixed a,b>0, bounded residuals at i(T−1) and iT force the maximum energy to grow at least as aT²+O(T) and the total multiplicity at least as \(\exp(4\pi aT+O(\log T))\). Additional thermal samples localize most hot thermal mass near E=aT². A fixed energy range around E=a cannot cover this limit.

## Construction failure

The [theta analysis](../work/new-construction/theta-obstruction.md) and [product and cover analysis](../work/new-construction/product-cover-obstruction.md) test genuinely different construction mechanisms before any optimization of κ.

| Mechanism | Exact obstruction |
| --- | --- |
| Positive vacuum-free modular theta addition | A nonzero positive discrete uncensored addition must contain a scalar at shifted energy zero. |
| Reinterpret a fixed partition function at larger c | The old vacuum becomes censored or threshold data, and does not supply the new vacuum. |
| Ordinary product | A relative stress tensor is a forbidden \((2,0)\) primary. |
| Permutation orbifold | The invariant level-four vacuum sector retains a forbidden chiral primary. |
| Standalone positive Hecke cover of a pure seed | The mandatory \((2,0)\) stress-tensor state of the new vacuum module is missing. |

These are limitations of specified mechanisms, not bounds on the full spectrum class.

The [compact tangent argument](../work/infinite-primal-mechanism/compact-tangent.md), with [independent review](../work/infinite-primal-mechanism/compact-tangent-review.md), excludes another unjustified shortcut: finite Jacobian rank does not give a bounded inverse for correcting arbitrary increasingly numerous crossing residuals by uniformly bounded energy motion. Thermal suppression makes the infinite tangent operator compact. Under all-temperature uniform bounds on changing integer candidates, the worst-case inverse norm grows faster than every fixed power of the number of independent observations. A sole thermal cap gives a weaker quantitative bound. These statements leave open correction of the correlated analytic residuals arising in an actual construction.

## Universal obstruction audit

The [lightcone and rational-cusp audit](../work/universal-obstruction/literature-audit.md) separates a twist accumulation theorem from a strict twist-gap exclusion. The valid accumulation statements allow the pure boundary to be approached at arbitrarily high spin. A new direct self-dual derivative estimate shows that the required proportional gap automatically supplies the low-temperature family bound in Pal–Qiao's large-central-charge theorem; its spin regime remains much larger than a³. Proposed stronger exclusions require unresolved control in exponentially shrinking twist windows; the newer claimed no-go examined in the note has explicit sign and projector errors. This audit supplies no new universal dimension-gap bound.

## Continuation

The most direct new route is fixed-a integer feasibility on a compact open patch with one thermal cap. Its central requirement is a proof of feasibility at every accuracy, with one central-charge threshold independent of accuracy. The certified finite candidates show that selected full crossing equations can be matched with actual integer multiplicities beyond the inherited conditional κ endpoint, while their certified unsampled failures prevent extrapolation. Further work must control crossing between observations and permit substantial revision of existing atoms. The moment ceiling rules out reverting to the stronger isolated-vacuum matching target, and the compact tangent argument identifies the need for residual-specific analytic control. The [research log](../work/research-log.md) records ownership and the commit sequence.
