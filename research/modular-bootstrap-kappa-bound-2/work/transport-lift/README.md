# Nonlinear transport route

This branch provides a functional setting that survives real energy shifts, together with two precise bridges from finite work to an exact integer spectrum. It does not construct every required stage or improve the κ interval.

The [thermal transport geometry](geometry.md) represents unit atoms by \(q=e^{-2\pi sE}\), ordered within each integer spin. The thermal cap is the \(\ell^1\) norm, and the intrinsic distance equals the weighted \(L^1\) norm of cumulative counting discrepancy. The state space is complete, full crossing has a uniform \(C^{1,\alpha}\) estimate on a suitable complex patch, and real fractional energies require no change of function class.

The [finite-prefix hierarchy](prefix-reduction.md) removes integrality from the high-energy tail. At each stage, only a finite prefix must be integer; the remaining positive real tail has one cap and finitely many local crossing constraints. Downward cumulative rounding preserves the cap and changes crossing by \(O((H+1)e^{-2\pi\sigma H})\), independently of tail density or mass. For \(n\) complex samples, an exact compression represents that real tail with at most \(2n+1\) atoms while preserving every sample and the cap. A logarithmic cutoff gives a protected integer count of order \(n^{s/\sigma}(\log n)^{2s/\sigma}\), times the fixed cap, with \(s/\sigma<1\).

After rounding, the compressed tail uses the same support sites with integer weights. At fixed parameters, the equivalent hierarchy for \(n\) specified complex samples and sampled error \(1/n\) therefore needs at most \(2n+1+o(n)\) distinct spectral points. A separate thermal truncation gives an explicit finite energy ceiling and multiplicity bound. These sampled checks alone do not give uniform error \(1/n\) throughout the patch.

This is an exact all-stage equivalence, not a claim of feasibility. For a fixed prefix the measure-valued tail problem is convex; locating a suitable prefix and tail remains unresolved. Compression itself does not supply an energy bound or a solver; the finite ceiling uses a separately budgeted truncation error.

The [nonlinear shadowing theorem](shadowing.md) gives a complementary sufficient condition. Each finite correction can use a poorly conditioned right inverse, provided its actual predicted displacement satisfies an explicit nonlinear stability inequality and the total thermal transport cost over all stages is summable. The theorem preserves the exact gap pin and gives a full modular integer limit. No current argument verifies these conditions at every stage for the existing candidates.

The [flux quotient](quotient.md) identifies the remaining lifting question exactly. Crossing is linear in cumulative flux, while an admissible integer endpoint is a counting staircase. A continuous correction that merely undoes rounding returns the real seed. A successful crossing-only correction must select a homogeneous flux whose addition makes an integer staircase with a controlled cap.

The geometry also distinguishes two limits. Uniformly bounded total energy motion preserves any hot-temperature divergence of the starting reservoir. In contrast, moving a sufficiently high tail from \(E\) to \(E^2\) restores convergence at every positive temperature, preserves purity and the pin, and has arbitrarily small thermal transport cost. The latter freedom is available in the new state space.

The [independent review](review.md) checks the theorem, its nonlinear estimate, the flux reduction, and the finite-tail compression. The original fixed-\(a\), exact-gap, all-stage, and all-sufficiently-large-real-\(a\) requirements remain in force.
