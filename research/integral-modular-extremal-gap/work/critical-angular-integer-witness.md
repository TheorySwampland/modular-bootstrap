# Integer witness through critical angular and thermal coalescence

Date: 2026-10-23. Status: a positive Gaussian moment problem gives exact vacuum-one integer witnesses at the joint $a^{-1/2}$ angular and temperature scale. At any fixed base height below one, a fixed finite grid may move and collide arbitrarily in its bounded scaled coordinates; Newton–Hermite coordinates retain uniform control even for exponentially close nodes. Exact collisions include finite confluent jets. A separate theorem treats fixed noncolliding critical paths through the self-dual point, including the case where both primary crossing terms survive. These remain finite observation witnesses, not fully modular spectra or a new gap slope.

The [entry](../ENTRY.md) was read in full. The [separated angular witness](physical-interior-large-charge.md) suppresses nonthermal vacuum targets and requires $a\delta_t^2,a\delta_x^2\to\infty$ sufficiently fast. Those hypotheses fail in the layer studied here. The Gaussian limit below retains the nonzero angular source and the coupling of coalescing temperatures. All finite-charge corrections use the exact full vacuum. New deductions await separate review.

## Critical grid below the self-dual height

Fix $0<t<1$, $U,X<\infty$, positive integers $p$ and $q+1$, and a protected gap parameter

$$
0<\kappa<t^{-2}.
\tag{1}
$$

At each large real charge $a$, take ordered scaled thermal nodes $u_0(a),\ldots,u_{p-1}(a)\in[-U,U]$ and ordered squared angular nodes

$$
s_0=0\le s_1(a)\le\cdots\le s_q(a)\le X^2.
\tag{2}
$$

For distinct nodes, the selected physical points are

$$
\tau_{ij,a}=\frac{\sqrt{s_j(a)}}{\sqrt a}
+i\left(t+\frac{u_i(a)}{\sqrt a}\right).
\tag{3}
$$

Both real and imaginary crossing equations are retained, with the identically zero imaginary row at $s_0=0$ omitted. Repeated nodes have the Newton–Hermite interpretation specified below. Thus the total number of real equations is the fixed number

$$
d=p(2q+1).
\tag{4}
$$

**Critical-grid theorem.** Uniformly over all nodes in (2)–(3), including arbitrary collisions, every sufficiently large $a$ admits a finite positive integer witness for these equations and their complete vacuum-one source. It has a protected unit scalar at $(\kappa a,0)$; all other energies are $a/t^2+O(\sqrt a)$ and all spins are $O(\sqrt a)$. Its number of support pairs is bounded independently of $a$ and of the node configuration. The final energy correction is

$$
O\left(e^{-4\pi a/t+C\sqrt a}\right),
\tag{5}
$$

with constants depending only on the fixed data. No minimum separation is imposed on the scaled nodes. In particular, they may approach each other faster than any power or exponential in $a$.

The gap condition (1) is the natural strict margin for this packet: its energies fluctuate on both sides of $a/t^2$ by $O(\sqrt a)$. The number of grid points and the resulting derivative orders remain fixed. This theorem does not assert uniformity when $p$ or $q$ grows.

## Exact row and Gaussian normalization

For real scaled parameters $(u,\xi)$ put

$$
y=t+u/\sqrt a,\qquad x=\xi/\sqrt a,
\qquad y'=\frac{y}{x^2+y^2},\qquad x'=-\frac{x}{x^2+y^2}.
\tag{6}
$$

The primary response and full vacuum are

$$
K_a(E,J;u,\xi)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y'}\,e^{-2\pi y'E+2\pi ix'J},
\tag{7}
$$

$$
V_a(u,\xi)=\sqrt y\,e^{2\pi ay}H(x,y)
-\sqrt{y'}\,e^{2\pi ay'}H(x',y'),
\qquad H(x,v)=1-2e^{-2\pi v}\cos(2\pi x)+e^{-4\pi v}.
\tag{8}
$$

Thus $V_a$ includes both level-one nulls and the level-two term. Its imaginary part is zero. Define

$$
A_a(u)=t^{-1/2}\exp\left(\frac{2\pi a}{t}
-\frac{2\pi u\sqrt a}{t^2}\right),
\quad \Psi_a=K_a/A_a(u),
\quad b_a=-V_a/A_a(u).
\tag{9}
$$

For a prospective Gaussian node $(z,w)\in\mathbb R^2$, set

$$
E_a(z)=a/t^2+\sqrt a\,z,
\qquad J_a(w)=\operatorname{round}(\sqrt a\,w),
\qquad
D_a(z)=t^{-1}e^{4\pi a/t+2\pi t\sqrt a\,z}.
\tag{10}
$$

The direct normalized packet term has the exact expression

$$
\frac{D_a(z)\sqrt y\,e^{-2\pi yE_a(z)+2\pi ixJ_a(w)}}{A_a(u)}
=\sqrt{1+\frac{u}{t\sqrt a}}\,
e^{-2\pi uz+2\pi i\xi J_a(w)/\sqrt a}.
\tag{11}
$$

Its limit is the Fourier–Laplace feature

$$
f_{u,\xi}(z,w)=e^{-2\pi uz+2\pi i\xi w}.
\tag{12}
$$

The reflected packet term is $O(e^{-c_ta+C\sqrt a})$ on bounded node and parameter sets for some $c_t>0$. Its leading exponent is

$$
2\pi a(1/t-1/t^3)=-2\pi a(1-t^2)/t^3<0.
\tag{13}
$$

The complete source uses

$$
y'=\frac1t-\frac{u}{t^2\sqrt a}
+\frac{u^2-\xi^2}{t^3a}+O(a^{-3/2}).
\tag{14}
$$

Its surviving limit is therefore

$$
b_a(u,\xi)
=H_t e^{2\pi(u^2-\xi^2)/t^3}+O(a^{-1/2}),
\qquad H_t=(1-e^{-2\pi/t})^2>0.
\tag{15}
$$

The direct vacuum term is exponentially smaller because $t<1$. All estimates in (11)–(15) hold analytically on fixed complex neighborhoods of the bounded real parameter ranges, with the square-root branch continued from positive heights. For large $a$, $x^2+y^2$ stays away from zero there.

Let $Z,W$ be independent centered Gaussians of variance

$$
\sigma_t^2=\frac1{\pi t^3}.
\tag{16}
$$

Then

$$
\mathbb E\,e^{-2\pi uZ+2\pi i\xi W}
=e^{2\pi(u^2-\xi^2)/t^3}.
\tag{17}
$$

Thus the nonnegligible limiting vacuum vector is exactly $H_t$ times a positive two-variable Gaussian moment vector. The angular and thermal deviations are coupled through this joint moment problem; neither is discarded.

## Newton–Hermite coordinate at a collision

To keep all real and imaginary information, use the analytic even and odd functions

$$
R_a(u,s)=\frac{\Psi_a(u,\sqrt s)+\Psi_a(u,-\sqrt s)}2,
\qquad
I_a(u,s)=\frac{\Psi_a(u,\sqrt s)-\Psi_a(u,-\sqrt s)}{2i\sqrt s}.
\tag{18}
$$

The apparent singularity in $I_a$ at zero is removable. For physical real $s$, these are $\operatorname{Re}\Psi_a$ and $\operatorname{Im}\Psi_a/\sqrt s$. Their sources are $b_a(u,\sqrt s)$ and zero. Evenness removes the square-root ambiguity in their analytic continuation as functions of $s$.

Write $[v_0,\ldots,v_k]F$ for the divided difference, with repeated nodes interpreted as Hermite derivatives divided by factorials. Take divided differences in $u$ at $u_0,\ldots,u_\alpha$, $0\le\alpha<p$. For $R_a$, take divided differences in $s$ at $s_0,\ldots,s_\beta$, $0\le\beta\le q$. For $I_a$, use $s_1,\ldots,s_{\beta+1}$, $0\le\beta<q$.

For distinct nodes, this is an invertible real row transformation of the equations at (3). Repeated thermal nodes impose the corresponding temperature jets. Repeated positive angular nodes impose angular jets after the harmless changes $s=\xi^2$ and $I=\operatorname{Im}\Psi/\xi$. Repetitions at zero give the even angular derivatives in $R$ and the odd derivatives in $I$. These are finite physical jets. Differentiating the scalar normalization (9) only adds lower-order rows, so the normalized and physical Hermite systems are equivalent after the corresponding triangular transformation.

Let $\theta$ denote the full ordered node configuration. The limiting real feature vector $F_\theta(z,w)\in\mathbb R^d$ consists of products of

$$
T_\alpha(z)=[u_0,\ldots,u_\alpha]e^{-2\pi uz},
\tag{19}
$$

with

$$
C_\beta(w)=[s_0,\ldots,s_\beta]\cos(2\pi\sqrt s\,w),
\qquad
S_\beta(w)=[s_1,\ldots,s_{\beta+1}]
\frac{\sin(2\pi\sqrt s\,w)}{\sqrt s}.
\tag{20}
$$

The complete limiting source is

$$
b_\theta^{(0)}=H_t\,\mathbb E F_\theta(Z,W).
\tag{21}
$$

The limit is uniform through collisions. On a fixed contour enclosing the allowed nodes,

$$
[v_0,\ldots,v_k]F
=\frac1{2\pi i}\oint
\frac{F(\zeta)}{\prod_{j=0}^k(\zeta-v_j)}\,d\zeta.
\tag{22}
$$

The contour can be kept a fixed distance from every node. Applying this formula in both variables to (11)–(15) gives $O(a^{-1/2})$ errors uniformly in $\theta$, without inverse powers of the node separation. It also applies to the first two physical energy derivatives of the packet response. This is why exponentially close observations do not amplify the error estimate.

## A uniform positive Gaussian quadrature

The functions in (19)–(20) remain independent at every configuration, including a completely confluent one. Their Taylor leading terms are

$$
T_\alpha(z)=\frac{(-2\pi z)^\alpha}{\alpha!}+O(z^{\alpha+1}),
\quad
C_\beta(w)=\frac{(-1)^\beta(2\pi w)^{2\beta}}{(2\beta)!}
+O(w^{2\beta+2}),
\tag{23}
$$

$$
S_\beta(w)=\frac{(-1)^\beta(2\pi w)^{2\beta+1}}{(2\beta+1)!}
+O(w^{2\beta+3}).
\tag{24}
$$

A divided difference of order $k$ kills monomials of degree below $k$ and sends the degree-$k$ monomial to one, proving these formulas independently of the node positions. Triangularity first proves independence in each variable; the products then give independence of the full vector.

For Gaussian measure $\gamma_t$ from (16), the Gram matrix

$$
G_\theta=\int F_\theta F_\theta^T\,d\gamma_t
\tag{25}
$$

is positive definite. The parameter set of ordered node multisets is compact. Formula (22) bounds the features by $Ce^{C(|z|+|w|)}$ times a fixed polynomial, uniformly in that set. Dominated convergence consequently makes (25) continuous, and its least eigenvalue has a strictly positive uniform lower bound.

There are finitely many fixed nodes $(z_l,w_l)$ and weights $c_l(\theta)$, uniformly bounded above and below by positive constants, such that

$$
\sum_l c_l(\theta)F_\theta(z_l,w_l)
=H_t\mathbb E F_\theta(Z,W),
\tag{26}
$$

and their weighted Gram matrices are uniformly positive definite. Here is a constructive existence argument that keeps positivity explicit. Truncate the Gaussian to a sufficiently large fixed box and approximate its integral there by a sufficiently fine positive finite mesh with weights $\rho_l$. Gaussian tail decay dominates both the feature growth and its maximum on the box, so the truncation and mesh errors can be made small enough simultaneously for all first and second feature moments. The resulting discrete Gram $G_\theta^0=\sum_l\rho_lF_lF_l^T$ stays uniformly invertible. If $e_\theta=\mathbb EF_\theta-\sum_l\rho_lF_l$, adjust the weights by

$$
\rho_l\longmapsto
\rho_l\left[1+F_l^T(G_\theta^0)^{-1}e_\theta\right].
\tag{27}
$$

This realizes the first moments exactly. Choose the truncation and mesh so that the displayed bracket lies between $1/2$ and $3/2$ uniformly, and multiply by $H_t$. The finite node set is fixed thereafter, proving (26). This argument also gives a uniform positive reserve for a sufficiently small fixed perturbation of the target vector.

The constants need not be numerically favorable. They depend only on the fixed grid size and compact scaled ranges, rather than on the separation of the observation nodes or on an unknown modular input.

## Exact finite-charge weight and integer correction

Use the fixed quadrature nodes in (10), rounding only their spins. Let $M_{a,\theta,l}$ be the exact Newton–Hermite response column of one physical primary at that node, multiplied by $D_a(z_l)$. Equations (11)–(22) give, uniformly in $\theta$,

$$
M_{a,\theta,l}=F_\theta(z_l,w_l)+O(a^{-1/2}),
\quad
D_a(z_l)\partial_E M^{\rm unit}_{a,\theta,l}
=-2\pi tF_\theta(z_l,w_l)+O(a^{-1/2}),
\tag{28}
$$

and the analogous second-energy-derivative limit is $(2\pi t)^2F_\theta+O(a^{-1/2})$. In (28), $M^{\rm unit}$ denotes the response without its fixed packet multiplicity scale. The scale $D_a(z_l)$ is held fixed while differentiating or moving the physical energy.

The exact vacuum target differs from (21) by $O(a^{-1/2})$. Subtract the protected unit scalar's exact response first. It is bounded by

$$
\exp[-2\pi(\kappa t+t^{-1})a+O(\sqrt a)]
\tag{29}
$$

in all the Newton–Hermite coordinates, by the same contour estimate. The uniformly positive quadrature Gram now supplies a bounded right inverse of the exact finite-charge matrix. It changes the weights to

$$
c_l(a,\theta)=c_l(\theta)+O(a^{-1/2})>0
\tag{30}
$$

so that physical multiplicities $D_a(z_l)c_l(a,\theta)$, together with the protected unit, solve the complete selected equations exactly. This step uses (8), not merely its Gaussian limit.

Round those multiplicities to positive integers. Since there are finitely many nodes and $D_a(z_l)=e^{4\pi a/t+O(\sqrt a)}$, the resulting complete residual is

$$
\epsilon_a=O(e^{-4\pi a/t+C\sqrt a})
\tag{31}
$$

uniformly in the configurations. Divided differences do not add a separation loss: the unit response columns are $D_a(z_l)^{-1}$ times the uniformly bounded columns in (28).

To correct the residual, let

$$
\mathcal G_\theta=\sum_l c_l(\theta)F_lF_l^T
\tag{32}
$$

and move each rounded group by the linear direction

$$
\Delta_l(v)=-\frac1{2\pi t}F_l^T\mathcal G_\theta^{-1}v.
\tag{33}
$$

Its normalized response Jacobian tends uniformly to the identity by (28) and (32). Integer rounding changes this limit only by $O(e^{-4\pi a/t+C\sqrt a})$. The second derivatives are uniformly bounded on a fixed displacement ball: the finite node set, positive weights, Gaussian Gram inverse and both physical temperatures are uniformly bounded. The inverse-function contraction therefore has an exact zero with $\|v\|=O(\epsilon_a)$ and $\Delta_l=O(\epsilon_a)$, proving (5).

All energies remain $a/t^2+O(\sqrt a)>\kappa a$, and $|J_l|=O(\sqrt a)$ preserves the physical cone. The protected unit fixes the exact gap. The same argument, using the reserve after (27), fills a fixed positive-radius cube around the exact source in the normalized Newton–Hermite coordinates by finite integer witnesses. That radius is not asserted in the unconditioned raw evaluation coordinates.

## Self-dual critical path

A separate finite-family result reaches the base height $t=1$, where (13) no longer discards the reflected term. Fix finitely many parameters $(u_i,\xi_i)$, with $\xi_i\ge0$, and take

$$
\tau_{i,a}=\xi_i/\sqrt a+i(1+u_i/\sqrt a),
\qquad 0<\kappa<1.
\tag{34}
$$

Drop $(u_i,\xi_i)=(0,0)$, whose evaluation at $i$ has zero crossing column. Assume the remaining pairs $(|u_i|,\xi_i)$ are distinct. This condition excludes two different paths with coincident leading Gaussian features; no confluent assertion for those collisions is made here.

Use the exact primary and vacuum formulas (6)–(8) with $t=1$, and packet nodes and scales

$$
E=a+\sqrt a\,z,
\qquad J=\operatorname{round}(\sqrt a\,w),
\qquad D_a(z)=e^{4\pi a+2\pi\sqrt a\,z}.
\tag{35}
$$

For $u<0$ take the exact row normalization

$$
A_a=\sqrt y\,e^{2\pi a(2-y)}.
\tag{36}
$$

The direct primary term dominates, giving limiting feature $e^{-2\pi uz+2\pi i\xi w}$. Its source tends to $H_1e^{2\pi(u^2-\xi^2)}$ because $a(y+y'-2)=u^2-\xi^2+O(a^{-1/2})$.

For $u>0$ use the exact signed normalization

$$
A_a=-\sqrt{y'}\,e^{2\pi a(2-y')}.
\tag{37}
$$

The reflected primary term dominates. Its feature tends to $e^{2\pi uz-2\pi i\xi w}$, while the source again tends to $H_1e^{2\pi(u^2-\xi^2)}$. The exact identity

$$
\frac{-V_a}{A_a}
=\sqrt{y/y'}\,e^{2\pi a(y+y'-2)}H(x,y)
-e^{4\pi a(y'-1)}H(x',y')
\tag{38}
$$

retains both vacuum terms and shows the claimed limit. In (36)–(38), the nondominant term is exponentially small in $\sqrt a$ for each fixed nonzero $u$; the remaining expansion error is $O(a^{-1/2})$.

For $u=0$, $\xi>0$, both primary terms survive. Division by $e^{2\pi a}$ gives

$$
\frac{D_aK_a}{e^{2\pi a}}
\longrightarrow e^{2\pi i\xi w}
-e^{2\pi\xi^2}e^{-2\pi i\xi w},
\qquad
\frac{-V_a}{e^{2\pi a}}
\longrightarrow H_1(e^{-2\pi\xi^2}-1).
\tag{39}
$$

Normalize the real and imaginary rows separately by

$$
e^{2\pi a}(1-e^{2\pi\xi^2}),
\qquad e^{2\pi a}(1+e^{2\pi\xi^2}),
\tag{40}
$$

respectively. Their features become $\cos(2\pi\xi w)$ and $\sin(2\pi\xi w)$, with sources $H_1e^{-2\pi\xi^2}$ and zero. Dropping either primary term before this step would give the wrong limiting equation.

All these targets are $H_1$ times Gaussian moments of independent $Z,W$ with variance $1/\pi$. After sign changes of imaginary rows, their features are

$$
e^{2\pi pz}\cos(2\pi qw),\qquad
e^{2\pi pz}\sin(2\pi qw),
\qquad p=|u|,\quad q=\xi,
\tag{41}
$$

omitting the sine row for $q=0$. Distinct exponent pairs make these features independent under the stated noncollision condition. The positive finite Gaussian quadrature argument, exact $O(a^{-1/2})$ finite-charge weight correction, and integer energy correction above apply again. Both temperatures tend to one, so the derivative columns tend to $-2\pi$ times the weighted feature columns even in (39), where both terms survive.

This proves an exact positive finite integer witness for (34), with protected gap $\kappa a$, energies $a+O(\sqrt a)$, spins $O(\sqrt a)$, and final energy movement $O(e^{-4\pi a+C\sqrt a})$. The self-dual result does not cover coalescing oriented pairs, growing family size or growing jet order.

## Hotter cost and scope

For the below-self-dual grid choose any fixed $0<t_c<t$. The complete hotter cost and budget are

$$
h_c(E)=e^{-2\pi t_cE}-t_c^{-1}e^{-2\pi E/t_c},
\qquad
B_c=t_c^{-1}e^{2\pi a/t_c}(1-e^{-2\pi/t_c})^2
-e^{2\pi at_c}(1-e^{-2\pi t_c})^2.
\tag{42}
$$

They retain the full vacuum and have $h_c>0$ on the allowed gap for large $a$. Every finite critical response, including the fixed Hermite derivatives, satisfies $k/h_c\to0$ on the whole spin cone. The witnesses have

$$
\boxed{\frac{\int h_c\,d\mu_a}{B_c}
\le\exp\left[-\frac{2\pi(1-t_c/t)^2}{t_c}a+O(\sqrt a)\right].}
\tag{43}
$$

Indeed their counts are $e^{4\pi a/t+O(\sqrt a)}$ and their energies are $a/t^2+O(\sqrt a)$. The protected scalar contributes a smaller exponential ratio. For the self-dual theorem the same formula holds with $t=1$. Thus all valid arithmetic cuts using the selected equations and this hotter cost cap pass: exact integer feasibility is already available.

The critical-grid theorem allows nonnegligible angular vacuum targets, temperature gaps $O(a^{-1/2})$, arbitrary faster collisions within a fixed grid, and finite confluent jets. The separate self-dual theorem handles a surviving reflected primary term. These mechanisms lie outside the separation assumptions of the preceding growing angular theorem.

The resulting character sums are finite, integral, physically supported and $T$-invariant. They solve only the selected finite collection of $S$ equations. Neither the grid size nor the jet order is allowed to tend to infinity in the uniform collision argument. Consequently there is no all-level compactness conclusion, no higher-gap modular spectrum and no change to the physical gap bracket. A successful asymptotic certificate must use observation growth or a boundary regime beyond these finite critical packets.
