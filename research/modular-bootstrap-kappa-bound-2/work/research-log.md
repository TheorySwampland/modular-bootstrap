# Research log

## 2026-09-29: independent restart

The root agent read [ENTRY.md](../ENTRY.md) in full, together with the [problem](../input/problem.md), both input assessments, and the pinned spectral definition. The initial worktree was clean. This unit keeps the full target: an interval of fixed positive κ, exact first shifted energy κa, every sufficiently large real a, integer multiplicities, local finiteness, uncensored support, and full S/T invariance. Endpoint attainability is a separate question.

The inherited conditional lower endpoint is 0.142351 under P1–P4. The inherited universal upper endpoint is the HMR constant 0.411209376108679245…, retaining the published functional theorem and the old unit's transfer proof. The harmonic-envelope barrier near 0.142356 is not a universal upper bound. No inherited construction is being optimized in this restart.

Parallel ownership:

| Route | Owned path | Question |
| --- | --- | --- |
| Positive modular construction | `work/new-construction/` | Can theta, tensor, orbifold, or other automorphic operations supply a new family? |
| Universal obstruction | `work/universal-obstruction/` | Does full modularity with inclusive purity yield a stronger necessary bound? Audit strict versus nonstrict twist statements. |
| Convex and integer formulation | `work/convex-formulation/` | Which relaxed or homogeneous constructions preserve the actual integer spectrum class? |
| Direct finite-spectrum limit | `output/integer-compactness.md` | Can finite integer crossing approximants imply an exact infinite spectrum without a modular repair operator? |

Each route must distinguish a theorem, a conditional reduction, a failed method, and an unverified candidate. Subagents write only in their assigned path; the root integrates and commits explicitly selected files. Other research units are read-only. No agent reads AGENTS2.md or modifies AGENTS.md.

## First proof batch

The direct limit route is proved and independently reviewed. [Integer compactness](../output/integer-compactness.md) gives an exact finite-approximation criterion, closedness of the feasible parameter graph, finite-a maximal-gap attainment, and the rational-to-real-a transfer. [Finite grid](finite-grid.md) makes each approximation stage a bounded integer linear problem with certified coefficient margins. No stage has yet been solved in this exact hierarchy.

[Closed crossing duality](convex-formulation/duality.md) proves complete finite-evaluation separation for the positive-real-measure relaxation, while proving that the integer crossing image is genuinely nonconvex with precisely that relaxed closed convex hull. It also proves finite-variation modular rigidity: any nontrivial exact spectral change between positive-gap solutions requires infinite total addition and deletion.

The independent construction scan ruled out positive theta addition, simple central-charge reinterpretation, products, permutation orbifolds, and standalone positive Hecke covers under their explicitly stated assumptions. None is a universal κ obstruction.

[Fixed finite jets](universal-obstruction/finite-jet-barrier.md) are exactly feasible with all required integrality and gap data for any fixed κ<1 once a is large enough depending on derivative order. Two independent reviews passed. Root replayed the three 300-digit numerical illustrations at a=30 and a=30.125, N=2,3, κ=1/2; the saved records reproduced. These finite spectra fail full S invariance.

The [moment ceiling](direct-primal-route/moment-ceiling.md) then proved that this stronger isolated-S-vacuum matching approach cannot work at all orders at fixed a: a degree-O(a/√κ) polynomial explicitly detects the forbidden low-energy mass. This closes that prospective extension, rather than leaving it as an unspecified numerical-conditioning issue. Further constant optimization on this failed surrogate is not a main priority.

Two reviewed side results preserve what the surrogate taught us: [near-one ceiling](direct-primal-route/near-one-ceiling.md) and [diagonal feasible depth](direct-primal-route/diagonal-feasible-depth.md) locate its required moment depth at order a for fixed κ, with matching order \((1-\kappa)^2a\) near κ=1. They remain optional background; no further effort on that surrogate is currently assigned.

For the actual finite crossing hierarchy, [thermal escape](direct-primal-route/thermal-escape.md) proves that samples near height T force energy range at least aT²+O(T) and total multiplicity at least exp(4πaT+O(log T)), at fixed a,b. Thus a new construction must grow its energy range with the constraint set. Root and an independent reviewer checked both obstruction proofs.

The [literature audit](universal-obstruction/literature-audit.md) found no applicable stronger κ bound or strict twist-gap no-go. A new derivative estimate verifies the low-temperature family hypothesis of the existing Pal–Qiao large-c theorem for any actual fixed-κ target family, but that theorem still requires spins much larger than a³.

## Commit

Only named, finished files were staged; work in other research units was left untouched.

| Commit | Batch |
| --- | --- |
| `404ee5f` | Initial task and ownership record |
| `3c7ec8f` | Theta, product, orbifold, and cover obstruction |
| `1df8db7` | Closed crossing cone and infinite spectral surgery requirement |
| `3d9d941` | Fixed finite-jet integer construction, two reviews, executable illustration |
| `68fea67` | Twist literature audit and uniform thermal family estimate |
| `e99616b` | Compactness, independent review, finite grid equivalence |
| `46d4678` | Thermal escape and quantitative isolated-vacuum moment ceiling |
| `8530bf6` | Integrated result and continuation record |
| `d2f1c26` | Optional moment-depth side result; surrogate route closed |
| `650d94e` | Explicit finite integer crossing candidates and interval-certified unsampled failure |
| `6a28d94` | Certified finite progress and unresolved full crossing requirement |
| `3e7e3d8` | Positive-tail completion and energy-motion inverse obstruction |
| `917a09c` | Local crossing equivalence with one thermal cap and explicit interpolation budget |
| `a182fb4` | Adaptive integer crossing, exact thermal cap, and continuous local relative-error certificate |
| `310fb87` | Independently reconstructed universal upper bound κ₍*₎≤0.402044 |

## First numerical investigation

The actual κ interval and its asymptotic endpoint remain unresolved. All new structural theorems are independent of upstream P1–P4; none supplies a new actual infinite spectrum.

The direct test of selected **full off-axis crossing evaluations**, with a pinned gap atom and integer spin, succeeded at fixed a=30 and 30.125 and κ=1/5. The [numerical record](direct-primal-numerics/README.md) includes positive-real-weight discovery, 1250-digit refinement, actual integer rounding, exact CSV candidates, and 4096-bit Arb verification. Both candidates have 36 distinct signed-spin primary points. All 18 selected equations have absolute reduced residual below 10⁻¹⁸. At the unsampled point 1/2+6i/5, the same verifier proves residual larger than 10¹¹⁵ for both. This is strong finite-instance evidence accompanied by a certified failure of full modularity, not an existence claim for κ=1/5.

Root read all three scripts and independently replayed the strengthened certificate after the exact 18-point manifest and unsampled failure check were added. The separate reviewer confirmed the pair convention, rational inputs, gap scalar, all integer multiplicities, and certificate scope. All numerical outputs and proofs have been persisted; no process remains running for this batch.

The next step is to expand and control the **actual crossing** sample set at fixed a, particularly its unsampled off-axis failures, while keeping integer coefficients and absolute-error certificates. A bounded-grid LP failure alone would not exclude the full class. The proved finite-grid hierarchy supplies the exact mathematical standard; the current sparse search is not an implementation or solution of every stage of that hierarchy. Adaptive constraints, thermal tail bounds, and a uniform interpolation bound are concrete possibilities to investigate. Merely repeating the same fitted observations at higher precision no longer addresses the remaining obstacle.

A successful new existence route must control every stage at each fixed sufficiently large a with one threshold depending only on κ, allow the invariant part of the primary transform to vary, retain the unit atom at κa, and meet the forced high-energy range. Closedness permits dense-a constructions; it does not repair a sparse central-charge sequence or nonuniform stage thresholds.

## Local criterion and continuation audit

The [local crossing criterion](uniform-crossing-control/local-criterion.md) removes the need to approach the cusp in the finite-stage construction. One fixed positive thermal cap at s<1, a retained exact gap, and crossing errors tending to zero on a dense subset of a fixed open patch suffice. Compactness first gives a limit above s. Local crossing and real analyticity yield an imaginary-axis identity, and a self-contained positive Laplace continuation lemma then proves convergence at every positive temperature. Full modularity follows by real analyticity on the upper half-plane. The original unbounded-anchor proof remains valid; its stronger all-temperature control of the approximants is not necessary for this local criterion.

All mixed crossing derivatives at the self-dual point give an equivalent criterion under the same fixed cap. This identifies exactly what fixed-order feasibility leaves unresolved: a threshold in a and a thermal bound that are uniform over all derivative orders.

The [interpolation theorem](uniform-crossing-control/interpolation.md) gives a sufficient Chebyshev node count of order \((a+\log(1/\varepsilon))^2\) for absolute uniform error ε on the patch. Root read the full proof and replayed the [Arb budget](uniform-crossing-control/certificate.json): at a=30,b=6, a conservative degree 598 in each variable gives a conditional total bound below 10⁻¹⁸, using 358,801 node values. This is an a priori certificate, not a feasible spectrum. An independent review also checked the local criterion, positive Laplace lemma, mixed derivative corollary, interpolation proof, and arithmetic.

The [positive-tail audit](infinite-primal-mechanism/tail-completion.md) shows that the original two 18-point witnesses cannot be prefixes of an exact spectrum. Their residual at 5i is negative, and any repair must remove more than 99.99999% of their primary thermal weight at inverse temperature 1/5. The signed-repair inequality and [Arb certificate](infinite-primal-mechanism/tail-completion-certificate.json) passed independent review and root replay. This forces substantial revision of existing atoms in any continuation of those candidates.

The [compact tangent theorem](infinite-primal-mechanism/compact-tangent.md) proves that arbitrary-residual right inverses for bounded energy motion cannot stay bounded as independent observations increase. Uniform thermal caps at arbitrarily small temperatures give superpolynomial inverse growth even for changing integer candidates. A sequence satisfying only the new local criterion need not have these stronger caps; it receives only the corresponding fixed-power bound. The theorem leaves open residual-specific analytic correction and does not exclude exact spectra.

## Adaptive local calculation

The [adaptive batch](adaptive-crossing/README.md) first extended the wide sample set to 65 equations, then moved to the compact patch suggested by the local criterion. A high-precision invertible basis transformation overcame dropped numerical directions in ordinary linear programming. Every original equation was retained; no singular direction was discarded. Positive real weights were solved with Arb, rounded to actual integers, and reevaluated from exact rational samples and integer CSVs.

At a=30 and κ=1/5, the final candidate has 121 bulk rows plus the unit gap pin, representing 236 signed-spin support points. It fits 121 full S equations with certified absolute residual below 1.2×10⁻³² and directly satisfies the thermal cap P(1/2)<M₃₀,₆,₂(0). A separate 1,600-point rational grid has maximum vacuum-relative residual below 2.8×10⁻⁹, compared with 0.258 for the first 21-equation local fit. Its maximum absolute grid error remains about 4.2×10⁸³. The exact data, sample manifest, certificates, separate implementation review, and compressed reproducible history are retained in the owned directory.

No all-accuracy conclusion follows. The local unit pin contributes only about 10⁻⁹⁸ relative to the vacuum near i, far below the current unfitted errors. Bulk energies extend down to 23.25, still far above the prescribed pin at 6. The fitted equations resolve the pin, but the holdout accuracy does not meaningfully distinguish the chosen gap. Integer-rounding errors also worsen as the bulk reaches lower energies; fixed-grid nearest-integer rounding alone is not a proof of feasibility at arbitrarily small tolerance.

The [uniform local certificate](local-uniform-certificate/README.md) subsequently bounds the same relative residual below 0.000701 on the entire closed rectangle. Its 64 tiles use degree-32 tensor interpolation, the actual finite spectrum for complex bounds, and an Arb coefficient norm. The proof avoids assuming that the maximum-vacuum denominator is analytic: a constant positive vacuum lower bound is used on each tile. An independent 384-bit replay and root mathematical review passed; both script and CSV hashes are recorded. This proves one continuous local bound, while the absolute-error and all-accuracy requirements remain unresolved.

Root independently replayed the final 121-equation certificate and verified the compressed search history against all 125 saved file hashes without extraction. The final sample, cap, and holdout numbers reproduced.

Root also replayed the final 64-tile uniform verifier; every tile passed and the bound 0.000700943097649151781922… reproduced. Canonical CSV record endings and archived primary-source whitespace are preserved byte-for-byte through narrowly scoped Git attributes, keeping every certificate and provenance hash intact.

## Stronger universal bound

The [upper-bound audit](upper-bound-audit/REPORT.md) established κ₍*₎≤0.402044, improving the inherited 0.411209376108679245… necessary bound. It reconstructs the upstream claim Δ₁<0.116837c for all sufficiently large real c and a larger positive thermal spectrum class. The exact HMR functional pair and published positive-real-kernel inequality remain explicit analytic inputs; the new degree-growing contour and full sign argument are independently reconstructed.

Completed components include a uniform Barnes proof covering the five hypergeometric functions and their conditional tails; exact transported covariance and fixed-charge absolute swapping; a complete 122,562-rectangle primary contour cover; a complete 4,115-rectangle vacuum cover with separate coefficient and geometric checks; and a nine-cell exact rational Bernstein proof of the mixed real inequality. The pinned round-21 scalar, root, rounding, and cycle checker was actually replayed. The source manifest distinguishes downloaded upstream material from locally generated output.

The [integration review](upper-bound-audit/integration-review.md) passed the full all-dimension argument, rather than inferring it from component certificates. Angular damping supplies monotonicity of the entire relevant primary saddle branch. Fixed endpoint layers and a positive donor cycle cover the transitions; complementary exact real-integral channels cover the unbounded dimension range. All contours and widths are fixed before taking c large, so finitely many thresholds give one common threshold. Root independently read and checked the assembled proof, Barnes lemma, swapping argument, and published HMR positivity statements, and replayed the independent exact real certificate.

The κ transfer uses c=12a+1 and Δ₁=(1+κ)a. Every fixed κ>0.402044 is excluded at sufficiently large real a. Equality is not excluded because its requested dimension is 0.116837(c−1), below the excluded 0.116837c threshold. No numerical sufficient c threshold, larger existence interval, optimal κ value, or endpoint construction is claimed.

## Next investigation

The current necessary upper bound is 0.402044; the inherited lower statement remains 0.142351 under P1–P4. The main unresolved construction problem is all-accuracy integer feasibility at each fixed sufficiently large a with a threshold independent of accuracy. The local criterion permits one fixed patch and one thermal cap, and the latest candidate supplies a rigorous continuous bound at one relative tolerance. Further precision on the same finite fitted nodes does not resolve the remaining bulk residual or its negligible sensitivity to the gap pin.

A concrete next step is to develop residual-specific analytic correction or a controlled sequence of reoptimized spectra with continuous energy motion, preserving integer multiplicities, exact gap, and the fixed cap. The fixed energy grid and simple integer rounding need not persist in such a construction. Neither local sample success nor the new upper functional determines κ₍*₎, and the active research objective remains unresolved.

## Exact finite energy correction

The subsequent [nonlinear crossing batch](nonlinear-crossing/README.md), owned by the adaptive-crossing agent, removes integer rounding error from all 121 selected equations. Keeping the saved integer multiplicities and spins fixed, a contraction argument proves a unique exact real-energy root in the closed cube of radius 10⁻¹⁴¹ around the saved rational bulk energies. The unit gap atom remains fixed at 6. The exact-center inverse gives a Newton step below 1.916×10⁻¹⁴³ and contraction factor below 9.942×10⁻¹²⁴. Purity, the exact gap, T invariance, and the strict one-temperature cap all survive.

The entire cube retains a strictly positive unfitted residual of about 2.13×10⁸¹. Thus solving those finite equations exactly does not give a modular spectrum. The root is only locally unique; the proof does not establish another constraint or a convergent hierarchy. Splitting a multiplicity gives an explicitly derived second-order direction after retaining the old equations, but no sign or extra-equation feasibility claim is made.

Independent reviewers checked the analytic proof and rebuilt the unscaled equations at 4,096 bits. Root read the implementation and proof, requested explicit purity and source-hash checks, and replayed the final 8,192-bit verifier with output intercepted in memory. Every deterministic certificate field matched, and the immutable adaptive input remained unchanged. Commit: `75211c8`.

## Necessary local accuracy cost

The [local growth batch](local-primal-growth/rate.md), owned by the local-primal-growth agent, proves two necessary rates for any finite positive candidate as its uniform absolute crossing error on one fixed thermal interval tends to zero: maximum energy L=Ω(log(1/ε)) and logarithmic total multiplicity log N=Ω(√log(1/ε)). Neither estimate needs a thermal cap. The first proof propagates the local analytic bound to a sign-definite negative-real evaluation of the finite exponential sum; the second propagates it to a positive real point beyond which the fixed vacuum dominates finite total mass. Neither step imposes negative-temperature physical crossing or assumes the finite candidate is modular elsewhere.

The orders are sharp conditional on exact existence: truncations of a true spectrum preserve the cap and pin and have exponentially small omitted tails, while thermal modularity gives the necessary Cardy upper count. This is a conditional complexity comparison, not a construction. With a cap fixed separately, the local thermal equation also requires some remaining bulk below a bounded energy. At a=30, b=6, with P(4/5)≤M₃₀,₆,₅/₄(0), the saved Arb example proves that absolute error at most one requires bulk below 42.378.

Independent review and root review checked the explicit half-strip harmonic measure, the disk continuation map, the cap-free strengthening, and the conditional upper orders. Root replayed the 512-bit numerical certificate; its bytes reproduced exactly. Commit: `972409f`.

## Central-charge constraint

The [central-charge batch](central-charge-rigidity/REPORT.md), owned by the central-charge-rigidity agent, proves that every target spectrum has infinite holomorphic separation rank. Independent complexification, modular stability of the section span, and the right vacuum projection reduce a putative finite rank to a finite modular orbit of the Virasoro vacuum. That orbit is infinite by distinct rational-cusp divergences. No multiplicity integrality is needed for this obstruction. It rules out the finite-character premise, not real or irrational central charges.

The same note proves log Nₐ(E)∼4π√(aE) and Eₙ(a)∼(log n)²/(16π²a), with levels counted by multiplicity, using a self-contained tilted-measure argument. Hence Eₙ(a′)/Eₙ(a)→a/a′: changing charge needs a proportional high-energy redistribution. The all-real-a quantifier permits this and does not assume a continuous choice of spectra. The primary-source audit establishes neither an applicable central-charge countability theorem nor an exact continuous-charge target family. The finite-character, conformal-manifold, and approximate-spectrum shortcuts remain inapplicable.

Both proofs passed independent and root mathematical review. The primary-source audit records its explicit scope and links. Commit: `9de26e5`.

## Analytic integerization

The [analytic integerization batch](analytic-integerization/README.md), owned by the uniform-crossing-control agent, supplies an explicit spectral-band linear response. At E=E₀+m+n, J=J₀+m−n, a weighted-summable real coefficient array is realized by bounded real energy motion with positive integer multiplicities. The thermal movement cost is exact, and the ceiling overhead is a convergent geometric sum. This construction permits uncontrolled hotter mass as allowed by the one-cap criterion, and accounts explicitly for the reservoir's own crossing contribution rather than adding it for free.

The raw primary-transform lift of a finite nonzero weight-rounding error has a logarithmic singularity at a cold boundary, so it fails this response's coefficient condition. Correcting only crossing permits an S-invariant addition to the lift; constructing it with the required norm is the concrete missing linear premise. General real energy shifts introduce fractional powers, so the coefficient class is not automatically preserved by nonlinear iteration. The batch proves a linear response and a scoped limitation, not a Newton existence theorem.

Companion results show that unit-mass barycenter rounding preserves thermal caps and has an explicit quadratic analytic error, whereas fixed-cap integer spectra cannot converge in primary transform to a fixed noninteger seed on an open patch. This fixed-target obstruction does not extend to crossing-only approximation. A separate analytic argument excludes bounded correction of an unrestricted analytic residual ball under a common extension bound, even when correctness is requested on a smaller domain. Its bad targets eventually leave the capped physical residual family, leaving residual-specific correction open.

The gap-signal calculation proves a restricted tail test: at a=30, b=6, with the s=1/2 cap, changing only bulk energies at or above 134 cannot compensate for the first thermal jet of one gap atom. Changes in the lower bulk are allowed by the target and can evade this restriction. All proofs passed independent review; root read the completed notes and replayed the 512-bit gap certificate, reproducing its bytes. Commit: `f4edbee`.

## Current continuation

The four new proof batches preserve the interval statements κ₍*₎≥0.142351 under P1–P4 and κ₍*₎≤0.402044. They provide an exact finite selected-equation root, necessary approximation rates, charge-dependent tail constraints, and an explicit limited linear correction. None supplies an admissible infinite spectrum at a new κ, an all-accuracy integer hierarchy, the optimum, or endpoint attainability.

The remaining direct construction needs fixed-a spectra at every local accuracy under one cap, with one sufficiently large real-a threshold independent of accuracy. Its support must expand while retaining bounded-energy bulk. The earlier two 18-point candidates require revisions to existing atoms, but arbitrary successful hierarchies need not: nested truncations of an exact spectrum provide the conditional counterexample. Any charge interpolation must accommodate the proportional tail rearrangement proved above. The analytic band route additionally needs a crossing-only invariant lift with a summable coefficient budget and a class stable under the resulting nonlinear motion. The updated [result](../output/RESULT.md) records these findings and their exact scope.

An independent final integration review checked these distinctions against the local criterion and the exact finite-root claim. The 42.378 example names its specific cap; the rational candidate's old uniform certificate is not silently transferred to the nearby exact root. Root checked all 122 local links in the 15 new or updated Markdown files, all three new verifier hashes, and the scoped Git whitespace checks. The four proof commits above and the separate result/log integration form the natural batch sequence; no other research unit was modified.

## Chiral support constraint

The [chiral-spectrum batch](chiral-spectrum/REPORT.md), owned by the central-charge-rigidity agent, derives the positive chiral lightcone density directly from independent-temperature modular crossing and a positive Laplace limit. In every bounded chiral interval of positive length, the cumulative opposite-weight count has logarithm asymptotic to 2π√(2aY). Every high-energy tail therefore remains dense in either shifted chiral weight and in shifted energy modulo one. Finite unions of unit-spaced chiral cosets cannot be the final support. For a seed with a largest missing phase interval of length g, uniformly bounded fixed-spin energy motion of size w can fill it only if w≥g. General irrational projected lattices are not excluded by this statement.

The [source mapping](chiral-spectrum/literature-note.md) attributes the thermal density to Pal–Qiao–van Rees, whose fixed-spin theorem is stronger, and checks its assumptions and normalization against this target class. The result is not presented as a new lightcone universality theorem or central-charge restriction. Independent and root review checked the vacuum projection, positive inverse density, interval limit, counting consequence, and phase-motion bound. Commit: `4ba3b0d`.

## Angular filter audit

The [angular batch](angular-obstruction/README.md), owned by the upper-bound-audit agent, derives the exact odd-spin rational-cusp identity. Its unfiltered vacuum kernel is positive at a≥1. The positive odd-spin filter J²−1 kills the original vacuum terms and produces a controlled negative transformed vacuum on an exponentially separated temperature path. However, the full moved-left primary kernel is negative along an allowed high odd-spin tail. Every nonzero polynomial nonnegative on odd spins has the same failure at those temperatures. Finite positive mixtures with all temperature products above π² also retain a negative tail. Signed combinations, different temperature regimes, and other kernels remain open.

Separate integer pure spectra show why a cap and broad Cardy counts cannot close the missing narrow-window estimate. Moving high-spin packets across an exponentially small twist window changes its count by more than the tested negative-vacuum scale while all fixed-temperature differences vanish. The models can share an exact gap and first self-dual derivative budget. A moving-temperature variant changes the positive filtered sum from a divergent lower bound to zero along the same asymptotic path. These countermodels are not modular; the conclusion only concerns the insufficiency of the listed necessary conditions.

Independent and root review checked the cusp phases, complete transformed derivative kernel, tail signs, packet sums, and exact first-jet tuning. Root replayed the symbolic derivative and asymptotic verifier successfully. The downloaded primary source and its digest remain unchanged under a narrowly scoped whitespace attribute. Commit: `22aeb31`.

## Signed homogeneous direction

The [circle batch](homogeneous-direction/README.md), owned by the infinite-primal-mechanism agent, classifies thermally absolutely summable signed radius mixtures. A finite prime sieve with only a first radius moment proves that cancellation does not improve the bottom energy 1/(2R*²). Nonzero homogeneous directions have gap strictly below 1/2. Absolute thermal total-variation summability of pair differences also implies the first radius moment, so close radius pairs do not evade the assumption. An integer locally finite spectrum with positive gap forces finitely many radii and half-integer coefficients. Conditional or distributional radius sums remain outside this classification.

The [application](homogeneous-direction/application.md) gives exact integer radius replacement when a positive seed contains the component to be removed, and exact integerization of a continuous radius average when the remaining spectrum is already positive and integer. Those seed premises are unconstructed; the resulting gap is at most 1/2 and gives no fixed positive proportional gap as a grows. The same note proves that an ordinary signed-measure invariant lift cannot cancel the isolated energy-derivative distributions in the specified linearized band correction. It leaves distributional lifts and nonlinear endpoint changes open. The [finite Hecke and orbifold audit](homogeneous-direction/hecke-orbifold-review.md) checks that the specified circle operations stay within the classified span. All proofs passed independent and root review. Commit: `550e526`.

## Finite prefix reduction

The [transport batch](transport-lift/README.md), owned by the uniform-crossing-control agent, supplies a complete thermal transport space using ordered unit-atom coordinates q=exp(−2πsE). The intrinsic distance is exactly the weighted integral of the absolute cumulative counting discrepancy. On a suitable analytic patch, full crossing has a uniform C¹,α estimate independent of the number of atoms. A finite correction theorem uses the actual predicted displacement and a nonlinear stability inequality; summable preparation and correction costs give an exact integer target. None of the current candidates has been shown to satisfy those conditions at every stage.

The [prefix theorem](transport-lift/prefix-reduction.md) proves that integrality need only be imposed below a growing cutoff. In each spin sector, rounding the positive real tail's cumulative count downward preserves every convergent thermal cap and changes full crossing by O((H+1)exp(−2πσH)) on the fixed patch. Its bound is independent of the tail mass and density. Exact target existence is equivalent to feasibility of every fixed-a stage with one cap and increasingly many local samples, although the integer prefixes need not be nested and a feasible prefix need not extend.

Root proposed the finite compression refinement, and the agent supplied and independently reviewed its proof. Weighting the tail by the cap produces a probability measure in a 2n-dimensional sample space. Its barycenter belongs to the actual convex hull, not just its closure; finite-dimensional reduction gives at most 2n+1 tail points reproducing n complex samples and the thermal cap exactly. Cumulative rounding uses no new support sites. A logarithmic cutoff makes the protected integer prefix count o(n). A separate, explicitly budgeted cap truncation gives maximum energy O(log n) and a finite total-multiplicity bound. Thus an equivalent integer hierarchy has sampled tolerance 1/n and at most 2n+1+o(n) support points. This does not turn arbitrary sample accuracy into uniform-patch accuracy or supply any all-stage feasible family.

Independent and root review checked the boundary cases, barycenter proof, cap preservation, error budgets, transport completeness, and nonlinear estimate. The flux quotient also records exactly how a homogeneous correction must make the endpoint cumulative count an integer staircase. Moving a sufficiently high tail from E to E² restores all-temperature convergence at arbitrarily small thermal transport cost, but perturbs crossing. Commit: `39d15a9`.

## Certified integer split

The [split batch](split-continuation/README.md), owned by the adaptive-crossing agent, certifies a genuine finite integer split of the exact 121-equation root. A parity pair initially at (E,J)=(45,±1) is divided into equal integer parts with energy separation 1/5. The common energies adjust to retain all 121 exact equations, the unit gap pin, purity, and the strict cap. The endpoint has 238 signed-spin support points. Its additional vacuum-relative residual decreases by about 0.02587% to 2.796191214922064×10⁻⁹, but stays positive. The certificate proves the endpoint, not a connecting branch.

A separate affine combination of the old equations and the extra residual annihilates every original first energy derivative. Degree-48 Taylor bounds with explicit exponential remainders prove that arbitrary positive mass-preserving same-spin redistribution within energy distance 1/5 of each original rational bulk energy leaves this functional strictly above 1.0820955659565×10⁻¹⁰. Therefore no spectrum in that transport box solves all 122 equations. The proof permits arbitrarily many splits and independent motion of the two spin signs; it does not exclude larger motion, net added mass, or transfers between original groups. The certified split lies inside this box, consistently with its positive extra residual.

The exact thermal anchor at 2i also excludes a nonzero positive append-only completion of both the old exact root and this endpoint. This extends the earlier candidate-specific revision requirement beyond the original two 18-point examples. It still does not exclude nested truncations of an unknown exact spectrum, which have a positive residual at that anchor before the missing tail is restored.

Independent review reconstructed the curvature, endpoint, and obstruction with separate complex interval arithmetic. Root read the proofs and implementation and replayed all three final verifiers; curvature.json, endpoint.json, split-center.csv, and obstruction.json reproduced byte for byte. The immutable source CSV and sample hashes were retained. The output CSV's CRLF record endings are preserved by a scoped Git attribute. Commit: `9b15c22`.

## Integrated continuation

These five batches leave κ₍*₎≥0.142351 under P1–P4 and κ₍*₎≤0.402044 unchanged. The new preferred finite formulation is an integer low-energy prefix with a convex positive real tail, followed by exact finite compression and controlled rounding. Its unresolved premise is feasibility at every stage for each fixed sufficiently large real a, with one threshold independent of stage. The alternative nonlinear route still needs summable residual-specific corrections. The new candidate obstruction concerns a definite local mass-transport box, while the circle and angular obstructions concern explicitly restricted mechanism classes.

The updated [result](../output/RESULT.md) records these distinctions, attributes the known chiral density, and retains the all-real-a, exact-gap, positivity, integrality, and full angular crossing requirements. No new infinite target spectrum, larger existence interval, optimal value, or endpoint attainment has been proved. The research goal remains active.

The compactness-review agent independently approved the final integrated result without corrections. Root checked all 201 local links in the 23 new or integrated Markdown documents and 17 recorded verifier, input, and source hashes; all passed. Scoped Git whitespace checks also passed. The five proof commits above and the separate result/log integration form this continuation's natural batch sequence; no other research unit was modified.

## Exact tail criterion

The [fixed-prefix batch](prefix-duality/criterion.md), owned by the convex-formulation agent, identifies the strict positive-tail moment body, its closure, and its exact support-function dual under a strict thermal-height margin. Mass at the finite cutoff can cause nonattainment; the zero feature at infinity represents unused cap and causes no such obstruction. A finite facial reduction must restrict actual generators before taking the next closure. The thermal anchor at the cap temperature instead has a nonzero limiting feature and requires separate treatment.

A displayed positive reserve gives a quantitative extension criterion: a full-row-rank augmented crossing-and-cap matrix absorbs the actual prefix perturbation whenever its right-inverse displacement fits inside the positive margins. The note supplies global energy-and-spin envelopes for checking tail functionals and explicit rounding and energy-motion budgets. All-stage reserve margins are unproved. Independent and root mathematical review passed. Commit: `e956fff`.

## Integer exclusion certificate

The [disjunctive batch](integer-dual/REPORT.md), owned by root and reviewed by the compactness-review agent, proves that nonexistence of a capped integer target has a finite certificate consisting of a menu of tail functionals. For a finite cutoff and sample list, each integer-prefix parameter space is compact, and only finitely many particle counts and spin assignments are possible. Tail separation and a finite cover therefore give a uniform strictly negative menu covering every admissible prefix. The full target requires its universal cap and all allowed gap spins; excluding one prefix or a finite energy grid is insufficient.

An auxiliary fractional source, 1.5 times a scalar atom at energy one, is feasible over positive real measures but admits no integer low prefix and positive real higher tail matching the two stated thermal moments within the specified tolerance. It demonstrates an integrality-sensitive certificate using actual kernels, without using the target vacuum. Root and independent review replayed the 256-bit Arb certificate byte for byte. The review also removed an unjustified capped-convex-hull aside. Commit: `bdb9e89`.

## Cuspidal and finite-theta restriction

The [cuspidal batch](cuspidal-discreteness/REPORT.md), owned by the central-charge-rigidity agent, proves that a scalar-free atomic homogeneous direction vanishes under an explicit weighted summability condition on its Maass coefficients. Inverse Laplace transformation gives a locally integrable, atomless density in each spin sector, including the threshold. A quantitative Fourier-coefficient estimate supplies a sufficient exponential spectral norm. Ordinary smoothness supplies only polynomial decay and does not establish that premise. The [source audit](cuspidal-discreteness/source.md) records the related published open problem; the unrestricted infinite cuspidal possibility remains open.

The companion [finite unary-theta theorem](cuspidal-discreteness/theta-note.md) classifies all full modular invariants in the stated finite rational bilinear theta span as finite circle combinations. Finite-group averaging handles relations among theta functions, and the discriminant-form invariant theorem reduces the relevant rank-two modules to self-dual isotropic lifts. This supplies no classification of arbitrary infinite or noncongruence constructions. Both proofs passed independent and root review, with the primary theorem and its exceptional-generator table checked. Commit: `51f8eab`.

## Finite Fourier restriction

The [modular-measure batch](modular-measure/finite-weil-obstruction.md), owned by the direct-primal-route agent, shows that imposing full S and T on the stated finite periodic Fourier constructions again gives finite circle combinations, including correlated signed coefficients and arbitrary real Lorentz boosts in the specified lattice class. Thus their homogeneous gap cannot scale proportionally with a. A separate [single-tensor theorem](modular-measure/tensor-rigidity.md) forces the even Gaussian transform with full T-invariant modulus to a constant multiple of eta. Its signed homogeneous tensor has shifted gap 1/12 and is not a target partition function. Independent and root review passed, including the distinction between the theta factor, reduced invariant, and partition function. Commit: `0f63fad`.

## Finite angular repair restriction

The [angular repair batch](angular-dual/README.md), owned by the upper-bound-audit agent, excludes finite positive parity-filter mixtures at arbitrary temperature pairs when their nonnegative odd-spin polynomials have a common odd null spin. Fixed-spin radial tails close the cold and mixed-temperature cases missed by the previous high-spin analysis. Opposite-sign combinations of two distinct temperature pairs also fail global primary positivity. A separate residue argument excludes the stated arbitrary signed paired second-/third-cusp polynomial mixtures in the hot region.

Exact raw reciprocal pairing reduces to ordinary thermal S crossing with positive vacuum contribution. Matched covariant nonconstant filters develop negative Hermite sectors, and the specified local covariant quadratic class has best asymptotic slope four. These statements concern restricted functional families, not new exclusions of target spectra. Independent and root mathematical review passed; root replayed the cold, cusp, and filtered verifiers and reproduced all three JSON files byte for byte. Commit: `ffb1bbb`.

## Quantitative prefix extension

The [prefix-extension batch](prefix-extension/README.md), owned by the uniform-crossing-control agent, builds an explicit cap-preserving correction frame from physical radial exponentials, integer-spin Fourier samples, and a positive density reserve. A Vandermonde bound controls its conditioning, and a quantitative shell-error inequality guarantees a finite integerization step. The saved 11-by-15 frame certifies correction norm below half the reserved density; root reproduced the 1024-bit Arb certificate byte for byte. The reserve premise is conditional and is not itself a vacuum-feasible construction.

The [rounding obstruction](prefix-extension/obstruction.md) uses the actual vacuum right-hand sides at two temperatures. For every fixed 0<κ<6 and sufficiently large real a, a positive real source retains the exact unit gap pin and a strictly slack canonical cap, yet downward rounding creates a prefix with no positive higher-tail completion of those two observations. This is a finite-observation counterexample, not an existence interval or modular counterexample. Independent rank does not guarantee a useful correction margin: the same note bounds the physical tail body's inradius exponentially in both cutoff and number of observations.

The [schedule analysis](prefix-extension/schedule.md) compares new-sample residual budgets with the frame cost. An explicit physical moment-null family agrees on n old observations and the cap, while lifting its new-observation difference above H costs at least a constant times exp(πH/6−Cn). Uniformly capped lifts of this family cannot have H/n tending to infinity. Its positive sources have real weights, their common old observations need not equal the vacuum target, and their difference is not claimed to result from a prescribed rounding rule. This excludes a uniform lifting shortcut while leaving carefully correlated all-stage constructions open. All proofs passed independent and root review. Commit: `1313d7e`.

## Certified nontrivial prefix

The [numerical prefix batch](prefix-numerics/README.md), owned by the adaptive-crossing agent, constructs a=30, b=6 data with nine integer parity rows through energy 24, representing 16 signed-spin support points including the unit pin. A positive real tail strictly above 24 solves all 146 selected full crossing equations exactly. This new prefix comes from flooring a feasible real witness; it is not the old 121-equation candidate's prefix. The saved failed finite-grid searches give no continuum exclusion.

The exact real weights are defined by nonsingular analytic linear systems. A positive 146-column reserve plus unused cap has verified rank 147 and a simultaneous perturbation radius of at least 6.84×10⁻⁵⁹ in the documented normalized coordinates. The rounding error is smaller than the interval-certified radius by a factor below 2.546×10⁻⁸⁶, and the direct cap slack exceeds 5.8673×10¹³⁹. The tail remains real rather than integer. At a separate rational holdout, the residual is strictly above 4.1357×10⁸¹, so full modularity still fails.

Independent 2304-bit review rebuilt the complex kernels and vacuum and expanded the two spin signs separately. Root's 2048-bit replay reproduced every mathematical JSON field and both output CSVs exactly; only the nondeterministic elapsed-time field was excluded from comparison. The retained independent verifier was also read. Certificate-bound CSV bytes are preserved by a local whitespace attribute. Commit: `1511789`.

## Prefix continuation

These seven batches leave κ₍*₎≥0.142351 conditional on P1–P4 and κ₍*₎≤0.402044 unchanged. A nontrivial integer prefix now has a certified finite real-tail completion and a quantitative correction reserve. The unresolved task is to control new observations and retain feasible prefixes and positive reserves at every accuracy for each fixed sufficiently large real a, with one threshold independent of stage. The finite dual menu supplies a complementary exclusion formulation but has not excluded the target interval. No optimal κ, endpoint attainment, or new infinite target has been proved; the research goal remains active.

The [integration review](integer-dual/integration-review.md) approved the seven batches with two angular-family scope clarifications, now incorporated into the [result](../output/RESULT.md). This continuation consists of the seven proof commits above and a separate result/log integration; no other research unit was modified.

The final read-only audit checked 179 local link occurrences across 31 Markdown files, including two heading fragments, and all 27 recorded SHA-256 declarations covering 16 distinct files. Every check passed. External links were counted but not fetched during this final artifact audit; the primary-source checks belong to the proof reviews above. Root additionally checked the appended log links, JSON readability, and scoped Git whitespace before integration.

## Separated thermal observation

The [thermal feasibility batch](vacuum-integer-dual/thermal-resolution.md), owned by the convex-formulation agent, constructs finite positive integer candidates for any fixed finite list of temperatures greater than one, with the actual vacuum, exact unit gap, and a prescribed hotter canonical cap. A diagonally dominant Gaussian matrix gives positive real weights; rounding followed by an energy inverse-function argument restores every equation exactly. The proof holds for every sufficiently large real a, despite discontinuous rounding choices.

The growing version permits O(√a) observations separated by C/√a, with the nearest point equally separated from the self-dual temperature, uniformly over those lists. It includes exact gaps κa for 0<κ≤1. It does not cover arbitrary denser lists or every stage at fixed a. Independent and root review passed. Commit: `f76d309`.

## Arbitrary fixed angular observation

The [fixed angular batch](finite-sample-asymptotic/REPORT.md), owned by root, proves exact positive-integer feasibility for any fixed finite collection of complex crossing values, any thermal anchor T>1, and any fixed 0<κ≤1, at all sufficiently large real a. Modular-orbit reduction controls the source exponents. Positive finite cosine quadrature gives full-rank angular weights, and exponentially small energy corrections absorb integer rounding. The support count and spin range are independent of a; every candidate has purity, exact unit gap, a strict canonical cap, and all-temperature convergence.

The compactness-review and convex-formulation agents independently read and approved the full proof. Its threshold may depend on the whole observation list. It supplies neither a common threshold for an infinite hierarchy nor an impossibility theorem for such a threshold throughout the target interval. Finite support prevents full modularity. Commit: `93fe009`.

## Compatible numerical continuation

The [continuation batch](prefix-continuation/README.md), owned by the adaptive-crossing agent, adds the old unfitted point 95/768+679i/768 while preserving every integer atom through energy 24. A new positive reserve permits flooring three additional parity rows and extends the prefix through 25. The final 12 rows represent 22 signed-spin points; a positive real tail above 25 solves 147 full crossing equations exactly. Its augmented reserve has rank 148 and normalized radius above 5.25×10⁻⁵⁸. The relative rounding correction is below 4.677×10⁻¹⁰⁷, and the strict cap slack exceeds 5.8673×10¹³⁹.

The additional unfitted point 31/256+359i/384 has residual above 9.6349×10⁷³, so this is a compatible pair of finite stages. Independent complex arithmetic at 2304 bits passed. Root read the proofs and three implementations and replayed both 2048-bit constructions: every mathematical JSON field and all three generated CSV files matched, excluding only nondeterministic elapsed time. Certificate-bound CSV bytes remain unchanged. Commit: `2fae086`.

## Imaginary vacuum and signed support

The [infinite modular-measure batch](infinite-modular-measure/README.md), owned by the direct-primal-route agent, establishes entire continuation of the Radchenko–Viazovska interpolation coefficients to imaginary vacuum nodes and subexponential coefficient bounds giving all-temperature convergence. The resulting tensor trial leaves an explicit S defect. A stronger complex-lightcone argument proves that the actual vacuum has no pure signed, absolutely thermally summable S-completion with either chiral projection contained in a finite union of lattice cosets, even with finite exceptions. A finite translation annihilator contradicts the continuous positive chiral density. The proof needs neither T invariance nor positivity, and shows that the fixed-grid interpolation defect cannot vanish for any a>0.

The companion positive unit-count tempered Lorentz Fourier-eigenmeasure theorem forces a covolume-one lattice; integer spin gives the stated circle case and a mandatory origin atom. General Cardy-growing target measures fall outside these assumptions. The inspected nonperiodic quasicrystal symmetrization has explicit coefficients of both signs that no scalar multiple makes all integers. Independent and root review passed, including the primary interpolation and quasicrystal source statements. Commit: `d5d0509`.

## Residue cancellation and purification

The [extremal-integerization batch](extremal-integerization/README.md), owned by the infinite-primal-mechanism agent, uses rational cusps and finite Fourier inversion to prove exponentially small hot Laplace transforms in every spin residue class of a signed homogeneous positive-gap change. A nonempty residue class cannot have only one sign. This forces the positive crossing fiber of any positive scalar source to be a singleton, including continuous sources with infinite mass.

Explicit unit-cell transport models then have a unique extreme but nondeterministic plan. A Cardy-growing continuous scalar source retains this counterexample. These sources do not have the actual vacuum crossing data; the point is failure of generic extremality or optimal-transport purification to imply integrality. The actual vacuum's rational-cusp asymptotics exclude the scalar face itself. Root reviewed the full argument; an independent reviewer checked scalar-fiber rigidity. Commit: `8a1ff1f`.

## Positive angular kernel

The [nonlocal dual batch](nonlocal-angular-dual/README.md), owned by the upper-bound-audit agent, constructs a compact signed angular filter with a strictly positive full primary kernel at every allowed E≥160. A five-angle version improves the threshold to E≥2 for every integer spin. The proofs control the entire energy-and-spin domain. Both transformed vacuum terms are positive at large a, so no exclusion follows. The endpoint phase mechanism differs from the previous finite real-temperature polynomial filters.

The signed diagonal-integral audit proves failure for weights whose nonzero tail eventually has one sign, with all moments and the stated swapping conditions. An exact Bessel/Laurent calculation supplies a concrete class. A separate two-variable obstruction concerns pointwise nonnegative inverse Laplace densities, not all nonnegative primary kernels. The Fourier formulation proves swapping for compact Gaussian superpositions and finite-order distributions, retaining the four complex Virasoro vacuum evaluations. The inspected literature gives no stronger applicable bound; the Gliozzi audit isolates a growing-order truncation gap while preserving its valid finite algebraic lemma.

Independent reviews covered the positive filters, integral proof, Fourier representation, and source audit; the secondary heat-filter obstruction remains separately labeled in its own note. Root read the full handwritten batch, checked the primary-kernel and vacuum signs, and replayed all three verifiers. Their JSON outputs matched exactly. Two missing plus signs in the README were restored before commit and checked against the source proofs; the author audited every handwritten display for analogous errors and found none. Archived primary HTML bytes retain their manifest hashes under narrowly scoped whitespace attributes. Commit: `a76743a`.

## Critical cusp regularity

The [cuspidal-analyticity batch](cuspidal-analyticity/REPORT.md), owned by the central-charge-rigidity agent, proves all subcritical exponential Maass moments from the full chiral extension. A thermal cusp estimate first gives an L²-valued holomorphic orbit; bounded representation projections then justify the infinite orbital Parseval identity. Its exact boundary limit characterizes the critical exponential norm. A logarithmic orbital bound after one Laplacian would force an atomic direction to vanish. Any hypothetical nonzero atomic cusp therefore has exponential summability abscissa exactly π, with the unweighted endpoint undecided.

For the difference of two actual positive targets with equal scalar spectra, the bound improves to exp(−πr/2+Oₐ(√r)); the subexponential loss still prevents the required critical conclusion. An explicit separated Hecke–Maass series gives a nonzero atomless signed modular spectrum with purity, positive gap, integer spins, and even P_abs(t)≤Ct⁻², while the sufficient weighted critical norm and spin-one absolute coefficient sum diverge. This example does not assert a positive-target difference or atomic multiplicity. It shows why the analytic and available thermal upper bounds alone cannot finish the rigidity route. Full independent and root review passed. Commit: `8d871c8`.

## Nearby shell and inherited residual

The [observation-geometry batch](observation-geometry/README.md), owned by the uniform-crossing-control agent, constructs an explicit Laguerre lift for the actual nearby-shell cumulative rounding discrepancy. Its correlated cap coefficient avoids the apparent exponential small-denominator cost. For fixed shell width, the density bound is exp(O(√d)) up to polynomial factors. Orthogonal projection retains crossing jets and the cap while allowing primary-transform drift. For d=H and H≥10⁶, the explicit reserve exp(8√H), correction norm, and complex-patch interpolation constants are simultaneously compatible.

A scalar spectral polynomial gives a geometry-independent obstruction with effective degree m=1+2Σ(dⱼ+1), even for clustered observations and full mixed jets. Its delayed-tail cost is at least exp(ωH−Cm). A separate exact construction embeds a delayed-replacement obstruction inside the actual 146-sample vacuum fiber at a=30,b=6. Two positive real sources share the old integer prefix through 24, all old equations, their thermal value, and a positive infinite tail. Their new residuals differ by more than 10⁻⁶¹⁵; at least one cannot be repaired above H≥4100 within signed cap budget 2M. The protected core above 24 is not claimed to be integer.

Two independent reviews checked the proofs and concrete interpolation constants, with an independent 2304-bit vacuum-fiber replay. Root reviewed the full batch and reproduced the saved 2048-bit vacuum-fiber JSON exactly. The positive shell estimate controls only that operation's discrepancy. Newly requested derivatives may already be wrong in the source; summably small changes do not force their limit to zero. Controlling that inherited residual and maintaining a positive reserve remain the missing iteration premises. Commit: `0d57cd7`.

## Growing angular grid

The [growing-grid batch](vacuum-integer-dual/angular-grid.md), owned by the convex-formulation agent, proves uniform integer feasibility for O(a) full angular values on specified warm cyclic rectangular grids. Inverse discrete Fourier transformation makes the direct nonlinear map exactly diagonal in spin. Radial Gaussian separation and sufficiently coarse angular resolution keep the actual vacuum source positive with uniform slack. Integer rounding and a dimension-uniform energy contraction then restore every equation for all sufficiently large real a, with exact gap κa for 0<κ≤1 and a strict thermal cap.

The explicit geometry requires heights in a fixed interval below √3/2, radial separation C/√a, and an odd angular count M≤c√a with stated constants. This is stronger than solving fixed lists but supplies neither arbitrary O(a) observations nor every stage at fixed a. Independent and root review checked all Fourier factors, source bounds, parity, Jacobian/Hessian norms, and cap. Commit: `d251024`.

## Integrated finite-stage result

The nine proof batches leave κ₍*₎≥0.142351 conditional on P1–P4 and κ₍*₎≤0.402044 unchanged. They establish arbitrary fixed-sample exact integer feasibility, specified growing-grid feasibility, a compatible numerical prefix extension, and a constructive shell correction with compatible local constants. The remaining fixed-a construction problem is now more specific: repair inherited new-observation residuals while retaining positive reserves and one cap at every accuracy. Generic finite feasibility, extremality, and analytic extension do not supply this step.

The updated [result](../output/RESULT.md) also preserves the alternative angular-sign and atomic-cusp questions. No new infinite target, optimal κ, or endpoint attainment has been proved. The goal remains active. This continuation consists of the nine proof commits above and a separate result/log integration; no other research unit was modified.

The [independent integration review](observation-geometry/integration-review.md) approved the mathematical summaries after correcting the extremal review attribution and making its thermal/support hypotheses explicit. The final read-only artifact audit covered the fixed nine-commit range: 69 additions in eight work directories, 157 local links across 39 handwritten Markdown files, and 56 SHA-256 declarations matching 30 distinct targets. All ten JSON files parsed strictly, and all six archived HTML hashes and byte counts passed. The archive contents were not reparsed during this final audit. Root separately checked the integrated document links and scoped Git whitespace before the final commit.


## Atomic mass and finite continuation

This continuation began from clean revision `83aa47b`. Root classified the preceding turn as verified progress, reread the entry and precise problem, and kept the research goal active. Existing agents continued in disjoint owned work directories; root performed the commits and canonical integration. The style-markdown skill was applied. No other research unit or repository instruction file was modified.

The bounds remain κ₍*₎≥0.142351 conditional on P1–P4 and κ₍*₎≤0.402044 with the explicit published HMR positivity input. No new infinite target, optimal value, or endpoint attainment is proved.

## Infinite chiral signature

Root derived the [signature theorem](chiral-signature/REPORT.md), and the direct-primal-route agent independently reviewed it. The positive lightcone density and integer spin supply arbitrarily many occupied pairs in distinct fractional classes, with one coordinate below half the positive gap and the other arbitrarily large. The symmetric nonvacuum coefficient matrix therefore contains arbitrarily many independent blocks of negative determinant, proving infinite positive and negative index without a parity assumption. Positive Gram constructions and finite negative-index repairs cannot realize the target. This auxiliary form does not diagnose negative physical multiplicities. Commit: `e9a6179`.

## Atomic critical boundary

The central-charge-rigidity agent's [atomic boundary proof](atomic-cusp-boundary/REPORT.md) strengthens the earlier weighted critical criterion to a scale-by-scale necessary condition. A fixed-spin spectral-cluster estimate, exact thermally windowed Bessel identity, and Wiener atom formula imply positive critical Maass mass on every sufficiently large dyadic interval. Critical partial mass grows at least logarithmically, and the squared orbital boundary norm grows at least as the square of the boundary logarithm. In particular, finite unweighted critical mass forces an atomic scalar-free direction to vanish. The available Cardy upper bounds still allow this growth.

Independent review checked the full window identity and quantitative argument, as well as a separate critical Sobolev proof. Root read both derivations and the source audit in full. The audit explains why unitary mixing, individual-eigenfunction wavefront results, and ordinary distributional boundaries do not automatically apply to the unrestricted infinite atomic series. Commit: `37ac2e2`.

The separately reviewed [phase classification](atomic-cusp-boundary/phase.md) derives finite holomorphic rank from one exact energy phase. A unit coset forces the eta direction; a half-unit coset permits only eta or the radius-one circle theta, whose origin precludes positive gap. Both have scalar components. Root checked the subgroup, cusp-growth, and theta-section arguments. Arbitrary phase sets and arbitrary real energies remain outside the result. Commit: `8072ba2`.

## Aperiodic completion obstruction

The direct-primal-route agent's [aperiodic batch](aperiodic-modular-measure/README.md) proves that countably many movable chiral affine completions cannot cancel the actual mixed vacuum for a>2 under the stated factorwise absolute summability at one temperature below one. Their aggregate remains atomic, whereas the cancellation identity requires the continuous positive chiral vacuum transform. The perturbation-source assessment preserves the actual interpolation hypotheses and does not infer prescribed integer dual weights.

The conditional circle-theta theorem handles the arithmetic radius family R,2R,3R,… without absolute radius summability, allowing arbitrary scalar replacement. A discrete all-temperature integral completion forces a periodic scalar momentum measure; bounded Fourier coefficients and Möbius inversion then force only finitely many radii. The square-root-radius variant remains conditional on an additional coefficient bound. Independent reviews and root full-proof review passed. Commit: `3fac98e`.

## Linear angular resolution

The convex-formulation agent's [linear angular theorem](growing-crossing/linear-angular.md) proves exact integer feasibility at warm height 1/2 for every fixed odd angular-count slope M/a<8, with κ≤1, the exact unit gap, anchor T=6, and strict canonical cap. Positive continuous-spin S-vacuum density gives positive periodized Fourier coefficients; an alternative energy window bounds even the small high-spin coefficients. The nonlinear energy correction remains exponentially small uniformly over the stated grids and every sufficiently large real a.

The physical atom energy remains 4a, while the lower-bound Fourier window can be centered at 6a. These two energies have different roles. Independent review corrected an aliasing-sensitive upper estimate and distinguished the sufficient fixed-window rate from the true saddle rate. Root checked the full proof, exact anchor, parity, and contraction. No growing radial hierarchy or fixed-a infinite grid follows. Commit: `780bef6`.

## Inherited jet and seed

The uniform-crossing-control agent's [inherited-jet batch](inherited-jet/README.md) proves exact fixed-depth relocation and projected composition, an explicit degree commutator, and a weighted energy identity governed by the correction's boundary trace. One tracked earlier shell has subexponential degree cost at bounded displacement; its age cannot be reset during iteration.

An actual positive third-jet vacuum-feasible source family at one fixed sufficiently large a undergoes the specified first-order floor projection and acquires a nonzero third residual. Preserving its exact thermal value and freezing the intermediate core restricts future repair delay to the square-root reserve scale; for the constructed normalization with γ=0, a delay of two already fails once the constructed family exists. The family is nonnested, and the frozen intermediate core may be continuous. Under a shared upper cap alone the exclusion is weaker. Root independently checked the finite-jet proof's full-rank ten-energy premise and the explicit delayed-capacity estimates.

The seed audit proves a total Cardy reserve ceiling and requires any hypothesized critical reserve lower envelope to vanish at the chiral purity edge. It preserves the distinction between a conditional positive shifted shell in the signed upstream initialization and a globally positive modular seed. Independent analytic and symbolic reviews passed; no all-stage positive iteration is established. Commit: `90b6e83`.

## Correlated integer energy motion

The infinite-primal-mechanism agent's [motion certificate](correlated-integerization/README.md) proves that every one of 2¹⁴⁷ parity-tied floor-or-ceiling patterns of the saved real tail admits a unique nearby exact integer root for all 147 samples. The retained prefix is the nine-row prefix through 24, not the separately extended cutoff-25 prefix. A common exact dyadic cube has radius about 10⁻¹⁴⁵; all-root thermal transport is below 0.013955 and cap slack exceeds 5.8673×10¹³⁹. Every root still fails the fixed holdout by more than 9.6349×10⁷³.

The independent direct-primal-route reviewer replayed at 2560 bits and then substituted independently implemented complex kernels, separately expanding signed spins. Root read the proof and validator, replayed at 2048 bits, and reproduced every mathematical JSON field and CSV byte, excluding runtime only. The certificate distinguishes the exact uniqueness cube from its coarse displayed CSV enclosure. Local attributes preserve certificate-bound CRLF bytes. The companion independently reviewed cell theorem excludes retained sign-definite finite-order quadrature errors as an exact or all-accuracy mechanism; it does not exclude signed crossing corrections. Commit: `421ca71`.

## Moving vacuum and repair cost

The upper-bound-audit agent's [angular batch](angular-vacuum-sign/README.md) constructs a Gaussian family at t=AT with favorable complete vacuum and proved absolute spectral swapping. Its spin-one gap coefficient remains negative of order A⁻¹. A uniform vacuum-cost estimate excludes every finite-cost positive mixture of the studied moving endpoint family as a repair, including infinite charge-dependent mixtures. The separate two-endpoint theorem controls arbitrarily close signed parameters in its stated regime.

The continuum seed argument gives automatic favorable vacuum for its regular nonzero separately even nonnegative seeds. Every finite positive periodic mixture fails a fixed-spin tail. An infinite Poisson family repairs fixed spins but fails a moving spin and lacks a proved swapping bound; an infinite heat family supplies swapping under σt>4πA but still fails at spin of order E¹⁄⁴. The certified degree-19 radial example at A=10 is a finite-charge benchmark only.

Root read all analytic notes and reviews. A separate central-charge-rigidity audit replayed all four README commands successfully, including exact rational half-line root counting and 384-bit vacuum evaluation. Its three README scope clarifications were incorporated and reread before commit. The numerical checks supplement the global proofs. Commit: `a90a63d`.


## Nested finite prefix sequence

The adaptive-crossing agent's [bounded sequence](prefix-sequence/README.md) preserves the cutoff-25 prefix and extends through cutoffs 26, 27, and 28, with respectively 148, 149, and 150 exact full crossing samples. The integer prefixes have 15, 21, and 28 parity rows, and their positive real tails share one strict cap. The observed inherited-tail replacement cost grows from about 1.78×10⁻¹³ to 7.91×10⁻⁹ of the cap, while new-layer rounding is much cheaper. These are policy costs, not lower bounds on an optimal extension.

The fourth chosen point still has a nonzero residual. Although HiGHS reported success, the selected 151-column system has exactly 58 negative coefficients at its unique exact solution. The floating diagnostic identifies amplification of discarded small matrix entries. A nearby rational phase-I dual has positive allowed generators both on the original grid and off it, so it is not a separator. Neither failure excludes another support or a continuum continuation of the frozen prefix.

The compactness-review agent checked the entire proof and code, replayed the stages at 2304 bits, proved that the four pool choices are strict unique maxima, and independently rejected the dual at 1024 bits. Root read the final batch and replayed all three stages, the failed support, and the dual at their default precisions: five mathematical JSON records and seven generated CSV files matched exactly, apart from runtime metadata. The final validator enforces its own source hash, prior-state binding, selection containment, and prefix uniqueness. No inherited artifact was edited. Commit: `2f98db8`.

## Integrated continuation result

The nine proof commits sharpen both the constructive obligations and restricted exclusion routes. Actual finite rounding can have much cheaper energy preimages than an inverse-norm estimate suggests, and three more compatible prefix extensions are certified. The unresolved construction still requires control of inherited residuals and positive reserves through every accuracy at one fixed sufficiently large real a. The atomic route now has a proved dyadic critical-mass floor rather than an undecided unweighted endpoint. The angular route attains favorable vacuum with justified swapping, but still lacks global primary positivity outside the excluded repair families.

The [updated result](../output/RESULT.md) retains the conditional lower bound 0.142351, the upper bound 0.402044, and unresolved optimal value and endpoint. No new infinite target or larger existence interval is claimed. The goal remains active. The [independent integration review](growing-crossing/integration-review.md) checks the final summaries and their scope; root incorporated corrections distinguishing primary and reduced eta normalizations, the old weighted counterexample from the new unweighted theorem, the finite-charge polynomial benchmark from an all-large-charge bound, the a>2 summable-completion hypothesis, and the specified reserve normalization in the two-unit delay example.


The final independent read-only artifact audit passed for 91 files across the eight new work directories: 189 local links to 100 distinct targets, 95 SHA-256 bindings to 42 targets, 23 strictly parsed JSON records, 16 structurally checked CSV files, and syntax checks for 11 Python files, eight shell blocks, and one Wolfram source. No cache, unexpected output, control byte, broken link, or stale hash remained. Raw Git-blob comparison confirmed that all 488 prior files other than the intended RESULT/log updates were byte-identical to `83aa47b`. Root separately checked the canonical links and scoped Git whitespace. This continuation ends with nine proof commits and this separate integration commit; the research goal remains active.

## Real atomic construction and arithmetic separation

This continuation began from clean revision `627d6ae`. Root reread the entry and precise problem, retained the active research goal, and assigned disjoint research and review tasks. The style-markdown skill was applied. The optimal value and endpoint remain unresolved: κ₍*₎≥0.142351 remains conditional on P1–P4, and κ₍*₎≤0.402044 retains the stated published HMR positivity input. No positive integer infinite target or larger existence interval is claimed.

## Common thermal frame

The [cumulative correction](cumulative-jet/README.md) replaces the moving top cap mode by its true Riesz representer in one physical all-spin Hilbert space. Increasing depth gives nested observation spaces; actual prefix freezing restricts the old correction and transfers its removed slice into the prefix. The exact recursion separates fresh old-row forcing from the actual new-row injection, retaining any unchecked vacuum residual of a finite-jet reference.

The accumulated norm is bounded by the sum of fresh norms plus the square root of the initial energy and the sum of squared injection norms. A Cardy-compatible common reserve gives summable fresh norms and vanishing relative density along the stated bounded-step linear-depth schedule. The new-row terms remain a separate obligation. The independently reviewed finite-spin theorem gives an explicit jet ceiling under a cap at 1/3. An actual fixed-a source has a positive first rounding step but cannot continue to unbounded depth within its initial finite spin set. Root read the proofs and reviews and checked local links and whitespace. Commit: `db816d1`.

## Correlated transform restriction

The [correlated measure batch](correlated-modular-measure/README.md) tests hyperbola interpolation, correlated complex-zero recurrence, and distributional Eisenstein completion. Two distinct positive unit-primary spectra at fixed spin and arbitrarily high energy have identical square-lattice Fourier samples, so those samples cannot reconstruct arbitrary atoms using the continuous-density theorem. A horizontally almost-periodic aggregate cannot isolate the finite imaginary vacuum, and finite divisor surgery creates a nonzero continuous Fourier contribution.

The subtracted circle kernel is Schwartz in logarithmic radius, permitting arbitrary even tempered rapidity distributions. Spin-one inverse data are injective and force the divisor pushforwards at every nonzero spin. Finite atomic spin-one data with atomic scalar completion reduce to finite circle sums. More generally, one-sign nonzero spin-one data in this class force nondecaying cusp behavior and exclude positive-gap homogeneous decay. Polar vacuum completion and unrestricted cusp contributions remain outside the construction. All three independent reviews passed. Root read the main derivations and checked the frozen seven-file manifest. Commit: `127fe9a`.

## Signed angular separation

The [signed endpoint theorem](signed-angular-repair/README.md) proves finite signed separation with favorable complete vacuum and nonnegative primary action at every even spin and at ±1 above any prescribed gap at least two. Analytic continuation rules out a positive representing measure; a separate anchor-weighted compactness argument supplies finite strict separation. Parameters may lie in any fixed interval (0,R], 0<R≤1, once the gap is sufficiently large. At least three distinct nonzero atoms are necessary in the regime of the earlier two-filter obstruction. The omitted odd spins |J|≥3 remain uncontrolled, so this is not a universal gap certificate.

The same batch proves a transverse Poisson row bound for T-null seeds and a critical polynomial-Hardy obstruction for nonnegative seeds with Gaussian exponent product at least one. An eventual sign in an unbounded angular measure also forces negative allowed primary action at arbitrarily high energies, at every temperature. The growing cosine-filter vacuum remains strictly positive at every degree in the stated range, including arbitrarily charge-dependent degree. Root supplied three full independent proof reviews, inspected the archived publisher's exact Hardy statement, and replayed all four print-only verifiers; recorded JSON outputs matched byte for byte. The signed-measure route received a separate independent closure and continuation review. Commit: `dc9ce22`.

## Exact angular curve

The [curve batch](angular-curve/README.md) proves three distinct fixed-a statements. Raw cold columns have polynomial endpoint-mismatch Fourier tails and leave the proposed exponentially weighted space; their direct primary periodization diverges. Exact crossing on the height-1/2 curve forces the first and third thermal identities without parity. After any one unit primary is removed, positive remainder mass lies below a+1 for every real a≥1, with an asymptotic additive threshold 2/π+2e⁻²π/(1−e⁻²π). The entirely high-energy bulk near 4a therefore cannot extend unchanged to the whole curve.

A separate compact signed ordinary-measure construction has purity, integer spin, arbitrary positive signed gap, and exact crossing on the whole horizontal line, but fails full modularity and has a nonzero fifth thermal residual. Positivity and discrete integer multiplicities are absent; the implication from exact curve crossing to full modularity for positive integer spectra remains open. Independent reviews and root full reads checked the circle cocycle, analytic division, moment ratio, Bessel inverse, and scope. Commit: `875b84e`.

## Actual rounding predictor

The [rounding geometry](rounding-geometry/README.md) identifies a genuine two-term thermal energy inverse with reflected polynomial interpolation. A fixed fractional floor discrepancy on the specified square grid forces an exponentially large negative linear predictor despite fixed Cardy-sized multiplicities. A pole/Stieltjes functional gives the exact fractional correlation that can cancel this effect. The statement concerns a restricted linear correction and does not exclude nonlinear motion or an overcomplete reserve.

An explicit a=30, b=6 embedding satisfies eight exact vacuum thermal equations with an integer unit pin, a positive real frozen background, and one fractional probe weight. Flooring that weight gives a unique probe-only linear predictor with final energy below −27.97; the source cap ratio is below 1.88×10⁻⁸. An independent reviewer used unscaled physical matrices at 1536 bits. Root replayed the documented dependency-pinned command at 1024 bits and reproduced every mathematical certificate field and both CSV files exactly, excluding runtime. Local attributes preserve the bound CSV bytes. Commit: `3d386b7`.

## Atomic arithmetic distinction

The [atomic core](atomic-rigidity/REPORT.md) gives explicit signed real scalar-free homogeneous modular spectra using the eta⁴ primitive and entire Fourier kernels on a hexagonal torus. They are pure, atomic, integer-spin, and absolutely convergent at every temperature. Finite orbit mixtures have exact gaps 13/12+M/3 for every nonnegative integer M. A Gaussian orbit sum has infinite holomorphic separation rank and sub-Cardy thermal growth. Thus real signed atomic existence and unbounded signed gaps are established; positive-vacuum realization and integer multiplicities do not follow.

The complementary integer theorem reduces every pure homogeneous signed-integer finite-rank kernel to a finite circle-theta span. Integer column extraction supplies semisimple T; the exact rational-exponent and vector-valued unbounded-denominators theorems supply the arithmetic step without assuming finite image; purity supplies all-cusp holomorphy before Serre–Stark is used. Scalar-free finite-rank integer directions vanish. Independent full construction, all-M gap, and source-hypothesis reviews passed. Root read the core and directly checked the published arithmetic statements. Commit: `da1b2f8`.

## Partial prefix rescue

The [new prefix calculation](prefix-rescue/README.md) preserves the 28-row integer prefix through cutoff 28 and all 150 old full crossing equations at a=30, b=6. A certified positive real tail removes 46.9436631476% of the residual at the next chosen point. The remaining residual is nonzero. Its measured thermal transport cost is about 1.98 times the cap, which is neither cap consumption nor an optimal lower bound; convex mixtures give arbitrarily small proportional improvement and cost. The exact thermal anchor makes the cap redundant for every positive tail of this particular frozen prefix.

A separate continuum formulation gives normalized probability features, explicit finite outer enclosures, and a strict capacity criterion: capacity above one supplies a finite positive completion using the old invertible reserve; capacity below one excludes it; equality remains undecided. The existing finite-pool dual candidates fail on certified allowed atoms, so they give no continuum exclusion. Full reviews passed. Root replayed the 2048-bit certificate, reproducing all mathematical JSON fields and CSV bytes; the independent reviewer also replayed at 2304 bits and checked primitive kernels separately. Commit: `02e5ff5`.

## Entire elliptic arithmetic

The [descent theorem](atomic-rigidity/descent.md) proves that every homogeneous pure spectrum on exactly E∈1/12+(1/3)Z has an entire eta-primitive representation. Separate sixth translations generate the normal subgroup defining the punctured elliptic modular curve; cusp holomorphy and Hartogs removal extend the kernel across every lattice puncture. No separation-rank assumption is used.

The [elliptic arithmetic theorem](atomic-rigidity/elliptic.md), using directly checked algebraicity results of Bost and Bost–Chambert-Loir, forces every entire kernel with integer or fixed-bounded-denominator pullback to be constant. Together these classify all signed-integer homogeneous spectra on that exact grid as integer multiples of the eta direction; the scalar-free case is zero. General phase offsets and unrestricted integer atomic spectra remain open. Every finite admissible integer jet is nevertheless attainable, so a sequence with fixed nonzero scalar-free leading coefficient necessarily loses local uniform boundedness. Two full independent reviews, source-hypothesis checks, and root full reads passed. Commit: `18ff670`.

## Actual inherited injection

The [injection test](cumulative-jet/injection-test.md) proves the exact reference-change formula at a shared prefix and bounds the effect of any one fixed eta-primitive kernel in one fixed Cardy metric. Its injection norm decays as a square-root depth factor times exp[−γ√H/2+O(log²H)], hence is summable along the stated schedule. Different prefixes add an uncontrolled term. In a symmetric metric this spin-odd correction cannot reduce any even or thermal injection; a continuous reserve alone also cannot absorb its negative atoms.

A separate actual all-spin positive third-order source family at one fixed a has integer frozen prefixes and a common cap, and its first fractional floor step preserves positivity. Promotion to one fixed odd order q≥5 has an exponentially large even injection. At sufficiently large cutoff no positive replacement tail under the cap can supply the missing moment. This is a nonnested family of separately retuned sources, and excludes a generic continuation theorem for arbitrary low-order seeds rather than a carefully selected extendable construction. Full independent review and two quantitative checks passed; root read the whole derivation and final review. Commit: `e109774`.

## Rational sharpness

The [rational construction](atomic-rigidity/rational.md) sharpens the arithmetic distinction. Finite-jet surjectivity survives deletion of finitely many Fourier orbits. Choosing each new rational coefficient layer sufficiently close to the current one gives convergence in a single Gaussian entire norm; protected ray frequencies force infinite separation rank. The resulting signed rational scalar-free atomic spectra have every discrete exact gap 13/12+M/3 and retain all-temperature convergence and fixed-a Cardy upper estimates. Their denominators must be unbounded, and no nonzero rescaling makes every coefficient integral.

The independent full review checks exact coefficient stabilization, completeness of the fixed growth norm, orbit protection, the rank argument, and gap preservation. Root read the construction, its finite-jet premise, and the full final review; the integration reviewer separately read the main proof. The two new files were frozen before commit. Commit: `100a5de`.

## Integrated arithmetic and continuation result

The ten proof batches establish real and rational signed scalar-free atomic directions while excluding integer directions at finite rank and, without a rank premise, on the exact eta-primitive energy grid. Analytic bounds alone therefore cannot settle the remaining general integer question. The constructive route now has a common frame controlling cumulative fresh rounding, but actual finite-jet sources show why inherited injection and extendable prefix selection require additional structure. The next equation of the certified cutoff-28 prefix has a rigorous partial rescue and a continuum capacity formulation; neither complete continuation nor continuum exclusion is established.

The [canonical result](../output/RESULT.md) retains the conditional lower value 0.142351 and upper bound 0.402044 with the same assumptions and all-large-real-parameter quantifiers. The optimal value and endpoint remain unresolved. A promising next step is to control inherited injections for a deliberately selected extendable source, evaluate the fixed-prefix continuum capacity, or find integer atomic mechanisms on energy supports outside the classified grid. The [independent integration review](angular-curve/integration-review.md) checks the new summaries against their proofs and reviews. The research goal remains active.

The final independent read-only audit passed for all 77 files across the seven new work directories: 222 local links to 94 targets, 25 matching SHA-256 declarations, seven strict JSON records, nine CSV files, seven Python sources plus one embedded Python block, and five shell blocks. All CSV files retain text-unset byte protection. No whitespace, control-byte, cache, or unexpected-output finding remained. Raw Git-blob comparison found all 579 earlier files outside the intended RESULT/log integration byte-identical to baseline `627d6ae`. The separate canonical check passed 209 local links to 136 targets. The sealed audit manifest was reread unchanged; its SHA-256 is `18a9b907c54618b2d7d1c7838443f7bc8fec8ac3caa9eafcbf12eff1794c7e14`. Root checked scoped Git whitespace before the separate integration commit. This continuation contains ten proof commits and one integration commit; the research goal remains active.

## Hyperbolic continuation and global selection

This continuation starts from clean revision `e3758ec`. The preceding goal turn made verified progress through ten proof commits and one integration commit. Root reread ENTRY and the full problem; the original objective remains to determine κ₍*₎ and distinguish endpoint attainment. The canonical bounds and unresolved status are retained. The style-markdown skill continues to apply.

New disjoint investigations test full-spin signed separation, the continuum capacity of the frozen cutoff-28 prefix, selection of extendable sources with controlled inherited injection, global motion of integer atoms, exact positive-vacuum construction, propagation from crossing curves, and hyperbolic or aperiodic integer atomic mechanisms outside the eta-primitive grid. Prior proof directories are read-only during these investigations. None of these initial routes is treated as an established construction or exclusion. Root retains integration and commit ownership.

## Exact vacuum operation

The [exact-operation batch](exact-vacuum-route/README.md) proves that every common finite signed or complex Lorentz-boost average of the canonical momentum lift preserving the complete vacuum plus a pure remainder at a,a′>2 is the identity. The two negative-energy scalar vacuum terms force an even convolution identity in logarithmic energy, fixing the charge and the whole operation. Separately, every nonzero coefficient-covariant double pairing of actual vacuum modular images has a harmonic absolute divergence, with no signature, rank, boundedness, or row premise. Conditional or regularized orbit sums remain outside this result.

The source-checked standard T T-bar flow retains integer state multiplicities but loses real energies or all-temperature convergence at every nonzero real coupling. Its known Hagedorn obstruction is attributed; the note supplies a direct vacuum-descendant counting proof in the precise target class. All three independent reviews passed. Root read the full seven-file batch and checked the published flow normalization and thermal discussion. Commit: `9cb8d3d`.

## Atomic circle reconstruction

The [curve-propagation batch](curve-propagation/README.md) proves that a pure countable atomic signed or complex Fourier–Laplace transform is determined by its values on any open arc of a modular image circle. Positivity, integer multiplicity, integer spin, and isolated chiral projections are unnecessary. A single absolute cap suffices when 2vs<1 and the arc is above the cap temperature. The inverse-Laplace transform splits into a finite atomic measure and a locally bounded Volterra density; repeated distributional differentiation and conditional moment determinacy recover every atom. A bounded purity defect allows the finite polar vacuum.

Consequently two fully modular atomic spectra with the same vacuum and the same primary thermal sum in every signed spin sector at one temperature are identical. These are infinitely many spin-resolved values, not one scalar thermal value. A second exact criterion replaces patch-dense sampling by rational nodes on a smooth curve flat at its accumulation point, retaining one common cap and all stages at each fixed charge and gap. Conditioning can be arbitrarily severe. Finite unions of horizontal curves and their modular images, even with finitely many normal jets, still admit explicit signed continuous nonmodular examples; the positive integer horizontal-propagation question is unresolved. Full independent reviews and root full reads passed. Commit: `cd19e4a`.

## Rational energy-phase rigidity

The [hyperbolic arithmetic batch](hyperbolic-atomic/REPORT.md) proves finite holomorphic separation rank for every pure signed integer homogeneous modular spectrum whose energies have finitely many rational phases modulo one. The earlier circle-theta classification therefore applies without an initial rank hypothesis; scalar-free kernels in this class vanish. Fixed finite coefficient denominators can be cleared by scaling. Irrational phases and rational energies with unbounded denominators remain outside the theorem.

The proof extracts integral Laurent columns with uniform cusp pole bounds, fills the normal-closure cover, and uses the strict capacity gain from the arithmetic Tate disk into the compact modular curve's universal disk. A projective graph handles meromorphic poles. Algebraization, scalar unbounded denominators, and the common-level conclusion from Wohlfahrt place every column in one finite-dimensional space. Root read the full five-file batch and directly checked the central arithmetic primary-source passages; the independent assembled proof, arithmetic, and supplemental construction reviews passed. Commit: edab592.

## Centered source selection

The [selected-injection batch](selected-injection/README.md) supplies an exact clipped physical dual and strong fixed-cutoff Galerkin convergence, including compact selection of a finite integer prefix. Increasing cutoffs still require a comparator matching the already frozen prefix and control of the augmented action, including frozen correction energy. Neither a bare real modular comparator nor bounded current tail energy supplies that control.

For a reserve dominated by the reference, a finite-energy correction forces both the canonical Gaussian spin profile and the leading denominator-two cusp term. Uniform allocation of the correct thermal Bessel density fails the first condition; positive integer-spin periodization of the two-chiral S-vacuum passes it but fails the second. Higher-denominator cusps remain undecided by this estimate. A universal positive local energy filter commuting with thermal inversion and fixing an open energy interval is also proved to be the identity. Independent complete reviews and root full reads passed. Commit: 3c5b98b.

## Continuous real signed gap

The [sigma deformation](real-gap-deformation/REPORT.md) extends the real signed scalar-free atomic construction to every exact real gap \(b\ge13/12\), with normalized leading coefficients \(d(b,\pm1)=\pm1\), integer spin, purity margin \(E-|J|\ge b-1\), and the fixed-parameter absolute Cardy upper estimate. The paired Weierstrass sigma factor has a positive modular physical slice; lattice avoidance gives a nonvanishing disk unit and a global logarithm. Its real powers shift the common chiral exponent continuously, including irrational offsets.

The deformation preserves neither a proved integer coefficient array nor positivity. It is a homogeneous direction without the prescribed vacuum and gives no positive target. The author, independent full reviewer, separate sigma/branch reviewer, and root checked the normalization, global branch, exact gap, and two-radius coefficient estimate. Commit: c2ee0a2.

## Global transport and atom insertion

The [global-transport batch](global-transport/README.md) proves that enough distinct free energy levels force a stationary finite-jet state to solve the actual vacuum equations. A full local-crossing version uses superlinear distinct-level counts in every spin and entire-function zero counting. These are endpoint certificates, without an inverse bound.

Explicit actual-vacuum examples show why such richness does not guarantee convergence: a cap-bounded integer reservoir converges to the gap pin while its gradient tends to zero at nonzero residual, and an overcomplete third-jet state has a strict collision minimum for an explicit fixed positive row metric. The reservoir example is boundary degeneration, not loss of sequential compactness. A sufficiently high unit insertion escapes the collision at arbitrarily small thermal cost; an explicit adjoint-polynomial test guarantees descent while retaining integrality and the exact gap. No universal sign condition or summable all-stage trajectory is proved, and the examples do not arise from rounding a proved exact positive modular seed. Full independent reviews and root full reads passed. Commit: 75aaa3e.

## Full-spin separation and thermal repair

The [full-spin batch](full-spin-separation/README.md) extends the signed endpoint separator to every prescribed finite odd-spin window, with no degree-dependent gap penalty. It controls all even spins and can cover any finite energy band at every fixed admissible charge. The normalized angular products converge locally to the all-odd-zero multiplier, but their total variation grows at an exact exponential rate, preventing a direct absolute dominated limit.

A closed-cone alternative for the complete endpoint family gives either a full-support separator or a positive representing measure. Such a measure must have an odd-spin fourth moment on the \(J\asymp E^{3/4}\) scale. An explicit integer atomic diagnostic attains both leading endpoint asymptotics at any finite gap, so those necessary asymptotics alone do not exclude a representation. The angular support theorem separately closes the finite-measure class of nonnegative Gaussian integer-spin-null seeds, including infinitely oscillating angular tails; one particular coupled marginal construction also fails by an oscillating Fourier residue.

The [thermal completion criterion](full-spin-separation/tail-repair.md) proves a subexponential lower tail for the audited HMR functional and gives an exact sufficient band-versus-tail ratio comparison. The fixed-charge high-energy constant is \(D_k=8A+4k+2\), including the Jacobian and the complementary channel zeros. No favorable full comparison is established. An explicit endpoint pair is positive on the entire continuous band through \(100A\), with a negative tail just beyond. Rigorous Arb duals exclude the specified near-one dictionaries, including the mixed 28-filter dictionary. At A=100, exact-kernel quadrature gives incompatible thermal-repair requirements separated by about 22,452.77 log units for the band-positive pair; quadrature and omitted-tail errors remain uncertified, and this charge is not asserted above the existential HMR threshold.

All analytic branches received independent reviews. Root independently reviewed the full-cone argument and thermal-tail constants, read the other proofs and final design reports, and replayed the odd-window, full-cone, oscillatory-seed, seven-node, mixed-dictionary, and HMR comparison verifiers. The three normalization records, seven-node certificate, and comparison stdout were byte-identical; all mathematical result fields of the three product-filter certificates matched. No new upper bound follows. Commit: 2ea2e5f.

## Stronger partial continuum witness

The [continuum-capacity batch](continuum-capacity/README.md) improves the certified correction of the pending cutoff-28 observation from 46.94% to 60.0689789%. Its 442 strictly positive real parity columns retain the integer prefix, all 150 old full crossing equations, purity, exact gap, and the cap. The new equation is still not solved. Thermal movement is about 1.9998 times the cap, and the old-row-plus-cap reserve remains about \(1.62\times10^{-25}\); this is no low-cost continuation estimate.

Two finite-search functional candidates are rigorously rejected at allowed strict tail atoms. The final one fails already at a scalar energy near 29.4555, with functional value above \(4.08847\times10^{40}\) against source below 0.750117. Those atoms do not preserve every old moment, so they neither prove capacity above one nor exclude the prefix. The bounded optimizer did not establish dual feasibility or a continuum upper bound.

The final primal received a separate 3072-bit reconstruction using complex-exponential kernels and a different positive row normalization, with every exact positive weight contained in the saved enclosure. Both functional failures received independent 1280-bit spot checks. Root replayed the authoritative 2048-bit analytic construction: every mathematical JSON field and every tail CSV byte matched. Root also replayed the final functional diagnostic with every mathematical field identical. Source and input hashes are bound in the reviewed certificate, and local CSV byte protection is retained. Commit: 97023e1.

## Optimal pure signed gap

A final analytic refinement extends the same sigma family through negative powers down to \(s=-1/4\). The [pure-gap theorem](pure-gap-extension/REPORT.md) therefore realizes every real exact gap \(b\ge1\), including the purity boundary. This is the whole possible gap range for a nonzero pure scalar-free integer-spin direction, because every occupied spin has magnitude at least one.

The new estimate combines the negative sigma power with eta before discarding cusp decay. On a reduced modular point of height Y, their combined exponential is \(\exp[-\pi Y(1/12-|s|/3)]\), nonincreasing exactly in the pure range. The independent-variable sigma Gaussian has the favorable sign. At the endpoint the absolute thermal sum is bounded by \(Ct^{-3}\exp(C\log^2(1/t))\) at small t, still implying the required upper estimate for every fixed a>0. Root derived the cancellation independently, read the complete proof, and wrote its [review](pure-gap-extension/review.md); two other independent analytic checks passed. Positivity, integer multiplicities, and the prescribed vacuum remain absent. Commit: 1278150.

## Integrated continuation result

Nine proof batches extend the exact construction criteria, strengthen rational-phase integer rigidity, and give real signed atomic kernels at every possible pure scalar-free gap b≥1. Source selection now has an explicit positive dual and concrete reference obstructions; global atom transport has stationary certificates and a nonlinear integer insertion test, but no all-accuracy estimate. Full-spin separation reaches arbitrary finite odd windows with a precise unproved thermal completion comparison. The fixed-prefix witness improves to a certified 60.07% correction, while the next equation and continuum capacity remain unresolved.

The [canonical result](../output/RESULT.md) retains the conditional lower value 0.142351 under P1–P4 and the upper value 0.402044 with the same published HMR positive-real-kernel premise. All-large-real-charge existence, the optimal value, and endpoint attainability remain open. Useful next work must supply compatible all-stage source selection, complete the fixed-prefix continuation or its continuum exclusion, control full-spin separator coefficients, or construct integer atomic directions outside the classified rational-phase setting. The research goal remains active.

The [independent continuation review](continuation-review.md) passed all nine batches and their canonical integration. Its one requested wording correction is resolved: the universal local filter is forced to be the identity, rather than excluded altogether. The pure-gap extension received a separate complete proof review before the final canonical update.

The independent artifact audit passed 94 newly authored files and the two canonical documents. Its sealed eight-directory inventory checks 91 files, 233 local links to 114 targets, two heading anchors, 37 matching SHA-256 declarations to 19 distinct targets, 21 strict JSON records, four byte-protected CSV files, 13 Python sources plus one embedded Python block, and eight shell examples. The separate five-document addendum checks the two pure-gap files, integration review, and current canonical delta, with 267 local links and no finding. All 6,493 immutable prior repository blobs, including 5,837 outside this unit, remain byte-identical to e3758ec. The research log retains its exact 88,909-byte baseline prefix.

Root reread and verified the sealed audit hashes: eight-directory manifest 6691b6f02933ad8ae7ee0b642f217d3bb5ff66a175dfc2965d408237b4d4f9a7; addendum 24488846c79a5ef008b6e52e92e88f18dad5afcaaa1ce4289a9451cd99b08b9e; final report 71f92283ed0fb9ac37191856e55bb99fd18d89d9fb42eeefe393424b596b4988. Whitespace checks pass. This continuation comprises nine proof commits and one integration commit; the research goal remains active.

## 2026-10-06: material closeout

The following 14 previously untracked files are retained in their existing locations as work material. This closes the pending file batch; the optimal value and endpoint attainability remain open, and the canonical [result](../output/RESULT.md) is unchanged. This maintenance pass supplies no new mathematical review or certification.

| Material | Retained file | Handoff status |
| --- | --- | --- |
| Positive horizontal crossing | [positive-cap-obstruction.md](atomic-crossing-propagation/positive-cap-obstruction.md) | Scope-limited ordinary-measure construction note; its continuous components and zero-energy atom exclude the target class |
| Cusp reference | [REPORT.md](cusp-reference/REPORT.md), [second-image.md](cusp-reference/second-image.md) | Reference construction and normalization notes with recorded development checks; full assembled-file review remains pending |
| Endpoint Laplace transform | [REPORT.md](endpoint-realization/laplace/REPORT.md), [verify.py](endpoint-realization/laplace/verify.py), [verification.json](endpoint-realization/laplace/verification.json) | Analytic note with a saved audit of three finite signed atomic examples; that record does not independently certify the analytic theorem |
| Irrational phase | [few-phase.md](irrational-phase/few-phase.md), [third-grid.md](irrational-phase/third-grid.md) | Proposed rigidity extensions with their stated hypotheses and boundaries; complete-file review is not established by this closeout |
| Next-row completion | [pricing.py](next-row-completion/pricing.py), [gain.py](next-row-completion/gain.py), [active.csv](next-row-completion/active.csv), [discovery.json](next-row-completion/discovery.json) | Separate insertion tool and bounded discovery snapshot; exact feasibility and optimality are not certified |
| Sigma vacuum | [REPORT.md](sigma-vacuum/REPORT.md), [sector.md](sigma-vacuum/sector.md) | Scope-limited vacuum and sector-assembly obstruction notes; independent review remains pending |

The next-row discovery stopped on its time budget at 768-bit precision and saved 449 active columns. Its JSON explicitly labels the midpoint tableau and heuristic pricing as discovery only. The associated CSV and source hashes match the saved record. No persisted output from the separate insertion tool is included in this batch, and neither program was rerun.

Mechanical checks covered the local Markdown targets and heading anchor, two strict JSON records, 449 CSV data rows, three Python syntax trees, and nine embedded SHA-256 references to source, snapshot, and prior input files. The absent `cusp-reference/review.md` link was replaced by an explicit pending-review statement, and an extra trailing blank line was removed from `irrational-phase/third-grid.md`. The hash-bound CSV retains its original CRLF bytes and is checked with that line-ending convention. The existing Laplace verification record was retained without replaying its verifier. Original proof text, prior research-log content, and canonical result remain intact apart from that link wording and trailing blank line; any mathematical adoption of this work still requires the review stated in the source notes.
