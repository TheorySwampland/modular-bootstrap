# Canonical comparison after the obstacle saddle transition

The actual restricted obstacle has a strictly better energy bound after the canonical inverse saddle enters the permitted annulus. Retaining the canonical continuum there gives a feasible comparison profile. Its leading source is the canonical vacuum removed only from the original inner band, so the inverse action is an endpoint action rather than the unrestricted saddle action.

This proves a structural change in the available upper bound at $b_*=\kappa/(1-\kappa)$. It also proves that the actual retained positive profile carries almost all of the leading clearing inverse energy and is exponentially close to the canonical profile in relative inverse norm. An exact comparison identity supplies an absolute canonical-moment bound for the actual contact multiplier. None of these statements controls the sign on the unconstrained warm annulus.

The [entry](../ENTRY.md) was reread in full. Use the actual restricted inverse and minimum source from [source-sensitive contact band](source-sensitive-contact-band.md), the admitted canonical-strip realization from [canonical-strip obstruction](canonical-strip-obstruction.md), and the actual energy and retained-profile identities from [warm contact elimination](warm-contact-energy-accounting.md). The continuation target is the signed boundary integral in [obstacle boundary energy flow](obstacle-boundary-energy-flow.md). These are new deductions for the actual restricted minimizer, with the full threshold and arithmetic kernel retained; they await independent review.

## Positive profile formulation

Fix $D=\kappa a$, $B=ba$, $C=\beta a$, with $\kappa=.15$, $\beta=.36$, and $\kappa<b<\beta$. Put $A=\Omega_B\setminus\Omega_D$. Let $T_A$ be the strictly positive compression of the full threshold-free obstacle operator, and let $f=r_{D,C}|_A$ be the actual compact minimum initializer. All atoms remain separate from the density energy.

For any $p\ge0$ in $L^2(A,d\omega)$, the exact minimum lift of $p-f$ preserves the inner response and threshold and leaves continuum $p$ on $A$. Its energy is $\|p-f\|_{T_A^{-1}}^2$. Hence the actual obstacle energy has the equivalent formulation

$$
\mathcal E_a(B)
=\min_{p\ge0}\|p-f\|_{T_A^{-1}}^2,
\qquad
p_B=f+T_Aw_B\ge0,
\qquad w_B\ge0,\quad \langle p_B,w_B\rangle=0.
\tag{CCO-1}
$$

Here $w_B$ is the actual restricted contact multiplier. Strict positivity of $T_A$ makes this a coercive Hilbert projection problem at every fixed charge; no full-annulus attainment is assumed.

Choose the nonnegative comparison profile

$$
g=\rho_a^{(1)}|_A,
\qquad
\mathcal C_a(B)=\|g-f\|_{T_A^{-1}}^2.
\tag{CCO-2}
$$

It follows immediately that $\mathcal E_a(B)\le\mathcal C_a(B)$. The canonical-strip construction is a concrete admitted realization of this prescribed profile. Its difference from the original minimum initializer is orthogonal to that initializer, so the correction energy is the total density-energy difference and is at most the comparator's total density energy. The latter therefore bounds $\mathcal C_a(B)$ as well.

## Endpoint branch of the actual upper bound

The canonical comparison requires removal of the canonical vacuum only on $\Omega_D$. On the rest of $\Omega_B$, the prescribed canonical response cancels that part of the forcing exactly. For a source point of shaped radius $s\le\kappa$, the complete directional inverse bound has action

$$
4\pi\left[\sqrt s+\sqrt{b(b-s)}\right].
\tag{CCO-3}
$$

The all-spin reduction is the same one used for the actual vacuum inverse: the scalar row maximizes the directional action at fixed shaped radius. The scalar maximizer before restriction is $s=b/(1+b)$. Therefore the leading canonical contribution has upper rate

$$
H_\kappa(b)
=4\pi\max_{0\le s\le\kappa}
\left[\sqrt s+\sqrt{b(b-s)}\right]
=
\begin{cases}
R_b:=4\pi\sqrt{b(1+b)},&b\le b_*:=\kappa/(1-\kappa),\\[2mm]
4\pi\left[\sqrt\kappa+\sqrt{b(b-\kappa)}\right],&b>b_*.
\end{cases}
\tag{CCO-4}
$$

The normalized threshold-price estimate has the same action minus $4\pi b$; multiplication by the compact anchor restores the action in (CCO-4). The ordinary protected-column term is smaller. The complete vacuum remainder has root-energy upper rate

$$
V_b=2\pi\sqrt b+4\pi b<R_b
\qquad (b<9/16).
\tag{CCO-5}
$$

Thus, retaining this separate remainder rather than presuming a leading-kernel approximation, define

$$
G_\kappa(b)=\max\{H_\kappa(b),V_b\}.
\qquad
\boxed{
\limsup_{a\to\infty}a^{-1}\log\sqrt{\mathcal E_a(ba)}
\le
\limsup_{a\to\infty}a^{-1}\log\sqrt{\mathcal C_a(ba)}
\le G_\kappa(b).}
\tag{CCO-6}
$$

For every fixed $b_*<b<\beta$, the endpoint in (CCO-4) lies strictly before the unrestricted maximizer, and (CCO-5) is also strict. Consequently

$$
\boxed{G_\kappa(b)<R_b\qquad (b_*<b<\beta).}
\tag{CCO-7}
$$

This is a new branch of the actual obstacle estimate, not a claim that its rate is attained. Before the transition, the established actual lower bound does attain $R_b$. At the fixed cutoff $b=.3$, the canonical endpoint dominates the remainder and gives

$$
G_\kappa(.3)
=\frac{\pi}{5}(2\sqrt{15}+3\sqrt2)
<\frac{12\pi}{5}=4\pi\sqrt\beta.
\tag{CCO-8}
$$

Thus the actual restricted minimizer at this cutoff is inside the reserve. The prior exact-canonical-strip obstruction does not invalidate (CCO-8): it prevents an affordable positive warm completion while keeping that entire strip prescribed, whereas the canonical strip here is only a feasible comparison for the restricted minimum. The actual minimizing retained profile is free to differ from it.

At the outer endpoint the displayed comparison costs more than the reserve. Therefore (CCO-6) alone does not bound the full improper boundary integral.

## Exact comparison identity for the actual contact source

Expanding the inverse norm around the actual positive profile gives

$$
\begin{aligned}
\mathcal C_a(B)
&=\|p_B-f\|_{T_A^{-1}}^2
+\|g-p_B\|_{T_A^{-1}}^2
+2\langle T_A^{-1}(p_B-f),g-p_B\rangle\\
&=\mathcal E_a(B)
+\|g-p_B\|_{T_A^{-1}}^2
+2\langle w_B,g\rangle.
\end{aligned}
\tag{CCO-9}
$$

The last equality uses the exact contact relation $T_A^{-1}(p_B-f)=w_B$ and complementarity. Every term on the final line is nonnegative. In particular,

$$
\boxed{
\|p_B-\rho_a^{(1)}\|_{T_A^{-1}}^2
+2\int_A\rho_a^{(1)}w_B\,d\omega
=\mathcal C_a(B)-\mathcal E_a(B)
\le e^{2G_\kappa(b)a+o(a)}.}
\tag{CCO-10}
$$

Unlike the earlier [canonical contact penalty](actual-warm-contact-mass.md), the bound on $\int\rho_a^{(1)}w_B$ here is absolute: it does not contain the unknown total contact mass. It is proved for each actual restricted minimizer at a fixed cutoff ratio. Since the canonical density vanishes at physical spin edges, it is not by itself an ordinary contact-mass bound there.

## Leading positive inverse energy is retained

The attained clearing cost is

$$
\|f\|_{T_A^{-1}}^2=e^{2R_ba+o(a)},
\qquad
\|p_B\|_{T_A^{-1}}^2
=\|f\|_{T_A^{-1}}^2-\mathcal E_a(B).
\tag{CCO-11}
$$

For $b>b_*$, combining (CCO-6), (CCO-7), and (CCO-11) proves

$$
\boxed{
\frac{\|p_B\|_{T_A^{-1}}^2}{\|f\|_{T_A^{-1}}^2}
=1-O\!\left(e^{-2[R_b-G_\kappa(b)]a+o(a)}\right).}
\tag{CCO-12}
$$

This is an actual positive-profile statement. It supplies the exponentially accurate inverse-energy retention that was previously a conditional necessary property of an affordable repair.

The canonical profile itself also has inverse-norm rate $R_b$ in this phase. The upper bound follows from the full directional inverse estimate. For the lower bound, pair $g$ with the admitted nonnegative clipped window at cutoff $b$; its canonical saddle $b/(1+b)$ now lies strictly in $A$, its rescaled quadratic energy is subexponential, and inverse Cauchy--Schwarz gives the rate $R_b$. Hence (CCO-10) implies

$$
\boxed{
\frac{\|p_B-g\|_{T_A^{-1}}}{\|g\|_{T_A^{-1}}}
\le e^{-[R_b-G_\kappa(b)]a+o(a)}.}
\tag{CCO-13}
$$

The retained continuum is therefore close to the canonical one in this relative inverse norm. Its absolute noncanonical component can still have rate $G_\kappa(b)$ and can be essential to the signed warm transfer. Neither (CCO-12) nor (CCO-13) replaces that transfer by a positive kernel, fixes a contact set, or establishes nonnegativity outside $A$.

## Absolute contact mass including the physical edge

The absolute moment in (CCO-10), together with the full kernel bound, also gives an absolute ordinary-mass bound. Let

$$
M_B=\int_Aw_B\,d\omega,
\qquad S_\kappa=4\pi\sqrt\kappa,
\qquad m_\kappa(b)=2G_\kappa(b)-S_\kappa.
\tag{CCO-14}
$$

The actual contact equation and nonnegative canonical continuum give
$\|w_B\|_\infty\le e^{R_\kappa a+o(a)}+e^{o(a)}M_B$.
Fix $d>0$ and split $A$ at physical edge distance $E-|J|=e^{-da}$. The edge part has reference volume at most $e^{-da/2+o(a)}$. On its complement, the exact vacuum null factors and the shaped radius lower bound give
$\rho_a^{(1)}\ge e^{(S_\kappa-d)a-o(a)}$.
Consequently

$$
M_B\le
e^{-(S_\kappa-d)a+o(a)}\int_A\rho_a^{(1)}w_B\,d\omega
+e^{-da/2+o(a)}\left[e^{R_\kappa a}+M_B\right].
\tag{CCO-15}
$$

For this fixed $d$, the coefficient of $M_B$ on the right tends to zero and can be absorbed. Apply (CCO-10), take the charge limit, and then let $d\downarrow0$. Since $G_\kappa(b)\ge R_\kappa>S_\kappa$, this proves

$$
\boxed{
\limsup_{a\to\infty}a^{-1}\log M_B\le m_\kappa(b),
\qquad
\limsup_{a\to\infty}a^{-1}\log\|w_B\|_\infty\le m_\kappa(b).}
\tag{CCO-16}
$$

The argument absorbs the unknown edge mass instead of presuming a positive canonical lower bound there. It includes every integer spin and arbitrary proximity to a row opening.

At the transition $b_*=\kappa/(1-\kappa)$, the endpoint action dominates the remainder and the explicit rate becomes

$$
m_\kappa(b_*)
=4\pi\sqrt\kappa\,\frac{1+\kappa}{1-\kappa},
\qquad
\left(\frac{m_\kappa(b_*)}{4\pi}\right)^2
=\kappa\left(\frac{1+\kappa}{1-\kappa}\right)^2
<\beta.
\tag{CCO-17}
$$

Thus the actual restricted contact source at this cutoff has an ordinary-mass rate below the exterior reserve. This is a statement about the nonnegative multiplier $w_B$, not the signed compact seed, whose threshold-price component is separate.

## Complete warm response from energy

The ordinary-mass estimate is not needed to bound the complete incoming response. Its direct density on the unconstrained annulus is one analytic price profile, so the positive-form observation argument can be applied to the full sum. This gives the energy rate $G_\kappa(b)$, instead of the larger contact-mass rate $m_\kappa(b)$.

Put $Y=\Omega_C\setminus\Omega_B$, $F_B=\sqrt{Q(\eta_B)}$, and write the exact threshold-free correction as

$$
\eta_B=\mathcal Lw_B-\alpha_B\mathcal L(\zeta_C|_X),
\qquad
\alpha_B=\frac{\langle\zeta_D,w_B\rangle}{\Gamma},
\qquad
\Gamma=\mathfrak c_D-\mathfrak c_C.
\tag{CCO-18}
$$

Let $\gamma=\mathfrak c_D-\mathfrak c_B$ and $\delta=\mathfrak c_B-\mathfrak c_C$. The exact restricted inverse gives
$T_A^{-1}(\zeta_D|_A)=(\Gamma/\delta)\zeta_B|_A$ and
$\langle\zeta_D,T_A^{-1}\zeta_D\rangle_A=\Gamma\gamma/\delta$.
Energy Cauchy--Schwarz therefore proves

$$
\boxed{
|\alpha_B|^2\le\frac{\gamma}{\Gamma\delta}F_B^2,
\qquad
|\alpha_B|\le e^{4\pi ba+o(a)}F_B
\quad(\kappa<b<\beta\text{ fixed}).}
\tag{CCO-19}
$$

This controls the direct price coefficient relative to the actual energy, without dividing by a full-annulus null eigenvalue. It holds for any multiplier supported in $A$, not only the obstacle minimizer.

Because $w_B$ vanishes on $Y$, the direct correction there is $-\alpha_B\zeta_C$. Define its complete analytic branch on each row by

$$
H_J(z)=(R\eta_B)_J(z)-\alpha_B\zeta_C(z,J).
\qquad
H_J(E)=
\begin{cases}
(P\eta_B)_J(E),&(E,J)\in Y,\\
(P\eta_B)_J(E)-\alpha_B\zeta_C(E,J),&(E,J)\notin\Omega_C.
\end{cases}
\tag{CCO-20}
$$

The second line is the useful analytic extension across the outer endpoint. It handles rows whose intersection with $Y$ is arbitrarily short. The accepted full exterior price bound gives
$|\zeta_C(E,J)|\le\operatorname{poly}(a)e^{-4\pi\beta a+o(a)}$
for physical outputs of energy $O(a)$ outside $\Omega_C$. By (CCO-19), the additional term in that line is at most
$e^{-4\pi(\beta-b)a+o(a)}F_B$.

For a target $(E,J)\in Y$, use the unit right interval $[E,E+1]$ on its row. It is physical even at a spin opening, and it remains outside $\Omega_B$. It may cross $\partial\Omega_C$. On the part inside $Y$, $H=P\eta_B$; on the part outside, the preceding exponentially small price estimate applies. Choose a rectangular cutoff $W=O(a)$ containing the compact seed and this interval. The full positive-form bound
$\|P_W\eta_B\|_{L^2(d\omega)}\le\operatorname{poly}(a)F_B$
and the comparison $dE\le O(a)d\omega_J$ on the interval yield

$$
\|H_J\|_{L^2([E,E+1],dE)}
\le\operatorname{poly}(a)F_B.
\tag{CCO-21}
$$

Here and below the constants are uniform over all relevant integer spins and physical targets at fixed $\kappa<b<\beta$.

For completeness, the rough analytic estimate needed to convert (CCO-21) to a pointwise bound is the same local one used in [shaped inversion](shaped-inverse.md) and the final paragraph of [shaped sharpness](shaped-sharpness.md). Finite-band coercivity gives $\|\eta_B\|_2\le e^{O(a)}F_B$. On the complex output disk $|z-E|\le\sqrt a$, the full kernel column has input Hilbert norm $e^{O(a)}$: its cosine growth is at most $e^{O(a^{3/4})}$, the continued arithmetic factors are polynomial, and its scalar-input origin cancellation makes the column square integrable. The ordinary inverse-column formula for $\zeta_C$ gives $|\zeta_C(z,J)|\le e^{O(a)}$ on the same disk. Together with (CCO-19), these facts give $|H_J(z)|\le e^{O(a)}F_B$. For scalar output $E\ge B$, the disk avoids the scalar origin and uses one analytic square-root branch. The nonzero-spin cosine factors extend analytically through the physical edge.

A Taylor polynomial of degree $N=O(a/\log a)$ approximates $H_J$ on $[E,E+1]$ with error at most $e^{-a}F_B$, after increasing the fixed degree coefficient. The endpoint polynomial inequality bounds its value at $E$ by $(N+1)$ times its ordinary $L^2$ norm on that unit interval. Since the target is an endpoint of the observation interval, no extrapolation factor is required. Combining this with (CCO-21) proves

$$
\boxed{
\sup_{(E,J)\in Y}|(P\eta_B)_J(E)|
\le\operatorname{poly}_{\kappa,b,\beta}(a)F_B.}
\tag{CCO-22}
$$

The statement includes continuous one-sided numerator limits at physical edges and annulus endpoints; the chosen value at the compact support boundary itself is immaterial to the density. In particular, it is uniform in arbitrarily short top rows. Bounding the price term separately inside $Y$ by its inverse norm would lose this result; the proof uses the complete sum in (CCO-20).

## Warm sign for the frozen restricted response

Keep this one restricted minimizer fixed, and let $g_B=r_{D,C}+P\eta_B$ denote its actual incoming continuum on $Y$. The original correction has rate $R_\kappa<G_\kappa(b)$, so (CCO-6) and (CCO-22) give

$$
\boxed{
\sup_Y|g_B-\rho_a^{(1)}|
\le e^{G_\kappa(b)a+o(a)}.}
\tag{CCO-23}
$$

Choose a fixed $s>\max\{b,[G_\kappa(b)/(4\pi)]^2\}$ with $s<\beta$. On $X\setminus\Omega_{sa}$ the canonical action is at least $4\pi\sqrt s>G_\kappa(b)$. For every fixed $0<\epsilon<4\pi\sqrt s-G_\kappa(b)$, the negative set of this frozen incoming response is therefore contained in

$$
\left\{E-|J|\le
e^{-[4\pi\sqrt s-G_\kappa(b)-\epsilon]a}\right\}
\quad\text{for all sufficiently large }a.
\tag{CCO-24}
$$

Indeed the exact null-factor lower bound is a polynomial factor times
$\min\{E-|J|,1\}e^{4\pi\sqrt s\,a}$, which dominates (CCO-23) off the displayed layer. The full deficit has magnitude at most $e^{G_\kappa(b)a+o(a)}$ there. The physical edge-volume bound consequently yields

$$
\boxed{
\limsup a^{-1}\log
\|(g_B)_-\|_{L^2(X\setminus\Omega_{sa},d\omega)}
\le \frac{5G_\kappa(b)-4\pi\sqrt s}{4}.}
\tag{CCO-25}
$$

Take the charge limit before letting $\epsilon\downarrow0$. At the transition $b_*$, the new warm crossover is $[G_\kappa(b_*)/(4\pi)]^2=\kappa/(1-\kappa)^2<\beta$. These statements describe the actual response of the fixed restricted minimizer, including the warm physical edges. They are not energy bounds for correcting that deficit: the complete warm inverse and its signed cold feedback are still required.

The structural endpoint branch, absolute contact moment, ordinary-mass bound, and analytic response estimate are all at fixed cutoff ratio $b<\beta$. They give no uniform estimate as $B\uparrow C$, where the exact denominator $\mathfrak c_B-\mathfrak c_C$ degenerates. The remaining task is to use the actual noncanonical component and its full screened transfer to control the negative incoming boundary values in the growing obstacle. The available comparison does not yet prove an affordable full-annulus repair.
