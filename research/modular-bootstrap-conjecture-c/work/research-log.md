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
