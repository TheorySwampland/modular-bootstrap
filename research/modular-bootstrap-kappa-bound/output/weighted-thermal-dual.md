# A joint weighted ordinary and thermal moment bound

Date: 2026-09-23. The attained reserve-weighted ordinary-plus-\(g_C\) profile has an affordable exact thermal augmentation at degree \(\lfloor18a/25\rfloor=\lfloor0.72a\rfloor\). The combined relative reserve-cost rate is strictly below \(-1/20\). The proof bounds the actual signed residual uniformly over all choices of the prior optimizer; it does not assume that this residual has the source's exponential rate or sign.

The new ingredient is a polynomial interpolation estimate retaining the exponential reserve weight. Its nodes are real and its contour estimates are finite inequalities. The thermal augmentation then uses a two-order tilted Rodrigues density, with the actual residual as its multiplier. This treats one fixed thermal equation. It gives no inverse-energy, inverse-response, spatial-field, angular, or spectral-feasibility conclusion.

## Profile and statement

Use the actual continuous vacuum deletion, physical row measures, reserve and shells of [weighted row cost](weighted-row-cost.md) and [weighted rank cost](weighted-rank-cost.md):
\[
\kappa=\frac1{10},\quad C=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},
\quad m=\frac9{40},\quad h=\frac{249}{10000},
\]
\[
j=\frac Ja,\quad
\alpha_j=\alpha+\frac54j^2,\quad v_j=v_++j^2,\quad
I_J=(a\alpha_j,av_j),\quad
m_j=\frac{\alpha_j+v_j}{2},\quad h_j=\frac{v_j-\alpha_j}{2}.
\]
There are \(m_a=2\lfloor a/10\rfloor+1\) source rows. Put
\[
c_*=\frac{1249}{5000},\qquad
A_*=2\pi(\sqrt\alpha+\sqrt{c_*}),\quad
s_*=2\pi(\sqrt{c_*}-\sqrt\alpha),\qquad 0<s_*<\frac13,
\]
\[
R_0=\frac{1250+\sqrt{1500499}}{249},\quad
S_0=\frac{4\pi}{\sqrt{10}},\quad
\Delta_*^{\rm wt}=A_*-S_0-\frac{s_*}{R_0}.
\tag{1}
\]

Throughout this note
\[
a\ge100,\qquad \theta=\frac{18}{25},\qquad
L=\lfloor\theta a\rfloor,\quad N=L+1,\quad A=as_*.
\tag{2}
\]
Let \(r_a\) be any of the attained profiles in weighted rank cost at this degree. Thus \(n_a+r_a\) annihilates every ordinary degree-\(L\) polynomial on each row and the scalar square-root test, and
\[
\left\|\frac{r_a}{H_a}\right\|_\infty\le
\mathcal B^+_{a,L},\qquad
\limsup a^{-1}\log\mathcal B^+_{a,L}
=b_\theta:=\theta\log R_0-\Delta_*^{\rm wt}.
\tag{3}
\]
Here \(\mathcal B^+_{a,L}\) is the explicit finite bound in weighted rank cost, equation (17). No coefficients of \(r_a\) are required.

Let \(U_J(E)=v_{32,C}(E)\) on \(\Omega_C\), with the actual physical measure \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\). Define
\[
\mathfrak d_a=\langle U,n_a+r_a\rangle.
\]
There is an explicit scalar correction \(t_a\), specified below using this actual value, such that for all sufficiently large \(a\)
\[
\boxed{
\int E^k(n_a+r_a+t_a)_J\,d\omega_J=0\quad(0\le k\le L),
\qquad
\langle g_C,n_a+r_a+t_a\rangle=0,\qquad
\langle U,n_a+r_a+t_a\rangle=0,
}
\]
\[
\boxed{
\limsup_{a\to\infty}a^{-1}\log
\left\|\frac{r_a+t_a}{H_a}\right\|_\infty<-\frac1{20}.
}
\tag{4}
\]
The onset for the asymptotic derivative comparison is not numerically specified. The ordinary profile still has its exact finite variational definition; the new thermal multiplier is also an exact, unevaluated source-plus-profile pairing.

## A weighted interpolation polynomial

Let \(T_k\) denote the Chebyshev polynomial. Define a degree-\(N\) polynomial
\[
\mathscr P_N(x)=
\sum_{k=0}^{2N}\frac{(-A)^k}{k!}T_{|N-k|}(x).
\tag{5}
\]
Its leading Chebyshev coefficient is \(1+A^{2N}/(2N)!>0\). For \(x=\cos t\), the corresponding infinite series is
\[
\sum_{k=0}^{\infty}\frac{(-A)^k}{k!}\cos((N-k)t)
=e^{-A\cos t}\cos(Nt+A\sin t).
\]
Consequently, with
\[
\varepsilon_0^{\rm int}
=e^A\sum_{k>2N}\frac{A^k}{k!},
\]
\[
\left|e^{A\cos t}\mathscr P_N(\cos t)
-\cos(Nt+A\sin t)\right|\le\varepsilon_0^{\rm int}.
\tag{6}
\]
Since \(N>A\), the phase \(Nt+A\sin t\) increases strictly from \(0\) to \(N\pi\). If \(\varepsilon_0^{\rm int}<1\), the alternating signs at its \(N+1\) integer-\(\pi\) levels force \(N\) distinct roots of \(\mathscr P_N\) in \((-1,1)\). Also
\[
|\mathscr P_N(x)|\le2e^{-Ax}\qquad(-1\le x\le1).
\]

For \(x=(\zeta+\zeta^{-1})/2\), one has the exact finite identity
\[
\mathscr P_N(x)=\frac12\left[
\zeta^N\sum_{k=0}^{2N}\frac{(-A/\zeta)^k}{k!}
+\zeta^{-N}\sum_{k=0}^{2N}\frac{(-A\zeta)^k}{k!}
\right].
\]
On \(|\zeta|=6\), compare the first sum with \(e^{-A/\zeta}\), and bound the whole second sum by \(e^{6A}\). Thus, if
\[
\varepsilon_6^{\rm int}
=e^{A/6}\sum_{k>2N}\frac{(A/6)^k}{k!}
+\exp\left\{\frac{37A}{6}-2N\log6\right\}\le\frac12,
\]
then
\[
\boxed{
\min_{\text{ellipse }6}|\mathscr P_N|
\ge\frac14\,6^N e^{-A/6}.
}
\tag{7}
\]
The factor \(37A/6=A(6+1/6)\) includes the uniform lower modulus of the leading exponential.

Both conditions hold for every \(a\ge100\) in (2). Indeed, the positive exponential-series tail and \(e<11/4\) give
\[
\varepsilon_0^{\rm int}
<\frac43e^{a/3}(2/3)^{2N+1}
<\frac43e^{-91a/375}<\frac14.
\]
Here \(\log(3/2)>2/5\) and \(N>\theta a\). Similarly,
\[
e^{A/6}\sum_{k>2N}\frac{(A/6)^k}{k!}
<\frac{25}{24}e^{a/18}(1/8)^{2N+1}<\frac14,
\]
and the second term in \(\varepsilon_6^{\rm int}\) is at most
\(e^{-47a/450}<1/4\), using \(\log6>3/2\). These estimates use only \(A<a/3\), so they do not require evaluating the roots.

Let \(\mathcal I_Nw\) interpolate a function analytic inside ellipse 6 at these \(N\) roots, and suppose its modulus on the ellipse is at most \(M\). The ellipse has real semiaxis \(37/12\), contour length at most \(2\pi(37/12)\), and distance at least \(25/12\) from \([-1,1]\). The interpolation contour identity, (6), and (7) imply
\[
\boxed{
|w(x)-\mathcal I_Nw(x)|
\le16M\,6^{-N}e^{A/6-Ax}\qquad(-1\le x\le1).
}
\tag{8}
\]

For a real source point \(x<-1\) outside the ellipse and at distance at least one from it, the correct contour formula is instead
\[
\mathcal I_Nw(x)
=-\frac{\mathscr P_N(x)}{2\pi i}
\oint\frac{w(z)}{\mathscr P_N(z)(z-x)}\,dz.
\]
This follows by summing the residues at the interpolation nodes; there is no residue at the exterior evaluation point. The weighted polynomial exterior inequality in weighted row cost, applied to \(\mathscr P_N\), gives
\[
\boxed{
|\mathcal I_Nw(x)|
\le32M\left(\frac{\rho(x)}6\right)^N
\exp\left\{\frac A6+\frac A{\rho(x)}\right\},
\quad \rho(x)=-x+\sqrt{x^2-1}.
}
\tag{9}
\]
No infinite expansion of \(w\) is evaluated at the source.

## The reserve in the interpolation weight

On a row put \(y=j^2\le1/100\), \(x=m+ht\) and \(d=(9-t)/8\). Then \(E/a=x+dy\). Its reserve action is
\[
2\pi\left(\sqrt{E/a+j}+\sqrt{E/a-j}\right)
=4\pi\sqrt{c_{\rm eff}},
\qquad
c_{\rm eff}=\frac{E/a+\sqrt{(E/a)^2-y}}2.
\]
Set \(\epsilon=1/5000\). The elementary inequality
\[
4(d-1/50)(x+\epsilon)
\le\frac{498963}{500000}<1
\qquad(-1\le t\le1)
\]
follows by discarding the negative quadratic coefficient and bounding the remaining linear term by its absolute coefficient. It implies
\[
x+dy\le x+\epsilon+\frac{y}{4(x+\epsilon)},\qquad
c_{\rm eff}\le x+\epsilon.
\]
For the last implication, \(c\mapsto c+y/(4c)\) is increasing on the relevant interval \(c\ge\sqrt y/2\).

Write \(d_*=\sqrt{c_*}-\sqrt\alpha\), so \(s_*=2\pi d_*\), and use \(523/10000<d_*<527/10000\). Maximizing a square-root function minus a linear function over the whole positive real axis gives
\[
\begin{aligned}
4\pi\sqrt{m+\epsilon+ht}-s_*t
&\le2\pi\left(\frac h{d_*}
+\frac{d_*(m+\epsilon)}h\right)\\
&<\frac{3411948353}{569743125}<6.
\end{aligned}
\]
Therefore, uniformly over every source row and shell point,
\[
\boxed{
H_{a,J}(a(m_j+h_jt))e^{-At}
\le\epsilon_0 a^{-10}e^{6a}.
}
\tag{10}
\]
The original reserve constant \(\epsilon_0=(2^{20}66^6)^{-1}\) is distinct from the interpolation error in (6).

Each row has reference mass smaller than \(3/10\): its width is at most \(249a/5000\), while its reference denominator is at least \(a\sqrt{3/100}>17a/100\). This includes the scalar row. Also \(H\le\epsilon_0a^{-10}e^{2\pi a}\) on every shell, because all shells lie in the shaped region \(\Omega_C\).

## Exact decomposition of the unknown residual

Let \(w\) be the entire interior continuation of the actual window \(v=v_{32,C}\) in [the surviving thermal theorem](spin-shell-thermal.md), equations (9)–(14). With \(\lambda=\pi a\), \(X=1-4E/a\), define the exact positive-series functions
\[
P_m(X)=X^{m/2}I_m(\lambda\sqrt X),\qquad
Q_m(X)=X^{-m/2}I_m(\lambda\sqrt X),\qquad
d_m=I_m(\lambda)-I_{m+1}(\lambda)>0.
\]
The entire power series resolve these formulas at every complex \(X\). With \(\chi=4071/10000\), take the explicit finite bound
\[
M_a=
\frac{P_{32}(\chi)+Q_{33}(\chi)}{d_{32}}
+\frac{P_{33}(\chi)+Q_{34}(\chi)}{d_{33}}.
\]
The previously proved ellipse geometry gives \(|X|\le\chi\) for every row on ellipse 6, so \(M_a\) bounds all these row continuations. The exact fixed-order normalizers give
\[
\lim_{a\to\infty}a^{-1}\log M_a
=B_6:=\pi(\sqrt\chi-1).
\tag{11}
\]
For \(E>C\), retain the physical cutoff defect \(v-w\). Since \(|X|<1\) on the shells and \(|J_m|\le1\) for integer order on the real axis,
\[
|v(E)-w(E)|\le D_a^{\rm cut}:=\frac1{d_{32}}+\frac1{d_{33}},
\qquad
\lim a^{-1}\log D_a^{\rm cut}=-\pi.
\tag{12}
\]

Interpolate \(w(a(m_j+h_jt))\) by (8) separately on each row, and denote the resulting physical degree-\(L\) polynomial by \(p_J(E)\). The source is below \(C\), and exact ordinary matching by the new optimizer gives the identity
\[
\boxed{
\mathfrak d_a
=\langle U,n_a\rangle
-\sum_J\int p_J n_{a,J}\,d\omega_J
+\sum_J\int_{I_J}(w-p_J)r_{a,J}\,d\omega_J
+\sum_J\int_{I_J\cap\{E>C\}}(v-w)r_{a,J}\,d\omega_J.
}
\tag{13}
\]
This identity uses only moments, not a polynomial formula for \(r_a\). Its last two terms do not disappear for a saturated optimizer.

Source coordinates satisfy \(t\le-1250/249<-5\), hence are outside ellipse 6 at distance greater than one. The coupled actual-source phase bound in weighted row cost applies with \(N\) in place of \(L\), since \(N\le a\). Apply (9) to that phase, retaining the actual scalar source numerator factor \(E\). This proves
\[
\left|\sum_J\int p_J n_{a,J}\,d\omega_J\right|
\le3520a^2m_aM_a(R_0/6)^N
\exp\left\{aS_0+A\left(\frac16+\frac1{R_0}\right)\right\}.
\tag{14}
\]
No spin-count factor changes an exponential rate.

Equations (3), (8), (10), and the reference-mass estimate prove
\[
\left|\sum_J\int_{I_J}(w-p_J)r_{a,J}\,d\omega_J\right|
\le\frac{24}{5}\epsilon_0m_a a^{-10}\mathcal B^+_{a,L}
M_a6^{-N}e^{6a+A/6}.
\tag{15}
\]
Similarly, (12) and the shaped reserve upper bound give
\[
\left|\sum_J\int_{I_J\cap\{E>C\}}(v-w)r_{a,J}\,d\omega_J\right|
\le\frac3{10}\epsilon_0m_a a^{-10}\mathcal B^+_{a,L}
D_a^{\rm cut}e^{2\pi a}.
\tag{16}
\]
Thus (13)–(16) are explicit finite bounds for the actual signed residual, apart from the displayed exact source pairing. For its asymptotic rate the actual source theorem supplies
\[
\langle U,n_a\rangle=-e^{Sa+o(a)},\qquad
S=S_0+\pi(\sqrt{3/5}-1),
\]
independently of the new output profile.

Define
\[
T_{\rm src}=S_0+B_6+\theta\log(R_0/6)
+s_*\left(\frac1{R_0}+\frac16\right),\qquad
T_{\rm sh}=T_{\rm src}+6-A_*,
\qquad T_{\rm cut}=b_\theta+\pi.
\]
The uniform consequence is
\[
\boxed{
\limsup a^{-1}\log|\mathfrak d_a|
\le\max(S,T_{\rm src},T_{\rm sh},T_{\rm cut})
<\mathcal E:=\frac{174761179}{51975000}.
}
\tag{17}
\]
As usual \(\log0=-\infty\). No lower bound or eventual sign for \(\mathfrak d_a\) is asserted.

## A scalar probe at the new degree

The [weighted thermal correction](weighted-thermal-correction.md) supplies a concrete annihilator, whose argument extends to the present fixed \(\theta=18/25\) as follows. On the scalar interval let
\[
l=\alpha a,\quad u=v_+a,\quad d=u-l,\quad
\sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},\quad
\tau=\sigma d,\quad K=N+1,
\]
\[
W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\quad
p_j=D_E^jW,\quad
R_g=\frac{\int_I\sqrt E\,p_K\,dE}
{\int_I\sqrt E\,p_N\,dE},
\]
\[
h_a(E)=\frac{p_K(E)-R_gp_N(E)}{d^KK!}\mathbf1_I(E),
\qquad B_a^{\rm pr}=\int_Iv(E)h_a(E)\,dE.
\tag{18}
\]
This is an ordinary \(dE\) density; its scalar numerator is \(E h_a\). The denominator defining \(R_g\) is negative, and integration by parts gives
\[
0<R_g\le\frac{N-1/2}{\alpha a}<\frac{15}{4},
\]
because \(N/a\le73/100\). Both derivatives annihilate degree-\(L\) polynomials; their combination also annihilates \(\sqrt E\).

The finite Cauchy-contour estimate in the cited correction is unchanged:
\[
\left\|\frac{E h_a}{H_{a,0}}\right\|_\infty
\le K_a^{\rm pr}:=
\frac{u(63a/50)^{10}}{\epsilon_0}
\left(1+\frac{R_gd}{2K}\right)
\exp\left\{-4\pi\sqrt\alpha\,a+\frac{\tau^2}{8K}\right\}.
\tag{19}
\]
For the needed thermal lower bound, \(N/a,K/a\) lie in \([2/3,3/4]\) for all \(a\ge100\). The actual adjacent-window asymptotic in [thermal projection lift](spin-shell-thermal-lift.md), equations (8)–(13), is uniform on this compact order range and the scalar shell. Its positive four-term amplitude and consecutive derivative ratio therefore apply. The ratio is eventually greater than 7, whereas \(R_g<15/4\). Exactly as in the cited common-weight integration by parts, \(B_a^{\rm pr}>0\) eventually, and the fixed-width midpoint interval gives
\[
\liminf a^{-1}\log\frac{B_a^{\rm pr}}{K_a^{\rm pr}}
\ge\mathcal C_{\rm mid}(\theta),
\]
\[
\boxed{
\mathcal C_{\rm mid}(\theta)=
2\pi(\sqrt\alpha+\sqrt{v_+})
-\frac{2\pi^2}{\theta}(\sqrt{v_+}-\sqrt\alpha)^2
+s-\pi
+\theta\left[1+\log\frac{\pi^2(v_+-\alpha)}
{2\theta(\theta+s)}\right],
\quad s=\sqrt{\theta^2+\pi^2/10}.
}
\tag{20}
\]
The same factorial cancellation and the same fixed-width positive integral are used here; there is no pointwise-to-integral inference and no transfer from a fixed derivative order to a growing order.

The exact rational estimates below prove
\[
\boxed{
\mathcal C_{\rm mid}(18/25)>
\frac{107506447}{31500000},\qquad
\frac{107506447}{31500000}-\mathcal E
=\frac{7498453}{148500000}>\frac1{20}.
}
\tag{21}
\]
Set
\[
t_{a,0}(E)=-\frac{\mathfrak d_a}{B_a^{\rm pr}}E h_a(E),
\qquad t_{a,J}=0\quad(J\ne0).
\tag{22}
\]
This cancels the actual all-spin thermal residual and preserves every old moment. Equations (17), (19)–(21) give a relative rate strictly below \(-1/20\). The old reserve bound also has \(b_\theta<-1/20\), so their sum proves (4). If \(\mathfrak d_a=0\), choose \(t_a=0\).

## Joint dual consequence

At a fixed applicable scale, all sums in this section range over the source rows \(|J|\le a/10\), with the output shells \(I_J\) defined above. Let \(p_J\) be arbitrary ordinary degree-\(L\) row polynomials, let \(c,t\) be arbitrary real coefficients, and define on source and shell
\[
F_J(E)=p_J(E)+c\,\mathbf1_{J=0}\sqrt E+t\,v_{32,C}(E).
\]
The bounded profile constructed above gives the exact joint inequality
\[
\boxed{
\left|\sum_J\int F_Jn_{a,J}\,d\omega_J\right|
\le\left(\mathcal B^+_{a,L}
+|\mathfrak d_a|\frac{K_a^{\rm pr}}{B_a^{\rm pr}}\right)
\sum_J\int_{I_J}H_{a,J}|F_J|\,d\omega_J.
}
\tag{23}
\]
The coefficient in parentheses has upper logarithmic rate strictly below \(-1/20\). This is a dual inequality for the full mixed test space, with one common all-spin thermal coefficient. It is not a sum of separately fitted moment estimates. It follows from the actual simultaneous primal solution and Hölder's inequality, so it covers arbitrary cancellation among its test coefficients.

The proof also shows why the ordinary slope \(0.84\) is not automatically a joint thermal slope. A new remainder estimate and a thermal capacity comparison are required. Only the stated \(0.72\) slope is certified here. The thermal equation is imposed on the compact input; neither an inverse-response equation nor a complete inverse-energy bound follows.

## Exact arithmetic

For (17), use \(\sqrt\chi<16/25\), \(\log(R_0/6)<13/25\), \(s_*<1/3\), \(R_0>99/10\), and \(A_*>2(157/50)(9470/10000)\). The source and cutoff rates are also below \(\mathcal E\). For (20), use \(613/500<s<1233/1000\), \(\pi^2>493/50\), and the positive exponential partial sum proving that its logarithm is greater than \(-7/4\). The lower bound on \(\pi^2\) follows from the Machin certificate in [spin shell cost](spin-shell-cost.md). These are rational inequalities, not numerical saddle estimates.

~~~sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
from math import factorial
alpha, v, c = F(2001,10000), F(2499,10000), F(1249,5000)
h, m, theta, eps = F(249,10000), F(9,40), F(18,25), F(1,5000)
a0 = F(9,8)-F(1,50)
assert 4*(a0*(m+eps)+abs(a0*h-(m+eps)/8)) == F(498963,500000) < 1
assert F(4473,10000)**2 < alpha < F(4474,10000)**2
assert F(4997,10000)**2 < c < F(1,2)**2
upper_reserve = F(44,7)*(h/F(523,10000)+F(527,10000)*(m+eps)/h)
assert upper_reserve == F(3411948353,569743125) < 6
assert F(275,432) < F(2,3)
assert F(275,2592) < F(1,8)
assert 2*theta*F(2,5)-F(1,3) == F(91,375)
assert 3*theta-F(37,18) == F(47,450)
assert F(3163,10000)**2 > F(1,10)
assert F(7746,10000)**2 > F(3,5)
assert F(16,25)**2 > F(4071,10000)
assert sum((F(13,25)**k/factorial(k) for k in range(5)),F()) > F(5,3)
assert F(4998,10000)**2 < v
assert v-alpha < F(53,1000)*F(9471,10000)
assert theta**2+F(157,50)**2/10 > F(613,500)**2
assert theta**2+1 < F(1233,1000)**2
assert F(314159,100000)**2 > F(493,50)
aminus = F(493,50)*(v-alpha)/(2*theta*(theta+F(1233,1000)))
assert aminus*sum((F(7,4)**k/factorial(k) for k in range(7)),F()) > 1
capacity = (2*F(157,50)*F(9471,10000)-20/theta*F(53,1000)**2
            +F(613,500)-F(22,7)-3*theta/4)
source_projection = (4*F(22,7)*F(3163,10000)-F(157,50)*F(9,25)
                     +theta*F(13,25)+F(10,297)+F(1,18))
residual = source_projection+6-2*F(157,50)*F(9470,10000)
assert capacity == F(107506447,31500000)
assert source_projection == F(8600741,2598750)
assert residual == F(174761179,51975000)
assert capacity-residual == F(7498453,148500000) > F(1,20)
source_upper = F(22,7)*(4*F(3163,10000)+F(7746,10000)-1)
base_upper = (theta*F(2297,1000)-2*F(157,50)*F(9470,10000)
              +4*F(22,7)*F(3163,10000)+F(10,297))
assert max(source_projection,source_upper,base_upper+F(22,7)) < residual
assert base_upper < -F(1,20)
print('PASS: weighted interpolation, actual-residual upper rate and joint degree .72')
PY
~~~

No quadrature, parameter scan, actual optimizer coefficient, field center or inverse-energy computation was performed.

## Review

Two independent reviewers read equations (1)–(23) in full and replayed the embedded exact arithmetic. Both reviews passed without mathematical corrections. They checked the effective-energy reserve estimate, physical measures and scalar origin, coupled actual-source phase, exterior interpolation identity, every residual term including the physical cutoff defect, the raised derivative-order range, and the joint dual for arbitrary coefficients. Each review also obtained a separate interpolation audit covering the real simple roots, both normalized ellipse errors, the finite tail estimates, the contour constants and the exterior residue sign.

The root reviewer independently read the complete proof and checked the same finite estimates and rate comparison. The final clarification states the source-row range explicitly. Canonical promotion changed local links and added this review record; the mathematical formulas are unchanged. The finite arithmetic, equation sequence, local links, control-character and whitespace checks passed.
