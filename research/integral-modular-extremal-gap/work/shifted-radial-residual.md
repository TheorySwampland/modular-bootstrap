# Radial residual of the specified shifted transport

The specified shifted raw transport has additional radial residuals before the old high turning jet is reached. On a nonzero row, even the base genuine window is divided by a translated positive-zero product. The first derivative in this translation is exactly the unshifted nonscalar transport residual of the energy derivative of the window. Its finite coefficient has two positive real pole residues near the nonzero origin zeros.

These are exact row identities and a signed finite-pole mechanism. They do not prove an obstruction for the complete specified source. The physical shifts are of order one on the relevant spin scale, and every other finite pole and the complete propagation remain in the formulas below.

The [entry](../ENTRY.md) was read in full. The candidate is precisely [specified-shifted-source.md](specified-shifted-source.md). The algebra uses the accepted Bessel system, product factorization, positive scalar Padé problem, and local origin expansion. No denominator, target weight, or scalar multiplicity is changed.

## Exact row ratio

Write \(V(E)=\widetilde v_B(E)\), with \(B=\beta a\), \(\beta=.36\), and

$$
V(E)=\mathscr F_B(E)\Pi_B(E),\qquad
\mathscr F_B(E)=C_B E H_B(E),\qquad
\deg H_B=k_a\le68.
\tag{1}
$$

For a nonzero row, retain

$$
\begin{gathered}
\delta=\frac{J^2}{4B},\qquad r=\frac{\delta}{ad},\qquad
E'=E-\delta,\qquad \xi=\frac{E/a-c}{d},\\
\Pi_\delta(E)=\Pi_B(E'),\qquad
P_\delta(E)=(B+\delta-E)^KQ_{r,a}(\xi),\\
N=m+k_a+2K+208,\qquad
m=\lfloor .227a\rfloor,\quad K=\lfloor .0001a\rfloor .
\end{gathered}
\tag{2}
$$

Here \(Q_{r,a}\) is the actual translated-measure Padé denominator with the unchanged scalar target weight. The row transport is

$$
\mathcal T_\delta f(E)
=\frac{\Pi_\delta(E)}{P_\delta(E)}
\Pi_N\!\left(\frac{P_\delta f}{\Pi_\delta}\right)(\xi).
\tag{3}
$$

Define the shifted finite polynomial and the genuine ratio

$$
U_\delta(E)=\mathscr F_B(E'),\qquad
D_\delta=P_\delta U_\delta,\qquad
\mathcal R_{\gamma,\delta}(E)
=\frac{\widetilde v_{\gamma a}(E)}{V(E')}.
\tag{4}
$$

The exact identity is

$$
\boxed{
\widetilde v_{\gamma a}(E)-\mathcal T_\delta\widetilde v_{\gamma a}(E)
=V(E')\left[
\mathcal R_{\gamma,\delta}
-\frac{\Pi_N(D_\delta\mathcal R_{\gamma,\delta})}{D_\delta}
\right](E).
}
\tag{5}
$$

Up to a common nonzero constant,
\[
U_\delta(\xi)=(c+d\xi-dr)L_a(\xi-r).
\]
This is the natural shifted exceptional and origin factor in the relative-window formulation. It is not the determinant factor \(\mathcal P_\Lambda\).

At the base scale,

$$
\mathcal R_{\beta,\delta}(E)
=\frac{\mathscr F_B(E)}{\mathscr F_B(E')}
\frac{\Pi_B(E)}{\Pi_B(E')}.
\tag{6}
$$

For \(\delta>0\), this is not identically one, and the quantity reproduced by (3) is not generally a polynomial. Thus the zeroth genuine radial jet already has a residual. Formula (6) retains the entire product quotient; replacing it by its value at zero shift would discard part of the current candidate.

For clarity, the continuous nonscalar branch at \(\delta=0\) has denominator
\[
P_{\mathrm{ns},0}(E)=(B-E)^KQ_{0,a}(\xi).
\]
It is distinct from the actual scalar row, which includes \(\mathcal P_\Lambda^2\). All zero-shift derivatives below refer to this nonscalar continuation.

## The translated target-weight mismatch

Let

$$
F_r(\xi)=\int\frac{d\mu_{a,r}(p)}{p-\xi}=F_a(\xi-r),
\qquad
E_r(\xi)=Q_{r,a}(\xi)F_r(\xi)-A_{r,a}(\xi).
\tag{7}
$$

The actual row Padé condition is

$$
\int_{-1}^1 P(u)\rho_{0,a}(u)E_r(u)\,du=0,
\qquad
\deg P\le2m,\qquad
\rho_{0,a}(u)=L_a(u)(q_a-u).
\tag{8}
$$

The logarithmic parameter derivative of the window at the shifted energy, with \(E'\) held fixed, instead has the natural decomposition

$$
r_{1,r}(\xi)
=\frac1{4\pi a}
\left[
C_a+\frac{J_a(\xi-r)}{L_a(\xi-r)}
+(q_a+r-\xi)F_r(\xi)
\right].
\tag{9}
$$

Replacing \(F_r\) by \(A_{r,a}/Q_{r,a}\) defines \(r_{1,r}^{\mathrm P}\), with

$$
e_r=r_{1,r}-r_{1,r}^{\mathrm P}
=\frac{q_a+r-\xi}{4\pi a}\frac{E_r}{Q_{r,a}}.
\tag{10}
$$

The natural translated weight differs from (8) by

$$
\boxed{
\kappa_r(\xi)
=\frac{L_a(\xi-r)(q_a+r-\xi)}
{L_a(\xi)(q_a-\xi)}.
}
\tag{11}
$$

Set \(Z_r=\rho_{0,a}E_r/(4\pi a)\) and
\(\mathfrak c_a=C_Ba(ad)^{k_a}\). Then \(Z_r\) is orthogonal through degree \(2m\), and the exact multiplier is

$$
\begin{aligned}
D_\delta e_r&=M_r Z_r,\\
M_r(\xi)
&=(B+\delta-E)^K
\frac{U_\delta(E)(q_a+r-\xi)}{\rho_{0,a}(\xi)}\\
&=\mathfrak c_a(B+\delta-E)^K(c+d\xi-dr)\kappa_r(\xi).
\end{aligned}
\tag{12}
$$

The rational model \(D_\delta r_{1,r}^{\mathrm P}\) is a polynomial of degree at most \(m+K+k_a+2<N\). Therefore the exact shifted-parameter-derivative residual is

$$
\boxed{
(I-\mathcal T_\delta)
\left[\partial_\Lambda V(E')\right]
=\frac{\Pi_\delta}{P_\delta}
\left[M_rZ_r-\Pi_N(M_rZ_r)\right].
}
\tag{13}
$$

The notation \(\partial_\Lambda V\) in (13) holds \(E'\) fixed; constants in (9) use the original convention for that logarithmic derivative. At \(r=0\), \(\kappa_r=1\), and the multiplier has degree \(K+1\). Since \(N+K+1\le2m\) eventually, its projection vanishes. At \(r\ne0\), the multiplier is rational, with possible poles at the unshifted zeros of \(\rho_{0,a}\); ordinary polynomial orthogonality does not set the last term in (13) to zero.

This term is still explicit. If the polynomial part of a rational multiplier \(M\) has degree \(d\) with \(N+d\le2m\), and its principal parts are \(c_{\zeta,j}(\xi-\zeta)^{-j}\), then

$$
\Pi_N(MZ_r)(\xi)
=\sum_{\zeta,j}c_{\zeta,j}
\sum_{\ell=0}^{j-1}
\frac{\partial_\zeta^\ell K_N(\xi,\zeta)}{\ell!}
\int_{-1}^1\frac{Z_r(u)}{(u-\zeta)^{j-\ell}}\,du.
\tag{14}
$$

The finite Cauchy terms in (14) are part of the actual projection. Formula (11) shows exactly why the old scalar weighted module cannot simply be substituted on every shifted row.

## Joint Bessel propagation

Use \(\Lambda=4\pi B\), \(t=E'/B-1\), and the accepted balanced Bessel column

$$
Z=\begin{pmatrix}j_{33}(\Lambda^2t)\\
\Lambda j_{34}(\Lambda^2t)\end{pmatrix},
\qquad
V(E')=C(\Lambda)U_0Z,\qquad U_0=(-N_\Lambda,A_\Lambda).
\tag{15}
$$

Its two exact derivative matrices are

$$
\partial_\Lambda Z=
\begin{pmatrix}
0&-(t-1)/2\\
(t-1)/(2t)&(34/t-33)/\Lambda
\end{pmatrix}Z,
\qquad
\partial_{E'}Z=
\begin{pmatrix}
0&-2\pi\\
2\pi/t&-136\pi/(\Lambda t)
\end{pmatrix}Z.
\tag{16}
$$

Parameter differentiation also differentiates \(C\) and the coefficient row. These identities give every mixed scale and energy jet without translating or truncating the spectrum.

Let \(V^I,V^K\) be the two corresponding full Bessel branches, and

$$
W_\Lambda(E')
=V^I(E')\partial_\Lambda V^K(E')
-V^K(E')\partial_\Lambda V^I(E').
\tag{17}
$$

For the target values at scale \(\gamma a\) and energy \(E'+\delta\), the exact coefficient of \(r_{1,r}\) is

$$
b_{\gamma,\delta}(E')
=
\frac{
V^I_{\beta a}(E')V^K_{\gamma a}(E'+\delta)
-V^K_{\beta a}(E')V^I_{\gamma a}(E'+\delta)}
{W_\Lambda(E')}.
\tag{18}
$$

The companion cross product gives \(a_{\gamma,\delta}\), and
\(\mathcal R_{\gamma,\delta}=a_{\gamma,\delta}+b_{\gamma,\delta}r_{1,r}\).
Equation (18) retains both branches and their entire contribution; it is not an asymptotic replacement for (6).

Two low jets identify the missing finite determinant. Let
\[
\partial_{E'}V/V=a_E+b_Er_{1,r},
\qquad
\partial_\Lambda^2V/V=a_2+b_2r_{1,r}.
\]
With \(H_\Lambda\) and \(\mathcal P_\Lambda\) from the accepted row system,

$$
\boxed{b_E=\frac{4\pi H_\Lambda(t)}{\mathcal P_\Lambda(t)}.}
\tag{19}
$$

Indeed,
\[
\det(U_0,U_E)=-\frac{2\pi H_\Lambda(t)}t,\qquad
\det(U_0,U_1)=-\frac{\mathcal P_\Lambda(t)}{2t}.
\]
Also \(b_2=\partial_\Lambda\log W_\Lambda\). Using the exact Wronskian factorization gives

$$
b_2
=2\frac{C'}C-\frac{67}{\Lambda}
+\frac{\partial_\Lambda\mathcal P_\Lambda(t)}
{\mathcal P_\Lambda(t)}
-35\frac{\partial_\Lambda t}{t},
\qquad
\partial_\Lambda t=-\frac{1+t}{\Lambda},
\tag{20}
$$

where derivatives hold \(E'\) fixed. The nonscalar denominator has no factor that clears these general determinant poles. The fixed finite model and its error must therefore be projected together.

## Exact first shift derivative

For each fixed \(a\), the translated Padé coefficients are analytic near \(\delta=0\): their defining finite linear system is analytic and its normalized solution is unique. The base genuine window is exactly reproduced by the nonscalar zero-shift transport, since
\[
P_{\mathrm{ns},0}V/\Pi_B=P_{\mathrm{ns},0}\mathscr F_B
\]
is a polynomial of degree \(m+K+k_a+1<N\).

Differentiating the exact operator (3) now yields the useful cancellation

$$
\boxed{
\left.\partial_\delta
\left[(I-\mathcal T_\delta)V\right]\right|_{\delta=0}
=(I-\mathcal T_0)\partial_EV.
}
\tag{21}
$$

To check it, put \(w_\delta=\Pi_\delta/P_\delta\) and \(p=V/w_0\). Since \(\Pi_Np=p\),
\[
\left.\partial_\delta[(I-\mathcal T_\delta)V]\right|_0
=-w_0(I-\Pi_N)\left[p\,\partial_\delta\log w_\delta|_0\right].
\]
Here
\(\partial_\delta\log w_\delta|_0=-\Pi_B'/\Pi_B-\dot P_0/P_0\).
The term \(p\dot P_0/P_0=\mathscr F_B\dot P_0\) is a reproduced polynomial, including every derivative of the row Padé denominator. Removing the further polynomial \(P_0\mathscr F_B'\) leaves exactly the right side of (21).

This identity differentiates the transport, not the spin-dependent MWK source. It is a local identity for the nonscalar branch and does not treat a physical shift \(\delta_J=O(1)\) as small.

## Two surviving real origin poles

The accepted fixed-energy expansion is

$$
V(E)=e^{-y/2}
\left[\Lambda^{-2}A(y)+O(\Lambda^{-3})\right],
\qquad
y=4\pi E,\qquad
A(y)=\frac{11}{4}y(y^2-9y+12).
\tag{22}
$$

Its two nonzero origin zeros satisfy

$$
\begin{gathered}
y_\pm=\frac{9\pm\sqrt{33}}2,\qquad
E_\pm(\Lambda)=\frac{y_\pm}{4\pi}
+\frac{c_\pm}{4\pi\Lambda}+O(\Lambda^{-2}),\\
c_\pm=-\frac{3(y_\pm+4)}{2(2y_\pm-9)}\ne0 .
\end{gathered}
\tag{23}
$$

These expansions retain fixed derivatives in \(E\) and \(\Lambda\). On a fixed complex neighborhood of this origin cluster, the second branch is nonzero and obeys
\[
\partial_\Lambda\log V^K=-2+O(\Lambda^{-1}).
\]
Thus the zeros of \(W_\Lambda\) are the zeros of
\((\partial_\Lambda\log V^K)V-\partial_\Lambda V\).
The implicit-function expansion around each simple zero in (23) gives two simple real determinant zeros

$$
\boxed{
\zeta_\pm
=E_\pm+\frac12E_\pm'(\Lambda)+O(\Lambda^{-3})
=E_\pm-\frac{c_\pm}{8\pi\Lambda^2}+O(\Lambda^{-3}).
}
\tag{24}
$$

They are distinct from the exceptional window zeros \(E_\pm\) by a nonzero quantity of order \(\Lambda^{-2}\). The third origin determinant zero is the exact stationary zero \(E=0\). Its possible energy-coefficient pole is canceled by the factor \(E\) in \(\mathscr F_B\).

At either zero in (24),

$$
\operatorname*{Res}_{E=\zeta_\pm}b_E
=\frac12+O(\Lambda^{-1}).
\tag{25}
$$

This follows by dividing
\(V\,\partial_EV^K-V^K\partial_EV\)
by the first derivative in \(E\) of \(W_\Lambda\): their leading terms are respectively
\(-V^K\partial_EV\) and \(-2V^K\partial_EV\).

The accepted zero count also gives
\(\Pi_B(E)=e^{-2\pi E}[1+O(\Lambda^{-1})]\) on fixed energy compact sets. Combining (22)–(25) therefore gives

$$
\boxed{
\mathcal R_{\pm,a}
:=
\operatorname*{Res}_{E=\zeta_\pm}
[\mathscr F_B(E)b_E(E)]
=-\frac{c_\pm A'(y_\pm)}{4\Lambda^4}
+O(\Lambda^{-5})
=\frac{33\,y_\pm(y_\pm+4)}{32\Lambda^4}
+O(\Lambda^{-5})>0.
}
\tag{26}
$$

The two surviving residues have the same sign. Multiplication by the natural exceptional factor has made them small by a polynomial factor, but has not removed them.

## Exact residual and scope of the origin contribution

In this section only, use the nonscalar zero-shift branch \(P=P_{\mathrm{ns},0}\), the original scalar Padé error \(e=r_1-r_1^{\mathrm P}\), and define

$$
Y_E=P\mathscr F_B(a_E+b_Er_1^{\mathrm P}),
\qquad
Z_E=P\mathscr F_B b_Ee.
\tag{27}
$$

The complete energy-derivative residual is exactly

$$
\boxed{
(I-\mathcal T_0)\partial_EV
=\frac{\Pi_B}{P}
\left[Z_E-\Pi_NZ_E+(I-\Pi_N)Y_E\right].
}
\tag{28}
$$

At a determinant pole away from the actual spectral support, the poles in \(Y_E+Z_E=P\,\partial_EV/\Pi_B\) cancel. This cancellation must be retained before any source estimate. The polynomial part of \(Y_E\) is reproduced by the available degree; its finite principal parts and the target projection \(\Pi_NZ_E\) are still present in (28).

Put \(q_{\pm,a}=(\zeta_\pm/a-c)/d\), and let
\[
\mathcal K_N(q,\xi)
=\frac1{\xi-q}-\Pi_N\!\left(\frac1{\,\cdot-q}\right)(\xi).
\]
The two origin principal parts of \((I-\Pi_N)Y_E\) contribute the explicitly positive functions

$$
\boxed{
\mathcal O_{\pm,a}(E)
=-\frac{\Pi_B(E)}{P(E)}
\frac{P(\zeta_\pm)\mathcal R_{\pm,a}e(q_{\pm,a})}{ad}
\mathcal K_N(q_{\pm,a},\xi(E)).
}
\tag{29}
$$

For every retained source point, \(P(\zeta_\pm)/P(E)>0\), the Padé square gives \(e(q_{\pm,a})<0\), and
\(\mathcal K_N(q_{\pm,a},\xi(E))>0\).
For the last sign, write \(q=-v\), \(\xi=-u\), with \(v>u>1\), in the exact Legendre formula. Its numerator is proportional to
\[
P_{N+1}(u)Q_N^{\mathrm{Leg}}(v)
-P_N(u)Q_{N+1}^{\mathrm{Leg}}(v)>0,
\]
and its denominator is \(v-u>0\).

There is also an exact limiting rate for either isolated term, integrated against a fixed nonzero MWK row and normalized by \(e^{4\pi\beta a}\). This statement uses only the unshifted Padé potential, because the operator in (21) is evaluated at \(\delta=0\). Let

$$
\begin{gathered}
p_L=-c/d=-10.2,\qquad
A_L=\sqrt{\beta/d},\qquad
A_\kappa=\sqrt{2p_0},\qquad b(u)=\sqrt{p_0-u},\\
\lambda=.227,\qquad \rho=.0001,\qquad \nu=\lambda+2\rho,\\
R_0=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}].
\end{gathered}
\tag{30}
$$

Then that isolated rate is

$$
R_{\mathrm{origin}}
=R_0+
2\lambda\int
\log\frac{A_L-b(u)}{A_\kappa+b(u)}\,d\tau(u)
+\nu\left[\operatorname{arcosh}p_0-\operatorname{arcosh}(-p_L)\right]
+\rho\log\frac{\beta}{\beta-\kappa}.
\tag{31}
$$

Here \(\tau\) is the established unshifted coupled target measure. To derive (31), use the actual positive spectral square at \(q_{\pm,a}\to p_L\). Its spectral integral differs from the one at a fixed reference point by bounded positive factors. Combining the limiting \(W\) potential and the two \(Q\) potentials leaves
\[
2\lambda\int\log[(A_L-b)/(A_\kappa+b)]\,d\tau .
\]
The Legendre residual contributes
\(\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}(-p_L)]\).
The turning-factor ratio contributes the last term in (31). The remaining residue (26) has zero exponential rate. The positive fixed-spin source integral concentrates at \(E=\kappa a\); its complete MWK remainder has a smaller rate.

Since the integrand in (31) decreases with \(b\), replacing \(b\) by \(\sqrt{p_0+1}\) gives

$$
R_{\mathrm{origin}}
\ge R_0+
2\lambda\log
\frac{\sqrt{\beta/d}-\sqrt{p_0+1}}
{\sqrt{2p_0}+\sqrt{p_0+1}}
+\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}(c/d)]
+\rho\log\frac{\beta}{\beta-\kappa}
=7.559623\ldots>4\pi\sqrt\beta.
\tag{32}
$$

Equation (32) is an isolated diagnostic contribution, not a lower bound for (28) or for the actual shifted source. Other determinant poles and \(\Pi_NZ_E\) have not been dominated, and the physical full-spin problem samples \(\delta_J=O(1)\), rather than just the derivative at zero.

For the complete specified candidate the raw genuine-window source remains

$$
\mathcal B_a(\gamma)
=\sum_J\int
\left[
\widetilde v_{\gamma a}(E)
-\mathcal T_J\widetilde v_{\gamma a}(E)
\right]\,d\sigma_{a,J}(E).
\tag{33}
$$

Its scalar term uses the prescribed square augmentation and cut multiplicity, and every nonzero row uses (2). Equations (5), (11)–(14), (18), and (28) retain the terms required to analyze this full signed expression. They do not transfer the earlier unshifted high-jet obstruction to the present candidate.
