# Conjecture C — Pro research round 19

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message ee19b314-dc3c-467f-87fe-241314131c10, following user message b9350bc3-ae1e-4c14-aab7-4f1da9f96330 and the [round 19 prompt](round-19-prompt.md). The report is titled “A uniform 0.11714c bound; Conjecture C remains unresolved.”  
**Status:** Pro reports a stronger uniform coefficient **0.11714**, enabled by a tighter global contour certificate. It also gives exact identities reducing a mixed-shape contour subproblem to semi-infinite linear optimization, and reports a numerical stationary candidate near **0.11687924**. **The latter is not a gap bound. The complete 0.11714 theorem has not been independently audited here. Conjecture C remains unresolved.**

The public reply was read in full. Its closing file labels did not expose attachment hyperlinks in the retrieved rendered reply; only its HMR and DLMF citations were links. No Pro attachment or exported runner was retrieved or executed. Our separately reconstructed [selective checks](round-19-checks.py) completed with exit code 0 and produced the saved [actual output](round-19-checks.json).

**Subsequent update:** [Round 20](round-20.md) reports a uniform 0.11688 bound after rationalizing the mixed-shape candidate and supplying joint contour certificates. The candidate's diagnostic status recorded below remains the correct status at the end of round 19. Round 20 also identifies a bounded-center restriction on the reflected-saddle mechanism; its full gap theorem still awaits independent audit.

## 1. Reported theorem and evidence levels

The new claim is

$$
\exists C_*<\infty\quad\forall\text{ real }c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{5857}{50000}c=0.11714c.
\tag{1}
$$

The convention remains c_L=c_R=c, and Delta_1 includes all spins. The proof is claimed for the larger positive thermal-measure class, retaining the unique complete Virasoro vacuum. Discrete support, integer nonvacuum multiplicities, integer spin, and additional full angular modular crossing are not used.

| Quantity | Status |
|---|---|
| 0.117600781342389937... | Specific published Virasoro HMR benchmark, [section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) |
| 0.11719 | Previous round's reported uniform coefficient |
| 0.11714 | This round's reported uniform coefficient, complete independent audit pending |
| 0.11687923573801519... | Mixed-shape stationary diagnostic, **not** a gap bound |
| 1/12 | Conjecture C target, still unproved |

The reported coefficient improves by 0.00005 from round 18. There is no claim of priority or literature-wide optimality. No sufficient numerical C_* is evaluated: c>=10^24 below only controls parameter rounding, while the remaining common asymptotic thresholds must also hold.

## 2. Same shape, stronger deformation, six functionals

The multiplier remains

$$
b_m(z)=s^{-2m}[(j(z)-23000)^2+4000^2]^m,
\qquad s=z(1-z),\qquad j=256\frac{(1-s)^3}{s^2}.
$$

Use t(z)=K(1-z)/K(z), with elliptic parameter z, and the phase

$$
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)
-2\pi(\mu-1/12)t(z)+\nu f(z),\qquad
f(z)=\log[(j-23000)^2+4000^2]-2\log s.
$$

The new exact parameters are:

| i | m_i(c) | gamma_i |
|---|---|---|
| 1 | ceil(4628c/25000000) | 1157312430079/10^14 |
| 2 | ceil(9257c/50000000) | 1157306785386/10^14 |
| 3 | ceil(4629c/25000000) | 1157301141622/10^14 |

The central strengths are 0.00018512, 0.00018514, and 0.00018516, compared with 0.000165, 0.0001655, and 0.000166 in round 18. Each is enclosed in [nu_i^0,nu_i^0+10^-24].

As before, for kappa=0,1 set d_(i,kappa)=c/8+3m_i+3kappa/2 and lambda_(i,kappa)=8gamma_i d_(i,kappa), and multiply the HMR beta + lambda alpha-tilde kernels by b_(m_i)(256s)^(-kappa). The physical c is unchanged. The complete vacuum remains F_0-2F_1+F_2, including its uncrossed (1-q)^2 factor.

The exact covariance and complementary channels give

$$
\omega_{i\kappa}(\Delta)
=\big[1+(-1)^\kappa\cos2\pi(\Delta-c/8)\big]I_{i\kappa}(\Delta),
\qquad I_{i\kappa}>0,
$$

above Delta>r_i c+(kappa+1)/2, with r_i=1/8+3nu_i. Thus Omega_i=omega_(i,0)+omega_(i,1)>=2min(I_(i,0),I_(i,1))>0. This phase concerns dimension, not spin quantization. Below real-integral convergence, the exact finite-contour representation from rounds 16–18 is retained.

## 3. Enlarging the certified contour domain

The old upper strength 1/6000 is replaced by **1/5400**. Write q=exp(2pi i tau), D=eta^24, and

$$
\mathcal W=E_4^6-46000E_4^3D+545000000D^2.
$$

The exact nome product has the same form as in round 18, including the full odd-theta exponent 2c+48m. Pro reports, for 0<=m/c<=1/5400 and theta=pi x,

$$
\frac{|b_m f_\Delta(\lambda(x+it))|}{b_m f_\Delta(\lambda(it))}
\le\begin{cases}
\exp[-\frac c{120}\frac r{(1+r)^2}(1-\cos\theta)],&r\le1/128,\\
\exp[-\frac c{50}(1-\cos\theta)],&0.134\le r\le0.136.
\end{cases}
\tag{2}
$$

These are claimed for every real Delta and the complete vacuum. They certify a larger parameter range, with weaker but still positive damping constants.

For the small-nome certificate, let W_24(q)=sum_(i=0)^24 w_i q^i, r=u/128, and K_l(t)=(1-T_l(t))/(1-t). The finite rational polynomial is

$$
\begin{aligned}
\mathcal P(u,v)={}&W_{24}(r^2)^2\sum_{j=1}^{10}
\frac{21600^j2^{j-1}}{j!}r^{j-1}(1+r)^{2(10-j)}v^{j-1}\\
&+2\sum_{i>j}w_iw_jr^{2(i+j)-1}(1+r)^{20}K_{2(i-j)}(1-2v).
\end{aligned}
$$

Pro reports bidegree (114,47), 62 Bernstein leaves, and minimum leaf coefficient 0.15957001457692624...>0, giving a normalized margin above 0.1365. **This full bivariate certificate has not been independently reconstructed here.**

The entire omitted series is controlled using R=1/1000 and

$$
E_R=1+\frac{480R(1+4R+R^2)}{(1-R)^4},\quad
D_R=\frac{R}{1-24R/(1-R)},\quad
M_R=E_R^6+46000E_R^3D_R+545000000D_R^2.
$$

With zeta=r^2/R,

$$
T_0=\frac{M_R\zeta^{N+1}}{1-\zeta},\quad
T_1=\frac{M_R(N+1)\zeta^{N+1}}{(1-\zeta)^2},\quad
T_2=\frac{M_R(N+1)^2\zeta^{N+1}(1+\zeta)}{(1-\zeta)^3},
$$

and P_j=sum_(i<=N)|w_i|r^(2i)i^j, the error estimate is

$$
(2P_0T_0+T_0^2)\sum_{j=1}^{10}\frac{21600^j2^{j-1}r^{j-1}}{j!}
+\frac8r(P_0T_2+P_2T_0+2P_1T_1+T_0T_2).
\tag{3}
$$

We independently reconstructed the exact integer W coefficients from Eisenstein and eta-product series and evaluated (3) in rational arithmetic at r=1/128. The positive majorants control the smaller radii as well. The enclosures are:

| Cutoff N | Omitted-series error bound |
|---|---|
| 16 | [6985.2880577213769633511894, 6985.2880577213769633511895] |
| 24 | [0.0000013453175440536162, 0.0000013453175440536163] |

This confirms the reported failure of the first tightened 16-term certificate and the sufficient tail size after raising the cutoff to 24. A positive finite polynomial alone would not have justified the first attempt. It does not independently establish the finite Bernstein lower margin.

The resulting claimed W modulus coefficient is 10800. The full 48nu contribution is essential:

$$
2+48\nu-10800\nu\ge2-10752/5400=2/225>1/120.
$$

Dropping 48nu would leave zero at the new endpoint. We verified this arithmetic exactly. For the vacuum band, the previous degree-63, 400-cell certificate was reportedly rerun with full radial and series errors; its Bernstein coefficients remain above 2e10. Our independent arithmetic gives

$$
\frac{2(0.134)}{(1+0.136)^2}-\frac{1000}{5400}
\in[0.0224869036860705180483,\ 0.0224869036860705180484]>1/50.
$$

The vacuum polynomial and radial-error certificate themselves remain outside our independent reconstruction.

## 4. Real-domain estimates and new rate margins

For the same H(s) as in round 18, define P_nu=(1-72nu)H-12nu(1-z)(1-2z)H_s. Our exact rational certificates now cover 0<=nu<=1/5400 and show

$$
1/100<H<34,\qquad P_\nu>1/100,\qquad P_\nu>(7/10)H.
$$

The P statements require ten Bernstein subintervals at each nu endpoint; affinity covers intermediate values. Pro says the previous P/H>3/4 estimate is false on the enlarged range and is not reused there. This does not invalidate its smaller original domain.

The same real-phase algebra gives M^+_nu>=r_nu+z/81600 and M^-_nu<1/12. The stronger ratio bound also gives M^+_nu>r_nu+7z/240. We additionally certify that the bracket 1+72nu+zP/H increases on [0,10^-5]. Since K increases, M^+ does too. Beyond 10^-5, its lower bound exceeds all receiver thresholds in this construction. Together with the bracketed root, this independently establishes the **global high-real maximum** used in the pair comparisons. No classification of all possible low-real stationary branches or alternative contours is claimed.

The vacuum estimate is recertified on

$$
\Psi_{0,\nu}(z)+(1/4+6\nu)\log z<1/20,
\quad0<z\le0.892,\quad0\le\nu\le1/5400.
$$

Using the exact g(z)=log(16/z)-pi t(z) identity and its monotonicity, 200 rational cells after (0,1/50] give our maximum upper enclosure

$$
[0.0444063112736383342030,\ 0.0444063112736383342031]<0.05.
$$

The new selected signs also check out independently:

| Family | Vacuum stationary point, approximately | Primary boundary z_b | Upper enclosure for M_nu(z_b) |
|---|---|---|---|
| 1 | 0.89105044711791718836 | 0.108948215681 | 0.1171399999999832202354 |
| 2 | 0.89105079824661602964 | 0.108947297214 | 0.1171399999999344927436 |
| 3 | 0.89105114936108902906 | 0.108946378945 | 0.1171399999999926147535 |

With G_0(z)=s/[4(s+2)], all primary and vacuum gamma margins exceed 5.9e-8. All three vacuum phases exceed 0.06976, hence exceed the required 0.065. Their nomes fall inside the appropriate certified domains. These are finite interval checks over the parameter boxes, not all-dimension functional-sign certificates.

Use the three-cycle from round 18, with weights

$$
w_1=389929451/10^{14},\qquad
w_2=24370591/12500000000000,\qquad w_3=0.
$$

The proposed action is A_c=sum_i exp(c w_i)Omega_i. Our independently enclosed cycle gains are approximately

$$
A_{12}=2.00509899318\times10^{-6},\quad
A_{23}=2.00509905052\times10^{-6},\quad
A_{31}=-3.84384274626\times10^{-6}.
$$

The actual conservative cycle-sum enclosure is

$$
[1.663552967350922,\ 1.663552981487506]\times10^{-7}>1.6\times10^{-7}.
$$

Each of the three weighted margins exceeds 55e-9. Pair sums for the specified low-real branches and globally maximizing high-real donors remain negative, approximately -8.63e-15, -8.64e-15, and -3.45e-14. The high-real edge in our sufficient cycle check uses a fixed rational probe, so cycle feasibility does not depend on claiming that a numerical maximizer is exact.

Pro takes epsilon=10^-10 and then fixes disjoint endpoint layers and contours before c grows. As before, each layer has a positive donor dominating its one uncertain family. This produces full half-line positivity if the reported uniform contour and kernel lemmas hold.

## 5. Analytic obligations and normalization

Pro rechecks its exact-kernel Barnes estimate on fixed compact argument sets away from q=1, including specified cut boundary values. The elementary rate inequality was checked in round 16, but the full parameter continuation, integrand estimates, and conditional-tail bounds remain outside our independent audit. [DLMF 5.11](https://dlmf.nist.gov/5.11) supplies the gamma asymptotic tools, not the complete new uniform theorem by itself.

The claimed whole-contour asymptotics give positive actions over each fixed low-energy interval, positive complete vacuum actions, and the endpoint-layer upper and donor lower estimates. Normalization uses the actual value A_c(F_0-2F_1+F_2)>0. The reported coefficient cost is bounded by C Xi_i(c)10^(25m_i), while the vacuum lower bound uses exp(0.065c). Our arithmetic confirms

$$
0.065-25\log(10)/5400
\in[0.0543398838287312699813,\ 0.0543398838287312699814]>1/20.
$$

Thus the stated component estimates imply the reported normalized finite-contour variation O(sqrt(c)exp(-c/20)); the component estimates themselves remain unaudited here. The fixed-c spectral-interchange majorants are the same real-endpoint powers/logarithms and vertical decay T^(-2-2kappa)(1+log T)^2 as before. Pro claims all real dimensions Delta>=0.11714c are positive, leaving no negative spectral tail and yielding the normalized crossing contradiction. Those remaining analytic steps are why the complete theorem retains reported status.

## 6. Mixed shapes: an exact structural reduction

The new exploration multiplies several shapes **within one deformation**:

$$
b_{\boldsymbol m}(z)=s^{-2M}\prod_\ell[(j(z)-J_\ell)^2+B_\ell^2]^{m_\ell},
\qquad M=\sum_\ell m_\ell,\qquad B_\ell>0.
$$

The covariance and complementary construction extend with d=c/8+3M+3kappa/2. The shape factors are not the same thing as the three donor families or the six complementary functionals; signs for a complete mixed-shape construction still have to be proved.

For any differentiable symmetric deformation F(1-z)=F(z), put

$$
M_F(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}[1-2z-12sF'(z)].
$$

If M_F(v)=0, then

$$
M_F(1-v)=\frac{1+t(v)^2}{12}.
\tag{4}
$$

This identity is independently checked: the square bracket reverses sign under reflection, and the vacuum equation fixes its value to -pi^2/(2K(v)^2). Hence, fixing v already fixes the reflected stationary objective. An initial optimization at fixed v was therefore redundant; Pro changed the objective to maximize contour slack.

For q=r^2 exp(2i theta), define

$$
O=\sum_{n\ge1}\log\frac{|1+(re^{i\theta})^{2n-1}|}{1+r^{2n-1}},\qquad
E=\sum_{n\ge1}\log\frac{|1-q^n|}{1-r^{2n}},
$$

and W_l=E_4^6-2J_l E_4^3D+(J_l^2+B_l^2)D^2. The leading normalized log-modulus is exactly

$$
\mathcal L_{\boldsymbol\nu}=2O+\sum_\ell\nu_\ell
\left[\log\frac{|\mathcal W_\ell(q)|}{\mathcal W_\ell(r^2)}+48O-48E\right].
\tag{5}
$$

The remaining physical-character contribution is -2E/c<=0. Independently expanding the product verifies this affine identity. For the complete vacuum, the remainder is -2(E-E_1)/c<=0, since its (1-q)^2 factor removes only the first inverse-product contribution. This does not eliminate the separate obligation to control the full vacuum contour.

At fixed v and for a finite shape library, the vacuum stationary equation is linear in nu_l. Each required contour inequality L_nu<=-delta r(1+r)^(-2)(1-cos theta) is affine in the weights and slack delta. This gives finitely many variables with a continuum of linear constraints: a **semi-infinite linear contour subproblem**. It is not a reduction of the full gap problem to linear programming; kernel signs, complete vacuum signs, endpoint comparisons, and uniform tails remain additional obligations. Joint constraints can retain compensations between different shape contributions to the log-modulus.

## 7. Numerical candidate and a concrete failure of stronger single-shape tuning

Pro reports a 40-shape search with three constraint-generation rounds at v=0.893 and six active shapes:

| J_l | B_l | nu_l, reported discovery value |
|---|---|---|
| 21000 | 6000 | 0.000011691576610820291 |
| 21000 | 16000 | 0.00023141269909006423 |
| 23000 | 2500 | 0.00012117283047062273 |
| 23000 | 6000 | 0.000046115025143552884 |
| 23000 | 10000 | 0.0001974625770324413 |
| 25000 | 2500 | 0.00005786395233365793 |

A separate 601 by 603 primary grid reportedly had maximum diagnostic value approximately -0.4186971 under the report's normalization. We did not reproduce this grid or certify between its points. Earlier coarse-grid candidates reportedly failed on denser grids.

At exact v=893/1000, our independent interval evaluation of (4) gives

$$
[0.1168792357380151972592,\ 0.1168792357380151972593].
$$

This certifies the value of the reflection formula at that chosen v, **not** feasibility of the rounded mixture or a gap bound. A complete vacuum-contour certificate, between-grid inequalities, and a multi-family sign proof are still missing for the candidate.

For the accepted single shape J=23000, B=4000, Pro reports a rigorously positive off-axis log gain at nu=1/5000, r=33/5000, theta=19/100. Our separate evaluations at 100 and 160 decimal digits reproduce

$$
0.00001498665793052380845803489099386967\ldots>10^{-5}.
$$

These independent evaluations are numerical diagnostics; Pro's claimed full complex-tail enclosure was not reconstructed. This rejects the present real-saddle contour-domination condition at that stronger parameter. It does not establish negative functional action or exclude alternative contours and signed cancellations.

## 8. Verification provenance and assessment

Pro reports six successful separate runner scopes: internal `--round17 identities`, `primary`, `vacuum`, `geometry`, `structural`, and `three`, each with its assertion-success marker and exit code 0. Two earlier combined invocations timed out during the vacuum module, their partial outputs are retained, and no full historical round-1–17 rerun is claimed. The report's internal numbering differs from this repository's. We did not run those attachments or independently inspect their archive hashes.

Our local program completed successfully, using exact rational certificates and tail arithmetic, directed AGM intervals, symbolic identities, and explicitly labeled numerical diagnostics. All executed checks passed. The output sets `full_0_11714_gap_theorem_independently_verified` to false. It imports earlier shared definitions without executing their main routines.

The bound refinement is a technical advance in the existing three-family construction, with a concrete repair to its full-series error control. The more substantial new direction is mixed-shape optimization with an exact affine contour formulation and a corrected objective. Its attractive stationary coefficient remains exploratory. The main unresolved audit still concerns the full complex Bernstein and vacuum certificates, uniform kernel estimates, and their passage to all-dimension signs. No new dimension-gap exclusion from discreteness, integer multiplicities, or full angular modular invariance is supplied in this round.
