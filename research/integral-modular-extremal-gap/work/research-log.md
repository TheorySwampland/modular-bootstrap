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

## 2026-10-20: universal exclusion and exact modular operation

The preceding synthesis was committed as `a7848bd` and synchronized with the remote. The entry was reread in full after continuation. This batch directed the three routes toward an actual universal improvement, an infinite signed-vacuum completion, and exact smoothing of a given admissible real spectrum.

The [improved upper theorem](upper-improvement.md) proves $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.11683581$, improving $0.116837$ by $1.19\times10^{-6}$. New rational scales, contour boundary, mixing parameter, and endpoint weights fit inside the inherited global strength boxes after scaling. The changed primary damping stays above $1/(2\cdot10^6)$, the mixed-real coefficient stays above $17/64$, and all endpoint donor margins exceed $1.8\times10^{-10}$. The [scalar interval script](upper-improvement.py) returned `PASS` at 130 decimal digits and recorded its full output and imported-source hashes in [JSON](upper-improvement.json). The accepted global covers were not repeated. Their explicit hypotheses, the HMR kernel premise, the complete vacuum sign, the real pieces, the endpoint layers, and the exact unbounded high-primary formula are tracked in the new proof. No effective overall charge threshold is claimed.

The [vacuum-lift theorem](vacuum-lift.md) constructs an exact modular signed-polar bridge with source $V_{a+\delta}-MV_a$ and a positive integral uncensored remainder with a prescribed unit scalar gap. For fixed sufficiently small $\kappa>0$ and $\log M=o(a)$, the choice $\delta=\log(4M)/(\pi\sqrt{2\kappa})$ is sufficient. The key comparison is uniform all-spin domination of the old leading reference by the new one. The signed initialization adds only $\log(1+M)$ to the accepted strict exponential error estimates; the infinite tail has no growing $M$ loss. Combining with a rational input proves leading-slope transfer in this small-gap interval. It neither supplies denominator control for arbitrary real spectra nor improves the already realized lower interval.

The [smoothing theorem](asymptotic-transfer.md) proves that the sign-averaged Lorentz action on the complete numerator measure commutes with modularity. Its direct proof uses the hyperbolic wave equation and analytic continuation in the boost parameter; it does not assume a Fourier transform of the imaginary vacuum. Bounded averaging makes positive-gap primary spectra continuous, preserves uncensored support and all-temperature convergence, and loses at most the factor $e^{-2T}$ in the shifted gap. A zero threshold atom, if present, remains an atom. The vacuum is altered. A new canonical vacuum at charge $a+o(a)$ dominates the leading polar S-density away from polynomially thin spin-edge strips, but the leading correction is negative at the edges. The actual smoothed primary reserve might compensate it; the required quantitative edge and infinite integerization estimates remain missing.

Integration checked the concrete changed interfaces and corrected the smoothing statement for a possible zero atom. The primary large-spin source was consulted for the precise scope of its fixed-charge shrinking-window theorem; no charge-uniform estimate was inferred. These integration checks are not a separate independent review. Only this research unit was modified, and no input or repository instruction was changed.

The sharp determination is still unresolved. The stronger one-sided upper bound is the current progress on the main objective. The remaining useful construction targets are higher-gap signed completion, quantitative edge control for the smoothed input, or an all-accuracy compact-charge hierarchy. Further finite-jet feasibility and scalar fine tuning alone are unlikely to close the upper–lower gap.
