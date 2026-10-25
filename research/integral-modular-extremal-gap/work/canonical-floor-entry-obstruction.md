# Canonical depletion is necessary for the obstacle entry bound

At the proposed entry cutoff $B=a/4$, requiring the retained continuum to stay above the canonical density has an attained minimum root-energy rate

$$
\Lambda=\frac\pi5(2\sqrt{15}+\sqrt{10})>2\pi.
\tag{CFE-1}
$$

Thus adding a nonnegative cold pileup to the canonical profile cannot supply the strict entry estimate needed by the actual energy plateau. A cheaper retained profile must both add and remove canonical mass. For any candidate with root-energy rate below $\Lambda$, each of these two ordinary masses has lower exponential rate $4\pi\sqrt\kappa$, with $\kappa=.15$.

The proof uses a new nonnegative combination of two soft windows. The combination has a negative pairing with the actual forcing after subtracting the canonical floor. Its inner canonical pairing requires an all-spin endpoint calculation: some points of the shaped inner band have energy above $D$, where the separator is negative, and those contributions occur at the leading exponential rate. Their Gaussian spin integral is retained below.

The [entry](../ENTRY.md) was reread in full. Use the actual restricted operator and admitted correction space from [source-sensitive contact band](source-sensitive-contact-band.md), the fixed-order window formula from [monotone annulus cost](annulus-monotone-cost.md), the full soft-window energy identity from [positive-cone coercivity](positive-cone-coercivity.md), and the canonical comparison upper bound from [canonical comparison](canonical-comparison-obstacle-envelope.md). The target is the entry condition in [the actual obstacle plateau](edge-driven-obstacle-plateau.md). No kernel term or threshold correction is dropped. These new deductions await independent review.

## Actual canonical-floor problem

Fix

$$
\kappa=\frac3{20},\qquad d=\frac14,\qquad\beta=\frac9{25},
\qquad D=\kappa a,\quad B=da,\quad C=\beta a,
\qquad A=\Omega_B\setminus\Omega_D.
\tag{CFE-2}
$$

Let $f=r_{D,C}|_A$ be the actual compact minimum initializer with the protected scalar unit at $D$. Define $\mathcal F_a(B)$ as the minimum of $Q(\eta)$ over compact ordinary density corrections with zero inner response, zero threshold, and

$$
p=f+(P\eta)|_A\ge\rho_a^{(1)}|_A.
\tag{CFE-3}
$$

The strictly positive restricted operator supplies this finite-charge minimum. The protected atom is separate from the density energy. The claim is

$$
\boxed{
\lim_{a\to\infty}\frac1a\log\sqrt{\mathcal F_a(da)}
=4\pi\left[\sqrt\kappa+\sqrt{d(d-\kappa)}\right]
=\Lambda.}
\tag{CFE-4}
$$

The canonical comparison gives the upper bound: prescribing $p=\rho_a^{(1)}$ has canonical endpoint action equal to the right side of (CFE-4). Its complete remainder costs at most $2\pi\sqrt d+4\pi d=2\pi<\Lambda$, while the protected-column and exact anchor contributions are already included in the comparison. The rest of this note proves the matching lower bound for every profile satisfying the inequality (CFE-3), including arbitrary positive additions to that profile.

## A support separator from two windows

Choose fixed ratios

$$
b_*:=\frac\kappa{1-\kappa}<b_1<b_2<d.
\qquad
h_b(x)=4\pi\sqrt{b(b-x)},
\qquad F_\kappa(b)=4\pi\sqrt\kappa+h_b(\kappa).
\tag{CFE-5}
$$

Let $U_{ba}$ be the admitted order-$32$ unit-origin window and put

$$
K_{a,b}(E)=
\begin{cases}
-e^{4\pi ba}U_{ba}(E),&E<ba,\\
0,&E\ge ba.
\end{cases}
\qquad
r_a=\frac{K_{a,b_1}(D)}{K_{a,b_2}(D)},
\qquad
\Phi_a=K_{a,b_1}-r_aK_{a,b_2}.
\tag{CFE-6}
$$

For all sufficiently large charges the denominator and numerator defining $r_a$ are positive, and
$r_a=e^{[h_{b_1}(\kappa)-h_{b_2}(\kappa)]a+o(a)}<1$.
The finite-charge window ratio is strictly decreasing in $E$ on every fixed macroscopic cold interval, uniformly through its smaller turning point. Consequently

$$
\boxed{
\Phi_a(D)=0,\qquad
\Phi_a(E)\le0\quad(E\ge D),\qquad
\Phi_a(E)>0\quad(\epsilon a\le E<D)}
\tag{CFE-7}
$$

for every fixed sufficiently small $\epsilon>0$ and all large charges. Above $b_1a$ the first window vanishes, so the sign continues through the support of the second. Every point of $A$ has $E\ge D$, and both windows are supported inside $\Omega_B$. Thus $w_a=-\Phi_a|_A$ is a nonnegative physical annulus test.

Here is the ratio argument, including the turning point. Set $m=33$, $t=1-E/L$, and $z=4\pi L\sqrt t$ for one cutoff $L=ba$. Up to a positive factor independent of $E$, the cold weight is

$$
F_L(E)-G_L(E),\qquad
F_L=t^{-m/2}I_m(z),\quad
G_L=t^{(m-1)/2}I_{m-1}(z),
\tag{CFE-8}
$$

with derivatives
$F_L'=-2\pi t^{-(m+1)/2}I_{m+1}(z)$ and
$G_L'=-2\pi t^{(m-2)/2}I_{m-2}(z)$.
On $\epsilon a\le E\le b_1a-1$, the fixed-order Bessel estimates give
$\partial_E\log(F_L-G_L)=-2\pi\sqrt L/\sqrt{L-E}+O((L-E)^{-1})$.
For the two fixed cutoffs, the difference of the leading terms is negative with magnitude at least a fixed positive multiple of $\sqrt{b_1a}/\sqrt{b_1a-E}$. The relative error is $O(a^{-1/2})$ uniformly on that interval.

On $b_1a-1\le E\le b_1a$, the positive-series bound
$I_{m+1}(z)/I_m(z)\ge z/(z+2m+2)$ gives
$-F_{b_1a}'/F_{b_1a}\ge c\sqrt a$.
Meanwhile $G/F$ and $|G'/F'|$ tend uniformly to zero there, by the powers of $t$ in (CFE-8) and the adjacent Bessel ratio bounds. The logarithmic derivative of the larger-cutoff weight stays $O(1)$. Hence the ratio remains strictly decreasing through the turning point. The hard truncation of the smaller weight is a downward jump. This proves (CFE-7); no exponentially relaxed ratio factor is used.

## Full-spin canonical endpoint pairing

Write

$$
I_a(b)=\int_{\Omega_D}K_{a,b}\rho_a^{(1)}\,d\omega,
\qquad
S_\kappa=4\pi\sqrt\kappa,
\qquad
A_\kappa=\frac{2\pi}{\sqrt\kappa},
\qquad
c_b=2\pi\sqrt{\frac b{b-\kappa}}.
\tag{CFE-9}
$$

The necessary endpoint asymptotic is

$$
\boxed{
\frac{I_a(b)}{K_{a,b}(D)}
\sim C_\kappa a^{-1/2}e^{S_\kappa a}
\Psi(c_b),
\qquad
\Psi(c)=\frac{c^{-1/2}}{A_\kappa-c},
\qquad C_\kappa>0.}
\tag{CFE-10}
$$

The constant $C_\kappa$ is independent of the chosen fixed $b>b_*$. To derive it without removing the spinning contribution, use the unscaled shaped radius
$r=(E+\sqrt{E^2-J^2})/2$.
On every row,
$E=r+J^2/(4r)$, $d\omega_J=dr/r$, and the inner band has $|J|/2\le r\le D$.
At its dominant endpoint put $r=D-u$ and $J=\sqrt a\,v$. Uniformly for bounded $u\ge0$ and $v$,

$$
\begin{aligned}
\rho_a^{(1)}(E,J)
&=(q_\kappa+o(1))e^{S_\kappa a-A_\kappa u},\\
\frac{K_{a,b}(E)}{K_{a,b}(D)}
&\longrightarrow
\exp\!\left(c_bu-\frac{c_bv^2}{4\kappa}\right),
\qquad q_\kappa>0.
\end{aligned}
\tag{CFE-11}
$$

The constant $q_\kappa$ is the common positive limiting product of the exact canonical vacuum null factors. The inequality $b>b_*$ is exactly $A_\kappa>c_b$. Summing the integer spins as a Riemann sum and integrating $u$ gives the factors
$\sqrt{4\pi\kappa/c_b}$ and $(A_\kappa-c_b)^{-1}$, while $dr/r$ and the spin spacing give $a^{-1/2}/\kappa$. Thus $C_\kappa=q_\kappa\sqrt{4\pi\kappa}/\kappa$.

For the asymptotic justification, the action on $\Omega_D$ is bounded by
$4\pi\sqrt{r/a}+h_b(E/a)\le4\pi\sqrt{r/a}+h_b(r/a)$.
It has its unique maximum at $r=D,J=0$, with strictly negative inward slope in $u$ and a strictly negative quadratic term in $v$. Outside a fixed neighborhood of that endpoint there is a strict action gap; within it the same slope and quadratic bounds give integrable exponential domination after the displayed scaling. The near-origin sign region of the window is separated from the endpoint and has smaller action. These facts justify the Riemann-sum limit for arbitrary real charges.

In particular, the region $E>D$ inside $\Omega_D$ has been included: near the endpoint it corresponds to $-u+v^2/(4\kappa)>0$, and its negative separator contribution is part of (CFE-10).

The two coefficients in (CFE-10) have the desired strict order. Since $b_1<b_2$, one has $c_{b_1}>c_{b_2}$, and
$\Psi'(c)/\Psi(c)=(3c-A_\kappa)/[2c(A_\kappa-c)]>0$ here. Indeed $c_b>2\pi$ and $\kappa=3/20>1/9$ imply $3c_b>A_\kappa$. Therefore

$$
\boxed{
\int_{\Omega_D}\Phi_a\rho_a^{(1)}\,d\omega
\sim C_\kappa a^{-1/2}e^{S_\kappa a}K_{a,b_1}(D)
\bigl[\Psi(c_{b_1})-\Psi(c_{b_2})\bigr]
>0.}
\tag{CFE-12}
$$

Its attained exponential rate is $F_\kappa(b_1)$. The zero of $\Phi_a$ at the scalar endpoint has not removed that rate.

## A negative actual forcing direction at negligible test energy

The rescaled removed-tail identity gives, for every admitted inner-band-preserving, threshold-free correction $\eta$,

$$
|\langle w_a,(P\eta)|_A\rangle|
\le e^{o(a)}\sqrt{Q(\eta)},
\qquad
\langle w_a,T_Aw_a\rangle\le e^{o(a)}.
\tag{CFE-13}
$$

Both statements retain the full operator. Each rescaled window separately has a removed-tail form norm $e^{o(a)}$, and the combination coefficient satisfies $0<r_a<1$. No Hilbert norm is assigned to the full unit-origin windows or to the protected atom.

Apply the complete odd-window identity to the actual compact minimum initializer. Subtract its canonical continuum on $A$. Its zero inner continuum, exact threshold, and the support of the two windows give

$$
\langle\Phi_a,f-\rho_a^{(1)}\rangle_A
=\int_{\Omega_D}\Phi_a\rho_a^{(1)}\,d\omega
+O\!\left(e^{R_\kappa a+o(a)}\right).
\tag{CFE-14}
$$

The source-tail error has rate at most $R_\kappa$. The complete MWK remainder has window action at most
$4\pi\sqrt{b_2(b_2+1/4)}\le\pi\sqrt2<R_\kappa$;
the threshold terms have rate at most $4\pi b_2<\pi$. The protected unit cancels exactly in this combination because $\Phi_a(D)=0$. The exponentially decreasing coefficient $r_a$ does not enlarge any of these error bounds.

Since $F_\kappa(b_1)>R_\kappa$, (CFE-12)--(CFE-14) prove
$\langle w_a,f-\rho_a^{(1)}\rangle=-e^{F_\kappa(b_1)a+o(a)}$.
For a correction satisfying (CFE-3), positivity against $w_a$ forces
$\langle w_a,P\eta\rangle\ge e^{F_\kappa(b_1)a+o(a)}$.
Equation (CFE-13) then gives the root-energy lower rate $F_\kappa(b_1)$. Let $b_1,b_2\uparrow d$, after the charge limit. This proves the lower bound in (CFE-4) and hence the attained canonical-floor rate.

This is not a zero-floor energy lower bound. For the original forcing $f$, the same nonnegative test has an eventually positive pairing: its canonical contribution on $A$ dominates (CFE-12). More explicitly, its action is
$h_{b_1}(\kappa)-h_{b_2}(\kappa)+R_{b_2}>R_{b_1}>F_\kappa(b_1)$,
where $R_b=4\pi\sqrt{b(1+b)}$ and $R_b-h_b(\kappa)$ is strictly increasing for $b>b_*$. Subtracting the canonical floor removes that positive budget and exposes the negative direction in (CFE-14).

## Both signs of canonical redistribution are necessary

Consider instead any admitted correction with retained continuum $p\ge0$ on $A$ and root-energy upper rate $H<\Lambda$. Put
$\Delta_a=p-\rho_a^{(1)}$.
Choose fixed $b_1<b_2<d$ sufficiently close to $d$ that
$F_\kappa(b_1)>\max\{H,R_\kappa\}$.
Equations (CFE-12)--(CFE-14), together with (CFE-13), then give

$$
\int_A\Phi_a\Delta_a\,d\omega
=e^{F_\kappa(b_1)a+o(a)}>0.
\tag{CFE-15}
$$

Because $\Phi_a\le0$ on $A$, this requires a canonical depletion, $\Delta_a<0$, on a set of positive measure. The physical upper bound
$\sup_A|\Phi_a|\le e^{h_{b_1}(\kappa)a+o(a)}$
therefore gives its ordinary mass lower rate $S_\kappa$.

The single-window identity likewise gives
$\langle K_{a,b_1},\Delta_a\rangle=I_a(b_1)+O(e^{\max\{H,R_\kappa\}a+o(a)})>0$.
The same weight bound forces a positive addition of that ordinary mass rate. Consequently

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log
\int_{A\cap\{E<b_2a\}}(p-\rho_a^{(1)})_\pm\,d\omega
\ge4\pi\sqrt\kappa.}
\tag{CFE-16}
$$

In particular, every successful entry candidate with rate below $2\pi$ must make both changes. The conclusion concerns deviations from the canonical continuum, rather than deviations from the signed minimum initializer. It neither selects one spin row nor requires a fixed relative fraction of the larger warm canonical density.

The focused result excludes a positive-pileup comparison family and determines the canonical-floor energy rate. It does not construct the required signed redistribution or prove the actual zero-floor entry estimate. The remaining comparator must preserve positivity while allowing canonical depletion at the window scale in (CFE-15).
