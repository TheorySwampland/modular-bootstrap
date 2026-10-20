# Research log

## 2026-10-20: initial exploration

The root `ENTRY.md` and both input documents were read in full. The working tree was initially clean at `5803a1d`. The cited prior research summaries were consulted as research records, with their assumptions retained. No input file, repository instruction, or other research unit was modified. The task is the full sharp limsup problem, not optimization of a particular sufficient construction.

Parallel routes investigated universal upper bounds, integrality transfer, and charge-changing constructions. The root route developed uniform approximate crossing. Many standard proposals were already covered by the cited prior work; those were treated as inherited obstacles rather than new results. Independent review was kept minimal as required by the entry.

New record:

* [Compact charge window and finite repair obstruction](integrality-transfer.md): a finite integral approximation criterion with charge varying inside a compact window; impossibility of positivity-preserving finite repair of arbitrary discrete real spectra.
* [Relative crossing](relative-crossing.md): uniform exponentially small relative crossing on a two-dimensional patch for positive finite integral spectra with gap slope tending to $1/8$, above the exact universal bound.
* [Logarithmic derivative barrier](upper-bound.md): exact integral finite-jet feasibility through order $(\log a)/40$, uniform in sufficiently large real $a$.
* [Reduced-Hecke normal form and vacuum charge lift](construction-route.md): no new charge from finite signed reduced-Hecke combinations; a distinct conditional charge-lift route with a necessary denominator cost.

The relative-crossing constants were checked with exact rational arithmetic: the nonzero translate exponent is below $0.506$, $1.485-\sqrt2>0.07$, and the resulting exponent exceeds $0.4$. Proofs are analytic; no claim is made that exponentially many rounded nodes were enumerated. The new deductions await separate independent review.

Targeted literature searches found the cited HMR analytic bound and the 2026 numerical primal work, but supplied no matching theorem used in this batch. The input hierarchy remains authoritative; search absence is not taken as a proof of open status. A primary source consulted for the Hecke formula is linked in its note.

The exact objective remains unresolved, and the goal stays active. In particular, there is no newly constructed member of $\mathcal U_c$ and no improvement to the unconditional interval $1/12<\gamma_{\mathbb Z}\le0.116837$.

## 2026-10-20: linear-order synthesis

The initial record was committed as `f922c11`. Combining the relative-crossing construction with the derivative route exposed a stronger mechanism: the positive reference approximates the S-vacuum exponentially well on a fixed complex temperature neighborhood. Cauchy's formula preserves this small moment error through linear degree, avoiding the Gaussian approximation error that restricted the first proof to logarithmic degree.

The [moment-reserve theorem](moment-reserve.md) supplies a positive correction on integer spin rows. Carving a constant thermal density and replacing it by a positive Gauss–Legendre rule leaves explicit movable anchors. Its inverse moment matrix costs only $e^{O(N)}$. The [linear-order theorem](linear-jet.md) uses these anchors to absorb the moment discrepancy, then rounds a finite positive quadrature to integer multiplicities and restores the exact moments with exponentially small energy shifts.

At $\kappa=1/2$, the resulting finite spectra satisfy all total-order S derivatives through $\lfloor a/50\rfloor$, with exact unit scalar gap, positivity, integer spins, uncensored support and cutoff $4a$. This gives a full self-dual-jet obstruction at order proportional to $c$, stronger than the initial logarithmic result. For every fixed $\kappa<1$, a positive proportionality constant follows by choosing smaller neighborhoods and core parameters. The gap slope $1/8$ in the explicit case is still excluded for exact modular spectra.

A Cauchy remainder argument also gives the same spectra relative crossing error at most $e^{-a/100}$ on $|x|,|y-1|\le10^{-5}$. This combines exact linear-order jets and a whole-patch exponential estimate in one construction, rather than two separate examples.

The root integration checked the interfaces between the complex error, normalized versus unnormalized thermal reserve, Gaussian anchor, and fixed-spin energy-shift Jacobian. The executed [rational constant check](verify-constant.py) establishes a cutoff error exponent above $0.44$, a reserve and frame loss below $0.249$, inverse-Jacobian loss below $0.12$, and rounding error exponent above $9.24$. Local documentation links and whitespace were checked. These checks do not constitute independent review of the new analytic proofs, and no finite positive spectrum was numerically enumerated.

The strongest bound on $\gamma_{\mathbb Z}$ is unchanged. The next substantial progress must supply an exactly modular infinite spectrum at a better slope or a sharper universal exclusion; further finite feasibility alone cannot substitute for either requirement. The compact charge-window criterion and signed-vacuum lift remain concrete unresolved construction targets.
