# Kernel sign for the minimum-energy anchor

For the actual full shaped inverse and its minimum-energy threshold anchor, every exterior kernel row has a positive part and a negative part of positive measure once \(D\ge5/\pi\). The conclusion includes the scalar row, the physical spin edge, and the exterior limit at a band endpoint. It follows from three exact odd-Laguerre identities, with no approximation of the arithmetic kernel.

This is a sign theorem for the anchored kernel. It does not determine the sign of the fixed canonical initializer, whose source selects a particular combination of its columns.

The [entry](../ENTRY.md) was reread in full. The full inverse, reference measure, and physical kernel bounds are those of [shaped inversion](shaped-inverse.md). The exact threshold representer and its independence of the unit-origin window are established in [threshold Schur representer](threshold-schur-representer.md). The construction below uses the minimum-energy anchor \(\theta_D^*=-\eta_U/\mathfrak c_D\), whose legality and endpoint initializer estimates are proved in [minimum-energy anchor](minimum-energy-anchor.md); it does not use the previously specified remote observation anchor.

## Actual exterior operator

Write

$$
I=\Omega_D,\qquad X=I^c,\qquad
P_I=I+R_I,
\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
\tag{1}
$$

All physical points satisfy \(E\ge|J|\), and every point of \(X\) has \(E\ge D\). The scalar reference measure is \(dE/E\). Define the actual Schur kernel and threshold residual by

$$
\begin{aligned}
K_D(x,z)&=R(x,z)-R_{xI}P_I^{-1}R_{Iz},\\
\zeta_D(z)&=c_{J_z}-t\!\left(P_I^{-1}R_{Iz}\,d\omega\right),\\
c_0&=-1,\qquad c_J=2d(|J|)\quad(J\ne0),\\
S_D&=I_X+K_D.
\end{aligned}
\tag{2}
$$

Every inverse and pairing in (2) retains the full \(R\), including all arithmetic denominators, the continued arithmetic contribution, and the scalar rank term.

Let \(U\) be an admitted unit-origin Fourier-odd radial window, let \(W=\mathbf1_XU\), and set

$$
\eta_U=W-P_I^{-1}R_{IX}W,
\qquad
\mathfrak c_D=Q(\eta_U)>0.
\tag{3}
$$

The exact representer identities are

$$
S_DW=-\zeta_D,
\qquad
\langle\zeta_D,W\rangle_X=-\mathfrak c_D,
\qquad
t(\eta_U\,d\omega)=-\mathfrak c_D.
\tag{4}
$$

Thus the minimum-energy unit-threshold anchor and its complete exterior numerator are

$$
\theta_D^*=-\frac{\eta_U}{\mathfrak c_D},
\qquad
A_D^*=(I+R)\theta_D^*\big|_X
=\frac{\zeta_D}{\mathfrak c_D}.
\tag{5}
$$

The anchored kernel is consequently the actual symmetric kernel

$$
K_D^*(x,z)=K_D(x,z)
-\frac{\zeta_D(x)\zeta_D(z)}{\mathfrak c_D},
\qquad
S_D^*=I_X+K_D^*.
\tag{6}
$$

For an exterior input \(\psi\), put \(\Theta\psi=\psi-P_I^{-1}R_{IX}\psi\). The exact identity

$$
\left\langle\psi,S_D^*\psi\right\rangle_X
=Q\!\left(\Theta\psi-
\langle\zeta_D,\psi\rangle_X\theta_D^*\right)\ge0
\tag{7}
$$

holds on the admitted weighted form domain. The sign result below uses more than this quadratic-form positivity: it uses explicit null vectors of this same full operator.

## Three genuine null vectors

For odd \(n\), the radial Laguerre function

$$
U_n(E,J)=e^{-2\pi E}L_n(4\pi E),
\qquad U_n(0,0)=1,
\tag{8}
$$

is a genuine Fourier-odd window on every integer-spin row. Its full unit-origin completion identity is

$$
U_n(z)+\int R(z,y)U_n(y)\,d\omega(y)=-c_{J_z}.
\tag{9}
$$

The integral in (9) is a convergent column pairing. No unit-origin function is placed in the scalar Hilbert space at zero. Its exterior tail \(W_n=\mathbf1_XU_n\), however, is an admitted Hilbert and form vector.

The same band elimination that gives (4) yields \(S_DW_n=-\zeta_D\) for every odd \(n\). Symmetry, with \(W_1\) as a reference window, gives

$$
\begin{aligned}
\langle\zeta_D,W_n\rangle_X
&=-\langle S_DW_1,W_n\rangle_X\\
&=-\langle W_1,S_DW_n\rangle_X
=\langle W_1,\zeta_D\rangle_X
=-\mathfrak c_D.
\end{aligned}
\tag{10}
$$

Here \(\mathfrak c_D\) is the intrinsic capacity in (3), independent of the chosen unit-origin window. Equations (6) and (10) prove the pointwise exterior identities

$$
\boxed{S_D^*W_n=0\qquad(n\text{ odd}).}
\tag{11}
$$

All pairings involving the fixed windows \(n=1,3,5\) converge absolutely, including the sum over all integer spins. For example, for every fixed nonnegative integer \(m\),

$$
\sum_{J\in\mathbb Z}\int_{X_J}
(1+E)^m e^{-2\pi E}\,d\omega_J(E)<\infty.
\tag{12}
$$

For \(J\ne0\), write \(E=|J|+s\) and use \(\sqrt{E^2-J^2}\ge\sqrt{2|J|s}\); the resulting row bound is a polynomial in \(|J|\) times \(e^{-2\pi|J|}\). The scalar integral starts at \(D>0\). The full physical kernel bound, the compact-band inverse, and the threshold-residual representation make \(K_D^*(x,z)\) polynomially bounded in the physical input \(z\), locally uniformly in the exterior output \(x\). Therefore (12) also justifies all kernel-weighted identities below and their limits at physical edges.

## A forced negative part

Set \(t=4\pi E\). For \(D\ge5/\pi\), every exterior point has \(t\ge20\), and

$$
w(E,J)=-W_1(E,J)=(t-1)e^{-t/2}>0
\qquad\text{on }X.
\tag{13}
$$

Equation (11) gives, for every fixed exterior output \(x\),

$$
\boxed{
\int_X K_D^*(x,z)w(z)\,d\omega(z)=-w(x)<0.
}
\tag{14}
$$

It follows immediately that \(\{z\in X:K_D^*(x,z)<0\}\) has positive \(d\omega\)-measure. This statement concerns the ordinary kernel \(K_D^*\); the identity term in \(S_D^*\) has already been evaluated as \(w(x)\).

## A forced positive part

Consider the exact rational functions

$$
\begin{aligned}
r_3(t)=\frac{L_3(t)}{L_1(t)}
&=\frac{t^2}{6}-\frac{4t}{3}+\frac53
+\frac{2}{3(t-1)},\\
r_5(t)=\frac{L_5(t)}{L_1(t)}
&=\frac{t^4}{120}-\frac{t^3}{5}
+\frac{22t^2}{15}-\frac{53t}{15}+\frac{22}{15}
+\frac{7}{15(t-1)}.
\end{aligned}
\tag{15}
$$

For \(t\ge20\),

$$
r_3'(t)=\frac{t-4}{3}-\frac{2}{3(t-1)^2}>0.
\tag{16}
$$

The curvature numerator has the exact symbolic identity

$$
r_5''(t)r_3'(t)-r_5'(t)r_3''(t)
=\frac{P_6(t)}{45(t-1)^3},
\tag{17}
$$

where

$$
P_6(t)=t^6-18t^5+120t^4-390t^3
+675t^2-720t+360.
\tag{18}
$$

Its positivity on the entire required half-line follows from the finite exact certificate

$$
\begin{aligned}
P_6(20+u)={}&u^6+102u^5+4320u^4+97210u^3\\
&+1225275u^2+8198280u+22735960>0
\qquad(u\ge0).
\end{aligned}
\tag{19}
$$

Consequently \(r_5\), viewed as a function of the strictly increasing coordinate \(r_3\), is strictly convex on \([20,\infty)\): its second derivative in that coordinate is the positive expression in (17) divided by \((r_3')^3\).

Fix an exterior output \(x=(E_x,J_x)\), and put \(t_x=4\pi E_x\). The tangent-line inequality gives

$$
\begin{aligned}
F_x(z)=w(z)\Bigg[
r_5(t)-r_5(t_x)
-\frac{r_5'(t_x)}{r_3'(t_x)}
\bigl(r_3(t)-r_3(t_x)\bigr)
\Bigg]\ge0,
\qquad t=4\pi E_z.
\end{aligned}
\tag{20}
$$

Equality holds exactly when \(E_z=E_x\). Moreover, \(F_x\) is a finite real linear combination of \(W_1,W_3,W_5\), because \(wr_n=-W_n\). Thus (11) implies \(S_D^*F_x=0\), while \(F_x(x)=0\). Evaluation at \(x\) proves

$$
\int_X K_D^*(x,z)F_x(z)\,d\omega(z)=0.
\tag{21}
$$

Suppose the positive part of the row had zero measure. Then \(K_D^*(x,z)\le0\) almost everywhere, so absolute convergence and (21) force \(K_D^*(x,z)F_x(z)=0\) almost everywhere. The set \(E_z=E_x\) has zero \(d\omega\)-measure: each spin row has an absolutely continuous, locally integrable energy measure, including its square-root physical-edge singularity. Since \(F_x>0\) off that null set, the kernel row would vanish almost everywhere. This contradicts (14).

Therefore

$$
\boxed{
\begin{aligned}
\omega\{z\in X:K_D^*(x,z)>0\}&>0,\\
\omega\{z\in X:K_D^*(x,z)<0\}&>0
\end{aligned}
\quad
\text{for every exterior }x,\quad D\ge5/\pi.
}
\tag{22}
$$

For a fixed output spin, the kernel numerator and \(\zeta_D\) have continuous physical-energy limits at \(E=|J|\), and at the exterior boundary of \(I\). The polynomial bound used in (12) is locally uniform up to those limits. Passing to the limit in (14) and (21) therefore proves (22) there as well. The statement concerns these continuous numerator limits; no value is assigned to a divergent reference-measure density at a physical edge.

## Canonical-source scope

The result rules out entrywise positivity of the actual minimum-anchor kernel and any argument that requires all of its exterior columns to have one sign. It does not sign its action on the fixed canonical source. In particular, with

$$
u_a=P_I^{-1}\rho_a^{(1)}|_I,
\qquad g=(D,0),
\tag{23}
$$

the actual leading initialized density remains

$$
r_a^{[1],*}(x)=\rho_a^{(1)}(x)-R_{xI}u_a
+\frac{\zeta_D(x)}{\mathfrak c_D}t(u_a\,d\omega)
+M_aK_D^*(x,g).
\tag{24}
$$

The sign and weighted negative part of this particular expression remain unresolved. The proof of (22) neither controls the relative coefficient of the canonical integral in (24) nor supplies an attained asymptotic lower bound for its negative part.

The only new symbolic calculation is (17)–(19). It can be reproduced by the following exact expansion; no previous numerical producer or inclusion certificate is needed.

```python
import sympy as s

t, u = s.symbols("t u")
r3 = s.cancel(s.laguerre(3, t) / s.laguerre(1, t))
r5 = s.cancel(s.laguerre(5, t) / s.laguerre(1, t))
curvature = s.diff(r5, t, 2) * s.diff(r3, t) - s.diff(r5, t) * s.diff(r3, t, 2)
polynomial = s.cancel(45 * (t - 1) ** 3 * curvature)
print(s.expand(polynomial))
print(s.expand(polynomial.subs(t, 20 + u)))
```
