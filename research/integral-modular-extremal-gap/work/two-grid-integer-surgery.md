# Integer surgery using separate value and derivative grids

A specially prepared canonical integer spectrum admits exact integer surgery for every finite signed integer packet of total variation at most \(e^{1.3a}\), with positive additions anywhere in the physical cone. No lower energy proportional to charge is required for the additions, and the permitted scalar threshold is included. Negative entries must remove available unselected copies; in particular, any available packet below \(0.15a\) may be removed within that count budget. The complete vacuum remains a single canonical vacuum, and every final primary multiplicity is an integer.

The mechanism uses two separately labeled integer reserves. A value grid first cancels the entire packet source by small relative coefficient changes. Rounding those changed coefficients incurs one error per distinct grid location, rather than per unit copy. A disjoint derivative grid then corrects that much smaller, infinite rounding source by exact energy movements of integer atoms. Both grids are paid for simultaneously inside the accepted canonical moment construction.

The [entry](../ENTRY.md) was reread in full at the start of this resumed batch. The inputs are the literal packet lemma and uniform raw cell reserve used in [quantitative value reserve](quantitative-value-reserve.md), and the actual frame and nonlinear correction proved in [uniform integer packet surgery](uniform-integer-packet-surgery.md). The Hahn–Banach coefficient correction is the exact criterion in [gap-loss integer reserve](gap-loss-integer-reserve.md). The argument below checks the extra infinite rounding source and preserves the full physical crossing system. No helper or independent audit was used for this batch.

## Statement and prepared input

Fix \(0<\kappa\le0.142351\). For every sufficiently large charge \(a\), there is a canonical positive integer modular spectrum \(Q_a\) with first shifted energy \(g=\kappa a\), and a decomposition into labeled unit copies

$$
Q_a=U_a+V_a+D_a.
\tag{1}
$$

The value reserve \(V_a\) and derivative reserve \(D_a\) lie strictly above \(B=0.15a\). They have disjoint labels; their energy locations may also be chosen distinct. For every finite signed integer packet \(P_a\) satisfying

$$
\|P_a\|_{\rm TV}\le e^{1.3a},\qquad
(P_a)_-\le U_a,\qquad
\operatorname{supp}(P_a)_+\subset
\{(E,J):E\ge|J|,\ J\in\mathbb Z\},
\tag{2}
$$

there is a positive integer modular spectrum \(\widetilde Q_a\) with the same complete unit vacuum. Its change from \(Q_a\) consists of the prescribed packet, integer coefficient changes at the old value-grid locations, and small energy movements of the selected derivative-grid unit copies. Every other original copy is unchanged. All selected movements stay above \(B\).

The condition \((P_a)_-\le U_a\) can be interpreted at the level of labels if supports coincide. In particular \(Q_a|_{E<B}\le U_a\), so any available negative packet in that prefix is allowed. Positive additions may coincide with any old node and are kept as separate unselected copies. The spectrum \(Q_a\) is prepared independently of \(P_a\); the large-charge threshold is uniform over packets satisfying (2).

## Simultaneous payment

Use the physical norm

$$
\|F\|_{\mathcal H_a}^2
=\sum_J\int_{|J|}^\infty
(1+E)^s e^{2\pi\theta\sqrt a S_J(E)}|F'(E,J)|^2dE,
\quad
S_J(E)=\sqrt{E+J}+\sqrt{E-J},
\quad \theta=\tfrac12, s>6.
\tag{3}
$$

The full real span of physical evaluations and finite jets is used before completion. In every accepted original cell above \(B+1\), prescribe the value packet with parameters

$$
u_V=0.1,\quad r_V=2.4,\quad N_V=100,\qquad
h_{V,I}\asymp e^{-u_V\sqrt{aL_I}},\qquad
m_{V,I}=\left\lceil e^{r_Va}A_{N_V}
\frac{\sqrt{W_{V,I}}}{h_{V,I}}\right\rceil,
\tag{4}
$$

where each of its \(N_V+1\) interior value nodes has multiplicity \(m_{V,I}\). Here \(A_N=4(N+1)^3\) and \(W_{V,I}\) is the integral of the weight in (3) over the microcell.

Independently prescribe the derivative packet with

$$
u_D=0.05,\quad\rho_D=0.8,\qquad
h_{D,I}\asymp e^{-u_D\sqrt{aL_I}},\qquad
m_{D,I,k}=\left\lceil
\frac{e^{2\rho_Da}W_{D,I}}{n c_n^2h_{D,I}^2}
\right\rceil.
\tag{5}
$$

Use a fixed sufficiently large number of separated derivative clusters, for example \(n=200\), and give their unit copies movement scales satisfying
\(\sum_{i\text{ in cluster}}s_i^2=e^{2\rho_Da}W_{D,I}/n\) and \(s_i\le c_nh_{D,I}\). These are the actual integer multiplicities and scales of the derivative construction. Its cluster locations can avoid the finitely many value nodes in each original cell, while retaining their separation and inset. Alternatively the construction may retain disjoint labels at coincident locations; the proofs use only the designated copies.

Both count estimates have strict slack against the same raw cell reserve
\(\operatorname{poly}(a+L)^{-1}e^{2\pi\sqrt a\inf_I S_J}\).
For the value packet the permitted exponent is
\([\pi\sqrt2(2-\theta)-3u_V/2]\sqrt{0.15}>2.52>r_V\).
For the derivative packet it is
\([\pi\sqrt2(1-\theta)-u_D]\sqrt{0.15}>0.84>\rho_D\).
Therefore, at all sufficiently large charges, each packet costs less than one quarter of the raw reserve and of the cell mass, uniformly in every later cell. Their sum satisfies the exact packet lemma. Completing the residual positive integer design preserves the original cell mass and all its matched moments. The accepted repair recursion and thermal estimates consequently construct an actual \(Q_a\) with (1), not a hypothetical support distribution.

The two resulting all-level estimates are

$$
\begin{aligned}
\|F\|_{\mathcal H_a}
&\le e^{(-\eta+o(1))a}V_a(|F|),
&&\eta=r_V-\tfrac12k(0.15,0.5)>1.37,\\
A_av(F)&=\sum_{i\in D_a}s_iv_iF'(x_i,J_i),
&&\|R_a\|\le e^{(\delta+o(1))a},\qquad A_aR_a=I,\\
\delta&=\tfrac12k(0.15,0.5)-\rho_D<0.227,
&&k(\beta,\theta)=4\pi\sqrt\beta
\bigl(\sqrt{4\beta+\theta^2}-\theta\bigr).
\end{aligned}
\tag{6}
$$

The first estimate uses only the literal value packet \(V_a\). Its proof sums precisely the nodes in (4); replacing that sum by the entire old tail is optional. The second estimate has a bounded analysis map at each charge and a right inverse \(R_a:\mathcal H_a^*\to\ell^2\). The fixed interpolation orders and the complete shaped exterior observation make both bounds uniform in the physical test order. All nonraw terms and the direct anchor are retained in those input estimates.

## Exact real coefficient repair

For every physical point \((x,J)\), rowwise weighted Cauchy–Schwarz gives

$$
|F(x,J)|\le e_0(x,J)\|F\|_{\mathcal H_a},\qquad
e_0(x,J)^2=\int_x^\infty W_J(E)^{-1}dE
\le\frac1{4\pi^2\theta^2a}.
\tag{7}
$$

The last bound follows from \(S_J(E)\ge\sqrt{2E}\) and is independent of the packet's energy, including the scalar threshold: \(F(0,0)=-\int_0^\infty F'(E,0)dE\), and the same weighted integral is finite. Trace-null functions consequently vanish at that threshold as well. Equations (2), (6), and (7) imply

$$
\Lambda_{V_a}(P_a)
\le\frac1{2\pi\theta\sqrt a}
e^{(1.3-\eta+o(1))a}\longrightarrow0.
\tag{8}
$$

Hahn–Banach supplies a real function \(u_a\) on the value grid, with

$$
\|u_a\|_\infty\le\Lambda_{V_a}(P_a),\qquad
V_a(u_aF)=-P_a(F)\quad(F\text{ physical}).
\tag{9}
$$

For large charge assume \(\|u_a\|_\infty\le1/4\). Then
\(Q_a^{\rm real}=U_a+P_a+(1+u_a)V_a+D_a\)
is positive and exactly modular. Its complete vacuum is unchanged because (9) cancels the full inserted crossing source. The old part is bounded by a fixed multiple of \(Q_a\), and the packet is finite; hence all thermal sums converge. Its support is locally finite. The donor correction acts only on \(V_a\), leaving every derivative-grid copy and scale unchanged.

## Rounding only distinct value locations

At a value node \(z\) of integer multiplicity \(m_z\), let \(n_z\) be a nearest integer to \((1+u_a(z))m_z\). Then

$$
n_z\ge1,\qquad
|n_z-(1+u_a(z))m_z|\le\tfrac12,
\qquad n_z\le2m_z.
\tag{10}
$$

The first inequality uses \(m_z\ge1\) and \(\|u_a\|_\infty\le1/4\). If separate value labels happen to coincide, one may merge them before rounding; doing so only decreases the number of rounding errors. Define

$$
V_a^{\rm int}=\sum_z n_z\delta_z,\qquad
\widehat Q_a=U_a+P_a+V_a^{\rm int}+D_a,
\qquad
\mathcal E_a=V_a^{\rm int}-(1+u_a)V_a.
\tag{11}
$$

The preliminary spectrum \(\widehat Q_a\) is already positive and integral. Its full physical crossing defect is exactly \(\mathcal E_a\). This signed rounding source has infinite support in general, with at most one coefficient of magnitude \(1/2\) per distinct value node.

In each original bounded cell at energy \(L\), the number of those nodes is at most \(C_{N_V}e^{u_V\sqrt{a(L+1)}}\); the factor \(e^{r_Va}\) in (4) amplifies multiplicities and does not increase this number. Since original cell lengths are at least \(1/2\), counting all physical spin rows gives at most \(C_{N_V}(q+2)e^{u_V\sqrt{a(q+2)}}\) distinct value nodes in a unit energy shell \([q,q+1)\). At \(q\ge B-O(1)\), the difference between \(u_V\sqrt{a(q+2)}\) and \(u_V\sqrt{aq}\) is bounded uniformly. Thus this is a uniform count bound through the entire infinite tail.

For the dual estimate use the sharper point bound

$$
e_0(x,J)
\le\frac{(1+x)^{(1-s)/2}}{\sqrt{s-1}}
e^{-\pi\theta\sqrt a S_J(x)}
\le\frac{(1+x)^{(1-s)/2}}{\sqrt{s-1}}
e^{-\pi\theta\sqrt{2ax}}.
\tag{12}
$$

Since \(u_V<\pi\theta\sqrt2\), summing (12) over the actual grid, including every row and every energy, gives an absolutely convergent series in \(\mathcal H_a^*\) and

$$
\boxed{
\|\mathcal E_a\|_{\mathcal H_a^*}
\le\tfrac12\sum_z e_0(z)
\le e^{(-b+o(1))a},\qquad
b=(\pi\theta\sqrt2-u_V)\sqrt{0.15}>0.821.
}
\tag{13}
$$

For example, bound the sum by a fixed polynomial times
\(\int_{B-O(1)}^\infty(1+E)^q
e^{-(\pi\theta\sqrt2-u_V)\sqrt{aE}}dE\), for some fixed \(q\). The substitution \(t=\sqrt E\) gives the exponent in (13). This also shows directly that the rounding measure has finite variation against every positive-temperature exponential, since its distinct-node count grows only like \(e^{O_a(\sqrt E)}\). Alternatively its coefficients are bounded by the original value-grid multiplicities and hence by the old thermally summable measure.

Thus \(\mathcal E_a\) is both a genuine signed spectral measure with convergent physical transforms and an absolutely convergent physical Hilbert dual source. No finite truncation is substituted for it.

## Integer energy correction

Move only the selected unit copies in \(D_a\), from \((x_i,J_i)\) to \((x_i+s_iv_i,J_i)\). Let \(N_a(v)\) be their exact source after subtracting \(A_av\). The nonlinear estimate of uniform integer packet surgery applies unchanged, because its proof depends on the source only through its Hilbert dual norm. The source need not be finite or have integer coefficients; it is the preliminary spectrum \(\widehat Q_a\) that must be integral before these unit-copy movements.

For a fixed \(\alpha<1\) sufficiently close to one, that estimate is

$$
\begin{aligned}
\|N_a(v)\|_{\mathcal H_a^*}
&\le\tfrac12L_{2,a}s_*^2\|v\|_2^2,\\
\|N_a(v)-N_a(w)\|_{\mathcal H_a^*}
&\le L_{2,a}s_*^2r\|v-w\|_2
\quad(\|v\|_2,\|w\|_2\le r),\\
L_{2,a}&\le e^{[-\alpha c+o(1)]a},\quad
c=\pi\theta\sqrt{2(0.15)},\quad
s_*^2\le e^{[-2u_D\sqrt{0.15}+o(1)]a}.
\end{aligned}
\tag{14}
$$

Set \(r_a=2\|R_a\|\|\mathcal E_a\|_{\mathcal H_a^*}\). The exact equation is

$$
v=-R_a\mathcal E_a-R_aN_a(v).
\tag{15}
$$

It is a contraction of the closed radius-\(r_a\) ball when
\(b>\delta\) and
\(b>2\delta-2u_D\sqrt{0.15}-\pi\theta\sqrt{2(0.15)}\).
These inequalities have strict margins: \(b>0.821\), \(\delta<0.227\), and the second threshold is negative. In particular \(r_a\to0\), so all selected movements satisfy their safe radius and stay strictly above \(B\). The zero-source case uses \(v=0\). The fixed point solves the entire rounding source in (13) at once.

The final measure is

$$
\widetilde Q_a
=\widehat Q_a+
\sum_{i\in D_a}
\bigl[\delta_{(x_i+s_iv_i,J_i)}-\delta_{(x_i,J_i)}\bigr].
\tag{16}
$$

Every moved atom is a designated unit copy still present in \(\widehat Q_a\). Thus (16) is a positive integer measure after merging coincident locations and omitting empty levels. No negative coefficient is created by the movement, and no prescribed new atom is selected for movement. The physical cone is preserved by the scale choices, and every spin remains integer.

The preliminary measure is bounded by \(2Q_a+(P_a)_+\) for thermal purposes. Its selected movements are uniformly smaller than one. Each positive-temperature transform of the moved part is therefore bounded by a fixed factor times the corresponding old transform. Local finiteness follows because a bounded energy interval can receive atoms only from a bounded enlargement of that interval, which contains finitely many original unit copies at fixed charge. The packet is finite, so it causes no additional accumulation.

The linear movement source converges by the bounded analysis operator, and its nonlinear remainder converges by (14). Those dual sums equal the actual thermal crossing sums by absolute thermal convergence. Equation (15) therefore cancels every physical evaluation, including all angular observations, without a finite-level passage. The complete canonical vacuum is untouched; (S) invariance follows from these full crossing identities and (T) invariance from integer spin. This proves the statement.

## Scope

The two-grid step removes the fractional-tail limitation of the value-norm construction. It also allows positive additions at arbitrarily small positive energy or at the permitted scalar threshold, because the first repair uses the uniform point bound (7) and the final rounding correction is confined to the high tail. A threshold insertion gives shifted gap zero, corresponding to physical primary dimension \(\Delta=a\); it is a literal primary and does not change the vacuum at shifted energy \(-a\). The actual new shifted gap is the minimum of the surviving old prefix and the prescribed additions; no larger asymptotic gap is asserted.

The old band below \(0.15a\) has scalar cell counts of order \(e^{4\pi\sqrt{0.15}\,a+o(a)}\), much larger than the packet budget here. Its one-sign upward evacuation defect is quantified in quantitative value reserve. The theorem therefore does not evacuate that entire band, does not provide an arbitrary-input real-to-integer transfer, and leaves the sharp gap bracket unchanged.

Validation consisted of the strict reserve, interpolation, rounding-summability, and contraction margins and document checks. This is a new analytic deduction awaiting any separately commissioned review.
