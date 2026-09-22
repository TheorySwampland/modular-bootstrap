# Review of relative-repair duality

The exact minimax formulation in [relative-repair.md](relative-repair.md) is valid with a finite-value qualification. Its natural primal space is a space of measurable signed exterior densities; positive integer discretization is a later conditional construction step. This review gives an independent proof and records the points needed to preserve the full spectrum contract.

## Domain and convergence

Fix \(a>0\), \(B>0\), \(p\ge10\), and \(\epsilon>0\). Let

\[
X=\Omega_B^c\cap\{(E,J):E>0,\ J\in\mathbb Z,\ E\ge|J|\},
\]

\[
H(E,J)=\frac{\epsilon}{(a+E+1)^p}
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad d\mu=H\,d\omega.
\]

Here \(d\omega\) is the inherited direct-sum reference measure, and \(\nu\) is a finite real signed measure supported in \(\Omega_B\). In particular it has no atom at \(E=0\). The gap source satisfies these requirements by the retained \(E\) numerator estimate; the infinite scalar reference mass is not itself treated as a finite measure.

Since \(\mathcal S(E,J)\le2\sqrt E\), \(E\le B\) implies membership in \(\Omega_B\). Thus \(X\subset\{E>B\}\), and the scalar zero singularity is absent on \(X\). On any bounded energy interval there are finitely many spin rows, with integrable spin-edge weights. Moreover,

\[
\int_{\{E\le R\}}E\,d\omega
=R+2\sum_{1\le j\le\lfloor R\rfloor}\sqrt{R^2-j^2}\le3R^2.
\]

It follows that \(\mu\) is a sigma-finite Borel measure. Every polynomial in \(E,J\) multiplied by a positive-temperature exponential belongs to \(L^1(\mu)\), because \(|J|\le E\) and

\[
e^{-sE}H(E,J)\le C_{a,p,s}e^{-sE/2}\quad(s>0).
\]

For \(\tau=x+iy\), write \(\tau'=-1/\tau=x'+iy'\) and

\[
k_\tau(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y'}\,e^{-2\pi y'E+2\pi ix'J}.
\]

Both real and imaginary parts lie in \(L^1(\mu)\). The map \(\tau\mapsto k_\tau\) is continuous in that norm, locally uniformly on the upper half-plane: a compact set has positive lower bounds for both \(y\) and \(y'\), and all derivatives introduce only polynomial factors. The corresponding source pairing is continuous because \(\nu\) is finite and its energy support is bounded by \(2B\).

## Exact duality and attainment

Let \(V\) be the real finite linear span of \(\Re k_\tau\) and \(\Im k_\tau\), and define

\[
\ell(v|_X)=-\int_{\Omega_B}v\,d\nu,
\qquad
D=\sup_{\substack{v\in V\\\|v\|_{L^1(\mu)}>0}}
\frac{|\ell(v)|}{\|v\|_{L^1(\mu)}}.
\]

The functional \(\ell\) is well defined. Indeed, on any fixed integer-spin row, a finite crossing combination is an entire finite exponential sum in \(E\). If it vanishes \(\mu\)-almost everywhere in that row's exterior, it vanishes on a real tail with positive measure, so the analytic identity theorem makes it identically zero in \(E\). This holds on every row, hence also at every possible source atom or boundary point. Vanishing on the exterior therefore forces its source pairing to vanish.

Well-definedness alone does **not** imply boundedness on the infinite span. The quantity \(D\) may be infinite absent a separate repair existence estimate.

If \(D<\infty\), real Hahn–Banach extends \(\ell\) to \(L^1(\mu;\mathbb R)\) with norm \(D\). Since \(\mu\) is sigma-finite, this extension has the form

\[
\ell(v)=\int_Xvf\,d\mu,
\qquad f\in L^\infty(\mu;\mathbb R),\quad\|f\|_\infty=D.
\]

Set \(r=Hf\). Then every real and imaginary crossing constraint holds. Conversely, every feasible real \(r\) with finite relative norm bounds each dual ratio by Hölder's inequality. Consequently

\[
\boxed{\inf_{r\ {\mathrm{feasible}}}\operatorname*{ess\,sup}_X|r/H|=D.}
\]

For finite \(D\), the infimum is attained. For \(D=\infty\), there is no finite-relative-norm repair; no primal attainment or maximizing dual functional is asserted. Even for finite \(D\), the dual supremum need not be attained by a finite crossing combination.

This argument uses \((L^1)^*=L^\infty\), not the generally larger norm dual of \(L^\infty\). No finitely additive exterior measure is introduced. Splitting the complex crossing equation into real and imaginary parts is essential to obtaining a real signed density. A complex Hahn–Banach extension followed by taking a real part without checking both constraints would not suffice.

Under the inherited canonical local-repair premises, a polynomially bounded canonical exterior output is available at each fixed \(a,B\). Such an output has finite relative norm, because

\[
\frac{(E+2)^2}{H(E,J)}
\le\epsilon^{-1}(E+2)^2(a+E+1)^p
e^{-2\pi\sqrt{2aE}}
\]

is bounded on \(E>B\). This establishes finiteness of \(D\) under those premises. It is a fixed-parameter assertion, not a uniform small-cost estimate as \(a\to\infty\).

## Full modular function and absent atom

For a minimizing density, the correction measure is

\[
\rho=\nu+r\,d\omega|_X.
\]

It is real, locally finite in total variation, supported in the physical pure cone, and has finite absolute thermal transform at every positive temperature. The series

\[
F_\rho(\tau)=\sqrt y\sum_J\int
e^{-2\pi yE+2\pi ixJ}\,d\rho_J(E)
\]

and all fixed-order derivatives converge locally uniformly on the upper half-plane. It therefore defines a real-analytic reduced modular correction. Equivalently, one can use local complex neighborhoods with \(\Re y>|\Im x|\) to dominate the series and establish real analyticity directly.

The constraints give \(F_\rho(\tau)=F_\rho(-1/\tau)\) for every physical \(\tau\). Integer spin gives \(F_\rho(\tau+1)=F_\rho(\tau)\). Since \(\sqrt y|\eta(\tau)|^2\) is itself modular invariant and nonzero, dividing by it gives the required correction to the unreduced partition function with full \(S,T\) invariance. This is stronger than imaginary-axis crossing and does not need any parity symmetry.

The source and exterior density introduce neither the prescribed vacuum character nor a scalar threshold atom: both are supported at positive energy, and the exterior term is absolutely continuous with respect to \(d\omega\). A singular contribution cannot appear from the weak-star limit because that limit is taken in the bounded relative-density ball, not in a general measure space. An essentially bounded representative may be clipped on a null set to satisfy the same pointwise bound everywhere; all spectral integrals are unchanged.

## Exact finite-constraint hierarchy

Choose a countable dense set \(\{\tau_n\}\) in the upper half-plane and enumerate real and imaginary crossing constraints there. Let \(D_N\) be the same primal minimax with its first \(N\) real constraints, retaining the **entire continuous all-spin exterior**.

Every finite system has a finite attained minimizer: the same analytic degeneracy argument makes \(\ell\) well defined on its finite-dimensional kernel span, where it is automatically bounded; Hahn–Banach then applies. Moreover,

\[
\boxed{D_N\uparrow D.}
\]

To prove the nontrivial direction, suppose \(L=\sup_ND_N<\infty\). Inside the weak-star compact \(L^\infty(\mu)\) ball of radius \(L\), the finite constraint sets are closed, nested, and nonempty. Their intersection is nonempty. A point in it satisfies crossing on the dense set, hence at every \(\tau\) by the continuity proved above. Thus \(D\le L\). The reverse inequality follows from restriction of constraints. If the sequence diverges, the same comparison gives \(D=\infty\).

This proof uses compactness or a subnet, avoiding the incorrect inference that sigma-finiteness alone makes every weak-star bounded sequence subsequentially compact. In this particular countable-spin Borel setting \(L^1(\mu)\) is also separable, so a subsequence argument is available, but it is unnecessary.

The hierarchy offers an exact route for dual exploration: a finite coefficient vector gives a rigorous lower certificate once its full denominator \(\int_X|v|H\,d\omega\) is bounded above with certified spin and energy tails. Sampling the denominator, dropping high spins, or solving on a finite energy interval changes the problem and does not by itself certify \(D_N\) or \(D\). Bounded values of approximate discretizations are not the compactness premise above.

## Contour closure and positivity box

The HMR closure claim in the reviewed note is valid at fixed parameters where the finite-norm repair exists. For complex \(y\) in the right half-plane,

\[
v_y(E)=\sqrt y\,e^{-2\pi yE}-y^{-1/2}e^{-2\pi E/y}
\]

is a holomorphic \(L^1(\mu;\mathbb C)\)-valued function, using the consistent square-root branch. Any real continuous linear functional annihilating its positive-real-temperature values also annihilates the real and imaginary parts of its analytic continuation, by complexification and the scalar identity theorem. Thus those parts lie in the real closed span of the thermal crossing kernels.

The relevant character crossing is related to this reduced crossing by

\[
\chi_E(iy)-\chi_E(i/y)
=\frac{v_y(E)}{\sqrt y\,\eta(iy)^2},
\qquad \chi_E(w)=\frac{e^{2\pi iwE}}{\eta(w)^2}.
\]

Multiplying by this temperature-dependent factor and by the HMR contour prefactor therefore preserves the required closed-span statement. It remains necessary to integrate in the \(L^1\) norm at contour endpoints. The reviewed note supplies this additional step: completing the square gives

\[
\int_X e^{-2\pi yE}H\,d\omega
\le C_{a,B,p}e^{2\pi a/y}\quad(y>0),
\]

where \(C_{a,B,p}<\infty\) follows from \(p\ge10\). The descendant product bound

\[
|\eta(u+iy)|^{-2}\le\eta(iy)^{-2}
\]

then gives the same cusp majorant used in the separately reviewed HMR transfer. The real-endpoint product with its kernel is bounded; the vertical-endpoint product is \(O(|z|^{-2})\). Truncation and Riemann sums hence converge in \(L^1(\mu)\). Source pairings converge simultaneously because the already bounded functional \(\ell\) is continuous. Pointwise analytic continuation alone would not have proved this last step.

The positivity-box criterion, equation (8) of the reviewed note, also has the correct sign and scope. For a candidate \(D\ge0\), a measurable baseline numerator \(m\), and

\[
l_D=\max(-D,-m/H),\qquad l_D\le D\quad\text{almost everywhere},
\]

the box \(l_D\le f\le D\) is a weak-star compact convex subset of \(L^\infty(\mu;\mathbb R)\). Its support function at real \(v\in L^1(\mu)\) is

\[
\sup_{l_D\le f\le D}\int_Xvf\,d\mu
=\int_X(Dv_++l_Dv_-)d\mu,
\]

with \(v_-=\min(v,0)\), not its positive magnitude. Finite-dimensional separation of every finite constraint image and the finite intersection property prove the stated necessary-and-sufficient criterion. Applying it to \(-v\) supplies the lower inequality automatically. This criterion addresses positivity only on the exterior and cannot repair a negative interior baseline.

## Conditional completion check

The Hahn–Banach repair is an initial signed continuous correction. It need not be positive, discrete, or integral, and it need not lie in the canonical compact-seed range. Its source moments need not be effectively computable. These are limits of the minimax result, not failures of full modularity.

There is nevertheless no continuity obstacle to the inherited signed-cell completion. Round 13, section 3, proves moment positivity by integrated bounds against nonnegative polynomials and a variation reserve. Its proof remains valid when the density inequalities hold almost everywhere. Local integrability gives a continuous cumulative cell mass; the positive almost-everywhere lower density on the movable endpoint half-interval gives strict increase and the required integer crossing. The subsequent repair accepts ordinary finite signed measures, so the atom-minus-measurable-density residual is in its domain.

The complete transfer still requires all of the following inherited premises, applied to the actual baseline plus the minimax correction:

* The **total** initial error relative to the denominator-one vacuum fits inside the prescribed \(H_{10}\) budget, after baseline defects and later summable correction reserves are included.
* Every cell has the needed moment positivity, prescribed-count reserve, and movable-endpoint mass, with the chosen starting scale and degree.
* The new cell residual satisfies the same total-variation bound used in the analytic tail repair estimate.
* The protecting support, half-open or marker mechanism, all-spin schedule, and modular thermal limit preserve earlier nodes and produce the claimed gap.

Under those conditions, measurability of the initial minimizer does not block the construction. Without them, exact duality alone proves no admissible spectrum. Conversely, an already discrete admissible spectrum need not furnish a finite-norm minimax repair, since subtracting the continuous baseline generally leaves exterior atoms. The minimax value characterizes this prescribed continuous local-repair problem, not the entire spectral optimization problem.

## Consequence above the HMR bound

The baseline correction in the final reviewed note is necessary and correct. Fixing \(D_0\ge2\) before increasing \(a\), the inherited anchor satisfies threshold one, vanishes on positive energy below \(D_0\), and has an \(a\)-independent complete polynomial tail. Therefore \(F_a^{\rm MWK}+6\mathcal A_{D_0}\) has exactly zero scalar threshold. The source must be the restriction of **this entire corrected baseline**, as in the note, rather than only its vacuum continuum.

Beyond the fixed direct-anchor support, the anchor-to-\(H_{10}\) ratio is bounded by

\[
C_{D_0}\sqrt E\,(a+E+1)^{10}
e^{-2\pi\sqrt{2aE}}.
\]

For fixed \(\kappa>0\), its supremum over \(E\ge\kappa a\) tends to zero exponentially: the function is eventually decreasing there, and its value at \(\kappa a\) is a polynomial in \(a\) times \(e^{-2\pi\sqrt{2\kappa}a}\). The non-leading vacuum remainder has the same conclusion with a smaller positive exponential-decay coefficient. Thus the claimed \(H_{10}/4\) baseline defect allowance is available for every fixed positive \(\kappa\), without assuming a growing-scale anchor is cheap.

Suppose the inherited completion theorem supplies a fixed positive reserve \(\eta\) such that an initial additional error at most \(\eta H_{10}\) can be completed, for all sufficiently large \(a\) at fixed \(\kappa,\beta\). If \(\kappa>K_{\rm HMR}\), the universal spectral bound then gives, by contradiction,

\[
D_{10}(a,\kappa,\beta)\ge\eta
\]

for every sufficiently large \(a\). Equality conventions depend on whether the completion input budget is strict; the weak lower bound is safe. This does not imply \(D_{10}\to\infty\).

For \(p>10\), on the exterior \(E>B\),

\[
H_p=\frac{H_{10}}{(a+E+1)^{p-10}}
\le\frac{H_{10}}{(a+B+1)^{p-10}}.
\]

Taking the norm inequality for each common feasible repair and then the infimum yields

\[
\boxed{D_p\ge(a+B+1)^{p-10}D_{10}
\ge\eta(a+B+1)^{p-10}.}
\]

In particular the \(p=12\) value diverges at least quadratically above the HMR threshold under the completion premises. This is a polynomial lower bound, not an established positive exponential rate. Treating any fixed multiple of \(H_{10}\) as absorbable by increasing \(a\) would be incorrect: its moment-reserve constant is fixed.

For the reviewed note's closed input reserve \(\eta=1/4\), attainment strengthens the displayed weak bound to its strict equation (9): if the minimum were equal to or below the reserve, its attained repair would still be an admissible initial input and would yield the forbidden spectrum. No exact-gap marker is needed for this contradiction; a nonempty completed spectrum with all primary energies at least \(b\) suffices.

## Review record

The complete reviewed note was read after its fixed-anchor baseline revision. The Hahn–Banach, convergence, real-valuedness, and finite-constraint arguments were independently checked by a `lightcone_audit` subagent. The signed-cell regularity check uses the explicit inequalities in round 13, section 3, and the baseline check uses the complete anchor formula in the anchor-only initialization supplement. The review does not independently prove the missing uniform asymptotics stated as equation (15); the note correctly leaves that claim open. No source or construction file was changed by this review.
