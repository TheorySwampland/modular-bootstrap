# Nonvanishing integrated pole in a fixed complex sector

For every simple nonreal macroscopic determinant pole with limiting parameter
\[
u=e^{i\theta},\qquad 0<|\theta|\le\pi/3,
\]
the actual full-spin complex moment is uniformly nonzero relative to its absolute moment:
\[
\boxed{|\mathcal L_{u,a}|\ge .1\,\mathcal V_{u,a}}
\]
for all sufficiently large \(a\). Consequently its complete signed integrated Bessel column has a relative \(O(a^{-1/2})\) expansion on \(H=B-t\sqrt a\), uniformly for \(0<t_0\le t\le T\). The actual column has an exponential rate strictly above \(7.559623\), hence above the required cap.

The proof retains the actual row-dependent Padé weights, the integer spin sum, and the signed MWK remainder. It uses a finite-degree deformation theorem, not a derivative of a limiting root measure. Poles nearer the Stokes boundary, the real Stokes pole, and the complete turning cut remain separate obligations; this is not a lower bound for their sum with the columns treated here.

The [entry](../ENTRY.md) was read in full. The source remains [the specified shifted member](specified-shifted-source.md). The exact quantities \(\mathcal L_{u,a},\mathcal V_{u,a}\) and the full-spin additive expansion are defined in [the complex Padé weight calculation](complex-pade-pole-weight.md). The new derivative input is [finite-degree Padé root motion](finite-pade-root-motion.md).

## Exact normalized row factor

Let \(z_a\) be the determinant pole and \(q_r=(z_a+ad r-ac)/(ad)\). Write \(\mathscr H_{z_a,a,r}(E)\) for the complete complex row weight from the complex-weight note, including the positive-zero product, growing denominator, full Padé error, and exterior Legendre kernel. At a retained energy define
\[
G_{a,E}(\delta)
=\frac{\mathscr H_{z_a,a,r}(E)}{\mathscr H_{z_a,a,0}(E)}
 e^{\ell_u\delta},
\qquad r=\frac\delta{ad},\qquad \ell_u=\frac{2\pi}{u}.
\tag{1}
\]
For all sufficiently large \(a\), every denominator in (1) is nonzero. The positive square and second-kind representations are nonzero off the spectral half-line, and the exterior Legendre bracket is uniformly separated from zero on the retained source interval. Thus \(G_{a,E}(0)=1\), and its continuous logarithm is fixed by \(\log G_{a,E}(0)=0\).

The finite-degree root-motion theorem gives
\[
-.1<x_j'(r)\le0,
\tag{2}
\]
for each actual target zero. Its inverse-Stieltjes identity includes the full factor \(W_rI_r/Q_r\), not only \(W_r/Q_r\). In the sector \(|\theta|\le\pi/3\), it yields
\[
\begin{gathered}
\left|\partial_\delta\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}\right|<9.56,
\qquad
\Re\partial_\delta\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}<2.83,\\
\left|\partial_\delta\arg\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}\right|
\le2.34+3.13\sqrt3.
\end{gathered}
\tag{3}
\]
The actual source denominator contributes a real logarithmic derivative between \(-7.35\) and \(0\) after inversion. The remaining factors in (1) have the following uniform physical derivative bounds:
\[
\begin{array}{c|c|c|c}
\text{factor}&|\partial_\delta\log|&\Re\partial_\delta\log&|\partial_\delta\arg|\\ \hline
\Pi_B(E-\delta)&8.23&8.23&0\\
(B+\delta-E)^{-K}&.001&0&0\\
\mathcal K_N(q_r,\xi(E))&.956&.956&.956\\
 e^{\ell_u\delta}&2\pi&2\pi&2\pi\sin(\pi/3)
\end{array}
\tag{4}
\]
The entries in the real-part column are upper bounds. The positive-zero product follows by differentiating its uniform action off its positive support. For the Legendre factor, differentiate the exact exterior formula: its leading logarithmic derivative is \(-N/(ad\sqrt{q_r^2-1})\), with an \(o(1)\) correction, and the same focal-distance bound used in the complex-weight note is uniform throughout the shift range. The finite factor \(q_a+r-q_r\) is constant along this motion.

Adding (3)–(4), with the real source-denominator contribution retained, gives the convenient bounds
\[
\boxed{
|\partial_\delta\log G_{a,E}|\le34,\qquad
\Re\partial_\delta\log G_{a,E}\le19,\qquad
|\partial_\delta\arg G_{a,E}|\le15.
}
\tag{5}
\]
They hold uniformly for all retained \(E\) and all physical shifts \(0\le\delta\le E^2/(4B)\). The finite-charge pole angle differs from its limiting angle by \(O(a^{-1})\); the strict slack in these constants absorbs that difference. In particular,
\[
e^{-34\delta}\le|G_{a,E}(\delta)|\le e^{19\delta},
\qquad |\arg G_{a,E}(\delta)|\le15\delta.
\tag{6}
\]
No limiting Padé-weight profile is assumed in (5) or (6).

## A quantitative half-Gamma sector estimate

Suppose a complex function \(G\) obeys (6), with \(G(0)=1\). Let
\[
q\ge q_*:=38.935,\qquad
I_q(G)=\int_0^\infty\delta^{-1/2}e^{-q\delta}G(\delta)\,d\delta,
\quad
V_q(G)=\int_0^\infty\delta^{-1/2}e^{-q\delta}|G(\delta)|\,d\delta.
\tag{7}
\]
A function defined only to the physical upper endpoint can be extended with the same modulus and phase bounds; the resulting exponentially small far tail will not enter the eventual spin calculation.

Put \(d_0=\pi/45\) and \(d_1=\pi/30\). On \([0,d_0]\), the cosine of the phase is at least \(1/2\); on \([d_0,d_1]\) it is nonnegative. Therefore
\[
\begin{aligned}
\Re I_q(G)
&\ge\frac12\int_0^{d_0}\delta^{-1/2}e^{-(q+34)\delta}\,d\delta
-\int_{d_1}^\infty\delta^{-1/2}e^{-(q-19)\delta}\,d\delta,\\
V_q(G)&\le\sqrt{\frac\pi{q-19}}.
\end{aligned}
\tag{8}
\]
For \(s,d>0\), the elementary tail bound
\[
\int_d^\infty\delta^{-1/2}e^{-s\delta}\,d\delta
\le\frac{e^{-sd}}{s\sqrt d}
\tag{9}
\]
gives, after division by the upper envelope in (8),
\[
\begin{aligned}
\frac{\Re I_q(G)}{\sqrt{\pi/(q-19)}}
\ge{}&\frac12\sqrt{\frac{q-19}{q+34}}\\
&-\frac{\sqrt{q-19}}{2\sqrt\pi(q+34)\sqrt{d_0}}
 e^{-(q+34)d_0}
-\frac{e^{-(q-19)d_1}}{\sqrt{\pi(q-19)d_1}}.
\end{aligned}
\tag{10}
\]
The first term increases with \(q\). Both subtracted terms decrease for \(q\ge q_*\); for the first of them its logarithmic derivative is at most \(1/[2(q-19)]-d_0<0\). At \(q=q_*\), the three terms in (10) are respectively greater than \(.26140\), less than \(.000402\), and less than \(.048415\). Thus
\[
\boxed{\Re I_q(G)>.2125\sqrt{\frac\pi{q-19}}\ge .2125\,V_q(G).}
\tag{11}
\]
This is a uniform sector estimate for an arbitrary function satisfying the actual derivative bounds. It does not replace \(G\) by a Gaussian or by a limiting Padé expression.

## The integer spin sum

At \(E=ax\), the exact leading MWK density has the uniform central expansion
\[
\frac{\rho^{(1)}_{a,J}(ax)}{\rho^{(1)}_{a,0}(ax)}
=e^{-q_x\delta_J}
\left[1+O\left(\frac{(1+\delta_J)^2}{a}\right)\right],
\qquad
q_x=\frac{2\pi\beta}{x^{3/2}},
\quad \delta_J=\frac{J^2}{4\beta a},
\tag{12}
\]
on every logarithmic shift range, uniformly for \(x\in[\epsilon_0,\kappa]\). Its exact global Gaussian bound controls the complement. The vacuum null factors are retained in (12); on this compact energy range their central ratios are \(1+O((1+\delta_J)/a)\).

The derivative bound (5) makes the Riemann-sum approximation uniform even though \(G_{a,E}\) depends on \(a\). With \(w=J/\sqrt a\), the derivative in \(w\) of
\[
e^{-q_xw^2/(4\beta)}G_{a,E}(w^2/(4\beta))
\]
has a uniformly bounded \(L^1\) norm, by \(q_x-19\ge q_*-19>0\). The same holds for the absolute value. Consequently
\[
\begin{aligned}
\frac1{\sqrt a}\sum_{J\ne0}
\frac{\rho^{(1)}_{a,J}(E)}{\rho^{(1)}_{a,0}(E)}G_{a,E}(\delta_J)
&=2\sqrt\beta\,I_{q_x}(G_{a,E})+o(1),\\
\frac1{\sqrt a}\sum_{J\ne0}
\frac{\rho^{(1)}_{a,J}(E)}{\rho^{(1)}_{a,0}(E)}|G_{a,E}(\delta_J)|
&=2\sqrt\beta\,V_{q_x}(G_{a,E})+o(1).
\end{aligned}
\tag{13}
\]
The sums use exactly the physical rows \(|J|<E\). Their omitted tails begin at a shift of order \(a\), uniformly because \(E\ge\epsilon_0a\). Equations (6), (12), and the global MWK envelope make them exponentially small. Excluding \(J=0\) changes the normalized sum by \(O(a^{-1/2})\). All errors in (13) are uniform over the retained energy interval.

Since \(q_x\) stays in a fixed compact interval and \(V_{q_x}(G)\ge\sqrt{\pi/(q_x+34)}\), the errors in (13) are also small relative to its positive second line. Applying (11) proves, eventually,
\[
\Re\sum_{J\ne0}\rho^{(1)}_{a,J}(E)G_{a,E}(\delta_J)
\ge .2\sum_{J\ne0}\rho^{(1)}_{a,J}(E)|G_{a,E}(\delta_J)|.
\tag{14}
\]
Thus there is no spin cancellation at a fixed energy after rotation by the zero-shift row phase.

## Alignment in the source energy integral

The zero-shift phase has very little variation over a fixed physical endpoint neighborhood. All of its energy-dependent factors except the exterior Legendre kernel are real with fixed sign. The exact Legendre formula gives
\[
\partial_E\arg\mathscr H_{z_a,a,0}(E)=O(a^{-1})
\tag{15}
\]
uniformly on the retained source interval. Its leading source Legendre factor has a constant real sign; only the bounded exterior bracket and rational denominator contribute to (15).

For completeness, the positive reference density
\[
w_a(E)=|\mathscr H_{z_a,a,0}(E)|\rho^{(1)}_{a,0}(E)
\]
concentrates at \(g=\kappa a\). The inverse source denominator has nonnegative logarithmic derivative, since every root lies at or above \(B\). The other leading derivatives yield
\[
\begin{aligned}
\partial_E\log w_a(E)
\ge{}&\frac{2\pi}{\sqrt x}
-2\pi\sqrt{\frac\beta{\beta-x}}
-\frac\nu{d\sqrt{((c-x)/d)^2-1}}+o(1)\\
\ge{}&5.7686+o(1)>5.7,
\qquad x=E/a\in[\epsilon_0,\kappa].
\end{aligned}
\tag{16}
\]
The minimum of the displayed elementary expression is at \(x=\kappa\). Its upper derivative is also bounded by a fixed constant, using the root lower bound for the source denominator. Therefore
\[
\frac{\int_{E<g-R}w_a(E)\,dE}{\int w_a(E)\,dE}
\le Ce^{-5.7R}.
\tag{17}
\]
The full-spin absolute density in (14) is uniformly comparable to \(\sqrt a\,w_a(E)\), either by (6), (13), or by the complete complex-weight estimate. It obeys the same tail conclusion with another fixed constant.

Take \(R=\log a\). On \([g-R,g]\), (15) aligns every zero-shift row phase with its value at \(g\), with error \(O((\log a)/a)\). The discarded absolute mass is \(o(1)\) of the total by (17). Integrating (14), and including the fixed complex factor \(U_a(z_a)\), proves
\[
\boxed{
\Re\left[e^{-i\arg[U_a(z_a)\mathscr H_{z_a,a,0}(g)]}
\mathcal L_{u,a}\right]
\ge .1\,\mathcal V_{u,a}>0
}
\tag{18}
\]
for all sufficiently large \(a\). This is the stated actual noncancellation theorem.

## Relative column and its rate

The full-spin additive Bessel expansion now becomes
\[
\boxed{
\mathfrak P_{u,a}(t)
=D_u a^{k_u/2}t^{k_u}
 e^{4\pi(1+\cos\theta)t\sqrt a-C_ut^2}
\mathcal L_{u,a}\,[1+O_T(a^{-1/2})],
}
\tag{19}
\]
uniformly for \(t\in[t_0,T]\). The exact constants \(D_u\ne0\), \(k_u\in\{0,1\}\), and \(C_u=2\pi\sin^2\theta/(\beta u)\) are those of the Bessel note. Its additive error includes the signed MWK remainder. Equation (18) justifies dividing that error by the actual complex moment; this was not justified by the earlier absolute estimate alone.

The two-sided product comparison and the endpoint concentration give an exact exponential rate. Put
\[
q_u=p_0-\frac\beta d u^2,\qquad
A_L=\sqrt{\beta/d},\quad A_\kappa=\sqrt{2p_0},\quad
\mathfrak g(q)=\log|q+\sqrt{q^2-1}|,
\tag{20}
\]
where the square root is chosen so the modulus in the logarithm is greater than one. Then
\[
\begin{aligned}
R(u)={}&R_0+
2\lambda\int\log\frac{|A_Lu-\sqrt{p_0-x}|}
{A_\kappa+\sqrt{p_0-x}}\,d\tau(x)\\
&+\nu[\operatorname{arcosh}p_0-\mathfrak g(q_u)]
+\rho\log\frac\beta{\beta-\kappa},\\
R_0={}&4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}],
\end{aligned}
\tag{21}
\]
and
\[
\lim_{a\to\infty}\frac1a\log\mathcal V_{u,a}
=\lim_{a\to\infty}\frac1a\log|\mathcal L_{u,a}|=R(u).
\tag{22}
\]
The finite factor \(U_a(z_a)\) has zero exponential rate: its physical Bessel numerator and positive-zero product have the same action at the nonreal pole, and their remaining nonzero factors have polynomial bounds. The complete-shift upper envelope and a fixed positive shift band transfer the zero-shift product rate to the full moment. The relative lower bound (18) then gives the second equality in (22).

Here is a useful measure-independent lower bound for (21). Put \(A=A_L\), \(b_* =\sqrt{p_0+1}\), and \(L=A^2=14.4\). For \(0\le\theta\le\pi/2\), the ratio
\[
\frac{|Ae^{i\theta}-b|}{A_\kappa+b}
\]
decreases with \(b\in[\sqrt{p_0-1},b_*]\). Its logarithmic derivative has the sign of
\[
b(A_\kappa+A\cos\theta)-A(A+A_\kappa\cos\theta)<0;
\]
the zero of this linear expression in \(b\) is larger than \(b_*\). Thus replacing \(b\) by \(b_*\) gives a lower bound for the integral in (21).

This lower bound increases with \(\theta\). To verify it without a scan, set \(v=L-p_0=10.2\) and
\[
g(\theta)=\mathfrak g(p_0-Le^{2i\theta}),\qquad
g''(0)=\frac{4L(p_0v+1)}{(v^2-1)^{3/2}}<2.415.
\tag{23}
\]
The absolutely convergent expansion of \(\operatorname{arcosh}\), followed by the power series in \(p_0/L\), writes \(g(\theta)\) as a constant minus a cosine series \(\sum_{j\ge1}a_j\cos(2j\theta)\) with every \(a_j\ge0\). Since \(|\sin(2j\theta)|\le j\sin(2\theta)\),
\[
g'(\theta)\le g''(0)\sin\theta\cos\theta.
\tag{24}
\]
The derivative of the lower bound in (21) is consequently at least
\[
\sin\theta\left[
\frac{2\lambda A b_*}{L+b_*^2-2Ab_*\cos\theta}
-\nu g''(0)\cos\theta\right]>0.
\tag{25}
\]
For the last inequality, use
\[
\cos\theta\,[L+b_*^2-2Ab_*\cos\theta]
\le\frac{(L+b_*^2)^2}{8Ab_*},
\]
and the strict elementary comparison
\[
2\lambda Ab_*>3.9286,
\qquad
\frac{\nu g''(0)(L+b_*^2)^2}{8Ab_*}<3.0440.
\tag{26}
\]
At \(\theta=0\), the lower bound is exactly the established real-origin lower envelope \(7.559623\ldots\). Therefore every pole covered by (18) satisfies
\[
\boxed{R(u)>7.559623>4\pi\sqrt\beta.}
\tag{27}
\]

The relative asymptotic (19) also supplies the missing amplitude hypothesis for finite-dimensional separation of the poles in this fixed sector: after normalization by their actual nonzero moments, the conjugate columns have distinct quadratic phases. It does not separate them from the untreated near-Stokes and real-pole columns. Those columns and the full turning cut remain in the complete diagnostic, so (27) is not a complete-source inverse obstruction.
