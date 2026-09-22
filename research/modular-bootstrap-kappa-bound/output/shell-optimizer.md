# Physical shell optimizer

The exact compact shell problem has an attained optimizer and, under a strict threshold-energy margin, an attained Hilbert-space dual. Its optimal output saturates the reserve only on the support of a dual normal. A wholly saturated alternating profile is therefore not forced by the physical energy-constrained problem. The optimizer can instead be characterized by a nonlocal obstacle equation, or constructed through a projection in the Schur-energy metric and a scalar threshold search.

This note uses the canonical completion, positive finite-band compression, bounded threshold row, and exact shell parameterization from [spatial-construction.md](../work/spatial-construction.md). Its object is the actual fixed-a compact shell problem, including every spin, the full Schur operator, and the exact threshold. The saturated optimizer of [shell-extrapolation-model.md](shell-extrapolation-model.md) solves a different, finite-moment problem. No new feasible κ or complete spectrum is proved here.

## Physical problem

Fix a, \(0<\kappa<\beta<\gamma<1\), \(B=\beta a\), \(C=\gamma a\), and \(A=\Omega_C\setminus\Omega_B\). All spaces below are real. On \(\mathcal H=L^2(A,d\omega)\), let S be the bounded, positive, boundedly invertible Schur operator, and let \(g,\zeta\in\mathcal H\) be the source output and threshold row. Write

\[
T=S^{-1},\qquad u=T\zeta,\qquad
\delta=s-t,\qquad d=\langle u,g\rangle+\delta.
\]

For a shell seed η, the shell output, exact threshold equation, and energy are

\[
r=g+S\eta,\qquad
\langle\zeta,\eta\rangle=\delta
\quad\Longleftrightarrow\quad\langle u,r\rangle=d,
\qquad
Q(\eta)=\langle\eta,S\eta\rangle
=\langle r-g,T(r-g)\rangle.
\tag{1}
\]

The full compact seed is \(\sigma=(w,0)+(-P_B^{-1}K\eta,\eta)\), and its energy is exactly \(Q_B^{\rm seed}+Q(\eta)\). The exterior tail estimate uses this total energy, not merely selected thermal moments.

Let H be the critical reserve restricted to A, and define

\[
\mathcal B_\varepsilon=\{r\in\mathcal H:|r|\le\varepsilon H\ \text{a.e.}\},
\qquad I(y)=\int_AH|y|\,d\omega.
\tag{2}
\]

At each fixed a, A has finite reference mass, and H and \(H^{-1}\) are bounded. Thus the box is weakly compact in \(\mathcal H\), I is finite and continuous there, and the extended functional \(r\mapsto\|r/H\|_\infty\) is convex and lower semicontinuous. The box generally has empty Hilbert-space interior; no proof below assumes otherwise. H remains an integrated spectral reserve, not a pointwise vacuum lower bound at spin openings.

Assume first \(\zeta\ne0\), and put

\[
q_\zeta=\langle\zeta,T\zeta\rangle>0,\qquad
R_{\rm th}=\frac{|\delta|}{\sqrt{q_\zeta}},\qquad
\varepsilon_{\rm th}=\frac{|d|}{I(u)}.
\tag{3}
\]

These are different thresholds. The first is the least energy radius for the scalar threshold equation alone. The second is the least relative output bound when energy is unrestricted.

## Fixed energy radius

For \(R>R_{\rm th}\), define the exact optimal reserve amplitude

\[
\varepsilon_R=\min\left\{
\|(g+S\eta)/H\|_\infty:
\langle\zeta,\eta\rangle=\delta,
\ Q(\eta)\le R^2\right\}.
\tag{4}
\]

The minimum is finite and attained. To see finiteness without assuming a bounded unconstrained minimizer, approximate the threshold-minimizing output \(g+\delta\zeta/q_\zeta\) in \(\mathcal H\) by bounded outputs. Correct the resulting small scalar threshold error with one fixed bounded output p satisfying \(\langle u,p\rangle\ne0\). The corresponding seeds converge to \(\delta u/q_\zeta\), whose energy is \(R_{\rm th}^2<R^2\). Hence sufficiently accurate approximants have finite relative norm and fit the energy radius. Attainment follows from weak compactness of the energy ball, weak closure of the threshold equation, and lower semicontinuity of the relative norm.

Write

\[
q(y,\xi)=\|S^{1/2}y-\xi S^{-1/2}\zeta\|.
\]

Then the exact dual is

\[
\boxed{\varepsilon_R=
\max_{\substack{y\in\mathcal H,\ \xi\in\mathbb R\\I(y)\le1}}
\left[\langle y,g\rangle+\xi\delta-Rq(y,\xi)\right].}
\tag{5}
\]

The value identity follows directly from the full spatial support criterion: a reserve amplitude ε is feasible exactly when

\[
|\langle y,g\rangle+\xi\delta|
\le\varepsilon I(y)+Rq(y,\xi)
\quad\hbox{for every }(y,\xi).
\tag{6}
\]

Homogeneity and symmetry give (5). Directions with y = 0 express precisely \(R\ge R_{\rm th}\). The strict inequality in (4) also guarantees attainment of the dual, as the multiplier proof below shows. This statement is stronger than simply writing a formal supremum.

## Multiplier and saturation

There are multipliers \(\xi\in\mathbb R\), \(\lambda\ge0\), and \(y\in\mathcal H\) for an optimizer in (4), satisfying

\[
r=g+S\eta,\qquad \langle\zeta,\eta\rangle=\delta,
\qquad Q(\eta)\le R^2,
\]

\[
\boxed{y=\xi u-\lambda\eta,
\qquad\lambda\,[Q(\eta)-R^2]=0,
\qquad I(y)\le1,
\qquad\langle y,r\rangle=\|r/H\|_\infty.}
\tag{7}
\]

At the optimizer, the last value in (7) equals \(\varepsilon_R\). Conversely, any threshold- and energy-feasible variables with finite relative norm satisfying (7) are optimal. If \(\varepsilon_R>0\), weighted Hölder equality forces

\[
I(y)=1,\qquad
r=\varepsilon_RH\,\operatorname{sgn}y
\quad\hbox{a.e. on }\{y\ne0\}.
\tag{8}
\]

On the set where y vanishes, (7) gives \(\lambda\eta=\xi u\), and imposes no reserve saturation. In particular, a finite-dimensional analytic zero-set argument cannot be applied to y without a new theorem about the full physical operator.

For a justified multiplier proof, consider the two-variable convex value function

\[
\varphi(d',\rho')=
\inf\{\|(g+S\eta)/H\|_\infty:
\langle\zeta,\eta\rangle=d',\ Q(\eta)\le\rho'\}.
\]

It is finite on the open region \(\rho'>(d')^2/q_\zeta\), by the bounded approximation and scalar correction used above. Its epigraph is convex. At \((\delta,R^2)\) it therefore has a finite supporting plane, whose energy slope is nonpositive. Write the two slopes as \(\xi\) and \(-\lambda/2\). This gives the complementary multiplier \(\lambda\ge0\) and makes the optimizer minimize

\[
\|(g+S\eta)/H\|_\infty
-\xi\langle\zeta,\eta\rangle+\frac\lambda2Q(\eta).
\]

The remaining term is a continuous quadratic plus a linear functional. The convex subgradient sum rule applies, and invertibility of S gives an actual Hilbert subgradient y of the relative norm with \(y=\xi u-\lambda\eta\). Its subgradient conditions are exactly the last two assertions of (7). Thus there is no hidden assumption of a nonempty interior for the pointwise box.

When \(\lambda>0\), (7) gives \(q(y,\xi)=\lambda R\). Substitution shows equality in (5); for \(\lambda=0\), q vanishes and equality follows directly. This verifies dual attainment.

If \(\varepsilon_R>\varepsilon_{\rm th}\), every such multiplier has \(\lambda>0\). Indeed \(\lambda=0\) would give \(y=\xi u\), and (7)–(8) would attain the threshold-only amplitude \(|d|/I(u)\). Therefore in this case the energy radius is saturated and the optimizer is unique: the Lagrangian has the strictly convex quadratic term \(\lambda Q/2\). At \(\varepsilon_R=\varepsilon_{\rm th}\), uniqueness and energy saturation require separate examination.

## Exact counterexample to full saturation

The following example includes a nonzero threshold row and a strict threshold-energy margin. Take \(\mathcal H=L^2(0,1)\), \(S=I\), \(H=1\), \(g(x)=x\), \(\zeta=u=1\), and

\[
\delta=-\frac18,\qquad R^2=\frac1{24}>
R_{\rm th}^2=\frac1{64}.
\]

The unique optimizer is

\[
\varepsilon_R=\frac12,\qquad
r_*(x)=\min\{x,1/2\},\qquad
\eta_*(x)=-(x-1/2)_+.
\tag{9}
\]

Its threshold is \(\int_0^1\eta_*=-1/8\), and its energy is \(\int_{1/2}^1(x-1/2)^2dx=1/24\). Any output with bound \(|r|\le\varepsilon<1/2\) has energy at least \((1-\varepsilon)^3/3>1/24\), so no smaller amplitude works, even before imposing the threshold. The optimizer is unsaturated on the interval \((0,1/2)\).

The exact dual certificate is

\[
\xi=0,\qquad\lambda=8,\qquad
y(x)=8(x-1/2)_+,
\qquad I(y)=1.
\]

Here \(\langle y,g\rangle=5/6\) and \(Rq(y,0)=1/3\), giving the dual value 1/2. The example does not model the numerical physical S. It disproves any assertion that the structural compact-shell hypotheses alone force full bang-bang saturation.

## Fixed reserve and least energy

A useful constructive form reverses the two budgets. For \(\varepsilon\ge\varepsilon_{\rm th}\), let

\[
F_\varepsilon=
\min_{\substack{r\in\mathcal B_\varepsilon\\\langle u,r\rangle=d}}
\frac12\langle r-g,T(r-g)\rangle.
\tag{10}
\]

The minimizer is unique, since T is positive and boundedly invertible. The minimum exists by weak compactness; feasibility is precisely \(|d|\le\varepsilon I(u)\). The full shell criterion for these fixed budgets is simply \(2F_\varepsilon\le R^2\). The function \(\varepsilon\mapsto F_\varepsilon\) is convex and nonincreasing, continuous above \(\varepsilon_{\rm th}\), and right-continuous at that endpoint by weak compactness. Bounded approximation with exact threshold correction gives \(F_\varepsilon\to\delta^2/(2q_\zeta)\) as ε tends to infinity. Consequently (4) can be solved through the monotone budget test

\[
\varepsilon_R=\min\{\varepsilon\ge\varepsilon_{\rm th}:
2F_\varepsilon\le R^2\},
\]

with a scalar reserve search outside the projection and threshold search below. This does not provide a uniform complexity bound as a grows. The exact half-energy dual is

\[
\boxed{F_\varepsilon=
\sup_{y\in\mathcal H,\ \xi\in\mathbb R}
\left[\langle y,g\rangle+\xi\delta-\varepsilon I(y)
-\frac12q(y,\xi)^2\right].}
\tag{11}
\]

This value identity has no duality gap, even at the extremal threshold \(|d|=\varepsilon I(u)\). It follows either by optimizing homogeneous scale in (6), or by conjugacy of the closed convex scalar threshold value function. In the scaling argument, a direction with \(q=0\) cannot have positive linear excess when the threshold is feasible; directions with positive q give the exact least feasible energy radius.

If \(|d|<\varepsilon I(u)\), the supremum is attained. The scalar value function obtained by varying \(\langle u,r\rangle\) is finite on the interior of \([-\varepsilon I(u),\varepsilon I(u)]\), so it has a supporting slope. The resulting necessary and sufficient conditions are

\[
\eta=T(r-g)=\xi u-y,
\qquad r\in\mathcal B_\varepsilon,
\qquad\langle u,r\rangle=d,
\qquad y\in N_{\mathcal B_\varepsilon}(r).
\tag{12}
\]

The normal cone is defined by \(\langle y,z-r\rangle\le0\) for every z in the box. Pointwise, y is nonnegative on the upper active set, nonpositive on the lower active set, and zero where \(|r|<\varepsilon H\). Hence (12) has the same partial saturation structure as (8).

At the endpoint \(|d|=\varepsilon I(u)\), a finite scalar multiplier need not exist. For example, on \(L^2(0,1)\), take \(S=I\), \(g=0\), \(H=1\), \(u=\zeta=x\), \(\varepsilon=1\), and \(d=1/2\). The threshold forces \(r=1\) almost everywhere. Formula (12) would require \(y=\xi x-1\ge0\) almost everywhere, impossible for finite ξ. The primal still attains its unique minimum, and (11) remains a supremum with the correct value.

## Projection and obstacle equation

For every real ξ, define

\[
r_\xi=\operatorname{proj}^{T}_{\mathcal B_\varepsilon}(g+\xi\zeta)
=\arg\min_{r\in\mathcal B_\varepsilon}
\frac12\|r-g-\xi\zeta\|_T^2.
\tag{13}
\]

This is a projection in the full nonlocal T metric. It is generally not pointwise clipping of \(g+\xi\zeta\). The map \(m(\xi)=\langle u,r_\xi\rangle\) is continuous and nondecreasing, with

\[
|m(\xi)-m(\xi')|\le q_\zeta|\xi-\xi'|,
\qquad
\lim_{\xi\to\pm\infty}m(\xi)=\pm\varepsilon I(u).
\tag{14}
\]

The first assertions follow from the two projection inequalities; more precisely,

\[
(\xi-\xi')[m(\xi)-m(\xi')]
\ge\|r_\xi-r_{\xi'}\|_T^2.
\]

For the endpoint limits, compare the minimized objective with the extremal-threshold box profile; its bounded quadratic cost is dominated by the linear ξ term. Therefore, when \(|d|<\varepsilon I(u)\), a monotone scalar search finds ξ with \(m(\xi)=d\). The resulting output is exactly the unique minimizer in (10). At an extremal threshold, the corresponding \(\xi\to\pm\infty\) projections converge strongly to the unique minimum-energy output on that threshold face, even when no finite multiplier exists. Weak compactness identifies the only possible limit, and convergence of the strictly convex quadratic energy gives strong convergence.

For a concrete projection iteration, choose \(0<\tau<2/\|T\|\) and set

\[
r^{k+1}=\operatorname{clip}_{[-\varepsilon H,\varepsilon H]}
\left(r^k-\tau[T(r^k-g)-\xi u]\right).
\tag{15}
\]

Since T is bounded, positive, and coercive, this map is a contraction in \(\mathcal H\); its factor is at most \(\max_{t\in[\|S\|^{-1},\|T\|]}|1-\tau t|<1\). Thus the iteration converges to (13). This is an exact operator algorithm, not a finite spectral discretization or an a-uniform cost bound. The conditioning may still be exponentially poor.

One can also eliminate the threshold multiplier from (11). Define

\[
g_{\rm th}=g+\frac\delta{q_\zeta}\zeta,
\qquad
S_\perp=S-\frac{\zeta\otimes\zeta}{q_\zeta}.
\]

The operator \(S_\perp\) is positive semidefinite with kernel \(\operatorname{span}\{u\}\). Optimizing the scalar ξ gives

\[
F_\varepsilon=\frac{\delta^2}{2q_\zeta}
+\sup_y\left[
\langle y,g_{\rm th}\rangle-\varepsilon I(y)
-\frac12\langle y,S_\perp y\rangle\right].
\tag{16}
\]

At an attained optimum, the exact obstacle equation and seed reconstruction are

\[
r=g_{\rm th}-S_\perp y\in\mathcal B_\varepsilon,
\qquad y\in N_{\mathcal B_\varepsilon}(r),
\]

\[
\eta=\frac{\delta+\langle y,\zeta\rangle}{q_\zeta}u-y.
\tag{17}
\]

This reconstructs the full shell lift and enforces its threshold exactly. It is not a reconstruction from finitely many moments.

## Certificate and candidate correction

There is an explicit primal–dual gap. For any box-feasible, exactly threshold-feasible r, set \(\eta=T(r-g)\). For any \(y\in\mathcal H\) and ξ, let \(D_\varepsilon(y,\xi)\) denote the bracket in (11). Then

\[
\boxed{
\frac12Q(\eta)-D_\varepsilon(y,\xi)
=\frac12\|S^{1/2}(\eta+y-\xi u)\|^2
+\int_A[\varepsilon H|y|-yr]\,d\omega.}
\tag{18}
\]

Both terms on the right are nonnegative. Thus a feasible r with \(Q(\eta)\le R^2\) is a complete compact-shell certificate, whereas any dual pair with \(2D_\varepsilon(y,\xi)>R^2\) rigorously excludes the proposed budgets. A small gap bounds the distance to the unique optimizer in the T norm. These statements require continuous pointwise and operator bounds; matching values on a finite grid does not certify them.

For use with a candidate from the extrapolation model, suppose a genuine physical numerator \(r_0\) obeys \(|r_0|\le(\varepsilon-\sigma)H\), where \(\sigma>0\), and let \(e=d-\langle u,r_0\rangle\). The explicit bounded direction

\[
p=\frac{H\operatorname{sgn}u}{I(u)},\qquad
r=r_0+ep
\tag{19}
\]

repairs the threshold exactly and retains the box whenever \(|e|\le\sigma I(u)\). Its physical energy satisfies

\[
\sqrt{\langle r-g,T(r-g)\rangle}
\le\sqrt{\langle r_0-g,T(r_0-g)\rangle}
+|e|\sqrt{\langle p,Tp\rangle}.
\tag{20}
\]

Alternatively, \(p=\zeta/q_\zeta\) has the least possible correction energy \(\langle p,Tp\rangle=1/q_\zeta\); it preserves the reserve if \(|e|\|\zeta/H\|_\infty/q_\zeta\le\sigma\). Neither bound asserts that this correction is asymptotically cheap: the displayed true Schur quantities must be estimated. After threshold correction, the projection characterization supplies the smallest energy achievable under the same reserve and threshold, and (18) supplies a certificate.

## Boundary and physical scope

At \(R=R_{\rm th}\), the threshold equation forces the unique seed \(\eta=\delta u/q_\zeta\). Its relative output may or may not be finite in an abstract Hilbert model, and even when finite the dual in (5) need not attain. For example, on \(L^2(0,1)\), take \(S=I\), \(H=1\), \(\zeta=1\), \(\delta=R>0\), and \(g(x)=x-R\). Then \(r(x)=x\) and \(\varepsilon_R=1\), but no nonzero Hilbert norming functional can be supported on the null set where x reaches its essential supremum. The strict radius premise in (4) is therefore substantive.

If \(\zeta=0\), feasibility requires \(\delta=0\); otherwise the problem is empty. When both vanish, omit ξ and every scalar threshold condition. The same conclusions hold with the strict energy condition \(R>0\), and the minimum-energy box projection needs no scalar search.

The limiting finite-moment model has a dual in a finite-dimensional analytic span. Its nonzero dual function has a null zero set, which forces an almost everywhere saturated alternating optimizer. In the physical problem the dual is \(y=\xi u-\lambda\eta\), with η determined by the full nonlocal S. No corresponding zero-set theorem has been supplied. The exact example (9) shows why it cannot follow from convexity, positivity, or threshold control alone.

A finite collection of exact physical window equations still does not determine \(Q(\eta)\), the full output, or its threshold. A model density becomes a candidate for the present theorem only after it is converted, with its coordinate Jacobian and spin weights, into an actual numerator on A. Equations (1), (17), and (18) then test the full physical problem. Atomic markers remain separate ordinary-measure repairs, as in the spatial criterion; they are not silently inserted into a Hilbert seed. The remaining research task is to estimate these exact optimizer values at the required exponential scale and then complete the inherited positive-integer spectrum construction.

The independent [review](../work/shell-optimizer-review.md) checks the full argument, including the strict-radius multiplier proof, endpoint nonattainment, exact projection and gap formulas, and the counterexample to full saturation.

The subsequent [full operator compression](operator-compression.md) gives an exact finite-coefficient proxy of this optimization with controlled inverse, energy, and threshold errors. Its finite-rank matrix retains the identity on the orthogonal complement. Strict reserve and energy margins can turn a proxy candidate into a true compact repair; the continuous coefficient integrals and optimizer bounds still require certification.
