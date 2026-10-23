# Polynomial frame for a reflected physical grid

Date: 2026-10-24. Status: exact finite-charge proof of the frame left open in [self-dual critical grid](self-dual-critical-grid.md), and hence of the full growing angular endpoint. The proof in fact allows a fixed sufficiently small physical rectangle around $i$, so bounded critical coordinates are unnecessary. The argument uses an explicit double-Cauchy polynomial interpolant on the union of a Cartesian jet scheme and its exact rational reflection. No separation, resultant, or perturbation bound for its least singular value is used. This is a finite-information obstruction, not a modular spectrum construction. New deductions await separate review.

The [entry](../ENTRY.md) was read in full. The positive measure, reserve construction, and integer correction are those of the [linear critical-grid theorem](linear-critical-grid-witness.md), with reflection handled by exact transform matching as in the endpoint note. The new ingredient is the uniform interpolation lemma below.

## Physical grid theorem

Fix $0<\kappa<1$. There are constants $r_0,\eta,c,L>0$ such that, for every sufficiently large real $a$, every physical grid

$$
\tau_{ij}=\sqrt{s_j}+i(1+b_i),
\quad
b_i\in[-r_0,r_0],
\quad
0=s_0\le\cdots\le s_q\le r_0^2,
\quad
p+2q\le\eta a,
\tag{1}
$$

has an exact finite positive integer witness for all its real and imaginary crossing rows, with the Newton–Hermite interpretation at every collision. The zero imaginary row at $s=0$ is omitted. The vacuum multiplicity is one. One protected scalar of multiplicity one has $E=\kappa a$; every other primary lies in $[\kappa_1a,La]$ for a fixed $\kappa<\kappa_1<1$, with integer spin and $|J|\le E$. There are $O(a^3)$ support pairs. Only reserved energies near $E=a$, $J=0$ move in the final correction, by at most $e^{-ca}$.

All constants are uniform in the positions and collisions in (1). In particular, this includes every bounded critical grid $b_i=u_i/\sqrt a$, $s_j=\widehat s_j/a$ for sufficiently large $a$, and permits scaled extents growing proportionally to $\sqrt a$ as long as the physical rectangle is respected. The earlier thermal endpoint theorem gives the stronger $O(a)$ scalar support for its bounded critical thermal grids.

## Polynomial generator

Use physical local coordinates $v=y-1$, $x=\operatorname{Re}\tau$, and put

$$
D(x,v)=(1+v)^2+x^2,
\qquad
R_v=\frac{-v-v^2-x^2}{D},
\qquad
R_x=-\frac{x}{D}.
\tag{2}
$$

This is the exact $S$ involution near $(0,0)$. Let

$$
P(v)=\prod_{i=0}^{p-1}(v-b_i),
\qquad
Q(x)=x\prod_{j=1}^{q}(x^2-s_j),
\quad m=\deg Q=2q+1.
\tag{3}
$$

Repeated factors encode the full Cartesian Hermite scheme. At zero, $Q$ has the odd multiplicity corresponding to the even angular derivatives and the odd derivatives after division by $x$. Imposing the full transform jet for the scheme $(P,Q)$ is sufficient for the selected angular rows; harmless extra rows may be retained.

Factor $Q(x)=\prod_{k=1}^{m}(x-c_k)$ with repeated real roots. Clear the reflection denominators:

$$
P_R(x,v)=D^pP(R_v)
=\prod_i[-v-v^2-x^2-b_iD],
$$

$$
Q_R(x,v)=D^mQ(R_x)
=\prod_k[-x-c_kD].
\tag{4}
$$

Define

$$
A(x,v)=Q(x)Q_R(x,v),
\qquad
B(x,v)=P(v)P_R(x,v).
\tag{5}
$$

Their total degrees satisfy $\deg A\le3m$ and $\deg B\le3p$. Both polynomials belong to the original jet ideal $(P,Q)$ and to its reflected ideal $(P_R,Q_R)$. Consequently every original or reflected jet distribution annihilates every analytic multiple of $A$ and $B$. This remains true at intersections and arbitrary collisions: membership in both ideals is enough, and no decomposition by individual points is required.

Fix $0<R\le1/20$ and take $r_0=R/100$. Then every $|b_i|,|c_k|\le R/100$, independently of their number and separation. On the two boundary faces,

$$
|A(x,v)|\ge(R/2)^{2m}
\quad (|x|=R,\ |v|\le R),
$$

$$
|B(x,v)|\ge(R/2)^{2p}
\quad (|v|=R,\ |x|\le R).
\tag{6}
$$

For example, on the $v$ face a reflected thermal factor has modulus at least

$$
R-2R^2-\frac R{100}(1+2R+2R^2)>R/2.
$$

On the $x$ face a reflected angular factor has modulus at least $R-(R/100)(1+2R+2R^2)>R/2$. The original factors satisfy the same weaker bound.

Let $\|\cdot\|_{\mathrm{coef},1}$ denote the sum of absolute polynomial coefficients in scaled variables. The product formulas also give

$$
\left\|\frac{A(Rz_1,Rz_2)}{R^{2m}}\right\|_{\mathrm{coef},1}
\le4^m,
\qquad
\left\|\frac{B(Rz_1,Rz_2)}{R^{2p}}\right\|_{\mathrm{coef},1}
\le4^p.
\tag{7}
$$

Indeed each original or reflected factor has scaled coefficient sum at most $2R$. These bounds use products of factors and remain uniform when roots collide.

## Double-Cauchy interpolation lemma

Suppose two polynomials $A,B$ satisfy (6). For every holomorphic $f$ on the bidisc $\mathbb D_{2R}^2$, there is a polynomial $\Pi_f$ of total degree at most

$$
d_*:=\deg A+\deg B-2\le3(p+m)-2
\tag{8}
$$

such that, on $\mathbb D_R^2$,

$$
f-\Pi_f\in(A,B)\mathcal O(\mathbb D_R^2),
\qquad
\|\Pi_f(Rz_1,Rz_2)\|_{\mathrm{coef},1}
\le C^{p+m}\|f\|_{\mathbb D_{2R}^2},
\tag{9}
$$

where an absolute constant $C$, for example $256$, suffices under (7). The statement uses the supremum norm for bounded $f$; unbounded $f$ may simply be omitted when taking the dual norm below.

Here is an explicit proof. Write $z=(x,v)$, $\zeta=(\zeta_x,\zeta_v)$ and $F_1=A,F_2=B$. Define polynomial divided differences

$$
H_{i1}(\zeta,z)
=\frac{F_i(\zeta_x,\zeta_v)-F_i(x,\zeta_v)}{\zeta_x-x},
\qquad
H_{i2}(\zeta,z)
=\frac{F_i(x,\zeta_v)-F_i(x,v)}{\zeta_v-v}.
\tag{10}
$$

They are polynomials even when a denominator vanishes. Set

$$
\Pi_f(z)=\frac1{(2\pi i)^2}
\oint_{|\zeta_x|=R}\oint_{|\zeta_v|=R}
\frac{f(\zeta)\det H(\zeta,z)}{A(\zeta)B(\zeta)}
\,d\zeta_v\,d\zeta_x.
\tag{11}
$$

The denominator has no zero on the product contour by (6). Its dependence on $z$ is polynomial, and the degree bound in (8) follows from (10).

Put $s=\zeta_x-x$. From $F_i(\zeta)-F_i(z)=H_{i1}s+H_{i2}(\zeta_v-v)$, one obtains the exact identity

$$
\frac{\det H}{A(\zeta)B(\zeta)}
=\frac{H_{22}}{B(\zeta)s}
-\frac{H_{12}}{A(\zeta)s}
-A(z)\frac{H_{22}}{A(\zeta)B(\zeta)s}
+B(z)\frac{H_{12}}{A(\zeta)B(\zeta)s}.
\tag{12}
$$

The second term integrates to zero in $\zeta_v$: by (6), its denominator $A(\zeta_x,\zeta_v)$ has no zero in the whole $v$ disc when $|\zeta_x|=R$. For the first term, integrate in $\zeta_x$ first. The corresponding assertion for $B$ in (6) gives

$$
\frac1{2\pi i}\oint_{|\zeta_v|=R}
f(x,\zeta_v)
\frac{B(x,\zeta_v)-B(x,v)}{B(x,\zeta_v)(\zeta_v-v)}
\,d\zeta_v
=f(x,v)-B(x,v)\,h_f(x,v),
\tag{13}
$$

where $h_f$ is analytic on $\mathbb D_R^2$. The last two terms of (12), after integration, are analytic multiples of $A(z)$ and $B(z)$. Their analyticity follows directly from the contour separation. This proves the ideal membership in (9), including all jet orders.

For the coefficient bound, scale the contours to radius one and divide $A,B$ by $R^{2m},R^{2p}$, respectively. Polynomial divided differences increase the coefficient sum by at most the degree. Thus the numerator coefficient sum is at most $18mp\,4^{p+m}$, whereas the product denominator on the contour has modulus at least $4^{-(p+m)}$. The normalized contour lengths contribute one. Hence

$$
\|\Pi_f(Rz)\|_{\mathrm{coef},1}
\le18mp\,16^{p+m}\|f\|_{\mathbb D_{2R}^2}
\le256^{p+m}\|f\|_{\mathbb D_{2R}^2}.
\tag{14}
$$

This proves the lemma by one-variable Cauchy formulas only. It contains no division by a root difference or a resultant.

## Dual coefficient estimate

Let $\mathscr D_a$ be the sum of the original and reflected jet-distribution spaces, modulo their exact relations, as in the endpoint reduction. Its support lies in $\mathbb D_R^2$: the original support lies in the smaller rectangle of radius $R/100$, and (2) keeps its reflected support in the disc of radius $R$. Define $\|\ell\|_{2R}$ as its dual norm on bounded holomorphic functions on $\mathbb D_{2R}^2$.

Since $\ell$ annihilates analytic multiples of both $A$ and $B$, (9) gives

$$
\boxed{
\|\ell\|_{2R}
\le C^{p+m}
\max_{\alpha+\beta\le d_*}
\left|\ell\!\left[(v/R)^\alpha(x/R)^\beta\right]\right|.}
\tag{15}
$$

There is no node-separation loss. The estimate holds even on the larger local dual space annihilating $(A,B)$, so additional common zeros of those two generators are harmless.

Complexifying the real observation rows is convenient for (15). Restriction back to the physical real row space is exact: pairing $x$ and $-x$ represents real and imaginary evaluation rows, and the reflected scheme preserves that pairing. On this real row space the primary core features and all weight corrections below are real.

## Actual integer-spin frame

On a small core use $E=a(1+\rho z)$, $J=\rho aw$, and the normalized primary column

$$
K_{E,J}(x,v)=e^{-2\pi\rho a v z+2\pi i\rho a xw}.
\tag{16}
$$

For $F_\ell(z,w)=\ell K_{E,J}$, its Taylor coefficient is

$$
[z^\alpha w^\beta]F_\ell
=\frac{(-2\pi\rho a)^\alpha(2\pi i\rho a)^\beta}{\alpha!\beta!}
\ell[v^\alpha x^\beta].
\tag{17}
$$

If $d_*\le2\pi\rho Ra$, then the factor $(2\pi\rho Ra)^{\alpha+\beta}/(\alpha!\beta!)$ is at least one through degree $d_*$. Consequently (15) implies

$$
\max_{\alpha+\beta\le d_*}
|[z^\alpha w^\beta]F_\ell|
\ge C^{-(p+m)}\|\ell\|_{2R}.
\tag{18}
$$

Choose $M=\lfloor\varepsilon a\rfloor$ and $d_*<M$. Truncate $F_\ell$ to degree $M$ in each core variable. The exponential Taylor remainder on $|z|,|w|\le1$, bounded first on the physical bidisc and then by the dual norm, is at most

$$
\|F_\ell-F_\ell^{[M]}\|_{[-1,1]^2}
\le\|\ell\|_{2R}
\exp(C_1\rho Ra)
\left(\frac{C_1\rho R}{\varepsilon}\right)^{\varepsilon a},
\tag{19}
$$

up to a fixed prefactor, for an absolute $C_1$. This estimate is in the actual distribution norm, so arbitrary near-cancellations between original and reflected rows do not weaken it.

Use the carved constant thermal density from the exact periodized measure, on $M+1$ distinct actual integer spin rows in $|w|\le1/2$, and its $(M+1)$-node Gauss energy rule in $|z|\le1/2$. For $\varepsilon\ll\rho$ the integer rows have the required separated normalized grid. The reserved weights and the tensor polynomial inverse satisfy

$$
q_l\ge\operatorname{poly}(a)^{-1}e^{-\sigma a},
\qquad \sigma=C_2\rho^2,
\qquad
\|\text{polynomial evaluation inverse}\|
\le\operatorname{poly}(M)C_0^M.
\tag{20}
$$

These are estimates on the actual density and actual integer rows, established in the critical-grid note. They do not use a limiting Gaussian quadrature.

Take $R$ sufficiently small that (19) is smaller than the sampled value forced by (18) and (20). Then some reserved node satisfies

$$
|F_\ell(z_l,w_l)|
\ge\operatorname{poly}(a)^{-1}
e^{-[\varepsilon\log C_0+(p+m)a^{-1}\log C]a}
\|\ell\|_{2R}.
\tag{21}
$$

It follows that

$$
\boxed{
\sum_lq_l|\ell K_{E_l,J_l}|^2
\ge e^{-(\chi+o(1))a}\|\ell\|_{2R}^2,
\quad
\chi=\sigma+2\varepsilon\log C_0+2\eta_0\log C,}
\tag{22}
$$

provided $p+m\le\eta_0a$ and $3\eta_0<\min(\varepsilon,2\pi\rho R)$. This is the frame inequality sought in the endpoint note, including every collision and exact relation.

The parameter order is consistent. First choose the cutoffs and a positive source margin $\delta_0$ at the self-dual point. Choose $\rho>0$ so that the core is allowed and $\sigma$ is small compared with $\delta_0$. Next choose $\varepsilon\ll\rho$ with $\varepsilon\log C_0$ small. Choose $R>0$ so small that the decay rate in (19) exceeds $2\delta_0$; the source margin persists on the smaller physical bidisc. Finally choose $\eta_0\ll\min(\varepsilon,\rho R)$ with $\eta_0\log C$ small. Every parameter is a positive constant independent of $a$ and the nodes. Absorbing the extra one in $p+m=p+2q+1$ gives (1) with a slightly smaller $\eta$.

## Exact positive and integer completion

Match the nonvacuum transform to the exact $S$-vacuum transform on the original and reflected jet schemes. This is the sufficient transform system of the endpoint note. The cut positive integer-spin periodization differs from that target by $e^{-\delta_0a}$ in the physical analytic norm. Both vacuum null factors and all spin rows are retained in that estimate. Adding the protected scalar preserves a positive exponential source margin.

Carving and replacing the reserve also has such a margin. On $\mathbb D_{2R}^2$, the Gauss error is bounded by the analogue of (19) with degree $2M$, so the chosen $R$ makes it smaller than $e^{-2\delta_0a}$. The remainder measure remains positive.

The frame (22) gives a positive exact weight correction. In detail, a source residual bounded by $e^{-\delta_0a}\|\ell\|_{2R}$ has Gram-dual norm at most $e^{-(\delta_0-\chi/2+o(1))a}$. The minimum weight in (20) then bounds every relative weight correction by

$$
e^{-[\delta_0-(\chi+\sigma)/2+o(1)]a}.
\tag{23}
$$

Choose the small parameters so that this decays. Compress the positive remainder separately in each of the $O(a)$ integer spin rows, preserving the $O(a^2)$ exact transform features and thermal mass. This gives $O(a^3)$ atoms and preserves the actual physical support. The normalized thermal mass remains bounded.

Round all physical counts except the protected unit. On a sufficiently small physical bidisc, every normalized unit column on $[\kappa_1a,La]$, $|J|\le E$, is bounded by $e^{-\zeta a}$ for some fixed $\zeta>0$. Hence the rounding residual has analytic-dual norm at most $e^{-(\zeta+o(1))a}$; the polynomial support count is absorbed in the $o(1)$ term.

The endpoint energy-operator lemma is exact on this jet space: physical energy differentiation replaces $\ell$ by $f\mapsto\ell[-2\pi(1+v)f]$, whose inverse has norm at most $[2\pi(1-2R)]^{-1}$. Thus (22) and (20) give a physical energy right inverse of maximum norm

$$
\exp\left(\left[\frac{\chi+\sigma}{2}+o(1)\right]a\right).
\tag{24}
$$

Rounded reserve masses retain the same lower bound up to a constant. The summed second derivative, in the same analytic residual norm, is at most $e^{C_3\rho Ra}$ times a bounded thermal mass. Therefore the inverse-function contraction applies once

$$
\chi+\sigma+C_3\rho R<\zeta.
\tag{25}
$$

The parameter choices already allow (25). The exact movements are at most $e^{-ca}$ for some $c>0$, so the protected gap, spin cone, positive counts, and reserve separation persist. The transform matches at both schemes, and hence every requested crossing row in (1) vanishes exactly. This proves the theorem.

## Scope

The new lemma controls an algebraic union by an explicit polynomial of degree $O(p+q)$ with uniformly bounded interpolation cost. It supplies the previously missing endpoint frame; the fixed-grid Gaussian limit and the below-self-dual reflected exponential margin are unnecessary here. Only the fixed physical root bound is used, so the theorem covers a small fixed rectangle rather than merely a shrinking critical-scale grid.

The conclusion remains finite-information feasibility. No fixed-charge limit satisfying every modular equation is constructed. The constants are not optimized, and neither the sharp integral asymptotic gap nor equality with the positive-real gap is settled.
