# Actual vacuum at finitely resolved thermal observations

This note proves an asymptotic limitation of integer disjunctive obstructions for the **actual Virasoro vacuum**, rather than an auxiliary fractional source. Any fixed finite set of imaginary-axis crossing evaluations has exact positive-integer finite candidates at every sufficiently large real central-charge parameter, with a unit atom at the exact requested gap. A quantitative extension allows a growing number of observations, of order \(\sqrt a\), provided their thermal locations remain separated on the scale \(a^{-1/2}\).

These candidates fail full modular invariance. The theorem therefore does not improve the known κ existence range. It identifies a resolution requirement for an obstruction based on thermal evaluations and integer counts. It differs from the [finite derivative theorem](../universal-obstruction/finite-jet-barrier.md): the constraints here are exact values at distinct, possibly nonlocal temperatures, and the second theorem permits their number and locations to vary with \(a\).

## Actual thermal source

Use the problem's energy \(E=\widehat E\). For \(t>1\), define

\[
u_t(E)=t^{-1/2}e^{-2\pi E/t}-t^{1/2}e^{-2\pi tE},
\qquad Q_t=(1-e^{-2\pi t})^2,
\]

\[
v_t(a)=\sqrt t\,Q_t e^{2\pi at}
-t^{-1/2}Q_{1/t}e^{2\pi a/t}.
\tag{1}
\]

A scalar primary has S-crossing contribution \(-u_t(E)\) at \(it\), so exact crossing with the prescribed unique vacuum means

\[
\sum_\alpha d_\alpha u_t(E_\alpha)=v_t(a).
\tag{2}
\]

The kernel is positive on the large-energy supports used below, though not for all \(E\ge0\). Fix an exact unit scalar gap atom at \(b=\kappa a\), and set

\[
B_t(a)=v_t(a)-u_t(\kappa a).
\tag{3}
\]

The remaining unknown multiplicities must reproduce \(B_t(a)\). No source term is replaced by an asymptotic model in the actual equations.

## Fixed observation theorem

**Theorem.** Fix distinct temperatures \(1<t_1<\cdots<t_m\), a number \(0<\kappa<t_1^2\), and a cap anchor \(T>t_m\). For every sufficiently large **real** \(a\), there are positive integers \(n_1,\ldots,n_m\) and real energies

\[
E_j=at_j^2+x_j(a),\qquad
\max_j|x_j(a)|=O(e^{-\rho a}),
\]

\[
\rho=2\pi\min_{i,j}\left(t_i+\frac{t_j^2}{t_i}\right)>0,
\tag{4}
\]

such that the finite primary measure

\[
\mu_a=\delta_{(\kappa a,0)}+\sum_{j=1}^m n_j\delta_{(E_j,0)}
\tag{5}
\]

has exact shifted gap \(\kappa a\), obeys (2) at every \(t_i\), and satisfies the canonical cap

\[
P_{\mu_a}(1/T)<M_{a,\kappa a,T}(0).
\tag{6}
\]

In fact the ratio of the left side to the right side tends to zero. Each finite character sum has the unique prescribed vacuum, purity, positive integer multiplicities, integer spin, full T invariance, local finiteness, and convergence at every positive temperature. It is not asserted to have full S invariance.

### Positive real solution

Set

\[
E_j^{(0)}=at_j^2,\qquad D_j=e^{4\pi at_j},
\]

and use the normalized matrix and exact source

\[
A_{ij}(a)=e^{-2\pi at_i}D_j u_{t_i}(at_j^2),
\qquad b_i(a)=e^{-2\pi at_i}B_{t_i}(a).
\tag{7}
\]

Direct calculation gives

\[
A_{ij}=t_i^{-1/2}
\exp\!\left[-\frac{2\pi a(t_j-t_i)^2}{t_i}\right]
-\sqrt{t_i}\exp[-2\pi a\Psi(t_i,t_j)],
\]

\[
\Psi(t_i,t_j)=t_it_j^2-2t_j+t_i
=t_i(t_j-t_i^{-1})^2+t_i-t_i^{-1}>0.
\tag{8}
\]

Distinct temperatures make the first term asymptotically diagonal, and the second term is exponentially small. Therefore

\[
A(a)\longrightarrow\operatorname{diag}(t_i^{-1/2}),
\qquad b_i(a)\longrightarrow\sqrt{t_i}Q_{t_i}.
\tag{9}
\]

For all sufficiently large real \(a\), the exact solution \(w=A^{-1}b\) exists and

\[
w_j(a)\longrightarrow t_jQ_{t_j}>0.
\tag{10}
\]

The real multiplicities \(d_j=D_jw_j\) solve every prescribed thermal equation exactly. They grow exponentially, leaving enough freedom to round them and move their energies.

### Integer rounding and exact energy correction

Take \(n_j\) to be a nearest integer to \(d_j\), so \(|n_j-d_j|\le1/2\). All \(n_j\) are positive for large \(a\). Define

\[
F_{a,i}(x)=e^{-2\pi at_i}
\left[\sum_j n_j u_{t_i}(at_j^2+x_j)-B_{t_i}(a)\right].
\tag{11}
\]

Only rounding remains at \(x=0\). Its explicit bound is

\[
|F_{a,i}(0)|\le\frac12\sum_j
\left[t_i^{-1/2}e^{-2\pi a(t_i+t_j^2/t_i)}
+\sqrt{t_i}e^{-2\pi at_i(1+t_j^2)}\right].
\tag{12}
\]

Since the second exponent is larger than the first, this is \(O(e^{-\rho a})\) with \(\rho\) in (4).

The derivative matrix is

\[
(DF_a(x))_{ij}=e^{-2\pi at_i}n_j\left[
-\frac{2\pi}{t_i^{3/2}}e^{-2\pi(at_j^2+x_j)/t_i}
+2\pi t_i^{3/2}e^{-2\pi t_i(at_j^2+x_j)}\right].
\tag{13}
\]

Using \(n_j/D_j=w_j+O(D_j^{-1})\), equations (8)–(10) imply

\[
DF_a(0)\longrightarrow
\operatorname{diag}\left(-\frac{2\pi Q_{t_i}}{\sqrt{t_i}}\right).
\tag{14}
\]

Consequently its inverse has a uniform bound \(L\) for all large real \(a\). On \(\|x\|_\infty\le1\), the same exponential formulas bound every second derivative uniformly. Mixed derivatives vanish. Since \(m\) is fixed, there is a uniform constant \(K\) with

\[
\|DF_a(x)-DF_a(y)\|_\infty\le K\|x-y\|_\infty.
\tag{15}
\]

For completeness, let \(\epsilon_a=\|F_a(0)\|_\infty\), \(J_a=DF_a(0)\), and \(r_a=2L\epsilon_a\). For large \(a\), \(r_a\le1\) and \(LK r_a\le1/2\). The map

\[
\mathcal T_a(x)=x-J_a^{-1}F_a(x)
\]

has Lipschitz constant at most \(1/2\) on the radius-\(r_a\) ball. Its displacement of zero is at most \(L\epsilon_a=r_a/2\), so it maps that ball into itself. Contraction gives an exact root with \(\|x\|_\infty\le r_a=O(e^{-\rho a})\).

The rounding function can jump as \(a\) varies. This causes no quantifier problem: all bounds are uniform for every large real \(a\), and the contraction is applied separately at each value. No continuity of the integer multiplicities in \(a\) is assumed.

Because \(\kappa<t_1^2\), all corrected bulk energies remain strictly above \(\kappa a\); the distinct bulk energies remain distinct. The pin thus has multiplicity exactly one and realizes the precise gap. Purity holds with scalar weights \(h=\bar h=(a+E)/2\ge a/2\).

### Canonical cap

The universal two-temperature cap from [integer compactness](../../output/integer-compactness.md) is

\[
M_{a,b,T}(0)=\frac{\sqrt T\,v_T(a)}{1-q_b(T)},
\qquad q_b(T)=T e^{-2\pi(T-T^{-1})b}.
\tag{16}
\]

For \(b=\kappa a\), its denominator tends to one and

\[
M_{a,\kappa a,T}(0)\sim TQ_Te^{2\pi aT}.
\]

Each bulk contribution obeys

\[
n_j e^{-2\pi E_j/T}
=O\!\left(e^{2\pi a[2t_j-t_j^2/T]}\right)
=O\!\left(e^{2\pi a[T-(T-t_j)^2/T]}\right).
\tag{17}
\]

Since \(T>t_m\), every exponent is strictly below \(2\pi aT\). The pinned contribution is exponentially small as well. This proves (6) with a vanishing ratio, and finishes the theorem. ∎

## Any fixed imaginary sample set

For a point \(iy\), \(y>0\), replace it by \(it\) with \(t=\max(y,1/y)\). The two S-crossing residuals differ only by sign in the reduced modular-invariant normalization. The point \(i\) itself supplies the tautology zero; reciprocal duplicates impose the same equation. After removing these redundancies, any finite imaginary sample set becomes a finite list of distinct \(t_i>1\).

In particular, **every fixed \(0<\kappa\le1\) passes every fixed finite imaginary-axis evaluation system, together with exact integer counts and the displayed canonical cap, for all sufficiently large real \(a\)**. All counts and energies may depend on the observation set and on \(a\). The threshold may also depend on that set.

Therefore no finite disjunctive menu whose premise uses only these fixed thermal equations, positivity, purity, integrality, the exact gap, and this cap can exclude the actual vacuum asymptotically in that range. Such a menu would have to exclude the explicit integer solution to its own premises. This statement permits arbitrary nonlinear or count-disjunctive reasoning on those premises; it is stronger than absence of a single separating functional. It does not cover extra observations, a prescribed low-energy prefix, additional spectral information, or a smaller cap unsupported by those premises.

## Growing sample theorem

The diagonal construction has a uniform version that quantifies thermal resolution. Fix \(T_*>1\), \(0<\kappa\le1\), and a cap anchor \(T>T_*\). Let

\[
q_0=(1-e^{-2\pi})^2,
\qquad
C^2\ge\frac{T_*}{2\pi}\log\!\left(1+\frac{128T_*}{q_0}\right).
\tag{18}
\]

**Theorem.** There is an \(a_0\), depending only on these fixed parameters, such that for every real \(a\ge a_0\) and every nonempty ordered thermal set satisfying

\[
1+\frac C{\sqrt a}\le t_1<\cdots<t_m\le T_*,
\qquad
 t_{j+1}-t_j\ge\frac C{\sqrt a},
\tag{19}
\]

there is a finite scalar integer candidate with unit exact gap \(\kappa a\), exact crossing at all the \(it_j\), and the canonical cap (6). Its bulk energies have the form

\[
E_j=at_j^2+O(\sqrt a\,e^{-4\pi a}),
\tag{20}
\]

with a uniform implied constant. In particular, the theorem allows

\[
m\le1+\frac{T_*-1}{C}\sqrt a
\tag{21}
\]

observations whose number and positions vary with \(a\).

**Proof.** Use precisely (7)–(8), now with the varying set. Put \(D=\operatorname{diag}(t_i^{-1/2})\). Ordered separation gives

\[
\sup_i\sum_{j\ne i}
\exp\!\left[-\frac{2\pi a(t_j-t_i)^2}{t_i}\right]
\le2\sum_{k\ge1}e^{-2\pi C^2k^2/T_*}
\le\frac{q_0}{64T_*}.
\tag{22}
\]

For the last inequality, write \(r=e^{-2\pi C^2/T_*}\le q_0/(q_0+128T_*)\) and use \(\sum_{k\ge1}r^{k^2}\le r/(1-r)\).

Both partial derivatives of \(\Psi(u,v)=uv^2-2v+u\) are positive for \(u,v>1\). With \(\tau=1+C/\sqrt a\),

\[
\Psi(t_i,t_j)\ge\Psi(\tau,\tau)=\tau^3-\tau\ge\frac{2C}{\sqrt a}.
\]

Thus the cold term in \(D^{-1}A\) has row sum at most \(T_*m e^{-4\pi C\sqrt a}\). By (21), this is eventually at most \(q_0/(64T_*)\), uniformly over all admissible sets. Therefore

\[
\|D^{-1}A-\mathrm{Id}\|_\infty\le\delta:=\frac{q_0}{32T_*}.
\tag{23}
\]

Set \(w_i^{(0)}=t_iQ_{t_i}\), so \(q_0\le w_i^{(0)}\le T_*\). The subdominant vacuum and pin terms in \(D^{-1}b\) tend uniformly to zero. Indeed, \(t_i-t_i^{-1}\ge C/\sqrt a\), and the pin terms have uniformly positive exponential rates in \(a\). Thus eventually

\[
\|D^{-1}b-w^{(0)}\|_\infty\le q_0/16.
\]

The Neumann inverse gives

\[
\|w-w^{(0)}\|_\infty
\le\frac{q_0/16+\delta T_*}{1-\delta}
\le\frac{3q_0}{31}.
\tag{24}
\]

In particular, all real multiplicities are positive. This bound has fixed slack: after nearest-integer rounding, the normalized coefficients \(\widehat w_j=n_j/D_j\) still satisfy

\[
q_0/2\le\widehat w_j\le2T_*
\tag{25}
\]

for every sufficiently large \(a\), uniformly over the sets.

Consider the derivative (13) at zero. Divide each row by the magnitude of its first-term diagonal. The first-term offdiagonal row sum is at most

\[
\frac{4T_*}{q_0}\cdot\frac{q_0}{64T_*}=\frac1{16}.
\tag{26}
\]

The cold derivative terms tend uniformly to zero by the same \(m e^{-4\pi C\sqrt a}\) bound. The first-term diagonal has magnitude at least \(\pi q_0/T_*^{3/2}\). Hence \(DF_a(0)^{-1}\) is uniformly bounded in the infinity norm by diagonal dominance.

The second-derivative row sums are also uniformly bounded on \(\|x\|_\infty\le1\). Every first-term summand is bounded by a constant depending only on \(T_*\) times the Gaussian in (22); every cold summand has the same vanishing exponential factor, times bounded powers and factors \(e^{2\pi T_*}\). Thus the constant \(K\) in (15) is uniform even as \(m\) grows.

Finally, \(t_i+t_j^2/t_i\ge2t_j\ge2\), so (12) gives

\[
\|F_a(0)\|_\infty=O(m e^{-4\pi a})
=O(\sqrt a\,e^{-4\pi a}).
\tag{27}
\]

The same contraction argument, with uniform inverse and Lipschitz bounds, proves (20). For \(\kappa<1\), the inequality \(at_j^2\ge a\) leaves a linear gap above the pin. At \(\kappa=1\), the stronger inequality \(at_j^2\ge a+2C\sqrt a+C^2\) still leaves room for the exponentially small corrections. Thus all adjusted bulk energies stay above the exact pin. For the cap, (17), (21), and \(T-t_j\ge T-T_*>0\) give

\[
\frac{P_{\mu_a}(1/T)}{M_{a,\kappa a,T}(0)}
=O\!\left(\sqrt a\,e^{-2\pi a(T-T_*)^2/T}\right)+o(1)
\longrightarrow0,
\]

uniformly over the admissible sets. ∎

## Interpretation and limitation

The asymptotic mechanism is explicit. Separate temperatures have Cardy saddle energies \(at_i^2\). Their normalized responses form a Gaussian matrix in the temperature separation. At sufficiently coarse resolution this matrix has a stable positive solution; integer multiplicities are exponentially large, so their rounding error can be removed by exponentially small real energy displacements. No arithmetic exceptional set of \(a\) survives this correction.

The growing theorem does **not** say that every \(O(\sqrt a)\)-sized observation set is harmless. It requires both the stated separation and distance from the self-dual point, and all temperatures remain in a fixed bounded interval. Denser sets, coalescing values that encode derivatives, observations outside that interval, off-axis constraints, or an infinite family can behave differently. The theorem identifies a sufficient regime of unavoidable finite feasibility, not a sharp threshold for obtaining an obstruction.

The integer candidates have finite primary support. As \(y\downarrow0\), their reduced primary contribution is only \(O(\sqrt y)\), while the modular transform of the vacuum grows like \(y^{-1/2}e^{2\pi a/y}\). Thus they cannot satisfy the full S identity. The all-stage compactness criterion fixes \(a\) before making the observation family dense; neither theorem reverses that order.

## Relation to integrality literature

The integrality methods of [Fitzpatrick and Li](https://arxiv.org/abs/2308.08725) improve certain finite-central-charge modular bounds, including near \(c=1\), by constraining allowed integer degeneracies. [Chiang et al.](https://arxiv.org/html/2308.11692v2) describe the nonconvex geometry of integer degeneracies and explicitly caution that weak effects at large central charge with two modular planes do not settle higher-order behavior. The present theorem is compatible with these results: it treats a specified family of thermal value constraints and proves its asymptotic integer feasibility for the actual vacuum. It does not rule out stronger integrality effects from other or increasingly resolved constraints.

## Review

A separate reviewer checked the actual-vacuum normalization, Gaussian diagonal limit, uniform rounding correction for all real \(a\), exact gap, cap comparison, and growing-set estimates. The detailed record is [review.md](review.md). No inherited completion or repair theorem is a premise.
