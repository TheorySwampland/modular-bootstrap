# Angular energy surviving every scalar shell replacement

Date: 2026-09-23. Keep the nonzero-spin ordinary Legendre rows of [spin shell cost](spin-shell-cost.md), with degree \(\lfloor7a/10\rfloor\), but allow an arbitrary scalar Hilbert numerator on the permitted shell. Their actual inverse root energy still has lower exponential rate
\[
\Lambda_C=\frac{4\pi}{\sqrt{10}}+\pi\sqrt{\frac35}>2\pi.
\]
Thus scalar thermal lifting, inverse-response correction, or any other scalar replacement cannot bring this fixed nonzero-spin profile into the available root-energy budget. No bound on the scalar replacement's size, reserve cost or moments is required.

This is a canonical energy result for the specified nonzero-spin output. It is not a universal bound on \(\kappa\), does not exclude changing those spinning rows, and does not make the sufficient energy-to-field budget a necessary condition for a spatial construction.

## Actual numerator and conclusion

Fix
\[
\kappa=\frac1{10},\quad B=\frac a5,\quad C=\frac a4,
\quad L=\lfloor7a/10\rfloor,\quad \nu=64.
\tag{1}
\]
Let \(n_a=-\mathbf1_{0<E\le a/10}q_a^{\rm vac}\) be the actual all-spin continuous vacuum deletion. It has no theta, marker or threshold atom. For \(0<|J|\le a/10\), keep exactly the ordinary output \(r_{a,J}\) of the cost theorem, equations (20)–(23). Write \(r_a^{\ne0}\) for this output with scalar component zero. The shaped row interval is
\[
I_{a,J}=(\alpha_j a,v_j a),\quad j=J/a,\quad
\alpha_j=\frac{2001}{10000}+\frac54j^2,
\quad v_j=\frac{2499}{10000}+j^2.
\tag{2}
\]
All remaining nonzero rows vanish.

For every a let \(s_a\) be any real Hilbert numerator supported in the scalar part of \(\Omega_C\setminus\Omega_B\), and put
\[
F_a=n_a+r_a^{\ne0}+s_a,\qquad
\mathcal E_a=\langle F_a,P_C^{-1}F_a\rangle.
\tag{3}
\]
No restriction on the a-dependence or norm of \(s_a\) is imposed. There are constants \(c>0\) and \(a_0\), independent of every scalar choice, such that
\[
\boxed{\sqrt{\mathcal E_a}\ge
c\,a^{-75}e^{\Lambda_C a}\qquad(a\ge a_0).}
\tag{4}
\]
In particular the lower logarithmic rate is at least \(\Lambda_C\), uniformly over this scalar freedom. The original scalar polynomial row plus its rank lift, or that row followed by any number of scalar corrections, is a member of this class.

## Exact scalar-zero row and inherited source

Use the physical compact Bessel window \(v=v_{64,C}\) from [scalar shell energy](scalar-shell-energy.md), equation (12), and its exact angular row
\[
\boxed{\Psi_J(E)=J^4v^{(4)}(E)+6EJ^2v^{(3)}(E)+9J^2v''(E),
\qquad \Psi_0\equiv0.}
\tag{5}
\]
It is not obtained by replacing the physical window by a polynomial. The cited theorem proves its canonical modular null identity with weighted Laguerre closure, including the scalar threshold and constant terms. It also proves the required shaped-exterior energy estimate. For
\[
U_C=\mathbf1_{\Omega_C}\Psi
\]
that estimate is
\[
\boxed{0<\langle U_C,P_CU_C\rangle
\le K C^{155}e^{-8\pi C}.}
\tag{6}
\]
The exponent 155 is \(2\nu+27\) at \(\nu=64\). The Hilbert measure is always the physical measure \(dE/E\) on the scalar row and \(dE/\sqrt{E^2-J^2}\) on a nonzero row. No extra weight is part of the test (5).

Put
\[
S_0=\frac{4\pi}{\sqrt{10}},\qquad
S=S_0+\pi\left(\sqrt{\frac35}-1\right),\qquad
R=\frac{1250+\sqrt{1500499}}{249}.
\tag{7}
\]
The signed all-spin asymptotic in the same theorem, equations (31)–(33), is
\[
\boxed{\langle U_C,n_a\rangle
=K_{64}\,a^{5/2}e^{Sa}(1+o(1)),\qquad K_{64}>0.}
\tag{8}
\]
The sign is positive: the vacuum numerator paired with \(\Psi\) has a negative leading coefficient, and the deletion is its negative. Explicitly, with \(\gamma=1/4\), \(\kappa=1/10\), \(\tau=3/5\),
\[
K_{64}=48\sqrt2\,\pi^2\gamma\kappa^{11/4}\tau^{-7/4}
G_{64}(\tau)(1-e^{-2\pi\sqrt\kappa})^2>0,
\]
\[
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2}.
\tag{9}
\]
The inherited proof retains the signed Gaussian spin average, integer-spin limit, physical measure and strictly smaller actual-vacuum remainder. Its endpoint condition holds here because \(1/10<(1/4)/(1+1/4)=1/5\). Formula (8) is therefore an actual-source statement, not an unsigned source estimate or a denominator-one substitution.

The source has \(E<C\), so it lies in \(\Omega_C\). The intervals (2) lie strictly between the shaped boundaries on every source row. Thus restricting \(\Psi\) to \(U_C\) loses no source or shell pairing. Moreover
\[
\langle U_C,s_a\rangle=0
\tag{10}
\]
exactly for every allowed scalar choice.

## Exact derivative continuation on each nonzero row

Let \(\lambda=\pi a=4\pi C\), \(X=1-E/C=1-4E/a\), and define the entire functions
\[
P_m(X)=X^{m/2}I_m(\lambda\sqrt X),\qquad
Q_m(X)=X^{-m/2}I_m(\lambda\sqrt X),
\quad d_m=I_m(\lambda)-I_{m+1}(\lambda)>0.
\]
Their convergent series define them at every complex X. The entire continuation of the interior physical window is
\[
w(E)=\frac{P_{64}(X)-Q_{65}(X)}{d_{64}}
-\frac{P_{65}(X)-Q_{66}(X)}{d_{65}}.
\tag{11}
\]
For \(E\le C\), \(w=v\). For \(m\ge k\), the series give the exact identities
\[
\boxed{\partial_E^k P_m(X)=(-2\pi)^kP_{m-k}(X),
\qquad
\partial_E^k Q_m(X)=(-2\pi)^kQ_{m+k}(X).}
\tag{12}
\]
Here \(\lambda/(2C)=2\pi\); no differentiation of a large-a remainder is used. Through derivative order four only the fixed P orders 60–65 and Q orders 65–70 occur, always with the original denominators \(d_{64},d_{65}\).

Define the entire energy function on each fixed spin row
\[
W_J(E)=J^4w^{(4)}(E)+6EJ^2w^{(3)}(E)+9J^2w''(E).
\tag{13}
\]
The coefficients in J and E are explicit. In particular W agrees with the physical angular row on \(E\le C\); it is not asserted to agree above C.

For the row ellipse of parameter 6, set
\[
E=a(m_j+h_jt),\quad
m_j=(\alpha_j+v_j)/2,\quad h_j=(v_j-\alpha_j)/2,
\quad t=(\zeta+\zeta^{-1})/2,\quad |\zeta|=6.
\]
Exactly as in [spin shell thermal](spin-shell-thermal.md), equations (13)–(14),
\[
|X|\le\chi:=\frac{4071}{10000},\qquad |t|\le\frac{37}{12}.
\tag{14}
\]
Also \(m_j\le189/800\), \(h_j\le249/10000\), so
\( |E|/a\le12521/40000<1/3\).
For every fixed order occurring in (12), positivity of the power-series coefficients bounds its complex modulus on \(|X|\le\chi\) by its value at \(\chi\), which is at most a fixed constant times \(e^{\pi a\sqrt\chi}\). The fixed-order normalizers obey
\(d_m\asymp a^{-3/2}e^{\pi a}\).
Consequently
\[
\sup_{J,\ |\zeta|=6}|w^{(k)}(E)|
\le K a^{3/2}e^{\pi a(\sqrt\chi-1)},\quad 0\le k\le4,
\]
\[
\boxed{\sup_{J,\ |\zeta|=6}|W_J(E)|
\le M_a^{\rm ang}:=K a^{11/2}e^{\pi a(\sqrt\chi-1)}.}
\tag{15}
\]
The factors \(|J|\le a/10\), \(|E|\le a/3\) cost at most four powers of a. No ellipse enlargement or exponential loss is needed.

## Physical cutoff defect

Above C the compact seeds disappear. For \(0\le k\le4\),
\[
(v-w)^{(k)}(E)=(-2\pi)^k
\left[-\frac{P_{64-k}(X)}{d_{64}}
+\frac{P_{65-k}(X)}{d_{65}}\right],\quad E>C.
\tag{16}
\]
Every shell has \(E/a\le2599/10000\), so above C one has
\(-99/2500\le X<0\). For integer \(m\ge0\),
\[
P_m(X)=(-1)^m|X|^{m/2}J_m(\lambda\sqrt{|X|}).
\]
Using \(|J_m|\le1\), \(|X|<1\) and the same normalizers gives
\[
|(v-w)^{(k)}(E)|\le K a^{3/2}e^{-\pi a},
\qquad
\boxed{|\Psi_J(E)-W_J(E)|\le K a^{11/2}e^{-\pi a}}
\tag{17}
\]
on every shell. Below C the defect is zero. There are no cutoff distributions: the two compact seeds vanish to orders 64 and 65 at C, so their zero extensions are at least \(C^{63}\). Derivatives through order four and the angular row are ordinary continuous functions, and (16) tends to zero at C.

The exact output numerator estimate is
\[
\|r_a^{\ne0}\|_\infty\le
660a^2(L+1)^2R^Le^{S_0a}.
\]
The total reference measure of its shells is at most a for \(a\ge100\), as proved in the thermal note. Hence
\[
|\langle\Psi-W,r_a^{\ne0}\rangle|
\le\operatorname{poly}(a)e^{T_{\rm cut}a},
\qquad T_{\rm cut}=S_0+\frac7{10}\log R-\pi.
\tag{18}
\]
This controls the actual physical defect above C; it does not analytically continue the physical seed across its cutoff and discard the difference.

## Pairing with the unchanged spinning output

Let \(\Pi_{J,L}\) be the Lebesgue polynomial projection on \(I_{a,J}\). Since the prescribed output satisfies
\(r_{a,J}\,d\omega_J=f_{a,J}\,dE\), exact reproduction gives
\[
\langle U_C,F_a\rangle
=\sum_{0<|J|\le a/10}\int_{|J|}^{a/10}
[\Psi_J(F)-(\Pi_{J,L}\Psi_J)(F)]
 n_{a,J}(F)\,d\omega_J(F).
\tag{19}
\]
The projection in (19) is of the physical row \(\Psi_J\). The omitted scalar source and scalar output have zero angular pairing. Equation (19) retains the signed actual source, including every nonzero source spin.

For the entire row W define its exact Legendre coefficients
\[
b_{J,k}=\frac{2k+1}{2}\int_{-1}^1
W_J(a(m_j+h_jt))P_k^{\rm Leg}(t)\,dt.
\]
The ellipse bound (15), Chebyshev coefficient estimate and Legendre orthogonality give
\[
|b_{J,k}|\le8(k+1)M_a^{\rm ang}6^{-k}\quad(k\ge0).
\tag{20}
\]
The argument is the finite coefficient argument from the thermal theorem. It never evaluates an infinite Legendre expansion at source points outside the ellipse.

The actual source coefficients of the fixed output obey
\[
|\mu_{J,k}|\le110a^2e^{S_0a}R^k\quad(0\le k\le L),
\qquad
\langle W,r_a^{\ne0}\rangle
=-\sum_{0<|J|\le a/10}\sum_{k=0}^Lb_{J,k}\mu_{J,k}.
\tag{21}
\]
The physical reference measure, including its spin-edge singularity, is already part of \(\mu_{J,k}\). Since \(R/6>1\), (20)–(21) give
\[
\boxed{|\langle W,r_a^{\ne0}\rangle|
\le880a^3(L+1)^2M_a^{\rm ang}(R/6)^Le^{S_0a}.}
\tag{22}
\]
Its exponential upper rate is the unchanged number
\[
T=S_0+\pi(\sqrt\chi-1)+\frac7{10}\log(R/6).
\tag{23}
\]
Thus the derivative and angular weights affect only the polynomial prefactor. The scalar rank covariance estimate from the thermal theorem is not needed, because the entire scalar pairing is zero here.

## Signed survival and actual inverse energy

The exact rational gaps from the thermal theorem remain unchanged:
\[
S-T>\frac{221}{5000}>\frac1{25},\qquad
S-T_{\rm cut}>\frac{8099}{10000}>\frac1{25}.
\tag{24}
\]
For example, the first follows from
\(\sqrt{3/5}>77/100\), \(\sqrt\chi<16/25\),
\(\pi>157/50\), \(R<10\), and
\(\log(5/3)<13/25\).
The second uses the previously certified \(\log R<2297/1000\).

Combining (8), (10), (18), (22) and these strict gaps proves the uniform signed statement
\[
\boxed{\langle U_C,F_a\rangle
=\langle U_C,n_a\rangle[1+O(e^{-a/25})]
=K_{64}a^{5/2}e^{Sa}(1+o(1))>0.}
\tag{25}
\]
The first relative error is independent of \(s_a\). Its exponential margin absorbs every polynomial factor in the spinning output estimate. This is why arbitrary scalar growth, signs, moment constraints or additional scalar terms do not affect the conclusion.

Energy Cauchy–Schwarz for the actual positive invertible compression gives
\[
|\langle U_C,F_a\rangle|^2
\le\langle U_C,P_CU_C\rangle
\langle F_a,P_C^{-1}F_a\rangle.
\]
The square root of (6) is at most \(K a^{155/2}e^{-\pi a}\). The numerator in (25) is bounded below by a positive constant times \(a^{5/2}e^{Sa}\). Their ratio is exactly the form in (4), since
\[
\frac52-\frac{155}2=-75,\qquad
S+\pi=\Lambda_C.
\tag{26}
\]
The strict benchmark margin is
\(\Lambda_C-2\pi>231/2000>1/10\), using the rational comparisons already recorded in the thermal theorem.

The source-plus-shell Schur identity also shows that the correction term itself has this lower root-energy rate: the fixed base source energy at \(B=a/5\) has strictly smaller rate than \(\Lambda_C\). This is a lower bound on the true coupled energy, not an estimate by the worst inverse norm. A matching upper rate is not claimed.

## Narrow shell with scalar freedom

The same conclusion holds with the nonzero rows of the narrow ordinary construction in [row cost refinement](row-cost-refinement.md), equations (10)–(11). More precisely, let \(r_a^{\rm nar,\ne0}\) be those exact actual-source Legendre rows with
\[
I_a=(9a/40,6a/25),\qquad L=\lfloor a/2\rfloor,
\qquad R_E=\frac{53+20\sqrt7}{3},
\]
and set \(F_a^{\rm nar}=n_a+r_a^{\rm nar,\ne0}+s_a\), where \(s_a\) is any real scalar Hilbert numerator supported in \(\Omega_C\setminus\Omega_B\). Then, uniformly over these scalar choices,
\[
\boxed{\langle U_C,F_a^{\rm nar}\rangle
=\langle U_C,n_a\rangle[1+O(e^{-a/4})],\qquad
\sqrt{\langle F_a^{\rm nar},P_C^{-1}F_a^{\rm nar}\rangle}
\ge c a^{-75}e^{\Lambda_Ca}\quad(a\ge a_0).}
\tag{N1}
\]
The constants may differ from (4), but remain independent of \(s_a\). No scalar polynomial, half-power or rank-matching assumption is imposed.

To check the estimate, write \(E/a=93/400+(3/400)t\). On the parameter-6 ellipse,
\[
X=\frac7{100}-\frac3{100}t,\qquad
|X|\le\frac{13}{80},\qquad |E|\le\frac{93a}{320}.
\tag{N2}
\]
The exact fixed-order derivative identities (12) therefore give the angular bound
\[
M_a^{\rm nar}=K a^{11/2}
\exp\left\{\pi a\left(\sqrt{13/80}-1\right)\right\}.
\]
Every real nonzero-row correction interval lies below C and strictly above its shaped B boundary. Thus \(\Psi_J=W_J\) on the entire correction support, with no physical cutoff defect.

The actual source coefficients obey
\( |\mu_{J,k}|\le110a^2e^{S_0a}R_E^k\) for \(0\le k\le L\), precisely as proved in the cost refinement. The exact identity \(r_{a,J}\,d\omega_J=f_{a,J}\,dE\), together with the angular coefficient estimate (20), consequently gives
\[
\boxed{|\langle U_C,r_a^{\rm nar,\ne0}\rangle|
\le880a^3(L+1)^2M_a^{\rm nar}(R_E/6)^Le^{S_0a}.}
\tag{N3}
\]
This uses the fixed ordinary nonzero rows and the actual source, not a generic bound for all moment-matching outputs.

The correction rate is
\(T_{\rm nar}=S_0+\pi(\sqrt{13/80}-1)+\tfrac12\log(R_E/6)\).
The exact comparison already established in [the narrow thermal consequence](spin-shell-thermal.md), equation (N9), is
\[
\boxed{S-T_{\rm nar}>
\frac{132941}{500000}>\frac14.}
\tag{N4}
\]
It absorbs every polynomial factor in (N3). The positive actual angular source asymptotic (8) is unchanged, and every scalar term is annihilated by (10). These facts prove the relative statement in (N1). The same witness energy (6) then gives its displayed \(a^{-75}\) inverse-energy bound. No scalar rank norm or covariance estimate enters this argument.

## Degree range

Both preceding energy conclusions are uniform over the complete integer degree ranges
\[
\boxed{0\le L\le7a/10\quad\text{for the spin dependent shell},
\qquad 0\le L\le a/2\quad\text{for the narrow shell}.}
\tag{D1}
\]
For each degree use exactly its prescribed actual-source ordinary Legendre nonzero rows, with an arbitrary scalar Hilbert shell replacement. There are common constants \(c>0\) and \(a_0\), independent of L and every scalar choice, for which the lower bound \(c a^{-75}e^{\Lambda_Ca}\) holds for both shell families. The relative pairing bounds (25) and (N1) likewise hold uniformly in the corresponding ranges, with their respective errors \(O(e^{-a/25})\) and \(O(e^{-a/4})\). The maximum-degree statements remain as given above.

Indeed the exact source-coefficient estimates hold uniformly for all indices through each degree cap, while the fixed-order angular coefficient bound is independent of L. In (22) and (N3), bound \((L+1)^2\) by its cap value and the positive bases \(R/6>1\) or \(R_E/6>1\) by their cap powers. For the spin dependent cutoff defect, also use \(R^L\le R^{7a/10}\). All remaining constants, including the signed source asymptotic and witness energy, are independent of L. The same strict gaps therefore absorb a common polynomial factor; no large-degree asymptotic in L is involved. Taking the smaller lower-bound constant and larger starting scale unifies the two shell cases.

In particular this includes the original square-root profile of [row polynomial cost](row-polynomial-cost.md), equations (21)–(26), whose nonzero rows are explicitly kept equal to its ordinary formula (13), with physical density conversion (14). Those are exactly the narrow nonzero rows used here, at \(L=\lfloor a/8\rfloor\). Its scalar degree \(D=2L+1\), or any subsequent scalar shell correction, has no angular pairing. Thus this original profile also has the actual inverse root-energy lower bound in (4), with no inference from a finite field measurement. The application follows from the unchanged nonzero rows and the uniform range (D1).

## Scope and review

Keeping the nonzero ordinary rows fixed while modifying only the scalar shell cannot reach the root-energy rate \(2\pi\), even if the scalar modification matches arbitrarily many additional thermal or inverse-response equations. This result does not rule out changing the nonzero-spin rows to cancel the angular pairing. It also leaves the actual threshold and any sharper signed spatial observation argument separate. Failure of this sufficient energy budget is not universal spectral infeasibility.

Two independent full-note reviews passed equations (1)–(26), including the exact derivative recurrences and denominators, physical cutoff defect and regularity, angular coefficient estimate, actual source sign and prefactor, physical measure conversion, shaped support, uniform scalar annihilation, strict gaps, and the explicit inverse-energy bound. The full root review also passed. Twelve exact rational comparisons checked the displayed geometry, gap and polynomial-exponent arithmetic; local links, whitespace and control characters passed. These finite checks do not replace the inherited null closure and source asymptotic or the analytic estimates above. The note is frozen after review. No numerical scan, quadrature, source replacement or finite-dimensional inverse inference is used.

The narrow-shell corollary (N1)–(N4) was independently reviewed before insertion. The audit checked the actual nonzero source coefficients and output identity, shaped support below C, exact derivative bounds, finite pairing constant, inherited strict gap, uniform scalar freedom and the energy prefactor. It passed without correction; no new numerical calculation was used.

The degree-range corollary (D1) was independently reviewed before insertion, including uniformity down to L = 0 and the exact identity of the original square-root profile's nonzero rows. The review passed without correction. No additional numerical calculation was performed.
