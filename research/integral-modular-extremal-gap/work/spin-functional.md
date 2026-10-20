# Independent thermal pair and reflected-rate obstruction

Date: 2026-10-20. Status: an exact Fourier identity and a finite-family rate obstruction are proved below. They cover independent thermal shapes and every finite-order cancellation of their leading saddle coefficients. They do not rule out exponentially accurate charge-dependent cancellation, nor arbitrary thermal functionals outside the stated contour class. No new spectral upper bound or lower construction is claimed. The accepted HMR kernel, Barnes, and fixed-charge swapping premises are unchanged.

## Exact pair

Put \(a=(c-1)/12\), and let \(F,G\) be independent real thermal crossing responses. The Laplacian lift from [angular-upper.md](angular-upper.md) gives

\[
K(E,J)=F(E)+\mathcal D_JG(E),\qquad
\mathcal D_JG=EG'+(E^2-J^2)G''.
\tag{1}
\]

The functions need not share a multiplier, a mixing parameter, or a saddle. A factor such as \(a^{-2}\) can be absorbed into \(G\). The exact integer-spin positivity test is

\[
K(E,0)\ge0,\qquad K(E,\lfloor E\rfloor)\ge0,
\qquad E\ge g.
\tag{2}
\]

This follows because (1) is affine in \(J^2\). The complete vacuum action is

\[
\mathcal V_a[K]=K(-a,0)-2K(1-a,1)+K(2-a,0).
\tag{3}
\]

For the finite transported HMR responses considered below, all identities retain the accepted fixed-charge swapping justification. Positivity means every real \(E\) in (2), not a sampled energy grid.

## Fourier identity

Use the Fourier convention \(\widehat h(y)=\int_{\mathbb R^2}h(x)e^{-2\pi i x\cdot y}\,dx\). Write

\[
E=\frac{x_1^2+x_2^2}{2},\qquad
J=\frac{x_1^2-x_2^2}{2},\qquad
\mathscr K(x)=K(E,J).
\]

A thermal crossing response is Fourier odd in these coordinates. In fact, on a transported contour put

\[
t(z)=-i\tau(z),\qquad
C(z)=[256z(1-z)]^{-c/12}\eta(it(z))^{-2}.
\]

Its elementary response is the Gaussian difference

\[
C(z)e^{-\pi t(z)|x|^2}
-C(1-z)e^{-\pi |x|^2/t(z)},
\qquad C(1-z)=C(z)/t(z).
\tag{4}
\]

The Fourier transform exchanges the two terms. On radial functions one also has the exact identity

\[
\mathcal D_J=
(x_1\partial_{x_1}+1/2)(x_2\partial_{x_2}+1/2)-1/4.
\tag{5}
\]

Fourier conjugation changes the sign of each \(x_i\partial_{x_i}+1/2\). Their product, and therefore (5), commutes with Fourier transformation. It follows that \(\widehat{\mathscr K}=-\mathscr K\), including the independent \(G\) term.

### Weighted interchange

For the accepted HMR contours this Fourier relation can be evaluated at every imaginary vacuum point. This is stronger than merely asserting a formal Fourier eigenfunction relation. If \(|v|^2\le2a\) and \(\operatorname{Re}t>0\), then

\[
\int_{\mathbb R^2}|C(z)e^{-\pi t(z)|x|^2}|e^{2\pi v\cdot x}\,dx
=\frac{|C(z)|}{\operatorname{Re}t(z)}
\exp\!\left(\frac{\pi|v|^2}{\operatorname{Re}t(z)}\right).
\tag{6}
\]

The estimates in [fixed-charge swapping](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) make the right side integrable against both HMR kernel pieces, also for their crossed Gaussians:

* At \(z=1-\epsilon\), \(Q(z)=O(\epsilon^{c/4+2k})\), \(C(z)=O(t\epsilon^{-(c+2)/12})\), and \(e^{2\pi a/t}=O(\epsilon^{-2a})\). The product in (6), including \(Q\), is \(O(\epsilon^{2k})\).
* At \(z=1/2+iT\), \(|C(z)|=O(T^{-2a}/\log T)\), \(y=\operatorname{Re}t\asymp1/\log T\), and \(e^{2\pi a/y}=O(T^{2a})\). Including \(R(z)=O(T^{-2-2k})\) gives \(O(T^{-2-2k})\).
* A fixed number of energy or Laplacian derivatives adds only powers of the endpoint logarithms, which preserve both integrability statements.

These are fixed-charge estimates. No constant uniform in \(a\) is required for weighted Fubini or the exact identity that follows. Finite signed sums preserve it.

### Complete vacuum weight

For \(a>2\), define

\[
D_a(u)=\cosh(2\pi\sqrt{au})-\cosh(2\pi\sqrt{(a-2)u}),
\qquad u\ge0,
\]

\[
W_a(x)=D_a(x_1^2)D_a(x_2^2).
\tag{7}
\]

The four imaginary points are \(i(\sqrt a,\sqrt a)\), \(i(\sqrt a,\sqrt{a-2})\), its coordinate swap, and \(i(\sqrt{a-2},\sqrt{a-2})\). Their Fourier weights combine exactly into (7), using the evenness in each coordinate. Equation (3) is therefore

\[
\boxed{\displaystyle
\mathcal V_a[K]=-\int_{\mathbb R^2}\mathscr K(x)W_a(x)\,dx.}
\tag{8}
\]

The weight is positive away from the coordinate axes. It includes the complete vacuum null subtraction; replacing it by a constant angular weight would not establish (8).

## Weighted angular positivity

At fixed \(E>0\), the polar angular measure induces the arcsine measure \(dJ/\sqrt{E^2-J^2}\) on \([-E,E]\), up to a positive constant. The weight is

\[
W_a(E,J)=D_a(E+J)D_a(E-J).
\]

It is even and decreases with \(|J|\). To see this, factor

\[
D_a(u)=2\sinh(A\sqrt u)\sinh(B\sqrt u),
\quad
A=\pi(\sqrt a+\sqrt{a-2}),\quad
B=\pi(\sqrt a-\sqrt{a-2}).
\]

For every \(d>0\),

\[
\frac{d^2}{du^2}\log\sinh(d\sqrt u)
=-\frac{d\coth(d\sqrt u)}{4u^{3/2}}
-\frac{d^2\operatorname{csch}^2(d\sqrt u)}{4u}<0.
\]

Thus \(\log D_a\) is strictly concave. Differentiating \(\log D_a(E+J)+\log D_a(E-J)\) proves the claimed decrease for \(J>0\).

The covariance of the increasing function \(J^2\) and the decreasing function \(W_a(E,J)\), considered as functions of \(|J|\) under the arcsine measure, is nonpositive. Consequently its weighted second moment satisfies

\[
0\le m_a(E):=
\frac{\int_{-E}^EJ^2W_a(E,J)\,dJ/\sqrt{E^2-J^2}}
{\int_{-E}^EW_a(E,J)\,dJ/\sqrt{E^2-J^2}}
\le\frac{E^2}{2}.
\tag{9}
\]

For \(E\ge3\), \(\lfloor E\rfloor/E\ge3/4\), so \(m_a(E)\le\lfloor E\rfloor^2\). Since \(K\) is affine in \(J^2\), its weighted angular average is a convex combination of the two nonnegative values in (2). We have proved the exact implication

\[
\boxed{\displaystyle
E\ge\max(g,3)\quad\Longrightarrow\quad
\int_0^{2\pi}K(E,E\cos2\theta)W_a(E,\theta)\,d\theta\ge0.}
\tag{10}
\]

This step retains the nonconstant weight in (8). It uses the full allowed integer-spin cone, without strengthening the hypothesis to positivity for all real spins.

### Harmonic form

An equivalent useful form is

\[
K(E,J)=H(E)+B(E)\cos4\theta,
\quad H=F+EG'+\tfrac12E^2G'',\quad B=-\tfrac12E^2G''.
\]

The integer endpoints imply \(H\ge0\) and \(B\le H\) for \(E\ge3\). Define \(w_\ell=(2\pi)^{-1}\int W_a\cos(\ell\theta)\,d\theta\). Equation (9) says \(w_4<0\); hence

\[
Hw_0+Bw_4\ge H(w_0+w_4)\ge0.
\tag{11}
\]

For completeness, with \(z_j=4\pi\sqrt{E(a-j)}\), these exact moments are

\[
w_0=I_0(z_0)-2I_0(z_1)+I_0(z_2),
\]

\[
w_4=-I_4(z_0)+2\left(1-\frac2{(a-1)^2}\right)I_4(z_1)-I_4(z_2).
\]

The usual fixed-order Bessel expansion gives, uniformly for \(E=ae\) on compact subsets of \(e>0\),

\[
\frac{w_0+w_4}{w_0}=\frac{2}{\pi a\sqrt e}+O(a^{-2}).
\tag{12}
\]

Thus the extra harmonic can reduce the exterior penalty polynomially, but the pointwise cancellation allowed by the integer endpoints cannot reduce its exponential rate. This observation alone says nothing about the unrestricted interior; the next section supplies that missing estimate for the stated contour class.

## Finite-family rate theorem

Consider finitely many fixed symmetric phase shapes \(U_i(t)=U_i(1/t)\), with vacuum saddle heights \(t_i>0\). Let \(f_{i,a}\) be their thermal responses. Assume their fixed reflected contours \(t=1/t_i\) give the following bounds for \(q=0,1,2\), uniformly on \(0\le e\le\kappa\):

\[
|\partial_E^q f_{i,a}(ae)|
\le a^{C_i}\exp\{a[U_i(1/t_i)-2\pi e/t_i]+o(a)\}.
\tag{13}
\]

The \(o(a)\) is uniform in \(e\). Form independent sums

\[
F_a=\sum_i p_i(a)f_{i,a},\qquad
G_a=\sum_i q_i(a)f_{i,a},
\]

where a union of the two shape lists is used and

\[
|p_i(a)|+|q_i(a)|\le \exp(aw_i+o(a)).
\]

Polynomial normalizations and signed coefficients are allowed. Define the constituent vacuum phase levels

\[
V_i=w_i+U_i(t_i)+2\pi t_i,\qquad V=\max_iV_i,
\]

\[
\delta=V-\max_i\left\{
V_i-\frac{2\pi}{t_i}\bigl(\max\{t_i-\sqrt\kappa,0\}\bigr)^2
\right\}.
\tag{14}
\]

If every shape with \(V_i=V\) has \(t_i^2>\kappa\), then \(\delta>0\). If, in addition, (2) holds for \(g=\kappa a\) and all sufficiently large \(a\), then

\[
\boxed{\displaystyle
\mathcal V_a[K_a]\le\exp\{a(V-\delta)+o(a)\}.}
\tag{15}
\]

In particular, it is impossible to have simultaneously those primary signs and

\[
\mathcal V_a[K_a]>0,\qquad
\log\mathcal V_a[K_a]=aV-o(a).
\tag{16}
\]

**Proof.** For sufficiently large \(a\), \(g=\kappa a\ge3\). The entire exterior integral \(E\ge\kappa a\) in (8) is nonnegative by (10). Discarding it gives an upper bound on \(\mathcal V_a\) by the absolute interior integral. The elementary inequality

\[
0\le W_a(x)\le e^{2\pi\sqrt a(|x_1|+|x_2|)}
\le e^{4\pi\sqrt{aE}}
\]

and (13) bound the contribution of shape \(i\), including its derivative terms, by an integral with exponent

\[
w_i+U_i(t_i)-2\pi e/t_i+4\pi\sqrt e
=V_i-\frac{2\pi}{t_i}(\sqrt e-t_i)^2.
\tag{17}
\]

Its maximum on \([0,\kappa]\) is exactly the term inside braces in (14). The finite sum, integration length, and powers of \(E,J\) only add \(o(a)\). This proves (15), which contradicts (16) when \(\delta>0\). \(\square\)

No global minimization of a real phase is assumed in this proof. Only a bound on the fixed reflected contour is used. Equal roots, equal Hessians, and cancellation of any finite number of saddle coefficients do not affect (15).

## HMR interface

For a fixed positive shape measure from [upper-measure.md](upper-measure.md), let \(z(t)\) be the modular-lambda coordinate and set

\[
U_i(t)=-\log[256z(t)(1-z(t))]+12F_{\nu_i}(z(t)).
\tag{18}
\]

This is symmetric under \(t\mapsto1/t\). At a vacuum root \(v_i>1/2\),

\[
t_i=K(1-v_i)/K(v_i),\qquad
\mu_i=(1+t_i^2)/12.
\tag{19}
\]

The phase convention in (18) uses \(a\); the accepted convention uses \(c=12a+1\). The resulting bounded factors, integer ceiling powers, and Barnes prefactors are absorbed by the \(o(a)\) in (13).

For strictly feasible fixed shapes, (13) follows from the existing accepted interfaces whenever the reflected contour is in the certified primary nome range and

\[
(1+\kappa)/12<r_i,\qquad r_i=1/8+3N_i.
\tag{20}
\]

Here are the needed details, including the real pieces of the response.

* The whole horizontal contour at height \(1/t_i\) obeys the accepted angular damping bound. The factor \(e^{-2\pi tE}\) has constant modulus on that contour, so the same upper bound works for every \(0\le E\le\kappa a\), without requiring that this contour be stationary for that \(E\).
* The positive real phase has stationary map \(M_i^+\ge r_i\). By (20) it decreases away from the reflected endpoint. Its extra endpoint term \((1/4+6N_i)\log(1-z_i)\) is strictly negative.
* The exact negative-real formula and \(P_{\nu_i}>0\) give \(M_i^-\le1/24-3N_i<1/12\). Thus its phase increases toward the reflected endpoint even at \(E=0\), where \(\Delta/c=a/c=1/12+O(a^{-1})\). Its extra endpoint term \((1/4+6N_i)\log z_i\) is also strictly negative.
* The accepted open-endpoint estimates control the two entire real integrals. Two energy derivatives add only contour factors or endpoint logarithms and preserve the bounds.

Consequently both real pieces are bounded below the same reflected contour phase used in (13). This does not require a new angular certificate near \(t=1\). In the range relevant to the present method floor, \(\kappa<1/2\), condition (20) is automatic for every positive shape mass because \(r_i\ge1/8\).

Different HMR channels or mixing parameters with the same shape can be included as separate indices. No common sign is assumed for their coefficients. The proof also permits separate tail donors, provided each donor has the stated reflected-contour bound; its phase level and reflected height then enter (14) like every other constituent.

## Consequence and exception

For any fixed finite collection of strictly feasible HMR shapes, the independent-pair lift cannot exclude a shifted gap strictly below every constituent reflected value \(t_i^2\) while retaining the largest constituent vacuum exponential rate. Thus it cannot improve the best reflected coefficient among its own shapes under condition (16). This conclusion includes every finite-order cancellation of leading saddle terms, including co-dominant equal-root and equal-Hessian shapes. It is stronger than a single-seed principal-symbol argument.

The [positive-measure method floor](measure-dual.md), with its [real-barrier certificate](measure-dual-real-barrier.json), therefore also obstructs regular finite independent pairs from the same strict shape class. This is a restriction on the method, not a lower bound on \(\gamma_{\mathbb Z}\) or \(\gamma_{\mathbb R}\).

The exact remaining interface is exponential cancellation. A charge-dependent signed combination might have

\[
0<\mathcal V_a[K_a]\le e^{a(V-\delta)+o(a)}
\]

despite constituent phase level \(V\). Equation (15) remains true, but no longer gives a contradiction. This possibility is not excluded by the present proof. It is qualitatively different from cancellation of finitely many inverse-charge saddle terms, which still leaves logarithmic rate \(V\) and is already excluded. A complete no-improvement theorem for arbitrary independent \(F,G\) would also have to handle charge-growing shape lists, shapes leaving the strict compact contour class, or responses lacking (13). None of these is silently covered here.

No heavy numerical search or new continuous-domain certificate was run for this deduction.
