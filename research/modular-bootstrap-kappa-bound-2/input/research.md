# Research baseline

Reviewed against the reference repository on 2026-09-29. The figures below have different proof status and scope.

## Current bound

| Result | Scope and evidence |
| --- | --- |
| $\kappa_*\ge0.142351$ | Latest conditional existence result, covering every fixed $0<\kappa\le0.142351$, every sufficiently large real $a$, and exact gap. Retains P1–P4. |
| $\kappa_*\le0.411209376108679\ldots$ | The published HMR Virasoro large-$c$ gap coefficient $\mu_V=0.117600781342389\ldots$ gives $12\mu_V-1$. This is an applicable published benchmark, not a claim of literature-wide optimality. |
| $\kappa_*\le0.402044$ | Consequence **if the reference repository's reported round-21 theorem is valid**: $\Delta_1<0.116837c$ uniformly at large real $c$ in the larger positive thermal-measure class. The full kernel, contour and spectral-interchange argument has not been independently audited. |
| $0.142351664446740\ldots$ at $q=12.56656$; $0.142355955194669\ldots$ over $q\ge4\pi$ | Ceilings for two specified strict harmonic-envelope criteria. These are method limitations, not upper bounds on $\kappa_*$ or attained endpoints. |

The [September 28 assessment](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md) states P1–P4 as canonical completion/spectral identities/MWK estimates; the shaped positive compression, inverse, anchor and full exterior estimates; quantitative integer moment matching; and the complete rectangular/scalar-anchor short-cell repair estimates. Its 61 main checks, exact coefficient replay and 14 barrier checks were reproduced, but the complete analytic existence chain was not independently reproved. Earlier hard-gap moment matching at $\kappa=0.1$ lacked a full exterior estimate and is not itself an existence theorem.

The improved lower bound uses weighted compensation, distributed polynomial zeros, correlated Cauchy estimates and finite Fourier cancellation. It changes the initialization and its estimates while retaining the underlying inverse/anchor. See the [latest finite construction and barrier report](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md).

For upper bounds, [HMR §7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) supplies the published benchmark. [Round 21](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-c/round-21.md) supersedes the round-19 coefficient still cited in the September 28 Kappa assessment. Rounds 22–24 leave $0.116837$ unchanged. [Round 24](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-c/round-24.md) instead reports an angular exclusion near $c=12$; it is not a new large-$c$ bound. Round 25 is a continuation prompt, with no new result recorded at the pinned revision.

## Previous unit

[Batch 3.0](../../modular-bootstrap-kappa-bound/README.md) is complete as a research run. Its [result report](../../modular-bootstrap-kappa-bound/output/RESULT.md) retains extensive work on the existing modular repair mechanism, without determining the optimal range across all constructions.

Useful results include the exact exponential inverse rate $8\pi$ and the necessary coefficient $q\ge4\pi$ for its uniform polynomial-exterior repair estimate, full $S/T$ relative-repair duality, growing-order physical moment matching, thermal/angular witnesses and finite-spin Gram estimates. These results retain their listed canonical analytic premises and their specified objects and norms. The complete inverse-energy, threshold and all-spin cancellation estimates needed for a better existence range remained open.

| Reusable input | Potential relevance |
| --- | --- |
| [Inverse rate](../../modular-bootstrap-kappa-bound/output/inverse-rate.md) | Identifies the sharp cost of the inherited operator and why merely lowering its uniform coefficient is insufficient. |
| [Relative duality](../../modular-bootstrap-kappa-bound/output/relative-duality.md) | Supplies exact modular witness formulations; inspect whether a chosen witness extends beyond the original repair class. |
| [Constrained frame transfer](../../modular-bootstrap-kappa-bound/output/constrained-frame-transfer.md) | Records the operator and spectral-span issue left by moment matching. |
| [Fixed-spin Gram estimate](../../modular-bootstrap-kappa-bound/output/fixed-spin-gram.md) | Provides controlled finite-spin algebra, without a uniform full-spin conclusion. |

The old unit used a construction-class supremum over an unbounded central-charge subsequence with a gap inequality, and wrote $E$ for the shifted energy. This unit instead uses [the all-real-parameter, exact-gap definition](statement.md) and $\widehat E$. Old results must be translated before making claims about the new $\kappa_*$. Reuse whichever arguments help; replaying the entire old investigation is not a prerequisite for new research.
