# Uniform integer packet surgery on an actual canonical spectrum

The accepted canonical construction can prepare an integer spectrum whose tail repairs certain finite integer changes to its prefix by moving integer atoms. The correction solves the entire physical crossing space, including every angular equation. Its remaining multiplicities are integers; there is no fractional coefficient correction.

One concrete consequence is the following. Fix any accepted first gap \(g=\kappa a\), with \(0<\kappa\le .142351\). At every sufficiently large charge, an actual canonical integer spectrum \(Q_a\) can be chosen so that every signed integer packet \(P_a\) with

$$
\operatorname{supp}P_a\subset\{E\ge a/20,\ |J|\le E\},\qquad
\|P_a\|_{\rm TV}\le e^{a/5}
\tag{1}
$$

can be installed exactly, provided its negative part removes only available, unselected atoms of \(Q_a\). Only selected tail atoms above \(.15a\) move in addition to the prescribed change. For scalar packets the permitted count in (1) can instead be \(e^{2a/5}\). Spins remain integers and no vacuum term changes. In particular, positive packets need no condition on their relation to the old support.

This is an existence theorem for a specially prepared spectrum in the established construction range. It does not transfer arbitrary higher-gap input. Removing its entire band below \(.15a\) would require a much larger source than (1) allows, so no larger asymptotic gap is claimed.

The [entry](../ENTRY.md) was reread in full. The inputs are the uniform raw polynomial reserve in [quantitative lower bound](quantitative-lower.md), the literal packet lemma in [canonical source family](canonical-source-family.md), the complete observation and sampling theorem in [source frame](source-frame.md), and the local curvature estimate in [weighted cell collapse](weighted-cell-collapse.md). The new step is to pay for an exponentially amplified derivative frame from a proportional cutoff, then keep that amplification in the full nonlinear integer correction.

## A paid derivative frame

Let \(0<\theta<1\), \(\beta>\kappa\), and \(u,\rho>0\) be fixed. Use the complete physical Hilbert space

$$
\begin{aligned}
S_J(E)&=\sqrt{E+J}+\sqrt{E-J},\\
W_J(E)&=(1+E)^s e^{2\pi\theta\sqrt a S_J(E)},\qquad s>6,\\
\|F\|_{\mathcal H_a}^2
&=\sum_J\int_{|J|}^{\infty}W_J(E)|F'(E,J)|^2\,dE.
\end{aligned}
\tag{2}
$$

The space is the completion of all finite real physical crossing evaluations and jets, modulo their trace null space. A representative tends to zero at infinite energy in every row, so its value evaluations are well defined on this completion.

The accepted tail recursion has original design cells of energy length between \(1/2\) and \(1\). If their left endpoint is \(L\ge\kappa a\), equations (9)–(10) of quantitative lower bound give

$$
\mathfrak b_I\ge \operatorname{poly}(a+L)^{-1}
\exp\!\left[2\pi\sqrt a\inf_{E\in I}S_J(E)\right].
\tag{3}
$$

The constants and polynomial degrees are independent of \(a,L,J\). To retain the action rather than its weaker edge minimum, use \(w\ge\inf_I w\) in equation (9) before applying the polynomial variation inequality. The cell mass has the same lower exponential bound. This holds already at a proportional cutoff, without a fixed-charge eventual-density threshold.

Select all complete original cells with \(L\ge\beta a+1\). They cover every physical row above \(\beta a+3\); increasing this harmless constant also covers any convention for the first selected cell. Subdivide each into comparable microcells of length

$$
h_I\asymp e^{-u\sqrt{aL_I}}.
\tag{4}
$$

In each microcell choose the fixed number \(n\) of separated interior clusters required by the sampling theorem, and prescribe one node in each cluster. The upper-half placement gives an inset at least \(c_nh_I\) from every physical boundary, after decreasing \(c_n>0\). Put \(W_I=\int_IW_J(E)dE\). At each prescribed node plant

$$
m_{I,k}
=\left\lceil\frac{e^{2\rho a}W_I}{n c_n^2h_I^2}\right\rceil
\tag{5}
$$

unit copies. Give every copy at that node the same movement scale \(s_i\), chosen so that

$$
\sum_{i\text{ in cluster }(I,k)}s_i^2
=\frac{e^{2\rho a}W_I}{n},\qquad
s_i\le c_nh_I.
\tag{6}
$$

Every movement with parameter norm at most one will then stay physical and strictly above the protected prefix.

In one original cell at scale \(L\), the demanded integer count is at most a polynomial in \(a+L\) times

$$
\exp\!\left[2\rho a+2\pi\theta\sqrt a\sup_I S_J
+2u\sqrt{aL}\right]+\exp[u\sqrt{aL}].
\tag{7}
$$

There are \(O(h^{-1})\) microcells, and each cluster count is bounded by \(1+\operatorname{poly}(a+L)e^{2\rho a}\sup_I W/h\). The variation of \(S_J\) on a bounded energy interval is uniformly bounded, including at a spin edge, hence costs only \(e^{O(\sqrt a)}\). Since \(S_J(L)\ge\sqrt{2L}\), comparison with (3) pays for the packet uniformly in every \(L\ge\beta a+1\) whenever

$$
\boxed{\quad
0<\rho<\bigl[\pi\sqrt2(1-\theta)-u\bigr]\sqrt\beta.
\quad}
\tag{8}
$$

For large \(a\), its count is below half the raw reserve and below half the cell mass. Subtracting this literal integer packet leaves the accepted unit-weight polynomial design criterion. Completing that design preserves all matched moments, the cell mass, and the original tail error estimates. Thus the prescription produces an actual modular integer spectrum \(Q_a\), rather than a hypothetical node distribution.

Use the shaped observation cutoff \(B=\beta a+O(1)\), chosen so that its exterior lies in the selected-cell union. The continuous observation exponent is unchanged by this bounded displacement. Choose a fixed \(n\) satisfying

$$
(2nu-4\pi\theta)\sqrt\beta>k(\beta,\theta),\qquad
k(\beta,\theta)
=4\pi\sqrt\beta\bigl(\sqrt{4\beta+\theta^2}-\theta\bigr).
\tag{9}
$$

The sampling theorem first gives its ordinary weights of total \(W_I\) per cell. Multiplying those weights by \(e^{2\rho a}\), as in (6), yields

$$
\|F\|_{\mathcal H_a}^2
\le e^{[k(\beta,\theta)-2\rho+o(1)]a}
\sum_i s_i^2|F'(x_i,J_i)|^2.
\tag{10}
$$

The sampling map is also bounded above at each charge; its bound need not remain small after amplification. Consequently

$$
A_a v(F)=\sum_i s_iv_iF'(x_i,J_i)
\tag{11}
$$

maps \(\ell^2\) onto \(\mathcal H_a^*\), with a right inverse \(R_a\) satisfying

$$
\|R_a\|\le e^{(\delta+o(1))a},\qquad
\delta=\tfrac12 k(\beta,\theta)-\rho.
\tag{12}
$$

This is an all-level bound on the literal selected support. The integer copies in (5), rather than a fractional rescaling of existing multiplicities, pay for the amplification.

## Complete nonlinear correction

Let \(P_a\) be any finite signed integer packet. Its negative part must be a subpacket of the unselected atoms of \(Q_a\); positive additions can be arbitrary physical primaries. Assume

$$
\|P_a\|_{\mathcal H_a^*}\le e^{(-\sigma+o(1))a}.
\tag{13}
$$

Move each selected unit atom from \(x_i\) to \(x_i+s_iv_i\). Its exact additional source is

$$
A_av+N_a(v),\qquad
N_a(v)(F)=\sum_i
\bigl[F(x_i+s_iv_i,J_i)-F(x_i,J_i)-s_iv_iF'(x_i,J_i)\bigr].
\tag{14}
$$

For any fixed \(\alpha<1\) sufficiently close to one, the local curvature theorem gives

$$
L_{2,a}\le e^{[-\alpha c+o(1)]a},\qquad
c=\pi\theta\sqrt{2\beta},
\tag{15}
$$

on every allowed selected-node motion. This uses a sufficiently large but fixed interpolation order. The movement scales also satisfy

$$
s_*^2:=\sup_i s_i^2\le e^{[-2u\sqrt\beta+o(1)]a}.
\tag{16}
$$

Taylor's formula and \(\sum_i s_i^2v_i^2\le s_*^2\|v\|_2^2\) imply

$$
\begin{aligned}
\|N_a(v)\|_{\mathcal H_a^*}
&\le\tfrac12L_{2,a}s_*^2\|v\|_2^2,\\
\|N_a(v)-N_a(w)\|_{\mathcal H_a^*}
&\le L_{2,a}s_*^2r_a\|v-w\|_2
\quad(\|v\|_2,\|w\|_2\le r_a).
\end{aligned}
\tag{17}
$$

The fixed-point equation is

$$
v=-R_aP_a-R_aN_a(v).
\tag{18}
$$

Take \(r_a=2\|R_a\|\|P_a\|_{\mathcal H_a^*}\). The radius tends to zero and the map is a contraction of that ball for all sufficiently large \(a\) if

$$
\boxed{\qquad
\sigma>\delta,
\qquad
\sigma>2\delta-2u\sqrt\beta-\pi\theta\sqrt{2\beta}.
\qquad}
\tag{19}
$$

Indeed, the first inequality makes \(r_a<1\), and the second allows \(\alpha<1\) in (15) close enough that \(\|R_a\|L_{2,a}s_*^2r_a\to0\). The quadratic estimate then keeps (18) inside its ball. The zero-source case takes \(v=0\).

The resulting spectral measure is

$$
\widetilde Q_a
=Q_a+P_a+
\sum_i\bigl[\delta_{(x_i+s_iv_i,J_i)}-\delta_{(x_i,J_i)}\bigr].
\tag{20}
$$

Every displayed selected atom is a unit copy. All coefficients in \(\widetilde Q_a\) are therefore positive integers after merging coincident atoms and omitting levels whose count becomes zero. Negative packet entries remove only their available unselected copies. All spins are unchanged, and the scale condition retains the physical cone and protects the untouched prefix.

The movements are uniformly smaller than one. Thus the old thermally convergent integer spectrum dominates the moved thermal sums up to a fixed factor at each temperature. Local finiteness survives for the same reason. The series in (14) also converges in the stated dual norm by (17), while its linear part converges by boundedness of the sampling map. Equation (18) cancels every physical crossing evaluation at once. The unchanged complete vacuum, thermal convergence, and integer spins therefore give exact \(S,T\) invariance. No finite-level limit or fractional tail is used.

## Packet count criterion

For every physical point, the fundamental theorem of calculus and weighted Cauchy–Schwarz give

$$
|F(x,J)|\le e_0(x,J)\|F\|_{\mathcal H_a},\qquad
e_0(x,J)^2=\int_x^\infty W_J(E)^{-1}\,dE.
\tag{21}
$$

Monotonicity of \(S_J\) implies

$$
e_0(x,J)
\le\frac{(1+x)^{(1-s)/2}}{\sqrt{s-1}}
e^{-\pi\theta\sqrt a S_J(x)}.
\tag{22}
$$

If \(P_a\) has total variation at most \(e^{\lambda a}\), is supported at \(E\ge\xi a\), and has arbitrary physical integer spins, then (13) holds with

$$
\sigma=\pi\theta\sqrt{2\xi}-\lambda.
\tag{23}
$$

For scalar packets one instead has \(\sigma=2\pi\theta\sqrt\xi-\lambda\). These estimates permit charge-dependent positions, exact cancellations, and exponentially many copies. They are sufficient bounds; actual source cancellation can make the norm smaller.

For the concrete choices

$$
\beta=.15,\quad\theta=.5,\quad u=.05,\quad\rho=.8,
\tag{24}
$$

the strict payment bound in (8) is greater than \(.8409\), while

$$
k=2.0536246\ldots,\qquad
\delta=.2268123\ldots,\qquad
c=.8603605\ldots.
\tag{25}
$$

The second threshold in (19) is negative, so the first is decisive here. At \(\xi=1/20\), arbitrary spins with \(\lambda=1/5\) give \(\sigma=.2967294\ldots\), and scalar packets with \(\lambda=2/5\) give \(\sigma=.3024814\ldots\). Both have strict margins. This proves (1) and its scalar version. The decimal evaluations merely display margins in elementary expressions; the choices have ample rational slack and do not rely on a numerical optimization or a refined gap constant.

For example, when \(\kappa\ge1/20\), a protected scalar unit at the old first level can be deleted, moved to any specified energy at least \(a/20\), or supplemented by a finite prescribed collection, while every other original atom below the movement cutoff is retained. The theorem does not promise that this modification creates a macroscopic empty interval: the original canonical construction has many other atoms immediately above its first level.

## Limit of the mechanism

The prepared frame solves small full sources with actual integer energy motions. It does not supply smallness for the whole proposed evacuation to \(.15a\). The original count in a fixed-width scalar cell near that endpoint already has rate \(4\pi\sqrt{.15}\), far above the count budgets in (1). Keeping row counts during an upward evacuation leaves a one-sign thermal defect; it cannot be treated as a small finite-packet change merely because the number of affected distinct levels is finite at fixed charge.

Source-specific inverse control or an additional signed redistribution could be stronger than (19). Neither is proved here. The sharp gap bracket remains unchanged. Validation consisted of the displayed reserve, frame, contraction, and thermal estimates and a direct evaluation of the strict example margins; no independent proof audit or old-constant scan was commissioned.
