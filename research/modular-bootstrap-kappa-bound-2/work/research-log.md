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

## Next investigation

The actual κ interval and its asymptotic endpoint remain unresolved. All new structural theorems are independent of upstream P1–P4; none supplies a new actual infinite spectrum.

The direct test of selected **full off-axis crossing evaluations**, with a pinned gap atom and integer spin, succeeded at fixed a=30 and 30.125 and κ=1/5. The [numerical record](direct-primal-numerics/README.md) includes positive-real-weight discovery, 1250-digit refinement, actual integer rounding, exact CSV candidates, and 4096-bit Arb verification. Both candidates have 36 distinct signed-spin primary points. All 18 selected equations have absolute reduced residual below 10⁻¹⁸. At the unsampled point 1/2+6i/5, the same verifier proves residual larger than 10¹¹⁵ for both. This is strong finite-instance evidence accompanied by a certified failure of full modularity, not an existence claim for κ=1/5.

Root read all three scripts and independently replayed the strengthened certificate after the exact 18-point manifest and unsampled failure check were added. The separate reviewer confirmed the pair convention, rational inputs, gap scalar, all integer multiplicities, and certificate scope. All numerical outputs and proofs have been persisted; no process remains running for this batch.

The next step is to expand and control the **actual crossing** sample set at fixed a, particularly its unsampled off-axis failures, while keeping integer coefficients and absolute-error certificates. A bounded-grid LP failure alone would not exclude the full class. The proved finite-grid hierarchy supplies the exact mathematical standard; the current sparse search is not an implementation or solution of every stage of that hierarchy. Adaptive constraints, thermal tail bounds, and a uniform interpolation bound are concrete possibilities to investigate. Merely repeating the same fitted observations at higher precision no longer addresses the remaining obstacle.

A successful new existence route must control every stage at each fixed sufficiently large a with one threshold depending only on κ, allow the invariant part of the primary transform to vary, retain the unit atom at κa, and meet the forced high-energy range. Closedness permits dense-a constructions; it does not repair a sparse central-charge sequence or nonuniform stage thresholds.
