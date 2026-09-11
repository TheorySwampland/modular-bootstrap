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
