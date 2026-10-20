# Compensated half-angle equilibrium

Date: 2026-10-21. Status: one new positive equilibrium measure and a directed scalar instance satisfy the full modular exclusion theorem. Retaining its published HMR positive-kernel premise,
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(89717/100000)<0.11631688.}
\tag{1}
\]
The [new producer](half-angle-compensation-scalar.py) and [executed record](half-angle-compensation-scalar.json) have status `PASS`. The enclosed coefficient is
\[
\mu(89717/100000)
=0.1163168758177655976948692195714993257569\ldots.
\]
This is a small strict improvement of the preceding full modular value \(0.11631756\). It changes the equilibrium density: a negative cosine term in the external field absorbs the exact first modular angular harmonic. The remaining modular correction starts at the second nome power. No old certificate was executed, no parameter scan was performed, and no angular grid or shape quadrature enters the proof.

The notation and finite positive-measure transfer are those of [half-angle.md](half-angle.md), [half-angle-vacuum.md](half-angle-vacuum.md), and [upper-measure.md](upper-measure.md). Integrality is not used for the upper bound.

## Density

Write
\[
C(\phi)=1-\cos(\phi/2),\qquad
D_1(\phi)=1-\cos\phi,\qquad -\pi\le\phi\le\pi,
\]
with periodic continuation. Replace the half-angle field by
\[
V_h(\phi)=Q[C(\phi)-hD_1(\phi)],\qquad Q>0,\quad h>0.
\tag{2}
\]
In the line coordinate \(x=\sin(\phi/2)\), its field is
\[
F_h(x)=Q[1-\sqrt{1-x^2}-2hx^2].
\]
For a fixed endpoint \(0<m<1\), linearity of the equilibrium formula gives
\[
\boxed{
\frac{d\sigma_h}{d\theta}
=\frac{Q}{\pi^2}\sqrt{(1-u)(m-u)}
\,[\Pi(u\mid m)-2\pi h],
\quad u=\sin^2(\theta/2),\quad |\theta|\le\theta_m,
}
\tag{3}
\]
where \(\theta_m=2\arcsin\sqrt m\). This subtracts \(h\) times the cosine equilibrium from the half-angle equilibrium, but the resulting measure is positive. Indeed, \(\Pi(u\mid m)\ge\pi/2\), so \(h<1/4\) suffices. Its full mass is \(2Qn_h\), where
\[
n_h=n(m)-hm,\qquad n(m)=\frac{K(m)-E(m)}{\pi}.
\tag{4}
\]
The cosine field \(1-\cos\phi=2x^2\) has line density \(4\sqrt{m-x^2}/\pi\), whose positive-half mass is \(m\), explaining the subtraction in (4).

The stronger convenient assumption
\[
0<h<\frac{1-m}{4(1+m)}
\tag{5}
\]
also makes (3) decreasing away from zero. To prove this, put \(R(u)=\sqrt{(1-u)(m-u)}\), use \(\Pi'(u\mid m)\le\Pi(u\mid m)/(1-u)\), and obtain
\[
\frac{d}{du}\{R(u)[\Pi(u\mid m)-2\pi h]\}
\le
\frac{R(u)}{2(1-u)(m-u)}
\left[-(1-m)\Pi(u\mid m)+2\pi h(1+m-2u)\right]<0.
\tag{6}
\]
The normalized positive-half density therefore has maximum
\[
\omega_h'(0)=
\frac{\sqrt m\,[K(m)-2\pi h]}{\pi^2n_h}.
\tag{7}
\]

Let \(U_h\) be the circular logarithmic potential of (3). Its deficit
\[
\mathcal D_h=U_h(0)+V_h-U_h
\]
vanishes on the support arc and is even and increasing outside it. The same line-potential argument as in the half-angle construction applies because
\[
F_h''(x)=Q[(1-x^2)^{-3/2}-4h]>0.
\]
Consequently, for normalized circular Poisson convolution \(P_s\),
\[
P_sU_h(\phi)-P_sU_h(0)
\le Q\{P_sC(\phi)-P_sC(0)-hsD_1(\phi)\}.
\tag{8}
\]
The established whole-angle half-angle bound is \(P_sC(\phi)-P_sC(0)\le\sqrt s\,C(\phi)\).

Put the root arc at \(w=pe^{i\theta}\), where \(p=\rho t\), \(0<\rho<1\), and push its positive half through \(\mathcal A=j(w)\). Remove \(0\le\theta<\varepsilon\). By (6), the removed symmetric density is even and decreasing, so its potential has its angular minimum at zero at every radius. Removing it can only decrease the cusp angular increment in (8). If \(\omega_h'(0)\le6/5\), its removed probability obeys
\[
\delta\le\bar\delta:=\frac65\varepsilon,\qquad
N=Qn_h(1-\delta).
\tag{9}
\]

## First modular harmonic

For the retained shape measure \(\nu\), define the analytic modular factor
\[
\mathcal M_\nu(q)
=2N\log\frac{D(q)}q
+\int[\log F(q,w)+\log F(q,\bar w)]\,d\nu(w),
\tag{10}
\]
where
\[
F(q,w)=1-qw\sum_{n\ge1}c_n
\sum_{k=0}^{n-1}q^kw^{n-1-k},
\qquad
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n.
\]
On the primary disk the full positive-series bound gives \(|F-1|<1\), so the logarithm with value zero at \(q=0\) is analytic. Conjugate pairing makes its coefficients real. Its exact first term is
\[
\mathcal M_\nu(q)=-a_1q+O(q^2),
\qquad
a_1=48N+2\int\operatorname{Re}\!
\left(\sum_{n\ge1}c_nw^n\right)d\nu(w).
\tag{11}
\]
The \(48N\) comes from \(2N\log(D/q)\); the other term comes from the exact first \(q\)-coefficient of the root-map logarithm. No truncation of \(j\) is involved in (11).

Let \(L(P)\) be any upper bound for \(\sum_{n\ge1}c_nP^n\), with \(p\le P\). Since \(N\le Qn_h\), a sufficient compensation condition is
\[
\boxed{h\ge Pn_h[48+2L(P)].}
\tag{12}
\]
It implies \(pa_1\le Qh\). The new scalar record proves (12) with strict margin greater than \(3.31136\times10^{-6}\).

## Whole-radius compensation

Let \(r_0=\sqrt p\), \(A_0=r_0/(1+r_0)^2\), \(q=r'^2\), and
\[
s=\min(q/p,p/q),\qquad
K(r')=\frac{(1+r')^2}{r'}.
\]
Before the remaining modular terms are added, (8) and (11) bound the integrated logarithmic increment by
\[
Q\sqrt s\,C(\phi)+(a_1q-Qhs)D_1(\phi).
\tag{13}
\]
For \(r'\le r_0\), (12) makes the second term nonpositive. Its normalized cost is at most
\[
QK(r')\sqrt s=\frac{Q(1+r')^2}{r_0}\le\frac Q{A_0}.
\tag{14}
\]
For \(r'\ge r_0\), use \(D_1/C=2[1+\cos(\phi/2)]\le4\). The normalized expression in (13) is at most
\[
QK(r')\left[\frac{r_0}{r'}+
4h\left(\frac{r'^2}{r_0^2}-\frac{r_0^2}{r'^2}\right)\right].
\tag{15}
\]
This too is bounded by \(Q/A_0\) throughout \(r_0\le r'\le R_{\rm p}\), provided
\[
\boxed{
4h(1+R_{\rm p})^2
\left(\frac{R_{\rm p}}{r_0}+\frac{r_0}{R_{\rm p}}\right)\le1.
}
\tag{16}
\]
Here is a direct comparison, rather than a radial sampling argument. For \(r>r_0\), the gap from the unperturbed radial term to \(1/A_0\) is
\[
\Delta(r)=\frac1{A_0}-r_0(1+1/r)^2
=\frac{r-r_0}{r}\left(2+\frac1{r_0}+\frac1r\right)>0.
\]
The positive correction in (15), divided by \(\Delta(r)\), equals
\[
4h\frac{(1+r)^2(r+r_0)(r^2+r_0^2)}
{rr_0(2rr_0+r+r_0)}
\le4h(1+r)^2\left(\frac r{r_0}+\frac{r_0}r\right).
\]
The last expression increases for \(r\ge r_0\), proving (16). Its certified upper value is less than \(0.002257\), leaving ample radial slack.

Equations (14)–(16) prove that the cusp factor together with the exact first modular harmonic has cost at most \(Q/A_0\) over the entire primary radial interval. The folded angular interval suffices for a positive upper bound on all angles, by the same reflection identity used in the preceding construction.

## Modular remainder

Only the \(q^k\) terms with \(k\ge2\) remain in (10). Set
\[
R_{\rm p}=\frac1{128},\qquad S=R_{\rm p}^2,\qquad
\mathcal K_{\rm p}=\frac{(1+R_{\rm p})^2}{R_{\rm p}},
\qquad
S_3(S)=\frac{S(1+4S+S^2)}{(1-S)^4}.
\]
For the same full positive-series majorant as in the half-angle proof, put
\[
B_d(S,P)=\sum_{n\ge1}c_nPS
\sum_{k=0}^{n-1}(k+1)^dS^kP^{n-1-k},
\]
and let \(\bar B_d\) be its rational upper bound. Define
\[
\bar\ell_2=
\frac{\bar B_2}{1-\bar B_0}
+\frac{\bar B_1^2}{(1-\bar B_0)^2},
\qquad
L_4(P)=\sum_{n=1}^4c_nP^n.
\]
A valid full remaining correction per unit retained mass is
\[
\boxed{
C_{\ge2}
=192\mathcal K_{\rm p}[S_3(S)-S]
+8\mathcal K_{\rm p}[\bar\ell_2-SL_4(P)].
}
\tag{17}
\]
To justify the subtraction in the second term, use the positive coefficient series of \(-\log(1-A(q,P))\), where \(A\) is the absolute root-map majorant. Its first coefficient is the complete \(L(P)=\sum c_nP^n\). After that coefficient is removed, all remaining majorant coefficients are nonnegative and increase with \(P\). At \(P\), their second-derivative sum is bounded by
\[
\bar\ell_2-SL(P)\le\bar\ell_2-SL_4(P).
\]
Thus replacing \(p\) by \(P\) is legitimate after removing the exact first coefficient; no coefficient at the actual smaller \(p\) is subtracted from an unrelated bound. The discriminant subtraction similarly removes its exact \(k=1\) term. The inequalities \(1-\cos(k\phi)\le k^2(1-\cos\phi)\le4k^2C(\phi)\) supply the angular factors in (17).

Every remaining radial majorant has positive powers \(r'^{2k}\), \(k\ge2\); multiplying by \(K(r')\) leaves increasing powers \((1+r')^2r'^{2k-1}\). Hence (17) applies uniformly down to the cusp. The coefficient estimates use the first four exact \(c_n\), together with
\[
c_n\le100\cdot100^{n+1}\qquad(n\ge5),
\]
proved by the same elementary Cauchy estimate on \(|q|=1/100\). The new producer evaluates all resulting infinite geometric moments as rational numbers. It gives
\[
0<C_{\ge2}<0.016842947.
\tag{18}
\]

Combining the full-radius compensation with (9) and (17),
\[
\boxed{
G_\nu-48N
\le Q\left[
\frac1{A_0}-(48-C_{\ge2})n_h(1-\bar\delta)
\right].
}
\tag{19}
\]
This absorbs the entire first harmonic, rather than discarding the modular correction or treating an ideal conformal problem as a physical bound.

## Stationary strength

Use the scalar quantities \(t,\kappa,b,\mu(v)\) defined in [half-angle.md](half-angle.md). The exact full modular stationary identity remains
\[
\kappa f_v(j(pe^{i\theta}))
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa,
\qquad |H_t-1|\le22t.
\tag{20}
\]
The compensated Poisson integral is explicit. If \(J_\rho(m)\) is the half-angle expression already proved there, and
\[
d=\frac{1-\rho}{2\sqrt\rho},\qquad
J_\rho^{\rm c}(m)
=\frac{1+\rho}{\sqrt\rho}
[\sqrt{d^2+m}-d],
\]
then its integral per unit \(Q\) is
\[
J_\rho(m)-hJ_\rho^{\rm c}(m).
\tag{21}
\]
For the cosine term, the line Cauchy transform is \(4[z-\sqrt{z^2-m}]\). Evaluating at \(z=id\) gives the displayed \(J_\rho^{\rm c}\); its limit as \(\rho\uparrow1\) is \(2\sqrt m\).

Put \(P_{\max}=(1+\rho)/(1-\rho)\). Since \(1+\kappa-22t>0\), the removed stationary reward is at most \(P_{\max}Qn_h\bar\delta\). Therefore its retained denominator satisfies
\[
D_{\rm exact}\ge D_*:=
J_\rho-hJ_\rho^{\rm c}
-(1+\kappa+22t+P_{\max}\bar\delta)n_h.
\tag{22}
\]
The new record proves \(D_*>0\). Choose the exact strength
\[
Q=\frac{\kappa b}{D_{\rm exact}}\le\bar Q:=\frac{\kappa b}{D_*},
\qquad N_*=Qn_h\le\bar N:=\bar Qn_h.
\tag{23}
\]
This imposes exact vacuum stationarity. The positive bracket in (19) can then be multiplied by \(\bar Q\).

## Vacuum

The compensated field preserves the strongest part of the existing vacuum proof. For \(s=\rho e^{-L}\le\rho\), the even increasing deficit yields
\[
P_sU_h(\psi)-P_\rho U_h(0)
\le P_sV_h(\psi)-P_\rho V_h(0).
\]
The right side equals
\[
Q[P_sC(\psi)-P_\rho C(0)]
-Qh(\rho-s\cos\psi)
\le Q\left(\frac L\pi+\frac{\psi^2}{8}\right).
\tag{24}
\]
Thus the added cosine term has a favorable sign for the entire vacuum angle, including its radial Poisson change. The full [vacuum majorant](half-angle-vacuum.md), including the exterior radial term, discriminant, root map, and central-cut loss, applies with the new \(\bar Q,\bar N,\bar\delta\). Nothing in that argument requires the density to be exactly the unmodified half-angle density once the deficit and field inequality (24) are established.

The proof first applies at the exact vacuum radius. Compact positive-width support and the strict whole-angle margin extend it to a sufficiently narrow closed vacuum interval preserving \(p<t_y\). The coarse height range supplies constants and is not asserted to preserve that inequality everywhere.

## Real phase

The normalized density still obeys \(\omega_h'\le6/5\), so the averaged chord estimate from the preceding construction remains
\[
\int_\varepsilon^{\theta_m}\log|1-\rho e^{i\theta}|\,d\omega_h>-2.
\]
The same support estimates give \(J>0\), \(|\mathcal A|<22800\), and \(H_{\mathcal A}(s)<32\) for \(0\le s\le1/4\). With the full diagonal root-map majorant \(\beta_T<1/1000\), define
\[
\mathcal B=-2\log p+2\log(1-\beta_T)-2\log v
+4\log(1-v)-16\log2-\log32.
\]
The record proves \(\mathcal B<0\), and the entire negative-vacuum interval satisfies
\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+\bar N(\mathcal B-4)>0
\qquad(0\le z\le v).
\tag{25}
\]
It also checks the scalar negative-primary condition and HMR mixing range directly.

## Finite approximation

The cut is already included in every displayed inequality: the coefficient \(a_1\) in (11) is formed from the retained measure, and \(N\le Qn_h\) proves (12) after truncation. Thus the positive compensation margin does not assume that the deleted arc is still present. The cut width is a fixed mathematical parameter chosen before any finite approximation or large-charge limit.

The retained support has \(B\ge B_->0\) and lies in a fixed compact shape rectangle. Apply the [angular approximation lemma](upper-measure.md#angular-approximation-lemma) to the complete net kernel \(G-48\), after the analytic compensation has established its strict bound. Finite positive rational atomic measures converging weakly to this measure inherit a fixed fraction of both angular margins uniformly over their full domains. The lemma uses joint upper semicontinuity, including the value \(-\infty\) at complex zeros, so it does not assume uniform approximation of logarithmic potentials near those zeros.

Rational atomic approximation need not preserve the exact root circle, the modified equilibrium equation, or harmonic cancellation term by term. It preserves the resulting strict full inequalities. A sufficiently small independent relative strength box around the selected finite measure preserves them as well. The real-phase gap and scalar mass inequality persist by continuity, and the strictly damped vacuum saddle is simple and persists nearby. This is exactly the finite-transfer interface of the [replacement theorem](real-phase-relaxation.md#replacement-theorem), rather than an additional unproved stability assertion about a compensated density.

The reflected primary nome is strictly inside the proved primary disk. Indeed,
\[
t=p/\rho<P/\rho=\frac{46}{999999}<\frac1{16384},
\qquad
e^{-\pi K(v)/K(1-v)}=\sqrt t<\frac1{128}.
\]
This also persists under sufficiently fine atomic approximation. The vacuum nomes stay inside the closed vacuum interval supplied after (24). Every finite measure used below is chosen only after these uniform margins have been fixed.

## Primary half-line

For completeness, the accepted transfer covers all primary dimensions without requiring an angular certificate at primary nome \(r'>1/128\). The primary nome \(r'\) is different from the channel's dimension threshold \(r_i=1/8+3N_i\). Increasing the primary dimension in the low-saddle range moves its saddle toward the cusp and hence toward smaller nome.

Fix any target excess \(\epsilon_0>0\). Use the finite measure above, with its nearby root \(v_a\), and choose a common primary boundary \(z_b<1-v_a\) close enough to the reflected root that a target \(\mu_0<\mu(v)+\epsilon_0\) satisfies \(M(z_b)<\mu_0\). The boundary nome is below the reflected nome and therefore below \(1/128\). Choose the HMR mixing coefficient \(\gamma\) strictly between \(G_0(z_b)\) and the nearby vacuum \(G_0\) values, all below \(1/85\). These choices are possible by the strict scalar and mixing margins. The [replacement theorem](real-phase-relaxation.md#replacement-theorem) then permits three sufficiently close strength scales, for example
\[
L_1=1-2\eta,\qquad L_2=1-\eta,\qquad L_3=1.
\]
Their roots, negative-primary mass margins, vacuum gaps, and complete angular inequalities stay in the preserved neighborhoods.

For finite rational atomic weights \(n_l>0\), use the actual accepted two-channel HMR construction:
\[
m_{il}=\lceil cL_in_l\rceil,\quad
N_i=\sum_lm_{il}/c,\quad
d_{ik}=\frac c8+3\sum_lm_{il}+\frac{3k}{2},\quad
\lambda_{ik}=8\gamma d_{ik},\quad k=0,1,
\]
\[
\Omega_i=\omega_{i0}+\omega_{i1},\qquad
\mathcal A_c=\sum_{i=1}^3e^{cw_i}\Omega_i.
\]
Integer ceiling powers enter the preserved independent strength boxes for sufficiently large real \(c\). The three-scale argument is the one in [upper-shape.md, equation (21)](upper-shape.md), with the one-sided endpoint replacement in [real-phase-relaxation.md](real-phase-relaxation.md#endpoint-layer); it is not replaced by a sign assertion for a single HMR channel.

The three primary ranges are covered as follows.

* For a fixed small endpoint-layer width \(a>0\), every compact low-primary interval \(\mu_0\le\mu\le r_i-a\) has its saddle in \(0<z_\mu<z_b\). Its entire angular contour lies in the proved nome range \(0<r'\le1/128\). Angular damping gives \(M'<0\) there. The certified scalar inequality
  \[
  \left(\frac18+3N_i\right)
  H(1-v_i)<\mu_0
  \]
  yields the negative-primary real-phase gap by [equations (10)–(11) of the replacement proof](real-phase-relaxation.md#negative-primary-envelope). It controls the full real interval \(0<z\le z_\mu\); the other real contribution is nonnegative by the retained HMR kernel positivity. The accepted saddle and Barnes arguments give \(\Omega_i>0\) uniformly in this range.
* For \(\mu>r_i+(k+1)/(2c)\), the exact complementary-channel formula gives \(\omega_{ik}=C_kI_{ik}\), where \(I_{ik}>0\), \(C_k=1+(-1)^k\cos(2\pi(\mu c-c/8))\ge0\), and \(C_0+C_1=2\). Thus \(\Omega_i\ge2\min(I_{i0},I_{i1})>0\) above both convergence thresholds. This is the full unbounded high-primary half-line from [equation (15)](real-phase-relaxation.md#unbounded-primary-range); no extension of the small-nome angular estimate is used.
* The remaining three disjoint layers \(|\mu-r_i|\le a\) have the accepted one-sided cusp lower bound. The cycle gain is \(12N\eta\log2+O(\eta^2)>0\) because \(N>0\). Two donors use the positive low-primary saddle and the return donor uses the exact high-primary real integral at a fixed cusp probe. Fixed rational exponential weights \(w_i\) distribute the strict gain. The [endpoint-layer argument](real-phase-relaxation.md#endpoint-layer) makes each donor dominate the possible negative contribution in its assigned layer, while the third family is nonnegative. Its cusp contour is again inside \(r'<1/128\).

Consequently \(\mathcal A_c(F_\Delta)>0\) for every real \(\Delta\ge\mu_0c\), with one sufficiently large real-charge threshold independent of \(\Delta\). There is no leftover primary-nome region above \(1/128\) to certify: all low-primary and endpoint contours use smaller nomes, while the high-primary range uses the exact complementary real-channel formula.

The complete-vacuum action keeps \(F_0-2F_1+F_2\), with its factor \((1-q)^2\). It is positive by the full vacuum angular estimate, (25), the positive saddle amplitude, and the nonnegative first real contribution. Finally apply the accepted [fixed-charge swapping theorem](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md), now to a fixed finite family, to contradict a positive spectrum with gap at least \(\mu_0c\). All approximations, scales, contours, and exponential weights are fixed before taking \(c\) large. Letting \(\epsilon_0\downarrow0\) proves (1). This is an existence proof of finite rational multipliers approaching the displayed coefficient, not a claim that one specified quadrature attains it exactly.

## Directed instance

The sole new instance uses
\[
\boxed{
v=\frac{89717}{100000},\quad
m=\frac{7789}{25000},\quad
h=\frac{11}{40000},\quad
\rho=\frac{999999}{1000000},\quad
\varepsilon=10^{-20},\quad P=\frac{23}{500000}.
}
\tag{26}
\]
Its certified upper strengths satisfy
\[
\bar Q<0.013772590847537<0.014,\qquad
\bar N<0.001228689248620<0.00125,
\]
and its normalized density is less than \(1.089725<6/5\). The support has
\[
J>8929,\qquad |\mathcal A|<22499<22800,\qquad
B>2.17339\times10^{-16}.
\]

| Interface | Directed bound |
| --- | --- |
| Reflected coefficient | \(<0.116316875817766<0.11631688\) |
| Full primary net angular cost | \(<1.999603308131\) |
| Full vacuum raw angular cost | \(<1.648575644028\) |
| Entire negative-vacuum gap | \(>0.0179559007967\) |
| Scalar negative-primary margin | \(>0.109476201738\) |
| HMR mixing parameter | \(<0.011023507<1/85\) |

The producer uses 256-bit Arb elliptic evaluations and exact rational infinite-series majorants. It executed in approximately \(0.011\) seconds. The source hash is recorded in the JSON. This result improves the full modular upper construction by compensating one actual modular harmonic; it neither determines \(\gamma_{\mathbb Z}\) nor supplies an optimality claim for the larger physical multiplier problem.
