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

## Sixth continuation: all scalar denominators and angular comparison

The previous turn is classified as progress: three reviewed commits changed authoritative state, ending at 1c53d97. This continuation read the complete entry and current canonical result and verified a clean worktree. Independent tasks investigate coupled angular constraints, physical overlap information, rotating crossing, and indefinite modular pairings; the lead develops the exact operator norm for finite angular bandwidth. Shared summaries remain under the lead's control, and each route writes only its assigned new note.

The [physical-overlap result](physical-overlap-route.md) closes the option of escaping the scalar variational ceiling by including more vacuum denominators on a fixed compact height interval. Each denominator has a positive scalar continuum. The vacuum-orbit difference between \(a\) and a fixed reference \(a=0\) is absolutely convergent. Its order-zero terms cancel before unfolding, leaving the difference of the complete continuum densities with no hidden threshold atom. Independent reviewers checked the residue phases, totient and Möbius factors, factorial control and all interchanges.

The exact cutoff transfer has an error bounded by a fixed Eisenstein series times \(a e^{2\pi a\eta}\), plus a baseline independent of \(c\). Fixed-interval coercivity controls this error uniformly over all scalar weight coefficients. The low-energy endpoint density has the same leading asymptotic as denominator one, so the full scalar certification rate is still at most \(2R\), after the cutoff is removed. This strengthens the method ceiling; it supplies no upper estimate on the physical remainder itself.

The same investigation derives a matrix inequality coupling angular nodes at different heights. A positive spectral gap implies \(K_{y+s}\preceq e^{-2\pi E_0s}K_y\). An explicit positive integer-spin density for the complete central \(S\)-vacuum profile can be truncated at the proposed gap while retaining exponentially small absolute normalized error relative to the untruncated profile, and hence the same central Gaussian limit. Quantile discretization then gives unit integer multiplicities, local finiteness, convergence at every positive temperature and strictly positive chiral weights. An independent reviewer checked its exact Laplace-error bound.

These comparison spectra fail another rational cusp explicitly: their reduced value at \(1/2+iy\) grows only polynomially as \(y\) tends to zero, whereas full modular crossing and the vacuum require exponential growth. Thus integer positivity and the leading central-arc constraints alone do not prove the desired contradiction. No comparator is being counted as admissible. The lead read the complete note and requested an explicit definition of the vacuum-subtracted completion average before integrating its exact identity.

Final synthesis review distinguished exponential approximation to the untruncated profile from its Gaussian limit, and failure of full modularity from the separate question of thermal-axis crossing. Both qualifications are incorporated. All 11 fixed input hashes, 40 research Markdown files, 255 relative links, six Python syntax checks and twelve JSON parses passed. The five-path batch excludes the separate angular, rotating and construction notes; no numerical search was rerun.

## Sixth continuation: angular norm and rotating control

The full-scalar batch was committed as 2ff128a with five explicit paths. Three independent investigations then supplied a more precise basis for spin-dependent work.

The [spin-coupled note](spin-coupled-route.md) distinguishes angular weights with two positivity conditions from general positive spectral matrix tests. The former retain the scalar mass at leading exponential order; the latter can remove the vacuum spins. An exact positive chiral Laplace density nevertheless gives \(\langle E\rangle_{J,y}\geq\nu_a/y^2\) separately in every spin. Nonnegative energy-independent filters inherit the inequality, excluding a useful first-order gap signal from that orbit in the stated small-margin regime. The exact mixed generating series is also a three-point modular orbit evaluation. Adding one fixed lower thermal anchor retains the coefficient \(1/3\). Both complete proof parts passed independent review; general energy dependence, multiple orbit mixtures and moving parameters remain open.

The lead developed [the angular norm theorem](angular-norm-route.md) to resolve whether increasing spin resolution preserves the earlier scalar normalization. For each finite angular bandwidth, a support argument at the extreme essential heights proves that a compact-height seed cannot periodize to zero. Unfolding its full modular norm gives a finite matrix of Kloosterman cosine kernels. Thin-strip Schur estimates make the correction compact; positivity and injectivity then prove coercivity. Independent review checked the support cases, almost-everywhere qualifications, Fourier phases, both inverse branches, and all normalization factors.

That coercivity is not uniform in bandwidth. On every interval containing heights below one, choose a nonidentified pair on the unit circle and form an exact periodic coboundary from analytic Gaussian packets. Absolute group convergence makes its periodization zero. Height cutoff and finite Fourier truncation introduce exponentially small errors, while the seed norm remains bounded below by a constant times \(N^{-1/2}\). A separate independent checker accepted the complete construction and final artifact. The result gives exponentially small Rayleigh quotients at growing bandwidth; it supplies neither a matching rate nor the primary sign and vacuum action of a certificate. Above height one the operator is exactly isometric.

The targeted source investigation also produced the [rotating wedge lemma](rotating-route.md). The hypothetical dimension gap bounds both parity-related effective energies below by a positive multiple of \(c\) on \(|u|\leq U<\frac12\log(1+24\varepsilon)\). An exact odd derivative at the \(SP\) locus gives a uniform primary/vacuum mass ratio. Modular \(S\) equates original and parity-averaged masses there, so positivity propagates the bound for the original spectrum without a parity assumption. The controlled region includes mixed temperatures. Independent review checked the two-variable convergence and identity theorem, all explicit constants, the exact vacuum shifts and finite signed rapidity integrals of the odd derivative kernels.

The rotating result is a new deduction in this investigation, separate from the cited published fixed-locus mechanism. The inspected uniform lightcone theorem instead requires a twist gap proportional to \(c\) and spin much larger than \(c^3\); the fixed-theory theorem supplies no needed uniform estimate at spin proportional to \(c\). The note therefore retains a concrete open target: a combination of the exact rotating kernels at order proportional to \(c\), positive on the full integer-spin primary domain and strictly positive on the vacuum. Neither the wedge nor the angular norm theorem supplies that combination.

Three synthesis reviewers checked the corresponding shared summaries. The lead incorporated the independent-temperature normalization, the gap-before-first-moment proof order, bounded versus exponentially dominant regions, the positive-orbit scope of the energy inequality, and the restriction of the norm warning to arguments actually using that comparison. All 11 fixed-source hashes, seven batch Markdown files and 132 relative links passed. The seven-path commit excludes the independently completed indefinite-theta note.

## Sixth continuation: indefinite modular pairing

The angular and rotating batch was committed as d916458 with seven explicit unit paths. The separate [indefinite-theta route](indefinite-theta-route.md) tested a genuine escape from the preceding integral pairing bounds.

A CRT permutation of unary theta labels is exactly the circle Narain charge lattice at rational squared radius \(P/Q\). The matrix commutes with both modular generators and has a nonzero negative subspace even after equal theta labels are folded. Nevertheless every charge coefficient is a positive integer. Independent review checked the lattice bijection and the exact negative index \((P-1)(Q-1)/2\).

Sending the rational radius to an irrational limit gives a normally and thermally convergent positive integer discrete modular spectrum. A common proper quadratic bound controls both independent character variables and proves joint local finiteness. The zero-right-charge row tends to one, with its first unwanted charged term moving to weight \(PQ\). Unlike the earlier old-level embedding, the limit contains irrational exponents and improves an actual charge row while keeping the full traces bounded.

The oscillator row remains. At \(c=K\), an explicit decomposition \(S(q)^{K-1}=(1-q)+D_K(q)\) has nonnegative integer \(D_K\), with coefficient \(K\) at weight one. Thus the product's Virasoro-primary spectrum is positive and integer but contains forbidden chiral primaries. Independent review checked the precise common character factor and both vacuum projection limits. This construction supplies no admissible high-gap family.

The note also formulates an exact test for a different finite real symmetric pairing with real coefficient vectors. Isolating the vacuum produces residual coefficient vectors orthogonal to its unit vector. Final primary signs are equivalent to bilinear nonnegativity on their coefficient cone, not to positive semidefiniteness; integer coefficients remain a separate requirement. If a low-dimension window is empty, those residual vectors span a totally isotropic subspace. Passing to the quotient by the ambient radical gives the necessary inertia bound with positive index reduced by the vacuum direction. Independent review accepted the exact finite-window assumptions and corrected an earlier description that had treated the two positivity notions as ordered.

The lead read the complete frozen note and incorporated only these reviewed claims. The common factor exponent floor and finite-dimensional factorization are hypotheses of the cone test, not consequences of the full torus definition. The remaining construction problem is the exact isolated Virasoro vacuum together with positive integer final coefficients, convergence and the required asymptotic gap.

Final synthesis review restored the real symmetric matrix and real coefficient-vector hypotheses explicitly in the canonical statement. All 11 fixed input hashes, 40 research Markdown files, 267 relative links, six Python syntax checks and twelve JSON parses passed; the two newly used section anchors match their target headings. No numerical campaign was rerun. The five-path construction batch preserves the preceding reviewed commits and changes no fixed input or repository instruction.

This continuation establishes an all-denominator scalar method ceiling, exact finite-band angular norms with exponentially small Rayleigh quotients, rotating vacuum control under the hypothetical gap, and a positive indefinite modular limit with a proved chiral obstruction. C remains unresolved. The next analytic test is a full-domain positive combination of the rotating kernels or a coupling of accurate rational-cusp data that goes beyond the nonmodular comparator. The next construction must complete the isolated Virasoro vacuum; the known improving charge row alone does not do so.

## Seventh continuation: rotating entropy and a full-spin functional test

The preceding turn is classified as progress: three reviewed commits changed authoritative state, ending at 08c3668. This continuation read the complete entry and inspected the clean worktree and current results. Independent tasks pursue rotating functional signs, a Fourier product formulation, several rational cusp constraints and removal of oscillator chiral states. A bounded numerical diagnostic tests the new finite \(S\)-derivative space; it does not rerun the earlier elliptic campaign. Shared summaries remain controlled by the lead.

The [rotating functional note](rotating-functional-route.md) tests the natural orthogonal-polynomial and geometric families through the entire primary domain. The exact odd derivative span becomes an ordinary Laguerre basis. For a common polynomial, actual integer spins \(J=N\) with \(E=N\coth v\) localize the rapidity measure at \(v\); an approximate-identity argument works for arbitrary finite signed measures, including singular parts. A separate scalar tail treats an atom at zero. Thus primary positivity fixes the sign of the leading coefficient times the even measure.

For a common nonnegative combination of odd Laguerre degrees, that sign is incompatible with the positive exact vacuum row at \(c\geq25\). The four virtual vacuum contributions combine into an integral of a strictly positive second derivative, so no leading-vacuum approximation is used. The same localization excludes a single exact geometric resummation for every \(c>1\). All tests fix the finite functional at each \(c\), then send the required primary tail to infinity; arbitrary degree and coefficient growth with \(c\) do not evade the stated restrictions. Two complete-artifact reviews accepted the proofs. Independently weighted degrees and mixed Laguerre signs remain open.

The lead separately extended [the rotating bound](rotating-route.md#spin-dependent-count-from-the-rotating-bound) to multiplicity-weighted counts. Removing the direct vacuum gives an exact primary prefactor and exponentially accurate hot-region asymptotic. Chernoff bounds at neighboring real temperatures prove concentration without differentiating the asymptotic error. Bounding the Boltzmann factor on a finite chiral window gives the entropy \(\pi(\sqrt{e+j}+\sqrt{e-j})/\sqrt3\), where \(e\) and \(j\) are limiting shifted energy and spin per \(c\).

The fixed-locus estimate also supplies a spin-dependent coefficient and cumulative-count upper bound. Matching it to nearby hot windows extends the entropy law to the phase boundary in the order \(c\to\infty\), then relative window width to zero. An independent reviewer checked the complete extension, and another checked that boundary limit. The result gives uniform information at spin proportional to \(c\) in a restricted cone; it neither counts every individual spin nor forces a state below dimension ratio \(1/6\). The low-energy region relevant to C remains outside this argument.

Final synthesis review distinguished window centers from finite-width windows, called \(E\) shifted energy and restored the conditional scope in the orientation entry. All 11 fixed input hashes, six batch Markdown files and 136 relative links passed; the seven Python sources and thirteen JSON outputs also parsed. The six-path rotating commit excludes the Fourier, cusp and oscillator notes being prepared concurrently.

## Seventh continuation: Fourier formulation and rejected candidates

Commit 9851ccb records the rotating batch. The [Fourier product investigation](fourier-product-route.md) independently adapts the spinning Fourier construction of Afkhami-Jeddi, Cohn, Hartman and Tajdini to entire Gaussian polynomials. Its exact finite-\(S\) dictionary treats the imaginary chiral momenta of the Virasoro vacuum and low-twist primaries through polynomial evaluation. The mixed region becomes a modulus inequality on portions of circles with integer radius. Finite signed products span the whole finite parity-averaged \(S\)-derivative space.

Actual integer-spin tails force a single product's negative Fourier eigenspace component to have higher degree, and its positive component to have one sign on the positive real axis. An affine positive-parity/negative-parity quotient violates the degree condition; the reverse quotient collapses to the first derivative and fails positive vacuum separation. General odd degrees and signed sums remain open. Full-artifact review and exact coefficient checks accepted these statements; the lead read the full note.

The [new numerical diagnostic](fourier-functional-experiment.md) uses that full finite-\(S\) basis, separately from the existing elliptic experiment. Five small one-thread cases test the margin \(0.01c\) at \(c=48,96\) and a larger-gap control. Degree 15 gives zero solutions; the ill-conditioned degree-25 cases omit two or three singular directions and yield apparent positive vacuum objectives that fail fresh positivity. Independent 100-digit polynomial and 125-digit direct Laguerre evaluations confirm large scalar violations. The script, rounded coefficients, raw solver diagnostics and resource measurements are retained. Review repaired a custom-parameter cutoff check without changing the recorded cases. The lead verified all five saved cases' ranks, coefficient dimensions, physical test points and reported rejection signs; no optimizer was rerun for integration.

Separate mathematical and numerical synthesis reviews accepted the integration after clarifying the two distinct affine exclusions, the real polynomial hypothesis, positive shifted energy in the mixed sector and the nonnegative rather than strictly positive Fourier-even factor. All 11 fixed input hashes, six batch Markdown files and 142 relative links passed, together with seven Python syntax checks and thirteen JSON parses. The eight-path batch contains the four shared summaries, the Fourier derivation and the three experiment artifacts; the cusp and oscillator work remains separate.

## Seventh continuation: rational cusp data and positive comparison

Commit f3393ae records the Fourier batch. The [rational-cusp note](rational-cusp-route.md) derives exact vacuum-image estimates under a hypothetical violating gap. At height \(\lambda/Q^2\), the primary Gram matrix on the \(Q\)-grid is exponentially close to the identity uniformly for growing \(Q\). Spin residues are correspondingly equidistributed. A normalized positive gap-shift matrix has the same behavior under the stated fixed shift, and bounded arcs have controlled Gaussian profiles. These tests supply no contradiction.

A separate finite construction matches every crossing evaluation in a fixed finite collection of sufficiently hot rational points exactly. Its residue targets and energy-tier system are positive; integer rounding followed by small energy corrections uses a uniformly invertible Jacobian. It satisfies the proposed gap and strict chiral exclusion but fails the self-dual thermal derivative and full modularity. Two complete reviews accepted the construction and its fixed-collection scope.

The lead requested a bounded written extension of the already derived positive spin-packet mechanism. The resulting [rational-arc model](rational-arc-model.md) uses finitely many denominator densities with the ordinary parameter-zero subtraction explicitly retained. Integrated all-spin bounds handle the threshold singularities. Above the gap, the negative part is localized at large spin, where a positive polynomial packet of degree proportional to \(c\) removes it while preserving physical support. That packet is superexponentially small on the noncentral selected arcs, with its positive central cost fully included.

The positive continuous and quantile-integer models reproduce exact principal vacuum images, including the null factor, on every bounded arc of width \(c^{-1/2}\) for a fixed finite denominator set at sufficiently small fixed height. Their error is exponentially small relative to the principal profiles. This is weaker than the absolute transformed-heavy precision imposed by true crossing. An explicit odd-spin edge estimate proves that the repair grows exponentially at the thermal cusp at fixed \(c\), while the remaining discrepancy and discretization error are only polynomial; both models are nonmodular. The lead read the entire artifact, and an independent whole-file review accepted it after three notation clarifications. No new numerical campaign was used.

Separate synthesis reviews accepted the growing-grid, fixed-evaluation and fixed-arc quantifiers. The lead refined the precision statement to concern proved comparison bounds, rather than an unproved error lower bound at the selected arcs, and made \(Q\geq2\) explicit for the packet construction. All 11 input hashes, six batch Markdown files and 151 relative links passed, together with seven Python syntax checks and thirteen JSON parses. The six-path cusp batch excludes the oscillator note.

## Seventh continuation: enhanced symmetry and vacuum-row correction

Commit 780760e records the cusp batch. The [oscillator-correction note](oscillator-correction-route.md) addresses the chiral obstruction in the preceding indefinite theta limit. The required fixed-rank numerator is the nonpolynomial \((1-q)\prod(1-q^n)^{K-1}\). An exact signed circle/reflection-orbifold identity demonstrates that negative charge weights can remove currents while keeping positive integer final states. Its products still retain chiral primaries and twisted states of dimension \(1/8\); signed weights alone cannot be rejected as unphysical.

Weyl constant-term extraction gives the exact character of each connected horizontal-singlet vacuum sector. Its first extra coefficient supplies a positive-norm chiral primary by unitarity. For the unbounded enhanced \(A\)-series, a separately constructed weight-four oscillator vector is annihilated by every root-current zero mode as well as positive Virasoro modes. Its explicit positive norm and even outer action prove invariance under the full automorphism group, extending the earlier linear-oscillator restriction to this enhanced family.

At fixed oscillator rank, the connected-singlet numerator rows span a finite-dimensional polynomial space. Their signed sums or limits cannot produce the required vacuum when projection onto the opposite vacuum commutes with the sum or limit. The note retains the additional uniform projection hypothesis and supplies a sufficient weighted signed-variation condition. A positive integer atom approaching the chiral boundary shows that ordinary local normal convergence and bounded thermal moments do not imply that condition. The complete artifact received independent derivation and full-file reviews; the lead read it in full. Neither this closure argument nor the enhanced invariant excludes arbitrary singular signed completions.

Final synthesis review made \(N\geq4\) explicit in the orientation entry and retained the presentation-specific scope of the nonpolynomial numerator requirement. All 11 fixed input hashes, 46 research Markdown files, 300 relative links, seven Python syntax checks and thirteen JSON parses passed. The five-path oscillator commit excludes all fixed input and repository instructions and completes this continuation's four natural batches.

This continuation is substantive partial progress. It gives conditional heavy spin-window entropy, exact full-spin restrictions on several analytic families, a finite-\(S\) Fourier formulation with rejected numerical candidates, exact finite cusp witnesses, positive but nonmodular finite-arc models, and enhanced-symmetry and signed-row obstructions. None improves the verified universal gap bound or resolves C. The next proof targets are mixed-sign or independently weighted full-domain functionals and cusp coupling at absolute physical crossing precision. A construction must isolate the exact vacuum while controlling all final coefficients; the reviewed row obstruction leaves nonuniform vacuum projection and other ingredients open. The research objective remains active.

## Eighth continuation: modular vacuum limit and signed Hecke construction

The preceding goal turn is classified as progress: four reviewed commits changed authoritative state, ending at f4282b0. The lead reread the complete entry and inspected the clean worktree, current result and mathematical-tool record. Parallel tasks target independent rotating measures, surviving Fourier quotients, absolute cusp coupling, rotating inversion and actual modular vacuum limits. The lead separately investigates signed Hecke constructions. The environment date changed to 12 September during this continuation; new artifacts use that date.

The [modular vacuum-limit investigation](modular-vacuum-limit-route.md) replaces the old nonmodular boundary example by an exact positive modular radius family. At fixed \(c=2\), its actual Virasoro-primary gap stays above \(0.4\), but four finite-energy primaries reach the chiral boundary and the right-vacuum row jumps. The exact crossover occurs at right height proportional to the square of the regulator index. Each regulator already has oscillator chiral states, so this is not a family in the strict class. Its difference from the limit is a signed modular sequence converging normally to zero with a persistent nonzero projected row.

A new finite-dimensional analytic-row theorem shows that positive regulators cannot use such a limit to shed forced chiral mass. A finite coefficient jet separates the row space from the isolated vacuum and bounds the positive chiral multiplicity below some fixed weight away from zero. This survives every independent-temperature limit without assuming uniform vacuum projection. The theorem covers the previously tested bounded-polynomial numerator space and more general nonpolynomial row spaces. It does not cover signed regulators with positivity only in their final limit.

For strict positive integer spectra, a separate tightness argument characterizes projection failure by an actual finite-energy primary collision with a fixed integer spin at the chiral boundary. The lead observed that the earlier first-moment bound makes all required thermal bounds automatic for modular families at fixed \(c,g>a+1/(4\pi)\). The investigator added and independently reviewed that corollary. No full-class theorem forbids these collisions.

The lead's [signed Hecke note](hecke-vacuum-route.md) tests scaling a seed with the isolated Virasoro vacuum through arbitrary signed homogeneous Hecke polynomials. The exact output vacuum rows are products of \(D(q^k)\), where \(D=\prod_{n\geq2}(1-q^n)^{-1}\). An exact eta transformation gives a convergent expansion in exponential rates. After retaining every rate at least one, the remaining error has a strict exponential gap. Analyticity in \(\sqrt t\) forces all larger rates to cancel identically. At rate one, every nontrivial cycle product has at least two factors and vanishes as \(O(t^3)\), while the desired vacuum coefficient starts at \(t^{3/2}\). This excludes every finite cycle combination omitting \(D\) itself, and hence every homogeneous Hecke degree at least two.

An independent reviewer and a separate Hecke subreview checked the full proof, normalization and source formulas. The written seed hypothesis was made explicit as membership in \(\mathcal T_{c_0}\); positive Hecke state counts are distinguished from unproved primary positivity. Combining the row theorem with the positive finite-dimensional closure result excludes positive isolated-vacuum regulator limits at fixed covering degree and seed central charge. Arbitrary signed nonuniform limits remain open. The two complete artifacts received independent review, and the lead read the modular-limit note in full.

Separate synthesis reviews restored the requirement that the right height itself tends to infinity in the crossover, defined the theta notation, and made the fixed charge, fixed covering degree and common prescribed vacuum explicit in the positive-limit statements. All 11 input hashes, six batch Markdown files and 160 relative links passed; seven Python files and thirteen JSON records also parsed. The six-path vacuum batch excludes the concurrent cusp, Fourier, rotating and spin-window notes and changes no fixed input or executable.

## Eighth continuation: thermal coupling and rotating comparison

Commit 5e44375 records the vacuum batch. The [cusp-coupling investigation](cusp-coupling-route.md) strengthens the preceding finite witnesses by imposing the exact first thermal derivative and finitely many fixed thermal anchors. The largest sampled hot height \(U<1\) determines the exact asymptotic supremum gap slope \((1+1/U)/12\). A monotone kernel ratio gives the upper bound. An additional scalar tier supplies the derivative without disturbing the normalized hot system; the full integer correction remains possible. The witnesses now obey the physical absolute transformed-heavy error at every sampled cusp point, but remain finite and nonmodular. Independent review corrected the distinction between pair multiplicity in the derivative and the Nyquist factor in a residue row.

A second theorem bounds every nonnegative addition that repairs the specified finite-denominator signed continuum. A simultaneous large-central-charge, odd-spin edge calculation gives an integrated negative mass rate, rather than extrapolating the earlier fixed-charge cusp estimate. Optimizing its Boltzmann cost over \(J/c\) yields \(\pi/(192y)\) at sufficiently small fixed thermal height. This exceeds both the baseline discrepancy and the physical absolute heavy allowance. All positive spin packets and other nonnegative additive repairs therefore fail that allowance; quantile rounding has a smaller thermal error. Signed redistribution can still cancel the forced positive cost, but its negative variation must pay the same exponential rate. This gives no physical remainder norm bound.

The [spin-window investigation](spin-window-route.md) independently isolates the limit of the rotating asymptotic argument. It periodizes the positive two-chiral vacuum density at integer spin, removes every shifted energy below \(a\), and rounds cumulative counts. The resulting unit-integer spectrum has gap greater than \(2a\), asymptotic slope \(1/6\), and the full hot two-temperature vacuum prefactor with exponentially small relative error on compact subsets. Fixed-locus bounds give the same iterated window-entropy limit, including the boundary: first \(c\to\infty\) at fixed rescaled width, then that width tends to zero. Its failure at a rational cusp is explicit. The direct denominator-\(q\) vacuum saddle requires \(\sqrt{E^2-J^2}>q^2a\) for its modular image to be cold; this calculation is not a general obstruction to oscillatory methods.

The cusp statements each received two independent algebra reviews; the spin-window note received a complete proof review and versioned primary-source audit. The lead read both final notes in full. No new numerical search or executable change is involved in this batch.

Independent synthesis reviews retained the required absolute-precision hypothesis for the negative variation of a signed repair, clarified that positive additive repairs exist but cannot meet that precision, and made the iterated entropy limit explicit. All 11 fixed input hashes, six batch Markdown files and 172 relative links passed, together with seven Python syntax checks and thirteen JSON parses. The six-path comparison batch excludes the two concurrent functional notes.

## Eighth continuation: signed quotient and projected rotating degree

Commit 1611592 records the comparison batch. The [mixed rotating investigation](mixed-rotating-route.md) gives each Laguerre degree its own compact even signed rapidity measure. Integer-spin localization proves representation injectivity and the necessary sign of the highest measure. Exact Laguerre identities then yield projected multiplication recurrences. The positive multiplier \(\Delta^2-J^2\) cannot preserve the odd space of any nonzero finite family of compact \(C^2\) densities. Projecting after multiplication does restore the modular derivative condition, but an explicit allowed integer-spin tail shows that it destroys primary positivity, including for smooth approximations at the proposed violating gap.

The same physical tail rejects every odd projected iterate of the first-degree atomic seed. A different vacuum argument treats all iterates, including even ones and nonnegative combinations of higher odd Laguerre seeds at zero rapidity. Imaginary-momentum Gaussian conjugation preserves nonnegative polynomial coefficients, and the complete vacuum is a strictly negative mixed difference at \(c\geq25\). All finite orders depending on \(c\) are covered. General rapidity seeds and signed coefficients are outside this positive family. The complete review retained the distinction between finite rapidity measures and distributions required by atomic iteration, and the dependence of a smooth approximation on its chosen witness.

The [Fourier quotient investigation](fourier-quotient-route.md) derives an exact positive-weight integral for the full four-term Virasoro vacuum. It applies to opposite Fourier-parity Gaussian polynomials, with the quotient interpreted through the original polynomial at zeros. The integral cannot be assigned a sign merely from the primary domain: it includes low energies and noninteger spins. For \(c\geq13\), however, each one-variable factor \(W_a\) has nonnegative Taylor coefficients. Integration by parts and coordinate parity then exclude every nonnegative combination of odd ordered words in the two specified Fourier-reversing differential operators, with no finite-degree bound.

A signed cubic explicitly escapes that cone. Its exact vacuum action becomes positive above a computable coefficient ratio, while a uniform physical-spin polynomial estimate gives positivity above some finite shifted-energy threshold. It is therefore an actual fixed-charge finite-gap certificate, rather than a sampled candidate. No estimate puts that threshold at C's desired scale. Whole-file review independently checked the full vacuum integral, ordered-word signs and signed escape. The lead read both final functional notes in full. No numerical optimizer or saved numerical record changed.

Separate synthesis reviews clarified that the top-degree sign theorem does not establish feasibility of lower measures, retained the specified seed in the odd-iterate failure, and attached Taylor coefficient positivity to \(W_a\) rather than the rotated weight. All 11 input hashes, 52 research Markdown files, 343 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path functional batch completes this continuation's three natural batches without changing fixed input or repository instructions.

This continuation is substantive partial progress. Fixed finite cusp constraints with the exact thermal derivative have a sharp gap slope above \(1/6\), and positive integer spectra reproduce the full hot rotating asymptotic with gap slope \(1/6\); neither comparison is modular. Positive additive repairs of the tested continuum fail absolute precision. Larger specified functional cones fail the exact vacuum sign, while signed coefficients retain genuine possibilities. Positive finite-dimensional row limits and finite signed Hecke constructions cannot isolate the vacuum, but arbitrary signed nonuniform modular limits remain outside those theorems. None improves the verified universal asymptotic gap bound or resolves C. The next analytic target is a signed full-domain certificate at the near-C scale, or control coupling increasing crossing data to the allowed signed redistribution. The construction target remains an isolated vacuum with proved final coefficient positivity, integrality, gap and convergence. The research objective remains active.

## Ninth continuation: signed cubic and rapidity extension

The preceding goal turn is classified as progress: three reviewed commits changed authoritative state, ending at 07652cd. The lead reread the complete entry, inspected the clean worktree and current canonical result, and checked the mathematical-tool record. Parallel investigations test the signed cubic's actual scale, nonzero rapidity iteration, moving thermal anchors and infinite signed cycle constructions. The lead independently develops a full mixed-moment integer witness for fixed derivative order.

The [signed cubic investigation](signed-cubic-route.md) determines the free parameter from the complete four-term vacuum. Its floor is \(M_0=16a^2+O(a)\). The physical boundary polynomial has its largest root near \(7a\), and an exact ceiling-minus-one operation identifies the final allowed integer spin below that boundary. A monotonicity argument gives a necessary and sufficient primary threshold within one unit of the continuous root. Optimization over strictly positive vacuum action yields gap \(8a+O(1)\), coefficient \(2/3\), rather than the coefficient suggested by the scalar root. The family exhausts constant-\(A\) Fourier-odd cubics up to normalization.

Independent review accepted the exact ratio, threshold and lattice limit. The lead read the full note and identified a further scope distinction: a zero-vacuum functional could use additional support or integrality information, so the claimed exact infimum must remain explicitly restricted to strictly positive-vacuum separation. The artifact now retains that distinction. The asymptotic obstruction is unaffected.

The [signed rapidity investigation](signed-rapidity-route.md) extends the projected-iterate test to every real squeeze. For any nonzero common real polynomial of odd highest iteration degree against a nonzero even compact finite signed measure, timelike localization fixes the measure's sign, while the physical tail \(E=J-a/2\) forces the opposite sign. This rejects the complete stated signed family above every finite gap. A separate shift of the imaginary squared momenta by \(a-2\) makes the full conjugated operator preserve nonnegative coefficients on the vacuum rectangle for \(c\geq49\). It gives strictly negative vacuum action for all finite iterates of the specified negative odd-Laguerre seeds and all squeezes.

Distinct rapidity magnitudes can be isolated by actual integer-spin tests, even when their separation and degrees depend on \(c\). Thus a finite signed sum with one monomial iterate and odd seed at each magnitude also fails. Polynomial packets at a shared magnitude can retain signed lower coefficients; the outermost packet must have even highest iteration, and a positive vacuum would require at least one negative lower coefficient. These necessary conditions leave overlapping profiles and signed shared-rapidity constructions open.

The complete rapidity artifact received independent algebra and full-file reviews, and the lead read it in full. Review made the real polynomial hypothesis and one-fixed-seed-per-magnitude scope explicit. No numerical optimizer, executable or saved numerical output changed in this functional batch.

Separate synthesis reviews accepted the cubic's strict-vacuum optimization and made the nonzero finite measure and specified seed explicit in the rapidity summaries. All 11 fixed input hashes, six batch Markdown files and 178 relative links passed, together with seven Python syntax checks and thirteen JSON parses. The six-path functional batch excludes the concurrent finite-jet, moving-anchor and infinite-cycle investigations.

## Ninth continuation: full finite jet and moving anchor

Commit e2422bb records the functional batch. The lead proposed matching all finite polynomial moments of the continuous \(S\)-vacuum, rather than only its potentially degenerate modular-odd subspace. An independent investigator developed and checked this strategy in [finite-jet-route.md](finite-jet-route.md). Centering energy at \(a\) and spin at zero gives a positive Gaussian moment limit. Integer-spin periodization introduces moment errors of order \(\operatorname{poly}(a)e^{-\kappa a}\); truncating to a box of width \(a^{2/3}\) instead gives moderate-deviation errors of order \(\operatorname{poly}(a)e^{-\kappa a^{1/3}}\). The full Gram matrix therefore supplies a positive correction.

A second correction reserves explicit interpolation atoms with thermal weights bounded below by an inverse power of \(a\). Compact cubature makes the support finite. After rounding physical multiplicities, energy derivatives act through the invertible operator \(a^{-1/2}\partial_X-2\pi\), so the reserved atoms correct all moments exactly with exponentially small shifts. The result is a positive integer witness for every mixed \(S\)-jet row through any fixed \(D\), with gap at least \(2a-a^{2/3}\). The lead independently supplied the scalar first/third Laguerre combination giving the matching upper slope \(1/6\) for \(D\geq3\).

Two full-artifact reviewers accepted the proof and caught a scope distinction: finite-support witnesses alone do not define a class containing every torus spectrum. The final definition of \(G_D\) instead permits finite or infinite locally finite all-temperature primary lists, replacing only full \(S\) crossing by the finite jet. Absolute convergence extends the scalar upper to that entire relaxation. Both its supremum and the finite-support supremum have the same sharp slope. The lead read the complete note and checked the final extension. The source discussion uses versioned primary records for the known scalar fixed-order result and distinguishes the mixed integer construction.

The [moving-anchor investigation](moving-anchor-route.md) removes the earlier loss of conditioning near \(U=1\). An exact hyperbolic ratio separates the anchor from the first derivative. Dividing by its energy derivative at the crossing root leaves a uniformly almost affine equation, even when \(1-U(c)\) is smaller than every exponential. Two scalar energies separated by \(2/a\) have a Jacobian inverse of order \(a\); positive integer correction therefore survives. Fixed hot cusp tiers remain exponentially separated after this normalization. The resulting sharp gap slope is \(1/6\) at every positive approach rate.

The root offset has a crossover at \(a(-\log U)\) of order one. Review retained both the \(L^2\) factor at the small-\(L\) endpoint and cancellation between opposite exponential branches at large \(L\), avoiding spurious inverse powers of the vanishing anchor separation. The \(c^{-1/2}\) scale is a conditioning issue for the discarded separated-tier estimate, not a feasibility transition.

Finally, divided differences analytically continue a fixed odd-jet witness to finitely many coalescing crossing pairs. The full-moment construction supplies the required onto energy Jacobian. A diagonal choice gives some increasing number of such anchors with gap slope \(1/6\), without a prescribed rate or a claim that higher jets remain exact after deformation. The entire moving-anchor note received two full-artifact reviews, and the lead read it in full. No numerical computation or executable change is involved.

Separate synthesis reviews defined the Laguerre normalization in the result, distinguished the periodization and moderate-deviation error scales, and restored the first-derivative requirement beside the moving anchor in the orientation entry. All 11 fixed input hashes, six batch Markdown files and 185 relative links passed, together with seven Python syntax checks and thirteen JSON parses. The six-path finite-constraint batch excludes the concurrent infinite-cycle artifact.

## Ninth continuation: a convergent modular vacuum-row correction

Commit d313916 records the finite-constraint batch. The [infinite-cycle investigation](infinite-cycle-route.md) first shows that varying seeds in their strict classes \(\mathcal T_{c_i}\), \(c_i>1\), at fixed output charge does not create infinitely many cycle patterns. Absolute thermal variation of the positive ingredients permits projection and reduces that infinite sum to the earlier finite theorem. The isolated row is excluded if the untouched degree-one \(D\) ingredient is absent; if present, its aggregate coefficient must equal one. This clarified the need for cancellation within grouped functions before spectral variation is taken.

The investigator then constructed compact Narain metrics with precisely one chiral charge line of weight \(M\), for every positive integer \(M\), and arbitrarily close perturbed metrics without nonzero chiral charge. Their modular differences have projected row \(\eta^{-K}(\theta_M-1)\). Square-divisor Möbius inversion expands the entire required oscillator numerator correction as a convergent sum of these rows. A generic base torus supplies the unit vacuum.

The lead proposed controlling each near-collision difference uniformly in the right vacuum limit, separating its original chiral line from the remaining charges. The investigator proved the needed estimate for compact left-variable sets and independently verified its mirrored form. Spin preservation strengthens the chiral bound: a perturbed original chiral charge has left weight at least its original integer spin. Diagonally small perturbations then give both normal convergence on independent upper half-planes and justified termwise vacuum projection. The resulting signed modular function has the exact isolated Virasoro row in both directions at every integer \(K\geq2\).

The paired nonzero charges make every finite grouped partial sum have signed integer state coefficients despite half-integer Möbius weights. The infinite spectral sum is controlled only as a distribution of order at most one. An explicit anisotropic first metric isolates a negative charge pair below its perturbation companion, the base spectrum and the entire compact-metric tail. A uniform Gaussian derivative bound proves the full normalized thermal trace has first correction \(-K e^{-2\pi y/[2(1000+\sqrt2)]}\). It is less than one at sufficiently large height and cannot admit a positive unit-vacuum state decomposition.

The lead read the complete artifact and accepted its analytic and spectral distinctions. Two independent full-artifact reviews accepted the metric arithmetic, convergence, projection, finite-partial-sum integrality and negative thermal coefficient. Review made the strict seed hypothesis explicit in the initial Hecke restriction. This is an exact analytic row completion with a proved positivity failure; no positive final measure, local finiteness or high-gap sequence is claimed.

Final synthesis review retained the untouched degree-one \(D\)-row exception in the infinite Hecke restriction and its strict seed hypothesis. All 11 fixed input hashes, 57 research Markdown files, 373 relative links, seven Python syntax checks and thirteen JSON parses passed. New internal anchors were checked against their target headings. The five-path construction batch completes this continuation's three natural batches, all confined to the unit and excluding fixed input and repository instructions.

The ninth continuation is substantive partial progress. Every fixed mixed derivative order at least three has sharp integer-relaxation gap slope \(1/6\); a thermal anchor approaching one at any positive rate, and some growing coalescing collections, retain that slope. The signed cubic has exact optimized coefficient \(2/3\), and the all-squeeze iteration results narrow the surviving signed profile families. An infinite grouped modular construction now achieves both exact vacuum rows, but its negative thermal coefficient rules out positivity and its final spectral measure conditions are not established. No universal bound has improved and C remains unresolved. The next proof task requires genuinely growing crossing information or a signed full-domain functional beyond the excluded families. The next construction task is to obtain a positive locally finite integer spectrum while preserving the exact row, then prove the required gap at unbounded charge. The research objective remains active.

## Tenth continuation: positivity and integer flux

The preceding goal turn is classified as progress: three reviewed commits changed authoritative state, ending at 7db185f. The lead reread the complete entry, inspected the clean worktree and retained the original unresolved goal. Parallel investigations address positivity of modular collision sums, explicit growing derivative orders and signed quadratic packets at shared rapidity.

The lead derived the [integer-flux theorem](integer-flux-route.md). At fixed spin, integer-weight energy dipoles have integer-valued interval indicators as their cumulative corrections. Summable metric displacements make the cumulative series strongly locally \(L^1\)-convergent. If its derivative is positive, the cumulative must be a nondecreasing integer step function, giving a locally finite integer measure. Gaussian weighted transport identifies its all-temperature transform. The exact inverse oscillator convolution preserves the representation, so positivity of the candidate primary distribution alone supplies all those spectral conditions. Both isolated vacuum rows then remove the chiral axes and give an admissible spectrum.

Two independent complete reviews accepted the theorem. They made boundary tests explicit and supplied a sharp counterexample to weakening convergence to a uniform transport bound: signed integer regulators can then converge to positive fractional atoms. A suggested final clarification uses physical Fourier–Laplace uniqueness for the admissibility converse. The theorem is conditional and restricted to the summable-displacement class; it does not establish positivity of the earlier negative example.

The [metric-curve investigation](metric-collision-positivity-route.md) independently finds a positivity obstruction. A uniformly isolated charge band identifies the entire signed distribution of curve parameters. Positive final thermal spectrum forces that parameter distribution to be a positive probability measure, retaining the oscillator chiral states. An explicit family with all radii varying has exactly one opposite-charge pair in a fixed band; a final integer measure reduces it to one torus or a half-and-half pair at possibly limiting parameters.

The same investigation supplies a caution against an overbroad support argument. Summing differences over the complementary gaps of the ternary Cantor set telescopes any smooth compact metric path to its endpoint theory. Algebraically independent path parameters make all sampled nonzero-charge spectra disjoint, including oscillator shifts. Accumulation nevertheless gives an exact positive integer Narain model. Its oscillator currents remain, and the existing exact isolated-row completion has no proved identifying band and is not excluded by the theorem.

Three complete artifact reviews accepted the metric-curve note. The lead read it in full and proposed applying integer flux to its half-integer collision weights. That corollary removes the separate final integrality hypothesis from the one-or-two metric classification and was independently checked. The reviewed construction batch narrows the successful-repair condition to primary positivity within the summable class, while excluding one explicit family and preserving a counterexample to an overbroad endpoint-support argument. It leaves C unresolved.

Final synthesis review retained the shared zero-charge oscillator sector in the endpoint-disjointness statements and clarified that the exact-row completion has no proved identifying band, rather than asserting it cannot have one. All 11 fixed input hashes, six batch Markdown files, 195 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path construction batch excludes the concurrent growing-jet and even-packet notes and changes no executable, saved numerical output, fixed input or instruction.

## Tenth continuation: quantified derivative scale

Commit 9e724d5 records the construction batch. The [growing-jet investigation](growing-jet-route.md) replaces the fixed-order Gaussian-limit argument by explicit estimates on the scale \(\sqrt{aD}\). The positive continuous \(S\)-vacuum density is bounded below on a central square. Interpolation on actual integer-spin rows gives a Gram inverse bound \(\sqrt a\,e^{64D}\) and a rectangular anchor frame with smallest singular value at least \(e^{-8D}\). The construction reserves the whole tensor frame, avoiding an uncontrolled square-minor determinant.

The cutoff \(L=100\sqrt{a(D+\log a)}\) makes moderate-deviation loss dominate the growing polynomial and Gram costs. Complex periodization controls integer sampling through degree \(2D\). Positive corrections first restore every moment and then reserve the interpolation nodes. After finite cubature and upward rounding of multiplicities, the rectangular energy Jacobian corrects all moments exactly; its Hessian and rounding residual give shifts at most \(e^{-10a}\). Only reserved core energies move, so the exact gap \(2a-L\) survives.

The resulting theorem is uniform for every sufficiently large real \(a\) and \(1\leq D\leq10^{-8}a\), with at most \(2(D+1)^2\) labeled terms. Together with the fixed scalar cubic upper bound, it proves sharp supremal slope \(1/6\) for every sublinear derivative schedule eventually at least three, including \(D=\lfloor a/\log a\rfloor\). The fixed small linear band alone has a nonzero fractional gap loss; no sharp claim at fixed positive \(D/a\) is made.

The lead read and checked the entire growing-jet artifact. A separate full reviewer and independent subreviews accepted the density, integer sampling, complete mixed-jet transfer, both positive corrections and exact integer contraction. They confirmed that all lower thresholds can be chosen independently of \(D\) in the stated band. The construction produces finite nonmodular comparison spectra, not elements of \(\mathcal T_c\).

The [signed quadratic investigation](even-packet-route.md) tests the first shared-rapidity packet with negative lower iteration coefficients. For \(P(z)=z^2-\alpha z+\beta\), it finds a physical scalar label where the first-iterate primary ratio equals the complete vacuum ratio exactly. The primary seed is positive, the vacuum seed negative, and their second-ratio variances differ by a uniformly positive term of order \(a^3\). Both free coefficients cancel from this comparison, regardless of their growth or tuning.

A Jacobi-matrix root bound and logarithmic derivatives extend the argument beyond fixed seed degree. The variance error is \(O(a^2(n+1))\), and exact matching shifts the scalar energy by \(O(n+1)\). All four null rows, including reciprocal-branch mixing, have first-ratio spread only \(O(a)\). For every fixed rapidity bound and gap margin below slope \(1/6\), a sufficiently small positive linear seed range is excluded. In particular every sublinear seed schedule fails in this single quadratic family. Larger seed degree, unbounded rapidity, several packets and higher iteration polynomials remain open.

Two full reviewers accepted both the original quadratic proof and its expanded growing-seed artifact, and the lead checked the expansion independently. The shared synthesis keeps its scalar label as a sign test, rather than asserting an actual state, and distinguishes its nonconstructive small linear constant from the growing-jet theorem's explicit conservative constants. No numerical optimizer or saved-output change is involved.

Final synthesis review accepted both summaries with no further correction. The independent complete growing-jet review subsequently confirmed every displayed estimate and its uniform threshold, and its provisional status was removed. The complete artifact check passed for all 11 input hashes, 61 research Markdown files, 399 relative links, seven Python sources and thirteen JSON outputs. New internal links were checked against the target headings. The six-path derivative batch excludes fixed input and repository instructions and completes this continuation's two natural commits.

The tenth continuation is substantive partial progress. The complete mixed-jet integer relaxation retains sharp coefficient \(1/6\) at every sublinear order, and the specified signed quadratic packet also requires at least a positive linear seed scale at bounded rapidity. Neither result gives a successful functional at that scale. In the modular construction, primary positivity would now suffice for discreteness, integrality and admissibility within the proved summable-displacement class, but no positive high-gap repair is known. The isolated-band theorem and accumulation example delimit two possible positivity arguments. The applicable published upper bound is unchanged and C remains unresolved. The next proof directions require controlled linear-order mixed information, larger or overlapping signed packets, or another use of full modularity. The next construction direction is a positive primary distribution with the exact rows and an asymptotic gap; local endpoint signs alone cannot decide it. The research objective remains active.

## Eleventh continuation: compact positivity and algebraic isolation

The preceding goal turn is classified as progress: two independently reviewed commits changed authoritative state, ending at 178b246. The lead reread the complete entry, verified the clean worktree and retained the full unresolved objective. New investigations test the compact exact-row construction, coupled signed packets, genuinely linear reference moments, and current nonlinear integrality mechanisms.

The [compact-row investigation](compact-row-positivity-route.md) finds a positivity obstruction for the entire small positive scalar-perturbation family, without the old long-circle choice. Exact integer-vector bounds isolate the \(M=3\) winding dipole in \(0<\Delta<1/4\). Its coefficient \(b_3\) is nonzero for every integer \(K\geq2\), so one atom is negative. The wider small-symmetric-perturbation class must preserve the first diagonal metric entry at \(M=3\).

The lead proposed a determinant-preserving shear that keeps both a winding direction and its dual momentum direction unchanged. The investigator proved that the whole corresponding scalar charge sublattice, with all spectators and descendants, cancels within every difference. Residual charges at each fixed index lie strictly above \(1/(2\sqrt2)\). Further smallness choices preserve this complete empty band while retaining normal modular convergence and both exact Virasoro vacuum rows. Two full reviews accepted the construction; the energy comparison was clarified to concern the total residual dimension.

The lead then derived the [algebraic isolation theorem](algebraic-collision-route.md). For dyadic-transcendental shears with exponentially bounded weighted displacement, all original states at dimension \(1/2\) can be classified. Square-index winding pairs cancel, while the first-metric momentum pair contributes \(-K\). Transcendence prevents a nonpreserved perturbed charge from landing exactly at that energy.

To control accumulation, the lead bounded denominators of bounded original energies by \(O(M^3)\); the quadratic-field norm gives distance at least a constant times \(M^{-6}\). A width-\(r\) nonnegative test excludes all intermediate groups, and the weighted tail is \(O(r^{-1}2^{-c_0r^{-1/6}})\). Its full primary pairing tends to \(-K\), disproving positivity without assuming a final measure. The construction investigator and two additional complete reviewers accepted the proof, including independent checks of both first-metric options. The general criterion's finite exceptions and the separate diagonal formula were clarified.

The shear is a genuine low-energy improvement but does not give a positive spectrum. The shrinking-test failure concerns the explicitly rapid convergence class, not every merely summable shear series. Other metrics, compensating modular additions and different perturbations remain possible. C remains unresolved.

Final synthesis review accepted the compact first-metric choices and the separation between scalar perturbations, signed empty bands and the exponentially controlled shear obstruction. It made the uniform derivative bound on the shrinking bump explicit. All 11 fixed input hashes, six batch Markdown files, 214 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path construction batch excludes the coupled-packet, linear-reference and nonlinear-source notes and changes no executable, saved output, fixed input or instruction.

## Eleventh continuation: coupled packet and linear reference

Commit cb1c411 records the construction batch. The [coupled-packet investigation](overlapping-packet-route.md) replaces a single scalar comparison by a common positive combination of integer-spin labels near the rapidity-dependent vacuum saddles. A fixed finite set of distinct rapidity magnitudes gives strictly positive cross-packet exponential rates. Exact inversion first matches every seed's mass, and an energy adjustment matches every first-iterate ratio. The vacuum second-ratio variance remains larger than the comparison variance by order \(a^3\).

All real lower coefficients cancel from these exact matches. Integer-spin tail localization forces each nonzero quadratic leading coefficient to be positive, so no coefficient tuning separates the vacuum below slope \(1/6\). The error estimates cover every sublinear seed schedule and a sufficiently small positive linear range. A complete independent reviewer accepted the proof, and the lead checked it in full. The theorem fixes the rapidity set and its finite cardinality; it leaves coalescing profiles, growing packet count, multiple signed seeds at one magnitude and higher iteration polynomials open.

The [linear-reference investigation](linear-jet-moment-route.md) studies the full continuous reference moment vector used in the integer-jet construction. A polynomial localizer bounds its support floor by a Rayleigh quotient. An exact Laguerre truncation of an exponential tilt proves a strict fractional loss at every fixed positive \(D/a\), with upper bound \((1-e^{-4\pi/\kappa})^2\) when \(D/a\to\kappa>0\). A separate chiral logarithmic-derivative comparison and tensor quadrature prove a positive real-spin floor \(r_\kappa^2(2r_\kappa-1)\) for \(0<\kappa<\pi/2\), where \(\kappa=4\pi r_\kappa(1-r_\kappa)^2\). The bounds do not coincide.

Source checks and a full independent review accepted the exact approximation identities, zero-motion comparison, support passage and all-mixed-moment quadrature. The lead read and checked the complete artifact. A direct scalar modular-odd projection of the explicit localizer was then evaluated exactly in its proved fixed-tilt linear-order regime, with \(0\leq G=O(a)\): its complete vacuum action is negative, while reversing its orientation produces a negative high-energy tail. The added calculation was independently accepted. These statements do not bound the actual jet supremum, since crossing leaves the even moments and constant mass free. The quadrature lower bound also does not impose integer spins or physical multiplicities.

Both analytic notes are frozen for this batch. They identify more precise requirements for a successful linear-order proof or signed packet construction; they do not improve the applicable torus gap bound or resolve C.

Final independent synthesis review accepted the fixed distinct-rapidity and reference-moment scopes. It made the localizer polynomial nonzero and retained the direct projection calculation's fixed-tilt linear-order regime and \(0\leq G=O(a)\). All 11 fixed input hashes, six batch Markdown files, 217 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path analytic batch excludes the nonlinear-source note and changes no executable, saved output, fixed input or instruction.

## Eleventh continuation: nonlinear integer cut and source update

Commit 33a8dda records the analytic batch. The [nonlinear investigation](nonlinear-source-route.md) expands positive integer multiplicities into unit thermal entries with cap \(L=e^{-\beta g}\). Convex concentration gives sharp mass-and-energy and two-temperature inequalities, with an explicit fractional-part correction. Finite truncation and all-temperature convergence extend the argument to the complete infinite primary list. A single real multiplicity \(3/2\) disproves either extension based only on \(d\geq1\).

The exact first modular derivative combines with the energy inequality to strengthen the self-dual thermal mass bound, retaining both vacuum null factors. Under a fixed violating gap, however, the improvement per unit thermal mass at fixed hot temperature is bounded above by an exponentially decaying envelope. The correction can vanish, and the leading thermal law does not resolve the allowed fractional-part bands. The result is an exact necessary condition with kinematic sharpness; it does not establish modular sharpness or exclude all nonlinear integer mechanisms.

The investigator checked the coordinate relation to the integer geometry of arXiv:2308.11692v3 and reviewed selected primary updates through 12 September 2026. Finite extremal-flow numerics, diagonal neural torus reconstruction and continuous genus-two density formulas do not supply the complete positive integer all-spin result required here. The source's higher-dimensional boundary remains explicitly conjectural, and no revised Tierz formula was listed. The search conclusion is limited to the inspected sources, with no exhaustive absence claim.

A complete independent mathematical reviewer accepted every displayed inequality, including the infinite limit, full vacuum normalization and correction scale. A separate source reviewer checked the primary full text, and the lead read and checked the frozen artifact. No existing numerical optimizer was rerun and no executable or saved numerical output changed.

Final independent synthesis review accepted the exact-integrality condition, kinematic-only sharpness, reuse of the full-null \(A_c\), possible vanishing of the correction and bounded source conclusion without further correction. The complete repository artifact check passed for all 11 fixed input hashes, 66 research Markdown files, 439 relative links, seven Python syntax checks and thirteen JSON parses. New internal links were checked against their target headings. The final five-path batch contains only the nonlinear note and its shared summaries; commits use explicit unit paths to exclude concurrent work.

The eleventh continuation is substantive partial progress across three natural batches. Compact scalar perturbations and the exponentially controlled dyadic shear repair now have full-distribution positivity obstructions. Fixed finite quadratic packet families fail even with arbitrary coefficient tuning. Linear-order reference moments have quantitative upper and real-spin lower support bounds, but their even-moment restriction prevents transfer to the actual crossing cone. Exact nonlinear integer thermal cuts identify a further absolute-precision requirement. No applicable universal gap bound has improved, and C remains unresolved. The next proof directions are the actual odd-only mixed jet at a controlled linear scale, coalescing or higher signed packets, and joint integer thermal constraints with sufficient absolute precision. The construction target remains a primary-positive exact-row repair with a fixed-margin asymptotic gap outside the excluded classes. The research objective remains active.

## Twelfth continuation: exact integer hierarchy

The preceding goal turn is classified as progress: three independently reviewed commits changed authoritative state, ending at afdd968. The lead reread the full entry, verified the clean worktree and retained the full unresolved objective. Parallel investigations address coalescing signed packets, the actual odd-only moment cone, higher-rank row repairs and joint integer thermal moments.

The lead derived the [Newton hierarchy theorem](newton-integer-route.md). A positive measure with finite first moment on \(0<z\leq1\) has integer atomic multiplicities exactly when every Taylor coefficient of \(\mathscr D_\mu\) is nonnegative. Positivity of the coefficients forces an entire function by the positive-real singularity argument. The logarithmic derivative is a Stieltjes transform, and its isolated poles have positive integer residues. An explicit tail estimate extends inversion to infinite total counting mass.

The same hierarchy has a sharp finite-order limitation. With \(A=\int z\,d\mu\), all positive real measures satisfy \(e_k\geq\binom Ak\geq0\) for \(k\leq A+1\). A change of variable expresses the generating function through a series with nonnegative coefficients; fractional atoms prove optimality of the guaranteed range. No upper bound on the first failure can depend only on \(A\), even with the cap attained when \(A>1\).

At fixed hot temperature and a violating gap, \(A\) grows exponentially in \(c\), so every subexponential initial segment of these dimension-only coefficient signs is automatic. The full hierarchy nonetheless characterizes integer dimension mass. Applying it in every integer-spin sector gives joint integrality, without a proved sectorwise exponential mass floor. Other nonlinear inequalities on the same thermal coordinates are not covered by the finite-order obstruction.

An independent complete reviewer and a separate finite-order subreview accepted the proof. The added no-uniform-cutoff paragraph received its own review. Corrections explicitly combine logarithms before integration and keep the second atom below the cap. The lead checked the classical analytic ingredients against the 26 June 2009 Flajolet–Sedgewick PDF and 11 January 2019 Bordenave notes. A temporary PDF download and uv-managed pypdf installation were used for source extraction after the local pdftotext command was unavailable; no retained executable or numerical output changed.

Final independent synthesis review clarified that positivity concerns the coefficients of \(\mathscr D_\mu\), not its logarithm, and that the characterized measure is purely atomic. All 11 fixed input hashes, five batch Markdown files, 224 relative links, seven Python syntax checks and thirteen JSON parses passed. The five-path Newton batch excludes every concurrent route and changes no fixed input or instruction. The hierarchy reformulates integrality and delimits one finite test family; it does not improve the applicable torus gap bound, and C remains unresolved.

## Twelfth continuation: nonzero background row completion

Commit 005034c records the Newton batch. During the higher-rank construction investigation, the lead identified an explicit nonzero antisymmetric background that avoids the half-dimension pure-charge companions of a weight-one chiral pair. The [background-row note](background-row-route.md) proves its complete rank-two charge gap \(2/3\) by a quantized quadratic form. A small algebraic irrational metric change retains exactly one charged chiral line on each axis, and a further scaling removes both lines while preserving a common empty band above \(1/2\).

The lead then constructed compact background-field metrics with exact \(\theta_M\) rows at every positive integer index. The half-integral background makes the mirrored charge vector integral. Determinant and trace estimates give a uniform metric cone, and appended irrational spectators introduce no charged chiral vectors. They do introduce low-dimensional nonchiral charges, so the improved rank-two band is not a whole-rank gap.

The square-divisor coefficient identity supplies the same desired row correction as before. Uniform Gaussian estimates prove ordinary normal convergence of the weighted differences. For each vacuum projection, the lead separated the original chiral line from the other charges. Integer spin controls the line uniformly as its opposite weight tends to zero; compact Gaussian tails and finite-mode continuity control the remainder. A diagonal choice of arbitrarily small dyadic multiples of \(\pi\) satisfies both strip estimates and weighted displacement summability.

The resulting signed modular function has both exact Virasoro vacuum rows at every integer \(K\geq2\). Opposite-charge grouping keeps finite partial coefficients integral. Two independent complete reviewers and separate subreviews accepted the metric arithmetic, normal and strip convergence, and extension of the integer-flux argument to the fixed background. They clarified that the field condition is sufficient rather than necessary and that primary positivity must include the boundary. The latter condition remains unproved, as does a gap proportional to \(K\).

Final synthesis review clarified that the companion energy can rise at nonzero background, while directions annihilated by the background retain the old value. The five-file artifact check passed all 11 fixed input hashes, 227 relative links, seven Python parses and thirteen JSON parses. The background batch is scoped separately from the ongoing coalescent and third-moment notes.

## Twelfth continuation: fixed-seed coalescent comparison

Commit 922abcf records the background-field batch. The rapidity investigation identified a nontrivial coalescent scale: exponential separation between nearby packets disappears at offsets of order \(a^{-1/2}\). A separate investigator independently derived and wrote a complete proof for fixed seed degrees, retained in [coalescent-comparison-route.md](coalescent-comparison-route.md). The lead read the entire artifact. The positive common Gaussian has a strict second-moment deficit at both positive central rapidity and zero, where both reciprocal branches survive.

An independently checked finite moment lemma preserves a full-rank set of reserve atoms. It converts the continuous comparison to finitely many positive labels and allows exact finite-parameter correction after rounding spins. The common exponential normalization must be evaluated at each actual rounded label; using its unrounded value can leave a nonvanishing factor. Exact mass and first-row identities then cancel arbitrary lower coefficients, while integer-spin tail isolation fixes the leading quadratic signs.

The theorem excludes the stated finite family above every gap at most \((2-\delta)a\) for fixed positive \(\delta\), at sufficiently large \(a\). It does not extend the separated theorem's growing-seed estimates to coalescence. Varying central rapidity, further coalescing offsets, growing packet count and higher iteration polynomials remain outside its proof. The positive real comparison weights do not form an admissible torus spectrum.

Independent complete-artifact review accepted the proof with a separate operator audit. Final synthesis review specified the centered Gaussians, defined the scaled coordinates and identified the vacuum variance after division by \(a^3\). All 11 input hashes, five batch Markdown files, 231 relative links, seven Python parses and thirteen JSON parses passed. The five-path batch excludes the ongoing third-moment and background-positivity investigations.

## Twelfth continuation: sharp third thermal moment

Commit 477142c records the fixed-seed coalescent batch. The integer-moment investigation produced a sharp lower bound for the third power sum at fixed first and second sums. A separate investigator independently verified the global minimization, countable passage, exact equality list and cap feasibility, then wrote [third-thermal-moment-route.md](third-thermal-moment-route.md). The lead read the entire draft.

The finite constrained Hessian forces a minimizer to have repeated larger entries and at most one smaller entry. A merged-tail limit proves the countable inequality, and a three-coordinate circle excludes infinite equality. The second-moment cap-packing function is monotone, proving that every feasible cap admits the same extremizer. This is a kinematic theorem and uses no conjectural higher-dimensional modular boundary.

The explicit fractional atom with mass \(5/2\) at \(x=2/5\) passes the old fixed-mass cap tests at the stipulated cap \(L=1/2\) and the first three Newton signs, but violates the new joint bound. The note retains the caveat that the tighter actual cap already fails an older test. The exact improvement above Cauchy–Schwarz has sharp small-\(s\) upper scale \(4s^3/27\) and may vanish. At fixed hot height below one half its relative upper envelope has rate \(-\pi/(4y)\) per central charge. No new gap bound follows.

The completed artifact and shared synthesis passed independent review. The reviewer retained an exact rate for \(s\), without claiming a matching lower rate for the improvement. All 11 fixed input hashes, five batch Markdown files, 237 relative links, seven Python parses and thirteen JSON parses passed. This five-path batch excludes the separate background-positivity proof.

## Twelfth continuation: negativity of the improved background seed

Commit 3bb9ded records the third-moment batch. The lead asked the background reviewer to test whether the new completion evades the earlier algebraic collision obstruction. The resulting [background positivity note](background-positivity-route.md) identifies a different low-energy target for the optional first metric \(G_\gamma\), \(\gamma=1+\sqrt2/100\). Two independent derivations enumerate exactly eight spin-zero charges there. Since \(w_1=-K/2\), they suggest coefficient \(-4K\), but the proof does not extract it formally.

Every other original metric has charge energy \(U+\sqrt2V\) with both rational coefficients nonnegative; the target has negative \(\sqrt2\) coefficient. A common denominator of order \(M^3\) and the quadratic-field norm give a uniform polynomial separation on bounded energy windows. Dyadic scalar perturbations give no algebraic nonzero-charge endpoint, and exponentially summable displacement controls the remaining infinite tail against shrinking tests. Below dimension one there are no nontrivial oscillator translates, so the negative state limit is exactly a negative primary limit.

The lead read and independently checked the entire argument, including the inverse-metric formula, target equation, spectator exclusion and the full-distribution limit. The obstruction covers every dyadic parameter choice satisfying the stated exponential transport bound with the optional first metric, but not the unreplaced uniform first metric, another base or compensating modular corrections. Thus the background route still produces exact signed modular functions, while its improved first-seed variant cannot supply a positive spectrum.

Two complete reviewers accepted the proof, and final synthesis review made the open band \(0<\Delta<1\) explicit in the state-primary equality. All 11 fixed input hashes, six batch Markdown files, 241 relative links, seven Python parses and thirteen JSON parses passed. The six-path batch includes the earlier background note's cross-reference and excludes the ongoing coalescent-degree extension.

## Twelfth continuation: growing degree in the coalescent comparison

Commit c84c5ec records the background-positivity batch. The lead identified that the coalescent proof needs only convergence of the normalized moment rows, and asked for a bounded degree extension. The resulting [coalescent degree note](coalescent-degree-route.md) proves the same obstruction for \(N=\max_i(n_i+1)=o(\sqrt a)\), with fixed packet count, central rapidity and scaled offsets. The lead read and checked the complete artifact.

Laguerre root products give the additional amplitude error \(O(N^2/a)\), while the primary-to-vacuum argument ratio contributes \(O(N/\sqrt a)\). Logarithmic derivative factor counts and the exact operator commutator retain the first-ratio and intrinsic-variance estimates uniformly in the growing degrees. Full null subtraction has bounded signed weights; their first-ratio spread stays \(O(a)\). At zero central rapidity the reciprocal mixture adds a term \(O(N^2/a)\), which is retained explicitly.

All normalized rows converge with error \(O(N/\sqrt a+N^2/a)\). The fixed finite reserve atoms then need only a vanishing correction, keeping exact mass and first matching and the strict second deficit. The fixed-parameter integer-spin tail argument still forces the leading quadratic coefficients to be nonnegative. Degree schedules need no regularity, and lower coefficients remain unrestricted. The note does not cover another separation scale or seed degrees of order \(\sqrt a\) or larger.

The complete artifact passed independent review without correction, with a separate logarithmic-derivative and commutator audit. Final synthesis review accepted the error scales and retained the distinction between the fixed-degree proof and this extension. The original note now links to the separately proved extension.

This continuation established exact integer-measure and three-moment constraints, extended the quadratic-packet obstruction to the stated coalescent degree schedules, and built then excluded the specified improved background completion through a full-distribution negative test. These are verified partial results. The universal torus gap bound and an admissible fixed-margin counterexample remain unproved. The next substantive targets are the actual odd-only modular moment problem at linear derivative order, joint spin and multiplicity constraints beyond the tested thermal cuts, and positivity or a new obstruction for the unreplaced background family. Any further packet extension needs new control beyond the proved degree and offset regime.

The final complete artifact check passed all 11 fixed input hashes, 72 research Markdown files, 480 relative links, seven Python syntax checks and thirteen JSON parses. The final six-path batch includes the new degree note, its shared synthesis and the earlier comparison note's cross-reference. All six continuation batches used explicit unit path lists and excluded concurrent drafts. No retained numerical experiment was rerun.

## Thirteenth continuation: uniform background negativity

The preceding goal turn is classified as progress: six reviewed commits, 005034c, 922abcf, 477142c, 3bb9ded, c84c5ec and d0babee, changed the authoritative research state. The lead reread ENTRY.md in full and inspected the clean worktree at d0babee before continuing. The research objective remains a full-class proof or an admissible fixed-margin counterexample; the recorded partial results do not complete it.

The lead assigned independent investigations of the actual odd-only linear-order crossing problem, macroscopic spin-sector integrality, and the unreplaced background completion, while investigating the spin-graded exterior hierarchy and low-level overlap needed in a row correction. New artifacts have separate owners and shared synthesis remains with the lead.

For the uniform background family, the lead suggested the first-metric momentum energy \(x=1/2+\sqrt2/8\). The [uniform background note](uniform-background-route.md) derives an elementary all-index classification showing that exactly eight first-metric charges have that energy. Parity, an exact winding inversion and a divisibility condition exclude every other index. This replaced a bounded search as evidence; no numerical exhaustion is needed in the proof.

The quadratic-field denominator bound, transcendence of scaled nonzero-charge endpoints, and exponential transport then give the full primary shrinking-test limit \(-4K\). Two complete independent reviews accepted the classification and distributional proof. The lead read and checked the entire artifact. Both explicitly proposed first-metric variants are now excluded, while other metrics, nonscalar perturbations and compensating terms remain possible.

Independent synthesis review corrected the earlier positivity status: the general admissibility criterion is conditional, while both specified background constructions are now proved nonpositive. All 11 fixed input hashes, seven batch Markdown files, 253 relative links, seven Python parses and thirteen JSON parses passed. This seven-path batch excludes the concurrent analytic, spin and graded-integer notes.

## Thirteenth continuation: individual spin and joint integer hierarchy

Commit b2007e7 records the uniform background obstruction. The [individual spin investigation](spin-sector-integer-route.md) extends the earlier central local law to each integer spin proportional to central charge in a fixed compact part of the gap-dependent rapidity wedge with \(t_Lt_R<3/4\). An exact contour shift and a bound over the full angular period justify the saddle formula, including the vacuum null factor. Neighboring temperatures give conditional concentration and a count at that exact spin. The resulting dimension ratio is above \(7/36\), so it does not reach the conjectured boundary.

The lead's [spin-graded hierarchy](graded-integer-route.md) proves an exact joint integrality criterion. Dimension aggregation first supplies discrete integer marginal masses; an irrational phase separates the remaining spins, whose masses become integer residues. An explicit fractional example passes the entire dimension hierarchy and fails a spin coefficient at order three. For actual modular hot angular data, however, an absolute coefficient majorant makes every fixed-modulus projection positive through each subexponential degree prefix. This separates the exact infinite criterion from the information retained by a coarse angular projection.

Both notes passed complete independent review, with separate algebra and fixed-modulus checks. The lead read both complete derivations and checked the contour domain, phase multiplication and cap normalization. The individual-spin mass bound extends automatic Newton positivity and the small upper envelopes for the known moment corrections to the stated macroscopic spin range. These are limitations of specified tests, not an exclusion of all uses of integrality. Individual total-spin coefficients, growing moduli, other temperature domains and further coupled constraints remain possible.

Final synthesis review and an independent graded subreview accepted the batch after the example explicitly set its cap at its common dimension and the entire-extension bound was included. All 11 fixed input hashes, six batch Markdown files, 262 relative links, seven Python parses and thirteen JSON parses passed. The six-path commit includes only the shared synthesis and these two notes, excluding the frozen linear-odd and row-overlap drafts. No retained numerical experiment was rerun.

## Thirteenth continuation: actual odd radial constraint

Commit 21d0467 records the spin-and-integer batch. The [odd radial investigation](linear-odd-crossing-route.md) now proves two restrictions inside the actual crossing span. The first permits arbitrary first-row subtraction but nonnegative higher monic odd-Laguerre coefficients. Full null subtraction and two complementary Laguerre estimates show negative action at the physical scalar label \(\Delta=2a\) whenever vacuum action is positive, uniformly at every finite degree for \(4\pi a\geq10000\).

The second restriction needs no coefficient signs. For \(a>2\), a polynomial with only a negative-to-positive sign transition on the positive axis has negative vacuum action. The exact Bessel integral and Laguerre orthogonality prove the sign without imposing any even moment on a competing spectrum. Thus a radial certificate approaching C needs both mixed higher coefficients and at least two positive-axis sign changes. The result does not exclude those signed profiles or resolve the full mixed jet at linear order.

The entire note passed independent mathematical review with separate algebra checks. The lead read the proof, checked its physical scalar test, and verified the sole external uniform inequality directly against DLMF. No numerical computation or growing-order extrapolation is used. The remaining row-overlap proof is reserved for a separate commit.

Synthesis review accepted the proof summary and required the README to retain both the physical-gap restriction and the explicit charge threshold; both are now stated. All 11 fixed input hashes, five batch Markdown files, 260 relative links, seven Python parses and thirteen JSON parses passed. The five-path batch excludes the separate row-overlap note and changes no retained executable or numerical output.

## Thirteenth continuation: mixed row overlap and handoff

Commit a6332de records the actual odd radial batch. The [mixed row note](row-overlap-route.md) derives the finite identity \([P]_{(1,1)}=H-K^2\) from level-one row cancellation and exact primary subtraction. The bilateral unit-root seed forces four mixed charges with coefficient \(-K/2\), so other terms must supply \(K^2+2K\) at that charge for a gap greater than two. Splitting the axes alone still leaves the deficit \(-K^2\).

This calculation is not promoted to a formal coefficient of every infinite completion. The note states sufficient finite-head tail-vanishing and shrinking-test hypotheses and proves the resulting full primary test limit. Both independent artifact and distribution reviews accepted them. The lead read the complete artifact and verified that the finite-head implication also retains the required corner counts. Signed overlap can preserve both chiral rows and increase the mixed count, so the result guides compensating constructions without excluding all of them.

This continuation made progress through the uniform background exclusion, the individual-spin law and joint integer hierarchy, the actual odd radial restrictions and the mixed row requirement. The first three batches are b2007e7, 21d0467 and a6332de; the final overlap batch has five explicitly named paths. Both specified background completions are nonpositive. The infinite joint integer criterion and all-degree restricted radial obstruction are exact, but neither produces a contradiction in the full torus class.

Conjecture C remains unresolved. The next analytic targets are signed higher odd radial or mixed profiles satisfying the new necessary conditions, with controlled full-domain positivity at a positive linear derivative scale. Integer targets retain individual total-spin coefficients, moduli growing with central charge, temperatures outside the controlled spin domain and joint constraints with sufficient absolute precision. Construction targets require different metrics or modular corrections that meet the mixed-charge requirement while controlling the full primary distribution and an asymptotically growing gap. No claim of an admissible counterexample is made, and no unresolved independent route is treated as exhausted.

Synthesis review accepted the identities and required explicit uniqueness of the bilateral unit-charge seed and nonnegative smooth compactly supported shrinking tests along one common sequence. Those hypotheses are now present in the canonical summary. The final complete artifact check passed all 11 fixed input hashes, 77 research Markdown files, 518 relative links, seven Python syntax checks and thirteen JSON parses. All four continuation batches use explicit unit path lists and preserve concurrent work. No retained executable, numerical output, fixed input or instruction changed, and no old optimizer was rerun.

## Fourteenth continuation: growing spin modulus

The preceding goal turn is classified as progress: commits b2007e7, 21d0467, a6332de and 10cb40d changed the authoritative research state through reviewed proofs. The lead reread ENTRY.md in full and inspected the clean worktree at 10cb40d. The active objective remains a full-class proof of C or an admissible fixed-margin counterexample.

The lead assigned independent investigations of individual total-spin exterior coefficients, general signed radial resummations and an actual Narain correction realizing mixed-charge compensation. Each investigator owns a separate new artifact; shared synthesis remains with the lead. In parallel, the lead derived [growing-modulus control](growing-modulus-route.md) from the central local spin law and the exact graded hierarchy.

Central spin mass gives a direct lower bound on \(1-|\phi(x)|^2\), removing the fixed prefactor from the old global angular Gaussian bound. Its arbitrary powers then control sums modulo an integer that grows with central charge and exterior degree. In the permutation expansion, terms with many fixed points retain the same \(1/m\) residue scale; terms with few fixed points have a large cycle defect. A separately checked sharper tail estimate removes the earlier factor \(m\) in the exterior remainder.

The resulting automatic-positive band has \(m\leq\eta\sqrt{ak}\) and \(k^2L/M\to0\), including compatible exponential schedules. This narrows the range in which growing spin moduli can yield a new obstruction. It does not claim that the earlier degrees at that same modulus pass, and it does not replace the full integer or modular conditions by a finite test. Independent complete and cycle-algebra reviews accepted the proof with no required correction; their suggested explicit two-sided remainder is included.

Synthesis review accepted the estimates and required the equipartition sentence to retain the degree-band limit as well as the mixing limit; that qualifier is explicit. All 11 fixed input hashes, five batch Markdown files, 267 relative links, seven Python syntax checks and thirteen JSON parses passed. This five-path batch excludes the concurrent individual-spin, compensation and radial artifacts and changes no retained executable or numerical output.

## Fourteenth continuation: individual total-spin coefficient

Commit 38ec1e6 records the growing-modulus batch. The independent [individual graded-spin investigation](graded-spin-saddle-route.md) proves a positive asymptotic for the Fourier coefficient at each total spin whose exact mean saddle remains in the controlled tilted domain. It retains the exact tilted primary mass, mean and variance, so its local convolution estimate is uniform at every integer degree. Holomorphic control of the modular remainder is established before taking derivatives.

A cycle expansion then transfers the local convolution to the exterior coefficient whenever the squared degree times the normalized tilted atom cap is small. Terms with many fixed points retain the same angular width; a large defect controls the rest. The lead supplied a safe long-cycle estimate, and the independent cycle reviewer sharpened it to \(\sqrt{k}T_k\leq C\delta_b\), including small degrees. The sharper bound is also retained in the separately committed growing-modulus theorem.

Full analytic and cycle-artifact reviews accepted the completed note. The lead read its entire proof and checked the variance normalization, exact saddle shift, complex convergence and cap rate. This result closes the individual-total-spin loophole in its stated domain, including an exponential degree range, for these coefficient-sign tests. It leaves average spins outside that domain and other coupled constraints unexamined; it does not establish the full conjecture.

Independent synthesis review accepted the raw coefficient normalization, exact mean tilt, compact domain, degree-one case and exponential rate per \(a\), without correction. All 11 fixed input hashes, five batch Markdown files, 271 relative links, seven Python syntax checks and thirteen JSON parses passed. This five-path batch excludes the concurrent compensation and signed-resummation notes and changes no retained executable or numerical output.

## Fourteenth continuation: an actual compensating row correction

Commit b8d51ac records the individual-total-spin batch. The [row-compensation investigation](row-compensation-route.md) realizes the formal overlap variation with four explicit algebraic Narain theories. Two commuting boosts preserve one chiral line at a time, producing a finite integer inclusion-exclusion correction with both complete chiral rows zero and \(+4\) primary multiplicity at \((1,1)\). A global norm comparison reduces the entire band through dimension \(11/20\) to a short exact charge list. Its two negative coefficients show the lower-energy cost of this ingredient.

The lead read the complete construction and proposed applying it to the unreplaced uniform background completion at \(x_*=25\sqrt2/97\). Vanishing rational energy coefficient forces any nonzero first-block winding or momentum to have irrational coefficient at least one half, so no original endpoint reaches this target. The reviewer corrected the base arithmetic from quarters to sixteenths because its background is half-integral; the target still fails that condition.

The common denominator and field norm preserve the order-\(M^{-6}\) separation, and the paired dyadic transport gives zero background primary test limit at the target. The explicit correction then gives \(-4t\) for every positive multiplier \(t\). Two independent complete checks accepted the added application. This proves failure of the specified combined construction, not just negativity of its correction viewed alone, and requires no original \((1,1)\) atom assumption.

For even \(K\), the integer multiplier \(K(K+2)/4\) cancels a deficit \(-K^2-2K\) whenever present, but the combined background construction still has the negative limit \(-K(K+2)\) at the new target. Other seed families and further coincident corrections remain possible. The earlier overlap note now links to this actual realization and its precise limitation.

Synthesis review accepted the construction and combined obstruction, with the strict winding estimate explicitly restricted to the first block; spectators are treated separately. All 11 fixed input hashes, six batch Markdown files, 279 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path batch includes the earlier overlap note's cross-reference, excludes the signed-resummation artifact and changes no retained executable or numerical output.

## Fourteenth continuation: signed radial certificate and handoff

Commit 2ba6cc2 records the explicit compensation batch. The [signed radial investigation](signed-radial-resummation-route.md) constructs an actual Fourier-odd Gaussian-polynomial functional with a positive full vacuum and sign on the entire primary ray. A cubic chosen from a positive Bessel measure and a squeeze \(s=1+2\log A/A\) yields \(2a-\sqrt{a/\pi}+\pi^{-1}\log(4\pi a)+O(1)\). The coefficient \(1/6\) is weaker than the verified published baseline; the new evidence is a concrete signed construction with all convergence and sign checks supplied.

The lead read the full artifact and checked the transform, cumulants, root choice, exact null subtraction and the growing-degree coefficient estimate. Complete independent review corrected a remainder in the positive expectation to \(O(\sqrt A)\); its leading vacuum comparison remains sixteen minus eight. The lead checked the two used special-function identities directly against DLMF, and the note now defines the full thermal function explicitly.

A positive lower root bound gives every coefficient of the inverse-transformed higher odd polynomial a definite sign for degree \(o(\sqrt A)\), with a small positive square-root range also allowed. That controls the primary tail but leaves the growing-degree vacuum comparison and root estimates open. The note separately proves restrictions for fixed squeeze and sublinear degree, and for coalescing squeeze and fixed degree. These do not exclude a joint moving-squeeze and growing-degree construction.

This continuation has made progress through growing-modulus mixing, individual total-spin exterior coefficients, an actual modular row compensation and its combined-construction obstruction, and a valid signed resummed certificate. The first three commits are 38ec1e6, b8d51ac and 2ba6cc2; the final signed-radial batch has five explicit paths. None provides a proof of C or an admissible fixed-margin counterexample, so the full goal remains active.

The next analytic target is uniform vacuum control for a growing signed polynomial while its squeeze approaches one, or a different signed mixed construction with global positivity. The new coefficient criterion supplies one part of such a proof, not the missing remainder. Integer routes must leave the controlled tilted region or collision degree range, use finer combinations than the tested signs, or obtain sufficiently precise coupled data. Construction routes need different low-energy spectra or further modular terms that compensate the new target while preserving the full rows, positivity and a gap growing with central charge. These directions remain unresolved; the four reviewed batches do not substitute for the complete torus problem.

Independent synthesis review accepted the actual functional normalization, moving squeeze, explicit gap constant, higher-root condition and distinct family restrictions without correction. The final complete artifact check passed all 11 fixed input hashes, 81 research Markdown files, 544 relative links, seven Python syntax checks and thirteen JSON parses. The DLMF identities were checked in version 1.2.7, released 15 June 2026. All four batches use explicit unit path lists and preserve concurrent work. No retained executable, saved numerical output, fixed input or instruction changed; no numerical optimizer was rerun.


## Fifteenth continuation: a linear root floor

The preceding goal turn is classified as progress: commits 38ec1e6, b8d51ac, 2ba6cc2 and 189cc4e recorded four independently reviewed advances. The lead reread ENTRY.md in full and inspected the clean worktree at 189cc4e. The full-class proof or admissible fixed-margin counterexample objective remains active.

Independent investigators are developing a growing-degree signed radial certificate, dense exterior coefficients using an exact fugacity saddle, and convergent towers of modular row compensators. They own separate work notes, while shared synthesis remains with the lead. In parallel, the lead derived the [linear root-floor theorem](root-floor-transform-route.md), replacing the previous quadratic-in-degree sufficient coefficient condition by the sharp uniform threshold \(2sd\).

A negative-parameter Laguerre generating function has a nonnegative formal exponent once the common root divided by \(2s\) exceeds the degree. A positive subset expansion then treats unequal roots and yields an explicit coefficientwise product lower bound. The next-to-top coefficient proves sharpness of the uniform minimum-root guarantee. The primary sign now holds throughout a positive linear degree range when every root exceeds a fixed positive multiple of \(A\) and \(s\) is bounded; the argument does not claim vacuum positivity at negative arguments.

Independent complete proof review and a separate algebra review accepted the derivation and its full-ray application without mathematical correction. The optional generalized-binomial convention is included. The previous resummation note now links to the sharper result. This natural batch names six unit paths and excludes concurrent route drafts; no retained executable, numerical output, fixed input or instruction is changed.

Synthesis review clarified the source of the older family restrictions and the root floor proportional to A required for linear degree. All 11 fixed input hashes, six batch Markdown files, 286 relative links, seven Python syntax checks and thirteen JSON parses passed. The six-path batch preserves the concurrently written dense exterior, growing radial and compensation tower notes.


## Fifteenth continuation: dense exterior coefficient

Commit 8c7bda7 records the linear root-floor batch. The [dense exterior investigation](dense-exterior-route.md) replaces the earlier comparison with ordinary convolution by an exact count and spin fugacity saddle. Its positive asymptotic retains the actual logarithmic generating function, occupation mean and Hessian. The count circle remains inside the logarithmic singularity radius even for real noninteger multiplicities.

An integer shear centers the angular variable without changing its torus. The reviewed canonical moments and exact angular suppression give a uniform saddle estimate for \(k\geq a\). The count saddle has \(rL_b\leq k\delta_b/(1-k\delta_b)\), so any fixed \(k\delta_b\leq\vartheta<1/2\) is sufficient. The individual-spin saddle is available under a cap bound throughout a compact neighborhood, not just at one tilt. Folded positivity retains the scale \(m\leq\zeta\sqrt{ak}\), with a new exact dense prefactor for equipartition.

Complete independent and algebra reviews accepted the written proof. The lead read the entire artifact and checked analytic extraction for fractional weights, the shear, global angular localization, the two saddle normalizations and the degree ranges. The sufficient exponential degree rate doubles, narrowing the remaining usefulness of these integer signs. The cap restriction is a limitation of this proof; neither it nor the nonmodular one-atom example locates a transition for the torus class. The five-path batch excludes concurrent growing radial and compensation tower work.


Synthesis review restored the count-saddle existence hypothesis \(k\delta_b<1\), and made the uncovered low-degree warning apply to moduli growing faster than \(\sqrt a\). All 11 fixed input hashes, five batch Markdown files, 291 relative links, seven Python syntax checks and thirteen JSON parses passed. This batch changes no retained executable, numerical output, fixed input or instruction.


## Fifteenth continuation: signed compensation tower

Commit aec1e06 records the dense exterior batch. The [compensation-tower investigation](compensation-tower-route.md) constructs the full modular sum of the four-seed correction at varying rational small boosts. Separate evenness in the two boosts gives fourth-order cancellation in boost angle, hence a bound by \(u^2\) for \(u=\sinh^2\alpha\). Absolute weighted second-moment summability proves normal and distributional convergence. A separate charge-orbit estimate controls the vacuum strips and justifies both exact zero chiral rows.

A compact scalar band isolates a second-difference kernel with zero mass and first moment. Its injectivity excludes every nontrivial separately positive signed tower. More strongly, targetwise arithmetic separation for the unreplaced background forces any proposed positive repair to have nonnegative kernel away from the accumulation point. Presumed combined positivity and the background transport supply a locally integrable primitive across that point; its monotonicity and zero integral force the whole kernel to vanish. This excludes the stated tower as a repair even with arbitrary signed weights and dense or colliding endpoints.

The dyadic example explicitly leaves a delta derivative after all intermediate endpoint cancellations. Moving radius is outside the theorem; abstract positive telescoping there is accompanied by circle winding energies approaching zero, so this does not establish an admissible construction. Two complete independent reviewers and separate strip and primitive checks accepted the final note. The lead read the full derivation and made the actual low-energy exclusion of multiple irrational-direction charges explicit. The six-path batch includes the finite correction's cross-reference and excludes the concurrent growing radial certificate.

Synthesis review retained the unproved status of varying-radius sums, explicitly defined nontrivial parameter aggregation, and specified the spin-zero primitive. All 11 fixed input hashes, six batch Markdown files, 297 relative links, seven Python syntax checks and thirteen JSON parses passed. No retained executable, numerical output, fixed input or instruction changed.


## Fifteenth continuation: growing radial certificate and handoff

Commit dd5a497 records the compensation-tower batch. The [growing radial investigation](growing-radial-certificate-route.md) closes the vacuum comparison for an actual signed Gaussian-polynomial functional through a positive linear polynomial-degree range. The root-floor theorem supplies the full primary sign; a positive mixture of six-dimensional noncentral Gaussian squared norms gives uniform bounds on every Gauss node, and a polynomial Stein identity displaces the smallest node to the left by a controlled multiple of \(\sqrt{An}\).

The smallest node defines an exact orthogonal quotient. Its squared norm is the positive cold expectation, bounded below independently by a Gaussian Hermite coefficient and a central-interval Legendre norm. The maximum of those bounds determines an explicit squeeze whose hot vacuum upper bound is half the guaranteed cold norm. This retains the complete null finite difference and proves both signs for every \(A\geq10^6\), \(1\leq n\leq A/1024\). At fixed ratio \(n/A\to10^{-6}\), it yields \(\Delta_1\leq(1/6-1/30000)c\) eventually. The published baseline remains stronger; the progress is a fully controlled growing-degree construction, not a new best gap bound.

The lead read the full proof and checked the mixture normalization, Rayleigh and Stein signs, node and squeeze constants, orthogonal cold identity, hot contribution and physical gap conversion. Complete independent review and separate integrated norm, squeeze and vacuum audits accepted the written artifact without correction. The two older radial notes now point to this completed extension. The lead also verified the Hermite and shifted Legendre normalization rows directly in DLMF Table 18.3.1, version 1.2.7, released 15 June 2026. Degree \(2n+1\) concerns derivatives at \(s,1/s\); the self-dual odd-Laguerre series remains generally infinite.

This continuation has made progress through the sharp linear root floor, dense exterior coefficient control, a signed compensation-tower obstruction and a growing radial certificate. The first three commits are 8c7bda7, aec1e06 and dd5a497; the final analytic batch names seven unit paths. No result proves C or supplies an admissible fixed-margin counterexample, and the full goal remains active.

The next analytic task is to lower the certified smallest-root ratio substantially while maintaining the inverse-transform sign and full vacuum comparison. Stronger estimates using unequal roots, alternative signed radial profiles or genuinely mixed angular functionals remain open. Integer investigations must go beyond the stated finite-fugacity degree range or controlled spin domain, use larger moduli outside their mixing band, or couple information beyond these coefficient signs. Construction work must change the fixed-radius compensator family or add external terms with controlled low-energy cancellation; varying radius alone has no established convergence or positivity theorem. These are distinct unresolved questions, not assertions that every method in those directions is obstructed.

Independent synthesis review accepted the exact growing certificate, normalization, finite range, physical bound and updated handoff without correction. The final complete artifact check passed all 11 fixed input hashes, 85 research Markdown files, 578 relative links, seven Python syntax checks and thirteen JSON parses. All four continuation batches use explicit unit path lists and preserve concurrent work. No retained executable, numerical output, fixed input or instruction changed, and no old optimizer was rerun.


## Sixteenth continuation: a small simple root and its vacuum requirement

The preceding completed goal turn is classified as progress: commits 8c7bda7, aec1e06, dd5a497 and c0034ee changed the reviewed research state. The lead reread ENTRY.md in full and verified a clean worktree at c0034ee. The full objective remains a universal proof of C or an admissible fixed-margin counterexample.

Independent investigations pursue a larger-degree radial edge, extreme-spin behavior beyond the compact tilted domain, and actual varying-radius compensation sums. Each owns a separate work note; shared synthesis remains with the lead. A construction worker was replaced only after the authoritative live registry showed its handle missing and no owned artifact existed. Existing workers reported as pending initialization were retained rather than restarted on an observation delay.

The lead derived the [small-root transform theorem](small-root-transform-route.md). The simple root can stay at \(2s\), while the other \(m\) roots need only exceed \(2s(m+2)\). A formal Laguerre recurrence at the boundary has positive coefficients; root differentiation and a positive subset expansion extend the result. The boundary polynomial has one zero next-to-top coefficient, and the direct coefficient formula proves sharpness. A bounded exact-integer calculation at \(s=1\) through \(m=40\) was a diagnostic, followed by the all-degree proof.

The vacuum imposes a separate condition. Gaussian integration by parts and Jensen bound the reference Rayleigh quotient at smaller degree. At larger degree, the positive Bessel integral gives a logarithmic density bound, and the paired-root floor makes the weighted density increase on a controlled interval. Together they force \(r>s^2(A-8\pi)/32\) for positive full vacuum under the stated root criterion. An explicit generalization to every fixed positive linear paired-root floor yields two necessary scales for \(r/A\to0\), \(s\geq1\): \(\liminf n/(sA)\geq1/8\) and \(\min u_i/n\to0\).

Independent complete-artifact review and a separate algebra review accepted the full derivation. A narrow reviewer independently checked the strictly positive hot null difference. Review identified and corrected an important scope distinction: the lower bound on \(r\) obstructs the threshold furnished by \(Q\leq0\), while the same functional might already have a positive ray starting below \(r\) through cancellation. The note now leaves that possibility explicit, requires real polynomials, and states \(A\to\infty\) and \(r>0\) in the sequence conclusion. It is not a universal radial-functional barrier. The six-path batch includes the earlier root-floor cross-reference and excludes the concurrent route investigations.

Independent synthesis review accepted the six-path batch without correction, with an additional narrow check of both necessary scales even when the squeeze grows. All 11 fixed input hashes, six batch Markdown files, 305 relative links, seven Python syntax checks and thirteen JSON parses passed. No retained executable, numerical output, fixed input or instruction changed.

## Sixteenth continuation: a repeated-root radial edge

Commit a9df9b5 records the small-root theorem and its separate vacuum requirement. The [radial-edge note](radial-edge-route.md) completes the already-running proportional-degree calculation. For the explicit squeeze \(23/20\), degree ratio \(1/25\) and repeated root \(3681A/2500\), the cold Rayleigh quotient tends to \(81A/100\). Uniform Bessel density bounds control both competing saddles, the origin, the repeated root and the unbounded first-moment tail. Exact rational estimates give a strictly positive exponential vacuum margin, retaining the full null subtraction. The resulting entire-ray certificate has gap coefficient \(181/1200\), still weaker than the verified published baseline.

The same analysis proves that positive full vacuum forces \(\liminf R_A/A>5/7\) for the stated fixed positive finite squeeze, root and degree parameters with \(R_A=O(A)\). This restricts the threshold prescribed by the sign of \(Q_A\). It does not exclude earlier positivity of the same functional through cancellation, nor varying parameters or nonrepeated roots. Complete independent review, separate parameter and limitation checks, and the lead's full read accepted the proof.

Owner requested another complete ENTRY.md read, a global assessment and a light agent-health check. The lead reread the entry in full and concluded that continued refinement of these restricted families risks a local optimum: the certificates do not yet improve the applicable literature bound, and the construction and integer consequences do not contradict a full-class counterexample. Existing branches were asked to finish their current proof and review, then stop further family extensions. Two independent reassessments started from the complete target and statement before consulting the accumulated route notes. Their proposed directions will be judged by a concrete full-class derivation or a precise failure of the proposed mechanism, rather than by another list of variants.

## Sixteenth continuation: the dual light branch of radius escape

Commit d819498 records the radial-edge batch. The [varying-radius note](varying-radius-route.md) completes the construction investigation already underway. Exact T-duality exchanges the two light branches of the actual four-theory correction. A uniform quadratic-form estimate identifies every primary below \(\sqrt2/4\), including all light harmonics. The absolute sum \(\sum |w_j|u_j^2/\sqrt{\epsilon_j}\) controls normal modular and distributional convergence uniformly in radius.

For nonnegative escaping weights, failure of that summability condition causes both compact-test and cold thermal divergence. Under summability, a separate support theorem prevents the full light distribution from opening a gap above its infimum energy, including when endpoints collide or accumulate at zero. The note proves that no delta derivative survives at the origin before applying its positive Laplace argument. Thus an infimum of zero is incompatible with repairing any background that has a positive empty interval; the specified uniform completion has the required interval \((0,1/72)\). The arithmetic momentum telescoper realizes its desired positive momentum distribution but fails the summability condition through its winding branch.

Two independent complete-artifact reviews accepted the proof, supplemented by thermal, quadratic-form and support checks. Review made the telescoping parameter explicitly integral, clarified the tied light-branch convention and retained a common central-charge normalization. The lead read the full note and checked the background interval against its source. The necessity and support claims retain nonnegative weights. General signed escape and infinite chiral projections remain unresolved. The investigator froze the note and stopped further extensions as requested in the global reassessment.

## Sixteenth continuation: arbitrarily extreme individual spin

Commit 5577019 records the radius-escape batch. The [extreme-spin note](exterior-transition-route.md) closes the individual-spin contour estimate for \(|J|/a\to\infty\) at fixed \(0<y<1/2\), including arbitrarily small chiral saddle temperatures. The smaller transformed thermal temperature bounds the entire primary sum on each angular branch. Although one branch loses a factor of two in its hot exponent, the hot transformed branch and the region \(|x|>\tau\) retain a strict gap of order \(a/\tau\); the central region has the stated local Gaussian loss. The proof retains the shrinking saddle width and shows that the exterior angular error remains negligible after division by it.

The exact null prefactor removes an otherwise uncontrolled \(\log|J|\) term from the normalized spin-cap mass. Neighboring temperatures then concentrate twist divided by \(a\) at \(1+(4y^2)^{-1}\), while the spin-cap mass has logarithmic rate \(2\pi\sqrt2\) on the scale \(\sqrt{a|J|}\). The forced states have dimensions at least \(|J|\gg c\), so neither their existence nor the tested integer inequalities contradicts the proposed gap. The separate fixed-central-charge dominated-convergence limit gives no uniform substitute at large \(c\).

Complete independent review accepted the uniform contour, shrinking complex neighborhood, cumulant scales, exact-saddle displacement, normalization, twist and fixed-charge variant after the temperature ordering was made strict. The lead read the entire proof and checked the angular exponent loss, local Gaussian normalization and order of limits. No parity, spin cutoff or uniform twist gap is introduced. Further exterior-positivity extensions are paused after the global reassessment.

## Sixteenth continuation: global reassessment and strict integer feasibility

Commit 5278b0a records the extreme-spin batch. The lead reread ENTRY.md completely at Owner's steering and checked the authoritative live registry. The active investigations had new proofs or files, then completed their bounded reviews and froze their notes. Older pending-initialization review placeholders were not used as evidence of acceptance or treated as failures solely because of elapsed time. The shared record remains lead-owned, and every commit names its unit paths explicitly to preserve concurrent work.

Two fresh investigators began independently from the complete target and fixed statement. The global analytic proposal first overlapped the existing Rankin–Selberg remainder program, then tested a Green/Laplacian upper estimate. The direct calculation, independently checked, is

\[
-y^2(\partial_x^2+\partial_y^2)
\left(\sqrt y\,e^{-2\pi Ey+2\pi iJx}\right)
=\left[\frac14+2\pi Ey-4\pi^2y^2(E^2-J^2)\right]
\sqrt y\,e^{-2\pi Ey+2\pi iJx}.
\]

The physical condition controls \((E+a)^2-J^2\), rather than this indefinite factor; shifting the energy introduces drift and potential terms without the required modular transformation. A separate cap test also failed. At any fixed \(\sqrt3/2<y<1\), extend an integrable weight on the fundamental-domain slice by zero on the missing central angular interval. If all its Fourier coefficients are nonnegative, its Fejér sums at zero are nonnegative and tend to zero, since the weight vanishes near zero. Each fixed Fourier coefficient is therefore zero, and Fourier uniqueness makes the weight vanish. Thus separate positive angular tests at each height cannot access this cap. Signed cancellations between heights and modularly coupled tests remain possible; no general obstruction or physical norm upper estimate follows.

The resulting analytic target can be weaker than zero remainder rate: \(\Gamma_{\mathrm{nc}}\leq2\pi\delta\), where \(\delta=\lim(g-a)/c>0\). The existing reviewed lower bound, with its margin approaching \(\delta\), contradicts this for every \(0<\delta<1.0397^2/12\), a range containing every margin permitted by the verified literature bound. This is an unproved sufficient requirement, not a new result on C. The investigator wrote no extra barrier note and stopped the unsupported energy argument.

The global primal proposal initially overlapped the two-variable continuation program. It then tested the high-gap chiral-boundary question in [global-primal-reassessment.md](global-primal-reassessment.md). Raw unequal-temperature masses give a quantitative unit-atom lower bound on both chiral weights below any fixed dimension. A schedule chosen once before all truncation orders, combined with approximate full mixed jets and one coercive thermal pair, is equivalent to exact strict integer torus feasibility. Thermal compactness, integer vague closure and analytic modular reconstruction are prior mechanisms; the new schedule formulation keeps the missing boundary quantifier explicit and does not supply the required uniformity.

The investigator also inserted an arbitrarily near-chiral unit primary into a positive integer high-gap witness at each fixed derivative order. Its exponentially small normalized moment contribution is canceled by the existing invertible anchor map, preserving the whole chosen jet and integer multiplicities. The family violates each prescribed finite boundary evaluation when its twist is small enough. It does not impose the extra thermal anchor or produce an all-order limit at fixed central charge, so it neither proves exact high-gap nonclosure nor supplies a counterexample. Two complete independent reviews and the lead's full read accepted both arguments. The second review made the concluding proof criterion explicitly quantify over every positive margin; excluding a single margin would only yield the corresponding weaker bound.

The allocation has changed. The completed restricted-family results are retained, but further radial tuning, exterior positivity extensions and compensation-tower variants are paused. The canonical handoff was rewritten around the two missing global steps, reducing an accumulated family-by-family list from 1777 to 500 words. Neither reassessment is represented as a breakthrough: the next branch must test a concrete mechanism that constrains the required near-\(c/12\) region under the exact axioms. This continuation adds reviewed partial results and corrects the research allocation; C remains unresolved and the full goal remains active.

Independent synthesis review accepted the final batch after two scope clarifications: the inserted family does not impose the thermal anchor, rather than being proved to fail it in every case; its boundary test fixes an integer cutoff \(L>m\) and finite \(Y>y\). Review also checked the proposed remainder estimate's sufficient range and the narrow cap/Laplacian failures. The complete artifact check passed all 11 fixed input hashes, 90 Markdown files, 623 relative links, seven Python syntax checks and thirteen JSON parses. The first four commits are a9df9b5, d819498, 5577019 and 5278b0a; the final global-reassessment batch names five unit paths. No retained executable, numerical output, fixed input or instruction changed.

## Seventeenth continuation: ordinary positive weights on the fundamental domain

The previous goal turn is classified as progress: five reviewed batches changed authoritative state, ending at 6555027. The lead read ENTRY.md and the fixed statement in full and verified a clean worktree. The objective remains the complete-class proof or an admissible fixed-margin counterexample. The paused radial, compensation and exterior families were not restarted.

Two independent bounded investigations tested global mechanisms. One sought a modular covariant repair of the energy cone. The other examined whether the asymmetric-temperature boundary row can exclude high-gap closed-cone limits. The latter found no passage from a lower bound on total dimension to the needed lower bound on the finite chiral weight: the opposite weight tends to infinity in that limit. It produced no first-dimension inequality and stopped without another heavy-spin artifact. A bounded literature search supplied no new theorem used in this batch; the fixed source record is unchanged.

The covariant calculation gives an exact identity, but no norm upper estimate. Let \(u=\log(\sqrt y|\eta|^2)\), \(B=e^{(c-1)u}\), and \(\mathcal D=-y^2(\partial_x^2+\partial_y^2)\). Since \(\mathcal Du=1/2\),

\[
L_c=B^{-1}(\mathcal D-c/2)B
=\mathcal D-2(c-1)y^2\nabla u\cdot\nabla
-\frac12-(c-1)^2y^2|\nabla u|^2.
\]

For the actual cutoff remainder \(R=F-P\), define \(Q_c=-L_cF\). The exact integrated identity is

\[
\|\nabla_{\mathrm{hyp}}(BR)\|_2^2-\frac c2\|BR\|_2^2
=-\operatorname{Re}\int_{\mathcal F}B^2\overline R
(Q_c+L_cP)\,d\mu_{\mathrm{hyp}}.
\]

The transformed remainder decays sufficiently at the cusp for the boundary term to vanish. The source does not acquire a sign after summing complete positive descendant blocks. At \(\tau=i\), one nonvacuum Virasoro block contributes to \(Q_c\) its positive value times

\[
16\pi^2\left(h-\frac{c-1}{24}-\frac1{8\pi}\right)
\left(\bar h-\frac{c-1}{24}-\frac1{8\pi}\right).
\]

Allowed weights \((h,\bar h)=(J+t,t)\), with sufficiently large integer \(J\) and small positive \(t\), make this negative at arbitrarily large total dimension. This tests the physical cone, not a fully modular spectrum. Moreover, \(\mathcal D-c/2\) is not coercive on the noncuspidal continuous spectrum: high-cusp packets with frequency \(r^2=c/2-1/4\) supply the usual long-cutoff approximate eigenfunctions. Multiplication by \(B\) does not preserve the noncuspidal decomposition. The investigator and an independent audit checked the operator, complete-block source, integration by parts and missing coercivity; the lead verified the source at \(i\). The actual overlap with \(\overline R\) remains uncontrolled, so the proposed upper estimate on \(\Gamma_{\mathrm{nc}}\) has not been obtained. No separate route note was added for this failed repair.

The lead then derived the [fundamental-domain support theorem](cap-positive-functional.md). Unlike the previous cap test, it permits signed cancellation between heights and weights at all higher heights. For every large integer energy, the physical spin cone contains a growing band with the positive binomial coefficients of \(\cos^{2n}(\pi x)\). Geometry bounds this probe by \(e^{-2\pi n}\) on the whole fundamental domain. Positivity of all band actions isolates each fixed Fourier mode with only a square-root loss. The resulting moment bound forces its finite complex height measure to be supported at \(y\geq1\), by analytic continuation of its Cauchy transform and the Poisson approximate identity. Countable Fourier uniqueness gives vanishing of the weight throughout the lower cap.

The theorem applies to ordinary measurable weights with one absolute damped moment, unbounded height support, arbitrary finite gap threshold and central-charge dependence. A Hermitian projection handles real functionals without imposing parity on the spectrum. Smooth weights supported just above one show the height is sharp. Real analytic weights vanish on the whole connected interior by the identity theorem. Complete independent review accepted the derivation, including the complex-measure support step, finite initial moments and unbounded-height reduction; the sharpness example was made explicitly smooth and compactly supported. This eliminates a proposed ordinary linear use of physical positivity on the cap, not transformed or distributional crossing functionals or quadratic overlaps. It supplies no proof of C or physical remainder upper estimate.

Final independent synthesis review accepted the five-path batch without correction, including the real analytic corollary, both heading anchors and the distinction between ordinary primary positivity and general crossing. The covariant investigator separately confirmed the exact formulas retained in this log. All 11 fixed input hashes, 91 Markdown files, 629 relative links, seven Python syntax checks and thirteen JSON parses passed the complete artifact check. The commit names only the shared record and the new support theorem. No retained executable, numerical output, fixed input or instruction changed; the complete Conjecture C goal remains active.

## Eighteenth continuation: actual quadratic overlap

The previous goal turn is progress: commit fe66325 added a reviewed support theorem and preserved the failed covariant test with its exact limitation. The lead reread ENTRY.md in full and checked the clean authoritative worktree. Two fresh bounded investigators tested the actual quadratic remainder and the possible rigidity of signed integer cusp differences. Neither restarted the paused radial, compensation or exterior families.

The quadratic investigation uses the existing cutoff completion without changing its source. Put \(a=(c-1)/12\), \(y_0=\sqrt3/2\), \(V=\sqrt y e^{2\pi ay}|1-q|^2\), \(F=\sqrt y|\eta|^2Z\), and \(P=P_{c,\eta}\). At fixed \(0<\eta<y_0\), the identity image on the standard fundamental domain \(\mathcal F\) is exactly \(V\). Hence

\[
N=F-V,\qquad W=P-V\geq0,\qquad R=N-W.
\]

Here \(N\) and \(W\) are restricted to \(\mathcal F\) and treated as measurable quotient functions; their unfurled formulas need not be modular. They belong to \(L^2\) when \(g>a\). In particular, \(W\) vanishes above \(2/\eta\). Every nonidentity image has height at most one on \(\mathcal F\), and the number of contributing images is uniformly finite on this fixed compact region. Thus \(\|W\|_2\leq C_\eta e^{2\pi a}\).

For \(1<Y<1/\eta\), the previously proved [denominator-one saddle](angular-integral-route.md#a-quantitative-requirement-on-modular-completion) gives, uniformly on compact intervals,

\[
W_0(Y)\sim
\frac{Y(1-e^{-2\pi/Y})^2}{\sqrt{2a}}e^{2\pi a/Y}.
\]

At \(Y>1\), horizontal averaging on the fundamental domain annihilates the Maass cusp subspace and is a contraction in the cusp \(L^2\) norm. On every interval \(1<Y_1<Y_2<1/\eta\), this bounds \(\|\Pi_{\mathrm{nc}}W\|_2\) below with rate at least \(\pi/(6Y_2)\). First let \(c\to\infty\), then take \(Y_2\downarrow1\). Together with projection contractivity this proves

\[
\lim_{c\to\infty}\frac1c\log\|W\|_2
=\lim_{c\to\infty}\frac1c\log\|\Pi_{\mathrm{nc}}W\|_2
=\frac\pi6.
\]

With \(n=\Pi_{\mathrm{nc}}N\), \(w=\Pi_{\mathrm{nc}}W\), the exact norm identity is

\[
\|\Pi_{\mathrm{nc}}R\|_2^2
=\|n\|_2^2+\|w\|_2^2
-2\operatorname{Re}\langle n,w\rangle.
\]

The lead quantified the matching that the proposed upper estimate would need. For a sequence with \(\delta=\lim(g-a)/c\in(0,1/12)\), suppose \(\Gamma_{\mathrm{nc}}\leq T:=2\pi\delta\). Fix \(\eta<\min(y_0,12\delta)\). The existing cutoff comparison gives \(r_\eta\leq\max(r_{\eta'},\pi\eta/6)\) for \(0<\eta'<\eta\), where \(r_\eta\) is the fixed-cutoff projected rate. Taking \(\eta'\downarrow0\) implies \(r_\eta\leq T\). Consequently, with \(k=\pi/6-T>0\),

\[
e_c:=\frac{\|n-w\|_2}{\|w\|_2}\leq e^{-kc+o(c)},
\qquad
\left|\frac{\|n\|_2}{\|w\|_2}-1\right|\leq e_c.
\]

Eventually \(n\ne0\). The exact identity

\[
2\|n\|_2\|w\|_2
\left(1-\frac{\operatorname{Re}\langle n,w\rangle}
{\|n\|_2\|w\|_2}\right)
=\|n-w\|_2^2-(\|n\|_2-\|w\|_2)^2
\]

then gives a normalized real overlap deficit between zero and \(e_c^2/[2(1-e_c)]\), hence at most \(e^{-2kc+o(c)}\). The quadratic investigator independently checked both exponential powers and the order of the cutoff limit. These are necessary conditional consequences of the proposed bound, not evidence establishing it.

Two direct positivity shortcuts fail to control the mixed term. For the full product, define the raw masses \(M_J(y)=\sum_{J_\alpha=J}d_\alpha e^{-2\pi y\Delta_\alpha}\) and \(r=e^{-2\pi y}\). Exact full-period averaging gives

\[
(|F|^2)_0
=y e^{4\pi ay}\left[
1+4r^2+r^4+2(1+r^2)M_0
-2r(M_1+M_{-1})+\sum_J M_J^2
\right].
\]

The vacuum-primary terms have shifted energies \(\Delta-2a\), \(\Delta+2-2a\), and \(\Delta+1-2a\). A gap above \(a\) does not make all of them decay when \(g<2a\), so a vacuum-only subtraction does not justify an ordinary Rankin–Selberg integral of this product. No parity is assumed; equal-spin cross terms, not only equal-state terms, remain in the square.

For the actual remainder in the full-period cusp \(y>1\), write \(A_J=e^{2\pi ay}M_J\) and let \(W_J\) be the angular coefficients of the real even completion difference. Then

\[
(|R|^2)_0
=y\sum_JA_J^2-2\sqrt y\sum_JA_JW_J+\sum_JW_J^2.
\]

The middle term has no established favorable bound. On the lower cap, with \(b(y)=\sqrt{1-y^2}\), the Gram entries of the allowed angular interval are

\[
K_0=1-2b,\qquad
K_j=-\frac{\sin(2\pi jb)}{\pi j}\quad(j\ne0).
\]

The matrix is positive semidefinite but its entries have both signs. Finally, ordinary Cauchy–Schwarz gives \(\sum_JA_J(y)^2\leq T(s)T(2y-s)\), where \(T(t)=\sum_JA_J(t)\) and \(0<s<2y\). Taking \(s=1\) and using the uniform thermal mass bound controls a separate square but leaves the mixed overlap untouched. The complete product, cap Gram and norm-rate calculations received independent review; no new upper bound resulted. The investigator froze the test without a separate artifact.

## Eighteenth continuation: signed integer cusp ambiguity

The second investigator's [complete note](integer-cusp-rigidity-test.md) audits a proposed use of integer rigidity on the signed modular remainder. The lead inspected the relevant sections of [Kaidi–Perlmutter, arXiv:2008.02190v3, 23 October 2020](https://arxiv.org/html/2008.02190v3), particularly Theorem 5.1 and §5.3.2, and read the new note in full. The positive-coefficient nonexistence argument cannot be applied to signed differences. Separate finite-dimensional holomorphic theorems do not supply their hypotheses for the complete torus class.

The published seed \(C=Z_D-Z_A\) from \(\widehat{su(2)}_4\) has no vacuum term and starts with \(-4(q\bar q)^{1/24}\), followed by \(9(q\bar q)^{1/4}\). Its powers remain exactly modular and have signed integer coefficients. Multiplication by \(|\eta|^2\) and reinterpretation at any target \(c>2n\) gives the exact primary bounds

\[
h,\bar h\geq\frac{c-2n}{24}>0,\qquad
\Delta_{\min}(C^n;c)=\frac{c+n}{12}.
\]

Local finiteness, integer spin and absolute thermal convergence hold before and after the target-charge shift. The leading scalar coefficient is \((-4)^n\). For even \(n\), the next scalar coefficient \(9n(-4)^{n-1}\) is negative and cannot be canceled by descendants, eta factors or the off-diagonal terms, whose total exponent increments are larger. Thus even pointwise nonnegative powers still fail coefficient positivity.

Taking \(c_n=2n+1\) makes the support ratio tend to \(1/8\), with every vacuum and chiral row unchanged. The note explicitly corrects the scope of polar cancellation: total-energy polar rows \(\Delta\leq a\) are unchanged, but the pair \(((c-2n)/24,(c+22n)/24)\) with coefficient \(5^n\) is separately polar in its left weight. Excluding it would impose a twist condition absent from the task.

For \(H_n=\sqrt y|\eta|^2C^n\), a nonzero angular constant term proves \(\Pi_{\mathrm{nc}}H_n\ne0\). On even \(n\), pointwise positivity gives a positive mean. A fixed patch on which \(|C|\geq r>0\) bounds \(\|\Pi_{\mathrm{nc}}H_n\|_2\geq Kr^n\), with \(K>0\) independent of \(n\). Multiplication by the integer \(\lceil e^{c_n^2}\rceil\) makes the projected logarithmic rate per \(c_n\) diverge. This construction preserves all its signed support conditions, but says nothing about the permissible amplitude atop an actual positive spectrum. Each negative coefficient requires a sufficient positive coefficient at the exact same weight pair in that spectrum.

Independent complete-note review checked the exact modular matrices, all exponent shifts, both negative coefficients, separately polar row, local finiteness, convergence, constant projection and amplification. A final review of the every-\(n\) noncuspidal test retained a nonzero nonnegative test function in the incomplete-Eisenstein pairing. The lead also checked the support shift, sign increments and fixed-patch bound. The note audits why a continuous or chiral reference does not silently supply a discrete high-gap difference with the exact vacuum removed.

The result excludes a rate or vanishing theorem based only on signed modularity, integrality and high support. It provides no eligible vacuum reference, positive pair or counterexample. The two investigations isolate complementary missing estimates: coefficientwise positivity must constrain the exact signed overlap, while the proposed norm proof needs exponential matching of the actual projected spectrum and completion. The new power family is frozen after this test; no further amplitude or family tuning is planned. C remains unresolved.

Final independent synthesis review accepted the full cusp note and shared record, including the source hypotheses, exact quadratic identities, projected completion rate, cutoff implication and two conditional matching exponents. Review clarified that support is preserved by nonzero integer multiples. The complete artifact check passed all 11 fixed input hashes, 92 Markdown files, 645 relative links, seven Python syntax checks and thirteen JSON parses; new internal anchors were checked against their headings. The five-path commit preserves concurrent work and changes no retained executable, numerical output, fixed input or instruction. The full Conjecture C goal remains active.

## Nineteenth continuation: vacuum subtraction and the hot scalar endpoint

The previous goal turn is progress: commit 3808505 added a reviewed signed integer cusp construction and quantified the actual quadratic overlap requirement. The lead read ENTRY.md in full and verified a clean authoritative worktree. Initial independent investigator turns terminated with explicit model-capacity errors before producing results; no mathematical failure was inferred from those errors. Subsequent bounded proof and application reviews ran successfully. The exact chiral-transform investigation did not run and remains untested in this continuation.

The lead tested whether a finite-part vacuum action can rescue exact scalar elimination at large \(c\). The existing [theta construction](theta-functional-route.md) gives a well-defined annihilator of every ordinary modular \(L^2\) remainder, but its vacuum integral diverges. The [measurable converse](integrable-scalar-route.md) previously proved vanishing from a critical large-height weighted moment. Its direct physical application used cold vacuum integrability, leaving weights with only weaker cold exponential moments untreated.

The [new endpoint proof](integrable-scalar-route.md#critical-small-height-bound), incorporated into the same note, proves the complementary result under the same measurable hypotheses:

\[
M_+(A)+M_-(B)<\infty,\quad A,B>0,\quad
W(s)+\varphi(s)W(1-s)=0
\quad\Longrightarrow\quad
\bigl[\max(A,B)\geq\pi\ \Rightarrow\ \psi=0\bigr].
\]

The weighted moments retain exactly \(y^{-3/2}e^{Ay}\) at infinity and \(y^{-1}e^{B/y}\) at zero. The new argument imposes no pointwise envelope or derivative bound. Existing Mellin continuation gives a radial self-Fourier \(g\) on \(\mathbb R^4\) with every positive moment in \(L^1\). Self-duality bounds all derivatives; a local mass estimate and Taylor finite differences make \(g\) Schwartz. The ordinary Mellin value \(G(3)=0\) supplies the zero mode needed for Poisson summation of \(f(t)=t^2g(|t|)\).

Two absolutely justified Möbius inversions turn the hot weighted moment into \(\int_1^\infty|\widehat f(t)|e^{\pi t^2}dt/t<\infty\). Fourier projection and an explicit Abel inverse then recover the four-dimensional critical Gaussian moment. The same weighted uncertainty theorem with \(N=d=4\) proves vanishing, including \(B=\pi\). A nonzero exact annihilator with polynomial exponential envelopes consequently has both endpoint rates at most \(\pi\), even without smoothness assumptions.

The lead and reviewer inspected [Bonami–Demange–Jaming, arXiv:math/0102111v1, 14 February 2001, Theorem 1.1](https://arxiv.org/pdf/math/0102111v1) directly. The new transfer argument is derived in the note. A separate bounded literature search returned no new theorem used in this batch; the fixed source snapshots remain unchanged.

The application uses the actual scalar spectrum, without assuming a positive uniform twist gap. At fixed \(c\), removing the complete two-term scalar vacuum changes \(F_0(y)\) by \(O(\sqrt y)\) at zero, so its nonvacuum part still has leading asymptotic \(y e^{2\pi a/y}/\sqrt{2a}\). Therefore absolute height interchange with the primary sum supplies the critical hot moment as soon as \(c\geq7\). Retaining any one cold exponential moment \(A>0\), the new theorem forces the weight to vanish even if the cold vacuum is assigned a finite part.

The application reviewer insisted on a necessary distinction: convergence of already integrated kernels can be weaker than absolute height interchange. An explicit comparison, not an exact annihilator, makes this visible. Put \(B=2\pi a\), \(A>0\), and take sufficiently small nonzero real \(\gamma\). For

\[
\psi_\gamma(y)=e^{-Ay-(B-i\gamma)/y},
\qquad
k_\gamma(E)=
\frac{\sqrt\pi}{\sqrt{B-i\gamma}}
e^{-2\sqrt{A+2\pi E}\sqrt{B-i\gamma}},
\]

the effective rate \(B_{\mathrm{eff}}=(\Re\sqrt{B-i\gamma})^2\) is strictly greater than \(B\). On any admissible spectrum with \(g>a\), the absolute kernel series converges by comparison with the positive height weight \(e^{-Ay-B_{\mathrm{eff}}/y}\), while the absolute height action of \(\psi_\gamma\) diverges logarithmically at the hot endpoint. For sufficiently small \(\gamma\), its constant action remains nonzero by continuity from \(\gamma=0\), so it fails exact annihilation. This example illustrates only the logical difference between the two convergence requirements; it supplies no new spectrum or gap constraint.

For the explicit theta annihilator, the reviewer independently closed that particular distinction. After removing finitely many scalar primaries below any \(E_0>E_*\), the weight \(-\psi\) is positive near zero and its aggregate integrand is asymptotic to a positive multiple of \(y^{-4}e^{(2\pi a-\pi)/y}\). Its hot integral diverges at every \(c\geq7\), including the critical value, whereas the complementary-height absolute integral is finite. Tonelli therefore proves that the nonnegative tail \(\sum d_\alpha[-k(\Delta_\alpha-a)]\) diverges to \(+\infty\). Local finiteness suffices for the removed prefix; no gap above \(a\) is needed for this tail result.

The lead then generalized this same implication within the measurable moment class. If a nonzero real exact annihilator has \(\sigma\psi\geq0\) almost everywhere near zero, \(\sigma\in\{-1,1\}\), its divergent critical hot moment prevents the weight from vanishing there. A positive-mass interval \([l,u]\subset(0,\eta)\) gives \(\sigma k_\psi(E)\geq m e^{-2\pi uE}-C e^{-2\pi\eta E}>0\) eventually. The unchanged scalar cusp asymptotic and finite complementary-height action then give \(\sum_{\mathrm{tail}}d_\alpha\sigma k_\psi(\Delta_\alpha-a)=+\infty\). Both reviewers independently accepted this argument. Consequently, at \(c\geq7\), convergence of the scalar kernel series for a nonzero real weight in this exact-annihilation moment class would require positive and negative height weight on sets of positive measure in every interval \((0,\eta)\). No convergence claim for such oscillatory weights is made.

A finite order-preserving extension of finite summation cannot assign that tail a value when its domain includes the tail and its finite truncations. A rule defined only on complete modular spectra may exclude those truncations, but then the termwise positivity argument does not justify it. The broader theorem retains exact packet cancellation and one cold exponential moment. Arbitrary conditional sums, contour functionals and physical overlap inequalities remain outside its conclusion.

Independent proof review accepted the full measurable derivation, including exceptional sets, both zero modes, Abel constants and the critical bound. Independent application review accepted the scalar subtraction, general fixed-sign tail divergence and explicit theta example, with the convergence and domain qualifications above. Synthesis review corrected a historical sentence: the older theorem's direct physical application used cold vacuum integrability, but its abstract \(A\geq\pi\) condition was already weaker than that requirement at \(c>7\). This closes the tested vacuum-only repair, not Conjecture C. The endpoint test is now frozen; further work must obtain an actual physical overlap estimate or an independently justified functional outside these hypotheses.

Final synthesis review accepted the complete five-file batch after the summaries explicitly retained the nonzero-weight qualification and \(c\geq7\) in the oscillation requirement. The complete artifact check passed all 11 fixed input hashes, 92 Markdown files, 654 relative links, seven Python syntax checks and thirteen JSON parses. New heading anchors were checked, including the absence of stale references to the renamed large-height section. The explicit five-path commit updates the existing scalar note and four shared record files, preserving concurrent work. No retained executable, numerical output, fixed input or instruction changed; the full Conjecture C goal remains active.

## Twentieth continuation: global integer correction

The previous goal turn is progress: commit 9d41d17 extended the scalar endpoint theorem and excluded the tested vacuum-only repair. The lead reread ENTRY.md in full and the complete statement, and verified a clean authoritative worktree. The completed endpoint, radial, compensation and automatic-positivity investigations stayed paused. Two bounded independent tasks tested a global chiral transform and a direct integer-correction mechanism; the lead developed a cumulative-order consequence of exact modularity alongside them. The Markdown style skill continued to apply to the retained research record.

The [global correction note](global-integer-correction.md) first compares two exact positive spectra at the same central charge, with the same full unit vacuum and gaps at least \(g>0\). For raw primary masses \(P_i(y)\), put \(v(y)=(1-e^{-2\pi y})^2\) and \(L(y)=y^{-1}e^{2\pi a(1/y-y)}\). Exact subtraction gives

\[
\frac{P_2(y)}{P_1(y)}-1
=\frac{P_2(1/y)-P_1(1/y)}
{v(1/y)+P_1(1/y)-L(y)^{-1}v(y)}
=O(e^{-2\pi g/y}).
\]

The denominator tends to one. If rounding produces \(P_m\) and fixed multiplicities are retained while every energy moves by at most \(B\), then \(e^{-2\pi By}P_m\leq P_2\leq e^{2\pi By}P_m\). Thus the rounded reference error must obey \(|\log(P_m/P_1)|\leq2\pi By+O(e^{-2\pi g/y})\). The corresponding normalized linearized crossing range is at most \(O(y)\), with an exponentially small cold correction. These tests concern the actual residual; they do not assert failure of every possible rounding rule or supply an eligible high-gap reference.

The lead then used the strict gap \(g>a\) to obtain a stronger restriction without a bounded-shift assumption. Let \(H(D)=N_1(D)-N_2(D)\) be the difference of total primary counting functions. Integrating each positive measure before subtraction gives

\[
F(t)=\int_0^\infty H(D)e^{-tD}\,dD
=O(t^{-2}e^{-\kappa/t}),
\qquad \kappa=4\pi^2(g-a)>0.
\]

If \(H\) has one sign beyond a finite cutoff \(L\), one Jordan part of \(H(D)dD\) is supported in \([0,L]\). The limit \(F(t)\to0\) first gives finite equal masses by monotone convergence. Only then define \(F(0)=0\). For each fixed integer \(m\), the finite difference

\[
t^{-m}\sum_{j=0}^m(-1)^j\binom mjF(jt)
=\int\left(\frac{1-e^{-tD}}t\right)^m H(D)\,dD
\longrightarrow0
\]

gives finite equal moments of order \(m\). The compact part's moment bound \(ML^m\) confines the other part to the same interval; compact moment uniqueness and right continuity force \(H\equiv0\). Consequently any two distinct total-dimension distributions in this high-gap class cross in both directions arbitrarily far out. A fixed-multiplicity matching that moves all energies in one direction must have every energy shift zero, although equal total distributions do not identify spin assignments. Both the correction investigator and an independent synthesis reviewer checked the full proof.

At the boundary, the positive integer block

\[
B_c(\tau)=\frac1{|\eta(\tau)|^2}
\sum_{m,n\in\mathbb Z}
q^{(m+n)^2/4}\bar q^{(m-n)^2/4}
\]

has strict target chiral weights \((c-1)/24+(m\pm n)^2/4\), gap exactly \(a\), integer spin \(mn\), and no target vacuum. Two-dimensional Poisson summation proves full modularity. Its raw trace obeys \(yP_B(y)\to1\); the flatness mechanism therefore fails at the threshold. Adding it to an eligible unit-vacuum reference of gap at least \(a\), if one exists, gives a dominant pair. The independent reviewer verified every eligibility condition of the block and the conditional nature of this pair; no such reference is constructed here.

The investigator separately audited a direct Banach Newton step. Positive bounded scales \(b_n\) preserve the gap floor and strict chiral support under \(\Delta_n\mapsto\Delta_n+b_nu_n\), \(\|u\|_\infty\leq1\). All-temperature convergence makes the full crossing derivative compact on each fixed compact modular region, with an explicit exponentially decaying finite-column approximation error. Compactness also holds in the bounded holomorphic norm on the explicit complex polydisc \(U=\{|x|<1/20,|y-1|<1/20\}\); the transformed coordinates retain a uniform positive damping rate. Infinitely many distinct energies above \(a\) give infinite rank: a finite linear relation, restricted to \(x=0\), would make a finite positive-exponent exponential sum satisfy \(P(1/t)=t^3P(t)\), forcing all its Taylor coefficients at zero to vanish. Thus the derivative is not onto its closed infinite-dimensional column span and has no bounded right inverse there. A special residual can still lie in its range; a stronger norm or an argument with loss is not excluded.

The note also checks two prerequisites. Upward coefficient rounding requires convergence of the unweighted counting series at every positive temperature; weighted convergence alone does not imply it. The explicit failure example is nonmodular and is used only to audit that inference. A small smooth invertible energy transport of an absolutely continuous reference remains absolutely continuous and cannot produce integer atoms. The lead and investigator inspected [Keller–Maloney, arXiv:1407.6008v1, 22 July 2014, section 5 near equation (104)](https://arxiv.org/html/1407.6008v1), which asserts a discrete modular correction by order-one shifts but does not display the inverse estimate or the rounding accuracy needed by the tested argument. The audit does not refute every claimed completion and does not change the verified gap baseline.

## Twentieth continuation: exact chiral Gaussian test

The second investigator completed the transform test that did not run in the preceding continuation. Include all positive primary rows and the four signed vacuum rows \((0,0),(1,0),(0,1),(1,1)\). Set \(x_\rho^2=2h_\rho-a\), \(y_\rho^2=2\bar h_\rho-a\), with coefficient \(b_\rho\), and define

\[
\Theta(z,w)=\sum_\rho b_\rho e^{-\pi(x_\rho^2+y_\rho^2)}
\cosh(2\pi x_\rho z)\cosh(2\pi y_\rho w).
\]

Full physical crossing extends to independent complex temperatures. For the raw Gaussian sum \(F(\beta,\gamma)\), it gives \(F(\beta,\gamma)=(\beta\gamma)^{-1/2}F(1/\beta,1/\gamma)\). The substitutions \(\beta=(1+t)/(1-t)\), \(\gamma=(1+u)/(1-u)\) make \(F/\sqrt{(1-t)(1-u)}\) invariant under \((t,u)\mapsto(-t,-u)\). The even Hermite generating function then kills moments \(H_{2m}(\sqrt{2\pi}x)H_{2n}(\sqrt{2\pi}y)\) with \(m+n\) odd. Applying the ordinary Hermite generating function to \(e^{-\pi(z^2+w^2)/2}\Theta(z,w)\) proves the entire identity

\[
\Theta(z,w)=e^{\pi(z^2+w^2)}\Theta(iz,iw).
\]

On each compact parameter set, primary summands are bounded by \(C d_\rho e^{-2\pi\Delta_\rho+C_R\sqrt{\Delta_\rho+1}}\), so all-temperature convergence justifies the entire series and coefficient extraction, including imaginary chiral momenta. No Fourier transform of the unweighted counting measure or temperedness assumption is used. The lead checked both Hermite normalizations and the factor \(e^{\pi(z^2+w^2)}\) after the investigator's independent review.

For real parameters define \(A_+(t)=e^{\pi a}\cosh(2\pi\sqrt a\,t)-e^{\pi(a-2)}\cosh(2\pi\sqrt{a-2}\,t)\), and define \(A_-\) by replacing cosh with cos. At \(a>2\), every Taylor coefficient of \(A_+\) is positive and \(|A_-|\leq A_+\). The vacuum action of the kernel from the left side minus the right side of the identity is

\[
A_-(z)A_-(w)-e^{\pi(z^2+w^2)}A_+(z)A_+(w)<0
\]

for every nonzero real \((z,w)\). Positive mixtures retain this wrong sign. Reversing a single kernel's orientation fails primary positivity on allowed scalar labels \(x=y\to\infty\). These labels are tests of a proposed dual kernel, not a constructed spectrum. Signed combinations remain an unresolved positivity problem; this calculation gives no near-C certificate. The finite test is retained here without a new route artifact or further parameter tuning.

A fresh complete-note review and independent synthesis review accepted the global correction proof and shared record. Review aligned the summaries with the actual \(H^\infty(U)\) codomain and distinguished bounded chart coordinates from arbitrary bounded physical shifts in the linearized tail test; rescaling each nonzero column establishes the latter statement. The source attribution and chiral transform were independently checked as well. The complete artifact check passed all 11 fixed input hashes, 93 Markdown files, 664 relative links, seven Python syntax checks and thirteen JSON parses. New log anchors were checked against their headings. The five-path batch contains the new correction note and the four shared record files; explicit paths preserve concurrent work. No retained executable, numerical output, fixed input or instruction changed. C remains unresolved and the full goal stays active. Further work must establish a physical remainder estimate or solve an actual exact integer correction problem, rather than infer either from the necessary conditions proved here.

## Twenty-first continuation: global integer dual test

The previous goal turn is progress: commit 879aab8 established cumulative-order rigidity and precise necessary conditions for exact integer correction. The lead reread ENTRY.md in full and the complete statement, then checked the clean authoritative worktree. The unfinished goal remained the full-class proof or an admissible fixed-margin counterexample. Two fresh independent tasks tested the open quadratic-average and interval-count mechanisms from the existing [integer-transform note](integer-transform-route.md). The lead independently audited convergence of the proposed interval action. Completed radial, compensation, exterior-positivity and endpoint variants remained paused.

The complex-time investigator retained the full holomorphic character extension on \(\mathbb H^2\), with \(z=t+x+iy\) and \(w=t-x+iy\). Physical modular invariance supplies the coupled action

\[
z'=\frac{mz+n}{rz+s},\qquad
w'=\frac{mw-n}{-rw+s}.
\]

It does not give independent chiral transformations or periodicity of the dimension phase. Explicit inversion gives four transformed real coordinates; the equal-temperature slice generally acquires unequal chiral temperatures. The diagonal-invariant hyperbolic distance obeys \(\cosh d(z,-\bar w)=1+2t^2/y^2\), so varying \(t\) does not follow a fixed-distance diagonal orbit.

For \(r\ne0\), the transformed temperatures have the exact product bound \(Y_LY_R\leq1/(4r^4t^2)\). At \(y<1\) and \(|t|>1/2\), no diagonal image lies in the rotating cold domain \(Y_LY_R\geq1\). The investigator then strengthened this geometric test to the actual primary triangle bound, keeping cancellation of the two vacuum terms before taking their absolute value. Write \(A=C_\gamma A'+D_{\rm vac}\) and \(Q_\gamma=|C_\gamma|M(Y_L,Y_R)+|D_{\rm vac}|\). The eta phase and its determinant modulus are retained exactly, and \(Q_I=M(y)\).

Fix \(0<y<1/2\) and the violating-gap margin. For \(|t|\geq t_0=\sqrt{1-y^2}\), the reciprocal heights are individually at least \(y\), their sum is at least \(2/y\), and their original product is at most \(1/(4t_0^2)<1\). Thermal \(S\) and the positive reciprocal-temperature vacuum make \(M(Y_L,Y_R)\) at least half of that vacuum's transformed contribution once \(c\) is sufficiently large. Multiplication by the exact eta and energy-shift modulus gives

\[
K_{\varepsilon,y}M(y)\leq\inf_\gamma Q_\gamma(t,x;y)\leq M(y),
\qquad |t|\geq t_0.
\]

The bounds are uniform in every real \(x\), all stated times and all modular matrices, even at arbitrarily fast growth with \(c\). The lead independently checked the reciprocal-height proof. No factor depending on time or matrix entries is discarded as merely polynomial. Integrating the pointwise optimum gives a normalized upper envelope at least \(K_{\varepsilon,y}^2(1-t_0/T)^2\) for \(T>t_0\). Its rate is zero for \(T(c)\to\infty\), including the exponential schedules where the integer floor could matter. This lower bound concerns the envelope, not the actual quadratic average.

The actual average still admits the separate bound \(\mathcal I_T/M(y)^2=O(c^{-1/2})\), uniformly for \(T>0\), by spin Parseval and the existing unit-prefactor angular Gaussian. This gives no exponential time suppression. An averaging argument retaining cancellations is not excluded, but it must also retain the exact nonzero atomic plateau at fixed \(c\). No mixing theorem or uniform recurrence scale was assumed. A complete independent review accepted the exact action, determinant factors, vacuum cancellation, uniform bounds and both integration consequences.

## Twenty-first continuation: exact half-unit count and divergent action

The interval investigator tested the transpose of the exact thermal character kernel \(2\pi J_0(4\pi\sqrt{EE'})\), where \(E=\Delta-a\). The transform of \(\mathbf1_{[u,v]}\), \(0<u<v\), is

\[
H_{u,v}(E')=
\frac{\sqrt v\,J_1(4\pi\sqrt{vE'})-
\sqrt u\,J_1(4\pi\sqrt{uE'})}{\sqrt{E'}}.
\]

The single-character integral includes the exact \(\sqrt y\) normalization. Its transpose is not automatically defined on the infinite physical counting measure. The leading large-\(E'\) expression has the two cosines with amplitudes \(v^{1/4}\) and \(u^{1/4}\), a common factor \((\pi\sqrt2)^{-1}E'^{-3/4}\), and remainder \(O(E'^{-5/4})\). At

\[
E_{n,+}=\frac{(8n+3)^2}{256v},\qquad
E_{n,-}=\frac{(8n+7)^2}{256v},
\]

the larger cosine is respectively \(+1\) and \(-1\). Its amplitude difference dominates the other cosine and remainder. Both signs therefore occur arbitrarily far out on physical scalar test labels; their existence is not a numerical grid claim.

The lead required an actual convergence argument: polynomial decay alone cannot exclude support concentrated near the kernel's zeros. The investigator identified, and the lead and synthesis reviewer directly inspected, [Mukhametzhanov–Pal, arXiv:2003.14316v3, 22 May 2020, section 7, (116)–(128)](https://arxiv.org/html/2003.14316v3#S7). Its all-spin primary count lower bound uses the same null-subtracted thermal partition function and no parity, uniform twist gap or OPE input. The application is at one fixed \(c>1\), with a spectrum-dependent high-energy onset; it does not supply a uniform large-\(c\) near-gap density.

On a fixed-width neighborhood of either sequence, phase variation tends to zero, so \(\pm H\geq\kappa_{u,v}E_{n,\pm}^{-3/4}\). The primary count in the central width-two window, centered at \(\Delta=E_{n,\pm}+a\), then gives a signed block contribution bounded below by \(C E_{n,\pm}^{-1}e^{4\pi\sqrt{aE_{n,\pm}}}\to\infty\). The positive and negative parts of the transformed primary series each diverge on every eligible spectrum. Using a wider sign window around that central count also proves failure of the Cauchy condition for energy-ordered cutoff sums, independently of endpoint conventions. Separate reviewers accepted this implication. Other orderings or independently justified regulated actions are outside the conclusion.

The formal vacuum signal itself can be tuned exactly. At \(a>2\), the complete null subtraction gives \(Q_{a;u,v}=H(-a)-2H(1-a)+H(2-a)>0\), since the \(I_0\) series has a strictly positive second backward difference after its first two powers cancel. For each \(u>0\), there is a unique \(v>u\) with \(Q_{a;u,v}=1/2\). At \(u=\eta c\), fixed \(\eta>0\), its width has logarithm \(-4\pi\sqrt{\eta/12}\,c+o(c)\). The lead checked this through the uniform positive \(I_0\) density on \([u,u+1]\), with the nonzero null factor retained. The \(J_1\) and \(I_0\) expansions were checked in DLMF 10.17.2–3 and 10.40.1, version 1.2.7, accessed 12 September 2026; direct links are in the note.

This half-unit tuning does not produce a count identity or inequality: the same interval has both global tail signs and a divergent action, however narrow its width. Every tail claim is taken at fixed \(c,u,v\) before sending energy to infinity, so no uniform onset for exponentially small widths is presumed. The two reviewed tests are incorporated into the existing integer-transform note instead of creating another route artifact. They close the direct proposals and identify the required cancellation or convergent dual action; neither proves C or supplies an admissible counterexample.

Final independent synthesis review accepted all five files without correction, including the coupled eta modulus, envelope-versus-average distinction, unrestricted time and matrix uniformity, exact half-unit width and endpoint-safe sign windows. The full artifact check passed all 11 fixed input hashes, 93 Markdown files, 671 relative links, seven Python syntax checks and thirteen JSON parses. New section anchors were checked against their headings. The five-path batch updates the existing integer-transform note and four shared record files, preserving concurrent work. No retained executable, numerical output, fixed input or instruction changed. The full Conjecture C goal remains active; the next substantive advance must supply a physical cancellation or positivity estimate, or an actual admissible construction, rather than another variant of these completed direct tests.

## Twenty-second continuation: finite Gram test

The previous goal turn is progress: commit 1f0ab5b tested the global modular envelope and exact integer interval count. The lead reread ENTRY.md in full and the complete statement, checked the clean authoritative worktree, and retained the unresolved full-class goal. Two fresh investigators tested genuine positive Gram constraints and an actual modular reference correction. Completed radial, compensation, exterior-positivity, scalar-endpoint, direct-envelope and sharp-interval variants remained paused.

The Gram investigator used the genuine Hilbert-space Gram matrix of primary exponential vectors. Write \(M(y)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}\), and \(A_y=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}\chi_\alpha\), where each \(\chi_\alpha\) has modulus one; the dimension-spin characteristic function is an application. For \(r>0\) and two real anchors at \(y\) and \(y+2r\), put \(A=M(y)\), \(B=M(y+r)\), \(C=M(y+2r)\), \(D=A_y\), and \(E=A_{y+r}\). The exact Schur complement gives

\[
\left|D-\frac{BE}{C}\right|^2
\leq\left(A-\frac{B^2}{C}\right)
\left(A-\frac{|E|^2}{C}\right).
\]

After setting \(d=D/A\), \(e=E/\sqrt{AC}\), and \(q=B/\sqrt{AC}\), this becomes \(|d-qe|^2\leq(1-q^2)(1-|e|^2)\), with \(|e|\leq q\). Eliminating the uncomputed overlap permits every \(|d|\leq1\), since \(e=qd\) realizes it. Even when \(e\) is supplied exactly, the upper endpoint for the possible magnitude of \(d\) is \(q|e|+\sqrt{(1-q^2)(1-|e|^2)}\), between \(\sqrt{1-q^2}\) and one.

Under a conjecture-violating gap, fixed \(y,y+r,y+2r<1\) obey

\[
\frac1c\log q^2\longrightarrow
-\frac{\pi r^2}{3y(y+r)(y+2r)}<0.
\]

The disk therefore only improves an order-one amplitude bound by an exponentially small amount. Convexity of \(\log M\) makes \(q(r)\) nonincreasing, so any fixed admissible \(r_0>0\) also bounds all \(r\geq r_0\), including cold anchors. The lead checked the normalization and the exponent independently.

The investigator also checked every fixed finite collection of distinct hot temperatures \(T_0=y,T_1,\ldots,T_n\in(0,1)\). Its normalized real Gram entries satisfy

\[
\frac1c\log
\frac{M((T_i+T_j)/2)}{\sqrt{M(T_i)M(T_j)}}
\longrightarrow
-\frac{\pi(T_i-T_j)^2}{12T_iT_j(T_i+T_j)}
\qquad(i\ne j).
\]

Condition only on the real vectors at \(T_1,\ldots,T_n\); their normalized Gram matrix tends to the identity. The two tested vectors are the unphased and phased vectors at \(T_0=y\). Each of their overlap vectors with those conditioning anchors is exponentially small in magnitude, uniformly in the phase. No self-overlap at \(T_0\) is included in either vector. The resulting Schur disk has radius \(1-O(e^{-\kappa c})\), even with those overlaps known. This tests fixed separated anchors only. Coalescing temperatures, growing matrices, and additional phase correlations are not covered. The finite test supplies no exponential suppression of the actual average and is retained here without a new route note or another parameter search.

## Twenty-second continuation: harmonic positivity instability

The reference investigator produced an exact Eisenstein packet whose modular \(L^2\) norm tends to zero exponentially while its spin-one inverse density stays negative at a fixed energy along a sequence. The lead strengthened this to every fixed modular Sobolev norm and to nonvanishing total variation on a fixed interval away from the spin threshold. The investigator and a separate synthesis reviewer checked the strengthening independently. The full proof is incorporated into the existing [global correction note](global-integer-correction.md#harmonic-inversion-and-coefficient-positivity).

Use completed \(E_t^*=\Lambda(1/2+it)E_{1/2+it}\), and a fixed nonzero even nonnegative bump \(\beta\) with support in \([-\delta,\delta]\). For \(H_T=\int_0^\infty\beta(t-T)E_t^*dt\), the positive-half-line Plancherel normalization is \(2\pi\). The exact gamma identity gives \(|\Lambda(1/2+it)|^2=|\zeta(1+2it)|^2/\cosh(\pi t)\), hence \(\|(1+\mathcal L)^mH_T\|_2^2=O(T^{4m}\log^2T\,e^{-\pi T})\) for every fixed integer \(m\geq0\). Interior elliptic estimates give convergence of every derivative on each compact modular region; no global unweighted cusp supremum estimate is claimed.

At spin one, the substitution \(E=\Delta-a=\cosh u\) gives the ordinary signed measure \(2C_\beta(u)\cos(Tu)du\). For a fixed compact interval \(U\subset(0,\pi/(2\delta))\), \(C_\beta\) is strictly positive. Periodic averaging gives total variation tending to \((4/\pi)\int_U C_\beta\), with each Jordan mass tending to \((2/\pi)\int_U C_\beta\). Thus even convergence in all the stated modular Sobolev norms does not imply local total-variation convergence of the inverse.

The lead required the whole primary inverse, including the scalar term, before interpreting the packet as a spectral correction. Its scalar coefficient uses \(b_T(t)=\beta(t-T)\Lambda(1/2+it)(2\pi)^{-it}/\Gamma(-it)\). The density \(2\operatorname{Re}\int b_T(t)E^{-1-it}dt\) is integrable in total variation because its logarithmic-energy Fourier transform is Schwartz. Its primitive, obtained by division by \(-it\), vanishes at both energy endpoints. Laplace integration by parts then permits an absolutely justified interchange and reproduces the exact scalar constant term. Individual unregularized \(E^{-1-it}\) integrals are never interchanged. At each nonzero spin, the inverse starts at \(E=|J|\); a divisor sum of \(K_0(2\pi |J|y)\) bounds the full thermal total variation. The scalar variation constant may depend on \(T\). Together these give a real signed measure, finite on compact primary-energy sets and convergent at every positive temperature, with integer spin, strict \(h,\bar h>0\) and no vacuum. Its continuous support is explicitly outside the required discrete class.

The reference application is made at one fixed central charge. On any fixed interval where a positive reference has bounded spin-one density, rescale the bump once so that the subintervals with \(\cos(Tu)\leq-1/2\) force negative mass bounded below. The measure of those subintervals tends to one third of the interval length. The correction still tends to zero in every fixed Sobolev norm. The lead inspected [Di Ubaldo–Perlmutter, arXiv:2308.01787v1, 3 August 2023, (4)–(13) and Appendix B](https://arxiv.org/html/2308.01787v1), whose continuous positive reference at sufficiently large allowed \(c=48k+1\) has the exact unit vacuum and gap \(a\). Its spinning density is smooth above threshold, so it supplies the stated application. No positivity assertion for every small allowed central charge is imported. The reference and perturbed function contain a vacuum divergence; their difference, not either full function, is measured in \(L^2\).

The lead separately inspected [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, arXiv:2107.10744v3, 27 May 2022, section 2.1 and Appendix A.1](https://arxiv.org/html/2107.10744v3), verifying the Laplacian sign, \(dt/(4\pi)\) full-line measure, completed reflection and the factor two for each nonzero complex Fourier coefficient. The packet's ordinary inverse and fixed-interval limits are derived in the note. The application retains a threshold continuum and fails positivity; it is not a conjecture-violating reference or an admissible counterexample. Its scaling constant can depend on the fixed reference and interval, so it supplies no uniform large-\(c\) estimate.

This result closes the proposed inference from small modular Sobolev error to primary positivity. It does not rule out correction schemes with independent control of the spectral coefficients, special residuals, or stronger norms that actually control inverse variation. No positive modular high-gap reference was found, and no physical upper remainder estimate was obtained. The full Conjecture C goal remains active.

Independent full-note review accepted the harmonic proof without correction. Final synthesis review identified an ambiguity in the finite Gram summary: the conditioning anchors must exclude the tested temperature \(T_0\), whose self-overlap is one. The corrected paragraph names \(T_1,\ldots,T_n\) as the conditioning matrix and the phased and unphased vectors at \(T_0\) as the two tested vectors; \(r>0\) is explicit in the two-anchor setup. The complete artifact check passed all 11 fixed input hashes, 93 Markdown files, 676 relative links, seven Python syntax checks and thirteen JSON parses. The new harmonic and Gram section anchors were checked against their headings. This five-path batch expands the existing correction note and four shared record files, with no new route artifact, executable or numerical output. Explicit commit paths preserve concurrent tasks; fixed input and instruction files remain unchanged.

## Twenty-third continuation: exact cusp requirement

The previous goal turn is progress: commit bdb45d2 established harmonic spectral positivity instability. The lead reread ENTRY.md in full and the complete statement, checked the clean authoritative worktree, and retained the full-class goal. Independent investigations tested a global moment localizer and a positive-reference gap correction. Completed finite Gram, direct modular envelope, sharp interval, radial, compensation and exterior-positivity variants remained paused.

The moment investigator's proposed Christoffel localization returned to the already documented missing reference-moment identity. Exact mixed derivatives retain Laguerre-weighted cold spectral remainders; entrywise vacuum dominance does not control the remainder after a localizer's cancellations. The exponential tilt that would move the vacuum-reference mean into the desired low-energy region leaves the domain of hot vacuum control. A separate exact Fisher covariance identity at reciprocal temperatures gives a positive semidefinite difference, but at the self-dual point it reduces to covariance positivity and supplies no incompatible variance upper bound. These bounded checks do not close C and are retained here without another route note.

The reference investigator identified a threshold issue before attempting a harmonic correction. On the allowed \(c=48k+1\) sequence, the positive Di Ubaldo–Perlmutter reference has threshold scalar mass \(N_0=-6+8d(k)\) and two states at each spin \(\pm k\). Removing them for a strictly higher gap leaves the cusp term \(-\sqrt y[N_0+4\cos(2\pi kx)]\), whose truncated squared norm diverges as \((N_0^2+8)\log Y+o(\log Y)\). Thus a gap-lifting correction relative to that reference is not ordinary \(L^2\). The source's Appendix C uses a regulator; its threshold spectral formula is not imported as an ordinary \(L^2\) identity. This does not affect the previous harmonic-instability construction, whose difference preserves the threshold atoms.

The adopted baseline is \(B=F_{\rm MWK}+6\Theta_1\), with the fixed radius-one theta function. Its added scalar atom cancels the MWK mass \(-6\delta_0\), while its exact unit vacuum remains. Its scalar continuum is regular at zero. It is a signed reference, not a constructed positive model. For every positive modular target with shifted gap \(b>0\), \(U=F_{\rm target}-B\) is square-integrable. The full ordinary-measure proof is in the new [Hecke wave note](hecke-wave-route.md).

The investigator derived a spin coupling through the Hecke and Laplace eigenvalues. A separate reviewer identified the established Lindenstrauss–Venkatesh operator. The lead directly inspected [arXiv:math/0503724v1, 31 March 2005, section 2, Proposition 1 and Corollary 1](https://arxiv.org/html/math/0503724v1#S2), and [Booker–Strömbergsson–Venkatesh, section 3.1, proof of Lemma 1, (20)–(22), author-PDF pages 11–12](https://math.stanford.edu/~akshay/research/bsv.pdf). The same operator, with opposite sign in BSV, has cuspidal image, bounded norm and finite wave propagation. These are attributed prior results. The full quotient proof here retains both parities.

The application uses the actual primary measure. In logarithmic height \(v\) and rapidity \(u\), the kernel \(K=e^{-2\pi e^v\cosh u}\) obeys \([-\partial_v^2+(2\pi e^v)^2]K=-\partial_u^2K\). Finite rapidity translations solve the ordinary local wave problem. All-temperature total variation controls differentiation on compact cones, and local uniqueness identifies the solution with the global spectral wave. This avoids termwise inverse transformation of a possibly divergent harmonic expansion. The exact Hecke coefficient is \((T_pU)_1(y)=\sqrt p\,U_p(y/p)\).

For prime \(p\), the resulting energy maps are

\[
\Phi_{p,\pm}(E)=\frac{(p^2+1)E\pm(p^2-1)\sqrt{E^2-1}}2.
\]

They satisfy \(\Phi_{p,-}(E)\geq E\), and are proper even though the minus branch is not globally monotone. Each pushforward preserves local finite support, integer masses and all-temperature convergence when these properties hold for its input. For a target in the exact integer class with \(b>p\), the defect \(\mu_p-\Phi_{p,+*}\mu_1-\Phi_{p,-*}\mu_1\) is therefore a signed integer atomic measure supported on \(E\geq b\). The inverse of the cuspidal operator applied to \(U\) must equal minus the known baseline defect on \((p,b)\), with the height scaling stated explicitly in the note. The theta contribution cancels exactly: \(2\delta_1\) at spin one has two images that sum to \(4\delta_{(p^2+1)/2}\), its spin-\(p\) measure.

The lead independently derived the fixed-spin asymptotic of this defect. With \(E=j\cosh u\), the denominator-one rapidity density has prefactor \(2\pi^2j\sinh u/a\) and exponent \(2\pi\sqrt{2aj}e^{u/2}\). The larger shifted spin-one term and spin-\(p\) term have the same exponent, but their prefactor difference is positive. For a fixed compact interval \(I\Subset(0,\log p)\) below the shifted target gap, the folded positive-rapidity inverse of \(\mathcal A_pU\) is forced to be

\[
D_{a,p}(u)=
\frac{\pi^2(p-p^{-1})e^{-u}}a
\exp\!\left(2\pi\sqrt{2ap}\,e^{u/2}\right)
\left[1+O_I(a^{-1/2})\right]>0.
\]

The smaller shifted branch and the entire denominator tail are exponentially smaller. Keller–Maloney's exact regularized \(m=0\) term is a finite constant at each fixed output spin, independent of \(a\). Subtracting one from every cosh product leaves a summable \(s^{-2}\) tail. The lead inspected the complete null formula in Di Ubaldo–Perlmutter v1, retaining \(a=2\xi\), \(E=2t+j\) and the density Jacobian. At \(p=2,u=\log(4/3)\), the exact leading constant is \(9\pi^2/(8a)\) and the exponent is \(8\pi\sqrt{a/3}\); two independent checks accepted both.

The source audit caught a consequential issue in the initial all-spin convergence justification. Keller–Maloney equation (89) quotes a polynomial uniform-spin bound, but Appendix B's final paragraph labels the full bound (133) conjectural. The retained proof avoids it. The explicit \(m\geq1\) density is bounded by \(C_aE e^{C_a\sqrt E}/\sqrt{E^2-j^2}\), which gives smooth absolute thermal convergence after summing all spins. Subtract it and the scalar and vacuum terms from the smooth regularized completion. At any fixed height \(y_0>0\), bounded Fourier coefficients then give \(|q_j^{(0)}|\leq C_{y_0}\sqrt{|j|}e^{2\pi|j|y_0}\). Choosing \(y_0=y/2\) proves the \(m=0\) thermal total variation at every desired \(y>0\). Both the investigator's reviewer and the independent synthesis reviewer accepted this replacement. No uniform polynomial bound or unproved arithmetic estimate is needed.

The ordinary-measure condition applies to every hypothetical fixed-margin violating sequence, because a fixed prime and interval eventually lie below its linearly growing shifted gap. It forces a nonzero cuspidal part, excluding ordinary \(L^2\) constant-plus-Eisenstein corrections of the baseline. That corollary does not rule out the infinite Maass system. Its coefficients must simultaneously satisfy the transported conditions, scalar scattering and every final primary positivity inequality. The fixed-spin asymptotic has order \(e^{O(\sqrt c)}\); it yields no norm lower bound from its raw inverse density. A bounded spectral test with a controlled high-energy contribution is the next missing estimate. The full Conjecture C goal remains active.

Complete independent review accepted the wave identity, all-spin convergence replacement, scalar scattering relation, gap and integer transport, full denominator tail and asymptotic. Final wording distinguishes the folded rapidity density from its half-sized full-line density, retains the ordinary \(L^2\) scope of the Eisenstein-only exclusion, and states that scalar scattering alone supplies neither smoothness nor an ordinary primary inverse. Synthesis review also made the exact integer target hypothesis explicit before asserting signed integer atomic transport in the shared summaries. The complete artifact check passed all 11 fixed input hashes, 94 Markdown files, 683 relative links, seven Python syntax checks and thirteen JSON parses. The batch adds the Hecke wave note and updates only the four shared record files; explicit paths preserve concurrent work. No fixed input, instruction, retained executable or numerical output changed.

## Twenty-fourth continuation: bounded cuspidal test

The previous goal turn is progress: commit 9d37d5c established ordinary Hecke wave transport and a necessary low-spin cuspidal inverse. The lead reread ENTRY.md and the complete statement, verified the clean authoritative worktree, and kept the full objective active. Two independent investigators tested an actual bounded functional with controlled target tails and compatibility across several primes. The lead independently examined growing-prime scaling and the cancellation in the thermal saddle. No new search in the paused radial, compensation, finite Gram or direct interval families was started.

The bounded-test investigator obtained a physical lower bound on the cuspidal correction \(U=F_{\rm target}-(F_{\rm MWK}+6\Theta_1)\). For fixed prime \(p\), the complete baseline thermal defect obeys

\[
H_{a,p}(t)\sim
\frac{\pi^2(p^2-1)t^{5/2}}{\sqrt2\,a^{5/2}}
e^{2\pi(a-1)/t}.
\]

This is uniform on every fixed compact positive-height interval. Its saddle is at transported energy \(a/t^2+O(1)\), with rapidity growing as \(\log a\). The previous fixed-rapidity asymptotic cannot be integrated with its existing error estimate. The investigator instead factored the exact denominator-one null expression in \(x=e^{u/2}\). The leading same-exponent terms cancel, leaving the positive term \(2\cosh(Cx)[\cosh(D/x)-\cosh(D/(px))]\), where \(C=\pi\sqrt{2p}(\sqrt a+\sqrt{a-2})\), \(D=\pi\sqrt{2p}(\sqrt a-\sqrt{a-2})\), and \(CD=4\pi^2p\). The lead independently reconstructed the factorization, order-\(a^{-2}\) saddle amplitude and Gaussian factor \(\sqrt{2t/a}\).

The exact remaining denominator-one terms have rates at most \(2\pi a/(p^2t)\) or \(O(\sqrt a)\). The subtracted complete denominator tail is bounded by \(O(a^{3/2}e^{\pi a/(2t)})\), uniformly at fixed positive heights. The regularized zeroth terms are finite and independent of \(a\). Thus the displayed asymptotic concerns the full baseline, with the precise \(a^{-5/2}\) coefficient; it does not use a denominator cutoff or the conjectural uniform-spin Kloosterman bound.

Positivity supplies control of the actual target's unknown higher-energy contribution. Thermal crossing gives \(M_a(1)\leq Q(a,b)e^{2\pi a}\), with \(Q=O_\varepsilon(1)\) under a fixed gap margin. The transported spin-\(p\) term has positive sign, so it can be discarded in a lower bound. Both negative spin-one terms obey the support-preserving inequality \(\Phi_{p,\pm}(E)\geq E\). Consequently \(V_1(pt)/\sqrt{pt}\geq H_{a,p}(t)-2Qe^{2\pi a-2\pi b(t-1)}\) for \(t\geq1\), where \(V=\mathcal A_pU\). This uses the actual positive measure and does not require a density or parity.

The strip functional \(\mathcal L[V]=\int_Y^{Y+d}V_1(pt)/\sqrt{pt}\,dt\) is bounded on modular \(L^2\) by \(\sqrt{dY+d^2/2}\). The operator bound then controls it by \(2(\sqrt p+p^{-1/2})\sqrt{dY+d^2/2}\,\|\Pi_{\rm cusp}U\|_2\). Endpoint integration of the full baseline supplies the coefficient \(\pi(p^2-1)Y^{9/2}/(2\sqrt2\,a^{7/2})\). The exact negative-tail integral is bounded using the same lower endpoint \(Y\), not the opposite end of the interval.

For \(b=\varepsilon c+1/12\), \(0<\varepsilon<1/12\), every fixed \(Y>1/(12\varepsilon)\) makes that negative tail exponentially smaller. Taking \(c\to\infty\) before optimizing \(Y\) proves

\[
\liminf_{c\to\infty}\frac1c
\log\!\left(1+\|\Pi_{\rm cusp}(F_{\rm target}-B)\|_2\right)
\geq2\pi\varepsilon.
\]

This holds along every hypothetical fixed-margin sequence in the complete positive torus class; integrality is not needed. It is an actual bounded-functional norm estimate. It does not reverse the previous harmonic-inversion instability theorem, and it supplies no contradictory upper norm estimate. No transfer from the earlier cutoff remainder to this ordinary baseline difference is presumed.

The lead separately obtained the scaling \(p/a\to r>0\). At fixed positive rapidity, the leading defect has a strictly positive finite null factor multiplying \(e^{2\pi\sqrt{2ap}e^{u/2}}\). The synthesis reviewer checked this directly from the same exact factorization. At fixed \(Y>1\), its full thermal action is

\[
\mathcal B(r,Y)=
\sup_{e\geq r/2}\left[2\sqrt e-Y\left(e+\frac{r^2}{4e}\right)\right].
\]

The maximizer is strictly interior. The other denominator-one phases are smaller; every denominator \(s\geq2\) loses at least \(\sqrt{r/2}\) in this action. Applying the already proved arbitrary-height Fourier bound at one fixed baseline charge gives \(\log(1+|q_p^{(0)}|)=o(p)\), so the zeroth term is also smaller. This justifies the full-baseline logarithmic limit, separately from the fixed-prime prefactor theorem.

The negative target term is controlled only from above, with action \(\mathcal N=1-\inf_{z\geq\kappa}[(Y-1)z+Yr^2/(4z)]\), where \(\kappa=b/a\to12\varepsilon\). For \(0<r<\kappa<1\) and \(1<Y\leq1/\kappa\), the investigator proved \(\mathcal B\leq\mathcal N\) using \(2\sqrt e\leq1+e\) above \(\kappa\) and comparison with the endpoint \(\kappa\) below it. For \(Y>1/\kappa\), \(\mathcal B\leq1/Y<\kappa\). This closes improvement by the tested linear prime scaling and the same thermal mass bound. It does not claim that \(\mathcal N\) is the actual target rate or exclude stronger physical tail information, several coordinated tests, or other bounded functionals. Further tuning of this single comparison is paused.

## Twenty-fourth continuation: finite-prime compatibility

The compatibility investigator derived the ordinary rapidity operators \((H_pQ)_j=Q_{pj}+\mathbf1_{p\mid j}Q_{j/p}\) and \(W_p=\tau_{\log p}+\tau_{-\log p}\). Their commutativity makes every pairwise overlap identity for \(R_p=(H_p-W_p)Q\) automatic even on a nonmodular measure sequence. The prime-power and coprime-product identities also reproduce the formal Hecke algebra. On a common gap region, the prescribed defects are \(-R_p(Q_B)\), so the same algebra already supplies their consistency. Signed integer masses survive folded finite transports when the target is integer. This test yields no additional algebraic contradiction.

The investigator and a separate checker retained an essential domain restriction: only the finitely many spins with real threshold-supported rapidity measures may be used at once. A growing gap eventually covers each fixed composition, but does not put every spin at every finite \(c\) above \(E=|j|\). Global \(L^2\) operator commutativity remains valid without that restriction. In a common cusp basis, the coefficients of all \(V_p\) must instead be \(v_{p,n}=[\lambda_n(p)-2\cos(t_n\log p)]u_n\) with one square-summable sequence \(u_n\). Formal compatibility alone does not prove this analytic range condition, and the known local inverse data do not determine all \(v_{p,n}\). The baseline itself has a vacuum divergence and is not a proposed common \(L^2\) solution.

A compact signed diagnostic confirms that genuine Maass cuspidality does not restore integer rigidity. Let \(C\) be the previously reviewed seed in the [integer cusp note](integer-cusp-rigidity-test.md). Then \(\sqrt y|\eta|^2C^n(j-\bar j)\), \(n\geq12\), is reflection-odd and exponentially decaying, hence belongs to the genuine Maass cusp subspace. Its primary expansion has signed integer coefficients, minimum shifted energy \((n-11)/12\), and \(h,\bar h\geq(c-2n-24)/24>0\) when \(c>2n+24\). Its leading spin-\(-1\) coefficient is \((-4)^n\), with the opposite reflected coefficient. At \(c_n=2n+25\), its support-gap ratio tends to \(1/8\). These signs preclude a positive spectrum; no eligible base is supplied. The investigator, its checker and the lead verified the leading weights and scalar cancellation. The lead inspected [Zagier, author PDF pages 22 and 69](https://www.its.caltech.edu/~matilde/Zagier123ModularForms.pdf), for \(j=E_4^3/\Delta_{\rm mod}=q^{-1}+744+\cdots\), modular invariance and integral Fourier coefficients. This is retained only as a diagnostic, without reopening the signed family search or creating another artifact.

Independent complete reviews accepted the bounded norm theorem, fixed-prime saddle, full remainder, growing-prime phase proof and comparison ceiling. The shared record distinguishes the established baseline rate from an upper-bound action on the target, and retains \(0<\varepsilon<1/12\), fixed test parameters and the order of limits. The existing Hecke wave note now contains the proof and compatibility test. The objective remains a complete-class bound or admissible counterexample; the necessary cusp growth and automatic overlaps do not complete it. The next substantive input must improve physical norm or tail control, or construct one common cusp coefficient sequence satisfying final primary positivity.

The complete artifact check passed all 11 fixed input hashes, 94 Markdown files, 688 relative links, seven Python syntax checks and thirteen JSON parses. New section anchors were checked against their headings. This five-path batch expands the existing Hecke wave note and the four shared record files. Explicit commit paths preserve concurrent tasks; no fixed input, instruction, retained executable or numerical output changed.

## Twenty-fifth continuation: canonical vacuum subtraction

The previous goal turn is progress: commit 6c1d9c9 proved an exponential cuspidal norm requirement. The lead reread the complete ENTRY.md and statement and verified the clean authoritative worktree. Two investigators separately audited baseline dependence and a physical upper estimate; the lead independently examined the ordinary Poincaré difference. No paused parameter family was reopened.

The lead and baseline investigator obtained the same global comparison. Let \(B_a=F_{{\rm MWK},a}+6\Theta_1\), \(D_{a,\eta}=B_a-P_{a,\eta}\), and fix \(a_0>2\). The charge difference of the exact vacuum seed \(V_a=\sqrt y e^{2\pi ay}|1-q|^2\) gains a power of \(y\) at zero. Its ordinary Poincaré sum equals the difference of canonical MWK completions. Charge subtraction had already been used for compact scalar tests in the physical overlap note. Here the extension is a global \(L^2\) majorant and its consequence for every cusp projection.

An independent source checker inspected Keller–Maloney v1 section 3, (38)–(39). The regulator replaces \(y^{1/2}\) by \(y^s\), initially for \(\Re s>1\). The difference converges normally on \(\Re s>0\), so uniqueness of continuation proves its equality at the regular point \(s=1/2\). The lead directly inspected the same source and its complete vacuum combination (92). The fixed theta term cancels in a charge difference; no charge-dependent continuation anomaly or conjectural arithmetic estimate is used.

For \(a\geq a_0\), the exact remaining difference is

\[
D_{a,\eta}=D_{a_0,\eta}
+\mathcal P[(1-\chi_\eta)(V_a-V_{a_0})].
\]

The seed in the sum is nonnegative and bounded by \(8\pi(a-a_0)e^{2\pi a\eta}y^{3/2}\). At \(\eta<\sqrt3/2\), its identity coset vanishes on the fundamental domain. The sum of nonidentity majorants is \(E_{3/2}-y^{3/2}\), which has cusp behavior \(O(y^{-1/2})\) and finite \(L^2\) norm. The fixed term \(D_{a_0,\eta}\) also belongs to \(L^2\) because the baseline threshold atom is removed. Hence

\[
\|B_a-P_{a,\eta}\|_2
\leq C_{a_0,\eta}+C(a-a_0)e^{2\pi a\eta}.
\]

Its projected exponential rate is at most \(\pi\eta/6\). Both triangle inequalities then identify every projected rate of \(F-B_a\) with the successive cutoff rate, with \(c\to\infty\) before \(\eta\downarrow0\). This does not assert uniformity in \(\eta\) or allow an arbitrary diagonal cutoff schedule. At fixed \(\eta<12\varepsilon\), the error is strictly below the Hecke lower rate, so its limit-inferior conclusion also transfers. Conversely, the existing scalar lower rate \(1.0397\pi\sqrt{\varepsilon/3}\) transfers to the ordinary baseline correction. The full upper rate transfers unchanged and is still too large.

The baseline investigator also found a parity refinement. Averaging the actual target with its reflection preserves positivity, the vacuum, the gap and modularity; it may give noninteger multiplicities. Since the bounded Hecke proof does not use integrality, it forces the even cuspidal projection itself to have rate at least \(2\pi\varepsilon\). Both references are even, and the refinement transfers to the cutoff remainder. Thus no reflection assumption on the target is needed. The earlier odd signed diagnostic does not address this forced even component, and is not used to obstruct a physical upper estimate.

An ordinary overlap formula follows by absolutely unfolding only the charge difference against a cusp form. The scalar vacuum rows vanish and the spin \(\pm1\) null rows give (25) of the [extended remainder note](remainder-rate-route.md#ordinary-cusp-overlap-of-the-baseline-difference). The charge-difference bracket cancels the lower-end divergence. The global norm majorant proves absolute unfolding without separately pairing either divergent vacuum completion or summing a raw cusp expansion.

The independent synthesis reviewer checked the regulator, full norm estimate, constants, order of limits and reflection averaging. The comparison supplies a well-defined common norm problem for the two canonical subtractions. It does not claim independence under arbitrary charge-dependent signed modular additions and does not give a contradiction to C.

## Twenty-fifth continuation: physical cusp upper estimate

The physical upper investigator used the actual positive target throughout. On \(\mathcal F\), write \(N=F-V_a\), \(W=B_a-V_a\), and \(U=N-W\). Both \(N,W\) are square-integrable as functions on the domain, although separately they are not modular spectral-domain vectors. For a real orthonormal even cusp basis \(\phi_n\), the exact coefficient is

\[
u_n=\sum_\alpha d_\alpha K_n(E_\alpha,J_\alpha)-w_n,
\quad w_n=\langle W,\phi_n\rangle,
\quad
K_n(E,J)=\int_{\mathcal F}y^{-3/2}e^{-2\pi Ey}
\cos(2\pi Jx)\phi_n(x+iy)\,dx\,dy.
\]

The primary sum is absolutely interchangeable: the positive thermal envelope on the fundamental domain is in \(L^2\), so Cauchy–Schwarz against \(|\phi_n|\) controls its absolute integral. Reflection symmetry of \(\phi_n\) removes the sine term without assuming symmetry of the spectrum. Coefficient positivity alone does not evaluate the cancellation between this target sum and \(w_n\).

For \(\mathscr D\phi_n=\lambda_n\phi_n\), the exact spectral split gives

\[
\|\Pi_{{\rm cusp},+}U\|_2^2
\leq\sum_{\lambda_n\leq\Lambda}|u_n|^2
+(1+\Lambda)^{-2m}\|(1+\mathscr D)^mU\|_2^2.
\]

Fixed-order positive derivative estimates, obtained by reserving a thermal margin of order \(1/a\), retain the exponent \(2\pi a/y_0\), where \(y_0=\sqrt3/2\). Polynomial spectral cutoffs and fixed derivative order therefore supply no improved exponential upper rate. Derivatives of \(N,W\) must be combined into the modular function \(U\) before using the spectral Laplacian. No separate nonmodular term is treated as a vector in its spectral domain.

The investigator and a separate analytic audit checked that complex extension also retains an exponential majorant. For \(P_a(x,y)=\sum d_\alpha e^{-2\pi E_\alpha y+2\pi iJ_\alpha x}\), strict positive chiral weights imply a holomorphic extension to \(\Re w>|\Im z|\) and

\[
|P_a(z,w)|\leq e^{2\pi a|\Im z|}
M_a(\Re w-|\Im z|).
\]

Applying complexified crossing improves the available height dependence but leaves an order-\(c\) exponential cost. Such an uncentered bound does not measure cancellation in \(U\). Even an additional analytic bound suppressing its high spectral tail would still leave the displayed low even cusp coefficient block to control. The established full norm upper rate \(\pi/(3\sqrt3)\) exceeds \(2\pi\varepsilon\) throughout \(0<\varepsilon<1/12\).

This is the limitation of the obtained estimates, not a theorem excluding all stronger consequences of modular positivity. No arbitrary signed perturbation was substituted for a physical spectrum, and no new barrier artifact was created. The next useful estimate must control actual target–baseline cancellation, either in the noncuspidal norm or in the even cusp coefficients, or supply a common cusp sequence whose completed primary measures are positive. The canonical comparison resolves the reference-dependence question while leaving that physical problem and Conjecture C open.

Final independent review accepted the complete comparison, cusp overlap and six-file synthesis. Its sole precision correction makes the norm of an orthogonal sum have the maximum component norm rate, avoiding confusion with the doubled rates of squared norms. The full artifact check passed all 11 fixed input hashes, 94 Markdown files, 701 relative links, seven Python syntax checks and thirteen JSON parses; new internal anchors resolve. The natural six-path batch updates the existing remainder and Hecke notes and the four shared record files. It contains no fixed input, instruction, executable or numerical-output change, and its explicit paths preserve concurrent work.

## Twenty-sixth continuation: regulated cusp pairing

The previous goal turn is progress: commit 1b9f3e6 identified the canonical remainder rates. The lead reread the complete ENTRY.md and statement and checked the clean authoritative worktree. The full objective remains active. One independent investigation tested a convergent identity for controlling the low even cusp coefficients from actual positive primary measures. Another refreshed the source audit, including new 2026 analytic, numerical and construction papers. The lead independently checked the pairing kernels and the exact spectral-class exclusions.

Fix \(a>2\), a positive shifted gap, the ordinary correction \(U=F-B_a\), and a nonzero real even Maass cusp form \(\phi\). The product \(U\phi\) is smooth, modular and rapidly decaying in the fundamental cusp. Ordinary Eisenstein unfolding therefore gives

\[
\mathcal R_\phi(s)
=\int_{\mathcal F}U\phi E_s\,d\mu
=\int_0^\infty y^{s-2}
\int_{-1/2}^{1/2}U(x+iy)\phi(x+iy)\,dx\,dy,
\qquad \Re s>1.
\]

The integrals are absolute in this half-plane. The standard normalization \(\operatorname{Res}_{s=1}E_s=3/\pi\) recovers

\[
u_\phi=\langle U,\phi\rangle
=\frac\pi3\operatorname{Res}_{s=1}\mathcal R_\phi(s).
\]

The investigator and lead checked the normalization against [the harmonic-analysis review, section 2.2, (2.11)–(2.14)](https://arxiv.org/html/2107.10744v3#S2.SS2). This applies a known identity to an ordinary rapidly decaying product; it does not pair the divergent full vacuum partition function directly with an Eisenstein series.

Write \(\phi_J(y)=\rho_\phi(J)\sqrt yK_{it_\phi}(2\pi|J|y)\). If the height integral is cut off at \(\eta>0\), the exact physical kernel is

\[
L_{s,\eta}(E,J)=\rho_\phi(-J)
\int_\eta^\infty y^{s-1}e^{-2\pi Ey}
K_{it_\phi}(2\pi|J|y)\,dy\quad(J\ne0),
\qquad L_{s,\eta}(E,0)=0.
\]

The ordinary target-minus-baseline spin measures can be interchanged with this cutoff integral absolutely. All-temperature variation bounds their thermal mass; Fourier bounds for \(\phi\) at height \(\eta/2\) control the spin sum. Positive support in each nonzero spin gives exponential decay at the upper endpoint, so the cutoff expression is entire in \(s\). Its residue at one is zero. The coefficient \(u_\phi\), which may itself be zero, is recovered only after removing the cutoff in \(\Re s>1\) and continuing the resulting function. The limit and residue cannot be exchanged in general.

There is a stronger obstruction to an ordinary coefficientwise estimate. For fixed real \(s>1\), real \(t_\phi\ne0\), and fixed \(J\ne0\), the uncut single-state kernel has asymptotic

\[
L_{s,0}(E,J)
=\rho_\phi(-J)(2\pi E)^{-s}
\operatorname{Re}\!\left[
\Gamma(it_\phi)\Gamma(s-it_\phi)
\left(\frac{2E}{|J|}\right)^{it_\phi}
\right]
+O_{\phi,s,J}(E^{-s-2}).
\]

This follows by Laplace integration of the two small-argument powers of \(K_{it}\); the relevant expansions are recorded in [DLMF 10.30](https://dlmf.nist.gov/10.30) and [10.45](https://dlmf.nist.gov/10.45). The leading amplitude is nonzero when \(\rho_\phi(J)\ne0\). At \(t_\phi=0\), the leading order is \(E^{-s}\log E\); at an exceptional parameter \(t_\phi=i\sigma\), \(0<\sigma<1/2\), it is \(E^{-s+\sigma}\). These single-state integrals are holomorphic near \(s=1\), but none has exponential decay in \(E\).

The discrete target makes the failure of absolute action particularly direct. The full baseline formula in the [Hecke wave note](hecke-wave-route.md#nonzero-requirement-at-large-central-charge), at fixed \(a>2\) and fixed nonzero \(J\), implies

\[
r_{B,J}(E)\sim\frac1{2E}e^{4\pi\sqrt{aE}}
\qquad(E\to\infty).
\]

In denominator one, the first cosh in each exact null difference dominates; the mixed null terms and all denominators at least two lose a positive multiple of \(\sqrt E\) in their exponents. The fixed zeroth term is smaller as well. This verifies the asymptotic for the complete density, including its positive leading sign.

Since the target is atomic, the absolutely continuous part of \(\mu_{U,J}\) is precisely \(-r_{B,J}(E)\,dE\). Choose any \(J\) with \(\rho_\phi(J)\ne0\), which exists for a nonzero cusp form. For every real \(s>1\),

\[
\int^\infty |L_{s,0}(E,J)|\,d|\mu_{U,J}|(E)=\infty.
\]

For real nonzero \(t_\phi\), take successive fixed-length intervals in \(\log E\) where the leading cosine is bounded away from zero. The continuous baseline mass grows exponentially in \(\sqrt E\) on those intervals. The zero and exceptional parameters have the same divergence without oscillation. No fixed-spin Cardy theorem for the unknown target is needed, and no placement of its atoms can cancel this continuous part in total variation. Thus no finite Mellin half-plane permits the proposed absolute primary-measure interchange. The ordinary automorphic integral remains convergent because it retains cancellation before taking the absolute value. This does not exclude another justified continued or contour functional with a new positivity argument.

## Twenty-sixth continuation: fixed cusp kernel at the elliptic corner

The same investigator tested the direct coefficient kernel from the preceding continuation,

\[
K_\phi(E,J)=\int_{\mathcal F}y^{-3/2}e^{-2\pi Ey}
\cos(2\pi Jx)\phi(x+iy)\,dx\,dy.
\]

Its large-energy behavior can be computed for every fixed nonzero real even cusp form, including one that vanishes at the elliptic point. Put \(y_0=\sqrt3/2\), \(\rho=1/2+iy_0\), \(u=x-1/2\) and \(t=y-y_0\). Analytic elliptic regularity gives a finite vanishing order \(\ell\). The leading Taylor polynomial is harmonic by the Laplace eigenvalue equation. The order-three stabilizer forces \(\ell=3k\), and reflection together with periodicity makes it even in \(u\). Hence, for a real \(A\ne0\),

\[
\phi(1/2+u+i(y_0+t))
=A\operatorname{Re}\bigl[(t+iu)^\ell\bigr]
+O((|u|+|t|)^{\ell+1}).
\]

For \(\ell=0\), the same formula is simply the nonzero constant value. Near the right corner the horizontal segment is \(-\sqrt3t+O(t^2)\leq u\leq0\); the reflected left corner contributes equally. At fixed integer \(J\), the cosine equals \((-1)^J[1+O_J(t^2)]\). The nonzero leading angular integral is

\[
I_\ell=\int_0^{\sqrt3}\operatorname{Re}\bigl[(1+iv)^\ell\bigr]\,dv
=\frac{(-1)^k\sqrt3\,2^\ell}{\ell+1}.
\]

Laplace integration at \(y_0\) now gives

\[
\boxed{
K_\phi(E,J)
=(-1)^J\,
2\sqrt3\,y_0^{-3/2}A(-1)^k2^\ell\ell!\,
\frac{e^{-2\pi y_0E}}{(2\pi E)^{\ell+2}}
\left[1+O_{\phi,J}(E^{-1})\right].
}
\]

The curved boundary and Taylor remainder contribute one extra power of \(t\) after angular integration, proving the relative error. The rest of the domain is exponentially smaller. The lead derived the same corner integral and coefficient independently; a separate synthesis review and its corner checker accepted the result.

Every elliptic zero therefore changes only the polynomial factor in this fixed-kernel estimate. The scalar and spin-one kernels have opposite eventual signs, and neither absolute kernel is bounded by a fixed multiple of the cold weight \(e^{-2\pi E}\). These statements concern individual kernels on the allowed primary cone, not an actual fully modular spectrum's coefficient sum. They do not show that \(u_\phi\) attains the cap exponent or bound its target–baseline cancellation. The regulated pairing and direct fixed-kernel tests consequently supply no improvement on the physical upper rate. Their useful conclusions are retained here, without a new barrier artifact or further tuning of the failed estimate.

## Twenty-sixth continuation: source refresh and decision

The independent source investigator and construction subreview checked additional 2026 papers and revised construction claims, with direct equations and character conventions recorded in the [source audit](source-audit.md#september-2026-source-refresh). The lead inspected the thermal-line neural ansatz, finite derivative-flow example, negative-effective-central-charge functional, product Ising vacuum and lattice-orbifold spectrum. The checked sources do not change the verified HMR coefficient or provide an admissible asymptotic counterexample; this is a bounded search conclusion.

The recent magic functional bounds the total floor in a negative-effective-central-charge character problem, with convergence using that sign. It does not distinguish the exact Virasoro vacuum from the first nonvacuum state in the present class. The proposed gravity ensemble retains product Ising vacuum modules, and relative stress tensors give forbidden \((2,0)\) primaries. The revised Barnes–Wall construction retains forbidden weight-four chiral primaries; its conditional holomorphic product has gap four rather than twice that. These direct class exclusions are distinct from the absence of an unbounded family. Perturbative coupled-model fixed points and finite-grid reconstructions also lack a complete certified torus spectrum.

The new evidence closes the proposed absolute residue estimate and the attempted cold domination of a fixed even cusp kernel. It does not close the general cusp or noncuspidal growth problem. Further progress requires a cancellation estimate on the actual completed function that survives the positive-primary action, or an admissible construction with all signs and boundary conditions controlled. No repeated numerical truncation, scalar residue formalism, or changed reference by itself supplies that step. The full Conjecture C objective remains active.

Independent complete review accepted the two mathematical tests and the five-file synthesis. A final source check corrected the description of Dymarsky's bulk/code sum: its general identification with the boundary ensemble remains unproved, and the Ising chiral-primary exclusion does not rely on that identification. The lead directly verified this limitation in the source. The full artifact check passed all 11 fixed input hashes, 94 Markdown files, 708 relative links, seven Python syntax checks and thirteen JSON parses; new internal anchors resolve. The five-path batch updates the source audit and four shared record files, with no new standalone route artifact, executable, numerical output, fixed input or instruction. Explicit paths preserve concurrent work.

## Twenty-seventh continuation: low-band seed equation

The complete entry and source statement were reread before this continuation. The concrete primal test was to construct a positive gapped reference by cancelling a low-energy band of \(B_a=F_{\mathrm{vac}}+6\Theta\) with an ordinary compact Poincaré seed. Independent investigators derived the exact cancellation equation and tested global positivity in parallel. The seed equation must include the theta atoms: a continuous-density correction alone cannot remove them.

Fix a desired shifted gap \(b>0\). For \(|J|<b\), put \(L_J=[|J|,b)\), take a finite signed measure \(\nu_J\) there, and anchor its total mass at \(E=b\):

\[
f_J=\nu_J-\nu_J(L_J)\delta_b.
\]

Every input spin has zero total mass. Compactness makes the combined seed \(O(y^{3/2})\) as \(y\downarrow0\), uniformly in \(x\); its ordinary Poincaré sum is locally absolutely convergent. In particular, all induced zeroth-order coefficients, including the induced scalar threshold atoms, cancel before solving for the low band. A possible direct seed atom at zero is instead forced to vanish by the low-band equation. If \(k_{jJ}\) is the higher-order kernel in [equation (22)](spinning-seed-route.md#compact-uncensored-repair), exact cancellation on \(L_j\) is the measure equation

\[
d\nu_j(e)+
\left[
\sum_{|J|<b}\int_{L_J}
\big(k_{jJ}(e,E)-k_{jJ}(e,b)\big)\,d\nu_J(E)
\right]de
=-d\mu_{B,j}(e)|_{L_j}.
\]

The endpoint compensation therefore belongs in the operator from the outset. Solving an unconstrained equation and then adding a moment correction would change the equation again. No inverse or solution is claimed here.

The induced kernel has no positive-energy atoms. Its direct seed must consequently cancel exactly the baseline's low-band theta atoms:

\[
\nu_j^{\mathrm{atom}}
=-6\sum_{\substack{m,n\in\mathbb Z:\ mn=j\\
0<(m^2+n^2)/2<b}}
\delta_{(m^2+n^2)/2}.
\]

For scalar spin this is \(-24\delta_{n^2/2}\) at each positive level below \(b\). Thus a purely continuous seed cannot perform the repair once \(b>1/2\). Positivity also requires the endpoint atom condition

\[
\mu_{B,j}(\{b\})-\nu_j(L_j)\geq0.
\]

These are exact necessary conditions, not a positive reference construction. A possible small-band inversion estimate would not address a fixed asymptotic margin, and the global sign obstruction below already decides this compact uncensored family. Further inversion work on that family was stopped.

## Twenty-seventh continuation: global seed positivity test

The [existing seed note](spinning-seed-route.md#compact-uncensored-repair) now contains the full higher-order cosine kernel, a fixed-input Kloosterman estimate and the compact-repair theorem. The scalar convention is \(q_0(e)=e r_0(e)\): the scalar rapidity factor vanishes linearly at zero, while its actual continuous density need not vanish.

The new arithmetic estimate is derived from the smooth auxiliary completion of \((E,J)=(|J|,J)\), at fixed \(J\ne0\). Its explicit higher-order density is bounded by \(C_J\sqrt e/\sqrt{e^2-j^2}\), and the existing fixed-height residual argument first gives all-temperature convergence of the zeroth-order inverse. Only then does its cusp expansion \(2d(|J|)\sqrt y+O_J(y^{-1/2})\) imply a modular bound \(O_J(y^{-1/2})\) at small height. Evaluating the spin-\(j\) Fourier coefficient at \(y=1/|j|\) proves \(Z_{j,J}(1/2)=O_J(|j|)\). The lead independently reconstructed this noncircular bootstrap; both the auxiliary-function subreview and separate synthesis review accepted it. The constants are unrestricted in \(J\), and the auxiliary function is not an ordinary \(L^2\) remainder.

This distinction avoids importing the joint polynomial Kloosterman estimate used after BOSW (6.7), whose full extension KM Appendix B calls conjectural. The lead directly inspected those source passages and BOSW's retained caveats about the proposed general twist bound. The negative vacuum edge itself is a known MWK phenomenon. Here the full denominator remainder and continued constant are bounded for a precise compact seed class: at fixed \(a>2\), its odd-spin rapidity edge is \(-e^{\pi\sqrt{2aj}}[1+o_a(1)]\), whereas every compact finite-variation uncensored repair contributes only \(O_\nu(j)\). Continuity forces an open interval of negative continuous density at every sufficiently large odd spin, unaffected by the theta atoms.

The proof fixes the chosen repair before the spin limit. Arbitrarily large finite support and coefficients depending on central charge do not evade it; no uniform interval width or uniform central-charge estimate is needed. Thus even a solution of the preceding low-band equation would remain a signed reference and would not justify a rounding or integer correction scheme that presupposes positivity.

A separately checked corollary permits compact censored seeds of nonnegative total shifted energy. To have any chance of positivity, their total-variation support needs \(\sup[-E-J]_+\geq a/4\) and \(\sup[-E+J]_+\geq a/4\). Physical seed support therefore reaches twist at most \((c-1)/16\) in both orientations. This is necessary, not sufficient, and equality is unresolved. It is a restriction on the compact representation and supplies no universal twist theorem, complete-class gap bound or admissible counterexample. The full Conjecture C objective remains active.

Independent complete review accepted the six-file batch after clarifying induced versus direct threshold atoms, attributing the cosine kernel to resummation of KM's exact inverse coefficients, and retaining the nonnegative seed-energy hypothesis in the README. The lead also restricted the censored edge estimate to output spins beyond the direct seed support. The full artifact check passed all 11 fixed input hashes, 94 Markdown files, 718 relative links, seven Python syntax checks and thirteen JSON parses; all ten newly added local heading links resolve. The batch updates two existing proof notes and four shared record files. Explicit commit paths preserve concurrent work; no new standalone route note, executable, numerical output, fixed input or instruction is changed.

## Twenty-eighth continuation: exact threshold-removal residual

The preceding turn made progress through its reviewed proof and explicit commit. The complete entry and statement were reread, and the clean worktree at `db86653` was checked before this continuation. The new tests seek an actual positive reference with a fixed gap margin, and a reconstruction that would transfer seed information to the complete target class. A separate iterative-correction test examined the particular residual from deleting the threshold, rather than another generic inverse theorem.

Let a positive fully modular reference have the exact unit vacuum, nonvacuum shifted energies \(E\geq0\), and all-temperature convergence. Remove its complete measure \(\ell\) on \(0\leq E<b\), summed over all spins, and suppose a signed heavy correction \(\nu\), supported on \(E\geq L>0\), restores exact modularity with the same vacuum. Assume all-temperature variation for \(\nu\), and put \(D_0=\ell(\{0\})>0\), \(M=\ell([0,b))\). Thermal crossing of the difference is exactly

\[
D(y)=\widehat\nu(y)-\widehat\ell(y),\qquad
D(y)=y^{-1}D(1/y).
\]

Since \(D(Y)\to-D_0\) as \(Y\to\infty\), it forces

\[
\widehat\nu(y)=-D_0/y+o(y^{-1}),\qquad
\int_L^\infty E^{-1}\,d\nu^-(E)=\infty.
\]

The second assertion follows from \(\widehat{\nu^-}(y)\geq-\widehat\nu(y)\) and Tonelli. No regularity of the removed continuum near zero or positivity of the repaired target is needed. This is the full thermal trace; a scalar Fourier average cannot replace it.

A quantitative form uses \(C_1=\int e^{-2\pi E}d|\nu|(E)\) and \(J_R(\sigma)=\int E^{-1}e^{-2\pi E/R}d\sigma(E)\):

\[
J_R(\nu^-)\geq2\pi D_0\log R-2\pi M-2C_1/L,
\qquad R\geq1.
\]

Indeed, decompose \(\ell=D_0\delta_0+\ell_c\). Crossing gives

\[
\widehat\nu(y)=\widehat\ell(y)-D_0/y
-y^{-1}\widehat\ell_c(1/y)+y^{-1}\widehat\nu(1/y).
\]

On \(0<y\leq1\), the third term is nonpositive and the last has absolute value at most \(C_1y^{-1}e^{-2\pi L(1/y-1)}\), whose integral is at most \(C_1/(2\pi L)\). Integrate from \(1/R\) to one using \(J_R(\nu)-J_1(\nu)=2\pi\int_{1/R}^1\widehat\nu(y)dy\), \(|J_1(\nu)|\leq C_1/L\), and \(\widehat\ell(y)\leq M\). This proves the bound by \(J_R(\nu^-)\geq-J_R(\nu)\).

Thus the actual threshold-deletion residual lies outside the range of \(\nu\mapsto(I-S)[\sqrt y\widehat\nu(y)]\) on heavy measures with finite inverse-energy variation. A recurrence summable in that variation cannot close the equation. The same obstruction applies to finite reciprocal-energy transport cost: for a positive heavy measure \(\sigma\) moved by \(E\mapsto P(E)>0\),

\[
\int_0^\infty\left|\widehat{P_\#\sigma-\sigma}(y)\right|dy
\leq\frac1{2\pi}\int\left|P(E)^{-1}-E^{-1}\right|d\sigma(E)
\leq\frac1{2\pi q}\int |P(E)-E|E^{-2}d\sigma(E),
\]

where the last inequality assumes \(P(E)\geq qE>0\). Pair each moved and original exponential, integrate its absolute difference, and use Tonelli. Summable costs along successive transports also give a finite bound in the limit by Fatou, contradicting the required hot asymptotic. A finite inverse-energy-variation initial correction does not change that conclusion.

This does not exclude a correction small relative to a Cardy-growing reference. The asymptotic model \(-2\pi D_0\,dE\) has the required leading hot transform and infinite inverse-energy cost, while being tiny relative to such a density. It is not itself a modular construction. Compact Poincaré inputs likewise induce noncompact output corrections, so this theorem does not exclude that method. It instead rules out concentrating the whole correction in a bounded heavy band, or imposing exponentially decaying relative density or displacement with a summable critical cost. An initial nonlocal tail or nonsummable correction costs require their own positivity and convergence estimates.

The argument is conditional on a positive modular reference with \(D_0>0\). For the sufficiently-large-charge [DPU family](https://arxiv.org/html/2308.01787v1), its all-spin removed threshold mass is \(8d(k)-2\) at \(c=48k+1\), where \(d(k)\) counts positive divisors: the scalar mass \(8d(k)-6\) and four spinning seed copies all contribute. Atom-free references are outside this particular argument. Independent review accepted the exact residual, logarithmic negative-tail bound and nonlinear transport endpoint; no finite-jet refinement is used to infer an infinite construction.

## Twenty-eighth continuation: normalized seed reconstruction

A second investigation tested a representation of every actual hypothetical target, rather than assuming that it belongs to a compact seed family. Fix \(a>2\), an actual target \(F=\sqrt y(V_0+P)\) with positive shifted gap \(b\), and \(V_0=e^{2\pi ay}(1-q)(1-\bar q)\). For any positive periodic function \(v\) with convergent positive Poincaré sum \(W\), the identity

\[
\sigma=vF/W,\qquad \sum_\gamma\sigma(\gamma\tau)=F(\tau),
\qquad \sum_\gamma|\sigma(\gamma\tau)|=|F(\tau)|
\]

is exact, since \(F/W\) is modular. It does not itself give a primary-measure representation that can be integrated through individually continued Poincaré series. A smooth height cutoff has no global ordinary Laplace inverse: its normalized seed equals \(F\) high in the cusp and vanishes at low height, contradicting uniqueness and analytic continuation of an all-temperature inverse. Eisenstein weights instead change the seed arbitrarily near the vacuum. These tests motivated the analytic weight

\[
v_B=e^{-2\pi B/y}\sqrt yV_0,\qquad
W_B=\sum_\gamma v_B(\gamma\tau),\qquad
T_B=(W_B-v_B)/\sqrt y,\qquad H_B=e^{2\pi B/y}T_B,
\quad B>0.
\]

Its superexponential decay at small height gives an absolutely convergent Poincaré sum. The parameter \(B\) here is a damping energy, distinct from the baseline \(B_a\).

The nonidentity tail has an exact ordinary inverse. For one vacuum row \((E_0,J_0)\), one denominator \(c\geq1\), and output spin \(j\), set \(D=Bc^2\). Unfolding the translates with \(x+d/c=yt\) gives the spin coefficient of \(T_B\) as

\[
\frac{S(j,J_0;c)}c\int_{\mathbb R}\frac{dt}{\sqrt{1+t^2}}
e^{-2\pi y[D(1+t^2)+ijt]}
e^{-2\pi(E_0+iJ_0t)/(c^2y(1+t^2))}.
\]

Define \(w=z+D\), \(f_j(z)=w+j^2/(4w)\), and

\[
A_{m,c,j}(y)=y^{-m}\int_{\mathbb R}
\frac{e^{-2\pi y[D(1+t^2)+ijt]}}{(1+t^2)^{m+1/2}}dt
=\frac{\sqrt\pi(2\pi)^m}{\Gamma(m+1/2)}
\int_0^\infty\frac{z^{m-1/2}}{\sqrt{z+D}}e^{-2\pi y f_j(z)}dz.
\]

The second equality is the Gamma integral followed by the Gaussian Fourier transform. The full Taylor expansion of the preceding coefficient is

\[
\frac{S(j,J_0;c)}c\sum_{m\geq0}\frac{(-2\pi/c^2)^m}{m!}
\sum_{r=0}^m\binom mr E_0^{m-r}
\left(-\frac{J_0}{2\pi}\right)^r y^{-r}\partial_j^r A_{m,c,j}(y).
\]

Here derivatives treat \(j\) temporarily as a real variable. They do not differentiate a support boundary: directly,

\[
\left(-\frac{J_0}{2\pi}\right)^r y^{-r}\partial_j^r e^{-2\pi y f_j(z)}
=J_0^r e^{-2\pi y f_j(z)}
\sum_{\ell=0}^{\lfloor r/2\rfloor}
\frac{(-1)^\ell r!j^{r-2\ell}y^{-\ell}}
{\ell!(r-2\ell)!2^{r+\ell}\pi^\ell w^{r-\ell}}.
\]

For \(\ell\geq1\), the inverse of \(y^{-\ell}\) is \((2\pi)^\ell t^{\ell-1}dt/\Gamma(\ell)\) on \(t>0\); for \(\ell=0\) it is \(\delta_0\). Thus each term is an ordinary signed measure whose support is bounded below by

\[
L_D(j)=\min_{z\geq0}f_j(z)=
\begin{cases}
D+j^2/(4D),&|j|\leq2D,\\
|j|,&|j|\geq2D.
\end{cases}
\]

In particular, the full tail is supported on \(E\geq\max(B,|j|)\). The inverse series has genuine local and thermal convergence. At an energy cap \(R\), after taking absolute values and integrating the convolution factors, the derivative terms without \(|J_0|^r\) are bounded by

\[
\sum_{\ell=0}^{\lfloor r/2\rfloor}
\frac{r!|j|^{r-2\ell}(R-f_j(z))^\ell}
{(\ell!)^2(r-2\ell)!2^r w^{r-\ell}}
\leq\left[\frac{|j|}{2w}+\sqrt{\frac{R-f_j(z)}w}\right]^r
\leq[2\sqrt{R/w}]^r.
\]

Use \(z\leq w\leq R\) to bound \(z^m\) times the subsequent binomial sum by \((\mathcal H R)^m\), where \(\mathcal H=|E_0|+2|J_0|\). The remaining base integral is at most \(2\sqrt{R/D}\), and

\[
\sqrt\pi\sum_{m\geq0}\frac{(4\pi^2\mathcal H R/c^2)^m}{m!\Gamma(m+1/2)}
=\cosh(4\pi\sqrt{\mathcal H R}/c).
\]

Only \(c\leq\sqrt{R/B}\) and \(|j|\leq R\) contribute. For the four vacuum rows \(\mathcal H\leq a+1\). Summing their absolute contributions with \(|S|/c\leq1\) gives, for \(R\geq\max(1,B)\), total variation at most

\[
\frac{24}{B}R^2\cosh(4\pi\sqrt{(a+1)R}).
\]

This subexponential bound proves convergence under every positive thermal weight. The Taylor expansion of the original integral is also dominated at each fixed height, so the inverse transforms to \(T_B\) itself. Multiplication by \(e^{2\pi B/y}\) convolves it with the positive inverse \(\delta_0+2\pi\sqrt{B/E}\,I_1(4\pi\sqrt{BE})dE\), whose cumulative mass is \(I_0(4\pi\sqrt{BR})\leq e^{4\pi\sqrt{BR}}\). Hence \(H_B\) retains the same support bound and all-temperature variation.

The positive discrete inverse of \(V_0^{-1}\) is \(D_a=\sum_{m,n\geq0}\delta_{(a+m+n,m-n)}\). The measure inverse of \(r_B=(W_B-v_B)/v_B=H_B/V_0\) therefore has

\[
E\geq a+B,\qquad E-|J|\geq a.
\]

Its convolution inverse \(\lambda_B=\delta-r_B+r_B^{*2}-\cdots\) exists locally, since only finitely many powers contribute below any energy cap. At sufficiently cold heights its thermal norm also converges. The normalized seed then has inverse \(\mu_{\sigma_B}=\mu_F*\lambda_B\), where \(\mu_F\) includes the complete four-term vacuum. Since the full target satisfies \(E\geq-a\), \(E-|J|\geq-a\), every change is supported on \(E\geq B\), \(E\geq|J|\). Thus \(B\geq b\) preserves the vacuum and shifted gap locally without assuming uncensored target support.

Positivity is not inherited. Directly in the exact scalar inverse, denominator one has zero vacuum sum at Taylor orders zero and one. At order two, its \(r=0\) term uses \(\sum wE_0^2=2\), giving

\[
h_{B,0}(B+t)=\frac{64\pi^4}{3\sqrt B}t^{3/2}
+O_{a,B}(t^{5/2}),\qquad t\downarrow0.
\]

The \(r=2\) term and higher orders start at higher powers, and denominators \(c\geq2\) start at \(E\geq4B\). Higher normalization powers start at \(a+2B\), and nonvacuum cross-terms at \(a+B+b\). For an actual atomic target, the normalized seed therefore has a negative absolutely continuous part \(-h_{B,0}\) just above \(B\), regardless of its atomic mass there. This conclusion comes from the convergent inverse coefficients, not a converse inference from a cusp asymptotic.

There is also a global inversion failure at sufficiently large damping. Fix \(F,a\), complexify the thermal height to \(z\) with \(\operatorname{Re}z>0\), and take \(x=0\). For a primitive bottom row \((c,d)\),

\[
y_\gamma=\frac{z}{c^2z^2+d^2},\qquad y_\gamma^{-1}=c^2z+d^2/z.
\]

The Poincaré sum is normally holomorphic in that half-plane: on each compact set \(K\), \(\operatorname{Re}(c^2z+d^2/z)\geq\kappa_K(c^2+d^2)\) for some \(\kappa_K>0\), giving Gaussian decay in the bottom-row norm. On \(z=e^{it}\), it is real by thermal \(S\)-invariance and Schwarz reflection. The rows with \(m=c^2+d^2=1\) are the identity and \(S\), giving \(2\operatorname{Re}v_B(z)\). Every other row satisfies

\[
|v_B(\gamma\tau)|\leq4(m\cos t)^{-1/2}
\exp\!\left[\frac{2\pi a}{m\cos t}-2\pi Bm\cos t\right].
\]

Indeed, \(\operatorname{Re}(1/y_\gamma)=m\cos t\), \(\operatorname{Re}y_\gamma\leq1/(m\cos t)\), and both transformed null factors have modulus at most two. The total \(m\geq2\) contribution is \(O_a(e^{-4\pi B\cos t})\) uniformly for \(\cos t\geq0.9\). Meanwhile

\[
\arg v_B(e^{it})=t/2+2\pi(a+B)\sin t
+2\arg(1-e^{-2\pi e^{it}}).
\]

At \(t_B=1/[2(a+B)]\), this phase tends to \(\pi\) as \(B\to\infty\). Its negative real part dominates the other rows, whereas \(W_B(1)>0\). Thus \(W_B\) has a zero \(z_B=e^{i\theta_B}\), \(0<\theta_B<t_B\), tending to one. The actual target is holomorphic and nonzero near one because \(F(1)>0\); \(v_B\) is also nonzero. Therefore the full seed \(v_BF/W_B\) has a genuine right-half-plane pole for every sufficiently large \(B\), at fixed target. Its cold inverse cannot have all-temperature variation, which would imply a holomorphic transform throughout that half-plane.

The support, variation, exact scalar sign and pole arguments received independent review; the lead independently reconstructed the adaptive weight, threshold coefficient and large-damping zero. This does not exclude a useful finite \(B\geq b\) or another normalization. It shows precisely why exact pointwise reconstruction and locally preserved gap do not justify a globally convergent primary-seed integration or transfer the compact obstruction to the complete torus class.

## Twenty-eighth continuation: positive reference and signed gap opening

The constructive branch has made progress beyond the preceding low-band equation. The complete proof is retained in the [continuous reference construction](gapped-continuous-reference.md). Selberg's finite divisor identity and the established input-spin-one bound give joint control \(|Z_{m,n}(1/2)|\leq C|mn|\). This permits the explicit censored pair with \(a=100K/31\), shifted seed energy \(a/100\) and spins \(\pm K\). Exact scalar coefficient comparisons and uniform estimates near and away from the nonzero-spin edge prove positivity of its complete ordinary primary measure for all sufficiently large allowed \(a\). Its scalar threshold atom is \(4d(K)>0\), and its continuous numerator has a common lower tail \(c_*a^{-3/2}\exp(2\pi\sqrt{59ae/100})\). This establishes a positive threshold reference, with gap \(a\).

For a cutoff \(b\) outside a locally finite exceptional set, the full low-band kernel admits an inverse in finite variation. Strict monotonicity of its negative eigenvalues follows from kernel analyticity and the min–max principle. After preprocessing the finitely many low atoms, one scalar seed above the band solves the remaining threshold compatibility equation. The result removes every primary contribution in \(0\leq e<b\) exactly, preserving modularity and the complete vacuum. Choosing a generic rational \(b\in[a/400,a/200]\) gives an unbounded sequence with signed support gap at least \((1+1/400)a\), hence a fixed margin over \(c/12\) for sufficiently large \(c\). The repair is compact in its seed variables and has numerator \(O_\nu(e)\), so the positive baseline dominates it eventually at every output spin.

The next unresolved step is concrete: control the scalar anchor's sign and the repaired continuum on the remaining finite energy region when \(b\) is proportional to \(a\). The argument supplies neither a uniform inverse bound nor positivity immediately above the new gap. Starting instead from \(B_a\) alone remains excluded by the compact uncensored theorem. The new family therefore gives exact signed gap opening and eventual positivity, while a globally positive gapped continuum and any admissible discrete integer correction are still unconstructed. The residual and normalization tests above narrow convergence requirements without excluding this finite-region positivity problem. Conjecture C remains unresolved.

Complete independent review accepted the new constructive note and the seven-path shared synthesis. Separate checks reconstructed the exact residual bound, nonlinear transport estimate, ordinary adaptive inverse, scalar onset and large-damping pole. Final corrections restored a missing addition sign in the compact-repair estimate, specified the numerator's continuous edge extension, and distinguished unproved positivity from a negative conclusion in the README. The complete artifact check passed all 11 fixed input hashes, 95 Markdown files, 732 relative links, seven Python syntax checks and thirteen JSON parses; all nine newly added heading links resolve. This batch names only the new proof note, two existing proof cross-references and four shared record files. Fixed input, instruction, retained executable and saved numerical output remain unchanged, and concurrent work is preserved by the explicit commit path list.

## Twenty-ninth continuation: positive atom and fixed-cutoff construction

The preceding turn made constructive progress and committed it as `798b78f`. The entry and exact statement were reread in full against a clean worktree. This continuation tested the two missing sign conditions of the actual low-band construction, rather than replacing them with another formal existence statement.

The [positive scalar anchor](gapped-continuous-reference.md#positive-scalar-anchor) is now available at every generic cutoff after a modular addition with nonnegative primary measure. Its proof starts with the ordinary finite-variation limit \(k_M/\sqrt M\to-12g_b\), where \(g_b=e^{-1/2}de\) in the low scalar sector. The factor twelve follows from the exact scalar cosine kernel and the mean \(\phi(s)/s\to6/\pi^2\) in summatory form. If \(L_b=-\mathfrak a_bA_b^{-1}g_b\ne0\), the constant modular function, whose primary density is \(\sqrt2e^{-1/2}\), shifts compatibility opposite to the eventual anchor response. If \(L_b=0\), the circle theta addition has low compatibility \(1-2\sum_{1\le p<R\sqrt{2b}}h_b(p^2/(2R^2))\). Its integral term vanishes, while its first nonzero endpoint derivative multiplies a Bernoulli polynomial of the cutoff phase. Two fixed interior phases give opposite signs along two sequences of radii. This removes the need to prove nonvanishing of \(L_b\). Threshold cancellation, low-atom subtraction and a strictly positive scalar anchor then leave every surviving atom nonnegative.

The [fixed-cutoff construction](gapped-continuous-reference.md#positive-fixed-cutoff-construction) establishes full continuum positivity in one concrete range. Set \(b=1/100\), \(M=2b\), and use the existing censored-pair baseline at sufficiently large allowed \(a\). Only the scalar sector occurs below \(b\), and no low nonthreshold theta atom requires preprocessing. The exact scalar induced density is nonpositive and satisfies \(|k_{00}(e,E)|\le160E\). Hence \(-K_b\) has norm at most \(0.016\), and its Neumann inverse preserves nonnegative densities. With \(R_a=\rho_{a,0}(b)\), exact coefficient positivity gives \(\rho_{a,0}(e)\ge R_a\) for \(e\ge b\). The positive anchor and solved low seed obey \(\alpha<3bR_a\), \(\|u_L\|_{\rm TV}<2bR_a\) for sufficiently large \(a\). The scalar exterior error is therefore at most \(8(160)b^2R_a=0.128R_a\). In the nonzero-spin sectors the error is at most a constant times \(R_a\sqrt e\); the full scalar source has \(R_a\le C_ba\exp(4\pi\sqrt{ab})\), whereas the uniform baseline lower tail has exponent \(2\pi\sqrt{59ae/100}\). The inequality \(4\sqrt b<2\sqrt{59/100}\) makes the relative error tend to zero uniformly over every integer spin with \(e\ge|j|\ge1\).

The resulting measure is nonnegative everywhere, with exact modularity, unchanged unit vacuum, strict positive physical chiral weights, all-temperature convergence, and support gap \(a+1/100=c/12-11/150\). It is continuous and its gap remains below \(c/12\). This is an actual positive coupling of the low-band repair at an additive cutoff; it supplies neither a fixed positive asymptotic margin nor an admissible discrete integer counterexample. At cutoffs proportional to \(a\), positive additions settle the atoms but leave the finite-energy continuum sign unresolved. Further work should control the inverse acting on the actual vacuum-driven source at that scale; optimizing the additive constant would not address C.

Complete independent proof and five-file synthesis reviews accepted both constructions. The large scalar-input coefficient, finite-variation source extension, exact theta compatibility and Bernoulli signs received separate checks; the fixed-cutoff proof was independently verified with its final constants and full denominator bounds. The scoped artifact check passed all 11 input hashes, five Markdown files, 398 relative links, seven Python syntax checks and thirteen JSON parses. All five added heading links resolve. The explicit five-path batch updates the existing constructive note and four shared record files, excluding the concurrent operator investigation. No fixed input, instruction, retained executable or saved numerical output changed. C remains unresolved.

## Twenty-ninth continuation: full low-band kernel

Commit `3c4051b` records the completed positive-construction batch. The concurrent operator investigation produced a structural result, retained with its full proof in the [low-band kernel note](low-band-kernel.md). The canonical continued kernel satisfies \(I+K_b=P_b-12|g_b\rangle\langle g_b|\), where \(P_b\) is strictly positive and boundedly invertible at each finite cutoff and \(g_b\) has scalar weighted coordinate \(\sqrt e\). An exact parameterized Fourier–Laplace factorization identifies the point-pair kernel with the same Poincaré regularization as the construction. Its scalar endpoint residue remains on the zero-energy axis. The spectral expansion supplies positive multipliers after removing the modular constant contribution \(-6\), which becomes \(-12\sqrt{eE}\) in primary coordinates. Positivity is first proved on smooth compact interior energy tests, using explicit inverse spectral vectors and ordinary convergent pairings. Boundedness then extends the quadratic form to the full Hilbert space.

Kernel analyticity upgrades this nonnegative form to strict positive compression: a zero vector of the quadratic form extends to a larger band, where its exterior kernel components vanish; the scalar \(O(e)\) endpoint cannot cancel a nonzero multiple of \(\sqrt e\). The rank-one subtraction therefore permits at most one negative direction. The established strict eigenvalue monotonicity and elementary scalar cosine bounds prove exactly one exceptional cutoff, with \(\sqrt{\zeta(3)/(4\pi^2\zeta(2))}<b_*<1/4\). Every \(b\ge1/4\) is invertible, including in finite variation. The construction can now prescribe \(b=a/400\) for all sufficiently large allowed \(a\), instead of selecting a generic cutoff in an interval. This strengthens exact solvability without supplying a density-sign argument.

The same note gives an explicit noncompact scalar seed whose ordinary full Poincaré sum is identically zero. A convergent Mellin calculation proves its scalar inverse identity and zero seed mass. Absolute incomplete-Eisenstein self-unfolding then kills every nonzero-spin output as well. Truncating this exact null seed gives \(\operatorname{dist}(-1,\operatorname{spec}K_b)\le Cb^{7/2}e^{-2\pi\sqrt{2b}}\), so the full Hilbert inverse cannot have a polynomial bound at large cutoff. This bound remains subexponential and says nothing by itself about the inverse acting on the actual vacuum-driven source. The next construction estimate must retain that source and the exterior kernel, rather than infer pointwise signs from the Gram form.

The lead read both complete temporary derivations and the combined operator note. Independent reviews accepted the canonical endpoint continuation, spectral test domain, exact rank-one coefficient, strict compression and unique cutoff, and separately reconstructed the full-spin null seed and conditioning exponent. The cited Huang–Xu v2 spectral formula, Miller v1 counting theorem and DLMF functional equation were inspected directly. A final correction states the large-order Bessel expansion as an amplitude times a cosine with additive error, avoiding a relative-error assertion at cosine zeros. No scalar-unitary contour argument or conjectural arithmetic estimate is needed for the retained theorem.

### Threshold-compatible limiting source

The rank-one formula also gives a more specific target for the next sign estimate. Work in weighted density coordinates at a fixed nonexceptional cutoff, after preprocessing low atoms. Let \(\rho\) be the actual low continuum source and \(D\) its remaining scalar threshold mass. Write

\[
x=P_b^{-1}\rho,\qquad y=P_b^{-1}g_b,
\qquad \mathfrak a_b(y)\ne0.
\]

The scalar mass functional is well-defined on these two vectors. Indeed their equations with \(P_b\) give scalar coordinates \(O(\sqrt e)\) at zero, because the actual source has coordinate \(O(e)\), or \(O(\sqrt e)\) after the constant addition, and \(K_b\) has scalar image \(O(e)\). Their scalar densities are integrable, and the other weighted coordinates are bounded at their square-root endpoints. This does not assert bounded scalar mass on all of \(\mathcal H_b\).

In the large-anchor limit, write \(\alpha_M\sqrt M\to\beta\). The low equation and threshold equation become \(A_bu=-\rho+12\beta g_b\) and \(\mathfrak a_b(u)=-D\). Adding the rank-one term gives \(P_bu=-\rho+\lambda g_b\), with \(\lambda=12(\beta+\langle g_b,u\rangle)\). Consequently,

\[
u=-x+\lambda y,\qquad
\lambda=\frac{\mathfrak a_b(x)-D}{\mathfrak a_b(y)}.
\]

Let \(\rho_H\) be the preprocessed background's exterior continuum numerator, let \(g_H\) have scalar coordinate \(\sqrt e\) on that exterior, and define the cross-band operator \(P_{HL}=Q_{HL}+12|g_H\rangle\langle g_b|\), with the same input weight as \(K_b\). There is no identity term between disjoint bands. The exact limiting exterior numerator is then

\[
q_H=\rho_H-P_{HL}x+\lambda(P_{HL}y-g_H).
\]

Thus the scalar threshold condition cancels the Sherman–Morrison denominator from this limiting response. The scalar large-input limit used here extends to every thermal variation norm: (8) bounds its scaled continuum numerator by \(C\sqrt e\), summable over all output spins after thermal weighting, and its direct and threshold atoms tend to zero. The low inverse is bounded at this fixed cutoff, so its solved seed converges in finite variation as well. These facts justify an ordinary limiting measure, not just a formal kernel expression.

Adding a positive constant modular function with coefficient \(t\) shifts \(\rho\) by \(t\sqrt2g_b\), \(x\) by \(t\sqrt2y\), and \(\lambda\) by \(t\sqrt2\). Its contribution cancels from both \(u\) and \(q_H\). The addition can make the finite remote anchor positive, but does not tune this limiting exterior continuum. The displayed response is conditional on \(\mathfrak a_b(y)\ne0\); the theta construction still handles positive atoms when the constant response vanishes. No pointwise sign of this response, or upper estimate sufficient at \(b=a/400\), has been established.

Complete independent review accepted the six-path synthesis and the subsequent threshold-compatible limit, including its nonzero-response hypothesis, finite-measure domain, thermal convergence and constant cancellation. The complete artifact check passed all 11 fixed input hashes, 96 Markdown files, 750 relative links, seven Python syntax checks and thirteen JSON parses; the six-file batch contains 412 relative links, and all 11 added heading links resolve. The explicit batch adds the operator proof note and updates the constructive cross-reference and four shared record files. Concurrent file ownership was released before staging. No fixed input, instruction, retained executable or saved numerical output changed. C remains unresolved.

## Thirtieth continuation: constant-response zero and reserve sign

The preceding turn made substantive progress in commits `3c4051b` and `fe735a1`. This continuation reread the complete entry and exact statement against a clean worktree, then pursued the actual proportional-cutoff response rather than treating operator positivity as a density-sign argument.

The [full constant-response theorem](low-band-kernel.md#constant-response-zero) removes an unproved genericity condition from the large-anchor formula. For each fixed spin set, rapidity coordinates continue the cutoff through the first quadrant to zero. Every nonzero-spin interval then has the same imaginary length \(i\pi/2\), with a bounded real reciprocal kernel. The continued operator is \(I\oplus(I+iT)\), and \(T\) is self-adjoint. This gives an invertible auxiliary point at which the normalized scalar response is \(-2+O(b)\). Analytic Fredholm continuation proves that the response cannot vanish identically on any physical spin interval. At each integer opening, the new input weights vanish and the operator has an invertible triangular limit, analytic in \(\sqrt{b-N}\). Its zeros therefore cannot accumulate at an opening either. The actual full-spin zero set is locally finite.

Thus cutoffs in \([a/400,a/200]\) can be chosen with both \(A_b\) invertible and \(\mathfrak a_b(P_b^{-1}g_b)\ne0\). The preassigned cutoff \(a/400\) still solves the signed equation for large \(a\), but is not shown to avoid this second zero set. No lower bound on the denominator, global sign or exterior positivity follows from its local finiteness. Two independent derivations and full-note reviews accepted the continued operator, mass domain and opening argument; the lead read and independently checked both complete derivations and the integrated proof.

The [finite constant-reserve test](gapped-continuous-reference.md#finite-constant-reserve-direction) gives a separate exact limitation. Applying the linear low-band repair to the modular constant alone produces a nonzero vacuumless direction at every finite permitted anchor: its scalar exterior numerator contains \(\sqrt2\sqrt e\), which an entire compact-repair numerator of order \(O(e)\) cannot cancel identically. For \(b>1/(4\pi)\), the thermal derivative forces zero signed mass against a strictly positive weight. A nonnegative anchor therefore requires a negative open continuum interval. Consequently arbitrarily increasing a finite-anchor constant reserve cannot preserve global positivity along that direction. When the constant response is nonzero, this is compatible with its zero thermal-variation limit at infinite anchor. It does not exclude a bounded useful reserve or another source. A separate reviewer independently accepted the full proof and its scope.

Final six-path synthesis review accepted both results after explicitly restricting the zero large-anchor limit to nonzero constant response. The scoped artifact check passed all 11 fixed input hashes, six Markdown files and 422 relative links; all nine added heading links resolve. Syntax and JSON checks also passed for the seven previously retained scripts and thirteen saved data files. The explicit batch updates two existing proof notes and four shared record files, excluding the concurrent cutoff-response note and remote-anchor certificate artifacts. No fixed input, instruction or previously retained executable or numerical output changed. C remains unresolved.

## Thirtieth continuation: exact cutoff response

Commit `fc069e3` records the completed constant-response batch. The concurrent [cutoff-response derivation](cutoff-response.md) now gives an exact evolution for the actual threshold-compatible continuum. If \(R=Q+12g\otimes g\), its ordinary Schur kernel is \(S=R-RP_b^{-1}R\), and its exterior source residual is \(\eta_r=r-RP_b^{-1}r_L\). For a fixed source, the Gram energy increment is a positive quadratic form; its derivative is \(\sum_{|j|<b}|\eta_r(b,j)|^2/w_j(b)\). These are squared responses, with no pointwise sign implication.

The threshold dual \(\zeta_b(p)=c_J-\mathfrak a_b(P_b^{-1}R_{Lp})\) is well-defined on regular response columns even though it has no Hilbert Riesz representative. With \(H_b=\mathfrak a_b(P_b^{-1}g_b)\ne0\), define \(T_b=S_b+\eta_g\otimes\zeta_b/H_b\). Exact bordered elimination gives \(q_B=q_b-T_{b,HN}(I_N+T_{b,NN})^{-1}q_{b,N}\), where \(N\) is the added band and both endpoint responses are nonzero. Its inverse criterion is exactly \(H_B/H_b\ne0\); no positivity or symmetry of \(I+T\) is used. Differentiating gives the actual boundary flow and the ordered Riccati identity for \(T\). Integer-spin openings have an explicit square-root increment, with both orientations counted; the positive-energy expansion is controlled through order \(b-n\). Crossing a required atom of mass \(m\) at \(p\) produces the separate exact numerator jump \(-mT_b(\cdot,p)\). Thus smooth cutoff formulas do not hide preprocessing changes.

At a small scalar cutoff, the actual moving-boundary column is \(T_b((e,0),(b,0))=\sqrt e/(2\sqrt b)+O_e(b)>0\), while each fixed nonzero-spin column equals \(-(16\pi^2/3)e\sigma_{-2}(|j|)b/\zeta(3)+O_{e,j}(b^2)<0\), including its weighted edge. A general cooperative-flow argument therefore fails its kernel-sign test. There is also an actual fixed-source failure: for threshold mass \(D>0\), the remote-anchor limit has scalar numerator \(\rho_0(e)-D\sqrt e/(2\sqrt b)+O(\sqrt b)\) on every fixed compact positive interval. It is negative for sufficiently small cutoff, at fixed central charge. Locally uniform convergence gives negativity for sufficiently remote finite anchors at each such cutoff. This order of limits does not constrain the successful \(M=2b\) construction or growing-charge proportional cutoffs.

The [actual proportional-cutoff source](cutoff-response.md#actual-proportional-cutoff-source) has also been retained with its full asymptotic justification. For fixed \(\kappa\in[1/400,1/200]\), its dominant weighted packet at \(e=\kappa a-t\), \(j=O(\sqrt a)\), is \(\frac12(1-e^{-2\pi\sqrt\kappa})^2\exp[4\pi a\sqrt\kappa-2\pi t/\sqrt\kappa-\pi j^2/(2\kappa^{3/2}a)]\). Full denominator estimates and polynomial theta preprocessing permit integration, yielding the exact Hilbert norm, total variation and scalar moment coefficients. The energy width stays fixed, and the normalized scalar correlation tends to zero before inversion. Neither statement controls the projected source or exterior sign. Independent review corrected the endpoint estimate to separate the theta \(O(b^2e)\) contribution from the vacuum-plus-pair bound, and limited the positivity claim to the leading Gaussian packet.

The lead independently read the full shape and endpoint derivations, reconstructed the threshold flow, bordered inverse, atom jump and both kernel signs, and accepted the fixed-source corollary and its finite-anchor passage. Complete-file review accepted the operator note. A separate full review accepted all source-packet constants and domination after the two stated wording corrections. The next sign estimate must use this actual packet and either its exact finite transfer or a suitable finite anchor; squared Gram control and an unprojected norm estimate do not close C.

Final independent seven-path synthesis review accepted the batch after retaining the positive-threshold hypothesis, restricting the squared Gram derivative to fixed sources, and assigning positivity to the Schur complement \(I+S\), not its kernel \(S\). The fixed-ratio packet and nonzero denominators are compatible: outside a countable union of rescaled zero sets, one real \(\kappa\in[1/400,1/200]\) works for every allowed charge in the sequence. No explicit or rational value is asserted. The scoped artifact check passed all 11 input hashes, seven Markdown files and 437 relative links, and all 11 added heading links resolve. Whole-unit syntax and JSON checks passed for the current eight scripts and fourteen data files, including the concurrently prepared certificate, which is excluded from this commit. The explicit seven-path batch adds the response note and updates two proof cross-references and four shared records; the remote-anchor and null-seed artifacts remain separate. C remains unresolved.

## Thirtieth continuation: certified remote-anchor edge

Commit `51dde7c` records the exact cutoff-response batch. The concurrent diagnostic has become an actual sign theorem, retained in the [remote-anchor edge proof](remote-anchor-edge.md), [certificate code](remote_anchor_edge_certificate.py) and [saved enclosure](remote-anchor-edge-certificate.json). At \(b=1/2\), the low band contains exactly the scalar sector, so the tested inverse is the full low-band inverse. Every scalar denominator is summed in its zeta Taylor coefficient. An Arb finite matrix inverse, a global cosine Taylor remainder and a Woodbury norm estimate certify the full infinite-dimensional inverse. Scalar mass is controlled through the bounded functional \(mK_b\) and the exact resolvent equations, without treating mass as bounded on \(L^2(dx/x)\). The edge functional likewise uses the full Ramanujan coefficient and an explicit remainder.

The normalized response satisfies \(-1.352<H_{1/2,2}<-1.351\), and both \(m(R_b\delta_b)\) and \(m(R_bg_b)\) are negative. The retained 26-term, 100-digit run has complete analytic response error below \(4.211\times10^{-23}\), with Arb rounding included in the certified interval. Its inverse bound is below \(415.052\). The lead independently audited the code and every bound, reran the preliminary calculation at a different order, and then reproduced the retained code's JSON exactly with its recorded source digest. Independent 24-term and higher-precision runs agree; the certificate is a rigorous enclosure, not a quadrature or eigenvalue estimate.

The actual source is essential to the conclusion. At this fixed cutoff, no theta atom lies strictly below the band. Its scalar continuum mass satisfies \(\mu_a\sim\pi\sqrt b\,a^{-3/2}e^{4\pi\sqrt{ab}}\), and its normalized measure converges weakly to \(\delta_b\). The continuous kernel maps this weak limit to total-variation convergence before inversion, and the resolvent identity gives the needed mass and exterior pairings. Meanwhile \(D_a/\mu_a\to0\). At output \(e=j=2\), the vacuum denominator-one numerator vanishes exactly; the complete remainder and censored pair have rate at most a polynomial times \(e^{2\pi\sqrt{1.2a}}=o(\mu_a)\). The certified negative response therefore dominates the complete background at the exact edge. Continuity gives an open negative interval, whose width may shrink with the parameters.

This failure persists for actual finite positive anchors with the quantifiers \(\exists M_0\ \forall\text{ fixed }M\ge M_0\ \forall\text{ sufficiently large allowed }a\). The scalar anchor coefficient is positive by the two certified mass signs and its large-input limit; the normalized finite-anchor edge tends to the certified remote response. Both low continuum and scalar threshold cancel exactly. The charge threshold may depend on \(M\), and the interval may depend on both \(a\) and \(M\). The theorem excludes this unreserved fixed-cutoff remote-anchor family, not other finite anchors, reserves or proportional-cutoff constructions. Complete independent analytic, code and integration reviews accepted these claims and corrected the low-measure wording to distinguish being carried by \(0<e<b\) from its support closure meeting \(b\).

Final independent eight-path synthesis review accepted the certificate batch after making the unreserved-family restriction explicit in the README as well. The scoped artifact check passed all 11 input hashes, six Markdown files, 438 relative links, eight Python syntax checks and fourteen JSON parses; all five added heading links resolve. The saved output exactly reproduces under its pinned dependency and matches the current source SHA-256. The batch adds the proof, executable certificate and numerical enclosure, updates the construction cross-reference and four shared records, and excludes the concurrent first-action extension and null-seed concentration note. The earlier executable and numerical artifacts, fixed input and instructions remain unchanged. C remains unresolved.

## Thirtieth continuation: cutoff-dependent null seed

Commit `c17c7f5` records the certified finite-anchor failure. A separate bounded investigation tested whether the existing null-seed conditioning argument could be strengthened by choosing the seed with the cutoff. Its complete [null-family and concentration proof](null-seed-concentration.md) is now retained. The scalar Mellin multiplier factors into a unitary order-one Hankel reflection and arithmetic dilation. The natural radial coordinate is \(e^{1/4}\); after the explicit scale change, its anti-invariant functions correspond to radial Fourier eigenfunctions in dimension four. Arithmetic dilation and its Möbius inverse are bounded on weighted spaces \(H_\delta\) for \(\delta>0\), with the same bounds on omitted tails. No unweighted dilation bound or conjugation of finite-band compressions is claimed.

Even Laguerre combinations give an explicit null family. Two linear conditions cancel the constant and square-root endpoint terms and imply the zero mass and zero half-Mellin moment needed for the ordinary full-spin Poincaré lift. Jaming's quantitative Fourier uncertainty theorem gives a tail lower bound \(e^{-C\sqrt b}\), uniformly in the chosen combination. Weighted arithmetic inversion transfers it to the actual null seeds. Mellin comparison between weights \(\pm1/4\), finite-degree Laguerre recurrences and one-dimensional Sobolev control then give \(T_b(f)\ge c b^{1/4}(N+1)^{-1/2}e^{-C\sqrt b}\|f\|\) for degree at most \(2N\). The proof also relates the full norm to the truncation norm used in the quasimode certificate.

Consequently, at \(b=a/400\), every choice with \(\log(N_a+1)=o(a)\) has absolute omitted-tail budget at least \(\exp[-o(a)]\) relative to its norm. The existing absolute-tail estimate cannot certify an \(e^{-\gamma a}\) residual that way. The actual integral residual can be smaller by cancellations, and neither a lower bound for that residual nor an inverse upper estimate is proved. The exact differential realization shows that this result includes cutoff-dependent even polynomial corrections to the original Bose null seed, rather than only a single fixed Gaussian.

Independent derivations and full-artifact reviews accepted the factorization, endpoint conditions, weighted transfer, degree estimate and differential normalization. The lead read both the temporary and retained full proofs, checked the truncation normalization, and directly inspected Jaming's arXiv `math/0612367v1` theorem on PDF page two, its Fourier convention and the four-dimensional ball scaling. This test narrows one conditioning mechanism without replacing the required actual-source or continuum-sign estimate for C.

Final independent six-path synthesis review accepted the batch without correction. The scoped artifact check passed all 11 input hashes, six Markdown files, 436 relative links, eight Python syntax checks and fourteen JSON parses; all six added heading links resolve. Every conclusion remains restricted to the absolute omitted-tail budget, including the differential family and truncation normalization. The explicit six-path batch adds the concentration proof, updates its kernel cross-reference and four shared records, and excludes the concurrent first-action extension. Fixed input, instructions and retained code and data remain unchanged. C remains unresolved.

## Thirtieth continuation: full first action of the boundary packet

Commit `16cf524` records the cutoff-dependent null-seed limitation. The final bounded investigation returns to the actual source at \(b=\kappa a\). Its [first-kernel-action derivation](cutoff-response.md#first-kernel-action) keeps the exact denominator-one vacuum packet, including both null factors. Full-denominator bounds, the censored pair and polynomial theta preprocessing show that the actual low measure differs from this packet by total variation at most \(Ca^L e^{2\pi a\sqrt\kappa}\). The joint kernel bound propagates that error to every output spin with \(|j|\leq e\leq C_1a\), at the same exponential rate. Its error rate lies below the evaluated Bessel-channel envelope; it does not give a relative error for the complete continued sum.

The proof first introduces an absolutely convergent auxiliary kernel and splits off its continued zeroth term. Exact spin Poisson summation then gives an outer continued denominator sum and an inner absolutely convergent coprime-frequency sum, with its inverse-residue phase and factor eight. Endpoint regularity is proved before applying Poisson summation. Growing denominators remain essential: near the edge \(e=j=\kappa a\), the frequency-one channel exists at every denominator, and its local mismatch tends to zero as that denominator grows. This mismatch gives no denominator-independent exponential suppression. Physical output spins remain integer; \(j=\lceil\kappa a\rceil\) realizes the stated limiting ratio.

One denominator-one, frequency-zero channel admits an exact disk Bessel expression. Both vacuum-null shifts survive in its leading coefficient. The resulting oscillatory asymptotic has an additive envelope error, including near its zeros, and is not automatically the leading Poisson channel. The full continued sum can have cancellations among residue phases, the zeroth term and growing denominators. A sharper uniform estimate of that sum is still missing, as are the threshold-compatible inverse response and the exterior continuum sign.

The lead independently read the complete temporary and integrated proofs and reconstructed the packet error, Poisson phase, Jacobian, disk coefficient, both null shifts and the Bessel prefactor. The cited DLMF 10.40.1 expansion and its sector condition were inspected directly. Complete independent integration review accepted (A1)–(A18), including the physical-spin qualification. A final prose clarification confines the denominator observation to the computed local mismatch. The result is retained in the existing response note, without a new route artifact or numerical experiment.

Final independent five-path synthesis review accepted the batch after two scope refinements. The needed uniform estimate is sharper than the available absolute bound, and the packet replacement error is compared only with the evaluated channel's envelope, without asserting a relative error for the complete sum. The complete unit check passed all 11 input hashes, 99 Markdown files, 806 relative links, eight Python syntax checks and fourteen JSON parses; all five added heading links resolve. The retained certificate's source digest still matches its saved output. The explicit five-path batch follows release of concurrent ownership and records the first-action proof and four shared summaries. Fixed input, instructions, code and numerical data remain unchanged. The continuation point is a cancellation-controlling estimate for the full continued sum and an actual-source inverse estimate; proportional-cutoff continuum positivity and the complete discrete integer problem remain unresolved.

## Thirty-first continuation: self-dual zero test

The previous continuation made substantive progress in five reviewed commits, ending at `a3d44c9`: constant-response control, exact cutoff transfer, a certified remote-anchor failure, null-seed concentration and the complete first-action representation. The worktree was clean at this continuation's start. The lead reread ENTRY.md and the complete statement and retained the complete-class objective. While the actual-source kernel investigation continues, an independent bounded audit tested a different proposed mechanism: exclude a violating gap by proving that the thermal partition function is zero-free near the complex self-dual locus. The following exact consequence tests whether direct vacuum dominance supplies that premise.

Suppose a hypothetical eligible sequence has \(a=(c-1)/12\to\infty\) and all nonvacuum shifted energies \(E=\Delta-a\ge\kappa a\), for fixed \(\kappa>0\). Put \(v_y=(1-e^{-2\pi y})^2\), \(v=v_1\), and

\[
F_a(y)=\sqrt y\,e^{2\pi ay}\left[v_y+M_a(y)\right],\qquad
M_a(y)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}.
\]

Thermal convergence makes this holomorphic on \(\Re y>0\), using the principal square root. The exact thermal identity \(F_a(y)=F_a(1/y)\) extends from real positive \(y\) to that half-plane. Define the finite positive canonical measure

\[
\nu_a=\frac1v\sum_\alpha d_\alpha e^{-2\pi\Delta_\alpha}
\delta_{E_\alpha/a}.
\]

The [exact first-moment identity](thermal-control.md) gives, with \(r=e^{-2\pi}\), \(b_0=1/(4\pi)\) and \(A_a=(a+b_0)v+2r(1-r)\),

\[
\int\left(x-\frac{b_0}{a}\right)d\nu_a(x)
=\frac{A_a}{av}=1+O(a^{-1}).
\]

Since \(x\ge\kappa\), the masses of \(\nu_a\), and hence \(M_a(1)\), are uniformly bounded. Positivity gives \(M_a(u)\le M_a(1)\) for \(u\ge1\). For fixed \(R>0\), set \(y_-=1-R/(2\pi a)>0\) and \(u=1/y_-\). Crossing gives the exponential-moment bound

\[
\begin{aligned}
\int e^{Rx}d\nu_a(x)
&\le\frac{F_a(y_-)}{v e^{2\pi a}\sqrt{y_-}}\\
&=\sqrt{\frac{u}{y_-}}e^{2\pi a(u-1)}
\frac{v_u+M_a(u)}v=O_{R,\kappa}(1).
\end{aligned}
\]

Here \(a(u-1)=R/(2\pi)+O_R(a^{-1})\). The same bound at a larger \(R\) gives uniform exponential integrability as well as tightness. Along any weakly convergent subsequence \(\nu_a\Rightarrow\nu\), it follows locally uniformly for complex \(z\) that

\[
f_a(z):=\frac{F_a(1+z/(2\pi a))}{v e^{2\pi a}}
\longrightarrow e^z+\int e^{-zx}d\nu(x).
\]

The scaled crossing map is exactly \(z\mapsto-z/(1+z/(2\pi a))\), so the limit is even. Thus the finite measure \(\delta_{-1}+\nu\) has an even bilateral Laplace transform. Uniqueness of Fourier transforms at imaginary \(z\) makes that measure equal to its reflection. Its positive part is supported in \([\kappa,\infty)\); therefore \(\nu=\delta_1\). For \(\kappa>1\) this is already impossible. For the relevant \(0<\kappa\le1\), every subsequential limit is the same, proving

\[
\boxed{\nu_a\Rightarrow\delta_1,\qquad
f_a(z)\longrightarrow2\cosh z\ \text{locally uniformly on }\mathbb C,
\qquad M_a(1)\longrightarrow v.}
\]

The canonical primary mass concentrates at \(\Delta/a\to2\), which is compatible with a near-C violating gap. This limit does not locate a state at \(\Delta/a\approx1\).

Each fixed simple zero \(z_k=i\pi(k+1/2)\) of \(2\cosh z\) attracts a unique zero \(z_{a,k}\) by Rouché's theorem on a small fixed disk; shrinking that disk gives \(z_{a,k}\to z_k\). Consequently

\[
y_{a,k}=1+\frac{i(k+1/2)}{2a}+o(a^{-1}),\qquad k\in\mathbb Z\text{ fixed}.
\]

For the exactly crossing-symmetric sequence, these zeros satisfy \(|y_{a,k}|=1\) for sufficiently large \(a\). Reality and crossing preserve zeros under \(y\mapsto1/\bar y\); in scaled coordinates this is \(z\mapsto-\bar z/(1+\bar z/(2\pi a))\). It takes \(z_{a,k}\) into the same small disk for large \(a\), so uniqueness forces the zero to be fixed by that involution. This statement neither controls \(k\) growing with \(a\) nor a fixed-size arc.

On a fixed nonzero arc \(y=e^{i\theta}\), \(0<|\theta|<\pi/2\), the absolute primary sum samples the real temperature \(\cos\theta<1\). The proved hot thermal law gives an absolute primary-to-vacuum envelope with logarithm \(2\pi a(1/\cos\theta-\cos\theta)+o(a)>0\). Thus that direct absolute estimate does not furnish a small complex remainder; a cancellation-based estimate would be additional work.

Multiplicity quantization alone does not exclude the local zero pattern. For integers \(N\to\infty\), take \(a_N=\log(N/v)/(4\pi)\), \(c_N=12a_N+1\), and one scalar primary \(h=\bar h=a_N\) with multiplicity \(N\), together with the stipulated vacuum. Its canonical measure equals \(\delta_1\) exactly and its scaled function is

\[
f_N(z)=\sqrt{1+\frac{z}{2\pi a_N}}
\left[e^z\frac{(1-e^{-2\pi-z/a_N})^2}{v}+e^{-z}\right]
\longrightarrow2\cosh z.
\]

This finite integer model satisfies the kinematic spectral conditions and reproduces the fixed-index zero asymptotics. It fails thermal S crossing: as \(y\downarrow0\), \(F_N(y)\sim N\sqrt y\), whereas \(F_N(1/y)\sim y^{-1/2}e^{2\pi a_N/y}\). It is not a modular spectrum, and no exact-circle property is asserted for its zeros.

Complex \(y\) continues both thermal chiral variables together; away from the real axis they are not a conjugate physical torus pair. Integer spin does not make this function periodic in \(\Im y\), since dimensions need not be integers. The conditional zeros therefore give no contradiction to physical positivity. This closes the tested direct vacuum-domination argument. A different complete-class restriction forbidding these zeros would still provide a possible gap-exclusion mechanism; none is established here. General complex-analytic methods and the full-class target remain open.

The investigator, lead and a separate mathematical reviewer checked the complete proof, including exponential uniform integrability, reflection uniqueness, the exact-circle argument and the integer comparison's nonmodularity. The fixed-arc envelope was checked against the retained thermal theorem. No numerical experiment is needed for these conclusions. The actual proportional-cutoff inverse and all-spin continuum sign remain the main construction questions.

Final independent four-path integration review accepted the complete retained proof and summaries. The lead further clarified the logical scope: direct vacuum dominance does not establish the required zero-freeness, while an additional complete-class restriction on these conditional zeros remains possible. The scoped check passed all 11 input hashes, four Markdown files, 426 relative links, eight Python syntax checks and fourteen JSON parses; both added heading links resolve. This explicit four-path batch preserves the concurrent scalar-action and source-Riesz integrations. Fixed input, instructions, code and numerical output remain unchanged. C remains unresolved.

## Thirty-first continuation: complete scalar first action

Commit `5238a47` records the bounded self-dual-zero test. The construction investigation has meanwhile obtained a controlled first action for the actual source at proportional cutoff. The lead and an independent derivation found that scalar output admits an exact Ramanujan reduction, avoiding any truncation of the continued denominator sum. The complete [scalar first-action proof](cutoff-response.md#full-scalar-first-action) is retained in the existing response note.

Writing \(\mathcal R_J(t)=\sum_c c_c(J)[\cos(t/c)-1]/c\), the exact cosine-product identity gives \(Q_{0J}=\mathcal R_J(t_+)+\mathcal R_J(t_-)\). For nonzero \(J\), finite divisor reindexing produces \(|\mathcal R_J(t)|\le C d(|J|)\log(2+|t|)\). For \(J=0\), the elementary discrepancy \(\sum_{c\le X}\phi(c)/c=6X/\pi^2+O(\log(2+X))\), a split at \(X=\sqrt{|t|}\) and Stieltjes integration give \(\mathcal R_0(t)=-3|t|/\pi+O(\sqrt{|t|}\log(2+|t|))\). Thus the full scalar kernel has leading term \(-12\sqrt{eE}\), with an explicit smaller error. No arithmetic hypothesis about cancellation of Möbius sums is used.

For the actual boundary packet, Gaussian domination and \(\sum_{n\ge1}d(n)e^{-\gamma n^2/a}=O(\sqrt a\log a)\) control all nonzero input spins with only a logarithmic divisor loss. The scalar packet mass is \(O(e^{S_a}/a)\). The proof includes every input endpoint and the exponentially smaller complementary region. Replacing the packet by the actual preprocessed measure, together with its exact scalar moment \(m_a\), costs only a polynomial times \(e^{S_a/2}\). Consequently, uniformly on \(0\le e\le Ca\),

\[
q_{K\nu_a,0}(e)=-12\sqrt e\,m_a
+O\!\left(e^{S_a}a^{-1/2}\log^2(2+a)\right),
\qquad m_a\sim\frac{A_\kappa}{2\pi\sqrt a}e^{S_a}.
\]

The full scalar \(K\)-action is therefore strictly negative on every fixed macroscopic positive output interval for sufficiently large allowed charge. Its exponential rate equals the source rate, so a fixed exponential improvement for that entire action is impossible. The known rank-one correction cancels this leading term exactly. The remaining scalar \(R\)-action is smaller by \(O(a^{-1/2}\log^2a)\), and \(P_b\) acts as identity to vanishing relative error on the source's fixed scalar boundary strip. Neither conclusion estimates \(P_b^{-1}\rho_L\), the threshold quotient, or the sign of the solved exterior continuum. Nonzero output spins remain essential.

Reciprocity also makes the earlier large-scalar-anchor limit quantitative locally: its normalized scalar error is \(O(M^{-1/4}\log M)\), and each fixed nonzero-spin error is \(O_j(M^{-1/2}\log M)\). These follow from the same kernel estimates and do not specify an effective anchor threshold. The separate uncut Abel calculation remains temporary: its fixed-channel reciprocity does not justify the nonuniform regulator and denominator interchange, so it supplies no complementary-tail identity or nonzero-output bound.

The lead independently checked the full temporary and retained derivations. A separate complete mathematical review accepted (B1)–(B18), and complete integration review accepted the exact moment, uniform scalar range, boundary-strip consequence and local anchor rates. Earlier summaries were updated to distinguish the controlled scalar sum from the unresolved nonzero-output sum. This is a source-specific full-kernel estimate, with the remaining inverse and complete-class gaps kept explicit.

Final independent five-path synthesis review accepted the scalar-action batch after restricting the opening negativity statement to fixed macroscopic positive scalar intervals; the action vanishes at the scalar origin. The scoped check passed all 11 input hashes, five Markdown files, 436 relative links, eight Python syntax checks and fourteen JSON parses; all five added heading links resolve. The explicit batch updates the response proof and four shared records, excluding the concurrent source-Riesz integration. Fixed input, instructions, code and numerical data remain unchanged. C remains unresolved.

## Thirty-first continuation: actual-source inverse criterion

Commit `5558791` records the full scalar first-action estimate. An independent inverse investigation tested whether the positive canonical Gram representation could supply a finite global evaluation vector for the actual vacuum-induced source. Its [complete local and global analysis](low-band-kernel.md#actual-source-gram-representation) is retained in the existing kernel note, together with an exact finite-column expression for the source. The construction and the complete-class target remain unchanged.

The consistent finite-band Gram forms define a Hilbert completion of compact energy tests. At a fixed band, strict positivity gives a closed inclusion range and the unique minimum Riesz lift \(E_bP_b^{-1}r_b\), of squared norm \(J_b(r)=\langle r_b,P_b^{-1}r_b\rangle\). A single global lift exists exactly when these norms remain bounded as the band increases with one fixed source and frozen preprocessing. For the actual preprocessed reference continuum at each fixed sufficiently large \(a\), they do not: the scalar bump \(\sqrt e\,\psi(e-R)\) has Gram norm squared at most \(\int\psi^2+12\), because \(Q_{00}\le0\). Its source pairing grows without bound by the positive baseline tail and the \(O(\sqrt e)\) compact-preprocessing bound. This is independent of a spectral continuation prescription. It also persists after a finite constant reserve. It does not estimate amplification relative to the source size or rule out a useful lift at one proportional cutoff.

The formal censored-feature test was separately completed. An elementary Hecke averaging contraction gives \(|\rho_u(n)|\le d(n)\sqrt n|\rho_u(1)|\). Normalization, the enclosing cusp strip and \(|K_{ir}|\le K_0\) give a uniform positive lower bound on \(|\rho_u(1)|\). Along infinitely many even Maass forms, the coherently continued vacuum spin-one pair has feature magnitude at least \(2|\rho_u(1)|\sinh(\pi r)\). The censored pair grows only as \(e^{\theta r}\), \(\theta=\arccos(1/31)<\pi/2\), on the standard upper or lower continuation without extra winding; finitely many uncensored preprocessing atoms have bounded cosine factors at fixed source. Thus the positive cusp-feature norm diverges. This diagnoses the naive assignment, while the translated-bump argument excludes every globally bounded representative of the actual continuum functional. Neither argument excludes finite-band inversion or a separately justified regularized representation.

The remaining local quantities are explicit. Cauchy–Schwarz bounds the exterior correction by \(\sqrt{D_b(z)J_b(r-\lambda g)}\), with \(D_b(z)=\langle R_{Lz},P_b^{-1}R_{Lz}\rangle\), while the threshold quotient retains its regular mass-domain requirement. More directly, if \(\delta=(P_b-I)r\),

\[
J_b(r)=\|r\|^2-\langle r,\delta\rangle+J_b(\delta),
\qquad
\|P_b^{-1}r-r\|_{P_b}^2=J_b(\delta).
\]

The new scalar boundary-strip calculation controls only the scalar component of this defect. The full dual Gram energy remains to be estimated; ordinary smallness of one first-action component cannot supply it. A cutoff-dependent lift or an approximate lift with controlled dual defect is still available as a concrete source-specific target.

Finally, expanding the rank-one part in the exact threshold kernel cancels every scalar input factor \(g(p)\). The resulting expression is entire in input energy for each fixed spin, including after the threshold functional is applied on its admitted mass domain. With the actual finite list of four vacuum rows, two censored-pair rows and negative positive-energy low-theta atoms, the solved exterior numerator is

\[
q_b(z)=\sum_i m_iT_b(z,p_i)+\frac{6\eta_{g,b}(z)}{H_b}.
\]

The separate \(+6\) is the original threshold mass of \(6\Theta\); it is not included among the positive-energy atoms removed by preprocessing. This formula uses entire kernel continuation at the censored inputs and agrees with the existing atom-subtraction jump. It neither continues a divergent positive feature sum term by term nor supplies an exterior sign.

The lead read the complete temporary and retained proofs and independently rederived the minimum lift, translated-bump bound, Hecke normalization, finite-column cancellation and defect identity. The lead also directly checked DLMF 10.32.9 and Lindenstrauss–Venkatesh `math/0503724v1`, page two and §2 Proposition 2, for the integral representation and infinite even cusp sequence. Independent full proofs were accepted, with the continuation branch, frozen-preprocessing limit and separate scalar threshold kept explicit. The global obstruction applies to the source factor; the uncensored exterior-column factor needs its own estimate.

Complete independent mathematical and durable integration reviews accepted R1–R22, including its use of the scalar estimate B1–B18. A separate five-path synthesis check accepted the shared summaries; the source-only global obstruction and the independently unestimated exterior-column factor remain distinguished. The full unit check passed all 11 fixed input hashes, 99 Markdown files, 822 relative links, eight Python syntax checks and fourteen JSON parses; all seven added heading links resolve. The explicit five-path batch follows release of concurrent file ownership and updates the existing kernel note plus four shared records. It adds no route note, code or data and preserves all fixed input and instructions. The next required construction estimate is the actual finite-band dual defect energy together with the threshold and nonzero-output controls. No complete-class proof or admissible fixed-margin counterexample has been established.

## Thirty-second continuation: null-direction source test

Commit `2671c5e` leaves the actual finite-band dual defect as the inverse target. The lead reread ENTRY.md in full and assigned independent investigations of that energy and of nonzero output spins. In parallel, the lead tested how the already proved full-spin null direction couples to the actual source. The [complete calculation](low-band-kernel.md#complementary-tail-gram-bound) is retained in the existing kernel note as (N18)–(N23).

For the fixed Bose-derived scalar null seed, the leading tail is \(-A^5E^{5/2}e^{-A\sqrt E}/(32\pi)\), \(A=2\pi\sqrt2\). Its zero scalar moment makes it a null vector of the full positive Gram form as well. Absolute scalar pairings prove that the Gram energy of the low restriction equals that of the omitted tail. Applying the complete scalar kernel remainder, rather than the earlier residual-norm bound, bounds that energy by \(C b^{9/2}\log(2+b)e^{-2A\sqrt b}\). Thus \(P_b^{-1}\) has norm at least a constant times \(b^{-9/2}e^{4\pi\sqrt{2b}}/\log(2+b)\). The statement concerns the positive compression and does not transfer this sharper exponent to the rank-one-subtracted inverse by form comparison alone.

The actual scalar packet gives an eventually negative overlap asymptotic to \(-A_\kappa A^5\kappa^2 a^{3/2}e^{S_a-A\sqrt{\kappa a}}/(64\pi^2)\). Its normalized magnitude is exponentially small in \(\sqrt a\). Squaring that overlap and using the tail-energy upper estimate produces \(J_b(\rho_L)\ge c_\kappa e^{2S_a}/(a^{3/2}\log(2+a))\); the subexponential factors cancel. This certified lower bound is below the ordinary source-norm scale, so the fixed test does not presently certify source amplification. Because the denominator was bounded only from above, the calculation does not exclude a larger actual Rayleigh quotient or supply any inverse upper estimate.

Independent full mathematical review rederived every constant and tail power. The retained proof corrects the asymptotic equality symbol and specifies that the omitted tail has unbounded support in its scalar weighted space; no bounded operator on an unbounded band is invoked. The actual defect energy, threshold quotient, nonzero-output first action and repaired continuum remain separate open targets. This batch uses the existing kernel proof and shared records while the other investigations remain temporary; it introduces no new route, executable or numerical data.

Independent five-path integration review accepted the proof and summaries; final clarity edits define the source exponent at its new first use and identify the earlier residual bound explicitly. The scoped check passed all 11 input hashes, five Markdown files, 455 relative links, eight Python syntax checks and fourteen JSON parses; all six added heading links and whitespace passed. The explicit five-path commit excludes concurrent temporary work and preserves fixed input and instructions. C remains unresolved.

## Thirty-second continuation: microscopic actual defect

Commit `a5f175c` records the null-direction test. The independent actual-source investigation obtained a different result at microscopic scalar output \(e=x/a\), now retained in the [existing kernel note](low-band-kernel.md#microscopic-scalar-scale) as (R23)–(R35). The source is the prescribed preprocessed censored-pair reference; no additional independently growing reserve is included.

At fixed \(\kappa\in[1/400,1/200]\), the normalized exact defect tends to \(C_\kappa[\cos(4\pi\sqrt{\kappa x})-1]\), with \(C_\kappa=A_\kappa\kappa^{1/4}/(\sqrt2\pi)\). The same limit holds for the first Gram action because the original scalar source at \(e=x/a\) is only polynomially large. Thus the first action is negative on every fixed compact \(x\)-interval avoiding the cosine zeros, despite being asymptotically equal to the input in the fixed upper boundary strip. These are different output scales, and neither statement determines the solved continuum.

The proof retains every input spin and denominator. Gaussian packet Riemann sums on each residue class give equal limiting mass; every nontrivial Ramanujan residue average vanishes. The complete denominator tail is uniformly bounded by \(8\pi^2\kappa X/N\) on \(0\le x\le X\), so the surviving denominator-one profile is justified after the full summation. Total-variation replacement transfers it to the actual source; the rank-one contribution is smaller by \(a^{-1/2}\) on this scale. The original scalar threshold atom remains separate.

Testing the full positive operator with scalar functions \(F(ae)\) gives \(a e^{-2S_a}J_b((P_b-I)\rho_L)\to\infty\). The cosine profile has squared integral growing as \((3/2)\log M\) against \(dx/x\); each compact test interval is fixed before the charge limit. No rate or growing-window interchange is claimed. This lower bound excludes the proposed \(O(e^{2S_a}/a)\) scale, while leaving comparison with the full source norm \(e^{2S_a}/\sqrt a\) unresolved.

The same local limit makes the ordinary scalar defect norm larger than the scalar input norm by a diverging factor. Its entire-band upper bound nevertheless is \(O(e^{2S_a}\log^5(2+a)/a)\) after squaring: use the quadratic kernel estimate below \(1/a\) and the complete scalar bound (B17) above it. Hence the scalar defect divided by the full source norm tends to zero. This establishes an ordinary-norm scalar estimate while retaining the missing dual upper estimate and nonzero-spin control.

The author, lead and separate reviewer independently reconstructed the full microscopic limit, residue normalization, denominator tail, scalar-origin treatment, variational scaling, fixed-interval exhaustion and scalar norm corollary. The lead also read the complete retained R23–R35. This is an actual-source result, not an inference from generic inverse conditioning. The batch updates the existing kernel proof and shared records and excludes the concurrent nonzero-output investigation.

Complete independent five-path integration review accepted the retained proof and synthesis without correction. The scoped check passed all 11 fixed input hashes, five Markdown files, 461 relative links, eight Python syntax checks and fourteen JSON parses; all seven added heading links and whitespace passed. The explicit batch changes the existing kernel note and four shared records, preserving concurrent temporary work and all fixed input, instructions, code and data. C remains unresolved.

## Thirty-second continuation: fixed nonzero output spin

Commit `6c50ffe` records the microscopic actual defect. The independent first-action investigation has now extended the complete scalar result to each fixed nonzero output spin at macroscopic energy. The [full proof](cutoff-response.md#full-first-action-at-fixed-nonzero-output-spin) is retained in the existing response note. For fixed \(j\ne0\), uniformly on compact positive ranges of \(e/a\), the actual preprocessed source satisfies \(q_{K\nu_a,j}(e)=q_{R\nu_a,j}(e)=O_j(e^{S_a}a^{-1/4})\). Every input spin, denominator and continued zeroth coefficient is included.

The exact vacuum packet has a Gaussian approximation with total-variation error \(O(e^{S_a}a^{-3/2})\). The proof retains an integrable polynomial Taylor remainder and uses the even product of the two vacuum-null factors, whose linear spin terms cancel. The full fixed-output kernel costs at most \(O_j(a)\) on the band; energy collapse and phase linearization add only \(O_j(e^{S_a}\log(2+a)/\sqrt a)\). This polynomially accurate reduction is adequate for the stated power saving; it makes no exponential-cancellation inference from a local Gaussian.

For the central Gaussian sum, the auxiliary compact seed's canonical modular completion has size \(O_j(\sqrt N)\) at height \(1/N\). Annular Fourier multipliers divide by \(K_0\) only on fixed compact annuli and have uniformly bounded integral kernels. Its complete higher-order Fourier remainder remains \(O_j(1)\) per coefficient; retaining it gives the central sum bound \(O_j(X^{3/2})\), \(X=\sqrt a\). This step does not import a conjectural Kloosterman-zeta estimate.

For the higher-kernel Gaussian sum, Poisson summation splits an oscillatory cosine branch from a symmetric shifted branch. Reciprocity makes the denominator phase periodic modulo each nonzero frequency \(n\), with mean \(c_{|n|}(j)/|n|\) and partial-sum discrepancy \(O(|n|)\). Its mean contributes \(O_j(\log^2X)\), and the integrated variation contributes \(O_j(\log X)\). The shifted branch is absolutely \(O_j(\log X)\) after its exact second difference is preserved. Finitely many resonant frequencies retain the discrete lower cutoff \(c\ge1\); no singular comparison integral is inserted. Restoring the Poisson factor gives \(O_j(X\log^2X)\), with full grouped convergence proved.

The boundary-strip consequence is \((P_b\rho_L)_j(b-t)/\rho_{L,j}(b-t)=1+O_j(a^{-1/4})\), for bounded \(t\ge0\). Together with the scalar result, this applies to every fixed finite set of output spins. It does not cover growing spins in the Gaussian bulk or at the physical edge, the full ordinary or dual defect norm, the threshold quotient, or the solved continuum sign. The next step requires control in those growing ranges and an actual inverse upper estimate.

The lead independently read and rederived the complete central lemma, actual-source reduction and reciprocal higher-sum proof. Separate mathematical review checked the latter proof, including exact resonances. Integration explicitly states that the vacuum-null product, rather than its individual factors, has the improved even Taylor remainder. The batch updates existing proof and synthesis records, with no new route, executable or numerical output.

Independent complete-file and six-path synthesis reviews accepted C1–C33 without further correction. Final wording compares the first action with its exponential source scale and confines the kernel-note defect reference to the low band. The full unit check passed all 11 fixed input hashes, 99 Markdown files, 839 relative links, eight Python syntax checks and fourteen JSON parses; all seven added heading links and whitespace passed. The explicit six-path batch follows release of concurrent file ownership and preserves all fixed input, instructions, code and data. A concrete continuation is to track output-spin dependence in the Gaussian reduction, reciprocal mean and central auxiliary estimate; the combined growing-spin theorem and source-specific inverse upper bound have not been established. C remains unresolved.

## Thirty-third continuation: full Gaussian spin range

Commit `b8c640b` leaves a concrete growing-spin first-action target. The lead reread ENTRY.md in full and continued that calculation alongside an independent actual-source inverse investigation. The [complete extension](cutoff-response.md#full-first-action-through-the-gaussian-spin-range) is retained in the existing response note as (D1)–(D37). It proves a uniform bound for every integer \(|j|\le L\sqrt a\), at macroscopic output energy, for each fixed \(L>0\). The actual source is the prescribed preprocessed censored-pair reference, without an independently growing reserve.

The Gaussian reduction must retain spin weights when the output spin grows. Its total-variation error after multiplication by \(1+|J|/\sqrt a\) is \(O(e^{S_a}a^{-3/2})\). The complete kernel then costs at most \(C_La(1+|J|/\sqrt a)\) in the Gaussian output range. Energy collapse costs \(O(e^{S_a}\log(2+a)/\sqrt a)\). The two exact phases have uniform linearization error \(O((J^2+j^2)/a)\), whose Gaussian input average is bounded. The continued central coefficient remains intact throughout.

Tracking every output-spin occurrence in the earlier reciprocal proof gives a complete higher-kernel bound \(C_LXd(|j|)\log^2(2X)\), \(X=\sqrt a\), for \(1\le|j|\le LX\). The periodic mean uses the exact divisor formula for the Ramanujan sum. Its discrepancy and oscillatory variation remain uniform, and the shifted branch retains its symmetric second difference and the discrete lower denominator cutoff at exact resonance. The elementary bound \(d(j)\le C|j|^{1/4}\) makes this remainder smaller than the final central contribution.

The lead developed a stronger central estimate from one fixed auxiliary modular completion \(F_1=\mathcal P_{1,1}\). The finite-modulus Weil bound gives its complete higher-order kernel size \(O(E^{1/4}\log(2+E))\), and hence Fourier remainder \(O(N^{-1/4}\log(2+N))\) on \(|n|\asymp N\) at height \(1/N\). This uses \(\gcd(n,1,c)=1\), preserves both signs and every denominator, and makes no assertion about cancellation in the central zeta coefficient. The versioned source is Blomer–Man, `arXiv:2208.01295v2`, page one, equations (1.1)–(1.2), directly inspected by the lead and a separate reviewer.

For \(s>1\), modularity and the cusp bound majorize \(|F_1|\) by a constant times \(E_s^{1/(2s)}\). Positivity of \(E_s\), its exact Hecke eigenvalue and Jensen's inequality give a smaller average on each rational progression. An annular multiplier selects coefficients divisible by \(m\) and divides by \(K_0\) only on a fixed compact annulus. Including the Weil remainder yields contributions \(Ym^{-1/(2s)}\) and \(Y^{5/4}m^{-1}\log(2+Y)\), valid for every \(Y>0\). The small-\(Y\) summation is included.

Selberg's divisor identity transfers this to arbitrary nonzero output spin. At \(s=1+\epsilon\), the progression constant grows at most as \(\epsilon^{-1}\). Choosing \(\epsilon=1/\log(2+|j|X)\) after establishing the bound gives

\[
\left|\sum_{J\ne0}Z_{j,J}(1/2)W(J/X)\right|
\le C_W\left(X\sqrt{|j|}+X^{5/4}|j|^{1/4}\right)
\log(2+|j|X)
\]

for every nonzero integer \(j\), \(X\ge1\), and Schwartz weight \(W\). No value of the Eisenstein series at its pole is used. Negative output spin follows by arithmetic symmetry and reflection of the weight, without imposing parity on a physical spectrum.

Combining the estimates gives \(|q_{R\nu_a,j}(e)|\le C_Le^{S_a}a^{-1/4}\log(2+a)\), uniformly in the Gaussian spin range and on compact positive \(e/a\) intervals. Scalar output uses the earlier stronger rank-one cancellation; the uncorrected scalar \(K\)-action retains its nonzero leading term. The positive source profile is bounded below by a constant times \(e^{S_a}\) on each fixed upper boundary strip. Hence \((P_b\rho_L)_j(b-t)/\rho_{L,j}(b-t)\) approaches one uniformly for \(|j|\le L\sqrt a\), \(0\le t\le T_0\), with error \(O_{L,T_0}(a^{-1/4}\log(2+a))\). The full defect norm, physical edge, inverse, threshold and solved continuum remain unresolved.

The lead read every line of the retained proof and independently rederived the source reduction and higher-sum estimates. Separate complete mathematical reviews accepted the central progression and Weil proofs; two reviewers accepted the full durable D1–D37, including convergence, the one-log optimization and boundary ratio. Final wording distinguishes the rank-one-corrected scalar action from \(K\). The batch updates the existing response proof and four shared records, excluding the concurrent actual-source Rayleigh integration in the kernel note. It adds no route note, executable or numerical output and preserves fixed input and instructions.

Independent five-path synthesis review accepted the final summaries after making the macroscopic energy range explicit in the README and naming \(P_b\rho_L\) in the boundary-strip positivity statement. The scoped check passed all 11 fixed input hashes, five Markdown files, 458 relative links, eight Python syntax checks and fourteen JSON parses; all six added heading links and whitespace passed. The explicit five-path batch preserves the concurrent kernel integration. C remains unresolved.

## Thirty-third continuation: actual-source Gram Rayleigh estimate

Commit `acde4ff` records the uniform Gaussian-spin first action and the global central arithmetic bound. The lead used the latter to control the quadratic first action of the actual source, including all of its spin components. The [complete proof](low-band-kernel.md#actual-source-gram-rayleigh-estimate) is retained in the existing kernel note as (R36)–(R49), after full independent reconstruction and a separate global higher-sum audit. The source remains the prescribed preprocessed censored-pair reference, without an independently growing reserve.

Writing \(X=\sqrt a\), the weighted Gaussian variation estimate gives source mass \(O(e^{S_a}/X)\), first spin moment \(O(e^{S_a})\), and corresponding error moments \(O(e^{S_a}/X^3)\), \(O(e^{S_a}/X^2)\). The complete kernel bound \(C(|jJ|+X^2)\) then permits replacement in both variables with error \(O(e^{2S_a}/X^2)\). Using the worst pointwise kernel bound would lose this conclusion. Both energy derivatives cost only \(O(\log(2X))\) on the central input region, and both Gaussian deficit moments are \(O(e^{S_a}/X)\), so collapse to \(e=E=b\) costs \(O(e^{2S_a}\log(2X)/X^2)\).

At the collapsed energies, the two real phases are \(4\pi b\) and \(2\pi(j+J)\), up to \(O((j^2+J^2)/a)\). The double Gaussian average controls this error. Only after passing to that real model are the Gaussian sums extended to every integer pair; no nonphysical square root of the original kernel is introduced. The central coefficient remains unchanged. The global arithmetic theorem makes the double central sum \(O(X^{5/2}\log(2X))\).

The proof also extends the full higher-sum estimate to every nonzero output spin, with explicit bound

\[
|H_j(X,4\pi b,1)|
\le CX\left[d(|j|)\log^2(2X)
+(1+j^2/X^2)\log(2X)\right].
\]

The reciprocal phase adds at most \(C|j|/X^2\) before the outer Poisson factor. The shifted Gaussian second difference has the controlled factor \(1+j^2/X^2\), including arbitrarily large \(j\). Grouped absolute convergence, both reciprocal signs and the exact integer resonance are retained. The Gaussian divisor mean makes the nonzero-output double sum \(O(X^2\log^3(2X))\). The scalar row must be handled separately: the exact Ramanujan representation gives \(H_0=O(X^2)\). Applying a divisor formula with \(d(0)\), or using a crude \(O(X^3)\) scalar estimate, would invalidate the claimed saving.

After restoring both packet masses and the exact scalar rank-one moment, the result is

\[
|\langle r,(P_b-I)r\rangle|
\le C e^{2S_a}a^{-3/4}\log(2+a),
\qquad r=\rho_L.
\]

Thus the full-source Gram Rayleigh quotient is \(1+O(a^{-1/4}\log(2+a))\). With \(\delta=(P_b-I)r\), the exact inverse identity becomes \(J_b(r)=\|r\|^2+J_b(\delta)+o(\|r\|^2)\). The mixed term is now estimated at a smaller scale than the source's squared norm. Consequently the inverse-energy ratio tends to one exactly when the dual defect energy divided by the source's squared norm tends to zero. Positive-operator Cauchy–Schwarz supplies the additional lower bound \(J_b(r)\ge\|r\|^2/[1+Ca^{-1/4}\log(2+a)]\), with no upper bound on the inverse.

The microscopic lower bound \(a e^{-2S_a}J_b(\delta)\to\infty\) does not decide that ratio, since the full source's squared norm is of order \(e^{2S_a}/\sqrt a\). The concrete next target is an upper estimate for the actual finite-band dual defect energy, followed by the threshold quotient and exterior response columns. The physical edge and solved continuum remain unresolved. No statement here implies a positive proportional-gap spectrum or a discrete integer completion.

The lead wrote the complete temporary proof and read the full retained R36–R49. An independent investigator reconstructed the entire argument, and a separate reviewer checked the all-spin higher bound, scalar isolation and convergence. Integration expands those estimates into a complete Poisson and reciprocity proof. The low-band qualification is explicit when identifying the first action with the Hilbert-space defect. The restricted scalar-only exterior lift obstruction investigated in parallel remains temporary because it supplies no upper bound for the full-source dual energy. This batch updates the existing kernel proof and four shared records, with no new route note, executable or numerical output.

Complete durable and independent five-path synthesis reviews accepted R36–R49 and the shared record. Final log wording states the deficit moments explicitly and consistently distinguishes squared source norm from norm and dual defect energy from the defect itself. The full unit check passed all 11 fixed input hashes, 99 Markdown files, 848 relative links, eight Python syntax checks and fourteen JSON parses; all nine added heading links and whitespace passed. The explicit five-path batch follows release of concurrent file ownership and preserves all fixed input, instructions, code and data. C remains unresolved; the next inverse estimate is the full-source dual defect upper bound.

## Thirty-fourth continuation: actual-source amplification

Commit `8754819` leaves the dual defect energy as the actual-source inverse target. The lead reread ENTRY.md in full, classified the preceding turn as progress, and assigned independent upper- and lower-bound investigations. The resulting [full-spin thermal null theorem](low-band-kernel.md#thermal-null-test-and-actual-source-amplification) changes that target: both \(J_b((P_b-I)\rho_L)/\|\rho_L\|^2\) and \(J_b(\rho_L)/\|\rho_L\|^2\) diverge, uniformly for \(\kappa\in[1/400,1/200]\). Thus a bounded-amplification estimate on this scale is false for the prescribed preprocessed source. This is an actual-source conclusion, beyond the earlier generic conditioning and fixed scalar-null tests.

An independent investigator found angularly averaged thermal S-crossing null vectors. The lead and a separate reviewer independently obtained their exact canonical proof: apply the spatial crossing functional directly to the ordinary primary expansion of each fixed uncensored Poincaré completion. Its direct coordinate and full induced kernel cancel by modularity after a balancing height removes the scalar value at zero. That value multiplies the explicit seed threshold atom. Each thermal crossing has zero scalar half-moment separately, so the rank-one Gram correction also vanishes. Exponential energy decay and integrable spin endpoints justify the full null identity and complementary-tail Gram equality without continuing divergent spectral feature sums.

Use the periodized Gaussian angular weight with Fourier coefficients \(W_j=e^{-\gamma_\kappa j^2/a}\). Scale a finite set of original heights \(y_i\in(1/2,3/4)\) by \(c_i e^{2\pi y_i b}/\sqrt{y_i}\), and balance the scalar origin at \(y_*=4/5\). On the full period interval all transformed heights exceed \(4/5\). The exact null vector's high restriction therefore has leading profile \(W_jF(E-b)\), \(F(t)=\sum_i c_i e^{-\alpha_i t}\), \(\alpha_i=2\pi y_i\), and an exponentially smaller tail remainder. Its scalar value at zero is canceled exactly despite the exponentially large scaling coefficients.

The complete double Gaussian estimate extends to these signed high tails and their mixed pairing with the actual low source. Before decreasing high energy to \(b\), retain \(|j|\le b/2\); the omitted spin region has exponentially small moments. Both energies can then be collapsed within the physical cone. The continued central double sum is \(O(X^{5/2}\log X)\), and the full higher double sum is \(O(X^2\log^3X)\), with its scalar row separate. The tail Gram energy is asymptotic to its ordinary squared norm. The mixed source–tail Gram term is smaller than the ordinary source–low-null overlap; that step requires the full kernel estimate and cannot be obtained from positivity alone.

For the ordinary overlap, the global algebraic Gaussian variation error would be insufficient against the large low restriction of the test. The proof first uses the exponentially accurate actual-source replacement by the exact vacuum packet, then integrates its pointwise Gaussian error with the thermal weight retained. The scaling error is polynomial times \(e^{S_a/2+\alpha_{\max}b}=o(e^{S_a}/\sqrt a)\). The effective energy decay is \(\lambda_\kappa-\alpha_i>0\), including on the complementary regions after the exact endpoint estimates. This yields the finite-test lower bound

\[
\liminf_{a\to\infty}\frac{J_b((P_b-I)\rho_L)}{\|\rho_L\|^2}
\ge\frac{2\lambda_\kappa\left|\sum_i c_i/(\lambda_\kappa-\alpha_i)\right|^2}
{\|\sum_i c_i e^{-\alpha_i t}\|_{L^2(0,\infty)}^2}.
\]

The lead recognized that the functional in the numerator is unbounded on the finite exponential span. A bounded functional would be represented by an \(L^2\) Laplace transform on the positive half-plane, which cannot have the forced pole at \(z=\lambda_\kappa\). Independent reviews accepted this argument in full. A separate reviewer also found the exact finite certificate: for \(\mathsf G_{ij}=1/(\alpha_i+\alpha_j)\), \(v_i=1/(\lambda_\kappa-\alpha_i)\), the choice \(c=\mathsf G^{-1}v\) gives quotient \(\prod_i[(\lambda_\kappa+\alpha_i)/(\lambda_\kappa-\alpha_i)]^2-1\). The lead independently checked the augmented Cauchy determinant and Schur complement. The formal negative rate used in that matrix calculation is not an admitted thermal input or an integrable exponential.

For any fixed number \(N\) of distinct rates in the interval, the certificate is at least \((41/39)^{2N}-1\), uniformly in \(\kappa\). The finite coefficient vectors vary continuously over that compact interval and remain bounded for fixed \(N\). First choose \(N\) for the desired lower bound, then take the charge limit. This proves uniform divergence without allowing the number of thermal tests to grow during an asymptotic estimate. The exact inverse identity transfers the dual-defect divergence to the source inverse energy. No divergence rate in \(a\) is claimed.

The lead read all complete temporary null, packet, finite-span and finite-matrix proofs and independently reconstructed the main constants and limit order. Separate mathematical reviews accepted the full mechanism; final corrections retained the strict high-spin trim and the higher sum's third logarithm. The scalar scattering and analytic spectral-lift attempts remain temporary because neither supplied an actual-source upper estimate. The present result excludes the proposed asymptotically identity inverse, while leaving quantitative amplification, threshold subtraction and exterior signs to further work. This batch updates two existing proof notes and four shared records; it creates no new route, executable or numerical data and preserves all fixed input and instructions.

Two independent complete durable reviews and the six-path synthesis review accepted R50–R67 and its summaries. The scoped check passed all 11 fixed input hashes, six Markdown files, 486 relative links, eight Python syntax checks and fourteen JSON parses; all six added heading links and whitespace passed. Final wording consistently uses the ordinary squared norm. The explicit six-path batch follows release of the kernel author's ownership and excludes the concurrent threshold-robustness and fixed-window conditioning investigations, which remain temporary. C remains unresolved.

## Thirty-fourth continuation: scalar subtraction

Commit `ec5774f` records the actual-source amplification theorem. The lead and an independent investigator then found that the amplification survives every scalar threshold subtraction. The [complete strengthening](low-band-kernel.md#amplification-after-scalar-subtraction) proves

\[
\inf_{\eta\in\mathbb C}\frac{J_b(\rho_L-\eta g_b)}{\|\rho_L\|^2}
\longrightarrow\infty,
\]

uniformly over the same compact cutoff-ratio interval. The infimum is taken at each finite allowed charge, with no restriction on the coefficient. The normalization is the original prescribed source's ordinary squared norm. Consequently the result includes the actual threshold-compatible coefficient wherever its scalar denominator is nonzero, without estimating that coefficient. It also holds for scalar subtraction from the unshifted defect; that quantity is explicitly distinguished from the defect of a shifted source.

The finite thermal family is restricted to profiles of zero integral. Its scalar tail half-moment is then \(O(b^{-3/2})\). A fixed auxiliary exponential has a nonzero half-moment of order \(b^{-1/2}\), so the exact ratio gives an \(O(b^{-1})\) coefficient correction. Both component probes are full Gram null vectors with zero total scalar half-moment. The correction cancels the tail half-moment exactly, making the low test orthogonal to \(g_b\) before taking limits. This exact finite-cutoff annihilation is necessary because an arbitrarily large scalar coefficient could defeat an asymptotically small moment. Fixed finite-dimensional coefficient control and polarized pairings preserve the tail energy, actual-source overlap and mixed defect estimate.

The lead independently reconstructed the constrained unboundedness proof. If the source functional were bounded on the zero-integral subspace, its Riesz representation would differ from the original functional by an algebraic multiple of the integral. The resulting Laplace transform would be \(1/(\lambda-z)-c/z\), whose positive pole remains impossible. The argument uses no continuity of the integral on the full \(L^2\) space. Choose a fixed finite test for the desired lower bound, then take the charge limit; exact orthogonality makes the same bound apply simultaneously to all scalar coefficients.

A separate exact finite-matrix calculation gives the constrained quotient \(\mathscr P_N^2-1-[1-(-1)^N\mathscr P_N]^2/(\lambda A_\Sigma)\), where \(\mathscr P_N=\prod_i(\lambda+\alpha_i)/(\lambda-\alpha_i)\) and \(A_\Sigma=\sum_i1/\alpha_i\). The proof projects the Cauchy-matrix Riesz vector to the zero-integral hyperplane. Rational interpolation gives both needed mixed moments, including the parity sign. For \(N\ge2\) the projected vector is nonzero, and the quotient is at least \((1-3/(10\sqrt2N))(41/39)^{2N}-1\), uniformly in the cutoff ratio. Each fixed finite family receives the exact half-moment correction before the charge limit. The matrix dimension is never allowed to grow inside an uncontrolled asymptotic estimate, and no charge-dependent divergence rate is claimed.

The lead read the entire temporary proof and its finite-certificate extension. Two separate mathematical reviewers accepted them completely; a further transcription review corrected the dependency range to include the mixed estimate. The retained proof updates the existing kernel note, with four shared record files. Fixed-window conditioning work continues in a separate temporary file. This theorem rules out bounded inverse-energy amplification after scalar threshold subtraction, but supplies neither a sign for the solved continuum nor an admissible counterexample to C.

Complete durable and independent five-path synthesis reviews accepted R68–R87 and the shared record. Review made the boundary estimate's unshifted defect explicit and restricted the README summary to the direct inverse source. The scoped check passed 11 fixed input hashes, five Markdown files, 480 relative links, eight Python syntax checks and fourteen JSON parses; all nine added heading links and whitespace passed. An inline mathematical bracket was rewritten to avoid a false relative-link parse. The explicit five-path batch follows release of kernel ownership and preserves concurrent temporary conditioning and quantitative-rate investigations, fixed input, instructions, code and data.

## Thirty-fourth continuation: exponential conditioning

Commit `d6c42f2` records amplification after arbitrary scalar subtraction. In parallel, the lead recognized that fixed angularly localized thermal null vectors give a stronger full-inverse conditioning test than the earlier scalar Bose seed. An independent investigator completed the argument and improved the indefinite inverse estimate using two null vectors. The [complete conditioning theorem](low-band-kernel.md#fixed-angular-window-and-exponential-conditioning) proves

\[
\liminf_{b\to\infty}\frac{\log\|P_b^{-1}\|}{b}\ge4\pi,
\qquad
\liminf_{b\to\infty}\frac{\log\|(I+K_b)^{-1}\|}{b}\ge4\pi.
\]

Thus every subexponential upper bound for either full Hilbert inverse is excluded, including along selected cutoffs. This is generic conditioning; it gives no quantitative estimate for either inverse applied to the prescribed source.

Fix three heights \(0<y_0<y_2<y_*<1\) and a nonnegative even smooth angular weight supported close enough to zero that every transformed height exceeds \(y_*\). Balancing against the highest height makes two exact scalar-origin-zero thermal null vectors. Their scalar components have distinct slow rates, so they are independent. The direct slow terms have Schwartz spin coefficients, and all balancing and transformed terms decay at a uniformly faster energy rate. No test parameter depends on the cutoff.

The complete tail estimates preserve the full exponent through every physical spin endpoint. Split at \(|j|=b/2\). In the inner range the denominator is uniformly comparable to energy; in the remaining finite range, \(E=b+t\) gives \(E^2-j^2\ge bt\), including exact integer openings. Above \(|j|=b\), use \(E=|j|+t\). Schwartz spin coefficients absorb every polynomial edge loss. The faster remainder needs only its uniform energy envelope and polynomial spin counting. The tail squared norm is \(O(b^{-1}e^{-4\pi y_0b})\), the first spin moment is \(O(b^{-1}e^{-2\pi y_0b})\), and the half-energy moment is \(O(b^{-1/2}e^{-2\pi y_0b})\). The joint kernel bound and scalar rank-one moment give the same squared-norm scale for the positive tail Gram energy.

The exact complementary-tail identity then yields \(\|P_b^{-1}\|\ge c b e^{4\pi y_0b}\), since the ordinary low norm converges to a positive constant. For the indefinite operator, the lead's original residual calculation gave only \(cb^{-1/2}e^{2\pi y_0b}\). The investigator strengthened this by using both independent vectors: their low two-dimensional Gram matrix remains positive definite, and the positive Rayleigh bound holds uniformly on their span. Since \(I+K_b\le P_b\) and a rank-one subtraction has at most one nonpositive direction, its second min–max value is positive and at most \(Cb^{-1}e^{-4\pi y_0b}\). The known large-cutoff invertibility and compact perturbation of the identity justify that discrete eigenvalue statement. This gives the same stronger inverse lower bound as for \(P_b\), without inferring an eigenvalue from one small indefinite quadratic form.

Each fixed \(y_0<1\) gives its own bound, with constants allowed to depend on the fixed test. Taking the supremum over such heights only after the cutoff limit proves the logarithmic rate \(4\pi\). No uniform prefactor at height one is asserted. The scalar Laguerre absolute-tail restriction is compatible with this result because these thermal null vectors have nonzero input-spin components. The scalar concentration note receives a scope cross-reference; its proof, code and numerical data are unchanged.

The lead read and independently accepted the entire temporary conditioning proof, and a separate reviewer reconstructed all physical-edge moments and the two-vector min–max argument. The result changes the remaining inverse target: a useful upper estimate must exploit the actual source or exterior column, because a subexponential estimate for the whole inverse is false. It supplies no threshold quotient, solved-continuum sign or complete-class conclusion for C.

Complete durable and independent six-path synthesis reviews accepted N24–N35 and all changed handoffs without correction. The scoped check passed 11 fixed input hashes, six Markdown files, 491 relative links, eight Python syntax checks and fourteen JSON parses; all ten added heading links and whitespace passed. The explicit six-path batch follows release of kernel ownership, updates two existing proof notes and four shared records, and excludes the concurrent temporary quantitative-source proof. No fixed input, instruction, executable or numerical data changed.

## Thirty-fourth continuation: quantitative actual-source amplification

Commit `c06447f` records the exponential full-inverse conditioning theorem. The lead then assigned a bounded test of whether the constrained finite Cauchy certificates admit a controlled growing family. The investigator and an independent reviewer established the required coefficient and error estimates. The [complete quantitative theorem](low-band-kernel.md#quantitative-amplification-from-a-growing-thermal-family) proves, for the same actual source and uniformly over \(\kappa\in[1/400,1/200]\),

\[
\inf_{\eta\in\mathbb C}\frac{J_b(\rho_L-\eta g_b)}{\|\rho_L\|^2}
\ge c_*a^{\varepsilon_*},
\qquad
\varepsilon_*=
\frac{\log(41/39)}{8\log(2^{15})}
\approx0.00060125,
\]

for every sufficiently large allowed charge, with \(c_*>0\) independent of the cutoff ratio. The same lower bound holds for subtraction from the unshifted defect. As before, this is not the defect of the shifted source, and the normalization is the ordinary squared norm of the original prescribed source. The actual scalar compatibility coefficient is covered wherever defined. No independently growing reserve is added.

The crucial new step is a uniform analytic estimate before choosing the number of thermal rates. For every finite sum with rates in \([\pi,3\pi/2]\), let \(B\) be the sum of the absolute coefficients. All fixed energy moments are bounded by constants times \(B\), and the negative-argument profile is at most \(Be^{(3\pi/2)t}\). Every normalized tail Gram error is bounded by \(CB^2a^{-1/4}\log a\), and every normalized source or defect overlap error by \(CBa^{-1/4}\log a\), with constants and charge thresholds independent of the number and spacing of rates. The full denominator sums, scalar row and physical edge remain included. The exact source-to-packet replacement has the positive gap \(S_a/2-(3\pi/2)b\), and the thermal remainder retains the uniform gap \(\pi b/10\). The complete proof keeps these exponentials before absorbing polynomial prefactors. An explicit vacuum-null-factor bound cancels the scalar origin and nonzero-spin edge weights.

The exact scalar half-moment correction has coefficient at most \(CB/a\). Applying the uniform estimates to the corrected finite profile proves the same leading energy and overlap formulas, with exact orthogonality to \(g_b\) at each cutoff. No merely small scalar moment is used against an unrestricted subtraction coefficient.

For equally spaced rates, the explicit Cauchy inverse cofactor formula gives \(\sum_{i,j}|(\mathsf C^{-1})_{ij}|\le C(36e)^{2N}\). The factorials in the spacing products cancel the apparent powers of \(N\); the constrained scalar projection adds at most \(2^N\). Thus the chosen coefficient sum satisfies \(B_N\le C(2^{15})^N\). The natural unnormalized profile has \(L(F_N)=\|F_N\|_2^2=:h_N\), and its exact finite certificate gives \(2\lambda_\kappa h_N\ge\tfrac12(41/39)^{2N}\) above one absolute matrix size. In particular \(h_N\) is bounded away from zero uniformly in \(\kappa\).

Only after these bounds are established, set \(N(a)=\lfloor\log a/[16\log(2^{15})]\rfloor\). Then \(B_N\le Ca^{1/16}\), the normalized Gram error is \(O(a^{-1/8}\log a)\), and the normalized overlap error is \(O(a^{-3/16}\log a)\). The half-moment correction is \(O(a^{-15/16})\). Both variational quotients are therefore at least \((1-o(1))2\lambda_\kappa h_N\), uniformly in the scalar coefficient and cutoff ratio. The integer floor only costs the fixed factor \((41/39)^{-2}\), proving the displayed power. This is a justified growing-family estimate, beyond the earlier fixed-test limit; the small exponent is not asserted to be optimal.

The lead read the entire proof and independently reconstructed the cofactor bound, all coefficient dependence, the global square-root concavity inequality and the final error propagation. Independent complete mathematical review accepted every step, including the absolute charge threshold in the actual-source overlap. The stronger result supplies an explicit lower growth rate, while leaving an actual-source upper estimate, sharper growth order, the threshold quotient and exterior continuum signs open. The existing kernel proof, cutoff cross-reference and four shared records are updated; there is no new route, executable or numerical output. C remains unresolved.

Complete durable and independent six-path synthesis reviews accepted R88–R108 and all summaries without mathematical correction. The full unit check passed 11 fixed input hashes, 99 Markdown files, 865 relative links, eight Python syntax checks and fourteen JSON parses; all twelve added heading links and whitespace passed. The final scope keeps scalar subtraction from the source or defect itself distinct from the shifted-source defect. This explicit six-path batch follows release of kernel ownership and completes the continuation's four natural commits. Fixed input, instructions, code and numerical data are preserved. The continuation made progress; the next source-specific task is an inverse-energy upper estimate consistent with the proved lower power, together with control of the threshold-compatible exterior response or its pointwise cancellation.

## Thirty-fifth continuation: actual exterior observable

The lead reread ENTRY.md in full and inspected the clean worktree at `e570d74`. The preceding continuation made progress through four reviewed commits. Independent tasks tested an actual-source upper bound, a direct exterior sign observable and a distinct full-class integer Hecke mechanism. The [exterior calculation](cutoff-response.md#positive-thermal-observable-of-the-actual-exterior) supplies a reusable exact response identity and a verified limitation of the tested fixed thermal family.

For any admitted exponentially decaying thermal null \(f\) with \(f_0(0)=0\) and zero scalar half-moment, the exact solved exterior satisfies \(\langle f_H,q_H\rangle=\langle f,\rho\rangle=-\sum_i m_i f(p_i)\). Pairing the low null equation with the actual solved inverse eliminates that inverse, and the global half-moment eliminates the threshold coefficient. The finite seed list retains the four vacuum rows, the censored pair and the negative low-theta preprocessing atoms. The canonical threshold atom is canceled by \(f_0(0)=0\). Ordinary thermal convergence justifies censored inputs and all mixed pairings. This identity holds at every admitted finite cutoff however small its nonzero scalar compatibility denominator is.

The investigator used a positive periodic Poisson angular weight with Fourier coefficients \(e^{-h|j|}\), then balanced a crossing at fixed \(y\in(1/2,3/4)\) against height \(4/5\). Its tail is \(\sqrt y e^{-2\pi yE-h|j|}+O(e^{-(8\pi/5)E})\). Choosing \(0<h<8\pi/5-2\pi y\) makes the leading term dominate uniformly on the entire physical cone because \(|j|\le E\). Thus this is a positive test on every exterior spin sector above one fixed cutoff, including the physical edges. A Gaussian Fourier envelope would not establish this conclusion by the same estimate.

The exact actual-source pairing is positive, with asymptotic \(p_h(0)y(1-e^{-2\pi/y})^2 e^{2\pi a/y}/\sqrt{2a}\), uniformly over the admitted proportional cutoffs. The transformed vacuum has its unique angular maximum at zero; the local height expansion and Gaussian integral determine the coefficient. The balancing term has smaller vacuum rate, while the positive-energy censored pair and finite theta preprocessing contribute exponentially smaller terms. Including the remaining direct atoms changes the exact bookkeeping as described in the proof and leaves the leading coefficient unchanged.

The resulting positive observable cannot witness a negative continuum sector. Its transformed-vacuum exponential scale does not establish localization near the removed band. The proof also explains the same sign limitation for fixed finite combinations with positive slowest-height coefficient and the stipulated Poisson decay. It does not cover heights or coefficients depending on charge, or a weight with controlled cancellations on the Cardy scale. No pointwise continuum positivity is inferred.

The lead read the entire temporary derivation and independently checked the kernel pairing, scalar cancellation, Poisson tail comparison, Laplace coefficient and actual seed bookkeeping. A separate reviewer accepted the complete proof without correction. The concurrent integral-Hecke audit supplied no new full-class restriction: its Frobenius congruence does not use S, and the permutation obstruction is already retained in the construction note. That duplicate branch remains temporary. The actual-source upper investigation instead found a potentially stronger Laguerre thermal test; it remains separate until its growing-degree proof is complete. This batch updates the existing cutoff note and four shared records, with no new route, executable or numerical data.

Complete durable and independent five-path synthesis reviews accepted E1–E10 and the shared record. Review removed an unsupported inference from the transformed-vacuum exponential rate to physical energy localization of the signed integral. The scoped check passed 11 fixed input hashes, five Markdown files, 481 relative links, eight Python syntax checks and fourteen JSON parses; all six added heading links and whitespace passed. The explicit five-path batch follows release of cutoff-note ownership and excludes the concurrent temporary Laguerre proof. Fixed input, instructions, code and data remain unchanged.

## Thirty-fifth continuation: Laguerre thermal amplification

Commit `4c6c121` records the exact exterior observable and its fixed-test limitation. The independent source-upper investigation found a stronger lower-bound mechanism: coalescing thermal heights into normalized Laguerre functions gives exponentially large actual-source overlap with only polynomial energy moments. The lead independently reconstructed that mechanism, supplied the adjacent zero-integral profile, and sharpened the degree choice using a scaled Cauchy–Schwarz weight and a Gram upper bound. The [complete theorem](low-band-kernel.md#laguerre-thermal-amplification) proves

\[
\inf_{\eta\in\mathbb C}\frac{J_b(\rho_L-\eta g_b)}{\|\rho_L\|^2}
\ge c_*\exp\!\left(2\log(33/31)\Xi(a)\right),
\qquad
\Xi(a)=\sqrt{\frac{\sqrt a}{\log(2\sqrt a)}}.
\]

The same bound holds for scalar subtraction from the unshifted defect, with the original prescribed source's squared norm retained in both ratios. Constants and the sufficiently large charge threshold are uniform in \(\kappa\in[1/400,1/200]\), and the scalar coefficient is arbitrary at each finite charge. In particular every polynomial upper estimate for the normalized actual inverse energy is excluded. The result also implies a lower bound \(c_\sigma e^{c_\sigma a^\sigma}\) for each fixed \(0<\sigma<1/4\). No independently growing reserve, full-inverse norm inference or continuum-sign assumption enters the proof.

Fix \(\alpha=5\pi/4\), let \(\ell_n(t)=\sqrt{2\alpha}e^{-\alpha t}L_n(2\alpha t)\), and use \(F_n=\ell_n+\ell_{n+1}\). The finite polynomial formula proves its exact transform, zero integral and positive backward profile. Its squared norm is two, and its source functional is a positive bounded prefactor times \(\rho_\lambda^n\), with \(\rho_\lambda=(\lambda+\alpha)/(\lambda-\alpha)\ge33/31\). The recurrence bounds \(\|t^k\ell_n\|_2\) by \(C_k(n+1)^k\). Using the weight \((1+t/(n+1))^{-2}\) then gives \(\int t^k|F_n|\le C_k(n+1)^{k+1/2}\), improving the initial unscaled estimate. Positive backward Laplace moments cost only \((n+1)^k\) relative to the exact overlap.

A finite derivative operator in the thermal rate realizes the Laguerre profile as an exact full-spin null. Its scalar-balancing and normalization factors are differentiated as part of the base function, while the finite operator's coefficients are held fixed. An independent complete domain proof complexifies the explicit formula on a fixed rate disk of radius \(\pi/50\). The key estimate is \(\operatorname{Re}Y-|\operatorname{Im}x_S|\ge9/10\); bounding the transformed height alone would miss the complex angular factor at the spin edge. Cauchy estimates cancel the derivative factorials and yield remainder at most \(C151^{n+1}e^{-(2\pi/25)b}e^{-(8\pi/5)(E-b)}\). Holomorphy in the ordinary Hilbert and absolute-moment domain justifies every finite derivative and preserves the scalar zero, full null and zero half-moment. No modularity at a nonphysical complex height or spectral interchange is assumed.

The lead also recognized that the zero-integral profile cancels the entire kernel after energy collapse. First retain the physical rectangle \(b\le E\le2b\), \(|j|\le b/2\). The weighted measure error is \(O((n+1)^{3/2}X^{-3})\), where \(X=\sqrt a\). The full joint kernel and both energy derivatives give a tail form error \(O((n+1)^2X^{-2}\log X)\), while the mixed source–tail error is \(O(e^{S_a}(n+1)^{3/2}X^{-2}\log X)\). After collapse, extend only the energy integrals to their full Laguerre profiles. Each finite-spin signed mass vanishes exactly. This eliminates every denominator, the continued constant and the rank term together, without a phase approximation or a nonphysical spin extension.

For the actual-source overlap, first use the exponentially accurate exact vacuum packet, then integrate its pointwise Gaussian error against the positive backward profile. Its relative error is \(O((n+1)^2/a)\). The finite Laguerre envelope, exact null-factor endpoint bound and square-root concavity control all remaining scalar, spin and energy regions by \(\operatorname{poly}(a,n)e^{Cn-ca}\). The complex-rate remainder has the same uniform exponential separation. This retains the actual prescribed source throughout.

An auxiliary fixed-height null cancels the tail half-moment exactly, with coefficient \(O((n+1)^{3/2}/b)\). Its crude joint-kernel moment bound suffices; positive Gram Cauchy–Schwarz controls the correction without an arithmetic estimate. For \(n\le\Xi(a)\), the corrected Gram denominator is positive and bounded above by \(CC_X\), \(C_X=\kappa^{-1/4}/X\). A relative asymptotic to \(2C_X\) is unnecessary at the largest degree. The normalized mixed error is \(O(X^{-1/4}\log^{1/4}(2X))\), the scalar Gram correction tends to zero, and the source relative error is \(O(1/(X\log(2X)))\). Taking \(n=\lfloor\Xi(a)\rfloor\) after proving these uniform bounds gives the displayed exponent; the integer floor costs only a fixed multiplicative factor.

The lead read the entire main derivation and the complete independent complex-height/domain proof, then checked the final scaled-weight refinement and every changed error power. Separate complete mathematical review accepted both the main theorem and subsidiary proof. The earlier power lower bound remains valid, but a useful actual-source upper estimate must now allow growth beyond every polynomial. The proof does not determine the sharp growth order, the threshold quotient or exterior continuum signs, and C remains unresolved. This batch updates the existing kernel proof, two scope cross-references and four shared records; the scalar Laguerre concentration theorem remains unchanged and explicitly concerns a different input family.

Complete durable and independent seven-path synthesis reviews accepted R109–R132 and all summaries. Final review clarified the squared tail norm and explicitly defined the signed scalar moment used for exact cancellation. The full unit check passed 11 fixed input hashes, 99 Markdown files, 873 relative links, eight Python syntax checks and fourteen JSON parses; all eleven added heading links and whitespace passed. The kernel review also checked all 195 unique equation tags and their internal references, 342 display pairs and heading nesting. The explicit seven-path batch follows release of kernel ownership and completes the continuation's two natural commits, preserving concurrent temporary work, fixed input, instructions, code and numerical data. This continuation made progress. The next useful source-specific target is an upper estimate compatible with the stretched exponential lower growth, together with control of the threshold-compatible exterior response or its pointwise cancellation; the complete discrete positive-integer class remains unresolved.

## Thirty-sixth continuation: exponential actual-source amplification

The lead reread ENTRY.md in full and inspected the clean worktree at `58b494e`. The preceding continuation made progress through two reviewed commits. This continuation tested a stronger actual-source estimate, a direct growing-weight exterior diagnostic and a separate full-class entropy/scattering mechanism. The work continued across midnight to 13 September 2026; current result dates reflect the later date.

The lead identified that the stretched exponential proof's degree restriction was imposed by its small Gram denominator and relative Gaussian overlap estimate. The inverse variational inequality can instead tolerate a polynomial denominator. A bounded independent investigation and the lead separately found the same positive scalar-packet argument at linear degree. The [complete theorem](low-band-kernel.md#exponential-actual-source-amplification) uses

\[
\varepsilon=10^{-6},\quad n=\lfloor\varepsilon a\rfloor,\quad
\beta_*:=\log(33/31)-160\pi\varepsilon>0
\]

and proves, uniformly over \(\kappa\in[1/400,1/200]\) at every sufficiently large allowed charge,

\[
\min\left\{
\inf_{\eta\in\mathbb C}\frac{J_b(r-\eta g_b)}{\|r\|^2},
\inf_{\eta\in\mathbb C}\frac{J_b(\delta-\eta g_b)}{\|r\|^2}
\right\}
\ge\frac{c_*a^{-3/2}}{n+1}e^{2\beta_*n}.
\]

The lower logarithmic rate is at least \(2\varepsilon\beta_*>0\), even after the cutoff-ratio infimum. The actual prescribed source and its preprocessing are retained, with no independently growing reserve. The scalar coefficient is arbitrary at each finite charge; both ratios use the original source squared norm, and subtraction from the unshifted defect remains distinct from the shifted-source defect. Every subexponential actual inverse-energy upper estimate on this scale is excluded.

The entire finite thermal-jet construction and its ordinary moment domain were already valid before any degree limit. The new proof keeps its explicit \(151^{n+1}\) remainder and the envelope \(e^{4(n+1)}e^{-\alpha t/2}\), then checks strict exponential margins at the fixed linear degree. An independent full-tail proof retains every spin and every energy. On \(|j|\le b/2\), its ordinary squared norm is \(O(a^{-1/2})\), and its first-spin and half-energy moments are \(O(\sqrt{n+1})\). The omitted spin region has a Gaussian exponential loss, including all physical endpoints and integer openings. The complete joint kernel bound then gives Gram energy \(O(n+1)\). This proof uses neither energy collapse nor arithmetic cancellation, and never extrapolates a fixed-degree asymptotic.

For the source lower bound, the exact scalar packet on \(E=b-t\in[b/2,b]\) is bounded below by \(c_*a^{-1}\exp(S_a-\lambda_\kappa t-16000\pi t^2/a)\). The positive backward Laguerre profile has an exact tilted mean at most \((n+1)/40\). Markov's inequality retains half its Laplace integral below \((n+1)/20\), with Cardy loss at most \(160\pi\varepsilon n\). Its exact transform gains at least \((33/31)^n\). All other exact packet components are positive and may be discarded before the signed errors are subtracted. The actual-to-packet error retains the gap \(S_a/2-(\alpha+\varrho)b\ge a/4\); the balancing remainder retains its separate fixed exponential loss. The full exact endpoint envelope controls the scalar origin and both spin edges. This proves a lower overlap \(c_*e^{S_a}a^{-1}e^{\beta_*n}\) without a relative Gaussian approximation at linear degree.

The same fixed-height null cancels the scalar half-moment exactly. A coarse coefficient bound \(O(\sqrt{n+1})\) is sufficient. Its Gram correction stays polynomial, as do the actual-source mixed term and the fixed-height source pairing. They are negligible against the positive exponential overlap. Exact orthogonality removes every complex scalar subtraction before the variational inequality, and the disjoint-block null identity gives the defect bound as well.

The lead also supplied a useful ordinary inverse-vector corollary, which received independent complete verification. The joint kernel is bounded by the sum of product kernels with Hilbert factors \(|j|\) and \(\sqrt E\). Their full-band squared norms are at most \(Cb^3\) and \(Cb^2\), respectively; the scalar origin is included because the first factor vanishes there and the second has squared integral \(b\). Hence \(\|P_b\|\le1+C(b^3+b^2)\). From \(J_b(s)\le\|P_b\|\|P_b^{-1}s\|^2\), both ordinary inverse-vector squared-norm ratios have lower bound \(c_*a^{-9/2}(n+1)^{-1}e^{2\beta_*n}\) and lower logarithmic rate at least \(2\varepsilon\beta_*\). This conclusion uses a proved bound for the positive operator itself and supplies no inverse upper estimate.

The parallel [exterior diagnostic](cutoff-response.md#scalar-sign-change-of-growing-laguerre-tests) checks the actual amplification probes directly. A finite alternating-series inequality proves \(L_N(4/N)+L_{N-1}(4/N)\le-2/3\), while the value at \(1/(4N)\) is positive. Thus each adjacent test has opposite scalar signs at two strictly exterior excess energies of order \(1/N\), with uniform nonzero amplitudes. The faster thermal remainder preserves those signs through an explicit positive linear degree range. Its signed Laplace transform and an ordinary Gamma integral also prove a degree-uniform high half-moment bound \(O(b^{-3/2})\), sharpening the exact correction coefficient to \(O(b^{-1})\). The correction preserves the opposite signs. This is a failure of the nonnegative-test prerequisite, with no inference that the repaired density is negative. A further squared-profile calculation remains temporary and is not used in the retained conclusions; no new family-tuning route is opened.

The distinct entropy/scattering audit produced no new full-class mechanism. A direct relative-entropy comparison between a discrete thermal measure and the positive continuous vacuum reference is singular; at a fixed isolated atom, refining an interval makes its two-bin entropy diverge. The atom mass and isolating scale have no uniform large-charge control here, so this gives no required smoothing estimate or upper bound on the physical remainder rate. The ambient failure of a Markov interpretation for scattering is already covered by the phase limitation; it does not exclude estimates on the constrained physical subspace. This branch remains temporary, with the actual mixed overlap still uncontrolled.

The lead read the complete main proof, subsidiary tail proof, ordinary-vector corollary and scalar-sign proof. Separate complete mathematical reviews accepted all of them. The new result changes the source-specific target: an upper estimate must now accommodate exponential amplification, or the exterior pointwise cancellation must be controlled directly. The exponent is not optimized, no sharp growth or exterior-continuum sign is established, and C remains unresolved. This batch updates two existing proof notes, one scope cross-reference and four shared records.

Complete durable and independent seven-path synthesis reviews accepted R133–R157, E11–E18 and all summaries without mathematical correction. Final transcription review repaired two inline-math delimiters and joined wrapped prose. The full unit check passed 11 fixed input hashes, 99 Markdown files, 878 relative links, eight Python syntax checks and fourteen JSON parses; all eighteen added heading links and whitespace passed. Kernel checks covered 220 unique equation tags, their internal references and 381 display pairs; the cutoff note passed all 155 unique tags and its reference, display and heading checks. Both proof-note owners released their files before the explicit seven-path commit. Concurrent temporary investigations, fixed input, instructions, code and numerical data are preserved. This continuation made progress, with no complete-class resolution and no further degree tuning planned. The next substantive target is an actual-source upper estimate compatible with exponential growth or direct control of the exterior pointwise cancellation, alongside the separate full-class remainder and integer-feasibility mechanisms.

## Thirty-seventh continuation: exponential inverse upper bound

The lead reread ENTRY.md in full and inspected the clean worktree at `37c2ffa`. The preceding continuation made progress by proving exponential actual-source amplification. This continuation tests a full inverse upper estimate, the actual large-output correction and exact-family boundary control. Existing lower-bound degree and constant tuning remains paused.

The lead and an independent investigator separately identified a quantitative compression argument. The [complete theorem](low-band-kernel.md#exponential-inverse-upper-bound) proves, for one absolute finite constant and every real \(b\ge1\),

\[
\|P_b^{-1}\|\le e^{Cb},\qquad
\|(I+K_b)^{-1}\|\le e^{Cb}.
\]

Together with the retained lower logarithmic rate at least \(4\pi\), these bounds establish exponential growth order for both full Hilbert inverses. The upper constant is not optimized or numerically certified. This is a new upper mechanism, with all scalar and spin domains retained.

For a unit input \(f\), evaluate its induced output at the common complex energy \(e=bz^2\). The exact cosine series has a factor \(E\) in every scalar-input term and a normally convergent bound \(C_RbE e^{C_Rb}\) on each fixed disk. The input moment \(\sum\int E|f|d\mu\le Cb^{3/2}\) is finite for arbitrary Hilbert vectors, even if scalar unweighted mass diverges. The continued zeroth term has the same bound, with its exact scalar-axis zero. Thus the output has a uniform disk bound \(e^{C_1b}\). Its scalar coordinate vanishes at zero, and division by \(z\) makes an entire quotient that incorporates the rank-one square-root term. Censored complex output is used only inside this analytic formula.

Let \(q=\langle f,P_bf\rangle\), and extend \(f\) by zero to band \(3b\). Full Gram positivity and the polynomial norm of \(P_{3b}\) give \(\|P_{3b}f\|^2\le Cb^3q\). Its output on \(2b<e<3b\), for every old spin, is therefore small in the ordinary Hilbert norm. The variable \(z\) maps this to one fixed interval \([\sqrt2,\sqrt3]\), physically interior for all observed spins.

A separate independent proof establishes the exact propagation inequality \(\sup_{[0,1]}|F|\le14M^{2/3}\|F\|_{L^2([\sqrt2,\sqrt3])}^{1/3}\) for a holomorphic function bounded by \(M\) on the disk of radius \(1000\). Rodrigues' formula fixes the shifted Legendre normalization. The recurrence bounds its polynomial extrapolation by \(2\cdot42^N\); Taylor approximation costs \(2M500^{-(N+1)}\). Choosing the finite Taylor degree in terms of the observed norm proves the displayed fractional-power estimate, including zero observation and degree zero. This full elementary proof is embedded in the kernel note.

The propagation estimate gives \(\|R_bf\|\le e^{C_2b}q^{1/6}\) after summing every old spin. The scalar quotient recovers the singular measure through \(2\int_0^1x|H_0(x)|^2dx\); nonzero-spin masses are \(\operatorname{arcosh}(b/|j|)\le\log(2b)\). Integer openings cause no inverse-distance loss. Combining \(f=P_bf-R_bf\) with \(\|P_bf\|\le Cb^{3/2}\sqrt q\) proves \(q\ge e^{-Cb}\). This quantifies the positive compression directly and requires no unproved spectral observability input.

For the indefinite operator, the same coercivity holds on \(g_b^\perp\). Codimension-one min–max allows at most one spectral value below it, occupied by the known unique negative eigenvalue. A fixed negative scalar test at cutoff \(1/4\) keeps that eigenvalue bounded away from zero for every larger cutoff. Both parts of the spectrum are therefore controlled without using the constant-response denominator.

The arbitrary-input consequences are \(J_b(s)\le e^{Cb}\|s\|^2\) and \(\|P_b^{-1}s\|^2\le e^{2Cb}\|s\|^2\). At the prescribed proportional cutoffs, the actual unshifted source and defect have exponential upper bounds on the original source scale; the polynomial norm bound for \(P_b\) controls the defect. The scalar-subtraction infima have the same upper order by selecting zero subtraction. Combined with the retained lower theorem, each such normalized infimum lies between exponentials with positive finite rates. For a specified threshold-compatible coefficient, the shifted input's own norm remains essential. No upper bound on that coefficient near compatibility zeros, total-variation inverse bound or exterior sign is established.

The exact-family boundary check clarified a separate existing compactness mechanism. At fixed \(c\) and gap \(g>a\), choose a smaller temperature \(t<y\) with \(g>a+h_t\); exact thermal coercivity gives a common bound \(M(t)\le Q\). Each oriented boundary mass above dimension \(L\) is then at most \(Qe^{-2\pi(y-t)L}\), uniformly even as the other temperature tends to infinity. The missing common boundary schedule consequently concerns bounded-energy, bounded-integer-spin collisions with a chiral boundary. This reuses the established coercivity, integer closure and schedule argument and supplies no new crossing inequality or exclusion of those collisions. It remains a temporary synthesis rather than a new route note.

The lead read and independently accepted the complete upper theorem and its entire elementary propagation proof. Separate mathematical reviewers checked all constants, the full Hilbert scalar domain, common physical observation interval, weighted reconstruction, indefinite inverse and actual-source normalization. The parallel arithmetic edge investigation is still separate until its full correction and charge-dependent tail estimates are reviewed. This first batch updates the existing kernel proof, the cutoff opening and four shared records. C remains unresolved; the next source-specific targets are the compatibility coefficient and the exterior pointwise response.

Two independent complete six-path synthesis reviews accepted the durable R158–R178 and every summary without correction. The full unit check passed 11 fixed input hashes, 99 Markdown files, 883 relative links, eight Python syntax checks and fourteen JSON parses; all seventeen added heading links and whitespace passed. Kernel checks covered 241 unique equation tags, their internal references, 407 display pairs and heading nesting. The kernel owner released the file before the explicit six-path commit. Concurrent temporary investigations, fixed input, instructions, code and numerical data are preserved. This continuation has made progress; the full-class objective remains unresolved.

### Actual large-output response

The first batch was committed as `db931d6`. The parallel investigation then completed an [actual compact-response estimate](cutoff-response.md#actual-large-output-response) and a quantitative all-spin positive tail. The lead read the entire main proof and the complete independent bounded-auxiliary derivation, checked the retained fixed-height convergence and baseline lower bound, and accepted the result. It concerns the prescribed threshold-compatible proportional-cutoff repair, with no independently growing reserve.

For the fixed auxiliary, subtracting twice the radius-one theta function cancels its scalar threshold. The resulting smooth modular function is bounded globally. The existing fixed-height Fourier residual first justifies all-temperature convergence and the cusp expansion, so evaluation at height \(1/|j|\) assumes no arithmetic bound. The complete higher row is uniformly bounded there, as is the theta row by its exact \(2d(|j|)\) lattice count. The central row then proves \(|Z_{j,1}(1/2)|\le C\sqrt{|j|}\). The finite Selberg identity yields the joint bound \(C\sqrt{|mn|}\sigma_{-1}(\gcd(|m|,|n|))\), for both index signs. This strengthens an existing kernel estimate through a fixed modular subtraction, without opening another auxiliary family.

The full induced compact correction obeys \(|Q_\nu(e,j)|\le C\sqrt e\log(2+b)M_{1/2}(\nu)\), including every continued coefficient, higher denominator and physical endpoint. At a nonzero-spin edge, its exact continued part is \(2\sum_{J\ne0}Z_{k,J}(1/2)m_J\). The higher part has the sharper bound \(Ck^{1/4}\sigma_{-1/2}(k)\log(2+kb)M_{1/4}(\nu)\). The lead independently reinspected [Blomer–Man, arXiv:2208.01295v2](https://arxiv.org/pdf/2208.01295v2), 23 November 2023, page 1, (1.1)–(1.2), on 13 September 2026. The finite-modulus Weil bound has the required normalization and all signed indices. Selberg's finite identity includes scalar input through \(\gcd(k,0)=k\); summing the intact cosine bracket with the divisor bound controls every modulus.

The measure \(\nu\) includes the removed low theta atoms and the solved continuous input \(f=P_b^{-1}(\rho_L-\lambda g_b)\). Its finite scalar mass follows from the band equation's \(O(\sqrt E)\) boundary behavior, derived first in the Hilbert domain. The restored complete threshold is exactly \(4d(K)\). Replacing the rank-corrected kernel by \(Q\) retains the full scalar coefficient \(\Lambda=\lambda+12\langle g_b,f\rangle\). Omitting that term would misstate the actual exterior. The complete nonzero-spin edge instead has no scalar rank term; its leading positive baseline is the censored pair's \(e^{2\pi\sqrt{0.6ak}}\), because the vacuum denominator-one term vanishes at the edge. The remaining signed arithmetic mass response is explicit, but its actual sign and growth are unproved. A conditional negative edge yields only an energy interval whose width may depend on charge.

The accepted full inverse upper bound now applies to the actual half-energy moment. The comparison vector \(\sqrt E\) has Hilbert norm \(O(b)\); the removed theta atoms contribute at most \(Cb^{3/2}\). Consequently \(M_{1/2}(\nu)\le Cb^{3/2}+Cb e^{Cb}(\|\rho_L\|+|\lambda|\sqrt b)\). This is a weighted moment estimate derived by Cauchy–Schwarz, with the actual scalar coefficient retained, and makes no total-variation inverse assertion.

Combining the moment estimate with the full baseline margin gives \(q_b(e,j)\ge c_*a^{-3/2}e^{2\pi\sqrt{0.59ae}}-\sqrt e\,\mathcal U_a\), where \(\mathcal U_a\le Ca^2e^{Cb}(e^{S_a}+|\lambda|)\). A direct ratio estimate supplies an explicit squared-log onset in \(\mathcal U_a\). Hence absolute finite constants satisfy

\[
q_b(e,j)>0\quad\text{whenever}\quad
e\ge C_1a+\frac{C_2}{a}\log^2(2+|\lambda|),
\qquad |j|\le e,
\]

for every sufficiently large allowed charge and every admitted proportional cutoff. The estimate is uniform through all integer output spins and unbounded energies, and the remaining high atoms are nonnegative separately. The constants are not optimized or numerically certified. An \(O(a)\) onset from this bound follows if \(\log(2+|\lambda|)=O(a)\), which remains unproved; no separation from the scalar denominator's zeros has been proved. Even that estimate would leave a finite interval from the cutoff to the onset. This is actual tail positivity, with the near-cutoff continuum and complete discrete integer problem still unresolved.

The lead and two independent reviewers accepted the complete durable F1–F22, including all expanded auxiliary details and changed scope statements. A separate complete five-path synthesis review accepted the batch after clarifying that the coefficient bound is sufficient for an \(O(a)\) onset from this estimate, rather than a necessary condition for actual positivity. The full unit check passed 11 fixed input hashes, 99 Markdown files, 896 relative links, eight Python syntax checks and fourteen JSON parses; all twenty-five added heading links and whitespace passed. The cutoff note also passed 177 unique equation tags, 233 internal references, 273 display pairs and heading nesting. Its owner released the file before the explicit five-path commit. This second batch completes the continuation's retained progress and preserves concurrent temporary work, fixed input, instructions, code and numerical data. C remains unresolved. Further work must address the actual coefficient or the finite interval above the cutoff, or advance a complete-class remainder or integer-feasibility mechanism.

## Thirty-eighth continuation: finite-measure inverse

The lead reread ENTRY.md in full and inspected the clean worktree at `9076567`. The preceding continuation made progress in two commits, proving a full inverse upper bound and an actual all-spin positive tail. This continuation tests the actual compatibility quotient, the arithmetic response near the cutoff and a distinct complete-class positivity constraint. Repeated amplification-degree and tail-constant tuning remains paused.

The [quantitative mass theorem](low-band-kernel.md#quantitative-threshold-mass) proves a uniform exponential upper bound for the actual compatibility numerator. The starting point is the full pointwise bound \(|Q_{jJ}(e,E)|\le C\log(2+b)\sqrt{eE}\) for input energy at most \(b\). The full-input half-energy moment is finite for every Hilbert vector, with norm at most \(Cb\). The divisor-weighted output integral of \(\sqrt e\) is at most \(Cb^{3/2}\log(2+b)\): each nonzero-spin integral is at most \(2\sqrt b\), and the full divisor sum is at most \(b(1+\log b)\). This includes every integer opening.

Let \(\mathcal Y_b\) denote absolute mass weighted by \(|c_J|\), where \(c_0=-1\) and \(c_J=2d(|J|)\). Absolute Fubini gives a real Hilbert row \(t_b\) representing the composition \(\mathfrak a_bR_b\), with

\[
\|R_bf\|_{\mathcal Y_b}\le Cb^{5/2}\log^2(2+b)\|f\|,
\qquad
\mathfrak a_b(R_bf)=\langle t_b,f\rangle,
\qquad \|t_b\|\le Cb^{5/2}\log^2(2+b).
\]

The exact rank-one row is \(-24\sqrt b\,g_b\). The stronger scalar bound \(|Q_{0J}(e,E)|\le8\pi^2\zeta(2)eE\) follows directly from the intact cosine bracket and bounds the remaining scalar row by \(Cb^2\log(2+b)E\). Thus the proof uses no Hilbert bound for the unweighted scalar mass itself. For \(s\in\mathcal H_b\cap\mathcal Y_b\), the equation \(x=s-R_bx\), \(x=P_b^{-1}s\), gives both \(x\in\mathcal Y_b\) and \(\mathfrak a_b(x)=\mathfrak a_b(s)-\langle t_b,P_b^{-1}s\rangle\). The new content is quantitative control of this previously admitted mass-domain composition.

The actual signed source has absolute divisor-weighted mass at most \(Ce^{S_a}\), by the retained total-variation and first-spin estimates, and Hilbert norm at most \(Ce^{S_a}a^{-1/4}\). The prescribed low theta atoms number \(O(b)\) with multiplicity; each threshold coefficient has size at most \(4\sqrt b\). Restoring the exact threshold \(4d(K)\) gives \(|D|\le Ca^{3/2}\). The full inverse upper theorem therefore proves

\[
|\mathfrak a_b(P_b^{-1}\rho_L)|+|D|\le e^{Ca},
\qquad
|\lambda_b|\le\frac{e^{Ca}}{|H_b|}\quad(H_b\ne0).
\]

The numerator estimate is uniform in the prescribed proportional-cutoff interval, includes all atom changes and spin openings, and also holds when \(H_b=0\). The same domain argument gives an exponential upper bound for \(|H_b|\), but supplies no lower bound. The lead and separate reviewers read and accepted the complete proof and checked the retained source-moment dependencies. No numerical truncation supports this theorem.

The [positive-tail corollary](cutoff-response.md#quantitative-positive-tail) combines that numerator estimate with the preceding actual tail theorem. The elementary bound \(2+|\lambda_b|\le e^{Ca}(2+|H_b|^{-1})\), after increasing the exponent constant, proves

\[
q_b(e,j)>0\quad\text{whenever}\quad
e\ge C_3a+\frac{C_4}{a}\log^2(2+|H_b|^{-1}),
\qquad j\in\mathbb Z,\quad |j|\le e.
\]

This sufficient onset uses the universal full-band denominator, with the actual source already accounted for. A lower bound \(|H_b|\ge e^{-C_0a}\) along selectable proportional cutoffs would make it \(O(a)\). That is sufficient for this estimate, not necessary for actual positivity or for a bounded quotient: the numerator could cancel a small denominator. No such quantitative cutoff selection or quotient cancellation was proved. Even an \(O(a)\) onset would leave the finite interval above the cutoff.

### Finite-measure inverse

The same smoothing estimates give a stronger operator theorem on every finite signed or complex measure in the physical band. Its norm is ordinary total variation, or divisor-weighted total variation. The measure may have positive-energy edge atoms, singular continuous parts, or scalar mass accumulating towards zero. A scalar atom exactly at zero remains separate. The measure-to-Hilbert kernel norm is at most \(Cb^{3/2}\log(2+b)\), its measure-to-measure norm at most \(Cb^2\log(2+b)\), and its Hilbert-to-measure norm at most \(Cb^{5/2}\log(2+b)\). These follow from the same absolute square-root-energy kernel bound and finite output integrals.

For arbitrary finite \(\nu\), set \(u=P_{b,H}^{-1}R_b\nu\). The equation \(u=R_b\nu-R_bu\) first proves ordinary finite mass. Then \(P_{b,M}^{-1}\nu=\nu-u\,d\mu\) is an inverse with total-variation norm at most \(e^{Cb}\). A homogeneous measure solution must be a Hilbert density, where uniqueness is already proved. Replacing \(R\) by \(Q\) gives the full indefinite inverse as well. The inverse changes only the absolutely continuous part of the input, so every atom and singular continuous component is preserved. The closed upper-endpoint convention also works: at an integer cutoff a new spin may carry its upper edge atom while contributing no continuous output interval. No atomic Gram form or order-preserving inverse is asserted.

The lead supplied the matching lower transfer. Each Hilbert operator is a self-adjoint compact perturbation of the identity. At large cutoff its inverse norm exceeds one, so a discrete eigenvalue \(0<|\theta_b|<1\) attains that norm. Its eigenfunction satisfies \((\theta_b-1)f=R_bf\), or \(Q_bf\), and hence is an ordinary finite-mass density. The same measure eigenvector gives inverse norm at least \(|\theta_b|^{-1}\), exactly the Hilbert inverse norm, in either variation norm. Thus both full finite-measure inverses have lower logarithmic rate at least \(4\pi\) and upper bound \(e^{Cb}\). Divisor weights cost only the equivalence factor \(4\sqrt b\). The complete proof, including every endpoint, singular part and both operators, received independent full review and is retained in the [existing kernel note](low-band-kernel.md#finite-measure-inverse).

### Actual absolute-moment amplification

The lead then found a distinct projected-equation estimate for the actual source. For \(f=P_b^{-1}(s-\eta g_b)\), let \(\Pi\) project onto \(g_b^\perp\), and write \(m_{1/2}(f)=\sum\int\sqrt E|f_J|d\mu_J\). The full kernel gives \(\|R_bf\|\le Cb\log(2+b)m_{1/2}(f)\), while \(|\langle g_b,f\rangle|\le m_{1/2}(f)\). Since \(\Pi f=\Pi s-\Pi R_bf\),

\[
\|f\|\le\|s\|+\bigl(Cb\log(2+b)+b^{-1/2}\bigr)m_{1/2}(f).
\]

This removes arbitrary complex \(\eta\) before taking an absolute estimate. For \(s=r=\rho_L\) or \(s=\delta=(P_b-I)r\), the retained exponential lower for \(\|f\|\) dominates the polynomial bound \(\|s\|\le Cb^3\|r\|\). With \(n=\lfloor10^{-6}a\rfloor\), \(N=n+1\), and the previously proved \(\beta_*>0\), one obtains

\[
\min_{s\in\{r,\delta\}}\inf_{\eta\in\mathbb C}
\frac{m_{1/2}(P_b^{-1}(s-\eta g_b))^2}{\|r\|^2}
\ge\frac{c_*a^{-13/2}}{N\log^2(2+a)}e^{2\beta_*n}.
\]

The ordinary mass domain follows from the response equation, and \(m_{1/2}(f)\le\sqrt b\|f\,d\mu\|_{\rm TV}\). The corresponding squared total-variation ratio therefore has lower bound \(c_*a^{-15/2}e^{2\beta_*n}/[N\log^2(2+a)]\). Both have lower logarithmic rate at least \(2\cdot10^{-6}\beta_*\), uniformly over the cutoff ratios and every complex scalar subtraction. The denominator is always the original unshifted source's squared Hilbert norm. Choosing zero subtraction and using the inverse upper gives exponential upper bounds for the unshifted responses and all four infima. No original-source-normalized upper bound for arbitrary subtraction is inferred.

For \(s=r\), choosing \(\eta=\lambda_b\) includes the actual compatible response. The defect remains a separate test quantity. Restoring the mandatory theta atoms adds to each absolute variation, because they are singular to the continuous inverse measure. The [full projected proof](low-band-kernel.md#actual-absolute-moment-amplification) was independently read and accepted by two reviewers and the integrating author. This establishes actual absolute-moment amplification through an additional source equation; it does not infer that conclusion from the full measure-operator eigenvalue alone. No signed arithmetic mass or pointwise continuum sign follows.

### Arithmetic dual diagnostic

A separate complete derivation specializes the existing threshold-compatible response to the exact central edge coefficient. Its useful information is the dual's domain and scalar endpoint. For fixed nonzero output spin \(k\), let \((z_k)_0=0\), \((z_k)_J=2Z_{k,J}(1/2)\) for \(J\ne0\), \(h_k=P_b^{-1}z_k\), and \(\mu_k=\langle g_b,h_k\rangle\). The finite nonzero-spin masses make \(z_k\) a genuine Hilbert vector. Its exact response is \(\mathcal A_k(\nu)=\mathcal A_k^{\rm at}+\langle h_k,\rho_L\rangle-\lambda_b\mu_k\).

The spinwise constant threshold vector \(c\) is not Hilbert because \(c_0=-1\), but \(R_bc=t_b\) exists by the just-proved absolute kernel estimate. At an admitted cutoff \(H_b\ne0\), set \(u=P_b^{-1}t_b\), \(\zeta=c-u\), \(\beta_k=\mu_k/H_b\), and \(\xi_k=h_k-\beta_k\zeta\). For every Hilbert source with finite absolute scalar mass, \(\mathfrak a_b(P_b^{-1}s)=\langle\zeta,s\rangle\) as an ordinary integral. Substituting the actual threshold quotient gives

\[
\mathcal A_k(\nu)=\mathcal A_k^{\rm at}+\beta_kD
+\langle\xi_k,\rho_L\rangle,
\qquad \langle\xi_k,g_b\rangle=0.
\]

The extended domain \(\mathcal H_b+\operatorname{span}\{c\}\) gives \(P_b\zeta=c\) and \((I+Q_b)\xi_k=z_k-\beta_kc\). The scalar row therefore obeys \((\xi_k)_0(E)=\beta_k+O(E)\), with entire energy continuation and exact zero half moment. Equivalently, the rank-one square roots in \((h_k)_0=-12\mu_k\sqrt E+O(E)\) and \(u_0=12H_b\sqrt E+O(E)\) cancel. When \(\beta_k\ne0\), this dual lies outside the ordinary Hilbert space, but its pairing with the actual \(\rho_0(E)=O(E)\) is finite. Every nonzero scalar row changes sign because its continuous integral against \(E^{-1/2}\) is zero. No nonvanishing theorem for that row at every \(k,b\) is asserted.

The lead and independent reviewers accepted this complete domain calculation. Its boundary derivative and atom increment are projections of the existing cutoff-transfer identities, so no new transport mechanism or proof note is introduced. Applying its entire row to the finite actual seed list likewise recovers the existing source identity. Eliminating the explicit \(\lambda_b\) leaves the signed pairing against the prescribed source uncontrolled; Gram positivity and the amplification lower bound give it no sign. Further structural and scalar-only exploratory checks gave no proved lower bound for the actual \(H_b\); they remain temporary and are not used as large-cutoff evidence.

### Complete-class constraint check

The distinct full-class investigation tested joint Laplace Gram positivity against the scalar scattering residual. If \(p\) is the positive scalar target transform, \(B\) the positive scalar baseline transform and \(\ell=p-B\), then every finite matrix \([p(y_i+y_j)]\) is positive semidefinite. This gives \([\ell(y_i+y_j)]\succeq-[B(y_i+y_j)]\), a lower matrix bound. The gap-weighted and two-independent-chiral-temperature versions follow by the same positive-measure integral; neither is an upper estimate on the difference. On a compact height interval, the scalar norm expansion still needs the mixed cancellation between \(p\) and \(B\). Dropping that term leaves separate positive bounds that diverge at the hot endpoint. Testing exact scattering with a compact scalar observable recovers the existing noncuspidal variational mechanism; testing with the unknown remainder itself would need a new primary-kernel sign or coercivity estimate.

The previously constructed positive integer comparator also obeys these Laplace Gram constraints, while still failing exact modularity at its known rational cusp. It is no counterexample to a theorem using all crossing equations. The lead checked the matrix argument, and an independent investigator and reviewer reached the same bounded conclusion. No new full-class upper estimate, feasible spectrum or general obstruction to a different positivity mechanism is claimed. This check remains a synthesis of the existing constraints, with no new route note.

### Verification and handoff

The lead read the complete durable R179–R221 and F23–F24. A separate complete six-path synthesis review accepted every proof and shared change after three prose corrections: explicitly squaring both variations on the original squared Hilbert scale, identifying the still-open compatibility quotient, and requiring an admitted nonzero denominator in the dual diagnostic. Both proof-note authors released their files before the exact-path commit. The full unit check passed 11 fixed input hashes, 99 Markdown files, 913 relative links, eight Python syntax checks and fourteen JSON parses; all forty-one added heading links and whitespace passed. The kernel note also passed 284 unique equation tags, 453 display pairs and heading nesting; the cutoff note passed 179 unique tags, 240 internal references, 275 display pairs and heading nesting. No fixed input, instruction, code or numerical data changed, and concurrent temporary investigations remain separate.

This continuation is progress: both full finite-measure inverses now have proved exponential growth order, and a separate projected equation proves actual absolute-moment amplification after arbitrary scalar subtraction. The actual compatibility numerator is quantitatively bounded, and the positive-tail onset can be written in terms of the universal band denominator. C remains unresolved. The next consequential step is quantitative denominator selection, an estimate using cancellation in the actual quotient, control of the signed exterior response in the finite interval above the cutoff, or a new complete-class remainder or integer-feasibility mechanism. Absolute variation growth alone settles none of those signs or the discrete positive-integer requirement.

## Thirty-ninth continuation: quantitative denominator selection

The lead reread ENTRY.md in full and inspected the clean worktree at `775f20f`. The preceding continuation is progress: it proved the finite-measure inverse bounds, actual absolute-moment amplification and the compatibility-numerator upper estimate. The new work targets the remaining denominator and actual exterior sign, with a separate complete-class arithmetic test. Repeated variants of the amplification degree, tail constants and already closed functional families remain paused.

### Quantitative selection

The [new denominator theorem](low-band-kernel.md#quantitative-denominator-selection) turns the earlier locally finite zero result into quantitative cutoff selection. The lead proposed continuing the full fixed-spin operator and replacing its possibly meromorphic inverse response by a holomorphic bordered determinant. Separate investigators completed the determinant growth bound and the propagation estimate, and the lead and independent reviewers read both complete proofs.

For spins \(|j|\le N\), put \(B=N+1\) and use scalar coordinates \(e=bx^2\), \(f_0=xF_0\), alongside the retained arcosh coordinates for nonzero spin. The resulting operator acts on a fixed sum of \(2N+1\) ordinary \(L^2([0,1])\) spaces. The exact scalar zeros remove every output division by \(x\), the scalar rank kernel becomes \(24by\), and the threshold row has scalar component \(-2\int F_0\). The arcosh branches glue on the upper half disk \(|b|<10B\) and two endpoint neighborhoods. They need not cross the real spin branch points.

Taking output Taylor radius \(1+1/\log(100B)\) keeps the magnitudes of both energies at most \(CB\) on this entire complex domain. The intact cosine bracket, including every modulus and the continued zeroth term, therefore has bound \(e^{CB}\). Its Taylor rows form a normally convergent trace-class series. A degree-\(m\) approximation has rank at most \((2N+1)(m+1)\), and the geometric remainder bounds the singular values. Summing \(\log(1+s_k)\) gives

\[
|\Delta_N(b)|,\ |\mathcal F_N(b)|
\le\exp\!\bigl[CB^3\log(2+B)\bigr].
\]

The border adds only two ranks. At zero the nonzero-spin block is \(I+iT_N\), with \(T_N\) self-adjoint and trace class; hence \(|\Delta_N(0)|\ge1\) and \(\mathcal F_N(0)=-2\Delta_N(0)\). At real physical cutoffs, the coordinate map is injective into the positive Hilbert compression, proving \(\Delta_N\ne0\) and \(H_b=\sqrt b\,\mathcal F_N/\Delta_N\). No bounded inverse in the complex domain is assumed.

The separate propagation proof uses a single annular estimate and an explicit harmonic barrier. If \(|F|\le M\), \(M\ge2\), and \(|F(0)|\ge1\) on the stated domain, the annular estimate finds a point near \(i/32\) with \(|F|\ge M^{-3}\). The Poisson integral of \([N+3/8,N+5/8]\), minus a linear height term chosen to be nonpositive on the semicircle of radius \(4B\), has value at least \((192\pi B^2)^{-1}\) at that point. The subharmonic maximum principle gives

\[
\max_{x\in[N+3/8,N+5/8]}|F(x)|\ge M^{-768\pi B^2}.
\]

Uniform interior boundedness handles the omitted real branch points. Applying this to the bordered determinant gives, for every \(N\ge1\), a cutoff

\[
b_N\in[N+3/8,N+5/8],\qquad
|H_{b_N}|\ge\exp\![-C(N+1)^5\log(N+3)].
\]

The ordinary trace-class determinant facts were checked in [Bornemann, arXiv:0804.2543v2, Section 3, printed page 10](https://arxiv.org/pdf/0804.2543v2), equations (3.1)–(3.5) and the invertibility statement. The accessed PDF carries the arXiv v2 stamp of 24 June 2008 and a manuscript date of 26 November 2024; both were inspected on 13 September 2026. The proof derives its own exterior-power modulus bound and border sign. It does not use the paper's later perturbation lemma. No new source snapshot or numerical data is required.

For the actual allowed charges set \(N_a=\lfloor3a/800\rfloor\), \(b(a)=b_{N_a}\). Then \(b(a)/a\to3/800\) inside the stipulated interval. The previous numerator theorem includes all prescribed atom preprocessing uniformly over that interval, so

\[
|\lambda_{b(a)}|\le\exp\!\bigl[Ca^5\log(2+a)\bigr].
\]

The [selected-cutoff tail corollary](cutoff-response.md#selected-cutoff-positive-tail) now yields actual all-spin continuum positivity for

\[
e\ge Ca^9\log^2(2+a),\qquad j\in\mathbb Z,\quad |j|\le e.
\]

This is a uniform sufficient onset, with all unbounded output spins and energies retained and the high atoms nonnegative separately. The cutoff ratio varies with charge; no prescribed fixed ratio has been quantitatively separated. The bound is not asserted sharp or necessary. An \(O(a)\) sufficient onset, the actual continuum sign in the remaining interval and the discrete positive-integer construction remain unresolved.

### Thermal scale check

A separate exact thermal calculation checks whether the positive diagonal response can stand in for the signed denominator. Put \(u_b=P_b^{-1}g_b\), \(C_b=\langle g_b,u_b\rangle>0\), and retain \(H_b=\mathfrak a_b(u_b)\). Here \(c\) is the threshold coefficient vector, \(c_0=-1\), \(c_j=2d(|j|)\) for \(j\ne0\). Divide the ordinary thermal crossing difference \(\sqrt y e^{-2\pi yE}-y^{-1/2}e^{-2\pi E/y}\) by its scalar value at zero, then take the limit \(y\to1\). This gives the all-spin test

\[
f_{*,j}(E)=(1-4\pi E)e^{-2\pi E},\qquad
f_*+Rf_*=-c,\qquad \langle g,f_*\rangle=0.
\]

The scalar coordinate of this test tends to one, so it is outside the ordinary Hilbert and mass spaces. Its kernel action and half moment are nevertheless ordinary absolute integrals. On the low band, \(f_{*,L}+c_L\) is in the Hilbert-and-mass intersection. With \(\zeta_L=c_L-P_b^{-1}t_b\), the extended response equation gives \(f_{*,L}=-\zeta_L-P_b^{-1}R_{LH}f_{*,H}\) and \(\langle g_b,\zeta_L\rangle=H_b\). Pairing with \(g_b\), and using the full zero half moment, proves

\[
H_b=\langle g-R_{HL}u_b,f_{*,H}\rangle,
\qquad
H_b+2\sqrt b\,e^{-2\pi b}
=-\langle u_b,R_{LH}f_{*,H}\rangle.
\]

The centered term follows from the exact scalar tail integral \(\int_b^\infty E^{-1/2}(1-4\pi E)e^{-2\pi E}dE=-2\sqrt b e^{-2\pi b}\). The full reference mass of every unit energy slab \([B,B+1]\), \(B\ge1\), is \(O(1)\), uniformly through spin openings: the old edge integrals are bounded by \(CB^{-1/2}(\sqrt{d+1}-\sqrt d)\), where \(d=B-|j|\), and their spin sum telescopes; the newly opened pair costs \(O(B^{-1/2})\). Thus the tail squared Hilbert norm is at most \(Cb^2e^{-4\pi b}\), its half-energy moment at most \(Cb^{3/2}e^{-2\pi b}\), and its logarithmic half-energy moment costs only \(\log(2+b)\). Reciprocity and the full square-root-energy kernel bound give tail Gram energy at most \(Cb^3\log(2+b)e^{-4\pi b}\). Compact energy truncation proves positivity and Gram Cauchy–Schwarz for these convergent tail pairings. Since the compact vector's Gram energy is \(C_b\), and capacity monotonicity gives \(C_b\ge C_1>0\),

\[
\frac{|H_b|^2}{C_b}\le Cb^3\log(2+b)e^{-4\pi b},\qquad b\ge1.
\]

The lead and separate reviewers accepted the full ordinary-domain argument, including the centered sign and every spin endpoint. This is a relative upper bound, not a denominator lower or a sign theorem. It excludes a polynomial lower comparison of \(|H_b|\) with \(\sqrt{C_b}\); the selectable absolute lower bound instead comes from the determinant proof. The calculation is retained here as a scale diagnostic, without a separate route note.

### Complete-class phase test

The independent arithmetic investigation tested whether integer multiplicities could be used through an ordinary power series with bounded rational denominators in the conformal weights. The [retained complexification and vacuum projection](infinite-completion-route.md#vacuum-projection) give a stronger obstruction to that premise: at each eligible \(c>1\), the residues \(h\bmod1\) are dense in the circle, even after deleting all states with bounded \(\bar h\). The symmetric statement follows by exchanging the two sides. Integrality is unnecessary.

Here is the complete short derivation. Fix \(t>0\) and define a positive circle measure with vacuum weight \(e^{-\pi cY/12}\chi_{\rm vac}(it)\chi_{\rm vac}(i/Y)\) at phase \(e^{-2\pi ic/24}\), and primary weights \(e^{-\pi cY/12}d_\alpha\chi_{h_\alpha}(it)\chi_{\bar h_\alpha}(i/Y)\) at phases \(e^{2\pi i(h_\alpha-c/24)}\). Normal convergence, the integer character-translation law and simultaneous \(S\) give its Fourier coefficients

\[
\widehat\mu_Y(n)=e^{-\pi cY/12}\mathcal Z(n+it,i/Y)
=e^{-\pi cY/12}\mathcal Z\!\left(-\frac1{n+it},iY\right)
\longrightarrow\chi_{\rm vac}\!\left(-\frac1{n+it}\right).
\]

Put \(a_0=(c-1)/24>0\). An elementary Gaussian integral gives

\[
\chi_{\rm vac}(-1/\tau)=\int_0^\infty
2\sqrt2\left[\cosh(4\pi\sqrt{a_0}P)-\cosh(4\pi\sqrt{a_0-1}P)\right]
\chi_{a_0+P^2}(\tau)\,dP.
\]

When \(a_0<1\), the second cosh is the corresponding cosine. The bracket is strictly positive for every \(P>0\). At \(\tau=n+it\), the phase is \(e^{2\pi in(P^2-1/24)}\). The limiting circle measure is therefore the pushforward of the displayed positive Gaussian-weighted density at \(it\) under \(P\mapsto e^{2\pi i(P^2-1/24)}\). It has full circle support. Fourier convergence, including the total mass at \(n=0\), implies weak convergence by trigonometric polynomial approximation.

For any fixed \(B\), the mixed thermal trace gives \(\sum_{\bar h_\alpha\le B}d_\alpha e^{-2\pi t h_\alpha}<\infty\). The eta transformation bounds these states' entire normalized measure mass by \(O_{c,t,B}(Y^{-1/2}e^{-\pi(c-1)Y/12})\), which tends to zero. The vacuum also vanishes. Applying weak convergence to an open phase arc consequently supplies primaries in that arc with \(\bar h>B\). This proves the density statement and excludes any common bounded rational denominator for the weights. The lead independently checked the exact Gaussian constant, phases, deletion estimate and absence of a uniform twist-gap assumption.

The normalized circle weights are real and temperature dependent, so no integer-measure closure can be applied to this limit. The argument gives no charge-uniform onset or information near the total gap. It clarifies a failed arithmetic premise and does not furnish a new full-class upper estimate. The separate actual-source edge test also remains open: the exact central dual reduces to the known finite seed evaluations, while its scalar zero half moment does not determine the signed packet pairing or the nonzero-spin contribution. No repeated transport identity or generic-source example is promoted to a new sign theorem.

### Verification and handoff

The lead read the complete durable R222–R250, F25–F27 and every changed proof-note handoff. Separate complete reviews accepted both integrations. A complete six-path synthesis review accepted every shared change and both retained log proofs after clarifying the thermal test as a limit of the normalized crossing difference, rather than a derivative of that quotient. Both proof-note authors released their files before the exact-path commit. The full unit check passed 11 fixed input hashes, 99 Markdown files, 922 relative links, eight Python syntax checks and fourteen JSON parses; all forty-four added heading links and whitespace passed. The kernel note also passed 313 unique equation tags, 482 display pairs and heading nesting; the cutoff note passed 182 unique tags, 256 internal references, 278 display pairs and heading nesting. The batch preserves fixed input, instructions, code, numerical data and concurrent temporary work.

This continuation is progress: the actual denominator and compatibility quotient now have uniform quantitative bounds along selected proportional cutoffs, and the actual all-spin positive tail has a uniform ninth-power logarithmic sufficient onset. The next target is the signed response near the proportional cutoff or a new complete-class remainder or integer-feasibility mechanism. Improving the polynomial exponent alone would still leave that sign problem. A selected exponential-in-charge coefficient bound could shorten the sufficient tail to linear energy, but even that would require positivity in the intervening interval. C remains unresolved, with no admissible fixed-margin discrete integer spectrum constructed.

## Fortieth continuation: a linear window for actual positivity

The lead read `ENTRY.md` in full and began from the clean preceding commit `a94c85e`. The preceding continuation was progress. Work was split between the actual near-cutoff response, actual numerator behavior at denominator zeros, and a higher-order integer quadrature mechanism. The new committed theorem concerns the actual continuum sign, rather than an improved determinant exponent.

### Exact finite-window reduction

The complete proof is retained in [cutoff-response.md, W1–W15](cutoff-response.md#a-linear-window-for-actual-positivity). For every sufficiently large allowed charge, every cutoff with \(b/a\in[1/400,1/200]\) and \(H_b\ne0\), and the prescribed actual source, there is one absolute finite \(C_0\) such that

\[
q_{b,j}(e)\ge0\ \text{on the complete exterior}
\quad\Longleftrightarrow\quad
q_{b,j}(e)\ge0\ \text{for every }j\in\mathbb Z,
\ \max(b,|j|)<e\le C_0a.
\]

The lead identified the exact cubic thermal null \(h_j(E)=e^{-x}x(x^2-9x/2+3)\), \(x=2\pi E\). Its scalar value at zero and half moment vanish; odd differentiation of full thermal crossing gives \(Ph=0\). The unshifted scalar forcing residual \(\eta_{g,b}=g-R_{HL}P_b^{-1}g_b\) consequently has zero pairing with \(h\) on the full exterior. Since \(h\) is positive above \((9+\sqrt{33})/(8\pi)\), this residual must take both signs there. Analytic continuation excludes an identically zero residual.

The quantitative step uses the retained inverse upper and elementary fixed-disk propagation theorems. For the entire scalar coordinate \(F_b(t)=\eta_{g,b}(bt^2,0)/(\sqrt b\,t)\), capacity monotonicity gives \(F_b(0)=1-12C_b\le1-12C_1<0\), while its complex disk supremum is at most \(e^{Cb}\). The propagation inequality gives \(\|F_b\|_2\ge e^{-Cb}\), and division by its supremum gives \(\|F_b\|_1\ge e^{-C'b}\). This supplies nonzero weighted scalar absolute mass between \(2b\) and \(3b\). The full zero pairing splits the total weighted absolute mass equally between its two signs. A global bound \(|\eta_g(e,j)|\le e^{Cb}\sqrt e\), the positive exponentially decreasing weight and the uniform full-spin reference mass per unit energy slab then place at least \(e^{-Kb}\) of each sign inside \(b<e<Lb\), with fixed \(K,L\).

All source bounds are taken before the actual scalar quotient. On this fixed window the actual unshifted residual \(\eta_{\rho,b}=\rho-R_{HL}P_b^{-1}\rho_L\) has supremum at most \(e^{Ca}\). The exact six vacuum and pair inputs have size \(O(a)\); their complete continued cosine kernels on output energy \(O(a)\) have exponential-in-charge bounds. The prescribed \(O(a)\) theta atoms add only a polynomial term. The row norm of the full \(R\), including its scalar rank, is at most \(C\sqrt e\,b\log(2+b)\). Combining it with the actual packet norm and the inverse upper gives the residual bound and its full \(h\)-weighted integral bound.

If \(q_b=\eta_{\rho,b}-\lambda_b\eta_{g,b}\) is nonnegative throughout \(b<e<Lb\), integration separately over the positive and negative portions gives \(|\lambda_b|\le e^{C'a}\). Conversely, a larger coefficient forces a negative actual continuum value already in this window. The coefficient-dependent tail theorem then covers all omitted energies above another constant times \(a\). The constants are selected in that order, proving the displayed equivalence without a denominator lower bound. The initially proposed scalar-only version of the coefficient constraint was rejected: the zero pairing and quantitative signs belong to the full spin sum. The retained proof uses every spin throughout.

The previously selected \(Ca^9\log^2(2+a)\) positive tail remains an unconditional sufficient onset. The present theorem instead bounds the energy of a possible negative witness by \(C_0a\), at every admitted proportional cutoff. It does not assert an unconditional \(|\lambda_b|\le e^{Ca}\), a linear positive tail without the finite-window premise, or any cutoff where that premise holds. Neither constant is optimized or numerically certified.

### A consequence at a genuine pole

Fix one sufficiently large allowed charge and a noninteger cutoff \(b_0\) strictly inside its prescribed ratio interval, with \(H_{b_0}=0\), in a neighborhood with no atom-preprocessing change. The actual numerator \(\mathcal N_a(b)=\mathfrak a_b(P_b^{-1}\rho_L)-D\) and denominator are real analytic there. This follows from the retained fixed-coordinate band family, analytic source and response, and its bounded ordinary mass row; it does not use bounded scalar mass on arbitrary Hilbert input.

If \(\operatorname{ord}_{b_0}\mathcal N_a<\operatorname{ord}_{b_0}H\), then \(|\lambda_b|=|\mathcal N_a(b)/H_b|\to\infty\) from both neighboring sides. The new necessary coefficient bound is uniform in this cutoff neighborhood at the fixed charge. Hence every sufficiently close admitted cutoff has a negative actual continuum value below \(C_0a\), regardless of pole parity. If nonnegative actual continua occur along cutoffs approaching this zero, the quotient must instead have a removable germ, requiring numerator vanishing to at least the denominator's order. This is stronger than merely asking whether the numerator vanishes at the zero.

No denominator zero is proved to exist, and no noncancelling zero in the proportional regime has been established. At an integer opening or a preprocessing change, the order comparison above is not silently applied across different germs; the coefficient bound itself remains valid separately at every admitted cutoff. The independent fixed-cutoff source investigation and higher-order integer correction are separate from this finite-window result and do not supply its missing positive premise.

### Verification and handoff

The lead read the complete quantitative sign-mass and actual-source derivations before integrating W1–W15. Two independent reviewers accepted the complete durable theorem and proof, including the scalar analytic quotient, both propagation exponents, full-spin absolute domains, constant ordering, positive and negative mass inequalities, actual preprocessing and the conditional tail scope. A separate source reviewer accepted the full corrected all-spin residual and coefficient argument. The scalar observation only establishes a nonzero absolute mass; no scalar-only sign theorem is used.

A final complete six-path synthesis review accepted every changed proof, summary and local pole consequence. The full unit check passed 11 fixed input hashes, 99 Markdown files, 932 relative links, eight Python syntax checks and fourteen JSON parses; all thirty-three added heading links and whitespace passed. The cutoff note also passed 197 unique equation tags, its new internal references, 293 display pairs and heading nesting. Only the six stated unit documentation paths are included in this batch; fixed input, instructions, code, numerical data and concurrent temporary work are preserved.

This continuation is progress: the actual all-spin global continuum sign problem has an exact reduction to a fixed macroscopic energy window, without first separating the denominator. The next calculation must establish or refute that window condition for an unbounded allowed charge sequence, or provide a new complete-class mechanism. Improving the selected unconditional tail exponent alone is unnecessary for this reduction. Integer quadrature still needs a verified positive reserve and a convergent exact correction scheme; local kernel approximation alone is insufficient. Conjecture C remains unresolved.

### Conditional integer construction

The first batch of this continuation was committed as `5aa9f3b`, with a clean worktree before the following integration. The parallel primal investigation developed a [moment-matched integer construction](global-integer-correction.md#moment-matched-integer-construction) using the actual finite-measure inverse and selected denominator estimates. Its conclusion is conditional but constructive: a positive exactly modular reference satisfying the explicit tail-reserve, uniform doubling and initial local-mass conditions can be converted to a fully admissible discrete positive-integer spectrum at the same charge, with the same vacuum and no decrease in gap. No reference satisfying all these hypotheses has been established here.

The initial centroid test again showed that a compact rounding seed generally leaks a continuous output into earlier energies. The higher-order construction allows the finite continuous seed correction to extend backward. What it prescribes exactly is the complete modular output below a finite cutoff. This distinction avoids inferring output support from preservation of a seed's singular part.

For a fixed-spin cell of width at most one, match the energy moments through degree \(k\), including mass, between its continuum and unit-weight nodes. The central kernel term then cancels exactly. In a fixed complex neighborhood of that cell, the imaginary parts of \(\sqrt{E\pm J}\) are uniformly bounded even at a spin edge. Cauchy estimates for the intact cosine bracket therefore give a moment-cancelled response bounded by a geometric factor in \(k\), times \(\sqrt e\,e^{\gamma\sqrt e}\). This retains every output spin and every modulus. A coarse complex bound depending on \(\sqrt{eB}\) in its exponent would have missed the required exterior envelope.

Let \(\nu\) be this zero-mass cell difference, \(r=(R\nu)_L\), \(u=P_B^{-1}r\), \(y=P_B^{-1}g\), and \(\eta=-\mathfrak a(u)/H_B\). The seed \(\sigma=\nu-u\,d\mu-\eta y\,d\mu\) satisfies \(\mathfrak a(\sigma)=0\) and \(P_{B,\mathcal M}\sigma=\nu-\eta g\,d\mu\). Its canonical completion plus reduced modular constant \((\eta+12m_g(\sigma))/\sqrt2\) consequently has complete low-band measure exactly \(\nu\), no scalar threshold change and no exterior atoms. The exterior continuous error and the backward seed correction are bounded by the moment error times \(\exp[CB^5\log(2+B)]\). Polynomially many exact moments can therefore compensate for the selected denominator cost without bounding the large direct seed variation by its smoothed residual.

The local quadrature input is [Gilboa–Peled, arXiv:1507.01505v2, Theorem 1.1, printed page 3](https://arxiv.org/pdf/1507.01505v2). The lead directly inspected the preceding definition of the threshold for every prescribed node count, the theorem and the doubling definition. The arXiv stamp is 17 June 2017, the served manuscript title date is 3 August 2018, and the inspection date is 13 September 2026. Applied to a cell of integer mass, the theorem requires enough absolute mass in each stated degree-dependent resolution interval; large total mass alone does not verify this sufficient condition.

Process the least advanced spin front first, choosing each cell width between \(1/2\) and \(1\) so its current continuum mass is an integer. Choose every correction cutoff above both that cell and a fixed calibration height \(E_*\). A uniform positive numerator envelope is needed only above \(E_*\): unprocessed density below it stays exactly unchanged. Assign each cell a budget proportional to \((2+L)^{-4}\). There are only \(O(L+1)\) cells with fronts in each unit energy interval, so the budgets sum. With \(k(L)=\lceil K[3+\max(E_*,L)]^5\log[3+\max(E_*,L)]\rceil\), the exterior changes preserve a fixed relative comparison with the original continuous reserve. The same comparison preserves the doubling and local quadrature bounds required at the next step.

The new nodes all have unit weights; repetitions and shared cell endpoints only add integer multiplicity. A closed previous cell can receive an additional integer atom at its shared endpoint, so exact compact stabilization is stated only after every relevant front passes strictly beyond that compact energy threshold. The original atomic measure remains a fixed summand. Each compact interval is eventually entirely discrete and locally finite. The sum of the complete corrections, rather than their ungrouped seeds, converges in every exponentially weighted total-variation norm: direct cell changes are bounded by the reference thermal mass on disjoint cells, and exterior changes are bounded by the summable relative budgets. This gives normal convergence on compact torus domains and preserves full modularity, all-temperature convergence and the exact vacuum. New uncensored atoms have both chiral weights at least \(a/2>0\).

The tail reserve gives eventual local mass growth at each fixed charge, once doubling is also available. It does not verify the first finite interval of cells or uniformity of the constants in charge. In particular, a nonatomic cell of total mass \(M\) cannot match moments through degree \(2M\) with only \(M\) unit nodes: the square of a polynomial vanishing at those nodes contradicts its positive integral. The initial node budget cannot be made arbitrarily large without a new input. The actual limiting constant-anchor family already has integer surviving theta and pair atoms; its constant direction is continuous. Its global nonnegativity and the required initial local-mass and doubling bounds remain unproved. A finite remote-anchor variant may have a different atomic issue and is not substituted for that limiting family.

The lead read the complete durable Q1–Q29 and every shared change. A final five-path synthesis review accepted the construction, all summaries and the actual-family qualification after clarifying moment degree and gap preservation. The proof-note author released the file before this exact-path batch. The full unit check passed 11 fixed input hashes, 99 Markdown files, 944 relative links, eight Python syntax checks and fourteen JSON parses; all twelve added heading links and whitespace passed. The integer note also passed 72 unique equation tags, its new internal references, 95 display pairs and heading nesting. The five-path batch preserves the first committed linear-window theorem, fixed input, instructions, code, numerical data and concurrent temporary work.

This second batch develops the integer correction mechanism beyond a formal compactness criterion. Its next required input is a reference satisfying the explicit hypotheses, or a sharper treatment of the initial cells. The new linear-window theorem isolates the actual continuum sign task but does not supply the quadrature hypotheses. Conjecture C remains unresolved.

## Forty-first continuation: actual continuum regularity

The lead reread ENTRY.md in full and continued from the clean committed state `1cd6812`. The preceding continuation was substantive progress: it reduced actual continuum nonnegativity to a linear energy window and supplied a conditional exact integer construction. The present investigation tests the latter construction's remaining reference hypotheses against the prescribed limiting family. The sign premise remains unproved.

### Uniform doubling from finite-window nonnegativity

The [actual doubling theorem](cutoff-response.md#uniform-doubling-of-the-actual-continuum) proves that, at every fixed sufficiently large allowed charge and admitted proportional cutoff, the finite-window nonnegativity premise implies one finite doubling constant for all exterior spinwise continuum cells of width between one half and one. It also establishes positive density almost everywhere and full exterior support. This removes a qualitative regularity hypothesis from the actual application of the integer theorem, while leaving its absolute mass requirements separate.

The proof first retains the complete source and correction. Write \(u=e+|j|\), \(v=e-|j|\), \(m=3a/10\), and \(D_a(x)=\cosh(2\pi\sqrt{ax})-\cosh(2\pi\sqrt{(a-2)x})\). The positive comparison numerator is

\[
W(e,j)=2D_a(u)D_a(v)+2\cosh(2\pi\sqrt{mu}).
\]

When \(v\le1/(100a)\), the leading pair cosine is at least \(3/4\); the vacuum contribution is nonnegative, and every higher denominator has an exponentially smaller rate than the positive pair floor. In the complementary region the vacuum denominator-one term dominates the entire pair and every higher denominator. The continued central terms grow only polynomially in the output. The actual finite-measure correction, with its full scalar coefficient, is \(O_{a,b}(\sqrt e)\). Consequently \(W/4\le q_b\le4W\) beyond a finite onset, uniformly through all spins and their edges. This tail comparison itself needs no assumption on the sign in the compact region and no prior upper bound on \(\lambda_b\).

The factorization \(D_a(x)=xH_a(x)\) gives \(H_a>0\) and \(0\le(\log H_a)'\le2\pi^2(a-1)/3\). The remaining cosh factor has logarithmic derivative at most \(2\pi^2m\). After division by \(\sqrt{uv}\), each unit cell is therefore comparable to \(A_Iv^{1/2}+B_Iv^{-1/2}\), with positive amplitudes of arbitrary ratio and a comparison constant at most \(Ce^{Ca}\). The two shifted power measures have an absolute doubling constant, interval restriction preserves a bounded constant, and positive mixtures preserve their common constant. This proves \(Ce^{Ca}\) tail doubling uniformly over all spins.

The complete numerator is analytic through every positive physical endpoint. Its positive tail excludes an identically zero spin row. Under global nonnegativity, every compact region therefore has finitely many numerator zeros of finite order in each of finitely many spins. Isolating both zeros and spin edges gives integrable power weights with exponent greater than \(-1\); away from those points the density is bounded above and below. Compactness handles the remaining interval radii. The maximum of these finitely many constants and the tail constant is the required \(D_{a,b}<\infty\). No effective bound on the compact-region constant or the quadrature threshold \(C(2D_{a,b})\) follows.

The lead and independent investigators reconstructed the complete proof. Full source review accepted the scalar normalization, all denominator rates and actual measure correction; separate local review checked interval restriction and the compact analytic argument. One wording correction explicitly includes a spin edge even when its numerator is nonzero, because its ordinary density still has an inverse-square-root singularity there. No new external theorem or numerical truncation is used in this regularity result.

### Actual thermal and degree calibration

The [actual reference calibration](global-integer-correction.md#actual-reference-calibration) controls the remaining reference constants in the moment degree under the same finite-window sign premise. Let \(\mathcal M(t)=\int e^{-tE}d\mu\) for the full positive nonvacuum primary measure. Every surviving atom and continuum point has \(E\ge b\). The exact vacuum factor and first self-dual thermal derivative give

\[
\int(2\pi E-\tfrac12)e^{-2\pi E}d\mu
=e^{2\pi a}\left[(\tfrac12+2\pi a)(1-e^{-2\pi})^2
+4\pi e^{-2\pi}(1-e^{-2\pi})\right].
\]

Since \(b\ge a/400\), positivity bounds \(\mathcal M(2\pi)\le Ce^{2\pi a}\). Crossing between \(y=1/(2\pi)\) and \(y=2\pi\) then gives \(\mathcal M(1)\le Ce^{4\pi^2a}\), with both vacuum null factors retained. The full thermal cell-mass constant therefore has logarithm \(O(a)\). This concerns the complete positive reference, not the signed inverse response.

The finite-window coefficient constraint also gives the strong half-baseline lower bound above \(E_*=C_*a\). At every sufficiently large charge it dominates \(\sqrt e\,e^{C_0\sqrt e}\) throughout that tail, so the integer construction can set \(m=1\). Its moment-error exponent needs to dominate only \(CT^5\log T+Ca+L+C\log T+C\), where \(T=3+\max(E_*,L)\). Since \(T\ge a,L\), one absolute degree constant suffices. Thus \(k(L)=O(a^5\log a)\) on initial linear-energy cells, with a charge-independent constant, and the smallest resolution is of order \(a^{-10}(\log a)^{-2}\).

The lead independently reconstructed this calibration and read the complete durable Q30–Q35. Separate review accepted the thermal normalization, surviving atom energies, constant ordering and absence of hidden dependence on the doubling threshold in the chosen degree. It supplies no initial half-cell mass, no absolute mass at the fine resolution and no effective compact-region \(D_{a,b}\). Analytic continuation alone can give very small positive local mass; it has not supplied the unit-scale mass needed by the quadrature theorem. No subunit-mass interval of the actual source has been established either.

### The absolute edge remainder cannot isolate the central response

A separate bounded test checked the existing sufficient condition for extracting the central arithmetic mass response at an actual high-spin edge. It supplies no continuum sign. Let \(r=\rho_L\) be the actual preprocessed source, let \(\nu^{\rm at}\) be its prescribed removed theta atoms, and put

\[
\nu_\eta=\nu^{\rm at}+[P_b^{-1}(r-\eta g_b)]d\mu,
\qquad \eta\in\mathbb C.
\]

The actual compatible response is obtained by setting \(\eta=\lambda_b\). All these measures are parity even: source preprocessing is invariant under spin reflection, the full kernel commutes with that reflection, and its inverse is unique. Total variation preserves the reflection, including the ordinary edge measure and singular atoms. If \(M_s(\nu)=\sum_J\int E^s d|\nu_J|\), the original oriented moment in the complete Weil bound therefore satisfies

\[
\sum_J\int(E+J)^{1/4}d|\nu_{\eta,J}|
\ge2^{-3/4}M_{1/4}(\nu_\eta)
\ge2^{-3/4}b^{-1/4}M_{1/2}(\nu_\eta).
\]

The [actual moment theorem](low-band-kernel.md#actual-absolute-moment-amplification), equation (R219), applies before selecting the scalar coefficient. Together with \(\|r\|\ge c a^{-1/4}e^{S_a}\), \(S_a=4\pi a\sqrt\kappa\), it gives, for \(n=\lfloor\varepsilon a\rfloor\), \(\varepsilon=10^{-6}\) and \(\beta=\log(33/31)-160\pi\varepsilon>0\),

\[
M_{1/2}(\nu_\eta)
\ge c a^{-7/2}(n+1)^{-1/2}
[\log(2+a)]^{-1}e^{S_a+\beta n}.
\]

For every integer \(b<k\le20b/3\), multiply by the remaining factors in the [full edge remainder bound](cutoff-response.md#actual-large-output-response), namely \(k^{1/4}\sigma_{-1/2}(k)\log(2+kb)\). Since \(2\pi\sqrt{3ak/5}\le S_a\), the existing absolute majorant divided by the positive pair-edge scale obeys

\[
\frac{k^{1/4}\sigma_{-1/2}(k)\log(2+kb)
\sum_J\int(E+J)^{1/4}d|\nu_{\eta,J}|}
{\exp(2\pi\sqrt{3ak/5})}
\ge c a^{-4}e^{\beta\varepsilon a}\longrightarrow\infty.
\]

The same conclusion holds for the relaxed fourth-root majorant in (F18). Constants are uniform in the admitted cutoff ratio, the displayed spin range and every complex \(\eta\). Thus the stated sufficient small-remainder condition cannot hold for the actual response at these edges, even if finite-window positivity bounds its selected scalar coefficient. This is a lower bound on the absolute majorant, not on the signed higher sum or on the actual error. A useful edge asymptotic must control the higher-term cancellation together with the inverse, or evaluate the combined central and higher response. No primality assumption is needed. The lead and an independent reviewer checked the complete derivation, including the powers, original oriented moment and endpoint conventions.

### Verification and handoff

The lead read the complete durable G1–G16 and Q30–Q35. Independent proof reviewers and a final complete six-path synthesis review accepted both integrations, the actual edge diagnostic and every shared scope statement. Both proof-note authors released their files before the exact-path batch. The full unit check passed 11 fixed input hashes, 99 Markdown files, 962 relative links, eight Python syntax checks and fourteen JSON parses; all twenty-six added heading links and whitespace passed. The cutoff note also passed 213 unique equation tags, its new references, 312 display pairs and heading nesting; the integer note passed 78 unique tags, its local Q references, 101 display pairs and heading nesting. The six-path batch preserves fixed input, instructions, code, numerical data and concurrent temporary work.

This continuation is progress: actual finite-window nonnegativity would now provide positive support, uniform doubling, a unit tail reserve above a linear calibration height, and a charge-independent constant in the required moment degree. The initial absolute quadrature masses remain unproved, including their comparison with the effective compact doubling threshold. The next substantive input must settle the actual finite-window sign on an unbounded charge sequence, control those actual local masses, or give a sharper finite initial construction. For the edge sign route, the full inverse response must be treated with its higher arithmetic terms; the present absolute majorant cannot isolate the central term near the cutoff. No generic analytic-weight example substitutes for a claim about this source. Conjecture C remains unresolved.

## Forty-second continuation: continuous threshold anchor

The lead reread ENTRY.md in full and inspected the clean committed state `54e7659`. The preceding continuation was substantive progress on actual regularity and parameter calibration. The next investigation tested whether the initial integer construction needs the selected scalar denominator at all. An absolutely continuous remote seed now removes that cost from exact cell completion.

### Exact completion with a linear moment degree

The [continuous-anchor theorem](global-integer-correction.md#continuous-anchor-and-linear-moment-degree) works at every real correction cutoff \(B\ge2\), including zeros of \(H_B\). It uses the extended threshold row

\[
\zeta_B(E,J)=c_J-\mathfrak a_B\!\left(P_B^{-1}[R_{L,(E,J)}d\mu]\right),
\qquad c_0=-1,\quad c_J=2d(|J|)\ (J\ne0).
\]

The entire coordinate \(F_B(z)=\zeta_B(Bz^2,0)\) has \(F_B(0)=-1\), including the scalar rank term, which is linear in \(z\). On each fixed complex disk the full scalar-input column has numerator bounded by \(C_RBe\,e^{C_RB}\), plus that rank term. Its divisor-weighted ordinary variation is finite and at most \(e^{C_RB}\). The bounded finite-measure inverse therefore gives \(\sup|F_B|\le e^{C_RB}\). This applies the threshold row only in its proved ordinary measure domain.

The retained fixed-disk propagation lemma gives an exponentially controlled nonzero observation:

\[
I_B=\int_{2B}^{3B}\zeta_B(E,0)^2\,\frac{dE}{E}\ge e^{-CB}.
\]

Thus the scalar seed \(d\psi_B=\zeta_B(E,0)\mathbf1_{[2B,3B]}dE/(EI_B)\) has variation and numerator at most \(e^{CB}\), and extended threshold response exactly one. It is absolutely continuous and may have either sign. Cancel its low response by setting \(\theta_B=\psi_B-P_B^{-1}(R\psi_B)_L\,d\mu\). After the scalar rank constant is restored, this auxiliary object's complete positive-energy low output is zero and its threshold row is one. That intermediate threshold is canceled in the final combination.

For a same-spin moment-matched cell difference \(\nu\), put \(u=P_B^{-1}(R\nu)_L\), \(t=\mathfrak a_B(u\,d\mu)\), and

\[
\sigma=\nu-u\,d\mu+t\theta_B.
\]

Its threshold row is zero. Its ordinary Poincaré completion plus reduced modular constant \(12m_g(\sigma)/\sqrt2\) has complete output exactly \(\nu\) below \(B\). Its exterior has no atoms and has numerator

\[
t\mathbf1_{j=0}\mathbf1_{[2B,3B]}(e)\frac{\zeta_B(e,0)}{I_B}
+(R\sigma)_j(e).
\]

The direct signed remote density is part of the error estimate. The moment-cancelled residual bound and full measure inverse give both seed/rank-constant cost and exterior error of size \(\varepsilon e^{CB}\), with the same \(\sqrt e,e^{C\sqrt e}\) output envelope as before. No division by \(H_B\) remains. The initial actual reference still requires its admitted cutoff; independence of the denominator concerns the later correction cutoffs.

In the integer construction choose \(B=2+\max(E_*,L)\). This lies above every already processed endpoint and the current cell; the direct anchor lies in the unprocessed reserve. The logarithmic budget consists of \(CB+\log(2+C_{\rm ref})+L+O(\log(2+B)+\log(2+L))+\log(1+m^{-1})\). Hence \(k(L)=\lceil K[3+\max(E_*,L)]\rceil\) suffices. The same adaptive integer masses, relative comparison, prescribed quadrature, summable budgets and complete-output convergence now produce the conditional full-class spectrum. The remote signed density remains a small part of the continuous reserve until its own region is processed. All new atoms have integer weights, and the vacuum and gap are unchanged.

For the actual family under finite-window nonnegativity, the preceding calibration gives \(m=1\), \(E_*=C_*a\) and \(\log(2+C_{\rm ref})=O(a)\). One absolute degree constant therefore suffices: initial cells at \(L=O(a)\) need only \(O(a)\) moments, at resolution of order \(a^{-2}\). This materially weakens the former fifth-power logarithmic degree condition. It does not yet verify the initial absolute quadrature masses or the actual sign premise.

The lead derived and read the complete temporary and durable A1–A18. A separate investigator independently reconstructed the anchor and completion; a fresh full reviewer and an independent anchor-domain reviewer accepted every step. Final durable review checked the signed direct remote density, the unchanged output growth coefficient, every threshold and rank normalization, all-temperature summability and the distinction between the initial and correction cutoffs. No new external theorem is needed beyond the already retained quadrature and propagation inputs.

### A fixed-reference long-cell limitation

A bounded alternative tested indefinite enlargement of one initial cell at fixed charge. Let \(\mu\) be a fixed positive locally finite measure on \([L,\infty)\), \(L\ge0\), with every positive thermal moment finite, and suppose it is not a positive integer counting measure. If unit-weight quadratures of \(\mu|_{[L,B_n]}\), \(B_n\to\infty\), match energy polynomials through degree \(k_n\), then necessarily \(k_n/B_n\to0\).

Indeed, a subsequence with \(k_n\ge\kappa B_n\) would have integer node count \(M_n=\mu([L,B_n])\) and \(\log M_n=o(B_n)\). Taylor approximation of \(e^{-tE}\) gives

\[
\left|\mathcal L_{Q_n}(t)-\mathcal L_{\mu|_{[L,B_n]}}(t)\right|
\le2M_n\left(\frac{etB_n}{k_n+1}\right)^{k_n+1}\longrightarrow0
\qquad\left(0<t<\frac\kappa{4e}\right).
\]

A thermal bound at a smaller temperature in this interval bounds the number of unit nodes in each compact set. A vaguely convergent subsequence has a locally finite positive integer counting limit. The same thermal bound controls its omitted tails at every strictly larger temperature in the interval, so its Laplace transform equals that of \(\mu\) there. Holomorphy and uniqueness of the exponentially weighted finite measures imply equality of the measures, a contradiction. The lead and independent reviewers accepted the complete proof, including endpoint cutoffs and the strict temperature inequality.

This excludes indefinite long-cell enlargement with linear or higher exact energy-moment order for a fixed nonatomic reference. It does not exclude a single suitable finite cell, a reference changing with charge, or a different moment coordinate. The latter finite initial possibilities remain under investigation. The test is not an obstruction to the new unit-cell construction or to general integerization.

### Verification and handoff

The lead read the complete durable A1–A18 and every shared change. A final five-path synthesis review accepted the proof, the fixed-reference diagnostic and all summaries after clarifying the bounded inverse of a positive operator and three measure multiplications. The proof-note author released the file before this exact-path batch. The full unit check passed 11 fixed input hashes, 99 Markdown files, 969 relative links, eight Python syntax checks and fourteen JSON parses; all sixteen added heading links and whitespace passed. The integer note also passed 96 unique equation tags, its new references, 120 display pairs and heading nesting. The five-path batch preserves fixed input, instructions, code, numerical data and concurrent temporary work.

This first batch is progress toward an exact integer construction: it removes the correction denominator and its fifth-power degree cost. Actual finite-window positivity and the weakened initial local-mass condition remain open. The parallel finite initial investigation now tests square-root energy moments and uniform estimates at smaller fixed cutoff ratios. Those provisional calculations are outside this batch until their complete source, approximation, quadrature and convergence arguments have been reviewed. Conjecture C remains unresolved.

### Small-cutoff calibration and complete conditional integerization

The second batch closes the initial integer-conversion condition at sufficiently small fixed cutoff ratio. Two ingredients must be used together: a source estimate uniform as \(b/a\) decreases, and a finite long cell whose moments are taken in square-root energy. The preceding fixed-reference obstruction concerns indefinite energy-polynomial enlargement and does not apply to this finite construction.

The complete [small-cutoff calibration](cutoff-response.md#small-cutoff-calibration), (T1)–(T34), applies to the prescribed actual family at every \(1\le b<a/100\), with \(H_b\ne0\). The full source bound \(|q_{C_a,j}(e)|\le Cae\,e^{4\pi\sqrt{ae}}\) retains all six vacuum/pair inputs and every denominator. Scalar vanishing and physical edge integrability give a uniform low-band source norm. Combining the existing two-sign mass theorem with positivity on \(b<e<Lb\) yields

\[
\log(2+|\lambda|+\mathcal U_a)
\le A\sqrt{ab}+Bb+C\log a.
\]

The baseline margin \(c_*a^{-3/2}e^{D_*\sqrt{ae}}\), \(D_*=2\pi\sqrt{0.59}>2\), then dominates the complete response error \(\sqrt e\,\mathcal U_a\) above \(R_*b\), with one absolute \(R_*>L\). This uses \(b\le\sqrt{ab}/10\) and \(\log a/\sqrt{ab}\to0\) uniformly for \(b\ge1\); no hidden onset \(e\ge Ca\) is imposed. The actual exterior is at least half its positive baseline there. Ordinary absolute mass through every finite \(V\ge b\) obeys \(\log(2+M_{\rm abs}(V))\le A\sqrt{aV}+BV+C\log a\), including the sum over spins. The extension past \(V=a\) follows by absorbing \(\log V\) into the linear term. None of these implications proves the initial sign premise.

The full [integer theorem](global-integer-correction.md#integer-completion-at-a-small-proportional-cutoff), (B1)–(B23), uses \(x=\sqrt{E-|J|}\). For \(A\ge0\), the elementary inequality \(|\operatorname{Im}\sqrt{z^2+A}|\le|\operatorname{Im}z|\) controls the entire full kernel on a large ellipse. The continued central term cancels with the zeroth moment, and the scalar rank term cancels with the first. For an initial cell ending at \(V\ll a\), the ellipse has parameter \(1+\eta\sqrt a/d_x\), while the full kernel grows only as \(\sqrt{ae}\,e^{\gamma\sqrt{ae}}\), with \(\gamma=2\pi\eta\le D_*/8\).

Continuous-anchor completion gives exterior error

\[
C\|\nu\|_{\rm TV}\sqrt a\,\varrho^{-k}
e^{CB+\gamma\sqrt{aB}}\sqrt e\,e^{\gamma\sqrt{ae}},
\qquad e>B,
\]

including the signed direct density on \([2B,3B]\). Below \(B\), its complete output is exactly the prescribed cell difference, with no threshold atom. The low-output exponential is retained; on \(e>B\) it may be absorbed by changing \(\gamma\) to \(2\gamma<D_*/2\). The baseline lower bound consequently permits a uniform relative error estimate.

Set \(E_*=R_*b\), \(U=8E_*\), and process each \(|J|\le E_*\) on \([\max(b,|J|),V_J]\), where \(U\le V_J\le U+1\). The upper half of its \(x\)-interval lies in the positive reserve and has density at least \(ca^{-3/2}V_J^{-1/2}e^{(D_*/2)\sqrt{aV_J}}\). For every nonnegative degree-\(k\) polynomial, Chebyshev extrapolation and a derivative estimate give

\[
\int p\,d\mu
\ge ca^{-3/2}k^{-4}
e^{(D_*/2)\sqrt{aV_J}-k\log6}\operatorname{Var}(p).
\]

Choose \(k=\lfloor[D_*/(4\log6)]\sqrt{aU}\rfloor\). Its exponential lower margin verifies the prescribed integer-count criterion from [Kane, arXiv:1112.4900v3, Proposition 20](https://arxiv.org/pdf/1112.4900v3). The lead and independent reviewers directly inspected the source definition and proposition: nodes may repeat, and normalizing an integer-mass measure by its mass gives exactly the criterion \(\inf_{\operatorname{Var}p=1}\int p\,d\mu>1/2\). The version stamp is 25 June 2012; the served manuscript title page reads 15 June 2018. Inspection was on 13 September 2026.

The positive mass increment on \([U,U+1]\) exceeds one, so the endpoint can be chosen to make the cell's entire continuum mass an integer. Kane then supplies exactly that many unit nodes. Use the same completion cutoff \(B=2U+4\) for all initial rows. The uniform logarithmic error budget is

\[
A'\sqrt{a(U+1)}+A'B+C'\log(2+a)
-k\log\!\left(\eta\sqrt{\frac a{U+1}}\right).
\]

Fix every absolute source and kernel constant first. With \(\tau=U/a=8R_*\kappa\), the negative term divided by \(\sqrt{aU}\) tends to \(c_0\log(\eta/\sqrt\tau)\), which becomes arbitrarily large as \(\tau\downarrow0\), whereas \(B/\sqrt{aU}\to2\sqrt\tau\). Thus sufficiently small fixed \(\kappa\), followed by sufficiently large allowed \(a\), makes the sum of all initial relative errors at most \(1/16\). Every unprocessed initial row stays exactly equal to its reference below the common cutoff.

After this finite block, all remaining fronts lie above \(E_*\). The permanent calibration \(U+2\) ensures later corrections do not disturb any initial long cell. A separate ellipse of parameter two proves arbitrary-energy unit-cell completion, so no small-\(V/a\) restriction is carried into the infinite tail. Degree \(k_{\rm tail}=\lceil K_{\rm tail}(a+L)\rceil\) makes each relative error at most \(\delta_*(2+L)^{-4}\). At every \(L\ge R_*\kappa a\), the reserve gives a Kane margin bounded below by a constant times

\[
\frac{e^{D_*\sqrt{aL}}}
{a^{3/2}(L+1)(a+L)^4},
\]

which diverges uniformly as \(a\to\infty\) at fixed \(\kappa>0\). Hence the tail quadrature counts and half-cell masses are also verified without doubling. There are \(O(L+1)\) fronts in each unit energy interval, so tail budgets sum to at most \(1/16\). Compact stabilization, integer endpoint collisions, unchanged original atoms and summability of complete outputs in every thermal variation norm give the complete torus axioms and gap at least \(a+b\).

This proves the stated theorem at every sufficiently small fixed admitted ratio, uniformly on compact subintervals of that ratio range. It leaves only the actual finite sign condition and initial definition \(H_b\ne0\) as unverified application premises. The older local-mass inequalities are no longer required for this procedure. Conjecture C remains unresolved.

### Second-batch review

The lead read the complete temporary and durable T1–T34 and B1–B23. Separate investigators reconstructed the full small-cutoff source estimate, all-\(V\) mass bound, square-root ellipse, ordinary anchor completion and Kane schedule. A fresh combined reviewer independently accepted the complete durable proofs and their opening and handoff statements. Review explicitly retained the low-output exponential, signed remote density, original rank and threshold normalizations, initial admitted-cutoff condition, arbitrary-energy tail estimate and permanent calibration above the initial long cells. Both authors released their owned files before integration. The new possibility of replacing a signed initial continuum is being tested separately and is not a premise or conclusion of this batch.

The full unit check passed 11 fixed input hashes, 99 Markdown files, 980 relative links, eight Python syntax checks and fourteen JSON parses; all thirty-five added heading links and whitespace passed. The cutoff note passed 247 unique equation tags and 362 display pairs, and the integer note passed 119 unique tags and 143 display pairs. Their scoped reviews also checked heading structure, local equation references, display spacing and preservation of prior proofs. Only the six stated unit documentation paths are included in this batch; fixed input, instructions, code, numerical data and concurrent temporary work are preserved.

A final independent six-path synthesis review accepted every shared statement and its distinction between this conditional integer theorem and the separate signed-reference investigation. No correction was required.

### Unconditional signed reference and a fixed-margin spectrum

After committing the conditional theorem as cc7e955, the lead tested whether its actual positivity premise was necessary. The continuous threshold anchor permits a different signed reference with a controlled negative part. Positive finite moments then allow its entire initial signed interval to be replaced directly. This closes the construction without proving the sign of the earlier actual limiting family.

Let \(\mu_{C,L}\) be the complete ordinary positive-energy low measure of the positive censored-pair baseline, including the low theta atoms and excluding its separate scalar threshold \(D_a=4d(K)\). At every \(2\le b<a/100\), define

\[
\nu=-\mu_{C,L},\qquad
\sigma_0=P_{b,\mathcal M}^{-1}\nu,\qquad
t=-D_a-\mathfrak a(\sigma_0),\qquad
\sigma=\sigma_0+t\theta_b.
\]

The ordinary complete low output of \(\sigma\), after adding the reduced modular constant \(12m_g(\sigma)/\sqrt2\), is exactly \(\nu\). Its threshold row is \(-D_a\). Thus \(C_a+\mathcal P_\sigma+12m_g(\sigma)/\sqrt2\) has neither low spectrum nor scalar threshold. The finite-measure inverse preserves the singular input, so it cancels precisely the original low theta atoms. The anchor is absolutely continuous; every surviving atom retains its original positive integer multiplicity. The censored pair stays above \(b\), and the unit vacuum is unchanged.

The full source upper bound and exponential inverse/anchor bounds give

\[
\|\sigma\|_c+|t|
\le Ca b^{5/2}e^{4\pi\sqrt{ab}+Cb}.
\]

On the exterior the complete continuum is

\[
q^{\rm sgn}_{j}(e)=q_{C_a,j}(e)+(R\sigma)_j(e)
+t\mathbf1_{j=0}\mathbf1_{[2b,3b]}(e)\frac{\zeta_b(e,0)}{I_b}.
\]

The signed direct remote density is included in the full error bound \(|q^{\rm sgn}-q_{C_a}|\le\sqrt e\,V_{a,b}\), with \(V_{a,b}\le Cab^4e^{4\pi\sqrt{ab}+Cb}\). Hence one absolute \(R_0>3\) gives \(q^{\rm sgn}\ge q_{C_a}/2\) above \(R_0b\), uniformly for every \(2\le b<a/100\). No \(H_b\) or previous sign premise occurs. The negative part has ordinary total variation at most \(CR_0^2b^2V_{a,b}\), since the baseline is positive. Its support lies in \(b<e<R_0b\).

The reference also has the strong finite-interval bound

\[
M_{\rm abs}(V)
\le CV^2\left[a e^{4\pi\sqrt{aV}}+V_{a,b}\right],
\qquad V\ge b.
\]

For fixed \(a,b\), this is subexponential in \(V\) and proves all-temperature convergence. Its weaker logarithmic form \(A\sqrt{aV}+BV+C\log a\) supplies the charge-uniform completion budget. These two roles are kept separate; the weaker form alone would not prove convergence at every positive temperature.

The new signed-cell theorem takes \(U=R_{\rm init}b\), with \(R_{\rm init}\ge8R_0\) fixed before choosing \(\kappa=b/a\). For every \(|J|\le R_0b\), let \(\mathcal L(p)\) be the moment functional of the signed continuum on a cell ending in \([U,U+1]\), in \(x=\sqrt{E-|J|}\). If \(S\) is the supremum of a nonnegative degree-\(k\) polynomial on the upper half of that interval, the full positive and negative contributions give

\[
\mathcal L(p)\ge S\left[
ca^{-3/2}k^{-3}e^{(D/2)\sqrt{aU}}
-CN_-6^k\right],
\qquad
\operatorname{Var}(p)\le Ck6^kS.
\]

Choose \(k=\lfloor[D/(4\log6)]\sqrt{aU}\rfloor\). The bound \(\log(2+N_-)\le C_2\sqrt{ab}+O(\log a)\) permits \(R_{\rm init}\) so large that \(C_2/\sqrt{R_{\rm init}}\le D/8\). The positive term then dominates the entire negative contribution exponentially at each fixed \(\kappa>0\). Consequently \(\mathcal L(p)>0\) for every nonzero nonnegative polynomial, including constants, and \(\mathcal L(p)\ge\beta_a\operatorname{Var}(p)\), with \(\beta_a\to\infty\).

The normalized finite moment vector lies in the compact convex hull of the interval's evaluation curve. Otherwise its nearest convex-hull point supplies a nonnegative polynomial whose functional value is strictly negative. A positive finite representing measure therefore exists. Applying Kane to that auxiliary probability measure gives exactly \(M=\mathcal L(1)\) unit nodes whenever \(M\) is an integer and \(\beta_a>1/2\). The positive terminal interval permits the necessary endpoint adjustment. The auxiliary representation's fractional weights never enter the spectrum.

For signed input, the difference between this node rule and the cell measure has variation \(M+|\mu|(\text{cell})\le2|\mu|(\text{cell})\), not generally \(2M\). The absolute-mass estimate controls this corrected quantity. The square-root ellipse gain then dominates the full initial completion cost when \(\kappa\) is sufficiently small and fixed. All constants and \(R_{\rm init}\) are fixed first, and the charge threshold is chosen last.

Use one common correction cutoff \(B=2U+4\). Each complete output replaces exactly its own initial signed cell below \(B\) and vanishes in all other initial rows there. After this finite phase every possible negative continuum point has been removed, and every remaining front lies in the positive tail. The already proved arbitrary-energy unit-cell completion, prescribed integer quadrature and summable budgets now apply with permanent calibration \(U+2\). They preserve all prior atoms and the initial long-cell interiors.

The tail differences sum in every thermal variation norm because their direct cells have disjoint interiors and bounded width, and their full exterior errors have summable relative budgets. Compact stabilization gives a discrete, locally finite positive integer limit. Normal convergence preserves full modularity. Every new node is uncensored and has \(h,\bar h\ge a/2>0\). The retained censored pair is a separate finite positive integer summand with strictly positive chiral weights; it also ensures a nonempty nonvacuum spectrum, so the gap is attained.

The [full discrete proof](discrete-counterexample.md) therefore constructs \(Z_K\in\mathcal T_{1200K/31+1}\) for all sufficiently large integers \(K\), with one fixed \(\kappa>0\) and

\[
\Delta_1(Z_K)\ge(1+\kappa)\frac{100K}{31}.
\]

Taking \(\varepsilon=\kappa/24\) gives the required strict fixed margin once \(a>(2+\kappa)/(12\kappa)\). The [canonical result](../output/counterexample.md) states the resulting disproof of Conjecture C. No numerical value for \(\kappa\), finite-charge spectral list or CFT realization is asserted.

### Complete construction review

The lead read the full signed-reference and signed-quadrature derivations, the authoritative torus definition and the complete positive-baseline proof. Separate source and foundation reviews accepted the exact low/threshold cancellation, all original atom bookkeeping, scalar accumulation at zero, canonical modular integration, fixed-disk propagation and exponential finite-measure inverse. A distinct signed-moment reviewer checked the full polynomial cone, including constants, the positive finite representation and prescribed count. An independent tail reviewer checked cutoff ordering, integer endpoint collisions, front exhaustion and all-temperature normal convergence.

Two fresh reviewers then independently accepted the complete joined construction and its fixed-margin consequence. Both directly inspected Kane's definition, ambient space and variation criterion: the auxiliary positive measure need not have a density or full support, and the path covers the whole interval. Review explicitly corrected the signed residual variation, separated the strong thermal bound from its weaker logarithmic form, retained the remote direct density, and checked that the finite censored pair is outside the uncensored front schedule. No substantive gap or remaining actual-sign premise was found.

A concurrent coalescing-packet derivation was also completed and independently reviewed. The lead's full read confirmed that it repeats the already retained [fixed-offset comparison](coalescent-comparison-route.md), with the stronger [degree extension](coalescent-degree-route.md) already available. Its released reconstruction was preserved in the temporary work area as independent confirmation, without adding a duplicate canonical note or mixing it into the exact-path commits.

The lead read the full durable construction. Its author-side independent reviewer accepted the entire integrated proof, and a fresh final reviewer accepted the stable proof and all six shared paths. Presentation fixes made the equation numbering sequential, defined the interval endpoints and short numerator notation, preserved the kernel symbol, and explicitly justified the attained minimum. The only shared-summary correction changed the old result's final README pointer from canonical to historical. No substantive mathematical correction or remaining application premise was found.

The full unit check passed 11 fixed input hashes, 101 Markdown files, 1,004 relative links, eight Python syntax checks and fourteen JSON parses; all fourteen added heading links and whitespace passed. The new proof passed 56 unique sequential equation tags, all local references, 61 display pairs, 359 inline pairs, display spacing and absence of temporary links. Its author released the sole owned proof path before the exact six-path batch. The batch preserves fixed input, instructions, code, numerical data and concurrent work.

This third batch completes the original exploration goal with an admissible unbounded-charge fixed-margin counterexample. The earlier partial results and failed attempts remain available with their original scope, while the current canonical result is the discrete construction.
