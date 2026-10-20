# Actual-input initialization of a canonical background

The finite initialization can retain a rescaled part of the actual admissible real spectrum, preserve the mass of every affected spin row, and remove selected physical crossing directions without changing the rounded tail. The resulting all-order error has a source-dependent bound involving a centered Gram matrix of the actual input. This gives a concrete initialization condition for the canonical background; it does not yet prove that the condition holds for a sequence attaining the real extremal gap.

The [entry](../ENTRY.md) was reread in full. The input is the physical trace quotient and nonlinear node-motion theorem in [trace quotient](trace-quotient.md), the continuous source construction in [canonical background](canonical-background.md), and the actual-input thermal bound in [input reserve](input-reserve.md). The `physical_cell` helper supplied the actual-band Gram argument, the uncentered projection estimate, and the first-jet reweight formula. The centered, mass-preserving initialization and its fixed-tail consequence are new deductions here. These deductions have not been independently reviewed.

## Setting

Let $\nu$ be an admissible positive real primary spectrum with canonical vacuum $v_a$ and positive shifted gap $g$. Thus

$$
\langle f,v_a+\nu\rangle=0
\tag{1}
$$

for every physical crossing test $f$. Integer spin is retained throughout.

Fix $s\ge8$ and write

$$
B_s(f)=\sum_{J\in\mathbb Z}\int_{|J|}^{\infty}
(1+E)^s|\partial_E f(E,J)|^2\,dE.
\tag{2}
$$

The physical trace quotient completed in this norm is denoted by $\mathcal H_s$. All physical tests below mean finite real combinations of physical crossing derivatives; statements then extend to this completion when a continuous norm is displayed. In particular, evaluation at a physical point $x=(E,J)$ has a Riesz vector $k_x\in\mathcal H_s$ with

$$
f(E,J)=\langle f,k_x\rangle_{\mathcal H_s},
\qquad
\|k_x\|_{\mathcal H_s}^2
\le\frac{(1+E)^{1-s}}{s-1}.
\tag{3}
$$

This follows by writing $f(E,J)=-\int_E^\infty\partial_Ef(t,J)\,dt$ and applying weighted Cauchy--Schwarz. Also, for two points on the same row,

$$
\|k_{(E,J)}-k_{(F,J)}\|_{\mathcal H_s}^2
\le
\min\left\{
\int_{\min(E,F)}^{\max(E,F)}(1+t)^{-s}\,dt,\,
C_{1,s}^2|E-F|^2
\right\}.
\tag{4}
$$

The first bound is weighted Cauchy--Schwarz; the second uses the uniform first-energy-derivative bound from the differentiated physical reproducer.

Let $\zeta$ be an exactly modular signed primary background with the same canonical vacuum:

$$
\langle f,v_a+\zeta\rangle=0.
\tag{5}
$$

It is supported in the physical cone, may include scalar threshold mass, is locally of finite total variation, and has absolute convergence at every positive temperature. Let $\delta_{\mathrm{edge}}$ be a possible infinite redistribution of its high-spin edge bands. Assume:

* $\delta_{\mathrm{edge}}$ has zero mass on every row and is thermally absolutely convergent.
* Its physical source $e(f)=\langle f,\delta_{\mathrm{edge}}\rangle$ belongs to $\mathcal H_s^*$.
* Outside finitely many bounded row intervals, $\zeta+\delta_{\mathrm{edge}}$ is positive, has gap at least $g$, and has the all-row density needed for the trace sampling theorem.

The moment-matching redistribution in [canonical background](canonical-background.md) has the first two properties. The argument below does not require a boost or a particular construction of $\zeta$. In particular, it does not assume an unproved uniform comparison between a boost width and a nonlinear correction radius.

## A positive prefix with zero row-mass error

Choose a finite set of exceptional rows $\mathcal J$. For each $J\in\mathcal J$, choose $B_J>g$ and set

$$
\begin{aligned}
K_J&=[|J|,B_J]\times\{J\},\\
m_J^\zeta&=\zeta_J([|J|,B_J]),\\
m_J^\nu&=\nu_J([g,B_J]).
\end{aligned}
\tag{6}
$$

Enlarge the $B_J$ so that

$$
m_J^\zeta>0,\qquad m_J^\nu>0,
\tag{7}
$$

and so that $\zeta+\delta_{\mathrm{edge}}$ is positive above $B_J$. The edge redistribution may be started above these finitely many rows and cutoffs.

For each fixed row, condition (7) is eventually available in the canonical-tail setting. The actual input has unbounded support on that row, by the accepted fixed-row thermal asymptotic. The canonical signed background has an eventually positive tail of infinite mass, whereas its initial signed mass is finite. Only finitely many rows require this choice. Rows outside $\mathcal J$ can be left unchanged; one need not use a common energy cutoff that continually introduces additional rows.

Define

$$
r_J=\frac{m_J^\zeta}{m_J^\nu}>0,
\qquad
d\mu_J=r_J\,d\nu_J\big|_{[g,B_J]},
\tag{8}
$$

and replace $\zeta$ on $K=\bigcup_{J\in\mathcal J}K_J$ by $\mu=\sum_{J\in\mathcal J}\mu_J$. The resulting background is

$$
\bar\nu
=\mu+(\zeta+\delta_{\mathrm{edge}})\big|_{K^c}.
\tag{9}
$$

It is positive, retains the actual input gap $g$, and has absolute convergence at every positive temperature. Its compact initialization discrepancy

$$
\eta_0=\mu-\zeta|_K
\tag{10}
$$

satisfies the exact rowwise identity

$$
\eta_{0,J}([|J|,\infty))=0.
\tag{11}
$$

The complete canonical crossing defect is therefore

$$
D=e+\eta_0\in\mathcal H_s^*.
\tag{12}
$$

This is an actual-input choice of the finite prefix. It neither invents finite ordinary density where the input may be atomic nor replaces the input's multiplicities by integers prematurely.

For $J\in\mathcal J$, put

$$
H_J(E)=\eta_{0,J}([|J|,E]).
\tag{13}
$$

Equation (11) makes $H_J$ vanish above $B_J$. Stieltjes integration by parts, including any scalar threshold atom, gives

$$
\eta_0(f)
=-\sum_{J\in\mathcal J}\int_{|J|}^{B_J}
H_J(E)\partial_Ef(E,J)\,dE.
\tag{14}
$$

Consequently,

$$
\boxed{
\|\eta_0\|_{\mathcal H_s^*}
\le
\left[
\sum_{J\in\mathcal J}\int_{|J|}^{B_J}
\frac{|H_J(E)|^2}{(1+E)^s}\,dE
\right]^{1/2}.
}
\tag{15}
$$

This is a transport discrepancy of the actual prefix. An atomic input and a continuous smoothing can be far apart in total variation while the right side of (15) is small.

There is also an exact use of input modularity. Since $\nu-\zeta$ annihilates every physical test, the compact part of (12) can be written

$$
\eta_0(f)
=
\langle f,(\zeta-\nu)|_{K^c}\rangle
+\sum_{J\in\mathcal J}(r_J-1)
\langle f,\nu_J|_{[g,B_J]}\rangle.
\tag{16}
$$

The two terms in (16) should be kept together when estimating an actual source. Neither is asserted to have a useful small norm separately.

At fixed $\mathcal J$ and fixed cutoffs avoiding input atoms, suppose $\zeta_T|_K$ converges weakly to $\nu|_K$ with uniformly bounded variation as $T\downarrow0$. Then $r_J(T)\to1$, $H_{J,T}(E)\to0$ at almost every $E$, and (15) tends to zero by dominated convergence. This statement has fixed cutoffs. It does not apply automatically to cutoffs chosen beyond a positivity onset that diverges with $T^{-1}$.

## Centered correction using the actual prefix

Let $V\subset\mathcal H_s$ be a finite-dimensional physical subspace, with an orthonormal basis $\phi_1,\ldots,\phi_m$. Write

$$
\Phi(x)=(\phi_1(x),\ldots,\phi_m(x))^{\mathsf T}.
\tag{17}
$$

On each selected row define its actual-prefix mean,

$$
\bar\Phi_J=\frac1{m_J^\zeta}\int_{K_J}\Phi\,d\mu_J,
\qquad
\widetilde\Phi(x)=\Phi(x)-\bar\Phi_J
\quad(x\in K_J),
\tag{18}
$$

and the centered Gram matrix

$$
G=\sum_{J\in\mathcal J}\int_{K_J}
\widetilde\Phi(x)\widetilde\Phi(x)^{\mathsf T}\,d\mu_J(x).
\tag{19}
$$

The centering imposes zero row-mass change. It is not a projection in the physical trace space.

For every fixed physical $V$, enough actual rows and sufficiently large finite row cutoffs make $G$ positive definite. To see this, a null vector would make $c^{\mathsf T}\Phi$ constant $\nu_J$-almost everywhere on each chosen row. The physical function is an exponential times a polynomial in $E,J$. On a fixed row, equality to a nonzero constant has only finitely many sufficiently large solutions because the exponential polynomial tends to zero. Equality to zero at infinitely many energies forces its polynomial to vanish. The actual row has unbounded support. After increasing finitely many cutoffs, any nonzero vector in the fixed finite-dimensional space is excluded. Finally, finitely many integer-spin rows suffice to separate $V$: the decreasing sequence of restriction kernels has zero intersection after taking the trace quotient and therefore stabilizes at zero.

This proves eventual finite-band invertibility. It supplies no uniform conditioning estimate in the dimension of $V$ or in $a$.

Let

$$
b_i=-D(\phi_i),\qquad
u=G^{-1}b,\qquad
h(x)=\widetilde\Phi(x)^{\mathsf T}u.
\tag{20}
$$

Replace $\mu$ by

$$
d\mu^{\,\mathrm{new}}=(1+h)\,d\mu.
\tag{21}
$$

The added signed measure $\eta=h\mu$ obeys

$$
\eta_J(K_J)=0,\qquad
\eta(\phi_i)=b_i,\qquad
\int_K h^2\,d\mu=b^{\mathsf T}G^{-1}b.
\tag{22}
$$

Set

$$
\mathcal E=b^{\mathsf T}G^{-1}b,\qquad
\chi=\operatorname*{ess\,sup}_{x\in K}
\widetilde\Phi(x)^{\mathsf T}G^{-1}\widetilde\Phi(x).
\tag{23}
$$

Then

$$
|h(x)|^2\le\chi\mathcal E.
\tag{24}
$$

Thus the explicit condition

$$
\boxed{\chi\mathcal E\le\theta^2,\qquad 0<\theta<1}
\tag{25}
$$

preserves

$$
(1-\theta)\mu\le\mu^{\,\mathrm{new}}\le(1+\theta)\mu.
\tag{26}
$$

It retains a positive fraction of the actual prefix and kills the defect on $V$ exactly. The minimum necessary positivity condition is only $h\ge-1$; (25) is a symmetric, easily stated sufficient condition.

## An all-order bound after finite matching

Center the evaluation vector on each row:

$$
\bar k_J=\frac1{m_J^\zeta}\int_{K_J}k_x\,d\mu_J(x),
\qquad
\widetilde k_x=k_x-\bar k_J.
\tag{27}
$$

These are ordinary Bochner integrals in $\mathcal H_s$, justified by the finite mass and (3). Define the centered evaluation trace

$$
\tau=
\sum_{J\in\mathcal J}\int_{K_J}
\|\widetilde k_x\|_{\mathcal H_s}^2\,d\mu_J(x).
\tag{28}
$$

It is finite. Two useful estimates are

$$
\begin{aligned}
\tau
&\le
\frac1{s-1}\int_K(1+E)^{1-s}\,d\mu,\\
\tau
&=
\sum_J\frac1{2m_J^\zeta}
\iint_{K_J^2}\|k_x-k_y\|_{\mathcal H_s}^2\,d\mu_J(x)d\mu_J(y).
\end{aligned}
\tag{29}
$$

The second identity, combined with (4), retains the actual within-row variance and can be substantially smaller than the first estimate. In particular, $\tau\le C_{1,s}^2\sum_J\int(E-\bar E_J)^2\,d\mu_J$, where $\bar E_J$ is the $\mu_J$ mean energy.

There is an explicit upper bound that avoids computing the physical evaluation vectors. Put $a_s(t)=(1+t)^{1-s}/(s-1)$. In the ambient weighted derivative space, the row evaluation kernel has inner product $a_s(\max(E,F))$. Orthogonal projection onto the physical subspace is contractive, so

$$
\tau\le\tau_{\mathrm{amb}}
:=
\sum_J\left[
\int a_s(E)\,d\mu_J(E)
-\frac1{m_J^\zeta}
\iint a_s(\max(E,F))\,d\mu_J(E)d\mu_J(F)
\right].
\tag{29a}
$$

Replacing $\tau$ by $\tau_{\mathrm{amb}}$ in the bounds below gives a condition expressed entirely through actual-prefix integrals and the chosen physical basis. The convergence assertion (34) concerns the exact physical trace; it need not hold with this fixed ambient upper bound.

Let $P_V$ be orthogonal projection in $\mathcal H_s$, also acting on dual vectors through the Riesz identification. The defining orthonormal basis gives

$$
\sum_J\int_{K_J}\|P_V\widetilde k_x\|_{\mathcal H_s}^2\,d\mu_J(x)
=\operatorname{tr}G.
\tag{30}
$$

Since $h$ has zero row mean,

$$
\eta=\int_K h(x)\widetilde k_x\,d\mu(x)
\tag{31}
$$

as a dual vector. Cauchy--Schwarz therefore proves

$$
\boxed{
\|(I-P_V)\eta\|_{\mathcal H_s^*}
\le \sqrt{\tau-\operatorname{tr}G}\,\sqrt{\mathcal E}.
}
\tag{32}
$$

The matched part of $D+\eta$ is zero, so

$$
\boxed{
\|D+\eta\|_{\mathcal H_s^*}
\le
\|(I-P_V)D\|_{\mathcal H_s^*}
+\sqrt{\tau-\operatorname{tr}G}\,
\sqrt{b^{\mathsf T}G^{-1}b}.
}
\tag{33}
$$

Equation (33) controls every physical derivative order and every angular degree. It does not infer an all-order bound merely from finite Gram invertibility.

For a fixed actual prefix, an increasing sequence of physical subspaces with dense union satisfies

$$
\tau-\operatorname{tr}G_V\longrightarrow0.
\tag{34}
$$

Indeed, $(I-P_V)\widetilde k_x\to0$ pointwise in the Hilbert space, and dominated convergence applies to (28). Nevertheless, the source energy $\mathcal E_V$, the leverage $\chi_V$, or both can grow. At a fixed finite atomic prefix the Gram can also become singular when the family grows. Equations (25) and (33), rather than (34) alone, are the operative condition.

## The rounded tail stays fixed

The mass balance in (11) and (22) has a second consequence. On each affected row, the cumulative mass above $B_J$ is identical for every correction satisfying (22):

$$
\mu^{\,\mathrm{new}}_J([g,B_J])
+(\zeta_J+\delta_{\mathrm{edge},J})((B_J,E])
=m_J^\zeta+(\zeta_J+\delta_{\mathrm{edge},J})((B_J,E]).
\tag{35}
$$

Consequently, cumulative-floor rounding of the positive measure has exactly the same integer nodes and multiplicities above the row cutoff, independently of the centered correction. The fractional quantile phase does not move. The all-row tail density and the chosen tail-node sampling frame can therefore be fixed before solving (20).

Let $K_{\mathrm{tail}}<\infty$ be a frame constant obtained using only those fixed tail nodes, with the movement scales and curvature constant $L_s$ required by the nonlinear theorem. Corrections of the finite prefix do not invalidate this frame. This removes one avoidable dependence of the nonlinear radius on finite initialization; it does not control the dependence of $K_{\mathrm{tail}}$ on the initial tail itself.

Let $Q$ be cumulative-floor rounding after the centered correction. If $\sigma=Q-\bar\nu-\eta$, its row CDF is bounded by $1$ in absolute value. The rounded source obeys

$$
\|\sigma\|_{\mathcal H_s^*}^2
\le C_s(g),
\qquad
C_s(g)=
\frac{2(1+g)^{2-s}}{s-2}
-\frac{(1+g)^{1-s}}{s-1}.
\tag{36}
$$

This follows from (14) with the full row half-lines and
$\#\{J:|J|\le E\}\le2E+1$. Atomic prefix multiplicities cause no difficulty.

Thus a sufficient, completely specified initialization condition is (25) together with

$$
\boxed{
\begin{aligned}
&\|(I-P_V)D\|_{\mathcal H_s^*}
+\sqrt{\tau-\operatorname{tr}G}\sqrt{\mathcal E}
+\sqrt{C_s(g)}\\
&\hspace{2cm}\le
\min\left\{
\frac1{4\sqrt{K_{\mathrm{tail}}}},
\frac1{2L_sK_{\mathrm{tail}}}
\right\}.
\end{aligned}
}
\tag{37}
$$

The nonlinear theorem then moves actual integer nodes, preserves the specified gap and integer spin, and removes the entire canonical crossing defect. All-temperature convergence follows from bounded node motion.

The estimate in (37) can be sharpened by using the actual CDF of $\sigma$, and by applying a source-dependent tail-frame right inverse to the combined defect instead of its norm bound. In particular, the compact, mass-zero source (14) is suitable for interpolation directly against available tail-node derivatives. One should not discard its cancellations by replacing it with total variation.

The centered Gram, leakage, and fixed-phase statements are Hilbert-space arguments and also hold in an anisotropic weighted trace space. For a derivative weight $W_J(E)$, replace the integrand in (15) by $|H_J|^2/W_J$ and use that space's evaluation vectors and fixed tail frame. This allows the actual-source estimate to be compared with a Cardy-weighted reservoir without imposing the polynomial norm as an additional restriction.

No claim is made that (37) has been established for the constructed backgrounds. Its new content is the positive, actual-input finite correction, the all-order leakage estimate, and a tail frame that is unchanged throughout this correction.

## A first-jet direction with an effective actual reserve

There is a particularly explicit actual-input direction when one allows a canonical charge increase. Put

$$
\psi_1(E)=(1-4\pi E)e^{-2\pi E},
\quad
q=e^{-2\pi},
\quad
r_v=\frac1{4\pi}+\frac{2q}{1-q}.
\tag{38}
$$

Assume $g>1/(4\pi)$, so $w=-\psi_1$ is positive on the input support. The first physical crossing equation gives

$$
W:=\int w\,d\nu
=v_1(a)
=4\pi(a+r_v)e^{2\pi a}(1-q)^2.
\tag{39}
$$

Let $W_B=\int_{E\le B}w\,d\nu=W-R_B$. To compensate the first-jet change from $a$ to $A>a$, increase the actual input on this band by $\alpha\nu|_{E\le B}$, with

$$
\boxed{
\alpha=
\frac{
e^{2\pi(A-a)}
\left(1+\frac{A-a}{a+r_v}\right)-1
}{1-R_B/W}.
}
\tag{40}
$$

This is a positive reweight and therefore preserves the gap without a positivity smallness condition. For $\delta=A-a\to0$,

$$
\alpha=
\frac{[2\pi+(a+r_v)^{-1}]\delta+O(\delta^2)}
{1-R_B/W}.
\tag{41}
$$

The band captures this first-jet weight effectively. For $0<t<1$ and

$$
B\ge\frac1{4\pi}+\frac1{2\pi(1-t)},
\tag{42}
$$

monotonicity of $(4\pi E-1)e^{-2\pi(1-t)E}$ on $E\ge B$ gives

$$
R_B
\le(4\pi B-1)e^{-2\pi(1-t)B}P_\nu(it).
\tag{43}
$$

Under $g\ge\kappa a$, the accepted canonical cap is

$$
P_\nu(it)\le
\frac{1+C_\kappa}{t}\,e^{2\pi a/t},
\qquad 0<t\le1.
\tag{44}
$$

Choosing $B=ba$, $b>1$, and $t=b^{-1/2}$ yields

$$
\boxed{
\frac{R_B}{W}
\le
\frac{(1+C_\kappa)b^{3/2}}{(1-q)^2}
e^{-2\pi a(\sqrt b-1)^2}.
}
\tag{45}
$$

Thus a fixed band ending above $a$ contains all but an exponentially small fraction of the actual first-jet reserve. The relative reweight needed for a small charge change is $O(A-a)$.

This does not repair the standalone all-order polar-change functional. Its source is unbounded in the polynomial trace dual, as proved in [polar trace](polar-trace.md). The reweight formula is useful only after a structured canonical background has already placed the complete defect in that dual. Its absolute norm can still be large:

$$
\|\alpha\nu|_{E\le B}\|_{\mathcal H_s^*}
\le
\frac{\alpha}{\sqrt{s-1}}
\int_{E\le B}(1+E)^{-(s-1)/2}\,d\nu.
\tag{46}
$$

## Same-charge edge replacement and the remaining comparison

The same-charge residual smoothing now supplies the hypotheses used above. For an actual admissible input at $a\ge100$, [Gevrey boost](gevrey-boost.md) constructs the exactly modular signed canonical background

$$
\zeta_T=R_a+\mathcal L_{w_T}(\nu-R_a)
$$

at the original charge. [Cusp localization, equation (31)](cusp-localization.md) proves that its added nonzero-row rapidity numerator is polynomially bounded uniformly in the integer spin, while its scalar ordinary density is bounded by a constant times $(1+E)^{-1/2}$. These are bounds on the actual inverse measure. The constants depend on the fixed input and smoothing width.

The canonical MWK remainder has exponential edge rate $\gamma/\sqrt2$, where

$$
\gamma=2\pi\sqrt a.
\tag{47}
$$

Choose a fixed

$$
\frac{\gamma}{\sqrt2}<\beta<\frac{5\gamma}{7},
\qquad
\Delta=\gamma-\beta.
\tag{48}
$$

The interval is nonempty. In the edge calculation of [canonical background](canonical-background.md), matching moments through energy degree $N=1$ gives

$$
\kappa_1=\frac52\Delta-\beta
=\frac{5\gamma-7\beta}{2}>0.
\tag{49}
$$

The edge replacement theorem in [canonical background](canonical-background.md) therefore applies with $N=1$. It matches mass and first energy moment on every replaced edge band and gives

$$
\|\delta_{\mathrm{edge}}|_{|J|\ge J_0}\|_{\mathcal H_8^*}
\le
C_{a,\nu,T}\sum_{j\ge J_0}
j^{-1/2}e^{-\kappa_1\sqrt{2j}}
\longrightarrow0
\qquad(J_0\to\infty).
\tag{49a}
$$

The Taylor remainder uses the uniform second-energy-derivative bound, for which $s=8>6$ suffices. The trace exponent consequently remains fixed as $T\downarrow0$. The resulting positive tail has density exponent

$$
S_*=\frac{\gamma+\beta}{\sqrt2},
\tag{50}
$$

which supplies the required mesh and movement weights in the stated range $a\ge100$.

Choose the edge-replacement onset above the original input gap $g$ and include all remaining problematic low rows in $\mathcal J$. The actual-prefix replacement (8) then produces a positive approximate background with the **original charge and original input gap $g$**. There is no boost-induced gap loss in this conclusion: the low positive spectrum is selected from $\nu$, and every unchanged high row lies above $g$. The signed intermediate $\zeta_T$ itself is not asserted to have a gap or to be positive. The final positive background has the continuous defect (12); its exact modularity remains subject to the initialization condition (37).

The remaining comparison is now precise. For an actual input, choose the same-charge tail, its edge replacement, the finitely many row cutoffs, and a physical subspace $V$. One must bound the actual centered source energy $\mathcal E$, its leverage $\chi$, and the combined all-order residual relative to that tail's correction radius. At fixed cutoffs, weak convergence of the signed background to the input and the trace decay in (34) are useful. Neither permits an interchange with diverging positivity cutoffs or deteriorating Gram conditioning without an additional estimate.

The result is therefore a positive, mass-preserving finite initialization procedure with an explicit all-order continuation condition. It improves the arbitrary-prefix construction but does not establish a new value or bound for $\gamma_{\mathbb Z}$.
