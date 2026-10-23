# Self-dual critical grid and transform matching

Date: 2026-10-24. Status: an exact integer theorem for a linearly growing thermal grid at the self-dual height, followed by an exact reduction for the angular grid. The full angular extension is not proved here. These are finite-information statements and do not construct a modular spectrum or change the physical gap bracket.

The angular frame formulated below is now proved in [polynomial frame for a reflected physical grid](self-dual-grid-frame.md). That companion proof gives exact integer witnesses for linearly growing tensor grids throughout a fixed sufficiently small physical rectangle around $i$, with arbitrary collisions. The thermal proof below is unchanged.

The [entry](../ENTRY.md) was read in full. This note addresses the endpoint excluded from the [linear critical-grid theorem](linear-critical-grid-witness.md). The [linear self-dual jet](linear-jet.md) already handles a single growing jet at $i$; the theorem below instead permits arbitrarily placed and colliding thermal observations throughout a bounded critical-scale interval. The construction uses the same exact periodized vacuum measure. New deductions await separate review.

## Thermal endpoint theorem

Fix $U<\infty$ and $0<\kappa<1$. There are constants $\eta,c,L>0$ such that, for every sufficiently large real $a$ and every ordered multiset

$$
u_0,\ldots,u_{p-1}\in[-U,U],
\qquad 1\le p\le\eta a,
\qquad y_i=1+\frac{u_i}{\sqrt a},
\tag{1}
$$

there is a finite positive integer character sum whose full $S$-crossing defect vanishes at all $iy_i$, with the prescribed thermal Hermite multiplicities. It has vacuum multiplicity one, one protected scalar of multiplicity one at $E=\kappa a$, and every other energy in $[\kappa_1a,La]$, where $\kappa<\kappa_1<1$ is fixed. All primaries can be scalar. There are $O(a)$ primary pairs, and the final energy corrections have magnitude at most $e^{-ca}$.

All constants are uniform in the node positions, including exact reciprocal coincidences, collisions at $i$, and node separations smaller than any exponential in $a$. No separation condition or orientation by the sign of $u_i$ is imposed.

Write the complete canonical vacuum on the imaginary axis as

$$
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad
W_a(y)=y^{-1}V_a(1/y).
\tag{2}
$$

The reduced sum is $F_a(y)=\sqrt y\,[V_a(y)+P_a(y)]$. Since $\sqrt y\,[V_a(y)+W_a(y)]$ is invariant under $y\mapsto1/y$, it suffices to match $P_a$ to $W_a$ at both the original temperatures and their exact reciprocals, including the required jets.

The reciprocal scaled coordinates are

$$
\widetilde u_i
=\sqrt a\,(y_i^{-1}-1)
=-\frac{u_i}{1+u_i/\sqrt a}.
\tag{3}
$$

For large $a$ they lie in $[-2U,2U]$. Form the concatenated multiset $(v_0,\ldots,v_{n-1})$ of the $u_i$ and $\widetilde u_i$, where $n=2p$. Retaining both copies at coincidences merely imposes extra Hermite conditions on $P_a-W_a$ and is harmless. Matching through the multiplicity in this concatenated multiset implies the desired crossing conditions, because reciprocal composition and multiplication by a nonvanishing analytic factor preserve the order of a zero.

This replaces the crossing columns by ordinary Laplace columns. In particular, the reflected primary is not discarded or treated as a small perturbation.

## Exact positive target approximation

Let $\rho_a(E,J)$ be the exact positive integer-spin periodized vacuum density used in the linked notes:

$$
\rho_a(E,J)=\frac12 w_a((E+J)/2)w_a((E-J)/2),
\quad E>|J|,
$$

$$
w_a(Z)=\sqrt2 Z^{-1/2}
\left[
\cosh(2\pi\sqrt{2aZ})
-\cosh(2\pi\sqrt{2(a-2)Z})
\right].
\tag{4}
$$

Choose $\kappa_1\in(\kappa,1)$ and sufficiently large fixed $L>1$, and retain $\kappa_1a\le E\le La$. Sum this cut measure over its integer spin rows to obtain a positive energy measure $\nu_a$. Its scalar Laplace transform is exactly the imaginary-axis transform of the cut periodized measure.

There are fixed $r,\delta>0$ such that

$$
\sup_{|y-1|\le r}
\left|
e^{-2\pi a}e^{2\pi a(y-1)}
\left[
\int e^{-2\pi yE}\,d\nu_a(E)-W_a(y)
\right]
\right|
\le e^{-\delta a}.
\tag{5}
$$

This is a complex-neighborhood estimate for the transform, not for a crossing difference. At $y=1$, the lower cutoff has strict saddle loss $2\pi(1-\sqrt{\kappa_1})^2a$, the upper cutoff has the analogous strict loss, and every nonzero periodization image has a strict exponential loss. The exact null factors in (4) make the image sum summable. These strict margins persist on a sufficiently small complex disc, including the extra normalization in (5). The full derivation of these estimates appears in the linked linear-jet note; no reflected-primary margin is used.

Introduce a small fixed core width $\rho>0$ and define

$$
z=\frac{E/a-1}{\rho},
\qquad \lambda=2\pi\rho\sqrt a,
\qquad
d\sigma_a=e^{-2\pi a}e^{-2\pi E}\,d\nu_a(E).
\tag{6}
$$

After the normalization in (5), the direct feature at scaled temperature $v$ is exactly $e^{-\lambda vz}$. Use the normalized confluent rows

$$
T_\alpha(z)=\frac{\alpha!}{(-\lambda)^\alpha}
[v_0,\ldots,v_\alpha]e^{-\lambda vz},
\qquad 0\le\alpha<n.
\tag{7}
$$

The leading monomial is $z^\alpha$. The complete-homogeneous to elementary-symmetric inversion from the critical-grid proof gives

$$
\|\text{low Taylor coefficient inverse}\|
\le e^{2\lambda U}=e^{O(\sqrt a)},
\qquad
|T_\alpha(z)|\le |z|^\alpha e^{2\lambda U|z|}.
\tag{8}
$$

These are exact identities and bounds, uniform at every collision. Let $M=\lfloor\varepsilon a\rfloor$ with $n<\varepsilon a/4$. Truncating the features in $z$ through degree $M$ has error at most $e^{-c_\varepsilon a\log a}$ on the unit core: the omitted exponential-series degree is proportional to $a$, whereas its argument is $O(\sqrt a)$.

Carve a constant thermal density from the $J=0$ contribution on $|z|\le1/2$ and replace it by an $(M+1)$-node Gauss–Legendre rule. The actual density (4) gives

$$
\frac{d\sigma_{a,J=0}}{dE}
\ge \frac{c}{a}e^{-C\rho^2a}
\quad (|z|\le1),
\qquad
q_l\ge\operatorname{poly}(a)^{-1}e^{-C\rho^2a}.
\tag{9}
$$

Here $q_l$ are the reserved normalized thermal masses. The remaining energy measure is positive. The Gauss replacement changes the selected direct moments by a superexponentially small amount. Polynomial interpolation on the Gauss nodes, combined with (8), gives the actual feature Gram bound

$$
G_a=\sum_lq_lT(z_l)T(z_l)^T
\succeq e^{-(\chi+o(1))a}I,
\qquad
\chi=C\rho^2+2\varepsilon\log C_0,
\tag{10}
$$

for a fixed interpolation constant $C_0>1$. For completeness, a unit coefficient combination of the $T_\alpha$ has a low Taylor coefficient of size at least $e^{-O(\sqrt a)}/\sqrt n$ by (8). The degree-$M$ polynomial evaluation inverse costs at most $\operatorname{poly}(M)C_0^M$. Its sampled value therefore exceeds $\operatorname{poly}(a)^{-1}e^{-M\log C_0-O(\sqrt a)}$. The superexponential truncation error is smaller. Multiplication by the least weight in (9) proves (10).

Apply the divided differences (7) to the analytic error in (5), using a contour $|v|=r\sqrt a$. Their cost is bounded by

$$
e^{O(\sqrt a)}
\frac{\alpha!}{(2\pi\rho r a)^\alpha}.
\tag{11}
$$

Choose $2\eta\ll\rho r$. Every factorial ratio in (11) is then at most one. Adding the protected unit scalar contributes an exponentially small normalized analytic function as well. Thus the complete target error after carving, Gaussian replacement and adding that unit is $e^{-\delta_*a}$ for some $\delta_*>0$.

Choose $\rho$, then $\varepsilon$, and finally $\eta$ sufficiently small that $\chi<\delta_*/4$. The weighted Gram correction

$$
q_l\longmapsto q_l\,[1+T(z_l)^TG_a^{-1}b_a]
\tag{12}
$$

matches all the transform conditions exactly; $b_a$ is their residual target vector. The bracket differs from one by $e^{-(\delta_*-\chi+o(1))a}$, so every reserve mass remains positive.

Compress the positive remainder using its $n$ exact features and its thermal mass. Convex quadrature on the compact energy interval uses at most $n+2$ atoms. Every resulting atom can be assigned spin zero, because only imaginary-axis values and thermal derivatives are being matched. The reserve also has spin zero. Including the protected unit, the support has at most $M+n+4=O(a)$ pairs.

## Exact integer correction

Convert normalized thermal masses to physical multiplicities by multiplying by $e^{2\pi a+2\pi E}$, and round all counts except the protected unit to nonnegative integers. Delete zero counts. All reserve counts remain exponentially large.

The normalized unit column on the cut support is

$$
e^{-2\pi a-2\pi E}
\exp\left[-\frac{2\pi v(E-a)}{\sqrt a}\right].
\tag{13}
$$

On a sufficiently small fixed physical complex neighborhood it is at most $e^{-\zeta a}$, where $\zeta>0$ is independent of the observation nodes. Equation (11) preserves a positive exponent in all selected rows. Since only $O(a)$ atoms are rounded, the full normalized rounding residual is at most $e^{-\zeta_*a}$ for some $\zeta_*>0$.

Only reserved energies move. The exact divided-difference identity

$$
\partial_zT_\alpha
=\alpha T_{\alpha-1}-\lambda v_\alpha T_\alpha
\tag{14}
$$

gives the physical energy operator

$$
\mathcal L_a=-2\pi I+\frac1{a\rho}\partial_z.
\tag{15}
$$

Its diagonal entries are $-2\pi(1+v_\alpha/\sqrt a)$ and its subdiagonal entries have magnitude at most $n/(a\rho)$. Taking $2\eta/\rho$ sufficiently small makes $\mathcal L_a^{-1}$ uniformly bounded. The Gram bound (10) therefore supplies an energy right inverse of size $e^{(\chi+o(1))a}$ for the exact rounded transform map. Its first two energy derivatives are bounded by $e^{O(\sqrt a)}$ on the reserve, and the total normalized thermal mass is bounded.

Decrease $\rho$ and $\varepsilon$ if needed so that $2\chi<\zeta_*$. The finite-dimensional contraction corrects rounding exactly with

$$
\max_l|\Delta E_l|
\le e^{-(\zeta_*-\chi+o(1))a}
\le e^{-ca}.
\tag{16}
$$

The protected scalar remains fixed, every other energy stays above $\kappa_1a$, and every count is a positive integer. Exact transform matching at the original and reciprocal multisets gives the claimed crossing equations. This proves the thermal endpoint theorem.

## Exact angular reduction

For the full critical grid, write

$$
x=\frac\xi{\sqrt a},\qquad
y=1+\frac u{\sqrt a},\qquad
D_a(u,\xi)=1+\frac{2u}{\sqrt a}+\frac{u^2+\xi^2}{a}.
\tag{17}
$$

The exact $S$ image has scaled coordinates

$$
\mathcal R_a(u,\xi)
=\left(
\frac{-u-(u^2+\xi^2)/\sqrt a}{D_a(u,\xi)},
-\frac\xi{D_a(u,\xi)}
\right).
\tag{18}
$$

This is an analytic involution near the origin. Its dependence on both coordinates is the obstruction to directly reusing a tensor divided-difference frame. Even if the original nodes form a Cartesian grid, their images generally do not. The first component depends on the angular node, and the second on the thermal node.

Let $\mathscr D_a$ be the finite-dimensional real row space generated by the original observation jets and their pullbacks under (18), acting on a transform error. Include the real and imaginary parts, and quotient by identically zero linear relations between the distributions. The original Hermite conditions are downward closed at each point; after an analytic coordinate change they remain an ideal of finite jets. Consequently this row space is stable under the analytic multipliers $y$ and $1/y$. These multipliers also preserve the even and odd angular sectors, including after the reflected coordinate change.

Let $\mathsf S V_a(x,y)=(x^2+y^2)^{-1/2}V_a(x',y')$, with both vacuum null factors retained. Impose

$$
\ell\!\left[
e^{-2\pi a}e^{2\pi a(y-1)}
\bigl(P_a-\mathsf S V_a\bigr)
\right]=0
\quad (\ell\in\mathscr D_a).
\tag{19}
$$

These are sufficient for every requested crossing row: the error and its exact reflected pullback both vanish to the required order. They can be stronger than crossing, which is useful here. The integer-spin periodized measure supplies an exponentially accurate positive target for (19) on a fixed complex neighborhood, exactly as in (5). The remaining issue is quantitative interpolation of this reflected union of jet schemes.

## Energy operator lemma

The following identity removes a separate potential obstacle from that reduction. Put

$$
K_{E,J}(x,y)
=e^{-2\pi(y-1)(E-a)+2\pi ixJ},
\qquad
q=e^{-2\pi a-2\pi E}d.
\tag{20}
$$

Hold the physical multiplicity $d$ fixed while moving $E$. For every $\ell\in\mathscr D_a$,

$$
\left.\frac{d}{dh}
\left[q e^{-2\pi h}\,
\ell K_{E+h,J}\right]\right|_{h=0}
=q\,\ell[-2\pi yK_{E,J}].
\tag{21}
$$

Thus the physical energy Jacobian is the same evaluation matrix with the exact row-space automorphism

$$
\mathcal M_y\ell:f\longmapsto\ell[-2\pi yf].
\tag{22}
$$

Its inverse is $\ell\mapsto[f\mapsto\ell[-f/(2\pi y)]]$. Both maps preserve $\mathscr D_a$ because multiplication by an analytic function acts downward on each finite jet, before or after the reflected coordinate change. This includes all collisions and every exact relation in the quotient.

More quantitatively, let $\|\ell\|_r$ be the dual norm induced by bounded holomorphic functions on the fixed bidisc $|x|<r$, $|y-1|<r$, with $0<r<1$. Then

$$
\|\mathcal M_y\ell\|_r
\le2\pi(1+r)\|\ell\|_r,
\qquad
\|\mathcal M_y^{-1}\ell\|_r
\le\frac{\|\ell\|_r}{2\pi(1-r)}.
\tag{23}
$$

The second physical energy derivative is multiplication by $(2\pi y)^2$, with the analogous uniform bound. These statements are exact at finite $a$. They do not depend on a Gaussian limit, on grid separation, or on estimating a reflected primary as negligible.

## Remaining frame question

On the core $E=a(1+\rho z)$, $J=\rho aw$, the feature (20) is $e^{-\lambda uz+i\lambda\xi w}$. Use the same carved constant-density reserve on $M+1$ actual integer spin rows and the $(M+1)$-node energy Gauss rule as in the critical-grid note, where $M=\lfloor\varepsilon a\rfloor$ and $\varepsilon\ll\rho$. The physical disc can be chosen sufficiently small that this replacement has an analytic exponential margin as well. Indeed its Gauss remainder on that disc is bounded by a polynomial factor times

$$
e^{C\rho r a}
\left(\frac{C\rho r}{\varepsilon}\right)^{2\varepsilon a}.
$$

For fixed positive $\rho,\varepsilon$, shrinking $r$ makes the decay rate larger than any prescribed fixed source margin. The original periodization and cutoff margin persists when the disc is shrunk. This leaves a positive remainder and the reserve lower weights already supplied by the actual density. A sufficient missing estimate for this reserve is

$$
\sum_lq_l\,|\ell K_{E_l,J_l}|^2
\ge e^{-\chi a}\,\|\ell\|_r^2
\quad\text{for every }\ell\in\mathscr D_a,
\tag{24}
$$

where $q_l\ge e^{-(\sigma+o(1))a}$ and the losses $\chi,\sigma$ can be made small enough compared with the fixed positive source margin by first choosing a narrow core and then a sufficiently small order-to-charge ratio. The inequality is understood on the real row space; it uses the actual finite-$a$ reflected grid (18), including its jet multiplicities and exact relations.

To see why this is the required scale, the source residual is bounded by $e^{-\delta a}\|\ell\|_r$. If (24) held, its norm in the dual of the reserve Gram would be at most $e^{-(\delta-\chi/2)a}$. The minimum reserve mass would then bound each relative weight correction by $e^{-[\delta-(\chi+\sigma)/2+o(1)]a}$. The operator lemma transfers the same control to physical energy motion, while the source and rounding columns are exponentially small in the same analytic dual norm. On the core the columns and their first two physical energy derivatives have analytic norm at most $e^{C\rho r a}$, and the total normalized thermal mass is bounded. Choosing $\chi,\sigma$ and $\rho r$ sufficiently below the source and rounding rates supplies positivity and the usual contraction. Thus no additional reflected-term approximation is needed after such a frame estimate.

For the thermal reflected union, the single-variable divided-difference construction above proves the needed control. For the general angular grid, neither boundedness of (18) nor its convergence to $(u,\xi)\mapsto(-u,-\xi)$ proves (24) when the order grows linearly. An $O(a^{-1/2})$ perturbation estimate is much larger than an exponentially small least Gram eigenvalue. Enlarging to the Cartesian product of all reflected coordinate values can require $O(pq)$ distinct values in each coordinate and loses the linear-order budget.

The result proved within this note is the arbitrary-collision thermal theorem (1)–(16). Equations (18)–(24) give a finite-charge angular reduction and an exact, uniformly invertible energy operator. The reflected-union frame (24), and the stronger fixed-physical-rectangle theorem, are proved in the companion [polynomial frame note](self-dual-grid-frame.md).
