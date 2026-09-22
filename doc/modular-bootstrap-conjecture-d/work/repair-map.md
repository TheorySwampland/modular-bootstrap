# Repair source map

Historical mapping for the inherited lean-2 construction, retained as the integer model in Sections 3–8. Current declaration locations are regenerated against the pinned lean-3 baseline in [decl-map.json](decl-map.json); the new Theorem 2.2 construction is mapped in [lean3-gap-family-map.md](lean3-gap-family-map.md).

The mathematical baseline is `research/modular-bootstrap-conjecture-d-lean-2/output`, source tree `858df9cafa60a43a5740cb17098335d88c921cba` supplied by the parent session, with relevant commit `11f69ee`.
This map records source reading and declaration correspondence, not an independent Lean build or axiom audit.
Every declaration in the two section files was statically located in the baseline, including its namespace.

## Main correspondence

Paths below are relative to `output/ConjectureD/Analytic/`; full declaration names appear in the TeX `\lean` metadata.

| TeX label | Actual source | Main mathematical correspondence |
|---|---|---|
| `lem:repair-completion` | `Poincare/Fourier/PoincareCorrectedSignedFourier.lean`; `Poincare/Fourier/PoincareSignedOutputMeasure.lean` | Literal corrected finite seed, spatial constant `12 m_g / sqrt 2`, direct signed input plus ordinary density plus threshold atom. |
| `lem:repair-inverse` | `Kernel/FullKernelInverse.lean`; `Kernel/FullKernelCoercivity.lean`; `Kernel/FullKernelCoercivityBound.lean` | Actual positive compression, quarter-power response estimate, exponential coercivity, bounded inverse. |
| `lem:repair-finite-inverse` | `Kernel/FullKernelInverseSmoothing.lean`; `Kernel/FullKernelInverseSignedMeasure.lean` | `u = r - R_B u` supplies ordinary L¹; actual inverse measure and exact atomlessness. |
| `lem:repair-anchor` | `Kernel/FullKernelScalarAnchorResponse.lean`; `Kernel/FullKernelScalarAnchorPhysicalBound.lean`; `Poincare/Repair/PoincareLocalAnchorNormalization.lean` | Entire scalar inverse threshold response, square-mass lower bound, ordinary pairing gives threshold mass one. |
| `lem:repair-local` | `Poincare/Repair/PoincareCanonicalLocalRepair.lean` | Canonical input `ν - μ + a(μ) θ`, exact low-energy output, preservation of all input atoms and negative-energy vacuum. |
| `lem:repair-exterior` | `Poincare/Repair/PoincareExteriorReconstruction.lean`; `Poincare/Repair/PoincareExteriorKernelBound.lean`; `Poincare/Repair/PoincareExteriorEstimate.lean` | Entire input-coordinate kernel, full anchor numerator including direct high-band density, exact `4π r sqrt e` exponential, geometric moment remainder. |

## Analytic correspondence

| TeX label or argument | Actual source | Proof mechanism retained |
|---|---|---|
| `lem:analysis-continuation` | `Poincare/Continuation/PoincareCompactContinuation.lean`; `Poincare/Seed/PoincareEnergyContinuation.lean`; `Poincare/Seed/PoincareEnergyIdentification.lean` | Weighted residual resolvent plus high-cusp term; compact-observation analytic continuation; entire energy difference. |
| Threshold denominator | `Cusp/Schur/CuspSchurDenominator.lean`; `Cusp/Schur/CuspSchurThreshold.lean` | At κ = 0: `-π/12 - <1,G1>/16 - 1/4`, strictly negative by constrained response positivity. |
| Constrained geometric estimate | `Cusp/MeanZero/CuspMeanZeroGap.lean` | Mass ≤ 5/2 times Dirichlet energy on the actual constrained form space. The prose explains cusp, trace, and lower-region decomposition; it does not reproduce every Sobolev trace calculation. |
| `lem:analysis-kernel-bound` | `Kernel/FullKernel.lean`; `Poincare/Arithmetic/PoincareCentralBaseBound.lean`; `Poincare/Arithmetic/PoincareCentralJointBound.lean` | Actual spin-one zero-energy seed; frequency height `1/(1+|j|)`; central quotient bound and continued finite Selberg identity. |
| `lem:analysis-spatial-positive` | `Spatial/SpatialOrbitPositive.lean`; `Spatial/SpatialOrbitMeanZeroContinuation.lean`; `Spatial/SpatialOrbitPointGram.lean`; `Modular/ModularQuarterGap.lean` | Commuting positive resolvent factors and strong approximate identity, then mean-zero continuation, normalized neighborhood tests and threshold limit. No alternate Selberg spectral-multiplier proof is substituted. |
| `lem:analysis-energy-positive` | `Spatial/SpatialOrbitLaplaceContinuation.lean`; `Spatial/SpatialLaplaceEnergyPairing.lean`; `Kernel/FullKernelPositivity.lean` | Same-parameter spatial/Poincaré identity, adjacent-height differences, ordinary positive-kernel Gram pairing, controlled weighted polynomial density. |
| `lem:analysis-propagation` | `Foundation/Propagation.lean` | Disk radius 16384, actual Taylor polynomial, polynomial extrapolation, balancing `64^n δ` and `A 64^-n`. |
| Ordinary inverse | `Foundation/CoerciveOperatorInverse.lean` | Coercivity gives bounded invertibility through the Hilbert-space theorem. The prose gives the equivalent self-adjoint closed-range proof; no unused Neumann-series construction is presented. |
| Sharp exterior coefficient | `Kernel/FullKernelInputColumnStripCoefficient.lean`; `Poincare/Repair/PoincareExteriorKernel.lean`; `Poincare/Repair/PoincareExteriorKernelBound.lean` | Real input center enters polynomially, imaginary radius enters through `4π r sqrt e`; all low-band polynomial losses are absorbed in `exp(CB)`. |

## Convention

* `R` and `s` remain available for the construction's initial integer parameters. The analytic continuation parameter is `σ`; the corrected kernel is `\mathcal R`.
* The source continuation coordinate is `κ = σ - 1/2`; its threshold is zero.
* The Hilbert band is genuinely open: `|J| < E < B`. Exact ordinary output below the cutoff includes original edge atoms separately and uses `E < B`, never an asserted closed upper endpoint.
* The reference measure is `dE / sqrt(E²-J²)` on the open physical cone. A numerator and its ordinary density measure are distinguished throughout.
* Compact signed inputs may contain atoms. Hilbert vectors and the inverse correction do not acquire atoms.
* The continuous scalar correction has direct support on `[2B,3B]`; it is signed, with threshold mass one after low-band inversion.
* The exterior moment coordinate is `sqrt(E-|J|)`, and original total variation is preserved by this injective change of variable.
* Output signed measure formulas are local or thermally tilted; no finite unweighted total mass of the complete exterior output is claimed.
