# Full modular mass calibration

Date: 2026-10-21. Status: the full modular adjoint has a unique mass-canceling parameter in a fixed narrow interval around the current construction. The derivative identity below also matches the complete-background contact primal to the continuous dual at the reference circle. This does not improve the physical bound or prove full radial and vacuum feasibility.

The companion [complete-theta-radius.md](complete-theta-radius.md) proves the limiting contact measure's complete primary damping on every required radius. The successor [physical theorem](complete-theta-physical.md) supplies positive-width transfer, its stationary reward, the vacuum condition and the real-phase condition at a fixed strict point. The [variation theorem](complete-contact-variation.md) proves the calibrated arc's unique maximal contact capacity with explicit quadratic loss.

The [entry](../ENTRY.md) was reread. This note uses the established [full modular adjoint](full-modular-adjoint.md) and the new [complete theta contact](complete-theta-contact.md). It executes no numerical producer, scan, or earlier certificate.

## Calibration theorem

Use \(M(t,m)\), the positive angular price \(K_{t,m}\), and the complete-background cost
\[
c(t,m)=\int\mathcal B_t(\phi)K_{t,m}(\phi)\,\frac{d\phi}{2\pi}
\]
from the adjoint theorem. Define
\[
q(t,\kappa,m)=\kappa-M(t,m)-48c(t,m).
\tag{1}
\]
For
\[
\frac{67}{10000}\le\sqrt t\le\frac{69}{10000},
\qquad
\frac{419}{500}\le\kappa\le\frac{839}{1000},
\tag{2}
\]
there is a unique
\[
\boxed{m_*(t,\kappa)\in
\left(\frac{61}{200},\frac{63}{200}\right)}
\tag{3}
\]
with \(q(t,\kappa,m_*)=0\). Uniqueness holds throughout \(3/10\le m\le8/25\).

Let \(n(t,m)\) be the positive-half mass of the unit complete-background contact measure. The exact derivative identities are
\[
\boxed{\partial_m c=-(\partial_m M)n,\qquad
\partial_m q=-(\partial_m M)(1-48n).}
\tag{4}
\]
The bounds below prove \(\partial_m M<-12/5\). The contact construction gives \(n<47/5000\), so
\[
\partial_m q>\frac{4116}{3125}>1.
\tag{5}
\]
In particular, the mass calibration is stable and monotone, rather than an unverified root of a sampled objective.

## Cap derivative

Recall the adjoint decomposition
\[
F=F_m+\delta F_e,\qquad
\widetilde F=(I+\mathcal S)F-g,
\]
\[
e=e_0-\mathcal T^*e,\qquad
\|\mathcal T^*\|<\frac1{140},\qquad
\|e\|_1<\frac1{15}.
\tag{6}
\]
The response field is \(h=g-\mathcal S(F_m+\delta F_e)\). If \(A_l(m)\) denotes the \(l\)-th cosine moment of the normalized full arcsine charge on the contact interval, then the cap shift has the useful formula
\[
M=M_m+\delta M,\qquad
M_m=m^{-1/2}-1,\qquad
\boxed{\delta M=-\sum_{l\ge1}h_lA_l.}
\tag{7}
\]
Indeed, the response charge has zero mass. Its logarithmic potential integrates to zero against the normalized arcsine equilibrium charge. Integrating the response equation
\(\operatorname{Re}\delta F_e=h+\delta M\)
against that charge proves (7).

The arcsine parametrization gives
\[
|A_l|\le1,\qquad |A_l'|\le l^2.
\tag{8}
\]
The latter follows by differentiating
\(T_l(1-2m\sin^2 u)\), using \(|T_l'|\le l^2\), and averaging \(\sin^2u\).

The ideal boundary slack \(g_m\) decreases pointwise as \(m\) increases. Its derivative is integrable at the moving endpoint; there is no boundary mass because the slack vanishes there. Since its mean is \(M_m\),
\[
|(F_m)_k'|\le -2M_m'=m^{-3/2}<\frac{25}{4}.
\tag{9}
\]

All coefficients in (6) depend differentiably on \(m\) in the stated interval. This can be seen directly from the uniformly convergent coefficient series and the uniformly bounded resolvent. The following bounds make that dependence quantitative. Write
\[
d_0=\frac{17}{25},\qquad \zeta_0=\frac{29}{5},\qquad
\ell_{02}=\frac1{49}+\frac1{49^2},
\]
\[
\ell_{12}=\frac1{49}+\frac3{49^2}+\frac2{49^3},\qquad
\ell_{22}=\frac1{49}+\frac7{49^2}
+\frac{12}{49^3}+\frac6{49^4}.
\tag{10}
\]
The adjoint Cauchy majorant bounds every required derivative \(A_{ij}\), \(0\le i,j\le2\), by \(1/50\) at \(q\le1/20000\), \(w\le6/20000\). Positive differentiation of \(-\log(1-A)\) therefore gives (10); the coefficients \(1,7,12,6\) in the fourth derivative are the corresponding partition coefficients.

For the response coefficients, differentiation at fixed analytic \(e\) gives
\[
k|(\partial_m\delta F_e)_k|
\le\left[\frac2{1-m}+3mk^2\right]\|e\|_1.
\tag{11}
\]
To check it, differentiate
\[
(\delta F_e)_k=\frac4k[M_k(e)-n(e)A_k].
\]
The soft-edge parametrization \(x=\sqrt m\,s\) gives
\[
|\partial_m n(e)|\le\frac{\|e\|_1}{4(1-m)},
\]
\[
|\partial_m M_k(e)|
\le\left[\frac1{4(1-m)}+\frac{mk^2}{2}\right]\|e\|_1,
\]
and (8) supplies the remaining term.

The equilibrium map satisfies
\[
\|\partial_m\mathcal E_mD_l\|_1
\le\frac{4l^2\zeta^{l-1}}{(1-m)^2},
\qquad \zeta=3+\sqrt8.
\tag{12}
\]
Using (9)–(12) in the differentiated equation (6) gives
\[
\|e_0'\|
\le
\frac2{d_0\zeta_0}
\left[\frac{25}{4}+\frac{17}{3d_0}\right]\ell_{12}
<\frac16,
\]
\[
\|\partial_m\mathcal T^*\|
\le
\frac2{d_0\zeta_0}
\left[\frac2{d_0}\ell_{02}
+\frac{24}{25}\ell_{22}\right]
+\frac1{140d_0}
<\frac3{50}.
\tag{13}
\]
Hence
\[
\|e'\|_1
<
\frac{1/6+(3/50)(1/15)}{1-1/140}
<\frac15.
\tag{14}
\]
These are fixed rational inequalities; no numerical differentiation is used.

At the smaller bidisk \(q,w\le1/20000\), the same majorant gives \(A_{ij}<1/300\) for \(i,j\le2\). Put
\[
a_0=a_1=\frac1{299},\quad
a_2=\frac1{299}+\frac1{299^2},\quad
a_{12}=\frac1{299}+\frac3{299^2}+\frac2{299^3}.
\]
The value \(a_0\) bounds \(L\) itself using \(-\log(1-A)\le A/(1-A)\). Equations (7)–(9), (11), and (14) now imply
\[
\begin{aligned}
|\delta M'|
\le{}&
\frac{25}{4}a_1+
\left[\frac{2}{15d_0}+\frac{16}{125}\right]a_0
+\frac{8}{125}a_2\\
&+\frac{17}{3}a_{12}
+\frac{16}{375}a_2
<\frac1{20}.
\end{aligned}
\tag{15}
\]
Here the first line bounds \(\sum_l|h_l'|\), and the second bounds \(\sum_l l^2|h_l|\). Thus
\[
\boxed{
M'=-\frac1{2m^{3/2}}+\delta M'<-\frac{12}{5}
}
\qquad(3/10\le m\le8/25).
\tag{16}
\]

## Reciprocity derivative

The identity (4) can be proved without differentiating the endpoint singularity of \(K\). Fix \(m_1<m_2\), and let \(\nu_2\) be the unit complete-background contact measure at \(m_2\), with mass \(n_2\). Its contact arc contains the support of \(K_{t,m_1}\).

Use the exact pricing identity, first with roots at \(\rho t\), and then take the integrated one-sided limit \(\rho\uparrow1\). The central Poisson reward is retained in this order of limits. Pairing the complete primal contact equation with \(K_{t,m_1}\), and using the established identity
\[
R_2=c_2+(M_2-\kappa)n_2,
\]
gives
\[
c_1=c_2+(M_2-M_1)n_2+
\int_{\theta_{m_1}<\theta<\theta_{m_2}}
\widetilde g_{m_1}(\theta)\,d\nu_2(\theta).
\tag{17}
\]
The full cap slack obeys
\[
\frac34g_{m_1}\le\widetilde g_{m_1}\le\frac54g_{m_1}.
\]
On the added arc it is bounded by a constant times \(\sqrt{u-m_1}\). The positive contact density is bounded by a constant times \(\sqrt{m_2-u}\); these constants can be chosen uniformly on the compact parameter interval. Consequently the final integral in (17) is
\[
O\!\left(\int_{m_1}^{m_2}
\sqrt{u-m_1}\sqrt{m_2-u}\,du\right)
=O((m_2-m_1)^2).
\tag{18}
\]
Divide (17) by \(m_2-m_1\) and take the limit. This proves
\[
c'=-M'n.
\]
The zero-mass coefficient then differentiates exactly as in (4). Positivity and the mass bound \(n<47/5000\) from the complete-contact construction prove (5).

## Endpoint sign

A small improvement of the cap-value estimate is enough to bracket the root. Retain just the exact coefficient \(c_1=196884\), and use the Cauchy bound for every higher coefficient. At \(q,w\le T=1/20000\), every derivative \(A_{ij}\), \(i,j\le2\), is bounded by
\[
100M_i(1/200)M_j(1/200)
-(10^6-196884)T^2<\frac1{1600}.
\tag{19}
\]
Here the \(M_i\) are the geometric moments used in the adjoint proof. The largest displayed bound occurs at \(i=j=2\), so (19) is a single rational inequality. In particular, both \(L\) and \(L_{10}\) are bounded by \(1/1599\). Equation (7) yields
\[
|\delta M|
\le\frac{17/3+16/375}{1599}
=\frac{2141}{599625}
<\frac1{280}.
\tag{20}
\]

The complete theta background gives useful cost bounds without evaluating an elliptic integral. Put \(a=\sqrt t\) and \(A=a/(1+a)^2\). On the folded interval,
\[
\mathcal B_t\ge AC,\qquad
\mathcal B_t\le
\frac{a}{(1-a)^2}
\left(\sum_{j\ {\rm odd}}j^2a^{j-1}\right)C.
\]
For \(a\le69/10000\),
\[
\sum_{j\ {\rm odd}}j^2a^{j-1}
=\frac{1+6a^2+a^4}{(1-a^2)^3}
<\frac{1001}{1000}.
\tag{21}
\]
The ideal price satisfies
\[
\frac{\sqrt m}{4}
\le\int CK_m\,dm_\phi
\le\sqrt m\left[\frac14+\frac{m}{32(1-m)}\right].
\tag{22}
\]
For the upper bound, use
\[
\frac{1-\sqrt{1-u}}u
\le\frac12+\frac{u}{8(1-u)}
\]
in the elementary arcsine integral for the pairing. Combining (4) of the adjoint theorem with (21)–(22) gives
\[
\frac{24}{25}A\frac{\sqrt m}{4}
\le c\le
\frac{26}{25}\frac{1001}{1000}
\frac{a}{(1-a)^2}\sqrt m
\left[\frac14+\frac{m}{32(1-m)}\right].
\tag{23}
\]

At \(m_-=61/200\), use \(69/125<\sqrt{m_-}<553/1000\). Equations (2), (20), and (23) give the rational upper bound
\[
\begin{aligned}
q(m_-)
<&\frac{839}{1000}
-\left(\frac{1000}{553}-1\right)+\frac1{280}\\
&-\frac{288}{25}
\frac{67/10000}{(1+67/10000)^2}\frac{69}{125}
<-\frac1{200}.
\end{aligned}
\tag{24}
\]
At \(m_+=63/200\), use
\(5612/10000<\sqrt{m_+}<5613/10000\). The corresponding rational lower bound is
\[
\begin{aligned}
q(m_+)
>&\frac{419}{500}
-\left(\frac{10000}{5612}-1\right)-\frac1{280}\\
&-48\frac{26}{25}\frac{1001}{1000}
\frac{69/10000}{(1-69/10000)^2}
\frac{5613}{10000}
\left[\frac14+\frac{63/200}{32(1-63/200)}\right]
>\frac1{2000}.
\end{aligned}
\tag{25}
\]
Continuity proves existence. The derivative bound (5) proves uniqueness throughout the larger interval. This establishes (3) using exact inequalities rather than a parameter search.

## Reference-circle match and scope

At the calibrated \(m_*\), the necessary inequality from the adjoint theorem becomes
\[
\boxed{\kappa b\le2c(t,m_*).}
\tag{26}
\]
It applies to arbitrary positive mixtures of nonreal roots with \(|w|\le1/2000\), provided they satisfy the complete primary angular condition at \(q=t\) and the stationary reward equation.

The positive complete-background contact measure satisfies
\[
R=c+(M-\kappa)n=c(1-48n)>0.
\tag{27}
\]
Its limiting reference-circle normalization therefore has
\[
\frac{\kappa b}{R}(1-48n)=\frac{\kappa b}{c}.
\tag{28}
\]
Thus the mass-free dual threshold and the limiting complete-background contact threshold agree exactly at that circle. This is a structural match; the value of the remaining scalar threshold has not been evaluated here.

The real central root is still treated by an integrated one-sided limit, followed by an admissible fixed positive cut when constructing physical multipliers. Full-radius primary feasibility, vacuum feasibility, and the real-phase conditions at the matched threshold are not established by this note. Nor does it cover roots outside the stated cusp disk. The physical upper bound remains \(0.11631552\), and the sharp spectral constant remains unresolved.
