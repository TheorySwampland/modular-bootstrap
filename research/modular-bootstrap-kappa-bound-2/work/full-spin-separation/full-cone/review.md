# Independent full-cone review

**PASS within the stated scope.** Root read [the complete report](REPORT.md), the inherited exact endpoint kernel and vacuum formulas, and [the verifier](verify.py). The continuum alternative, thermal prefactor, fourth-moment lower bound, support exponent, and discrete asymptotic model are consistent. None supplies a full representing measure or changes the universal gap bound.

## Closed alternative

The physical odd-spin term is nonnegative on real parameters. The crossed term retains the spin-uniform lower exponential tail from the preceding report. The positive anchor controls mass on compact energy intervals; a smaller observed parameter controls the tail. The changed anchor upper exponent is correctly handled by choosing a parameter below one half, and passing an arbitrary observed moment uses the strict inequality in (3). Purity bounds the imaginary angular factors by an exponential in energy, so the all-temperature moments justify local analytic continuation for the full odd-spin term as well.

These estimates support the same closed-cone argument as before on the full spin domain. The alternative concerns positive real measures, without imposing integer multiplicity or asserting equivalence to full modularity.

## Thermal prefactor

For small parameter r and energy at least 1/r, the crossed kernel's leading term is positive. Relative to it, the outer subtraction has size at most twice exp(−3π), the middle term has an additional quadratic factor in r, and the center term is exponentially small in 1/r². Thus the preliminary uniform tail lower bound is valid. On the remaining compact energy interval, the negative part is bounded by a constant times 1/r. A fixed positive-temperature moment bounds its mass by exp(ε/r), which is subdominant when ε is chosen below the vacuum exponent.

This gives the preliminary bound (7). It then makes the secondary endpoint and middle terms exponentially smaller than the leading vacuum. The center contribution is also negligible, since its temperature tends to infinity. In (8) the remaining physical term is nonnegative, so it can be discarded only in the direction used for the upper bound. The resulting prefactor is exactly 2π/s, yielding the limsup in (4). Equality is appropriately not asserted for a general measure.

The elementary kernel upper bound gives the lower exponential rate. Substituting the exact temperature t_r into the vacuum exponent changes it by a term tending to zero, so the logarithmic estimate (5) follows with the stated error.

## Odd-spin consequence

On the continued large-r branch, the entire crossed integral is bounded by 12r times a fixed positive-temperature moment. It is negligible relative to the complete vacuum, so the physical odd term has asymptotic (9).

The sine factorization gives p_r(J) at most L_r⁴(J²−1)²/64. Since L_r is asymptotic to s²/π and r to π/s, multiplying the vacuum coefficient by 64/L_r⁴ gives exactly the constant 768π⁵A² in (10). Dividing by the proved upper prefactor gives 384π⁴A² in (11), with the liminf inequality in the correct direction.

Under an eventual spin support bound of exponent α, the moment at s is bounded by an energy moment at s−s². The elementary maximum contributes s to the power −8 max(α,0); the thermal prefactor contributes one further inverse power. Its exponential differs from the original one by a bounded factor. This contradicts the required inverse seventh power precisely when α is below 3/4. The statement only forces broad odd-spin support and is consistent with the purity bound of exponent one.

## Discrete model

Changing variables from energy n to its square root gives the saddle coefficient √(2πb)/s. Multiplication by the chosen C₀ produces 2π/s. The saddle energy is 8π²A/s², and the chosen fourth spin coefficient then gives the exact constants in (14). The nearest odd integer changes the leading spin asymptotic by a relative quantity tending to zero. Flooring multiplicities changes the thermal trace by at most order 1/s and the fourth moment by at most a polynomial in 1/s; both are negligible compared with their exponential leading terms.

For large r, L_rJ tends to zero on the saddle window, so the sine inequality is asymptotically an equality there. For small r, writing L_r=π−δ with δ of order r² gives the stated odd-spin bound of order δ²(J²+1). The second spin moment grows as s⁻³ relative to the trace, making the direct term smaller by a factor of order r. The two nearby thermal traces have ratio tending to one. Both endpoint limits therefore follow. The finite scalar pin and initial truncation do not affect either limit.

The model has the required kinematic integrality and convergence properties, but no exact intermediate-parameter identity. The report consistently makes this distinction, including for an a-dependent prescribed gap when taking each endpoint limit at fixed charge.

## Replay

Root ran the documented script with `uv run` and saved its output to the system temporary file `/tmp/kappa-full-cone-root.json`. It reproduced [the saved verification record](verification.json) byte for byte, with every exact symbolic check and numerical diagnostic passing. The numerical sums use unrounded asymptotic weights; integer rounding is justified by the preceding analytic estimates, as stated in both report and verifier.

No correction to the mathematical claims was required. This review certifies their fixed-charge asymptotic scope, not uniformity in growing charge, exact endpoint representability, or a new bound on κ.
