# Self-review and limits — round 10

This document records checks made while writing this round. It is not an
independent or human mathematical review.

## Logical points checked

1. **A genuinely new anchor.** The strips are [B,MB] for all |J|<=B, not the
   earlier |J|-shifted strips. At |J|=B the lower reference weight is singular
   but integrable. The exact low-band measure is still zero; there is no atom
   at the endpoint. The strip-weight estimate was rederived rather than using
   the former E>=2|J| assumption, which no longer holds.
2. **Scalar reconstruction.** The new formula integrates from a positive z
   to 1 and reconstructs the complete polynomial-plus-square-root function.
   Its bound extends to z=0 by a limit. It does not assume sqrt(z) is analytic
   there, nor assert convergence of the unmultiplied integral at zero.
3. **Uniform target dependence.** The Chebyshev factor A(t) depends on the
   actual input energy t=E/B. Constants are uniform for all t in [0,1], before
   integrating a signed source. This is not a replacement of a global TV norm
   by its endpoint weight without proof.
4. **Atomic input and energy duality.** An arbitrary target nu is first
   smoothed to h=Rnu. Only h and f=P^{-1}h are treated as Hilbert vectors.
   The kernel symmetry/Fubini step uses weighted integrability, not a finite
   scalar de/e measure. Q_f=0 is handled before dividing by sqrt(Q_f).
5. **Pointwise output.** Both the low-solve exterior and the anchor exterior
   are converted from L2 by a separate local polynomial approximation. Rough
   inverse norms appear only in exponentially negligible remainders.
6. **Full output.** The threshold term, induced anchor and direct anchor are
   included. Direct anchor output begins at B, not 2B. Its enormous upper
   support is included in the Schur and local-complex constants.
7. **Gap source.** The low vacuum mass and cancelled theta atoms both enter
   the weighted total variation. The exponent is maximized at b only after
   checking the derivative condition; the scalar E factor at zero is retained.
8. **Infinite construction.** The new operator is shown to satisfy an exp(13B)
   arbitrary-input bound before the round-9 all-short-cell argument is reused.
   Every larger K and every later energy is handled by separate monotonicity
   arguments, not sampled on a grid.
9. **Optimization.** The cubic endpoint is an optimum of the sufficient cost
   model in a limit of fixed proof geometries. Neither the limiting exponent
   4pi nor the limiting majorant 2sqrt(2)pi is asserted with equality for a
   finite tuple. Every smaller kappa fixes its constants before K tends to
   infinity. Protection and source monotonicity have strict margins at the
   limiting optimizer and remain valid nearby.
10. **Proof versus arithmetic.** The 110 checks and their higher-precision
    replay do not formally prove the primitive modular/Gram assumptions or
    independently validate the new analytic steps.

## Execution checks

Both 128-bit and 256-bit certificate computations passed. Saved certificates
were reread and compared with recomputation. The preceding round-9 script and
its recursive earlier checks passed. Input files were compared byte-for-byte
with the supplied prior ZIP. The final package has a SHA-256 manifest.

A small implementation error in the first script run called a square-root
method on a Fraction instead of using the interval helper; it was corrected
before any successful certificate was generated. No failed check was removed
or bypassed to claim success.

## Remaining work outside this result

The new analytic weighted-evaluation/energy-duality lemma is the main point
for independent scrutiny. The scalar normalization, quantitative inverse,
canonical arithmetic/Gram claims, and quadrature framework remain inherited
premises. No actual spectral data or all-m algorithm was computed. The new
anchor's upper energy support is about 1.242e25 at the finite example, so no
claim of practical computational efficiency is warranted.
