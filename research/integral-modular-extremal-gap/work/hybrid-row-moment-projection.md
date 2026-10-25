# Row moment projection after a joint spin repair

An outer shaped collar can impose a positive linear number of ordinary energy moments separately on every input spin row after the exact integer-row causal repair. The added response has a strict canonical reserve and its complete inverse-and-anchor **square-root energy** is below the exterior cap. Thus the moment projection changes the original window identities only by a correction whose full modular energy is already affordable.

The row moments then give an arbitrarily strong exponential suppression of the complete arithmetic tail above one fixed denominator cutoff. The cutoff can be chosen after the accepted finite exponential constant in the ordinary inverse bound, so this tail is also affordable in the actual inverse source's total variation. The unresolved contribution is a finite low-denominator source passed through the unchanged full inverse.

This is a reduction, not a positive initializer. The explicitly treated input is the actual all-spin deficit in the tiny fixed collar $.15a<E<.15001a$. The rest of the annulus is not repaired here. The added projection's response variation and root energy must not be identified with its inverse source variation. Nor can adding a subcap-energy projection lower any established larger leading energy of the original causal repair.

The [entry](../ENTRY.md) was read in full. The actual collar deficit and its rate are in [intrinsic annulus sign](intrinsic-annulus-sign.md), the finite-range operator and causal inverse are in [integer-row repair](integer-window-repair.md), and their extension to ordinary nonzero-spin inputs is used in [hybrid edge completion](hybrid-edge-completion.md). The final kernel bound uses [neutral exterior control](neutral-seed-tail.md). These deductions await independent review.

## Actual core and joint causal response

Put

$$
\begin{gathered}
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\quad C=\beta a,\qquad
\delta=10^{-5},\\
R_* =\sqrt{\beta(\beta-\kappa)},\qquad
r_d=\frac7{10}R_*,\qquad
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)},\\
D_0=R_\kappa+4\pi\frac3{10}R_*
=6.2557599026\ldots.
\end{gathered}
\tag{HRM-1}
$$

Fix a floor fraction $0\le\varepsilon<1$. Let $r_a$ be the intrinsic minimum initializer or its compact minimum approximation from [intrinsic initialization](intrinsic-initialization.md). Use the positive ordinary source

$$
d\mu_a=
\mathbf1_{\Omega_D^c\cap\{\kappa a<E<(\kappa+\delta)a\}}
(\varepsilon\rho_a^{(1)}-r_a)_+\,d\omega.
\tag{HRM-2}
$$

The protected atom is excluded. Its ordinary mass has rate exactly $R_\kappa$, by the actual negative-collar theorem and its local energy upper bound. The pointwise deficit bound is also available for these specified families. For the intrinsic family, [minimum energy anchoring, equation (13)](minimum-energy-anchor.md) gives the full exterior estimate $|r_a-\rho_a^{\rm MWK}|\le\operatorname{poly}(a,E)e^{R_\kappa a+o(a)}$. For the compact minimum, the exact profile difference in [intrinsic initialization, equation (INI-18)](intrinsic-initialization.md), together with the normalized exterior price estimate from minimum energy anchoring, has pointwise rate at most $R_\kappa-8\pi(\beta-\kappa)$. The full MWK remainder on the core has a smaller rate. Hence the numerator in (HRM-2) is bounded by $e^{R_\kappa a+o(a)}$ uniformly on all its occupied spin rows. This uses the complete analytic response, including the anchor's direct term, rather than an $L^2$ bound alone or an assumed minimum length of every newly opened row. There is no physical-edge singularity: every source point satisfies

$$
|J|/a\le2\sqrt{\kappa\delta},
\qquad E-|J|\ge(\kappa-2\sqrt{\kappa\delta})a.
\tag{HRM-3}
$$

The first inequality follows from $E>D+J^2/(4D)$ outside the shaped interior. Use the fixed order $32$ integer-row operator of the cited construction: its radial power is $65$ and its convolution power is $98$. Apply its causal inverse to (HRM-2), and truncate at radial coordinate

$$
R=\sqrt{C^2-CE+J^2/4}=r_da
\tag{HRM-4}
$$

with fixed transition width. This gives an ordinary response

$$
Y_a^{(0)}=\mu_a-\nu_a.
\tag{HRM-5}
$$

It has both full fixed-$C$ tilted-window channels exactly zero. No sampling in spin is used. The convolution and commutator formulas apply to the finite array of input rows in (HRM-2) by linearity; the number of rows contributes only a polynomial factor.

For source points, $R/a\le R_*$ and $|J|/(2a)\le\sqrt{\kappa\delta}$. Finite diamond propagation therefore places the donor within a fixed physical-width neighborhood of

$$
R/a=r_d,\qquad
|J|/a\le j_*:=\frac6{10}R_*+2\sqrt{\kappa\delta}
=.1674222147\ldots.
\tag{HRM-6}
$$

There its energy is at most

$$
e_*^{\rm old}:=\beta+\frac{j_*^2/4-r_d^2}{\beta}
=.2765654152\ldots.
\tag{HRM-7}
$$

Thus, for sufficiently large $a$, the entire response (HRM-5) is supported in

$$
\kappa a\le E\le .28a,
\qquad |J|\le .17a.
\tag{HRM-8}
$$

The causal Green kernel contributes $e^{4\pi T}$, with $T\le .3R_*a+O(1)$, rather than that exponent multiplied by the convolution power. The fixed radial weights and all changes between ordinary density and physical numerator have polynomial cost on this region. Consequently

$$
\limsup a^{-1}\log\|Y_a^{(0)}\|_{\rm TV}\le D_0,
\tag{HRM-9}
$$

and the donor numerator has the same upper rate. The least canonical action on its limiting support is

$$
S_{\rm old}=2\pi\left[
\sqrt{e_*^{\rm old}+j_*}+
\sqrt{e_*^{\rm old}-j_*}\right]
=6.2624020878\ldots>D_0.
\tag{HRM-10}
$$

The canonical action decreases with $|J|$ on the fixed radial slab, so the endpoint in (HRM-10) is its minimum. The strict comparison is elementary: the two square roots there exceed $.66632$ and $.33036$, while
$\sqrt{\kappa(1+\kappa)}+.3R_*<.497819$.
The fixed-width slab does not change these rates. Hence the negative donor spends an exponentially vanishing fraction of the actual positive continuum, including after retaining the fixed floor. This uses the canonical action's strict excess over $R_\kappa$ on the donor, together with the actual initializer's complete error bound.

Accordingly (HRM-5) attains the desired floor on the core (HRM-2), and preserves it on its donor region. No floor on the remaining annulus is inferred.

## Outer row projection

Choose the fixed shaped collar

$$
s=\frac{17}{50}=.34,\qquad z=\frac{359}{1000}=.359,
\qquad N=\left\lfloor\frac a{50}\right\rfloor,
\qquad \nu=\frac1{50}.
\tag{HRM-11}
$$

For each occupied nonzero spin row, set

$$
L_J=\tau_J(sa),\quad U_J=\tau_J(za),\qquad
\tau_J(b)=b+\frac{J^2}{4b},\qquad
x_J(E)=\frac{2E-L_J-U_J}{U_J-L_J}.
\tag{HRM-12}
$$

The interval has width comparable to $a$, uniformly over $|J|\le .17a$, and lies outside the support in (HRM-8). With the probability measure $dx/2$ on $[-1,1]$, the Legendre reproducer is

$$
K_N(x,t)=\sum_{k=0}^N(2k+1)P_k(x)P_k(t).
\tag{HRM-13}
$$

Define the ordinary correction on that row by

$$
dQ_{a,J}(E)
=-\left[\int K_N(x_J(E),x_J(E'))\,
 dY_{a,J}^{(0)}(E')\right]\frac{dE}{U_J-L_J}.
\tag{HRM-14}
$$

The normalization in (HRM-14) is the pullback of $dx/2$. It gives

$$
\int E^k\,d(Y_a^{(0)}+Q_a)_J=0,
\qquad 0\le k\le N.
\tag{HRM-15}
$$

On the scalar row, instead use $u=\sqrt{E/a}$, the interval $[\sqrt s,\sqrt z]$, and the degree-$2N$ reproducer. This imposes (HRM-15) and also

$$
\int\sqrt E\,d(Y_a^{(0)}+Q_a)_0=0.
\tag{HRM-16}
$$

All corrections are ordinary bounded densities, with no new atoms. The same rule on $J$ and $-J$ preserves parity. Empty rows receive zero correction.

For $|x|\le1$, $|P_k(x)|\le1$, while for real $|t|>1$,
$|P_k(t)|\le\exp(k\operatorname{arcosh}|t|)$.
The extreme source energy in (HRM-8) is $\kappa a$. Uniformly over its occupied rows,

$$
\begin{aligned}
g_E&:=\max_{|j|\le .17}
\operatorname{arcosh}
\frac{\tau_j(s)+\tau_j(z)-2\kappa}
{\tau_j(z)-\tau_j(s)}<4,\\
g_u&:=\operatorname{arcosh}
\frac{\sqrt s+\sqrt z-2\sqrt\kappa}
{\sqrt z-\sqrt s}<4.
\end{aligned}
\tag{HRM-17}
$$

Here $\tau_j(b)=b+j^2/(4b)$ uses scaled variables. Both arguments are less than $\cosh4$; no fitted asymptotic coefficient is used. The kernel bounds, density conversion, and (HRM-9) imply

$$
\begin{aligned}
\limsup a^{-1}\log\|Q_a|_{J\ne0}\|_{\rm TV}&\le D_0+4\nu,\\
\limsup a^{-1}\log\|Q_{a,0}\|_{\rm TV}&\le D_0+8\nu,\\
\limsup a^{-1}\log\|Q_a\|_{\rm TV}&\le
\Gamma:=D_0+8\nu<6.416.
\end{aligned}
\tag{HRM-18}
$$

The same bounds hold for its pointwise physical numerator, up to polynomial factors. Every point in the new collar has canonical action at least $4\pi\sqrt s>7.32$. Its full vacuum null factors are bounded below by fixed positive factors there, since $|J|/a\le.17<2s$. The actual initializer error has rate at most $R_\kappa$. Thus the signed projection is absorbed by the actual positive reserve on the whole new collar, while the old core and donor are untouched.

The new response

$$
Y_a=Y_a^{(0)}+Q_a
\tag{HRM-19}
$$

therefore has every row moment (HRM-15), the scalar condition (HRM-16), and the same already established floor on the repaired core and both donor regions. Its response variation has upper rate $\Gamma$.

## Full energy price of the added projection

The projection is placed by shaped height, not by a common energy interval. At a point of row $J$ with $E=\tau_J(b)$, $sa\le b\le za$,

$$
\mathcal R_C(E,J)^2
=C\bigl(\tau_J(C)-E\bigr)
=(C-b)\left(C-\frac{J^2}{4b}\right)
\le\beta(\beta-s)a^2.
\tag{HRM-20}
$$

Use the actual ordinary inverse on $\Omega_C$, followed by its complete zero-band threshold anchor, to realize the response $Q_a$. The complete-column and anchor estimates in [hybrid edge completion](hybrid-edge-completion.md#complete-threshold-restoration), with the estimating coefficient taken down to $4\pi$ after the charge limit, give

$$
\boxed{
\limsup a^{-1}\log\sqrt{Q(\widehat q_a)}
\le\Gamma+4\pi\sqrt{\beta(\beta-s)}
<7.49<4\pi\sqrt\beta.}
\tag{HRM-21}
$$

The direct response density is included; its Hilbert norm has rate at most $\Gamma$. The threshold anchor is part of $\widehat q_a$ and leaves the full band response unchanged. For a coarse exact comparison in (HRM-21), $\pi<22/7$, $R_*<.275$, and $\sqrt{\kappa(1+\kappa)}<.416$ give an upper bound below $7.49$, whereas $\pi>3.14$ gives $4\pi\sqrt\beta>7.536$.

This bounds the root energy of the added projection's **complete lift**. It does not bound that lift's source variation by the same exponent; a generic source-variation estimate pays another exponential inverse factor. Since $Y_a^{(0)}$ had zero fixed-$C$ tilted-window pairings, the new pairing is exactly the pairing of $Q_a$, hence is carried by this already admitted subcap-energy correction. There is no claim that the new pairings vanish exactly.

The triangle inequality also makes the limitation precise. If the complete lift of the original response has a lower energy rate strictly above the right side of (HRM-21), the new lift retains that larger rate. The projection cannot cancel such a leading energy vector with a strictly smaller energy vector.

## Full arithmetic tail and the actual inverse

Let $V_a=\|Y_a\|_{\rm TV}$. The largest new input energy obeys

$$
E'/a\le z+\frac{(.17)^2}{4z}<.38,
\qquad
A:=4\pi\sqrt{2\beta\cdot .38}<6.6.
\tag{HRM-22}
$$

For a physical output $(E,j)\in\Omega_C$, write

$$
u_\pm=2\pi\sqrt{(E\pm j)(E'\pm J)}.
\tag{HRM-23}
$$

The Taylor coefficient of total phase degree $2n$ in
$\cos(u_+/m)\cos(u_-/m)$ is polynomial in the input energy $E'$ of degree at most $n$ on each fixed row $J$. Equations (HRM-15) cancel every coefficient through $n=N$ before any arithmetic sum. They also cancel the continued energy-independent term of the full kernel row by row; (HRM-16) cancels its scalar rank term. Thus the regular arithmetic series is the full induced kernel response $RY_a$; the separate direct measure $Y_a$ remains in $PY_a$.

The real cosine remainder and $|u_+|+|u_-|\le4\pi\sqrt{EE'}$ give, for every integer $M\ge1$,

$$
\boxed{
\sup_{\Omega_C}|H_{m>M}Y_a|
\le
\frac{2V_a(Aa)^{2N+2}}
{(2N+2)!(2N+1)M^{2N+1}}.}
\tag{HRM-24}
$$

The estimate includes every input and output spin and every denominator above $M$. It uses $|S(j,J;m)|/m\le1$ and
$\sum_{m>M}m^{-2N-2}\le[(2N+1)M^{2N+1}]^{-1}$.
No cross-spin cancellation of Kloosterman coefficients is assumed. At scalar output the same proof retains the factor $(E/(2\beta a))^{N+1}$, which makes the ordinary scalar measure integrable at zero. Nonzero-spin row volumes and their number cost only a polynomial. Therefore (HRM-24) also bounds the ordinary total variation of the restricted field with that polynomial loss.

Stirling's formula yields the uniform exponent

$$
\limsup a^{-1}\log
\left\|(H_{m>M}Y_a)\,d\omega\right\|_{{\rm TV},\Omega_C}
\le
\Gamma+2\nu\left[1+\log\frac{A}{2\nu M}\right]
<\Gamma+.04\left[1+\log\frac{165}{M}\right].
\tag{HRM-25}
$$

The actual shaped ordinary inverse satisfies $\|\mathcal I_C\|_{{\rm TV}\to{\rm TV}}\le e^{K a+o(a)}$ for some fixed finite $K$, by [shaped inversion](shaped-inverse.md). Fix any desired exponent $G$. Choose the integer $M$ once, independently of $a$, sufficiently large that

$$
\Gamma+K+.04\left[1+\log\frac{165}{M}\right]<G.
\tag{HRM-26}
$$

Then the actual inverse of the whole high-denominator field has source variation rate below $G$. The choice order is essential: choose the outer geometry and moment degree, fix the accepted finite inverse constant, then choose $M$, and finally let $a$ grow. $M$ can be extremely large; this is an asymptotic finite reduction, not an effective small-denominator algorithm. Any further fixed linear correction with an $e^{O(a)}$ ordinary norm can be included by increasing $K$ before this choice.

In particular the exact compact inverse decomposes as

$$
\mathcal I_CY_a
=Y_a-\mathcal I_C\bigl[(H_{m\le M}Y_a)d\omega\bigr]
-\mathcal I_C\bigl[(H_{m>M}Y_a)d\omega\bigr].
\tag{HRM-27}
$$

The first term already has response/source variation rate at most $\Gamma<4\pi\sqrt\beta$, and the last term can be made subcap by (HRM-26). All possible unaffordable cancellation or amplification is therefore confined to the middle term, with its actual signed source and the unchanged full inverse. Replacing that middle term by a sum of absolute donor and source bounds would lose precisely the correlation that remains to be proved.

## Scope

The construction imposes linearly many rowwise moments without undoing the known core positivity or introducing an unpriced arithmetic tail. Its new projection has a genuine complete root-energy bound and the high-denominator inverse source has a genuine ordinary-variation bound. These are different bounds on different objects.

No full-operator estimate for the retained low-denominator term in (HRM-27) is established. Row neutrality of the response $Y_a$ also does not imply the exact compact threshold compatibility $t(\mathcal I_CY_a)=0$. The admitted outer anchor used in (HRM-21) pays that compatibility for the added projection's complete root-energy estimate; it does not prove a compact threshold-free source within $\Omega_C$ or its variation cap. No full-annulus positive response or compact affine-neutral seed under the required source-variation cap follows. Existing larger-energy obstructions for the original causal response survive the subcap projection. A successful successor must change its leading joint response, while it may use the outer projection and arithmetic reduction above without paying another leading root-energy cost.
