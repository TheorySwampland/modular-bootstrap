# Conjecture C exploration

The exploration studies the all-spin Virasoro primary gap for the complete discrete integer torus spectrum class specified in [ENTRY.md](ENTRY.md) and the authoritative [source definition](input/source/notes/conjectures/conjectures.tex). Throughout, each chiral central charge is \(c\), so the total central charge is \(2c\).

The target is

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}{c}\le\frac1{12}.
\]

## Status

Research started on 2026-09-11. No complete proof or admissible counterexample has been established by this exploration. An independently reviewed thermal argument derives vacuum dominance from a hypothetical counterexample and controls sublinear-order tails above a padded \(c/3\) cutoff. Consequential new deductions receive an independent review before promotion to the result record.

## Record

* [Input](input/README.md) contains the fixed statement and source snapshots. It is preserved unchanged.
* [Research log](work/research-log.md) records decisions, progress, and the next unresolved question.
* [Thermal control](work/thermal-control.md) gives the exact first-moment identity, uniform vacuum bound, elliptic absolute-mass asymptotic, and quantified tail estimate.
* [Source audit](work/source-audit.md) verifies the applicable published baseline and identifies the missing steps in stronger claims.
* [Angular route](work/analytic-route.md) proves the finite elliptic derivative obstruction and an exact integer witness for the second-order truncation.
* [Construction route](work/construction-route.md) proves eligibility obstructions for products, standard orbifolds, finite character spans, and fixed-normalization continuum limits.
* `work/` contains derivations, source checks, and rejected approaches.
* `output/` will contain the reviewed result and its precise limitations.

## Scope

A positive result must apply to every sufficiently large real \(c\) and every admissible spectrum, without extra parity, twist-gap, sparsity, OPE, or higher-genus hypotheses. A negative result must give a complete admissible sequence at unbounded central charge with a fixed positive excess over \(c/12\). Finite derivative constraints, numerical extrapolation, and continuous spectral densities do not meet either requirement.

No nonidentity chiral primary means each nonvacuum \(h,\bar h>0\); a positive uniform lower bound on twist is an additional condition unless proved from the other assumptions.
