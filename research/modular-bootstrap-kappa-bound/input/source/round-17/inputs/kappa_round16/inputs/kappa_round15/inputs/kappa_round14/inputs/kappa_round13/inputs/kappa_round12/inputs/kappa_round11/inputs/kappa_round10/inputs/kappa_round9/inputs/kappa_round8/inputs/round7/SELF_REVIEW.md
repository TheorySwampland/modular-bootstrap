# Round-7 self-review, not an independent referee report

The following points were checked explicitly while preparing the note.

1. **Logical direction.** All numerical endpoints describe sufficient open
   ranges. No impossibility claim above them, or full CFT claim, is made.
2. **Band domain.** New inverse/anchor constants are proved only for B>=10^6.
   Both finite examples, gap repair, initial repair and every tail repair
   satisfy this domain. Smaller bands are not silently included.
3. **Energy reconstruction.** The scalar square-root rank term is kept exact
   and eliminated by `(s d/ds-1)`. Only the entire part is approximated.
   Scalar `L2(dz/z)` uses A_0(0)=0 and a derivative remainder, not integration
   of a constant error against an infinite reference weight.
4. **Full-space bounds.** Coercivity uses positivity on a larger entire band,
   and polynomial observation norm inequalities. No matrix samples, omitted
   directions or central-term denominator truncation enter.
5. **Anchor boundary.** A continuous seed on [B,10^8 B] carries zero mass at B.
   It has zero direct low-band measure, even though the low band is closed.
   A separate atom at B would invalidate that argument and is not inserted.
6. **No old support bonus.** The new direct anchor begins at B. In every initial
   and tail bound its thermal suppression uses B, not 2B. The two last
   retained-degree error bounds consequently coincide conservatively.
7. **Schur versus pointwise.** Quadratic-form control is followed by local
   analytic approximation. The extra `(e+2)^2` is retained through W^3
   source estimates; it is absorbed only after an exterior maximum or in a
   quantified polynomial comparison.
8. **First-degree positivity.** The signed barycenter is not assumed to lie
   inside a cell. It follows from positivity for both endpoint-distance affine
   polynomials, proved by the same signed functional estimate uniformly in V.
9. **Changed selector.** The single repeated node matches exactly two moments.
   No high moments are claimed; their absence is justified by the arbitrary
   low-band repair bound. This is a changed initial construction, not the
   earlier lex or collision-avoiding instance.
10. **Unchanged mass rule.** Ceiling-of-mass endpoint selection stays exact.
    No ceiling or actual moment has been evaluated; no computability problem
    is claimed solved by the symbolic one-node formula.
11. **Infinite quantifiers.** Every tail energy uses derivative monotonicity.
    Every larger K uses linear-versus-logarithmic scaling. A finite grid is
    not used to justify either quantifier.
12. **Quantified novelty.** One full threshold-producing low inverse remains
    in the repair bound. No unjustified half-inverse conclusion is drawn for
    the threshold functional from Schur positivity.
13. **Numerics.** All 189 exact rational comparisons passed twice at different
    precisions. The preceding certificates replayed; all 28 inherited files
    remained byte-for-byte equal to the supplied round-6 archive.

These checks are internal analytical and arithmetic review. They are not
independent verification of this note or its underlying modular/Gram premises.
