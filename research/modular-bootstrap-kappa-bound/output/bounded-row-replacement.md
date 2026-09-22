# Bounded row replacement at arbitrary spin scale

Date: 2026-09-23. The [finite row replacement theorem](finite-row-replacement.md) assumed that the selected spins were \(o(\sqrt a)\). At the critical scale \(J\sim\lambda\sqrt a\), its Gaussian coefficient retains the scaled labels and need not have the previously established sign. This note computes that coefficient and proves that it is never the zero polynomial in the endpoint parameter of the compact window.

A normalization compactifies all label scales, including spins much larger than \(\sqrt a\). A finite menu of nearby compact windows then proves the same lower inverse-energy rate for every bounded number of replacement rows, with no restriction on their spin magnitudes. The result concerns the actual energy of the specified ordinary profile outside those rows. It does not make an energy budget necessary for every spatial estimate or exclude admissible spectra.

## Family and conclusion

Use the canonical completion, physical reference measure, positive invertible compression and actual-source conventions of the finite row theorem. Fix
\[
\kappa=\frac1{10},\qquad B=\frac a5,\qquad C=\frac a4,\qquad
n_a=-\mathbf1_{0<E\le a/10}q_a^{\rm vac},
\]
\[
\Lambda_C=\frac{4\pi}{\sqrt{10}}+\pi\sqrt{\frac35}>2\pi+\frac1{10}.
\tag{1}
\]
Thus the Hilbert measure is \(dE/E\) on the scalar row and
\(dE/\sqrt{E^2-J^2}\) on a nonzero row; shaped integrals include the rowwise indicator.

Fix an integer \(M\ge0\). At every a choose arbitrary positive integer labels
\[
j_1(a),\ldots,j_M(a),\qquad
\Sigma_a=\{0,\pm j_1(a),\ldots,\pm j_M(a)\}.
\tag{2}
\]
There is no bound on \(j_l(a)/\sqrt a\), no convergence assumption and no parity requirement on the replacement. Repeated labels are permitted. An asymmetric set of changed rows is covered by its symmetric hull.

On all nonselected source rows \(0<|J|\le a/10\), keep exactly one of the following actual-source ordinary Legendre profiles.

* The spin dependent interval and degree range are
  \[
  I_{a,J}=(\alpha_j a,v_j a),\quad j=J/a,\qquad
  \alpha_j=\frac{2001}{10000}+\frac54j^2,\quad
  v_j=\frac{2499}{10000}+j^2,\qquad 0\le L\le7a/10.
  \tag{3}
  \]
  These are the ordinary rows in [spin shell cost](spin-shell-cost.md), equations (20)–(23).
* The narrow interval and degree range are
  \[
  I_a=(9a/40,6a/25),\qquad 0\le L\le a/2,
  \tag{4}
  \]
  with the ordinary rows in [row cost refinement](row-cost-refinement.md), equations (10)–(11).

Write \(r_a^{\Sigma^c}\) for the retained rows; all other nonselected nonzero rows vanish. Let \(s_a\) be an arbitrary real Hilbert numerator supported in \(\Omega_C\setminus\Omega_B\) and in \(\Sigma_a\), and put
\[
F_a=n_a+r_a^{\Sigma^c}+s_a,\qquad
\mathcal E_a=\langle F_a,P_C^{-1}F_a\rangle.
\tag{5}
\]
No amplitude, reserve, moment or threshold bound is imposed on \(s_a\).

**Theorem.** For every fixed M and every \(\varepsilon>0\), there are constants \(c_\varepsilon>0\), \(A_\varepsilon\ge0\) and \(a_\varepsilon\), independent of all labels, all replacements and every allowed L, such that
\[
\boxed{
\sqrt{\mathcal E_a}\ge
c_\varepsilon a^{-A_\varepsilon}
e^{(\Lambda_C-\varepsilon)a}\quad(a\ge a_\varepsilon).
}
\tag{6}
\]
Consequently every such family satisfies
\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{\mathcal E_a}
\ge\Lambda_C.}
\tag{7}
\]
The theorem proves the exponential rate. A polynomial-prefactor bound with the exact exponent \(\Lambda_C\) is not asserted here. There is no assumption that the Gaussian coefficient at the original cutoff \(a/4\) is nonzero.

## Exact normalized annihilator

Let \(\omega=2\pi\), and retain the modularly conjugate derivatives
\[
e=\partial_x,\qquad
f=SeS=(x^2-y^2)\partial_x+2xy\partial_y.
\]
Set
\[
d=2M+1,\qquad m=d(2d+1),\qquad D=m+d,\qquad
\nu=16(d+1)^2,\qquad H=2m.
\tag{8}
\]
For each actual label define
\[
u_l=\frac{a}{a+\omega^2j_l(a)^2}\in(0,1),\qquad
P_u(Z)=Z\prod_{l=1}^M[u_lZ^2+(1-u_l)],\qquad
Q_u(Z)=P_u(Z)^{2d+1}.
\tag{9}
\]
The formulas extend continuously to the compact cube \(u\in[0,1]^M\). Every \(P_u\) is a nonzero odd polynomial of degree at most d, since
\[
P_u(1)=1.
\tag{10}
\]
Its coefficients are nonnegative and sum to one. The same is true of \(Q_u\), whose degree is at most m.

Use the finite differential operator
\[
\boxed{\mathcal A_{a,u}
=Q_u(e/\sqrt a)P_u(f/\sqrt a)
+Q_u(f/\sqrt a)P_u(e/\sqrt a).}
\tag{11}
\]
For actual labels this is an exact positive scalar multiple of the common-multiple annihilator in [finite spin energy](finite-spin-energy.md), equations (6)–(12). Indeed, with
\[
p_a(t)=t\prod_l(t^2+\omega^2j_l(a)^2),\qquad
q_a=p_a^{2d+1},\qquad
L_a=\prod_l(1+\omega^2j_l(a)^2/a),
\]
one has
\[
P_u(t/\sqrt a)=a^{-d/2}L_a^{-1}p_a(t),
\]
\[
\boxed{\mathcal A_{a,u}
=a^{-D/2}L_a^{-(2d+2)}
[q_a(e)p_a(f)+q_a(f)p_a(e)].}
\tag{12}
\]
Thus it commutes with S, is even in x, annihilates \(1,\sqrt y\), and annihilates the full character
\(\chi_{E,J}(x,y)=\sqrt y\,e^{-\omega Ey+i\omega Jx}\)
identically whenever \(J\in\Sigma_a\). This is exact selected-row annihilation; the size of the scalar multiplier in (12) is not estimated separately.

For the remainder of the proof use the bounded-coefficient representation (11). Conjugation gives
\[
\widehat e=\partial_x+i\omega J,\qquad
\widehat f=(x^2-y^2)(\partial_x+i\omega J)
+2xy(\partial_y-\omega E)+x.
\]
Define the row coefficients by
\[
\frac{(\mathcal A_{a,u}\chi_{E,J})(0,y)}
{\chi_{E,J}(0,y)}
=\sum_{h=0}^{H}\widehat r_{a,u,h}(E,J)y^h.
\tag{13}
\]
A word of length \(\ell\le D\) carries \(a^{-\ell/2}\), and its coefficients have energy-spin degree at most \(\ell\). All coefficients before this factor are uniformly bounded on the closed u-cube. Consequently
\[
|\widehat r_{a,u,h}(E,J)|
\le K_M\sum_{\ell=0}^{D}a^{-\ell/2}(1+E+|J|)^\ell.
\tag{14}
\]
This estimate contains no growing label constant, even if \(j_l(a)/\sqrt a\) tends to infinity.

For a compact window with cutoff \(C'=\gamma a\), put
\[
\Psi_{a,u,\gamma,J}(E)
=\sum_{h=0}^{H}\widehat r_{a,u,h}(E,J)
(-\omega)^{-h}v_{\nu,\gamma a}^{(h)}(E),\qquad
U_{a,u,\gamma}=\mathbf1_{\Omega_C}\Psi_{a,u,\gamma}.
\tag{15}
\]
The fixed-order Laguerre closure of the finite-spin theorem applies, with the limit taken at fixed a. In particular,
\[
(I+\mathcal R)\Psi_{a,u,\gamma}=0,\qquad
\Psi_{a,u,\gamma,J}\equiv0\quad(J\in\Sigma_a),
\qquad \langle U_{a,u,\gamma},s_a\rangle=0.
\tag{16}
\]
The selected-row assertions refer to the actual parameters (9). General cube points will be used only in a compactness argument for the source coefficients and bounds.

## Critical Gaussian coefficient

Write
\[
\sigma^2=\kappa^{3/2}/\pi,\qquad
A=2\pi\kappa^{3/2},\qquad c=\kappa^{-1/2}.
\]
At the source endpoint use \(E=\kappa a-s\), \(J=\sqrt a\,t\) and \(x=X/\sqrt a\). The leading conjugated operators are
\[
\mathsf e=\partial_X+i\omega t,\qquad
\mathsf f=-y^2(\partial_X+i\omega t)-2\omega\kappa yX.
\tag{17}
\]
The source spin variable has limiting law \(t\sim N(0,\sigma^2)\). For a general odd polynomial P and \(Q=P^{2d+1}\), the required signed Gaussian coefficient is
\[
\Gamma_P(y)=
\mathbb E_t\left[
\bigl(Q(\mathsf e)P(\mathsf f)+Q(\mathsf f)P(\mathsf e)\bigr)1
\right]_{X=0}.
\tag{18}
\]
This retains every scaled label through P.

For an explicit finite formula, define
\[
\mathcal Q_1(V,T;y)
=-AV^2-2A(cy-y^2)VT+A(cy^3-y^4)T^2,
\]
\[
\mathcal Q_2(V,T;y)
=-AV^2+2Ay^2VT+A(cy^3-y^4)T^2.
\]
Then
\[
\boxed{
\Gamma_P(y)=
\left[Q(\partial_V)P(\partial_T)e^{\mathcal Q_1}\right]_{V=T=0}
+
\left[P(\partial_V)Q(\partial_T)e^{\mathcal Q_2}\right]_{V=T=0}.
}
\tag{19}
\]
Only finitely many Gaussian coefficients occur. To derive the formula, the exact flow of \(\mathsf f\) is
\[
(e^{T\mathsf f}g)(X)=
e^{-i\omega t y^2T-2\omega\kappa yXT+\omega\kappa y^3T^2}
g(X-y^2T).
\]
Apply \(e^{V\mathsf e}\) before or after this flow and average
\(e^{i\omega t(V-y^2T)}\). The Gaussian factor is
\(e^{-A(V-y^2T)^2}\), and \(Ac=\omega\kappa\), giving the two displayed quadratics.

If \(j_l(a)/\sqrt a\to\lambda_l<\infty\), the unnormalized critical polynomial is
\[
P_\lambda(Z)=Z\prod_l(Z^2+\omega^2\lambda_l^2).
\tag{20}
\]
The original unnormalized witness has Gaussian coefficient
\(\Gamma_{P_\lambda}(y)\), not the monomial coefficient obtained by setting every \(\lambda_l=0\). With
\(u_l=(1+\omega^2\lambda_l^2)^{-1}\),
\[
\Gamma_{P_\lambda}(y)
=\left[\prod_l(1+\omega^2\lambda_l^2)\right]^{2d+2}
\Gamma_{P_u}(y).
\tag{21}
\]
Equations (19)–(21) give the requested scaled-label coefficient without asserting its sign or nonvanishing at one prescribed y.

## Nonidentity at every compactified label tuple

For every cube point, \(\Gamma_{P_u}\) is a real polynomial of degree at most \(2m\), and it is not identically zero. Here is a direct proof that includes every degree-drop boundary.

Write
\[
P=P_u,\quad Q=P^{2d+1}=\sum_jq_jZ^j,\qquad
B_P(s)=\left[P(\partial_V)e^{-AV^2+sV}\right]_{V=0}
=\sum_k\beta_ks^k.
\tag{22}
\]
The map from P to \(B_P\) is triangular with nonzero diagonal. Hence \(B_P\) is a nonzero odd polynomial, of the same degree as P and therefore of degree at most d. Let \(k_0\) be its smallest nonzero degree, and \(j_0\) the smallest nonzero degree of Q. Then
\[
1\le k_0\le d,\qquad j_0\ge2d+1,
\tag{23}
\]
and both are odd.

In the first summand of (19), every power of T costs at most two powers of y: the mixed coefficient has degree two and the \(T^2\) coefficient has degree four. Since P differentiates in T through degree at most d, this entire first summand has y degree at most \(2d\).

The second summand is
\[
\sum_j q_jj!\,[T^j]\,
e^{A(cy^3-y^4)T^2}B_P(2Ay^2T).
\tag{24}
\]
For a pair \((j,k)\), its lowest y power is
\[
2k+\frac32(j-k)=\frac{3j+k}{2},
\]
arising from
\(y^{2k}[y^3(c-y)]^{(j-k)/2}\).
The unique smallest such power comes from \((j_0,k_0)\). Its coefficient is
\[
\boxed{
q_{j_0}j_0!\,\beta_{k_0}(2A)^{k_0}
\frac{(Ac)^{(j_0-k_0)/2}}{((j_0-k_0)/2)!}\ne0.
}
\tag{25}
\]
All contributions of (24) have y power at least
\[
(3j_0+k_0)/2\ge3d+2>2d.
\]
Thus the first summand cannot cancel the unique lowest nonzero coefficient of the second. The maximum degree of a term in (24) is \(2j\le2m\), proving
\[
\boxed{\Gamma_{P_u}\not\equiv0,\qquad
\deg\Gamma_{P_u}\le2m
\quad\text{for every }u\in[0,1]^M.}
\tag{26}
\]
The expansion in powers near \(y=0\) is used only to prove polynomial nonidentity. All physical cutoffs below remain near \(\gamma=1/4\).

## Uniform signed source expansion

Take
\[
\frac6{25}\le\gamma\le\frac14,\qquad
\tau_\gamma=1-\kappa/\gamma,\qquad
y_\gamma=\tau_\gamma^{-1/2},
\]
\[
S_\gamma=4\pi\left[\sqrt\kappa+
\sqrt{\gamma(\gamma-\kappa)}-\gamma\right].
\tag{27}
\]
The source endpoint is strictly dominant throughout this interval, since
\(\kappa<\gamma/(1+\gamma)\). Set
\[
B_\kappa=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2,\qquad
\rho_\gamma=2\pi(\kappa^{-1/2}-y_\gamma)>0,
\]
\[
A_{\nu,\gamma}=4\pi\gamma\,\tau_\gamma^{-1/4}G_\nu(\tau_\gamma)>0,
\qquad
C_\gamma=\frac{A_{\nu,\gamma}B_\kappa}{\kappa\rho_\gamma}
\sqrt{2\pi\sigma^2}>0.
\tag{28}
\]
Here \(G_\nu\) is the fixed-order adjacent-window amplitude in the finite row theorem, equation (17). The signed source asymptotic is
\[
\boxed{
\langle U_{a,u,\gamma},n_a\rangle
=-C_\gamma\sqrt a\,e^{S_\gamma a}
\left[\Gamma_{P_u}(y_\gamma)+o(1)\right].
}
\tag{29}
\]
For every fixed finite menu of cutoffs, the additive \(o(1)\) is uniform over the entire u-cube. It is not a relative error at a zero of \(\Gamma\).

To verify this uniformity, at \(E=a\xi\) the conjugated normalized operators have the exact expansion
\[
\widehat e/\sqrt a=\partial_X+i\omega t,
\]
\[
\widehat f/\sqrt a
=-y^2(\partial_X+i\omega t)-2\omega\xi yX
+a^{-1}[X^2(\partial_X+i\omega t)+2Xy\partial_y+X].
\tag{30}
\]
Every polynomial word is of fixed length at most D and has uniformly bounded u-coefficients. On compact endpoint sets \(\xi=\kappa-s/a\), its leading part is (17), with a uniformly vanishing error. The fixed Bessel derivative ratios are evaluated at \(y_\gamma\), exactly as in the canonical signed source proof. The actual reference density contributes \(a^{-1}\), the window contributes a and the spin Riemann sum contributes \(\sqrt a\). Unlike the unnormalized operator, (11) contributes no additional power of a, which explains \(\sqrt a\) in (29).

The canonical Gaussian domination by a fixed polynomial in t times \(e^{-c_0(s+t^2)}\) remains uniform: (30) is a finite expansion and the coefficient set is compact. The complements of the endpoint region and the actual vacuum remainder have strictly smaller phase, as in [finite spin energy](finite-spin-energy.md), equations (24)–(25a). The coarse bound (14) adds only a polynomial factor on those complements. This proves (29) uniformly, including parameter values at which its leading coefficient vanishes. The argument retains the signed integer-spin sum and the actual vacuum remainder.

## Nearby cutoff and retained-row bound

The compression remains \(P_C\), with \(C=a/4\); only the witness cutoff is \(C'=\gamma a\). Since
\(\Omega_C^c\subset\{E>C\}\subset\{E\ge C'\}\),
the exterior of this compression lies in the Bessel tail of every chosen window. The exact null identity and the inherited all-spin kernel and cumulative measure bounds give
\[
\boxed{
0\le\langle U_{a,u,\gamma},P_CU_{a,u,\gamma}\rangle
\le K a^b e^{-8\pi\gamma a}.
}
\tag{31}
\]
For a finite cutoff menu, K and b can be chosen independent of u and all labels. Indeed (14) is bounded by a fixed polynomial in E on the pure cone for \(a\ge1\), and the fixed order \(\nu\) leaves the same sufficient exterior decay as in the finite-spin theorem. No bound on the unnormalized label coefficients is used.

For completeness the retained-row estimate also persists uniformly on the whole cutoff interval. Set
\[
\lambda=4\pi\gamma a,\qquad X'=1-E/(\gamma a),
\]
and use the entire P and Q series of the finite row theorem with this \(\lambda,X'\). Their derivative identities still have factor \((-\omega)^h\), since \(\lambda/(2\gamma a)=\omega\). The smallest P order is
\[
\nu-H=12d^2+30d+16>0.
\]
The entire normalized row, denoted \(W_{a,u,\gamma,J}\), is obtained from (15) by replacing the physical window with its entire interior continuation.

On the parameter-6 row ellipse the exact bounds are
\[
|X'|\le\chi_{\rm sp}(\gamma)
=1-\frac{5929}{40000\gamma}
\quad\text{for (3)},\qquad
|X'|\le\chi_{\rm nar}(\gamma)
=1-\frac{67}{320\gamma}
\quad\text{for (4)}.
\tag{32}
\]
Both belong to \((0,1)\) for \(\gamma\in[6/25,1/4]\). To check the first, the ellipse has \(|t|\le37/12\) and
\[
m_j-\frac{37}{12}h_j
=\frac{5929}{40000}+\frac{145}{96}j^2,
\qquad m_j<\gamma.
\]
For the narrow ellipse the corresponding left endpoint is \(67/320\). These formulas give (32) by the triangle inequality.

Each normalized word of length \(\ell\) costs at most \(a^{\ell/2}\) on these ellipses, by (14). Positivity of the entire series and the fixed-order denominators therefore give, for either value of \(\chi\),
\[
\boxed{
\sup_{J,\ |\zeta|=6}|W_{a,u,\gamma,J}|
\le K a^{D/2+3/2}
e^{4\pi\gamma(\sqrt\chi-1)a}.
}
\tag{33}
\]
The constant is uniform in u and in a fixed finite menu. Derivatives have been evaluated by exact Bessel identities, not by differentiating an asymptotic remainder.

On real spin dependent shells above \(C'\),
\[
|X'|\le\frac{199}{2400}<1.
\]
The exact physical cutoff defect is a finite sum of the P terms missing from the zero-extended compact seeds. The identity
\(P_k(X')=(-1)^k|X'|^{k/2}J_k(\lambda\sqrt{|X'|})\)
and \(|J_k|\le1\) imply
\[
|\Psi_{a,u,\gamma,J}-W_{a,u,\gamma,J}|
\le K a^{D/2+3/2}e^{-4\pi\gamma a}.
\tag{34}
\]
There are no cutoff distributions because \(\nu>H\). The narrow shell lies below \(C'\), including at \(\gamma=6/25\), so its defect is zero.

Let
\[
R=\frac{1250+\sqrt{1500499}}{249},\qquad
R_E=\frac{53+20\sqrt7}{3},\qquad S_0=4\pi\sqrt\kappa.
\]
The exact finite projection and source-coefficient bounds of the finite row theorem now give
\[
|\langle W_{a,u,\gamma},r_a^{\Sigma^c}\rangle|
\le880a^3(L+1)^2
\left(\sup_{\rm ellipse}|W_{a,u,\gamma}|\right)
(R/6)^Le^{S_0a},
\tag{35}
\]
with \(R_E\) for the narrow family. The measure conversion is still exactly
\(r_{a,J}d\omega_J=f_{a,J}dE\). Omitting arbitrary selected rows decreases this absolute estimate and introduces no label factor.

For a unified rate comparison, put
\[
(b_*,\ell,R_*)=
\left(\frac{5929}{40000},\frac7{10},R\right)
\quad\text{or}\quad
\left(\frac{67}{320},\frac12,R_E\right).
\]
Subtracting the rate in (35) from \(S_\gamma\) gives
\[
\delta_\gamma=
4\pi\left[
\sqrt{\gamma(\gamma-\kappa)}
-\sqrt{\gamma(\gamma-b_*)}
\right]-\ell\log(R_*/6).
\tag{36}
\]
For \(b_*>\kappa\), the bracket decreases as \(\gamma\) increases. One direct calculation differentiates
\(\sqrt{\gamma(\gamma-t)}\): its derivative is
\((1-t/(2\gamma))/\sqrt{1-t/\gamma}\), an increasing function of t. Therefore throughout the cutoff interval,
\[
\delta_\gamma\ge\delta_{1/4}>
\begin{cases}
221/5000>1/25,&\text{spin dependent},\\
132941/500000>1/4,&\text{narrow}.
\end{cases}
\tag{37}
\]
These are the exact endpoint comparisons already certified in [spin shell thermal](spin-shell-thermal.md), equations (22) and (N9).

For the spin dependent physical defect, the exact density and shell-measure bounds give rate at most
\(S_0+(7/10)\log R-4\pi\gamma\).
Its gap below \(S_\gamma\) is
\[
4\pi\sqrt{\gamma(\gamma-\kappa)}-\frac7{10}\log R
>\frac{41}{100}.
\tag{38}
\]
For example \(\gamma\ge6/25\) gives
\(\sqrt{\gamma(\gamma-\kappa)}>9/50\);
use \(\pi>3\), \(R<10\) and \(\log10<5/2\) to obtain (38). All strict gaps absorb the fixed polynomial factors uniformly over u, the chosen finite cutoff menu and the full degree ranges.

## Finite menu and energy proof

Fix \(\varepsilon>0\). Choose
\[
\gamma_-\in[6/25,1/4),\qquad
4\pi\left[\sqrt\kappa+\sqrt{\gamma_-(\gamma_--\kappa)}\right]
>\Lambda_C-\varepsilon.
\]
Select any \(2m+1\) distinct fixed cutoffs
\[
\gamma_i\in(\gamma_-,1/4),\qquad y_i=(1-\kappa/\gamma_i)^{-1/2}.
\tag{39}
\]
They give distinct y values. A nonzero polynomial of degree at most \(2m\) cannot vanish at all of them. Equations (26) and compactness consequently imply
\[
\boxed{
c_*:=\min_{u\in[0,1]^M}\max_i|\Gamma_{P_u}(y_i)|>0.
}
\tag{40}
\]
No root-finding, simplicity assumption or sign choice is required. The cutoff menu is fixed before a and before the selected row labels.

At each a choose an index \(i(a)\) attaining the maximum in (40). The uniform additive source asymptotic (29) yields
\[
|\langle U_{a,u,\gamma_{i(a)}},n_a\rangle|
\ge c_1\sqrt a\,e^{S_{\gamma_{i(a)}}a}
\tag{41}
\]
for all sufficiently large a, with \(c_1>0\) independent of u and every label. Equation (16) removes the arbitrary replacement exactly. Equations (35)–(38) make the retained-row contribution exponentially smaller than (41), uniformly in all choices. In particular, for this selected witness,
\[
\frac{\langle U_{a,u,\gamma_{i(a)}},F_a\rangle}
{\langle U_{a,u,\gamma_{i(a)}},n_a\rangle}
=
\begin{cases}
1+O(e^{-a/25}),&\text{profile (3)},\\
1+O(e^{-a/4}),&\text{profile (4)}.
\end{cases}
\tag{42}
\]
The sign can depend on u and the selected cutoff; its magnitude is bounded below.

Energy Cauchy–Schwarz with the same fixed compression \(P_C\), followed by (31), gives
\[
\sqrt{\mathcal E_a}
\ge
\frac{|\langle U_{a,u,\gamma_{i(a)}},F_a\rangle|}
{\sqrt{\langle U_{a,u,\gamma_{i(a)}},
P_CU_{a,u,\gamma_{i(a)}}\rangle}}
\ge c_2a^{-A_\varepsilon}
e^{[S_{\gamma_{i(a)}}+4\pi\gamma_{i(a)}]a}.
\tag{43}
\]
Every exponent on the right exceeds \(\Lambda_C-\varepsilon\) by (39), proving (6). Taking \(\varepsilon\downarrow0\) after the large-a lower bound proves (7). The proof changes the test window but never changes the energy being bounded. It does not interchange a-dependent cutoffs with the source limit.

## Consequence and scope

At the critical scale the previous pure-monomial source coefficient must be replaced by (19)–(21). A single prescribed cutoff can have an uncontrolled zero. The finite cutoff menu avoids that issue rigorously, and the normalized coefficient cube also includes every larger spin scale. Thus shifting a bounded number of active replacement rows to \(J\asymp\sqrt a\), or even to macroscopic spins, cannot achieve the root-energy rate \(2\pi\) while all other nonzero ordinary rows remain prescribed.

In particular, changing \(0,\pm1,\pm2\) to match a chosen angular equation is consistent with this theorem, but cannot reach that energy cap. More generally, if a family in this row-replacement framework satisfies
\[
\limsup_{a\to\infty}a^{-1}\log\sqrt{\mathcal E_a}\le2\pi,
\]
then the number of changed nonzero spin rows cannot be bounded along any unbounded subsequence. That number must tend to infinity. To see this, pad any hypothetical bounded-cardinality subsequence to a common M and apply the uniform theorem. This is a necessary condition for the stated energy cap, not a proof that growing row count suffices.

The theorem imposes no cost bound on the changed rows and therefore survives any additional moment, threshold or reserve requirements on them. It does not treat a growing number of changed rows, arbitrary changes to the entire spinning profile, or the possible success of a sharper signed spatial estimate at larger energy. No universal bound on \(\kappa\) or complete-spectrum infeasibility follows.

## Review

Two independent full read-only reviews of equations (1)–(43) and the stated scope passed, as did a separate full root review. They checked the exact normalized annihilator, both Gaussian generating functions, the unique lowest-power nonidentity proof at every cube boundary, uniform additive source normalization, fixed compression with variable cutoff, the ellipse and physical cutoff estimates, the finite-menu compactness argument, and all degree and replacement quantifiers. The distinction between the quantitative exponent \(\Lambda_C-\varepsilon\) and the limiting rate \(\Lambda_C\), and the changed-row-count consequence along subsequences, were checked explicitly. Exact fraction arithmetic reproduced the ellipse constants, cutoff ratio and coarse defect gap. No finite matrix fit, source quadrature or parameter scan is used.
