# A common angular reservoir

One positive measure on a fixed energy slice of the actual annulus reservoir matches the low scalar demand at leading exponential order for every fixed cold tilt. Its mass stays uniformly below the available canonical density, even if the scalar demand is increased from canonical order to the worst known initializer-error envelope. The same profile has a Gaussian limit that matches the actual microscopic tilted windows with relative error \(O(a^{-1})\).

These are simultaneous capacity and approximation statements. They do not construct an exact threshold-free completion, control its inverse energy, or give the exponentially accurate cancellation required by the proposed exterior energy cap.

The [entry](../ENTRY.md) was reread in full. The accepted window and completion estimates are those used in [annulus-monotone-cost.md](annulus-monotone-cost.md). The actual positive reservoir and known remote-anchor initializer are specified in [annulus-reservoir-geometry.md](annulus-reservoir-geometry.md). The arguments below use that initializer, including its complete anchor response.

## Window action

Fix

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
C=\beta a,\qquad
S_\kappa=4\pi\sqrt\kappa,\qquad
C_{\rm cap}=4\pi\sqrt\beta.
\tag{1}
$$

Write \(E=ax,\ J=aj\), and use \(u=\tanh\theta\) for the tilt. Thus

$$
d=\frac{\beta}{\cosh\theta}
=\beta\sqrt{1-u^2},\qquad
V_\theta(E,J)=
\frac{U_{da}(E\cosh\theta+J\sinh\theta)
+U_{da}(E\cosh\theta-J\sinh\theta)}2.
\tag{2}
$$

The exact \(U_b\) has order \(n=32\). At a macroscopic cold point it is negative and has exponential rate \(4\pi\sqrt{b(b-E)}/a-4\pi b/a\). Its oscillatory part has absolute rate at most \(-4\pi b/a\), up to polynomial factors. These facts apply uniformly on compact subsets of the corresponding scaled regions.

Introduce the coordinates

$$
T=\sqrt{\beta-\kappa},\qquad
t=\sqrt{\beta-x+\frac{j^2}{4\beta}},\qquad
z=\frac{j}{2\sqrt\beta}.
\tag{3}
$$

After adding back the common normalization \(4\pi d\), the cold action of the \(+\theta\) branch is

$$
4\pi\sqrt{\beta}\,
\sqrt{t^2-(z+\sqrt\beta u)^2}.
\tag{4}
$$

The branch is cold precisely when the radicand is positive. A scalar source at \(x=\kappa,\ j=0\), of ordinary mass rate \(s\), has normalized demand

$$
D_s(u)=s+4\pi\sqrt\beta\,\sqrt{T^2-\beta u^2},
\qquad
|u|<u_0:=\frac{T}{\sqrt\beta}.
\tag{5}
$$

The square root in (4) is used only on the cold region. Replacing it by a positive part would not preserve the comparison proved next on warm donor points.

## A single positive profile

Choose one fixed energy \(x\in(\kappa,\beta)\). On its slice define

$$
\begin{aligned}
j_{\max}&=\frac{\sqrt\beta(x-\kappa)}{T},\\
t(j)&=\sqrt{\beta-x+\frac{j^2}{4\beta}},
\qquad z(j)=\frac{j}{2\sqrt\beta},\\
\tau(j)&=\sqrt{(T-t(j))^2-z(j)^2},\\
H_{x,s}(j)&=s+4\pi\sqrt\beta\,\tau(j),
\qquad |j|\le j_{\max}.
\end{aligned}
\tag{6}
$$

The interval in (6) is exactly the condition \(t(j)+|z(j)|\le T\). In particular \(\tau\) is real and nonnegative. The positive donor mass on row \(J\) will have rate \(H_{x,s}(J/a)\).

For every fixed cold tilt,

$$
\boxed{
\sup_{\substack{|j|\le j_{\max}\\
t(j)>|z(j)+\sqrt\beta u|}}
\left\{
H_{x,s}(j)
+4\pi\sqrt\beta
\sqrt{t(j)^2-(z(j)+\sqrt\beta u)^2}
\right\}
=D_s(u).
}
\tag{7}
$$

To prove the upper bound, apply the reverse triangle inequality for future timelike vectors in two-dimensional Minkowski space to

$$
(T-t,-z)+(t,z+\sqrt\beta u)=(T,\sqrt\beta u).
\tag{8}
$$

Their proper times are \(\tau(j)\), the square root in (7), and the square root in (5). The proper time of their sum is at least the sum of their proper times.

Equality holds when both vectors are collinear. Equivalently, for some \(\lambda\in(0,1)\),

$$
t=(1-\lambda)T,\qquad
z=-\lambda\sqrt\beta u,\qquad
(1-\lambda)^2T^2-\lambda^2\beta u^2=\beta-x.
\tag{9}
$$

The last left-hand side strictly decreases from \(T^2\) to \(-\beta u^2\) on \([0,1]\). Since \(0<\beta-x<T^2\), there is exactly one solution. It is a cold donor point and lies in the support (6). Thus one positive angular profile realizes the supremum for every cold tilt, with a moving maximizing spin.

## Canonical capacity

Take

$$
x=x_*:=\frac{\beta}{1+\beta}
=.26470588235\ldots.
\tag{10}
$$

The canonical action at a physical interior point is

$$
\mathcal S(x,j)=2\pi\bigl(\sqrt{x+j}+\sqrt{x-j}\bigr)
=4\pi\sqrt g,\qquad
g=\frac{x+\sqrt{x^2-j^2}}2.
\tag{11}
$$

For the profile (6), set \(h=x-g\). Then \(j^2=4gh\), and

$$
t^2=\frac{(\beta-g)(\beta-h)}{\beta},\qquad
z^2=\frac{gh}{\beta}.
\tag{12}
$$

At the working parameters the whole slice satisfies

$$
\begin{aligned}
j_{\max}&=.150185253868\ldots,\\
g_{\min}
&=\frac{x_*+\sqrt{x_*^2-j_{\max}^2}}2
=.241341006661\ldots>\kappa,\\
g_{\min}&\le g\le x_*.
\end{aligned}
\tag{13}
$$

Here is an analytic lower bound for the capacity margin. At fixed \(g\), differentiation gives

$$
\frac{\partial}{\partial h}
\left[(T-t)^2-z^2\right]
=-1+
\sqrt{\frac{(\beta-\kappa)(\beta-g)}
{\beta(\beta-h)}}<0,
\tag{14}
$$

because \(0\le h\le g<\beta\). Therefore
\(\tau(j)\le T-\sqrt{\beta-g}\), where the right side is positive by (13). Define
\[
f(r)=\sqrt r+\sqrt\beta\,\sqrt{\beta-r}.
\]
For \(s=S_\kappa\), equations (11)–(14) imply

$$
\begin{aligned}
\mathcal S(x_*,j)-H_{x_*,S_\kappa}(j)
&\ge 4\pi\bigl(f(g)-f(\kappa)\bigr)\\
&\ge
4\pi\left(\min\{f(g_{\min}),f(x_*)\}-f(\kappa)\right)\\
&=.448535401984\ldots.
\end{aligned}
\tag{15}
$$

The second step uses concavity of \(f\), so its minimum on this interval is attained at an endpoint. Thus this is a uniform positive margin over the whole donor profile, including its endpoints.

The largest donor mass rate occurs at \(j=0\):

$$
\max_jH_{x_*,S_\kappa}(j)
=S_\kappa+4\pi\sqrt\beta
\left(\sqrt{\beta-\kappa}-\sqrt{\beta-x_*}\right)
=5.99459112104\ldots<C_{\rm cap}.
\tag{16}
$$

All donor points satisfy \(g\ge g_{\min}>.1725=\kappa(1+\kappa)\) and \(x_*-|j|\ge x_*-j_{\max}>0\). Hence they form a compact subset of the physical interior where the actual known-anchor initializer agrees with the canonical density to relative exponential accuracy. A fixed canonical floor can be retained without affecting the margin.

More strongly, the same profile accommodates the worst known scalar deficit envelope. The complete initializer error has rate at most \(R_0+\eta\), where

$$
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots,\qquad
R_0-S_\kappa=.352271289607\ldots.
\tag{17}
$$

For each sufficiently small fixed \(\eta>0\), choose the remote anchor as in the reservoir-geometry note. Replacing \(s=S_\kappa\) by \(s=R_0+\eta\) shifts the entire profile upward by \(R_0+\eta-S_\kappa\). Equations (15) and (16) then leave

$$
\begin{aligned}
\inf_j\bigl(\mathcal S-H_{x_*,R_0+\eta}\bigr)
&\ge .096264112377\ldots-\eta,\\
\max_j H_{x_*,R_0+\eta}(j)
&=6.346862410647\ldots+\eta<C_{\rm cap}.
\end{aligned}
\tag{18}
$$

The scalar negative part of that initializer on \([\kappa a,\beta a]\) has ordinary mass rate at most \(R_0+\eta\): the canonical main term is positive, the MWK remainder has smaller rate there, and the complete initializer error has the stated envelope. For scalar points \(E\ge\kappa a\), the normalized cold action is no larger than at \(\kappa a\). Thus (18) supplies a common positive capacity envelope even for this worst allowed scalar deficit. It does not identify the actual deficit mass or claim equality with its unknown tilted transform.

## Integer row realization

Choose a fixed nonnegative smooth bump \(\chi\) of integral one supported in a bounded energy interval. For every integer \(J\) with \(|J|\le a j_{\max}\), place the ordinary positive donor measure

$$
d\nu_{a,J}(E)
=\exp\!\left[aH_{x_*,s}(J/a)\right]
\chi(E-a x_*)\,dE.
\tag{19}
$$

Use a symmetric row set and symmetric masses. Multiplying (19) by any factor with logarithm \(o(a)\) does not change the conclusions. Conversion between ordinary density and the reference numerator costs only polynomial factors on this compact physical interior set. By (15) or (18), for all sufficiently large \(a\), the donor density is below the actual available density after any fixed canonical fraction is reserved.

For each fixed tilt with
\[
D_s(\tanh\theta)>C_{\rm cap},
\]
the full signed window pairing of this one measure satisfies

$$
\int V_\theta\,d\nu_a
=-\exp\!\left[
a\bigl(D_s(\tanh\theta)-4\pi d+o(1)\bigr)
\right].
\tag{20}
$$

The cold maximum is the unique point (9), with negative window coefficient. Integer row spacing is \(1/a\) in the scaled spin, and hence supplies rows approaching that point without exponential loss. The two branches have equal pairings by symmetry. Warm contributions have normalized absolute rate at most \(\max_j H_{x_*,s}(j)<C_{\rm cap}\), so they cannot cancel the cold leading term in (20). This also proves uniform exponential-rate matching on compact tilt sets separated from both the cold endpoint and the level \(D_s=C_{\rm cap}\).

Equation (20) matches exponential rates, not the tilt-dependent amplitudes. Near the cold endpoint the warm estimate can dominate the target rate, so no corresponding full signed asymptotic is claimed there.

## Microscopic actual-window matching

The same geometry also controls the angular scale \(\theta=\zeta/\sqrt a\). For a fixed \(x\in(\kappa,\beta)\), define

$$
t_x=1-\frac{x}{\beta},\qquad
h_x=4\pi\beta(1-t_x^{-1/2}),\qquad
k_x=\frac{2\pi}{\sqrt{t_x}}.
\tag{21}
$$

The exact large-argument expansion of the two Bessel terms in \(U_b\), including their prefactors, gives

$$
\frac{-V_{\zeta/\sqrt a}(a x,\sqrt a\,z)}
{-U_{\beta a}(a x)}
=e^{h_x\zeta^2/2}\cosh(k_xz\zeta)+O(a^{-1}),
\tag{22}
$$

uniformly for bounded \(z,\zeta\), with every fixed number of derivatives. Bounded energy offsets are allowed if the denominator is evaluated at the same energy. One way to check the exponent is to expand
\[
b_\theta=\beta a-\frac{\beta\zeta^2}{2}+O(a^{-1}),
\qquad
E_{\pm\theta}=a x+\frac{x\zeta^2}{2}\pm z\zeta+O(a^{-1});
\]
the window action changes by \(h_x\zeta^2/2\mp k_xz\zeta\). Its prefactor changes by \(1+O(a^{-1})\). The scalar demand at \(x=\kappa\) has the limiting ratio \(e^{h_\kappa\zeta^2/2}\).

Choose the positive spin variance

$$
v=\frac{h_\kappa-h_x}{k_x^2}
=
\frac{\sqrt\beta\sqrt{\beta-x}
\left(\sqrt{\beta-\kappa}-\sqrt{\beta-x}\right)}
{\pi\sqrt{\beta-\kappa}}.
\tag{23}
$$

For \(Z\sim N(0,v)\),
\[
e^{h_x\zeta^2/2}\,\mathbb E\cosh(k_x Z\zeta)
=e^{h_\kappa\zeta^2/2}.
\]
At \(x=x_*\),
\[
v=.0192415729186\ldots,
\]
whereas the canonical spin variance at that energy is \(x_*^{3/2}/\pi=.0433506402402\ldots\). Formula (23) is also the Hessian of the common profile:

$$
H_{x,s}(j)=H_{x,s}(0)-\frac{j^2}{2v}+O(j^4).
\tag{24}
$$

An actual positive donor measure can match the zeroth window exactly. Let \(\mu_a\) be a positive scalar demand with a fixed bounded energy profile in \(\kappa a+O(1)\), and put
\[
A_a=-\int U_{\beta a}\,d\mu_a>0,\qquad
w_0(E)=-U_{\beta a}(E)>0
\]
on the donor cell. Let \(p_a(J)\) be the normalized discrete Gaussian proportional to \(\exp[-J^2/(2av)]\), truncated to \(|J|\le\sqrt a\log a\). Then

$$
d\widetilde\nu_{a,J}(E)
=\frac{A_a\,p_a(J)\chi(E-a x)}{w_0(E)}\,dE
\tag{25}
$$

is positive and has \(-\int U_{\beta a}\,d\widetilde\nu_a=A_a\) exactly. Its ordinary total mass rate is \(H_{x,s}(0)\) when \(\mu_a\) has mass rate \(s\). It therefore fits the same actual reserve at \(x=x_*\). Equations (22) and (23), Gaussian tail bounds, and the integer-grid Gaussian sum imply, for every fixed \(Z_0\),

$$
\sup_{|\zeta|\le Z_0}
\left|
\frac{-\int V_{\zeta/\sqrt a}\,d\widetilde\nu_a}{A_a}
-\frac{-\int V_{\zeta/\sqrt a}\,d\mu_a}{A_a}
\right|
=O(a^{-1}).
\tag{26}
$$

The use of the exact \(w_0(E)\) in (25) includes the bounded energy profile and all zero-tilt prefactors.

Higher Bessel expansions suggest correcting the spin Gaussian by even Hermite polynomials to cancel further powers of \(a^{-1}\). That possible extension is not needed or claimed here. In particular, no estimate for an expansion order growing with \(a\) is available.

## Remaining quantitative gap

The leading common profile and the microscopic Gaussian show that separate tilted capacities and the leading microscopic angular family do not exhaust the positive reservoir. They do not supply exact all-tilt cancellation. The [exact angular-window moment constraint](angular-window-moment.md) proves additional mass and parabolic-depth identities for compact integer-spin responses. In particular, a nonzero scalar deficit in \((.15a,.18a)\), removal on the fixed-energy donor profile above, and positive addition confined near the upper scalar energy \(.30a\) cannot cancel every tilt exactly. That obstruction allows arbitrary donor amplitudes and does not require a lower exponential bound on the deficit mass. It is compatible with the leading and microscopic approximations here because it is not yet a quantitative stability or inverse-energy estimate.

The required accuracy is substantially stronger than any fixed-order result above. For canonical scalar demand, the zero-tilt normalized action is

$$
D_{S_\kappa}(0)
=S_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}
=8.32211508423\ldots.
\tag{27}
$$

The accepted exterior pairing estimate for a correction of root-energy rate at most \(C_{\rm cap}\) allows normalized error rate at most \(C_{\rm cap}=7.53982236861\ldots\). Thus even at zero tilt, cancellation at that energy scale requires relative exponential accuracy with exponent at least

$$
D_{S_\kappa}(0)-C_{\rm cap}
=.782292715623\ldots.
\tag{28}
$$

The construction (25) makes the zero-tilt error exactly zero, but its controlled error on the nonzero microscopic family is only \(O(a^{-1})\). Neither (7), (20), nor (26) bounds the inverse energy or supplies the exponential accuracy in (28). Establishing such a bound, or a quantitative obstruction to it for a sufficiently flexible signed annulus response, remains necessary for a higher-gap construction.
