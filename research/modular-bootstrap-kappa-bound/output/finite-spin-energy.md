# Finite spin support and the compact energy budget

Date: 2026-09-23. This note extends the [scalar-output obstruction](scalar-shell-energy.md) to every fixed finite set of output spins. It also treats a bounded number of moving spin rows whose magnitudes are \(o(\sqrt a)\). The proof constructs an exact modular null functional vanishing on those rows and computes its signed projection onto the actual all-spin vacuum deletion. It does not substitute a worst-vector inverse norm for that projection.

At \((\kappa,\beta,\gamma)=(1/10,1/5,1/4)\), all these output classes have square-root total compact energy of rate at least \(4\pi M_\gamma>2\pi\). They cannot meet the sufficient remote-observation energy budget. A larger actual energy does not prove failure of a sharper spatial observation estimate, and the result does not exclude unrestricted spinning repairs or admissible spectra.

## Statement and energy object

Retain the canonical completion, positive finite-band compression, symmetric polynomial kernel bound, cumulative all-spin measure estimate, and actual vacuum-source formulas in [inverse-rate.md](inverse-rate.md) and the scalar-output theorem. Let

\[
0<\kappa<\frac\gamma{1+\gamma},\qquad
0<\gamma<1,\qquad \kappa<\beta<\gamma,
\quad B=\beta a,\quad C=\gamma a,
\]

\[
\tau=1-\kappa/\gamma,
\qquad y_* =\tau^{-1/2},
\qquad z=\frac1{\sqrt\kappa\,y_*}-1,
\qquad \frac14\le z\le4.
\tag{1}
\]

The last condition is a sufficient positivity range for the angular source coefficient below. In particular, at the benchmark \(z=\sqrt6-1\) and it holds strictly. Write

\[
n_a=-\mathbf1_{0<E\le\kappa a}q_a^{\mathrm{vac}},
\qquad
M_\gamma=\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}.
\]

Fix a nonnegative integer M. At each a let the allowed output spin rows lie in

\[
\Sigma_a=\{0,\pm j_1(a),\ldots,\pm j_M(a)\},
\qquad j_l(a)\in\mathbb Z_{>0},
\qquad \max_l j_l(a)=o(\sqrt a).
\tag{2}
\]

Fixed finite spin sets are included; the maximum in (2) is zero when M = 0. Repetitions among the labels cause no problem, and a smaller set may be padded with additional positive labels. The output need not be even in spin. Let \(r_a\) be any real Hilbert numerator supported in the shell \(\Omega_C\setminus\Omega_B\) and in these rows. No reserve, threshold, or moment condition is imposed. Its compact seed and total energy are

\[
\sigma_a=P_C^{-1}(n_a+r_a),
\qquad Q_a=\langle n_a+r_a,P_C^{-1}(n_a+r_a)\rangle.
\tag{3}
\]

**Theorem.** Under these premises,

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_a}
\ge4\pi M_\gamma.}
\tag{4}
\]

The lower bound is uniform over the amplitudes and energy dependence of r. For any such output class containing zero, the infimum energy has the matching rate, because zero output has the inherited rate \(4\pi M_\gamma\). A threshold constraint retains the lower bound but may remove that upper competitor.

The energy in (3) is the complete compact-seed energy. It is not the energy of the low solve driven by \(\mathcal R n_a\). The distinction matters for both the shell Schur interpretation and the remote observation estimate.

## Exact annihilator of the selected rows

Use modular coordinates \(w=x+iy\), let S act by \(w\mapsto-1/w\), and put \(\omega=2\pi\). Conjugating the horizontal derivative gives

\[
e=\partial_x,
\qquad f=SeS=(x^2-y^2)\partial_x+2xy\partial_y.
\tag{5}
\]

Define the odd monic polynomial and two fixed integer degrees

\[
p_a(t)=t\prod_{l=1}^M(t^2+\omega^2j_l(a)^2),
\qquad d=2M+1,
\qquad m=d(2d+1),
\]

\[
q_a(t)=p_a(t)^{2d+1},
\qquad
\mathcal P_a=q_a(e)p_a(f)+q_a(f)p_a(e).
\tag{6}
\]

This is a finite differential operator of order at most \(m+d=2d(d+1)\). It commutes with S, since S exchanges e and f. It is even under \(x\mapsto-x\), since that reflection changes both e and f to their negatives and p, q are odd.

Every coefficient of \(p_a(f)\) has x degree at most \(2d\). Hence \((\operatorname{ad}_e)^k p_a(f)=0\) for \(k>2d\). The finite normal-ordering identity gives

\[
q_a(e)p_a(f)=
\sum_{k=0}^{2d}\frac{(\operatorname{ad}_e)^k p_a(f)}{k!}
q_a^{(k)}(e).
\tag{7}
\]

Every \(q_a^{(k)}\), \(k\le2d\), is divisible by \(p_a\): differentiation reduces each root multiplicity by at most k, whereas q has at least \(2d+1\) times its multiplicity in p. Therefore the first summand of (6) is a right multiple of \(p_a(e)\), as is the second. On the character

\[
\chi_{E,J}(x,y)=\sqrt y\,e^{-\omega Ey+i\omega Jx},
\]

one has \(p_a(e)\chi_{E,J}=p_a(i\omega J)\chi_{E,J}=0\) for every \(J\in\Sigma_a\). Thus

\[
\mathcal P_a\chi_{E,J}=0
\quad\text{identically in }(x,y,E),\qquad J\in\Sigma_a.
\tag{8}
\]

Also \(\mathcal P_a1=\mathcal P_a\sqrt y=0\). Only S-invariance of \(\mathcal P_aF\) is claimed when F is modular invariant. The operator need not preserve T-periodicity; the thermal functional below requires only S-invariance along the imaginary axis.

## Thermal transform and closure

Conjugation by the character gives polynomial-coefficient operators

\[
\widehat e=\partial_x+i\omega J,
\qquad
\widehat f=(x^2-y^2)(\partial_x+i\omega J)
+2xy(\partial_y-\omega E)+x.
\]

Consequently

\[
R_{a,J}(E,y)
=\frac{(\mathcal P_a\chi_{E,J})(0,y)}{\chi_{E,J}(0,y)}
=\sum_{h=0}^{2m}r_{a,h}(E,J)y^h
\tag{9}
\]

is polynomial in y. Each coefficient is polynomial in E and J of total degree at most \(m+d\). It is real and even in J. For a thermal Hankel-odd test v, define

\[
\Psi_{a,J}[v](E)=
\sum_{h=0}^{2m}r_{a,h}(E,J)(-\omega)^{-h}v^{(h)}(E).
\tag{10}
\]

For a finite odd Laguerre sum v, (10) is exactly the thermal functional applied to \(\mathcal P_aF\). Since that function is S-invariant, the result is zero. Equation (8) gives \(\Psi_{a,J}\equiv0\) on every selected row, including the entire scalar row. Threshold and constant contributions vanish automatically by (8) and \(\mathcal P_a1=0\).

For the nonpolynomial witness use the fixed-order adjacent Bessel window \(v=v_{\nu,C}\) from the sharp inverse theorem, with

\[
\nu=16(d+1)^2.
\tag{11}
\]

This is independent of a and of the moving spin values. The compact seed vanishes to order ν at C. With \(K=3m+d+10\), one has \(\nu\ge2K\), so the seed and its Hankel transform belong to \(\operatorname{Dom}\mathcal L^K\). The Laguerre bounds
\(\sup_E(1+E)^W|\phi_n^{(h)}(E)|\le C(1+n)^{W+h}\), with \(W=m+d+8\) and \(h\le2m\), imply weighted \(C^{2m}\) convergence of the odd partial sums. Their worst basis exponent is \(3m+d+8<K-1/2\).

At each fixed a, (9)–(10) turn this convergence into an error bounded by \(\delta_N(1+E)^{-8}\) on the pure cone, since \(|J|\le E\), with \(\delta_N\to0\). The fixed-a constants may depend on the row labels. The Laguerre limit is taken before the large-a limit, so no uniform approximation constant or inverse factor is needed. The scalar row is zero throughout; all physical rows vanish below E = 1. The inherited kernel and cumulative measure bounds justify dominated convergence in the column identities. Therefore

\[
\boxed{(I+\mathcal R)\Psi_a=0,
\qquad \Psi_{a,J}\equiv0\quad(J\in\Sigma_a).}
\tag{12}
\]

## Exterior energy

The exact Bessel-quotient derivative identity used in the scalar-output theorem applies through the fixed order \(2m\). On \(E\ge C\), every derivative of v retains the normalization factor \(e^{-4\pi C}\), with only polynomial changes in C and E. Order (11) leaves sufficient decay after the polynomial factor of total degree \(m+d\) in (9).

For fixed labels all coefficients are fixed powers of those labels. Under (2), they are bounded by fixed powers of a for sufficiently large a. Thus, for some fixed exponents depending only on M,

\[
\int_{\Omega_C^c}E|\Psi_a|\,d\omega
\le\operatorname{poly}(a)e^{-4\pi C},
\qquad
\int_{\Omega_C^c}|\Psi_a|^2\,d\omega
\le\operatorname{poly}(a)e^{-8\pi C}.
\tag{13}
\]

Here and below a polynomial bound may have constants depending on the fixed geometry and M. Put \(U_a=\mathbf1_{\Omega_C}\Psi_a\). Symmetry, the exact null identity, and \(|\mathcal R_{jJ}(e,E)|\le D_0eE\) on the tail give

\[
0\le\langle U_a,P_CU_a\rangle
\le\operatorname{poly}(a)e^{-8\pi\gamma a}.
\tag{14}
\]

These estimates include all integer spins. Spin-opening singularities are controlled by the inherited cumulative measure, not a pointwise density bound.

## Actual source Gaussian

The exact vacuum formula gives, for \(E=\kappa a-s\), \(J=\sqrt a\,t\),

\[
q^{(1)}_{a,J}(E)
=B_\kappa e^{4\pi\sqrt\kappa a-(2\pi/\sqrt\kappa)s-t^2/(2\sigma^2)}(1+o(1)),
\]

\[
B_\kappa=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2,
\qquad\sigma^2=\kappa^{3/2}/\pi.
\tag{15}
\]

The fixed-order window has source amplitude

\[
v_{\nu,C}(\kappa a-s)
=aA_\nu e^{4\pi[\sqrt{\gamma(\gamma-\kappa)}-\gamma]a+(2\pi/\sqrt\tau)s}(1+o(1)),
\]

\[
A_\nu=4\pi\gamma\tau^{-1/4}G_\nu(\tau)>0,
\qquad
\rho=2\pi(\kappa^{-1/2}-\tau^{-1/2})>0.
\tag{16}
\]

Every fixed derivative satisfies \(v^{(h)}/v\to(-2\pi y_*)^h\) on this endpoint scale. Thus the leading symbol in (9) is evaluated at \(y=y_*\) by (10).

The normalized spin polynomial satisfies

\[
a^{-d/2}p_a(\sqrt a\,Z)
=Z\prod_l\left(Z^2+\omega^2j_l(a)^2/a\right)
\longrightarrow Z^d.
\tag{17}
\]

For fixed M the convergence is coefficientwise and uniformly bounded. The same holds for q. Hence only
\(e^m f^d+f^m e^d\) contributes to the leading parabolic degree \(m+d\), with scale \(a^{(m+d)/2}\). This also explains why fixed nonzero spin labels affect only lower powers: the Gaussian source spins have scale \(\sqrt a\).

Here is a direct computation retaining the signed spin average. Put \(A=2\pi^2\sigma^2=2\pi\kappa^{3/2}\). The flow of f is \(w\mapsto w/(1-Tw)\). Scale its parameter and the horizontal coordinate by \(a^{-1/2}\), apply it to the character, and average over the normalized Gaussian \(t\sim N(0,\sigma^2)\). The two orders of composition give the quadratic generating functions

\[
Q_1(X,T)=-AX^2-2Ay_*^2zXT+Ay_*^4zT^2,
\]

\[
Q_2(V,T)=-AV^2+2Ay_*^2VT+Ay_*^4zT^2.
\tag{18}
\]

For the first term take \(\partial_X^m\partial_T^d e^{Q_1}|_0\). For the second take \(\partial_V^d\partial_T^m e^{Q_2}|_0\). In the second formula V inserts the horizontal derivative before the f flow. These expressions include the energy variation under that flow; simply replacing f by \(-y^2e\) would miss it.

Set

\[
r=\frac{d-1}{2},\qquad s_*=\frac{m-1}{2}=4r^2+5r+1,
\qquad n=\frac{m+d}{2}=d(d+1),
\]

\[
P_{r,s_*}(w)=
\sum_{j=0}^r
\frac{(-1)^{r-j}2^{2j+1}w^j}
{(s_*-j)!(2j+1)!(r-j)!}.
\tag{19}
\]

Expanding (18) gives the exact leading Gaussian coefficient

\[
\boxed{\mathcal T_d
=m!d!A^n\left[
y_*^{2d}z^{r+1}P_{r,s_*}(z)
+y_*^{2m}z^{s_*}P_{r,s_*}(1/z)
\right].}
\tag{20}
\]

The first expansion has cross degree \(2j+1\), square degrees \(s_*-j\) and \(r-j\). Its sign agrees with (19) because \(s_*-r+1\) is even. The second expansion gives the reciprocal polynomial directly.

For \(r\ge1\), write the magnitudes of successive summands of (19) as \(T_j\). Their descending ratio is

\[
\frac{T_{j-1}}{T_j}
=\frac{j(2j+1)}{2w(s_*-j+1)(r-j+1)}
\le\frac{r(2r+1)}{2w(s_*-r+1)}
<\frac1{4w}.
\tag{21}
\]

At \(w\ge1/4\), the alternating terms strictly decrease when read from the positive leading term. Pairing consecutive terms proves \(P_{r,s_*}(w)>0\). For r = 0 the polynomial is 2. Since both z and \(1/z\) are at least \(1/4\) under (1),

\[
\boxed{\mathcal T_d>0.}
\tag{22}
\]

At the first nontrivial set \(\{0,\pm1\}\), d = 3, m = 21, ν = 256, and (20) becomes

\[
\mathcal T_3=
\frac{4\cdot21!}{10!}(2\pi\kappa^{3/2})^{12}
\left[y_*^6z^2(20z-3)+y_*^{42}z^9(20-3z)\right].
\tag{23}
\]

At the benchmark \(z=\sqrt6-1\), both terms are strictly positive. This formula was also checked by direct repeated differentiation of the two first-order operators, independently of (19)–(21).

## Source asymptotic and uniformity

The reference density near the endpoint is \(dE/(\kappa a)(1+o(1))\), and the integer spin sum has mesh \(a^{-1/2}\) in t. Combining (15)–(22) proves

\[
\boxed{
\langle\Psi_a,q_a^{\mathrm{vac}}\mathbf1_{E\le\kappa a}\rangle
=\mathcal K_d\,a^{n+1/2}
e^{4\pi(M_\gamma-\gamma)a}(1+o(1)),}
\tag{24}
\]

\[
\boxed{\mathcal K_d=
\frac{A_\nu B_\kappa}{\kappa\rho}
\sqrt{2\pi\sigma^2}\,\mathcal T_d>0.}
\tag{25}
\]

Thus the deletion pairing has coefficient \(-\mathcal K_d\). Its sign is opposite to the particular fourth-derivative witness in the scalar-output theorem, but its magnitude has the same decisive exponential rate.

The convergence in (24) includes the signed spin sum. On a fixed endpoint neighborhood, the exact conjugated operators in (9) have a finite parabolic expansion. More explicitly, write \(E=a\xi\), \(J=\sqrt a\,t\), and \(x=X/\sqrt a\). Then

\[
\widehat e=\sqrt a(\partial_X+i\omega t),
\]

\[
\widehat f=\sqrt a[-y^2(\partial_X+i\omega t)-2\omega\xi yX]
+a^{-1/2}[X^2(\partial_X+i\omega t)+2Xy\partial_y+X].
\tag{25a}
\]

Thus a word of length at most \(m+d\) has at \(x=0\) the central weighted degree \(2\deg_E+\deg_J\le m+d\), not merely a bound on ordinary polynomial degree. With \(\eta_a=\max_l j_l(a)/\sqrt a\), the normalized coefficients differ from the leading ones by \(O_M(\eta_a^2+a^{-1})\) on compact scaled sets. They are uniformly bounded for \(\eta_a\le1\). The exact vacuum inequality
\(S(E,J)\le2\sqrt E-J^2/(4E^{3/2})\), together with the fixed-order Bessel derivative bounds, gives domination by a fixed polynomial in t times \(e^{-c(s+t^2)}\). The spin Riemann sums therefore converge to (20). Macroscopic energy and spin complements have a fixed exponential loss; the integrated reference-measure estimate controls their endpoint singularities. Coefficient growth there is only polynomial in a.

The nonleading vacuum remainder is bounded by the same derivative polynomial times the phase \(2\pi\sqrt x+4\pi[\sqrt{\gamma(\gamma-x)}-\gamma]\). Its maximum on \([0,\kappa]\) is strictly below the positive maximum \(4\pi(M_\gamma-\gamma)\), by the endpoint condition. Thus it cannot cancel (25). No positivity of the entire signed vacuum source is assumed. The proof is for each fixed M; it does not cover a growing number of spin rows.

## Energy conclusion and limitation

Equation (12) gives \(\langle U_a,r_a\rangle=0\) exactly, for every allowed output. Energy Cauchy–Schwarz, (14), and (24) imply

\[
\sqrt{Q_a}\ge
\frac{|\langle\Psi_a,n_a\rangle|}
{\sqrt{\langle U_a,P_CU_a\rangle}}
\ge\operatorname{poly}(a)^{-1}e^{4\pi M_\gamma a}.
\tag{26}
\]

This proves (4). At the benchmark \(M_\gamma>1/2\), so the forced energy exponent exceeds \(2\pi\). It excludes the full Schur-energy budget even if every chosen thermal or angular moment is matched, and even before imposing the threshold equation. It remains an energy-budget obstruction, not a necessary lower bound on the actual remote relative output.

For a construction keeping a bounded number of active spin rows, a successful energy cap at this benchmark therefore cannot have all those spins be \(o(\sqrt a)\). In fact their maximum divided by \(\sqrt a\) must have positive lower limit: otherwise a subsequence with ratio tending to zero would contradict the same proof. No numerical positive constant, growing-cardinality obstruction, or conclusion for arbitrary row sets of unbounded size is asserted.

The restriction is on output spin rows, not on the spin support of the compact seed. The exact scalar-only minimization and changed spinning source described in [the earlier review](../work/scalar-shell-energy.md) remain correct. The new functional supplies the missing actual-source lower bound after the allowed row variation is removed.

## Independent check

The common-multiple construction, its S conjugation, and the explicit \(0,\pm1\) Gaussian formula were independently derived and checked. A separate calculation verified the general factorial coefficient and the alternating-polynomial positivity bound, including r = 0. Another review checked the fixed-order closure and the moving-row normalization (17), with the Laguerre limit taken at fixed a. Full independent review of the written proof passed and is recorded separately in [finite-spin-review.md](../work/finite-spin-review.md).

The analytical result does not depend on a finite matrix fit. The earlier homogeneous Laplacian/dilation ansatz cannot universally annihilate an entire nonzero-spin row; its scaling obstruction does not apply to (6), whose factors contain the actual spin scales \(2\pi j_l\). The explicit common-multiple construction avoids that limitation without assuming that multiplication by \(J^2-j_l^2\) preserves modular nullness.
