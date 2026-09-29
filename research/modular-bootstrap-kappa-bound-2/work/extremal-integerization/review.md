# Independent review

Reviewed on 2026-09-29. The reviewed result is [the extreme-point and transport note](README.md). No computation or numerical experiment is used in its proof.

## Scalar theorem

Agent `/root/convex_formulation` independently checked the signed-homogeneous scalar rigidity argument. The review explicitly required absolute thermal convergence,

\[
\int e^{-2\pi tE}\,d|\nu|<\infty\qquad(t>0),
\]

and a strictly positive gap. Its audit confirmed the following points.

* A modular transformation at the rational cusp \(h/k\) gives height \(1/(k^2t)\); the positive gap then yields the bound \(C_k t^{-1/2}e^{-2\pi b/(k^2t)}\).
* The difference \([F_\nu(it)-\operatorname{Re}F_\nu(1/q+it)]/\sqrt t\) tends to zero. If the nonzero-spin rows are nonnegative, it is a sum of nonnegative terms with factors \(1-\cos(2\pi J/q)\). For each nonzero \(J\), choosing \(q>|J|\) forces that row to vanish.
* The remaining scalar reduced transform is constant by \(S\) invariance at arbitrary real \(x\). Its cold positive-gap decay forces that constant to vanish. Laplace uniqueness applies after one finite exponential tilt.
* Therefore a positive scalar source has a singleton positive crossing fiber even when its mass is infinite or continuous. This does not establish a conclusion for the prescribed vacuum source.

This agent did not audit the final transport extension, and no such review is attributed to it.

## Full note

Agent `/root` independently read the complete note and agreed with the residue-projector estimate, the scalar-fiber theorem, and the extreme transport construction. Its review also identified the actual-target consequence that a nonzero change within any spin residue class must contain both signs.

The transport argument uses disjoint cell interiors, positivity, and a forced nonatomic target marginal. Therefore cell boundaries cannot hide another feasible plan. The product of cell probability spaces is compact, and the displayed uniform thermal tail bound makes the crossing observations continuous. The unique feasible plan is continuous in every unit-mass row, so its extremality does not imply deterministic transport.

The Cardy growth variant retains cells of width at most one and the same summable thermal domination. The counterexample remains an auxiliary crossing source; it is not a fully modular partition function with the required Virasoro vacuum. Following the full reviewer’s suggestion, the introductory premise was changed to “exact full crossing data” to make this distinction explicit.

## Verification and scope

All local Markdown links and inline/display math delimiter pairs were checked. The author also checked the positive-fiber compactness argument, the bounded-density extremality criterion, the closed-face consequence, and the rational-cusp contradiction excluding scalar-only primary solutions for the physical vacuum source.

The note supplies no integer spectrum for the physical source, no all-stage feasible prefix construction, and no new κ bound. It rules out source-independent claims that full crossing, positivity, thermal control, infinite mass, or extreme transport plans automatically enforce integer atoms. The physical source's additional structure remains essential to any constructive argument.
