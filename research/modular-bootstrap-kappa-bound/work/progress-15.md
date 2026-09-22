# Separate spin-row construction and actual response

Date: 2026-09-23. Research continued after commit 4732390. This batch introduces an explicit construction with different tests and gives certificates that retain the known support and actual response. It establishes no new feasible κ, endpoint result or sufficient complete-energy bound.

## Explicit polynomial family

The [row-polynomial theorem](../output/row-polynomial-cost.md) puts a Legendre Riesz density on the common shell (9a/40,6a/25) for every source spin |J| ≤ a/10. Its coefficients are finite integrals of the actual signed source. The density-to-numerator conversion preserves the physical reference measure exactly. Degree L = floor(a/4) matches approximately a²/20 independent ordinary moments at relative-cost rate below −3/4.

The scalar square-root variant changes the scalar interpolation coordinate to s = √E. With L = floor(a/8) on nonzero rows and degree 2L + 1 in s on the scalar row, it matches approximately a²/40 ordinary conditions at rate below −23/40. It includes the exact g_C moment. Only the scalar constant is excluded from the Hilbert test family; its ordinary pairing is finite by the actual source's linear zero at the origin.

These two constructions do not automatically preserve the earlier Bessel thermal-angular union. Every ordinary row mass is zero, so the energy-independent central kernel acts as zero directly on their numerator f. The square-root variant also kills the direct scalar rank term. No invariant-subspace claim for P_C⁻¹ is made. The actual coefficient estimates additionally give finite Hilbert and ordinary total-variation bounds with rates z below 2π. The inherited sharp inverse and existing spatial theorem then control the completed far region E ≥ 2a at rate z − 2π < 0, without changing the inverse cutoff. The near region remains open.

The [independent review](row-polynomial-review.md) checks all equations (1)–(33), both Legendre normalizations, the source domain, shaped shell, exact signs, growth margins, dimensions, input bounds and far-region scope. The root also read the complete proof and inspected the primary DLMF integral representation directly. No large numerical integration or actual coefficient enumeration was performed.

## Support and fixed source

The [supported energy theorem](../output/support-energy-transfer.md) replaces the unrestricted moment-null compression by U*(J_F − Q_F)U. Its restricted Gram inverse is understood on the range, so coincident or zero rows cause no false invertibility assumption. The energy correction may remain indefinite. Support monotonicity follows from subspace variation, while the full inverse and its certified approximation error are retained.

For a fixed low source the theorem keeps the source–shell cross term, gives a one-parameter finite upper bound for reserve-feasible fits, and constructs the exact minimizer of a conservative finite quadratic form. That candidate has the right support and moment target. Its pointwise reserve and true threshold still require verification. Full independent and root reads passed; no matrix spectrum was evaluated.

## Actual scalar response

The [response row](../output/scalar-response-row.md) is ψ = P_C⁻¹g_C, rather than g_C. Its scalar origin coefficient is α = 1 − 12⟨g_C,P_C⁻¹g_C⟩ < −9/400. An analytic continuation argument proves that ψ is independent of the original thermal-angular union plus g_C even on the specified small spin patch. A positive weighted distance gives the exact extra reserve cost; a weighted Gram residual gives an explicit correction. Neither supplies an adequate growing-scale cost bound. The note also constructs shell directions with all old matches zero and nonzero actual square-root response, proving that input matching is not a substitute for response matching.

The [polynomial response capacity](../output/row-response-capacity.md) uses a different, shorter independence argument. The continued scalar response is entire in √E, is O(√E) along the positive energy axis by the compact-input kernel bound, and has the stated origin coefficient. If it agreed with a finite half-power polynomial on a scalar interval, continuation and growth would force it to be α√E everywhere on the scalar input row, contradicting positivity of ⟨g_C,P_C⁻¹g_C⟩. Thus either row-polynomial family permits a further scalar correction preserving all its old constraints, ordinary mass and the existing g_C overlap. This is finite-scale compatibility, not preservation of the old cost exponent.

Both response arguments received independent derivation and complete root reads. They retain the difference between a continued row formula and a zero-extended Hilbert vector, and between local ordinary constraints and full-band Hilbert tests.

## Literature check and continuation

A [bounded literature audit](universal-update.md) inspected recent primary candidates without changing the HMR bound. Some candidates require extra assumptions or supply finite-scale numerical information. Exact checks of one recent claimed no-go paper's displayed identities fail; the root inspected those formulas and the earlier elliptic-point paper's extra truncation premise directly. The audit records its search scope and does not claim exhaustive absence of a stronger result.

The next quantitative task is the actual direct residual of the explicit row profiles. Uniform approximation of the kernel, the actual signed source paired with a Legendre projection residual, and the completed inverse response are different quantities. Parallel work also studies whether the scalar response growth differs from the sharp full inverse rate. These active investigations do not alter the accepted existence input or the conditional κ bracket.

Local links, control bytes, index scope and whitespace are checked before committing. Only named files of this unit are staged; concurrent work remains excluded. The exploration goal remains active.
