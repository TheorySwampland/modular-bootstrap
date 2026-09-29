# Independent transport review

This review rereads [ENTRY.md](../../ENTRY.md) and checks the nonlinear transport, cumulative-flux, and integer-prefix constructions against the [target spectrum class](../../input/problem.md). The thermal cap, exact pin, spin labels, and fixed-parameter quantifiers are treated as part of the mathematical statements.

## Complete thermal coordinate

The [geometry note](geometry.md) correctly identifies integer spectra with sorted thermal coordinates \(q_{J,n}=e^{-2\pi sE_{J,n}}\), padded by zero. Its coordinate set is a closed subset of \(\ell^1\), so the stated metric is complete. Every positive coordinate is a unit atom; its numerical value is a thermal weight, not a multiplicity. Local finiteness follows because only finitely many coordinates can exceed any positive threshold. A frozen finite pin can be subtracted before the coordinate construction and restored afterwards.

The layer-cake argument proves the exact metric identity

\[
d_s(\mu,\nu)=2\pi s\sum_J\int e^{-2\pi sE}
|N_{\nu,J}(E)-N_{\mu,J}(E)|\,dE.
\]

It also shows that adding the same pin leaves the metric unchanged and that sorted matching costs no more than any labelled matching. Thus sorting after a labelled correction does not invalidate a transport bound. The labelled formulation used for Newton correction keeps one fixed assignment of spins; permutations within a spin sector only change the representation of the same measure.

The staircase endpoint criterion is necessary and sufficient, including its weighted integrability condition. Nonnegative nondecreasing integer-valued right-continuous functions finite at each finite energy give locally finite unit jumps. The thermal norm of their difference bounds the endpoint cap. The bounded-motion criterion follows by comparing ordered counting functions and is equivalent to the displayed multiplicative corridor for \(q\) coordinates.

The note correctly distinguishes completeness from compactness. The supplied cap-one example has no convergent subsequence in \(d_s\), whereas the stronger damping at \(u>s\) makes the same capped family compact in \(d_u\). Summable \(d_s\) transport is a stronger sufficient condition than the bare cap compactness used in the earlier local criterion.

## Uniform nonlinear estimate

The \(C^{1,\alpha}\) constant in the geometry and [shadowing note](shadowing.md) is correct. For one fixed spin label and \(p=y/s\), the second derivative of \(e^{2\pi ixJ}q^p\) obeys

\[
|f''(q)|\le
|p(p-1)|e^{-2\pi[u_*-(1+\alpha)s]b}q^{\alpha-1}.
\]

Indeed, \(q\le e^{-2\pi s\max(b,|J|)}\) absorbs the angular exponential and the nonnegative excess power of \(q\). Integrating \(q^{\alpha-1}\) gives the factor \(1/\alpha\), while \(|v^\alpha-w^\alpha|\le|v-w|^\alpha\) gives the stated Hölder bound. The derivative tends to zero at an empty coordinate. The operator norm from \(\ell^1\) is controlled by the supremum of the column norms, so there is no hidden factor equal to the number of atoms.

The reduced crossing derivative adds the two square-root prefactors and transformed coordinate terms exactly as written. Integrating the derivative bound along a feasible segment gives the remainder constant \(H_K/(1+\alpha)\). These are relative differentiability estimates on the closed feasible box; they suffice for all the stated segment and contraction arguments and do not require an open neighborhood extending to negative thermal coordinates.

## Finite correction and infinite sequence

The frozen-Newton lemma passes. From \(DF(p)B=I\), the operator \(BDF(p)\) is the identity on \(\operatorname{range}B\). Consequently the derivative of \(v\mapsto v-BF(p+v)\), restricted to that range and the stated ball, has norm at most \(M_BH_K(2r_0)^\alpha\le1/2\). Its value at zero has norm \(r_0\), so the radius-\(2r_0\) ball maps into itself. Banach contraction gives a root, and injectivity of \(B\) turns the fixed-point equation into \(F=0\). If \(r_0=0\), injectivity already gives \(F(p)=0\).

The feasibility check correctly excludes adding a new atom through a symmetric ball based at an empty coordinate. Preparing a positive reservoir is a separate step whose cost must be included. Finite support of the initial state and correction range ensures a finite integer output; moving real energies leaves every active label a unit atom. The pin is frozen throughout.

The all-stage theorem then follows from the explicitly assumed summability of preparation and correction costs. It gives a Cauchy sequence in the complete labelled coordinate box, a uniform cap, a locally finite integer limit, and preservation of the pinned gap. Continuity of the local crossing map passes every fixed sampled equation to the limit. Vanishing on the dense physical patch gives zero local crossing, after which the previously reviewed positive-Laplace continuation argument gives all-temperature convergence and full modularity.

No uniform inverse bound is assumed, and no arbitrary analytic residual is asserted to be correctable. The finite matrices may become poorly conditioned; the actual vector \(B_nF_n(p_n)\), feasibility margin, and nonlinear threshold must still satisfy the stated conditions at every stage. The theorem remains conditional until those estimates and the infinite transport sum are proved at the same fixed \(a,b,s\).

## Hot-tail motion

The finite-corridor obstruction is the correct termwise comparison of thermal sums. A common finite bound on every energy displacement preserves both convergence and divergence at each positive temperature. Such a bound cannot remove a hot divergence.

The map \(E\mapsto E^2\) above a cutoff \(R>\max(b,1)\) provides the contrasting density result. It preserves spins, multiplicities, ordering, purity, and the fixed lower prefix. Completing the square gives the stated domination by a constant times the original \(s\)-thermal sum. Its thermal transport cost is exactly the lost \(s\)-thermal mass and tends to zero with the cutoff. Thus it can remove all hot divergences at arbitrarily small \(d_s\) cost while retaining every unit atom. The note correctly makes no claim that this operation preserves crossing.

## Linear flux quotient

The [quotient note](quotient.md) defines a real weighted \(L^1\) Banach space and a bounded crossing map on it. Its derivative-kernel estimate has the correct factor \(C_K/(2\pi s)\); the strict thermal margin supplies the exponential factor at \(b\). For genuine cumulative differences, the integral identity is exact, including changes of atom positions, creation, and escape. Nonlinearity lies in the staircase endpoint constraint, rather than in the flux response.

For a real modular seed, the substitution \(H=D_0+D\) correctly reduces restoration of crossing to \(H\in\ker\mathcal T\) with \(N_\rho+H\) an admissible integer staircase. The cap formula is the signed cumulative thermal identity and its triangle bound. A common exact pin must remain part of admissibility. The converse from an actual target spectrum is immediate from its cumulative difference with the seed.

The homogeneous-direction restriction is also valid. Adding an integer signed measure changes each finite cumulative count by an integer and cannot alter fractional parts. Hence such additions alone cannot integerize a noninteger seed. This does not obstruct real-energy transport starting from an already integer rounded measure, nor does the quotient reduction prove that a suitable kernel element exists.

## Integer prefix and rounded real tail

The original sections of [prefix reduction](prefix-reduction.md), through consistent prefix extension, pass. Both cumulative rounding rules define right-continuous integer staircases. Thresholds approached only at infinite energy create no atom, and there is no new boundary atom at the protected cutoff. Purity and the complete closed prefix are preserved.

Downward rounding preserves every convergent thermal cap because its cumulative count is no larger than the original count. The full-spin sum

\[
S_t(H)=(2\lfloor H\rfloor+1)e^{-2\pi tH}
+\frac{2e^{-2\pi t(\lfloor H\rfloor+1)}}{1-e^{-2\pi t}}
\]

is exact. The physical and complex transform errors follow by integrating the bounded discrepancy, including the stated \(|y|/u\) factor in the complex estimate. The uniform lens bound uses \(s<y,y'<1/s\) and does not claim convergence below \(s\).

The hierarchy's reverse implication uses downward rounding and, for an uncompressed infinite tail, finite truncation, both preserving the common cap and exact pin. Their displayed errors tend to zero, so local compactness and analytic continuation apply. The cap survives lower semicontinuity. The later finite compression refinement removes the need for this truncation in the sampled hierarchy, as checked below. With a direct cap the sufficient argument needs \(0<s<1\); the extra two-temperature gap condition is needed only to derive a canonical cap, as the note explicitly states.

The consistent-prefix variant is valid because every closed bounded-energy restriction eventually stabilizes. Monotone convergence preserves the cap of the union, and the two capped tails give the factor \(2B_KM\) in the comparison estimate. Feasibility at one prefix does not imply extendability, and the note does not make that inference.

## Exact finite tail representation

The added compression lemma passes without a compact-support premise. The thermal weight turns the possibly infinite-mass tail into a probability measure. Its \(2n\) real observation coordinates are bounded because every sampled point and its transformed point have damping strictly greater than \(s\). Thus their expectation exists.

The supplied finite-dimensional barycenter argument correctly puts the expectation in the actual convex hull of the feature values, rather than merely its closure. In the relative interior of the closed hull, a small enclosing simplex can be approximated by points of the actual hull without losing the enclosing property. On a relative boundary, the supporting affine functional is nonnegative relative to its mean and has expectation zero, so it vanishes almost surely. Restricting to that supporting hyperplane reduces affine dimension, and iteration terminates. This argument needs integrability but no boundedness or closedness of the original feature set.

The affine-dependence reduction then gives at most \(2n+1\) actual feature points. Choosing their masses as \(T p_\ell e^{2\pi sE_\ell}\) preserves the cap and every one of the \(n\) complex crossing observations exactly. Since the selected points belong to the strict tail domain, no atom at the cutoff or infinity is introduced. The zero-cap case correctly gives an empty tail.

Cumulative rounding of this finite tail changes counts only at its original support energies. Hence the rounded integer tail has at most \(2n+1\) distinct support points and is already finite. Its multiplicities need not be bounded by the number of observations. This validates the revised sampled-hierarchy proof. The note correctly excludes using finite-sample compression to preserve an unsampled uniform-patch bound or infinitely many modular identities.

## Quantitative prefix count

The cutoff in equation (26) and its explicit constant condition are correct. Put \(L=\log(n+e)>1\) and \(\lambda=2\pi\sigma\). Before taking the maximum with \(b\), its substitution into the spin-sum bound yields

\[
nB_KS_\sigma(H)
\le B_Ke^{-C}
\frac{2(\log n+2\log L+C)/\lambda+c_\sigma}{L^2}
\le B_Ke^{-C}\left(\frac{6+2C}{\lambda}+c_\sigma\right).
\]

Increasing the cutoff to \(b\) decreases the exact spin sum. The displayed condition therefore gives the claimed error for every \(n\ge1\), not just asymptotically.

The cap bounds the protected integer unit count by \(Me^{2\pi sH_n}\), which has the stated order \(M n^{s/\sigma}[\log(n+e)]^{2s/\sigma}\). Because \(s/\sigma<1\), this is sublinear in \(n\) at fixed parameters. The statement is correctly limited to a bound on the number of protected integer states in a feasible stage. Exact compression alone leaves tail energies and real weights uncontrolled; the separately budgeted truncation below bounds the resulting integer candidate's energies and multiplicities. Search complexity and feasibility remain unresolved.

## Sparse bounded integer corollary

The final equations (28)–(30) pass. Compressing an exact spectrum preserves its selected zero residuals and cap, and downward rounding introduces only the stated rounding error. The rounded tail has at most \(2n+1\) distinct support sites because its cumulative count can jump only at the compressed support energies. The prefix's distinct-site count is at most its unit-state count. Together with equation (27), this proves the total bound \(2n+1+o(n)\) at fixed parameters. It is a count of distinct spectral points, not total multiplicity.

For the energy-bounded version, the constant in \(H_n\) is chosen to allocate at most \(1/(2n)\) to rounding. With \(M>0\), equation (30) gives

\[
B_KM e^{-2\pi(\sigma_K-s)L_n}\le\frac1{2n}.
\]

This remains valid if the logarithm in that equation is negative, because \(L_n\) is the maximum of the logarithmic threshold and \(H_n\). Discarding rounded atoms above \(L_n\) therefore uses at most the other half-budget. Since \(L_n\ge H_n\ge b\), it preserves the whole protected prefix and exact pin, reduces the cap, and cannot increase support size. Every remaining unit atom contributes at least \(e^{-2\pi sL_n}\) to the cap, giving the stated total multiplicity bound \(\lfloor Me^{2\pi sL_n}\rfloor\).

Necessity of the bounded hierarchy follows from this construction, and sufficiency follows from the fixed-cap local criterion because each fixed sampled residual tends to zero. The zero-cap case is correctly excluded by the unit pin. The displayed logarithmic order of \(L_n\) follows directly from the maximum defining it. The corollary proves an equivalent finite, sparse, energy-bounded feasibility hierarchy; it supplies neither a solver nor uniform error \(1/n\) throughout the unsampled patch. The final [branch summary](README.md) preserves these distinctions.

## Verdict

The reviewed transport geometry, nonlinear shadowing theorem, flux quotient, prefix hierarchy, finite-tail compression, quantitative cutoff, and sparse energy-bounded integer corollary are valid as stated. The required labels, gap pin, thermal margins, cap, and fixed-parameter conditions are explicit. No uniform inverse or completed infinite correction scheme is assumed. The principal unresolved premise is still the construction of all feasible stages, or summably many validated transport corrections, at each required fixed parameter value.
