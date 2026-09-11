# Crossing completeness on a closed domain

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). This note proves a convergence lemma and a dual-completeness theorem for a positive-measure relaxation. It also identifies precisely what does not transfer to the discrete integer class with strict chiral exclusion.

## Result

There are two exact statements.

* A positive spectrum with integer spin, one finite thermal moment below the elliptic height, and every exact elliptic coefficient constraint automatically has thermal convergence at every positive temperature and full \(S,T\) invariance.
* On a closed support domain above a mildly superthreshold gap, one positive thermal crossing pair together with the complete elliptic hierarchy is complete for excluding positive measures for the reduced kernels. If no finite certificate exists in that hierarchy, an exact positive modular measure for those kernels exists on that closed domain. Boundary kernels need not belong to \(\mathcal T_c\).

The first statement converts local modular data into convergence of the original positive spectral sum, rather than merely an analytic continuation of its value. The second uses the thermal pair as a compactness bound. Neither statement turns a positive real measure into an integer spectrum, or removes a finite-dimension chiral boundary atom.

## Notation

Fix \(c>1\), and set

$$
a=\frac{c-1}{12},\qquad
r=\frac{\sqrt3}{2},\qquad
\rho=-\frac12+ir.
$$

Let \(\mu\) be a positive locally finite measure supported on

$$
\{(\Delta,J):\Delta\geq g>0,\quad J\in\mathbb Z,\quad |J|\leq\Delta\}.
\tag{1}
$$

For the convergence lemma, the weak inequality in (1) is intentional. Define

$$
\begin{aligned}
M(y)&=\int e^{-2\pi y\Delta}\,d\mu(\Delta,J),\\
F(x+iy)&=V_c(x+iy)+
\int\sqrt y\,e^{-2\pi y(\Delta-a)}e^{2\pi ixJ}\,d\mu,\\
V_c(x+iy)&=\sqrt y\,e^{2\pi ay}
|1-e^{2\pi ix-2\pi y}|^2.
\end{aligned}
\tag{2}
$$

The vacuum term is fixed with coefficient one. At a boundary point \(\Delta=|J|\), the integral still uses the limit of the nondegenerate block. It is not silently reinterpreted as an ordinary nonchiral primary.

“Every elliptic constraint” means all forbidden coefficients of the convergent germ defined in [the exact basis](elliptic-basis.md):

$$
w=\frac{\tau-\rho}{\tau-\bar\rho},\qquad
z=\frac{\bar\tau-\bar\rho}{\bar\tau-\rho},\qquad
\mathcal H(w,z)=(1-wz)^{-1/2}F(\tau(w),\bar\tau(z)),
$$

$$
[w^pz^q]\mathcal H=0
\quad\text{for all }p-q\not\equiv0\pmod3.
\tag{3}
$$

The complete set of coefficients is meant, including the information odd under spin reflection. Finite truncations, or only the vertical derivatives, are insufficient for the arguments below.

## One moment forces global convergence

**Theorem.** Suppose

$$
M(y_*)<\infty
\quad\text{for one }0<y_*<r,
\tag{4}
$$

and all constraints (3) hold. Then \(M(y)<\infty\) for every \(y>0\), and \(F\) is fully modular invariant.

**Proof, analytic germ.** Let

$$
\sigma=\inf\{y>0:M(y)<\infty\}.
$$

Positivity implies convergence for every \(y>\sigma\), and \(\sigma\leq y_*<r\). Complexifying \(x,y\), the bound

$$
\left|e^{-2\pi y\Delta+2\pi ixJ}\right|
\leq e^{-2\pi(\operatorname{Re}y-|\operatorname{Im}x|)\Delta}
\tag{5}
$$

gives locally normal convergence whenever
\(\operatorname{Re}y-|\operatorname{Im}x|>\sigma\).
Polynomial factors from derivatives are absorbed by a smaller positive damping margin. Thus \(F\) is real analytic on \(y>\sigma\), and the germ in (3) is an actual convergent germ.

The stabilizer \(ST\) acts by
\((w,z)\mapsto(\omega^2w,\omega z)\), where \(\omega=e^{2\pi i/3}\).
Equation (3) therefore implies local \(ST\) invariance. The multiplier \((1-wz)^{-1/2}\) is itself invariant and may be removed.

**Proof, connected crossing domain.** If \(\sigma>0\), both \(F(\tau)\) and \(F(ST\tau)\) are defined on

$$
\begin{aligned}
D_\sigma
&=\{x+iy:y>\sigma,\quad \operatorname{Im}ST(x+iy)>\sigma\}\\
&=\left\{y>\sigma,\quad
(x+1)^2+
\left(y-\frac1{2\sigma}\right)^2
<\frac1{4\sigma^2}\right\}.
\end{aligned}
\tag{6}
$$

This is the intersection of a disk and a half-plane, hence is connected. It contains \(\rho\). The real analytic identity theorem extends the local equality throughout \(D_\sigma\).

Integer spin already gives \(T\) periodicity wherever the spectral sum converges. Evaluate the extended equality at \(\tau=-1+iy\), for which \(ST\tau=i/y\). It follows that

$$
F(iy)=F(i/y),\qquad \sigma<y<1/\sigma.
\tag{7}
$$

No separate thermal crossing equality was assumed.

**Proof, positivity at the abscissa.** Write \(v(y)=(1-e^{-2\pi y})^2\). Equation (7) gives

$$
M(y)=\frac1y e^{2\pi a(1/y-y)}
[v(1/y)+M(1/y)]-v(y).
\tag{8}
$$

If \(\sigma>0\), then \(\sigma<r<1\), so \(1/\sigma>\sigma\). The right-hand side of (8) is holomorphic in a complex neighborhood of \(y=\sigma\). It analytically continues \(M\) across its putative positive abscissa.

For completeness, positivity rules this out by an elementary Taylor argument. Suppose the continuation is holomorphic on a disk of radius \(R\) centered at \(\sigma\). Choose
\(0<\delta<\min(R/4,\sigma/2)\) and \(s_0=\sigma+\delta\).
The Taylor series at \(s_0\) converges at \(s_0-2\delta\). Termwise differentiation at \(s_0>\sigma\) and Tonelli's theorem give

$$
\begin{aligned}
\sum_{n\geq0}\frac{(-2\delta)^n}{n!}M^{(n)}(s_0)
&=\int e^{-2\pi s_0\Delta}
\sum_{n\geq0}\frac{(4\pi\delta\Delta)^n}{n!}\,d\mu\\
&=M(\sigma-\delta)<\infty.
\end{aligned}
\tag{9}
$$

All terms of the repeated integral are nonnegative. This contradicts the definition of \(\sigma\), proving \(\sigma=0\). The same positive-coefficient argument is the classical abscissa theorem: see Hardy–Riesz, *The General Theory of Dirichlet's Series* (1915), [Theorem 10, printed p. 10, publisher excerpt](https://assets.cambridge.org/97811074/93872/excerpt/9781107493872_excerpt.pdf). Equation (9) gives the measure version directly and does not require discrete coefficients.

Now \(F\) is real analytic throughout \(\mathbb H\). The initial local \(ST\) equality extends over all of \(\mathbb H\); combined with \(T\), it gives \(S\) and full modular invariance. This completes the proof.

The strict damping margin \(y_*<r\), positivity, and the full infinite set of exact constraints are essential to the stated proof. The theorem does not require integer multiplicities or strict exclusion of \(|J|=\Delta\).

## A coercive thermal pair

Fix \(0<y<r\) and use the thermal functional

$$
\mathscr H_y[F]=F(iy)-F(i/y).
$$

On a primary with \(E=\Delta-a\), its action is

$$
H_y(E)=
\sqrt y\,e^{-2\pi yE}
-y^{-1/2}e^{-2\pi E/y}.
\tag{10}
$$

Define

$$
h_y=\frac{\log(1/y)}{2\pi(1/y-y)}.
$$

If

$$
g>a+h_y,
\tag{11}
$$

then

$$
\begin{aligned}
H_y(\Delta-a)
&=\sqrt y\,e^{-2\pi y(\Delta-a)}
\left[1-y^{-1}e^{-2\pi(1/y-y)(\Delta-a)}\right]\\
&\geq
\delta_g\sqrt y\,e^{2\pi ay}e^{-2\pi y\Delta},
\end{aligned}
\tag{12}
$$

where
\(\delta_g=1-y^{-1}e^{-2\pi(1/y-y)(g-a)}>0\).
The vacuum action is strictly negative:

$$
\mathscr H_y[V_c]
=\sqrt y\,e^{2\pi ay}v(y)
-y^{-1/2}e^{2\pi a/y}v(1/y)<0.
$$

Each positive factor in the second term is larger than its counterpart in the first. Put \(C=-\mathscr H_y[V_c]>0\). Consequently the single equality

$$
\int H_y(\Delta-a)\,d\mu=C
\tag{13}
$$

gives a uniform bound on \(M(y)\). For fixed \(\varepsilon>0\), a hypothetical gap \((1/12+\varepsilon)c\) satisfies (11) at sufficiently large \(c\).

## Exact completeness on a closed support domain

Let \(K\) be a closed subset of (1), with the subspace topology inherited from \(\mathbb R_{\geq0}\times\mathbb Z\), and suppose (11) holds. Enumerate all elliptic constraints by \(D_i\), \(i\geq1\). Let \(v_i=D_i[V_c]\) and \(k_i(\Delta,J)=D_i[K_{\Delta-a,J}]\).

The [exact Laguerre formula](elliptic-basis.md#primary-coefficient) shows that every \(k_i\) is a real polynomial in \((\Delta,J)\), times \((-1)^Je^{-2\pi r(\Delta-a)}\), with a fixed normalization factor. Because \(|J|\leq\Delta\) and \(r>y\),

$$
f_i(\Delta,J)=\frac{k_i(\Delta,J)}{H_y(\Delta-a)}
\tag{14}
$$

is continuous on \(K\) and tends to zero uniformly as \(\Delta\to\infty\). Local compactness and the closed support condition imply that it extends continuously to the one-point compactification \(K^\infty=K\cup\{\infty\}\), by \(f_i(\infty)=0\). If \(K\) is already compact, one may simply adjoin an isolated auxiliary point.

**Completeness theorem.** Exactly one of the following exists:

1. A positive locally finite measure \(\mu\) on \(K\), with all-temperature convergence and full modular invariance of (2).
2. A finite functional

    $$
    L=\alpha\mathscr H_y+\sum_{i\in I}\beta_iD_i,\qquad \alpha\geq0,
    $$

    whose primary action is nonnegative everywhere on \(K\), and whose vacuum action is strictly positive.

The second alternative uses no spin or dimension cutoff.

**Proof, compact normalized moment problem.** Set \(b_i=-v_i/C\). Consider probability measures \(\nu\) on the compact space \(K^\infty\), and impose

$$
\int f_i\,d\nu=b_i.
\tag{15}
$$

If every finite subset of these constraints is feasible, compactness of probability measures on a compact space and the finite-intersection property give a probability measure satisfying them all.

If a finite subset is infeasible, its moment image is a compact convex subset of a finite-dimensional real space. Strict separation gives real \(\beta_i\) such that

$$
\sum_i\beta_ib_i
<
m:=\min_{K^\infty}\sum_i\beta_if_i.
$$

Choose \(\alpha=-m\). Then

$$
\alpha H_y+\sum_i\beta_ik_i
=H_y\left(\alpha+\sum_i\beta_if_i\right)\geq0
$$

on \(K\), while

$$
L[V_c]
=-\alpha C+\sum_i\beta_iv_i
=C\left(m-\sum_i\beta_ib_i\right)>0.
\tag{16}
$$

Thus infeasibility produces precisely a finite certificate of the stated form.

**Proof, remove the auxiliary point.** In the absence of a certificate, choose \(\nu\) satisfying every constraint (15), and define

$$
d\mu=\frac{C}{H_y(\Delta-a)}\,d\nu\big|_K.
\tag{17}
$$

The measure is locally finite, since \(H_y\) is bounded away from zero on each compact subset of \(K\). Equation (12) gives \(M(y)<\infty\), and (14)–(15) give every exact elliptic equation

$$
v_i+\int k_i\,d\mu=0.
$$

The preceding convergence theorem therefore makes \(F\) fully modular and thermally convergent at every temperature. In particular, the thermal equality (13) now holds automatically. But (17) also gives

$$
\int H_y\,d\mu=C\,\nu(K).
$$

Hence \(\nu(K)=1\), and \(\nu(\{\infty\})=0\). The auxiliary mass that might have represented loss of normalization at infinity is forced to vanish.

Conversely, a fully modular positive measure on \(K\) annihilates all the functionals used above. Its existence contradicts strict vacuum positivity and nonnegative primary action of a certificate. This proves the dichotomy.

This is a fixed-\(c\) theorem for the complete hierarchy. It does not bound the order of the first certificate, give its numerical conditioning, or justify an interchange of the large-\(c\) and derivative-order limits.

For the full closed cone \(K=\{\Delta\geq g,J\in\mathbb Z,|J|\leq\Delta\}\), a nontrivial certificate actually has \(\alpha>0\), so its thermal coefficient can be normalized to one. A negative \(\alpha\) is impossible because the thermal kernel decays more slowly than the elliptic contribution as \(\Delta\to\infty\) at fixed \(J\). If \(\alpha=0\), its primary action has the form \((-1)^Je^{-2\pi r(\Delta-a)}P(\Delta,J)\) for a finite polynomial. For each sufficiently large \(\Delta\), positivity at \(J=0,\ldots,D+1\), where \(D\) bounds the polynomial degree, and the vanishing \((D+1)\)-st finite difference imply that every one of those values is zero: the finite-difference identity is a positive binomial sum of the quantities \((-1)^JP(\Delta,J)\). Polynomial uniqueness then gives \(P=0\), including zero action on the four virtual vacuum blocks. A positive vacuum action is impossible. This strict-positivity statement for the thermal coefficient need not hold on an arbitrary restricted \(K\).

## Integer finite-feasibility consequence

There is a separate compactness statement that does preserve integrality.

Suppose, for every \(N\), a positive integer counting measure \(\mu_N\) on the same closed \(K\) satisfies the thermal equality (13) and the first \(N\) exact elliptic constraints. More generally, residuals in each fixed elliptic constraint may tend to zero. Then an exact fully modular positive integer counting measure on \(K\) exists.

Indeed, (12) gives uniform local mass bounds. A subsequence converges vaguely, and the thermal moment of its limit is finite by lower semicontinuity. Every elliptic kernel has a uniformly controlled tail:

$$
|k_i(\Delta,J)|
\leq C_i(1+\Delta)^{d_i}e^{-2\pi r\Delta},
$$

while \(M_N(y)\) is uniformly bounded. Since \(r>y\), every fixed elliptic equation passes to the limit. The convergence theorem supplies all-temperature convergence and full modularity, including the thermal equality that could not initially be passed at the weaker damping \(y\).

Positive integer counting measures are closed under locally finite vague limits; a proof is recorded in [the construction audit](construction-route.md#poincaré-completion-and-discreteness). Thus the limit retains integer multiplicity and only finitely many pairs below any fixed dimension.

This statement assumes integer feasibility of the finite problems. Absence of a *linear* certificate only proves feasibility in a convex positive-measure class and cannot supply that assumption. For example, even the elementary linear constraint that an unknown nonnegative mass equal \(1/2\) has a positive real solution and no separating linear certificate, but has no integer solution. This example explains the convexity obstruction; it is not offered as torus data.

## Chiral boundary and vacuum

The strict domain required for \(\mathcal T_c\),

$$
K_g^\circ=\{(\Delta,J):\Delta\geq g,\ J\in\mathbb Z,\ |J|<\Delta\},
$$

is not closed. A simple topology test is

$$
\mu_n=\delta_{(\Delta,J)=(m+2/n,m)}
\longrightarrow
\delta_{(m,m)}
$$

for an integer \(m>g\). These are positive integer measures, and every thermal moment and elliptic polynomial moment converges. The limiting left or right weight vanishes. This example does not claim finite or full modular feasibility; it shows that the available topology alone cannot preserve strict chiral exclusion.

The separate [chiral-boundary construction](chiral-boundary-limit.md) establishes the stronger modular diagnostic. At \(c=2\) and gap \(1/2\), strict finite integer spectra satisfying every prescribed finite elliptic truncation and the thermal equality can converge at every positive temperature to a fully modular closed-cone spectrum with boundary atoms. An explicit positive two-boson decomposition and an invertible finite dimension-adjustment map establish the result. Thus the topological defect can occur in the actual finite hierarchy with its coercive normalization; it is not only an artifact of the single-atom example above.

Moreover, every finite functional considered here is continuous at \(\Delta=|J|\). Nonnegativity on the strict physical domain automatically implies nonnegativity on its closure. Hence this functional family cannot separate a boundary-supported witness merely by the strict inequality in the support definition.

The boundary block has a concrete character interpretation:

$$
\chi_{0,\mathrm{nd}}^{(c)}
=\frac{q^{-(c-1)/24}}{\eta}
=\chi_0^{(c)}+\chi_1^{(c)}.
\tag{18}
$$

For example, a limiting block with \((h,\bar h)=(m,0)\) becomes
\(\chi_m\overline{\chi_0}+\chi_m\overline{\chi_1}\).
It contains a chiral primary at dimension \(m\), and an ordinary primary at dimension \(m+1\). Positivity survives this decomposition, but eligibility in \(\mathcal T_c\) does not.

An explicit sufficient condition for eligibility of an integer compactness limit is **uniform local separation from the chiral boundary**: for every finite \(D\), there is \(t_D>0\), independent of the truncation index, such that every supported pair with \(\Delta\leq D\) obeys \(\Delta-|J|\geq t_D\). This does not require a uniform twist gap over the entire spectrum. No proof currently derives this local condition from the stated high-gap hypothesis and modular constraints.

The vacuum coefficient itself is fixed throughout the fixed-\(c\) argument. Since \(\Delta\geq g>0\), nonvacuum support cannot converge to the identity. Equation (18) cannot create an additional full vacuum because both chiral weights cannot vanish at positive dimension. Thus the issue here is chiral boundary formation, not loss or multiplication of the prescribed vacuum.

## Verification and implication for C

The analytic-continuation theorem was independently checked and accepted, including a separate review of the connected overlap domain. The normalized separation signs, removal of mass at infinity, integer finite-feasibility consequence, and support qualifications were independently checked and accepted. The final scope distinguishes a full positive measure for the reduced kernels on a closed domain, an integer limit under integer finite feasibility, and strict nonchiral admissibility.

The result closes one logical gap in using the mixed hierarchy: a single coercive thermal pair can provide enough compactness for complete elliptic data to reconstruct exact crossing. It does not establish that every high-gap torus spectrum has a finite linear exclusion, because the linear relaxation still permits real weights, continuous components, and chiral boundary support. Removing those remaining distinctions, or proving the desired bound already in this stronger relaxation, is additional work required for Conjecture C.
