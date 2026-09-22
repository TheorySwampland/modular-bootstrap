# Complete operator and spectral direction

The physical-window and optimizer batch was committed as `ec07e14`. This batch adds two independently reviewed results that address the full shell rather than a selected finite moment list. The active research goal remains unchanged.

## Established result

* [Full operator compression](../output/operator-compression.md) uses the inherited entire row estimates with the scalar vanishing factor restored. At every prescribed exponential accuracy, a Taylor degree O(a) on O(a) spin rows gives rank O(a²). Symmetrization and a resolvent estimate control the full inverse while retaining the identity complement.
* The scalar threshold coefficient is not a Hilbert vector. The proof instead approximates its bounded composition with the smoothing kernel. This gives uniform energy and threshold errors over the entire reserve box. An exact finite-coefficient clipped equation describes the proxy optimizer; strict margins permit correction to the true threshold with a certified total-energy bound. A relaxed threshold slab gives the complementary lower certificate. The [review](operator-compression-review.md) checks every domain, rank, and correction step.
* [Concentration comparison](../output/concentration-transfer.md) proves the full shell has at most O(a²) eigenvalues below any threshold at most 1/2, using the raw finite-rank estimate and a compensated-lift min–max argument. An independent Hilbert–Schmidt bound supplies a weaker fallback. The [review](concentration-review.md) also checks the primary prolate literature and the limits of its transfer to the full arithmetic kernel.

No bad-mode count identifies the source projections or proves they can be canceled within the pointwise reserve. No canonical point evaluator or certified finite optimizer is supplied by these abstract reductions. The exact full-spectrum κ bracket remains unchanged.

## Concurrent input maintenance

A concurrent lean-2 documentation task removed its old `output/THEOREM.md` and reorganized its human review and build guides. Read-only inspection showed that the public theorem declarations and their mathematical assumptions were unchanged; the only change in `Counterexample.lean` was its documentation pointer. This unit's three live references now point directly to that stable public theorem source. No file of the other unit was modified or staged by this task.

## Next quantitative step

One active derivation seeks a direct bound on the exact physical growing-order moment dual using Bessel recurrences and a positive Stieltjes representation, bypassing the unresolved full determinant positivity. A separate derivation studies the source and energy exponents of growing-order compact windows, where fixed-order tail constants are inadequate. Their comparison should determine how many actual moments must be controlled before a candidate can affect the complete energy budget.

The finite-coefficient full-operator formulation also remains available for a source-specific variational bound. Completion still requires a feasible construction or a matching bound for the original admissible spectral class, with endpoint scope clearly resolved or limited by a genuine stated constraint.
