# Crossing as a linear flux quotient

The nonlinear restriction in integer energy transport can be isolated exactly. Crossing is linear in the cumulative transport flux; admissible endpoints are characterized by integer counting staircases. This description remains valid for real fractional energy shifts and for mass escaping to high energy.

## Flux space

Fix \(b,s>0\), put \(\lambda=2\pi s\), and set \(\beta_J=\max\{b,|J|\}\). For a pure positive measure \(\mu\), define its spinwise cumulative count

\[
N_{\mu,J}(E)=\mu([\beta_J,E]\times\{J\}),
\qquad N_{\mu,J}(\beta_J^-)=0.
\]

Use the real Banach space of measurable flux families with norm

\[
\|D\|_{\mathcal F_s}
=\lambda\sum_{J\in\mathbb Z}
\int_{\beta_J}^{\infty}|D_J(E)|e^{-\lambda E}\,dE<\infty.
\tag{1}
\]

Functions differing on a set of Lebesgue measure zero are identified. When a flux is the difference of two right-continuous counting functions, use that representative. For two positive measures with finite \(P(s)\), their cumulative difference belongs to this space, because

\[
P_\mu(s)
=\lambda\sum_J\int_{\beta_J}^{\infty}
N_{\mu,J}(E)e^{-\lambda E}\,dE.
\tag{2}
\]

The norm of the difference is the thermal transport metric from [the geometry note](geometry.md) when both measures are integer counting measures.

Let \(k_z(E,J)=g_z(E,J)-g_{Sz}(E,J)\). On a fixed compact complex crossing domain with damping \(\sigma>s\), define

\[
\mathcal T D(z)
=-\sum_J\int_{\beta_J}^{\infty}
D_J(E)\,\partial_E k_z(E,J)\,dE.
\tag{3}
\]

This is a bounded linear map into analytic residuals. For example, if

\[
C_K=2\pi\sup_K\bigl(|y|^{3/2}+|y'|^{3/2}\bigr),
\]

then purity gives

\[
\|\mathcal T D\|_{C(K)}
\le {C_K\over2\pi s}
e^{-2\pi(\sigma-s)b}\|D\|_{\mathcal F_s}.
\tag{4}
\]

For genuine cumulative differences \(D=N_\nu-N_\mu\), integration by parts yields the exact nonlinear identity

\[
R_{a,\nu}-R_{a,\mu}=\mathcal T D.
\tag{5}
\]

There is no linearization error in (5). The dependence of \(D\) on moved atom positions is the nonlinear part.

## Admissible endpoint

Fix an integer candidate \(\nu_0\). A flux \(D\) is the exact change from \(\nu_0\) to another integer pure candidate if and only if

\[
N_{\nu_0,J}+D_J
\tag{6}
\]

has a representative that is a nonnegative, nondecreasing, right-continuous, locally finite integer counting staircase in every spin row, vanishing below \(\beta_J\). A separately frozen gap atom is subtracted before this test and restored afterwards. Equation (2) supplies its thermal cap; finite flux norm ensures finite \(P(s)\).

If the per-spin atom labels must move by at most a specified energy \(w\), the equivalent interlacing inequalities in the geometry note impose the additional corridor. Without such a corridor, the complete \(q=e^{-2\pi sE}\) state space allows disappearance at \(q=0\), creation from an empty slot, and unbounded high-energy travel, all at their actual thermal costs.

Thus a crossing correction is a linear equation in flux, together with an explicit staircase feasibility condition. A signed continuous flux that solves the linear equation need not pass that condition.

## Actual rounding residual

Let \(\rho\) be a positive real measure obeying full crossing, with \(P_\rho(s)<\infty\), and let \(\nu_0\) be an integer rounding of it. Write

\[
D_0=N_{\nu_0}-N_\rho.
\]

The rounded crossing residual is exactly \(\mathcal T D_0\). A further integer transport \(D\) restores local crossing precisely when

\[
\mathcal T(D_0+D)=0
\]

and \(N_{\nu_0}+D\) is an admissible staircase. Equivalently, seek

\[
H\in\ker\mathcal T,\qquad
N_\rho+H\ \text{an admissible integer staircase}.
\tag{7}
\]

The final cap is controlled explicitly:

\[
P_{\rm final}(s)
=P_\rho(s)+\lambda\sum_J\int_{\beta_J}^{\infty}
H_J(E)e^{-\lambda E}\,dE
\le P_\rho(s)+\|H\|_{\mathcal F_s}.
\tag{8}
\]

If \(0<s<1\), the rectangle lies in the common thermal domain, and the exact gap pin is retained, local crossing and positivity imply full modularity by the one-cap criterion. Conversely, any target spectrum with finite cap gives such an \(H\) by taking its cumulative difference from \(\rho\). This is an exact quotient reduction; it does not prove that the affine staircase set intersects \(\ker\mathcal T\).

The tempting continuous choice \(D=-D_0\) makes the residual vanish but restores the real seed \(\rho\), which need not be integer. The staircase test detects this failure immediately.

## Homogeneous direction restriction

Adding an integer signed spectral measure changes every cumulative count by an integer. Therefore it leaves the fractional part of \(N_{\rho,J}(E)\) unchanged at every continuity point. If \(\rho\) is not already an integer counting measure, no such addition can integerize it. In particular, integer linear combinations of integer homogeneous modular differences cannot by themselves solve (7).

Real combinations can change fractional counts, but then positivity and the exact staircase condition require proof. Adding any homogeneous direction to the already rounded candidate \(\nu_0\) also leaves its nonzero crossing residual unchanged; its role would have to be the selection of a different lift \(H\) in (7), followed by the corresponding transport.

This observation does not restrict real energy motions or a countably dense family of shifted spectral supports. It only rules out treating an integer homogeneous correction as a device for changing fractional multiplicities.

## Construction use

The [finite-prefix reduction](prefix-reduction.md) gives a controlled relaxation of (7): require integer staircases only below a growing energy cutoff and permit a positive real tail. That tail can be rounded with a uniform, explicitly small local crossing error. For finitely many observations, it can also be represented by finitely many positive real atoms without changing the observations or the cap.

The [nonlinear shadowing theorem](shadowing.md) gives another sufficient route: realize finite admissible corrections whose actual thermal transport costs are summable and whose nonlinear validation inequalities hold. These are concrete uses of the flux geometry. A general positive real seed, a continuous flux inverse, or a small analytic norm alone establishes neither route.
