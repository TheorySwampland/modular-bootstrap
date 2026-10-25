# Integer circuit reserve for a mixed crossing block

An explicit occupied integer grid can change a complete odd homogeneous crossing block while leaving every lower mixed jet exact. The controls move energies and retain every integer multiplicity. Their inverse has an exponential, rather than factorial, order cost after a common thermal normalization. All orders of these grids can be planted simultaneously in one of the established canonical integer spectra using the actual cell reserve.

This supplies a literal movable reserve and an explicit next-block radius. It does not give unrestricted order raising. At fixed charge, Cardy counts force these commensurate packets to energies of order $N^2/a$ when $N/a\to\infty$. Their available next-block response is correspondingly of order $e^{-cN^2/a+O(N)}$. A proposed extension must fit its inherited defect inside that radius; no such all-level estimate is proved here.

The [entry](../ENTRY.md) was read in full. The complete crossing convention is that of [finite-jet modular accuracy](finite-jet-modular-accuracy.md). The donor construction uses the accepted [prescribed-node step](prescribed-tail.md), with its actual charge-uniform reserve. The scalar precursor below was developed with the `contact_gauge_budget` helper. No established producer or independent proof audit was replayed. New deductions remain pending separate review.

## Exact integer circuit

Fix an integer $q\ge2$, and put

$$
\ell=\log q,\qquad h=\frac{\ell}{2\pi}.
$$

For an integer $m\ge1$, the signed integer packet

$$
\sigma_m=\sum_{j=0}^m(-1)^j\binom mj q^j
\delta_{(E_0+jh,J_0)}
\tag{ICR-1}
$$

has exact primary transform

$$
\int e^{-2\pi yE+2\pi ixJ}\,d\sigma_m
=e^{-2\pi yE_0+2\pi ixJ_0}
(1-q^{1-y})^m.
\tag{ICR-2}
$$

It therefore annihilates all raw mixed thermal derivatives at $(x,y)=(0,1)$ of total order less than $m$. Multiplication by $\sqrt y$ and composition with the analytic physical $S$ map preserve this vanishing order, so the complete reduced crossing jets below $m$ vanish as well. The vacuum is unchanged.

The signed identity alone does not permit an operation on an arbitrary spectrum: its negative copies must be present at their exact locations. Translating a signed circuit does not solve that availability problem. The next sections instead move a positive integer packet already present in the spectrum.

## A scalar movable packet

Let

$$
P_m=|\sigma_m|=\sum_{j=0}^m\binom mjq^j
\delta_{(E_0+jh,J_0)}.
\tag{ICR-3}
$$

Its energy-movement Jacobian for the $m$ thermal moments

$$
\int e^{-2\pi E}(E-E_0)^k\,dP_m,
\qquad 0\le k<m,
$$

has the exact null tangent $v_j=(-1)^j$. Indeed differentiation in the energy multiplies the circuit transform by $-2\pi y$, which retains its zero of order $m$ at $y=1$. The first $m$ energy controls have full rank: after thermal normalization, their Jacobian is the product of an invertible lower triangular derivative matrix, an equispaced Vandermonde matrix, and the positive binomial weights.

Solving those $m$ energies against the last gives an actual positive integer path $P_m(t)$ that keeps all $m$ old moments exactly fixed. A quantitative version has constants depending only on $q$ such that

$$
|t|\le c_qC_q^{-m},\qquad
u_j(t)=(-1)^jt+O_q(e^{O_q(m)}t^2),\qquad
|u_j(t)|\le2|t|,
\tag{ICR-4}
$$

where $u_j$ is the energy displacement. Every multiplicity in (ICR-3) stays unchanged. The coefficient of $(y-1)^m$ in its primary transform change is

$$
-2\pi e^{-2\pi E_0}\ell^m t+R_m(t),
\qquad |R_m(t)|\le\pi e^{-2\pi E_0}\ell^m|t|,
\tag{ICR-5}
$$

after decreasing $c_q$. For odd $m$, the leading reduced radial crossing coefficient is twice this coefficient. All lower mixed crossing jets remain unchanged, including angular jets, because the spin is fixed and all lower thermal moments are fixed.

One explicit choice is

$$
\begin{aligned}
r&=\min(h/4,1/(4\pi)),\qquad
G=2\pi+h^{-1},\qquad H=3G^2,\\
C_q&=16e^2\max(1,\ell^{-1}),\\
c_q&=\min\{r/2,1/(4H),\pi/[2H(1+G)]\}.
\end{aligned}
\tag{ICR-6}
$$

The resulting attainable primary coefficient interval contains

$$
[-\pi e^{-2\pi E_0}\ell^m c_qC_q^{-m},
\ \pi e^{-2\pi E_0}\ell^m c_qC_q^{-m}].
\tag{ICR-7}
$$

Here are the bounds behind this scalar assertion. Use normalized powers $((E-E_0)/(mh))^k$ and divide all moments by $e^{-2\pi E_0}$. The first $m$ control columns have inverse norm at most $K_m=(4e\max(1,\ell^{-1}))^m$. Indeed, weighted Lagrange interpolation gives $\|\operatorname{diag}(\binom mj)^{-1}V^{-1}\|_\infty\le(2e)^m/2$, while the triangular derivative inverse is at most $(2\pi)^{-1}\sum_{b<m}\ell^{-b}$. The full Hessian through moment degree $m$ is at most $H2^m$ on the displacement ball of radius $r$.

Write $u=tv+(z,0)$ and solve the old equations for $z$. The contraction has $\|z\|_\infty\le2K_mH2^m t^2\le|t|$ under (ICR-6). Its contribution to the next moment is bounded using gradient norm $G2^m$ and the same Hessian. Multiplication by $(m\ell)^m/m!\le(e\ell)^m$ converts that moment to the Taylor coefficient. The resulting remainder is at most $2H(1+G)C_q^m e^{-2\pi E_0}\ell^m t^2$, which is bounded as in (ICR-5) by the choice of $c_q$. The finite-difference identity $\sum_j(-1)^j\binom mjj^m=(-1)^mm!$ gives its displayed linear term. The scalar path is useful because its old-jet null direction is exactly the original integer circuit, rather than an approximate cancellation direction.

## A full mixed grid

Let $N\ge1$, $M\in\mathbb Z_{>0}$, and take the positive packet

$$
\boxed{
P_{N,M,E_0}
=\sum_{j,k=0}^N Mq^j\delta_{(E_0+jh,k)}.
}
\tag{ICR-8}
$$

Set $W=Nh$, and assume

$$
E_0-r\ge\max(g,N),\qquad
r=\min(h/4,1/(4\pi)).
\tag{ICR-9}
$$

The packet is then strictly physical, and bounded energy movements of magnitude at most $r$ preserve the lower gap $g$ and $E\ge|J|$. No parity symmetry is required.

Write

$$
\xi=\frac{E-E_0}{W},\qquad \chi=\frac JN,\qquad
\lambda=Me^{-2\pi E_0}.
$$

Move all $Mq^j$ labeled copies at $(E_0+jh,k)$ together by an amount $u_{jk}$. Define the normalized moment-change map

$$
\mathcal M_{rs}(u)
=\lambda^{-1}\int e^{-2\pi E}\xi^r\chi^s
\,d(P(u)-P(0)),
\qquad 0\le r,s\le N.
\tag{ICR-10}
$$

Equivalently, the individual summand is

$$
e^{-2\pi u_{jk}}
\left(\frac jN+\frac{u_{jk}}W\right)^r
\left(\frac kN\right)^s
-\left(\frac jN\right)^r\left(\frac kN\right)^s.
\tag{ICR-11}
$$

The identity $q^je^{-2\pi jh}=1$ is essential: every node has the same thermal weight $\lambda$ before movement.

Let $V_N$ be the $(N+1)\times(N+1)$ matrix $(V_N)_{rj}=(j/N)^r$, and let $T_N$ have diagonal $-2\pi$ and subdiagonal $(T_N)_{r,r-1}=r/W$. With a consistent ordering of rows and columns, the Jacobian is exactly

$$
D\mathcal M(0)=(T_NV_N)\otimes V_N.
\tag{ICR-12}
$$

Thus all $(N+1)^2$ thermal moments in (ICR-10) can be varied locally using the same number of energy controls, with the spins and multiplicities fixed.

### Explicit inverse and radius

Use the maximum norm on vectors and its induced matrix norm. The coefficients of the Lagrange polynomial at $j/N$ obey

$$
\|L_j\|_{\ell^1}
\le\frac{2^NN^N}{j!(N-j)!}
\le(4e)^N,
$$

so $\|V_N^{-1}\|_\infty\le(4e)^N$. The finite triangular series gives

$$
\|T_N^{-1}\|_\infty
\le\frac1{2\pi}\sum_{b=0}^N\ell^{-b}
\le\frac{N+1}{2\pi}\max(1,\ell^{-1})^N.
$$

Consequently a valid inverse bound is

$$
D_N:=\frac{N+1}{2\pi}
\left[16e^2\max(1,\ell^{-1})\right]^N.
\tag{ICR-13}
$$

On $\|u\|_\infty\le r$, the Hessian of each summand in (ICR-11) is bounded by $3(2\pi+h^{-1})^2$. The derivatives only involve its own energy control. Summing over the nodes yields the uniform second derivative bound

$$
H_N=3(2\pi+h^{-1})^2(N+1)^2.
\tag{ICR-14}
$$

For example, $e^{-2\pi u}\le e^{1/2}$, and powers of $j/N+u/(Nh)$ contribute at most $e^{1/4}$; the first and second scaled derivatives cost at most $h^{-1}$ and $h^{-2}$. This proves (ICR-14) also at the endpoints of the grid.

Set

$$
\boxed{
\rho_N=\min\{r,(4D_NH_N)^{-1}\},\qquad
\eta_N=\frac{\rho_N}{2D_N}.
}
\tag{ICR-15}
$$

Every target vector $b$ with $\|b\|_\infty\le\eta_N$ has an exact solution $\mathcal M(u)=b$ with $\|u\|_\infty\le\rho_N$. For a proof, write $\mathcal M(u)=Ju+R(u)$ and iterate

$$
u=J^{-1}b-J^{-1}R(u).
$$

The first term has norm at most $\rho_N/2$, the remainder at most $D_NH_N\rho_N^2/2\le\rho_N/8$, and its Lipschitz constant is at most $D_NH_N\rho_N\le1/4$. The map is a contraction of the closed radius-$\rho_N$ ball. This also makes the solution smooth in $b$ near zero. No multiplicity is rounded or made real during this step.

The actual, unnormalized thermal moment radius is $\lambda\eta_N$. In particular,

$$
\lambda\eta_N
=Me^{-2\pi E_0}\exp[-O_q(N)-O(\log(N+1))],
\tag{ICR-16}
$$

where the explicit sufficient value is (ICR-13)–(ICR-15). The common thermal suppression is retained rather than hidden in a condition number.

## Exact next crossing block

Suppose $N$ is odd. In (ICR-10), set $b_{rs}=0$ whenever $r+s<N$, choose the $N+1$ entries with $r+s=N$, and set every remaining tensor entry to zero. The preceding inverse gives an integer packet movement that preserves all lower raw mixed thermal moments exactly.

Let $w=y-1$. The lower moments remove every affine-translation term from $E=E_0+W\xi$ and $J=N\chi$. Therefore the degree-$N$ coefficient of the primary transform change is

$$
[w^rx^s]\,\Delta T
=\frac{(-2\pi W)^r(2\pi iN)^s}{r!s!}\lambda b_{rs},
\qquad r+s=N.
\tag{ICR-17}
$$

Multiplication by $\sqrt y$ leaves this leading block unchanged. The physical $S$ map has linear part $(x,w)\mapsto(-x,-w)$ at $i$. Since all lower terms vanish and $N$ is odd, the leading reduced crossing block is twice (ICR-17). This retains the reflected primary term exactly; no Taylor approximation is used to identify the leading block.

In particular, define $b_q=2\pi\min(1,h)$. Every compatible real crossing coefficient vector

$$
a_{rs}=i^{-s}[w^rx^s]\,\Delta\mathcal D,
\qquad r+s=N,
$$

with

$$
\boxed{
\max_{r+s=N}|a_{rs}|
\le 2\lambda\eta_N b_q^N
}
\tag{ICR-18}
$$

is attainable while all lower mixed jets remain exact. Indeed $r!s!\le N!\le N^N$, so the absolute coefficient multiplier in twice (ICR-17) is at least $2\lambda b_q^N$. The actual source coefficient vector of a positive real-multiplicity spectrum has precisely this $i^s$ reality convention; arbitrary complex coefficients are not being requested.

If a current witness has zero crossing jet below $N$, and its complete degree-$N$ defect obeys (ICR-18), choose the opposite vector. This extends it through order $N$ with the same unit vacuum, integer spins, nonnegative integer multiplicities, and gap. Its higher jets are changed and remain part of the inherited source at the next step. The even homogeneous block following a vanishing lower jet is forced by the $S$ involution; the independent leading corrections occur at odd degrees.

## Literal donor availability

The grids can be present in an actual canonical integer spectrum, rather than posited as a continuous reservoir. Fix the established construction range $0<\kappa\le0.142351$, an integer $q\ge2$, and $\zeta\ge0$. Choose constants $R>\kappa$ and $C>0$ with

$$
\frac{\zeta+\log q}{\sqrt C}<2\pi\sqrt2.
\tag{ICR-19}
$$

For every integer $N\ge1$, prescribe the grid (ICR-8) with

$$
M_N=\lceil e^{\zeta N}\rceil,\qquad
E_N=Ra+N+\frac{CN^2}{a}.
\tag{ICR-20}
$$

All copies for all grids are separately labeled; coincident locations, if any, receive the sum of their integer multiplicities. The complete prescribed measure is locally finite, since $E_N\to\infty$. It has every positive-temperature transform finite, since its logarithmic count grows at most as a constant times $\sqrt{aE}$ plus a logarithm.

Consider a current design cell of energy length at most one with left endpoint $L$. For a fixed $N$ and spin row, it meets at most $\lceil1/h\rceil+1$ grid locations. If it meets the $N$th grid, then $N\le\sqrt{a(L+1)/C}$. Consequently its total prescribed mass is bounded by a fixed polynomial in $a+L+1$ times

$$
\exp\left[\frac{\zeta+\log q}{\sqrt C}\sqrt{a(L+1)}\right].
\tag{ICR-21}
$$

The accepted actual cell reserve is at least

$$
\frac{c}{(L+1)(a+L+2)^{14}}
e^{2\pi\sqrt{2aL}}.
\tag{ICR-22}
$$

The strict inequality in (ICR-19) makes (ICR-21) less than half of both the reserve and the cell mass, uniformly over every cell meeting a grid, at all sufficiently large $a$. The bounded action difference between $L$ and $L+1$ is harmless because those cells have $L\ge Ra-O(1)$. At fixed admissible charge, the same comparison holds after increasing the common onset.

The prescribed-node lemma therefore installs all the copies in (ICR-20), leaving the original cell mass and every required moment unchanged. Candidate integer-mass endpoints can avoid the finitely many prescribed locations in each endpoint interval: their number is polynomial, whereas the number of admissible endpoints grows at the cell-mass scale. The original complete modular repair and its summable tail estimates are unchanged. Local stabilization then gives an actual canonical integer spectrum containing every grid at its exact location, with its original unit vacuum and first shifted energy $\kappa a$.

This is a preparation theorem in the established construction range. It is not a procedure that installs those donors in an arbitrary independently supplied higher-gap spectrum.

### Preparation for a finite higher-gap witness

There is also a finite-level interface that does not assume an existing higher-gap modular spectrum. Fix a positive integer witness with a finite exact old jet and an inset energy-movement Jacobian of full rank for those old equations. Take an accepted prepared canonical spectrum, cut away its entire primary prefix below a sufficiently large $R_0$ exceeding the desired gap, and append its remaining integer tail to the witness. Keep the original unit vacuum only once.

The added tail has arbitrarily small action on the fixed old finite jet as $R_0\to\infty$. Uniformity over the prepared canonical family follows from its actual thermal cap: at any fixed positive height, a hotter cap bounds the tail by an exponentially decreasing factor in $R_0$, also after multiplying by any of the finitely many jet polynomials. The original inset frame consequently repairs those old equations by arbitrarily small movements, with all copies still integral and the gap preserved. Every sufficiently late grid remains literally present and untouched.

The resulting measure is positive, integral, locally finite, and thermally summable at every temperature. It has the required finite old jet and a genuine canonical tail containing all later controllers. It is not asserted modular beyond that jet. This preparation needs the stated occupied old frame and supplies no estimate that subsequent defects lie in (ICR-18).

## Cardy cost and the quadratic onset

The late placement is not only a feature of the sufficient construction. Let a positive canonical spectrum have shifted gap at least $\kappa a$, with fixed $\kappa>0$ and sufficiently large $a$. Its exact first radial identity and full modularity give, for $0<t\le1$,

$$
P(it)\le C_\kappa t^{-1}e^{2\pi a/t}.
$$

Thus its total count below $X\ge a$ satisfies

$$
\boxed{
\log\mu\{E\le X\}
\le4\pi\sqrt{aX}
+\tfrac12\log(X/a)+\log C_\kappa.
}
\tag{ICR-23}
$$

Choose $t=\sqrt{a/X}$ in $\mu\{E\le X\}\le e^{2\pi tX}P(it)$. This is an actual all-spin count bound with the complete vacuum included in its constant.

If the grid (ICR-8) is present, already its final energy column contains at least $Mq^N$ copies below $X=E_0+Nh$. Hence

$$
\log M+N\log q
\le4\pi\sqrt{a(E_0+Nh)}+O_\kappa(\log(2+E_0/a+N/a)).
\tag{ICR-24}
$$

For fixed $q$, $M\ge1$, and $N/a\to\infty$, this implies

$$
\boxed{
\liminf\frac{aE_0}{N^2}
\ge\frac{(\log q)^2}{16\pi^2}.
}
\tag{ICR-25}
$$

For the binomial packet $M|\sigma_m|$, its total mass is $M(1+q)^m$, so the same argument replaces $\log q$ by $\log(1+q)$. If $\log M/m\to\zeta$, add $\zeta$ to that logarithm. The support width $mh$ is lower order than $m^2/a$ in this regime.

It follows that the explicit controller radius in (ICR-18) is quadratically small at fixed charge. There is also an upper limitation independent of the sufficient inverse bound. For any rearrangement of the selected packet inside an energy interval $E_0+[-dN,d'N]$, with fixed $d,d'$ and spins $O(N)$, the degree-$N$ Taylor coefficients of its crossing change are bounded by

$$
\exp\left[-2\pi E_0+\log M+O_q\bigl(N+N\log(2+E_0/N)\bigr)\right].
\tag{ICR-26}
$$

For a direct proof, use a complex polydisc of radius $bN/(E_0+N)$ around $(x,y)=(0,1)$, with a fixed sufficiently small $b>0$. Both direct and reflected effective thermal heights have real part at least $1-O(N/(E_0+N))$, including the angular exponential loss. The selected energies differ from $E_0$ by $O(N)$ and their spins are $O(N)$. Their complete crossing sum is therefore at most $M\operatorname{poly}(N)q^N e^{-2\pi E_0+O(N)}$ on that polydisc. Cauchy's coefficient estimate contributes $[bN/(E_0+N)]^{-N}$, giving (ICR-26). The bound holds even without demanding exact preservation of the lower moments.

Let $\mathcal A_N$ be the supremum, over these packet rearrangements, of the largest absolute degree-$N$ Taylor coefficient of the crossing change. Combining the actual count restriction (ICR-24) with (ICR-26), along $N/a\to\infty$, gives

$$
\boxed{
\limsup\frac{a}{N^2}
\log\mathcal A_N
\le-\frac{(\log q)^2}{8\pi}.
}
\tag{ICR-27}
$$

For bounded $E_0a/N^2$, all remaining terms are $o(N^2/a)$ and (ICR-25) gives the result. If that ratio is unbounded, $-2\pi E_0$ dominates both the Cardy allowance $4\pi\sqrt{aE_0}$ for $\log M$ and $N\log(2+E_0/N)$, giving an even smaller rate. This is a restriction on these occupied commensurate packets and their controlled energy rearrangements. It is not an upper bound on every possible next-jet correction.

## Arithmetic qualification and remaining task

On the fixed $q$ grid, a signed integer packet with polynomial $C(z)=\sum c_jz^j$ annihilates the first $m$ thermal moments precisely when $z=1/q$ is a zero of multiplicity at least $m$. Gauss's lemma then gives

$$
(1-qz)^m\mid C(z)\quad\text{in }\mathbb Z[z].
$$

Its width is at least $mh$. At the minimum width, the primitive circuit is (ICR-1), with total variation $(1+q)^m$. At larger width, that mass is not universally minimal: $(1-2z)^2(1+z)=1-3z+4z^3$ has mass $8<9$. After removing a leading monomial, the top coefficient is divisible by $q^m$ and the constant coefficient is a nonzero integer, so every nonzero such circuit has total variation at least $q^m+1$. No stronger optimization over all integer circuits is claimed.

The new positive-grid inverse is useful independently of whether a signed circuit has optimal mass. It supplies occupied integer controls for the complete next odd mixed block, with an explicit physical inset and response radius, and the accepted canonical recursion pays for all their exact locations at once. The missing estimate is now precise: an actual all-level extension must keep each inherited next-block defect within that controller's budget, or use a more efficient source-aligned reserve. The quadratic onset shows why simply having exponentially many integer copies does not settle that step. The sharp gap and integral-versus-real slope question remain unresolved.
