# Paired radial evolution and turning injection

The genuine radial window ratio has an exact two-component evolution whose projected error is driven by one scalar boundary coefficient. Its initial error is entirely the actual Padé error. This retains the physical Bessel branch and the cancellation between the two scale-transfer coefficients.

The first turning contribution outside the reproduced Taylor module can also be identified exactly. It occurs at order \(K+2\), is a nonzero multiple of the divided difference at \(p_0\), and therefore has the positive-square representation already obtained in [radial-transfer-cut.md](radial-transfer-cut.md). Its scale coefficient has the exact exponential factor \(((\beta-\gamma)/\beta)^K\), up to polynomial factors.

These are exact mechanisms for the unchanged source and compensator. No new source exponent or macroscopic scale interval is proved. The improved Padé rate in [pade-szego-rate.md](pade-szego-rate.md) controls the initial error, but an estimate for the scalar boundary coefficient, or equivalently for the complete paired propagation, is still needed.

The [entry](../ENTRY.md) was read in full. This note uses the accepted identities in [window-block-transport.md](window-block-transport.md), [radial-transfer-cut.md](radial-transfer-cut.md), and [fixed-radial-window.md](fixed-radial-window.md). It does not change the original unit-atom source or use the scalar-multiplicity variant.

## Fixed transport and moving window

Keep

$$
\begin{gathered}
\beta=\frac9{25},\quad \kappa=\frac3{20},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},\\
x=c+d\xi,\qquad
m=\lfloor .227a\rfloor,\qquad K=\lfloor10^{-4}a\rfloor,\\
k_a=\deg L_a,\qquad
n=m+k_a+2K+68,\\
t_\beta(\xi)=\frac{x}{\beta}-1,\qquad
T_a=\mathcal P_\Lambda(t_\beta)t_\beta^K,\qquad
D_0=L_aQ_{m,a},\qquad D_a=T_aD_0.
\end{gathered}
\tag{1}
$$

Here \(\Lambda=4\pi\beta a\). Every factor in \(D_a\) is fixed while the window scale moves.

For \(z<h\le\beta\), put

$$
\lambda=4\pi ha,\qquad
t_h(\xi)=\frac{x}{h}-1,\qquad
p_h=\frac{h-c}{d},\qquad
y_h=4\pi a\sqrt{h(h-x)}.
\tag{2}
$$

The balanced physical column and its coefficient row are

$$
\begin{gathered}
Z_h^I=
\begin{pmatrix}
I_{33}(y_h)/y_h^{33}\\
\lambda I_{34}(y_h)/y_h^{34}
\end{pmatrix},\qquad
C_h=\frac{\lambda^{33}}{d_{33}(\lambda)},\\
\alpha_h=\frac{d_{33}(\lambda)}{d_{32}(\lambda)},\qquad
A_h=1-\alpha_h t_h^{33},\\
N_h=\alpha_h-t_h^{33}-66\alpha_h\lambda^{-1}t_h^{32},
\qquad U_{0,h}=(-N_h,A_h).
\end{gathered}
\tag{3}
$$

The entries of \(Z_h^I\) are interpreted by their entire power series at \(y_h=0\). The entire interior window is
\(\widetilde v_{ha}=C_hU_{0,h}Z_h^I\).

Define the genuine paired vector

$$
\mathbf F_h(\xi)
=\frac{D_a(\xi)C_hZ_h^I(\xi)}
{v_{\beta a}(a(c+d\xi))}.
\tag{4}
$$

Then the true ratio is

$$
\mathcal R_{h,a}(\xi)
=\frac{\widetilde v_{ha}(a(c+d\xi))}
{v_{\beta a}(a(c+d\xi))}
=\frac{U_{0,h}(\xi)\mathbf F_h(\xi)}{D_a(\xi)}.
\tag{5}
$$

The denominator is fixed and nonzero on the physical source and target. No separate approximation of the two scale-transfer coefficients has been made.

## Regularized exact evolution

The base two-component Bessel equation is

$$
\partial_\lambda Z_h^I
=
\begin{pmatrix}
0&-(t_h-1)/2\\
(t_h-1)/(2t_h)&(34/t_h-33)/\lambda
\end{pmatrix}Z_h^I,
\tag{6}
$$

where the derivative holds \(a\) and physical \(E=ax\) fixed. At the moving turning point, the entire power series give

$$
F_{h,1}(p_h)=\frac{68}{\lambda}F_{h,2}(p_h).
\tag{7}
$$

Indeed \(I_{33}(y)/y^{33}\to(2^{33}33!)^{-1}\) and
\(\lambda I_{34}(y)/y^{34}\to\lambda(2^{34}34!)^{-1}\). The common scalar factor in (4) preserves this relation.

For a function analytic at \(p\), let

$$
\Delta_pf(\xi)=\frac{f(\xi)-f(p)}{\xi-p},
\qquad c_\lambda=\frac{C_h'}{C_h}.
\tag{8}
$$

Define a linear operator on two-component analytic functions by

$$
\boxed{
\begin{aligned}
(\mathsf A_h\mathbf f)_1
&=c_\lambda f_1+
\left(1-\frac{c+d\xi}{2h}\right)f_2,\\
(\mathsf A_h\mathbf f)_2
&=\frac12 f_1+
\left(c_\lambda-\frac{33}{\lambda}\right)f_2
-\frac{h}{2d}\Delta_{p_h}f_1
+\frac{34h}{\lambda d}\Delta_{p_h}f_2 .
\end{aligned}
}
\tag{9}
$$

The physical vector satisfies the exact equation

$$
\partial_\lambda\mathbf F_h=\mathsf A_h\mathbf F_h.
\tag{10}
$$

To check (10), the apparently singular part of the second row of (6) is
\[
\frac{h}{d(\xi-p_h)}
\left(-\frac12F_{h,1}+\frac{34}{\lambda}F_{h,2}\right).
\]
Its numerator vanishes at \(p_h\) by (7), giving exactly the divided differences in (9). The fixed denominator \(v_{\beta a}\) and the fixed polynomial \(D_a\) do not acquire parameter derivatives.

Equation (10) is an identity for the physical branch. The operator in (9) is also well-defined on arbitrary analytic vectors, which permits a projection calculation without introducing an uncanceled pole.

## One scalar boundary coefficient

Let \(\phi_\ell\) be the orthonormal Legendre polynomial for Lebesgue measure on \([-1,1]\). Set

$$
j=n-34,\qquad
\mathsf P=
\begin{pmatrix}
\Pi_{j+1}&0\\0&\Pi_j
\end{pmatrix},\qquad
\mathbf U_h=\mathsf P\mathbf F_h,\qquad
\mathbf E_h=(I-\mathsf P)\mathbf F_h.
\tag{11}
$$

The polynomial degrees in \(\mathbf U_h\) are at most \(j+1\) and \(j\). Since a divided difference lowers polynomial degree by one, the first row of \(\mathsf A_h\mathbf U_h\) still has degree at most \(j+1\). The only term in its second row which can have degree \(j+1\) is \(\frac12U_{h,1}\). Therefore

$$
(I-\mathsf P)\mathsf A_h\mathbf U_h
=\frac12\mathfrak b_h\,\phi_{j+1}\mathbf e_2,
\qquad
\mathfrak b_h=
\langle F_{h,1},\phi_{j+1}\rangle_{L^2(-1,1)}.
\tag{12}
$$

Here the bracket is the coefficient functional of the real Legendre basis; the same formula holds for complex-valued functions.

The projected error thus obeys the exact equation

$$
\boxed{
\partial_\lambda\mathbf E_h
=(I-\mathsf P)\mathsf A_h\mathbf E_h
+\frac12\mathfrak b_h\,\phi_{j+1}\mathbf e_2.
}
\tag{13}
$$

The projected polynomial state satisfies the companion equation

$$
\partial_\lambda\mathbf U_h
=\mathsf P\mathsf A_h\mathbf U_h
+\mathsf P\mathsf A_h\mathbf E_h.
\tag{14}
$$

Equations (13)–(14) retain the entire physical pair. The only forcing in (13) from the polynomial block is the explicitly identified scalar coefficient \(\mathfrak b_h\).

## Actual Padé initial error

At \(h=\beta\), let \(U_1\) be the fixed-energy parameter derivative row. The accepted determinant identity is

$$
\det(U_0,U_1)=-\frac{\mathcal P_\Lambda(t_\beta)}{2t_\beta}.
\tag{15}
$$

Write

$$
\begin{aligned}
r_1&=\frac{\partial_\Lambda v_{\beta a}}{v_{\beta a}},\\
r_1^{\mathrm P}
&=\frac1{4\pi a}
\left[
C_a+\frac{J_a}{L_a}
+(q_a-\xi)\frac{A_{m,a}}{Q_{m,a}}
\right],\\
e_a&=r_1-r_1^{\mathrm P}
=\frac{\mathcal E_a}{4\pi a}.
\end{aligned}
\tag{16}
$$

The function \(e_a\) is the actual Padé error. Its complete source rate is the improved one in the Szegő comparison note.

Inverting the two rows \(U_0,U_1\) expresses \(\mathbf F_\beta\) in terms of \(1,r_1\). Let \(\mathbf F_\beta^{\mathrm P}\) be the same expression with \(r_1^{\mathrm P}\) substituted for \(r_1\). The difference is exactly

$$
\mathbf F_\beta-\mathbf F_\beta^{\mathrm P}
=2L_aQ_{m,a}t_\beta^{K+1}
\begin{pmatrix}A_\beta\\N_\beta\end{pmatrix}e_a.
\tag{17}
$$

The vector \(\mathbf F_\beta^{\mathrm P}\) is polynomial, and both entries have degree at most

$$
M=m+k_a+K+35\le j
\qquad(K\ge1).
\tag{18}
$$

For example, multiplication by the inverse determinant changes the prefactor to \(-2L_aQ_{m,a}t_\beta^{K+1}\). The entries of \(U_1\) have at most a simple pole at \(t_\beta=0\), and growth degrees \(33,34\); the rational Padé denominator is canceled by \(L_aQ_{m,a}\). This gives (18).

Moreover \(D_0e_a\) is orthogonal to every degree-\(2m\) polynomial. The additional polynomial multipliers in (17) have degree at most \(K+34\), and

$$
(j+1)+(K+34)=m+k_a+3K+69\le2m
\tag{19}
$$

for the unchanged degree choices. Hence the vector in (17) is annihilated by \(\mathsf P\). Equations (11), (17), and (18) prove

$$
\boxed{
\mathbf E_\beta
=2L_aQ_{m,a}t_\beta^{K+1}
\begin{pmatrix}A_\beta\\N_\beta\end{pmatrix}e_a,
\qquad
\mathbf U_\beta=\mathbf F_\beta^{\mathrm P},
\qquad
\mathfrak b_\beta=0.
}
\tag{20}
$$

Thus the initial error of the paired evolution is entirely the genuine Padé error, rather than a difference of separately bounded scale coefficients.

## Exact scalar and source output

The row \(U_{0,h}=(-N_h,A_h)\) has polynomial entries of degree \(33\). Since the two components of \(\mathbf U_h\) have degrees \(j+1,j\), the scalar polynomial \(U_{0,h}\mathbf U_h\) has degree at most \(j+34=n\). Consequently

$$
\boxed{
\mathscr L_{D_a}\mathcal R_{h,a}
=
\frac1{D_a}(I-\Pi_n)
\left[(-N_h,A_h)\mathbf E_h\right].
}
\tag{21}
$$

This is the actual ratio residual used by the source, with no separate \(a_h,b_h\) approximation.

Retain

$$
\sigma_>=\mathbf1_{E>\epsilon_0a}
\left(
\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)}
\right),
\qquad \epsilon_0=10^{-3}.
\tag{22}
$$

The complete raw source functional is exactly

$$
\boxed{
\mathcal B_{h,a}
=\sum_J\int
\frac{v_{\beta a}(E)}{D_a(\xi(E/a))}
(I-\Pi_n)
\left[(-N_h,A_h)\mathbf E_h\right](\xi(E/a))
\,d\sigma_{>,J}(E).
}
\tag{23}
$$

All leading rows, the full MWK remainder, and the prescribed unit atom remain in (23). The accepted actual-to-raw interface then gives, on every fixed compact scale interval in \((z,\beta)\),

$$
\frac{|\langle G_h,h_a^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(G_h)}}
\le
\operatorname{poly}(a)e^{4\pi ha}|\mathcal B_{h,a}|
+e^{(6.869+o(1))a}+e^{(5+o(1))a}.
\tag{24}
$$

The paired evolution (13), initial condition (20), and source output (23) therefore describe an actual-energy problem, rather than a coefficient surrogate.

## Why the boundary term remains

The polynomial block in (11) is not invariant under the exact operator. For the polynomial vector \((\phi_{j+1},0)^{\mathsf T}\), its second component acquires \(\frac12\phi_{j+1}\) outside the allowed degree-\(j\) block. Conversely, the affine coefficient \(-d\xi/(2h)\) in the first row raises the degree of the second component.

At the level of leading monomials, the two-step cycle is

$$
\xi^r\mathbf e_1
\ \longmapsto\ \frac12\xi^r\mathbf e_2
\ \longmapsto\ -\frac{d}{4h}\xi^{r+1}\mathbf e_1.
\tag{25}
$$

The coefficient is nonzero. Divided differences lower degree and cannot cancel this leading term. Thus no argument based only on degree invariance can set \(\mathfrak b_h\) to zero. Polynomial initial data with zero initial projection error can generate boundary forcing under this evolution.

This statement does not assert a lower bound for the boundary coefficient of the particular physical initial state. It establishes why (13) cannot be replaced, without further work, by a homogeneous equation driven only by \(\mathbf E_\beta\). Also, evaluation at the exterior point \(p_h>1\) in \(\Delta_{p_h}\) is not bounded by the target \(L^2\) norm alone. A norm estimate for (13) must retain this exterior information.

## First turning contribution beyond the Taylor block

There is a sharper exact description of the first missing scale jet. Use

$$
r_k=\frac{\partial_\Lambda^k\widetilde v_{\beta a}}
{\widetilde v_{\beta a}}
=a_k+b_kr_1.
\tag{26}
$$

The rational coefficients \(a_k,b_k\) have possible poles only at zeros of \(\mathcal P_\Lambda\) and at \(t_\beta=0\). Their actual turning-point pole order is at most \(k-1\), rather than the looser bound \(k\).

To see the leading coefficient, write \(u=\Lambda-4\pi E=-\Lambda t_\beta\). The second modified-Bessel solution has a principal part

$$
V_\Lambda^K(E)=-c(\Lambda)u^{-34}+O(u^{-33})+\text{logarithmic terms},
\qquad c(\Lambda)\ne0,
\tag{27}
$$

while \(V_\Lambda^I\) is regular and nonzero at the turning point. Its parameter Wronskian has leading term
\(34c(\Lambda)V_\Lambda^Iu^{-35}\).
Using the exact cross-product formula for \(b_k\), \(k\) fixed for this local Laurent calculation, gives

$$
\boxed{
b_k(t_\beta)
=
(35)_{k-1}(\Lambda t_\beta)^{1-k}
+O(t_\beta^{2-k}),
\qquad k\ge2.
}
\tag{28}
$$

Here \((35)_{k-1}\) is the rising factorial. The leading term comes from differentiating \(u^{-34}\) \(k\) times. Derivatives of its analytic prefactor have lower pole order. The same cross-product formula shows that \(a_k\) also has pole order at most \(k-1\).

At infinity the balanced recurrence gives the sharper growth bounds

$$
U_{k,1}=O(t^{33+\lfloor k/2\rfloor}),
\qquad
U_{k,2}=O(t^{33+\lceil k/2\rceil}),
\tag{29}
$$

because the upper-right matrix entry raises degree by one, the lower-left entry has degree zero, and parameter differentiation does not raise degree in \(t\). Inverting \(U_0,U_1\), whose determinant has degree \(67\) at infinity, consequently gives

$$
a_k=O(t^{\lfloor k/2\rfloor}),
\qquad
b_k=O(t^{\lceil k/2\rceil-1}).
\tag{30}
$$

The only denominator factor other than turning powers is one copy of \(\mathcal P_\Lambda\).

The unchanged transport reproduces the exact rational module

$$
\mathscr L_{D_a}
\left(\frac{A+Br_1}{T_a}\right)
=\frac{B}{T_a}e_a,
\qquad \deg A,\deg B\le2K+67.
\tag{31}
$$

Equations (28)–(30) imply that \(T_aa_k,T_ab_k\) are polynomials in this module for every \(0\le k\le K+1\), once \(K\ge4\). For example,

$$
\deg(T_aa_k)\le K+68+\lfloor k/2\rfloor,\qquad
\deg(T_ab_k)\le K+67+\lceil k/2\rceil .
\tag{32}
$$

Thus the exact reproduced jet block extends through \(K+1\). This one-order improvement does not change its asymptotic dimension.

Now set \(k_*=K+2\). The functions \(T_aa_{k_*},T_ab_{k_*}\) have at most a simple pole at
\(p_0=(\beta-c)/d\). Their polynomial parts still have degree at most \(2K+67\). Since
\(t_\beta=(d/\beta)(\xi-p_0)\), their decomposition is

$$
\boxed{
\begin{aligned}
T_ab_{k_*}
&=B_{*,a}(\xi)+\frac{\chi_a}{\xi-p_0},\\
T_aa_{k_*}
&=A_{*,a}(\xi)-\frac{r_1(p_0)\chi_a}{\xi-p_0},\\
\chi_a
&=\frac{\beta}{d}\,
\mathcal P_\Lambda(0)
\frac{(35)_{K+1}}{\Lambda^{K+1}}\ne0.
\end{aligned}
}
\tag{33}
$$

The relation between the two residues follows because the actual \(r_{k_*}\) is regular at \(p_0\). The polynomial degrees are admissible by (32), now applied to the polynomial parts at \(k=K+2\).

Let

$$
H_{p_0}(\xi)=\frac{r_1(\xi)-r_1(p_0)}{\xi-p_0}.
\tag{34}
$$

The first turning injection into the projected ratio is exactly

$$
\boxed{
\mathscr L_{D_a}r_{K+2}
=\frac1{T_a}
\left[
B_{*,a}e_a
+\chi_a\,\mathscr L_{D_0}H_{p_0}
\right].
}
\tag{35}
$$

The new term is a genuine divided difference, not an independent coefficient error. The kernel is already explicit:

$$
\begin{aligned}
\mathscr L_{D_0}H_{p_0}(\xi)
={}&
\frac{e_a(\xi)}{\xi-p_0}
-e_a(p_0)\frac{D_0(p_0)}{D_0(\xi)}
\mathcal K_n(p_0,\xi)\\
&-\frac{K_n(\xi,p_0)}{D_0(\xi)}\mathcal I_a(p_0).
\end{aligned}
\tag{36}
$$

Here \(\mathcal K_n\) is the projected simple-pole residual. The actual positive-square formula is

$$
\mathcal I_a(p_0)=
\frac{(-1)^{m+1}}{4\pi a\,W_a(p_0)}
\int_{-1}^1\frac{W_a(u)^2\omega_a(u)}{p_0-u}\,du,
\tag{37}
$$

with the positive target weight \(\omega_a\) from the actual Padé construction. Also \(e_a(p_0)>0\) has its actual positive spectral square formula. These are equations (25), (29), and (30) of the transfer-cut note at \(q=p_0\); all are finite since the first positive spectral pole is strictly to the right of \(p_0\).

For a fixed displacement \(\delta=\beta-\gamma>0\), the scale Taylor variable is \(\Delta=-4\pi a\delta\). The coefficient of the injection (35) in that series obeys the exact simplification

$$
\begin{aligned}
\left|\frac{\Delta^{K+2}}{(K+2)!}\chi_a\right|
&=
\frac{\beta}{d}|\mathcal P_\Lambda(0)|
\frac{(35)_{K+1}}{(K+2)!}
(4\pi a\delta)
\left(\frac{\delta}{\beta}\right)^{K+1},\\
\lim_{a\to\infty}\frac1a
\log\left|\frac{\Delta^{K+2}}{(K+2)!}\chi_a\right|
&=\rho\log\frac{\delta}{\beta},
\qquad \rho=10^{-4}.
\end{aligned}
\tag{38}
$$

The rising-factorial quotient contributes only a polynomial in \(a\). Equation (38) isolates the exact turning-factor penalty. It does not prove dominance of this one Taylor coefficient over the higher coefficients, or over the other terms in the complete source pairing.

## A paired Padé model

There is another exact reformulation which places the Padé error in the cut density before estimating it. Let \(a_h,b_h\) be the full scale-transfer coefficients, and set

$$
\mathcal R_{h,a}^{\mathrm P}
=a_h+b_hr_1^{\mathrm P}
=\mathcal R_{h,a}-b_he_a.
\tag{39}
$$

Write \(\mathcal A_h=T_aa_h\), \(\mathcal B_h=T_ab_h\), and define

$$
Y_h=D_0(\mathcal A_h+\mathcal B_hr_1^{\mathrm P}).
\tag{40}
$$

The Padé denominator is canceled in (40), so \(Y_h\) is holomorphic off the finite cut \([p_h,p_0]\). Since \(D_a\mathcal R_{h,a}\) is regular across that segment,

$$
Y_h=D_a\mathcal R_{h,a}-D_0\mathcal B_he_a
\tag{41}
$$

shows that its complete cut and endpoint singular part is exactly the negative of \(D_0\mathcal B_he_a\).

For a contour \(\mathcal C_a\) around the segment and no base-window zero, there is an entire function \(Y_{h,\mathrm{ent}}\) such that

$$
Y_h(\xi)=Y_{h,\mathrm{ent}}(\xi)
-\frac1{2\pi i}\oint_{\mathcal C_a}
\frac{D_0(q)\mathcal B_h(q)e_a(q)}{\xi-q}\,dq.
\tag{42}
$$

Therefore the true projected response satisfies

$$
\boxed{
\begin{aligned}
D_a\mathscr L_{D_a}\mathcal R_{h,a}
={}&(I-\Pi_n)Y_{h,\mathrm{ent}}
+D_0\mathcal B_he_a-\Pi_n(D_0\mathcal B_he_a)\\
&-\frac1{2\pi i}\oint_{\mathcal C_a}
D_0(q)\mathcal B_h(q)e_a(q)
\mathcal K_n(q,\xi)\,dq.
\end{aligned}
}
\tag{43}
$$

The cut density in (43) contains the genuine Padé error itself. The entire function \(Y_{h,\mathrm{ent}}\) retains the paired wave contribution; its degree-\(n\) projection residual is part of the exact formula and remains to be estimated.

## Remaining estimate

The exact descriptions (13), (20), and (23), or equivalently the paired model (43), retain the complete physical branch and current source. They reduce the next estimate to concrete quantities: the single boundary coefficient \(\mathfrak b_h\), the exterior divided-difference propagation, and the paired entire projection residual.

The strengthened actual Padé rate improves the initial term in (20). It does not by itself bound these later quantities. The endpoint injection (35) explains where the first additional exterior information enters, while (38) gives its exact scale penalty. No lower bound for the complete inverse energy, no new radial cap, and no closure of the middle scale interval is inferred from these identities.
