# Research log

## 2026-09-11: initialization

The research lead read the complete root entry and original LaTeX statement, inspected the fixed input and repository convention, and started from a clean Git worktree at `77ead81`. The research unit is the exclusive write scope. Repository-wide instructions and fixed input are not modified. Commits use explicitly reviewed paths so that concurrent work is not included.

The initial investigation has four complementary components:

* Derive quantitative consequences of a hypothetical gap above \((1/12+\varepsilon)c\), including thermal control and the validity range of derivative-tail estimates.
* Examine exact elliptic-point constraints with angular dependence and unbounded spin retained.
* Audit complete candidate constructions, especially chiral states surviving products and orbifolds.
* Verify primary-source claims stronger than the established analytic dimension-gap bound and distinguish their extra assumptions and limit interchanges.

This is a mathematical exploration, not a numerical certificate search at a fixed cutoff. Computation will be used for checkable algebra or explicit diagnostics when useful. Team members write separate assigned records and do not commit. The lead reviews and integrates natural batches.

## Initial decision

The full conjecture is not treated as already resolved by a paper abstract or the input survey. Existing published results and new deductions will be labeled separately. An exact low-temperature estimate has been proposed for independent review; its proof and consequences will be recorded before using it in a global argument.

## Thermal and source batch

The [thermal derivation](thermal-control.md) establishes the exact positive first moment at the self-dual temperature. A hypothetical fixed-margin counterexample then has a uniformly bounded nonvacuum ratio at that temperature, exponential primary vacuum dominance at every fixed lower temperature, and universal leading nonrotating free energy. This supplies the necessary sparsity within the contradiction argument; lack of an independently imposed sparsity assumption is therefore not the principal obstruction to that argument.

The same identity yields a rigorous absolute tail estimate at the elliptic height. Every cutoff \((1/3+\delta)c\), \(\delta>0\), suppresses the tail exponentially for any prescribed range \(n\le N(c)=o(c)\). The estimate alone does not give a negative exponential rate at \(c/3+O(1)\), and does not justify orders tied to an uncontrolled number of retained levels. Independent review accepted the proof and corrected the uniformity statement: the onset may depend on the prescribed sublinear function \(N\), and the cutoff need not exceed the actual gap.

The [primary-source audit](source-audit.md) verifies the transfer of the published HMR coefficient \(0.1176008\ldots\) to the full torus class. Stronger inspected elliptic claims still require growing-order and spin-sensitive control. The no-chiral condition is kept distinct from a positive infimum twist gap.

The three thermal consequences and the tail estimate were checked by a reviewer who did not derive them. The lead read the source audit and independently reopened the relevant Gliozzi Section 2 and HKS record. No external paper is claimed to be fully re-proved by this audit.

## Angular and construction batch

The [angular route](analytic-route.md) proves an exact obstruction to a finite derivative certificate at \(i,\rho\): unrestricted integer-spin positivity forces the polynomial contribution from the lower-height elliptic point to vanish. This is a statement about termwise nonnegative dual certificates, not equality of the corresponding primal feasible sets. All second-order elliptic equations also admit finite spectra with exactly integer multiplicities and arbitrarily large gap; their full modular crossing fails.

The [construction route](construction-route.md) gives explicit positive-norm chiral states surviving products and specified orbifolds. It also excludes finite discrete holomorphic modular-block spans with the exact Virasoro-only vacuum, and proves integer-measure closure under locally finite vague or finite all-temperature Laplace limits at fixed normalization. These arguments do not exclude general infinite modular completions.

Each route received its own independent algebraic review, followed by a separate integration review. The latter checked the exact-integer inverse-function argument and the finite-block vacuum extraction without assuming a positive twist gap. The lead also read the complete derivations. Formatting defects from escaped inline mathematics were corrected before staging.

Integration preserves three distinctions: the elliptic integer witness does not obey the thermal-control hypothesis; the finite derivative obstruction does not imply redundancy of full elliptic crossing; and fixed-normalization integer closure cannot be applied after rescaling degeneracies in a large-\(c\) limit.

The elliptic obstruction prompted a new test using an imaginary-temperature evaluation below the elliptic height to control its spin tail. That route is being examined separately, so its conclusions are not included in this batch.

## Mixed evaluation and numerical batch

The [mixed evaluation route](mixed-evaluation-route.md) proves an exact all-energy, all-spin criterion for one thermal evaluation pair plus the first elliptic vertical derivative. The optimal fixed-height coefficient is \(1/3\), attained at \(y=1/\sqrt3\). Independent review confirmed both necessity and constructive sufficiency.

The initial fixed-degree obstruction was strengthened after integration: explicit finite-difference and Lagrange interpolation bounds cost only \(\exp(O(D))\), so the same coefficient barrier holds for every prescribed \(D(c)=o(c)\). A second check confirmed the factorial cancellation, physical spin samples, arbitrary coefficient dependence, and subsequence quantifiers. The height is fixed; multiple temperature pairs, moving heights, and a separate derivative component at \(i\) are outside the theorem.

The [numerical illustration](elliptic-witness.md) uses only Python's standard library, 90-digit decimal arithmetic, one initialization, and two Newton updates. Integer multiplicities are fixed before the dimensions are adjusted. Every residual is recomputed from those integers. Elliptic residuals fall below \(1.2\times10^{-86}\), while thermal crossing has a relative defect near \(-1\). The computation supports the diagnostic and is explicitly not an interval certificate or modular spectrum.

## Checkpoint and continuation

The [canonical result](../output/result.md) assembles the independently reviewed deductions and their domains. The exploration has reached a mathematical limitation in each tested route, rather than a proof or counterexample for the unrestricted class. No numerical extrapolation is promoted to an asymptotic theorem.

The next analytic test with a concrete scale is \(D\) comparable to \(c\) for the mixed evaluation route: the interpolation exponent can then compete with the vacuum exponent. Such a test must use the actual modular derivative subspace and certify every integer spin and the entire dimension tail. Alternative information could come from angular integration or nonlinear integrality. The construction route still needs an infinite exact modular completion with no chiral primary and positive integer atoms.

The first checkpoint is committed in four natural batches: initialization (a83e99c), thermal control and source audit (9aec47b), angular and construction obstruction (a479f60), and the mixed-evaluation result, numerical illustration, and reviewed handoff (the commit containing this paragraph). Each commit names only this unit's intended files and leaves unrelated staged or working changes outside its scope.

## Continuation: exact linear-order space

The previous goal turn is classified as progress: it changed authoritative state through four reviewed commits. This continuation re-read the complete entry and current research record, checked a clean worktree at 56d730d, and retained the original unresolved universal target.

The next attempted regime is derivative order comparable to \(c\). Before searching it, the [exact elliptic basis](elliptic-basis.md) was derived from disk coordinates at \(\rho\). The invariant multiplier gives products of generalized Laguerre polynomials with index \(-1/2\), and the allowed coefficient pairs satisfy \(p-q\not\equiv0\pmod3\). The four vacuum terms factorize into a product of two one-index vacuum vectors. Coordinate phases, finite-order equivalence, and real symmetric functional averaging received independent review; rational recurrence coefficients were checked through degree 12.

The [linear-order investigation](linear-order-route.md) then tested two concrete simplifications. A spin-independent polynomial in the exact elliptic span reduces to the first derivative at every finite degree. A separable sum of left and right polynomials cannot improve the \(1/6\) coefficient, even with arbitrarily growing degree and coefficient size. The second argument uses actual allowed integer spins approaching the chiral boundary, so it does not add a positive twist gap or spectral parity.

Both obstructions were independently reviewed. They direct the search to genuinely mixed products, rather than extending the already excluded radial and separable ansätze. An exact root-of-unity projection gives a concrete mixed generating family; its angular oscillations and tail transition remain to be controlled. The first numerical experiment in the full symmetric mixed space is running separately and is not part of the proof batch.

## Continuation: numerical conditioning and angular integration

The exact-basis and all-degree ansatz results were committed as eb37872. The [mixed-polynomial experiment](linear-order-experiment.md) then tested the full symmetric space through degree 48, with explicit matrix and solver limits. Degree-one controls agree with the exact criterion. Higher-degree sampled optima exposed both missed negative values between dimension nodes and numerical conditioning problems. The raw degree-48 solve stopped at its 45-second limit without a candidate.

The [conditioning follow-up](elliptic-conditioning.md) uses an augmented singular-value decomposition that includes the vacuum objective. Independent review verified the coordinate transformation, reconstruction checks, and the distinction between invertible full-rank coordinates and a restricted candidate subspace. At degree 24 the full-rank solve improved the reconstructed training residual to about \(10^{-10}\), but a fresh grid found an actual residual near \(-1.08185\). At degree 48 a rank-128 subspace returned a vacuum lift above one but failed positivity by about \(1992\). Separate 80-digit evaluations of the original polynomial coefficients confirmed both failures. No output is treated as a certificate or as evidence of infeasibility of the full mixed space.

The [angular integration route](angular-integral-route.md) independently derives a local Gaussian law for canonical spin mass at each fixed height below \(\sqrt3/2\), conditional concentration of dimension, and a scalar-gap coefficient \(7/36\) under the hypothetical violating-gap assumptions. This does not exclude arbitrarily small margins above \(1/12\). Full modular crossing and the thermal estimate, rather than a parity or positive twist-gap assumption, supply the required angular control.

The same route constructs an explicit locally finite modular vacuum completion with a seed-height cutoff. The square-integrable remainder must have cutoff-independent limiting exponential norm rate \(\Gamma\ge2\pi\varepsilon\) for a putative gap margin \(0<\varepsilon<1/12\). Independent reviewers checked the cusp saddle, norm lower bound, cutoff comparison, and order of limits. Integration review made the margin range explicit at each restatement and corrected an overbroad description of the scalar bound. Proving the universal vanishing of \(\Gamma\) would settle C, but no such estimate is established here.

The next numerical experiment will keep the transformed subspace fixed while adding actual negative points. A separate analytic task examines whether all local crossing constraints can be made complete without losing convergence, integrality, or the open nonchiral condition in a limit. Both are new research steps; the universal goal remains active and unresolved.

## Continuation: fixed-subspace cuts and crossing completeness

The angular and conditioning batch was committed as 9e0e0e3, with explicit paths excluding work in progress. The [cut experiment](elliptic-cut.md) then performed five solves at each of two parameter choices while holding the augmented SVD transform fixed. At degree 48, the first 80 actual negative-point cuts reduce the vacuum lift from \(3.86942\) to \(0.810820\); subsequent cuts reduce it further. The full-rank degree-24 run stays below one. Fresh grids, local minimization, original-basis reconstruction, and 80-digit checks still reject both final polynomials.

Independent code review checked the fixed transform, added-row projection, positive row scaling, and reconstruction. A separate audit confirmed that every recorded cut is actually negative. The process peaks were 183.34 MiB and 454.63 MiB at degrees 48 and 24 respectively; the repeated dense solver uses more memory than its matrix estimate, and this is recorded rather than hidden by the earlier target. No additional solves were run after the two prescribed five-iteration experiments.

The [crossing-completeness proof](crossing-completeness.md) establishes that positivity, integer spin, one moment below the elliptic height, and all exact elliptic coefficients reconstruct the convergent modular function globally. The proof uses the connected overlap of the local crossing domains and an elementary positive-Laplace abscissa argument. A positive thermal crossing pair then makes the normalized spectral measure compact on the closed physical domain with one auxiliary point. Exact crossing removes mass at that point, yielding a finite-certificate alternative for the closed positive-measure relaxation.

Separate reviewers checked analytic continuation, domain geometry, separation signs, and removal of mass at infinity. Integer finite feasibility gives an integer limit on the closed domain, but convex feasibility alone does not imply integer finite feasibility. Strict chiral exclusion remains a separate nonclosure issue. No derivative-order estimate or large-central-charge interchange is obtained. This new theorem supplies a rigorous foundation for the full mixed hierarchy while keeping its difference from the original spectrum class explicit.

The [boundary-limit construction](chiral-boundary-limit.md) then made that distinction concrete. Two self-dual bosons at \(c=2\) have a positive integer decomposition in the closed nondegenerate-kernel cone with gap \(1/2\), including chiral boundary atoms. The full finite elliptic hierarchy and the same thermal equality can be matched by finite strictly nonchiral integer spectra: truncate, move boundary atoms inward, and correct finitely many interior dimensions using an invertible Jacobian. Every positive-temperature Laplace transform converges to that closed modular limit.

The lead and route author independently identified the dimension-adjustment mechanism; the route author strengthened it to finite truncations. Independent review checked the modular theta convention, coefficient positivity, full row rank including signed spins, inverse-function parameter order, and diagonal limit. This is a finite-central-charge nonclosure example, not a counterexample to C or a proof that an eligible spectrum with that gap does not exist.

Final synthesis review replaced an overly strong statement that the next search must leave its current subspace with a proposed direction: numerical rejection is not exact infeasibility. It also made the thermal equality explicit in the integer finite-feasibility hypothesis. The reviewed partial results remain separate from the unresolved universal goal.

The fixed-subspace numerical batch was committed separately as 7c923ff. The following theory batch contains crossing completeness, the exact chiral-boundary example, and their reviewed integration. Both commits enumerate only this unit's intended paths. The next analytic question is whether one can quantify the required derivative order under the available exponential thermal bounds, or control the cutoff-independent remainder rate. The boundary example rules out an automatic fixed-central-charge admissibility inference; it does not establish an asymptotic boundary obstruction. The exploration remains active, with neither a proof of C nor an eligible asymptotic counterexample.

## Second continuation: infinite completion

The previous turn is classified as progress: it changed authoritative state through reviewed commits ending at 0036b99. This continuation re-read the complete entry and current records, verified a clean worktree, and retained the full unresolved objective. Four parallel tasks examine quantitative crossing, infinite completions, the full scalar-crossing source, and the remainder norm.

The [infinite-completion investigation](infinite-completion-route.md) establishes holomorphic convergence in the independent left/right domain and vacuum extraction without a uniform twist gap. The lead derived, and the construction agent independently checked, linear independence of all separate left \(ST^n\) transforms of the vacuum: their dominant cusp exponential rates distinguish every finite relation. This excludes algebraic completions in the two \(j\) variables, beyond the earlier finite-character-span assumptions. A separate local argument excludes ordinary smooth coarse-\(j\) descent near the elliptic value \(1728\), while explicitly allowing physical real analyticity upstairs.

The raw positive vacuum Poincaré sum diverges by a constant contribution from each sufficiently large prime denominator. The lead then strengthened this to arbitrary fixed nonnegative coset weights: convergence bounds the nonidentity images by the \(c=1\) cusp exponential, vacuum extraction identifies each weight, and full invariance makes them all equal. The only convergent invariant weighted sum is therefore zero. Independent review checked the uniform denominator estimate, its special denominator-one case, coset reindexing, and the cusp limit.

These results exclude the tested constructions at every \(c>1\), but a general infinite-orbit completion remains outside their scope. No candidate spectrum or proof of C is asserted.

## Second continuation: quantitative crossing and scalar remainder

The infinite-completion batch was committed as 7c55901 using only its reviewed paths. The [quantitative crossing theorem](quantitative-crossing.md) then bounded the complex defect on an explicit circular lens using one coercive thermal equality. A conformal map and a bidisk Schwarz estimate give \(C e^{\Lambda c}q^{D+1}\) after all forbidden elliptic coefficients through order \(D\) vanish. The product-domain bound retains the complete spin range and the chiral boundary.

At thermal anchor \(y=1/2\), the explicit map at the test height \(6/5\) gives \(q=0.6728745713\ldots\) and \(\Lambda=11\pi/24\). The conservative order \(D\geq\lceil4c\rceil\) therefore yields an absolute defect at most \(C_*e^{-0.13c}\) under a fixed violating gap. The author and independent reviewer checked the analytic bound, lens geometry, finite-order vanishing, and reflected-measure argument for symmetric constraints. The lead read the proof and ran the exact rational interval checker; all assertions passed. This supplies no exclusion functional and does not change the anchor of earlier numerical searches.

The [remainder analysis](remainder-rate-route.md) computes the exact far-cusp norm, including its prefactor, and shows that the unresolved full exponential rate lies in a fixed compact cap. Independently derived projection arguments replace the sufficient hypothesis \(\Gamma=0\) by the weaker \(\Gamma_{\mathrm{nc}}=0\), retaining only constants and the Eisenstein spectrum. An exact scalar Plancherel identity expresses this projected norm as the squared global mean plus one-half the weighted scalar residual norm. Its extension to ordinary \(L^2\) functions was independently checked.

The [scalar-crossing audit](scalar-crossing-route.md) read the full 2025 scalar paper and selected follow-ups. It isolates the unproved Mellin interchange and theory-dependent spectral amplitudes, rather than promoting those formulas to a uniform bound. A new uniform bound controls one transformed heavy sum. The MWK vacuum scalar density is strictly positive above threshold at sufficiently large \(c\); the hypothetical gap requires an exactly negative correction on its empty scalar interval, with an explicit exponential mass asymptotic. Independent review checked coefficient positivity, the null-state factor, zeta errors, and the endpoint saddle.

Integration review preserved the margin range \(0<\varepsilon<1/12\) for the projected norm theorem and kept the inverse-Laplace density rate separate from the ordinary \(L^2\) rate. The scalar kernel's finite single-point derivative obstruction is stated for \(c>7\); the critical equality case and more general infinite transforms are not inferred from the exponential comparison.

No new global upper estimate of the required strength emerged. The next gap-sensitive step would need either a strict contradiction stable under the explicit finite-order errors, an upper bound on the complete scalar residual, or an admissible infinite completion outside the excluded families. The full objective remains active and unresolved.

## Third continuation: regularized spinning seed

The previous turn is classified as progress: it changed authoritative state through reviewed commits ending at ad16360. This continuation read the complete entry, checked a clean worktree, and retained the full unresolved objective. Parallel tasks test regularized spinning seeds, bounded scalar positivity functionals, integral scalar transforms, and consequences specific to integer multiplicities.

The [spinning-seed investigation](spinning-seed-route.md) checks the standard Keller–Maloney regularization against the latest spinning-state proposal, Li v2 of 22 August 2026. Above-threshold censored seeds can subtract the scalar continuum near threshold, so their positive weights do not imply positive induced scalar coefficients. The lead first derived a vacuum-growth obstruction for finite physical overspinning seeds. Independent derivation then strengthened this to any finite signed collection of seeds with nonnegative shifted total energy, at every \(c>1\).

The proof uses entire scalar densities and a common normalization of their Taylor coefficients. Above-threshold seed moment generating functions have no positive-real pole; the vacuum has an uncancelled pole at \(1/(2a)\). Their finite sum cannot vanish on an interval. A full positive completion of this form therefore has scalar support arbitrarily close to \(a=(c-1)/12\) and a nonzero continuous component. The threshold atom gives a separate elementary constraint on positive integer spinning seeds.

Route-level reviewers independently checked the source normalization, density Jacobian, analyticity, pole and positivity inference. The lead read the complete proof and requested that the conditional infinite-list statement explicitly cover scalar seeds as well. Convergence of separately regularized densities at threshold is not inferred from convergence of a torus trace; singular infinite resummation remains a possible mechanism to investigate. These results exclude a specified construction family and do not settle C.

## Third continuation: scalar functional and integer scale

The finite-seed batch was committed as 1e20429 with explicit paths, leaving the concurrent integer-transform draft outside the commit. The [scalar positivity result](scalar-positivity-route.md) then strengthened the necessary projected norm rate to \(\Gamma_{\mathrm{nc}}\geq\pi\sqrt{\varepsilon/3}\). A positive measure supported above \(E_0\) obeys a finite-shift inequality; its compact-height integral is bounded in the exact scalar norm, including the constant component. The cutoff completion has the opposite sign beyond the saddle threshold \(t=(12\varepsilon)^{-1/2}\).

The lead independently reproduced that threshold and optimized exponent. Separate reviewers checked the endpoint coefficient, norm bound, cutoff conditions, and successive limits. Extending the saddle to any fixed compact positive-height interval proves the result for every fixed positive margin. A fixed odd-order product of equal shifts cannot improve the exponent because its completion rates are strictly convex between the two endpoints. This does not exclude arbitrary combinations, growing order, or moving parameters. The direct upper norm estimate still gives only the weaker coefficient \(7/36\), so the new necessary bound does not prove C.

The [integral-functional investigation](scalar-functional-route.md) develops two complementary obstructions. Compact real-radius distributions cannot accelerate the nonzero logarithmic kernel past exponent one. A specified noncompact signed measure class cannot be absolutely integrated against a faster exponential weight; a Cauchy-transform jump and justified Möbius inversion prove this without omitting residues. An explicit Gaussian weight cancels the unknown constant and becomes positive at large energy, but has an inadequate tail. These statements distinguish a failed absolute majorant or continuous integral from conditional summation on a particular discrete spectrum.

Compact-height functionals restore fast energy decay and finite exact vacuum action. However, a nonzero such functional cannot annihilate every smooth Eisenstein packet: compact support gives an entire Mellin transform of finite exponential type, while scattering poles force too many zeros. Independent reviewers checked the distributional endpoint, noncompact convergence, zeta multiplicities and packet normalization. The lead read the assembled derivations. The physical remainder space is not identified with the full packet space, so the theorem does not exclude all inequalities using physical scalar information.

The [integer-transform route](integer-transform-route.md) gives a quadratic lower bound at every averaging time. Angular integration and triangular or Gaussian time weights leave nonnegative same-spin cross terms, and integer multiplicities give the floor \(M(2y)\). Under a violating gap its normalized exponential rate is \(-\pi/(4y)\), for fixed \(y<1/2\). The lead proposed an independent limitation: the canonical mean dimension is \(O(c)\), so a coherent neighborhood of the origin already contributes at least \(C\min(c^{-1},c^{-2}T^{-1})\) for arbitrary positive weights. The integer floor is therefore inactive at subexponential averaging times. The author and separate synthesis reviewer checked the all-time bound and its comparison threshold.

Exact thermal vacuum growth at every fixed \(c>1\) also proves that the positive primary counting measures are not tempered. The inspected Fourier classifications therefore do not transfer. Globally valid interval-count functionals remain a genuine integer exclusion mechanism, but the versioned literature audit yields no applicable uniform large-\(c\) certificate. Integration review retained the distinction between this mechanism and finite-cutoff numerical optimization, and between the unit lower bound on a multiplicity and its full arithmetic content.

The current useful continuation targets are a bounded scalar inequality using additional physical overlap information, growing-order mixed functionals with controlled constants, rigorous exponentially long spectral averaging or interval counts, and an infinite completion whose singular resummation is defined and proved positive and atomic. The four investigated routes supply new necessary conditions and restricted obstructions, not a universal proof or an admissible counterexample. Conjecture C remains active and unresolved.

Final synthesis review distinguished compact-radius exponential-majorant failure from noncompact absolute-integrability failure, separated the continuous seed density from its threshold atom, and restored the fixed-temperature leading-exponential scope beside the averaging limitation. All 11 fixed-source hashes, 26 Markdown documents and 166 relative links passed. The scalar and integer batch uses only its seven explicit unit paths; other staged or unfinished work is outside the commit.

## Fourth continuation: growing scalar functional

The previous turn is classified as progress: it changed authoritative state through two reviewed commits ending at 6d1e4c5. This continuation read the complete entry, verified a clean worktree, and retained the full unresolved objective. Independent tasks investigate order proportional to \(c\), noncompact exact scalar annihilators, and singular infinite seed completions.

The [growing scalar result](growing-scalar-route.md) improves the necessary projected norm coefficient from one to \(10397/10000\) in front of \(\pi\sqrt{\varepsilon/3}\). A gap-sign factor multiplied by a squared polynomial suppresses the completion's above-gap saddle. Its degree is proportional to \(c\), its shift and integration width are proportional to \(c^{-1}\), and all evaluation heights remain in one fixed compact interval once the margin is fixed.

The key transfer is exact: the denominator-one vacuum orbit is an ordinary convergent integral with a positive scalar density. Its difference from the cutoff completion is bounded uniformly by the smaller rates of denominator at least two and omitted shallow images. Normalizing the full coefficient absolute sum to one prevents amplification of these errors. The exact scalar norm identity includes the constant component and the shrinking-window cost.

Independent reviewers checked the orbit density, coefficient positivity, cutoff transfer, norm bound, and full-half-line separation. The lead read the proofs, retained the standard-library rational checker, and ran it successfully. It proves the displayed strict comparisons through a Taylor remainder, rather than sampled optimization. The resulting norm lower bound still combines with the available upper bound to give only a weak dimension coefficient near \(0.186122\); it supplies no improvement over the published universal bound and does not settle C.

## Fourth continuation: noncompact scalar annihilator

The growing-functional batch was committed as 953e472, with six explicit unit paths. The [theta construction](theta-functional-route.md) then supplied an exact nonzero annihilator of the constant and Eisenstein spectrum. Its completed-zeta Mellin multiplier is a cubic polynomial times the scattering numerator, and its ordinary primary action is computed explicitly. Independent review confirmed its identification with a radius derivative of the normalized theta seed in arXiv:2505.18314v1. The vacuum integral diverges at and above \(c=7\); below that threshold the signs allow cancellation by heavy primaries. Finite polynomial extensions retain the same endpoint rates, including when the degree and coefficients depend on \(c\).

The lead developed the [smooth converse](hardy-scalar-route.md). Every exact annihilator satisfying fixed positive exponential envelopes at both endpoints for all Euler derivatives gives, through an absolutely convergent Möbius sum, a radial integrable function in four dimensions. Forced zeta zeros remove the denominator poles in its Mellin continuation. An entire quotient of order at most one supplies the growth estimate needed for a damped strip maximum principle and a residue-free contour shift. The resulting function is Fourier self-dual, so Hardy uncertainty forces the large-height rate to be at most \(\pi\). Two independent review chains checked the complete argument, including the quotient estimate, Bessel Mellin normalization, behavior at the origin, and strict Hardy threshold.

The separate [endpoint audit](theta-source-audit.md) proves \(AB\leq4\pi^2\) with only zeroth-order pointwise bounds and local integrability. Scattering forces zeta zeros of order \(R\log R\); Jensen's formula compares their count with the gamma growth implied by the two endpoint envelopes. Independent review checked the factor from both signs of the zeta ordinates and the lower-order constants. These hypothesis classes stay distinct: the weaker regularity theorem excludes strict physical pairing margins at \(c\geq13\), while the smooth theorem does so at \(c\geq7\). Mere finite absolute action does not imply either class.

The source comparison verifies the ordinary \(c<7\) convergence range of the inspected scalar identities, the residual mean in a zeta-residue cancellation, and the separate hypotheses for subtracted \(L\)-series and Lorentzian modular integrals. The example \(e^{-u^4}\) exposes a gap in one intermediate bounded-strip-to-global-bound implication; no disproof of the associated smoothing bound is inferred. The lead read the completed artifacts and integrated only the reviewed statements. No functional supplies the missing large-\(c\) positive sum rule, and C remains unresolved.

## Fourth continuation: infinite seed and atomic completion

The noncompact-annihilator batch was committed as 56711a8, with seven explicit unit paths excluding the unfinished construction record. Final synthesis review accepted the canonical action domains, endpoint hypotheses and strict-margin conclusions without a further correction.

The [infinite-seed route](infinite-seed-route.md) first proves a necessary cost for removing standard finite KM regulators at fixed central charge. Divergent positive divisor-weighted spinning-seed mass makes the induced scalar threshold atom diverge. Bounded scalar thermal transforms then require divergent negative weighted variation. Positive integer limits on infinitely many distinct seeds imply this mass divergence; positive summable weights do not. An explicit measure example shows that the necessary cancellation remains compatible with a positive atomic thermal limit, so the estimate is not a general resummation obstruction.

A quadratic spinning lattice admits a Poisson comb at each denominator after a smooth counterterm is removed; this subtraction diverges already at denominator one. The seed author and independent reviewer checked the Jacobian and arithmetic coefficients. A prime-power root argument proves that the resulting ordinary denominator series fails even its term test. This invalidates that order of ordinary limits but leaves a coupled regulator or another modular completion unexcluded.

The route then constructs an exact global modular theta completion with integer atomic coefficients and first scalar atom \(984\delta_{1/2}\). Its two vector components have the same unitary half-weight representation; an elementary coefficient congruence proves integrality. Independent review checked the cusp expansion, identified the scalar form in Zagier's author-hosted source with the inspection date recorded, and verified convergence at every positive temperature. At \(c>25\) the chiral weights are strictly positive, but the function has no Virasoro vacuum and retains a low spinning seed. Full coefficient positivity and equality to an infinite KM continuation are not asserted.

The prescribed finite subtraction of low seeds followed by insertion of the completed vacuum restores a nonzero entire scalar continuum. The vacuum's normalized moment pole is untouched by the displayed low seed or any finite above-threshold correction. If the resulting measure is positive, its gap is at most \((c-1)/12\), and it is not atomic. Independent complete-artifact review accepted all four propositions and corrected the summary to retain the divergent seed-weight hypothesis. The lead read the final note and used a separately supplied route synthesis for integration.

This continuation established a stronger necessary scalar norm rate, two endpoint converse theorems, and an explicit atomic modular construction with a proved obstruction to its finite vacuum repair. None supplies the universal gap bound or an admissible counterexample. The next useful tests are physical overlap bounds beyond universal packet cancellation, other bounded growing-order functionals, and a genuinely infinite vacuum correction whose final spectrum meets all stated conditions. Existing numerical candidates remain rejected; no numerical LP campaign was repeated.

Final synthesis review accepted the regulator, atomic-completion and finite-repair summaries. It clarified that the smooth subtraction is proved divergent at denominator one, not necessarily at every fixed denominator. The correction is incorporated. The complete artifact check covered 31 Markdown files, 211 relative links, six Python syntax checks, twelve JSON parses and all 11 fixed-input hashes. The final five-path construction batch preserves the other completed batches and any unrelated staged work.

## Fifth continuation: ordinary scalar integrability

The previous turn is classified as progress: three reviewed commits changed authoritative state, ending at 141f0e6. This continuation read the complete entry and current canonical result and verified a clean worktree. Independent tasks examine the variational limit of the denominator-one functional mechanism, infinite theta corrections to the vacuum, and the remaining integrability assumption in exact scalar elimination.

The lead proposed a fixed-\(c\) scalar cusp estimate to convert actual full-scalar action into endpoint control. The analytic route derived and independently checked

\[
F_0(y)\sim \frac{y}{\sqrt{2a}}e^{2\pi a/y}
\quad(y\downarrow0).
\]

The central modular \(S\) arc has width of order \(y^{3/2}\); every image outside the chosen wider arc has height at most \(1/(4y)\). Uniform angular vacuum dominance and a direct saddle estimate give the displayed coefficient and a relative \(O(y)\) error without parity or a uniform twist gap. Combined with the large-height vacuum asymptotic and positivity on compact intervals, it makes finite absolute full-scalar action equivalent to weighted \(L^1\) integrals with the exact rates \(2\pi a\) and the exact endpoint powers.

The [scalar cusp note](scalar-cusp-route.md) also extends the Jensen obstruction to these weighted integrals directly: a supremum estimate replaces the pointwise envelope, preserving the entire-function growth and the zeta-zero comparison. It yields a reviewed intermediate exclusion for \(c>13\), strictly. Vacuum-only integrability does not give the small-height exponential weight, so it cannot justify this inference.

The lead then extended the [Fourier converse](integrable-scalar-route.md) without any pointwise or derivative hypotheses. Absolute Möbius summation defines a radial \(L^1(\mathbb R^4)\) function almost everywhere. Exact scattering cancels the Mellin poles. The right Mellin line is merely bounded, but reflection makes the left line integrable through a gamma ratio of order \(|t|^{-3/2}\). Multiplication by \(e^{\delta u^2}\) permits the contour shift; a logarithmic Gaussian approximate identity removes the damping in \(L^1\). Independent review accepted the measurable representative, quotient growth, inversion domains and resulting Fourier self-duality.

At \(c\geq7\), the integral hypothesis implies a critical Gaussian weighted \(L^1\) bound for this function, with denominator \(1+|x|^2\). The source investigator located the direct Beurling–Hörmander theorem in Bonami–Demange–Jaming, arXiv:math/0102111v1, Theorem 1.1. The lead inspected the primary PDF, and two independent reviewers checked the transfer to its \(N=d=4\) case. The theorem forces zero, including at \(c=7\), and hence the original weight vanishes almost everywhere.

The resulting obstruction covers every measurable weight with finite absolute full-scalar action that annihilates every Eisenstein packet. It closes the regularity qualification in the previous endpoint results for that ordinary action class. The explicit theta example gives nonzero weights below \(c=7\), so the transition is sharp. It leaves physical-overlap inequalities, nonordinary actions and other routes open; it does not prove C. Both complete new artifacts passed independent review, with the opening statement clarified to disregard changes on null sets.

Independent synthesis review accepted the integrated theorem and restored the almost-everywhere qualification in the remaining-direction paragraph. All 11 input hashes, six batch Markdown files and 118 relative links passed. This batch uses only its six explicit paths, leaving the variational and theta construction drafts for separate review and commits.

## Fifth continuation: scalar variational ceiling

The ordinary-integrability batch was committed as d625fd0 with six explicit paths. The independent [variational investigation](scalar-variational-route.md) then tested whether further optimization of the growing scalar polynomial could reach the full objective. It proves a ceiling of \(2\pi\sqrt{\varepsilon/3}\) on the denominator-one gap-sign mechanism, rather than reporting another small coefficient improvement.

The finite inequality subtracts the Laplace primary at the gap endpoint. The difference has a globally finite scalar norm given by an exact Frullani logarithm, although either primary separately does not. The low-energy positive density bounds every positive signal after normalization by the explicit scalar Cauchy–Schwarz cost. Its endpoint asymptotic has rate \(2\pi\sqrt{\varepsilon/3}\), with a checked prefactor. This inequality also covers moving or noncompact supports when the stated ordinary pairings exist and that explicit cost is used.

For every one fixed compact height interval, an additional theorem replaces the explicit cost by the exact operator norm on the full noncuspidal space. Unfolding the incomplete Eisenstein series gives an identity-plus-compact Gram operator with a finite sum of Abel kernels and totient multiplicities. Thin-strip Schur estimates prove compactness. The compact-height nonannihilator theorem removes the kernel, so the operator is coercive. Two independent checks verified this calculation and its extension to rough \(L^2\) weights. Its constants depend on the interval but not on \(c\), degree or coefficient oscillation.

Together with the preceding construction, the exact certification-rate optimum lies between \(1.0397R\) and \(2R\), where \(R=\pi\sqrt{\varepsilon/3}\). Even the upper endpoint cannot contradict the current physical norm upper bound for \(0<\varepsilon<1/36\). This is a method ceiling, not a new upper bound on the actual remainder rate. The general-polynomial formulation keeps the correct unit-circle coefficient cost and allows arbitrary real polynomials; endpoint ties and unstable root limits are retained as unresolved optimization issues.

The lead read the final proof and checked the transfer, normalization and scope. All independent final artifact reviews passed. Further progress toward C requires additional physical norm information, essential use of other modular images, or a different endpoint or spin mechanism; optimizing the same denominator-one polynomial on fixed compact height intervals cannot supply the missing small-margin contradiction.

Final synthesis review made that fixed-interval qualification explicit beside the remaining-direction summary and expanded the primary-kernel sign condition in the definition of the optimum. The 11 fixed-source hashes, five batch Markdown files and 113 relative links passed. This five-path batch excludes the separate infinite-theta construction.

## Fifth continuation: infinite theta row

The scalar variational batch was committed as 6a28f87 with five explicit paths. The [infinite-theta investigation](infinite-theta-route.md) independently pursued a convergent correction of the isolated vacuum row beyond finite KM repair.

A dyadic residue decomposition expresses \(1-q\) exactly as an integer signed theta series. For every chosen \(N\geq3\), all infinite correction rows start at exponent at least \((N-1)^2\). The original exponents remain locally finite, and the sums converge absolutely on every compact subset of the upper half plane. Multiplication by \(q^{-\xi}\) recovers the vacuum numerator, but it changes each component's modular law and does not complete the other rows of a partition function.

The Poisson transform of the unshifted identity exposes a specific cancellation cost. After pairing the two sibling correction rows, their transformed atomic measures have a strictly positive limiting total variation on every positive energy interval. Summing those variations diverges, even though the transformed holomorphic series converges normally. Independent review checked the momentum normalization, energy folding and weak measure limit. This prevents treating normal function convergence as absolute convergence of the decomposed transformed spectra.

For increasing-index integral diagonal Weil pairings, flatness of \(S\) and integer coefficient squares give a scalar average bound growing as \(\sqrt M\) whenever a component has a nonzero limit. A stronger fixed-height theorem replaces that convergence assumption with a unit polar coefficient and exponent floor \(-\xi\):

\[
\mathcal A_M(2/5)\geq2\sqrt{M/5}\,e^{8\pi\xi/5}.
\]

The lead independently reproduced the coefficient-extraction proof and constants, and a separate reviewer checked them. Thus this specified class cannot approach a finite modular function at fixed \(c\) as its index grows. For nonnegative complete state spectra, bounded thermal traces also bound the scalar average. The same argument extends to an integral positive semidefinite metric on multiplicity copies, with an explicit normalization condition on the polar coefficient.

The metric distinction is necessary. An explicit old-level embedding gives integral positive semidefinite metrics on the larger residue space and keeps the entire modular function fixed. It disproves the unrestricted residue-metric version of the trace bound while leaving the original vacuum-row problem unsolved. Increasing rational denominators weaken the estimate, and general signed modular pairings remain outside it. Independent complete-artifact review accepted these limits and the distinction between weak and total-variation convergence.

The new row identity demonstrates that elementary integrality and local finiteness do not themselves obstruct a delayed infinite correction. Its positive global modular completion remains missing. The lead read the full frozen note, including the stronger vacuum coefficient theorem; no eligible spectrum or Conjecture C proof is claimed.

Final synthesis review accepted the unshifted variation statement, unit coefficient and exponent floor, the specified multiplicity metric, and the distinction between a scalar average and a thermal value. The canonical remaining-direction paragraph now explicitly refers to bounded scalar averages at fixed \(c\). All 11 fixed-source hashes, 35 research Markdown files, 238 relative links, six Python syntax checks and twelve JSON parses passed. The five-path construction batch completes this continuation's reviewed work without changing fixed inputs or repository instructions.

The continuation made progress through an ordinary-integrability theorem at the sharp \(c=7\) transition, an exact-norm ceiling for a broad denominator-one functional class, and a convergent integer theta row with quantitative restrictions on specified modular pairings. C remains unresolved. The next work must address physical overlap information or an essentially different modular/spin mechanism, or construct a full admissible pairing beyond the classes excluded here. None of the new method obstructions is being treated as a proof of spectral nonexistence.
