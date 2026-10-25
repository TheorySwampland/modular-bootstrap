# Exact variation criterion for a positive neutral initializer

The simultaneous empty-interior, positive-annulus and total-variation problem has an attained compact-measure minimum and an exact dual that contains neither an inverse operator nor a continued arithmetic coefficient. It optimizes the final seed itself, so a large preliminary donor and a large correction are allowed to cancel. The measure formulation does not introduce an asymptotic relaxation: a feasible measure at any fixed positive canonical floor can be converted to an ordinary density seed at any smaller fixed positive floor, with arbitrarily small additional variation and the same protected integer atom.

Consequently a uniform upper bound on the explicit dual below the exterior Cardy exponent is sufficient for an improved integral spectrum. No such upper bound is proved here. This gives an exact replacement for the previously separated source-design, inverse-cost and annulus-sign tasks, rather than a new value of the physical gap.

The [entry](../ENTRY.md) was read in full. The accepted inputs are the ordinary-measure inverse in [the shaped inverse](shaped-inverse.md), exact [affine neutrality](affine-neutral-seed.md), and [neutral exterior transfer](neutral-seed-tail.md). The [annulus cone](neutral-annulus-cone.md) describes feasibility without a variation budget; the earlier [annulus obstacle](annulus-positive-completion.md) minimizes a quadratic energy for a threshold-only correction. The present objective is the total variation of the complete affine-neutral seed, which is the quantity required by the exterior transfer theorem. New deductions await separate review.

## Compact source space

Fix $a>2$, $0<D<C$, $C>1/2$, and $M\in\mathbb Z_{>0}$. Let

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)},
\qquad \nu=M\delta_{(D,0)}.
\tag{NSM-1}
$$

Use the compact disjoint union of the positive-length shaped rows

$$
K=\bigsqcup_{|j|<2C}
\left[|j|,C+\frac{j^2}{4C}\right]\times\{j\},
\qquad X=K\cap\overline{\Omega_C\setminus\Omega_D}.
\tag{NSM-2}
$$

The scalar origin is included only to compactify the measure space. The equations below force its source mass to vanish. Singleton rows with $|j|=2C$ are excluded: they have no density interval in which a positive response atom could be smoothed while preserving spin. No density seed in the desired construction needs those rows.

Write $dm=d\omega$ for the physical reference measure, $dm_j=dE/\sqrt{E^2-j^2}$, and $dm_0=dE/E$. Its restriction to $X$ is finite and has full support on each annulus row. Its scalar restriction to all of $K$ is infinite, so all density statements on $K$ below mean $L^1(dm)$, not boundedness times a finite reference volume. Let $J_X$ extend an annulus measure by zero.

The absolutely convergent regular kernel $H$ is exactly the kernel in [neutral exterior control](neutral-seed-tail.md), including every arithmetic denominator. Its physical-input bound and scalar-output vanishing make

$$
\mathscr T\chi=\chi+(H\chi)\,dm
\tag{NSM-3}
$$

a bounded operator on the ordinary finite signed measures $\mathcal M(K)$. The polar field $(Hv_a)dm$ is also a finite measure on this compact band. Let $\mathscr P=1+\mathscr R_C$ be the accepted completed positive band operator on measures, and $\mathcal I=\mathscr P^{-1}$ its ordinary-measure inverse.

Use a finite list of continuous constraint coefficients $a_k\in C(K)$, and put

$$
(L\chi)_k=\int_K a_k\,d\chi=m_k.
\tag{NSM-4}
$$

The minimal list consists of the mass in each source row and the scalar square-root moment. Its targets are $-2$ on row zero, $1$ on each row $\pm1$, zero on the other rows, and zero for the square-root moment. One may also impose the complete row energy moments of degrees one and two, or any chosen finite additional list, with their actual affine vacuum targets. The argument does not require those extra constraints.

The difference between the completed kernel and $H$ depends only on the minimal constraints: the continued arithmetic term uses row masses, and the scalar rank term uses the square-root moment. Thus there is a finite-rank map $B$ such that

$$
\mathscr P=\mathscr T+B L.
\tag{NSM-5}
$$

Here $Bz$ is an ordinary integrable density measure for every finite vector $z$. Extra constraints, when present, simply give zero additional columns in $B$. No continued coefficient needs to be estimated in the result below.

The ordinary inverse preserves every singular part and subtracts an integrable density. It extends to the compactification by $\mathcal I\delta_{(0,0)}=\delta_{(0,0)}$, since the scalar-input kernel column vanishes at zero. Both $\mathscr P$ and $\mathcal I$ are weak-* continuous on $\mathcal M(K)=C(K)^*$. For $\mathscr P$, this follows by integrating its continuous input columns against a bounded test function; their scalar-output majorant is integrable at zero. For the inverse, write

$$
\mathcal I=1+\mathcal K,
\qquad \mathcal K\delta_x=-\mathcal I\bigl(R(\cdot,x)dm\bigr).
\tag{NSM-6}
$$

The map $x\mapsto R(\cdot,x)dm$ is continuous in total variation by the same endpoint majorant. The accepted ordinary inverse is bounded on finite measures and preserves densities, so $x\mapsto\mathcal K\delta_x$ is continuous into $L^1(dm)$. This proves the claimed preadjoint continuity without treating the scalar constant as a Hilbert vector.

## Positive-response minimum

Let $f\in C(X)$, $f\ge0$, be the desired annulus floor. Define

$$
d_f=\nu-(Hv_a)dm+J_X(fdm).
\tag{NSM-7}
$$

Consider the exact convex problem

$$
\boxed{
\mathfrak V(f)=
\inf\left\{\|\chi\|_{\rm TV}:
\mathscr T\chi-J_Xp=d_f,
\quad L\chi=m,
\quad p\in\mathcal M_+(X)\right\}.
}
\tag{NSM-8}
$$

The value is $+\infty$ if the feasible set is empty. For every feasible pair the complete positive-energy band measure is exactly

$$
\mathscr T\chi+(Hv_a)dm=\nu+J_X(fdm+p).
\tag{NSM-9}
$$

Hence the continuum vanishes in the inner shaped band, the protected atom is present, and the annulus response is at least the prescribed floor. The row constraints give threshold $6$, canceling the full vacuum threshold $-6$, and remove the continued and scalar-rank terms of the complete source. At this stage additional positive response atoms may occur on $X$; the density realization below removes them.

This optimization is independent of any preliminary affine-neutral donor. Indeed, set

$$
\xi=\mathcal I(d_f+B m),\qquad
A=\mathcal I J_X,\qquad
F=LA,\qquad b=m-L\xi.
\tag{NSM-10}
$$

Then (NSM-8) is precisely

$$
\mathfrak V(f)=
\inf_{p\ge0,\ Fp=b}\|\xi+A p\|_{\rm TV}.
\tag{NSM-11}
$$

The singular part of $\xi$ is exactly $\nu$, and the singular part of $A p$ is that of $J_Xp$. In particular every feasible source has no origin atom, and all its additional singular mass is nonnegative on the annulus. The direct atom and the full four-term vacuum have not been absorbed into a norm error.

If (NSM-8) is feasible, its minimum is attained in $\mathcal M(K)$. The feasible source set can be written as

$$
L\chi=m,\qquad
\mathscr P\chi-d_f-Bm
\text{ is nonnegative and supported in }X.
\tag{NSM-12}
$$

It is weak-* closed because the operator and moments are weak-* continuous. Intersect a minimizing sequence with any fixed finite total-variation sublevel. That ball is weak-* compact, and total variation is weak-* lower semicontinuous. Its limit is a minimizer. The direct identity also gives a finite bound on the corresponding $p$, so no hidden annulus mass escapes the optimization.

## Inverse-free exact dual

For $w\in C(K)$, define the ordinary measure adjoint by

$$
H_C^*w(x)=\int_K H(z,x)w(z)\,dm(z).
\tag{NSM-13}
$$

The endpoint argument above makes this a continuous function of $x$. At scalar input zero, $H(z,(0,0))=0$ for every output $z$, so $H_C^*w(0,0)=0$; the continuous extension retains this vanishing. Then the exact dual is

$$
\boxed{
\begin{aligned}
\mathfrak V(f)=\sup_{w,\eta}\quad&
M w(D,0)-\int_K(Hv_a)w\,dm
+\int_X f w\,dm+\eta\cdot m,\\
\text{subject to}\quad& w\in C(K),\quad w|_X\ge0,\\
&\left\|w+H_C^*w+\sum_k\eta_k a_k\right\|_{C(K)}\le1.
\end{aligned}}
\tag{NSM-14}
$$

The value may be infinite, and attainment of the dual supremum is not asserted. All source and observation energies in its constraint are physical. Its source term retains the complete polar quartet through $Hv_a$. It requires no evaluation of the continued arithmetic coefficient, no choice of initial donor, and no estimate of an inverse norm.

Weak duality is immediate. For every feasible source, the test function

$$
\phi=w+H_C^*w+L^*\eta
\tag{NSM-15}
$$

has absolute value at most one, and therefore

$$
\begin{aligned}
\|\chi\|_{\rm TV}
&\ge\int\phi\,d\chi\\
&=\int_K w\,dd_f+\eta\cdot m+\int_X w\,dp\\
&\ge\int_K w\,dd_f+\eta\cdot m.
\end{aligned}
\tag{NSM-16}
$$

For equality, the inverse description (NSM-11) has the dual

$$
\sup\left\{\langle\phi,\xi\rangle+\lambda\cdot b:
\|\phi\|_\infty\le1,\quad A^*\phi-F^*\lambda\ge0\right\}.
\tag{NSM-17}
$$

Here is a separation proof that includes the infinite-dimensional constraint. The set

$$
\mathcal S=\{(\xi+A p,Fp):p\ge0\}
\subset\mathcal M(K)\times\mathbb R^{\dim m}
\tag{NSM-18}
$$

is weak-* closed: for a point $(\chi,z)$, membership is equivalent to $\mathscr P(\chi-\xi)$ being nonnegative and supported in $X$, together with $z=L(\chi-\xi)$. For any $V<\mathfrak V(f)$, it is disjoint from the compact convex set $\{\|\chi\|_{\rm TV}\le V\}\times\{b\}$. Strong separation by a weak-* continuous functional gives $(\phi,\lambda)$, after choosing its orientation, with $A^*\phi-F^*\lambda\ge0$ and objective greater than $V\|\phi\|_\infty$. If $\phi\ne0$, normalize it. If $\phi=0$, the moment separator can be scaled to arbitrarily large objective. Taking all $V<\mathfrak V(f)$ proves (NSM-17), including infeasibility.

Set $w=\mathcal I^*(\phi-L^*\lambda)$. Then the inequality in (NSM-17) is $w|_X\ge0$, and

$$
\phi=\mathscr P^*w+L^*\lambda
=\mathscr T^*w+L^*(\lambda+B^*w).
\tag{NSM-19}
$$

Writing $\eta=\lambda+B^*w$, its objective becomes $\langle w,d_f\rangle+\eta\cdot m$. Conversely every pair in (NSM-14) gives such a pair in (NSM-17). This proves (NSM-14). The completed positive operator is used to justify inversion and separation; the finite-rank arithmetic terms cancel from the final optimization exactly.

The zero-norm recession directions of this dual recover the feasibility cone. If $\mathscr P^*w+L^*\lambda=0$ and $w|_X\ge0$, then $w|_X=-\lambda\cdot h$, where $h_k=(\mathcal I^*a_k)|_X$ are the inverse constraint modes. A positive objective in such a direction makes the dual infinite. Thus the known unbudgeted cone criterion is the zero-cost part of the full variation criterion, rather than a substitute for its finite-cost constraints.

## Density realization without exponential loss

Let $\rho_a^{(1)}$ be the complete-null denominator-one numerator. For $a>2$, it is continuous and strictly positive in the interior of every physical row, although it vanishes at a spinning row opening. Fix $0<\vartheta'<\vartheta$, and suppose (NSM-8) is feasible with $f=\vartheta\rho_a^{(1)}|_X$. Then for every $\epsilon>0$ there is an ordinary density seed

$$
\chi_\epsilon=\nu+q_\epsilon dm,
\quad L\chi_\epsilon=m,
\quad\|\chi_\epsilon\|_{\rm TV}
\le\mathfrak V(\vartheta\rho_a^{(1)})+\epsilon,
\tag{NSM-20}
$$

whose complete continuum is exactly zero in the interior and at least $\vartheta'\rho_a^{(1)}$ on the whole annulus. Its protected atom has exactly the specified integer multiplicity $M$. The density need not attain the measure minimum.

To prove this, take an attaining measure at the larger floor and reinterpret its same response at the smaller floor. Its excess measure is

$$
p'=p+(\vartheta-\vartheta')\rho_a^{(1)}dm.
\tag{NSM-21}
$$

It has an absolutely continuous reserve $g_0=(\vartheta-\vartheta')\rho_a^{(1)}$, strictly positive on every row interior. Use the inverse formulation for the smaller floor and write $p'=u\,dm+s$, $u\ge g_0$, $s\ge0$ singular. Approximate $u-g_0$ in $L^1(X,dm)$ by nonnegative bounded continuous functions. Approximate $s$ weak-* by nonnegative bounded continuous densities of equal mass, using one-sided neighborhoods at endpoints. There are no singleton rows. Call the resulting measures $p_n=t_n dm$, with $t_n\ge g_0$.

The correction part $\mathcal K J_X$ in (NSM-6) maps this mass-bounded weak-* convergence to $L^1(dm)$ convergence. Indeed its continuous $L^1$-valued column can be uniformly approximated by a finite partition-of-unity sum; each such finite-rank map has the asserted convergence. Since the singular part of the original source is the nonnegative measure $\nu+J_Xs$, the triangle inequality yields

$$
\limsup_n\|\xi+A p_n\|_{\rm TV}
\le M+s(X)+\|g+\mathcal KJ_Xp'+J_Xu\|_1
=\|\xi+A p'\|_{\rm TV},
\tag{NSM-22}
$$

where $\xi=\nu+gdm$ belongs to the smaller-floor formulation. An additional response atom at the protected point causes no cancellation in this formula and can be smoothed outward; the final direct atom is still exactly $\nu$.

It remains to restore the finitely many moments $Fp_n=b$. Choose an independent basis of the continuous functions $h_k=(\mathcal I^*a_k)|_X$. Their values at finitely many row-interior points span the same finite-dimensional space: a continuous linear combination vanishing on every row interior vanishes on $X$. Fixed continuous bumps supported near suitable points therefore have an invertible moment matrix. The moment errors of $p_n$ tend to zero, so the coefficients of their exact bump correction tend to zero. The reserve $g_0$ has a positive minimum on those fixed bump supports. Hence the correction preserves nonnegativity for all sufficiently large $n$, has vanishing variation cost, and imposes every original moment exactly. Applying the exact ordinary inverse now proves (NSM-20) and the complete band identities.

This argument is at each actual charge. Its smoothing scale may depend on that charge; no uniform resolution or computational complexity is claimed. Choosing its final variation tolerance to be $1$, for example, introduces no additional exponential rate. The freed fixed fraction of the canonical floor is the only loss.

## Asymptotic consequence and unresolved estimate

Set $D=.15a$, $C=.36a$, and $M=1$. If, on an unbounded charge set and for some fixed $\vartheta>0$, the exact dual (NSM-14) obeys

$$
\limsup_{a\to\infty}\frac1a
\log\mathfrak V_a(\vartheta\rho_a^{(1)})
<4\pi\sqrt{.36},
\tag{NSM-23}
$$

then (NSM-20), with any fixed smaller positive floor, supplies all compact-seed hypotheses of [neutral exterior transfer](neutral-seed-tail.md). It follows that

$$
\gamma_{\mathbb Z}\ge\frac{23}{240}.
\tag{NSM-24}
$$

Conversely any affine-neutral density initializer with a fixed positive canonical floor and a strict subcap variation rate bounds this exact dual by its actual variation. Thus the existence of such a family and a strict subcap bound for the full dual are equivalent, allowing an arbitrarily small fixed reduction of the floor. Finite dual tests give lower bounds only; proving (NSM-23) requires control of every admissible $w,\eta$, or a concrete primal construction.

The [universal variation obstruction](neutral-universal-variation.md) gives a necessary lower rate $4\pi\sqrt{\kappa(1+\kappa)}$ for every exact neutral interior clearing. It is therefore a benchmark for this optimum, without any reliance on the excluded Chebyshev donor. The necessary rate remains below the proposed exterior cap. The dual equality here does not supply a matching upper estimate, decide the large-cutoff cone signs, or change the current physical bracket.

No parameter scan or earlier numerical certificate was rerun. The new result is the exact arithmetic-free variation dual, its attained measure primal, and the density realization that makes a subcap solution sufficient for an actual integral spectrum.
