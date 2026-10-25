# Boundary energy flow of the actual obstacle

Growing the constrained annulus gives an exact sign-sensitive energy law. The minimum repair energy increases by the squared negative part of the incoming complete continuum, with the shaped-boundary measure factor $1/B$. Positive incoming response contributes no cost. The formula does not assume differentiability or monotonicity of the contact set.

If the resulting boundary-cost integral stays finite as the constrained region reaches the outer cutoff, the actual compact repair sources converge to a full nonnegative annulus repair. This requires no prior sign theorem for the threshold price or separate attainment hypothesis for the full obstacle. A strict large-charge energy margin for that integral would therefore complete [nonnegative-annulus integer transfer](nonnegative-annulus-integer-transfer.md).

The initial portion of this flow has an attained energy exponent: for every fixed $\kappa<b\le\kappa/(1-\kappa)$, its root-energy rate is exactly $4\pi\sqrt{b(1+b)}$. In part of that range, exponentially small relative warm contact mass nevertheless accompanies the entire leading increase in repair energy. Thus relative contact concentration alone cannot justify dropping the warm constraints.

The [entry](../ENTRY.md) was reread in full. Use the actual restricted obstacle and its inverse from [source-sensitive contact band](source-sensitive-contact-band.md), the full bounded annulus kernel from [actual warm contact mass](actual-warm-contact-mass.md), and the admitted energy lower bound from [intrinsic annulus sign](intrinsic-annulus-sign.md). The source and capacities are those of [intrinsic initialization](intrinsic-initialization.md). These new deductions retain the full kernel and protected unit atom and await independent review.

## Fixed outer space and growing constraint

Fix one charge first. Write $D=\kappa a$, $C=\beta a$, $\kappa=.15$, $\beta=.36$, and $X=\Omega_C\setminus\Omega_D$. Let $f=r_{D,C}$ be the actual compact minimum initializer's continuum on $X$. The target in this note is nonnegativity, with zero floor. Its original protected scalar unit at $D$ remains separate.

Hold the full outer obstacle operator fixed:

$$
T=1+\mathcal A
=S_{D,C}-\frac{\zeta_D\otimes\zeta_D}{\mathfrak c_D-\mathfrak c_C}.
\tag{OBF-1}
$$

The ordinary kernel $\mathcal A$ is bounded on $X\times X$ at each charge and continuous on the physical row representatives. The identity operator is not included in that kernel. For $D<B<C$, set $A_B=\Omega_B\setminus\Omega_D$ and let $T_B$ be the compression of $T$ to $A_B$. It is strictly positive and invertible. On every fixed $B$ interval bounded away from $C$, the restricted operators have a common positive coercivity constant at that charge.

Define

$$
\begin{aligned}
J_B(w)&=\tfrac12\langle w,T_Bw\rangle+\langle f,w\rangle,
\qquad w\in L^2(A_B,d\omega),\quad w\ge0,\\
w_B&=\operatorname*{argmin}_{w\ge0}J_B(w),\qquad
\mathcal E_a(B)=Q(\eta_B)=-2J_B(w_B).
\end{aligned}
\tag{OBF-2}
$$

Here $w_B$ is extended by zero to $X$, and $\eta_B$ is its exact compact, threshold-free, inner-band-preserving lift. The contact equation gives $Q(\eta_B)=\langle w_B,Tw_B\rangle$. Put

$$
g_B(x)=f(x)+\int_{A_B}\mathcal A(x,z)w_B(z)\,d\omega(z).
\tag{OBF-3}
$$

On the incoming region $X\setminus A_B$, this is exactly the current complete continuum after adding $\eta_B$. Inside $A_B$, the contact equations read $w_B=(-g_B)_+$ and $f+Tw_B=(g_B)_+$. The function $g_B$ has continuous representatives at each relevant physical boundary.

## Exact marginal cost without contact-set differentiation

Let $B'>B$, with $B'$ sufficiently close to $B$, and write $Z=A_{B'}\setminus A_B$, $m=\omega(Z)$. At fixed charge, $m=O(B'-B)$. Set

$$
L_Z=\int_Z(g_B)_-^2\,d\omega.
\tag{OBF-4}
$$

There are finite local constants $K,c$ such that

$$
\boxed{
(1-Km)L_Z
\le\mathcal E_a(B')-\mathcal E_a(B)
\le\frac{L_Z}{1-cm}.}
\tag{OBF-5}
$$

Only sufficiently small $m$ is intended, so the denominators are positive. The constants may depend on the fixed charge and the chosen cutoff neighborhood. No uniform large-charge bound for them is asserted or needed for the derivative formula.

For the lower bound, extend $w_B$ by the admissible new source $z=(g_B)_-\mathbf1_Z$. Its objective changes by
$-L_Z/2+\langle z,\mathcal A z\rangle/2$.
Boundedness of the kernel gives $|\langle z,\mathcal A z\rangle|\le K\|z\|_1^2\le KmL_Z$.

For the upper bound, write an arbitrary larger-region competitor as $u+z$, with $u\ge0$ on $A_B$ and $z\ge0$ on $Z$. The old variational inequality and coercivity $T_B\ge\lambda>0$ give
$J_B(u)-J_B(w_B)\ge\lambda\|u-w_B\|_2^2/2$.
The cross term involving $u-w_B$ costs at most
$\|\mathcal A_{A_B,Z}z\|_2^2/(2\lambda)$ after completing the square. This is bounded by a constant times $\|z\|_1^2$, as is the new self-kernel term. Therefore the total objective increment is at least
$\langle g_B,z\rangle+(1-cm)\|z\|_2^2/2$.
Minimizing over $z\ge0$ proves the upper bound in (OBF-5).

In particular, if the incoming response is nonnegative throughout the added sliver, its energy cost is exactly zero. Cold active-set readjustment is already included in (OBF-5); no assumption that old contact points remain active was made.

## Shaped-boundary law

On a row with $|J|<2B$, the moving endpoint is $\tau_J(B)=B+J^2/(4B)$, and

$$
\frac{\tau_J'(B)}{\sqrt{\tau_J(B)^2-J^2}}=\frac1B.
\tag{OBF-6}
$$

At a nonzero-spin opening, the same factor follows from
$\int_{|J|}^{\tau_J(B)}d\omega_J=\log(2B/|J|)$.
Thus (OBF-5) gives, away from row-opening cutoffs,

$$
\boxed{
\mathcal E_a'(B)
=\frac1B\sum_{|J|<2B}
\bigl[g_B(\tau_J(B),J)_-\bigr]^2.}
\tag{OBF-7}
$$

At $2B\in\mathbb Z$, the right derivative includes the newly opening rows $|J|=2B$, whereas the left derivative omits them. Values use the continuous physical numerator limits. The protected atom is not included in this density sum.

For completeness, local coercivity bounds $w_B$ uniformly in $L^2$ on compact cutoff intervals below $C$. Equation (OBF-5) then gives local Lipschitz continuity of $\mathcal E_a$. The projection comparison below makes $\eta_B$ continuous in its energy norm; the same local coercivity makes $w_B$ continuous in $L^2$. Boundedness of $\mathcal A$ makes $g_B$ continuous in the cutoff, uniformly on each physical row. These observations justify the boundary limit and integration across the finitely many row openings. With $\mathcal E_a(D)=0$,

$$
\boxed{
\mathcal E_a(B)
=\int_D^B\frac1s
\sum_{|J|<2s}
\bigl[g_s(\tau_J(s),J)_-\bigr]^2\,ds.}
\tag{OBF-8}
$$

Changing the row-opening convention at isolated points does not change this integral. The identity uses the negative incoming continuum, not the full square that appears in exact clearing of every newly added point.

## A finite boundary integral constructs the full repair

The source $\eta_B$ is also the unique minimum-energy element among all compact Hilbert density corrections with threshold zero, zero response on $\Omega_D$, and nonnegative final continuum on $A_B$. Indeed, for any feasible correction $\eta$,

$$
Q(\eta_B,\eta-\eta_B)
=\langle w_B,(P\eta)-(P\eta_B)\rangle_{A_B}\ge0.
\tag{OBF-9}
$$

The inequality follows from positivity of the candidate final continuum, $w_B\ge0$, and complementarity. The admissible inner-band-preserving threshold-free density space is closed in the fixed-charge energy Hilbert norm: its threshold equals the bounded annular functional $\langle\zeta_D,\eta|_X\rangle$. Its elements are ordinary finite measures, since the inner zero-response equation gives $\eta=-R\eta$ near the scalar origin.

The constraint sets are nested. For $D<B_1<B_2<C$, (OBF-9) therefore yields

$$
\boxed{
Q(\eta_{B_2}-\eta_{B_1})
\le\mathcal E_a(B_2)-\mathcal E_a(B_1).}
\tag{OBF-10}
$$

Define the nonnegative improper boundary integral

$$
\mathcal I_a=
\int_D^C\frac1B\sum_{|J|<2B}
\bigl[g_B(\tau_J(B),J)_-\bigr]^2\,dB
\in[0,\infty].
\tag{OBF-11}
$$

If $\mathcal I_a<\infty$, (OBF-10) makes $\eta_B$ Cauchy in the fixed outer energy space as $B\uparrow C$. The accepted finite-band coercivity then gives strong $L^2$ convergence. On $X$, finite reference volume gives ordinary $L^1$ convergence. On $\Omega_D$, use the exact equation $\eta_B=-R\eta_B$ and the full kernel's integrable scalar-origin estimate; the $L^2$ difference controls its ordinary $L^1$ difference there as well. Hence the limit $\eta_C$ is an admitted ordinary compact density, with the exact band and threshold identities.

For every smaller $A_B$, the later sources have nonnegative final continuum there. Strong local $L^2$ convergence preserves that closed cone; exhausting $X$ proves full-annulus nonnegativity. Moreover,

$$
\boxed{
Q(\eta_C)=\mathcal I_a,
\qquad
r_{D,C}+(P\eta_C)|_X\ge0.}
\tag{OBF-12}
$$

Conversely any finite-energy admissible full-annulus nonnegative repair bounds every restricted minimum, so it bounds $\mathcal I_a$. Thus finiteness of this actual integral is equivalent to existence of such a compact density repair, and (OBF-12) is its minimum energy. The argument does not require a bounded limiting contact multiplier $w_B$, mixed signs of $\zeta_C$, or prior attainment of the full dual obstacle.

In particular, the concrete sufficient large-charge condition is

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\sqrt{\mathcal I_a}
<4\pi\sqrt\beta.}
\tag{OBF-13}
$$

It constructs the admitted full nonnegative repair and invokes nonnegative-annulus integer transfer directly. No source-variation cap or positive canonical floor is required. Condition (OBF-13) remains unproved.

## Attained initial phase of the flow

For each fixed $\kappa<b\le b_*:=\kappa/(1-\kappa)$, the actual restricted energy has exact rate

$$
\boxed{
\lim_{a\to\infty}\frac1a\log\sqrt{\mathcal E_a(ba)}
=R_b:=4\pi\sqrt{b(1+b)}.}
\tag{OBF-14}
$$

The source-sensitive restricted construction gives the upper bound. For every fixed $\kappa<s<\min\{b,b_*\}$, the corrected source is nonnegative through $\Omega_{sa}$. The actual positive-annulus window lower bound therefore forces its total density root-energy rate to be at least $R_s$. The initial compact density has the smaller rate $R_\kappa<R_s$, so the same lower rate holds for the correction. Letting $s\uparrow b$ proves (OBF-14), including $b=b_*$. The cutoff ratio is fixed before the charge limit; no uniform statement down to $b=\kappa$, where the energy is zero, is asserted.

At the end of this phase the rate is $R_{b_*}=R_{\rm pos}=5.7258051896\ldots$, still below the reserve. Beyond it, the new sign-sensitive boundary integral, rather than a repeated full-clearing estimate, is what must be controlled.

## Small relative warm mass can accompany the leading cost

Choose fixed $\kappa(1+\kappa)<s<b\le b_*$. The canonical penalty and bounded-kernel argument for actual warm contact mass apply to the restricted minimizer $w_{ba}$ as well. Equation (OBF-14) gives its total contact mass lower rate $2R_b-R_\kappa>R_\kappa$, so the same treatment of every spin edge yields

$$
\frac{\int_{\Omega_{ba}\setminus\Omega_{sa}}w_{ba}\,d\omega}
{\int_{A_{ba}}w_{ba}\,d\omega}
\le
\exp\!\left[-\frac{4\pi\sqrt s-R_\kappa}{3}a+o(a)\right].
\tag{OBF-15}
$$

Nevertheless (OBF-14) at both fixed cutoffs gives

$$
\boxed{
\mathcal E_a(ba)-\mathcal E_a(sa)
=e^{2R_ba+o(a)}.}
\tag{OBF-16}
$$

Thus adding these warm constraints changes the minimum energy at its full leading rate, despite the exponentially small relative warm contact mass in the larger minimizer. This is an actual restricted-source example, not an inference from a worst coercivity estimate. It does not assign an additive energy to that warm multiplier alone; the full nonlocal readjustment is included. It shows why a relative mass estimate cannot replace the signed boundary-cost control required in (OBF-13).
