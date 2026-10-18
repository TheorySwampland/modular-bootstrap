# Self-review and boundaries

This is a self-review of the new derivation, not a separate reviewer or a
proof-assistant check.

## Checks performed

1. **Measure/Hilbert types.** The anchor psi has Hilbert numerator with exact
   squared norm 1/I. The cancelling low numerator is P_B^{-1}h. Equality to
   the measure inverse follows on their common domain. The Schur form is
   used only on these Hilbert numerators, not on atomic targets.
2. **Quadratic form versus pointwise size.** The Schur identity gives an L2
   bound, not a pointwise one. Section 3.1 supplies a separate local complex
   approximation with an explicit exponentially small remainder. Its inverse
   loss is confined to that remainder.
3. **Scalar and spin edges.** The scalar rank square root is kept exact in
   normalization propagation. In the local exterior ellipse its argument
   stays away from zero. The nonzero-spin kernel is entire through its even
   cosine series; no branch through a spin edge is assumed. Weight comparisons
   are in the correct direction and never integrate a constant over de/e at zero.
4. **Changed normalization interval.** I^(20000) is not I^(3). The lower bound
   with exponent 42 applies only to the widened interval. The original-anchor
   case retains exponent 184. The exact unit-threshold identity is rederived
   for the widened interval, including its direct continuous output.
5. **Polynomial output growth.** The new bound grows as (e+2)^2, not sqrt(e).
   Source/error masses consequently use W^3. Reference, moment and initial
   finite remainders and all-larger-a logarithmic growth coefficients are
   updated to 3,7,5 where needed.
6. **Changed tail operator.** The short-cell completion is rederived for the
   changed anchor. The old numerical completion bound is not transferred by
   name. All four terms sum to at most 132 times the common bound before
   absorption, including the direct anchor beginning at 2B.
7. **Quantifiers.** All-B comparisons are checked at B=10000 with derivative
   extensions. Tail positivity uses monotonicity for every L>=T. The finite
   examples continue to all larger K. Open endpoints are distinguished from
   explicit finite examples and are not global optimality claims.
8. **Reproduction.** Both 128- and 256-bit rational certificates pass all 197
   comparisons and reproduce exactly. The round-5 and round-4 certificates
   replay. All 15 files in the source round-5 archive remain byte-identical.

## Remaining limitations

The full canonical/Gram premises, inherited round-4 inverse, and signed-design
existence theorem are not independently reproved or formally verified in this
round. No numerical spectrum is computed. The new analytic lemmas should be
independently scrutinized; passing arithmetic does not establish them on its
own. No impossibility assertion above the sufficient endpoints is made.
