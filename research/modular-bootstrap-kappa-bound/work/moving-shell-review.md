# Moving shell review

This independently checks [moving-shell-moment.md](../output/moving-shell-moment.md), including its adaptive-annihilator extension, against the exact windows in [inverse-rate.md](../output/inverse-rate.md) and the source and shell conventions in [finite-shell-moment.md](../output/finite-shell-moment.md) and [spatial-construction.md](spatial-construction.md).

**Verdict:** accept under the stated inherited completion, positivity, thermal-closure, and vacuum-source premises. The proof is uniform for each fixed number of ordered positive shapes, including shapes whose widths or separations tend to zero arbitrarily fast. Its full-shell corollary correctly concerns sign blocks of the net energy measure after summing over spin. It supplies neither a new feasible κ nor an upper bound on all allowed spectra.

## Regularity check

The fixed-order Bessel expansion must control derivatives of the normalized window bracket; an undifferentiated real remainder would not suffice. The draft supplies the required argument. On a fixed complex neighborhood of the compact positive x interval, the sector expansion in [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1), inspected on 2026-09-22, gives a uniform analytic remainder after removal of the common exponential factor. Cauchy estimates on a smaller neighborhood give an error of order a⁻¹ in every fixed derivative norm. The two-term denominator expansion handles its leading cancellation. Positivity of the limiting denominator then gives the claimed convergence of the exact window ratios in Cᵐ.

This argument keeps both m and the Bessel orders fixed. It provides no growing-order estimate.

## Confluent check

The exponential-polynomial zero count is valid with multiplicities. To remove the smallest exponent λ, the induction multiplies by exp(−λz) and differentiates. An odd combination of p distinct positive-frequency hyperbolic sines with p positive zeros would have at least 2p + 1 real zeros, contradicting the bound for its at most 2p exponential terms.

Integration introduces a common zero at zero. Consequently p positive zeros of a combination of the integrated functions would force p positive zeros of its derivative, which the preceding count excludes. Division by the common positive function and the increasing change of variable preserve multiplicities. Thus the extended Chebyshev property used in the draft includes every required confluent configuration, rather than only distinct interpolation nodes.

For the ordered evaluation determinant D and ordinary Vandermonde V, Newton divided-difference columns give a continuous extension of D/V to the entire closed ordered simplex. This extension depends uniformly continuously on the functions in the required derivative norm. Its limiting values are positive by the zero count and the ordinary determinant orientation. Compactness therefore yields the positive lower bound for the exact finite-a determinants. This is the step that prevents arbitrarily fast collisions from invalidating the result.

## Averaged-column check

The positive zeroth-window normalization produces probability column measures and preserves their ordering. Their averaged Vandermonde Z can tend to zero arbitrarily fast, but it is positive at each scale. Both the matrix determinant and every row-replacement minor contain the same factor Z in their estimates. Hence the next-row interpolation coefficients remain uniformly bounded even when the raw inverse matrix does not.

The augmented determinant adds precisely the factors yᵢ − κ. Moving the source column from last to first requires m transpositions, so the sign and bound are

\[
(-1)^m q_a(\kappa)
\ge \frac{c_{m+1}}{C_m}(\beta-\kappa)^m>0.
\]

Because the interpolation coefficients are bounded, the fixed-source moment error remains o(1) uniformly over every permitted shape family. It is never multiplied by the unbounded raw inverse. The resulting source pairing has sign (−1)ᵐ⁺¹ and magnitude comparable to the zeroth-window source moment. The exact-next-window statement under moment matching has the same sign convention.

The adaptive witness annihilates the whole signed span of the positive shapes; exact moment matching is unnecessary. Positivity of the compressed energy form bounds its energy by the square of the sum of the component energy norms. Bounded coefficients and fixed m therefore preserve the window energy exponent and give the claimed lower bound on the complete seed energy.

## Full-shell check

The reserve bound makes the energy pushforward a finite signed absolutely continuous measure. Its positive absolute restrictions to finitely many ordered sign blocks satisfy the strict ordering condition product-almost everywhere; shared interval endpoints have zero mass. The zero-block case uses the original zeroth window. Taking constants over finitely many possible block counts preserves uniformity.

The upper-strip estimate includes every spin and the shaped shell's entire energy range through 2C. On the interior part next to C, both Bessel expressions have nonnegative power-series coefficients in x, so their values are bounded by their values at x = δ/γ, including at x = 0. Above C the exterior estimate is stronger. Moreover,

\[
\mu(A)\le B^{-1}N(2C)\le12C^2/B,
\qquad
H_a\le\epsilon_0 a^{-10}e^{4\pi\sqrt\gamma\,a}.
\]

These bounds yield the upper-strip rate asserted in the draft. For δ = 10⁻⁴, its strict separation from the source rate can be checked without decimals:

\[
\sqrt\gamma+\sqrt{\gamma\delta}=\frac{101}{200}
<\frac1{\sqrt{10}}+\sqrt{\frac3{80}}=M_\gamma.
\]

Indeed the two radicals respectively exceed 63/200 and 19/100. No sign restriction is needed in this strip.

Thus a reserve-bounded family attaining the stated base-energy upper rate must have an unbounded sign-block count tending to infinity in the net lower-shell energy measure: any bounded-count subsequence would contradict the uniform lower energy estimate. This conclusion does not count sign changes separately on each spin row. It does not cover arbitrary fixed-dimensional signed spaces, overlapping positive shapes with unrestricted aggregate oscillation, or growing m, and it supplies no quantitative rate of sign-complexity growth.

The appended general-geometry corollary is also accepted for fixed \(0<\kappa<\beta<\gamma<1\) with \(M(\kappa,\gamma)>\sqrt\gamma\). Strict concavity gives the unique source maximizer \(\xi_*=\min\{\kappa,\gamma/(1+\gamma)\}<\beta\); positive-source concentration and the inherited signed-remainder gap give the stated moment ratios, including the stationary endpoint transition. Replacing κ by ξ* preserves the determinant separation, and the explicit strict bound on δ makes the upper strip exponentially negligible. The strict inequality \(M(\kappa,\beta)<M(\kappa,\gamma)\) follows by evaluating the γ-phase at a maximizer of the β-phase. Equations (21)–(25) therefore prove the stated necessary growth of aggregate sign complexity under any strictly smaller compact-energy upper rate. The separate implication for \(\kappa>\kappa_g\) follows from the endpoint inequality in [rate.md, Proposition 4](../output/rate.md), together with the definition of M. The equality case \(M(\kappa,\gamma)=\sqrt\gamma\) remains excluded, and no conclusion about attainability of the golden endpoint is drawn.

No numerical experiment or finite matrix approximation is used in this review. Threshold control and a successful signed shell construction remain open.
