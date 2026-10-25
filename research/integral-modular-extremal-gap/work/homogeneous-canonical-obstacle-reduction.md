# Homogeneous canonical forcing for the physical obstacle

The actual entry problem can be reduced to a homogeneous denominator-one forcing problem while keeping the complete physical kernel. The higher-denominator vacuum terms, protected unit and fixed threshold can all be restored by one explicit ordinary compact correction whose root-energy rate at $B=a/4$ is at most $\pi\sqrt2$. This is strictly below both the known actual entry lower rate and the proposed strict target $2\pi$.

The reduction transfers every nonnegative retained profile exactly on the constrained annulus. It also makes the actual and reduced minimizing repair sources exponentially close in the energy norm. It does not justify removing any arithmetic term from the operator, restricting spin parity, retaining a fixed contact set, or extrapolating the finite-charge contact calculation. No entry upper bound below $2\pi$ is proved here.

The [entry](../ENTRY.md) was reread in full. The inputs are the complete directional inverse in [shaped inversion](shaped-inverse.md), the compact minimum and price bound in [intrinsic initialization](intrinsic-initialization.md), the half-action vacuum remainder in [compact signed initialization](threshold-dual-control.md), and the positive-profile formulation in [canonical comparison](canonical-comparison-obstacle-envelope.md). The target is the strict entry condition in [the obstacle plateau theorem](edge-driven-obstacle-plateau.md). These new deductions await independent review. No numerical producer or accepted certificate was rerun.

## Two forcing problems with one operator

Fix $D=\kappa a$, $B=ba$, $C=\beta a$, with $\kappa=.15$, $\beta=.36$ and $\kappa<b<\beta$. Keep the same complete physical $P=I+R$, every integer spin, and the same compact minimum anchors $\theta_{L,C}$ for $L=D,B$. Their properties are

$$
(P\theta_{L,C})|_{\Omega_L}=0,
\qquad t(\theta_{L,C})=1,
\qquad Q(\theta_{L,C})=\Gamma_{L,C}^{-1},
\quad \Gamma_{L,C}=\mathfrak c_L-\mathfrak c_C.
\tag{HCR-1}
$$

All source densities are supported in $\Omega_C$. The physical unit is $\nu=\delta_{(D,0)}$ and has $t(\nu)=-1$. Thus the physical density threshold is $7$. Write $\rho^{\rm MWK}=\rho^{(1)}+e_a$, and define

$$
\begin{aligned}
u_L^{\rm act}&=P_L^{-1}(\rho^{\rm MWK}+R\nu)|_{\Omega_L},
&q_L^{\rm act}&=-u_L^{\rm act}
+[7+t(u_L^{\rm act})]\theta_{L,C},\\
u_L^{\rm red}&=P_L^{-1}\rho^{(1)}|_{\Omega_L},
&q_L^{\rm red}&=-u_L^{\rm red}
+t(u_L^{\rm red})\theta_{L,C}.
\end{aligned}
\tag{HCR-2}
$$

The reduced problem has no protected atom and has density threshold zero. It is a comparison problem for the exact physical operator, not by itself a modular spectrum. The actual reconstruction always retains the prescribed unit and the exact physical threshold. The atom is never assigned an $L^2$ or energy norm.

Put $A=\Omega_B\setminus\Omega_D$ and define the two complete regular continua there by

$$
f^{\rm act}=\rho^{\rm MWK}+R\nu+Pq_D^{\rm act},
\qquad
f^{\rm red}=\rho^{(1)}+Pq_D^{\rm red}.
\tag{HCR-3}
$$

Both use the same strictly positive restricted obstacle operator

$$
T_A=S_{D,B}
-\frac{(\zeta_D|_A)\otimes(\zeta_D|_A)}{\Gamma_{D,C}}.
\tag{HCR-4}
$$

For $i\in\{\mathrm{act},\mathrm{red}\}$, let $\eta_i$ be its minimum ordinary, inner-preserving, threshold-free correction giving nonnegative continuum on $A$, and set $F_i=\sqrt{Q(\eta_i)}$. The positive-profile formulation is

$$
F_i=\operatorname{dist}_{T_A^{-1}}(f^i,L^2_+(A)).
\tag{HCR-5}
$$

## Exact restoration of every positive profile

Set $z_L=q_L^{\rm act}-q_L^{\rm red}$. Linearity of the inner inverse and the exact threshold identity $t(P_L^{-1}R\nu)=c_0-\zeta_L(D,0)=-1-\zeta_L(D,0)$ give

$$
\boxed{
z_L=-P_L^{-1}e_a-P_L^{-1}R\nu
+[6+t(P_L^{-1}e_a)-\zeta_L(D,0)]\theta_{L,C}.}
\tag{HCR-6}
$$

The constant $6$ in this formula retains both the prescribed physical threshold and the protected atom's threshold contribution. No subtraction of a nonintegrable scalar constant has been used.

Define $d_{B,D}=z_B-z_D$. The two $z_L$ solve the same forcing $e_a+R\nu$ and the same density threshold $7$ on nested bands. Hence

$$
\begin{aligned}
(Pd_{B,D})|_{\Omega_D}&=0,&t(d_{B,D})&=0,\\
(Pd_{B,D})|_A&=-(f^{\rm act}-f^{\rm red}),&
Q(d_{B,D})&=Q(z_B)-Q(z_D)\le Q(z_B).
\end{aligned}
\tag{HCR-7}
$$

The last equality follows from minimum-energy orthogonality: $z_D$ is itself the compact minimum for its difference forcing, and $d_{B,D}$ is an admitted band-preserving threshold-free variation. The same orthogonality at $B$ shows that $d_{B,D}$ is the minimum lift of the response in (HCR-7). In particular,

$$
\|f^{\rm act}-f^{\rm red}\|_{T_A^{-1}}
=\sqrt{Q(d_{B,D})}.
\tag{HCR-8}
$$

If any reduced correction $\eta$ leaves a nonnegative profile $p=f^{\rm red}+P\eta$ on $A$, its actual counterpart is the explicit ordinary density $\eta+d_{B,D}$, because

$$
\boxed{
f^{\rm act}+P(\eta+d_{B,D})=p\ge0
\quad\text{on }A.}
\tag{HCR-9}
$$

This is exact equality of the retained profiles on all physical rows. It preserves the actual inner continuum, unit atom and threshold. It does not assert positivity on the unconstrained annulus outside $\Omega_B$.

## Local action of the complete remainder

For $x=(E,J)\in\Omega_B$, write its rescaled shaped radius as

$$
s=\frac{E+\sqrt{E^2-J^2}}{2a}\in[0,b].
\tag{HCR-10}
$$

The denominator-one canonical action is $4\pi a\sqrt s$. In every vacuum cosine term of denominator $m\ge2$, each of the four polar seeds has action at most $4\pi a\sqrt s/m$. For the tail of the denominator sum, subtraction of the constant term leaves a quadratic small-argument factor; the elementary Kloosterman bound then gives a summable majorant. The continued arithmetic contribution is polynomial by the accepted joint bound. Thus the local estimate underlying the existing half-action remainder bound is, uniformly on this fixed shaped band,

$$
|e_a(E,J)|\le\operatorname{poly}_b(a)\,v(E,J)
\exp(2\pi a\sqrt s),
\qquad
v(E,J)=
\begin{cases}\min(E,1),&J=0,\\1,&J\ne0.\end{cases}
\tag{HCR-11}
$$

The scalar factor follows from the zero constant term of the ordinary scalar vacuum numerator. The separate threshold distribution is not included in $e_a$. This factor makes both the ordinary integral and the scalar Hilbert integral finite at the origin. The weighted physical band volumes in (HCR-11) grow only polynomially, including arbitrarily short top spin rows.

Retain the full inverse column $f_{B,x}=P_B^{-1}R(\cdot,x)$. For every fixed $q>4\pi$, the accepted directional estimate and the normalized threshold-price estimate give

$$
\begin{aligned}
\sqrt{Q(f_{B,x})}
&\le\operatorname{poly}_q(a)
\exp\!\left(q\sqrt{B(\tau_J(B)-E)}\right),\\
|\zeta_B(x)|
&\le\operatorname{poly}_q(a)
\exp\!\left(-4\pi B+q\sqrt{B(\tau_J(B)-E)}\right),\\
B(\tau_J(B)-E)
&=a^2(b-s)\left(b-\frac{(J/a)^2}{4s}\right)
\le a^2b(b-s).
\end{aligned}
\tag{HCR-12}
$$

These estimates include the full arithmetic kernel. The first term in
$P_B^{-1/2}e_a=P_B^{1/2}e_a-P_B^{-1/2}R_Be_a$ has rate at most $2\pi\sqrt b$, because $P_B$ has polynomial norm. Integrating the second term with (HCR-11)--(HCR-12), taking the charge limit, and then taking $q\downarrow4\pi$ gives

$$
\begin{aligned}
L(b)&:=4\pi\max_{0\le s\le b}
\left[\tfrac12\sqrt s+\sqrt{b(b-s)}\right]
=4\pi\sqrt{b(b+\tfrac14)},\\
\limsup a^{-1}\log\|P_B^{-1/2}e_a\|_2&\le L(b),\\
\limsup a^{-1}\log|t(P_B^{-1}e_a)|&\le L(b)-4\pi b.
\end{aligned}
\tag{HCR-13}
$$

The maximum occurs at $s=b/(1+4b)$. For the threshold line use the ordinary identity $t(P_B^{-1}e_a)=\int_{\Omega_B}\zeta_B e_a\,d\omega$, whose scalar integral converges by (HCR-11). Thus the threshold cost is controlled with the same local action; bounding its constant part separately would lose that coherence.

The protected scalar column and its price have root-energy action at most $4\pi\sqrt{b(b-\kappa)}$ after the compact anchor is included. The remaining fixed threshold costs $4\pi b$, since $\Gamma_{B,C}^{-1/2}=e^{4\pi ba+o(a)}$. Both are strictly below $L(b)$. Applying these estimates to the exact formula (HCR-6) proves

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\sqrt{Q(z_B)}\le L(b),
\qquad
\limsup_{a\to\infty}\frac1a\log\sqrt{Q(d_{B,D})}\le L(b).}
\tag{HCR-14}
$$

This bound improves the coarse product of a global remainder norm and a worst inverse norm because it retains the source location throughout the inverse estimate. Its role here is to remove the complete lower-action forcing from the entry problem by an exact positivity-preserving lift.

## Equivalence of the entry problem

Distance to a closed convex set is 1-Lipschitz. Its residual projection is also nonexpansive in the same Hilbert metric. Equations (HCR-5), (HCR-8) therefore give

$$
\boxed{
|F_{\rm act}-F_{\rm red}|\le\sqrt{Q(d_{B,D})},
\qquad
\sqrt{Q(\eta_{\rm act}-\eta_{\rm red})}
\le\sqrt{Q(d_{B,D})}.}
\tag{HCR-15}
$$

For the second inequality, use the unique minimum lift of each response $p-f$. The energy norm of their difference equals the $T_A^{-1}$ norm of the difference of the two metric-projection residuals. No relation between their contact sets is assumed.

At the proposed entry cutoff $b_0=1/4$,

$$
L(1/4)=\pi\sqrt2
<R_{\rm pos}:=\frac{4\pi\sqrt\kappa}{1-\kappa}
<2\pi.
\tag{HCR-16}
$$

Consequently the actual strict entry criterion is exactly equivalent to its reduced version:

$$
\boxed{
\limsup a^{-1}\log F_{\rm act}(a/4)<2\pi
\quad\Longleftrightarrow\quad
\limsup a^{-1}\log F_{\rm red}(a/4)<2\pi.}
\tag{HCR-17}
$$

The established initial-phase lower bound and monotonicity give $F_{\rm act}(a/4)\ge e^{R_{\rm pos}a+o(a)}$. Hence (HCR-14)--(HCR-16) prove the stronger relative comparison

$$
\frac{|F_{\rm act}-F_{\rm red}|
+\sqrt{Q(\eta_{\rm act}-\eta_{\rm red})}}
{F_{\rm act}}
\le e^{-[R_{\rm pos}-\pi\sqrt2]a+o(a)}.
\tag{HCR-18}
$$

The reduced problem is homogeneous: replacing $\rho^{(1)}$ by $t\rho^{(1)}$ for any $t\ge0$ multiplies its initializer, minimizing correction and retained profile by $t$, and its energy by $t^2$. This scaling is available because the protected unit and fixed threshold have been removed from the reduced problem and restored separately by (HCR-6)--(HCR-9).

The unresolved work is now a positive-profile comparison or source-sensitive cone estimate for this homogeneous canonical forcing under the full physical $T_A$. The ordinary kernel, its continued arithmetic constants, the scalar rank term, every spin row and the threshold projection remain essential. A proof of the reduced strict entry bound would give the actual one by (HCR-17) and then activate the fixed-cutoff plateau theorem. It would still leave that theorem's full-threshold outer endpoint requirement to be handled.
