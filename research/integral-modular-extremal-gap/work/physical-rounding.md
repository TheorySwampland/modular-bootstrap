# Rounding by the actual physical crossing coefficient

A unit cell can be rounded to its first physical-crossing mean instead of its energy centroid. This exactly removes the first radial crossing error, preserves positivity, integrality, gap, and thermal convergence, and moves the node by at most a constant times its cell variance. For a sufficiently large positive gap, however, every nontrivial cell then has a strictly negative third radial crossing error. Freezing those nodes therefore encounters the same exponential tail cost at the next physical coefficient.

There is a constructive improvement. Two cells in one spin row can be correlated to match both the first and third physical coefficients exactly. An explicit margin condition is necessary and sufficient. For the complete inverse-plus-anchor response, their error is bounded by the physical Jensen defect times the oscillation of a curvature ratio. Under actual comparable-density assumptions this gives an inverse-square-density bound for a whole block. These are identities for the complete signed response, rather than estimates for a selected finite feature vector.

The [entry](../ENTRY.md) was reread in full. The complete response and its thermal Banach analyticity are those proved in [correlated reservoir](correlated-reservoir.md). The results below are new deductions and have not received separate independent review. They neither construct an infinite integer modular spectrum nor improve the bound on $\gamma_{\mathbb Z}$. The two-cell condition and complete-response Peano identity were developed with the `physical_cell` theory helper.

## Physical coordinate

Let $x=2\pi E$ and define polynomials by

$$
p_0(x)=1,\qquad
p_{n+1}(x)=xp_n'(x)+\left(\frac12-x\right)p_n(x).
\tag{1}
$$

The odd radial crossing kernels of a reduced primary are

$$
\psi_{2n+1}(E)=2p_{2n+1}(2\pi E)e^{-2\pi E}.
\tag{2}
$$

Indeed, these are the odd derivatives at $s=0$ of the difference between $e^{s/2-xe^s}$ and $e^{-s/2-xe^{-s}}$. The first two are

$$
\begin{aligned}
u(E):=\psi_1(E)&=(1-2x)e^{-x},\\
v(E):=\psi_3(E)&=
2\left(-x^3+\frac92x^2-\frac{13}4x+\frac18\right)e^{-x}.
\end{aligned}
\tag{3}
$$

Throughout the simultaneous first-and-third calculation assume

$$
E\ge g\ge\frac2\pi,\qquad x\ge4.
\tag{4}
$$

This convenient sufficient threshold avoids tracking the exact lower endpoint of a cubic inequality. On this range $u$ is strictly increasing and strictly concave:

$$
u'(E)=2(2\pi)\left(x-\frac32\right)e^{-x}>0,\qquad
u''(E)=2(2\pi)^2\left(\frac52-x\right)e^{-x}<0.
\tag{5}
$$

Use $u$ as an energy coordinate and set

$$
G(u)=v(E(u)).
\tag{6}
$$

The factors from the energy rescaling cancel in its second derivative:

$$
G''(u(E))
=\frac{e^x\left(4x^3-24x^2+45x-30\right)}
 {4(x-\frac32)^3}>0.
\tag{7}
$$

For $x=4+y$, the polynomial in the numerator is $4y^3+24y^2+45y+22$. Thus the third physical coefficient is strictly convex as a function of the first throughout (4).

## One physical mean per unit cell

Let $\mu$ be a unit-mass positive measure in one row, supported in $[L,U]\subset[g,\infty)$. Its first physical mean $\widetilde E$ is uniquely determined by

$$
u(\widetilde E)=\int u(E)\,d\mu(E).
\tag{8}
$$

It lies in $[L,U]$. If $m=\int E\,d\mu$ and $V=\int(E-m)^2d\mu$, concavity gives $\widetilde E\le m$. Taylor's formula and the mean-value theorem give

$$
0\le m-\widetilde E
\le
\frac{\sup_{[L,U]}[-u'']}{2\inf_{[L,U]}u'}V
\le \pi e^{2\pi(U-L)}V.
\tag{9}
$$

For the last inequality, both $u'$ and $-u''$ decrease on (4), and

$$
\frac{\sup[-u'']}{2\inf u'}
=
\pi\frac{2\pi L-\frac52}{2\pi U-\frac32}
e^{2\pi(U-L)}
\le\pi e^{2\pi(U-L)}.
$$

Existence, uniqueness, and the first inequality in (9) already hold for $g>5/(4\pi)$, with the displayed supremum/infimum constant. The simpler final constant and the third-coefficient argument use (4).

The cell matches its first physical coefficient exactly, but strict convexity in (7) gives

$$
\begin{aligned}
v(\widetilde E)-\int v(E)\,d\mu(E)
&=G\left(\int u\,d\mu\right)-\int G(u)\,d\mu\\
&\le-\frac12\left(\inf_{u([L,U])}G''\right)
\operatorname{Var}_\mu(u).
\end{aligned}
\tag{10}
$$

Equality holds exactly when the cell is a point mass. The variance can also be bounded below by

$$
\operatorname{Var}_\mu(u)
\ge\left(\inf_{[L,U]}u'\right)^2V,
\tag{11}
$$

using the independent-copy formula for variance. Thus every nontrivial cell has the same strictly negative third crossing error. The replacement of a centroid by a first physical mean does not remove all physical crossing error.

## Actual input and frozen prefix

Let $\nu$ be a positive exactly modular real spectrum with fixed vacuum and gap (4). Partition each row into consecutive unit-mass measures and use (8) in every cell. Such a partition applies directly to an atomic real spectrum by splitting the mass of an atom between neighboring cells when necessary. For the asymptotic input at $a>2$, the fixed-row thermal asymptotic in [physical innovation](physical-innovation.md), equations (43)–(44), gives infinite mass in every fixed row; local finiteness then makes every unit slice bounded. A finite row of integer total mass also causes no difficulty.

The resulting measure

$$
Q=\sum_{J,i}\delta_{(\widetilde E_{J,i},J)}
\tag{12}
$$

is positive, integral, uncensored, and has gap at least $g$. For any choice of one node inside each consecutive unit cell, the row counting functions obey

$$
|N_{Q,J}(t)-N_{\nu,J}(t)|\le1.
\tag{13}
$$

Only rows $|J|<t$ can contribute at energy $t$. Therefore

$$
|N_Q(t)-N_\nu(t)|\le2t+1,\qquad
\int e^{-\beta E}dQ
\le\int e^{-\beta E}d\nu+1+\frac2\beta,
\quad\beta>0.
\tag{14}
$$

This supplies local finiteness and all-temperature convergence without a density assumption. It also transfers a fixed-charge counting bound from $\nu$ with an additive linear error. Unlike the energy-centroid rule, the physical-mean rule need not decrease every Boltzmann sum.

Its complete first physical crossing coefficient vanishes, since every cell matches (8). Its third physical crossing coefficient, including the unchanged vacuum, is

$$
b_3=\sum_{J,i}\left[
v(\widetilde E_{J,i})-\int v(E)\,d\mu_{J,i}(E)
\right]<0
\tag{15}
$$

whenever one cell is nontrivial. The sum converges absolutely by (14), the thermal convergence of $\nu$, and polynomial Boltzmann bounds for $v$. In particular, a nonintegral actual input is not made modular by this rule.

Fix a prefix $Q_C=Q|_{E\le C}$ and keep the same vacuum. Its third physical coefficient tends to $b_3$ as $C\to\infty$. Any exactly modular completion by a signed tail $\lambda_C$ supported on $E>C$ satisfies, for each fixed $0<\beta<2\pi$ and all sufficiently large $C$,

$$
\boxed{\quad
\|\lambda_C\|_\beta
\ge
\frac{|b_3|}{2A_\beta(1+C)^3}
e^{(2\pi-\beta)C}.
\quad}
\tag{16}
$$

Here $\|\lambda\|_\beta=\sum_J\int e^{-\beta E}d|\lambda_J|$, and $A_\beta$ is any constant giving

$$
\sup_{E>C}|v(E)|e^{\beta E}
\le A_\beta(1+C)^3e^{-(2\pi-\beta)C}
$$

for sufficiently large $C$. This is the higher-jet form of the exact physical tail identity in [correlated reservoir](correlated-reservoir.md). Thus matching the first actual coefficient locally only transfers the fixed-prefix obstruction to the third. The argument concerns this specific rounding, not all correlated integer choices.

## Two cells matching both coefficients

Push two unit-mass cells in the same row into the $u$ coordinate, and retain the notation $\mu_1,\mu_2$ for these pushed-forward measures. Suppose their support intervals are ordered:

$$
[A_1,B_1]\le[A_2,B_2].
$$

Define

$$
\begin{gathered}
u_i=\int u\,d\mu_i,\qquad
V_i=\int(u-u_i)^2d\mu_i,\qquad
\Delta=u_2-u_1>0,\\
\delta=\sum_{i=1}^2\left(\int G\,d\mu_i-G(u_i)\right),\qquad
r=\min(u_1-A_1,B_2-u_2).
\end{gathered}
\tag{17}
$$

On the combined interval assume

$$
0<g_-\le G''\le g_+.
\tag{18}
$$

A pair of within-cell atoms matches both physical coefficients if and only if

$$
\boxed{\qquad
\delta\le H(r),\qquad
H(d)=G(u_1-d)+G(u_2+d)-G(u_1)-G(u_2).
\qquad}
\tag{19}
$$

When feasible, the unique pair is

$$
u'_1=u_1-d,\qquad u'_2=u_2+d,\qquad
H(d)=\delta,\qquad 0\le d\le r.
\tag{20}
$$

To prove necessity as well as sufficiency, first-coefficient matching forces the two displacements to be opposite. Within the ordered cells, moving the lower node upward and the upper node downward decreases the convex sum unless both displacements vanish. Since $\delta\ge0$, a nontrivial solution must spread the nodes as in (20). The function $H$ is strictly increasing for $d\ge0$, and its maximal allowable argument is exactly $r$.

The curvature bounds imply

$$
\begin{aligned}
g_-(\Delta d+d^2)&\le H(d)\le g_+(\Delta d+d^2),\\
\frac{g_-}2(V_1+V_2)&\le\delta\le\frac{g_+}2(V_1+V_2).
\end{aligned}
\tag{21}
$$

For example, integrate
$H'(d)=G'(u_2+d)-G'(u_1-d)$ and use the length $\Delta+2d$. The convenient sufficient condition and movement bounds are

$$
\begin{gathered}
\delta\le g_-\Delta r,\\
d\le\frac{\delta}{g_-\Delta}
\le\frac{g_+(V_1+V_2)}{2g_-\Delta},\qquad
d\le\frac{\sqrt{\Delta^2+4\delta/g_-}-\Delta}{2},\\
|E(u_i')-E(u_i)|\le\frac d{\inf u'}.
\end{gathered}
\tag{22}
$$

The separation in the denominator is material. Fixed-separated cells can have variance-order movements, whereas neighboring dense cells generally only give movements of order their width.

There need not be a feasible pair without an outward reserve. If the first cell is concentrated at $A_1$, then $r=0$. A nontrivial second cell still gives $\delta>0$, so (19) fails. Smooth positive approximations retain failure when the first outward reserve tends to zero and the second cell variance stays bounded away from zero. No density or reserve property of the actual input is implicit in (19).

## Comparable-density block

A sufficient actual-input condition is especially simple in the physical coordinate. Suppose consecutive unit cells belong to an interval with ordinary density

$$
0<\rho_-\le\rho(u)\le\rho_+,\qquad
\kappa=\frac{\rho_+}{\rho_-}.
\tag{23}
$$

Each cell has width at most $1/\rho_-$, variance at most $1/(4\rho_-^2)$, and each endpoint-to-mean distance is at least $1/(2\rho_+)$. The last fact follows by placing a probability density bounded by $\rho_+$ as close to that endpoint as possible.

For cells whose indices differ by $k$, their means satisfy $\Delta\ge k/\rho_+$. One can see this by writing their quantiles as $q(s)$ and $q(s+k)$: the upper density bound gives $q(s+k)-q(s)\ge k/\rho_+$ pointwise. Consequently

$$
\delta\le\frac{g_+}{4\rho_-^2},\qquad
g_-\Delta r\ge\frac{g_-k}{2\rho_+^2}.
$$

Thus

$$
\boxed{\qquad
k\ge\frac{g_+}{2g_-}\kappa^2
\qquad}
\tag{24}
$$

guarantees the sufficient condition in (22). Pair cell $i$ with cell $i+k$ in each block of $2k$ cells. Every node stays within its original cell, so (13)–(14) remain valid, and each block matches both physical coefficients exactly.

On shrinking intervals in a fixed regular energy range, $g_+/g_-\to1$. Hence a uniform bound on $\kappa$ allows a fixed integer $k>\kappa^2/2$ once the blocks are sufficiently small. These statements require an actual ordinary density. The original discrete real input does not satisfy (23), and the existing eventual Lorentz-smoothed density result does not provide this same-vacuum hypothesis at the desired initialization scale.

## Simultaneous complete-response estimate

Fix a protecting cutoff $C$ and a spin row $J$, with all cells strictly inside $|J|<E<C$ and away from the scalar origin. Let

$$
F(u)=K_C(E(u),J)=\mathcal T_C\delta_{(E(u),J)}
\tag{25}
$$

be the complete exterior repair column from [correlated reservoir](correlated-reservoir.md), including the inverse and direct threshold anchor. For each $\beta>0$, it is analytic on the compact interval as a function with values in the thermal measure Banach space.

For a feasible pair (20), define its full exterior discrepancy

$$
e(F)=F(u_1-d)+F(u_2+d)-\sum_{i=1}^2\int F(u)\,d\mu_i(u).
\tag{26}
$$

This admits a useful exact Peano identity. The spreading error

$$
S(F)=F(u_1-d)+F(u_2+d)-F(u_1)-F(u_2)
$$

and the cell Jensen error

$$
J(F)=\sum_i\left(\int F\,d\mu_i-F(u_i)\right)
$$

are both integrals of $F''$ against nonnegative Peano kernels $K_S$ and $K_J$. For example, $K_S$ rises linearly from $0$ to $d$ on $[u_1-d,u_1]$, equals $d$ on $[u_1,u_2]$, and falls linearly to $0$ on $[u_2,u_2+d]$. For a cell,

$$
K_{J,i}(t)=\int(u-t)_+\,d\mu_i(u)-(u_i-t)_+\ge0.
$$

The affine terms cancel, so these formulas hold for Banach-valued $F$ by Taylor integration. Exact third-coefficient matching says

$$
\int K_S(t)G''(t)\,dt
=\int K_J(t)G''(t)\,dt=\delta.
$$

If $\delta>0$, define probability measures
$dP=\delta^{-1}K_SG''dt$ and $dQ=\delta^{-1}K_JG''dt$. Then

$$
\boxed{\quad
e(F)=\delta\left(
\mathbb E_P\frac{F''}{G''}
-\mathbb E_Q\frac{F''}{G''}
\right).
\quad}
\tag{27}
$$

For $\delta=0$ the cells are point masses and $e(F)=0$. In either case, on the combined interval $I$,

$$
\boxed{\quad
\|e(F)\|_\beta
\le\delta\,
\operatorname{osc}_{I,\beta}\left(\frac{F''}{G''}\right)
\le\delta\,\operatorname{diam}(I)
\sup_I\left\|\left(\frac{F''}{G''}\right)'\right\|_\beta.
\quad}
\tag{28}
$$

Here the oscillation is the diameter of the image in thermal norm. Equation (27) automatically annihilates every response in the affine span of $1,u,G$. It bounds all exterior rows and energies simultaneously; no finite output family or endpoint Gram occurs.

In energy coordinates its curvature ratio is

$$
B_C(u(E),J):=\frac{F''(u(E))}{G''(u(E))}
=
\frac{u'(E)\partial_E^2K_C(E,J)-u''(E)\partial_EK_C(E,J)}
 {u'(E)v''(E)-u''(E)v'(E)}.
\tag{29}
$$

Thus the required quantity is a correlated derivative of the complete column.

For a row interval of $u$-length $L$ satisfying (23), assume its mass is a multiple of $2k$ and use the pairing in (24). The union of the two cells in each pair has diameter at most $(k+1)/\rho_-$. Also

$$
\sum_iV_i\le\frac14\sum_i\ell_i^2
\le\frac{L}{4\rho_-},
\qquad
\sum_{\rm pair}\delta\le\frac{g_+L}{8\rho_-}.
$$

Summing (28) proves the full-block bound

$$
\boxed{\quad
\left\|\mathcal T_C(Q_{\rm block}-\nu_{\rm block})\right\|_\beta
\le
\frac{g_+(k+1)L}{8\rho_-^2}
\sup_I\|\partial_uB_C(u,J)\|_\beta.
\quad}
\tag{30}
$$

The gain is inverse-square density, compared with the inverse-density centroid bound for the unnormalized curvature in [correlated reservoir](correlated-reservoir.md). It applies to every finite such block and includes the actual anchor. It is not a convergence theorem until the complete ratio derivative and the actual density are bounded along the construction.

## Cost remaining in the curvature ratio

The physical identities also constrain the norm in (30). For every odd radial kernel and each fixed compact input interval,

$$
\int\psi_{2n+1}(e)\,dF(u)(e,j)
=-\psi_{2n+1}(E(u)).
\tag{31}
$$

Banach analyticity permits differentiation with respect to $u$. Put
$H(u)=\psi_5(E(u))$. For $0<\beta<2\pi$, the first and third witnesses applied to $\partial_uB_C$ vanish, while the fifth gives

$$
\int\psi_5(e)\,d(\partial_uB_C)(e,j)
=-\left(\frac{H''}{G''}\right)'(u).
\tag{32}
$$

The function on the right is not identically zero on any open interval of (4). Otherwise $H=aG+bu+c$ there, hence throughout the connected energy range by analyticity. Taking $E\to\infty$ gives $c=0$, and (1)–(2) then contradict the distinct polynomial degrees $5,3,1$ after cancellation of $e^{-2\pi E}$. Its zeros are therefore isolated.

At any fixed input coordinate where this derivative is nonzero, the support of the complete column beyond $C$ gives, for sufficiently large $C$,

$$
\boxed{\quad
\|\partial_uB_C(u,J)\|_\beta
\ge
\frac{\left|\left(H''/G''\right)'(u)\right|}
 {A_{\beta,5}(1+C)^5}
e^{(2\pi-\beta)C}.
\quad}
\tag{33}
$$

This prevents a uniformly mild curvature-ratio bound for a fixed old interval as the protecting cutoff recedes. It does not prove that every actual paired discrepancy has a nonzero fifth coefficient: the difference of the two Peano averages in (27) can have additional cancellation. The new upper bound retains that possibility through its exact signed identity. Boundary-local cells, whose input energies move with $C$, are also not covered by a fixed-input conclusion from (33).

## Fixed-block obstruction to an infinite local hierarchy

There is a stronger limitation on an all-orders rule confined to one compact block. Let $\sigma$ be a finite signed compactly supported measure on energy and suppose

$$
\int\psi_{2n+1}(E)\,d\sigma(E)=0
\qquad\text{for every }n\ge0.
\tag{34}
$$

Then $\sigma=0$. To prove this, define the entire Laplace transform

$$
L(z)=\int e^{-2\pi zE}d\sigma(E),
\qquad
\Phi(s)=e^{s/2}L(e^s).
$$

All odd derivatives of $\Phi$ vanish at zero by (34). Analyticity makes $\Phi(s)=\Phi(-s)$, first locally and then everywhere. On the positive real axis this says

$$
L(y)=y^{-1}L(1/y).
\tag{35}
$$

The identity theorem extends (35) to $\mathbb C\setminus\{0\}$. Since $L$ is analytic at zero, its right side is $O(|y|^{-1})$ uniformly in argument as $|y|\to\infty$. Liouville's theorem gives $L=0$, and uniqueness of the compactly supported Laplace transform gives $\sigma=0$.

Now let $\mu$ be a positive measure of integer mass $M$ in one fixed spin row, supported on a compact interval $I$, and assume it is not already a sum of $M$ unit atoms. There are a finite $N$ and an $\varepsilon>0$ such that every configuration $E_1,\ldots,E_M\in I$ satisfies

$$
\boxed{\quad
\max_{0\le n<N}
\left|
\sum_{i=1}^M\psi_{2n+1}(E_i)
-\int\psi_{2n+1}(E)\,d\mu(E)
\right|\ge\varepsilon.
\quad}
\tag{36}
$$

Indeed, the configuration space $I^M$ is compact. If the sets matching the first $N$ odd coefficients were nonempty for every $N$, their nested intersection would be nonempty. Equation (34) would force the resulting integer measure to equal $\mu$, a contradiction. Thus one finite matching set is empty, and continuity gives a positive minimum of its residual on $I^M$.

This also excludes a sequence of confined $M$-node configurations whose errors tend to zero for successively more odd coefficients, even if the nodes keep moving. For several spin rows, radial coefficients only determine the aggregate energy measure, so the conclusion must be stated for that aggregate; it cannot distinguish unequal spin assignments at the same energy.

The scope is local. Equation (36) does not exclude cancellation between unboundedly many blocks, nodes that exchange mass between blocks, or an evolving input with no fixed compact block required to preserve all its original physical moments. It identifies a necessary change of strategy: an infinite physical hierarchy cannot be implemented independently inside every fixed nonintegral block.

The constructive interface now available is (19), (27), and (30): actual within-cell two-jet matching with a complete-response bound. The remaining requirement is a global correlation or an evolving same-vacuum density mechanism that makes the whole physical residual decrease at the tail rate, rather than freezes a nonzero higher coefficient. No such summable infinite construction is established here.
