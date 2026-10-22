# Complete theta nome variation

Date: 2026-10-22. Status: uniform analytic logarithmic-nome derivative bounds for the full modular adjoint and complete theta contact pair. They prove the strict sign needed to make the mass-calibrated scalar threshold monotone. No numerical producer, parameter scan, or earlier certificate is executed.

The [entry](../ENTRY.md) was reread in full. The parameters are
\[
0<t\le T:=\frac1{20000},\qquad r=\sqrt t,
\qquad \frac3{10}\le m\le\frac8{25},
\qquad D=t\partial_t,
\tag{1}
\]
where every derivative in this note holds \(m\) fixed. Let \(M(t,m)\), \(K_{t,m}\), and
\[
c(t,m)=\int\mathcal B_t(\phi)K_{t,m}(\phi)\,\frac{d\phi}{2\pi}
\]
be the exact quantities of [full-modular-adjoint.md](full-modular-adjoint.md). The background \(\mathcal B_t\) includes every odd theta factor at its actual angle. Let \(n(t,m)>0\) be the unit positive-half contact mass from [complete-theta-contact.md](complete-theta-contact.md).

The conclusions are
\[
\boxed{Dc\ge\frac{61}{150}c,\qquad
|DM|<\frac1{125}\left(\frac tT\right)^2,}
\tag{2}
\]
\[
\boxed{W:=Dc+nDM>\frac{271}{700}c>\frac38c>0.}
\tag{3}
\]

## Adjoint derivative

Use the established response equation and its norm at radius one:
\[
e=e_0-\mathcal T^*e,\qquad
\|\mathcal T^*\|<\frac1{140},\qquad
\|e\|_1<\frac1{15}.
\tag{4}
\]
The ideal cap function \(F_m\), the equilibrium map \(\mathcal E_m\), and the linear response \(e\mapsto\delta F_e\) are independent of \(t\). Thus only the factors \(t^{k+l}\) are differentiated in
\[
e_0=\frac12\sum_{k,l\ge1}
k b_{kl}t^{k+l}[4-(F_m)_k]\mathcal E_mD_l,
\]
\[
\mathcal T^*e=\frac12\sum_{k,l\ge1}
k b_{kl}t^{k+l}(\delta F_e)_k\mathcal E_mD_l.
\tag{5}
\]
Here \(-\log F(q,w)=\sum b_{kl}q^kw^l\), \(b_{kl}\ge0\), and \(D_l(\phi)=1-\cos l\phi\). Recall the bounds
\[
|4-(F_m)_k|<\frac{17}{3},\qquad
k|(\delta F_e)_k|\le2m\|e\|_1,
\]
\[
\|\mathcal E_mD_l\|_1
\le\frac{4l^2\zeta^{l-1}}{1-m},
\qquad \zeta=3+\sqrt8,\quad \frac{29}{5}<\zeta<6.
\tag{6}
\]

Write
\[
L_{ij}(q,w)=\sum_{k,l\ge1}k^il^j b_{kl}q^kw^l.
\]
The coefficientwise majorant
\[
A_{\rm c}(q,w)=
\frac{100(100q)(100w)}{(1-100q)(1-100w)}
\]
has every Euler derivative needed for \(L_{12},L_{03},L_{22},L_{13}\) below \(1/50\) at
\(q\le T=1/20000\), \(w\le6T\). Explicitly those derivatives are
\(100M_i(1/200)M_j(3/100)\); the maximal additional one is
\(100M_1(1/200)M_3(3/100)<1/50\), where
\[
M_3(x)=\frac{x(1+4x+x^2)}{(1-x)^4}.
\]
The lower-order derivatives and the \((2,2)\) derivative satisfy the same bound. Positive logarithmic differentiation therefore gives
\[
L_{12},L_{03}<B_3:=\frac1{49}+\frac3{49^2}+\frac2{49^3},
\]
\[
L_{22},L_{13}<B_4:=
\frac1{49}+\frac7{49^2}+\frac{12}{49^3}+\frac6{49^4}.
\tag{7}
\]
All omitted modular coefficients are included in these geometric-series majorants.

Differentiating (5), the extra factor is \(k+l\). Equations (6)–(7) imply
\[
\|De_0\|_1
\le\frac{2(17/3)}{(17/25)(29/5)}(L_{22}+L_{13})
<\frac{67525000}{501537687}<\frac7{50},
\]
\[
\|D\mathcal T^*\|
\le\frac{4(8/25)}{(17/25)(29/5)}(L_{12}+L_{03})
<\frac{816000}{58000957}<\frac1{70}.
\tag{8}
\]
The uniformly convergent coefficient series and uniformly bounded inverse justify differentiation of (4). Consequently
\[
(I+\mathcal T^*)De=De_0-(D\mathcal T^*)e,
\]
\[
\boxed{
\|De\|_1<
\frac{7/50+(1/70)(1/15)}{1-1/140}
=\frac{2072}{14595}<\frac17.
}
\tag{9}
\]
This is an analytic operator estimate, not a finite-difference estimate.

## Price variation

At fixed \(m\), the ideal price does not vary with \(t\), and the correction is linear in \(e\). Thus
\[
DK_{t,m}=\delta K_{De}.
\]
The established response formula gives
\[
\left|\frac{\delta K_a}{K_m}\right|
\le3m^{3/2}\|a\|_1
\]
for any analytic response \(a\). Using (9), \(m\le8/25\), and \(\sqrt m<4/7\),
\[
\boxed{|DK_{t,m}|<\frac{96}{1225}K_m<\frac2{25}K_m.}
\tag{10}
\]
The bound includes the integrable endpoint singularities. The coefficient of the quadratic central pole is independent of \(t\), so its derivative introduces no new central singularity.

## Complete background derivative

For each odd \(j\), put
\[
a_j=r^j,\qquad A_j=\frac{a_j}{(1+a_j)^2},\qquad
C_j(\phi)=1-\cos(j\phi/2),
\]
\[
B_j(\phi)=-\frac12\log(1-2A_jC_j(\phi)),
\qquad \mathcal B_t=\sum_{j\ {
m odd}}B_j.
\]
The actual angle \(j\phi/2\) is retained. Since
\(-\log(1-x)\le x/(1-x)\) for \(0\le x<1\),
\[
DB_j
=\frac{(DA_j)C_j}{1-2A_jC_j}
\ge\frac{DA_j}{A_j}B_j
=\frac j2\frac{1-a_j}{1+a_j}B_j.
\]
Thus every factor satisfies
\[
DB_j\ge\frac{1-r}{2(1+r)}B_j>\frac{49}{100}B_j
\]
under (1), since \(r<1/140\) gives \((1-r)/(2(1+r))>139/282>49/100\). Hence
\[
\boxed{D\mathcal B_t\ge\frac{49}{100}\mathcal B_t.}
\tag{11}
\]
The normally convergent theta series permits termwise differentiation.

The exact price obeys \(K_{t,m}\ge(24/25)K_m\). Differentiate its complete-background cost and apply (10)–(11):
\[
\begin{aligned}
Dc
&=\int(D\mathcal B_t)K_{t,m}\,dm_\phi
+\int\mathcal B_t(DK_{t,m})\,dm_\phi\\
&\ge\frac{49}{100}c
-\frac2{25}\int\mathcal B_tK_m\,dm_\phi\\
&\ge\left(\frac{49}{100}-\frac1{12}\right)c
=\frac{61}{150}c.
\end{aligned}
\tag{12}
\]
Both differentiated pairings are dominated by integrable functions: the background vanishes quadratically at the central pole, and (m) is fixed at the square-root endpoints. No background factor has been discarded in this derivative estimate.

## Cap variation

The exact cap-shift formula from [full-modular-calibration.md](full-modular-calibration.md) is
\[
M=M_m-\sum_{l\ge1}h_lA_l,
\qquad h=g-\mathcal S(F_m+\delta F_e),
\tag{13}
\]
where \(A_l\) is an arcsine cosine moment. Both \(M_m\) and \(A_l\) are fixed under \(D\), and \(|A_l|\le1\). Therefore
\[
|DM|\le\sum_l|Dh_l|.
\]
Writing out the derivative gives the bound
\[
\sum_l|Dh_l|
\le\frac{17}{3}(L_{20}+L_{11})
+2m\|e\|_1(L_{10}+L_{01})
+2m\|De\|_1L_{00},
\tag{14}
\]
now evaluated at \((q,w)=(t,t)\), where \(L_{00}=-\log F\).

A sharper small-bidisk estimate needs only the first exact coefficient \(c_1=196884\). As proved in the calibration note, at \(q,w\le T\), every required derivative of \(1-F\) is bounded by
\[
100M_i(1/200)M_j(1/200)
-(10^6-196884)T^2<\frac1{1600},
\qquad 0\le i,j\le2.
\]
Consequently
\[
L_{00},L_{10},L_{01}<\frac1{1599},\qquad
L_{20},L_{11}<\frac1{1599}+\frac1{1599^2}.
\tag{15}
\]
Using (4), (9), and (15) in (14) proves the explicit rational estimate
\[
\boxed{
|DM|<
\frac{34}{3}\left(\frac1{1599}+\frac1{1599^2}\right)
+\frac{32}{375}\frac1{1599}
+\frac{16}{175}\frac1{1599}
<\frac1{125}.
}
\tag{16}
\]

## Positive combined derivative

The complete contact construction gives
\[
n\le\frac m4\|f\|_{1/2}
<\frac{41m}{40}A,
\qquad A=\frac r{(1+r)^2}.
\]
The lower price and the first theta factor give
\[
c\ge\frac{24}{25}A\int CK_m\,dm_\phi
\ge\frac6{25}A\sqrt m,
\qquad C=1-\cos(\phi/2).
\]
It follows that
\[
\frac nc<\frac{205}{48}\sqrt m<\frac{205}{84}.
\tag{17}
\]
Combining (12), (16), and (17),
\[
Dc+nDM
>\left(\frac{61}{150}-\frac{205}{84\cdot125}\right)c
=\frac{271}{700}c>\frac38c>0.
\tag{18}
\]
This proves (2)–(3) uniformly on the full rectangle (1).

## Calibrated consequence

Let \(m_*(v)\) solve the established mass-calibration equation
\[
\kappa(v)-M(t(v),m_*)-48c(t(v),m_*)=0.
\]
Use the exact identity \(\partial_m c=-(\partial_m M)n\), the strict derivative \(\partial_m M<0\), and \(48n<1\). Differentiation gives
\[
\boxed{
\frac{d}{dv}c(t(v),m_*(v))
=\frac{[W/t]t'(v)-n\kappa'(v)}{1-48n}.
}
\tag{19}
\]
Thus whenever \(t'(v)<0\), \(\kappa'(v)>0\), and the calibrated parameters remain in (1), the complete calibrated cost decreases strictly with \(v\). If additionally \((\kappa b)'(v)>0\), the scalar threshold function
\[
\kappa(v)b(v)-2c(t(v),m_*(v))
\]
increases strictly. This conclusion concerns the exact complete-background quantities and the full modular adjoint. It supplies the analytic sign needed for a single interval threshold certificate; this note does not execute that certificate or make a new numerical claim for the physical spectral bound.

## Scaling toward the cusp

For completeness, the scaled cap derivative in (2) follows from the same proof and is stronger than its unscaled intermediate estimate (16). Put \(s=t/T\le1\). Every coefficient in the positive majorants for \(e_0(t)\), \(\mathcal T^*(t)\), and their logarithmic derivatives contains \(t^{k+l}\), with \(k+l\ge2\). Consequently
\[
\|e_0(t)\|_1<\frac{s^2}{16},\quad
\|\mathcal T^*(t)\|<\frac{s^2}{140},\quad
\|De_0(t)\|_1<\frac{7s^2}{50},\quad
\|D\mathcal T^*(t)\|<\frac{s^2}{70}.
\tag{20}
\]
The resolvent estimate retains this factor:
\[
\|e(t)\|_1<\frac{s^2}{15},\qquad
\|De(t)\|_1<\frac{s^2}{7}.
\tag{21}
\]
Likewise every \(L_{ij}(t,t)\), including \(L_{00}\), is at most \(s^2\) times its positive upper majorant at \((T,T)\). In (14), the term independent of \(e\) therefore gains \(s^2\); the other two terms gain \(s^4\). Bounding \(s^4\le s^2\) in the rational estimate (16) proves
\[
\boxed{|DM(t,m)|<\frac{s^2}{125}.}
\tag{22}
\]
The cap-shift estimate from the calibration proof scales in the same way:
\[
\left|M(t,m)-(m^{-1/2}-1)\right|<\frac{s^2}{280}.
\tag{23}
\]
No lower bound on \(t\) was used in any estimate. All operator and density constants are uniform for \(0<t\le T\).

There is also a useful absolute lower bound for the complete cost. Since \(\sqrt m>1/2\) and \((1+r)^2<27/25\),
\[
c\ge\frac6{25}\frac r{(1+r)^2}\sqrt m>\frac r9.
\tag{24}
\]
From (12), (22), and \(s^2=(r/\sqrt T)^4\le r/\sqrt T\),
\[
\begin{aligned}
DM+48Dc
&>\frac{488}{25}c-\frac{s^2}{125}\\
&>\left(\frac{488}{225}-\frac1{125\sqrt T}\right)r\\
&>\left(\frac{488}{225}-\frac87\right)r
=\frac{1616}{1575}r>0.
\end{aligned}
\tag{25}
\]
Here \(1/(125\sqrt T)=\sqrt{20000}/125<8/7\) is an exact rational-square comparison.

## Continuation beyond the local calibration box

Write \(q(v,m)=\kappa(v)-M(t(v),m)-48c(t(v),m)\). At fixed \(m\), (25) implies
\[
\boxed{
\partial_v q(v,m)
=\kappa'(v)-[DM+48Dc]\frac{t'(v)}{t(v)}>0
}
\tag{26}
\]
whenever \(t'(v)<0\) and \(\kappa'(v)>0\). The previously proved mass derivative \(\partial_m q>1\) also remains uniform for \(0<t\le T\): its proof used only this upper bound on \(t\), the fixed \(m\) interval, and the uniform contact mass bound.

Starting at any calibrated point with \(3/10<m_*<8/25\), the implicit calibrated branch therefore decreases strictly with \(v\). It continues until it reaches \(m=3/10\), or until the endpoint of the \(v\) domain. It cannot escape through \(m=8/25\), because \(q\) increases with \(v\). Along this branch, (19) proves that \(c_*(v)\) decreases. If \((\kappa b)'(v)>0\), the calibrated excess \(\kappa b-2c_*\) increases strictly.

After a first crossing of \(m_*=3/10\), keep \(m=3/10\) fixed. Equation (26) gives \(q(v,3/10)\ge0\) thereafter. The fixed-\(m\) cost decreases because \(Dc>0\) and \(t'<0\), so \(\kappa b-2c(t(v),3/10)\) continues to increase. Thus an already positive calibrated excess cannot become feasible again at remote larger \(v\): in the necessary inequality
\[
\kappa b+q(v,m)N\le2c(t(v),m),\qquad N\ge0,
\tag{27}
\]
the nonnegative mass term may be dropped after the crossing, and the fixed-parameter excess is still positive.

For the vacuum scalar functions, \(t(v)\to0\) and \(\kappa(v)\to1\) as \(v\uparrow1\). The upper background bound gives \(c(t,m)=O(\sqrt t)\) uniformly on the compact \(m\) interval, and (23) gives
\[
q(v,3/10)\longrightarrow
2-\sqrt{10/3}>0.
\tag{28}
\]
Hence a calibrated branch that starts above \(3/10\) does reach that boundary before \(v=1\). This establishes the claimed global scalar continuation. Its exclusion scope is exactly the shape class for which the continuous dual inequality (27) has been established; the derivative argument itself makes no additional assumption about root radii.
