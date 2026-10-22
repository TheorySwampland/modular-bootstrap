# Compact source radial order raising

An actual compact source which already annihilates the old row moments can be corrected at the next order by an explicit flow of separated occupied donor groups. Placing the donors below the source removes thermal amplification. The nonlinear flow uses only the source-specific top column of a positive moment matrix; no bound for the full inverse or a worst-case projected frame is needed.

The result retains actual node masses and an actual source norm. It does not assume that an arbitrary inherited source has the required compact representation or old annihilation. The colder reserve must remain above the gap and the spin boundary.

## Actual source and physical scope

Fix a thermal rate $\beta>0$, one integer spin row $J$, and an integer $N\ge2$. Let $\sigma$ be the actual signed current-minus-reference source on that row, supported in

$$
[A,C]=[Q-S,Q+S],\qquad S>0.
$$

Assume the exact old annihilation conditions

$$
\sigma(e^{-\beta E}p(E))=0
\qquad(\deg p<N).
\tag{1}
$$

The only remaining functional on polynomials through degree $N$ is determined by

$$
s_N=\sigma\bigl(e^{-\beta E}(E-Q)^N\bigr).
\tag{2}
$$

For the physical elliptic family take $\beta=\pi\sqrt3$. On a fixed nonzero spin row, the forbidden ST polynomials through degree $N-1$ span all polynomials of degree at most $N-1$, as proved in [elliptic-row-projection-obstruction.md](elliptic-row-projection-obstruction.md). Thus, for a source supported on that single row, old ST annihilation implies (1). On $J=0$ the old ST span has one missing Laguerre-moment direction; condition (1) must then be provided separately. A per-row thermal-polynomial sweep can supply (1), but merely canceling a global old block across several rows does not automatically supply it row by row.

Correcting all moments through degree $N$ on this row corrects its contribution to every physical mixed ST jet through that degree. The analogous statement holds for any physical subfamily contained in the same thermal-polynomial span.

## Source-specific Chebyshev estimate

Old annihilation permits replacing the monomial in (2) by the monic Chebyshev polynomial

$$
q_N(E)=2^{1-N}S^N T_N\!\left(\frac{E-Q}{S}\right).
$$

Therefore

$$
|s_N|\le2^{1-N}S^N
\int e^{-\beta E}\,d|\sigma|(E)
\le2^{1-N}S^Ne^{-\beta A}\operatorname{TV}(\sigma).
\tag{3}
$$

There is a useful alternative in terms of the actual cumulative discrepancy. Let $U$ be a primitive of $\sigma$ on $[A,C]$, with the endpoint terms retained in integration by parts, and put

$$
\mathcal B_\sigma
=|U(A^-)|+|U(C)|+\int_A^C|U(E)|\,dE,
$$

$$
\mathcal B_{\mathrm{eff}}
=\left(1+\beta+\frac{N^2}{S}\right)\mathcal B_\sigma.
\tag{4}
$$

The Chebyshev bounds $\|q_N\|_\infty=2^{1-N}S^N$ and $\|q_N'\|_\infty\le(N^2/S)\|q_N\|_\infty$ give

$$
|s_N|\le2^{1-N}S^Ne^{-\beta A}\mathcal B_{\mathrm{eff}}.
\tag{5}
$$

Indeed, apply integration by parts to $e^{-\beta E}q_N(E)$, including both endpoint terms. No total-variation estimate or zero unweighted mass is needed for (5). If $U$ is the source's own cumulative function starting from zero, its left endpoint term vanishes; its right endpoint must still be retained unless the source has zero total mass.

Below, let $\mathcal H_\sigma$ be either valid source bound, $\operatorname{TV}(\sigma)$ or $\mathcal B_{\mathrm{eff}}$, or their minimum when both are known.

## Colder occupied donor group

Choose $N+1$ actual finite groups on the same row, with current node energies and positive integer multiplicities in

$$
I_k=[B+dk-w,B+dk+w],\qquad 0\le k\le N.
$$

Their actual masses and thermal masses are

$$
M_k=\sum_{i\in I_k}d_i>0,\qquad
A_k=\sum_{i\in I_k}d_ie^{-\beta E_i}.
\tag{6}
$$

Fix a movement allowance $h>0$ and require

$$
D_h:=d-2w-2h>0.
\tag{7}
$$

Use the cold placement

$$
B=A-w-h-dN.
\tag{8}
$$

Every donor's energy, even after an upward movement of size $h$, then lies at or below the source's lower edge $A$. Every expanded donor window must also remain above the original gap and $|J|$. These are genuine geometric requirements; rows too close to the light cone may not have this colder reserve.

Translate all nodes of group $k$ by a common $u_k$. Their integer multiplicities are unchanged. No coincident atoms or microscopic spacing are assumed.

## Actual positive moment matrix

For $|u_k|\le h$, define the probability measure

$$
d\mu_k^{u_k}(E)
=A_k^{-1}\sum_{i\in I_k}d_ie^{-\beta E_i}
\delta_{E_i+u_k}(dE).
$$

The group thermal mass after translation is exactly $A_ke^{-\beta u_k}$. Let

$$
C_{mk}(u)=\int(E-Q)^m\,d\mu_k^{u_k}(E),
\qquad 0\le m,k\le N.
$$

Multilinearity gives the exact determinant representation

$$
\det C(u)=\int\prod_{i<j}(E_j-E_i)
\prod_{k=0}^{N}d\mu_k^{u_k}(E_k)>0.
\tag{9}
$$

The strict sign follows from the ordered separated windows. If $D_{\widehat k}(u)$ is the corresponding degree-$0$ through degree-$(N-1)$ determinant with group $k$ omitted, then

$$
\det C(u)\ge
D_h^N k!(N-k)!\,D_{\widehat k}(u).
\tag{10}
$$

To see this, factor the full Vandermonde into the Vandermonde without $E_k$ and the $N$ distances to $E_k$. Each distance is at least $D_h|j-k|$. Integrating this pointwise bound proves (10). Thus the estimate applies to the actual occupied groups rather than to idealized point centers.

## Explicit nonlinear order-raising flow

Let $\mathcal F_m(u)$ be the donor change in the moment $e^{-\beta E}(E-Q)^m$. Its derivative matrix factors as

$$
D\mathcal F(u)
=T\,C(u)\,\operatorname{diag}(A_ke^{-\beta u_k}),
\tag{11}
$$

where $T$ is lower bidiagonal with diagonal $-\beta$ and entry $m$ in position $(m,m-1)$. This is the exact identity

$$
\partial_E[e^{-\beta E}(E-Q)^m]
=e^{-\beta E}\left[-\beta(E-Q)^m+m(E-Q)^{m-1}\right].
$$

Consider the explicit flow starting from $u(0)=0$,

$$
u'(t)=D\mathcal F(u(t))^{-1}(-s_Ne_N).
\tag{12}
$$

The old coordinates remain zero along this flow and the new one changes linearly: $\mathcal F(u(t))=-ts_Ne_N$. Crucially,

$$
T^{-1}(-s_Ne_N)=\frac{s_N}{\beta}e_N.
$$

Only the top source column of $C(u)^{-1}$ is therefore used at every point of the nonlinear path. Cramer's rule and (10) give the uniform source-specific velocity bound

$$
\boxed{
|u_k'(t)|\le
\frac{|s_N|e^{\beta h}}
{\beta A_kD_h^Nk!(N-k)!}.
}
\tag{13}
$$

There is no additional full-frame inverse or curvature penalty. The vector field is analytic on the box $|u_k|<h$ because (9) keeps its determinant positive. A uniform displacement bound strictly inside that box supplies nonlinear continuation to $t=1$.

## Total transport and actual movement

Since $A_k\ge M_ke^{-\beta(B+dk+w)}$, multiplication of (13) by $M_k$ cancels the donor mass. Summing the binomial identity

$$
\sum_{k=0}^{N}\frac{e^{\beta dk}}{k!(N-k)!}
=\frac{(1+e^{\beta d})^N}{N!}
$$

and using the cold placement (8) and source estimate (3) or (5), yields

$$
\boxed{
\sum_kM_k|u_k'(t)|\le\mathcal T_N,
\qquad
\mathcal T_N:=
\frac{2\mathcal H_\sigma}{\beta N!}
\left[\frac{S(1+e^{-\beta d})}{2D_h}\right]^N.
}
\tag{14}
$$

Let $M_*=\min_kM_k$. If

$$
\boxed{\mathcal T_N/M_*\le h/2,}
\tag{15}
$$

then the flow cannot leave the smaller box $|u_k|\le h/2$ before time one. Analytic local existence and compact continuation prove that it reaches $t=1$, where it cancels the degree-$N$ source and preserves all old moments exactly.

The resulting quantitative budgets are

$$
\boxed{
\max_k|u_k|\le\frac{\mathcal T_N}{M_*},\qquad
\sum_kM_k|u_k|\le\mathcal T_N,\qquad
\sum_kM_ku_k^2\le\frac{\mathcal T_N^2}{M_*}.
}
\tag{16}
$$

The velocity also satisfies

$$
\left(\sum_kM_k^2|u_k'|^2\right)^{1/2}
\le\sum_kM_k|u_k'|\le\mathcal T_N.
\tag{17}
$$

Thus the total transport and the displayed mass-weighted source control need no upper bound on donor counts or mass ratios. Actual lower mass is needed only to convert transport to a small maximal movement and physical quadratic movement. The latter is at most maximal movement times total transport.

For any $s>0$, the absolute change of the thermal Laplace transform under this finite operation is at most

$$
s e^{sh}e^{-s(B-w)}\mathcal T_N.
\tag{18}
$$

Integer multiplicities, spin, the gap, and the physical cone are preserved by the specified margins. All-temperature convergence and local finiteness persist because only finitely many labels move.

## Actual occupied reserve

The reserve is supplied by [boundary-capacity.md, Theorem 1](boundary-capacity.md). At fixed $a\ge4$ and common shifted gap $g>1/(4\pi)$, every sufficiently large width-twelve window in a fixed integer row, sufficiently far above its spin boundary, has actual canonical mass bounded below by

$$
\frac{c}{\sqrt{z^2-J^2}}
\exp\left[2\pi\sqrt a
\bigl(\sqrt{z+J}+\sqrt{z-J}\bigr)\right].
\tag{19}
$$

The bound survives unit-cell quantization. Previous movements bounded by $\eta\le1$ enlarge the needed half-width from six to $w=6+\eta$. Selecting those actual labels in the separated windows gives the groups above.

For fixed $J$, $B\asymp N\to\infty$, and fixed spacing $d$, this gives

$$
M_*\ge\frac{c}{B+dN}e^{4\pi\sqrt{aB}}.
\tag{20}
$$

The lower endpoints must satisfy the occupied-window margin and $B-w-h\ge\max(g,|J|)$. These conditions are not automatic for a source near the light cone. More general moving rows can use the actual masses from (19) directly in (15)--(16).

## Source width criterion

For $S=\theta N$, Stirling's formula turns (14) into

$$
\mathcal T_N\le
\frac{2\mathcal H_\sigma}{\beta\sqrt{2\pi N}}
\left[\frac{e\theta(1+e^{-\beta d})}{2D_h}\right]^N
\bigl(1+O(N^{-1})\bigr).
\tag{21}
$$

Hence the transport contracts exponentially relative to the actual source budget whenever

$$
\boxed{
\theta<\frac{2D_h}{e(1+e^{-\beta d})}.
}
\tag{22}
$$

The coefficient in (21) is independent of the absolute source energy. In particular, the CDF version controls the source through its actual endpoint and integrated cumulative budget, rather than through a possibly large total variation.

For example, with $w=7$, $h=1$, and $d=60$, one has $D_h=44$. At $\beta=\pi\sqrt3$, the threshold in (22) exceeds $32$. Thus half-width $S\le32N$ is permitted by this transport factor, provided the cold reserve is physically accessible and the actual source budget satisfies (15). Larger fixed spacing decreases the factor in (21), at the cost of requiring a longer colder reserve.

For $S=o(N)$,

$$
\log(\mathcal T_N/\mathcal H_\sigma)
\le-N\log(N/S)+O(N).
\tag{23}
$$

If $\log\mathcal H_\sigma=o(N)$, the maximal, total, and quadratic movement budgets therefore tend to zero under the actual occupied reserve. If $\mathcal H_\sigma$ instead grows exponentially with $N$, its explicit rate must be included in (21); condition (22) alone does not discard that growth.

## What remains to apply the estimate

The source representation is essential. An inherited discrepancy spread over distant patches cannot be declared compact near one center, and cancellation of global old jets does not by itself imply (1) separately on every row. A correlated sweep that matches the thermal polynomial moments on each patch and row can provide this input, but its actual patch half-width and cumulative budget must be inserted in (14).

Cold placement removes the hot-endpoint amplification that obstructs an otherwise identical forward donor construction. It may cover linear-width patches when enough colder physical reserve exists. It does not establish such access on boundary-near rows, nor an all-order inherited-source decomposition or a complete cascade.

The correction itself adds changes across the longer donor interval. Reusing the compact-source theorem at a later stage requires a new verified representation and new old-annihilation conditions; these do not follow automatically from the present endpoint. Repeating the literal cold-side construction at successive orders extends the component hull downward by order $dn$ at order $n$, consuming $\sum_{n\le N}dn=O(N^2)$ cold room and potentially increasing the source-width constant. Thus the one-step theorem changes the local degree/front requirement but does not remove the global quadratic room requirement without a separate relocalization or regrouping argument. The result is an exact source-dependent order-raising step with actual integer donors and an explicit nonlinear transport budget.
