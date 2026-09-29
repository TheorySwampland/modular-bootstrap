# Independent proof review

A separate reviewer read the unit entry, full target problem, prefix-reduction theorem, and [the completed criterion note](criterion.md). The review checked the fixed-prefix convex geometry and then the quantitative extension argument. No substantive mathematical defect remained after the following clarifications.

## Geometry and dual

The reviewer independently derived the actual strict-tail convex hull, its compact closed-tail closure, and the support-function alternative. The necessary assumptions are a cap inequality rather than a prescribed exact tail mass, purity with integer spins, and sample heights strictly above the cap temperature on both sides of S. Under these assumptions, infinity contributes only the zero generator, representing unused cap.

The reviewer supplied and checked the thermal boundary example at \(z=2i\), \(s=1/4\), \(H=1\). Its strict feasible interval is \((Bf(1),0]\), while the closed relaxation includes \(Bf(1)\). Thus ordinary support inequalities alone do not solve the strict-cutoff problem. The endpoint forces all weighted mass to have energy 1, but does not fix its spin distribution.

The reviewer checked the finite-depth facial-reduction alternative. One must intersect the **actual** generator set with a contact hyperplane, then take its closed convex hull again. Intersecting only the old closed hull can retain missing boundary generators and falsely assert feasibility.

The all-domain exponential envelope and energy-derivative mesh bound are valid. A certified mesh bound plus the analytic energy-tail bound covers every allowed integer spin; grid infeasibility without these error estimates is not an exclusion certificate. The final text explicitly requires the truncation parameter \(L\ge H\).

## Reserve and extension

The augmented reserve matrix records both crossing coordinates and the cap, with a zero generator for unused cap. The reviewer verified the correction sign after layer rounding:

\[
v=(A(\sigma-\widetilde\sigma),\ P_{\sigma-\widetilde\sigma}(s)).
\]

A right-inverse correction \(c\mapsto c+Rv\) therefore restores every sampled equation and the cap identity. The positivity condition \(|Rv|<c\) is sufficient, with no claim that rank alone supplies a useful margin.

The cumulative error estimate remains valid when rounding only the finite layer \((H,H']\). Its cumulative discrepancy is constant after \(H'\); the Laplace integration continues to infinity and includes this contribution. Downward rounding gives nonnegative released thermal budget. Reserve atoms strictly above \(H'\) preserve the enlarged integer prefix and its gap pin.

The prefix-energy derivative estimates and stable dual exclusion margin were checked. In the norm formula, a zero row of the right inverse is interpreted using \(c_\ell/0=+\infty\).

The interior-search statement is valid in the effective finite-dimensional span. An interior source has a finite positive representation using generators that affinely span that space. More than \(m+1\) columns may be needed for an explicitly positive rank-spanning reserve; a square's center illustrates why a simplex of the original vertices should not be assumed. Positive coefficients and full rank survive sufficiently small perturbations, permitting rational energy search and certified solves for robust configurations.

## Scope and boundary anchor

A cap-boundary sample requires separate treatment. At \(s=1/2\), \(z=2i\), the weighted kernel approaches \(-1/\sqrt2\), so escaping weighted mass can retain a nonzero crossing contribution. The closure target \(-B/\sqrt2\) is not attained by any actual finite-energy tail of cap at most \(B\). This obstruction is recorded explicitly; the decaying compact-body and support-oracle formulas retain their strict-height assumptions.

The reviewer found no upgrade from finite sampled completion to full modularity or to a new κ interval. Neither all-depth reserve availability nor a uniform comparison of reserve margin with rounding error is proved. The final note labels these as the remaining construction tasks.
