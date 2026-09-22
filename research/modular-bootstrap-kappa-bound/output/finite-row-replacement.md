# Finite row replacement of the ordinary shell profile

Date: 2026-09-23. This note extends [the angular scalar-replacement theorem](spin-shell-angular.md) to arbitrary replacements on any fixed finite set of spin rows. The other nonzero rows remain exactly their actual-source ordinary Legendre profiles. The exact annihilator of [finite spin energy](finite-spin-energy.md) removes every selected row, while the unchanged Legendre rows have exponentially smaller pairing than the signed vacuum deletion.

The same conclusion holds for a bounded number of selected rows with spin magnitudes \(o(\sqrt a)\). In both cases the actual inverse root-energy rate remains at least
\[
\Lambda_C=\frac{4\pi}{\sqrt{10}}+\pi\sqrt{\frac35}>2\pi+\frac1{10}.
\]
This is a restriction on the specified family of corrections and its energy budget. It is not a universal spectral exclusion or a necessary lower bound on a remote spatial output.

## Statement and physical normalization

Retain the canonical completion, positive invertible compression \(P_C\), shaped pure-cone geometry, symmetric polynomial kernel estimate and cumulative physical measure bound used in the two cited theorems. Fix
\[
\kappa=\frac1{10},\qquad B=\frac a5,\qquad C=\frac a4,\qquad
n_a=-\mathbf1_{0<E\le a/10}q_a^{\rm vac}.
\tag{1}
\]
The source is the actual all-spin vacuum deletion, with no added theta, marker or threshold atom. Pairings always use
\[
d\omega_0(E)=\frac{dE}{E},\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0).
\tag{2}
\]
A shaped integral includes its indicator in each integer-spin row.

Fix a nonnegative integer M and let
\[
\Sigma_a=\{0,\pm j_1(a),\ldots,\pm j_M(a)\},\qquad
j_l(a)\in\mathbb Z_{>0},\qquad
\max_l j_l(a)=o(\sqrt a).
\tag{3}
\]
When M is zero the maximum is zero. Fixed finite row sets are included by taking fixed labels; an asymmetric set of rows can be enlarged to its symmetric hull. The replacements themselves need not be even in spin.

Choose either of the following prescribed profiles, with one common integer degree L at each a.

* For the spin dependent profile, use the exact ordinary Legendre output of [spin shell cost](spin-shell-cost.md), equations (20)–(23), on every source row \(0<|J|\le a/10\), with
  \[
  I_{a,J}=(\alpha_j a,v_j a),\quad j=J/a,\qquad
  \alpha_j=\frac{2001}{10000}+\frac54j^2,\quad
  v_j=\frac{2499}{10000}+j^2,\qquad 0\le L\le\frac{7a}{10}.
  \tag{4}
  \]
* For the narrow profile, use the exact ordinary Legendre output of [row cost refinement](row-cost-refinement.md), equations (10)–(11), with
  \[
  I_a=(9a/40,6a/25),\qquad 0\le L\le a/2.
  \tag{5}
  \]

Write \(r_a^{\Sigma^c}\) for these prescribed nonzero rows after setting every row in \(\Sigma_a\) to zero. All other nonzero rows outside the source spin range vanish. Let \(s_a\) be an arbitrary real Hilbert numerator supported in \(\Omega_C\setminus\Omega_B\) and in \(\Sigma_a\). Define
\[
F_a=n_a+r_a^{\Sigma^c}+s_a,\qquad
\mathcal E_a=\langle F_a,P_C^{-1}F_a\rangle.
\tag{6}
\]
There is no size, reserve, moment or threshold condition on \(s_a\). In particular, it can include the old scalar polynomial row, its rank lift and any subsequent corrections on the selected rows.

**Theorem.** For every fixed M and every label sequence satisfying (3), there are constants \(c>0\), \(A\ge0\) and \(a_0\) such that
\[
\boxed{\sqrt{\mathcal E_a}\ge c\,a^{-A}e^{\Lambda_Ca}
\quad(a\ge a_0),\qquad
\liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal E_a}\ge\Lambda_C.}
\tag{7}
\]
The constants are independent of every replacement \(s_a\) and of L throughout its allowed range. For moving labels the starting scale may depend on their sequence. The proof supplies an exact witness \(U_a\) with
\[
\frac{\langle U_a,F_a\rangle}{\langle U_a,n_a\rangle}
=
\begin{cases}
1+O(e^{-a/25}),&\text{profile (4)},\\
1+O(e^{-a/4}),&\text{profile (5)}.
\end{cases}
\tag{8}
\]
Both errors are uniform over the same degree and replacement freedom. Unlike the particular fourth-derivative witness in the scalar-replacement theorem, the witness here has negative deletion pairing. Only its nonzero signed leading coefficient matters.

## Exact selected-row annihilator

Let \(\omega=2\pi\), use modular coordinates \(w=x+iy\), and set
\[
e=\partial_x,\qquad
f=SeS=(x^2-y^2)\partial_x+2xy\partial_y.
\]
Define
\[
p_a(t)=t\prod_{l=1}^M(t^2+\omega^2j_l(a)^2),\qquad
d=2M+1,\qquad m=d(2d+1),
\]
\[
q_a(t)=p_a(t)^{2d+1},\qquad
\mathcal P_a=q_a(e)p_a(f)+q_a(f)p_a(e),\qquad
D=m+d=2d(d+1).
\tag{9}
\]
This is the common-multiple construction of the finite-spin theorem, not multiplication of an existing modular null row by a polynomial in J. Its differential order is at most D. It commutes with S and is even under \(x\mapsto-x\).

The coefficients of \(p_a(f)\) have x degree at most \(2d\), so normal ordering gives
\[
q_a(e)p_a(f)
=\sum_{k=0}^{2d}\frac{(\operatorname{ad}_e)^kp_a(f)}{k!}
q_a^{(k)}(e).
\tag{10}
\]
Every \(q_a^{(k)}\), \(k\le2d\), is divisible by \(p_a\). Both terms of \(\mathcal P_a\) are therefore right multiples of \(p_a(e)\). For
\[
\chi_{E,J}(x,y)=\sqrt y\,e^{-\omega Ey+i\omega Jx}
\]
this proves \(\mathcal P_a\chi_{E,J}=0\) identically for \(J\in\Sigma_a\). Also \(\mathcal P_a1=\mathcal P_a\sqrt y=0\).

The conjugated operators are
\[
\widehat e=\partial_x+i\omega J,\qquad
\widehat f=(x^2-y^2)(\partial_x+i\omega J)
+2xy(\partial_y-\omega E)+x.
\]
They specify the row coefficients exactly by
\[
\frac{(\mathcal P_a\chi_{E,J})(0,y)}{\chi_{E,J}(0,y)}
=\sum_{h=0}^{2m}r_{a,h}(E,J)y^h.
\tag{11}
\]
Each coefficient is real, even in J, and polynomial of total degree at most D in E and J. Its joint degree in E, J and all selected labels is also at most D. Indeed a differential word of length \(\ell\) in (9) has label coefficient homogeneous of degree \(D-\ell\), while conjugation gives energy-spin degree at most \(\ell\). This observation will control the moving-label case without adding an exponential factor.

Choose the fixed integer Bessel order
\[
\nu=16(d+1)^2,\qquad H=2m,
\]
and let \(v=v_{\nu,C}\) be the normalized adjacent compact Bessel window from the finite-spin theorem. Define the exact physical row and its compact restriction by
\[
\boxed{\Psi_{a,J}(E)
=\sum_{h=0}^{H}r_{a,h}(E,J)(-\omega)^{-h}v^{(h)}(E),
\qquad U_a=\mathbf1_{\Omega_C}\Psi_a.}
\tag{12}
\]
Equations (9)–(12) are a finite prescription for every coefficient and derivative of the witness.

The finite-spin theorem, equations (12)–(14), proves for this exact order and row
\[
(I+\mathcal R)\Psi_a=0,\qquad
\Psi_{a,J}\equiv0\quad(J\in\Sigma_a),\qquad
0\le\langle U_a,P_CU_a\rangle
\le K a^b e^{-2\pi a}
\tag{13}
\]
for some fixed b and K. The proof takes the weighted odd-Laguerre limit at fixed a before the large-a limit. It retains every spin-opening singularity through the cumulative measure estimate and includes the scalar threshold and constant terms. Under (3), the selected labels cost only polynomial factors. In particular,
\[
\langle U_a,s_a\rangle=0
\tag{14}
\]
exactly, regardless of the size or energy dependence of the replacement.

## Signed actual-source coefficient

Put
\[
S_0=\frac{4\pi}{\sqrt{10}},\qquad
S=S_0+\pi\left(\sqrt{\frac35}-1\right),\qquad
\tau=\frac35,\quad y_*=\tau^{-1/2},\quad z=\sqrt6-1.
\]
The exact source asymptotic in the finite-spin theorem, equations (24)–(25), is
\[
\boxed{\langle U_a,n_a\rangle
=-\mathcal K_d\,a^{n+1/2}e^{Sa}(1+o(1)),
\qquad n=d(d+1),\quad \mathcal K_d>0.}
\tag{15}
\]
The coefficient can be recorded explicitly to make its signed noncancellation transparent. Set
\[
r=\frac{d-1}{2},\quad s_*=\frac{m-1}{2}=4r^2+5r+1,\quad
\sigma^2=\frac{\kappa^{3/2}}{\pi},\quad A_*=2\pi\kappa^{3/2},
\]
\[
P_{r,s_*}(w)
=\sum_{j=0}^r
\frac{(-1)^{r-j}2^{2j+1}w^j}
{(s_*-j)!(2j+1)!(r-j)!},
\]
\[
\mathcal T_d=m!d!A_*^n
\left[y_*^{2d}z^{r+1}P_{r,s_*}(z)
+y_*^{2m}z^{s_*}P_{r,s_*}(1/z)\right].
\tag{16}
\]
Both z and \(1/z\) lie in \([1/4,4]\). For \(r\ge1\) the descending magnitudes of the summands obey
\[
\frac{T_{j-1}}{T_j}
=\frac{j(2j+1)}
{2w(s_*-j+1)(r-j+1)}<\frac1{4w}\le1.
\]
Their signs alternate starting from a positive leading term, so \(P_{r,s_*}(w)>0\) for \(w\ge1/4\). At r = 0 this polynomial is 2. Hence \(\mathcal T_d>0\). With
\[
B_\kappa=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2,\qquad
\rho=2\pi(\kappa^{-1/2}-\tau^{-1/2})>0,
\]
\[
A_\nu=\pi\tau^{-1/4}G_\nu(\tau)>0,\qquad
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2},
\]
the constant in (15) is
\[
\mathcal K_d=
\frac{A_\nu B_\kappa}{\kappa\rho}
\sqrt{2\pi\sigma^2}\,\mathcal T_d.
\tag{17}
\]

This is the signed all-spin Gaussian result, not a pointwise positivity argument for \(\Psi\) or the full vacuum source. The endpoint scale is \(E=\kappa a-s\), \(J=\sqrt a\,t\). On that scale,
\[
a^{-d/2}p_a(\sqrt a\,Z)
=Z\prod_l\left(Z^2+\omega^2j_l(a)^2/a\right)\longrightarrow Z^d.
\]
The finite-spin proof computes the Gaussian spin average of the leading operator and obtains (16), including the energy variation under the f flow. Its reference density contributes \(a^{-1}\), its spin Riemann sum contributes \(\sqrt a\), and the window contributes a. The resulting power is precisely \(a^{n+1/2}\). The exact vacuum remainder has strictly smaller exponential rate. All these conclusions already hold under (3), by coefficientwise convergence and Gaussian domination; a finite collection of source rows has not been removed by an unsigned approximation.

## Entire row bound and physical cutoff

For \(\lambda=\pi a\) and \(X=1-4E/a\), define the entire functions
\[
P_k(X)=X^{k/2}I_k(\lambda\sqrt X),\qquad
Q_k(X)=X^{-k/2}I_k(\lambda\sqrt X),\qquad
d_k=I_k(\lambda)-I_{k+1}(\lambda)>0.
\]
Here P and Q are defined by their convergent power series at all complex X; they are distinct from the Legendre polynomial below. The entire continuation of the interior window is
\[
w(E)=\frac{P_\nu(X)-Q_{\nu+1}(X)}{d_\nu}
-\frac{P_{\nu+1}(X)-Q_{\nu+2}(X)}{d_{\nu+1}}.
\tag{18}
\]
It agrees with v for \(E\le C\). For integers \(k\ge h\), the exact series identities give
\[
\partial_E^hP_k=(-\omega)^hP_{k-h},\qquad
\partial_E^hQ_k=(-\omega)^hQ_{k+h}.
\tag{19}
\]
All required orders remain nonnegative, since
\[
\nu-H=12d^2+30d+16>0.
\tag{20}
\]
Define
\[
W_{a,J}(E)=\sum_{h=0}^{H}r_{a,h}(E,J)(-\omega)^{-h}w^{(h)}(E).
\tag{21}
\]
This is entire in E and agrees with the physical row below C. No asymptotic remainder has been differentiated.

For profile (4), on the row ellipse of parameter 6 write
\[
E=a(m_j+h_jt),\quad
m_j=(\alpha_j+v_j)/2,\quad h_j=(v_j-\alpha_j)/2,\quad
t=(\zeta+\zeta^{-1})/2,\quad|\zeta|=6.
\]
Then
\[
X=\left(\frac1{10}-\frac92j^2\right)
-\left(\frac{249}{2500}-\frac12j^2\right)t,\qquad
|X|\le\chi=\frac{4071}{10000},\qquad |E|<a/3.
\tag{22}
\]
The two displayed coefficients of 1 and t are positive for \(|j|\le1/10\); using \(|t|\le37/12\) even gives
\(|X|\le4071/10000-(145/24)j^2\).

For profile (5), the corresponding parametrization gives
\[
E/a=93/400+(3/400)t,\qquad
X=7/100-(3/100)t,\qquad
|X|\le\chi_{\rm nar}=\frac{13}{80},\quad |E|\le93a/320.
\tag{23}
\]
Positivity of the fixed-order entire series bounds their modulus by the value at \(\chi\), or at \(\chi_{\rm nar}\). Every numerator is at most a fixed constant times \(e^{\pi a\sqrt\chi}\), and
\(d_\nu,d_{\nu+1}\asymp a^{-3/2}e^{\pi a}\).
The joint coefficient degree proved after (11), with \(|J|\le a/10\) and eventually \(|j_l(a)|\le\sqrt a\le a\), gives
\[
\boxed{\sup_{J,|\zeta|=6}|W_{a,J}(E)|
\le M_a(\chi):=K a^{D+3/2}e^{\pi a(\sqrt\chi-1)}.}
\tag{24}
\]
The same statement holds with \(\chi_{\rm nar}\). The exponent D is coarse but fixed; no degree or spin limit is taken inside an uncontrolled derivative constant.

For spin dependent shells only, a part of the support can lie above C. The physical defect there is exactly
\[
(v-w)^{(h)}(E)=(-\omega)^h
\left[-\frac{P_{\nu-h}(X)}{d_\nu}
+\frac{P_{\nu+1-h}(X)}{d_{\nu+1}}\right],
\quad 0\le h\le H.
\tag{25}
\]
On those real shells, \(-99/2500\le X<0\), and for integer \(k\ge0\)
\[
P_k(X)=(-1)^k|X|^{k/2}J_k(\lambda\sqrt{|X|}).
\]
The bound \(|J_k|\le1\) therefore yields
\[
|\Psi_{a,J}-W_{a,J}|
\le K a^{D+3/2}e^{-\pi a}.
\tag{26}
\]
Below C the defect vanishes. The compact seeds vanish to orders \(\nu,\nu+1\), and (20) ensures continuous derivatives through H with no cutoff distribution. Every narrow shell lies below C, so its defect is identically zero.

## Exact pairing with the retained rows

Let \(\Pi_{J,L}\) be the Lebesgue polynomial projection onto degree at most L on the prescribed interval. Its density is exactly the one used in the cost construction:
\[
r_{a,J}(E)\,d\omega_J(E)=f_{a,J}(E)\,dE.
\]
Consequently the actual signed numerator has the exact finite projection identity
\[
\langle U_a,F_a\rangle
=\sum_{\substack{0<|J|\le a/10\\J\notin\Sigma_a}}
\int_{|J|}^{a/10}
\left[\Psi_{a,J}(F)-(\Pi_{J,L}\Psi_{a,J})(F)\right]
n_{a,J}(F)\,d\omega_J(F).
\tag{27}
\]
The physical row is projected here, and \(\Psi_{a,J}=0\) on every omitted row. This accounts for all the source as well as the arbitrary replacement. The physical reference density has not been replaced by Lebesgue measure in the source integral.

For the entire row W, define its Legendre coefficient
\[
b_{J,k}=\frac{2k+1}{2}\int_{-1}^1
W_{a,J}(a(m_j+h_jt))P_k^{\rm Leg}(t)\,dt.
\]
The ellipse estimate (24), Cauchy's bound for the Chebyshev coefficients and Legendre orthogonality imply
\[
|b_{J,k}|\le8(k+1)M_a(\chi)6^{-k}\quad(k\ge0).
\tag{28}
\]
One can see the uniform constant directly: the degree-\((k-1)\) Chebyshev truncation has error at most
\(2M_a\sum_{\ell\ge k}6^{-\ell}=(12/5)M_a6^{-k}\);
subtracting that polynomial in the integral gives (28). The \(k=0\) bound follows from \(|b_{J,0}|\le M_a\). This only estimates finitely many coefficients of a projection; it does not evaluate an infinite Legendre expansion at source points outside the ellipse.

Put
\[
R=\frac{1250+\sqrt{1500499}}{249},\qquad
R_E=\frac{53+20\sqrt7}{3}.
\]
The exact actual-source coefficients in the cost theorems obey
\[
\mu_{J,k}=\int_{|J|}^{a/10}
P_k^{\rm Leg}\!\left(\frac{F/a-m_j}{h_j}\right)
n_{a,J}(F)\,d\omega_J(F),\qquad
|\mu_{J,k}|\le110a^2e^{S_0a}R^k
\tag{29}
\]
through the spin dependent degree cap. For narrow shells the same estimate holds with the narrow midpoint and halfwidth and with \(R_E^k\). Their proofs already integrate the actual source against the singular physical measure.

Finite Lebesgue reproduction now gives, without an approximation,
\[
\langle W_a,r_a^{\Sigma^c}\rangle
=-\sum_{\substack{0<|J|\le a/10\\J\notin\Sigma_a}}
\sum_{k=0}^Lb_{J,k}\mu_{J,k}.
\]
There are at most a such rows for \(a\ge100\), and both \(R/6\) and \(R_E/6\) exceed one. Therefore
\[
\boxed{|\langle W_a,r_a^{\Sigma^c}\rangle|
\le880a^3(L+1)^2M_a(\chi)(R/6)^Le^{S_0a}.}
\tag{30}
\]
Use \(\chi_{\rm nar},R_E\) for the narrow family. Omitting the selected rows only reduces this absolute estimate; no constant depends on which selected output amplitudes have been chosen.

The canonical spin dependent density estimate and total shell measure bound are
\[
\|r_a^{\Sigma^c}\|_\infty
\le660a^2(L+1)^2R^Le^{S_0a},\qquad
\sum_J\omega_J(I_{a,J})\le a.
\]
Together with (26) they control the full physical cutoff contribution:
\[
|\langle\Psi_a-W_a,r_a^{\Sigma^c}\rangle|
\le\operatorname{poly}(a)e^{T_{\rm cut}a},
\quad T_{\rm cut}=S_0+\frac7{10}\log R-\pi.
\tag{31}
\]
All bounds are uniform over L in (4). The corresponding term is zero for (5).

## Strict gap and inverse energy

The rates in (30) at the maximal degrees are
\[
T=S_0+\pi(\sqrt\chi-1)+\frac7{10}\log(R/6),\qquad
T_{\rm nar}=S_0+\pi(\sqrt{13/80}-1)+\frac12\log(R_E/6).
\]
The exact comparisons from [spin shell thermal](spin-shell-thermal.md), equations (22)–(23) and (N9), give
\[
S-T>\frac{221}{5000}>\frac1{25},\qquad
S-T_{\rm cut}>\frac{8099}{10000}>\frac1{25},\qquad
S-T_{\rm nar}>\frac{132941}{500000}>\frac14.
\tag{32}
\]
These numerical inequalities concern fixed constants, not large-order approximations. For lower degrees the positive bases in (30)–(31) and the factors \((L+1)^2\) are bounded by their cap values. Every extra witness factor is only polynomial in a. The strict gaps thus absorb them uniformly.

Combining (14), (15), (30)–(32) proves (8). In particular its signed leading term is
\[
\langle U_a,F_a\rangle
=-\mathcal K_d a^{n+1/2}e^{Sa}(1+o(1))<0
\tag{33}
\]
for sufficiently large a, independently of L and \(s_a\). The selected labels affect neither this leading coefficient nor its sign under (3).

Finally the positive compression gives
\[
|\langle U_a,F_a\rangle|^2
\le\langle U_a,P_CU_a\rangle\,\mathcal E_a.
\]
The numerator in (33) is bounded below in magnitude by
\((\mathcal K_d/2)a^{n+1/2}e^{Sa}\), while (13) has square root at most
\(K^{1/2}a^{b/2}e^{-\pi a}\).
Their ratio proves (7), with a nonnegative exponent A chosen at least \(b/2-n-1/2\), because
\[
S+\pi=\Lambda_C.
\tag{34}
\]
The constants can be shared across the two shell families by taking a smaller c and a larger starting scale. For moving labels, (3) supplies the required eventual polynomial bounds and the inherited source convergence. No uniform starting scale over all unquantified \(o(\sqrt a)\) sequences is asserted.

## Consequence for a correction on the first two spinning rows

If the freely changed rows are \(0,\pm1,\pm2\), take
\[
p(t)=t(t^2+\omega^2)(t^2+4\omega^2),\quad
d=5,\quad m=55,\quad D=60,\quad
q=p^{11},\quad \nu=576,\quad H=110.
\tag{35}
\]
Equations (11)–(12) then give a concrete finite witness involving derivatives through order 110, annihilating all five rows exactly. Its source asymptotic is
\(-\mathcal K_5a^{61/2}e^{Sa}(1+o(1))\), with \(\mathcal K_5>0\) given by (16)–(17). All the bounds above apply at this fixed order.

Thus changing those rows can cancel the particular order-64 angular pairing without canceling this witness. Even preserving every thermal row identity, or imposing further scalar and threshold equations, cannot change the energy lower bound while the other nonzero ordinary rows remain prescribed. This does not forbid changes on more spin rows or a spatial argument that succeeds despite the larger energy.

More generally, within this class with a bounded number of replacement rows, any family achieving the full asymptotic cap \(\limsup_{a\to\infty}a^{-1}\log\sqrt{\mathcal E_a}\le2\pi\) must have the maximum replacement spin divided by \(\sqrt a\) bounded away from zero along the full large-a limit. Otherwise a subsequence with that ratio tending to zero would satisfy the same proof. No numerical positive constant is obtained, and no conclusion is asserted for a number of replaced rows growing with a.

## Review status

The extension of the fixed-order Bessel identities through H, the absence of cutoff distributions, and the joint coefficient-degree bound for moving labels were independently checked before this draft. Full independent read-only review of the written proof passed: it checked the exact physical projection sign, selected-row annihilation, signed source coefficient and power, moving-label scope, strict exponential gaps, degree uniformity and energy Cauchy–Schwarz direction. The concluding necessary spin-scale condition is explicitly stated for a limsup energy cap. Exact fraction arithmetic also reproduced the ellipse constants, the three inherited gap comparisons and the five-row witness parameters. The source coefficient, null closure and all-spin witness energy are the exact inherited theorem cited above. No numerical matrix fit, field pilot or source quadrature is used.
