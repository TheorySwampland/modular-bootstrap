# Prescribed thermal growth and finite separation

Date: 2026-09-23. Research continued after 01c44c2. The affordable thermal family now has an explicit growth schedule. The complementary fixed-scale obstruction now has a computable finite witness. Two bounded kernel calculations identify small linear sectors with controlled direct field or raw adjoint coefficients. The feasible κ bracket is unchanged.

## Prescribed family

The [quantitative thermal theorem](../output/quantitative-thermal-family.md) proves the exact construction for p(a)=floor(log log a), with the schedule fixed before taking a→∞. Uniform shifted Bessel and normalizer estimates give analytic amplitude errors bounded by a^(-1)exp(Cp). Newton divided differences turn these into relative control of the exact alternants. A positive hyperbolic-sine series supplies the lower bound exp[−Cp²log(p+2)] for the first divided determinant; the derivative-feature determinant has a fixed sign because the thermal and square-root saddles remain separated.

The exact alternant integrand has that same sign in a fixed saddle neighborhood. Integrating over p ordered intervals of width proportional to 1/(p√a), and retaining its positive normalization, gives the magnitude bound |det Mhat|≥a^(-p(p−1)/2)exp[−Cp²log(p+2)] for the normalized response matrix. Endpoint poles are absorbed by reducing the weight exponent from N+p to N; the opposite-sign complement is exponentially smaller. This avoids a Gaussian expansion in increasing dimension. The coarse bound for Mhat⁻¹ has logarithm O(p²log a), which is o(a) for the stated schedule.

The proof also controls the actual weighted optimizer's growing window defects and the common-weight probe capacity uniformly in p. It does not insert a source-sized residual assumption. Ordinary degree floor(.72a), g, all value-one windows from 32 through 31+p(a), and any R²log a=o(a) angular family hold together with total relative reserve-cost rate below −1/20. The common value remains −s(a) for a fixed-in-advance subexponential target; it does not fix the true inverse threshold. No numerical starting scale is asserted.

## Finite separator

The [constructive separator](../output/thermal-separator.md) starts from a Lipschitz source test that vanishes at the origin and on the allowed shell. A Bernstein polynomial preserves its zero constant. Interpolation at Bessel kernel nodes lying strictly inside the energy gap approximates that polynomial: the extrapolation coefficients grow at most exponentially in the node count, while the Bessel-series tail has a squared-factorial denominator. An explicit integer search therefore terminates.

Replacing the nodes by small triangular bumps gives a continuous gap seed of exact zero integral. The seed vanishes on both source and shell, so its Hankel transform supplies the desired separating test there. An explicitly controlled inverse Volterra map and a second Bernstein approximation convert it to finitely many actual Bessel seeds. Subtracting its small value at zero times w32 imposes exact zero sum of the value-one coefficients; telescoping gives a finite adjacent-window combination.

Four uniform error budgets leave source-minus-allowed-shell pairing at least η/2. The result excludes matching those finitely many equations within any prescribed finite reserve cap at fixed scale, including an unknown common value. For the actual benchmark source at every a≥100, a triangular test near the source edge has a strictly positive certified pairing: every denominator-one row is nonnegative, and the full signed arithmetic remainder is bounded separately. All source and shell mass inputs are explicit.

The construction gives a computable upper bound on the finite order for computable input data. Its multiple approximations and the Volterra factor can make the bound enormous; no order or coefficient list was evaluated. It supplies no useful growth restriction on the preceding affordable family, no full-spectrum exclusion and no inverse-energy lower rate for the resulting large window combination.

## Small linear sector

The [linear-output note](linear-output-field.md) applies the actual complete-kernel Cauchy estimate with input radius ra to output e≤δa. Its exponent is z_T+4π√(δ(r+1/2))−θlog(2r), where z_T is the actual full-profile total-variation rate. At θ=.72 the constructed families have z_T<2π−.05. The admissible radius r=256 proves a direct-field rate below π−211/26250 for every 0<δ≤1/21000, including the endpoint. All output spins and the scalar origin are retained. The same support, total-variation and moment hypotheses hold for the newly prescribed thermal family. The complementary output band is not estimated by this result.

The [linear-spin note](linear-spin-coefficient.md) optimizes the corresponding exponent for actual raw adjoint coefficients. Radius r=5 gives rate below −1/25 on |j|≤.003a at degree .72a, and below −1/15 on |j|≤.004a at degree .84a. The full input-spin norm and the scalar input endpoint are retained, but a growing coefficient span still requires its Gram eigenvalue. The .84 result uses only its proved ordinary-plus-rank construction. Neither calculation is an inverse-energy theorem.

## Review and continuation

The prescribed-family proof received two independent full written reviews, root review and an additional independent full audit. The separator received two independent full reviews and root review. Both linear-sector notes received independent derivations, full written reviews and root reviews; their embedded exact comparisons were replayed. Checks retain the difference between computable existence and an evaluated finite certificate. No source quadrature, optimizer coefficient, full inverse or spectrum was computed.

Continuing work investigates a growing normalized adjoint sector for one fixed output spin, and a source-dependent Hermite–Genocchi remainder for the ordinary scalar weighted optimizer. Both are bounded attempts to obtain actual alignment or signed residual information; neither is included as a proved full-energy result in this batch. The exploration remains active.
