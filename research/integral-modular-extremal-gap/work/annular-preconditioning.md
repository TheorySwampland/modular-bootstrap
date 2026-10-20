# Annular preconditioning

This note extends the immutable-prefix obstruction in [boost-prefix.md](boost-prefix.md) to every fixed macroscopic annulus above the canonical thermal saddle. The result uses the actual positive modular input. It shows that preconditioning confined near \(E=a\) cannot restore the original canonical vacuum while leaving later macroscopic annuli unchanged.

There is also a positive result: source-adapted thinning of the actual boosted measure can satisfy any fixed finite family, or \(O(\sqrt a)\) suitably separated radial thermal crossing identities, while retaining a fraction \(1-O(a^2m_2)\) of the measure. The argument does not treat a linearly growing family of full crossing jets, control all angular crossing identities, or construct an exactly modular positive spectrum.

## Setting

Let \(a=(c-1)/12\), and let \(\nu_a\) be an admissible positive primary measure with canonical vacuum
\[
v_a=\delta_{(-a,0)}
    -\delta_{(1-a,1)}-\delta_{(1-a,-1)}
    +\delta_{(2-a,0)}
\]
and shifted gap at least \(\kappa a\), where \(\kappa>0\) is fixed. Integer spin is retained, but integer multiplicity and parity are unnecessary here. Write
\[
V_a(s)=\langle e^{-2\pi sE},v_a\rangle
      =e^{2\pi as}(1-e^{-2\pi s})^2,
\qquad
P_\nu(s)=\int e^{-2\pi sE}\,d\nu(E,J).
\tag{1}
\]
Let \(w_a\) be an even probability measure supported on \([-T_a,T_a]\), and put
\[
\beta_a=\mathcal L_{w_a}\nu_a,\qquad
m_2(a)=\int t^2\,dw_a(t),\qquad
T_a\longrightarrow0.
\tag{2}
\]
The positive boost is the one in [asymptotic-transfer.md](asymptotic-transfer.md). It preserves thermal summability, integer spin, and a gap at least \(e^{-2T_a}\kappa a\). The pair \(\beta_a+\mathcal L_{w_a}v_a\) is exactly modular.

For \(0<y<1\), use the radial crossing weight and its canonical budget
\[
\begin{aligned}
w_y(E)&=e^{-2\pi yE}-y^{-1}e^{-2\pi E/y},\\
W_a(y)&=y^{-1}V_a(1/y)-V_a(y).
\end{aligned}
\tag{3}
\]
Modular invariance gives
\[
\int w_y\,d\nu_a=W_a(y).
\tag{4}
\]
The weight is nonnegative on
\[
E\ge e_{\rm crit}(y)
 :=\frac{\log(1/y)}{2\pi(1/y-y)}
 \le\frac1{4\pi}.
\tag{5}
\]
The last inequality follows from \(2u\le e^u-e^{-u}\), with \(u=\log(1/y)\). In particular all weights below are nonnegative on the boosted input for sufficiently large \(a\). For each fixed \(y<1\),
\[
W_a(y)\asymp_y e^{2\pi a/y},
\qquad
0<W_a(y)\le y^{-1}e^{2\pi a/y}
\tag{6}
\]
once \(a\) is sufficiently large.

## Annular ceiling

Fix \(1\le L<U\), and set
\[
\mathcal A_a=\{(E,J):La\le E\le Ua\},\qquad
y=\frac{2}{\sqrt L+\sqrt U},
\qquad
d_{L,U}=\frac{\pi(\sqrt U-\sqrt L)^2}{\sqrt U+\sqrt L}>0.
\tag{7}
\]
Suppose a positive canonical modular primary measure \(\eta_a\), at the original charge, has gap at least \(1/(4\pi)\) and agrees with \(\beta_a\) on \(\mathcal A_a\). Then
\[
m_2(a)\le C_{\kappa,L,U}a^{-2}
\exp\!\left[
-d_{L,U}a
+4\pi(e^{T_a}-1)\sqrt U\,a
\right]
\tag{8}
\]
for sufficiently large \(a\).

Consequently this agreement is impossible when \(m_2(a)>0\) and
\[
|\log m_2(a)|=o(a).
\tag{9}
\]
This statement applies to every fixed annulus \(1\le L<U\), including annuli arbitrarily far above \(E=a\). It does not require agreement below the annulus.

There is a quantitative version without an agreement assumption. Every positive canonical \(\eta_a\) with the stated gap satisfies
\[
\begin{aligned}
\int_{\mathcal A_a}w_y\,d(\beta_a-\eta_a)
&\ge W_a(y)\left[
\frac{2\pi^2}{y^2}a^2m_2(a)
-C_{\kappa,L,U}
 e^{-d_{L,U}a+4\pi(e^{T_a}-1)\sqrt U\,a}
\right].
\end{aligned}
\tag{10}
\]
Thus, in the regime (9), each such annulus needs a positive net removal in its own radial crossing weight. Altering weights only in a neighborhood of \(E=a\) cannot meet all these necessary conditions.

The target gap assumption is relevant. Below (5), the crossing weight is negative, and new low-energy mass could compensate an annular excess. The high-gap construction under investigation excludes that possibility.

## Exact vacuum excess

The lower bound in (10) follows from a uniform convexity estimate, without a Taylor remainder involving unknown higher moments of \(w_a\).

For \(a\ge4\), define
\[
\begin{aligned}
d_a&=\sqrt{a(a-2)},\\
X_\sigma(t)&=ae^{2\sigma t},&
Z_\sigma(t)&=(a-2)e^{2\sigma t},\\
r_\sigma(t)&=(a-1)\cosh2t+\sigma d_a\sinh2t,
\qquad \sigma\in\{-1,1\}.
\end{aligned}
\tag{11}
\]
At temperature \(s>0\), the thermal transform of the boosted vacuum is
\[
H_{a,s}(t)
=\frac12\sum_{\sigma=\pm1}
\left[
e^{2\pi sX_\sigma(t)}
-2e^{2\pi sr_\sigma(t)}
+e^{2\pi sZ_\sigma(t)}
\right].
\tag{12}
\]
In particular \(H_{a,s}(0)=V_a(s)\). Put
\[
G_{a,y}(t)=y^{-1}H_{a,1/y}(t)-H_{a,y}(t).
\tag{13}
\]
Exact modularity of the boosted pair gives the identity
\[
\int w_y\,d\beta_a
=\int G_{a,y}(t)\,dw_a(t)
=W_a(y)+\Delta_a(y),
\tag{14}
\]
where \(G_{a,y}\) is even and \(G_{a,y}(0)=W_a(y)\).

If \(r''=4r\) and \((r')^2=4(r^2-J^2)\), then, for \(k>0\),
\[
\frac{d^2}{dt^2}e^{kr(t)}
=4e^{kr(t)}\left[kr(t)+k^2(r(t)^2-J^2)\right].
\tag{15}
\]
This is positive when \(r>|J|\). The scalar expression
\[
A_k(r)=4kr+4k^2r^2
\tag{16}
\]
is increasing for \(r>0\). Moreover, for \(a\ge4\) and \(|t|\le1/8\),
\[
X_\sigma(t)-r_\sigma(t)>\frac12.
\tag{17}
\]
This is the elementary separation proved in [boost-prefix.md](boost-prefix.md), using \(1<a-d_a\le6/5\).

Let \(s\ge1\), so \(k=2\pi s\ge2\pi\). Equations (15)–(17) imply
\[
\left(e^{kr_\sigma(t)}\right)''
\le e^{-\pi s}
\left(e^{kX_\sigma(t)}\right)''.
\tag{18}
\]
The \(Z_\sigma\) term has positive second derivative, and \(1-2e^{-\pi s}>1/2\). Hence
\[
\begin{aligned}
H_{a,s}''(t)
&\ge \frac14\sum_{\sigma=\pm1}
e^{kX_\sigma(t)}A_k(X_\sigma(t))\\
&\ge k^2\sum_{\sigma=\pm1}
X_\sigma(t)^2e^{kX_\sigma(t)}\\
&\ge8\pi^2s^2a^2e^{2\pi sa}.
\end{aligned}
\tag{19}
\]
For the last step, apply convexity to \(u\mapsto e^{2u+kae^u}\) at \(u=\pm2t\).

Fix \(y<1\), and choose
\[
0<T_0\le\min\!\left\{\frac18,-\frac12\log y\right\}.
\tag{20}
\]
The explicit formula (15) bounds the cold term by
\[
|H_{a,y}''(t)|
\le C_{y,T_0}a^2e^{2\pi y e^{2T_0}a}
\qquad(|t|\le T_0).
\tag{21}
\]
Since \(ye^{2T_0}\le1<1/y\), this is exponentially smaller than the hot lower bound in (19). It follows that, for sufficiently large \(a\),
\[
\begin{aligned}
G_{a,y}''(t)
&\ge4\pi^2a^2y^{-3}e^{2\pi a/y}\\
&\ge4\pi^2a^2y^{-2}W_a(y),
\qquad |t|\le T_0.
\end{aligned}
\tag{22}
\]
Evenness and integration twice now give
\[
\boxed{\quad
\Delta_a(y)
\ge\frac{2\pi^2}{y^2}a^2m_2(a)W_a(y).
\quad}
\tag{23}
\]
All constants are independent of the actual input measure.

For later use, if \(T_a\le1/a\), the same explicit expressions give the upper bound
\[
|G_{a,y}''(t)|\le C_y a^2W_a(y),
\qquad |t|\le T_a,
\tag{24}
\]
because \(a(e^{2|t|}-1)\) is then bounded. Together with (23), this proves
\[
c_y a^2m_2(a)
\le \frac{\Delta_a(y)}{W_a(y)}
\le C_y a^2m_2(a).
\tag{25}
\]
The upper estimate is only asserted in this smaller-width regime.

## Actual-input localization

The thermal cap in [boost-prefix.md](boost-prefix.md), derived from the first crossing identity and the actual input gap, is
\[
P_\nu(s)\le C_\kappa s^{-1}e^{2\pi a/s},
\qquad 0<s\le1.
\tag{26}
\]
The boost support map gives
\[
P_\beta(s)\le P_\nu(se^{-2T_a}).
\tag{27}
\]
No density estimate or distributional approximation for \(\nu_a\) is used.

More generally than (7), fix \(y<1\) and \(1\le L<y^{-2}<U\). Let
\[
R_a(y;L,U)
=\int_{E<La\ {\rm or}\ E>Ua}w_y(E)\,d\beta_a(E,J).
\tag{28}
\]
For small enough \(T_a\), put
\[
s_L=\frac{e^{T_a}}{\sqrt L}>y,\qquad
s_U=\frac{e^{T_a}}{\sqrt U}<y.
\tag{29}
\]
Both \(s_Le^{-2T_a}\) and \(s_Ue^{-2T_a}\) lie in \((0,1]\). Since \(0\le w_y(E)\le e^{-2\pi yE}\) on the input support, (26) and (27) yield
\[
\begin{aligned}
\int_{E<La}w_y\,d\beta_a
&\le e^{2\pi(s_L-y)La}P_\beta(s_L)\\
&\le C_{\kappa,L}
\exp\!\left[2\pi a(2e^{T_a}\sqrt L-yL)\right],\\
\int_{E>Ua}w_y\,d\beta_a
&\le e^{-2\pi(y-s_U)Ua}P_\beta(s_U)\\
&\le C_{\kappa,U}
\exp\!\left[2\pi a(2e^{T_a}\sqrt U-yU)\right].
\end{aligned}
\tag{30}
\]
After division by (6), this gives
\[
\frac{R_a(y;L,U)}{W_a(y)}
\le C_{\kappa,y,L,U}
\exp\!\left[-d(y;L,U)a
+4\pi(e^{T_a}-1)\sqrt U\,a\right],
\tag{31}
\]
where
\[
d(y;L,U)
=\frac{2\pi}{y}
\min\!\left\{(1-y\sqrt L)^2,(1-y\sqrt U)^2\right\}>0.
\tag{32}
\]
For the choice (7), the two losses agree and \(d(y;L,U)=d_{L,U}\).

To finish the annular ceiling, positivity of the target and (4) imply
\[
\int_{\mathcal A_a}w_y\,d\eta_a\le W_a(y).
\tag{33}
\]
By (14) and (28),
\[
\int_{\mathcal A_a}w_y\,d\beta_a
=W_a(y)+\Delta_a(y)-R_a(y;L,U).
\tag{34}
\]
Subtracting (33) from (34), and then applying (23) and (31), proves (10). If the measures agree on the annulus, its left side is zero, giving (8).

## Positive finite calibration

The lower bound above identifies actual positive reserve, as well as an obstruction. For one fixed \(y\) and one annulus with \(1\le L<y^{-2}<U\), put
\[
M_a=\int_{\mathcal A_a}w_y\,d\beta_a
=W_a(y)+\Delta_a(y)-R_a(y;L,U).
\tag{35}
\]
Whenever \(R_a(y;L,U)<W_a(y)\), define
\[
\alpha_a=\frac{\Delta_a(y)}{M_a},
\qquad
\widetilde\beta_a=(1-\alpha_a\mathbf1_{\mathcal A_a})\beta_a.
\tag{36}
\]
Then \(0\le\alpha_a<1\), so the new measure is positive, has the same support and gap, and remains thermally summable. Its selected crossing identity is exactly canonical:
\[
\int w_y\,d\widetilde\beta_a=W_a(y).
\tag{37}
\]
If \(T_a\le1/a\) and \(a^2m_2(a)\to0\), (25) and (31) additionally give
\[
\alpha_a=\Theta_y(a^2m_2(a)).
\tag{38}
\]
Thus this is a small relative reweighting of the actual boosted measure.

This extends to any fixed finite family of distinct temperatures \(y_1,\ldots,y_k\in(0,1)\). Choose pairwise disjoint macroscopic annuli
\[
\mathcal A_{j,a}=\{L_ja\le E\le U_ja\},
\qquad
1<L_j<y_j^{-2}<U_j.
\tag{39}
\]
Such a choice is possible because the saddle locations \(y_j^{-2}\) are distinct. Write
\[
b_i=\frac{\Delta_a(y_i)}{W_a(y_i)},\qquad
A_{ij}=\frac1{W_a(y_i)}
\int_{\mathcal A_{j,a}}w_{y_i}\,d\beta_a.
\tag{40}
\]
The normalized tail bound and positivity give
\[
A_{ii}=1+b_i-r_i,\qquad
0\le\sum_{j\ne i}A_{ij}\le r_i,\qquad
0\le r_i\le Ce^{-da},
\tag{41}
\]
for some \(C,d>0\), when \(T_a\le1/a\). These constants may depend on the fixed finite family and its annuli, but not on the input measure.

Let \(\rho_a=a^2m_2(a)\). Equations (25) and (41) show
\[
c\rho_a\le b_i\le C\rho_a,\qquad
\|A-I\|_{\ell^\infty\to\ell^\infty}
\le C\rho_a+2Ce^{-da}.
\tag{42}
\]
Assume \(\rho_a\to0\), and first take \(m_2(a)>0\). For sufficiently large \(a\), the solution \(\alpha=A^{-1}b\) satisfies
\[
\|\alpha-b\|_\infty
\le
\frac{\|A-I\|}{1-\|A-I\|}\,\|b\|_\infty
=o(\rho_a),
\tag{43}
\]
and therefore
\[
0<c'\rho_a\le\alpha_j\le C'\rho_a<1.
\tag{44}
\]
If \(m_2(a)=0\), simply take \(\alpha=0\). Define
\[
\widetilde\beta_a
=\left(1-\sum_{j=1}^k
\alpha_j\mathbf1_{\mathcal A_{j,a}}\right)\beta_a.
\tag{45}
\]
The annuli are disjoint, so
\[
\widetilde\beta_a\ge(1-C'\rho_a)\beta_a\ge0.
\tag{46}
\]
It has the actual boosted gap and satisfies
\[
\int w_{y_i}\,d\widetilde\beta_a=W_a(y_i),
\qquad 1\le i\le k.
\tag{47}
\]
This proves a simultaneous positive finite calibration with a quantitative relative cost. It uses the actual annular thermal mass; no postulated smooth density or abstract positive representation replaces the input.

## Growing temperature family

The preceding argument permits a growing number of temperatures because the off-diagonal row sum in (41) has no factor equal to their number. Fix
\[
0<y_{\min}<y_{\max}<1,
\tag{48}
\]
and take \(k=k(a)\ge2\) equally spaced temperatures in this interval. Put
\[
h_k=\frac{y_{\max}-y_{\min}}{8y_{\max}^2k},
\qquad
L_i=(y_i^{-1}-h_k)^2,\qquad
U_i=(y_i^{-1}+h_k)^2.
\tag{49}
\]
For all sufficiently large \(k\), the corresponding annuli lie above \(E=a\) and are pairwise disjoint. Indeed,
\[
|y_{i+1}^{-1}-y_i^{-1}|
\ge\frac{y_{\max}-y_{\min}}{(k-1)y_{\max}^2}>2h_k.
\tag{50}
\]
There is no difficulty treating a bounded \(k\) by the preceding fixed-family result.

The constants in (23)–(27) are uniform for \(y_i\) in (48). The annuli in (49) have
\[
d(y_i;L_i,U_i)=2\pi y_i h_k^2\ge\frac{c_0}{k^2},
\tag{51}
\]
where \(c_0>0\) depends only on (48). If \(T_a\le1/a\), the boost term in the exponent of (31) is uniformly bounded. Consequently (41) and (42) hold with
\[
0\le r_i\le C_0\exp\!\left(-\frac{c_0a}{k(a)^2}\right),
\qquad
c_1\rho_a\le b_i\le C_1\rho_a,
\tag{52}
\]
where all constants are independent of \(k\), \(a\), and the input spectrum.

If \(k(a)=o(\sqrt a)\) and \(\rho_a=a^2m_2(a)\to0\), then \(\|A-I\|\to0\), and (43)–(47) hold uniformly for the growing family.

More strongly, there is a constant \(c_*>0\), depending only on \(\kappa\) and (48), such that
\[
k(a)\le c_*\sqrt a
\tag{53}
\]
suffices. To see this, choose \(c_*\) small enough that
\[
2C_0e^{-c_0/c_*^2}
<\min\!\left\{\frac14,\frac{c_1}{8C_1}\right\}.
\tag{54}
\]
For \(\rho_a\to0\), (42) then gives, for sufficiently large \(a\),
\[
\|A-I\|
<\min\!\left\{\frac12,\frac{c_1}{4C_1}\right\}.
\tag{55}
\]
The inverse estimate in (43) implies
\[
|\alpha_i-b_i|<\frac{c_1}2\rho_a,
\qquad
\frac{c_1}2\rho_a<\alpha_i<2C_1\rho_a.
\tag{56}
\]
Thus the actual positive measure (45) retains a fraction \(1-O(\rho_a)\) and satisfies all \(k(a)\) selected radial crossing identities exactly.

This is a growing finite calibration theorem. Its separation scale is \(a^{-1/2}\) in temperature. It does not give a uniformly conditioned family at spacing \(a^{-1}\), nor control the full angular jet family.

## Failure of uniform retention

There is a complementary all-order obstruction. Fix \(a\ge4\), and let \(w\) be any nontrivial even probability measure supported on \([-T,T]\), with \(T\le1/8\). Let \(\beta=\mathcal L_w\nu_a\), and assume its gap exceeds \(1/(4\pi)\). No positive canonical modular measure \(\eta\) with gap at least \(1/(4\pi)\) can satisfy
\[
\eta\ge c\beta
\quad\hbox{as measures, for any fixed }c>0.
\tag{57}
\]

For a direct proof, (17) and (12) imply, for \(s\ge1\),
\[
\begin{aligned}
H_{a,s}(t)
&\ge\frac{1-2e^{-\pi s}}2
\sum_{\sigma=\pm1}e^{2\pi sX_\sigma(t)}\\
&\ge\frac14e^{2\pi sa e^{2|t|}}.
\end{aligned}
\tag{58}
\]
There are \(t_0>0\) and \(p_0>0\) with \(w\{|t|\ge t_0\}=p_0\). Therefore, for the boosted-vacuum transform \(B(s)=\int H_{a,s}(t)\,dw(t)\),
\[
B(s)\ge\frac{p_0}4e^{2\pi sa e^{2t_0}},
\qquad s\ge1.
\tag{59}
\]
On the other hand \(B(y)\) stays bounded as \(y\downarrow0\), because the boosted vacuum is a finite signed measure with compact energy support. Exact modularity gives
\[
\int w_y\,d\beta
=y^{-1}B(1/y)-B(y),
\tag{60}
\]
so
\[
\frac{W_a(y)}{\int w_y\,d\beta}\longrightarrow0
\qquad(y\downarrow0).
\tag{61}
\]
If (57) held, positivity of \(w_y\) on both primary supports would instead imply
\[
W_a(y)=\int w_y\,d\eta
\ge c\int w_y\,d\beta,
\tag{62}
\]
contradicting (61).

Equivalently, for sufficiently small \(y>0\), the exact canonical correction source obeys
\[
\frac{\left|\int w_y\,d(\nu_a-\beta)\right|}
     {\int |w_y|\,d\beta}
=1-\frac{W_a(y)}{\int w_y\,d\beta}
\longrightarrow1.
\tag{63}
\]
Thus a global relative reweighting \(\eta=(1+h)\beta\) with \(\|h\|_{L^\infty(\beta)}\le\theta<1\) cannot restore all crossing identities, however small the nonzero boost width is. The finite calibration theorem is compatible with this: a successful global preconditioner must remove a fraction approaching one somewhere in the unbounded tail.

## Remaining issue

The construction (45) treats the growing radial family in (53), but does not justify a number of tests proportional to \(a\), an infinite family at a fixed charge, or angular crossing data. At the finer separation needed for a linearly growing family, the loss \(a/k^2\) in (52) no longer makes the off-diagonal row sums small.

Moreover, compactly supported thinning cannot by itself restore the full canonical polar data of a nontrivial boost. At a fixed charge it leaves the high-temperature exponential asymptotic unchanged. A complete canonical correction must also change the unbounded tail, as in the same-charge construction of [gap-preserving-smoothing.md](gap-preserving-smoothing.md). Its positivity and the norm of its full physical crossing source still require an estimate coupling that correction to the actual input reserve.

The proved conclusions are therefore a necessary spatial distribution of the preconditioning and an explicit finite calibration. They do not establish a positive canonical high-gap smoothing theorem or an integer spectrum.
