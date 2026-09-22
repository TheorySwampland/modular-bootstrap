# Exploration delivery audit

**Historical status, superseded on 2026-09-22:** Owner challenged the decision to stop. This audit records the earlier delivery check but does not establish completion of the continuing exploration. The unrestricted optimum is unresolved, no explicit resource limit was reached, and the promising relative-error routes require further work. Current state is in [STATUS.md](STATUS.md).

Date: 2026-09-22. This audit checks the original [entry](../ENTRY.md), not a replacement objective. The research optimum itself remains open. The entry explicitly permits delivery of proved effective necessary conditions or bounds together with the remaining gap when an optimal value cannot be determined.

## Requirement

| Entry requirement | Current authoritative evidence | Assessment |
| --- | --- | --- |
| Read the root entry in full and use the problem's definitions | Initial full tool read; [status](STATUS.md); full definition and quantifier in [RESULT.md](../output/RESULT.md) | Satisfied. |
| Study fixed positive κ before an unbounded charge family | Report separates fixed κ, fixed geometry, and subsequent large integer K or n; never substitutes fixed b | Satisfied. |
| Retain every full spectral condition | [Feasibility audit](feasibility-audit.md) maps vacuum, weights, integer spin/multiplicity, purity, local finiteness, thermal convergence and full modularity; report restates the contract | Satisfied within each clearly identified construction dependency. |
| Seek feasible range, bound, mechanism and endpoint behavior | Inherited golden range is distinguished from new sharp inverse/uniform/source-energy results and universal upper cap; [rate proof](../output/rate.md) proves failure of the unchanged endpoint certificate | Proved necessary-bound fallback achieved; unrestricted optimum and spectral endpoints explicitly unresolved. |
| Specify construction freedom and upper-bound scope | [RESULT.md](../output/RESULT.md) distinguishes full torus class, optimized MWK family, fixed shaped operator, source, and polynomial norm | Satisfied; no operator bound is asserted as a universal golden spectral ceiling. |
| Place mathematical argument and needed calculations in output | `RESULT.md`, `inverse-rate.md`, `rate.md`, `universal-bound.md`, `thermal-bound.md`, both programs and both JSON results | Satisfied. |
| State proofs and dependencies | Canonical/Gram/inverse premises enumerated; HMR theorem is a versioned external dependency; numerical evidence is separated from analysis | Satisfied. |
| Preserve computational source, parameters, reproducible result and evidence limits | Exact rational checker has ten passing checks and matching saved JSON; pinned mpmath 1.3.0 at 80 digits has 24 passing normalization checks; [replay](replay/README.md) records 228 historical arithmetic checks | Satisfied. No spectral enumeration is claimed or required for the proofs delivered. |
| Independently review important judgments | [inverse-review.md](inverse-review.md), [rate-review.md](rate-review.md), [universal-review.md](universal-review.md); separate direct review of thermal and interval arguments | Satisfied. The final canonical audit also caught and corrected four complement-symbol regressions from a parameter rename. |
| Preserve useful failed route and next gap | Historical route notes plus status explain why q near 2π is ruled out in this norm, fixed derivative orders do not improve the relative exponent, and algebraic witness tails fail the critical weighted pairing | Satisfied. |
| No Lean formalization; other units read-only | Changed paths are confined to this unit; no Lean build or other-unit modification performed | Satisfied. |
| Do not modify AGENTS.md; account for concurrent work in commits | Exact scoped paths staged and committed with `--only`; the two pre-existing lean-2 work files remain outside the index and commits | Satisfied. |

## Final verification

The final direct rerun of `output/verify-rate.py` reproduces the stored JSON exactly and passes all ten checks. The final direct rerun of `output/verify-window.py` exits zero with all 24 comparisons below its recorded tolerance. Historical verifier logs retain their successful 124, 44, and 60 comparison counts.

All local links in the 16 output, work, and root navigation documents existing before this audit resolve. The canonical inverse proof has consecutive unique equation tags 1–43. The four Ω-complement symbols remain complements, while λ is used only for the Bessel cutoff parameter. `git diff --check` is clean. Mathematical review supports equation (43)'s exact inverse-energy rate because the upper-estimate geometry changes neither the source h nor the operator P.

Completion here means delivery of the entry's expressly permitted research outcome: new proved effective necessary bounds, complete supporting arguments and computations, independent review, and a concrete continuation gap. It does not mean the optimal κ or endpoint question has been solved.
