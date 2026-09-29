# Independent review of the thermal obstruction barrier

A separate proof reviewer read the unit entry and target problem and independently checked both results in [thermal-resolution.md](thermal-resolution.md). The review concerned the actual vacuum, exact integer counts, all sufficiently large **real** \(a\), the precise gap, and the canonical thermal cap.

## Fixed observation

The reviewer verified the exact matrix decomposition

\[
A_{ij}=t_i^{-1/2}e^{-2\pi a(t_j-t_i)^2/t_i}
-\sqrt{t_i}e^{-2\pi a(t_it_j^2-2t_j+t_i)}.
\]

The cold exponent is strictly positive for fixed \(t_i,t_j>1\); the normalized actual-vacuum source tends to \(\sqrt{t_i}Q_{t_i}\). Thus the positive real coefficients tend to \(t_jQ_{t_j}\).

After integer rounding, only the explicit exponentially small rounding residual remains. The energy Jacobian tends to the nonsingular diagonal matrix \(\operatorname{diag}(-2\pi Q_{t_i}/\sqrt{t_i})\), and the Hessians are uniformly bounded on a fixed energy-shift box. A uniform contraction argument gives exact shifted energies. The reviewer specifically checked that jumps in rounded multiplicities do not create an exceptional set of real \(a\): the estimates apply separately and uniformly at every sufficiently large value.

The strict bulk-to-pin energy separation and the canonical cap asymptotic were verified. The reviewer emphasized that the allowed range is \(0<\kappa<\min_i t_i^2\), that the thermal kernels need not be positive at small energy, and that the theorem concerns the stated finite values rather than full modularity or an arbitrary prescribed prefix.

## Growing observation

The reviewer verified the explicit Gaussian row sum, the cold exponent minimum at \(t_i=t_j=1+C/\sqrt a\), and the Neumann positivity estimate

\[
\|w-w^{(0)}\|_\infty\le3q_0/31.
\]

This estimate leaves strict slack, so the normalized **rounded** coefficients also remain within \([q_0/2,2T_*]\). The main Jacobian offdiagonal-to-diagonal row ratio is at most \(1/16\), its diagonal is at least \(\pi q_0/T_*^{3/2}\) in magnitude, and cold row corrections tend uniformly to zero. The inverse and the Hessian row sums are therefore bounded independently of the growing dimension.

The uniform rounding bound is

\[
\|F_a(0)\|_\infty\le\frac{1+\sqrt{T_*}}2\,m e^{-4\pi a},
\]

which gives exact energy shifts of the claimed order. The cap ratio is at most a constant times

\[
m\exp[-2\pi a(T-T_*)^2/T]
\]

plus the negligible pin contribution. The reviewer also justified including \(\kappa=1\), since the unshifted bulk energies then exceed the pin by at least \(2C\sqrt a+C^2\).

## Scope

The review approved the conclusion that these specified finite thermal families cannot yield an asymptotic actual-vacuum integrality exclusion: explicit integer candidates satisfy all their premises. It did not approve any inference of full S invariance, a new κ existence interval, a sharp thermal resolution threshold, or a statement covering off-axis observations, denser samples, or infinitely many constraints at fixed \(a\).

The large-\(a\) construction is independent of the earlier finite-jet theorem and of inherited repair assumptions. The prior theorem is cited only to distinguish the observation families.
