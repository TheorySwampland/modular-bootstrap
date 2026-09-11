# Angular integral route

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). This continues the construction audit by extracting consequences of full angular crossing from the verified [thermal control](thermal-control.md). The results below are necessary conditions on a hypothetical counterexample family, together with one conditional implication. They do not prove or disprove C.

## Setup

Write

$$
a=\frac{c-1}{12},\qquad y_0=\frac{\sqrt3}{2},\qquad
v_x(y)=|1-e^{2\pi ix-2\pi y}|^2,
$$

and distinguish the angular generating function from a fixed-spin mass:

$$
\begin{aligned}
\mathcal M(x,y)&=\sum_\alpha d_\alpha
 e^{-2\pi y\Delta_\alpha}e^{2\pi ixJ_\alpha},\\
M(y)&=\mathcal M(0,y),\\
M_J(y)&=\sum_{\alpha:J_\alpha=J}d_\alpha e^{-2\pi y\Delta_\alpha}.
\end{aligned}
$$

Assume a sequence with fixed \(\varepsilon>0\) and

$$
g=\Delta_1(Z)\geq(1/12+\varepsilon)c,\qquad c\longrightarrow\infty.
\tag{1}
$$

All constants below may depend on \(\varepsilon\) and on fixed temperatures, but are uniform over spectra satisfying (1). Thermal control supplies

$$
M(1)\leq Q=O_\varepsilon(1),\qquad
M(t)\leq Qe^{-2\pi(t-1)g}\quad(t\geq1),
\tag{2}
$$

and, for every fixed \(0<y<1\),

$$
M(y)=\frac{v_0(1/y)}{y}
 e^{2\pi a(1/y-y)}[1+O(e^{-\kappa_{\varepsilon,y}c})].
\tag{3}
$$

The reduced partition function

$$
F(x+iy)=\sqrt y\,e^{2\pi ay}
[v_x(y)+\mathcal M(x,y)]
\tag{4}
$$

is modular invariant. No parity symmetry is assumed.

## Exact angular relation

Set

$$
x'=-\frac{x}{x^2+y^2},\qquad
Y=\frac{y}{x^2+y^2}.
$$

The full \(S\) relation gives the exact identity

$$
\boxed{
\mathcal M(x,y)=
\frac{e^{2\pi a(Y-y)}}{\sqrt{x^2+y^2}}
[v_{x'}(Y)+\mathcal M(x',Y)]-v_x(y).
}
\tag{5}
$$

This retains the vacuum descendant factor and the entire spin sum. Whenever \(Y>1\), (2) controls the second term in the square bracket uniformly in \(x'\). In particular, for every fixed \(0<y<1\), a sufficiently small fixed neighborhood of \(x=0\) obeys

$$
\frac{\mathcal M(x,y)}{M(y)}
=A_y(x)\exp\!\left[
-\frac{2\pi a x^2}{y(x^2+y^2)}
\right]+O(e^{-\kappa c}),
\tag{6}
$$

where

$$
A_y(x)=
\frac{y}{\sqrt{x^2+y^2}}\,
\frac{v_{-x/(x^2+y^2)}(y/(x^2+y^2))}
{v_0(1/y)},\qquad A_y(0)=1.
$$

The error is an absolute error after normalization by \(M(y)\). A smaller fixed neighborhood gives a uniform positive \(\kappa\).

## Angular suppression away from the thermal axis

Applying absolute thermal bounds to the modular image in (5) gives

$$
\frac{|\mathcal M(x,y)|}{M(y)}
\leq C_{\varepsilon,y}
\left[
 e^{-2\pi a\delta_y(x)}
 +e^{-2\pi a(1/y-y)}
\right],
\tag{7}
$$

with

$$
\delta_y(x)=\frac1y-\max\!\left(
\frac{y}{x^2+y^2},\,\frac{x^2+y^2}{y}
\right).
$$

One can obtain the same bound by using \(|Z(x+iy)|\leq Z(iy)\), which follows from the positive descendant expansion, and then using thermal control on its \(S\) image. Eta factors on the compact range of transformed temperatures only change the constant in (7).

For \(0<y<1\), \(x\ne0\), the condition \(x^2+y^2<1\) guarantees \(\delta_y(x)>0\). Thus for \(0<y<y_0\), the estimate applies throughout a period \(-1/2\leq x\leq1/2\). More quantitatively, \(\delta_y(x)\geq k_yx^2\) for some \(k_y>0\). To check this, split into \(Y\geq1\) and \(Y\leq1\):

$$
\delta_y(x)=
\begin{cases}
\displaystyle\frac{x^2}{y(x^2+y^2)},&Y\geq1,\\[6pt]
\displaystyle\frac{1-x^2-y^2}{y},&Y\leq1.
\end{cases}
$$

In the second case \(1-x^2-y^2\geq3/4-y^2>0\). The second exponential in (7) can also be bounded by a Gaussian on the finite interval. Hence

$$
\boxed{
\frac{|\mathcal M(x,y)|}{M(y)}
\leq C_{\varepsilon,y}e^{-\kappa_y a x^2},
\quad |x|\leq\tfrac12,\quad 0<y<y_0.
}
\tag{8}
$$

At \(x=1/2,y=y_0\), the exponent in (7) is exactly zero. The estimate does not extend across that point by continuity with a uniform positive rate.

## Spin law

For the primary canonical probability distribution at temperature \(y\), (6) is its spin characteristic function. Substituting \(x=t/(2\pi\sqrt c)\) proves

$$
\frac{J}{\sqrt c}\ \Longrightarrow\
N\!\left(0,\frac1{12\pi y^3}\right),
\qquad 0<y<1.
\tag{9}
$$

This weak convergence uses only a neighborhood of \(x=0\).

For \(0<y<y_0\), the global estimate (8) also controls Fourier inversion. Since \(J\in\mathbb Z\),

$$
\frac{M_J(y)}{M(y)}
=\int_{-1/2}^{1/2}
\frac{\mathcal M(x,y)}{M(y)}e^{-2\pi iJx}\,dx.
$$

Set \(x=u/\sqrt a\). Equation (6) tends to \(e^{-2\pi u^2/y^3}\), while (8) gives an integrable bound independent of \(a\). Its Gaussian Fourier transform yields the local theorem

$$
\boxed{
\frac{M_J(y)}{M(y)}
=\frac{y^{3/2}}{\sqrt{2a}}
\exp\!\left[-\frac{\pi y^3J^2}{2a}\right]
[1+o_{\varepsilon,y,K}(1)],
\quad |J|\leq K\sqrt a .
}
\tag{10}
$$

Uniformity holds for each fixed \(K\), and for \(y\) in compact subsets of \((0,y_0)\). In particular, the leading mass is positive for every integer spin in this range. The scalar formula is

$$
M_{J=0}(y)
\sim\sqrt{\frac{y}{2a}}\,v_0(1/y)
e^{2\pi a(1/y-y)}.
\tag{11}
$$

The local theorem was also independently derived by a different method: subtract the vacuum on modular cusp neighborhoods of height greater than one, bound the remaining invariant function by \(O_\varepsilon(e^{2\pi a/y_0})\), and evaluate the denominator-one cusp saddle. That saddle gives

$$
\frac{y\,v_0(1/y)}{\sqrt{2a}}
e^{2\pi a/y-\pi y^3J^2/(2a)}
$$

for the Fourier coefficient of the reduced partition function. Denominators at least two have smaller exponential rate. This independently checks the coefficient and exponent in (10).

## Spin residue and rational cusp

Let \(M^{[r]}(y)\) be the mass of primaries whose spin is \(r\) modulo a fixed integer \(m\). Finite Fourier inversion and (7) imply

$$
\frac{M^{[r]}(y)}{M(y)}
=\frac1m+O(e^{-\kappa c})
$$

provided

$$
0<y<
\sqrt{1-\left(\frac{\lfloor m/2\rfloor}{m}\right)^2}.
\tag{12}
$$

In particular, every fixed modulus works for \(y<y_0\).

There is a more explicit, lower-temperature-range formula at a rational cusp. If \((p,q)=1\), \(q\geq2\), choose integers \(A,B\) with \(Ap+Bq=-1\). The modular image of \(p/q+iy\) has real part \(A/q\) and height \(1/(q^2y)\). Therefore for fixed \(0<y<1/q^2\),

$$
\frac{\mathcal M(p/q,y)}{M(y)}
=
\frac{v_{A/q}(1/(q^2y))}
{q\,v_0(1/y)}
\exp\!\left[-\frac{2\pi a}{y}(1-q^{-2})\right]
[1+O(e^{-\kappa c})].
\tag{13}
$$

This is an exact modular-image derivation with an explicit asymptotic error, rather than an assumption of uniform random spins.

## Dimension localization

Fix \(0<y<y_0\) and an integer sequence \(|J_c|\leq K\sqrt c\). Applying (10) at temperatures in a neighborhood of \(y\) gives

$$
\frac1c\log M_{J_c}(t)
\longrightarrow f(t)=\frac{\pi}{6}(t^{-1}-t).
$$

Exponential Markov bounds at \(t=y\pm s\) then show that the conditional canonical distribution within this spin sector satisfies

$$
\frac{\Delta}{c}\longrightarrow
L(y)=\frac{1+y^{-2}}{12},
\tag{14}
$$

with exponentially small probability outside every fixed neighborhood. For example, the upper tail is bounded by

$$
e^{-2\pi sc(L(y)+\delta)}
\frac{M_{J_c}(y-s)}{M_{J_c}(y)}.
$$

Its logarithm divided by \(c\) is \(-2\pi s\delta+O(s^2)+o(1)\), which is negative for a sufficiently small fixed \(s>0\). The lower tail is analogous. Thus every spin in the range of (10) has primaries in the corresponding dimension window for sufficiently large \(c\).

For scalars, taking \(c\to\infty\) first and then \(y\uparrow y_0\) gives the conditional bound

$$
\limsup\frac{\Delta_{\mathrm{scalar},1}}c\leq\frac7{36}.
\tag{15}
$$

This is a consequence of the hypothetical violating gap (1), not an unconditional scalar bound. It does not exclude arbitrarily small positive margins in (1); it would exclude margins \(\varepsilon>1/9\). Even extending the local theorem to every \(y<1\) would only move this canonical argument toward coefficient \(1/6\). Producing dimensions near \(a\) requires information beyond this vacuum-controlled canonical saddle.

## A quantitative requirement on modular completion

The angular argument has a complementary formulation that identifies a specific missing harmonic estimate. It avoids assigning an unproved discretization to a regularized Poincaré sum.

Choose \(0<\eta<1\) and a smooth function \(\chi_\eta(t)\in[0,1]\), independent of \(c\) and of the spectrum, equal to zero for \(t\leq\eta/2\) and to one for \(t\geq\eta\). Set

$$
V_c(x+iy)=\sqrt y\,e^{2\pi ay}v_x(y),\qquad
P_{c,\eta}(\tau)=
\sum_{\gamma\in\Gamma_\infty\backslash PSL(2,\mathbb Z)}
\chi_\eta(\operatorname{Im}\gamma\tau)V_c(\gamma\tau).
\tag{16}
$$

This sum is locally finite: the cutoff bounds
\(|q\tau+d|^2\leq2y/\eta\), hence bounds the bottom row of every contributing modular matrix. Thus (16) defines an ordinary convergent modular invariant function. For \(y>2/\eta\), only the identity cusp contributes and \(P_{c,\eta}=V_c\).

Consequently

$$
R_{c,\eta}=F-P_{c,\eta}\in
L^2(PSL(2,\mathbb Z)\backslash\mathbb H,d x\,d y/y^2)
\tag{17}
$$

whenever the primary gap exceeds \(a\). This remainder can be analyzed by the usual automorphic spectral decomposition. The cutoff is part of its definition; its norm is not an intrinsic quantity independent of the chosen completion.

For any fixed \(Y>1\) with \(\eta<1/Y\), the identity term in \(P_{c,\eta}(x+iY)\) is exactly \(V_c(x+iY)\), and every other term is nonnegative. Their angular average obeys

$$
\begin{aligned}
A_c(Y)&:=
\int_{-1/2}^{1/2}
[P_{c,\eta}(x+iY)-V_c(x+iY)]\,dx\\
&\sim
\frac{Y\,v_0(1/Y)}{\sqrt{2a}}e^{2\pi a/Y}.
\end{aligned}
\tag{18}
$$

To check (18), unfold the denominator-one terms to the real line. Near their unique maximum,

$$
\operatorname{Im}S(x+iY)
=\frac1Y-\frac{x^2}{Y^3}+O(x^4),
$$

and the cutoff equals one. The amplitude at the maximum is \(Y^{-1/2}v_0(1/Y)\), and the Gaussian width is \(\sqrt{Y^3/(2a)}\). Denominators at least two have image height at most \(1/(4Y)\), so they are exponentially smaller. At fixed \(\eta,Y\), only finitely many terms occur. The estimate is uniform on compact \(Y\) intervals satisfying these strict inequalities.

By contrast, the actual nonvacuum scalar contribution is bounded by

$$
\begin{aligned}
B_c(Y)&:=\sqrt Y\,e^{2\pi aY}M_{J=0}(Y)\\
&\leq\sqrt Y\,Q
\exp[2\pi a-2\pi(g-a)(Y-1)].
\end{aligned}
\tag{19}
$$

The scalar Fourier mode of the remainder is exactly

$$
(R_{c,\eta})_0(Y)=B_c(Y)-A_c(Y).
\tag{20}
$$

If \(Y>\max(1,(12\varepsilon)^{-1})\), then

$$
\frac{B_c(Y)}{A_c(Y)}
\leq O(\sqrt a)\exp\!\left[
2\pi(Y-1)\left(\frac aY-(g-a)\right)
\right]\longrightarrow0
$$

exponentially. A putative counterexample must therefore have

$$
(R_{c,\eta})_0(Y)
\sim-\frac{Y\,v_0(1/Y)}{\sqrt{2a}}e^{2\pi a/Y}.
\tag{21}
$$

This correction is exponentially large in absolute size, while remaining exponentially small relative to the vacuum at that same temperature.

There is an \(L^2\) consequence. For \(0<\varepsilon<1/12\), fix \(\eta<12\varepsilon\). Choose

$$
(12\varepsilon)^{-1}<Y_1<Y_2<\eta^{-1}.
$$

Parseval or Cauchy–Schwarz in the angular variable, followed by integration over this interval inside the fundamental cusp, gives

$$
\|R_{c,\eta}\|_2^2
\geq\int_{Y_1}^{Y_2}
|(R_{c,\eta})_0(Y)|^2\,\frac{dY}{Y^2}.
$$

Equation (21), uniform on that interval, implies \(\liminf c^{-1}\log\|R_{c,\eta}\|_2\geq\pi/(6Y_2)\). Letting \(Y_2\downarrow(12\varepsilon)^{-1}\) after the limit proves

$$
\boxed{
\liminf_{c\to\infty}
\frac1c\log\|R_{c,\eta}\|_2\geq2\pi\varepsilon,
\qquad 0<\eta<12\varepsilon<1.
}
\tag{22}
$$

There is a useful way to remove an artificial cutoff dependence. For two fixed cutoffs \(\eta,\eta'\), their difference only uses modular images of heights at most \(\max(\eta,\eta')\). On the fundamental domain the relevant cosets and heights lie in a bounded region depending on those fixed cutoffs. Hence

$$
\|P_{c,\eta}-P_{c,\eta'}\|_2
\leq C_{\eta,\eta'}e^{2\pi a\max(\eta,\eta')}.
\tag{23}
$$

For a fixed hypothetical sequence, let

$$
r_\eta=
\limsup_{c\to\infty}
\frac1c\log(1+\|R_{c,\eta}\|_2).
$$

The triangle inequality gives

$$
r_\eta\leq
\max\!\left(r_{\eta'},\frac{\pi}{6}\max(\eta,\eta')\right),
$$

and the reverse inequality with the two cutoffs exchanged. Therefore

$$
\Gamma[\{Z_n\}]=\lim_{\eta\downarrow0}r_\eta
\tag{24}
$$

exists: either the rates tend to zero, or any rate strictly larger than the small cutoff-error rate forces equality of all sufficiently small-cutoff rates. These rates are finite under (1), since thermal control bounds the fundamental cap and (2) controls the remaining cusp. The same argument shows that \(\Gamma\) does not depend on the detailed choice of the compatible cutoff functions.

Equation (22) implies \(\Gamma[\{Z_n\}]\geq2\pi\varepsilon\) for \(0<\varepsilon<1/12\). Thus the named missing hypothesis **vanishing remainder rate**, \(\Gamma[\{Z_n\}]=0\) for every sequence satisfying (1), for every fixed \(0<\varepsilon<1/12\), would imply Conjecture C. This range suffices because a larger-margin counterexample is also a counterexample with any smaller fixed positive margin. A norm estimate for only one family would not supply this universal quantifier. This is weaker and more meaningful than asking for a subexponential remainder at every fixed cutoff: changing a fixed cutoff itself introduces known positive exponential rates of order \(\eta\). No proof of vanishing remainder rate has been obtained from the torus conditions. The calculation establishes a necessary exponential correction, not a reason to declare such a correction impossible.

## Relation to harmonic analysis

The standard harmonic approach subtracts a modular completion of the light sector before applying the automorphic \(L^2\) decomposition; the completion is not unique. [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, arXiv:2107.10744v3, 27 May 2022, §4.1](https://arxiv.org/html/2107.10744v3) supplies this framework. Equation (16) chooses a convergent cutoff completion explicitly, so (22) is not affected by an unspecified Poincaré regularization.

Angular averaging removes Maass cusp forms and retains the constant and Eisenstein components. A scalar-gap argument therefore needs information about those remaining components, not just the discrete automorphic eigenvalues. The Virasoro extension of [Benjamin–Chang, arXiv:2208.02259v2, 20 September 2022, §4](https://arxiv.org/html/2208.02259v2) instead removes exponential cusp growth by extra eta factors; its resulting coefficients are signed and mix spins. That crossing equation does not directly preserve the positive scalar measure used here.

## Verification and remaining gap

An independent subagent derived (5)–(15), including the cusp arithmetic and the dimension concentration. A second subagent verified the local spin theorem by the separate cutoff-and-saddle proof. The convergent completion, its scalar saddle, the norm argument (16)–(22), and the cutoff-removal argument (23)–(24) were independently checked and accepted. During review the initially proposed subexponential bound at every fixed cutoff was replaced by vanishing remainder rate, since fixed-cutoff differences can themselves be exponentially large.

The angular theorem uses positivity and integer spin, but not integer multiplicities. It therefore cannot by itself detect an obstruction special to positive integer weights. Its elliptic-height restriction and the resulting dimension scale are explicit. The new completion estimate reduces a possible conditional proof of C to a quantitative norm hypothesis; no argument currently establishes that hypothesis from the stated spectrum conditions.
