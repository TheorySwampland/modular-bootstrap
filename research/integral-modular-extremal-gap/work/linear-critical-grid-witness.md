# Integer witness for a linearly growing critical grid

Date: 2026-10-23. Status: exact vacuum-one integer feasibility persists for a critical angular and thermal grid whose confluent orders grow linearly with charge. The grid can collide arbitrarily within its bounded scaled coordinates. The proof uses the exact positive periodized vacuum density and a growing polynomial reserve; it does not extrapolate a fixed-dimensional Gaussian limit. These finite witnesses do not give a modular spectrum or alter the physical gap bracket.

The [entry](../ENTRY.md) was read in full. This develops the observation-growth opening in [critical angular integer witness](critical-angular-integer-witness.md). The earlier [linear self-dual jet](linear-jet.md) concerns one jet at $i$, while the present theorem concerns a growing grid around any fixed $it$ below $i$, with arbitrary critical-scale positions and collisions. The source and reserve estimates are adapted from the exact periodized density used in that earlier construction. New deductions await separate review.

## Growing grid theorem

Fix

$$
0<t<1,\qquad U,X<\infty,\qquad 0<\kappa<t^{-2}.
\tag{1}
$$

There are constants $\eta,c,L>0$, depending only on these fixed data, with the following property. At each sufficiently large real $a$, choose integers $p\ge1$, $q\ge0$ with

$$
\boxed{p+2q\le\eta a.}
\tag{2}
$$

Choose arbitrary ordered node multisets

$$
u_0,\ldots,u_{p-1}\in[-U,U],\qquad
0=s_0\le s_1\le\cdots\le s_q\le X^2.
\tag{3}
$$

For distinct nodes, impose the real and imaginary $S$-crossing equations at

$$
\tau_{ij,a}=\frac{\sqrt{s_j}}{\sqrt a}
+i\left(t+\frac{u_i}{\sqrt a}\right).
\tag{4}
$$

The zero imaginary row at $s_0=0$ is omitted. Repeated nodes mean the corresponding Newton–Hermite conditions: thermal divided differences in $u$; angular divided differences of the even row in $s$; and angular divided differences of the odd row divided by $\sqrt s$. This includes the appropriate physical angular derivatives at zero. There are

$$
d=p(2q+1)=O(a^2)
\tag{5}
$$

real equations, including confluent multiplicities.

**Theorem.** Every such observation system has an exact finite positive integer witness with vacuum multiplicity one. It has one protected scalar of multiplicity one at $E=\kappa a$, every other energy in $[\kappa_1a,La]$ for a fixed $\kappa<\kappa_1<t^{-2}$, integer spins satisfying $|J|\le E$, and $O(a^3)$ distinct primary weight pairs. The final energy correction is at most $e^{-ca}$ and moves only reserved nodes near $E=a/t^2$, $J=0$.

The constants are uniform in all node positions and collisions allowed by (3). They are not optimized. In particular, the theorem covers $p$ and $q$ each proportional to $a$, not only fixed grids or separated temperature counts of order below $\sqrt a$. It does not cover a base height approaching one with $a$, growing $U$ or $X$, or order beyond (2).

## Exact positive reference and exponential source margin

Use the exact integer-spin reference density from the linear-jet construction,

$$
\rho_a(E,J)=\frac12w_a((E+J)/2)w_a((E-J)/2),\qquad E>|J|,
$$

$$
w_a(Z)=\sqrt2 Z^{-1/2}
\left[\cosh(2\pi\sqrt{2aZ})
-\cosh(2\pi\sqrt{2(a-2)Z})\right].
\tag{6}
$$

It is positive for sufficiently large $a$. Its transform is the absolutely convergent periodization

$$
P_{\rho_a}(v_+,v_-)
=\sum_{n\in\mathbb Z}W_a(v_+-2\pi in)W_a(v_-+2\pi in),
$$

$$
W_a(v)=\sqrt{2\pi/v}\,e^{2\pi^2a/v}(1-e^{-4\pi^2/v}),
\qquad v_\pm=2\pi(y\mp ix).
\tag{7}
$$

The $n=0$ term is exactly the $S$ image of the complete canonical vacuum transform. Both vacuum null factors are present in (6)–(7).

Choose $\kappa<\kappa_1<t^{-2}$, and then a sufficiently large fixed $L>t^{-2}$. Retain only $\kappa_1a\le E\le La$. Denote this positive measure by $\rho_a^{\mathrm{cut}}$. Its allowed spin rows are the actual integers with $|J|\le La$.

Put $x=\xi/\sqrt a$, $y=t+u/\sqrt a$ and normalize crossing rows by

$$
A_a(u)=\sqrt y\,
\exp\left(\frac{2\pi a}{t}-\frac{2\pi u\sqrt a}{t^2}\right).
\tag{8}
$$

For some fixed $r,\delta>0$, the normalized crossing residual of the vacuum plus $\rho_a^{\mathrm{cut}}$ is bounded by

$$
\exp[-\delta a]
\tag{9}
$$

on the complex parameter domain $|u|\le r\sqrt a$, $|\xi|\le r\sqrt a$, after decreasing $\delta$ to absorb polynomial factors. Here and below the physical formulas are analytically continued in $x,y$ near $(0,t)$; all square roots are continued from positive heights.

The positive exponential margins needed for (9) can be checked before taking this neighborhood. At its center, the nonzero periodization images in (7) have strictly smaller exponent than $2\pi a/t$. The omitted lower interval has relative saddle loss

$$
2\pi t(\sqrt{\kappa_1}-t^{-1})^2a>0,
\tag{10}
$$

and the upper interval has the analogous loss at $L$, with a strictly decreasing tail exponent. The direct vacuum and the reference's reflected thermal value have exponent at most $2\pi at$, strictly below $2\pi a/t$. The null prefactors in (7) make the image sum absolutely summable. These strict inequalities survive a sufficiently small fixed complex neighborhood. The global bound $\sum_J\rho_a(E,J)\le C(E+1)^2e^{4\pi\sqrt{aE}}$ controls both truncated tails there, including every spin. This proves (9), rather than assuming a Gaussian approximation for a growing number of derivatives.

## Normalized confluent feature

Choose a small fixed core width $\rho>0$ and put

$$
z=\frac{E/a-t^{-2}}\rho,\qquad w=\frac{J}{\rho a},\qquad
\lambda=2\pi\rho\sqrt a.
\tag{11}
$$

Use the normalized thermal measure

$$
d\sigma_a=e^{-2\pi a/t}e^{-2\pi tE}\,d\rho_a^{\mathrm{cut}}.
\tag{12}
$$

The direct part of a normalized primary column, multiplied by the inverse weight in (12), is exactly $e^{-\lambda uz+i\lambda\xi w}$. The normalization (8) was chosen to remove the otherwise harmless square-root factor exactly.

Rescale the Newton–Hermite rows as follows:

$$
T_\alpha(z)=\frac{\alpha!}{(-\lambda)^\alpha}
[u_0,\ldots,u_\alpha]e^{-\lambda uz},\qquad 0\le\alpha<p,
\tag{13}
$$

$$
C_\beta(w)=\frac{(2\beta)!}{(-1)^\beta\lambda^{2\beta}}
[s_0,\ldots,s_\beta]\cos(\lambda\sqrt s\,w),
\qquad 0\le\beta\le q,
\tag{14}
$$

$$
S_\beta(w)=\frac{(2\beta+1)!}{(-1)^\beta\lambda^{2\beta+1}}
[s_1,\ldots,s_{\beta+1}]
\frac{\sin(\lambda\sqrt s\,w)}{\sqrt s},
\qquad 0\le\beta<q.
\tag{15}
$$

Let $F$ be the vector of their thermal-angular products. These row transformations are invertible for distinct nodes and have the stated confluent meaning at collisions. Their leading core monomials are $z^\alpha w^{2\beta}$ and $z^\alpha w^{2\beta+1}$.

Two quantitative facts replace the fixed-dimensional Gaussian Gram argument.

### Taylor inversion without a separation loss

For complete homogeneous symmetric polynomials $h_j$,

$$
T_\alpha(z)=\sum_{k\ge\alpha}
\frac{\alpha!}{k!}(-\lambda)^{k-\alpha}
h_{k-\alpha}(u_0,\ldots,u_\alpha)z^k.
\tag{16}
$$

The lower triangular complete-homogeneous matrix is inverted by the elementary symmetric matrix:

$$
v_\alpha=\sum_{k\le\alpha}(-1)^{\alpha-k}
e_{\alpha-k}(u_0,\ldots,u_{\alpha-1})d_k.
\tag{17}
$$

This is the coefficient identity between monomials and Newton polynomials; it remains valid with repeated nodes. Including the factorial and $\lambda$ scalings in (16), its maximum-row-sum inverse norm is at most

$$
\sum_{l\ge0}\frac{(\lambda U)^l}{l!}=e^{\lambda U}.
\tag{18}
$$

The even angular matrix has the same identity with $(2k)!$, $\lambda^{2k}$ and nodes $s_j$. Its inverse row sum is at most $e^{\lambda X}$. Indeed

$$
\binom{\beta}{l}\frac{(2\beta-2l)!}{(2\beta)!}
\le\frac1{(2l)!}.
\tag{19}
$$

For the odd matrix replace both even factorials by the corresponding odd factorials; the same inequality holds. Therefore the tensor coefficient map from a combination of the $F$ rows to its Taylor coefficients through degrees $(p-1,2q)$ has inverse norm at most

$$
e^{\lambda(U+X)}=e^{O(\sqrt a)},
\tag{20}
$$

uniformly in the growing orders and every collision. No minimum node spacing appears.

### Polynomial approximation on the core

On $|z|,|w|\le1$, the same coefficient formulas give

$$
|T_\alpha(z)|\le |z|^\alpha e^{\lambda U|z|},\qquad
|C_\beta(w)|\le |w|^{2\beta}e^{\lambda X|w|},
$$

$$
|S_\beta(w)|\le |w|^{2\beta+1}e^{\lambda X|w|}.
\tag{21}
$$

For example $|h_l(u_0,\ldots,u_\alpha)|\le\binom{\alpha+l}{l}U^l$, which cancels the factorial ratio in (16). The angular bound follows from $\binom{\beta+l}{l}\le\binom{2\beta+2l}{2l}$. These estimates also bound the Taylor tails.

Take $M=\lfloor\varepsilon a\rfloor$ for a sufficiently small fixed $\varepsilon>0$, and require $p+2q\le\eta a$ with $\eta<\varepsilon/4$. Truncating each core variable at degree $M$ gives, for every row,

$$
\|F-F^{[M]}\|_{[-1,1]^2}
\le e^{-c_\varepsilon a\log a}.
\tag{22}
$$

Indeed the first omitted exponential-series degree is at least $M-(p+2q)$, proportional to $a$, while its argument is $O(\sqrt a)$. The elementary factorial bound in the exponential tail proves (22). Dimension factors from combining $O(a^2)$ rows are polynomial and do not change this estimate.

## Growing integer-spin reserve

For sufficiently small $\rho$, the core $|z|,|w|\le1$ lies strictly above $\kappa_1a$ and strictly inside $E>|J|$. Expansion of the actual density (6) at its thermal saddle gives

$$
\frac{d\sigma_{a,J}}{dE}\ge\frac{c_t}{a}e^{-C_t\rho^2a}
\quad (|z|,|w|\le1).
\tag{23}
$$

This bound includes the vacuum null difference: its relative cosh difference is bounded below by a positive $t$-dependent constant on this core. The entropy $2\pi(\sqrt{E/a+J/a}+\sqrt{E/a-J/a})-2\pi tE/a-2\pi/t$ has zero first derivative and bounded Hessian at $(t^{-2},0)$, which gives the quadratic loss in (23).

Select $M+1$ actual integer rows nearest a uniform grid on $|w|\le1/2$. For $\varepsilon\ll\rho$, they are distinct and have normalized separation at least a constant times $|k-l|/M$. Carve half the constant lower density in (23) on $|z|\le1/2$ from each selected row, and replace it by the $(M+1)$-node Gauss–Legendre rule on that interval. The remaining measure is positive. The reserved normalized thermal weights satisfy

$$
q_l\ge \operatorname{poly}(a)^{-1}e^{-C_t\rho^2a}.
\tag{24}
$$

The energy Gauss rule and the separated integer-row grid give a tensor polynomial evaluation inverse bounded by $\operatorname{poly}(M)C_0^M$, for an absolute constant $C_0$. This is the same Legendre-reproducing-kernel and Lagrange-spacing estimate used in the linear-jet reserve, now on the half-width interval. A fixed interval rescaling only changes $C_0$.

Combine that inverse with (20)–(22). Every coefficient vector $v\in\mathbb R^d$ has at least one reserved node with

$$
|v^TF_l|\ge
\operatorname{poly}(a)^{-1}e^{-M\log C_0-O(\sqrt a)}\|v\|_2.
\tag{25}
$$

To see this, the low Taylor rectangle of $v^TF$ has a coefficient at least $e^{-O(\sqrt a)}\|v\|_2/\sqrt d$ by (20). The polynomial inverse transfers it to a sampled value of its degree-$M$ truncation. The superexponential error (22) is smaller than that value. Thus the actual reserved feature Gram obeys

$$
G_a=\sum_lq_lF_lF_l^T\succeq
e^{-[C_t\rho^2+2\varepsilon\log C_0+o(1)]a}I.
\tag{26}
$$

This is a proved growing-order frame, not an assumption about the smallest weight of a Gaussian limiting quadrature.

## Full row error after growing divided differences

The direct-part Gauss replacement changes each $F$ moment by at most the bound in (22), because it integrates every polynomial through degree $M$ and has bounded total normalized thermal mass. Its error is therefore superexponentially small.

The reflected part of a thermal-weighted primary column is exponentially small on the core, uniformly on a sufficiently small fixed complex physical neighborhood. At its center its exponent is

$$
-\frac{2\pi(1-t^2)}{t^3}a+O(\rho a)<0.
\tag{27}
$$

The same statement holds after its first two physical energy derivatives. The new issue is the growing row transformation. For any analytic error bounded by $e^{-\delta a}$ on the neighborhood used in (9), use contours of radii $r\sqrt a$ in $u$ and $r^2a$ in $s$. The thermal row factor in (13) gives a bound

$$
e^{-\delta a+O(\sqrt a)}
\frac{\alpha!}{(2\pi\rho r a)^\alpha}.
\tag{28}
$$

The even angular factor similarly gives $(2\beta)!/(2\pi\rho r a)^{2\beta}$. For the odd row, division by $\sqrt s$ on its contour supplies the additional $(r\sqrt a)^{-1}$; its factor is $(2\beta+1)!/(2\pi\rho r a)^{2\beta+1}$. The $O(\sqrt a)$ term in (28) bounds the products of contour distances to the bounded thermal nodes. Angular contour-distance corrections are bounded at these orders.

If $\eta$ is sufficiently smaller than $\rho r$, every factorial ratio just displayed is at most one. Hence (9), (27) and their first two energy-derivative versions retain a positive exponential rate after all the growing divided differences. The complete finite-charge source, the reflected primary term, both null factors, all spin rows and the cutoff errors remain in this estimate.

Let $\delta_*>0$ be smaller than all these surviving rates. The positive measure after the reserve replacement has a complete selected-equation residual at most $e^{-\delta_*a}$ in the normalized rows. Adding the protected scalar has the same kind of bound: on a small enough complex neighborhood its normalized unit column is exponentially small, and (28) applies to it as well.

## Exact positive moment correction

The exact thermal-weighted reserve column is $F_l-R_l$, where the reflected column satisfies $\|R_l\|\le e^{-\delta_*a}$ after decreasing $\delta_*$. The direct Gram (26) supplies a right inverse for relative weight changes. The error between this right inverse and the exact one is exponentially small whenever

$$
\chi:=C_t\rho^2+2\varepsilon\log C_0<\delta_*/4.
\tag{29}
$$

The exact real weight correction then changes every reserve weight by relative size at most $e^{-(\delta_*-\chi+o(1))a}$. All reserve weights remain positive and retain (24). It solves the full selected crossing equations, including the protected atom, exactly.

There is no circular small-parameter requirement. First fix $t,\kappa_1,L$ and choose a small physical neighborhood with positive source and reflected margins. Next choose $\rho$ so that the core is admissible and $C_t\rho^2$ is sufficiently small. Then choose $\varepsilon\ll\rho$ satisfying (29), and finally choose $\eta\ll\min(\varepsilon,\rho r)$. All are positive constants independent of $a$ and the observation nodes.

Compress the remaining positive measure separately in each of its $O(a)$ spin rows by finite positive quadrature for the $d$ exact selected features and the normalized thermal mass. Finite-dimensional convex quadrature on a compact interval uses at most $d+2$ nodes per row. Keep the reserved atoms separate. The resulting exact positive real solution has $O(a^3)$ support pairs. Compression preserves the full chosen equations, the thermal mass, and the support interval; it is not a quadrature approximation.

## Integer correction at growing order

Round every nonprotected physical multiplicity to the nearest nonnegative integer and delete zero counts. The reserved physical multiplicities are exponentially large by (12) and (24), so their counts remain positive.

On a sufficiently small fixed complex neighborhood, a normalized unit primary column on the entire cone $E\ge\max(\kappa a,|J|)$ is bounded by $e^{-\zeta_0a}$ for some $\zeta_0>0$. For example, keep both effective positive thermal exponents above $t/2$ and the magnitude of (8) above a fixed multiple of $e^{\pi a/t}$. This gives $\zeta_0=\pi(t\kappa+t^{-1})$ before a further harmless rate reduction. Formula (28) retains a positive rate $\zeta$ in every selected row. There are only $O(a^3)$ rounded groups, so the complete rounding residual obeys

$$
\epsilon_a\le e^{-\zeta a}.
\tag{30}
$$

The relevant physical energy derivative has an exact triangular identity. From the divided-difference product rule,

$$
\partial_zT_\alpha
=\alpha T_{\alpha-1}-\lambda u_\alpha T_\alpha.
\tag{31}
$$

Consequently the direct energy Jacobian in the normalized feature basis is the weighted evaluation matrix followed by

$$
\mathcal L_a=-2\pi tI+\frac1{a\rho}\partial_z.
\tag{32}
$$

Its diagonal entries are $-2\pi(t+u_\alpha/\sqrt a)$ and its subdiagonal entries have magnitude at most $p/(a\rho)$. Taking $\eta/\rho$ small makes $\mathcal L_a^{-1}$ uniformly bounded. This controls derivatives of the actual confluent feature family, including arbitrarily close observations.

Equations (26) and (32) give a physical energy right inverse with maximum norm at most $e^{(\chi+o(1))a}$. Reflected columns and integer rounding perturb it by exponentially smaller quantities, so the same bound holds for the exact rounded Jacobian. The first two energy derivatives of the direct features have size $e^{O(\sqrt a)}$ on the reserve; this follows from (21) and the bounded operator in (32). The total normalized thermal weight is bounded. Therefore the Hessian after composing with that right inverse is at most $e^{(2\chi+o(1))a}$.

Shrink $\rho$ and $\varepsilon$ further, if necessary, so that also $2\chi<\zeta$. The finite-dimensional contraction then corrects (30) exactly, with physical movements

$$
\max_l|\Delta E_l|
\le e^{-(\zeta-\chi+o(1))a}\le e^{-ca}.
\tag{33}
$$

Only the reserved energies move. Their fixed proportional distance from the protected gap and the spin edge is much larger than (33). Every count remains integral and positive, the scalar unit is unchanged, and all equations in (4), including their prescribed confluent limits, hold exactly. This proves the theorem.

## Arithmetic consequence and limitation

Any valid integer-count inequality whose modular responses and majorants lie in the selected growing observation space must pass these witnesses. This includes periodic cuts and joint lattice cuts with arbitrary charge-dependent coefficients or arithmetic profiles. If additional thermal cost rows are used, they must also be included in the solved observation system before this implication is invoked.

The theorem closes a concrete regime left open by the fixed critical-grid argument: linearly growing thermal and angular confluent orders, with arbitrary collisions inside bounded critical coordinates. The proof retains exact vacuum errors and uses the actual integer-spin reference, so it is stronger than extrapolating a Gaussian Gram matrix or observing the failure of one condition-number estimate.

It remains a finite-information obstruction. Each character sum is integral, thermally summable and $T$-invariant, but it satisfies only the selected $S$ equations. No all-order fixed-charge limit is taken. The constant $\eta$ is not claimed to be sharp, and no numerical optimization of it was attempted. A family beyond this regime, an endpoint base height, growing scaled extent, or a different functional architecture may still distinguish the full integral class. The sharp asymptotic gap and its comparison with the positive-real class remain unresolved.
