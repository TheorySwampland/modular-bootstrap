# Review boundaries and proof checklist

This is the author's consistency review, not an independent mathematical review.

## Structural checks

1. The prescribed gap change is -mu_base restricted to E<=b. The repair is at a
   larger B, but its prescribed low-band change is zero on (b,B]. Thus the
   remaining continuum in that buffer is exactly the original vacuum continuum.
2. Both the low theta atoms and the scalar endpoint behavior are included in
   the primitive source total-variation bound. The scalar zero atom remains a
   separately cancelled threshold, never an ordinary continuum density.
3. The old b<a/100 and U<a/64 gates do not hold in the new example. They are not
   bypassed: the reference and cell initialization requiring them are removed,
   while V8 and the arbitrary-input repair are used in their actual domains.
4. The low-energy invariant starts at b after the delayed gap repair. This is
   what permits every row to use a short cell. Merely deleting long cells from
   the old D_b reference would not prove this result.
5. Every short cell matches all required moments at its chosen finite degree;
   high-moment cancellation has not been removed from the infinite tail.
6. B_cell=L+2 protects all earlier endpoints. It need not be larger than the
   original B_gap or the support of an earlier continuous anchor. All anchors
   are atom-free. Newly inserted atoms and the already empty gap are protected.
7. Short-cell positivity was rederived for the stronger majorant. The small
   positive exponent difference is paid for by a larger energy domain, verified
   at the finite example. All-energy monotonicity is separate from all-K scaling.
8. The tail-degree coefficient 64 is justified against the complete error
   bound exp(43(a+L))*2^-k. It is not inferred just from pointwise density positivity.
9. The first scalar short cell has positive integer mass. Its nodes lie in
   [b,b+1], proving the new unit-width gap squeeze without computing them.

## Quantitative checks

* The polynomial repair exponent lambda is taken directly from round 8's
  pre-absorption normalized-functional inequality. Every polynomial coefficient
  and all three complete exterior terms are retained.
* The rational C=12.81 absorption is checked for every B>=10^6 using a base
  inequality and derivative monotonicity.
* Hyperbolic-sine lower bounds are global, including small chiral arguments at
  spin edges. The factor E^2-J^2 is retained.
* The finite gap-error expression includes B=u^2*a+4. No source U+1 or degree
  floor occurs in this one gap-opening repair. The subsequent ceilings are
  handled by k+1<=66(a+L).
* Endpoint values use exact rational signs, not floating optimization.
* The limiting open endpoint varies fixed comparison constants before choosing
  large K. It does not set h=2sqrt(2)pi at a zero positivity margin, nor assert
  attainment of the endpoint.

## What remains conditional or uncomputed

The canonical continuation, primitive Gram positivity, inherited pointwise
operator estimates and prescribed-count quadrature remain analytic premises.
Arithmetic replay is not independent verification of those premises. No actual
spectrum, moments, ceilings, nodes, collisions, sharp obstruction or effective
all-m query is supplied. The new variant generally changes the limiting spectrum.
