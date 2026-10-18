# Round-8 self-review and qualification ledger

This is a self-review, not an independent referee report or human attestation.

## Proof-chain checks

1. **Changed object identified.** The normalization includes all |J|<=B,
   including the edge spins when B is an integer. It is not a stronger claim
   for the previous scalar-only anchor. Its scalar term is exactly the old
   normalization and so supplies a rigorous inherited lower bound.
2. **Exact threshold identity.** `a(T nu)=int zeta dnu` follows from the
   two-sided measure inverse and finite column integration. It is never inferred
   from a bounded scalar Hilbert functional, which would be unjustified.
3. **Uniform complex domain.** Input E=|J|+Bz has chiral factors Bz and
   Bz+2|J|. All-spin central terms are separately bounded; scalar output keeps
   its factor e. The complex column remains an ordinary finite measure.
4. **Observation normalization.** Each observed high row occurs in I_all.
   This gives the L2 bound needed to extrapolate that same row. A scalar-only
   anchor would not give this step for nonzero input spin.
5. **Square-root exception.** Only the entire analytic part is approximated.
   `(s d/ds - 1)` removes the exact scalar linear term, leaving degree N in
   energy. The scalar endpoint is not falsely declared analytic.
6. **Half-inverse exterior.** The target may have atoms, but `h=R nu` is
   Hilbert. The energy identity and positivity are applied to `f=P^-1 h`, not
   directly to the atomic target. Its exterior, not its full norm, pays half
   the inverse exponent.
7. **Pointwise gap closed.** Both anchor and low-solve energy bounds are first
   L2 bounds. Local analytic polynomial approximation, with separately bounded
   remainders, supplies pointwise estimates including output spin edges.
8. **Direct terms retained.** The anchor has no atom at its scalar lower
   endpoint B; nevertheless its direct continuum starts there. The full repair
   bound has all three components, with no old 2B thermal advantage.
9. **First-degree initialization.** The previous affine-positivity proof is
   checked at a larger kappa envelope with the new reference coefficient 13.1.
   Its signed barycenter lies inside the cell because both affine endpoint
   tests are positive, not because the source measure was assumed positive.
10. **Tail for the changed operator.** The exact identity
    `r[nu]=R nu-r[(R nu)_low d omega]` uses zero threshold of the tail residual.
    It proves the new complete tail bound; no old scalar-anchor completion
    theorem is silently reused.
11. **Quantifiers.** Endpoint tests in L are extended by derivatives. Finite-a
    logarithmic scaling losses are checked separately. One K0 is specified for
    the displayed tuple, not uniformly over the entire open kappa interval.
12. **Numerical claims limited.** 135 rational comparisons pass at both
    precisions. Prior arithmetic replay succeeds and input bytes are preserved.
    None of these is a count of proved functional-analytic theorems.

## Remaining limitations

The canonical continuation, all-spin arithmetic bound, positive Gram identity,
round-7 quantitative inverse and scalar normalization, and tail quadrature/
modular-limit framework remain inherited analytic premises. The newly written
normalized functional and local analytic bounds require independent scrutiny.
No proof assistant, actual integral-kernel evaluation or spectrum calculation
has been used. The new endpoint is not a sharp impossibility bound and has not
been optimized over all anchor geometries, scales or operators.

The enlarged anchor has many spin rows and very high energy support. One
initial atom per row does not imply a small overall problem. Actual masses,
ceilings, barycenters and exact level decisions remain unevaluated.
