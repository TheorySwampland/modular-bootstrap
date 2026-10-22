# A joint contour for the determinant pole and turning cut

The complete determinant-pole term and the turning-cut term of each fixed genuine scale jet admit one joint contour representation. A common contour in the base energy coordinate works for every physical nonzero-spin row. The full signed MWK sum can therefore be retained inside the contour integral before taking an absolute value.

On these contours the joint term is exactly a contour of the complete actual Padé error. No positive spectral residue is enclosed. If a later deformation crosses a positive spectral point, however, its residue is exactly the corresponding prescribed exterior sample contribution. The error-only contour must retain that correction.

The [entry](../ENTRY.md) was read in full. All data remain those of [specified-shifted-source.md](specified-shifted-source.md). The local decomposition comes from [finite-shift-pole-reduction.md](finite-shift-pole-reduction.md), the exact endpoint treatment from [turning-cut-distribution.md](turning-cut-distribution.md), and the complete signed source from [finite-shift-source-ledger.md](finite-shift-source-ledger.md). The proof uses [the exact removability of the real determinant pole](removable-real-determinant-pole.md), including spectral collisions. No complete bound for the remaining joint signed contour is asserted.

## Base coordinate and whole error

Keep \(B=\beta a\), \(\beta=.36\), \(c=.255\), \(d=.025\), and let
\[
z=\frac{E'/a-c}{d},\qquad
E'(z)=a(c+dz),\qquad
q=z+r,\qquad
r=\frac{\delta}{ad}.
\tag{1}
\]
Thus the target energy entering the genuine test is \(E'(z)+\delta\), while the base Bessel solutions are evaluated at \(E'(z)\).

For a nonzero row,
\[
T(z)=B-E'(z)=ad(p_0-z),\qquad
P_\delta(z+r)=T(z)^KQ_{r,a}(z+r),
\tag{2}
\]
with \(p_0=21/5\). Write
\[
f(z)=V_B^I(E'(z)),\qquad
g(z)=V_B^K(E'(z)),\qquad
U(z)=\mathscr F_B(E'(z)),
\tag{3}
\]
so \(f=U\Pi_B\). A dot denotes the base \(\Lambda=4\pi B\) derivative holding physical \(E'\) fixed, and
\[
\mathscr W(z)=f(z)\dot g(z)-g(z)\dot f(z).
\tag{4}
\]

Let \(V_j\) denote the fixed genuine scale jet at \(H=B\), as in the source ledger. Its exact coefficients are \(a_{j,\delta},b_{j,\delta}\), and
\[
Y_{j,\delta}
=P_\delta U(a_{j,\delta}+b_{j,\delta}r_{1,r}^{\mathrm P}),
\qquad
Z_{j,\delta}=P_\delta U b_{j,\delta}e_r.
\tag{5}
\]
The physical sum is
\[
\boxed{
Y_{j,\delta}(z+r)+Z_{j,\delta}(z+r)
=
\frac{P_\delta(z+r)V_j(E'(z)+\delta)}
{\Pi_B(E'(z))}.
}
\tag{6}
\]

Use the actual Padé remainder
\[
E_r(q)=Q_{r,a}(q)F_r(q)-A_{r,a}(q).
\tag{7}
\]
Because \(F_r(z+r)=F_a(z)\), the factor \(Q_{r,a}\) cancels exactly in the error term:
\[
\boxed{
Z_{j,\delta}(z+r)
=
\frac{T(z)^K U(z)(q_a-z)}{4\pi a}\,
b_{j,\delta}(z)\,E_r(z+r).
}
\tag{8}
\]
Here \(q_a\) is the exact scalar zero-velocity point, not the contour variable. The bracket outside \(b_{j,\delta}E_r\) is independent of the row shift. Formula (8) contains the whole \(Q/A\) error, rather than two independently estimated polynomial operators.

## A cleared two-branch formula

The rational-model coefficient itself has an expression without any positive spectral or Padé denominator. Define the polynomials in the base coordinate
\[
\begin{aligned}
\mathsf Q_r(z)&=L_a(z)Q_{r,a}(z+r),\\
\mathsf A_r(z)&=\frac1{4\pi a}
\left[
(C_aL_a(z)+J_a(z))Q_{r,a}(z+r)
+L_a(z)(q_a-z)A_{r,a}(z+r)
\right].
\end{aligned}
\tag{9}
\]
Then \(r_{1,r}^{\mathrm P}(z+r)=\mathsf A_r(z)/\mathsf Q_r(z)\). Form the two cleared defects
\[
\mathsf E_r^I=\mathsf Q_r\dot f-\mathsf A_r f,
\qquad
\mathsf E_r^K=\mathsf Q_r\dot g-\mathsf A_r g.
\tag{10}
\]
The first defect is entire in the base energy. It is also exactly
\[
\boxed{
\mathsf E_r^I(z)
=\frac{L_a(z)(q_a-z)}{4\pi a}\,
f(z)E_r(z+r).
}
\tag{11}
\]
The polynomial formula in (10) proves cancellation at the apparent positive spectral poles on the right side. It also fixes the continuation through a zero of the numerator or denominator polynomial.

The quotient \(u_a(z)=U(z)/L_a(z)\) is a polynomial of degree one. Before taking the genuine scale jet, the full model satisfies
\[
\boxed{
Y_{H,\delta}(z+r)
=
\frac{T(z)^K u_a(z)}{\mathscr W(z)}
\left[
\mathsf E_r^K(z)V_H^I(E'(z)+\delta)
-\mathsf E_r^I(z)V_H^K(E'(z)+\delta)
\right].
}
\tag{12}
\]
Taking the fixed \(\lambda_H\)-derivative at \(H=B\) yields \(Y_{j,\delta}\). The cleared defects do not depend on \(H\).

All possible poles from \(Q_{r,a}\) and \(L_a\) have disappeared in (12). The only remaining finite denominator is the base determinant \(\mathcal P_\Lambda\). The logarithmic monodromy in the two \(K\)-branches cancels outside the finite interval between their turning points. The finite endpoint principal parts remain in the model; they are exactly those encoded by the causal distribution in the cut-distribution note.

The real Stokes factor of \(\mathcal P_\Lambda\) is removable in (12), including at a positive spectral collision. In the [collision-safe divisibility proof](removable-real-determinant-pole.md), the regular Stieltjes part at \(q_a\) equals the common coefficient-row slope \(s_B\). Therefore both cleared defects in (10) vanish at \(q_a\); the simple Wronskian zero is canceled before evaluating either target branch. This remains true if \(Q_{r,a}(q_a+r)=0\). Thus this point is not one of the surviving model poles. The remaining determinant principal parts, with all their multiplicities, are retained below.

The first defect in (11) is a positive-square Padé error on the appropriate real interval. The second defect in (10) is a necessary companion term in the global formula. Replacing it by an independently chosen approximation would change \(Y\). Formula (12) is the analytic expression that keeps the positive spectral cancellations when a contour crosses the spectral ray.

## One contour for every physical row

The base turning cut of a physical row is
\[
[p_0-r,p_0],\qquad 0\le r\le5/8.
\tag{13}
\]
Every determinant root is also independent of \(r\) in the base coordinate. A common contour may therefore be chosen for all rows.

The contours must avoid the source and the target singularities of the projected Cauchy kernel. The union of shifted target intervals is contained in
\[
[-1-5/8,1].
\tag{14}
\]
The physical source constraint is stronger than treating \(r\) and energy independently. If \(E=ax\) is retained, then
\[
\delta_J\le\frac{E^2}{4B},\qquad
\frac{E-\delta_J}{a}
\ge x-\frac{x^2}{4\beta}
\ge\epsilon_0-\frac{\epsilon_0^2}{4\beta}>0.
\]
Consequently every shifted source coordinate is in
\[
\left[
-\frac cd+\frac{\epsilon_0-\epsilon_0^2/(4\beta)}d,\,
-p_0
\right],
\tag{15}
\]
whose left endpoint is strictly larger than the limiting origin-pole position \(-c/d=-10.2\).

The accepted determinant separation on compact real subintervals of \(0<E'/a<\beta\) separates its surviving poles from (14)–(15). The origin cluster is to their left. Its other surviving finite poles are nonreal and can be enclosed in small conjugate-paired cycles avoiding the real spectral ray. The real Stokes model pole is omitted because it is removable.

Let \(p_{1,a}>p_0\) be the first positive base spectral point. Choose the cut cycle to enclose the entire interval
\[
[p_0-5/8,p_0]
\]
and to have right real intercept strictly between \(p_0\) and \(p_{1,a}\), for example at \(p_0+(p_{1,a}-p_0)/2\). The first gap is positive and at least polynomially small; no fixed-width gap is assumed.

Together with the finite-pole cycles, this gives a finite union of positively oriented contours \(\Gamma_a\) such that its enclosed regions contain:

* every surviving determinant principal part, with multiplicity;
* the entire turning cut and its endpoints for every physical row;
* no positive base spectral point;
* no shifted target or physical shifted source point.

The contour is allowed to depend on \(a\). Its construction asserts no exponential bound on the integrand along it. Fixed scale jets may be taken under these contours: for each fixed \(a\), a sufficiently small common neighborhood of \(H=B\) keeps all shifted turning endpoints enclosed. This neighborhood may shrink polynomially with \(a\).

## Joint row formula

For
\[
\mathcal K_N(q,\xi)
=\frac1{\xi-q}
-\Pi_N\!\left[(\,\cdot-q)^{-1}\right](\xi),
\tag{16}
\]
the complete finite-pole-plus-cut row term is
\[
\boxed{
\mathscr J_{j,\delta}(E)
:=
\mathscr P_{j,\delta}(E)+\mathscr C_{j,\delta}(E)
=
\frac{\Pi_B(E-\delta)}{P_\delta(E)}
\frac1{2\pi i}
\oint_{\Gamma_a}
Y_{j,\delta}(z+r)
\mathcal K_N(z+r,\xi(E))\,dz.
}
\tag{17}
\]
The known entire remainder of \(Y_{j,\delta}\) is a reproduced polynomial. At a pole of order \(h\), the residue in (17) supplies the derivative of \(\mathcal K_N\) of order \(h-1\), hence the exact projected principal part. Along the cut, (17) includes both its jump and all endpoint principal parts. Thus it is precisely the sum in the existing ledger.

The physical function on the right side of (6) is holomorphic inside every component of \(\Gamma_a\): its only possible poles are the excluded positive zeros of \(\Pi_B\). The kernel is holomorphic there as well. Therefore
\[
\boxed{
\mathscr J_{j,\delta}(E)
=
-\frac{\Pi_B(E-\delta)}{P_\delta(E)}
\frac1{2\pi i}
\oint_{\Gamma_a}
Z_{j,\delta}(z+r)
\mathcal K_N(z+r,\xi(E))\,dz.
}
\tag{18}
\]
Combining (8) and (18) is the promised joint contour of the complete actual Padé error. Its absence of positive spectral residues is a property of the chosen contour, not global holomorphy of \(Z\).

## Full signed source inside the contour

For each nonzero physical row, define the exact source factor
\[
\mathcal S_{J,a}(q)
=
\int
\frac{\Pi_B(E-\delta_J)}{P_J(E)}
\mathcal K_N(q,\xi(E))\,d\mu_{a,J}^{>}(E).
\tag{19}
\]
The complete signed MWK measure, including its remainder, is retained in this definition. No leading-density replacement is made.

At each fixed \(a\), there are finitely many physical spin rows and their retained source measures have finite total variation. The common contour is separated from their source and target singularities. Hence integration and the finite spin sum may be interchanged exactly:
\[
\boxed{
\begin{aligned}
\mathfrak J_{j,a}
&:=\mathfrak P_{j,a}+\mathfrak C_{j,a}\\
&=
\frac{e^\Lambda}{2\pi i}
\oint_{\Gamma_a}
\sum_{J\ne0}
Y_{j,\delta_J}(z+r_J)
\mathcal S_{J,a}(z+r_J)\,dz\\
&=
-\frac{e^\Lambda}{2\pi i}
\oint_{\Gamma_a}
\sum_{J\ne0}
Z_{j,\delta_J}(z+r_J)
\mathcal S_{J,a}(z+r_J)\,dz.
\end{aligned}
}
\tag{20}
\]
All row parameters remain real. The second line uses the spectrally regular cleared model (12); the third uses the whole Padé error (8). They give different useful expressions for the same signed quantity.

There is an exact cancellation built into each source factor. Push the weighted source
\(\Pi_B(E-\delta_J)P_J(E)^{-1}d\mu_{a,J}^{>}(E)\)
to the \(\xi\)-coordinate and call it \(d\omega_J\). Then
\[
\mathcal S_{J,a}(q)
=\int\frac{d\omega_J(v)}{v-q}
-\int_{-1}^{1}
\frac{\int K_N(v,u)\,d\omega_J(v)}{u-q}\,du.
\tag{21}
\]
The signed measure in this Cauchy transform annihilates every polynomial of degree at most \(N\). In particular, at fixed \(a,J\),
\[
\mathcal S_{J,a}(q)=O(q^{-N-2})\qquad(q\to\infty).
\tag{22}
\]
Its singular sets are the retained source interval and target interval; after translation to the base coordinate they remain in (14)–(15). Formula (22) does not assign a uniform exponential size to its leading coefficient.

The complete fixed-jet ledger is therefore
\[
\boxed{
\mathfrak b_{j,a}=\mathfrak J_{j,a}+\mathfrak E_{j,a},
\qquad
\limsup_{a\to\infty}a^{-1}\log|\mathfrak E_{j,a}|<7.522.
}
\tag{23}
\]
The scalar row, its prescribed integer atom and rounding, the direct Padé error, and the complete target-weight mismatch are still in \(\mathfrak E\), exactly as in the source ledger. They have not been removed by a contour convention.

## Positive spectral crossing

Although the contours in (20) exclude all positive spectral points, \(Z\) has genuine poles there. Let
\[
q_{J,k}=p_{k,a}+r_J,\qquad
\lambda_{J,k}=E_k(B)+\delta_J.
\]
The regularity of \(Y\) at that point and (6) give the exact residue
\[
\boxed{
\operatorname*{Res}_{q=q_{J,k}}
Z_{j,\delta_J}(q)
=
\frac{
P_J(\lambda_{J,k})V_j(\lambda_{J,k})
}{
ad\,\Pi_B'(E_k(B))
}.
}
\tag{24}
\]
The derivative of \(\Pi_B\) is in physical energy. The formula remains valid at a determinant-spectral collision because the model \(Y\) is analytic there. The residue is entirely physical; there is no additional surviving real-Stokes model residue.

It is also exactly a prescribed sample contribution after source integration. The regularized cardinal from [shifted response sampling](shifted-response-sampling.md) satisfies
\[
(I-\mathcal T_J)\mathcal D_{J,k,70}(E)
=
\frac{P_J(\lambda_{J,k})}{ad\,\Pi_B'(E_k(B))}
\frac{\Pi_J(E)}{P_J(E)}
\mathcal K_N(q_{J,k},\xi(E)).
\tag{25}
\]
The degree condition holds for the specified \(N\). Since
\(\nu_J=(\mathcal T_J^*-I)\mu_{a,J}^{>}\) on a nonzero row,
\[
d_{J,k}=\int\mathcal D_{J,k,70}\,d\nu_J
=-\frac{P_J(\lambda_{J,k})}{ad\,\Pi_B'(E_k(B))}
\mathcal S_{J,a}(q_{J,k}).
\tag{26}
\]
Consequently, in the base coordinate,
\[
\boxed{
\operatorname*{Res}_{z=p_{k,a}}
\left[
Z_{j,\delta_J}(z+r_J)
\mathcal S_{J,a}(z+r_J)
\right]
=-d_{J,k}V_j(\lambda_{J,k}).
}
\tag{27}
\]

A deformation that crosses such points must include the corresponding signed sum with its contour orientation. Keeping \(Y\) in (20) instead cancels these poles algebraically through (12). A deformation of \(Z\) alone cannot claim that the finite-cut diagonal cancellation removes them globally.

The remaining analytic task is to bound the joint signed integral (20), or a justified equivalent contour expression with every crossed sample term retained. The separate \(8.19\) cut upper bound does not bound cancellation between that cut and the determinant-pole sum at the required cap. Equations (8), (12), and (20) supply an exact bridge for treating them together; no new complete upper or lower bound is inferred here.
