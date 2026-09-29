# Continuum tail reduction for the frozen prefix

The shared thermal cap cannot obstruct the proposed fourth stage independently of its crossing equations: every positive tail above energy $28$ satisfying the retained $2i$ equation already obeys a strictly stronger cap. Eliminating this anchor gives a compact moment relaxation of the remaining $150$ observations. Its continuum support function has an explicit finite interval approximation, including every real energy and integer spin. This supplies a rigorous route from a candidate finite LP dual to a continuum certificate, but no excluding dual is established here.

The exact source is the frozen integer prefix [I28](../prefix-sequence/stage03-prefix.csv) at $a=30$, together with the [151-point manifest](../prefix-sequence/stage04-sample.json). The new point is $z_*=5/64+i$. The previous positive real tail solves all $150$ old observations but has normalized residual about $-2.37879236156\times10^{-12}$ at $z_*$. The failed square support and failed candidate dual in [the earlier experiment](../prefix-sequence/README.md) are not continuum infeasibility certificates.

The immutable input SHA-256 values are:

* `../prefix-sequence/stage03-prefix.csv`: `735a45eb3b63632dfc694d64877c066027825b846e1079705df1a786d1a58fec`.
* `../prefix-sequence/stage04-sample.json`: `93fad5488ee45e72cfe2e48cdd9d66dc833ba6830720b75ed692507c84104e77`.
* `../prefix-sequence/stage04-dual.csv`: `5e4793a65f6b0468d3bdaa2af40a9e2b7d9ef985930d328c455c1f798fd3aad0`.

## Anchor and cap

Write $I$ for the fixed prefix and $P_I(t)=\sum_I d e^{-2\pi tE}$. All parity multiplicities below are total pair weights; the scalar is counted once. Define

\[
\begin{aligned}
V(x+iy)&=\sqrt y\,e^{60\pi y}|1-e^{2\pi i(x+iy)}|^2,\\
D&=\sqrt2\,[V(2i)-V(i/2)],\\
q(E)&=e^{-\pi E}(1-2e^{-3\pi E}),\\
d_H&=1-2e^{-3\pi H},\\
A&=D-P_I(1/2)+2P_I(2).
\end{aligned}
\tag{1}
\]

The thermal crossing kernel at $2i$ is $-q(E)/\sqrt2$. Therefore a positive tail $\nu$ satisfies that exact equation if and only if

\[
\int q(E)\,d\nu=A.
\tag{2}
\]

Here $A>0$. Since $E>H=28$, equation (2) implies

\[
A\le P_\nu(1/2)\le \frac{A}{d_{28}}.
\tag{3}
\]

The shared canonical cap is $M=D/d_6$. Put $Q_I=P_I(1/2)-2P_I(2)$. Every frozen energy is at least $6$, so $Q_I\ge d_6P_I(1/2)$. Hence

\[
\begin{aligned}
M-P_I(1/2)-\frac{A}{d_{28}}
&=\frac{Q_I}{d_6}-P_I(1/2)
+A\left(\frac1{d_6}-\frac1{d_{28}}\right)>0.
\end{aligned}
\tag{4}
\]

This strict margin is uniform over every positive tail solving the anchor, regardless of its other observations, support size, or spin distribution. It explains why the old candidates' cap slacks agree to many displayed digits. The cap is a consequence of the anchor and support, not an extra constraint that could distinguish two such tails.

An independent 1,024-bit Arb evaluation of the exact integer prefix gives

\[
\begin{aligned}
A&\approx1.06215874135097942211299725846807290899\times10^{164},\\
P_I(1/2)&\approx2.56635207685184138382345250606178\times10^{118},\\
P_I(2)&\approx2.4408026935375734890\times10^{18},\\
M-P_I(1/2)-A/d_{28}&>5.86739132121\times10^{139},\\
\frac{M-P_I(1/2)-A/d_{28}}{M}&>5.5240\times10^{-25},\\
A(d_{28}^{-1}-1)&<5.244\times10^{49}.
\end{aligned}
\tag{5}
\]

The first three displayed numbers are rounded approximations; the last three are conservative inequalities. In particular, every anchor-compatible tail has its thermal mass in an interval of width less than $5.244\times10^{49}$, while the shared cap leaves more than $5.8673\times10^{139}$ unused. Between two such tails, the net thermal change is bounded by that interval width. Their thermal total variation can be much larger.

## Probability moment

For a sample $z_i=x_i+iy_i$, write $Sz_i=x'_i+iy'_i$, $m_i=\min(y_i,y'_i)$, and

\[
\begin{aligned}
k_i(E,J)&=\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ)
-\sqrt{y'_i}e^{-2\pi y'_iE}\cos(2\pi x'_iJ),\\
\lambda_i&=e^{-60\pi/m_i},\\
\beta_i&=-\lambda_i\left[V(z_i)-V(Sz_i)+\int k_i\,dI\right].
\end{aligned}
\tag{6}
\]

Remove the unique $2i$ row. All remaining $150$ rows have both heights in $[7/8,8/7]$. Introduce

\[
dp=\frac{q(E)}A\,d\nu,
\qquad
g_i(E,J)=\frac{A\lambda_i k_i(E,J)}{q(E)}.
\tag{7}
\]

Equations (2) and (6) become precisely

\[
p\ge0,\qquad p(X)=1,\qquad \int g\,dp=\beta,
\quad X=\{E>28,\ J\in\mathbb Z_{\ge0},\ J\le E\}.
\tag{8}
\]

The positive diagonal scaling in (7) retains the saved row normalization. It can be replaced by any fixed invertible row preconditioner for numerical work, provided the rigorous bounds are transformed with it.

There is no parity restriction on the validity of an exclusion. For an arbitrary positive tail with integer signed spins, taking real parts of all crossing equations gives the cosine equations. Equivalently, average that tail with its spin reflection. The fixed prefix and vacuum are symmetric; all sampled complex equations, the anchor, and purity are retained. Conversely, a positive solution of (8), split equally between opposite nonzero spins, solves all $151$ full complex sampled equations. This equivalence concerns real tail weights, not integer tail multiplicities.

Any finite convex representation $\beta=\sum p_jg(E_j,J_j)$ on strict finite nodes gives an actual finite tail with total pair weights $A p_j/q(E_j)$. Conversely, a probability barycenter of these bounded features belongs to their finite convex hull. One proof starts with its closed convex hull: if the barycenter is on a supporting face, the probability is concentrated on that face; repeat in the lower-dimensional affine span until the barycenter is in the relative interior, which lies in the ordinary convex hull. Carathéodory reduction then uses at most $151$ tail parity points. Thus arbitrary positive-measure feasibility here is equivalent to a finite positive real tail, although finding its real energies remains a separate problem.

## Closed outer relaxation

The features $g_i$ tend uniformly to zero as $E\to\infty$, including over all allowed integer spins. Extend the energy domain to $E\ge28$, and adjoin one point at infinity with feature zero. Its image is compact. Define

\[
K=\operatorname{conv}\left(\{0\}\cup
\{g(E,J):E\ge28,\ J\in\mathbb Z_{\ge0},\ J\le E\}\right).
\tag{9}
\]

Every actual tail gives $\beta\in K$. Moreover $K$ is the closure of the convex hull of the strict finite-node image. This closure deliberately allows an atom at energy $28$ and probability mass escaping to infinity. A feasible point of this outer set need not give a strict tail. A strict separation from $K$ does exclude every actual tail.

For any cutoff $L\ge28$, set $S_i=A\lambda_i$ and $\alpha_i=2\pi(y_i-1/2)$, $\alpha'_i=2\pi(y'_i-1/2)$. Uniformly in spin and $E\ge L$,

\[
|g_i(E,J)|\le
U_i(L):=\frac{S_i}{d_L}
\left[\sqrt{y_i}e^{-\alpha_iL}+\sqrt{y'_i}e^{-\alpha'_iL}\right].
\tag{10}
\]

For the saved manifest, direct Arb evaluation gives $\max_iU_i(128)<2.883\times10^{-61}$. A simple analytic envelope also suffices: $A<1.063\times10^{164}$, $m_i\in[7/8,1]$, and both heights are at most $8/7$. For $L\ge40$, the function $60/m+2(m-1/2)L$ increases on that interval. Therefore

\[
U_i(128)\le
\frac{2\sqrt{8/7}\,(1.063\times10^{164})
e^{-(480/7+96)\pi}}{1-2e^{-384\pi}}
<6.60\times10^{-61}.
\tag{11}
\]

Thus the rational box with every coordinate between $-6.60\times10^{-61}$ and $6.60\times10^{-61}$ covers the complete tail above $128$, including all spins greater than $128$. No unsupported spin truncation is needed.

On $E\ge h\ge28$, a coordinatewise derivative bound is

\[
|\partial_Eg_i|\le D_i(h):=
\frac{S_i[\alpha_i\sqrt{y_i}e^{-\alpha_i h}+\alpha'_i\sqrt{y'_i}e^{-\alpha'_i h}]}{d_h}
+\frac{6\pi e^{-3\pi h}S_i[\sqrt{y_i}e^{-\alpha_i h}+\sqrt{y'_i}e^{-\alpha'_i h}]}{d_h^2}.
\tag{12}
\]

For each integer $0\le J\le\lfloor L\rfloor$, partition $[\max(28,J),L]$ into rational cells. Evaluate $g$ at a cell midpoint with directed interval arithmetic, then enlarge coordinate $i$ by half the cell width times $D_i$ at its left endpoint. Round the resulting endpoints outwards to rationals. This produces a rational box $B_c=[l_c,u_c]$ containing every allowed generator on that cell. Include a separate exterior box using (10) or (11). Then

\[
K\subseteq P_{L,\mathcal M}:=\operatorname{conv}\bigcup_c B_c.
\tag{13}
\]

This finite outer polytope has an explicit rational extended formulation without expanding $2^{150}$ vertices per box:

\[
\theta_c\ge0,\quad \sum_c\theta_c=1,\quad
l_{c,i}\theta_c\le w_{c,i}\le u_{c,i}\theta_c,
\quad z_i=\sum_cw_{c,i}.
\tag{14}
\]

For a fully rational feasibility test, allow $z$ to lie in a rational interval enclosure of the exact target $\beta$. Rigorous infeasibility of this larger LP excludes the exact target. A floating solver status is only a discovery result.

More economically, a candidate rational row vector $\ell$ is a continuum certificate if directed arithmetic proves

\[
\ell\cdot\beta>
\max_c\sum_i\max(\ell_i l_{c,i},\ell_i u_{c,i}).
\tag{15}
\]

Only cells relevant to a proposed $\ell$ need refinement. Increasing $L$, shrinking cell widths, and reducing interval errors makes these outer polytopes approach $K$: the exterior box shrinks to zero, and the uniform derivative bound at $28$ controls all bounded-energy cells. Intersecting successive outer polytopes makes the sequence nested. Every point outside $K$ is eventually excluded by a finite computation. This statement does not cover strict-tail infeasibility at a point of $K$; boundary energy or infinity mass can prevent an actual realization without a positive separation margin.

## Conditional capacity

The known third-stage tail supplies an exact feasible point for the $149$ nonanchor old moments. Let $v_0$ be its new-feature value and let $\delta=\beta_*-v_0>0$. The saved residual gives $\delta\approx2.37879236156\times10^{-12}$. The closed continuum capacity is

\[
\Theta=\frac{\sup\{z_*:z\in K,\ z_{\rm old}=\beta_{\rm old}\}-v_0}{\delta}.
\tag{16}
\]

The finite outer LP (14), with interval-enclosed old moments, gives rigorous upper bounds on this capacity. A useful dual form chooses $\alpha$ on the old rows and certifies

\[
\beta_*-\alpha\cdot\beta_{\rm old}
>h_K((-\alpha,1)),
\tag{17}
\]

using the box support bound in (15). This would exclude the required continuation. A finite actual support gives lower bounds instead. If an actual positive tail preserving the old moments has capacity $\theta>1$, its convex mixture with the old tail with coefficient $1/\theta$ fits the new row exactly and retains the fraction $1-1/\theta$ of every old positive atom. The shared cap follows from (4). A finite-pool capacity below one is not an upper bound on (16).

For this particular old source, the stronger implication $\Theta>1\Rightarrow$ actual strict finite continuation also holds. The [third-stage reserve](../prefix-sequence/stage03-reserve.csv) has $150$ distinct strict tail nodes, an invertible old crossing matrix, and strictly positive coefficients inside the exact old tail. Consequently the matrix $\Gamma$ with columns $(1,g_{\rm old})$ on those nodes is invertible: it is obtained from that crossing matrix by nonzero diagonal scaling and replacing its anchor row by the mass row.

To prove the implication, choose a closed-fiber point whose new coordinate exceeds the target. Represent it by a finite convex combination in (9), and approximate any boundary or infinity nodes by strict finite nodes. Let $e_n\to0$ be the error in its old moments. Mix the approximant with the old probability $p_0$ using weight $t_n\to0$ such that $\|e_n\|/t_n\to0$. Then correct the reserve probabilities by

\[
\Gamma^{-1}\begin{pmatrix}0\\-(1-t_n)e_n\end{pmatrix}.
\tag{18}
\]

The correction is $O(\|e_n\|)=o(t_n)$, while the mixture retains $t_n$ times every strictly positive old reserve coefficient. Positivity, mass one, and exact old moments therefore hold for all sufficiently large $n$. The new-coordinate change tends to zero, so the strict overshoot survives. Mixing this actual tail with the old tail then fits the target exactly.

Thus $\Theta<1$ excludes continuation and $\Theta>1$ guarantees a strict finite continuation. At $\Theta=1$, the maximizing closed point can still require boundary or infinity mass; attainment remains separate. Nested outer LP capacities converge down to $\Theta$ when their target enclosures also shrink. Nested dense finite-support pools have capacities converging up to it if the search retains the old reserve, refines real-energy spacing, and expands the energy and spin range. Merely extending the existing quarter-unit grid does not meet that density condition. These statements describe a convergent certificate framework, not a computation of the present $\Theta$.

## Current certificate status

The [saved rational phase-I direction](../prefix-sequence/stage04-dual.csv) has source value about $0.1398583$. Consider a single strict tail parity atom at $(E,J)$ with total physical weight $A/q(E)$. It satisfies the anchor exactly, is pure, and obeys the shared cap by (4). Independent 1,024-bit evaluation of the same functional on two such tails gives

\[
\begin{aligned}
(147/4,19)&:\quad 1.50861664347\times10^{25},\\
(225/8,0)&:\quad 2.06935196461\times10^{43}.
\end{aligned}
\tag{19}
\]

These tails are used only as support-function witnesses; they do not satisfy the other old observations. Their values greatly exceed the prescribed source. Adding an anchor multiple shifts source and all anchor-compatible witnesses equally, so it cannot rescue this separating direction. The redundant cap cannot eliminate either witness. A new continuum dual needs a different combination of the local rows.

The later [generation-3 pricing functional](pricing-functional-generation3.csv), SHA-256 `3b0e6d11f1a2201643c5ce18dca14af26285a1d3b7a2967c3e7be99800c6a3c6`, also fails a necessary continuum sign test. Two independent 1,280-bit evaluations using its exact rational coefficients give the strictly positive Cardy-scaled response

\[
\ell\cdot[\lambda_i C(E,J)k_i(E,J)]_i
\approx464716.18099634589834>0
\quad\text{at }(E,J)=(273/8,2).
\tag{20}
\]

Its source value is approximately $9.69005282554\times10^6$, whereas the anchor-exact one-atom tail there has functional value approximately $5.11590177678\times10^{41}$. This is a permitted strict pure tail satisfying the shared cap. Consequently this pricing direction also supplies no continuum separation; the artificial variable bounds used in its finite-pool discovery have no role in this sign test.

The new established conclusions are the uniform strict cap margin, the exact anchor-normalized moment formulation, the finite rational outer certificate system with explicit high-energy control, and the strict-capacity criterion using the existing old reserve. No full $151$-row positive continuation or excluding continuum dual is proved in this note. No statement about an infinite sequence or $\kappa_*$ follows.
