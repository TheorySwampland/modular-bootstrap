# Review record and limits

## Executed checks

1. Replayed the included round-4 standard-library verifier: all 121 comparisons passed. This is an arithmetic replay, not an independent proof audit of its new operator lemmas.
2. Ran the round-5 verifier: all 146 numerical comparisons passed.
3. Ran round 5 at 256-bit square-root precision with doubled logarithm and pi series lengths: the same 146 comparisons passed.
4. Recomputed both endpoint values separately with high-precision floating arithmetic as a diagnostic; the exact-rational sign enclosures are the actual certificates.

## Points checked analytically in this round

- Raising the comparison majorant from exponent 7 to 8.8 requires a new positive-background bound. The global sinh estimate gives exponent 8.85 with the spin-edge factor intact.
- The old short-cell positivity lemma cannot be applied verbatim. The replacement proof has a smaller exponential separation, coefficient 1/40, and new reserve denominators, and covers every L>=T by derivatives.
- At the new auxiliary scales, the minimum xi-cell length is the scalar-row endpoint value, not sqrt(U-T). The new prefactor uses the minimum of both endpoint lengths.
- The minimum initial action at the chosen integration fraction is at the high-spin end m=R0/R, not m=1/R. The interval verifier exposed the opposite ordering in an intermediate parameter calculation; the final proof and certificate use the smaller value and explicitly certify the ordering.
- R0=2.4 does not satisfy the old R0>3 sufficient condition. The replacement reference proof includes the direct anchor on [2b,3b], so it does not assume that this density is absent above T.
- The delayed cutoff is a genuine modification of the common initial cutoff rule. Its admissibility is proved from the exact local repair identities and a newly stated unrestricted-B completion estimate; it is not inserted into the old twice-cell-scale lemma.
- All four complete exterior terms are retained. The direct-anchor term starts at 2B and uses that support in its thermal comparison.
- Tail cutoffs may be below an earlier completion cutoff; previous cell endpoints, not previous exterior supports, are what must be protected.
- Neither numerical endpoint is a global maximum over all auxiliary choices, let alone an obstruction to spectra beyond it.

## Foundational dependencies not discharged

The canonical modular kernel and its arithmetic continuation, positive compression/Gram identity, full-space inverse/anchor arguments inherited from round 4, prescribed-count integer quadrature, and modular-limit argument remain analytic premises. A small residual, a parameter certificate, or a hash replay does not independently prove those premises.

No spectrum, matrix, continued coefficient, moment vector, exact mass branch, or new selected node was evaluated. No existing repository or adopted spectrum was altered.
