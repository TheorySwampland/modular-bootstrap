# Moving thermal anchors

Date: 12 September 2026. Scope: exact positive integer relaxations of the [full torus problem](../input/statement.md). This note extends [cusp-coupling-route.md](cusp-coupling-route.md) to anchors that approach the self-dual point with the central charge. All integer witnesses constructed here are finite and nonmodular.

## Result

Let \(a=(c-1)/12\), and let

$$
0<U(c)<1,\qquad U(c)\longrightarrow1,\qquad s_c=-\log U(c)>0.
$$

Impose the exact first thermal derivative and the exact crossing pair at \(U(c)\). Any fixed finite collection of the hot rational-grid and thermal evaluations allowed in the preceding note may also be retained. The supremum gap of this relaxation obeys

$$
a+R_c-O(a^{-1})\leq G_{\rm mov}(c)\leq a+R_c,
\qquad R_c=a+O(1+a s_c).
\tag{1}
$$

Here \(R_c\) is the unique large root of an explicit scalar kernel equation below. The bounds hold for **every positive rate \(s_c\to0\)**, including rates faster than every exponential. In particular,

$$
\lim_{c\to\infty}\frac{G_{\rm mov}(c)}c=\frac16.
\tag{2}
$$

There is no feasibility transition at \(1-U\asymp c^{-1/2}\). That scale only marks failure of the preceding construction's separated-tier estimate. After removing the redundant first derivative and normalizing the remaining equation, integer rounding has a controlled Jacobian.

The root has an order-one crossover when \(a s_c\) is of order one, with explicitly different limiting offsets on its two sides. The \(c^{-1/2}\) scale can still enter a Taylor expansion of \(a/U\); it does not create a new positivity bound.

For each fixed number of coalescing anchors, a separate analytic continuation argument gives exact integer witnesses sufficiently close to the self-dual point. A diagonal choice supplies some increasing number of anchors converging uniformly to one, with gap slope tending to \(1/6\). The continuation radius is not controlled uniformly in the number of anchors. No theorem for an arbitrary prescribed growth schedule is claimed.

## The exact normalized kernel

Write

$$
b=\frac1{4\pi},\qquad \rho=e^{-2\pi},\qquad
v(y)=(1-e^{-2\pi y})^2,
$$

and

$$
A_c=(a+b)v(1)+2\rho(1-\rho),\qquad
p_c(E)=e^{-2\pi(a+E)}(E-b).
\tag{3}
$$

The first derivative identity is \(\sum_\alpha d_\alpha p_c(E_\alpha)=A_c\), where \(E_\alpha=\Delta_\alpha-a\). If the shifted gap exceeds \(b\), it defines a positive probability measure

$$
\mu_c=\frac1{A_c}\sum_\alpha d_\alpha p_c(E_\alpha)\delta_{E_\alpha}.
\tag{4}
$$

For \(s>0\), the thermal crossing kernel is

$$
\begin{aligned}
H_s(E)
&=e^{-s/2-2\pi E e^{-s}}
-e^{s/2-2\pi E e^s}\\
&=2e^{-2\pi E\cosh s}
\sinh(2\pi E\sinh s-s/2).
\end{aligned}
\tag{5}
$$

Normalize it by the first derivative:

$$
k_s(E)=\frac{H_s(E)}{4\pi s\,e^{2\pi a}p_c(E)}
=e^{-2\pi E(\cosh s-1)}
\frac{\sinh(2\pi E\sinh s-s/2)}
{2\pi s(E-b)}.
\tag{6}
$$

The parameter \(a\) cancels from the function \(k_s\); it enters through the target. Define \(\alpha_0=1,\alpha_1=-2,\alpha_2=1\) and

$$
\nu_{j,c}=\frac{\alpha_j e^{-2\pi j}(a-j+b)}{A_c},
\qquad
\sum_{j=0}^2\nu_{j,c}=1,
\qquad
T_c(s)=\sum_{j=0}^2\nu_{j,c}k_s(-a+j).
\tag{7}
$$

The \(\nu_{j,c}\) are signed vacuum coefficients, not a positive spectral measure. The exact moving-anchor equation is

$$
\int k_s(E)\,\mu_c(dE)=T_c(s).
\tag{8}
$$

The large root in (1) is defined by

$$
k_{s_c}(R_c)=T_c(s_c),\qquad R_c\sim a.
\tag{9}
$$

The apparent degeneracy as \(s\to0\) is explicit: \(k_s(E)\to1\), and (8) then repeats the probability normalization. For \(E\ne b\), its first nonconstant coefficient is

$$
\frac{k_s(E)-1}{s^2}
\longrightarrow
\frac16\left[z^2-4z+\frac54+
\frac1{2(z-\tfrac12)}\right],
\qquad z=2\pi E.
\tag{10}
$$

This is one sixth of the ratio of the third odd thermal derivative polynomial to the first. It is not a new sparsity or parity condition.

## Uniform root and derivative control

Set

$$
X=E-b,\quad
q=2\pi\sinh s,\quad d=2\pi(\cosh s-1),\quad
\eta=\frac{\sinh s-s}{2},\quad z=qX+\eta,
$$

and let \(\phi(z)=\coth z-z^{-1}\) for \(z>0\). Elementary hyperbolic estimates give

$$
\phi(z)\asymp\frac{z}{1+z},
\qquad
0<\phi'(z)\leq\frac{C}{(1+z)^2}.
\tag{11}
$$

For \(0<z\leq1\), these follow from the removable Taylor expansion and continuity; for \(z\geq1\), use \(\phi(z)\in[\phi(1),1]\) and \(\phi'(z)=z^{-2}-\sinh^{-2}z\). Differentiating (6) gives

$$
\ell_s(E):=\frac{k_s'(E)}{k_s(E)}
=q\phi(z)-d-\frac{\eta}{Xz}.
\tag{12}
$$

Uniformly for \(E\geq a/2\), as \(a\to\infty\) and \(s\to0\),

$$
\ell_s(E)\asymp\frac{s^2E}{1+sE}>0.
\tag{13}
$$

Indeed, the main term in (12) has this size. The ratios of the two subtracted terms to it are \(O(s+E^{-1})\) and \(O(sE^{-2}+E^{-3})\). In particular, \(k_s\) is strictly increasing throughout the range needed for the gap bound.

There is also uniform curvature control:

$$
0<\frac{k_s''(E)}{k_s'(E)}
\leq C\left(s+\frac1E\right),
\qquad E\geq a/2.
\tag{14}
$$

To see this, differentiate (12):

$$
\ell_s'(E)
=q^2\phi'(z)+
\left(\frac1{X^2}-\frac{q^2}{z^2}\right),
\qquad
\frac1{X^2}-\frac{q^2}{z^2}
=\frac{\eta(z+qX)}{X^2z^2}.
$$

Equation (11) bounds \(\ell_s'/\ell_s\) by \(C/E\); also \(\ell_s\leq Cs\). Since \(k_s''/k_s'=\ell_s+\ell_s'/\ell_s\), this proves (14).

The target in (7) lies near the reflected value \(k_s(-a)\). Fixed shifts of its argument have logarithmic derivative of size \(O(as^2/(1+as))\); the bounded signed coefficients summing to one therefore give

$$
\log\frac{T_c(s)}{k_s(-a)}
=O\left(\frac{as^2}{1+as}\right).
\tag{15}
$$

In particular, \(T_c(s)>0\) for large \(c\). To compare the reflected value with \(k_s(a)\), put \(A=2\pi a\sinh s\). Exactly,

$$
\log\frac{k_s(-a)}{k_s(a)}
=4\pi a(\cosh s-1)
+\log\frac{a-b}{a+b}
+\log\frac{\sinh(A+s/2)}{\sinh(A-s/2)}.
\tag{16}
$$

Separate \(\log(\sinh z)=\log z+\int_0^z\phi(t)dt\). The rational terms in (16) combine to

$$
2\operatorname{arctanh}\!\left(\frac ba\frac{s}{\sinh s}\right)
-2\operatorname{arctanh}(b/a)
=O(s^2/a),
$$

while the remaining short integral of \(\phi\) is \(O(as^2/(1+as))\). Thus (16) is \(O(as^2)\), uniformly even for arbitrarily small \(s\).

Integrating the positive lower bound (13) over \(a\pm C(1+as)\), and using (15)–(16), brackets a unique root with

$$
R_c=a+O(1+as_c)=a+o(a).
\tag{17}
$$

Strict monotonicity holds beyond that bracket as well. If a spectrum satisfying (8) had shifted gap above \(R_c\), its positive expectation would exceed \(T_c(s_c)\). Gaps below \(a/2\) already obey the desired bound. This proves the exact upper inequality in (1).

## Integer witnesses for every approach rate

Define a second, exact normalization

$$
S_c(E)=\frac{k_{s_c}(E)-T_c(s_c)}
{k_{s_c}'(R_c)}.
\tag{18}
$$

The equations become \(\int d\mu_c=1\) and \(\int S_c\,d\mu_c=0\). From (14), for bounded \(u\),

$$
S_c(R_c+u)
=u+O((s_c+a^{-1})u^2),
\qquad
S_c'(R_c+u)=1+O((s_c+a^{-1})|u|).
\tag{19}
$$

These estimates remove the small factor \(s_c^2\) before any inversion. They do not lose a factor \(s_c^{-2}\).

Take \(h_c=a^{-1}\) and two scalar energies \(E_\pm=R_c\pm h_c\). There are unique positive probability weights \(w_\pm\) with

$$
w_-+w_+=1,\qquad
w_-S_c(E_-)+w_+S_c(E_+)=0,
\qquad w_\pm=\frac12+o(1).
$$

Give the two scalar primaries preliminary real multiplicities

$$
D_\pm=\frac{A_c w_\pm}{p_c(E_\pm)}
=\exp[4\pi a+o(a)].
\tag{20}
$$

They satisfy the derivative and anchor exactly. Round each multiplicity to a positive integer \(N_\pm\), then hold these integers fixed and vary the two energies.

For the normalized rows, the energy-Jacobian columns at the preliminary solution are

$$
w_\pm
\begin{pmatrix}
p_c'(E_\pm)/p_c(E_\pm)\\
[p_c'(E_\pm)/p_c(E_\pm)]S_c(E_\pm)+S_c'(E_\pm)
\end{pmatrix}.
$$

Using \(p_c'/p_c=-2\pi+(E-b)^{-1}\) and (19), its determinant is

$$
2\pi^2 h_c[1+o(1)].
\tag{21}
$$

Its inverse is \(O(a)\), and the normalized Hessian is bounded on a fixed small energy box. The rounding residual is \(\exp[-4\pi a+o(a)]\). A contraction argument therefore corrects both equations with energy shifts bounded by a polynomial in \(a\) times this exponential, which is much smaller than \(h_c\).

The resulting positive integer finite spectrum has

$$
\Delta_1\geq a+R_c-\frac2a
\tag{22}
$$

for large \(c\). It has integer spin zero, strict positive chiral weights, an exact unique vacuum, local finiteness and all-temperature convergence. This proves the lower inequality in (1). Endpoint attainment at \(a+R_c\) is not asserted.

### Retaining fixed hot cusp constraints

The same construction can retain any fixed finite hot rational-grid and thermal evaluation system admitted in [cusp-coupling-route.md](cusp-coupling-route.md). Add its old parity-paired high tiers at energies \(E=a/h^2\), where the finitely many heights \(h<1\) are fixed. Their derivative-weighted masses decay like

$$
\exp[-2\pi a(1/h-1)^2].
$$

For any fixed \(C>1\), integrating (14) from \(R_c\) to \(E=Ca\) gives

$$
|S_c(E)|+|S_c'(E)|
\leq \operatorname{poly}(a)e^{O(as_c)}=e^{o(a)}.
\tag{23}
$$

Thus those high tiers remain exponentially small in both normalized moving-anchor rows. Conversely, the two energies near \(R_c=a+o(a)\), with counts (20), are exponentially small in the fixed hot rows after normalization by their vacuum targets. The fixed hot block retains its bounded inverse, while (21) costs only \(O(a)\). Solving the full real-weight system before rounding and applying the full energy correction preserves positivity and (22).

The exact derivative supplies the order-one thermal mass bound, so all retained sampled cusp equations have the actual absolute transformed-heavy precision, as in the preceding note. The witnesses match no open interval. At fixed constructed \(c\), their finite primary sums give \(F(iy)=O(\sqrt y)\) as \(y\downarrow0\), contradicting the vacuum growth required by full \(S\) invariance. They remain explicitly nonmodular.

## The root offset and its crossover

Let

$$
L_c=2\pi a s_c,\qquad
d_{\rm vac}=\frac{2\rho}{1-\rho}.
$$

For \(L\geq0\), define continuously at zero

$$
d_*(L)=d_{\rm vac}
+\frac1{2\pi}
\left[1+\frac{L^2}{L\coth L-1}\right],
\qquad
d_*(0)=d_{\rm vac}+\frac2\pi.
\tag{24}
$$

If \(L_c\) stays in any fixed compact interval of \([0,\infty)\), then

$$
R_c=a+d_*(L_c)+O(a^{-1}).
\tag{25}
$$

Here is a uniform check at the potentially singular endpoint \(L=0\). Divide (6) and (7) by \(\sinh L/L\), put \(E=a+d\) with \(d\) in a fixed bounded interval, and expand in \(a^{-1}\). Their difference is

$$
\frac1a\left[
(L\coth L-1)
\left(d-d_{\rm vac}-\frac1{2\pi}\right)
-\frac{L^2}{2\pi}
\right]
+O_M(L^2/a^2),
\qquad 0\leq L\leq M.
\tag{26}
$$

The remainder has the displayed \(L^2\) factor: both exact expressions are analytic in \(a^{-1}\), even in \(L\), and equal one at \(L=0\) for every \(a\). Since \((L\coth L-1)/L^2\) extends to a positive function at zero, division gives (25) uniformly even when \(L_c\) tends to zero arbitrarily fast.

If instead \(L_c\to\infty\), then

$$
R_c=\frac a{U(c)}+C_{U(c)}+o(1)
=\frac a{U(c)}+d_{\rm vac}+\frac1\pi+o(1),
\tag{27}
$$

where

$$
C_U=\frac{\log[v(1/U)/(U^2v(1))]}{2\pi(1-U)}.
$$

The opposite exponential branches must be compared before they are discarded. At \(E=a/U+d\), let \(T=4\pi a\sinh s\). Their correction factors are

$$
B_v=U\frac{v(U)}{v(1/U)}e^{-T},
\qquad
B_p=U^{-1}e^{-T/U-2\pi(U^{-1}-U)d}.
$$

For bounded \(d\), they satisfy

$$
|B_v-B_p|\leq Cs(1+T)e^{-T}.
\tag{28}
$$

Consequently, after dividing the root equation by \(2\pi(1-U)\), their combined error is \(O((1+T)e^{-T})\), and the remaining prefactor error is \(O((as)^{-1})\). Both vanish when \(L_c\to\infty\). Bracketing at \(d=C_U\pm1\), followed by the exact equation, proves (27). This argument also covers slowly divergent \(L_c\); dropping each branch separately would produce a spurious factor \(s^{-1}\).

For example, if \(1-U(c)\sim\kappa c^{-\alpha}\), with fixed \(\kappa,\alpha>0\), then:

* If \(\alpha>1\), \(R_c=a+d_{\rm vac}+2/\pi+o(1)\).
* If \(\alpha=1\), \(R_c=a+d_*(\pi\kappa/6)+o(1)\).
* If \(0<\alpha<1\), \(R_c=a/U(c)+d_{\rm vac}+1/\pi+o(1)\).

In every case the sharp gap slope is \(1/6\). Strict \(U(c)<1\) is essential: at exactly \(U=1\), the unnormalized crossing pair is an identity and does not impose the limiting third-derivative equation.

## Several coalescing anchors

The [finite-jet construction](finite-jet-route.md) supplies, at every fixed derivative order and sufficiently large \(c\), an exact positive integer finite witness with gap at least \(2a-a^{2/3}\). Its reserved energy variables have Jacobian onto the finite polynomial moment space. In particular, for any fixed \(N\geq2\), the first \(N\) odd thermal derivative rows have rank \(N\). Choose \(N\) energy variables with an invertible minor, leaving the other integer counts and energies fixed.

Let \(\mathcal F_{\mathbf E}(x)=F_{\mathbf E}(ie^x)\), including the vacuum, and define the analytic function

$$
\mathcal B_{\mathbf E}(u)=
\frac{\mathcal F_{\mathbf E}(\sqrt u)
-\mathcal F_{\mathbf E}(-\sqrt u)}{2\sqrt u}.
\tag{29}
$$

The singularity at \(u=0\) is removable. Fix distinct positive \(\lambda_1,\ldots,\lambda_{N-1}\). For a real parameter \(t\), impose the \(N\) Newton divided-difference rows of \(\mathcal B_{\mathbf E}\) at the successive node lists

$$
[0],\quad [0,\lambda_1^2t^2],\quad\ldots,\quad
[0,\lambda_1^2t^2,\ldots,\lambda_{N-1}^2t^2].
\tag{30}
$$

Each row extends analytically in \(t^2\) to zero. There the rows become

$$
\frac{\mathcal F_{\mathbf E}^{(2k+1)}(0)}{(2k+1)!},
\qquad 0\leq k<N.
\tag{31}
$$

At \(t\ne0\), their simultaneous vanishing is exactly equivalent to the first derivative at zero and the \(N-1\) crossing pairs

$$
F(ie^{-\lambda_jt})=F(ie^{\lambda_jt}).
\tag{32}
$$

The analytic inverse-function theorem at the exact integer jet witness therefore gives a radius \(r_{c,N}>0\) and energies analytic in \(t^2\), with the same positive integers, satisfying all these equations for \(|t|<r_{c,N}\). Shrink the radius so every changed energy moves by less than one. Positivity, physical spin support and a gap of at least \(2a-a^{2/3}-1\) survive.

The radius depends on \(c,N\) and the fixed \(\lambda_j\). This local continuation makes no assertion that the higher odd jet identities used at \(t=0\) remain exact for \(t\ne0\).

There is a precise existential consequence for a growing collection. Choose thresholds \(c_N\uparrow\infty\) so that, for every \(c\geq c_N\), the fixed-\(N\) base exists and its gap ratio differs from \(1/6\) by at most \(1/N\). Let \(N(c)=\max\{N:c_N\leq c\}\), choose \(\lambda_j=j\), and take

$$
0<t_c<\min\left\{r_{c,N(c)},\frac1{cN(c)}\right\}.
\tag{33}
$$

Then \(N(c)\to\infty\), all the anchors \(e^{-jt_c}\) tend to one uniformly in \(1\leq j<N(c)\), and exact integer spectra satisfy their crossing equations and the first derivative with gap slope tending to \(1/6\). Increasing anchor count by itself therefore does not force an improvement. The construction supplies some slow growth and sufficiently rapid coalescence; it does not establish a prescribed rate for either.

## Limiting positivity and the remaining question

For each fixed number of odd derivative constraints, divide by the positive first-derivative measure (4), and scale energy by \(a\). At leading order, the next fixed derivative ratios are even powers, so their moment system is

$$
\int x^{2k}\,\mu_c(dx)=1+O_k(a^{-1}),
\qquad x=E/a,\quad 1\leq k<N,
\tag{34}
$$

under a fixed positive shifted-gap margin. The lower-degree terms are uniformly smaller on \(E\geq\beta a\), \(\beta>0\), and the highest positive moment controls their integrals. The limiting positive measure \(\delta_1\) satisfies every such fixed moment equation. This explains the consistent \(1/6\) scale; the exact integer constructions above supply more than this leading observation.

The single-anchor theorem is uniform in its approach rate. The multiple-anchor result has only the stated local continuation radius and existential diagonal consequence. Controlling many anchors at prescribed rates, including the full cost of their divided differences, remains a different problem. Neither leading moments nor a raw ill-conditioned matrix establish a new bound.

These relaxations preserve exact selected crossing equations and positive integer spectra, but fail full modularity. No bound on the physical modular remainder norm and no resolution of C is obtained.

## Verification

The hyperbolic normalization, uniform monotonicity and curvature, root bracketing, integer correction with \(a^{-1}\) separation, fixed-hot-constraint extension and both offset regimes were independently checked. Review retained cancellation between the opposite exponential branches and the uniform \(L^2\) remainder at zero; either omission would invalidate a claimed arbitrary-rate statement.

The divided-difference continuation and diagonal quantifiers were independently reviewed. Its use of the finite-jet artifact requires the stated energy-Jacobian rank, not just existence of a moment-matching spectrum. No numerical optimization or prescribed growing-order feasibility claim is used.
