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
