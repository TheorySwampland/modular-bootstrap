# Angular estimate and functional route

This note records an exact finite-charge bound using the uncensored cone, an explicit way to lift a thermal functional to a spin-dependent one, and two limitations on simpler angular strategies. It proves no improvement of the current primary-gap upper bound. The useful new inputs are the explicit gap-dependent rate in (3), the two one-dimensional positivity conditions in (7), and the precise modular-orbit obstruction in (13).

Mixed-temperature universality itself is prior work: [Dey–Pal–Qiao, arXiv:2410.18174v3, Sections 2 and 4](https://arxiv.org/html/2410.18174), prove the HKS conjecture and a Virasoro-primary refinement under the specified sparsity hypotheses. The elementary argument below exploits the stronger support condition of the present class to give a particularly explicit error estimate. Its positive-temperature conclusion must not be interpreted as complex-angular vacuum dominance.

## Explicit cone-gap cap

Put $a=(c-1)/12$, and suppose the positive primary measure obeys
$$
E\ge g>0,\qquad E\ge|J|.
$$
For positive real $p,q$, define
$$
P(p,q)=\sum_\alpha d_\alpha
e^{-\pi p(E_\alpha+J_\alpha)-\pi q(E_\alpha-J_\alpha)},
$$
$$
V(p,q)=e^{\pi a(p+q)}(1-e^{-2\pi p})(1-e^{-2\pi q}).
$$
The analytically continued modular equation is
$$
P(p,q)+V(p,q)=(pq)^{-1/2}
[P(1/p,1/q)+V(1/p,1/q)].
\tag{1}
$$
Its convergence and continuation follow from thermal summability and $E\ge|J|$, as in the [input reserve](input-reserve.md). No parity condition is imposed.

**Proposition 1.** Let $k=pq>1$, and set
$$
r=\exp[-2\pi g\min(p,q)(1-k^{-1})],
\qquad s=\sqrt{k}\,r,
$$
$$
D=V(p,q)-k^{-1/2}V(1/p,1/q).
$$
If $s<1$, then $D\ge0$ and
$$
0\le P(p,q),P(q,p)\le \frac{s}{1-s}D
\le\frac{s}{1-s}V(p,q).
\tag{2}
$$

**Proof.** The cone condition gives $p(E+J)+q(E-J)\ge2\min(p,q)E$. Consequently
$$
P(p,q)\le rP(p/k,q/k)=rP(1/q,1/p)
=s[P(q,p)+D].
$$
The swapped inequality is $P(q,p)\le s[P(p,q)+D]$. Substitution gives $(1-s^2)P(p,q)\le s(1+s)D$, and then (2); the same argument applies after swapping. Positivity forces $D\ge0$. $\square$

If $g\ge\kappa a$ with fixed $\kappa>0$, then uniformly on each compact subset of $pq>1$,
$$
\frac{P(p,q)}{V(p,q)}
=O\!\left(
\exp[-2\pi\kappa a\min(p,q)(1-(pq)^{-1})]
\right).
\tag{3}
$$
This includes $p<1<q$ and requires neither parity nor integer multiplicities. Applying (1) gives the corresponding crossed estimate for $pq<1$.

For complex $p,q$, the comparison in the proof is unavailable: it compares sums of positive terms, not absolute values of oscillatory sums. Replacing each complex sum by its positive thermal majorant discards precisely the angular cancellation at issue below.

## Laplacian lift of a thermal functional

Use the kernel in the modular invariant reduced character sum
$$
K_{E,J}(x,y)=\sqrt y\,e^{-2\pi yE+2\pi ixJ},
\qquad
\Delta_{\mathbb H}=y^2(\partial_x^2+\partial_y^2).
$$
Let $\alpha$ be a thermal crossing functional, with response $f(E)=\alpha[K_{E,0}]$, whose action on $K_{E,J}$ is independent of $J$. Assume the stated finite derivatives can be interchanged with its defining integrals. Since the hyperbolic Laplacian commutes with modular pullback,
$$
\alpha\circ(\Delta_{\mathbb H}+1/4)
$$
is again a valid modular crossing functional. Its primary response is exactly
$$
\mathcal D_Jf(E)
=E f'(E)+(E^2-J^2)f''(E).
\tag{4}
$$
This is the functional counterpart of the [boost identity](asymptotic-transfer.md), not a new modular operation. It follows directly from
$$
(\Delta_{\mathbb H}+1/4)K_{E,J}
=[-2\pi yE+4\pi^2y^2(E^2-J^2)]K_{E,J}.
$$
The interchange assumption is automatic for compact thermal support. For the transported HMR contours, any fixed finite power only adds polynomial energy factors. The accepted endpoint estimates in [fixed-charge swapping](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) then acquire fixed powers of logarithms: the real bound remains integrable at $z=1$, and the vertical bound remains $O(T^{-2-2k}\log^N T)$. Thus fixed finite Laplacian lifts do not require a new exponential endpoint estimate. This observation is not a sign certificate for a lifted HMR functional.

For a real constant $\lambda$, the lifted response
$$
f_\lambda(E,J)=f(E)+\lambda\mathcal D_Jf(E)
\tag{5}
$$
is affine in $J^2$. On the continuous cone its positivity for every $|J|\le E$ is equivalent to the two conditions
$$
f(E)+\lambda[E f'(E)+E^2f''(E)]\ge0,
\qquad
f(E)+\lambda E f'(E)\ge0.
\tag{6}
$$
For the actual integer-spin cone, the exact necessary and sufficient conditions are instead
$$
f(E)+\lambda[E f'(E)+E^2f''(E)]\ge0,
$$
$$
f(E)+\lambda\{E f'(E)
+[E^2-\lfloor E\rfloor^2]f''(E)\}\ge0
\qquad(E\ge g).
\tag{7}
$$
The endpoints are the allowed spins $J=0$ and $|J|=\lfloor E\rfloor$. Thus this first lift gives a concrete one-dimensional optimization with two positivity tests, rather than a generic two-variable polynomial problem. Its exact complete-vacuum action is
$$
f_\lambda(-a,0)-2f_\lambda(1-a,1)
+f_\lambda(2-a,0).
\tag{8}
$$

More generally, take two independent thermal crossing functionals with responses $F(E)$ and $G(E)$. The response $F(E)+E G'(E)+(E^2-J^2)G''(E)$ is valid and has the same two-endpoint positivity reduction. Different HMR shape families can therefore provide the two responses and a separate tail donor. This independent-pair optimization is outside the single-seed polynomial restriction in the next section.

The successor [independent-pair analysis](spin-functional.md) proves an exact Fourier vacuum identity with its positive nonconstant angular weight. For a fixed finite collection of strictly feasible HMR shapes, integer-spin positivity below every reflected gap forces an exponential loss in the positive vacuum action. This rules out an improvement that retains the largest constituent vacuum rate, including any finite-order saddle cancellation. Exponentially accurate charge-dependent cancellation and families outside the stated reflected-contour class remain open.

## Edge constraint on a fixed Laplacian filter

The following conditional statement concerns the asymptotic mechanism of a proposed filter, not every possible spin-dependent functional. Suppose a seed response has a differentiable exponential asymptotic
$$
f_a(ae)=A_a(e)e^{a\phi(e)},
\qquad
\partial_E\log f_a(ae)=\phi'(e)+o(1),
$$
with the corresponding finite derivative expansions on compact $e$-intervals away from zeros and saddle transitions. Writing $J=aj$ gives
$$
\frac{\mathcal D_J f_a}{a^2f_a}
=(e^2-j^2)\phi'(e)^2+O(a^{-1}).
\tag{9}
$$
For a fixed real polynomial $Q$, its leading multiplier is therefore
$$
\frac{Q(\mathcal D_J/a^2)f_a}{f_a}
=Q(X)+o(1),
\qquad X=(e^2-j^2)\phi'(e)^2\ge0.
\tag{10}
$$
This includes integer spins by taking $J/a\to j$.

At an exact spin edge $E=J>0$, substitute $E=J\cosh u$. The operator $\mathcal D_J$ becomes $\partial_u^2$, so
$$
\left.\mathcal D_J^m f(E)\right|_{E=J}
=\left.\partial_u^{2m}f(J\cosh u)\right|_{u=0}
=\sum_{\ell=1}^{m}c_{m\ell}J^\ell f^{(\ell)}(J),
$$
$$
c_{mm}=(2m-1)!!.
\tag{11}
$$
In particular, the edge response scales as $a^m f_a$, while the generic interior response scales as $a^{2m}f_a$. A filter normalized by $a^{-2m}$ is suppressed by $a^{-m}$ at the edge. The same principal suppression holds in the integer edge strip $E-\lfloor E\rfloor=O(1)$.

Two useful restrictions follow under the stated exponential asymptotics.

* If $Q(0)>0$, a fixed-degree filter cannot repair a negative leading seed response on an open energy interval at the spin edge: (10) preserves that sign there.
* Suppose the seed is positive for $e\ge\kappa$ and $\sup_{e\ge\kappa}e^2\phi'(e)^2=\infty$. Varying spin makes $X$ in (10) cover $[0,\infty)$. Primary positivity then forces $Q(X)\ge0$ throughout that half-line. The leading vacuum symbol at $(e,j)=(-1,0)$ is also nonnegative, namely $X_{\rm vac}=\phi'(-1)^2$. If $Q(X_{\rm vac})\ne0$, the filter cannot reverse the leading vacuum sign.

The unbounded-symbol condition holds for a smooth stretched-exponential branch $\phi(e)\sim-C\sqrt e$, but a particular HMR combination must be checked branch by branch because its oscillatory factors and saddle transitions are not covered by a single smooth ansatz. If $Q(X_{\rm vac})=0$, the next asymptotic order is decisive; the principal-symbol argument does not exclude a gain. Charge-dependent degree, nonpolynomial filters, extra tail donors, and coefficients without a fixed limiting polynomial also lie outside this restriction.

## Why modular reparametrization alone leaves the row barrier

The current row-reserve argument compares a Fourier row to the denominator-one vacuum reference. Its scalar thermal saddle at height $y$ is $E=a/y^2$, with leading row action $2\pi a/y$. The current restriction $y<\sqrt3/2$ therefore leads to the limiting energy $4a/3$; see [boost initialization](boost-initialization.md).

The ordinary uniform thermal cap and positivity give, at fixed $t>0$,
$$
\log|F(x+it)|\le
2\pi a\max(t,t^{-1})+O_\kappa(1),
\tag{12}
$$
for the complete reduced function $F=\sqrt y(V+P)$. Vacuum null factors only change the bounded prefactor. Modularity permits replacing $t$ by $\operatorname{Im}(\gamma\tau)$ before applying this estimate.

**Proposition 2.** For a point $\tau=x+iy$ in the standard fundamental domain, with $y<1$,
$$
\inf_{\gamma\in\mathrm{PSL}_2(\mathbb Z)}
\max\{\operatorname{Im}(\gamma\tau),
\operatorname{Im}(\gamma\tau)^{-1}\}
=\frac1y.
\tag{13}
$$

**Proof.** The defining property of the fundamental domain gives $|c\tau+d|\ge1$ for every primitive integer pair $(c,d)$. Hence $\operatorname{Im}(\gamma\tau)=y/|c\tau+d|^2\le y<1$. The displayed maximum is at least $1/y$, and the identity transformation attains it. $\square$

For every $\sqrt3/2<y<1$, the full Fourier interval contains the nonempty fundamental-domain arc
$$
\sqrt{1-y^2}\le |x|\le1/2.
$$
On this arc, optimizing the thermal cap over the whole modular group gives exactly the main row action $2\pi a/y$, with no strict exponential separation. Subtracting the explicit vacuum or the denominator-one reference by a triangle inequality does not restore such a separation. In particular, the smaller vacuum action associated with a rational cusp of denominator at least two is not an estimate of its nonvacuum remainder.

This is a limitation of the method consisting of modular reparametrization followed by an absolute thermal bound. It does not prove that a better row reserve is false. An improvement below $4a/3$ by this route needs angular cancellation, a stronger bound inside the indicated fundamental-domain arc, or another estimate retaining correlations that (12) discards. The positive-temperature estimate (2) alone supplies none of these.

## Positive spin blocks and rational-angle functionals

A separate exact obstruction applies to functionals using only finitely many nonzero rational angular lines and a bounded order of angular differentiation. Let their angles be $x_r=p_r/q_r\notin\mathbb Z$, in lowest terms, and let their primary kernel have the form
$$
K(E,J)=\sum_r e^{2\pi iJp_r/q_r}
\sum_{\ell=0}^{m_r}J^\ell b_{r\ell}(E).
\tag{14}
$$
Thermal point evaluation, thermal derivatives, and convergent thermal integrals are all included through the functions $b_{r\ell}$. Assume the total kernel is real on physical $(E,J)$.

Choose $M>\max_r m_r$ and write
$$
A(z)=\prod_q(1+z+\cdots+z^{q-1})^M
=\sum_{k=0}^{N}A_kz^k,
\qquad A_k\in\mathbb Z_{>0},
$$
where the product uses the denominators occurring in (14). Every relevant nontrivial root of unity is a zero of multiplicity at least $M$. Therefore
$$
\sum_{k=0}^{N}A_kK(E,j+k)=0
\tag{15}
$$
for every integer $j$ and every $E$ where the kernel is defined. The coefficients describe an admissible positive integral spin block at one common energy whenever $E\ge\max_k|j+k|$.

If $K(E,J)\ge0$ for all integer $J$ with $E\ge\max(g,|J|)$, then every term in (15) is nonnegative for sufficiently large $E$, hence every term vanishes. Thus for each fixed integer $J$, the function $K(E,J)$ vanishes on an entire high-energy half-line. If it has analytic continuation to the vacuum energies, as a finite point-jet kernel does, it also vanishes on the four vacuum atoms. Such a kernel cannot separate the vacuum from all allowed primaries.

At the ST elliptic point $x=-1/2$, the simpler annihilator $(1+z)^M$ suffices. A finite ST jet has kernel $(-1)^Je^{-\pi\sqrt3E}P(E,J)$ and cannot by itself give a positive primary-gap certificate. Adding the zero-angle thermal line is outside (14), since $A(1)>0$.

The conclusion identifies the unclosed alternatives rather than claiming an angular bound: mixed zero-angle and rational-angle functionals, unbounded angular-order operations, or a nonlocal cancellation theorem remain possible. Neither the finite rational-angle block mechanism nor a generic fixed Laplacian multiplier supplies the requested sharp upper slope on its own.
