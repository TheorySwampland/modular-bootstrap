# Quantitative integer interior for a growing angular family

Date: 2026-10-23. Status: exact vacuum-one finite integer witnesses are constructed for growing families of physical evaluations with arbitrary real angular coordinates in a reduced strip. A finite spin quadrature supplies explicit positive weights and a uniformly conditioned character Gram matrix, without rational denominators or a common residue period. The witnesses retain the complete vacuum, a protected unit gap atom and every selected complex crossing equation. They also fill a polynomial-sized neighborhood of the vacuum-normalized source and use an exponentially small fraction of a strictly hotter thermal budget. These are finite observation results, not fully modular spectra or a determination of the gap slope.

The [entry](../ENTRY.md) was read in full. The preceding [continuous integer semigroup theorem](continuous-integer-semigroup.md) gives qualitative interior at fixed charge and saturation after multiplying the vacuum source. The present construction instead controls actual $a\to\infty$ with vacuum multiplicity one. It treats a different observation family from the [growing rational-cusp witness](growing-cusp-integer-witness.md); it does not claim to subsume that family. New deductions await separate review.

## Observation family

Fix $\tau_0>0$ and $0<\kappa\le1$. At charge $a$, choose $N=N(a)$ distinct heights

$$
\tau_0\le t_j\le1,\qquad 1\le j\le N.
\tag{1}
$$

At each height choose $m_j$ distinct angles $x_{j,l}\in(0,1/2)$ and include the thermal point $it_j$. All nonthermal points satisfy

$$
x_{j,l}^2+t_j^2\le1-\eta,
\qquad t_j^2\le1-\eta,
\qquad \eta=\eta(a)>0.
\tag{2}
$$

The second inequality is required also for a block containing only its thermal point. Thus the evaluations stay inside the unit circle by the stated, possibly shrinking margin. Negative angles give conjugate equations and need not be separately listed. No rationality or Diophantine hypothesis is imposed on the positive angles.

Let $r_j=1+2m_j$ be the number of real response coordinates in block $j$: one thermal real part, and both real and imaginary parts at every nonzero angle. Put

$$
r=\max_j r_j,\qquad d=\sum_jr_j,
\qquad \Lambda_j=\{0,\pm x_{j,1},\ldots,\pm x_{j,m_j}\}\pmod1.
\tag{3}
$$

All members of $\Lambda_j$ are distinct. Define

$$
\delta_{\chi,j}=
\min_{\lambda\ne\lambda'\in\Lambda_j}
|\sin\pi(\lambda-\lambda')|,
\qquad
L_j=\left\lceil\frac{32r_j}{\delta_{\chi,j}}\right\rceil,
\qquad L=\max_jL_j.
\tag{4}
$$

For a thermal-only block set $\delta_{\chi,j}=1$. Let $\delta_t$ be the minimum separation of distinct heights and $\delta_x$ the minimum nonzero angle. A minimum over an empty set is set to one. Finally put

$$
\chi=\min\{\delta_t^2,\eta,\delta_x^2\}.
\tag{5}
$$

The growing-family conditions are

$$
\boxed{L\le a/2,
\qquad \frac{a\chi}{\log(2NLr)}\longrightarrow\infty.}
\tag{6}
$$

These conditions keep the temperatures bounded away from zero, pay for close angular characters through actual spin length, and retain both reflected-height and angular-source separation. The argument below is uniform under (1)–(6).

## Exact statement

For every sufficiently large real $a$, there is a finite positive integer measure $\mu_a$ on

$$
\Omega_{\kappa a}=\{(E,J):E\ge\max(\kappa a,|J|),\ J\in\mathbb Z\}
\tag{7}
$$

with the following properties:

* It contains a protected unit scalar at $(E,J)=(\kappa a,0)$.
* Every other atom has $E>a+1/2$ and $0\le J<L$.
* It uses at most $\sum_jL_j+1\le NL+1$ distinct pairs.
* It matches the full complex $S$-crossing equation at every selected point, including the added thermal points.
* Its energy movements from the packet centers defined below are $O_{\tau_0}(NLr e^{-4\pi a})$.

In particular, the gap is exactly $\kappa a$ and all selected equations have their vacuum-one source. The measure need not be parity symmetric; no parity assumption is used. Integer spins make its character sum exactly $T$-invariant. Finite support gives local finiteness and every required thermal summability condition.

The theorem also has a quantitative neighborhood form. Normalize every row at height $t_j$ by

$$
A_j=t_j^{-1/2}e^{2\pi a/t_j}.
\tag{8}
$$

There is a constant $c_{\tau_0}>0$ such that every real source vector in the infinity-norm cube of radius $c_{\tau_0}/r$ around the complete normalized vacuum source has such a finite integer realization, retaining the protected atom. Both real and imaginary coordinates are included in this cube. The perturbed vectors are finite moment targets, not claims about a different modular vacuum.

## Complete primary and vacuum row

For a point $z=x+it$ inside the unit circle, write

$$
s=\frac{t}{x^2+t^2}>t,
\qquad x'=-\frac{x}{x^2+t^2}.
\tag{9}
$$

Its primary crossing response is

$$
K_z(E,J)=\sqrt t\,e^{-2\pi tE+2\pi ixJ}
-\sqrt s\,e^{-2\pi sE+2\pi ix'J}.
\tag{10}
$$

Put

$$
H(x,u)=1-2e^{-2\pi u}\cos(2\pi x)+e^{-4\pi u}.
\tag{11}
$$

The complete vacuum crossing value is the real number

$$
V_z=\sqrt t\,e^{2\pi at}H(x,t)
-\sqrt s\,e^{2\pi as}H(x',s).
\tag{12}
$$

It is exactly the signed quartet of virtual primary columns at $(-a,0)$, $(1-a,\pm1)$ and $(2-a,0)$. Thus neither null term is omitted. The target is $\int K_z\,d\mu_a=-V_z$, with imaginary target zero.

At $x=0$, dividing by $A_t=t^{-1/2}e^{2\pi a/t}$ gives

$$
-V_{it}/A_t=H_t+O_{\tau_0}(e^{-2\pi a\eta}),
\qquad H_t=(1-e^{-2\pi/t})^2\ge H_1>0.
\tag{13}
$$

For $x\ne0$,

$$
-V_z/A_t=
\sqrt{ts}\,e^{-2\pi a(1/t-s)}H(x',s)
-t\,e^{-2\pi a(1/t-t)}H(x,t),
\tag{14}
$$

where

$$
1/t-s=\frac{x^2}{t(t^2+x^2)}\ge x^2,
\qquad 1/t-t\ge\eta.
\tag{15}
$$

Every nonthermal normalized target is consequently $O_{\tau_0}(e^{-2\pi a\chi})$. Its imaginary coordinate is exactly zero. The protected scalar's normalized response is $O_{\tau_0}(e^{-2\pi(1+\kappa)a})$, since $\kappa t+1/t\ge1+\kappa$ for $t\le1$ and $\kappa\le1$.

## Positive spin quadrature

Fix one block and suppress $j$. For $J=0,\ldots,L-1$, use the real character vector

$$
\phi(J)=(1,\cos2\pi x_1J,\sin2\pi x_1J,\ldots,
\cos2\pi x_mJ,\sin2\pi x_mJ)^T.
\tag{16}
$$

For every noninteger frequency $\alpha$ appearing as a difference of distinct members of $\Lambda$,

$$
\left|\frac1L\sum_{J=0}^{L-1}e^{2\pi i\alpha J}\right|
\le\frac1{L|\sin\pi\alpha|}
\le\varepsilon:=\frac1{L\delta_\chi}.
\tag{17}
$$

The product identities for sine and cosine therefore show that the Gram matrix

$$
G=\frac1L\sum_J\phi(J)\phi(J)^T,
\qquad \Gamma=\operatorname{diag}(1,1/2,\ldots,1/2)
\tag{18}
$$

satisfies $\|G-\Gamma\|_\infty\le r\varepsilon\le1/32$. Hence it is positive definite and

$$
\|G^{-1}\|_\infty\le3.
\tag{19}
$$

Let $e_0=(1,0,\ldots,0)^T$ and set

$$
p_J=\frac1L\phi(J)^TG^{-1}e_0.
\tag{20}
$$

Then

$$
\sum_Jp_J\phi(J)=e_0,
\qquad \frac1{2L}\le p_J\le\frac3{2L}.
\tag{21}
$$

For positivity, write $G^{-1}e_0-e_0=-G^{-1}(Ge_0-e_0)$. The last vector before multiplication has every nonconstant coordinate bounded by $\varepsilon$ and its constant coordinate zero. Thus $|\phi(J)^T(G^{-1}e_0-e_0)|\le3r\varepsilon\le3/32$. This proves (21) with room to spare.

For any desired moment increment $v\in\mathbb R^r$, its distributed right inverse is

$$
\ell_J(v)=\frac1L\phi(J)^TG^{-1}v,
\qquad
\sum_J\phi(J)\ell_J(v)=v,
\qquad
|\ell_J(v)|\le\frac{3r}{L}\|v\|_\infty.
\tag{22}
$$

It also has the useful exact quadratic identity

$$
L\sum_J\ell_J(u)\ell_J(v)=u^TG^{-1}v.
\tag{23}
$$

This finite integer-spin quadrature is the quantitative reserve. It needs no exact cancellation by integer multiplicities: its positive real weights are solved first, and integer rounding is repaired through energy motion later. No common denominator or residue-ring symmetry is required.

## Positive real packet and uniform separation

At height $t_j$, put all its spin nodes initially at

$$
E_j=a/t_j^2+1,
\qquad D_j=t_j^{-1}e^{4\pi a/t_j+2\pi t_j}.
\tag{24}
$$

Their physical real multiplicities will be $D_jw_j(J)$. The baseline normalized weights are

$$
w_j^0(J)=H_{t_j}p_{j,J}.
\tag{25}
$$

Their direct normalized moments at their own height are exactly $H_{t_j}e_0$. More generally, the direct contribution of packet $j$ to a target row at height $t_i$ has scalar prefactor

$$
\frac{t_i}{t_j}e^{2\pi(t_j-t_i)}
\exp\left[-\frac{2\pi a(t_i-t_j)^2}{t_it_j^2}\right].
\tag{26}
$$

It equals one on the diagonal and is $O_{\tau_0}(e^{-2\pi a\delta_t^2})$ between distinct heights.

For a reflected target term with height $s_i=t_i/(x_i^2+t_i^2)$, its leading normalized exponent is $2\pi a$ times

$$
\begin{aligned}
2/t_j-s_i/t_j^2-1/t_i
&=-s_i(1/t_j-1/s_i)^2+1/s_i-1/t_i\\
&=-s_i(1/t_j-1/s_i)^2
-\frac{1-t_i^2-x_i^2}{t_i}
\le-\eta.
\end{aligned}
\tag{27}
$$

All remaining prefactors are bounded in terms of $\tau_0$. This controls every reflected coupling, including those between different heights. It does not rely on a rational angular relation.

Add corrections $w_j=w_j^0+\ell_j(v_j)$. Equations (22), (26) and (27) put the full normalized real response system in the form

$$
(I+\mathcal E_a)v=f_a,
\qquad
\|\mathcal E_a\|_\infty\le C_{\tau_0}d e^{-2\pi a\chi},
\qquad
\|f_a\|_\infty\le C_{\tau_0}N e^{-2\pi a\chi}.
\tag{28}
$$

The source $f_a$ includes the full vacuum discrepancy (13)–(15), all baseline off-diagonal and reflected terms, and subtraction of the protected unit scalar. Its latter contribution is smaller than the displayed bound. The factor $d$ in the operator bound pays for the total variations of all distributed right inverses, rather than assuming exact interblock orthogonality.

Condition (6) makes the matrix error tend to zero and gives $r\|f_a\|_\infty\to0$. Hence the exact real solution has

$$
\frac{H_1}{4L_j}\le w_j(J)\le\frac{C_{\tau_0}}{L_j}.
\tag{29}
$$

The same conclusion holds if an arbitrary normalized target perturbation of norm at most $c_{\tau_0}/r$ is added to $f_a$, for a sufficiently small fixed $c_{\tau_0}>0$. Indeed, $\|(I+\mathcal E_a)^{-1}\|_\infty\le2$ eventually, and (22) bounds its weight change by $6r\|f_a+\delta\|_\infty/L_j$. The constants in (29) can be chosen uniformly over that entire cube.

## Integer count and nonlinear correction

Round each physical weight independently to its nearest integer:

$$
n_{j,J}=\operatorname{round}(D_jw_j(J)).
\tag{30}
$$

The integers are positive for large $a$, uniformly under (6) and (29). The protected unit is left unchanged. Each one-copy direct normalized response at a packet node is bounded by

$$
C_{\tau_0}\exp\left[-2\pi a\left(t_i/t_j^2+1/t_i\right)\right]
\le C_{\tau_0}e^{-4\pi a},
\tag{31}
$$

using $t_i/t_j^2+1/t_i\ge2/t_j\ge2$. A reflected response has no larger exponential factor. The complete normalized rounding residual thus obeys

$$
\epsilon_a\le C_{\tau_0}NL e^{-4\pi a}.
\tag{32}
$$

Introduce new correction variables $u_j\in\mathbb R^{r_j}$ and move each rounded atom by

$$
\Delta_j(J;u_j)=
-\frac{\ell_{j,J}(u_j)}{2\pi t_jw_j(J)}.
\tag{33}
$$

Equation (29) implies $|\Delta_j(J;u_j)|\le C_{\tau_0}r\|u_j\|_\infty$. On a ball $\|u\|_\infty\le c'_{\tau_0}/r$, every physical movement is at most $1/4$.

Before integer rounding, the derivative of an own-block direct response is exactly the identity by (22). Rounding changes the ratios $n_{j,J}/(D_jw_j(J))$ by $O_{\tau_0}(L e^{-4\pi a})$. Equations (26)–(27) control all other derivatives. Thus the exact rounded Jacobian satisfies

$$
\|D\mathcal R_a(0)-I\|_\infty
\le C_{\tau_0}\left[d e^{-2\pi a\chi}+rL e^{-4\pi a}\right]
\longrightarrow0.
\tag{34}
$$

The nonlinear curvature is also controlled. By (23), symmetry of $G^{-1}$ and (19),

$$
\sum_J\frac{|\ell_{j,J}(u)\ell_{j,J}(v)|}{w_j(J)}
\le C_{\tau_0}r_j\|u\|_\infty\|v\|_\infty.
\tag{35}
$$

This follows by weighted Cauchy–Schwarz and $w_j\ge H_1/(4L_j)$. It bounds the own-block Hessian after differentiating the exponential response twice. Cross-height and reflected terms retain their factors in (26)–(27); movements bounded by $1/4$ multiply them only by constants depending on $\tau_0$. Consequently, throughout the stated ball,

$$
\|D^2\mathcal R_a\|_{\infty,\infty\to\infty}
\le C_{\tau_0}\left[r+d e^{-2\pi a\chi}\right]
\le C'_{\tau_0}r.
\tag{36}
$$

This estimate retains curvature from the entire growing spin packet; pointwise bounding each direction separately is unnecessary.

Equations (32), (34) and (36) give a contraction on a ball of radius $4\epsilon_a$ for sufficiently large $a$. Indeed the inverse Jacobian has norm at most two, $r\epsilon_a\to0$, and this ball lies inside the admissible ball in (33). It produces an exact zero with

$$
\|u_a\|_\infty\le4\epsilon_a,
\qquad
\max_{j,J}|\Delta_j(J;u_a)|
\le C_{\tau_0}NLr e^{-4\pi a}\longrightarrow0.
\tag{37}
$$

All nonprotected energies remain above $a+1/2$. Also $J<L\le a/2$, so the physical cone is preserved with room to spare. Multiplicities remain positive integers because only energies move. The same estimates are uniform over the source cube following (29), proving the neighborhood statement as well as the exact vacuum-source theorem.

## Hotter thermal cost and quantitative interior

Choose a fixed $t_c$ with $0<t_c<\tau_0$ and define the positive hotter cost

$$
h_c(E)=e^{-2\pi t_cE}-t_c^{-1}e^{-2\pi E/t_c},
\tag{38}
$$

which is positive on $E\ge\kappa a$ for large $a$. Its complete vacuum budget is

$$
B_c=t_c^{-1}e^{2\pi a/t_c}(1-e^{-2\pi/t_c})^2
-e^{2\pi at_c}(1-e^{-2\pi t_c})^2.
\tag{39}
$$

Every selected response divided by $h_c$ tends to zero uniformly on the full spin cone. No thermal tail is omitted in this comparison.

The witnesses above use only a small fraction of this budget. Define

$$
\omega_c=\frac{(1-t_c/\tau_0)^2}{t_c}>0.
\tag{40}
$$

The total multiplicity in packet $j$ is $O_{\tau_0}(D_j)$, uniformly over the normalized source cube. Since $h_c(E)\le e^{-2\pi t_cE}$ and all its movements are bounded, the cost of this packet divided by $B_c$ is at most a fixed multiple of

$$
\exp\left[2\pi a\left(2/t_j-t_c/t_j^2-1/t_c\right)\right]
=\exp\left[-\frac{2\pi a(1-t_c/t_j)^2}{t_c}\right]
\le e^{-2\pi a\omega_c}.
\tag{41}
$$

The protected unit costs a ratio $O(e^{-2\pi a(1/t_c+t_c\kappa)})$, which is smaller. Integer rounding and the small movements only change the fixed prefactor. Therefore every target in the same cube has an exact finite integer witness satisfying

$$
\boxed{\int h_c\,d\mu_a
\le C_{\tau_0,t_c}N e^{-2\pi a\omega_c}B_c.}
\tag{42}
$$

In the vacuum-normalized response coordinates $\bar k_i=k_i/A_i$ and $\bar b_i=b_i/A_i$, the integer cost-cap image at the right side of (42) contains

$$
\boxed{\{z:\|z-\bar b\|_\infty\le c_{\tau_0}/r\}.}
\tag{43}
$$

This is an actual quantitative interior estimate, including the imaginary coordinates, rather than the qualitative large-spin uniqueness argument of the preceding note. Its radius is stated in the explicitly normalized response coordinates, not in an arbitrary coordinate system.

In particular the real optimum for the unnormalized exact source obeys

$$
H_{\mathbb R}(b)\le C_{\tau_0,t_c}N e^{-2\pi a\omega_c}B_c,
\qquad
B_c-H_{\mathbb R}(b)
\ge\left[1-C_{\tau_0,t_c}N e^{-2\pi a\omega_c}\right]B_c.
\tag{44}
$$

Condition (6) makes the bracket tend to one. Thus this concrete family has near-full hotter-cost slack as well as an affordable exact integer reserve. The proof does not need to assume that an actual full positive-real modular spectrum exists at the proposed gap.

If exact equality with the hotter thermal crossing row is desired, include $it_c$ as one additional thermal-only block and apply the main theorem with a smaller fixed lower temperature bound. Then $\int h_c\,d\mu_a=B_c$ holds exactly. The cheaper witness (42) instead serves the capped relaxation used by periodic-cut completeness.

## A concrete growing grid

Fix compact intervals $0<\tau_0<T<1$ and $0<x_-<x_+<1/2$ with $T^2+x_+^2<1$. Take

$$
N\asymp a^\sigma,
\qquad m_j\asymp a^\rho,
\qquad 0<\sigma<1/2,
\quad0<\rho<1/2,
\tag{45}
$$

with height separation comparable to $a^{-\sigma}$ and angular separation comparable to $a^{-\rho}$ inside those intervals. An irrational common angular offset may be used, so every angular coordinate can be irrational. Then $\delta_{\chi,j}\gtrsim a^{-\rho}$, $L=O(a^{2\rho})$, and (6) holds. The number of response coordinates is $O(a^{\rho+\sigma})$, while the number of constructed support pairs is $O(a^{2\rho+\sigma})$.

The exponents $\rho$ and $\sigma$ are independently below one half in this example. No least common multiple enters. This does not extend the rational-cusp theorem to every parameter regime: the present points obey a strip condition and an explicit unit-circle margin, while the cusp theorem organizes different modular pairs through denominator periodicity. Both leave denser observations, other boundary layers and growing jet orders outside their proved ranges.

## Consequence and remaining objective

The exact integer witness itself defeats every valid arithmetic postprocessing of the selected finite responses and the hotter cost cap. In particular, if a subadditive periodic function satisfies $\Pi(k(x))\le h_c(x)$ on the complete physical domain, then applying it to the witness gives $\Pi(b)\le B_c$. The same conclusion holds for joint lattice cuts or other valid integer inequalities using only these selected equations and cost. The additional cost-slack estimate diagnoses the geometry; it is not a stronger exclusion statement than existence of the integer witness.

The response family is allowed to grow and to contain irrational angular evaluations, and the source is the actual vacuum-one source at the same charge. Nevertheless only finitely many modular equations are imposed at each $a$. The example at $\kappa=1$ has primary dimension gap $\Delta_1=2a$, with asymptotic slope $1/6$, so it cannot be a fully modular spectrum in the target class. Taking more observations as charge grows does not supply an all-level construction at any fixed charge or in a fixed bounded charge window.

The new result replaces the previous qualitative reserve premise by explicit spin conditioning, normalized interior radius and integer cost control for a concrete growing physical family. A certificate that exploits integrality must leave this saturated family or violate one of its quantitative separation regimes. A construction proving a new spectral slope still needs control of all remaining modular equations.
