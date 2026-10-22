# Local scalar-deficit rate for the causal energy criterion

The full inverse energy of the exact causal repair is controlled by a positive moment of the **actual scalar deficit**. Its rate can be read from local deficit masses, without replacing the initializer by an arbitrary error envelope. This note gives that local criterion and the suppression required at the working cutoffs.

The [entry](../ENTRY.md) was reread in full. The actual integer-row construction is [integer window repair](integer-window-repair.md); the full energy comparison, including the complete threshold anchor and original initializer, is [causal deficit energy](causal-deficit-energy.md). The present deduction is a positive-measure Laplace principle and its numerical consequence. It makes no claim that the actual deficit attains, or violates, the resulting criterion.

## Actual positive measure

Fix the specified small-band remote-anchor initializer, including its fixed anchor choice and a fixed canonical floor fraction \(0\le\varepsilon<1\). Write its scalar numerator as \(r_{a,0}\), and define

$$
d\mu_a(E)
=d_a(E)\frac{dE}{E},
\qquad
d_a(E)=
\bigl(\varepsilon\rho^{(1)}_{a,0}(E)-r_{a,0}(E)\bigr)_+.
\tag{1}
$$

At the working parameters,
\[
\kappa=.15,\qquad\beta=.36,\qquad C=\beta a,
\]
the established bounds place \(\mu_a\) in \(g<E<.18a\), \(g=\kappa a\), and give its total mass rate at most \(R_0+\eta\), where
\[
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots.
\]
The small fixed \(\eta>0\) comes from the chosen initializer anchor. The measure may vanish.

Set

$$
A_\beta(x)=4\pi\sqrt{\beta(\beta-x)},
\qquad
\mathfrak M_a
=\int_g^{.18a}e^{aA_\beta(E/a)}\,d\mu_a(E).
\tag{2}
$$

The causal energy note proves that for every fixed \(\epsilon>0\), with suitable polynomial factors,

$$
\operatorname{poly}_\epsilon(a)^{-1}e^{-\epsilon a}\mathfrak M_a
\le \mathcal E_a
\le
\operatorname{poly}_\epsilon(a)
\left[
e^{(D_0+\eta+o(1))a}
+e^{\epsilon a}\mathfrak M_a
\right],
\tag{3}
$$

where
\[
\mathcal E_a=\sqrt{\langle y_a,P_C^{-1}y_a\rangle},
\qquad
D_0=6.255759902696\ldots
< C_{\mathrm{cap}}:=4\pi\sqrt\beta=7.539822368615\ldots.
\]
The upper estimate uses a fixed propagation coefficient strictly greater than \(4\pi\); its endpoint is not asserted. Equation (3) applies to each prescribed fixed finite-jet variant as well.

Choose \(\eta\) within the already established reserve margin. Then

$$
\boxed{
\limsup_{a\to\infty}a^{-1}\log\mathcal E_a<C_{\mathrm{cap}}
\quad\Longleftrightarrow\quad
\limsup_{a\to\infty}a^{-1}\log\mathfrak M_a<C_{\mathrm{cap}}.
}
\tag{4}
$$

The complete threshold anchor is orthogonal in energy to the band inverse seed, so it cannot cancel a large inverse energy. The original initializer's Hilbert part has a smaller known rate. The protected raw atom is retained separately rather than assigned a Hilbert-space norm; these statements are proved in the causal energy note.

## Local mass formula

For \(x\in I=[\kappa,.18]\), define the upper local mass rate

$$
D(x)=
\lim_{\delta\downarrow0}
\limsup_{a\to\infty}
\frac1a\log
\mu_a\bigl(a[x-\delta,x+\delta]\bigr).
\tag{5}
$$

Use \(\log0=-\infty\). The outer limit exists as a decreasing limit. No pointwise asymptotic for the density is assumed. This definition includes deficits concentrated on intervals much narrower than a macroscopic cell.

Positivity and compact support give the exact identity

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathfrak M_a
=\sup_{x\in I}\bigl[D(x)+A_\beta(x)\bigr].
}
\tag{6}
$$

For the lower bound, restrict the moment to any cell \(a[x-\delta,x+\delta]\) and use the minimum of \(A_\beta\) there. Take the upper limit in \(a\), then let \(\delta\) decrease to zero.

For the upper bound, at each \(x\) choose a sufficiently small neighborhood so that its eventual mass rate is within any prescribed positive error of \(D(x)\), and the variation of \(A_\beta\) is within the same error. A finite collection of these neighborhoods covers \(I\). The moment is at most the sum of their weighted masses; a finite sum has the largest upper exponential rate of its terms. Let the error tend to zero. If every local rate is \(-\infty\), the same argument uses any fixed negative bound and then sends it to \(-\infty\). The known uniform total-mass bound ensures that no positive infinite rate enters this argument.

Thus the actual criterion for the causal repair is

$$
\boxed{
\sup_{x\in[\kappa,.18]}
\left[D(x)+4\pi\sqrt{\beta(\beta-x)}\right]
<C_{\mathrm{cap}}.
}
\tag{7}
$$

A strict global margin is required. A bound only for the mass in one selected cell does not prove (7).

## Required deficit size

Define the largest permitted local mass rate at the energy cap by

$$
H_\beta(x)=C_{\mathrm{cap}}-A_\beta(x)
=4\pi\left[\sqrt\beta-\sqrt{\beta(\beta-x)}\right].
\tag{8}
$$

For example, if the actual local mass at the inner boundary has rate \(D(\kappa)\), a strict cap requires
\[
D(\kappa)<4.084641695545\ldots.
\]
This is a necessary condition at that point, not a claim about the actual mass.

The scalar canonical density has local mass rate \(S(x)=4\pi\sqrt x\). If an actual local deficit rate is parameterized as \(D(x)=S(x)-\delta(x)\), its required suppression relative to canonical order is

$$
\delta(x)>
\delta_{\mathrm{crit}}(x)
:=4\pi\left[
\sqrt x+\sqrt{\beta(\beta-x)}-\sqrt\beta
\right].
\tag{9}
$$

For sufficiency, a bound \(D(x)\le S(x)-\delta(x)\) with a uniform strict margin in (9) gives (7). For necessity, an actual lower local mass rate exceeding \(H_\beta(x)\) at even one point contradicts the strict energy cap.

| Scaled energy \(x\) | Mass-rate ceiling \(H_\beta(x)\) | Canonical suppression \(\delta_{\mathrm{crit}}(x)\) |
| --- | ---: | ---: |
| \(0.15\) | \(4.084641695545\) | \(0.782292715623\) |
| \(0.16\) | \(4.167911297716\) | \(0.858636948028\) |
| \(0.1725\) | \(4.274983512994\) | \(0.944222187782\) |
| \(0.18\) | \(4.340946653141\) | \(0.990512872649\) |

The threshold curve increases throughout this interval, because

$$
\delta_{\mathrm{crit}}'(x)
=2\pi\left[
\frac1{\sqrt x}-\frac{\sqrt\beta}{\sqrt{\beta-x}}
\right]>0
\quad\text{for }x<\frac{\beta}{1+\beta}.
\tag{10}
$$

Here \(\beta/(1+\beta)=.26470588235\ldots>.18\). The last table row describes the boundary of the known support enclosure; it does not assert any mass there.

The conservative initializer-error envelope \(D(x)\le R_0+\eta\) is too large to prove the criterion. At the inner boundary its excess over the required ceiling is

$$
R_0-H_\beta(\kappa)
=1.134564005230\ldots,
\tag{11}
$$

before the small anchor loss. This is the loss of the available bound. It is not a lower bound on the actual negative part.

## Remaining scalar problem

For this explicit causal repair, adding more fixed radial constraints does not replace the test in (7). The smaller-window energy lower bound still sees the actual positive deficit measure.

The next required information is therefore quantitative control of \(D(x)\), or directly of \(\mathfrak M_a\), for the original specified initializer. A sufficiently small upper bound would give the strict inverse-energy margin for the scalar repair. A sufficiently large actual local deficit would give a genuine obstruction to that repair. The current signed initializer-error envelope alone proves neither outcome. Remaining nonzero-spin deficits and exterior positivity are separate requirements for the full higher-gap construction.
