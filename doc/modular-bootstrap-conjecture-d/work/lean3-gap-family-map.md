# Gap-family exposition source map

This note maps `blueprint/src/section/gap-family.tex` and its Chinese translation to the accepted `research/modular-bootstrap-conjecture-d-lean-3/output` at commit `ca7e442`. It concerns upstream Theorem 2.2 only. The independent accepted review is `sidecar/modular-bootstrap-conjecture-d-lean-3-review.md`; the mathematical contract is expanded in the accepted output's `HUMAN-REVIEW.md`. This drafting task read those conclusions and did not rerun the Lean audit, build, or kernel replay.

## Real parameter

| Exposition | Accepted source | Retained point |
| --- | --- | --- |
| Exact charge sequence | `GapFamilyContract.lean` | `gapFamilyShift K = 100*K/31` and `gapFamilyCharge K = 12*gapFamilyShift K+1`; no rounding or divisibility subsequence. |
| Initial scale and floor | `Construction/ProportionalParameter.lean` | `proportionalDegree = floor(a/s)` and `proportionalCutoff = a/s²`. For `a/s >= 2`, the floor lies between `a/(2s)` and `a/s`; the repair-band cost is at most `12*k/s`. |
| First integer layer | `Construction/RealLayerStart.lean` | `T=floor(R0*b)>b` for `R0>3,b>=1`, and `T >= (R0*kappa/2)*a`. The latter is the positive-ray bound used by the actual tail-cell construction. |
| Tail moment degree | `Construction/RealTailMomentSchedule.lean`, `Construction/RealTailCell.lean` | The fixed multiplier times `ceil(a)+m+1` preserves exponential cancellation and is at most linear in `a+L`. One large-charge threshold works for all cells above any fixed positive ray. |
| Ordered constants | `Construction/ProportionalInitialData.lean` | Fixed `R,s` precede every real `kappa` in `0<kappa<1/(4*R*s²)`. Only the eventual index threshold depends on `kappa`. |
| Uniform logarithmic gain | `Construction/RealInitialCellMass.lean`, `Construction/ProportionalInitialRepair.lean`, `Construction/ProportionalInitialBudget.lean` | The compact-mass coefficient can depend on `Q=U/b`, while its exponential rate is bounded independently of `Q`. This permits fixing `s` before `kappa`; total initial error is at most `H_a/8`, including the finite row count. |

## First primary and modular limit

| Exposition | Accepted source | Retained point |
| --- | --- | --- |
| Strict initial nodes | `Construction/RealInitialStateGeometry.lean` | Every actual initial node is strictly above `max(b,abs J)` and below its selected right endpoint. This uses the strict interior quadrature theorem, not an after-the-fact perturbation. |
| Strict tail separation | `Construction/RealPermanentSpectrumGeometry.lean` | Each node emitted in layer `m` has `m<=E<m+2`; `delta<T` excludes the marker energy from every later layer. |
| Unit first-state multiplicity | `NodeFirstPrimary.lean`, `Construction/PermanentSpectrumFirstPrimary.lean` | The actual occurrence fiber at the marker's conformal weights is a singleton. Multiplicity is its cardinality, not a newly assigned value. |
| Finite initial endpoint | `Construction/RealInitialConstructionEndpoint.lean` | The selected initial cells give the same finite state's output identity, strict node bounds, cleared continuum, front bound and `5H_a/8` error. |
| Actual infinite construction | `Construction/RealTailData.lean`, `Construction/RealConstructionEndpoint.lean` | The proved cells and error estimates populate the local recurrence. Actual permanent prefixes, thermal summability and escaping continuum establish full admissibility for that same spectrum. |
| Proportional endpoint | `Construction/ProportionalSpectrum.lean` | `exists_spectrum_of_marker_initial_cells` discharges the complete finite reference and tail hypotheses; `proportionalGapFamilyExists` closes all thresholds on the exact sequence. |

## Fixed gap and zero endpoint

| Exposition | Accepted source | Retained point |
| --- | --- | --- |
| Ordinary signed transfer | `Construction/FixedCutoffMarkerTransfer.lean` | Input is `Dirac(delta)-Dirac(b)` for positive `delta`, and `-Dirac(b)` at zero. Its variation is at most two, and its threshold mass is exactly one only at zero. |
| Actual modular repair | `Construction/FixedCutoffMarkerRepair.lean` | Repair at `2b` retains the input's threshold functional. The general formula follows from the inverse plus normalized anchor even when the input has nonzero mass. |
| Full density identity | `Construction/FixedCutoffReferenceDensity.lean` | The output is exactly the marker plus the actual continuum, including the anchor band `[4b,6b]`. There is no missing atom at the gluing boundary `2b`, and the continuum vanishes below the clearing cutoff. |
| Direct zero construction | `Construction/FixedCutoffReference.lean` | The zero-gap scalar thermal singleton has mass one without taking `delta` to zero. The same complete Fourier–Laplace output equals the actual modular reference. |
| Uniform reference control | `Construction/FixedCutoffReferenceExteriorBound.lean`, `Construction/FixedCutoffReferenceDensityMass.lean` | The reference radius and exponential constants can be fixed independently of `delta` in `[0,b]`; they may be larger than those for the proportional reference. |
| Growing clearing cutoff | `Construction/FixedCutoffInitialData.lean`, `Construction/FixedGapSpectrum.lean` | Choose one positive `kappa`, take `b_K=kappa*a_K`, and increase the threshold until the fixed `delta` lies below it. The fixed object is the final gap, not the cleared band. |
| Family selection and limit | `GapFamilyLimit.lean` | Choose each sufficiently large witness and fill the finite prefix arbitrarily. Exact attained-gap identities imply the two limit claims. |

## Check

All 27 distinct `\lean` references in the English section were checked against the declaration index built from the committed source snapshot `ca7e442`, with no missing or ambiguous declaration. Bilingual structural parity and PDF/web checks are performed by the document integration task. No research source was edited.

The section deliberately does not claim the stronger fixed-external-cutoff interface with one threshold for every marker in a prescribed bounded interval, or any entropy statement. Its energy `E` is the paper's shifted energy; cylinder energy is `E-1/12`, so the zero shifted gap has cylinder energy `-1/12` and strictly positive left and right conformal weights.
