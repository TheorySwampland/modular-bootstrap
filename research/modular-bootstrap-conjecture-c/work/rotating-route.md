# Rotating route

Date: 11 September 2026. This note derives a consequence of a hypothetical counterexample to Conjecture C: its dimension gap forces uniform vacuum control in a nonzero range of independent left and right temperatures, including a region in which one temperature is above the self-dual value and the other is below it. The proof uses exact modular \(S\), positivity, and the physical spin inequality. It assumes neither parity symmetry nor a positive uniform twist gap.

The exact \(SP\) fixed-locus mechanism is published. The quantitative gap-dependent wedge and ratio estimate below are derived here; they are not attributed to the source. A further consequence is a uniform primary entropy law in windows with spin proportional to \(c\), in a restricted heavy region and on its boundary. Neither result proves Conjecture C. The remaining problem is an explicit functional that separates the vacuum from every allowed spinning primary.

## Independent temperature

Use the [complete class in the statement](../input/statement.md), with \(c_L=c_R=c>1\), and set

\[
\xi=\frac{c-1}{24},\qquad a=2\xi=\frac{c-1}{12}.
\tag{1}
\]

For two independent variables \(z,w\in\mathbb H\), define

\[
\mathcal Z(z,w)=\chi_0(z)\chi_0(w)
+\sum_\alpha d_\alpha\chi_{h_\alpha}(z)\chi_{\bar h_\alpha}(w).
\tag{2}
\]

Here both characters are holomorphic functions of their displayed arguments. On the physical slice \(w=-\bar z\), (2) is the ordinary torus partition function, because the character exponents are real. In particular, this convention distinguishes the second holomorphic variable \(w\) from the physical antiholomorphic coordinate.

The all-temperature convergence assumption implies

\[
\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}<\infty
\qquad(y>0).
\tag{3}
\]

Indeed, the positive thermal trace has precisely this primary sum after removal of its finite vacuum term and the common character factors. On any compact subset of \(\mathbb H^2\), choose \(\delta>0\) below both imaginary parts. The nonvacuum summand of (2) is then bounded in absolute value by

\[
C_{c,K}\,d_\alpha e^{-2\pi\delta\Delta_\alpha},
\tag{4}
\]

since \(h_\alpha,\bar h_\alpha>0\). The eta factors have no zeros on \(\mathbb H\) and are bounded away from zero on the compact set. Thus (2) converges normally and defines a holomorphic function on \(\mathbb H^2\).

The physical modular identity extends to

\[
\mathcal Z(z,w)=\mathcal Z(-1/z,-1/w)
\qquad(z,w\in\mathbb H).
\tag{5}
\]

For an explicit uniqueness argument, subtract the two sides and locally set \(z=p+iq\), \(w=-p+iq\). The difference is holomorphic in the independent complex variables \(p,q\), and it vanishes when \(p\) and \(q\) range over a real open rectangle with \(q>0\). Apply the one-variable identity theorem first in \(p\), holding real \(q\) fixed, and then in \(q\). This gives vanishing on a complex open set. The identity theorem on the connected domain \(\mathbb H^2\) proves (5). This argument uses the original physical modular identity and convergence, without a factorization or OPE assumption.

For positive \(y_L,y_R\), use the reduced convention

\[
F(y_L,y_R)
=(y_Ly_R)^{1/4}
\eta(iy_L)\eta(iy_R)\mathcal Z(iy_L,iy_R).
\tag{6}
\]

The eta transformation \(\eta(i/y)=\sqrt y\,\eta(iy)\) and (5) give

\[
F(y_L,y_R)=F(1/y_L,1/y_R).
\tag{7}
\]

Write

\[
y_L=e^{s+u},\qquad y_R=e^{s-u},
\qquad F(s,u)=F(e^{s+u},e^{s-u}).
\tag{8}
\]

Thus \(s\) is the normal coordinate to \(y_Ly_R=1\), and \(u\) parametrizes this locus. In these variables,

\[
F(s,u)=F(-s,-u).
\tag{9}
\]

The corresponding inverse temperatures are \(\beta_L=2\pi y_L\) and \(\beta_R=2\pi y_R\).

## Exact odd derivative

Introduce the auxiliary average

\[
F_{\mathrm{sym}}(s,u)
=\frac12\bigl(F(s,u)+F(s,-u)\bigr).
\tag{10}
\]

It has nonnegative primary coefficients and the same vacuum and dimension gap. Its coefficients need not be integers, and no claim that it is a new member of \(\mathcal T_c\) is needed. It is only an auxiliary positive sum constructed from a member of the original class.

Equation (9) makes \(F_{\mathrm{sym}}\) even in \(s\), so

\[
\partial_s^n F_{\mathrm{sym}}(0,u)=0
\qquad(n\ \text{odd},\ u\in\mathbb R).
\tag{11}
\]

The averaged contribution of one primary with \(\Delta=h+\bar h\) and \(J=h-\bar h\) is

\[
K_{\Delta,J}(s,u)
=\frac12\sum_{\sigma=\pm1}
\exp\!\left(\frac{s}{2}-e^s t_\sigma\right),
\qquad
t_\sigma=2\pi\bigl((\Delta-a)\cosh u+\sigma J\sinh u\bigr).
\tag{12}
\]

Equivalently, it is \(e^{s/2-2\pi e^s(\Delta-a)\cosh u}\cosh(2\pi e^sJ\sinh u)\). Define polynomials by

\[
P_0(t)=1,\qquad
P_{n+1}(t)=\left(\frac12-t\right)P_n(t)+tP_n'(t).
\tag{13}
\]

Direct differentiation gives the exact primary action

\[
A_n(\Delta,J;u)
:=\partial_s^nK_{\Delta,J}(0,u)
=\frac12\sum_{\sigma=\pm1}e^{-t_\sigma}P_n(t_\sigma).
\tag{14}
\]

For example,

\[
P_1(t)=\frac12-t,\qquad
P_3(t)=\frac18-\frac{13}{4}t+\frac92t^2-t^3.
\tag{15}
\]

The vacuum is

\[
V(s,u)=
e^{s/2+2\pi a e^s\cosh u}
\prod_{\sigma=\pm1}\left(1-e^{-2\pi e^{s+\sigma u}}\right).
\tag{16}
\]

Its exact \(n\)-th derivative row is

\[
V_n(u)=A_n(0,0;u)-2A_n(1,1;u)+A_n(2,0;u).
\tag{17}
\]

This is the four virtual rows \((\Delta,J)=(0,0),(1,1),(1,-1),(2,0)\), with coefficients \(1,-1,-1,1\), after averaging. The virtual rows encode the vacuum null factors; they are not asserted to be nonvacuum primaries.

All the identities above permit termwise differentiation. For \(|u|\le U\), physical states satisfy

\[
\min_\sigma t_\sigma
\ge2\pi\bigl(\Delta e^{-U}-a\cosh U\bigr),
\tag{18}
\]

because \(|J|<\Delta\). For each fixed \(c,n,U\), (14) is bounded by a constant times \((1+\Delta)^n e^{-2\pi e^{-U}\Delta}\). Equation (3) absorbs the polynomial, proving absolute and locally uniform convergence. The same argument applies on compact \((s,u)\) sets. This justifies each finite derivative order, including an order \(N(c)\) that is finite at each fixed \(c\); it does not by itself control the cost of taking \(N(c)\) large.

## Gap-dependent wedge

**Proposition 1.** Fix \(\epsilon>0\) and

\[
0<U<\frac12\log(1+24\epsilon).
\tag{19}
\]

Suppose a member of \(\mathcal T_c\) has every nonvacuum dimension at least

\[
g\ge\left(\frac1{12}+\epsilon\right)c.
\tag{20}
\]

Define

\[
\kappa=\frac{e^{-U}}{24}(1+24\epsilon-e^{2U})>0,
\qquad
m_U=g e^{-U}-a\cosh U.
\tag{21}
\]

For every \(c>1\) such that \(2\pi m_U>1/2\), its original, unaveraged primary sum \(P=F-V\) obeys the exact estimate

\[
\frac{P(0,u)}{V(0,u)}
\le
\frac{
\frac12+2\pi a\cosh u+
\displaystyle\sum_{\sigma=\pm1}
\frac{2\pi e^{\sigma u}}{e^{2\pi e^{\sigma u}}-1}
}{
2\pi m_U-\frac12
},
\qquad |u|\le U.
\tag{22}
\]

In particular, take

\[
c\ge c_0(\epsilon,U):=
\max\left\{2,\frac1{2\pi\kappa}\right\},
\qquad
C_{\epsilon,U}:=
\frac{\cosh U}{6\kappa}+\frac5{2\pi\kappa}.
\tag{23}
\]

Then the full original reduced partition function satisfies

\[
\boxed{
F(s,u)=V(|s|,u)\,[1+r(s,u)],
\qquad
0\le r(s,u)\le
C_{\epsilon,U}
e^{-2\pi g e^{-|u|}(e^{|s|}-1)}
}
\tag{24}
\]

for all real \(s\) and \(|u|\le U\). For \(s\ge0\), \(r=P(s,u)/V(s,u)\). For \(s<0\), it is the nonvacuum/vacuum ratio at the \(S\)-transformed point, not the ratio to \(V(s,u)\).

**Proof.** Equations (20)–(21) give

\[
m_U\ge\kappa c+\frac{\cosh U}{12}.
\tag{25}
\]

For either sign and any primary,

\[
Q_\sigma:=(\Delta-a)\cosh u+\sigma J\sinh u
\ge \Delta e^{-|u|}-a\cosh u
\ge m_U.
\tag{26}
\]

Let \(P_{\mathrm{sym}}=F_{\mathrm{sym}}-V\). Its exact first moment, from (11), is

\[
-\partial_sP_{\mathrm{sym}}(0,u)
=\partial_sV(0,u).
\tag{27}
\]

Positivity and (26) imply

\[
-\partial_sP_{\mathrm{sym}}(0,u)
\ge
\left(2\pi m_U-\frac12\right)P_{\mathrm{sym}}(0,u).
\tag{28}
\]

The vacuum logarithmic derivative is exactly

\[
\frac{\partial_sV(0,u)}{V(0,u)}
=\frac12+2\pi a\cosh u+
\sum_{\sigma=\pm1}
\frac{2\pi e^{\sigma u}}{e^{2\pi e^{\sigma u}}-1}.
\tag{29}
\]

There is no factor of two loss in transferring this estimate to the original spectrum. Equation (9) at \(s=0\) gives \(F(0,u)=F(0,-u)\); since the vacuum is even in \(u\), \(P(0,u)=P_{\mathrm{sym}}(0,u)\). This proves (22).

For the stated uniform constant, use \(z/(e^z-1)\le1\) for \(z>0\). The numerator of (22) is at most \(\pi c\cosh U/6+5/2\). Under (23), the denominator is at least

\[
2\pi\kappa c-\frac12\ge\pi\kappa c.
\]

Thus (22) is bounded by \(C_{\epsilon,U}\), uniformly in the spectrum and \(c\).

Now hold \(u\) fixed and let \(s\ge0\). The original primary block uses \(Q_+\), so the same positive termwise estimate yields

\[
P(s,u)
\le
e^{s/2}
e^{-2\pi(g e^{-|u|}-a\cosh u)(e^s-1)}
P(0,u).
\tag{30}
\]

The two vacuum null factors in (16) increase with \(s\). Hence

\[
\frac{V(s,u)}{V(0,u)}
\ge
e^{s/2}e^{2\pi a\cosh u(e^s-1)}.
\tag{31}
\]

Dividing (30) by (31) proves (24) for \(s\ge0\). For \(s<0\), use \(F(s,u)=F(-s,-u)\) and the evenness of \(V\) in \(u\). This proves the proposition. \(\square\)

Equation (24) is bounded vacuum control at \(s=0\), where the estimate is \(O_{\epsilon,U}(1)\). It is exponential vacuum dominance uniformly on any region \(|s|\ge s_0>0\), \(|u|\le U\). In particular, \(0<s<|u|\) has one of \(y_L,y_R\) below one and the other above one, so the proposition extends beyond the quadrant where both temperatures can be bounded by an ordinary low-temperature trace.

On every fixed compact \(s\) interval, it also gives

\[
\frac1c\log F(s,u)
=\frac{\pi}{6}e^{|s|}\cosh u+O_{\epsilon,U,S}(c^{-1}),
\qquad |s|\le S,\quad |u|\le U.
\tag{32}
\]

The eta factors in (6) are independent of \(c\), so the same leading expression holds for \(c^{-1}\log\mathcal Z(iy_L,iy_R)\) on those compact sets. Equation (32) is a leading free-energy statement, not a justification for differentiating its error across \(s=0\).

## Functional target

Equations (11)–(18) give a concrete family that retains spins of order \(c\). For each \(c\), choose a finite odd maximal order \(N(c)\), and finite signed real measures \(\nu_{n,c}\) supported in \([-U,U]\). Define

\[
\begin{aligned}
\Lambda_c(\Delta,J)
&=
\sum_{\substack{1\le n\le N(c)\\ n\ \mathrm{odd}}}
\int_{-U}^U A_n(\Delta,J;u)\,d\nu_{n,c}(u),\\
\Lambda_c^{\mathrm{vac}}
&=
\sum_{\substack{1\le n\le N(c)\\ n\ \mathrm{odd}}}
\int_{-U}^U V_n(u)\,d\nu_{n,c}(u).
\end{aligned}
\tag{33}
\]

Finite combinations of evaluation points are included. Compactness and the convergence estimate after (18) justify the exact identity

\[
\Lambda_c^{\mathrm{vac}}
+\sum_\alpha d_\alpha\Lambda_c(\Delta_\alpha,J_\alpha)=0.
\tag{34}
\]

An upper-bound certificate at the hypothesized gap would be

\[
\Lambda_c^{\mathrm{vac}}>0,
\qquad
\Lambda_c(\Delta,J)\ge0
\quad
\text{for every }J\in\mathbb Z,\quad
\Delta\ge g,\quad \Delta>|J|.
\tag{35}
\]

Finding such a family with \(N(c)\) proportional to \(c\), for every sufficiently large \(c\) and every fixed \(\epsilon>0\), is an open target. Equations (33)–(35) have no spin cutoff and no global twist-gap premise. Positivity would prove the result for a larger positive spectral class as well; the present family does not exploit the original integer multiplicities.

The first derivative by itself is a mass estimate: its vacuum action is positive while its primary action above the effective gap is negative. Proposition 1 does not turn it into (35). Nor does the compact rapidity interval guarantee that increasing derivative order will succeed. Coefficient growth, the full unbounded primary domain, and the vacuum separation all remain to be controlled.

## Spin-dependent count from the rotating bound

Suppose a hypothetical violating family exists along an unbounded sequence of central charges. Keep \(\epsilon,U\) fixed as in Proposition 1. All limits in this section run along that family. Define the nonvacuum primary Laplace sum

\[
M_c(y_L,y_R)=\sum_\alpha d_\alpha
e^{-2\pi(y_Lh_\alpha+y_R\bar h_\alpha)}.
\tag{36}
\]

The conclusions use positivity of the multiplicities; integrality is not needed for their proof.

### The primary partition function in the hot region

Fix \(s<0\), \(|u|<U\), and let \(y_L=e^{s+u}\), \(y_R=e^{s-u}\). Removing the direct vacuum from (24) gives

\[
\begin{aligned}
M_c(y_L,y_R)
={}&\frac{(1-e^{-2\pi/y_L})(1-e^{-2\pi/y_R})}{\sqrt{y_Ly_R}}\\
&{}\times
\exp\left[\pi a
\left(\frac1{y_L}+\frac1{y_R}-y_L-y_R\right)\right]
\left[1+O(e^{-\kappa_Kc})\right].
\end{aligned}
\tag{37}
\]

Here the error is uniform when \((s,u)\) lies in any one compact subset \(K\) of \(s<0,|u|<U\), with a positive constant \(\kappa_K\).

Indeed, the error in (24) is exponentially small on such a set. The direct vacuum is also exponentially smaller than the transformed one, since

\[
\frac1{y_L}+\frac1{y_R}-y_L-y_R
=2\cosh u\,(e^{-s}-e^s)>0.
\]

The exact reduction (6) then yields (37), including the factor \((y_Ly_R)^{-1/2}\). In particular,

\[
\frac1c\log M_c(y_L,y_R)
=\Lambda(y_L,y_R)+O_K(c^{-1}),
\quad
\Lambda=\frac\pi{12}
\left(\frac1{y_L}+\frac1{y_R}-y_L-y_R\right).
\tag{38}
\]

No derivative estimate is obtained by formally differentiating this asymptotic error.

### Concentration and the count in a chiral window

Use (36) to normalize a probability distribution on primaries. Its two rescaled weights concentrate at

\[
x_*=\frac{1+y_L^{-2}}{24},
\qquad
\bar x_*=\frac{1+y_R^{-2}}{24}.
\tag{39}
\]

For a direct proof, let \(t>0\) be small enough that the neighboring temperatures stay in the hot region. Markov's inequality gives

\[
\Pr\!\left(\frac h c\geq x_*+\delta\right)
\leq
e^{-2\pi ct(x_*+\delta)}
\frac{M_c(y_L-t,y_R)}{M_c(y_L,y_R)}.
\tag{40}
\]

Using (38), its logarithmic rate is at most

\[
\Lambda(y_L-t,y_R)-\Lambda(y_L,y_R)
-2\pi t(x_*+\delta).
\]

Because \(\partial_{y_L}\Lambda=-2\pi x_*\), this is strictly negative for a sufficiently small fixed \(t\). The three other tails follow by the corresponding positive or negative change of one temperature. Thus, for every fixed \(\delta>0\),

\[
\Pr\!\left(
\left|\frac h c-x_*\right|<\delta,\
\left|\frac{\bar h}c-\bar x_*\right|<\delta
\right)\geq1-C_{K,\delta}e^{-\kappa_{K,\delta}c}.
\tag{41}
\]

The constants can be uniform on compact subsets of the hot region. This argument uses values at neighboring real temperatures, not differentiation of an uncontrolled remainder.

Let \(N_c(x,\bar x;\delta)\) be the sum of multiplicities in the open chiral window in (41), centered at \((x,\bar x)\). Local finiteness of the primary pairs makes this count finite. Bounding the Boltzmann factor above and below on the window gives, at the center (39),

\[
\left|
\frac1c\log N_c(x_*,\bar x_*;\delta)
-\mathcal S(x_*,\bar x_*)
\right|
\leq2\pi(y_L+y_R)\delta+O_{K,\delta}(c^{-1}),
\tag{42}
\]

for all sufficiently large \(c\), where

\[
\mathcal S
=\Lambda+2\pi(y_Lx_*+y_R\bar x_*)
=\frac\pi6\left(\frac1{y_L}+\frac1{y_R}\right).
\tag{43}
\]

In particular, the window is nonempty. The double limit in which \(c\) tends to infinity first and then \(\delta\downarrow0\) has entropy \(\mathcal S\); more precisely, both iterated lower and upper limits agree with that value.

To express the region in spectral coordinates, write

\[
e=x+\bar x-\frac1{12},\qquad j=x-\bar x.
\]

These are the limiting shifted energy \(E/c\) and spin \(J/c\); the finite-\(c\) shift differs by \(1/(12c)\). The hot-region condition and entropy become

\[
\boxed{
\sqrt{e^2-j^2}>\frac1{12},\qquad
\left|\operatorname{arctanh}\frac je\right|<2U,\qquad
\mathcal S(e,j)=\frac{\pi}{\sqrt3}
\left(\sqrt{e+j}+\sqrt{e-j}\right).
}
\tag{44}
\]

Here \(e>|j|\). The relation to the temperatures is
\(y_L=[12(e+j)]^{-1/2}\),
\(y_R=[12(e-j)]^{-1/2}\).
This is a statement about windows whose width is proportional to \(c\), followed by the stated shrinking-window limit. It is not a lower bound at each individual integer spin, and it does not justify taking \(\delta=\delta(c)\) without an additional estimate.

### Entropy upper bound from the fixed locus

There is also a useful upper bound at the locus \(s=0\). Equations (22)–(24) and the exact vacuum reduction imply

\[
M_c(e^v,e^{-v})\leq C_{\epsilon,U},
\qquad |v|\leq U,\quad c\geq c_0(\epsilon,U),
\tag{45}
\]

because both vacuum null factors are at most one. Therefore every individual primary multiplicity satisfies

\[
d_\alpha\leq C_{\epsilon,U}
\exp\left[
2\pi\min_{|v|\leq U}
\left(\Delta_\alpha\cosh v+J_\alpha\sinh v\right)
\right].
\tag{46}
\]

The minimum in the exponent is

\[
\begin{cases}
\sqrt{\Delta^2-J^2},& |J|/\Delta\leq\tanh U,\\
\Delta\cosh U-|J|\sinh U,& |J|/\Delta>\tanh U.
\end{cases}
\tag{47}
\]

This recovers the \(4\pi\sqrt{h\bar h}\) exponent in a central spin cone. It does not supply that exponent throughout the near-chiral region. More generally, the count with \(h/c\leq x+\delta\), \(\bar h/c\leq\bar x+\delta\) is at most

\[
C_{\epsilon,U}
\exp\left[
2\pi c\inf_{|v|\leq U}
\bigl(e^v(x+\delta)+e^{-v}(\bar x+\delta)\bigr)
\right].
\tag{48}
\]

Thus (46) is not an assertion that one individual coefficient controls the total number of nearby states; (48) proves the separate count bound directly.

### The boundary and the remaining low-energy region

The window entropy law extends to the boundary

\[
\sqrt{e^2-j^2}=\frac1{12},\qquad
\left|\operatorname{arctanh}\frac je\right|<2U.
\tag{49}
\]

Choose its corresponding \(s=0,u\). The upper bound (48), evaluated at \(v=u\), has limiting exponent

\[
2\pi(e^u x+e^{-u}\bar x)
=\frac{\pi}{3}\cosh u
=\mathcal S(e,j).
\]

For a lower bound in any fixed open window about this boundary point, choose a nearby temperature point with \(s<0\). Its center (39), and then a sufficiently small window about that center, lie in the original window. Equation (42) applies. Let the nearby point approach the boundary after taking the central-charge limit. Continuity of (43) proves that the iterated lower limit is at least the same entropy. This matches the upper bound.

Every center in (44) or (49) has total dimension ratio

\[
x+\bar x=\frac1{12}+e\geq\frac16.
\tag{50}
\]

Consequently these forced states do not reach the gap region needed for C. They give explicit uniform information at spin proportional to \(c\) in a restricted cone, without importing a fixed-theory lightcone limit. They leave the region \(\sqrt{e^2-j^2}<1/12\) uncontrolled by this argument. At zero spin the boundary is the usual dimension ratio \(1/6\), which is weaker than the verified published universal bound.

## Primary source scope

The source records below were checked on 11 September 2026. The displayed versions were the current arXiv versions at that check.

* [Anous–Mahajan–Shaghoulian, arXiv:1803.04938v3, 31 July 2018](https://arxiv.org/pdf/1803.04938v3), §2 equation (2.5), §3 equations (3.10)–(3.11), and §4 equations (4.2), (4.8)–(4.9), supplies the \(SP\) fixed locus and auxiliary parity construction. Its general rotating free-energy result assumes a bound on the full state density, \(\rho(h,\bar h)\lesssim e^{4\pi\sqrt{h\bar h}}\), on the complement of the sector with both chiral weights above \(c/24+\delta\). A total dimension gap does not directly supply that low-twist condition. Its low-order large-\(c\) boundary is \((\Delta-c/12)[c\Delta/24-(\Delta^2+3J^2)/4]=0\), whose upper scalar endpoint is \(\Delta=c/6\). Thus the published spectral region does not establish the all-spin \(c/12\) bound. Proposition 1 is the separate gap-dependent deduction in this note.

* [Pal–Qiao, arXiv:2307.02587v2, 31 July 2023](https://arxiv.org/html/2307.02587v2#S4), §4 equations (164)–(172) and Theorem 4.1, proves a uniform large-\(c\) lightcone result with a chiral-weight gap \(h,\bar h\ge\alpha A\), \(A=(c-1)/24\), and a uniform thermal bound. Its limiting conditions include \(\beta_L/A\to\infty\) and \(2\pi\alpha(1-w^2)\sqrt{J/A}-\beta_L\to\infty\), which force \(J/A^3\to\infty\). This is not a result at \(J=O(c)\). The theorem's twist-gap premise is also stronger than the class considered here.

* [Pal–Qiao–van Rees, arXiv:2505.02897v1, 5 May 2025](https://arxiv.org/html/2505.02897v1), Theorem 4.4 and Lemma 3.4, gives fixed-theory large-spin control under a positive global half-twist gap. Relative to the leading vacuum exponential, equation (58) supplies a factor \(e^{-2\pi T_{\mathrm{gap}}\sqrt{J/A}}\), alongside prefactors and other terms depending on the theory; equation (67) exhibits such dependence. At \(J=\lambda c\), this factor does not establish a uniform large-\(c\) suppression under the assumptions of \(\mathcal T_c\). The fixed-theory theorem is not promoted here to a simultaneous \(c,J\) limit.

* [Favorov–Değer, arXiv:2605.10766v1, 11 May 2026](https://arxiv.org/html/2605.10766v1), §2 equation (3), still assumes polynomial variation growth of the input measure in a horizontal strip. For a transform \(\widehat\mu^c=\sum_\gamma b_\gamma\delta_\gamma\), its Theorem 2 bounds the exponential growth of the squared-coefficient measure \(\sum_\gamma|b_\gamma|^2\delta_\gamma\). Theorem 3 bounds the variation of the transform under an additional local integer-independence assumption. The example \(\sum_n\delta_{n+i}\mapsto\sum_n e^{2\pi n}\delta_n\) makes the input/output growth distinction explicit. This does not remove the input-growth obstruction for the unweighted Cardy-growing momentum measure established in the [integer transform route](integer-transform-route.md). Gaussian damping changes the Fourier transform and does not preserve the required discrete self-transform property.

The source audit therefore supplies an applicable exact identity family, but no published theorem with the uniformity and hypotheses needed to settle C. The new wedge estimate makes part of that family quantitatively controlled under the contradictory gap assumption.

## Verification record

* An independent checker reconstructed the analytic \(S\) and parity relations, polynomial recurrence, vacuum rows, and the compact-temperature convergence estimate.
* The same checker independently verified Proposition 1, the explicit positive constant \(\kappa\), the uniform denominator threshold, both propagation inequalities, and the transfer to the original spectrum without a factor of two.
* The exact locus bound is distinguished from exponential dominance away from the locus; no derivative estimate is inferred by differentiating (32).
* Whole-file mathematical review passed. Separate bounded source checks requested precision about the full state density in Anous–Mahajan–Shaghoulian and the squared-coefficient measure in Favorov–Değer; both refinements are incorporated.
* The seventh-continuation entropy extension was derived by the lead and independently checked in full. A separate reviewer checked the boundary lower limit. The exact primary prefactor, Chernoff signs, finite multiplicity-weighted count, coordinate map, boost bound and iterated limits were accepted. Its scope distinguishes a window at spin proportional to \(c\) from an individual integer spin; no boundary concentration or shrinking width depending on \(c\) is asserted.
* Status: the note is accepted within its stated hypotheses and frozen after review. No Conjecture C certificate or counterexample is claimed.
