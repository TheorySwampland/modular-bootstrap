# Integer transport geometry

## Status

This note gives an exact criterion for realizing a cumulative flux by integer spectra, a complete thermal transport metric, and a uniform nonlinear remainder estimate in thermal atom coordinates. It also identifies a restriction of uniformly bounded energy motion: such motion cannot remove a divergent hotter thermal sum. Arbitrarily large tail motion has arbitrarily small cost in the thermal metric and can remove that divergence.

These are geometric and analytic statements, not an existence proof for a modular spectrum. The construction still needs admissible integer corrections of the actual crossing residual. In particular, the continuum flux of a rounding error is not automatically a motion of the rounded integer atoms.

An independent proof review on 2026-09-29 checked the full note, including the completeness and flux criteria, both constants in the nonlinear estimate, the compact-derivative limitation, and the atom-preserving tail transport construction.

All energies below are the shifted energy in the [problem](../../input/problem.md). Fix

\[
s>0,\qquad \lambda=2\pi s,\qquad b>0,\qquad L_J=\max(b,|J|),\qquad Q_J=e^{-\lambda L_J}.
\tag{1}
\]

Let \(\mathcal I_s\) include the empty measure and all integer counting measures on \(E\ge L_J\), \(J\in\mathbb Z\), with

\[
P_\mu(s)=\sum_{(E,J)\in\mu}e^{-\lambda E}<\infty.
\tag{2}
\]

Multiplicity is expanded into unit atoms. This cap already implies local finiteness, since the number of atoms with energy at most H is at most \(e^{\lambda H}P_\mu(s)\). No modularity or convergence below temperature s is assumed.

## Complete coordinate

Within each spin sector, order the energies increasingly and set

\[
q_{J,n}=e^{-\lambda E_{J,n}},\qquad n\ge1.
\tag{3}
\]

A sector with finitely many atoms is padded by zeros; zero represents absence at infinite energy. Then \(\mathcal I_s\) is identified exactly with the closed subset

\[
\mathcal Q_s=\left\{
q\in\ell^1(\mathbb Z\times\mathbb N):
Q_J\ge q_{J,1}\ge q_{J,2}\ge\cdots\ge0
\right\}.
\tag{4}
\]

Indeed, every positive coordinate determines a finite real energy satisfying purity and the gap lower bound. Summability bounds the number of coordinates above each positive threshold, so the resulting measure is locally finite. Conversely, (2) gives (4). Coordinate inequalities are closed under \(\ell^1\) convergence.

Define

\[
\boxed{d_s(\mu,\nu)=\sum_{J,n}|q_{J,n}-r_{J,n}|.}
\tag{5}
\]

Thus \(\mathcal I_s\) is complete. The cap subset \(P_\mu(s)\le M\) is closed and complete, and

\[
|P_\nu(s)-P_\mu(s)|\le d_s(\mu,\nu).
\tag{6}
\]

To preserve an exact gap, select a fixed finite integer measure \(\pi\in\mathcal I_s\) that contains an atom at \((b,J_*)\), where \(|J_*|\le b\), and work with \(\mu=\pi+\widetilde\mu\). Apply (3)–(5) to the remaining atoms. Addition of the common \(\pi\) leaves the cumulative-discrepancy formula below unchanged, so this is also the restriction of (5). The resulting pinned class is complete and nonempty, with exact first energy b. Requiring merely that the spectrum be nonempty, without a pin, would not define a complete class: \(\delta_{(n,0)}\) converges to the empty spectrum.

The segment \(q(t)=(1-t)q+tr\) remains in (4) and obeys

\[
d_s(q(t),q(t'))=|t-t'|d_s(q,r),\qquad
P_{q(t)}(s)=(1-t)P_q(s)+tP_r(s).
\tag{7}
\]

At every t it represents integer multiplicities, with real moving energies \(-\lambda^{-1}\log q_{J,n}(t)\). Fractional coordinates here are thermal weights of unit atoms, not fractional multiplicities. A zero endpoint allows an atom to enter from or escape to infinite energy. Positive endpoints move along finite energies.

The cap set is generally not compact in \(d_s\). For example, \(\mu_n=\lfloor e^{\lambda n}\rfloor\delta_{(n,0)}\), with integer \(n\ge b\), has cap at most one and tends vaguely to zero, while \(d_s(\mu_n,0)\to1\). An \(\ell^1\)-convergent subsequence would also have to converge coordinatewise to zero, so none exists. Summable \(d_s\) movement is therefore a stronger hypothesis than the earlier one-cap subsequence compactness. For every \(u>s\), the cap set is compact in \(d_u\): the tail bound

\[
\sum_{E>H}e^{-2\pi uE}\le M e^{-2\pi(u-s)H}
\tag{8}
\]

upgrades local integer-measure compactness to \(d_u\) compactness. Equivalently, take a coordinatewise convergent subsequence of the ordered q arrays, use the cap and Fatou to identify its limit, and apply (8) to control all remaining coordinates in the u metric.

## Exact flux criterion

Extend the counting function by zero below the spin threshold:

\[
N_{\mu,J}(E)=\mu([L_J,E]\times\{J\}),\qquad
N_{\mu,J}(E)=0\quad(E<L_J).
\tag{9}
\]

For \(D_J=N_{\nu,J}-N_{\mu,J}\), the layer-cake identity for two ordered sequences gives

\[
\boxed{
d_s(\mu,\nu)
=\lambda\sum_J\int_{L_J}^{\infty}e^{-\lambda E}|D_J(E)|\,dE.}
\tag{10}
\]

One proof is to write \(|q-r|=\int_0^{Q_J}|\mathbf1_{z\le q}-\mathbf1_{z\le r}|\,dz\). Since both coordinate sequences are ordered, their indicator sequences are nested initial intervals for every z; the sum of absolute indicator differences is therefore the absolute difference of their counts. Substitute \(z=e^{-\lambda E}\) and sum over J. Tonelli justifies all exchanges. Likewise,

\[
P_\nu(s)-P_\mu(s)
=\lambda\sum_J\int_{L_J}^{\infty}e^{-\lambda E}D_J(E)\,dE.
\tag{11}
\]

Consequently, a proposed family of fluxes D has an endpoint \(\nu\in\mathcal I_s\) with \(N_\nu-N_\mu=D\) if and only if both of the following conditions hold:

* For every J, \(N_{\mu,J}+D_J\) is zero below \(L_J\) and is a nonnegative, nondecreasing, right-continuous integer-valued function that is finite at every finite E.
* The right side of (10) is finite, with its sum over all spins included.

The first condition produces the integer atoms from the staircase jumps; it cannot have a continuous increase because it is integer-valued. The second condition and \(P_\mu(s)<\infty\), together with layer cake, imply \(P_\nu(s)<\infty\). Purity bounds the number of spins in each energy sublevel, and the cap bounds the total count. This proves both necessity and sufficiency. If D is initially specified only almost everywhere, the condition is existence of the indicated right-continuous representative. A pin is preserved by applying this criterion after subtracting the fixed pin.

There is also an exact bounded-motion criterion. For a given \(w\ge0\), a spin-preserving bijection of the unit atoms with every energy displacement at most w exists if and only if

\[
\boxed{
N_{\mu,J}(E-w)\le N_{\nu,J}(E)\le N_{\mu,J}(E+w)
\quad\text{for every real E and every J}.}
\tag{12}
\]

Necessity counts where each matched atom can land. Conversely, (12) forces the two sectors to have the same finite cardinality, or both to have infinitely many atoms, and their ordered energies obey \(|E_{J,n}-F_{J,n}|\le w\). Matching these ordered energies proves sufficiency. An equivalent coordinate criterion is

\[
e^{-\lambda w}q_{J,n}\le r_{J,n}\le e^{\lambda w}q_{J,n}.
\tag{13}
\]

Thus a closed finite corridor around a specified ordered spectrum is complete, preserves each spin's atom count, and excludes passage through zero of an initially positive coordinate. Without such a corridor, \(d_s\) completeness correctly allows escape to infinity.

For successive endpoints \(\mu_0,\mu_1,\mu_2\), the fluxes compose exactly:

\[
D_{02}=D_{01}+D_{12},\qquad
d_s(\mu_0,\mu_2)\le d_s(\mu_0,\mu_1)+d_s(\mu_1,\mu_2).
\tag{14}
\]

If \(\sum_n d_s(\mu_{n+1},\mu_n)<\infty\), completeness gives an integer endpoint \(\mu_\infty\), and

\[
d_s(\mu_n,\mu_\infty)\le\sum_{k\ge n}d_s(\mu_{k+1},\mu_k),\qquad
P_{\mu_\infty}(s)\le P_{\mu_0}(s)+\sum_k d_s(\mu_{k+1},\mu_k).
\tag{15}
\]

The corresponding series of fluxes converges in the weighted \(L^1\) norm (10) to \(N_{\mu_\infty}-N_{\mu_0}\). These claims do not need pointwise convergence of a counting function at an atom's limiting energy.

## Exact transform response

For complex x,y with \(u=\operatorname{Re}y-|\operatorname{Im}x|\ge s\), define

\[
H_\mu(x,y)=\sum_J e^{2\pi ixJ}\int e^{-2\pi yE}\,d\mu_J(E).
\tag{16}
\]

The exact difference is

\[
\boxed{
H_\nu-H_\mu
=2\pi y\sum_J e^{2\pi ixJ}
\int_{L_J}^{\infty}e^{-2\pi yE}D_J(E)\,dE.}
\tag{17}
\]

For example, derive this from \(e^{-2\pi yE_0}=2\pi y\int_{E_0}^\infty e^{-2\pi yE}\,dE\), first for each positive measure and then subtract. Absolute convergence follows from the cap and purity. This avoids an unsupported boundary term at infinite energy. Equation (10) gives

\[
\boxed{
|H_\nu(x,y)-H_\mu(x,y)|
\le {|y|\over s}e^{-2\pi(u-s)b}d_s(\mu,\nu).}
\tag{18}
\]

The response is exactly linear in the cumulative flux; its realizability constraint is the integer staircase condition. The analogous reduced crossing difference is obtained by applying (17) at \((x,y)\) and at

\[
x'=-{x\over x^2+y^2},\qquad y'={y\over x^2+y^2},
\tag{19}
\]

with prefactors \(\sqrt y\) and \(\sqrt{y'}\). On a compact complex patch K with fixed holomorphic branches, put

\[
u_* =\inf_K\min\{\operatorname{Re}y-|\operatorname{Im}x|,
\operatorname{Re}y'-|\operatorname{Im}x'|\}>s.
\]

Then, with the same fixed vacuum,

\[
\|R_\nu-R_\mu\|_K\le
{e^{-2\pi(u_*-s)b}\over s}
\sup_K\bigl(|\sqrt y||y|+|\sqrt{y'}||y'|\bigr)
d_s(\mu,\nu).
\tag{20}
\]

In particular, a summable-cost sequence with residual tending to zero on this patch has an integer limit whose residual vanishes on K, with one cap. The [local continuation criterion](../uniform-crossing-control/local-criterion.md) supplies full modularity and all-temperature convergence when its domain and nonempty-real-open-patch hypotheses apply. Equation (20) supplies convergence; it does not produce the successive corrections.

## Uniform nonlinear estimate

For implementing corrections, temporarily keep labelled atoms without ordering. For each fixed spin label J, let

\[
0\le q_{J,n}\le Q_J,\qquad \sum_{J,n}q_{J,n}<\infty.
\tag{21}
\]

The labelled product box intersected with \(\ell^1\) is closed and convex. Sorting each spin sector returns (4), without changing the spectrum, and the sorted distance is at most the labelled \(\ell^1\) distance. The latter inequality follows directly from the layer-cake proof: the absolute difference of counts is no larger than the sum of labelled indicator differences. This lets a correction scheme preserve feasibility without imposing an artificial order restriction on labels.

Write \(p=y/s\). The transform and its linearization are

\[
H(q;x,y)=\sum_{J,n}e^{2\pi ixJ}q_{J,n}^{p},\qquad
DH_q[h]=\sum_{J,n}e^{2\pi ixJ}p q_{J,n}^{p-1}h_{J,n}.
\tag{22}
\]

Positive q uses its real logarithm in the complex power. At q=0, both the term and its derivative are defined as zero, justified by \(\operatorname{Re}p>1\). Each derivative is a bounded linear operator from labelled \(\ell^1\) to the patch supremum norm. Differentiability is relative to the closed feasible box; no open neighborhood through negative q is asserted. The pin and vacuum are fixed, so they contribute no derivative.

Fix \(0<\alpha\le1\) with \((1+\alpha)s\le u_*\), and put \(\beta=u_*-(1+\alpha)s\ge0\). Let \(L_q=DR_q\) be the reduced crossing derivative formed from (22). Define

\[
\begin{aligned}
H_K={e^{-2\pi\beta b}\over\alpha}\sup_K
\biggl[&|\sqrt y|\left|{y\over s}\left({y\over s}-1\right)\right|\\
&+|\sqrt{y'}|\left|{y'\over s}\left({y'\over s}-1\right)\right|\biggr],
\qquad C_K={H_K\over1+\alpha}.
\end{aligned}
\tag{23}
\]

For any two feasible labelled arrays q,r,

\[
\boxed{
\|L_r-L_q\|_{\ell^1\to C(K)}\le H_K\|r-q\|_1^\alpha,
\qquad
\|R(r)-R(q)-L_q(r-q)\|_K
\le C_K\|r-q\|_1^{1+\alpha}.}
\tag{24}
\]

The constants do not depend on a reservoir lattice, the number of atoms, their degeneracies, or a bound on the thermal cap. Each endpoint still needs a finite cap for its transform to be defined. For the sorted coordinate chart, \(\|r-q\|_1=d_s\), so (24) is a bound in the metric itself. For other labellings only the labelled distance in (24) is justified; a possibly larger labelled distance cannot be replaced by the smaller sorted distance without changing the matching and its derivative.

**Proof.** For one spin label, set \(f(t)=e^{2\pi ixJ}t^p\), \(0<t\le Q_J\). Purity gives

\[
\begin{aligned}
|f''(t)|
&=|p(p-1)|e^{-2\pi\operatorname{Im}(x)J}t^{\operatorname{Re}p-2}\\
&\le |p(p-1)|e^{-2\pi\beta b}t^{\alpha-1}.
\end{aligned}
\tag{25}
\]

Indeed, bound the spin factor by \(e^{2\pi|\operatorname{Im}x||J|}\), use \(t\le e^{-2\pi sL_J}\) in the factor \(t^{\operatorname{Re}p-1-\alpha}\), and then use \(|J|\le L_J\) and \(L_J\ge b\). The exponent \(\operatorname{Re}p-1-\alpha\) is nonnegative under the domain hypothesis.

Integration and \(|v^\alpha-w^\alpha|\le|v-w|^\alpha\) give

\[
|f'(v)-f'(w)|\le {|p(p-1)|\over\alpha}e^{-2\pi\beta b}|v-w|^\alpha.
\tag{26}
\]

The same estimate holds at zero by continuity. Multiply by the square-root prefactors, add the transformed coordinate contribution, and take the supremum over labels and K to obtain the first inequality in (24). Integrate that derivative difference along the feasible segment \(q+t(r-q)\), obtaining \(\int_0^1t^\alpha dt=(1+\alpha)^{-1}\), to obtain the second. Absolute convergence follows from the bounded derivative columns and \(r-q\in\ell^1\). ∎

For any strict thermal margin \(u_*>s\), some positive α is available. A quadratic remainder is available when \(u_*\ge2s\). These estimates control the actual nonlinear update without requiring preservation of the earlier band-power coefficient class.

There is still a precise linear limitation in these coordinates. The derivative annihilates every zero coordinate, so first-order motion cannot create atoms from the padded slots at infinity. Moreover, its column at coordinate i has norm at most

\[
e^{-2\pi\beta b}\sup_K
\left(|\sqrt y||y/s|+|\sqrt{y'}||y'/s|\right)q_i^\alpha.
\]

Because \(q\in\ell^1\), these column norms tend to zero, and finite-coordinate truncations approximate \(L_q:\ell^1\to C(K)\) in operator norm. Thus this derivative is compact and cannot have a bounded right inverse onto an infinite-dimensional closed residual subspace with the inherited supremum norm. This does not exclude stronger analytic source norms, inverses with loss of domain, or finite-mode corrections. The estimates supply nonlinear control; they do not supply those inverses or make arbitrary analytic residuals correctable. The earlier [compactness obstruction](../analytic-integerization/obstruction.md) remains consistent with this conclusion.

## Rounding flux

The same weighted integral (10) makes sense between positive real measures, even when one endpoint is not integer. For a unit-mass rounding cell \(\mu_C\) on \([\ell,u]\) at spin J, with energy barycenter m, its actual flux is

\[
D_C(E)=\mathbf1_{m\le E}-\mu_C([\ell,E]).
\tag{27}
\]

It vanishes outside \([\ell,u]\), is nonpositive before m and nonnegative after m, and obeys

\[
\int_\ell^u D_C(E)\,dE=0,\qquad
\int_\ell^u|D_C(E)|\,dE=\int|E-m|\,d\mu_C(E).
\tag{28}
\]

The first identity is exactly preservation of the first moment; the second is transport to the single atom at m. In thermal coordinates its exact cell cost is

\[
\boxed{
\lambda\int_\ell^u e^{-\lambda E}|D_C(E)|\,dE
=\int|e^{-\lambda E}-e^{-\lambda m}|\,d\mu_C(E).}
\tag{29}
\]

For example this is at most \(\lambda e^{-\lambda\ell}\sigma_C\), by the mean-value theorem and Cauchy–Schwarz, where \(\sigma_C\) is the cell's energy standard deviation. A discarded positive remainder \(\rho\) has flux \(-N_\rho\), with cost exactly \(P_\rho(s)\). Summing (29) and this remainder gives an upper bound for the full rounding flux cost; for ordered quantile cells with a final tail remainder it is an equality, since their fluxes have disjoint interiors. The [quadratic rounding estimate](../analytic-integerization/rounding.md) is sharper for analytic error because the signed identity in (28) cancels the first-order term, while the transport norm takes absolute values.

Starting from the rounded integer measure ν, exact reversal of the rounding flux would have endpoint μ. If μ is noninteger, the staircase criterion rejects that correction immediately. A correction of crossing alone may include an additional flux whose reduced crossing response in (17) vanishes. Constructing such a flux while satisfying the staircase condition is the unresolved step; neither the norm identity nor the nonlinear remainder bypasses it.

## Thermal convergence under motion

**Finite-corridor obstruction.** Suppose all unit atoms of \(\mu_0\) are moved with their spin fixed to an endpoint \(\mu_\infty\), with no creation or loss and \(|E_i^\infty-E_i^0|\le W<\infty\). Then, for every \(t>0\), including extended values,

\[
e^{-2\pi tW}P_{\mu_0}(t)
\le P_{\mu_\infty}(t)
\le e^{2\pi tW}P_{\mu_0}(t).
\tag{30}
\]

This follows termwise. In particular, an iteration with \(\sum_n\sup_i|E_i^{n+1}-E_i^n|<\infty\) preserves every thermal convergence or divergence threshold. If its initial reservoir diverges at a hotter temperature, it cannot converge to exact local crossing under the positive one-cap continuation criterion, since that criterion would force convergence at every positive temperature. The earlier [band reservoir](../analytic-integerization/band-lift.md) allows such initial hot divergence, so summable uniform energy shifts are a substantive extra restriction, not a harmless convergence device.

**Tail transport repair.** By contrast, all-temperature spectra are dense in \(\mathcal I_s\) under \(d_s\), even preserving every atom and its spin. Fix \(R>\max(b,1)\), leave every energy at most R unchanged, and replace every larger E by \(E^2\). This monotone map preserves ordering, purity, multiplicities, and a pin at b. For any \(t>0\),

\[
e^{-2\pi tE^2}
\le \exp\!\left({\pi s^2\over2t}\right)e^{-2\pi sE},
\tag{31}
\]

by completing the square, so the new spectrum \(\nu_R\) converges at every positive temperature. Since every changed atom moves upward,

\[
d_s(\mu,\nu_R)
=P_\mu(s)-P_{\nu_R}(s)
\le\sum_{E>R}e^{-2\pi sE}\longrightarrow0.
\tag{32}
\]

Thus no change to a finite low-energy prefix, deletion, or multiplicity change is needed to remove hot divergence at arbitrarily small thermal transport cost. This can perturb crossing by the small bound (20); it does not preserve exact crossing. The distinction between (30) and (32) explains why a nonlinear construction in the complete thermal coordinates can allow behavior excluded by a fixed uniform energy corridor.
