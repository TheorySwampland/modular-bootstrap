# κ range and repair obstruction

## Result

This exploration identifies a sharp exponential obstruction in the existing complete repair mechanism and now gives exact spatial formulations for continuing beyond that obstruction. It does **not** determine the optimal κ over all constructions permitted in [the problem](../input/statement.md). Research remains active.

For the shaped domain Ω_B and the inherited canonical modular kernel, the new proof gives

\[
\boxed{\lim_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}=8\pi,}
\]

where X is the full or even all-spin compression, or either associated spinning Schur complement. It also proves that a uniform complete-repair estimate in the polynomial exterior norm

\[
N_B(r)=\sup_{(E,J)\notin\Omega_B}\frac{|r_J(E)|}{(E+2)^2}
\]

with source weight exp(q√(B² − BE + J²/4)) must have q ≥ 4π. Every fixed q > 4π is available in the inherited upper-estimate family, so this necessary coefficient matches that family's limiting coefficient. An estimate exactly at q = 4π is not proved.

For the actual vacuum gap source, its complete correction in this exterior norm has a lower rate equal to the limiting absolute weighted-source rate, and its inverse quadratic energy has an exact matching rate. These results close two proposed routes to improving the old sufficient κ interval: decreasing the uniform coefficient q below 4π, and decreasing the actual source's inverse-energy rate while retaining these objects and norms.

There is now a quantitative physical construction at the benchmark κ = 1/10: for every a ≥ 100, [exact moment interpolation](physical-moment-cost.md) matches the actual all-spin vacuum-source moments of orders 32 through 32 + floor(a/16) using a signed scalar shell numerator. Its relative reserve cost has upper logarithmic rate strictly below −3/80. This controls arbitrary coefficients in the growing family and uses the distributed source itself. It does not yet control the complete repair energy or threshold, so the κ bracket is unchanged.

The [Gram reduction](physical-cost-gram.md) supplies an explicit Riesz profile with the same growing-family rate. At a = 200, [validated integration](physical-cost-certificate.md) certifies exact matching of orders 32–44 by this actual-source profile with relative norm below 3.2990 × 10⁻⁴. This finite certificate has passed independent replay.

The new [angular obstruction](scalar-shell-energy.md) settles its missing energy question within the present sufficient-budget architecture: every scalar-only shell output, regardless of its coefficients, reserve bound or matched moment count, has root-energy rate at least 4π[1/√10 + √(3/80)] = 6.407302… > 2π at the benchmark. Without a threshold constraint excluding zero output, this rate is also the exact infimum over scalar outputs. The proof uses an exact modular null function whose scalar row vanishes, and a nonzero signed all-spin vacuum-source saddle. This excludes scalar-only outputs from the stated energy budget; it does not exclude spinning output, sharper spatial estimates or κ = 1/10 spectra.

A [finite-spin theorem](finite-spin-energy.md) now extends the same energy lower bound to every fixed finite set of output spins, and to a bounded number of moving rows with maximum spin o(√a). The proof constructs an exact modular null row annihilating the selected output rows and computes its nonzero actual-source projection. Thus these classes cannot attain the current sufficient energy budget, regardless of how many moments they match. For a successful bounded-row family, the maximum spin divided by √a must have a positive lower limit. This conclusion does not cover a growing number of rows or a sharper spatial observation estimate.

The [three-row correction](spinning-moment-correction.md) remains a valid cheap cancellation, but its [successor witness](spinning-successor.md) explicitly exhibits another residual of the same energy exponent. A [growing angular construction](spinning-window-cost.md) can also match orders 64 through 64 + floor(a/50) while preserving every energy-only pairing, at relative-cost rate below −3/25. The finite-spin energy obstruction still applies.

Allowing the spin support to grow gives a stronger constructive result: the [two-variable theorem](two-variable-moment.md) matches (N + 1)(K + 1) independent actual-source moments with N = K = floor(a/256), using spins of magnitude at most a/50. Its relative cost has rate below −9/64. All rows are genuine modular null functions; their starting Bessel order is 64 + 4K, which avoids cutoff distributions. The new [union theorem](mixed-thermal-union.md) also retains the entire original thermal family through 32 + floor(a/16), with total relative-cost rate below −3/80. It controls arbitrary cancellation between both families; no complete energy upper bound follows from their quadratic dimension.

The [common thermal moment](common-moment-cost.md) can separately be added to the original scalar family with unchanged cost exponent. At a = 200, one new validated integral and independent replay certify the explicit fourteen-moment profile below 0.029777978 in relative norm. This removes the specified common-moment residual exactly; the true inverse threshold retains an uncontrolled energy-dependent remainder.

There is now an exact [moment-to-energy transfer](mixed-energy-transfer.md). A finite inverse-weighted cross-Gram quantity ν_d, together with a certified inverse approximation error e_d, gives Q(f) ≤ (ν_d + e_d)‖f‖² for every exactly matched numerator. The missing estimate is an upper bound on ν_d. A scalar square-root row proves that exponentially accurate approximation of the whole Taylor compression range by the present mixed span is impossible; that stronger failure does not imply failure on the actual dangerous modes.

The [augmented threshold theorem](augmented-threshold-capacity.md) restores exact finite-scale compatibility after adding the common moment: the true threshold row is strictly independent of every such finite thermal family. An attained correction has optimal relative cost |e|/Δ⁺, where e is the true threshold defect and Δ⁺ is an explicit positive weighted distance. Positivity of Δ⁺ supplies existence, not an adequate asymptotic cost bound.

The finite-spin obstruction also has a [uniform growing extension](growing-spin-obstruction.md): it still holds when M = o(√(log a/log log a)) and the maximum selected spin is at most a^(1/2 − ε) for some fixed ε > 0. Positive Bessel integral formulas and quantitative signed-Gaussian estimates justify the growing-order limit. This conservative range does not include the constructed linear spin family.

The remaining κ bracket is

\[
\boxed{\frac{5\sqrt5-11}{2}\ \le\ \kappa_*(\mathfrak C)\ \le\
0.411209376108679245\ldots}
\tag{1}
\]

for any admissible construction class containing the optimized shaped MWK family, **conditional on that family's stated quantitative analytic premises**. The lower endpoint is a supremum lower bound furnished by every strictly smaller fixed κ; it is not a claim of endpoint realization. The upper endpoint is a universal torus bound transferred from a published analytic theorem. Without importing the quantitative shaped-construction premises, the accepted lean-2 input still gives the unconditional lower bound 1/M for one fixed integer M > 100, with its stronger exact-gap statement.

## Definition and quantifier

Throughout c_L = c_R = c, a = (c − 1)/12, Δ = h + h̄, J = h − h̄, and E = Δ − a. A fixed parameter κ is selected **before** the unbounded family of central charges. The optimized exact-marker variant has Δ₁ = (1 + κ)a, where Δ₁ minimizes over all spins.

The admissible objects are the complete pure torus spectra from the [contract](../../modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean): one prescribed Virasoro vacuum, positive nonvacuum left/right weights, positive integer multiplicities, integer spins, local finiteness, thermal convergence at every positive temperature, full S and T invariance of the same character partition function on the upper half-plane, and E ≥ |J| including its boundary. No OPE or higher-genus assumption is added.

For any specified output class C(c), use the problem's definition

\[
\kappa_*(\mathfrak C)=\sup\bigl(\{0\}\cup
\{\kappa>0:\exists c_n\to\infty,\ \exists Z_n\in\mathfrak C(c_n),\
\forall n,\ \Delta_1(Z_n)\ge(1+\kappa)(c_n-1)/12\}\bigr).
\]

The universal upper bound covers every subclass of the full admissible class. The golden lower bound applies to a class containing the optimized shaped construction with its required analysis. No claim transfers an upper bound on a certificate or operator norm into an upper bound on every permitted spectrum construction.

## Proof map

| Claim | Precise scope and evidence |
| --- | --- |
| One fixed κ = 1/M > 0 exists | Accepted [lean-2 theorem](../../modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Counterexample.lean), inspected at repository baseline `bdf28049d95cdaeb41fd3d83c209f8227a16378c`. Every sufficiently large integer n has c = 12Mn + 1 and exact gap (M + 1)n. |
| Every fixed 0 < κ < (5√5 − 11)/2 is feasible | Inherited shaped construction, conditional on its quantitative analytic premises; [contract audit](../work/feasibility-audit.md). Geometry is fixed before taking sufficiently large integers K with a = 100K/31. The no-lattice, half-open variant has exactly one scalar at b and all other primaries above b. |
| Sharp full inverse rate 8π and uniform repair coefficient 4π | New [thermal-window proof](inverse-rate.md), with an explicit domain argument for the all-spin null functional and independent [review](../work/inverse-review.md). The inverse upper rate retains the inherited all-q estimate as a premise. |
| Actual source cost in polynomial norm and inverse energy | New source-specific consequence in [the same proof](inverse-rate.md), using the leading vacuum factor and smaller remainder. It applies to fixed 0 < κ < β < 1. |
| Arbitrary protection shapes cannot improve the original global certificate | New [geometry theorem](protection-geometry.md): with the prescribed source fixed, inclusion monotonicity and a rectangle energy lemma optimize the global-energy/minimum-vacuum objective over bounded measurable protection sets. The shaped family already attains its optimum and golden threshold. Spatial relative estimates and changed sources are outside this conclusion. |
| Exact full-source rate and model optimum | New [rate analysis](rate.md): scalar domination across energies removes a historical auxiliary spin condition, and the complete two-branch source maximum is computed analytically. |
| Golden endpoint fails the displayed quarter-budget certificate | [Rate analysis](rate.md): its upper envelope is at least a positive constant times a²⁵ at κ ≥ κ_g. This is failure of that sufficient test, not failure of the spectrum. |
| κ ≤ 0.411209376108679245… universally | [Universal-bound transfer](universal-bound.md) of Hartman–Mazáč–Rastelli, arXiv:1905.01319v2, retaining the published functional theorem. Positive thermal characters and contour swapping suffice; no genuine CFT/OPE assumption is needed. |
| κ ≤ 1 without a literature functional theorem | Independent, weaker [elementary thermal proof](thermal-bound.md), checked directly from the spectrum contract. |
| Exact complete relative-repair minimax | New [full-S/T duality](relative-duality.md), with attainment at finite value and an increasing finite-constraint hierarchy on the untruncated exterior. This optimizes measurable signed repair; positive integer completion remains a separate conditional step. |
| A convergent relative thermal dual strictly improves the cubic rate | New [heat-window theorem](relative-control.md), with a proved small-parameter improvement and an exterior contour bound. The available rate has not established a stronger κ upper bound. |
| Exact shell criterion and nonnegative-profile obstruction at κ = 1/10 | New [compact-shell theorem](relative-control.md), including threshold, pointwise reserve, energy, and remote tail. Every nonnegative shell output at the stated benchmark fails the base-energy cap; signed output remains unresolved. |
| The present heat-contour rate cannot be positive for κ ≤ 1/4 | New [analytic family limit](heat-family-limit.md), covering every fixed protection scale, heat parameter, and nonnegative growing-order parameter. It limits this exterior majorant, not a sharper analysis of the actual witness. |
| The actual single heat-window family is exponentially weak for κ ≤ 1/4 | New [contour shift](heat-saddle.md), [contributing-cycle proof](heat-cycle-lemma.md), and [actual exterior lower bound](heat-tail-lower.md). They cover every fixed protection scale, heat parameter, and nonnegative growing-order parameter for the specified adjacent-order witness. They do not cover arbitrary combinations or scale-dependent parameters. |
| Moving signed shell shapes require unbounded aggregate sign complexity | New [moving-shell theorem](moving-shell-moment.md), uniform over arbitrary widths, locations, and collision rates of each fixed number of ordered positive shapes. Above the golden rate barrier, a reserve-bounded compact repair attaining a strictly cheaper energy rate must have increasingly many sign blocks in its net energy density. |
| Fixed finite full-modular constraints have exponentially small repair cost | New [finite-crossing theorem](finite-crossing-limit.md), uniform over arbitrary a-dependent coefficients. All energies and spins remain in the denominator; an effective large-scale obstruction must change or enlarge the constraint set. |
| Controlled growing crossing grids need at least order a/log a constraints | New [quantitative grid theorem](constraint-complexity.md), for bounded positive heights and polynomial node separation. Arbitrary scale-dependent coefficients remain allowed; this is a necessary complexity rate, not a full-modular obstruction. |
| A limiting shell model matches linearly many moments within reserve | New [signed extrapolation theorem](shell-extrapolation-model.md): exact cost exponent per order and a unique saturated alternating optimizer. The benchmark N = floor(0.23a) fits the model budget. The physical theorem below proves a smaller linear band; transfer at this model slope and complete energy control remain open. |
| Exact physical windows stay positive through a linear order band | New [physical-window theorem](physical-window-moment.md): for a ≥ 200 and orders 32 through 32 + 0.23a, the benchmark shell has a uniform positive sandwich. Exact finite-a independence and the actual finite-moment dual are established; the cost theorem below bypasses higher determinant signs. |
| Actual physical moments can be matched through a linear order band | New [physical cost theorem](physical-moment-cost.md): for every a ≥ 100 and finite N, exact all-spin vacuum-source moments admit a scalar shell output with cost at most a constant times a¹³(2N+66)⁴82^(2N+66) exp(−w_min a). Choosing N = floor(a/16) gives rate below −3/80. A norm-minimizing output has at most 2N+66 switches. No complete energy or threshold bound is supplied. |
| A positive Gram norm computes physical cost up to polynomial factors | New [Gram theorem](physical-cost-gram.md): the exact weighted L¹ dual norm is polynomially equivalent to √(bᵀG⁻¹b). The explicit actual-source Riesz profile has relative norm at most √(3M)√(bᵀG⁻¹b), retaining the growing-family exponent. A componentwise vacuum-remainder bound supports rigorous finite calculation. |
| Thirteen actual-source moments have a certified explicit profile at a = 200 | New [finite certificate](physical-cost-certificate.md): orders 32–44 match exactly with relative norm below 3.2990 × 10⁻⁴. The stored ball matrix and source data pass independent 768-bit replay. This is a finite moment certificate, not a threshold, full-energy, or spectrum certificate. |
| Scalar shell freedom cannot lower the complete source-energy exponent | New [angular theorem](scalar-shell-energy.md): for 0 < κ < γ/(1+γ), every scalar-only shell output has root-energy rate at least 4πM(κ,γ), uniformly over arbitrary scale-dependent coefficients. Any scalar admissible set containing zero has exactly this infimum rate before a threshold restriction. The benchmark rate exceeds 2π, closing the scalar-output route within that sufficient energy budget. |
| One obstructing angular projection admits a cheap spinning correction | New [three-row construction](spinning-moment-correction.md): outputs on spins 0 and ±1 cancel the actual-source angular witness exactly and preserve every energy-only pairing. Adding them to the actual Riesz family retains the N = floor(a/16) thermal matches and strict relative-cost rate below −3/80. It does not control the remaining angular directions, full energy or threshold. |
| Every fixed finite spin support retains the enlarged energy exponent | New [finite-spin theorem](finite-spin-energy.md): the lower bound is uniform over arbitrary shell outputs on a bounded number of rows with maximum spin o(√a), including every fixed finite set. An exact row annihilator has a strictly nonzero signed actual-source Gaussian. It excludes the sufficient energy budget, not arbitrary spatial estimates or spectra. |
| The explicit first spinning correction has an expensive successor residual | New [successor theorem](spinning-successor.md): applying the Laplacian to its canceled witness gives residual coefficient 11π²/15 and again forces root-energy rate 4πMγ. Six exact arithmetic checks support the separately reviewed analysis. |
| A linearly growing angular family can be matched on three spin rows | New [angular cost theorem](spinning-window-cost.md): N = floor(a/50) actual-source windows match with relative rate below −3/25 while preserving all energy-only pairings. A differential Green estimate controls the missing source derivatives; the finite-spin energy obstruction remains. |
| A quadratically growing family of genuine modular null moments is affordable | New [two-variable theorem](two-variable-moment.md): N = K = floor(a/256), starting order 64 + 4K and spins at most a/50 give (N + 1)(K + 1) independent exact matches at rate below −9/64. A tensor interpolation bound controls arbitrary coefficients. No identification of the full small-eigenvalue space is claimed. |
| The common thermal moment preserves the growing cost exponent | New [augmented theorem and certificate](common-moment-cost.md): the original thermal band plus its value-one condition has an explicit actual-source Riesz output at rate below −3/80. At a = 200, N = 12 and s = 6, its relative norm is below 0.029777978. It does not impose the true inverse threshold. |
| The original thermal band and quadratic angular family can be matched jointly | New [union theorem](mixed-thermal-union.md): T = floor(a/16), N = K = floor(a/256) retain T + 1 + K(N + 1) independent constraints for sufficiently large a, at total relative rate below −3/80. A full scalar-module bound and physical spin-measure comparison control arbitrary cancellation. |
| Full energy after mixed matching has an exact finite weighted certificate | New [transfer theorem](mixed-energy-transfer.md): Q(f) ≤ (ν_d + e_d)‖f‖², with the Hilbert cross-Gram matrix, inverse signs, finite gap and compensated lift retained. ν_d remains unevaluated. Whole Taylor-range approximation has a polynomial lower obstruction and cannot substitute for the weighted bound. |
| A slowly growing spin family still cannot meet the energy budget | New [uniform theorem](growing-spin-obstruction.md): d = 2M + 1 with d² log(d + 2) = o(log a), and maximum spin at most a^(1/2 − ε), retain the actual-source energy exponent. Wider growth scales need a sharper signed-source estimate. |
| True threshold completion remains compatible after the common moment | New [capacity theorem](augmented-threshold-capacity.md): the true scalar row is independent of every finite augmented thermal space, without an assumption on its square-root coefficient. The attained optimal correction has norm |e|/Δ⁺; neither Δ⁺ nor the normalized actual-source defect has the required asymptotic bound. |
| Infinite analytic angular traces are complete, but finite towers have exact invisible directions | New [structural theorem](laplacian-tower.md): all Laplacian S identities on the imaginary axis imply full S invariance for the same real analytic reflection-even function. Binomial signed spin densities show that every finite tower misses a nonzero direction, even when all energy tests are retained. This is not an energy obstruction. |
| Omitted Riesz moments and threshold residual have certified finite energy costs | New [residual certificate](riesz-residual.md): at a = 200, the n = 64 residual is about 1.70 × 10¹⁰ times its source moment. A separate [value-one thermal identity](riesz-threshold.md) controls the true threshold and every subsequent energy-pushforward-zero correction. Directed finite bounds are retained; they do not imply an asymptotic feasibility or exclusion result. |
| Growing compact windows quantify required residual accuracy | New [source and tail theorem](growing-compact-window.md): the stricter base-energy comparison reaches order slope 0.24873612077…, while the sufficient remote-tail estimate has single-window comparison threshold 0.02547931154…. The actual matched order range exceeds the latter. These are necessary residual-accuracy conditions under a chosen energy cap; no omitted moment is assumed to retain its source size, and no complete energy upper bound is proved. |
| The full physical shell optimizer has an exact attained dual and projection characterization | New [optimizer theorem](shell-optimizer.md), including threshold, energy, endpoint qualifications, and a primal–dual gap. It shows why complete reserve saturation from the finite-moment model cannot be inferred for the full physical problem. |
| Every finite physical moment family admits exact threshold completion | New [threshold theorem](moment-threshold.md): scalar analytic independence gives finite-scale compatibility; an attained quotient-space correction and a sharp augmented-cost comparison isolate the missing normalized defect. A spin-balanced alternative preserves every thermal window. No affordable uniform threshold or energy bound is asserted. |
| Full operator, energy, and threshold errors admit a finite-coefficient reduction | New [operator compression theorem](operator-compression.md): O(a²) retained rank gives any prescribed exponential accuracy under the inherited analytic bounds. A finite-coefficient clipped optimizer and exact threshold correction provide sufficient feasibility conditions; a relaxed proxy problem gives a complementary exclusion certificate. No finite coefficient or optimizer has been numerically certified. |
| The full shell has at most O(a²) small eigenvalues | New [spectral-count theorem](concentration-transfer.md), combining the full operator approximation with compensated-lift min–max. This counts every eigenvalue below any threshold at most 1/2, but does not identify the bad space or show that its source projections can be matched within reserve. |
| Exact finite shell interpolation is cheap but retains an uncontrolled mode | New [finite-moment construction](finite-shell-moment.md): m explicit signed bumps solve m selected thermal moments with a decaying relative norm; the next window still forces the enlarged energy exponent. This does not solve the full shell criterion. |

## Limiting mechanism

Set b = κa and B = βa. For q > 0 let r = q/(4π). The exact leading absolute source cost is 4πM_r, where

\[
M_r(\kappa,\beta)=
\begin{cases}
\sqrt\kappa+r\sqrt{\beta(\beta-\kappa)},
 &\kappa\le\beta/(1+r^2\beta),\\
\sqrt{\beta(1+r^2\beta)},
 &\kappa\ge\beta/(1+r^2\beta).
\end{cases}
\]

The existing proof compares this global exterior coefficient with the smallest exterior vacuum action 4π√β. Its negative-rate condition permits exactly

\[
\kappa<\left(\frac{4\pi}{q}\right)^2\frac{5\sqrt5-11}{2}.
\]

The new necessity q ≥ 4π explains why optimizing this uniform absolute-norm mechanism cannot enlarge its golden endpoint. For the original vacuum deletion source, with h = (Rν_b)|Ω and Q = ⟨h,P_Ω⁻¹h⟩, the new witness also gives

\[
\liminf_{a\to\infty}\frac{\log N_{\beta a}(r_{\rm gap})}{a}
\ge4\pi M_1(\kappa,\beta),\qquad
\lim_{a\to\infty}\frac{\log\sqrt Q}{a}
=4\pi M_1(\kappa,\beta).
\]

The exterior result is a lower bound for the stated source and norm. The inherited q > 4π family approaches that lower rate as q decreases to 4π; this does not assert that one fixed anchor geometry attains the limiting coefficient. The inverse energy is independent of the auxiliary anchor geometry, so the same upper-estimate family proves its exact rate.

The original witnesses are normalized compact Bessel windows minus their thermal Hankel transforms. Their exterior tail is exponentially small in B and polynomial in E. This achieves the sharp inverse and polynomial-norm exponents. Their absolute integral against the spatial vacuum comparison exp(2π√a S(E,J)) diverges, so those witnesses cannot establish failure of the actual *relative* positivity budget. The heat-regularized family has a convergent pairing and a strictly improved necessary relative rate. The new contributing-cycle analysis nevertheless proves its actual single-window ratio is exponentially small throughout κ ≤ 1/4 for all fixed parameters in that family. A stronger dual in that range must change the family, combine witnesses, or use parameters varying with scale.

The new shell formulation permits output on Ω_C minus Ω_B while controlling the distant tail through the full compact seed energy. At (κ,β,γ) = (1/10,1/5,1/4), the base energy would allow a decaying remote relative error, whereas exactly clearing the shell incurs an excessive enlarged-source energy. A single positive bump can cheaply cancel one thermal moment, but an adjacent-window combination proves that every nonnegative shell output still incurs the enlarged energy exponent. The moving-shell theorem strengthens this conclusion: the net lower-shell energy density must have a sign-block count tending to infinity to attain the cheaper energy cap. This follows uniformly even for moving and coalescing blocks, and extends to every fixed geometry with M(κ,γ) > √γ, including the same architecture above the golden threshold. It does not provide a growth rate, construct the required oscillatory output, or exclude κ = 1/10 in the allowed spectrum class.

## Endpoint and next question

Neither the golden endpoint nor the universal upper endpoint has been realized or excluded as a spectral endpoint. No new feasible κ larger than the inherited golden range is claimed. The explicit certified historical tuple remains κ = 0.090169943749 at a₀ = 10¹⁶, on its stated analytic premises.

The most relevant next problem is the full signed shell criterion, including the threshold anchor. The actual single heat-window family is analytically insufficient throughout κ ≤ 1/4 at fixed parameters, and controlled crossing grids need growing complexity. On the constructive side, the exact physical cost theorem now matches orders 32 through 32 + floor(a/16) of the actual all-spin source with exponentially small relative reserve. A positive Stieltjes interpolation determinant controls arbitrary coefficient cancellation; perturbed Chebyshev nodes give an explicit cost bound without fixed-order asymptotics. The model's larger slope 0.23 has not been transferred.

The Gram reduction turns this moment construction into the explicit formula r/H = Σᵢ(G⁻¹b)ᵢkᵢ. Its actual-source correction is retained, and the thirteen-moment finite certificate reaches N = floor(a/16) at a = 200. The angular theorem now proves that this scalar-only profile cannot attain the proposed asymptotic energy cap. Its witness Ψⱼ = J²[J²v⁽⁴⁾ + 6Ev⁽³⁾ + 9v″] pairs to zero with every scalar output and retains the actual source exponent. Adding further scalar thermal moments cannot remove this obstruction. The next construction must use spinning output to control that angular direction and the remaining full operator, or obtain a spatial estimate that permits the larger energy.

The finite-spin question is now settled for bounded row count and maximum spin o(√a): every such output retains the excessive energy exponent. This includes all three-row corrections, even the new construction matching a linear angular band while preserving every energy-only pairing. The explicit first bump also has a calculated successor residual. Further effort within fixed small spin sets cannot close the current energy criterion.

The new constructive direction uses a growing spin set and a rectangle of Laplacian powers and Bessel windows. The union theorem now retains the earlier low-order thermal band as well, without worsening its proved cost exponent. The transfer theorem supplies an exact bound for the remaining full energy in terms of the inverse-weighted cross-Gram spectrum. The whole-range alternative fails because the canonical Taylor space contains a scalar √E row whose distance from the current span has a polynomial lower bound. Its overlap with actual dangerous modes remains unknown. Adding or controlling that direction and bounding the remaining weighted spectrum are concrete next steps. A separate route seeks spatial observation bounds compatible with the larger total energy.

The infinite Laplacian tower has a qualitative analytic uniqueness theorem, but it does not provide a finite approximation rate or prove completeness of the chosen Bessel tests. Explicit binomial spin densities are invisible to every energy test through any prescribed finite angular order. These directions also suggest corrections preserving all existing selected moments, though their relevant energy and threshold effects still need estimates.

The growing compact-window theorem supplies the corresponding energy comparison. A source-sized residual at order slope θ forces a stated root-energy rate K(θ). The base-energy cap requires exponential residual cancellation until θ ≈ 0.248736. The remote-tail upper estimate permits a larger energy budget; its corresponding comparison threshold is only θ ≈ 0.0254793. The physical matching theorem exceeds this latter range. This does not bound the unmatched residuals, linear combinations, other spin-sensitive directions, or the full energy. The two energy targets must therefore remain distinct.

The full threshold-and-energy optimizer has an exact projection characterization and primal–dual gap. The common-moment augmentation removes one explicitly identified residual at the same reserve exponent, with a finite fourteen-moment certificate. It does not complete the true threshold, which differs by an energy-sensitive tail term. The old origin-independence argument has now been replaced: entire continuation of the interior Bessel formulas grows incompatibly with the actual threshold row, proving strict independence after augmentation. The attained capacity quotient and normalized actual-source defect are explicit, but their required asymptotic bound is missing. The complete operator admits a finite-rank reduction with controlled inverse error while retaining the identity complement; what remains is a bound on the actual weighted cross-Gram spectrum or a source-specific optimizer, together with threshold cost control.

The geometry theorem now extends the original global-energy certificate obstruction to arbitrary bounded measurable protection sets with the source held fixed: the shaped family already optimizes that objective. Spatially varying estimates, correlated initialization, changed shell prescriptions, and different repair architectures remain allowed and are not excluded. A bare scalar inverse improvement cannot settle the full problem, since the obstruction is already present in the even spinning Schur complement.

## Reproduction and evidence limit

The finite arithmetic certificate [rate-certificate.json](rate-certificate.json) is generated by [verify-rate.py](verify-rate.py) with Python standard-library rational arithmetic. It checks thermal derivative identities, the golden algebraic value, and the rigorous elliptic constant enclosure. The [historical replay](../work/replay/README.md) reran 228 comparisons from rounds 13, 18, and 19 without changing inputs. The separate Bessel-window check is a numerical sanity check of the analytic transform identity, with its parameters and dependency recorded beside its source.

The [shell certificate](../work/shell-certificate.json) verifies nine exact rational rate comparisons; it does not decide the full shell criterion. The [heat record](../work/heat-window.json) contains exploratory floating-point optimizations, with independent replay and separate analytic review scopes. Negative sampled rates do not prove feasibility or a global limitation of the family.

The [heat-cycle certificate](heat-cycle-certificate.json), reproduced by its [exact checker](verify-heat-cycle.py), verifies the rational contour margins and supporting Taylor bounds. The [extrapolation certificate](extrapolation-certificate.json), reproduced by its [exact checker](verify-extrapolation.py), verifies eleven strict benchmark comparisons. These computations certify finite inequalities only; the contributing-cycle and model-cost theorems have separate analytic proofs.

The [physical-window checker](verify-physical-window.py) and its [certificate](physical-window-certificate.json) retain 21 exact comparisons for the uniform order range and small-scale counterexample. They do not certify any higher determinant or physical norm bound.

The [physical-cost checker](verify-physical-moment-cost.py) and [certificate](physical-moment-cost-certificate.json) retain 30 exact rational comparisons for the interpolation constants and both sufficient order slopes. The [growing-window checker](verify-growing-compact.py) and [certificate](growing-compact-certificate.json) retain ten directed checks for both energy comparisons. Their analytic source, interpolation, and energy arguments passed separate independent review.

The [Gram arithmetic checker](verify-physical-cost-gram.py) retains eight exact comparisons. The separate [validated integration program](verify-physical-cost.py), pinned to python-flint 0.9.0 and FLINT 3.6.0, certifies the five- and thirteen-moment profiles using 115 and 351 integrals. The [finite report](physical-cost-certificate.md) records parameters, complete ball matrices and source vectors, reproduction commands, and independent review. Full-precision serialization resolves an initial saved-matrix replay failure; both final certificates replay successfully.

The [angular checker](verify-scalar-shell.py) passes five exact rational checks, including the Weyl-algebra operator identity; closure and the source saddle have independent analytic reviews. The [residual verifier](verify-riesz-residual.py) refines only the 91 Gram integrals when the old enclosure is insufficient for omitted-moment cancellation, then reuses the saved source data. The final [record](riesz-residual.json) passes independent 896-bit reconstruction. Its [tail checker](riesz-tail-bound.py) verifies three tail upper bounds and three complete-energy lower bounds, including the threshold-six condition. These finite lower bounds do not supply a complete energy upper bound.

The [successor checker](verify-spinning-successor.py) passes six exact algebraic and coefficient checks. The [common-moment verifier](verify-common-moment.py) uses one new integral and the unchanged saved Gram/source records; a root replay after promotion used zero integrals and reproduced the bound below 0.03. Full analytic reviews of the finite-spin, common-moment, and two-variable theorems are retained separately. Their arithmetic checks do not replace closure or full-source arguments.

The [tower checker](verify-laplacian-tower.py) verifies 13 exact binomial families, and the [union review](../work/mixed-thermal-union-review.md) retains five rational constant checks. The growing-spin theorem uses uniform positive Bessel integral estimates, not sampled large-order fits. The threshold independence proof uses fixed-parameter analytic continuation; its capacity estimate is not a numerical inverse calculation. No value of the transfer matrix ν_d has been certified.

The sharp window, relative duality, and shell results are analytic proofs under their enumerated premises, not inferences from finite matrices or sampled cutoffs. The new Gram and moment data certify only the stated finite profiles. No spectrum, integer ceiling, or discrete spectral node list was computed. This unit performs no Lean formalization. Independent reviews and unsuccessful route limitations are retained under [work](../work/STATUS.md).
