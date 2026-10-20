# The actual transport degree tradeoff

Increasing the Taylor degree within the same transport cannot be done independently of its actual target box. A nonzero spin row has no gap atom and gives a positive endpoint lower bound for the compensator itself. Combining this necessary box condition with the actual derivative cap restricts every fixed linear retuning to

$$
\boxed{
.220<\lambda<.232,\qquad 0\le\rho<.006,
\qquad m/a\longrightarrow\lambda,\quad K/a\longrightarrow\rho .
}
\tag{1}
$$

In particular, \(\rho=.01\) is excluded by the actual box, not just by an earlier sufficient estimate. The sharper formulas below give \(\rho<.005093\) using the already established bounds on the actual coupled measure.

The [entry](../ENTRY.md) was read in full. This note retains the geometry, source, polynomial transport, and orthogonality budget of [window-block-transport.md](window-block-transport.md). It covers both that original source and the finite augmentation with the selected large integer atom in [augmented-source-module.md](augmented-source-module.md). No certificate is rerun and no parameter scan is used. The resulting obstruction to all such degree retunings is developed in [radial-degree-obstruction.md](radial-degree-obstruction.md).

## Parameter and box

Keep

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad s=.23,\quad z=.28,\quad
c=.255,\quad d=.025,\quad \epsilon_0=.001,\quad p_0=4.2,\\
\Phi(x)=4\pi\left[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right],
\qquad g_0=\operatorname{arcosh}p_0,\qquad
\Delta\Phi=\Phi(s)-\Phi(\kappa),\\
L_0=\log\frac{\beta-\kappa}{\beta-s}
=\log\frac{21}{13},\qquad C_\rho=2g_0-L_0>0 .
\end{gathered}
\tag{2}
$$

The retuned denominator and projection degree are

$$
D_a=L_a\mathcal P_\Lambda t^KQ_{m,a},\qquad
n=m+\deg L_a+2K+68,\qquad
t(\xi)=\frac{c+d\xi}{\beta}-1.
\tag{3}
$$

For the modified source, multiply \(D_a\) by the same fixed-degree factor \(A_a=(c+d\xi)\mathcal P_\Lambda(t)\) and replace \(n\) by \(n+140\). Denote either choice by \((\widehat D,\widehat n)\). Thus \(\widehat n/a\to\lambda+2\rho\). Assume the existing finite-degree orthogonality inequality, with its construction's fixed additive constant:

$$
m+\deg L_a+4K+O(1)\le2m
\quad\text{eventually},\qquad
4\rho\le\lambda.
\tag{4}
$$

The second inequality is its necessary limiting consequence. Strict \(4\rho<\lambda\) is a convenient sufficient condition, while equality is also allowed when the finite-degree inequality retains enough fixed or sublinear slack. All projection identities below use that actual finite-degree assumption.

The box condition considered here is the actual one,

$$
\limsup_{a\to\infty}\frac1a\log
\sup_{\substack{sa<E<za\\J\in\mathbb Z}}
\frac{|\widehat w_{a,J}(E)|}{H_{a,J}(E)}
\le0.
\tag{5}
$$

A strict positive reserve margin implies (5). The necessary conclusions below require only this weaker condition.

## A positive nonzero-spin endpoint

Use the fixed row \(J=1\). Neither the unit atom nor the large modified atom is on this row. On the retained source \(\epsilon_0a\le E\le\kappa a\), its full MWK density is positive for sufficiently large \(a\). The positive leading density has rate \(4\pi\sqrt{E/a}\); the fixed-spin remainder has a uniform exponential deficit there. There is no spin-edge singularity on this interval once \(a\) is large.

At the left target endpoint, the ordinary Legendre kernel is

$$
K_{\widehat n}(-1,-u)
=\frac12\sum_{j=0}^{\widehat n}(2j+1)P_j(u)>0,
\qquad u>1.
\tag{6}
$$

The actual dual column \(q_{\beta,1}\) is positive on source and target and agrees with the interior window to smaller exponential order. Every denominator ratio in the transport has fixed positive sign after cancellation of the common signs. The complete integral defining \(\widehat w_{a,1}(sa)\), understood as its continuous target-endpoint extension, therefore has no signed cancellation.

Restrict this positive integral to \(\kappa a-1\le E\le\kappa a\). The kernel in (6) has rate \((\lambda+2\rho)g_0\). The window, fixed-spin density, finite denominator factors, and the factors at the target have their accepted uniform endpoint asymptotics. Their variation across this fixed physical source interval changes only bounded or polynomial factors. If

$$
G_a=\frac1a\log
\left|\frac{Q_{m,a}(-p_0)}{Q_{m,a}(-1)}\right|,
\tag{7}
$$

the resulting actual lower bound is

$$
\boxed{
\frac1a\log
\frac{|\widehat w_{a,1}(sa)|}{H_{a,1}(sa)}
\ge
-\Delta\Phi+\lambda g_0+\rho C_\rho-G_a+o(1).
}
\tag{8}
$$

The factor \(t^K\) contributes \(-\rho L_0\), while the extra \(2K\) Legendre degrees contribute \(2\rho g_0\). All fixed-degree augmentation factors have zero rate. The reserve at this fixed spin has rate \(4\pi\sqrt s\), which is already included in \(\Delta\Phi\).

Although the transport is supported on the open target interval, its defining formula has a continuous one-sided extension to \(E=sa\). Any actual uniform or essential-supremum box bound therefore also bounds this endpoint value. Equation (8) is consequently a necessary constraint on the actual box. It does not infer necessity from an upper bound for a kernel modulus.

## Entering the coupled range

The necessary constraint first bounds \(\lambda\) without any assumed limiting denominator measure. Every zero \(\zeta\) of \(Q_{m,a}\) exceeds \(p_0\), so

$$
\frac{\zeta+p_0}{\zeta+1}
\le\frac{2p_0}{p_0+1}=\frac{21}{13},
\qquad
G_a\le\frac maL_0.
\tag{9}
$$

Equations (5), (8), and (9) give

$$
\lambda(g_0-L_0)+\rho C_\rho\le\Delta\Phi.
\tag{10}
$$

The elementary bounds
\[
g_0>2.113,\qquad L_0<.480,\qquad
\Delta\Phi<.424
\]
already imply \(\lambda<.260\).

This is strictly within the accepted varying-root sampling range

$$
\lambda<
\frac{\sqrt{p_0-1}}{2\log5},
\tag{11}
$$

whose right side exceeds \(0.55\). Thus every fixed linear retuning that satisfies the actual box automatically lies in the range of [pade-coupled-potential.md](pade-coupled-potential.md). No initial restriction such as \(\lambda\le.24\) is needed.

The actual target-zero limit \(\tau\) is independent of \(\lambda\): it is the unique solution
\(\tau=\tfrac34\omega_F+\tfrac14\mathcal B_F\mathcal B_E\tau\).
Its denominator potential gives

$$
G_a\longrightarrow\lambda g_Q,\qquad
g_Q=
2\int_{-1}^1
\log\frac{\sqrt{2p_0}+\sqrt{p_0-u}}
{\sqrt{p_0+1}+\sqrt{p_0-u}}\,d\tau(u).
\tag{12}
$$

The exact necessary box tradeoff is therefore

$$
\boxed{
\lambda(g_0-g_Q)+\rho C_\rho\le\Delta\Phi.
}
\tag{13}
$$

The integrand decreases with \(b=\sqrt{p_0-u}\), so

$$
\begin{aligned}
g_Q^-
&:=2\log\frac{\sqrt{2p_0}+\sqrt{p_0+1}}
{2\sqrt{p_0+1}}
\le g_Q\\
&\le
2\log\frac{\sqrt{2p_0}+\sqrt{p_0-1}}
{\sqrt{p_0+1}+\sqrt{p_0-1}}
=:g_Q^+<.283.
\end{aligned}
\tag{14}
$$

Together with \(C_\rho>3.747\), this proves the convenient necessary inequality

$$
\boxed{1.830\lambda+3.747\rho<.424,}
\qquad\text{and in particular}\qquad
\lambda+2\rho<.232.
\tag{15}
$$

## Derivative compatibility

Under (4), the exact projection residual of the first derivative is the same Padé error for every retuning. The actual coupled error theorem therefore gives

$$
R_{\mathrm{der}}(\lambda)=R_0-2\lambda g_{\mathrm{act}},
\qquad
R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right].
\tag{16}
$$

The actual energy of the derivative does not depend on the compensator. The already bounded column and low-source replacements remain below this leading rate in the parameter region forced below.

For the modified source, the selected scalar multiplicity still has the required scale. Indeed, (15) implies \(\lambda+2\rho<.232\), because \(3.747>2(1.830)\). The scalar-cut endpoint phase in [large-multiplicity-derivative.md](large-multiplicity-derivative.md) retains a uniform positive slope:

$$
\Phi'(x)-\frac{\lambda+2\rho}
{\sqrt{(c-x)^2-d^2}}>5,
\qquad \epsilon_0\le x\le\kappa .
\tag{17}
$$

The left side is decreasing in \(x\), so it suffices to evaluate it at \(\kappa\) with coefficient \(.232\). The previous scalar prefactor proof consequently gives
\[
M(a)\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}
\]
after retuning as well. The full positive derivative source occupies order \(\sqrt a\) comparable spin rows, while its negative atom occupies one. Its \(O(a^{-1/2})\) relative contribution cannot cancel the derivative exponent in (16).

Let \(C_\beta=4\pi\sqrt\beta\). Any candidate satisfying the full inverse cap must, in particular, have \(R_{\mathrm{der}}(\lambda)\le C_\beta\), hence

$$
\lambda\ge
\frac{R_0-C_\beta}{2g_{\mathrm{act}}}.
\tag{18}
$$

The accepted coupled bound is
\[
1.7675393466976<g_{\mathrm{act}}
<1.7730179969806<1.773018.
\]
Equation (18) gives \(\lambda>.220\). Substitution in (15) gives
\(\rho<.006\), proving (1). This implication is also a necessary condition for a strict derivative subcap.

For a sharper, entirely explicit version, put
\[
g_{\max}=1.7730179969806,\qquad
\lambda_{\min}=\frac{R_0-C_\beta}{2g_{\max}}.
\]
Then

$$
\boxed{
\rho<
\frac{\Delta\Phi-\lambda_{\min}(g_0-g_Q^+)}{C_\rho}
=.00509288\ldots<.005093.
}
\tag{19}
$$

Here \(\lambda_{\min}=.22061048\ldots\). Thus the possible Taylor density is at most about half of \(0.01\), even when the denominator box gain and derivative gain are both replaced by their optimistic established bounds.

## Available sufficient region

The same formulas describe a simple sufficient region for the box and derivative estimates. The source monotonicity and target concavity arguments in [window-block-transport.md](window-block-transport.md) apply whenever, for example,

$$
\lambda+2\rho<.348,\qquad
\lambda+\rho<43d^2(p_0-1)^2=.2752.
\tag{20}
$$

The second inequality follows from the bound
\[
\Phi''+
\frac{\lambda}{d^2(p_0-1)^2}
+\frac{\rho}{(\beta-z)^2}<0;
\]
both denominators in the last two terms equal \(.0064\). The target minimum remains at \(s\), since the two denominator contributions reinforce the larger value at \(z\).

In this region, an explicit sufficient positive box margin is

$$
\eta_{\mathrm{suff}}
=\Delta\Phi-\lambda(g_0-g_Q^-)-\rho C_\rho>0.
\tag{21}
$$

The derivative is strictly below the cap whenever
\[
\lambda>
\frac{R_0-C_\beta}{2(1.7675393466976)}.
\]
The right side is \(.22129428\ldots\). Letting \(\lambda\) approach it from above, (21) permits any fixed

$$
\rho<
\frac{\Delta\Phi-
\dfrac{R_0-C_\beta}{2(1.7675393466976)}(g_0-g_Q^-)}
{C_\rho}
=.00306904\ldots.
\tag{22}
$$

These choices have ample orthogonality slack and satisfy (20). They exhibit what the existing sufficient bounds allow; they do not establish a full inverse estimate. The actual necessary bound (19), and the coarser rectangle (1), are the constraints used by the companion radial obstruction.
