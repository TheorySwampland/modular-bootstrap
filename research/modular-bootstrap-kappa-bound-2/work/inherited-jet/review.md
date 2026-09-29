# Independent inherited-jet review

## Status

The [transition theorem](transition.md), [vacuum-seed audit](vacuum-seed.md), and [actual-source delayed-repair obstruction](obstruction.md) pass independent mathematical review with the qualifications recorded below. The obstruction is a family of actual finite-jet vacuum-feasible sources at one fixed sufficiently large real \(a\), rather than an arbitrary residual-space example. This record does not certify an all-stage construction or any improvement of the target gap range.

The review reread [ENTRY.md](../../ENTRY.md), the source [Laguerre frame](../observation-geometry/jet-frame.md), the [finite-jet construction](../universal-obstruction/finite-jet-barrier.md), and the fixed upstream sources cited by the seed audit. Other branch files were treated as read-only. A separate read-only reviewer checked the transition algebra and its shell estimate.

## Transition

The distinction between restricting an existing density and relocating all its finite outputs is essential and correct. The restriction matrix is an \(L^2\) contraction by Laguerre orthogonality. The relocation matrix preserves the global primary polynomial moments through the specified degree and the thermal value separately in every spin sector. The cap remainder has the asserted nonnegative integral representation and is bounded by the next translation coefficient. These facts imply the matrix bound, the exact semigroup law, and the stated constant generator.

The crossing matrix identity transports its kernel exactly, so the minimum-norm projected maps have the cocycle law even when crossing rows are dependent. With the stated cap weight, direct expansion of the generator gives the boundary-density energy identity. Differentiating the fixed-output constraint introduces a kernel vector orthogonal to the minimum-norm representative, hence no missing derivative-of-projection term occurs. The identity applies along a fixed-output path; a changed integer prefix contributes separate forcing.

The degree commutator has the asserted nonnegative rows, preserves the old primary moments and cap, and has the stated norm bound. The concrete degree-zero example gives a nonzero genuine first thermal crossing derivative while preserving its old cap. It is correctly described as a positive correction density, not a vacuum-feasible modular spectrum.

The one-earlier-shell formula reproduces the actual residual after the earlier crossing projection. Its Euclidean norm estimate includes both the original shell lift at the new cutoff and the relocated old correction. The resulting cost is a polynomial times \(\exp(O(\sqrt D))\) for fixed displacement and shell width; the displacement cannot be replaced by the newest shell width during indefinite iteration.

Two qualifications found in review have been incorporated into the text. The sharp fresh-shell density bound for an unprojected earlier lift applies before the new crossing projection. After that projection, the coefficient \(L^2\) bound survives, while the proved per-spin density bound includes the factor \(\sqrt{S(D+2)}\). Also, the explicit new-row description assumes \(D\ge d+1\); at \(D=d\) the unprojected inherited correction is zero. The final displayed statements reflect both distinctions.

The separate transition reviewer also performed a high-precision numerical check of the closed matrix, semigroup, commutator, and weighted energy identity. This supports the exact algebra but is not used as a substitute for proof or an interval certificate.

## Vacuum seed

The ordinary density and reference density are related by \(r_J(E)=\rho_J(E)/\sqrt{E^2-J^2}\); at \(E=J+2x\), the denominator is \(2\sqrt{x(J+x)}\). The audit applies this factor consistently, including the Jacobian \(dE=2\,dx\).

The total Cardy ceiling follows directly from positive imaginary-axis modularity and \(P(1/t)\le P(1)\). Optimizing the elementary bound at \(t=\sqrt{a/L}\) gives the stated \(N(L)\) bound for \(L\ge a\). Consequently a single fixed exact positive seed cannot sustain a unit-width reserve of size \(\exp(\theta H)\) at arbitrarily high energy. This claim does not apply uniformly to a varying sequence of approximate seeds whose only common bound is at one hotter temperature.

The lightcone limit extends from discrete integer spectra to positive real measures: purity and all-temperature convergence give the independent-temperature normal convergence, and positivity supplies both the dual bound and the tilted-measure convergence. No integrality assumption is used in these steps. The saddle estimate has the stated coefficient \(\sqrt2(C/(4\pi))^{1-2p}\) and power \(t^{2p-3/2}\). Including the Jacobian gives the critical inequality \(2\sqrt2\int A\le\int\varrho_a\). Thus the ordinary critical envelope vanishes as \(4\pi^2\sqrt x\), and its reference-density counterpart vanishes as \(8\pi^2x\). These are bounds on a spin-uniform proposed lower envelope, not pointwise asymptotics for arbitrary exact spectra.

The source audit accurately distinguishes the negative scalar threshold atom from the signed continuum. The upstream initialization explicitly allows either sign, and its pointwise invariant does not prove positivity at the purity edge. Under the cited conditional input and its original parameter range, the leading-density bound and half-error estimate do yield the stated ordinary positive reserve away from the edge, including the shifted shell \(E\ge H+1,\ |J|\le H\). The constant \(c_*=2\pi^4/625\), the sufficient clearance, and the factor \(1/2\) all agree with the source estimates. This local resource does not turn the signed initialization into an everywhere-positive seed.

The final positive-addition obstruction is also valid for real measures: a positive-gap vacuum-free modular measure would have thermal value tending to zero at high temperature, contradicting positivity and monotonicity. The proof requires the stated positive gap and thermal convergence.

## Actual source

For the order-one scalar step, the two row vectors are precisely the first thermal crossing moment and the cap. Their common null vector and the Euclidean projection yield the displayed rational coefficient vector. The resulting correction has the same old mixed jet and thermal value as the endpoint atom. The third Laguerre moment is the stated \(e^{-\lambda H}D(h)\), and the polynomial estimate \(|D(h)|\ge h^2/90\) holds for \(h\ge6\). The Cayley-coordinate identity correctly converts this into a third crossing derivative; with the old first moment zero, the third derivative in the thermal variable is \(3\mathcal M_3/2\).

The density estimate follows from Euclidean projection contraction and the uniform Laguerre-function bound. It makes the scalar constant reserve dominate the signed correction. A constant tail above a fixed cutoff has infinite unweighted mass but finite thermal transforms at every positive temperature, as required here. Its coefficient \(\rho_H=\alpha C_*e^{\gamma\sqrt H}\) varies with the family parameter; this is not a claim that one fixed exact modular seed has such reserves at every cutoff.

The vacuum-feasible source is justified by more than a generic inverse-function premise. The cited finite-jet proof provides ten independent total-energy directions for the ten primary moments through degree three. Its uniform Jacobian inverse and second-derivative bounds imply that the exact solution after integer rounding still has an invertible Jacobian for all sufficiently large real \(a\). At such a fixed \(a\), the added fractional atom and constant tail have a primary-moment vector tending to zero as \(H\to\infty\). The ordinary local inverse theorem at this proved regular point therefore cancels those moments by small shifts of the existing integer bulk energies.

The shifts preserve the fixed integer spins and multiplicities, strict purity and gap margins, and the untouched unit gap atom. All full vacuum-crossing derivatives through order three remain zero before rounding. The finite bulk stays uniformly bounded and converges back to the original seed; the added thermal mass tends to zero at \(s=1/3\). Hence the family has one finite common cap. The shell contains only the fractional endpoint atom for large \(H\), so cumulative floor rounding removes it exactly. The projected correction then creates the specified inherited third vacuum residual while retaining positivity, the first jet, exact gap, and exact thermal value.

The finite bulk depends on \(H\), and the measure includes real continuous mass before and after the step. Thus this is an actual rounding example with an integer core, but not one nested sequence of integer prefixes and not a member of the fully modular target class. The manuscript states these limitations.

## Delayed replacement

For a positive replacement frozen through \(K\), the negative part of its signed difference is bounded by the old tail. Exact thermal preservation makes its positive and negative thermal masses equal, proving the total-variation bound by twice the old tail cap. Together with the uniform old density bound, this is exactly \(\|\zeta\|_s\le4\rho_H e^{-\sigma K}/\sigma\). It does not follow from a shared upper cap alone.

Subtracting the preserved first-moment row makes the cubic testing polynomial vanish at the cutoff. The bounds on \(\beta_k\), the cubic derivative, and the exponentially weighted powers are valid for \(k\ge1\); they give \(53k^2\) and then \(212\rho_H k^2e^{-\lambda K}/\sigma\). Combining this with the explicit inherited residual yields the constant \(4770\) in the necessary delay inequality. The resulting violation at \(K=H+(\gamma/\lambda+\varepsilon)\sqrt H\), and for all larger cutoffs eventually, follows from the stated monotonicity. At \(\gamma=0\), the displayed exponential-versus-polynomial inequality gives a uniform finite delay ceiling.

Under a common upper cap without exact preservation, only the weaker variation bound \(2M\) is justified. The separate polynomial test and monotonicity estimate correctly exclude \(K\ge(3/2+\varepsilon)H\) at \(s=1/3\). Neither exclusion applies to cancellation by further rounding below the eventual frozen cutoff. In particular, after freezing at \(K>H\), the intervening core can be continuous; this example does not negate an integer-prefix existence criterion.

An exact symbolic replay with SymPy independently verified the projected coefficients, the old first moment and cap, the rational third-moment defect, its shifted lower-bound polynomial, the quotient formula for \(\beta_k\), and the arithmetic factor \(212\cdot90/4=4770\). All checks passed. The remaining inequalities and the finite-dimensional source embedding were checked analytically rather than inferred from numerical samples.

The final bounded-reserve corollary also passes: for \(\gamma=0,\ K=H+2,\ H\ge4\), the right side of the necessary inequality is strictly below \(193185\), whereas \(e^{4\pi}>200000\). The exact rational Taylor sum through degree sixteen for \(e^{25/2}\) is \(284316262454052497741/1218840851644416>200000\). This verifies the manuscript's elementary comparison. An independent 160-bit Arb computation also separated the two sides. The corollary is correctly conditional on the already constructed source family existing at the chosen \(H\).

## Orientation

The [README](README.md) has been checked against all three technical notes. Its constants, coefficient norms, fixed-output energy identity, fixed-\(a\) source quantifier, and distinction between exact thermal preservation and a shared upper cap agree with the proofs. It retains the nonnested-family and continuous-intermediate-core limitations and makes no claim of full modularity, all-stage integerization, or a new \(\kappa\) interval.
