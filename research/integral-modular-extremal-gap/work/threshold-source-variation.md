# Compact-source variation with one threshold constraint

The asymptotic exterior variation criterion does not require affine neutrality. The accepted full physical kernel bound already controls all continued arithmetic terms and the scalar rank term. A compact seed therefore needs only the actual threshold condition $t(\chi)=6$, together with an empty interior, a positive annulus and a strict variation budget. This enlarges the admissible source space from a number of constraints growing with the cutoff to one scalar constraint.

The resulting variation minimum has an exact dual, and its unbudgeted annulus feasibility is governed by a single inverse price. The stronger neutral optimization remains a useful explicit arithmetic-free subproblem, but failure of that subproblem is not an obstruction to this broader compact-source construction. No feasible growing-charge family or improved physical gap is claimed here.

The [entry](../ENTRY.md) was reread in full. The full kernel and threshold are the accepted ones in [Section 3](../input/paper/sections/03-local-repair.tex); the all-spin arithmetic bound is in [Appendix A](../input/paper/appendices/A-canonical-completion.tex). The exact shaped ordinary inverse is from [shaped inversion](shaped-inverse.md). The variation-to-integer argument follows [neutral exterior transfer](neutral-seed-tail.md) and [annulus floor transfer](annulus-floor-integer-transfer.md). The new optimization uses the measure separation and density realization already established in [the full neutral variation criterion](neutral-source-minimization.md), with the changed operator and constraint specified below. The deductions have not received an independent review.

## Exact completed source

Let $a>2$, $0<D<C$, and set

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)},
\qquad
\chi=M\delta_{(D,0)}+f\,d\omega,
\quad \operatorname{supp}\chi\subset\Omega_C,
\quad M\in\mathbb Z_{>0}.
\tag{TSV-1}
$$

The density $f$ is integrable in the ordinary physical measure and need not be nonnegative. There is no atom at scalar energy zero. Write $Q$ for the canonical kernel and

$$
R=Q+12g\otimes g,
\qquad g_J(E)=\mathbf1_{J=0}\sqrt E,
\qquad
t(\chi)=\sum_Jc_J\int d\chi_J,
\quad c_0=-1,\quad c_J=2d(|J|)\ (J\ne0).
\tag{TSV-2}
$$

Complete the vacuum canonically and the physical seed using the accepted $R$ completion. Their sum is exactly modular, has its original unit vacuum, and has positive-energy measure

$$
M\delta_{(D,0)}+r\,d\omega
+[t(\chi)-6]\delta_{(0,0)},
\qquad
r=f+\rho_a^{\mathrm{MWK}}+R\chi.
\tag{TSV-3}
$$

Here $R\chi$ includes the field of the protected atom. In (TSV-3), the atom at the origin is displayed separately from the positive-energy measure. The vacuum threshold is exactly $-6$, from its two scalar and two null-spin terms. Thus the single condition

$$
t(\chi)=6
\tag{TSV-4}
$$

removes the threshold. Neither the individual row masses of $v_a+\chi$ nor the scalar square-root moment of $\chi$ must vanish. A nonzero square-root moment simply retains the explicit modular constant already present in the accepted completion; its scalar continuum is part of $r$ and must satisfy the same positivity requirements as every other term.

## Full exterior estimate

Let $V=\|\chi\|_{\rm TV}$ and $M_{1/2}=\int\sqrt{E'}\,d|\chi|(E',J')$. The accepted physical-input bound, including the rank term after changing an absolute constant, gives

$$
|R_{jJ}(E,E')|
\le K\log(2+2C)\sqrt{EE'}
\quad\text{for }(E',J')\in\Omega_C,
\qquad
|R\chi(E,j)|\le K\log(2+2C)\sqrt E\,M_{1/2}.
\tag{TSV-5}
$$

The finite constant $K$ is independent of the charge, source and output spin. Also $M_{1/2}\le\sqrt{2C}\,V$. No value of a continued zeta coefficient is required to use this accepted analytic estimate.

For completeness, the vacuum's continued term is harmless in the same estimate. The cosine-minus-one part of its quartet is $Hv_a$, while the continued contribution is

$$
b_j=-2\mathbf1_{j\ne0}
\bigl[\mathcal Z_{j,1}(1/2)+\mathcal Z_{j,-1}(1/2)\bigr].
\tag{TSV-6}
$$

The accepted joint arithmetic bound gives $|b_j|\le K\sqrt{|j|}\le K\sqrt E$, uniformly in every physical output row. Its coefficient is independent of the negative input energy, so there is no hidden exponential factor in $a$. The exact denominator-one numerator remains $\rho_a^{(1)}=2D_a(E+j)D_a(E-j)$, including both vacuum null factors. With

$$
A=2\pi\sqrt a\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr),
\tag{TSV-7}
$$

the all-denominator cosine estimate in neutral exterior transfer therefore gives

$$
\boxed{
|r(E,j)-\rho_a^{(1)}(E,j)|
\le K\sqrt E\,[1+\log(2+2C)M_{1/2}]
+4(\zeta(2)-1)A^2\cosh(A/2),
\qquad (E,j)\notin\Omega_C.
}
\tag{TSV-8}
$$

The direct density vanishes in this exterior. This bound retains the full operator, including every continued row coefficient and the scalar constant. The spin-edge zeros of the leading numerator are not replaced by pointwise positivity claims.

## Asymptotic integer transfer

Fix $0<\kappa<\beta$, put $D=\kappa a$, $C=\beta a$, and assume

$$
v:=\limsup_{a\to\infty}a^{-1}\log V_a
<T_\beta:=4\pi\sqrt\beta.
\tag{TSV-9}
$$

On the shaped exterior, $A\ge T_\beta a$ and $E\le A^2/(8\pi^2a)$. Thus, for every fixed $\xi>0$ and the usual envelope $H^\xi=\xi(a+E+1)^{-10}e^A$, (TSV-8) yields

$$
\limsup_{a\to\infty}a^{-1}
\log\sup_{\Omega_{\beta a}^c}
\frac{|r-\rho_a^{(1)}|}{H^\xi}
\le\max\{v-T_\beta,-T_\beta/2\}<0.
\tag{TSV-10}
$$

All polynomial and logarithmic factors are absorbed uniformly over the full unbounded energy and spin range, exactly as in the neutral exterior proof. On the compact annulus, its finite physical reference volume, $A\le T_\beta a$, and (TSV-5) similarly give

$$
\|r\,d\omega\|_{{\rm TV},\,\Omega_C\setminus\Omega_D}
\le e^{(T_\beta+o(1))a}.
\tag{TSV-11}
$$

The direct part contributes at most $V_a$. This supplies the cell-mass upper budget without a separate pointwise upper estimate for $f$.

At the proposed ratios $\kappa=.15$, $\beta=.36$, suppose an unbounded charge family obeys (TSV-1), (TSV-4), (TSV-9), and

$$
r=0\quad\text{on the strict shaped interior},
\qquad
r\ge\vartheta\rho_a^{(1)}
\quad\text{on }\Omega_C\setminus\Omega_D,
\quad \vartheta>0\text{ fixed}.
\tag{TSV-12}
$$

Equations (TSV-10)--(TSV-11) give precisely the exterior and mass hypotheses used by annulus floor integer transfer. Its signed edge-cell designs and summable complete repairs produce actual integral spectra with the same protected first atom. Consequently this broader compact-source family would imply $\gamma_{\mathbb Z}\ge23/240$. No individual row-mass or square-root condition enters that implication. The missing family is not supplied by the exterior estimate.

## One-constraint variation minimum

For the following fixed-charge measure problem, assume $C>1/2$ and use the same compact row space $K$ and annulus $X$ as in the neutral variation criterion, excluding singleton outer rows. Let $\nu=M\delta_{(D,0)}$, let $F\ge0$ be a continuous annulus floor, and put

$$
d_F=\nu-\rho_a^{\mathrm{MWK}}dm+J_X(Fdm),
\qquad \mathscr P=1+\mathscr R_C.
\tag{TSV-13}
$$

The appropriate optimum is now

$$
\boxed{
\mathfrak W(F)=\inf\{\|\chi\|_{\rm TV}:
\mathscr P\chi-J_Xp=d_F,\quad t(\chi)=6,
\quad p\in\mathcal M_+(X)\}.
}
\tag{TSV-14}
$$

It attains its measure minimum when feasible. The proof is the same weak-* compactness argument as for the neutral problem: the completed ordinary inverse and its $L^1$ correction columns are continuous, and bounded source variation bounds the positive excess measure. The direct singular part is the prescribed positive atom plus the nonnegative annulus singular part. There is no scalar-origin atom.

The exact dual is

$$
\boxed{
\begin{aligned}
\mathfrak W(F)=\sup_{w,\eta}\quad&
M w(D,0)-\int_K\rho_a^{\mathrm{MWK}}w\,dm
+\int_X Fw\,dm+6\eta,\\
\text{subject to}\quad& w\in C(K),\quad w|_X\ge0,\quad\eta\in\mathbb R,\\
&\|w+R_C^*w+\eta c\|_{C(K)}\le1.
\end{aligned}}
\tag{TSV-15}
$$

Here $c(E,J)=c_J$ is a continuous function on the disjoint row space. The ordinary measure adjoint $R_C^*$ is used; no inverse is applied to a scalar constant in Hilbert space. Exact duality follows from the same separation proof with $L=t$, target $6$, and operator $\mathscr P$. Unlike the stronger neutral dual, this formula retains the continued arithmetic coefficients. Their accepted analytic bounds are sufficient for the preceding exterior theorem, but controlling the full dual may require their cancellation or signs.

Whenever $\mathfrak W(\vartheta\rho_a^{(1)})<\infty$, every fixed $0<\vartheta'<\vartheta$ admits ordinary density seeds satisfying the band equations and threshold exactly, with variation arbitrarily close from above to that minimum. Smooth the positive response measure and repair its single threshold moment using a fixed annulus bump paid from the freed floor. The inverse threshold price is not identically zero on the scalar annulus, by its analytic continuation and origin value $-1$, so a bump with nonzero moment exists. The $L^1$ convergence argument for the inverse correction is unchanged. This gives the same absence of an extra exponential density-realization cost as in the neutral problem.

For the same floor and protected atom,

$$
\mathfrak W(F)\le\mathfrak V(F),
\tag{TSV-16}
$$

where $\mathfrak V$ is the stronger affine-neutral minimum. Its feasible sources are a subset of (TSV-14), because their completed and regular source descriptions agree after adding the complete vacuum. Thus an obstruction to $\mathfrak V$ alone need not exclude $\mathfrak W$.

## The single annulus price

Let $\mathcal I_C=\mathscr P^{-1}$ on ordinary measures and define

$$
\zeta_C(x)=t(\mathcal I_C\delta_x),\qquad
B_a=6+t\bigl(\mathcal I_C(\rho_a^{\mathrm{MWK}}dm)\bigr)
-M\zeta_C(D,0).
\tag{TSV-17}
$$

Every positive target response $y\,dm$ on $X$ has a unique ordinary source with band response $\nu+y\,dm-\rho_a^{\mathrm{MWK}}dm$. That source satisfies its threshold condition exactly when

$$
\int_X\zeta_Cy\,dm=B_a.
\tag{TSV-18}
$$

This is a one-dimensional moment condition. A continuous response with uniform strict excess over a specified continuous floor $F$ exists exactly as follows:

* If $\zeta_C$ takes both signs on $X$, every value of $B_a$ is feasible.
* If $\zeta_C\ge0$ on $X$, feasibility is equivalent to $B_a>\int_X\zeta_CF\,dm$.
* If $\zeta_C\le0$ on $X$, feasibility is equivalent to $B_a<\int_X\zeta_CF\,dm$.

The identically zero case cannot occur because the scalar annulus has positive length and $\zeta_C$ analytically continues to its origin value $-1$. The equivalences follow by adding a small positive constant to the floor and then using nonnegative continuous bumps where the price has the required sign. They state strict positivity feasibility, without a variation budget or a uniform margin in $a$.

The decisive constructive problem can therefore be pursued on the larger source space (TSV-14): control its one price and actual total variation together, or bound every feasible dual pair in (TSV-15) below $T_{.36}$. Affine-neutrality was useful for finite arithmetic certification, but is not a physical requirement of the spectral class and is not required by the asymptotic exterior transfer.

The [sign-compatible window theorem](neutral-dual-bound.md) supplies a necessary cost for this larger class itself. Exact empty interior and a nonnegative annulus force variation rate at least $4\pi\sqrt\kappa/(1-\kappa)$ whenever $\beta\ge\kappa/(1-\kappa)$, and exclude the strict exterior budget unless $\beta>\kappa/(1-\kappa)^2$. At the proposed ratios this raises the necessary rate to $5.7258051896\ldots$, still below the sufficient cap. Removing the artificial constraints therefore enlarges the possible construction but does not remove its actual positivity cost.
