# A thermal residual bound on far input spin rows

Date: 2026-09-23. Consider the actual attained reserve-weighted ordinary-plus-square-root profile at degree \(L=\lfloor18a/25\rfloor\). On its input rows \(2a/25\le |J|\le a/10\), the absolute thermal pairing with \(v_{32,a/4}\) has upper exponential rate below \(301/100\), and hence below the full source rate S by more than \(1/5\). The proof uses the actual all-denominator vacuum source and the actual rowwise optimizing outputs. It does not assume a sign for the outputs or their thermal residual.

The lower source entropy is propagated through a new bound on each row's finite dual norm. The corresponding increase of its extrapolation radius is retained. No entropy decrement is applied directly to the global reserve bound.

## Definition and finite statement

Use the source, physical measure, reserve and attained profile from [weighted row cost](../output/weighted-row-cost.md) and [weighted rank cost](../output/weighted-rank-cost.md). Put
\[
a\ge100,\quad \kappa=\frac1{10},\quad \theta=\frac{18}{25},\quad
C=\frac a4,\quad L=\lfloor\theta a\rfloor,\quad N=L+1,
\]
\[
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
c_* =\frac{1249}{5000},\quad
A_*=2\pi(\sqrt\alpha+\sqrt{c_*}),\quad
s_*=2\pi(\sqrt{c_*}-\sqrt\alpha),\quad A=as_*.
\tag{1}
\]
For \(j=|J|/a\le\kappa\), define
\[
\alpha_j=\alpha+\frac54j^2,\quad v_j=v_++j^2,\quad
m_j=\frac{\alpha_j+v_j}{2},\quad h_j=\frac{v_j-\alpha_j}{2},
\quad I_J=(a\alpha_j,av_j).
\]
The nonzero-row reference measure is \(d\omega_J=dE/\sqrt{E^2-J^2}\). Let \(n_a\) be the actual continuous vacuum deletion, supported on \(|J|\le E\le\kappa a\), and let \(r_a\) be any of the attained profiles in weighted rank cost at this degree. On every nonzero source row, \(r_{a,J}\) is the ordinary row optimizer from weighted row cost. The scalar augmentation imposing \(g_C\) does not change these rows.

Set
\[
\mathcal F_a=\{J\in\mathbb Z:2a/25\le|J|\le a/10\},\quad
m_f=|\mathcal F_a|,
\]
\[
j_f=\frac2{25},\quad
S_{f,0}=\frac{4\pi\sqrt2}{5},\quad
R_f=\frac{1322+\sqrt{1689603}}{241},\quad
10<R_f<11.
\tag{2}
\]
There are only \(O(a)\) rows in \(\mathcal F_a\). Define the finite relative-cost bound
\[
\boxed{
\mathcal B_f(a)=
\frac{5280(127/100)^{10}}{\epsilon_0}
a^{12}(1+as_*)(1+6L^2)R_f^L
\exp\{a(S_{f,0}-A_*+s_*/R_f)\},
}
\tag{3}
\]
where \(\epsilon_0=(2^{20}66^6)^{-1}\) is the reserve constant.

Use the following exact window quantities from [weighted thermal dual](../output/weighted-thermal-dual.md), equations (11)–(12). With \(\lambda=\pi a\), put
\[
P_m(X)=X^{m/2}I_m(\lambda\sqrt X),\quad
Q_m(X)=X^{-m/2}I_m(\lambda\sqrt X),\quad
d_m=I_m(\lambda)-I_{m+1}(\lambda)>0,
\]
\[
\chi=\frac{4071}{10000},\quad
M_a=\frac{P_{32}(\chi)+Q_{33}(\chi)}{d_{32}}
+\frac{P_{33}(\chi)+Q_{34}(\chi)}{d_{33}},\qquad
D_a=\frac1{d_{32}}+\frac1{d_{33}}.
\tag{4}
\]
The entire P/Q series define these expressions at complex arguments. Their exponential rates are
\[
\lim a^{-1}\log M_a=B_6:=\pi(\sqrt\chi-1),\qquad
\lim a^{-1}\log D_a=-\pi.
\tag{5}
\]

**Finite bound.** The actual signed far-row residual
\[
\mathfrak d_f(a)=
\sum_{J\in\mathcal F_a}\int
v_{32,C}(E)[n_{a,J}(E)+r_{a,J}(E)]\,d\omega_J(E)
\]
satisfies
\[
|\mathfrak d_f(a)|\le F_{\rm src}+F_{\rm int}+F_{\rm sh}+F_{\rm cut},
\tag{6}
\]
where every quantity on the right is explicit:
\[
F_{\rm src}=
220(3/5)^{-17}a^2m_fD_a
\exp\{a[S_{f,0}+\pi\sqrt{3/5}]\},
\]
\[
F_{\rm int}=
3520a^2m_fM_a(R_f/6)^N
\exp\{aS_{f,0}+as_*(1/6+1/R_f)\},
\]
\[
F_{\rm sh}=\frac{24}{5}\epsilon_0m_fa^{-10}\mathcal B_f(a)
M_a6^{-N}\exp\{6a+as_*/6\},
\]
\[
F_{\rm cut}=\frac3{10}\epsilon_0m_fa^{-10}\mathcal B_f(a)
D_a e^{2\pi a}.
\tag{7}
\]
In particular, for the full-source benchmark rate
\[
S=\frac{4\pi}{\sqrt{10}}+\pi(\sqrt{3/5}-1),
\]
one has
\[
\boxed{
\limsup_{a\to\infty}a^{-1}\log|\mathfrak d_f(a)|
\le\frac{33146081}{11025000}
<\frac{301}{100}<S-\frac15.
}
\tag{8}
\]
As usual \(\log0=-\infty\). The finite bounds hold uniformly over all choices of the prior row optimizers and for all real \(a\ge100\); they do not require \(a\), \(a/10\), or \(2a/25\) to be integers.

## Actual row cost with its source entropy

Write \(\Sigma(x,j)=\sqrt{x+j}+\sqrt{x-j}\). The actual source bound from [spin shell cost](../output/spin-shell-cost.md), equation (11), is
\[
|n_{a,J}(E)|\le1100aE\exp\{2\pi a\Sigma(E/a,j)\}.
\tag{9}
\]
This includes the continued arithmetic source, rather than just its denominator-one term. Define the physical row extrapolation radius
\[
\rho_j(x)=
\frac{\alpha_j+v_j-2x+2\sqrt{(\alpha_j-x)(v_j-x)}}{v_j-\alpha_j},
\qquad R_j=\rho_j(\kappa).
\]
For every integer \(0\le d\le a\), the coupled phase
\[
\Phi_{d,j}(x)=2\pi\Sigma(x,j)+(d/a)\log\rho_j(x)+s_*/\rho_j(x)
\]
increases in x on the physical source interval. Its derivative exceeds \(29/3\), as in weighted row cost: \(2\pi\partial_x\Sigma\ge2\pi/\sqrt x>18\), while the subtracted contribution is at most \(25/3\). At \(x=\kappa\), with \(y=j^2\), the same note gives
\[
\frac d{dy}[2\pi\Sigma(\kappa,\sqrt y)]<-45,
\qquad 0<\frac d{dy}\log R_{\sqrt y}<20.
\]
Consequently \(\partial_y\Phi_{d,\sqrt y}(\kappa)<-25\). Since
\[
\alpha_{j_f}=\frac{2081}{10000},\quad
v_{j_f}=\frac{2563}{10000},\quad
\rho_{j_f}(\kappa)=R_f,\quad
2\pi\Sigma(\kappa,j_f)=S_{f,0},
\]
the retained far-row phase bound is
\[
\boxed{
e^{2\pi a\Sigma(x,j)}\rho_j(x)^d e^{as_*/\rho_j(x)}
\le e^{a(S_{f,0}+s_*/R_f)}R_f^d
\quad(j_f\le j\le x\le\kappa).
}
\tag{10}
\]
Continuity handles the spin edge. At \(j=\kappa\) the continuous source has zero mass.

For a physical polynomial p of degree at most L, let \(M(p)\) be its maximum after multiplication by \(e^{At}\) in the row coordinate \(E=a(m_j+h_jt)\). The weighted exterior inequality and (9)–(10) give
\[
\left|\int p\,n_{a,J}\,d\omega_J\right|
\le110a^2M(p)R_f^L e^{a(S_{f,0}+s_*/R_f)},
\tag{11}
\]
because \(\int_{|J|}^{\kappa a}E\,d\omega_J=\sqrt{\kappa^2a^2-J^2}\le\kappa a\). The common reserve chord and the weighted maximum-to-integral bound give
\[
M(p)\le
48(1+as_*)(1+6L^2)
\frac{(127a/100)^{10}}{\epsilon_0}e^{-A_*a}
\int_{I_J}H_{a,J}|p|\,d\omega_J.
\]
Their product is exactly (3). Taking the actual row dual supremum proves
\[
B_J\le\mathcal B_f(a),\qquad
|r_{a,J}|\le\mathcal B_f(a)H_{a,J}
\quad(J\in\mathcal F_a).
\tag{12}
\]
Thus the entropy improvement in the shell estimates follows from the defining optimization problem. The larger \(R_f\), rather than the scalar radius \(R_0\), remains in every bound.

## Four actual pairing terms

Let w be the entire interior continuation of \(v_{32,C}\), and let \(p_J\) be its physical degree-L weighted interpolation polynomial from weighted thermal dual, equations (5)–(9). The source is below C. Exact ordinary matching on each row yields
\[
\begin{aligned}
\mathfrak d_f={}&
\sum_{J\in\mathcal F_a}\int v_{32,C}n_{a,J}\,d\omega_J
-\sum_{J\in\mathcal F_a}\int p_Jn_{a,J}\,d\omega_J\\
&+\sum_{J\in\mathcal F_a}\int_{I_J}(w-p_J)r_{a,J}\,d\omega_J
+\sum_{J\in\mathcal F_a}\int_{I_J\cap\{E>C\}}(v_{32,C}-w)r_{a,J}\,d\omega_J.
\end{aligned}
\tag{13}
\]
The last term is the physical compact-seed cutoff defect and is retained.

For the first term, all far source energies have \(X=1-4E/a\in[3/5,17/25]\). The elementary bound \(I_m(t)\le e^t\) for nonnegative real t and integer m gives
\[
|v_{32,C}(E)|\le2(3/5)^{-17}D_a e^{\pi a\sqrt X}.
\]
The source-window phase increases in energy:
\[
\partial_x[2\pi\Sigma(x,j)+\pi\sqrt{1-4x}]
\ge2\pi[x^{-1/2}-(1-4x)^{-1/2}]>0
\quad(x\le1/10).
\]
At the source edge it decreases with j. Its maximum on the far rows is therefore \(S_{f,0}+\pi\sqrt{3/5}\). Multiplying (9), integrating \(E\,d\omega_J\), and counting the actual rows proves \(F_{\rm src}\) in (7). This absolute estimate does not need the source's signed saddle asymptotic.

For the second term, the exterior interpolation bound and (10) with \(d=N\le a\) give
\[
\left|\int p_Jn_{a,J}\,d\omega_J\right|
\le3520a^2M_a(R_f/6)^N
e^{aS_{f,0}+as_*(1/6+1/R_f)}.
\]
Summing proves \(F_{\rm int}\). The weighted interpolation nodes and bounds are valid for every \(a\ge100\) at the present degree, independently of the optimizer.

For the third term use
\[
|w-p_J|\le16M_a6^{-N}e^{A/6-At},\qquad
H_{a,J}(a(m_j+h_jt))e^{-At}
\le\epsilon_0a^{-10}e^{6a},
\]
the actual row bound (12), and \(\omega_J(I_J)<3/10\). This gives \(F_{\rm sh}\). Finally,
\[
|v_{32,C}-w|\le D_a,\qquad
H_{a,J}\le\epsilon_0a^{-10}e^{2\pi a}
\]
on the output shells, including the part above C. These imply \(F_{\rm cut}\). All estimates are on the complete physical rows and retain their reference measures.

## Strict rate comparison

Let
\[
b_f=S_{f,0}+\theta\log R_f+s_*/R_f-A_*,
\]
\[
T_f=S_{f,0}+B_6+\theta\log(R_f/6)
+s_*(1/R_f+1/6).
\]
The four rates in (7) are respectively bounded by
\[
S_{f,0}+\pi(\sqrt{3/5}-1),\qquad
T_f,\qquad T_f+6-A_*,\qquad b_f+\pi.
\tag{14}
\]
These keep both the actual far-row entropy and its changed extrapolation radius. The rational inequalities
\[
\sqrt2<\frac{99}{70},\quad
\sqrt{3/5}<\frac{31}{40},\quad
\sqrt\chi<\frac{16}{25},\quad
\log(R_f/6)<\frac{61}{100},\quad \log R_f<\frac{12}{5},
\]
\[
0<s_*<\frac13,\quad R_f>10,\quad
A_*>2\frac{157}{50}\frac{947}{1000},\quad
\frac{157}{50}<\pi<\frac{22}{7}
\]
give, in the same order, the strict upper bounds
\[
\frac{279243}{98000},\qquad
\frac{814088}{275625},\qquad
\frac{33146081}{11025000},\qquad
\frac{9235087}{3675000}.
\tag{15}
\]
Their maximum is below \(301/100\). Meanwhile
\[
\sqrt{1/10}>\frac{79}{250},\quad
\sqrt{3/5}>\frac{77}{100}
\quad\Longrightarrow\quad
S>\frac{81169}{25000}>\frac{301}{100}+\frac15.
\tag{16}
\]
The source term alone has the sharper exact entropy loss
\[
S-[S_{f,0}+\pi(\sqrt{3/5}-1)]
=4\pi\left(\frac1{\sqrt{10}}-\frac{\sqrt2}{5}\right)>\frac25.
\]
That full loss is not assigned to the shell terms: their increased radius has already been included in (14).

The finite arithmetic can be replayed without quadrature:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
from math import factorial
alpha, v, c, theta = F(2001,10000), F(2499,10000), F(1249,5000), F(18,25)
j = F(2,25)
af, vf = alpha+F(5,4)*j*j, v+j*j
assert af == F(2081,10000) and vf == F(2563,10000)
w = (af+vf-F(1,5))/(vf-af)
assert w == F(1322,241)
assert 1322**2-241**2 == 1689603
assert (F(10)+F(1,10))/2 < w < (F(11)+F(1,11))/2
assert F(99,70)**2 > 2
assert F(16,25)**2 > F(4071,10000)
assert sum((F(61,100)**k/factorial(k) for k in range(8)),F()) > F(11,6)
assert sum((F(12,5)**k/factorial(k) for k in range(14)),F()) > 11
assert F(4473,10000)**2 < alpha and F(4997,10000)**2 < c
assert F(31,40)**2 > F(3,5)
Sf0 = F(4,5)*F(22,7)*F(99,70)
Alo = 2*F(157,50)*F(947,1000)
source = Sf0-F(157,50)*F(9,40)
interp = Sf0-F(157,50)*F(9,25)+theta*F(61,100)+F(4,45)
shell = interp+6-Alo
cutoff = Sf0+theta*F(12,5)+F(1,30)-Alo+F(22,7)
assert source == F(279243,98000)
assert interp == F(814088,275625)
assert shell == F(33146081,11025000)
assert cutoff == F(9235087,3675000)
assert max(source,interp,shell,cutoff) == shell < F(301,100)
assert F(79,250)**2 < F(1,10) and F(77,100)**2 < F(3,5)
Slower = F(157,50)*(4*F(79,250)+F(77,100)-1)
assert Slower == F(81169,25000) > F(301,100)+F(1,5)
assert F(3162,10000)**2 < F(1,10) and F(14143,10000)**2 > 2
assert 12*(F(3162,10000)-F(14143,50000)) == F(5001,12500) > F(2,5)
assert 110*4*12 == 5280 and 110*32 == 3520 and 110*2 == 220
print('PASS: finite far-row constants and all four rates below S-1/5')
PY
```

The elementary bounds on \(\pi\), \(s_*\), the physical reserve and the source are the already certified bounds in the cited canonical notes. The replay checks the new endpoint radius, constants and strict comparisons.

## Scope and review

This is an upper bound for the direct actual input pairing on the stated far rows. It does not prove a sign or lower bound for the complete thermal residual, whose remaining input rows include the scalar row and \(0<|J|<2a/25\). It does not estimate a canonical inverse response or inverse energy, and gives no threshold, spectrum or \(\kappa\)-feasibility result. No source integral, optimizer coefficient or matrix was numerically evaluated.

The source-phase and spin-edge calculation was independently checked during derivation. An independent reviewer then read the complete equations (1)–(16) and their scope paragraphs and replayed the embedded Fraction certificate. The review passed without mathematical corrections. It checked the actual row dual norm and its finite constant, the retained extrapolation radius, all four pairing constants, degree N versus L, the physical measures and cutoff above C, uniformity over attained optimizer choices, and the strict rate comparison. A separate source-phase and arithmetic check also passed. The optional rational inequality used for the source term was made explicit after review; it was already present in the replay. Local links, control characters and whitespace were checked. No canonical file or integration document was modified.
