# Threshold capacity and protection geometry

The preceding physical cost and energy comparison was committed as 3b86387. This batch resolves two structural questions without asserting a complete construction.

## Threshold capacity

The [threshold theorem](../output/moment-threshold.md) proves that the exact Schur threshold is compatible with every finite physical moment family at each fixed scale. A scalar endpoint argument proves genuine independence of the threshold row, and a quotient-space dual gives the attained optimal moment-preserving correction cost.

The quantitative issue is a normalized threshold defect R_N. The exact augmented cost lies between max(ε_M, R_N) and 2ε_M + R_N, where ε_M is the moment-only cost already bounded by the physical construction. Thus compatibility alone is insufficient; a bound for R_N is still required.

A second exact construction balances ordinary masses between spin rows at each energy. It preserves every thermal window, including unselected orders. Its threshold capacity is a weighted-median integral of the true inverse-response row. This removes dependence on the selected moment count but still requires a lower bound on that spin contrast and an estimate of the resulting Schur energy.

## Protection geometry

The [geometry theorem](../output/protection-geometry.md) allows arbitrary bounded measurable protection sets containing the gap, including asymmetric and scale-dependent shapes. With the prescribed source fixed, their canonical source energy is monotone under inclusion. A rectangle extension of the sharp source-energy theorem handles action floors below the scalar gap.

Consequently the exact relaxed global-energy/minimum-vacuum objective is already optimized by the shaped family. Geometry changes alone cannot improve its golden exponent. This does not exclude spatially varying relative estimates, a changed initialization or source, or cancellation between complete repair components.

Both notes passed independent author-side review and the separate [root audit](threshold-geometry-review.md). They are analytic deductions from their stated canonical premises; no numerical kernel evaluation was performed.

## Continuing task

The active construction problem is now quantitative: control the normalized true-threshold defect or its spin capacity and the full source projections at an energy budget sufficient for the remote estimate. A new working Gram reduction seeks a directly computable representation of the exact physical moment cost with a controlled distributed-source remainder. It remains under independent review and has not been used to claim a finite optimizer, a complete energy cap, or a new feasible κ.
