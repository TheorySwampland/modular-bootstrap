# Signed cubic route

Date: 12 September 2026. The signed cubic from the [Fourier quotient route](fourier-quotient-route.md) is a valid full-domain functional, but its best asymptotic dimension-gap coefficient under strict vacuum separation is \(2/3\). The exact vacuum subtraction forces its optimally chosen free parameter to be \(16a^2+O(a)\), where \(a=(c-1)/12\). Actual integer spins near the chiral boundary then force the shifted gap to be \(7a+O(1)\). This is an optimized obstruction for the constant-\(A\) cubic family, together with matching certificates at that weak scale. It neither improves the [published full-class bound](source-audit.md) nor settles Conjecture C.

## Exact action

Set

\[
a=\frac{c-1}{12},\qquad
\tau=\frac1{2\pi},\qquad q=e^{-2\pi},\qquad s=\frac{q}{1-q},
\qquad E=\Delta-a.
\tag{1}
\]

The physical primary domain at proposed shifted gap \(G\) is

\[
E\ge G,\qquad J\in\mathbb Z,\qquad |J|<E+a.
\tag{2}
\]

Use the Fourier convention \(\widehat u(t)=\int_{\mathbb R}u(r)e^{-2\pi i rt}\,dr\), and define

\[
u(r)=e^{-\pi r^2},\qquad
T=r^2+\frac1{4\pi^2}\partial_r^2,\qquad
v=-T^3u+M Tu.
\tag{3}
\]

Here \(u\) is Fourier even and \(v\) is Fourier odd. The polynomial factor \(B\), defined by \(v(r)=e^{-\pi r^2}B(r^2)\), is

\[
B(z)=-8z^3+60\tau z^2+(2M-118\tau^2)z
+29\tau^3-M\tau.
\tag{4}
\]

With \(z_\pm=E\pm\sqrt{E^2-J^2}\), the rotated product has primary action \(e^{-2\pi E}H_M(E,J)\), where

\[
\begin{aligned}
H_M(E,J)
={}&-2\bigl[B(z_+)+B(z_-)\bigr]\\
={}&128E^3-96EJ^2-480\tau E^2+240\tau J^2\\
&+(472\tau^2-8M)E-116\tau^3+4M\tau.
\end{aligned}
\tag{5}
\]

This polynomial identity includes the mixed chiral sector \(E<|J|\). Its finite modular-derivative realization and convergence on every spectrum in the full torus class are established in the [Fourier product route](fourier-product-route.md); they do not require parity of the spectrum or a uniform twist gap.

Up to a positive normalization, (3) exhausts the nonzero constant-\(A\), degree-three family with a possible globally nonnegative primary tail. Indeed every Fourier-odd polynomial of degree at most three is in the span of \(L_1^{(-1/2)}(2\pi z)\) and \(L_3^{(-1/2)}(2\pi z)\). The polynomials \(\mathscr T1\) and \(\mathscr T^31\), where \(T(e^{-\pi r^2}P(r^2))=e^{-\pi r^2}\mathscr TP(r^2)\), form another basis of that space. The necessary negative leading coefficient of \(B\) fixes the coefficient of \(\mathscr T^31\) to be negative, which may be normalized to \(-1\). The degree-one case has already been excluded by its vacuum sign.

## Full vacuum ratio

Retaining all four virtual rows gives

\[
\Lambda_M^{\rm vac}
=e^{2\pi a}
\left[H_M(-a,0)-2qH_M(1-a,1)+q^2H_M(2-a,0)\right].
\tag{6}
\]

Substitution of (5) yields the factorization

\[
\boxed{\;
\Lambda_M^{\rm vac}
=4e^{2\pi a}(1-q)^2(2a+\tau+4s)
\bigl[M-M_0(a)\bigr].
\;}
\tag{7}
\]

The exact threshold is

\[
\begin{aligned}
M_0(a)
={}&16a^2+(52\tau+64s)a
+33\tau^2+(104\tau-72)s-8s^2\\
&+\frac{4\kappa}{2a+\tau+4s},\\
\kappa
={}&-\tau^3+(4-12\tau)s+(12-12\tau)s^2+8s^3.
\end{aligned}
\tag{8}
\]

Equivalently \(M_0=N/[4(2a+\tau+4s)]\), with

\[
\begin{aligned}
N={}&128a^3+(480\tau+768s)a^2\\
&+\bigl[472\tau^2+(1920\tau-576)s+960s^2\bigr]a\\
&+116\tau^3+(944\tau^2-480\tau+64)s
+(1440\tau-960)s^2.
\end{aligned}
\tag{9}
\]

Equations (7)–(9) are exact for every \(a>0\). In particular,

\[
\Lambda_M^{\rm vac}>0
\quad\Longleftrightarrow\quad M>M_0(a),
\qquad
M_0(a)=16a^2+(52\tau+64s)a+O(1).
\tag{10}
\]

The null terms alter the subleading coefficients through \(s\); they do not disappear from the exact ratio.

For the finite-\(a\) threshold argument below, it is useful that

\[
M_0(a)>16a^2\qquad(a>0).
\tag{11}
\]

One direct check subtracts \(16a^2\cdot4(2a+\tau+4s)\) from (9). Its quadratic coefficient is \(416\tau+512s>0\). Its linear and constant coefficients are also positive using \(1/7<\tau<1/6\) and \(0<s<1/399\). For the constant term, the quadratic \(944\tau^2-480\tau+64\) is positive for all real \(\tau\), and \(116\tau^3-960s^2>0\) with those bounds.

## Exact integer-spin threshold

The following result determines global positivity by two one-variable cubic equations and one integer rounding operation.

**Proposition 1.** Fix \(a\ge1\) and \(M\ge M_0(a)\). Define the boundary polynomial

\[
\begin{aligned}
Q_M(E)&=H_M(E,E+a)\\
&=32E^3-(192a+240\tau)E^2\\
&\quad+(-96a^2+480a\tau+472\tau^2-8M)E\\
&\quad+240a^2\tau-116\tau^3+4M\tau.
\end{aligned}
\tag{12}
\]

It has a unique zero \(\rho=\rho(a,M)\) in \([6a,\infty)\), and \(\rho>7a\). Set

\[
j_*=\lceil a+\rho\rceil-1,\qquad b=j_*-a.
\tag{13}
\]

There is a unique zero \(\eta=\eta(a,M)\) of \(H_M(E,j_*)\) in \((b,\rho)\). Moreover,

\[
\boxed{\;
H_M(E,J)\ge0\ \text{for every }E\ge G,\ J\in\mathbb Z,\ |J|<E+a
\quad\Longleftrightarrow\quad G\ge\eta(a,M).
\;}
\tag{14}
\]

In particular,

\[
\rho-1<\eta<\rho.
\tag{15}
\]

**Proof.** First, \(M\ge M_0>16a^2\). At \(M=16a^2\), direct substitution gives

\[
\begin{aligned}
Q_{16a^2}(6a)
&=-1344a^3-5456\tau a^2+2832\tau^2a-116\tau^3<0,\\
Q_{16a^2}(7a)
&=-8096\tau a^2+3304\tau^2a-116\tau^3<0.
\end{aligned}
\tag{16}
\]

Increasing \(M\) decreases both values, since \(\partial_MQ_M(E)=4\tau-8E<0\) there. Also

\[
Q_M''(E)=192E-384a-480\tau>0\qquad(E\ge6a).
\tag{17}
\]

Strict convexity, negativity at \(6a\), and positive cubic leading coefficient give precisely one zero on this interval; (16) puts it above \(7a\). Thus \(Q_M<0\) on \([6a,\rho)\), and \(Q_M\ge0\) on \([\rho,\infty)\).

The root relation in (12) also implies

\[
M<4\rho^2.
\tag{18}
\]

For example, after multiplying by \(8\rho-4\tau>0\), the difference \(4\rho^2-M\) has numerator

\[
(192a+224\tau)\rho^2
+(96a^2-480a\tau-472\tau^2)\rho
-240a^2\tau+116\tau^3>0.
\tag{19}
\]

Here \(a\ge1,\ \tau<1/6,\ \rho>7a\) make the displayed sign immediate: the coefficient of \(\rho\) is positive, and the first term exceeds the only remaining negative term.

By (13), \(b\in[\rho-1,\rho)\subset[6a,\rho)\), and \(j_*<a+\rho\). On \([b,\rho]\), one has \(E\ge6\rho/7\), \(j_*\le8\rho/7\), and

\[
\begin{aligned}
\partial_EH_M(E,j_*)
&=384E^2-96j_*^2-960\tau E+472\tau^2-8M\\
&>\frac{6112}{49}\rho^2-160\rho>0.
\end{aligned}
\tag{20}
\]

We used (18), \(E\le\rho\), and \(\rho>7\). At the left endpoint,

\[
H_M(b,j_*)=Q_M(b)<0.
\tag{21}
\]

At the right endpoint, the coefficient of \(J^2\) in (5) is negative and \(j_*<\rho+a\), so \(H_M(\rho,j_*)>Q_M(\rho)=0\). This proves existence, uniqueness and (15).

For \(E\in[\eta,\rho]\), every physically allowed integer spin has \(|J|\le j_*\). The \(J^2\) coefficient is negative, so

\[
H_M(E,J)\ge H_M(E,j_*)\ge0.
\tag{22}
\]

For \(E\ge\rho\), the stronger continuous-spin comparison gives

\[
H_M(E,J)\ge H_M(E,E+a)=Q_M(E)\ge0.
\tag{23}
\]

This proves sufficiency. If \(G<\eta\), choose \(E\in(\max\{G,b\},\eta)\) and the actual integer spin \(J=j_*\). Then \(J<E+a\), while \(H_M(E,J)<0\) by (20)–(21). Thus necessity uses a primary with strictly positive chiral weights, rather than the excluded boundary \(J=E+a\). \(\square\)

The continuous boundary in (12) supplies a sufficient upper threshold. Integer spins reduce it by less than one unit, and (13)–(14) give the exact reduction. The strict physical inequality explains the ceiling minus one in (13).

## Optimization and asymptotic scale

On the entire threshold region,

\[
\partial_MH_M(E,J)=4(\tau-2E)<0.
\tag{24}
\]

Thus increasing \(M\) above its necessary vacuum value can only worsen primary positivity. The optimal threshold within the family is an infimum at \(M\downarrow M_0(a)\), since equality in (10) has zero vacuum action.

There is a small lattice distinction when evaluating that infimum. Let \(\rho_0=\rho(a,M_0(a))\), and define

\[
j_0=\lfloor a+\rho_0\rfloor.
\tag{25}
\]

The exact infimum

\[
\eta_0(a)=\inf_{M>M_0(a)}\eta(a,M)
\tag{26}
\]

is the zero of \(H_{M_0(a)}(E,j_0)\) in

\[
[j_0-a,\rho_0].
\tag{27}
\]

If \(a+\rho_0\) is not an integer, this zero is strictly interior. If \(a+\rho_0\) is an integer, it is the endpoint \(\eta_0=\rho_0\). To see the latter point, \(\rho(a,M)\) increases strictly with \(M\), so for \(M\) just above \(M_0\), equation (13) selects \(j_*=a+\rho_0\). Its zero tends to \(E=\rho_0\). Using the ceiling-minus-one rule at \(M=M_0\) itself would instead select the preceding spin and incorrectly lower the infimum of strictly positive-vacuum certificates.

The exact formulas now give

\[
\rho_0
=7a+\frac{43}{7}\tau+2s+O(a^{-1}),
\qquad
\rho_0-1\le\eta_0\le\rho_0.
\tag{28}
\]

For completeness, inserting \(M_0=16a^2+(52\tau+64s)a+O(1)\) and \(E=7a+k+O(a^{-1})\) into (12) leaves the coefficient

\[
a^2\left[1792k-11008\tau-3584s\right],
\tag{29}
\]

which fixes the constant in (28).

Consequently the infimum of dimension-gap thresholds furnished by this family with \(\Lambda^{\rm vac}>0\) satisfies

\[
\boxed{\;
g_{\rm cubic}(c):=a+\eta_0(a)
=8a+O(1)=\frac23c+O(1),\qquad
\lim_{c\to\infty}\frac{g_{\rm cubic}(c)}c=\frac23.
\;}
\tag{30}
\]

Although the infimum need not be attained by one strictly separating functional, every \(M>M_0\) gives a valid exact certificate at \(g=a+\eta(a,M)\). Taking their infimum yields the corresponding weak universal bound \(G_{\rm torus}(c)\le g_{\rm cubic}(c)\) for \(c\ge13\). An explicit parameter choice \(M=M_0+1\) already attains the asymptotic coefficient in (30). The established published bounds are stronger.

More generally, if \(M/a^2\to\mu\ge16\), then

\[
\frac{\rho(a,M)}a\longrightarrow
3+\sqrt{12+\frac{\mu}{4}},
\qquad
\frac{a+\eta(a,M)}c\longrightarrow
\frac{4+\sqrt{12+\mu/4}}{12}.
\tag{31}
\]

Increasing the leading parameter therefore cannot improve (30). If the parameter grows faster than \(a^2\), monotonicity still precludes a smaller limiting coefficient.

The obstruction comes from spin. At \(M/a^2\to16\), the scalar polynomial at \(E=ea,\ J=0\), after division by \(a^3\), tends to \(128e(e^2-1)\), whose positive root is \(e=1\). The physical near-boundary spin \(J=E+a+O(1)\) instead gives

\[
\frac{H_M(ea,J)}{a^3}
\longrightarrow32e(e-7)(e+1).
\tag{32}
\]

Proposition 1 realizes this obstruction with integer \(J\) and strictly positive \(\bar h=(E+a-J)/2\). It is not an artifact of imposing positivity at inadmissible continuous spins. The scalar root by itself would miss the scale of the full-class certificate.

## Scope and verification

This closes the quantitative question left open for the signed cubic in the [Fourier quotient route](fourier-quotient-route.md). The family escapes the earlier positive operator cone, but its optimally chosen parameter gives a gap far above C's required \(g=(1/12+\epsilon)c\). Because (3) exhausts the constant-\(A\) Fourier-odd cubic space after normalization, changing its signed cubic basis cannot remove this barrier for strictly positive-vacuum certificates. No optimization of additional zero-vacuum support arguments or integrality arguments is asserted.

Higher odd degree, a nonconstant nonnegative Fourier-even \(A\), and signed sums of different products remain outside this result. No degree-uniform obstruction or successful near-C construction for those families is inferred from the cubic.

* The exact vacuum numerator, its long division, all null-subtraction factors, and the primary polynomial were independently derived and separately checked.
* The exact integer-spin threshold, optimization at the strict vacuum boundary, lattice right limit, and large-\(a\) root expansion passed independent review.
* Whole-file review accepted the constant-\(A\) cubic exhaustion, finite-\(\mu\) limiting root, and infimum-to-\(G_{\rm torus}\) inference. Final wording explicitly limits the optimized class to strictly positive-vacuum certificates and the finite-charge bound to \(c\ge13\).
* All formulas use exact finite modular derivatives; no numerical optimizer, sampled positivity claim, or extra spectral hypothesis is involved.
* Status: accepted within the stated scope and frozen after review. Higher-degree and additional support or integrality arguments remain open.
