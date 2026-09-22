# Finite physical moment certificate

At a = 200, the actual all-spin vacuum-source moments of orders 32 through 44 admit an explicit signed scalar shell profile with

\[
\boxed{\|r/H\|_\infty<3.2990\times10^{-4}<10^{-3}.}
\]

The profile vanishes outside 40 < E < 42. It matches these thirteen moments exactly. This certificate concerns the vacuum-only ordinary source and the stated moment family; it does not impose the full threshold or control the complete Schur energy.

## Object and bound

Use κ = 1/10, β = 1/5, γ = 1/4 and the exact reserve and windows from the [physical cost theorem](physical-moment-cost.md). Let W denote the minimum relative norm of a scalar shell output matching orders 32 through 32 + N of the actual distributed source. The following are outward-rounded consequences of the stored ball enclosures:

| a | N | Matched order | Lower bound for W | Upper bound for W | Upper bound for explicit profile |
| --- | --- | --- | --- | --- | --- |
| 200 | 4 | 32–36 | 2.00418 × 10⁻¹⁸ | 3.01530 × 10⁻¹⁴ | 2.61133 × 10⁻¹⁴ |
| 200 | 12 | 32–44 | 1.77063 × 10⁻⁸ | 3.80929 × 10⁻⁴ | 3.2990 × 10⁻⁴ |

The first calculation checks the numerical procedure on five moments. The second reaches N = floor(a/16), the band selected by the growing-family theorem. These two finite points do not establish any new large-a rate.

The [Gram theorem](physical-cost-gram.md) defines the actual source vector b, positive Gram matrix G, and physical basis kᵢ on I = [4/25, 1/5]. The explicit profile is

\[
z(x)=\sum_{i=0}^{N}(G^{-1}b)_i k_i(x),\qquad
r_0(E)=H_{200,0}(E)z(1-E/50)
\]

on 40 < E < 42, with all other values and spin rows zero. The identity Gu = b proves exact moment matching; the bound on z follows from the proved weighted derivative estimate. Topological support may include the shell endpoints, but the measure has no endpoint atoms.

The calculation evaluates the denominator-one vector b¹ and encloses the rest of b. It does not substitute b¹ for the actual target. The coefficient correction G⁻¹(b − b¹) remains part of the exact profile formula, with its full norm contribution bounded.

## Validated calculation

The [standalone program](verify-physical-cost.py) uses python-flint 0.9.0 with FLINT 3.6.0 and one internal thread. It evaluates the exact Bessel windows as entire hypergeometric functions. An entire sinhc representation regularizes the vacuum factor at zero; the nonzero-spin substitution E = √(J² + t²) removes the reference-measure singularity. All spin labels through |J| = 20 are included, with exact parity doubling for J > 0 and a zero-length endpoint row.

Complex-ball integration receives the required analyticity flag at every remaining square root. Requested tolerances are targets; the certificate uses the actual finite returned enclosures. Gram positivity follows from the analytic independence theorem. Interval inversion then encloses the inverse of the actual Gram matrix; positive inverse diagonals alone are not used to prove Gram positivity.

The five-moment calculation uses 256-bit arithmetic and 115 validated integrals. The thirteen-moment calculation uses 384-bit arithmetic and 351 validated integrals. The complete matrices, source integrals, parameters and interval results are stored in [the five-moment certificate](physical-cost-4-certificate.json) and [the thirteen-moment certificate](physical-cost-12-certificate.json).

The actual-source correction uses the inherited bound

\[
|q^{\rm vac}_{a,J}(E)-q^{(1)}_{a,J}(E)|
\le512aE\,e^{2\pi\sqrt{aE}}.
\]

The exact uniform window bounds and the diagonal of G⁻¹ give the quadratic error bound Eᵘᵖ from the Gram theorem. If B¹ is the computed denominator-one quadratic norm and M the proved derivative constant, then

\[
\frac{B^1-E^{\rm up}}{\sqrt{|I|}}
\le W\le2\sqrt M(B^1+E^{\rm up}),\qquad
\|r/H\|_\infty\le\sqrt{3M}(B^1+E^{\rm up}).
\]

The lower expression is positive in both cases. This transfer controls arbitrary coefficient cancellation, including the ill-conditioned Gram solve.

## Reproduction

From the repository root, recompute both records:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-physical-cost.py
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-physical-cost.py --N 12 --bits 384 --tolerance-bits 300
```

The faster replay reconstructs the interval matrix certificate without repeating quadrature:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-physical-cost.py --replay research/modular-bootstrap-kappa-bound/output/physical-cost-4-certificate.json
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-physical-cost.py --replay research/modular-bootstrap-kappa-bound/output/physical-cost-12-certificate.json
```

Both replays verify the actual cost and explicit-profile bounds below 0.001. The records preserve the full working precision with guard digits. The first thirteen-moment run revealed that a 50-digit export made the stored matrix too uncertain to invert; that export was replaced by a fresh run with adequate serialization. Independent replay at 768 bits passed on the final records.

The [independent audit](../work/physical-cost-pilot-review.md) checks the analytic formulas, integration contract, interval arithmetic, saved-data replay and scope. The integration semantics were checked against the [official python-flint documentation](https://python-flint.readthedocs.io/en/latest/acb.html), inspected on 2026-09-22; the installed pinned version was also inspected directly.

## Remaining condition

The certificate supplies a concrete finite-dimensional formula for a cheap exact physical moment profile. It provides no integer spectrum, no complete S/T repair and no new feasible κ. The subsequent [angular theorem](scalar-shell-energy.md) proves that no scalar-only output, including this profile, meets the proposed asymptotic complete-energy cap. The [finite residual diagnostic](riesz-residual.md) separately certifies omitted moments and a threshold-sensitive energy lower bound at a = 200. Spinning output or a stronger spatial observation estimate is therefore required to continue this route; the certified moment and reserve bounds remain valid.
