# Conjecture C — Pro research round 17

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message 0d3e74f9-fd2f-4e17-b21c-224ce38f0536, following user message 3c3f44e1-53f1-4a4e-86d3-27747ee3730a and the [round 17 prompt](round-17-prompt.md). The report is titled “Conjecture C remains unresolved; the audited construction gives 0.11756c.”  
**Status:** Pro reports that a self-audit supports the previous 0.11759 coefficient after correcting an inequality's stated domain, and reports an improved uniform coefficient **0.11756**. It also derives a local obstruction to further optimization using nearby members of the same two-family construction. **The complete new gap theorem has not been independently verified here. Conjecture C remains unresolved.**

The public report was read in full. Its downloadable proof and program attachments were not retrieved or executed. Our independently reconstructed [selective checks](round-17-checks.py) completed successfully and produced the saved [execution output](round-17-checks.json). The checks cover more than selected numerical values, including exact polynomial certificates and a symbolic local expansion, but do not certify the full contour argument.

**Subsequent update:** [Round 18](round-18.md) reports a three-family construction with coefficient 0.11719 and a positive comparison cycle that bypasses the local two-family restriction. It changes the multiplier as well. This does not contradict the scoped obstruction recorded below, and the complete new gap theorem still awaits independent audit.

## 1. Reported theorem and comparison

The new claim is

$$
\exists C_*<\infty\quad\forall\text{ real }c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{2939}{25000}c=0.11756c.
\tag{1}
$$

As throughout these records, c_L=c_R=c, and Delta_1 includes all spins. Pro claims the proof for the larger positive thermal-measure class, retaining the complete Virasoro vacuum. It does not use discrete support, integer degeneracies, integer spin, or the additional constraints in full angular modular crossing.

| Coefficient of c | Role and evidence status |
|---|---|
| 0.117600781342389937... | Specific published Virasoro HMR benchmark, [section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) |
| 0.11759 | Previous round's reported computer-assisted theorem; complete independent audit pending |
| 0.11756 | This round's stronger reported theorem; complete independent audit pending |
| 1/12 = 0.083333... | Conjecture C target; not reached |

The change from the previous coefficient is 0.00003. The total decrement from the quoted HMR benchmark is about 0.00004078134239. This record makes no priority or literature-wide optimality claim.

No numerical sufficient C_* is given. The condition c>=10^22 appearing in the parameter checks only ensures that rounded strengths lie in the certified parameter boxes. It is not a proved starting central charge for (1). The claim requires all analytic estimates to have a common sufficiently large real-c threshold.

## 2. The previous domain issue is real, and the restricted estimate checks out

Write

$$
s=z(1-z),\qquad t(z)=\frac{\mathsf K(1-z)}{\mathsf K(z)},\qquad
j(z)=256\frac{(1-s)^3}{s^2},
$$

where z is the elliptic parameter, and set

$$
f(z)=\log[(j(z)-37500)^2+10000^2]-2\log s,
$$

$$
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)
-2\pi(\mu-1/12)t(z)+\nu f(z),\qquad
\alpha_\nu=\frac14+6\nu.
$$

The corrected first inequality in the previous report's equation (19) is

$$
B_\nu(z):=\Psi_{0,\nu}(z)+\alpha_\nu\log z<\frac1{20},
\qquad 0<z\le\frac{111}{125},\quad
\frac1{20000}\le\nu\le\frac1{9900}.
\tag{2}
$$

The accompanying inequality Psi_(0,nu)(z_vac)>3/50 concerns the specified vacuum stationary points, not arbitrary z. The unrestricted interpretation of (2) is false: our directed-interval check at z=19/20, nu=1/10000 gives

$$
B_{1/10000}(19/20)
\in[0.0682151898015113143876,\ 0.0682151898015113143877],
$$

which exceeds 0.05; the expression diverges as z approaches 1. Pro says its earlier cumulative proof and checker used the restricted domain already. Since those attachments were not retrieved, that historical claim has not been independently verified. The correction itself is mathematically substantive and necessary.

We reconstructed a certificate for (2). Define

$$
H(s)=(1-s)^6-\frac{75000}{256}s^2(1-s)^3
+\frac{1506250000}{256^2}s^4,\qquad
g(z)=\log(16/z)-\pi t(z).
$$

Then

$$
B_\nu(z)=-\left(\frac1{12}+6\nu\right)\log(1-z)
-\frac{g(z)}6+\nu\log H(s)+16\nu\log2.
$$

Exact rational Bernstein subdivision proves 1/100<H(s)<92 on [0,1/4]. Also g(0)=0 and g is increasing, since, with S=2K/pi,

$$
g'(z)=\frac{1/((1-z)S(z)^2)-1}{z}\ge0,
$$

using K(z)<=pi/(2 sqrt(1-z)). On (0,1/50], discarding the nonpositive g term gives an upper bound below 0.003273. On the remaining interval, 100 equal rational subintervals and directed AGM enclosures give the largest upper enclosure

$$
[0.0428220446451243472417,\ 0.0428220446451243472418]<0.05.
$$

Thus (2) is independently certified over its full stated domain, rather than merely sampled at points.

## 3. A stronger real-phase estimate, also independently certified

The stationary map and modified maps are

$$
M_\nu(z)=\frac1{12}+\frac{\mathsf K(z)^2}{6\pi^2}
\big[1-2z-12\nu s f'(z)\big],
$$

$$
M^+_\nu=M_\nu+\frac{2\alpha_\nu z\mathsf K(z)^2}{\pi^2},\qquad
M^-_\nu=M_\nu-\frac{2\alpha_\nu(1-z)\mathsf K(z)^2}{\pi^2}.
$$

For r_nu=1/8+3nu, Pro strengthens the previous real-piece control to

$$
M^+_\nu(z)\ge r_\nu+\frac z{220800},\qquad
M^-_\nu(z)<\frac1{12},
\quad 0<z<1,\quad 0\le\nu\le1/9900.
\tag{3}
$$

We reconstructed the exact certificate using

$$
P(z,\nu)=(1-72\nu)H(s)-12\nu(1-z)(1-2z)H_s(s)>\frac1{100}.
$$

At each endpoint nu=0 and nu=1/9900, eight rational subintervals certify the strict bound. Affine dependence on nu covers the full parameter interval. The bracket defining M^+ is exactly 1+72nu+zP/H; K>=pi/2 and H<92 give the explicit denominator 24*100*92=220800. Reflection z -> 1-z gives the negative bracket for M^-.

These inequalities control the derivatives

$$
(\Psi_{\mu,\nu}+\alpha_\nu\log(1-z))'
=-2\pi t'(\mu-M^+_\nu),\qquad
(\Psi_{\mu,\nu}+\alpha_\nu\log z)'
=-2\pi t'(\mu-M^-_\nu).
$$

This verifies the stated real-phase inequalities. It does not by itself verify complex-contour domination or the signs of the exact functionals.

## 4. New four-functional parameters and the decisive overlap

The construction retains the multiplier

$$
b_m(z)=s^{-2m}[(j(z)-37500)^2+10000^2]^m
$$

and the two complementary channels kappa=0,1 from round 16. The new choices are

$$
\begin{aligned}
m_1&=\lceil23c/250000\rceil,&\gamma_1&=1185230/10^8,\\
m_2&=\lceil49c/500000\rceil,&\gamma_2&=1184861/10^8,\\
\sigma&=396115847/10^{12}.&&
\end{aligned}
$$

For nu_i=m_i/c, set d_(i,kappa)=c/8+3m_i+3kappa/2 and lambda_(i,kappa)=8gamma_i d_(i,kappa). Multiply the HMR beta + lambda alpha-tilde kernels by b_(m_i)(256s)^(-kappa). Their covariance has the complementary sign

$$
R_{i\kappa}(z)=-(-1)^\kappa(1-z)^{c/4-2}Q_{i\kappa}(z/(z-1)).
$$

Above Delta>r_i c+(kappa+1)/2, each action has the form

$$
\omega_{i\kappa}(\Delta)
=\big[1+(-1)^\kappa\cos2\pi(\Delta-c/8)\big]I_{i\kappa}(\Delta),
\qquad I_{i\kappa}>0.
$$

Consequently Omega_i=omega_(i,0)+omega_(i,1)>=2 min(I_(i,0),I_(i,1))>0 when both real integrals converge. The physical c is unchanged; this algebra does not assume thermal T-periodicity. The proposed functional is

$$
\mathcal A_c=e^{\sigma c}\Omega_1+\Omega_2.
\tag{4}
$$

Let E_i=-(1+8nu_i)log 2, let z_L be family 2's small-z stationary point at mu=r_1, and fix the rational probe

$$
z_H=0.00028728424355747245437440171.
$$

Define

$$
L_2=\Psi_{r_1,\nu_2}(z_L),\qquad
H_1=\Psi_{r_2,\nu_1}(z_H)+\alpha_{\nu_1}\log(1-z_H).
$$

The decisive condition remains E_2-H_1<sigma<L_2-E_1. Our independent interval calculation covers both boxes

$$
\nu_1\in[23/250000,23/250000+10^{-22}],\qquad
\nu_2\in[49/500000,49/500000+10^{-22}].
$$

It obtains

$$
\begin{aligned}
L_2-E_1-\sigma
&\in[1.08790618310,1.08792955070]\times10^{-11},\\
\sigma-(E_2-H_1)
&\in[9.9239799541,9.9239799673]\times10^{-12}.
\end{aligned}
\tag{5}
$$

Both are strictly above 9e-12. The intervals in (5) are deliberately widened from the saved output. The stationary bracket has strict opposite residual signs uniformly over the parameter boxes. This establishes existence of a root in that bracket; it is not a proof of global uniqueness of stationary points.

Additional independent interval checks give:

| Quantity | Family 1 | Family 2 |
|---|---|---|
| Vacuum stationary point, approximately | 0.887890860357935 | 0.887911675469858 |
| Chosen primary boundary z_b | 0.11210072 | 0.11203767 |
| M_nu(z_b), upper bound | 0.117559999707 | 0.117559999388 |
| gamma_i - s(z_b)/(4(s(z_b)+2)), lower bound | 3.6743e-7 | 2.2262e-6 |
| s(z_vac)/(4(s(z_vac)+2)) - gamma_i, lower bound | 3.7346e-7 | 2.2317e-6 |
| Vacuum stationary phase, lower bound | 0.0679830 | 0.0681302 |

All selected primary nomes are below 1/128, and the vacuum nomes lie in (0.133,0.135), matching the reported complex estimates' domains.

Conditional on the analytic lemmas, the five-region argument is:

| Dimension ratio | Source of positivity of (4) |
|---|---|
| 0.11756 <= mu <= r_1-h | Both families' low-energy actions are positive |
| abs(mu-r_1) <= h | Family 2 dominates weighted family 1's absolute uncertainty because L_2>sigma+E_1 |
| r_1+h <= mu <= r_2-h | Family 1 is positive in its high-energy region and family 2 in its low-energy region |
| abs(mu-r_2) <= h | Weighted family 1 dominates family 2's uncertainty because sigma+H_1>E_2 |
| mu >= r_2+h | Both complementary pairs have positive convergent real-integral actions |

Two absolute-value rows of the public table are malformed; this table uses the surrounding explicit inequalities. Pro chooses epsilon=10^-13 and sufficiently small fixed z_0,h, including 2pi h t(z_0)<epsilon and h<z_0/441600. The parameter boxes, contours, epsilon and h must be fixed before taking a common large-c threshold. Small positive margins are sufficient for an existential asymptotic result if the error estimates are uniform; they do not supply a practical finite-c threshold.

## 5. What the fuller audit adds, and what remains unchecked here

The report retains the exact nome product, finite-contour representation, and global modulus bounds from round 16. It now displays the main finite polynomial for the small-nome certificate explicitly. In the report's notation W_12(q)=sum_(i=0)^12 w_i q^i, r=u/128, and K_l(t)=(1-T_l(t))/(1-t), the polynomial is

$$
\begin{aligned}
&W_{12}(r^2)^2\left[30000(1+r)^4+30000^2r(1+r)^2v
+\frac23 30000^3r^2v^2\right]\\
&\quad+2\sum_{i>j}w_iw_jr^{2(i+j)-1}(1+r)^6
K_{2(i-j)}(1-2v).
\end{aligned}
$$

It reportedly has degree (52,23), positive Bernstein coefficients above 18 after splitting u at 1/2, and an omitted-series correction below 0.008 using a Cauchy radius 0.001. The separate vacuum-nome certificate uses coefficients through degree 80 and 1,000 rational intervals. **These full complex certificates and their tail estimates have not been independently reconstructed here.**

Pro also elaborates its Barnes-contour proof of the five exact kernel limits

$$
{}_3F_2(A,B,2d+\alpha;d+\beta,d+\gamma;q)=1+O_K(1/d).
$$

The stated domain is a fixed compact set of arguments away from q=1, including specified boundary values on the cut. It is not a claim uniform as q approaches 1 or infinity with d. The proof moves the Barnes contour past residues 0 and 1, addresses parameter continuation, divides the imaginary tail into three regimes, and uses integration by parts for a conditional tail. The elementary exponential-rate inequality was independently checked in round 16. The continuation, full integrand estimates, and conditional-tail argument remain unaudited here. [DLMF 5.11](https://dlmf.nist.gov/5.11) provides relevant gamma asymptotic remainder tools, not this new uniform kernel result by itself.

The report then claims uniform exact primary signs on every fixed interval 0.11756<=mu<=r_i-h, positivity of the complete vacuum, absolute endpoint-layer upper estimates, and positive high-energy lower estimates. It normalizes by the actual complete vacuum action A_c(F_0-2F_1+F_2)>0. The stated spectral-interchange majorants are fixed-c real-endpoint powers times logarithms and vertical-contour decay T^(-2-2kappa)(1+log T)^2. These are the remaining steps needed to conclude (1); finite rate comparisons alone do not establish them.

Pro reports correcting an old subdivision routine that could print a failure and stop without raising an error. It says that branch was not encountered by the successful certificates and that the new routine fails explicitly on uncertified intervals. Our separately written exact subdivision routine also rejects uncertified leaves. This independently verifies the real polynomial statements above, but does not attest to the historical program's execution.

## 6. A new local obstruction to continued parameter tuning

This is a structural result rather than another candidate coefficient. Generalize the positive multiplier factor to

$$
P_j(j)=(j-J_0)^2+B_0^2,\qquad B_0>0.
$$

For neighboring strengths nu and nu+delta, delta>0, let Gamma(nu,delta) be the width of the allowed exponential-weight interval in the same two-rate comparison, evaluated at the small-z low-energy stationary branch and the high-energy real maximum. Pro derives

$$
\Gamma(\nu,\delta)
=C_2(\nu)\delta^2+\frac12C_2'(\nu)\delta^3+O_\nu(\delta^4),
\qquad
C_2(\nu)=\frac{18}{(1/8+3\nu)^2}
\left[\frac7{64}-\frac{J_0-828}{32}\nu\right].
\tag{6}
$$

We independently derived the endpoint series and checked both coefficients symbolically. Specifically,

$$
g(z)=\frac z2+\frac{13z^2}{64}+\frac{23z^3}{192}+O(z^4),
$$

$$
\Psi_{r_\nu+v,\nu}(z)=E_\nu+2v\log(z/16)+F_\nu(z)+2v g(z),
$$

$$
F_\nu(z)=r_\nu z+
\left[\frac{15}{256}+\frac{924-J_0}{128}\nu\right]z^2+
\left[\frac{29}{768}+\frac{860-J_0}{128}\nu\right]z^3+O(z^4).
$$

With e=3delta, both stationary locations have leading term 2e/r_nu. Rescaling z=e y yields nondegenerate limiting stationary equations, so the implicit function theorem gives the local analytic branches at fixed nu. The e log e terms cancel in the width, and substitution reproduces (6). B_0 does not enter through cubic order.

For J_0=37500, the threshold is

$$
\nu_{\rm loc}=\frac7{73344}=0.00009544066317626527\ldots.
$$

Below this threshold sufficiently close pairs have positive overlap width; above it sufficiently close pairs have negative width. At the threshold the quadratic term vanishes and the cubic coefficient is exactly -684969590784/1042441<0, so the one-sided nearby-pair construction also fails there. More generally, for J_0>828 the threshold is 7/[2(J_0-828)].

This obstruction concerns the specified two-rate comparison. It does not prove that every functional in the family is negative somewhere, exclude more families or signed cancellations, establish a lower bound for the torus optimization problem, or invalidate the successful finite separation in section 4. The current lower strength 0.000092 is below nu_loc, while the upper strength 0.000098 is above it.

At the threshold, the associated reflected stationary coefficient has our independent enclosure

$$
[0.1175578706573516110689,\ 0.1175578706573516111185].
\tag{7}
$$

This is a **local phase-geometry diagnostic**, not a new proved gap bound or a global optimum. Its proximity to 0.11756 suggests diminishing returns from nearby-pair tuning at fixed J_0. Changing B_0 alone does not shift the leading local threshold in (6); changing the multiplier more substantially or changing the combination strategy is not excluded.

## 7. Verification provenance and assessment

The independent program uses exact rational polynomial coefficients, symbolic series identities, and directed interval arithmetic with 22 AGM steps and 140 interval decimal digits. Ordinary high-precision root finding only proposes brackets; interval residual signs certify the recorded brackets. All executed local checks passed. The saved output explicitly sets `full_0_11756_gap_theorem_independently_verified` to false. The program imports shared definitions from round-16-checks.py without executing that earlier program's main routine.

Pro reports that its own invocation `OPENBLAS_NUM_THREADS=1 python -u conjecture_c_checks.py --round15` passed its internal round-14 and round-15 checks and exited with code 0. Those internal numbers differ from this repository's round numbering. It also reports that an attempted full historical rerun timed out after 400 seconds during an unchanged earlier finite-field-rank computation. The full historical rerun therefore did not complete; this should not be described as a fresh successful run of every past check. We did not execute either Pro run or its attachments.

This round makes three concrete advances: it resolves the previously flagged inequality-domain problem with a checkable restricted estimate, supplies a better proposed coefficient with independently verified rate margins, and explains a local limitation of further tuning in this construction. The central remaining uncertainty is the full analytic and computer-assisted proof audit, especially the complex-contour and uniform-kernel steps. The work is progressing, but the local diagnostic warns against expecting a large advance toward 1/12 from continued small adjustments of these two strengths alone. No admissible counterfamily or new use of integrality, discreteness, or full spin-dependent modular constraints is supplied.
