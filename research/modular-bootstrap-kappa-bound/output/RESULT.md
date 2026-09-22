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
| A limiting shell model matches linearly many moments within reserve | New [signed extrapolation theorem](shell-extrapolation-model.md): exact cost exponent per order and a unique saturated alternating optimizer. The benchmark N = floor(0.23a) fits the model budget; uniform transfer to physical windows and complete energy control remain open. |
| Exact physical windows stay positive through a linear order band | New [physical-window theorem](physical-window-moment.md): for a ≥ 200 and orders 32 through 32 + 0.23a, the benchmark shell has a uniform positive sandwich. Exact finite-a independence and the actual finite-moment dual are established; higher determinant signs and their cost remain open. |
| The full physical shell optimizer has an exact attained dual and projection characterization | New [optimizer theorem](shell-optimizer.md), including threshold, energy, endpoint qualifications, and a primal–dual gap. It shows why complete reserve saturation from the finite-moment model cannot be inferred for the full physical problem. |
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

The most relevant next problem is the full signed shell criterion or an effective estimate of the exact relative minimax value, including the threshold anchor. A large global polynomial norm or inverse energy may be concentrated where the vacuum comparison is much larger than its boundary minimum. The shell criterion now states the required inequality exactly, while the noncompact thermal dual supplies a valid convergent test. The actual single heat-window family is now analytically insufficient throughout κ ≤ 1/4 at fixed parameters. Controlled crossing grids also require growing complexity: in the stated regime a persistent obstruction needs at least order a/log a nodes. On the constructive side, the limiting hyperbolic shell model can match floor(0.23a) consecutive moments with a unique saturated alternating profile within its reserve. This is a concrete model construction, but its transfer to physical windows cannot use fixed-order asymptotics at orders proportional to a. The physical-window theorem now gives exact uniform positivity through the proposed linear order band, as well as finite-a independence and the true finite-moment dual. Higher minors and the norm of the actual source functional remain uncontrolled. Separately, the full threshold-and-energy optimizer has an exact projection and obstacle characterization with a primal–dual gap. The full operator now has a rigorous finite-rank reduction with uniform energy and threshold errors; it preserves the identity on the omitted complement. Its associated count bounds all small shell modes by O(a²). A finite-coefficient clipped equation characterizes the proxy optimum, with explicit conditions for correcting the true threshold and bounding the true energy. What remains is an actual optimizer bound at the required scale, or a physical moment construction that controls the relevant complete spectral projections. Neither rank nor a selected moment count provides that bound.

Changes to the protection region, correlated initialization, or a different repair architecture also remain allowed by the problem. The sharp statements here concern the specified Ω_B, canonical compression, source, and norms; they do not automatically survive those changes. A bare scalar inverse improvement cannot settle the full problem, since the obstruction is already present in the even spinning Schur complement.

## Reproduction and evidence limit

The finite arithmetic certificate [rate-certificate.json](rate-certificate.json) is generated by [verify-rate.py](verify-rate.py) with Python standard-library rational arithmetic. It checks thermal derivative identities, the golden algebraic value, and the rigorous elliptic constant enclosure. The [historical replay](../work/replay/README.md) reran 228 comparisons from rounds 13, 18, and 19 without changing inputs. The separate Bessel-window check is a numerical sanity check of the analytic transform identity, with its parameters and dependency recorded beside its source.

The [shell certificate](../work/shell-certificate.json) verifies nine exact rational rate comparisons; it does not decide the full shell criterion. The [heat record](../work/heat-window.json) contains exploratory floating-point optimizations, with independent replay and separate analytic review scopes. Negative sampled rates do not prove feasibility or a global limitation of the family.

The [heat-cycle certificate](heat-cycle-certificate.json), reproduced by its [exact checker](verify-heat-cycle.py), verifies the rational contour margins and supporting Taylor bounds. The [extrapolation certificate](extrapolation-certificate.json), reproduced by its [exact checker](verify-extrapolation.py), verifies eleven strict benchmark comparisons. These computations certify finite inequalities only; the contributing-cycle and model-cost theorems have separate analytic proofs.

The [physical-window checker](verify-physical-window.py) and its [certificate](physical-window-certificate.json) retain 21 exact comparisons for the uniform order range and small-scale counterexample. They do not certify any higher determinant or physical norm bound.

The sharp window, relative duality, and shell results are analytic proofs under their enumerated premises, not inferences from finite matrices or sampled cutoffs. No spectrum, integer ceiling, moment list, or actual quadrature node was computed. This unit performs no Lean formalization. Independent reviews and unsuccessful route limitations are retained under [work](../work/STATUS.md).
