# Compact control of a frozen boundary pair

The growing conjugate pair of the principal frozen elimination block can be cancelled by two bounded-width energy densities. More physically, its shared row mode admits a cancellation using only depletion on three consecutive integer rows. Both statements remain exact after restricting the depletion to the actual positive part of a donor slab. A signed cold forcing equal to minus the actual initialized continuum has the required source scale on a sufficiently small collar.

The actual signed collar also has a smaller full odd-window moment than its total-variation bound gives: splitting the exact window identity at the collar boundary retains a strict cancellation gain. This is a statement about the complete odd window, not about each elementary channel separately.

The finite-pair controls do not turn the finite-range vector boundary defect into a compact scalar response, and they do not price the inverse of a common filter for the two original cutoff operators. The latter retains the original channel modes, whose rates need not equal the smaller elimination rate. Infinitely many imaginary-axis compatibility conditions also remain when compact potentials are required. Thus no full nonnegative annulus or new gap follows here.

The [entry](../ENTRY.md) was reread in full. The block and principal frozen convention are from [second cutoff elimination](second-cutoff-elimination.md), abbreviated SCE. The actual signed depletion requirement is [local redistribution necessity](local-redistribution-necessity.md); the relevant continuum estimate is [signed annulus redistribution](actual-signed-annulus-repair.md). The new [nonnegative annulus transfer](nonnegative-annulus-integer-transfer.md) permits a zero continuum on the cold contact collar. The control calculations below have not received separate review.

## Entire compatibility of the boundary vector

Use the principal frozen symbols of SCE, with $u=e/d$, $v=b_t-u$, and resultant $\mathscr D=c_td^2-b_ted+e^2$. The auxiliary system is

$$
M(z)\begin{pmatrix}\widehat f\\\widehat r\\\widehat q\end{pmatrix}
=\begin{pmatrix}\widehat g_1\\\widehat g_2\\\widehat g_3\end{pmatrix},
\qquad
M(z)=\begin{pmatrix}-e&d&0\\0&-e&d\\c_t&-b_t&1\end{pmatrix},
\qquad \det M=\mathscr D.
\tag{CBC-1}
$$

At a simple resultant zero $z_0$ with $d(z_0)\ne0$, a left null vector is $(v,-1,d)$. Every compact vector potential has an entire Laplace transform, so necessarily

$$
v(z_0)\widehat g_1(z_0)-\widehat g_2(z_0)
+d(z_0)\widehat g_3(z_0)=0.
\tag{CBC-2}
$$

Multiple zeros require the corresponding differentiated conditions. These are necessary conditions; no converse for compact measures is asserted. They apply to the infinitely many imaginary-axis zeros as well as the growing pair. The simultaneous truncation of an already existing vector potential satisfies them automatically, because its entire defect is exactly $M$ times that truncated vector.

Removing the first two forcing components algebraically instead produces the scalar forcing

$$
\widehat h=\widehat g_3+\frac vd\widehat g_1-\frac1d\widehat g_2.
\tag{CBC-3}
$$

The quotients in (CBC-3) generally have poles at zeros of $d$. The automatic resultant compatibility of a coupled truncation does not cancel these different denominators. Thus one cannot declare $h$ compact merely because all three $g_i$ are compact. Nor can an independent universal compact convolution kernel represent $1/d$ or $v/d$: a compact kernel has an entire transform, whereas these symbols have genuine poles. This rules out that particular componentwise scalarization. It is not a no-go theorem for a coupled physical construction, additional integer rows, or another finite-range identity.

## Two energy controls

Let $z_+=p+iq$ and $z_-=\overline{z_+}$ be the growing resultant pair, with $p>0$ and $q\ne0$. Let $g$ be a real compact scalar measure, with transform $\widehat g(z)=\int e^{-zE}\,dg(E)$. Choose a real nonnegative $\psi\in C_c^\infty(-L,L)$ with integral one and put

$$
\Psi(z)=\int e^{-zu}\psi(u)\,du,
\qquad
h(E)=A\psi(E-E_b)+B\psi'(E-E_b).
\tag{CBC-4}
$$

For bounded $p$ and $|q|L<\pi/3$, one has $|\Psi(z)|\ge\tfrac12e^{-pL}$. Integration by parts gives
$\widehat h(z)=e^{-zE_b}\Psi(z)(A+Bz)$.
Consequently the real coefficients

$$
W=-\frac{e^{z_+E_b}\widehat g(z_+)}{\Psi(z_+)},
\qquad B=\frac{\operatorname{Im}W}{q},
\qquad A=\operatorname{Re}W-pB
\tag{CBC-5}
$$

cancel both pairings exactly: $\widehat{g+h}(z_\pm)=0$. The control is an ordinary compact density on the same integer row. On a compact physical interior region, converting between $dE$ and the reference row measure changes its norm by polynomial factors only.

For real $g$, the apparent $1/q$ is removable in the estimate. As a function of $q$, $W(0)$ is real. Differentiating its defining transform, with $p$ held fixed, gives

$$
\|h\|_{L^1(dE)}+\|h\|_{L^\infty(dE)}
\le C\int\bigl(1+|E_b-E|\bigr)e^{p(E_b-E)}\,d|g|(E),
\tag{CBC-6}
$$

uniformly as $q\to0$. The constant depends only on the fixed bump and a compact range of $p,q$. At $q=0$ the limiting two controls impose a double transform zero; one bump suffices if only a simple scalar pole is to be removed. For a general vector target given by (CBC-3), one must also bound its coefficient quotients. Formula (CBC-6) does not automatically transfer to that target.

If the input to a frozen inverse column has its transform zero at $z_\pm$, the corresponding growing residues vanish. The remaining causal kernel has subexponential variation after the finite advance is translated away, by the massless comparison and half-plane argument in SCE. It generally still has an infinite tail. Removing its growing residues is not a proof that the potential is compact.

## A physical three-row depletion cone

A common characteristic mode of the two frozen row quadratics is

$$
F(E,J)=e^{-z_+E}\zeta^J,
\qquad
\zeta^2+b_s(z_+)\zeta+c_s(z_+)
=\zeta^2+b_t(z_+)\zeta+c_t(z_+)=0.
\tag{CBC-7}
$$

Take $\sigma=.36$, $\tau=.35$, and $x\in[.15,.22]$. At scaled spin $j=0$, the limiting shared root is $\zeta=e^{i\theta_s}$, where $\theta_s+\theta_t=2\pi$ and

$$
\theta_s=\pi-\delta,
\qquad
\delta=\frac{x(1/\tau-1/\sigma)p_*^2}{4\pi}>0.
\tag{CBC-8}
$$

The elementary bounds $3\pi^2<p_*^2<(2\pi)^2/(1-.22/.36)$ imply $.028<\delta<.142$. Hence $\operatorname{Re}\zeta<0$ and $|\operatorname{Im}\zeta|$ is bounded below. These strict inequalities persist for sufficiently small nonzero $|j|$, uniformly on this compact energy interval. Write $\zeta=u+iv$. Then

$$
|\zeta|^2-2u\zeta+\zeta^2=0,
\qquad |\zeta|^2>0,\quad -2u>0.
\tag{CBC-9}
$$

For any complex target $W=A+iB$, set $\alpha_1=B/v$ and $\alpha_0=A-uB/v$. With

$$
\lambda=\max\left\{0,-\frac{\alpha_0}{|\zeta|^2},
-\frac{\alpha_1}{-2u}\right\},
\qquad
(m_0,m_1,m_2)
=(\alpha_0,\alpha_1,0)+\lambda(|\zeta|^2,-2u,1),
\tag{CBC-10}
$$

all $m_k$ are nonnegative, $\sum_{k=0}^2m_k\zeta^k=W$, and $\sum m_k\le C|W|$. Therefore three nonpositive bump densities $-m_k\psi(E-E_b)$ on rows $J_0+k$ realize any target conjugate pair of shared-mode moments, after dividing out the common nonzero transform $e^{-z_+E_b}\Psi(z_+)\zeta^{J_0}$. Their algebraic conditioning is uniform as $j\to0$.

This is an actual density construction on integer rows for two specified global mode functionals. It does not identify those two functionals with all the rowwise conditions in (CBC-1). At exactly $j=0$, the second elimination coefficient is the identity; the limiting conjugate row modes remain distinct even though their energy pole positions coalesce. The distinction between a global row mode and a separate scalar forcing on every row is essential.

## Actual reserve and signed cold forcing

Let $r_a$ be the actual initialized continuum, with
$\|r_a-\rho_a^{(1)}\|_{L^2(X,d\omega)}\le e^{R_\kappa a+o(a)}$ and $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}$, $\kappa=.15$. Choose a fixed sufficiently small $\eta>0$ and prescribe

$$
g_a=-\mathbf1_{\Omega_D^c\cap\{D<E<(\kappa+\eta)a\}}r_a\,d\omega.
\tag{CBC-11}
$$

This forcing cancels both signs of the actual continuum on the collar. It removes its original positive part and fills its negative part, leaving zero there. It therefore has the signed cold behavior required by local redistribution necessity. It is not a pure deficit fill. If $\kappa+\eta<\kappa(1+\kappa)$, the canonical mass on this collar has strictly smaller exponent than $R_\kappa$; the displayed $L^2$ bound and polynomial volume give $\|g_a\|_{\rm TV}\le e^{R_\kappa a+o(a)}$. The collar has only sufficiently small scaled spins when $\eta$ is sufficiently small.

The actual donor reserve can be retained while solving the finite pair of moment equations. On each of finitely many donor rows, let $B_a=[ba-L,ba+L]$, and assume the canonical action there is at least $A_B>R_\kappa$. Put

$$
G_a=\{E\in B_a:r_a(E,J)\ge\tfrac12\rho_a^{(1)}(E,J)\}.
\tag{CBC-12}
$$

The $L^2$ bound implies that $B_a\setminus G_a$ has reference measure at most $e^{-2(A_B-R_\kappa)a+o(a)}$. First add $(r_a)_-\mathbf1_{B_a}$; this costs at most $e^{R_\kappa a+o(a)}$ in mass and makes the remaining bad set nonnegative. Include this addition in the target moments. Next restrict each control bump to $G_a$. Its exact mode moment changes by an exponentially small amount. For the two energy controls, divide the imaginary equation by $q$ before taking $q\to0$; the resulting real matrix has a uniformly nonsingular limit. For the three-row construction, the positive cone in (CBC-9) contains the origin in its interior and is stable under these small perturbations. Solve the perturbed moment equations themselves, rather than retaining the old coefficients.

If the resulting control amplitudes have rate $G<A_B$, their negative parts are eventually smaller than $\rho_a^{(1)}/2$ on $G_a$. Thus the final donor continuum is nonnegative everywhere in the slab, including its original negative patches, and the two chosen frozen moments are cancelled exactly. Restriction to $G_a$ need not preserve smoothness, but it produces ordinary bounded density controls; the separately added negative part is in $L^2$. This uses both the location of the actual positive density and the exact control moments. Total positive donor mass alone would not justify the construction.

There is room for this finite-pair comparison at $b=.21$. For a principal freeze anywhere in $x\in[\kappa,b]$, the scalar rate obeys
$p_*(x)\le\pi\sqrt3/\sqrt{1-b/\tau}=\pi\sqrt{15/2}$.
Consequently a scalar forcing with the normalization in (CBC-6) has the conservative control rate

$$
G_{\rm pair}
\le R_\kappa+.06\pi\sqrt{15/2}
<5.736
<4\pi\sqrt{.21}
=5.7586344551\ldots.
\tag{CBC-13}
$$

The strict margin persists for sufficiently small scaled spin and the corresponding frozen pole rate. The original initializer error has still smaller rate $R_\kappa=5.2192057008\ldots$, so the reserve argument applies. The exact scalar endpoint rate would give $5.7300476284\ldots$ in place of the conservative upper bound, but that refinement is unnecessary.

Equation (CBC-13) prices only the prescribed frozen pair-control problem, conditional on its forcing normalization. It is not a complete source-to-donor transport estimate, a bound for the original cutoff channels, or a root-energy bound for a modular lift. In particular, the elimination rate $p_*$ cannot replace the original channel rates in an unspecified common-filter inverse.

## An actual signed window estimate

The signed choice in (CBC-11) gives an actual gain for the full odd window. Let $c\in\{.35,.36\}$ and

$$
\kappa<d\le\kappa(1+\kappa)=.1725,
\qquad d<\frac{c}{1+c},
\qquad
\mu_d=-\mathbf1_{\Omega_D^c\cap\{E<da\}}r_a\,d\omega,
\qquad h_c(x)=4\pi\sqrt{c(c-x)}.
\tag{CBC-14}
$$

Write $\chi_a=\delta_{(D,0)}+q_a\,d\omega$ for the complete initialized seed, of threshold $6$. Extend the normalized cold window to the whole physical region by $\widetilde K_{a,c}(E)=-e^{4\pi ca}U_{ca}(E)$. On $X\cap\{E<ca\}$ it agrees with the nonnegative weight $K_{a,c}$ of [window-family redistribution](window-family-redistribution.md), equation (WFR-2). The exact identity (WFR-5), with floor parameter zero, and the inner continuum equation $r_a=\rho_a^{\rm MWK}+[P\chi_a]_{\rm cont}=0$ on $\Omega_D$ give

$$
\begin{aligned}
\int_X K_{a,c}\,d\mu_d
={}&-\int_{\{E<da\}}\widetilde K_{a,c}\rho_a^{\rm MWK}\,d\omega
+\int_{\{da\le E<ca\}}\widetilde K_{a,c}\,d[P\chi_a]\\
&-6e^{4\pi ca}
-e^{4\pi ca}\int_{\{E\ge ca\}}U_{ca}\,d[P\chi_a]
-e^{4\pi ca}U_{ca}(D).
\end{aligned}
\tag{CBC-15}
$$

All physical spin rows occur in both integrals. The inner band need not lie below the horizontal line $E=da$. Its continuum equation cancels the canonical density pointwise there, which is why the second integral in (CBC-15) extends over the entire horizontal slab. The protected atom lies below $da$ and is retained separately in the last term. In particular, neither the lower-band seed nor the threshold term has been discarded.

Only now take absolute values. Below $d<c/(1+c)$, the canonical scalar action $4\pi\sqrt{x}+h_c(x)$ is increasing. The first integral has upper rate $4\pi\sqrt d+h_c(d)\le R_\kappa+h_c(d)$. The microscopic window lobe and the full vacuum remainder have smaller rates. On $da\le E<ca$, the window has maximum rate $h_c(d)$ and the initialized correction has local $L^2$ rate at most $R_\kappa$, so the second integral has upper rate $R_\kappa+h_c(d)$. The local bound extends across $\Omega_D$ by the inner continuum equation: the canonical action there is at most $4\pi\sqrt\kappa<R_\kappa$. Polynomial physical volume is harmless. Finally the three displayed residual terms have upper rates $4\pi c$, $R_\kappa$, and $h_c(\kappa)$ respectively, all strictly smaller than the proposed bound. Therefore

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\left|\int_XK_{a,c}\,d\mu_d\right|
\le R_\kappa+h_c(d)
<R_\kappa+h_c(\kappa).}
\tag{CBC-16}
$$

The final strict improvement is $h_c(\kappa)-h_c(d)>0$ over the estimate obtained from $\|\mu_d\|_{\rm TV}$ and the maximum cold weight. No exact signed-moment rate or nonzero lower bound is claimed. This estimate uses the coupled full odd-window identity. It does not bound the separate elementary terms $e^{\pm\alpha R}$, their individual residues, or the inverse of a common cutoff filter. Those separations could lose the cancellation retained in (CBC-15).

## Remaining compactification requirement

A successful use of the finite-range vector system must supply a map from its entire boundary vector to a physical scalar response, preserve the protected inner band and threshold, and control the full ordinary modular lift. At the frozen level it must retain all the compatibility conditions (CBC-2), not just the two growing ones. At the varying physical level it must also identify the actual adjoint modes or an exact finite-range coupling; nearby frozen atom maps are not a small perturbation in total variation.

The two energy controls and the three-row depletion cone establish that the leading finite pair is not obstructed by density realization, integer row availability, or the absence of an actual positive donor reserve. They do not settle the remaining infinite compatibility problem. The exact vector-to-scalar coupling, full-annulus nonnegativity, and below-reserve root energy remain open.
