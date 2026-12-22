# Operator compression review

**Verdict: accepted under the stated inherited analytic assumptions.** This review read [operator-compression.md](../output/operator-compression.md) in full and independently checked equations (1)–(20) against the cited [global inverse input](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md), the [anchor input](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md), and the ordinary mass-domain identity in [low-band-kernel.md](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/common/low-band-kernel.md), equations (R180), (R186), and (R191). The latter unit was read only. A separate reviewer independently rederived the singular-threshold estimate.

The result is a full operator approximation and a certificate framework for continuous shell outputs. It is not a finite thermal-moment certificate, a supplied numerical inverse, or a new complete spectrum construction.

## Operator estimate

Every shaped point in \(\Omega_C\) has energy at most \(D=2C\), and every nontrivial Hilbert row has \(|J|<D\). Zero extension into the rectangular band is isometric. The shaped operator is its orthogonal compression, so both the analytic input-row estimates and rectangular coercivity transfer. The conservative lower bound \(e^{-51000D}\) is consequently valid without using an asymptotic inverse theorem as a finite-scale certificate.

GI9 defines entire output functions after the scalar row is divided by \(z=\sqrt{E/D}\). GI13 bounds every such row for every unit Hilbert input on the disk of radius 1000. Cauchy's estimate therefore bounds the Taylor tail after degree N by

\[
e^{12700D}\sum_{k=N+1}^{\infty}1000^{-k}
=\frac{e^{12700D}1000^{-N}}{999}.
\]

Restoring the scalar factor is essential: its squared Hilbert contribution is exactly bounded by \(\int_0^D(E/D)dE/E=1\) times the squared tail bound. The nonzero rows contribute at most \(2D\log(2D)\) times that bound. This verifies the operator norm in (4), not merely the error for the prescribed source.

The Taylor coefficients are bounded linear functionals of the input and thus have Hilbert representatives. There are at most \((2D+1)(N+1)\) output basis vectors, giving the stated rank. Selfadjointness of the true operator implies that symmetrization does not enlarge its norm error. The inverse error in (6) follows from the resolvent identity and the lower bound \(m-\tau_N>0\). Substituting the degree in (7) gives \(\tau_N\le m^2e^{-qD}/2<m/2\) and hence \(e_N\le e^{-qD}\), with exactly the displayed constants. For fixed geometry and requested exponential rate, N is O(a) and the rank is O(a²).

## Threshold domain

The scalar threshold coefficient is constant at the origin, so it does not represent a bounded functional on \(L^2(dE/E)\). The note avoids that invalid operation. It first composes the ordinary mass functional with the smoothing kernel and then takes the Hilbert representative h. The input estimate gives

\[
|h_J(E)|
\le4\sqrt D\,K_0D\sqrt E
\sum_j\int_{e\le D}\sqrt e\,d\omega_j
\le12K_0D^{7/2}\sqrt E.
\]

The cumulative first energy moment then gives \(\|h\|\le12\sqrt3K_0D^{9/2}\), as in (9). These same majorants justify Fubini and absolute ordinary integrability.

The raw Taylor approximation has scalar remainder at most \(\delta_N\sqrt{E/D}\), whose ordinary mass integral is \(2\delta_N\). For each nonzero row, \(|c_J|=2d(|J|)\le4\sqrt D\), its reference mass is at most \(\log(2D)\), and there are at most 2D rows. This gives the exact factor \(2+8D^{3/2}\log(2D)\) in (10). Restriction to the shaped region can only decrease these majorants.

The notation \(h_N\) is correctly defined by the ordinary functional \(f\mapsto\mathfrak a((F_Nf)d\omega)\). It is not a Hilbert adjoint applied to the inadmissible vector c. Its finite-dimensional representative belongs to \(\operatorname{ran}F_N^*\).

For an ordinary Hilbert numerator f, \(\sigma=P_C^{-1}f=f-R_C\sigma\) belongs to the ordinary mass domain. Equation (11) follows immediately. This is the shaped version of the already established response identity (R191), whose hypotheses distinguish the Hilbert space from the absolute weighted mass domain. Vacuum deletion satisfies both requirements, and a bounded shell output has finite ordinary mass because the shell is away from zero and has finite reference mass.

The note also correctly retains the raw Taylor operator for \(h_N\) while using the symmetrized operator for the inverse. Equation (12) is explicitly a proxy for the true threshold. Identifying it with the literal threshold of the approximate Hilbert seed would require an additional argument, and no such identification is made.

## Uniform error and finite optimizer

The low numerator and shell output have disjoint support, so \(\|(n,r)\|\le Z_\varepsilon\). The quadratic inverse error is consequently at most \(e_NZ_\varepsilon^2\). The threshold coefficient error satisfies

\[
\|P_C^{-1}h-\widetilde P_N^{-1}h_N\|
\le H_De_N+\frac{b_N}{m-\tau_N}=\rho_N,
\]

which proves both the threshold bound in (13) and the later shell-row estimate. These estimates are uniform over the entire continuous box, including every spin row. Exponentially growing source and reserve norms can be absorbed by increasing the fixed linear coefficient in N; this controls approximation error, not the optimizer's value.

The chosen finite space \(\operatorname{ran}F_N+\operatorname{ran}F_N^*\) is the appropriate one. It contains both the symmetrized correction and the raw threshold representative. Using only the range of the symmetrized correction could omit \(h_N\) after cancellations. On this finite space, the inverse formula (14) is exact; the orthogonal complement retains the identity operator rather than being discarded.

For the proxy quadratic, the shell gradient of half the energy is exactly

\[
r+U_AM_N(z_0+U_A^*r).
\]

The threshold condition is the scalar equation stated above (15). Under its strict interior margin, the scalar supporting multiplier exists despite the box having empty Hilbert-space interior. The normal-cone condition is equivalent to the clipped functional equation (16). The full inverse is positive even when \(M_N\) is indefinite, so the proxy objective is strictly convex and the output is unique. The note correctly limits finite-multiplier claims at an extremal threshold and handles a zero threshold row separately.

This is a finite-coefficient characterization with exact continuous integrals. The coefficient functions include Taylor-functional representatives and their Gram data, which have not been numerically evaluated. Neither pointwise clipping nor the moment equations can be replaced by sampling without additional certification.

## Exact threshold correction

The true row \(u=c_A-\pi_AP_C^{-1}h\) equals the spatial criterion's \(S^{-1}\zeta\). Indeed an output variation \((0,r)\) has seed variation \((-P_B^{-1}KS^{-1}r,S^{-1}r)\); applying the ordinary threshold functional gives \(\langle S^{-1}\zeta,r\rangle\). Applying (11) to the same variation gives the displayed full-compression row. This proves equality as bounded shell functionals.

For \(p=H\operatorname{sgn}\widetilde u_N\), one has \(\|p\|_2\le\|H\|_2\) and

\[
\langle u,p\rangle
\ge\int_AH|\widetilde u_N|\,d\omega
-\rho_N\|H\|_2=\alpha_-.
\]

Thus the exact correction (17) is well defined when \(\alpha_->0\). It repairs the true threshold, preserves the full box under (18), and changes the true energy norm by at most the second term in (19). The first term in (19) follows from the uniform inverse error, and the sum is the triangle inequality in the positive \(P_C^{-1}\) metric. These are bounds for the total compact seed energy, including the low source. No approximate threshold equality is silently substituted for the exact one.

## Exclusion certificate

The added relaxed-threshold lower certificate (20) is accepted. Every truly threshold-feasible output in the full box lies in the proxy slab by (13). For each such output, the true energy is at least its proxy energy minus \(e_NZ_\varepsilon^2\). Taking the proxy minimum over the larger slab therefore gives the stated lower bound on the true constrained minimum. An empty slab implies an empty true feasible set.

The proxy minimum exists because the box is weakly compact, the affine slab is weakly closed, and the positive quadratic is weakly lower semicontinuous. Strict convexity makes its minimizing output unique. Its normal-cone formulation has the same finite coefficient functions as (16), with the scalar multiplier associated to an interval constraint; the stated qualification for a feasible set confined to an extremal threshold remains necessary. A negative lower bound is harmless, while a lower bound strictly exceeding the proposed total-energy budget supplies the asserted exclusion. This conclusion still requires a rigorously established bound for the continuous proxy minimum; a sampled optimization or an unevaluated finite system is not itself a certificate.

## Evidence scope

No mathematical defect was found in the displayed approximation or certificate bounds. The inherited canonical kernel, analyticity, and positive compression remain explicit analytic premises. Certified evaluation of the finite data and continuous integrals, an actual candidate satisfying the strict correction margins, a successful asymptotic energy bound, and the remaining positive-integer spectrum construction are still required. The current result supplies none of those computations by implication. No new point evaluator, finite quadrature rule, or optimal-κ claim is present.
