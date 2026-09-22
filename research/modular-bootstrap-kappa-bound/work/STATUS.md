# Research status

## Scope

The root [entry](../ENTRY.md), [problem](../input/statement.md), [background](../input/research.md), [source guide](../input/README.md), and [tool guide](../MATH-TOOL.md) were read in full on 2026-09-22. The task concerns a fixed positive κ before an unbounded central-charge family is chosen. Every claimed feasible family must satisfy the complete pure torus spectrum contract. This unit does not undertake Lean formalization.

The initial repository commit was `bdf2804`. Concurrent untracked files were present under `research/modular-bootstrap-conjecture-d-lean-2/work/`; those files and that unit are outside this task's write and commit scope.

## Route

* Audit the golden sufficient range and endpoint against the full construction, especially the new shaped protection region and the exact first scalar marker.
* Investigate source-specific repair costs independently of the norm of the complete inverse.
* Audit the all-spin thermal null-vector obstruction and investigate optimization over its higher-order family.
* Establish precisely applicable universal spectral upper bounds, separating published analytic results from numerical extrapolation.
* Independently derive a basic thermal upper bound and build reproducible checks for new algebraic rate calculations.

Each route has a separate working note. Important new claims will receive an independent review before they enter `output/`. Published or imported analysis and finite arithmetic certificates will retain distinct dependency labels.

## Evidence

The accepted existence input is the current lean-2 public theorem: one fixed integer M > 100 gives exact gap (M + 1)n at c = 12Mn + 1 for every sufficiently large n. Its existence is an input, not a new theorem of this unit. The golden sufficient interval is a separate quantitative construction whose changed estimates must be audited; the imported verifier does not certify its analytic premises.

No new feasible parameter, optimal supremum, or endpoint attainment has yet been established in this unit. The initial task state has no `output/` artifact. Route notes and computations will be promoted only with their scope and proof dependencies stated.

## Commit policy

Commits stage explicitly named paths inside this unit. Before committing, inspect both worktree and index so that concurrent work is not included. No repository-wide staging, reset, cleanup, or changes to `AGENTS.md` are authorized by this exploration.
