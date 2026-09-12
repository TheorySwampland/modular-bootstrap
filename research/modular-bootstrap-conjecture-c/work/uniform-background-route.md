# Positivity obstruction for the uniform background completion

Date: 12 September 2026. This note excludes the unreplaced all-index family in [background-row-route.md](background-row-route.md). Its original spectrum at

\[
x=\frac12+\frac{\sqrt2}{8}<1
\]

consists of eight spin-zero charges from the first metric and no charges from any other index or the base. An elementary all-index classification proves this statement without a finite numerical search. The algebraic separation and shrinking-test argument then gives a limit of \(-4K\) for the full primary distribution, for every integer \(K\geq2\) and every permitted dyadic scalar sequence.

This is a positivity obstruction for the stated signed completion. Together with [background-positivity-route.md](background-positivity-route.md), it excludes both the uniform first metric and the proposed \(G_\gamma\) replacement. It does not exclude arbitrary background-field row seeds or additional modular corrections.

## Family and target

Fix \(K\geq2\), put

\[
B=B_*\oplus0_{K-2},
\qquad B_*=\frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad G_{\rm b}=\sqrt2 I_K,
\]

and use the same formula at every integer \(M\geq1\):

\[
\begin{gathered}
k=\lfloor\sqrt M\rfloor,\qquad
\ell=\lfloor M/k\rfloor,\qquad r=M-k\ell,\qquad N=k^2+1,\\
n_M=(k,1)^T,\qquad p_M=(\ell,r)^T,\qquad
v_M=p_M-B_*n_M,\\
G_M=
\left[\frac{v_Mv_M^T}{M}
+\sqrt2\left(I_2-\frac{n_Mn_M^T}{N}\right)\right]
\oplus\sqrt2 I_{K-2}.
\end{gathered}
\tag{1}
\]

The spectator block is omitted at \(K=2\). In particular, the first block at \(M=1\) is

\[
G_1^{(2)}
=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}
+\frac{\sqrt2}{2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{2}
\]

Its pure momentum charges \(p=\pm e_1,\pm e_2\), \(n=0\), have dimension

\[
x=\frac12+\frac{\sqrt2}{8}.
\tag{3}
\]

Use the square-divisor coefficients \(w_M\) from the background row construction, so that

\[
2w_M\in\mathbb Z,\qquad w_1=-K/2.
\]

The completion under investigation is

\[
\mathcal F_K
=Z_{G_{\rm b},B}
+\sum_{M\geq1}w_M
\left(Z_{G_M,B}-Z_{(1+t_M)G_M,B}\right),
\qquad
t_M=\pi2^{-L_M}>0,\quad |w_M|t_M\leq2^{-M}.
\tag{4}
\]

The integers \(L_M\) may satisfy any further smallness conditions used to obtain the two exact vacuum rows. No distinctness condition on the scales is imposed. The zero-weight groups can be discarded; for every remaining group,

\[
t_M\leq2^{1-M}\leq1.
\tag{5}
\]

The normally convergent function (4) and its normalized state distribution \(\sigma_K\) are defined as in the background note. Let \(\nu_K\) denote the candidate nonvacuum Virasoro-primary distribution.

## Complete original charge classification

For a first-block charge, write \(z=(a,b)\), \(u=(c,d)\), and

\[
q=z-B_*u.
\]

Using \(n_M^Tv_M=M\), the direct metric and its inverse give

\[
\begin{aligned}
\Delta_M={}&
\frac{(q^Tn_M)^2+(v_M^Tu)^2}{2M}\\
&+\sqrt2\left[
\frac{N\det(v_M,q)^2}{4M^2}
+\frac{\det(n_M,u)^2}{2N}
+\frac{|p_\perp|^2}{4}
+\frac{|n_\perp|^2}{2}
\right].
\end{aligned}
\tag{6}
\]

Every term in both rational coefficients is nonnegative. A nonzero spectator momentum contributes at least \(1/4\) to the coefficient of \(\sqrt2\), and a nonzero spectator winding contributes at least \(1/2\). Both exceed the target coefficient \(1/8\). Thus every charge at \(x\) has zero spectator components. Oscillator levels also vanish because \(x<1\).

Define four integers

\[
\begin{aligned}
X&=2q^Tn_M=k(2a-d)+2b+c,\\
Y&=2v_M^Tu=(2\ell-1)c+(2r+k)d,\\
E&=4\det(v_M,q)
=(2\ell-1)(2b+c)-(2r+k)(2a-d),\\
D&=\det(n_M,u)=kd-c.
\end{aligned}
\tag{7}
\]

Equating both rational coefficients in (6) to those in (3) is equivalent to

\[
X^2+Y^2=4M,\qquad
N^2E^2+32M^2D^2=8M^2N.
\tag{8}
\]

The first equation forces \(X,Y\) to be even. Since \(X\equiv Y\equiv D\pmod2\), the integer \(D\) is even as well. The second equation gives

\[
\left(\frac{NE}{2M}\right)^2=2N-8D^2.
\tag{9}
\]

A rational number whose square is an integer is itself an integer. The integer \(NE/(2M)\) has an even square, so it is even. Equation (9) then implies that \(N\) is even, hence \(k\) is odd. The same coefficient equations give

\[
|Y|\leq2\sqrt M,\qquad |D|\leq\frac{\sqrt N}{2}.
\tag{10}
\]

Suppose first that \(k\geq3\). The exact inverse of the two winding expressions in (7) is

\[
d=\frac{Y+(2\ell-1)D}{2M}.
\]

Using \(M\geq k\ell\geq k^2\) and (10) gives

\[
|d|
\leq\frac1{\sqrt M}
+\frac{(2\ell-1)\sqrt N}{4M}
\leq\frac1k+\frac{\sqrt{k^2+1}}{2k}
<1.
\tag{11}
\]

Thus \(d=0\). Now \(Y=(2\ell-1)c\), so

\[
|c|\leq\frac{2\sqrt M}{2\ell-1}
\leq\frac{2\sqrt{k^2+2k}}{2k-1}<2.
\tag{12}
\]

Here \(M<(k+1)^2\) gives \(M\leq k^2+2k\). Since \(D=-c\) is even, (12) forces \(c=0\). Every target charge with \(k\geq3\) would therefore be pure momentum.

For any pure momentum charge, (8) reduces to \((ka+b)^2=M\). Since \(k=\lfloor\sqrt M\rfloor\), this forces \(M=k^2\). The second equation in (8) becomes

\[
(k^2+1)E^2=8k^4.
\tag{13}
\]

Because \(\gcd(k^2+1,k)=1\), it follows that \(k^2+1\) divides \(8\). The only positive integer \(k\) with this property is \(k=1\). This rules out every \(k\geq3\). Even \(k\) was already excluded by (9).

It remains to consider \(k=1\), so \(M\in\{1,2,3\}\), \(r=0\), and \(N=2\). Equation (10) forces \(D=0\), hence \(u=s(1,1)\) for an integer \(s\). Then \(Y=2Ms\), and (8) gives \(Ms^2\leq1\). For \(M=2,3\), this forces \(s=0\), after which \(X^2=4M\) is impossible. Consequently only \(M=1\) contributes.

At \(M=1\), the same equations give the complete list

\[
\begin{array}{ll}
u=0:&z=\pm e_1,\ \pm e_2,\\
u=s(1,1),\ s=\pm1:&z=(0,0)\ \text{or}\ (s,-s).
\end{array}
\tag{14}
\]

To check the last step directly, \(D=0\) gives \(u=s(1,1)\), while \(X=2(a+b)\), \(Y=2s\), and \(E=2(b-a+s)\). Thus \((a+b)^2+s^2=1\) and \((b-a+s)^2=1\). For \(s=0\), these give the four pure momentum charges; for \(s=\pm1\), they give the other four charges in (14). All eight have spin \(z^Tu=0\).

This classification used only integer arithmetic and the exact coefficient equations. It did not assume spin zero in advance and did not use a finite enumeration.

## Separation from the remaining endpoint spectrum

The base charge dimensions are

\[
\Delta_{G_{\rm b},B}(p,n)
=\sqrt2\left(\frac{|p-Bn|^2}{4}+\frac{|n|^2}{2}\right).
\tag{15}
\]

Adding oscillator levels gives a nonnegative integer rational coefficient, so the base has no state at \(x\), whose rational coefficient is \(1/2\).

For every original metric (1), a common denominator of both coefficients in (6), including oscillator shifts, is

\[
Q_M=64M^2N\leq128M^3.
\tag{16}
\]

Indeed, \(q,v_M\) are half-integral, \(\det(v_M,q)\) is quarter-integral, and the needed denominators divide \(8M\), \(64M^2\), \(2N\), and \(4\). Write an original endpoint as

\[
e=\frac{U_M+\sqrt2 V_M}{Q_M},
\qquad U_M,V_M\in\mathbb Z_{\geq0}.
\tag{17}
\]

On a fixed bounded energy window \(e\leq R\), both \(U_M,V_M\) are \(O_R(Q_M)\). For \(M\geq2\), the classification proves \(e\ne x\). Thus the algebraic integer

\[
(8U_M-4Q_M)+\sqrt2(8V_M-Q_M)
\]

has nonzero integer norm. Its conjugate has absolute value \(O_R(Q_M)\), which gives

\[
|e-x|\geq c_RQ_M^{-2}\geq c_R'M^{-6}
\qquad(M\geq2).
\tag{18}
\]

No quantitative transcendence theorem is needed.

Every nonzero-charge perturbed endpoint misses \(x\). At an original metric, put

\[
A=\frac12(p-Bn)^TG_M^{-1}(p-Bn),\qquad
C=\frac12n^TG_Mn.
\]

These are algebraic, nonnegative, and not both zero for a nonzero charge. At scale \(\sigma=1+t_M\), an endpoint with oscillator level \(j\) is

\[
e_\sigma=\frac A\sigma+C\sigma+j.
\tag{19}
\]

An algebraic value of \(e_\sigma\) would give a nonzero algebraic polynomial \(C\sigma^2+(j-e_\sigma)\sigma+A=0\) for the transcendental number \(\sigma=1+\pi2^{-L_M}\), a contradiction. This includes \(A=0\) and \(C=0\). The zero-charge oscillator endpoints are integers and also miss \(x\).

## Extraction from the infinite distribution

The uniform metric bounds \(I/16\preceq G_M\preceq9I\), together with (5), put every active scaling path between \(I/16\) and \(18I\). At fixed \(B\), one therefore has

\[
\Delta_{\sigma G_M,B}(p,n)
\geq\frac1{72}\left(|p|^2+|n|^2\right),
\qquad
|\partial_\sigma\Delta_{\sigma G_M,B}(p,n)|
\leq C\left(|p|^2+|n|^2\right),
\tag{20}
\]

uniformly in \(M\) and \(1\leq\sigma\leq1+t_M\). For the first inequality, the sum of the two energy terms is at least \((|p-Bn|^2+|n|^2)/36\), and \(|p|^2+|n|^2\leq2(|p-Bn|^2+|n|^2)\) because \(\|B\|=1/2\). The derivative bound follows directly from (19).

Fix a neighborhood of \(x\) with upper endpoint below one. Any pair having an endpoint there has no oscillator excitation and belongs to a fixed finite set of charge vectors, uniformly in \(M\). Its other endpoint lies in a fixed bounded energy window. On that finite set, (4), (5), and (20) give both

\[
|e_{1+t_M}-e_1|\leq C_R2^{-M},
\qquad
\sum_{\text{relevant charge}}|w_M|\,
|e_{1+t_M}-e_1|\leq C_{R,K}2^{-M}.
\tag{21}
\]

These bounds include pairs meeting the neighborhood with either endpoint. They control the paired distribution without asserting summability of the absolute endpoint masses.

Choose nonnegative smooth bumps \(\phi_\varepsilon\) with

\[
\phi_\varepsilon(x)=1,\qquad
0\leq\phi_\varepsilon\leq1,\qquad
\operatorname{supp}\phi_\varepsilon\subset(x-\varepsilon,x+\varepsilon),
\qquad
\|\phi_\varepsilon'\|_\infty\leq C_\phi/\varepsilon.
\tag{22}
\]

For sufficiently large \(M_0\), the individual displacement in (21) is less than half the separation in (18) for all \(M\geq M_0\). Both endpoints in those groups are then at distance at least \((c/2)M^{-6}\) from \(x\). Set

\[
N(\varepsilon)
=\left\lfloor\left(\frac{c}{4\varepsilon}\right)^{1/6}\right\rfloor.
\]

The groups \(M_0\leq M\leq N(\varepsilon)\) vanish against \(\phi_\varepsilon\). The remaining tail satisfies

\[
\left|\sum_{M>N(\varepsilon)}
\langle\sigma_{K,M},\phi_\varepsilon\rangle\right|
\leq\frac{C_K}{\varepsilon}\sum_{M>N(\varepsilon)}2^{-M}
\leq\frac{C_K'}{\varepsilon}2^{-N(\varepsilon)}
\longrightarrow0.
\tag{23}
\]

The base and finitely many groups below \(M_0\) are locally finite signed measures. Their ordinary atom-extraction limit receives precisely the eight original first-metric contributions in (14). Equations (15) and (19) exclude all base and perturbed contributions. Hence

\[
\boxed{\displaystyle
\lim_{\varepsilon\downarrow0}
\langle\sigma_K,\phi_\varepsilon\rangle
=8w_1=-4K.}
\tag{24}
\]

The energy tests can be multiplied by a nonnegative compact spin cutoff equal to one near zero to give ambient compactly supported tests. Since \(0<\Delta<1\) admits only integer spin zero, this does not change the pairing. Equation (24) is a statement about the full distribution despite possible accumulation of other endpoint energies.

## Primary consequence and scope

Write \(\prod_{n\geq1}(1-q^n)=\sum_{a\geq0}c_aq^a\), with integer \(c_a\), and let \(\tau_{a,b}\) translate the two weights by \((a,b)\). The exact primary distribution is

\[
\nu_K=\sum_{a,b\geq0}c_ac_b\,\tau_{a,b}\sigma_K
-\left[\delta_{(0,0)}-\delta_{(1,0)}
-\delta_{(0,1)}+\delta_{(1,1)}\right].
\tag{25}
\]

Only finitely many translates meet a bounded energy window. Every nonidentity translate raises the dimension by at least one, and the vacuum polynomial has no support in \(0<\Delta<1\). Therefore \(\nu_K=\sigma_K\) throughout that band, and (24) gives the identical primary limit

\[
\lim_{\varepsilon\downarrow0}
\langle\nu_K,\phi_\varepsilon\rangle=-4K<0.
\tag{26}
\]

This violates positivity on nonnegative smooth tests. The uniform completion (4) consequently does not belong to \(\mathcal T_K\) for any \(K\geq2\), regardless of the further smaller dyadic choices used to ensure the exact vacuum projections.

The proof covers the fixed base, background, original metrics, and scalar perturbation class stated in (1)–(4). It allows arbitrary endpoint degeneracies away from the target and arbitrary coincidences among different perturbed spectra. Different original metrics, a compensating base or additional signed modular terms, and nonscalar perturbations are not excluded. No assertion about the conjectural asymptotic bound follows.

## Verification

The all-index classification received independent arithmetic checks, including the linear inversion, parity restriction, divisibility step, and all eight target charges. Two independent reviewers then read the complete artifact and accepted every equation and the full passage from algebraic separation to the primary limit \(-4K\), including the spectator, zero-weight, and \(A=0\) cases. Review clarified that the lower bound after (20) applies to the sum of the energy terms; no mathematical correction or additional assumption was needed. Math delimiters, equation numbering, and whitespace were checked. The proof uses no finite enumeration or quantitative transcendence theorem. This note is frozen.
