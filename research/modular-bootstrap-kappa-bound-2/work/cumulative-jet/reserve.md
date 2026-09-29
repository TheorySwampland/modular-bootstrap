# A common Cardy metric for the moving reserve

## Result

A fixed physical Hilbert metric can make freezing contractive while also controlling positivity of the new tail correction. The appropriate space uses a single global positive reserve density \(\rho\), rather than a different coefficient norm at each cutoff. The Riesz representatives of the actual crossing rows and the true thermal-cap row are \(\rho\) times their physical kernels. Their spans restrict exactly when a slice is frozen, and they remain nested when the derivative depth increases. All integer spins are present from the outset.

An explicit comparison with the unweighted Laguerre frame gives a pointwise relative correction bound, without assuming a new inverse estimate. For a bounded-width rounding shell and a polynomial number of affected spins, a reserve lower bound \(e^{\gamma\sqrt H}\) can make fresh forcing summable in this common norm even when the derivative depth grows linearly with \(H\). The higher-jet promotion component remains a separate, uncontrolled quantity. The required positive global reserve is also a premise, not supplied by the signed upstream initialization.

A complementary lower bound identifies when a fixed old residual cannot be carried indefinitely: in any common physical Hilbert space where its observation is continuous, matching a persistent nonzero output above a moving cutoff has diverging minimum norm. This concerns an unchanged residual. In actual freezing, the frozen slice changes the required tail output and can avoid that obstruction. The two situations must be distinguished.

## Common physical space

Fix

\[
\lambda=2\pi,\qquad 0<s<1,\qquad \sigma=\lambda s,
\qquad\delta\ge0.
\tag{1}
\]

The reserve domain, with every integer spin included, is

\[
\Omega_H^\delta=\{(E,J):J\in\mathbb Z,\quad E>\max(H,|J|+\delta)\}.
\tag{2}
\]

Taking \(\delta>0\) keeps the reserve away from the purity edge. A shell source may still lie on that edge. All integrations below use \(dE\) and counting measure in \(J\); these are ordinary densities, not densities with respect to \(dE/\sqrt{E^2-J^2}\).

Choose one global measurable density \(\rho_J(E)>0\) on this domain, independent of \(H\) and derivative depth, with

\[
\sum_J\int_{E>|J|+\delta}e^{-tE}\rho_J(E)\,dE<\infty
\qquad(t>0).
\tag{3}
\]

Define the Hilbert space of signed correction densities by

\[
\|\eta\|_\rho^2
=\sum_J\int{ |\eta_J(E)|^2\over\rho_J(E)}\,dE.
\tag{4}
\]

At cutoff \(H\), restrict to densities supported in \(\Omega_H^\delta\). The physical crossing derivatives at \(i\), through total order \(d\), are linear functionals whose kernels have the form

\[
\psi(E,J)=e^{-\lambda E}p(E,J),\qquad\deg p\le d,
\tag{5}
\]

after taking real and imaginary parts and finite linear combinations. The extra cap kernel is the actual \(e^{-\sigma E}\), not a highest-degree polynomial mode. Assumption (3) makes all these rows bounded on (4). Their Riesz densities are

\[
\rho_J(E)\psi(E,J)\mathbf1_{\Omega_H^\delta}.
\tag{6}
\]

Let \(V_{H,d}^\rho\) be their finite-dimensional real span. It is finite dimensional even though infinitely many spins occur. Projection onto this span preserves every chosen crossing and cap output, and selects the unique minimum-\(\rho\)-norm density for those outputs. Dependent rows may be removed or retained; no full-rank assertion for a redundant list is needed.

## Freezing and promotion

If \(K\ge H\), let \(R_{K,H}\) restrict a density to \(\Omega_K^\delta\). Because the same global \(\rho\) and physical kernels are used at both cutoffs,

\[
R_{K,H}V_{H,d}^\rho\subseteq V_{K,d}^\rho,
\qquad
V_{K,d}^\rho\subseteq V_{K,D}^\rho\quad(D\ge d).
\tag{7}
\]

Consequently restriction of an old minimum-norm density is the new minimum-norm density for the old outputs after subtracting the outputs of the frozen slice. Its exact energy law is

\[
\|R_{K,H}\eta\|_\rho^2
=\|\eta\|_\rho^2-
\|\eta\mathbf1_{\Omega_H^\delta\setminus\Omega_K^\delta}\|_\rho^2.
\tag{8}
\]

For an actual step, let \(\ell\) be the minimum-norm lift of the fresh shell change in the old rows, at cutoff \(K\). Let \(\eta_{\rm new}\) be the minimum-norm representative of the full new outputs through depth \(D\). Its projection onto \(V_{K,d}^\rho\) is \(R_{K,H}\eta+\ell\). Thus

\[
\begin{aligned}
\eta_{\rm new}&=R_{K,H}\eta+\ell+g,
\qquad g\perp_\rho V_{K,d}^\rho,\\
\boxed{\|\eta_{\rm new}\|_\rho^2}
&=\|\eta\|_\rho^2
-\|\eta\mathbf1_{\Omega_H^\delta\setminus\Omega_K^\delta}\|_\rho^2
+2\operatorname{Re}\langle R_{K,H}\eta,\ell\rangle_\rho
+\|\ell\|_\rho^2+\|g\|_\rho^2.
\end{aligned}
\tag{9}
\]

Here \(g\) is the higher-jet promotion required by the actual new target outputs. If a reference seed has only finitely verified crossing derivatives, its unchecked higher vacuum residual is part of this target, as made explicit in [the common-space recursion](transition.md#actual-freezing-policy). The identity is exact and does not estimate \(g\).

For the subtraction convention \(\mu=\mu_{\rm seed}+F-\eta\), where \(F\) is the frozen prefix change, the physical source update is

\[
F_{\rm new}=F_{\rm old}
-\eta\mathbf1_{\Omega_H^\delta\setminus\Omega_K^\delta}+\xi,
\tag{10}
\]

with \(\xi\) the current rounding change. This explains the removed-slice term in (8)–(9). Relocating the whole old correction while preserving its original outputs is a different operation. Also, starting with finitely many spins and then enlarging that set would require a separate compatibility argument; (2) avoids that issue.

## Uniform evaluation bound

Assume, at the cutoff being used,

\[
\rho_J(E)\ge A_H>0
\quad\text{for almost every }(E,J)\in\Omega_H^\delta.
\tag{11}
\]

We first bound the unweighted evaluation kernel. In a fixed spin row, set \(L_J=\max(H,|J|+\delta)\) and \(u=E-L_J\). The restriction of every primary row lies in

\[
\operatorname{span}\{e^{-\lambda u}L_k(2\lambda u):0\le k\le d\},
\tag{12}
\]

and the true cap adds \(e^{-\sigma u}\). Normalize the first modes as

\[
\phi_k(u)=\sqrt{2\lambda}\,e^{-\lambda u}L_k(2\lambda u),
\qquad |\phi_k(u)|\le\sqrt{2\lambda}.
\tag{13}
\]

They are orthonormal in \(L^2(0,\infty)\). Put \(r=(1-s)/(1+s)\). The cap's coefficient along \(\phi_k\) is

\[
a_k={\sqrt{2\lambda}\over\lambda+\sigma}(-r)^k,
\tag{14}
\]

and its residual after projection onto \(k\le d\) has squared norm \(r^{2d+2}/(2\sigma)\). Expanding the normalized residual in the remaining Laguerre modes, then summing the absolute geometric series, bounds its value by

\[
{\sqrt{2\sigma}\,2\lambda\over\lambda+\sigma}
\sum_{m\ge0}r^m
=\sqrt{2\lambda/s}.
\tag{15}
\]

Therefore the evaluation kernel of this per-spin space obeys

\[
K_{1,H,d,J}(E)\le 2\lambda(d+1+1/s).
\tag{16}
\]

The global actual-row space is a subspace of the Hilbert direct sum of these per-spin spaces. Its evaluation norm at one spin and energy is no larger, so (16) holds uniformly despite the infinite spin set.

Write a minimum weighted representative as \(\eta=\rho f\), with \(f\) in the actual physical feature span. Its norm is \(\int\rho|f|^2\). From (11) and (16),

\[
\boxed{{|\eta_J(E)|\over\rho_J(E)}
\le\sqrt{2\lambda(d+1+1/s)\over A_H}\,\|\eta\|_\rho.}
\tag{17}
\]

Equivalently, the weighted feature Gram matrix dominates \(A_H\) times the unweighted one, and their evaluation kernels have the reverse inequality. The argument above works directly on the feature space and avoids an inverse of a potentially redundant Gram matrix.

## Explicit fresh-source bound

Let \(\xi\) be an actual signed shell discrepancy supported in \((H-\ell,H]\), in \(S\) integer-spin sectors. In each sector assume its cumulative discrepancy is bounded in absolute value by \(q\), including the terminal mass. These are the cumulative-rounding hypotheses of [the Laguerre lift](../observation-geometry/jet-frame.md), not an arbitrary analytic residual ball.

Purity of the source gives \(|J|\le H\). Hence its distance below the reserve's row cutoff \(L_J\) is at most

\[
w=\ell+\delta.
\tag{18}
\]

The explicit raw cap-corrected lift \(\eta_{\rm raw}\) preserves all primary moments through degree \(d\), and the true cap, separately in each affected row. The established coefficient estimate and Laguerre orthogonality give

\[
\begin{aligned}
\|\eta_{\rm raw}\|_2
&\le\sqrt{2\lambda}\,q\sqrt S\,\mathcal S_d(w),\\
\mathcal S_d(w)&=e^{\lambda w}L_{d+1}^{(1)}(-2\lambda w).
\end{aligned}
\tag{19}
\]

This finite-spin raw density is an admissible competitor in the global weighted space. Its weighted norm is at most \(A_H^{-1/2}\) times its unweighted norm. Projecting it onto \(V_{H,d}^\rho\) gives a density \(\eta_{\min}\) with the same actual crossing and cap outputs and no larger weighted norm. Therefore

\[
\boxed{\|\eta_{\min}\|_\rho
\le {\sqrt{2\lambda}\,q\sqrt S\over\sqrt{A_H}}\mathcal S_d(w),}
\tag{20}
\]

\[
\boxed{\sup_{\Omega_H^\delta}{|\eta_{\min,J}(E)|\over\rho_J(E)}
\le {2\lambda q\sqrt{S(d+1+1/s)}\over A_H}\mathcal S_d(w).}
\tag{21}
\]

The projected answer may populate infinitely many spins; the bound remains uniform and depends only on the number \(S\) of spins in the source. Condition (3), together with the exponential-polynomial form of the feature functions, implies that this projected density has finite absolute thermal transforms at every positive temperature.

If the current positive tail dominates \(\rho_J(E)dE\), and the right side of (21) is at most \(\varepsilon<1\), either sign of this correction leaves at least \((1-\varepsilon)\rho\) as a positive reserve. This is a concrete sufficient positivity test for an actual cumulative discrepancy. It does not assert that a current tail dominates the stipulated \(\rho\).

## Cardy scaling

For example, the single global reference

\[
\rho_J(E)=A e^{\gamma\sqrt E}
\quad(E>|J|+\delta),\qquad A>0,\quad\gamma\ge0,
\tag{22}
\]

satisfies (3) and has \(A_H=Ae^{\gamma\sqrt H}\). The number of allowed spins at energy \(E\) is at most \(2E+1\), so its thermal mass is finite. More quantitatively, at a fixed thermal rate \(\sigma>0\),

\[
\sum_J\int_{\Omega_H^\delta}e^{-\sigma E}\rho_J(E)\,dE
\le A\int_H^\infty(2E+1)e^{-\sigma E+\gamma\sqrt E}\,dE
=O_{A,\gamma,\sigma}\!\left(H e^{-\sigma H+\gamma\sqrt H}\right).
\tag{23}
\]

Thus the infinite-spin projection incurs the physical spin-counting factor; it is not justified by a finite-spin truncation. Multiplying (23) by the relative bound in (21) also controls its thermal total variation.

The elementary Laguerre coefficient bound gives

\[
\mathcal S_d(w)
\le(d+2)e^{\lambda w+2\sqrt{2\lambda(d+1)w}}.
\tag{24}
\]

Suppose \(w,q\) are bounded, \(S\) grows at most polynomially, and \(d\le\nu H\). For fixed \(w>0\), the sufficient fresh positivity bound tends to zero if

\[
\boxed{\gamma>2\sqrt{2\lambda\nu w}.}
\tag{25}
\]

There is a stronger useful summability statement. If \(H_n\asymp n\) and

\[
\boxed{\gamma>4\sqrt{2\lambda\nu w},}
\tag{26}
\]

then the fresh minimum-norm lifts have summable norms:

\[
\sum_n\|\eta_{\min,n}\|_\rho<\infty.
\tag{27}
\]

Indeed, (20) is a polynomial factor times
\(\exp([2\sqrt{2\lambda\nu w}-\gamma/2]\sqrt H)\), with a strictly negative coefficient under (26). If the shell widths vary, use their fixed upper bound for \(w\). The case \(w=0\) has only polynomial Laguerre factors and follows directly from (20).

There is also a cumulative pointwise consequence. If the depths are nondecreasing, every earlier fresh lift restricted to the current tail belongs to the current row space by (7). Thus

\[
\eta_N^{\rm fresh}=\sum_{n\le N}R_{H_N,H_n}\eta_{\min,n}
\in V_{H_N,d_N}^\rho,
\qquad
\|\eta_N^{\rm fresh}\|_\rho\le
B:=\sum_n\|\eta_{\min,n}\|_\rho<\infty.
\tag{27a}
\]

Applying (17) once to the whole sum gives

\[
\sup_{\Omega_{H_N}^\delta}
{|\eta_N^{\rm fresh}|\over\rho}
\le B\sqrt{2\lambda(d_N+1+1/s)\over A_{H_N}}
\longrightarrow0
\tag{27b}
\]

when \(d_N=O(H_N)\) and \(A_{H_N}\ge Ae^{\gamma\sqrt{H_N}}\) with \(\gamma>0\). This estimates all surviving fresh forcing together, rather than summing separate pointwise envelopes.

This is a genuine gain of the common weighted metric: fresh rounding alone can have finite total Hilbert cost and a vanishing relative tail density along a linear-depth, bounded-step schedule. It does not bound the promotion terms \(g_n\) in (9), nor their correlation with frozen energy or earlier sources. It also assumes a usable reserve lower bound at every step; repeated domination by the same \(\rho\) has not been proved.

The reference (22) is thermally admissible, but is not itself a modular spectrum. The [vacuum-seed audit](../inherited-jet/vacuum-seed.md) explains both the critical lightcone restriction on a modular positive seed and the conditional off-edge reserve available from the signed initialization. For an actual seed, \(\gamma\) must be compatible with those restrictions and the global positivity premise must be supplied.

## Persistent-output lower bound

The contraction (8) depends on freezing the removed slice. It cannot be reinterpreted as free relocation of an unchanged old output. Here is a precise complementary statement that applies to any common metric.

Let \(\mathcal H\) be a fixed Hilbert space with closed tail-support subspaces \(\mathcal T_H\), decreasing to \(\{0\}\) as \(H\to\infty\). Let \(L\) be a bounded observation with Riesz representative \(v\), and define \(v_H\) to be its orthogonal projection onto \(\mathcal T_H\). In the weighted \(L^2\) space (4), these hypotheses hold and \(v_H\) is its pointwise restriction. If \(\eta\in\mathcal T_H\) and \(L\eta=m\ne0\), then

\[
\boxed{\|\eta\|_{\mathcal H}\ge{|m|\over\|v_H\|_{\mathcal H}}.}
\tag{28}
\]

Since the closed subspaces decrease to zero, their projections satisfy \(\|v_H\|\to0\) as \(H\to\infty\), and the necessary norm diverges. For instance, nested-projection orthogonality gives \(\|v_H-v_K\|^2=\|v_H\|^2-\|v_K\|^2\) for \(K\ge H\); the limit of this Cauchy family lies in every \(\mathcal T_H\) and hence is zero. This lower bound already uses one fixed row. Increasing the jet depth cannot remove it while that row's target stays unchanged.

For a quantitative version of (28), use (4), and assume the positive reference measure \(d\nu=\rho_J(E)dE\) has cumulative bound

\[
\nu\{E\le L\}\le C(1+L)^p e^{\gamma\sqrt L},\qquad p\ge0.
\tag{29}
\]

This includes (22), with an enlarged polynomial exponent, and the cumulative Cardy bound for an actual positive modular seed. Let a fixed physical jet kernel satisfy \(|\psi(E,J)|\le K(1+E)^d e^{-\lambda E}\). For all sufficiently large \(H\),

\[
\|v_H\|_\rho^2
=\int_{E>H}|\psi|^2\,d\nu
\le2CK^2(1+H)^{p+2d}e^{-2\lambda H+\gamma\sqrt H}.
\tag{30}
\]

To check the estimate, integrate the decreasing function \((1+E)^{2d}e^{-2\lambda E}\) against the cumulative measure. Discard the nonpositive lower-end term, bound its negative derivative by \(2\lambda\) times itself, and use (29). The remaining integrand has logarithmic derivative at most \(-\lambda\) once
\(H\ge\max\{1,2(p+2d)/\lambda,(\gamma/\lambda)^2\}\). Its integral is at most its value at \(H\) divided by \(\lambda\). This proves (30), including possible boundary atoms of a more general reference measure.

Combining (28) and (30) gives

\[
\boxed{\|\eta\|_\rho\ge
{|m|\over K\sqrt{2C}}(1+H)^{-d-p/2}
e^{\lambda H-(\gamma/2)\sqrt H}.}
\tag{31}
\]

Thus a persistent nonzero fixed-order jet costs exponentially in the absolute cutoff, despite a Cardy reference. This is not a statement that the tail target of actual freezing is persistent: its frozen slice and later rounding sources can cancel that output. It is a necessary test for any argument that treats an old defect as still present while repeatedly resetting its age to the newest shell width.

## Source and projection distinction

The persistent-output obstruction is realized by physical spectral sources. For example, a fractional scalar atom \(\alpha\delta_{(e,0)}\), \(0<\alpha<1\), discarded by downward rounding has the first odd thermal crossing moment

\[
m=\alpha e^{-\lambda e}(1-2\lambda e),
\tag{32}
\]

which is nonzero unless \(e=1/(2\lambda)\). The rounded-minus-original discrepancy has the opposite sign, with the same nonzero absolute value. This is an actual rounding source, not an arbitrary jet vector. A compensating density carrying the discarded atom's unchanged moment above increasingly large cutoffs is subject to (31). Once parts of that compensating density are frozen, its remaining required moment changes, and (31) applies to that actual remaining moment instead.

More generally, any nonzero compactly supported physical signed measure has a nonzero full crossing derivative at some finite order. Otherwise real analyticity would make its crossing residual vanish identically. Its reduced transform would then be a finite-total-variation homogeneous modular measure, which vanishes by [finite-variation rigidity](../convex-formulation/duality.md#finite-variation-rigidity). Hence some persistent finite-order row exists for every such unchanged source. This does not imply that a signed source plus an infinite signed tail cannot have zero full crossing.

For fixed source outputs and simultaneously increasing cutoff and depth, the feasible affine subsets of a common Hilbert space are nested and decreasing. Their minimum representatives \(f_n\), when the constraints are feasible, satisfy

\[
\|f_{n+1}\|^2=\|f_n\|^2+\|f_{n+1}-f_n\|^2.
\tag{33}
\]

The increment is in the old constraint kernel and hence orthogonal to the old minimum. Formula (33) concerns unchanged outputs; formula (9) concerns the changed outputs of actual freezing and source insertion. There is no contradiction between them.

## A degenerate weight

Choosing the weight \(e^{-2\lambda E}\) in ordinary density space can manufacture an apparent small-norm lift by making a physical observation unbounded. In one scalar row, fix \(m>0\) and set

\[
f_L(E)={m\over L}e^{\lambda E}\mathbf1_{[H,H+L]}(E).
\tag{34}
\]

Then

\[
\int e^{-\lambda E}f_L(E)\,dE=m,
\qquad
\int e^{-2\lambda E}|f_L(E)|^2\,dE={m^2\over L}\longrightarrow0.
\tag{35}
\]

The zeroth raw thermal moment is therefore not a bounded functional in that Hilbert space. The infimum norm for its nonzero target is zero and is not attained. Moreover, at the genuine cap rate \(\sigma<\lambda\),

\[
\int e^{-\sigma E}f_L(E)\,dE
={m e^{(\lambda-\sigma)H}\over L(\lambda-\sigma)}
\left(e^{(\lambda-\sigma)L}-1\right)\longrightarrow\infty.
\tag{36}
\]

This explicit positive source has finite support at each \(L\), but its small Hilbert norm supplies neither a thermal budget nor a Cardy-sized density bound. A common metric intended to control true cap and crossing rows must keep those rows continuous. The reserve metric (4) does so under (3).

## Remaining control

The common global reserve metric provides exact freezing geometry, an infinite-spin pointwise bound, and summable fresh forcing for explicit linear schedules. The unavailable estimate is a comparable cumulative bound for the promotion components in (9), together with an actual positive seed and preservation of its reserve. Neither a product of per-step inverse norms nor a fixed-source relocation obstruction settles that remaining problem.

Full lead and independent proof reviews passed on 2026-09-29; see [the batch review](review.md). The independent review checked the common weighted and infinite-spin geometry, the evaluation and raw-competitor bounds, both Cardy thresholds, the cumulative pointwise estimate (27b), the Stieltjes constant, and the physical-source argument. The sign convention for a discarded atom and the closed-subspace premises of the abstract Hilbert statement were clarified. No mathematical issue remained. No all-stage construction, endpoint result, or new \(\kappa\) interval is claimed.
