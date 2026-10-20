# Angular response of the rational transport

The current all-spin compensator controls a class of nonradial
Bessel tests as well as the original energy-only window.
The reason is rowwise: a polynomial dependence on the spin does
not change the energy projection in that row.
After a finite change of Bessel order, the interior test still
belongs to the same two-dimensional differential system.

In particular, the genuine angular null window constructed in
[angular-null-window.md](angular-null-window.md) has the exact
actual-energy estimate

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\frac{|\langle G^{\mathrm{ang}}_a,h^{\mathrm B}_a\rangle|}
     {\sqrt{Q_{\beta a}(G^{\mathrm{ang}}_a)}}
\le
7.53921761558\ldots
<4\pi\sqrt\beta .
}
\tag{1}
$$

Here \(h^{\mathrm B}=R_\Omega\nu^{\mathrm B}\) is the complete
source produced by the existing
[growing-block transport](window-block-transport.md).
No change to that compensator is needed.
Its nonzero-spin contributions are essential in this statement:
the angular test vanishes on the scalar row, but the compensator
is present on every source spin row.

The general algebraic criterion below also applies to other
genuine null tests whose interior expression satisfies the stated
degree and size bounds. It does not establish a bound on the
full inverse or on an arbitrary growing Gram matrix.

The [entry](../ENTRY.md) was read in full.
The accepted inputs are the
[positive Stieltjes representation](resolvent-orthogonality.md),
the [Padé error rate](pade-error-rate.md), and the exact transport
and fixed low-source estimate in
[window-block-transport.md](window-block-transport.md).
The companion angular note supplies the genuine null identity,
tail estimate, and actual energy normalization for the test in (1).

## Fixed transport

Keep

$$
\begin{gathered}
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad z=\frac7{25},\\
c=\frac{51}{200},\qquad d=\frac1{40},\qquad
B=\beta a,\qquad \Lambda=4\pi B,\\
t=\frac EB-1,\qquad
\xi=\frac{E/a-c}{d},\qquad w=\Lambda^2t .
\end{gathered}
\tag{2}
$$

The full signed source and retained transport source are

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
       -\delta_{(\kappa a,0)},\qquad
\epsilon_0=10^{-3},\qquad
\sigma_>=\mathbf1_{E>\epsilon_0a}\sigma .
\tag{3}
$$

Let \(L_a\) be the exceptional-zero polynomial of degree
\(k_a\le68\), and let \(Q_{m,a},A_{m,a}\) be the actual weighted
Padé pair for the complete positive measure \(\mu_a\).
Use the unchanged parameters

$$
\begin{gathered}
m=\lfloor .227a\rfloor,\qquad
K=\lfloor10^{-4}a\rfloor,\qquad
n=m+k_a+2K+68,\\
D_a=L_a\,\mathcal P_\Lambda(t)\,t^KQ_{m,a},
\qquad
m\ge4K+k_a+135
\quad\text{eventually}.
\end{gathered}
\tag{4}
$$

The denominator polynomial \(\mathcal P_\Lambda\) has degree at
most \(68\) and is bounded away from zero on each fixed compact
subset of \(-1<t<0\).
Every used source and target point lies in such a subset.

For the original genuine window, put
\(q_{\beta,J}=-(R\mathbf1_\Omega V_{\beta a})_J\).
The unchanged compensator is

$$
w^{\mathrm B}_J(E)
=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_a(\xi(E/a))}{q_{\beta,J}(E)}
\int_{y>\epsilon_0a}
K_n(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{D_a(\xi(y/a))}\,d\sigma_J(y)
\tag{5}
$$

on \(sa<E<za\), and zero elsewhere.
It is defined separately for every physical source row.
It satisfies the full target box with exponential margin
greater than \(0.00037\).
In particular,

$$
\sum_J\int(1+E)^M|w^{\mathrm B}_J(E)|\,d\omega_J(E)
\le\operatorname{poly}_M(a)e^{(4\pi\sqrt z-.00037)a}
\qquad(M\text{ fixed}).
\tag{6}
$$

Set \(\nu^{\mathrm B}=-\sigma+w^{\mathrm B}d\omega\).

## Two Bessel coefficient rows

Use the exact basis and normalization

$$
Z=
\begin{pmatrix}j_{33}(w)\\ \Lambda j_{34}(w)\end{pmatrix},
\qquad
j_r(w)=\frac{J_r(\sqrt w)}{(\sqrt w)^r},\qquad
C=\frac{\Lambda^{33}}{I_{33}(\Lambda)-I_{34}(\Lambda)}.
\tag{7}
$$

The entire interior formula of the original window is

$$
\widetilde v_B(E)=C U_0Z,\qquad
U_0=(-N,A),
\tag{8}
$$

where

$$
\begin{aligned}
\alpha&=\frac{I_{33}(\Lambda)-I_{34}(\Lambda)}
              {I_{32}(\Lambda)-I_{33}(\Lambda)},\\
A&=1-\alpha t^{33},\qquad
N=\alpha-t^{33}-66\alpha\Lambda^{-1}t^{32}.
\end{aligned}
\tag{9}
$$

Let \(U_1\) be the row defined by
\(\partial_\Lambda\widetilde v_B=C U_1Z\), with \(E\) fixed.
The accepted determinant identity and degree bound are

$$
\det(U_0,U_1)=-\frac{\mathcal P_\Lambda(t)}{2t},
\qquad
T_1:=tU_1\text{ is polynomial of degree at most }35.
\tag{10}
$$

Write

$$
r_1(E)=\frac{\partial_\Lambda\widetilde v_B(E)}
                  {\widetilde v_B(E)}.
\tag{11}
$$

The complete logarithmic derivative is

$$
4\pi a\,r_1
=C_a+\frac{J_a}{L_a}+(q_a-\xi)F_a,
\qquad \deg J_a\le k_a-1.
\tag{12}
$$

Here \(F_a(\xi)=\int(p-\xi)^{-1}d\mu_a(p)\) retains the entire
actual positive spectrum. Its Padé error is denoted by

$$
\mathscr E_a(\xi)=F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}.
\tag{13}
$$

## Rowwise module criterion

Suppose the interior values of a test have the form

$$
\mathcal V_{a,J}(E)=C U_J(t,\Lambda)Z,
\qquad
U_J=t^{-r}T_J(t,\Lambda),
\qquad
\deg_tT_J\le d_* .
\tag{14}
$$

The coefficients may depend on the row \(J\).
The same integers \(r,d_*\) must work in all used rows.
Assume

$$
\boxed{
0\le r\le K,\qquad d_*-r\le K+33.
}
\tag{15}
$$

On the physical source and target, decompose

$$
U_J=a_JU_0+b_JU_1.
\tag{16}
$$

Cramer's rule gives the exact formulas

$$
\begin{aligned}
a_J&=
-\frac{2t^{-r}}{\mathcal P_\Lambda(t)}
       \det(T_J,T_1),\\
b_J&=
-\frac{2t^{1-r}}{\mathcal P_\Lambda(t)}
       \det(U_0,T_J).
\end{aligned}
\tag{17}
$$

Consequently,

$$
R_J(E):=\frac{\mathcal V_{a,J}(E)}{\widetilde v_B(E)}
=a_J+b_Jr_1.
\tag{18}
$$

This statement concerns two coefficient rows, not a claim that
an arbitrary polynomial multiple of a null window is itself null.
The genuine null condition will be imposed separately.

Define

$$
S_J=
\frac{\mathcal P_\Lambda t^K b_J}{4\pi a}
=-\frac{t^{K+1-r}}{2\pi a}\det(U_0,T_J).
\tag{19}
$$

It is a polynomial, with

$$
\deg S_J\le K-r+d_*+34.
\tag{20}
$$

Combining (12) and (18) shows that \(D_aR_J\) is a polynomial
plus

$$
L_a(\xi)(q_a-\xi)\,S_J(\xi)\,
Q_{m,a}(\xi)F_a(\xi).
\tag{21}
$$

After replacing \(Q_{m,a}F_a\) by \(A_{m,a}\), the entire
expression is a polynomial of degree at most

$$
m+k_a+K-r+d_*+35\le n.
\tag{22}
$$

Indeed, the \(a_J\) term has that degree bound directly from
(17), and the Stieltjes term has the same bound after the
replacement. Moreover, (4), (15), and (20) give

$$
n+\deg S_J
\le m+k_a+4K+135
\le2m.
\tag{23}
$$

The weighted Padé orthogonality is against every polynomial of
degree at most \(2m\), with weight \(L_a(q_a-\xi)\).
Thus ordinary Legendre projection removes exactly the error
in (21), and

$$
\boxed{
R_J-
\frac{\Pi_n(D_aR_J)}{D_a}
=
\frac{b_J}{4\pi a}(q_a-\xi)\mathscr E_a(\xi).
}
\tag{24}
$$

This identity is exact at finite \(a\), once (4) and (15) hold.
It holds independently in every spin row.
No spin average or cancellation between rows has been used.

The criterion permits growing degrees as an algebraic matter.
For the exponential estimate below one also needs a size bound:
on the retained physical source and target, require

$$
\sup_J(|a_J|+|b_J|+|R_J|)
\le\operatorname{poly}(a).
\tag{25}
$$

For fixed \(r,d_*\), coefficients of polynomial size in \(a,J\)
give (25), because \(|J|\le\kappa a\), the physical \(t\)-sets
are compact away from zero, and \(\mathcal P_\Lambda\) is
uniformly nonzero there.
For growing \(r,d_*\), (25) is an additional requirement.
It cannot be inferred from degree counting alone.

## Complete source estimate

Now assume \(\mathcal V_a\) is a genuine all-spin null test,
and put

$$
G_a=\mathbf1_\Omega\mathcal V_a,\qquad
q_{\mathcal V}=-RG_a,\qquad
\delta_{\mathcal V}=q_{\mathcal V}-\mathcal V_a.
\tag{26}
$$

Assume its discarded-tail proof gives

$$
\begin{aligned}
Q_{\beta a}(G_a)&\le\operatorname{poly}(a)e^{-2\Lambda},\\
|\delta_{\mathcal V,J}(E)|
&\le\operatorname{poly}(a)\sqrt E\,e^{-\Lambda}
\end{aligned}
\tag{27}
$$

on the physical source and target.
The original window has the corresponding estimate
\(\delta_{\beta,J}=q_{\beta,J}-v_B\).
Equations (18), (25), and (27) imply

$$
q_{\mathcal V,J}-q_{\beta,J}R_J
=\delta_{\mathcal V,J}-\delta_{\beta,J}R_J
=O\!\left(\operatorname{poly}(a)\sqrt E\,e^{-\Lambda}\right).
\tag{28}
$$

All ratios here are used only above the fixed scaled cutoff
\(\epsilon_0a\), where \(v_B=\widetilde v_B\) is positive.
No ratio is extended through the scalar origin.

For a target function \(R_J\), substitution of (5) gives

$$
\int_Tq_{\beta,J}R_Jw^{\mathrm B}_J\,d\omega_J
=
\int q_{\beta,J}
\frac{\Pi_n(D_aR_J)}{D_a}\,d\sigma_{>,J}.
\tag{29}
$$

Therefore, by kernel symmetry and (24),

$$
\begin{aligned}
\langle G_a,h^{\mathrm B}\rangle
={}&
\sum_J\int
q_{\beta,J}\,
\frac{b_J}{4\pi a}(q_a-\xi)\mathscr E_a(\xi)
\,d\sigma_{>,J}\\
&+\langle G_a,R_\Omega(-\sigma_{\le})\rangle
+\mathcal R_a ,
\end{aligned}
\tag{30}
$$

where \(\sigma_\le=\sigma-\sigma_>\), and (28), the complete
MWK total variation bound, and (6) give

$$
e^\Lambda|\mathcal R_a|
\le\operatorname{poly}(a)e^{4\pi\sqrt z\,a},
\qquad 4\pi\sqrt z<6.65.
\tag{31}
$$

The sign of the low-block term in (30) follows from
\(\nu^{\mathrm B}=-\sigma+w^{\mathrm B}d\omega\).
It is retained as an actual source term.
Its established complete augmented norm has rate less than
\(5\), with the anchor fixed before the limit.
By (27) and energy Cauchy–Schwarz,

$$
e^\Lambda
|\langle G_a,R_\Omega(-\sigma_\le)\rangle|
\le\exp[(5+o(1))a].
\tag{32}
$$

The scalar Padé error is negative on the source, but its sign
is not needed for the present upper bound.
The accepted whole-source error estimate uses

$$
\begin{gathered}
\varepsilon_a
=(q_a+p_0)|\mathscr E_a(-p_0)|,\qquad
p_0=\frac{21}{5},\\
\varepsilon_a
\le\operatorname{poly}(a)e^{-2m g_*},\qquad
g_*=1.724443763551885\ldots,\\
|\mathscr E_a(\xi(x))|
\le C\varepsilon_a
\left(\frac{s-x}{s-\kappa}\right)^{2m+1}
\qquad(\epsilon_0\le x\le\kappa).
\end{gathered}
\tag{33}
$$

The exponent
\(\Phi_\beta(x)+2(m/a)\log((s-x)/(s-\kappa))\)
is strictly increasing up to \(\kappa\).
Multiplication by the uniformly polynomial \(b_J\) does not
alter that endpoint rate.
The full MWK remainder and unit atom satisfy the same absolute
upper bound; all physical rows and their integrable edges are
included.
Replacing \(q_\beta\) by \(v_B\) in the first line of (30)
adds only a term of normalized rate at most
\(4\pi\sqrt\kappa<4.867\), because the error in (33) is
polynomially bounded on the retained source.
Consequently,

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\left|e^\Lambda\langle G_a,h^{\mathrm B}\rangle\right|
\le R_{\mathrm P},
\qquad
R_{\mathrm P}
=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
-2(.227)g_*
=7.53921761558\ldots .
}
\tag{34}
$$

This is a bound for the complete actual source, not merely its
positive scalar density.

To obtain a unit-energy conclusion from (34), a matching energy
lower bound is still required.
One sufficient condition is

$$
\|G_a\|\ge e^{-o(a)}.
\tag{35}
$$

The accepted shaped inverse estimate
\(\|P_\Omega^{-1}\|\le e^{8\pi\beta a+o(a)}\), together with
(27) and (35), then gives

$$
Q_{\beta a}(G_a)=e^{-8\pi\beta a+o(a)}.
\tag{36}
$$

Equations (34) and (36) prove the actual normalized version of
the bound. If a coefficient-dependent family is considered,
condition (35) must hold uniformly in its normalized
coefficients; it is not implied by the estimates for its
individual members.

## The explicit scalar-blind angular test

Let

$$
h=\frac{f_{32,B}}{d_{32}},\qquad
T=\frac{Hf_{32,B}}{d_{32}},\qquad
d_{32}=I_{32}(\Lambda)-I_{33}(\Lambda).
\tag{37}
$$

The companion angular construction uses the rotated coordinates
with \(J=uv\) and \(2E=u^2+v^2\), and forms
\(\mathcal V^{\mathrm{ang}}=G-\mathcal FG\) from
\(G=u^2v^2\partial_u^4\partial_v^4h\).
Its exact energy-spin expression is

$$
\begin{aligned}
G={}&
J^6h^{(8)}
+12EJ^4h^{(7)}
+(12E^2J^2+30J^4)h^{(6)}
+36EJ^2h^{(5)}
+9J^2h^{(4)},\\
\mathcal FG={}&(2\pi)^4\bigl[
J^6T^{(4)}
+18EJ^4T^{(3)}
+(48E^2J^2+57J^4)T^{(2)}
+216EJ^2T^{(1)}
+144J^2T
\bigr].
\end{aligned}
\tag{38}
$$

Every derivative in this formula is with respect to \(E\).
The formula exhibits the scalar-row vanishing.
It does not imply vanishing of any nonzero-spin transport row.

There is a short exact reduction to (14).
The Bessel recurrence
\(j_{32}=66j_{33}-w j_{34}\) gives

$$
\boxed{
h=C U_hZ,\qquad T=C U_TZ,\qquad
U_h=\left(\frac{66\alpha}{\Lambda}t^{32},-\alpha t^{33}\right),
\qquad U_T=(\alpha,0).
}
\tag{39}
$$

At fixed \(\Lambda\), the energy derivative of a coefficient
row is obtained from

$$
\partial_E(CUZ)
=C\left[\frac{4\pi}{\Lambda}\partial_tU
+U\mathsf M_E\right]Z,\qquad
\mathsf M_E=
\begin{pmatrix}
0&-2\pi\\
2\pi/t&-136\pi/(\Lambda t)
\end{pmatrix}.
\tag{40}
$$

If \(t^rU\) is polynomial of degree at most \(d_*\),
then \(t^{r+1}\) times the new coefficient row is polynomial
of degree at most \(d_*+1\).
This follows directly from the single \(t^{-1}\) in (40).
Multiplication by \(E\) adds at most one polynomial degree,
since \(E=B(t+1)\).

Applying this recurrence to (38) shows that its complete
coefficient row satisfies

$$
\boxed{
\mathcal V^{\mathrm{ang}}_{a,J}=C U^{\mathrm{ang}}_JZ,
\qquad
t^8U^{\mathrm{ang}}_J\text{ is polynomial in }t,
\qquad
\deg_t(t^8U^{\mathrm{ang}}_J)\le43.
}
\tag{41}
$$

For example, the seed terms start with degree \(33\).
After a common denominator \(t^8\) is introduced, the largest
degree comes from \(E^2h^{(6)}\), giving \(33+8+2=43\).
The transformed terms start with degree zero and have a smaller
bound. Powers of \(J\) only change the row coefficients.
All coefficients have polynomial size in \(a\) and \(J\).

Thus \(r=8,d_*=43\) satisfy (15) once \(K\ge8\).
Equations (24) and (34) apply to the same compensator without
an additional denominator factor or projection degree.
The companion angular note establishes (27) and (35), hence
the exact normalization (36).
This proves (1).

More generally, any fixed finite collection of energy
derivatives, contiguous Bessel orders, and polynomial
energy-spin factors reduces in the same manner to a finite
\(r,d_*\), provided it has a genuine null realization and the
required tail decay. The projection part then falls under
(24). Nullness, tail integrability, and the energy lower bound
remain separate physical hypotheses; formal multiplication
alone does not provide them.

## Remaining inverse and anchor

This result goes beyond energy-only tests: the angular window
in (38) is nonzero in nonzero-spin rows and vanishes on the
scalar row. The present compensator suppresses its complete
actual response through rowwise rational projection.

It still does not control

$$
\mathcal J_{\beta a}(w^{\mathrm B})
=
\|P_\Omega^{-1/2}h^{\mathrm B}\|^2
+Q(\theta)|6-z_{\nu^{\mathrm B}}|^2 .
\tag{42}
$$

For a growing list of null tests, the exact quotient is the
source vector contracted with the pseudoinverse of its actual
energy Gram matrix. Polynomial coefficient bounds and
individual energy estimates do not bound that quantity.
Nor does the module criterion show that all actual inverse
responses belong to this two-function representation with the
needed uniform size bounds.

The fixed constant six-anchor contribution and the complete
low block retain their earlier bounds.
The source-dependent threshold coordinate in (42) remains
uncontrolled.
No ordinary row-mass restoration, scalar square-root-moment
restoration, complete inverse upper bound, or improved gap is
claimed here.
