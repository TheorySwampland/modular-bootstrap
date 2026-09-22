# Independent review of the scalar-output energy obstruction

Date: 2026-09-22. Status: independent analytical PASS, including a separate source-saddle check and a read-only replay of the exact arithmetic. This note reviews the theorem to be recorded in [scalar-shell-energy.md](../output/scalar-shell-energy.md). It also identifies the exact scalar-output minimization problem, so the new result is not confused with a worst-vector spinning inverse bound.

The reviewed conclusion is stronger than failure to match omitted thermal moments: at the benchmark \(\kappa=1/10\), \(\beta=1/5\), \(\gamma=1/4\), every compact output whose nonzero-spin shell rows vanish has square-root total energy at least \(\exp\{4\pi M(\kappa,\gamma)a+o(a)\}\). This rate is strictly above the remote-observation cap \(4\pi\sqrt\gamma=2\pi\). It covers the Riesz profile in [physical-cost-gram.md](../output/physical-cost-gram.md), equations (34)–(41), regardless of its matched order count, reserve norm, or threshold. It excludes the proposed sufficient energy certificate for that scalar-output class; it does not prove failure of its actual remote relative tail, nor exclude spinful shell repairs or admissible spectra.

## Exact energy object

Let \(C=\gamma a\), and let n be the continuous vacuum deletion on \(0<E\le\kappa a\), extended by zero to \(\Omega_C\). For a scalar shell output r, the actual compact seed and energy are

\[
\sigma=P_C^{-1}(n+r),
\qquad Q(n,r)=\langle n+r,P_C^{-1}(n+r)\rangle.
\tag{R1}
\]

This is the total compact energy used in the remote observation estimate. It is not \(\langle\mathbf1_{\Omega_C}\mathcal R\nu,P_C^{-1}\mathbf1_{\Omega_C}\mathcal R\nu\rangle\), the energy of the smoothed low solve. No equality of these two forms is assumed.

For any allowed scalar support G, put \(F=\Omega_C\setminus G\), and assume the prescribed n vanishes on G. Before any reserve or threshold constraint, block inversion gives the exact minimization

\[
\inf_{r\in\mathcal H_G}Q(n,r)
=\langle n_F,(P_C)_{FF}^{-1}n_F\rangle,
\qquad
r_*=(P_C)_{GF}(P_C)_{FF}^{-1}n_F.
\tag{R2}
\]

The minimizing seed has zero G coordinate. Equivalently, split the spatial shell Schur operator into scalar and spinning shell blocks and write \(g=(g_0,g_s)\). Then

\[
\inf_{r_0}Q(n,r_0)
=Q_B^{\mathrm{seed}}+\langle g_s,S_{ss}^{-1}g_s\rangle,
\qquad
r_0=g_0-S_{0s}S_{ss}^{-1}g_s.
\tag{R3}
\]

Here \(S_{ss}\) is a principal block of the spatial shell Schur operator. It is not the Schur complement obtained by eliminating its scalar shell block. Both identities were independently checked.

There is a second useful decomposition. Split the full compression into all scalar and all spinning coordinates,

\[
P_C=\begin{pmatrix}A&K\\K^*&D\end{pmatrix},
\qquad \mathscr S=D-K^*A^{-1}K.
\]

Then

\[
Q(n,r_0)=\|A^{-1/2}(n_0+r_0)\|^2+
\left\|\mathscr S^{-1/2}
[n_s-K^*A^{-1}(n_0+r_0)]\right\|^2.
\tag{R4}
\]

Thus zero spinning output does not leave the effective spinning source fixed: scalar output shifts it through \(-K^*A^{-1}r_0\). The sharp norm of \(\mathscr S^{-1}\) alone cannot establish a lower bound for (R4). The witness below supplies the missing actual-source projection uniformly over every scalar choice.

## Angular null identity

Use the negative hyperbolic Laplacian

\[
\Delta=-y^2(\partial_x^2+\partial_y^2),
\qquad \mathsf B=E\partial_E+\tfrac12,
\qquad
\mathsf D_J=\tfrac14-(E\partial_E)^2+J^2\partial_E^2
=-\mathsf B^2+\mathsf B+J^2\partial_E^2.
\]

On \(\chi_{E,J}=\sqrt y e^{-2\pi yE+2\pi ixJ}\), one has \(\Delta\chi_{E,J}=\mathsf D_J\chi_{E,J}\). For a finite thermal Hankel-odd Laguerre sum v with \(v(0)=0\), the functions \(\mathsf B^2v\) and \((\mathsf B^4-\mathsf B^2)v\) are also finite Hankel-odd sums vanishing at zero. The identity \(H\mathsf BH=-\mathsf B\) proves parity preservation, and evaluation at zero proves the threshold condition.

Apply their thermal null functionals to \(\Delta^2F\), \(\Delta F\), and F with coefficients 1, 2, and 1. The Laplacian preserves modular invariance. Direct composition gives

\[
\bigl[\mathsf D_J^2+2\mathsf D_J\mathsf B^2
+\mathsf B^4-\mathsf B^2\bigr]v
=\boxed{\Psi_J(E)
=J^2[J^2v''''(E)+6Ev'''(E)+9v''(E)]}.
\tag{R5}
\]

Lacia independently derived this identity before inspecting the arithmetic checker, by commuting \(\mathsf B\) through \(\partial_E^2\). In particular, \(\Psi_0\equiv0\), while Ψ is even in J. This is not an odd-spin-parity test whose vacuum-source pairing vanishes by symmetry.

For the compact window choose fixed order \(\nu=64\) throughout and use \(v=v_{\nu,C}\) from equations (15)–(20) of [inverse-rate.md](../output/inverse-rate.md). There is no growing-order asymptotic in this argument. The order-64 seed lies in the domain of the twentieth power of the Laguerre operator: the integration-by-parts boundary derivatives through order 39 vanish. Hankel transformation preserves that domain. Consequently the Laguerre coefficients have square summability with weight \((1+n)^{40}\).

The standard Laguerre recurrence and derivative identities give weighted \(C^4\) convergence with weight \((1+E)^{12}\), since the corresponding basis bounds grow at most as \((1+n)^{12+j}\), \(0\le j\le4\). Correct each finite odd partial sum by a multiple of \(\phi_1\) to make its value at zero exactly zero. On the pure cone, \(J^4\le E^4\), so the resulting Ψ approximants converge with error bounded by \(o(1)(1+E)^{-8}\). Their scalar row is exactly zero at every stage.

These bounds permit the fixed-column kernel and polynomial-output pairings to pass to the limit using the inherited cumulative all-spin measure estimate. Constant reduced terms and threshold terms are annihilated. The exact closure consequence is

\[
(I+\mathcal R)\Psi=0.
\tag{R6}
\]

This verifies the closure for the specific nonpolynomial window; mere formal Hankel oddness would not have sufficed.

## Tail energy

Write \(\lambda=4\pi C\), \(s=\lambda\sqrt{E/C-1}\). Outside \(E\ge C\), the compact seeds vanish and their Hankel transforms are quotients \(\lambda^{m}J_m(s)/s^m\). The exact derivative relation is

\[
\partial_E^k\left(\frac{J_m(s)}{s^m}\right)
=\left(-\frac{\lambda^2}{2C}\right)^k
\frac{J_{m+k}(s)}{s^{m+k}}.
\tag{R7}
\]

The removable value at s = 0 is included. For \(0\le k\le4\), the usual bounded quotient and large-s polynomial bound, together with the witness normalization, give the same \(e^{-4\pi C}\) factor as the original window, with only changed powers of C and E. Order 64 leaves ample decay after multiplication by \(J^4\le E^4\). The cumulative all-spin measure bound therefore gives

\[
\int_{\Omega_C^c}E|\Psi|\,d\omega
\le\operatorname{poly}(C)e^{-4\pi C},
\qquad
\int_{\Omega_C^c}|\Psi|^2\,d\omega
\le\operatorname{poly}(C)e^{-8\pi C}.
\tag{R8}
\]

Put \(U=\mathbf1_{\Omega_C}\Psi\), \(W=\Psi-U\). The exact null identity, kernel symmetry, and positivity give

\[
0\le\langle U,P_CU\rangle
=\langle W,(I+\mathcal R)W\rangle
\le\operatorname{poly}(C)e^{-8\pi C}.
\tag{R9}
\]

The final inequality uses \(|\mathcal R_{jJ}(e,E)|\le D_0eE\) on the tail and (R8). No complex-cycle contribution, sign assumption on Ψ, or finite spin cutoff enters this bound.

## Actual source projection and sign

The source calculation is valid in the endpoint regime

\[
0<\kappa<\frac\gamma{1+\gamma},\qquad 0<\gamma<1.
\tag{R10}
\]

Set \(t=1-\kappa/\gamma\), \(M_\gamma=\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}\), and let \(G_\nu(t)>0\) be the coefficient in equations (26)–(27) of the sharp inverse theorem. The independently verified source asymptotic is

\[
\boxed{
\langle\Psi,\nu_{\mathrm{delete}}\rangle
=K_\nu a^{5/2}e^{4\pi(M_\gamma-\gamma)a}(1+o(1)),}
\tag{R11}
\]

\[
\boxed{
K_\nu=48\sqrt2\pi^2\gamma\kappa^{11/4}t^{-7/4}
G_\nu(t)(1-e^{-2\pi\sqrt\kappa})^2>0,
\qquad\nu=64.}
\tag{R12}
\]

The sign in (R11) is for the deletion \(\nu_{\mathrm{delete}}=-q^{\mathrm{vac}}\mathbf1_{E\le\kappa a}d\omega\). Pairing with the positive-sign vacuum density instead has leading coefficient \(-K_\nu\). This is a signed asymptotic, not just an absolute-value estimate.

Here is the independent calculation of its nonzero coefficient. Put \(E=\kappa a-s\), \(J=\sqrt a z\), \(d=2\pi/\sqrt t\), \(\sigma^2=\kappa^{3/2}/\pi\), and \(\rho=2\pi(\kappa^{-1/2}-t^{-1/2})>0\). With \(A_\nu=4\pi\gamma t^{-1/4}G_\nu(t)\) and \(B=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2\), the limiting polynomial in the spin Gaussian is

\[
\frac{\Psi_J(E)}{a^2v(E)}\longrightarrow
d^3z^2(dz^2-6\kappa).
\]

For the positive-sign vacuum pairing, the normalized coefficient is

\[
\frac{A_\nu B}{\kappa\rho}
\,3d^3\sigma^2(d\sigma^2-2\kappa)\sqrt{2\pi\sigma^2}
=-K_\nu.
\tag{R13}
\]

The strict endpoint condition is equivalent to \(d\sigma^2<2\kappa\). Equivalently, at general scaled energy x the Gaussian average is proportional to

\[
\frac{3x^3k(x)^3}{\pi^2}\Phi'(x),\qquad
k(x)=-\frac{2\pi\sqrt\gamma}{\sqrt{\gamma-x}},
\quad
\Phi(x)=4\pi\left[\sqrt x+\sqrt{\gamma(\gamma-x)}-\gamma\right].
\]

The factor \(\Phi'(\kappa)\) cancels the endpoint Laplace divisor. At an interior saddle it vanishes; this proof must not be extended to that regime without a separate cancellation analysis.

The limiting spin sum is justified, not substituted for the integer sum: its mesh in z is \(a^{-1/2}\). The inequality
\(S(E,J)\le2\sqrt E-J^2/(4E^{3/2})\) gives Gaussian domination near the endpoint. There the central-spin reference density is bounded by a constant times \(dE/a\), and the integrand is dominated after normalization by \(C(1+z^4)e^{-c(s+z^2)}\). Macroscopic spin and energy complements lose a fixed exponential amount; their spin-opening singularities are handled by the cumulative reference-measure bound. Exact Bessel recurrences bound the derivatives uniformly through the low source interval. Finally, the actual vacuum remainder has the smaller phase obtained by replacing \(4\pi\sqrt x\) with \(2\pi\sqrt x\). Its compact maximum is strictly below the positive maximum in (R11), so it cannot cancel that coefficient. Polynomial theta terms, if included, are also smaller; scalar atoms pair to zero.

The independent Gaussian derivation initially used the fixed order 32. Its formula holds for every fixed order with the stated positive coefficient; replacing \(G_{32}\) by \(G_{64}\) gives exactly (R12). All closure statements and the reviewed theorem use order 64.

## Energy consequence and benchmark

Since \(U_0\equiv0\), every scalar r satisfies \(\langle U,n+r\rangle=\langle\Psi,n\rangle\). Energy Cauchy–Schwarz with (R9) and (R11) proves

\[
\boxed{
\liminf_{a\to\infty}\frac1a\log\sqrt{Q(n,r_a)}
\ge4\pi M_\gamma,}
\tag{R14}
\]

uniformly over arbitrary a-dependent Hilbert scalar outputs. A reserve bound and threshold condition are unnecessary for this lower bound. In particular, the actual-source minimum in (R2) has this lower rate. Taking r = 0 and using the inherited sharp source-energy upper rate gives the matching rate for the unconstrained scalar-output minimum. The zero-output total-energy rate can also be obtained from the smoothed-source rate by the energy triangle: the direct source has only rate \(4\pi\sqrt\kappa<4\pi M_\gamma\), while \(\|P_C\|\) is polynomial.

At \(\kappa=1/10\), \(\gamma=1/4\),

\[
M_\gamma=\frac{2\sqrt2+\sqrt3}{4\sqrt5}>\frac12,
\qquad
4\pi M_\gamma=6.407302\ldots>2\pi.
\tag{R15}
\]

The strict comparison follows exactly from \(\sqrt6>9/4\). Thus no scalar-only profile, including the small-reserve growing-order Riesz profile, can meet a total square-root energy cap of exponential rate at most \(2\pi\). The still smaller base-energy cap is excluded as well.

For that Riesz profile with \(N=\lfloor a/16\rfloor\), the scalar term in (R4) has upper square-root rate at most \(4\pi\sqrt{21/100}-3/80\), below both proposed caps. This follows from its proved relative reserve exponent and the subexponential scalar inverse. Consequently the new lower bound is carried by the shifted actual spinning source in (R4), despite the scalar moment matches. This identifies the relevant source projection, rather than applying a worst-vector inverse estimate to an unspecified source.

## Exact auxiliary verification and limit

Lacia inspected [verify-scalar-shell.py](../output/verify-scalar-shell.py). Its Weyl composition implements the Leibniz rule with exact integer falling factorials and Fraction coefficients; no flooring of rational coefficients occurs. Its directed square-root enclosures use integer square roots and rational endpoints. The five assertions verify (R5), scalar vanishing, the benchmark endpoint condition, the strict comparison in (R15), and a coarse positive rate gap exceeding 1/10 using \(\pi>3\).

All five checks were independently replayed with file output intercepted in memory. The resulting JSON matched [scalar-shell-certificate.json](../output/scalar-shell-certificate.json) exactly, and no file was modified. These checks do not prove modular closure, the integer-spin source asymptotic, or the tail-energy estimate; those are the analytical arguments reviewed above.

This PASS is limited to the stated endpoint regime and to the sufficient total-energy budget. A large seed energy is not a lower bound for the actual spatial remote error. The theorem does not exclude a more precise exterior estimate for scalar output, and it does not restrict shell outputs with nonzero-spin components, which can pair with Ψ and cancel its source overlap.
