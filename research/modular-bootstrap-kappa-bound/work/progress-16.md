# Correlated direct field and higher row degree

Date: 2026-09-23. Research continued after da05279. This batch improves the actual-source construction and gives finite direct-field evaluation errors. It does not establish a new feasible κ, a spectral endpoint, or a sufficient full-energy bound.

## Source weight and degree

The [refined cost](../output/row-cost-refinement.md) keeps the source exponential and the Legendre extrapolation factor at the same source energy. Their combined phase increases up to the source endpoint. This replaces the separate worst-case extrapolation factor by its endpoint value and permits ordinary degree floor(a/2) on the existing shell. A second family has this degree on nonzero rows and independently chosen scalar half-powers through floor(a/2), including the scalar rank moment. Its scalar ordinary degree is about a/4. Both relative-cost rates are strictly below −47/1000.

The complete proof, finite constants, support, ordinary scalar mass, and dimension count passed independent and root reviews. Thirty-six exact Fraction comparisons passed independent replay with the same JSON. These families do not automatically preserve the older thermal-angular union.

## Actual paired field

The [residual theorem](../output/row-kernel-residual.md) improves the absolute kernel estimate by projecting on a fixed complex ellipse. A separate turning-point argument limits unweighted uniform approximation on the source interval. It does not bound the particular signed source pairing from below and therefore does not exclude the construction.

The [direct evaluator](../output/row-field-evaluation.md) writes each field as the actual source paired with the kernel minus its Legendre projection. Orthogonality gives enough real interpolation nodes to apply Rolle's remainder. The resulting source-only denominator tail has no exponential extrapolation factor. The scalar square-root construction also cancels the direct rank term; ordinary energy matching alone does not.

The exact denominator-one source has a stable four-sinhc formula. Finite Taylor expansions, finite Kloosterman sums, and exact source-moment recurrences evaluate a finite center with explicit errors. The actual vacuum remainder changes both source and interpolant and is kept correlated in the error bound. Central coefficients disappear from the direct matched-row action but remain inside the actual source uncertainty. Increasing the numerical cutoff alone does not eliminate that uncertainty.

At a = 400, the [finite report](../output/row-field-error.md) certifies errors below 2×10⁻²⁵ exp(πa) for ordinary L = 100, denominator cutoff 256, and 2×10⁻¹⁵ exp(πa) for nonzero-row L = 50, scalar half-degree 101, denominator cutoff 2048. These are the original lower-degree profiles, not the refined half-degree family. The ordinary case concerns Q_C; the square-root case concerns the full direct R_C. The calculation uses elementary Arb arithmetic, 512-bit generation and 1024-bit replay, with no new integration or matrix operation. The exact finite center is not evaluated, and the inverse is not used.

The [scalar reduction](../output/scalar-row-field.md) sums every arithmetic denominator exactly through the Ramanujan divisor/zeta identity. A single power series remains, with finite-polynomial and Hilbert error bounds that retain the scalar origin. It avoids the general Kloosterman array. Complete independent and root reviews passed, including exact low-degree polynomial identities and the linear Taylor cutoff. A bounded actual-center implementation is the next computation.

## Scalar response

The [response-growth note](../output/scalar-response-growth.md), under its separately identified scalar Mellin-involution input, gives η_C ≥ C/2. It separates the scalar-block response, whose exponential rate is zero, from an inverse-weighted spinning Schur term. Exact thermal pairings reduce to positive tail integrals and have controlled fixed- and growing-order asymptotics. The existing energy upper certificates give only polynomial Rayleigh lower information for η_C; they do not bound the actual quotient from above. All normalizations, orders of limits, and coupling qualifications passed independent and root reviews.

The remaining quantitative work is the finite signed main field, its complete inverse response, and the true threshold. New analysis also considers a wider shell and a stronger vacuum-source approximation for the larger matched degree. None changes the accepted existence input or conditional κ bracket in this batch. Only explicitly named files of this unit are staged, with concurrent work excluded. The exploration remains active.
