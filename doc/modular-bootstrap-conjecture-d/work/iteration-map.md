# Iteration and limit source map

Historical mapping for the inherited lean-2 construction, retained as the integer model in Sections 3–8. Current declaration locations are regenerated against the pinned lean-3 baseline in [decl-map.json](decl-map.json); the new Theorem 2.2 construction is mapped in [lean3-gap-family-map.md](lean3-gap-family-map.md).

The source baseline is the current `research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD` tree inspected for this document. This note records the source-to-exposition mapping for `parameter.tex`, `iteration.tex`, and `limit.tex`. It is not a new Lean audit or a replacement for the baseline's audit result. No Lean source was changed and no Lean build was run by this drafting task.

## Parameter

| Exposition | Source | Mathematical content retained |
| --- | --- | --- |
| Integer family and initial scale | `Construction/InitialParameter.lean` | `exists_initialParameter_radius`, `initialParameter_sqrt_aU`, `initialParameter_negative_exponent_le`, `initialParameter_scaled_repairBand_le`; fixed `M=R*s^2`, then all later `n`. |
| Initial logarithmic gain | `Construction/InitialRepairLogGain.lean` | `initialRepairRatio = s/(100*sqrt 2)`; its logarithm eventually dominates all previously fixed exponential costs. |
| Equation `eq:initial-budget-majorant` | `Construction/InitialReferenceRepairBudgetParameter.lean` | The actual majorant has polynomial degree eleven and already includes the cell variation bound and the finite row count. Its compact-mass coefficient and exponent depend on the previously fixed `R`, not on the later `s,n`. |
| Initial normalized error `1/8` | `Construction/InitialReferenceRepairBudget.lean`, `Construction/CanonicalScheduledRepairState.lean` | `sum_abs_initialReferenceRepairExterior_indicator_le_budget` plus the parameter choice; the current unprocessed density starts within `5/8` of the vacuum envelope. |
| Uniform tail moment existence | `Construction/TailReserve.lean`, `Construction/TailCellSelection.lean` | The text refers to `lem:quad-tail` rather than duplicating its proof. The ratio `T/a=R0/M` is fixed, and the single threshold covers unbounded `L`. |
| `lem:tail-cell-budget` | `Construction/CanonicalTailRepairBudget.lean`, `Construction/CanonicalTailParameterConstant.lean`, `Construction/CanonicalTailParameter.lean` | `TailCell.exteriorNumerator_le_slotBudget`, `canonicalTailMomentMultiplier_budget`, `exists_canonical_scheduled_tail_cell`; complete exterior output, all physical output spins, no upper output-energy restriction. |
| `lem:parameter-choice` | `Construction/CanonicalTailParameterChoice.lean` | `exists_canonical_common_parameter` instantiates all actual initial cells and the common tail threshold. The tail multiplier is fixed independently of `R,s`. |

The constants called `A_R`, `C_R`, `C`, and `C_*` in the prose abbreviate fixed positive coefficients from these source estimates. They are not additional hypotheses or parameters chosen after `n`. The residual bound `12 exp(4 pi (a+L))` is the literal bound in `TailCell.variation_le` and the canonical selected-cell theorem.

## Finite iteration

| Exposition | Source | Mathematical content retained |
| --- | --- | --- |
| State and cleared continuum | `Construction/FiniteRepairState.lean`, `Construction/FiniteRepairStateOutput.lean` | Separate row fronts, permanent unit-node list, continuum numerator, and finite complete-repair history; marker remains a separate atom. The exact identity is for ordinary thermally weighted signed measures. |
| Initial front | `Construction/CanonicalInitialRepairState.lean`, `Construction/CanonicalInitialRepairStateGeometry.lean` | Front equals the selected initial endpoint for `abs J <= T`, and `abs J` otherwise. Initial atoms lie below `U+1`. |
| Literal row order | `Construction/LayerSchedule.lean` | `layerSlots m` visits `-m,-m,...,m,m`; length exactly `4*m+2`. |
| Actual update | `Construction/CanonicalTailStep.lean`, `Construction/TailCellStateUpdate.lean` | Uses the same selected cell for the appended atom list and the complete modular repair. If the front has already reached `m+1`, the slot is skipped. |
| Activation and error | `Construction/CanonicalTailRecurrenceEnvelope.lean`, `Construction/CanonicalTailRecurrenceFrontier.lean` | Finite-prefix induction establishes the envelope before activation; the formal definition is total with an identity branch for invalid cells, and the reached active cells are then proved valid. The human proof presents the resulting ordinary induction without exposing this implementation detail. |
| `lem:finite-stage-invariant` | `Construction/CanonicalScheduledRepairState.lean`, `Construction/LayerScheduleRecurrence.lean` | `canonicalScheduledRepairState_spec`, `canonicalTailPartialState_error_le`, and `executeLayer_invariant`. The envelope only applies on the unprocessed region. |
| Exact budget | `Layer.lean`, `Construction/LayerSchedule.lean`, `Construction/LayerBudgetTail.lean` | Slot budget `1/(512*(2*m+1)*(m+1)*(m+2))`; total layer budget telescopes. The bound `5/8+1/256=161/256<1` closes the induction. |

The text treats cell continuum on open intervals and nodes on closed intervals. Ordinary continuum densities give zero mass to shared endpoints; retained atoms are never included in the continuum subtraction. The repair is added exactly once. Its complete low-band output already equals the atom-minus-continuum residual.

## Limit

| Exposition | Source | Mathematical content retained |
| --- | --- | --- |
| `lem:permanent-spectrum` | `Construction/PermanentSpectrumData.lean`, `Construction/CanonicalPermanentSpectrumData.lean` | Marker plus finite initial block plus finite layer blocks. Layer-`m` nodes satisfy `m <= E < m+2`. Local finiteness holds before regrouping; repeated coordinates have finite positive natural multiplicity. |
| `lem:thermal-envelope` | `Construction/ThermalEnvelopeBound.lean`, `Construction/ThermalEnvelope.lean` | Dominating numerator `vacuumLeading + exp(7 sqrt(a E))`, restricted above both `T` and the physical spin edge, and its all-spin thermal integrability. |
| Thermal proof exposition | Same envelope theorem | The manuscript gives a direct change of variables `u=sqrt(E^2-J^2)` after inserting the harmless factor `E>=1`; this yields a geometric spin bound. It proves the same statement, without reproducing the source's lower-level integral lemmas. |
| `lem:thermal-node-sum` | `Construction/ThermalEnvelopeNode.lean`, `Construction/CanonicalTailThermal.lean`, `Construction/CanonicalPermanentSpectrumData.lean` | Integer total mass and cell width at most one give the factor `exp(t)`. Disjoint cell interiors permit summing the common positive envelope. No pointwise positivity assumption on a current cell is introduced. |
| Thermal residual bound | `Construction/ThermalEnvelopeVariation.lean`, `Construction/ThermalEnvelopeCell.lean` | Weighted total variation bounded by node mass plus absolute continuum mass, yielding `(1+exp(t))` times the cell envelope integral. |
| `lem:modular-limit` | `Construction/PermanentSpectrumRemainderStateEndpoint.lean`, `Construction/PermanentSpectrumCharacter.lean` | `repairState_seed_eq_prefix_add_tail`, `repairState_remainder_norm_le`, `tendsto_reducedNumerator_of_repairState`, and `reducedNumerator_nodeSpectrum_eq_pointSeed_tsum`. |
| `thm:constructed-spectrum` | `Construction/CanonicalCounterexample.lean`, `Convergence.lean` | Actual complete histories converge to the character numerator of the same permanent spectrum; eta's invariant denominator gives both S and T invariance. The attained gap is exactly `a+b`. |
| Main family proof | `Construction/CanonicalCounterexample.lean` | `canonical_markerFamilyExists` obtains one fixed `M>100` and actual admissible spectra at every sufficiently large natural scale. |

The important source-route distinction is that the current endpoint proves convergence from the exact finite-stage decomposition

`complete modular history = same permanent atom prefix + remaining continuum`.

The continuum fronts escape and the single positive thermal envelope makes that remainder vanish. The manuscript follows this actual route, rather than relying on an independently postulated infinite correction sum. It retains each complete modular output, including the contributions needed to cancel threshold terms, and does not interchange an uncontrolled infinite sum of bare seeds or separated anchor coefficients.

The statement that all nonvacuum weights satisfy `h,hbar >= a/2` is retained. The marker at `(b,0)` supplies equality in the first-dimension formula, not merely a lower bound. The resulting partition function is a torus-bootstrap spectrum; no operator-product or full-CFT existence claim is added here.

## Check

All 21 distinct Lean declaration references in these three sections were found in the current source tree by read-only inspection. The section uses no new formalization and asserts no new axiom-audit result. LaTeX compilation and cross-document checking are performed by the document integrator.
