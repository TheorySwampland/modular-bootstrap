# Conjecture C — Pro research round 16

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message 3d4cde45-c86c-43a2-bace-a37ec242eca9, following user message 72737d87-86d4-4d43-8929-824ae889fa66 and the [round 16 prompt](round-16-prompt.md).  
**Status:** Pro reports a computer-assisted proof of a uniform coefficient **0.11759**, using four deformed HMR functionals. This is the first report in this sequence claiming completion of an improved asymptotic gap certificate. **The full new theorem has not been independently verified here. Conjecture C remains unresolved.**

The public report was read in full. Its certificate archive opened a browser-blocked download page; the cumulative proof, source program, and execution-output attachments were not retrieved or executed. This note separates the reported theorem from [our independent selective checks](round-16-checks.py), whose [actual output](round-16-checks.json) is saved. No priority or literature-wide optimality claim is made.

**Subsequent update:** [Round 17](round-17.md) explicitly restricts the inequality discussed in section 5 to 0<z<=111/125 and 1/20000<=nu<=1/9900; our new checks certify that restricted estimate. Pro also reports a stronger coefficient 0.11756. The complete new gap theorem still awaits independent audit.

## 1. The reported theorem and its scope

Pro now claims

$$
\exists C_*<\infty\quad\forall c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{11759}{100000}c=0.11759c.
\tag{1}
$$

Here c is each chiral central charge, c_L=c_R=c, and the gap includes every spin. The proof is claimed for the larger positive thermal-measure class, so it does **not** use integer degeneracies, discreteness, integer spin, or the additional information in full angular modular crossing. It retains the complete Virasoro vacuum.

The benchmark being improved is the specific Virasoro HMR asymptotic coefficient 0.117600781342389937..., from [HMR section 7.3, equation (233)](https://arxiv.org/html/1905.01319v2#S7.SS3). The reported decrement is about 1.07813424e-5 in the coefficient, or 0.00917% relative to that benchmark. The target 1/12=0.083333... is still far lower.

No numerical sufficient C_* is supplied. The number 10^15 below only places rounded parameters in small certified boxes; it is **not** an established starting charge for (1). An existential uniform large-c theorem does not require a numerically evaluated starting charge, provided all uniform estimates are proved.

Our evidence status is:

| Item | Status in this record |
|---|---|
| Complementary-channel covariance algebra | Independently checked |
| Strict cross-family exponential overlap | Independently enclosed, including both parameter boxes |
| Leading signs at both vacuum locations and the proposed primary threshold | Independently enclosed; these are selected stationary signs |
| Exact nome product | Independently derived from theta identities and numerically checked |
| Elementary Barnes rate inequality | Independently checked; not the complete Barnes estimate |
| Global modulus certificates, uniform kernel remainders, full continuum/vacuum signs | Reported by Pro; not independently reconstructed in full |
| New gap theorem (1) | Reported proof, pending complete independent audit |

The established HMR benchmark and the new proof claim should remain separately labeled until that audit. Previous round-15 failures are not retracted.

## 2. Four functionals instead of one family

Use

$$
a=\frac{c-1}{12},\quad s=z(1-z),\quad
t(z)=\frac{\mathsf K(1-z)}{\mathsf K(z)},\quad \tau(z)=it(z),
$$

with elliptic parameter z. Define

$$
f_\Delta(z)=[256s]^{-c/12}
\frac{e^{2\pi i\tau(z)(\Delta-a)}}{\eta(\tau(z))^2},
\qquad \mathscr F_\Delta(z)=f_\Delta(z)-f_\Delta(1-z).
$$

The exact complete vacuum is \(\mathscr F_0-2\mathscr F_1+\mathscr F_2\).

Retain the round-14 multiplier

$$
j(z)=256\frac{(1-s)^3}{s^2},\qquad
b_m(z)=s^{-2m}\big[(j(z)-37500)^2+10000^2\big]^m.
$$

The new parameters are

$$
m_1=\lceil c/20000\rceil,\quad \gamma_1=1185054/10^8,
\qquad
m_2=\lceil c/10000\rceil,\quad \gamma_2=1182025/10^8.
$$

For i=1,2 and kappa=0,1,

$$
d_{i\kappa}=c/8+3m_i+3\kappa/2,\quad
\lambda_{i\kappa}=8\gamma_i d_{i\kappa},\quad h_\kappa=(256s)^{-\kappa},
$$

$$
(Q_{i\kappa},R_{i\kappa})
=b_{m_i}h_\kappa\big[(Q^\beta_{d_{i\kappa}},R^\beta_{d_{i\kappa}})
+\lambda_{i\kappa}(Q^{\widetilde\alpha}_{d_{i\kappa}},R^{\widetilde\alpha}_{d_{i\kappa}})\big].
$$

The base kernels are those in HMR equations (117), (118), and (123). The report imports global Q positivity from the optimized mixture after (233), interpolating with positive beta to allow the smaller gamma values. We verified that this positivity statement appears in the primary source; we have not re-proved the imported result for every auxiliary parameter.

The channel kappa=1 supplies a sign in the exact covariance:

$$
R_{i\kappa}(z)=-(-1)^\kappa(1-z)^{c/4-2}Q_{i\kappa}(Tz),
\quad Tz=\frac z{z-1}.
$$

Indeed, s(Tz)=-s/(1-z)^3, j(Tz)=j(z), and the multiplier transforms by (-1)^kappa(1-z)^(6m+3kappa), exactly canceling the auxiliary exponent shift. This algebra was independently checked. The physical central charge has not been changed, and no thermal T-periodicity is assumed.

Put nu_i=m_i/c and r_i=1/8+3nu_i. In the convergent region

$$
\Delta>r_ic+\frac{\kappa+1}{2},\qquad
\omega_{i\kappa}(\Delta)
=\big[1+(-1)^\kappa\cos 2\pi(\Delta-c/8)\big]I_{i\kappa}(\Delta),
$$

where I is the positive integral of Q f on (0,1). Thus

$$
\Omega_i=\omega_{i0}+\omega_{i1},\qquad
\Omega_i(\Delta)\ge2\min(I_{i0},I_{i1})>0
$$

when both integrals converge. This removes the shared high-energy zeros that prevented one family from uniformly dominating another.

## 3. Reported completion of global contour control

The finite-contour representation is the round-15 formula with the complementary phase:

$$
\begin{aligned}
\omega_{i\kappa}(\Delta)={}&
\big[1+(-1)^\kappa\cos 2\pi(\Delta-c/8)\big]
\int_{z_0}^1Q_{i\kappa}f_\Delta\,dz\\
&-\int_0^{z_0}Q_{i\kappa}(1-z)f_\Delta\,dz
+\Re\int_\Gamma R_{i\kappa}f_\Delta\,dz.
\end{aligned}
$$

Gamma is the image of tau=x+i t(z_0), 0<=x<=1. Fixed-c absolute spectral interchange is reported with real-endpoint majorant (1-z)^(2kappa) times logarithms, and original vertical-contour majorant O(T^(-2-2kappa)(1+log T)^2). Spectrum-dependent constants here are compatible with a universal bound: the kernel sign threshold must be uniform, but the spectral interchange can be proved after c and Z have been fixed.

The new global input starts with an exact nome product. Write q=exp(2pi i tau), D=eta^24, and

$$
\mathcal W=E_4^6-75000E_4^3D+1506250000D^2.
$$

Then

$$
b_m f_\Delta=2^{-c-8m}q^{\Delta-c/8-3m}\mathcal W(q)^m
\prod_{n\ge1}(1+q^{n-1/2})^{2c+48m}
\prod_{n\ge1}(1-q^n)^{-48m-2}.
\tag{2}
$$

The complete vacuum multiplies (2) by (1-q)^2. Independently, (2) follows from s=16eta^12/theta_3^12, j=E_4^3/eta^24, and the theta_3 product. Our three numerical comparisons with theta/eta definitions have relative errors below 5e-130; this is a numerical identity check, not a global sign certificate.

For r=exp(-pi t), 0<=x<=1 and 0<=nu<=1/9900, Pro reports whole-interval modulus bounds

$$
\frac{|b_m f_\Delta(\lambda(x+it))|}{b_m f_\Delta(\lambda(it))}
\le \exp\left[-\frac25c\frac r{(1+r)^2}(1-\cos\pi x)\right]
\quad(r\le1/128),
$$

and exp[-c(1-cos pi x)/25] for 0.133<=r<=0.135. Here lambda is the elliptic modular lambda function, not the mixing coefficient. The bounds are also reported for the complete vacuum and the leading exponential phase.

The small-nome certificate reportedly uses an exact bivariate polynomial of degree (52,23), Bernstein subdivision at 1/2, positive coefficients above 18, and a Cauchy tail below 0.008 in the cleared inequality. The vacuum-nome certificate reportedly uses q-series coefficients through degree 80 and 1,000 rational subintervals. These polynomials and execution results were not available in the retrieved report, and were not independently reconstructed.

Pro also supplies a new analytic Barnes-contour argument for uniform large-d limits of the five exact kernel hypergeometric functions, on compact sets away from their singular point, including specified boundary values on the cut. A key rate is

$$
G(u)=\log\frac{1+u^2/4}{1+u^2}-u\arctan(u/2)
+2u\arctan u-\frac{\pi u}{2},
$$

$$
G''(u)=\frac6{(1+u^2)(4+u^2)}>0,\qquad
G(u)\le-0.9\min(u,1).
$$

We checked this elementary inequality: G'(infinity)=0, so G decreases; G(1)=log(5/8)-atan(1/2) lies in (-0.9336512382465416698652,-0.9336512382465416698651), and convexity controls [0,1]. This does **not** verify the surrounding Barnes integrand estimates, continuation across negative half-integer parameters, or conditional-tail integration by parts. [DLMF 5.11](https://dlmf.nist.gov/5.11) supplies general gamma asymptotic error results, not the new uniform theorem by itself.

The claimed limiting kernel profile is

$$
-\Im\mathscr R_\gamma(z+i0)
=\frac{(2z-1)[s-4\gamma(s+2)]}{s^{5/2}}.
$$

Together with global contour bounds and both real-piece estimates, Pro reports positivity of each complete vacuum action and of each primary action for every fixed compact interval

$$
0.11759\le\Delta/c\le r_i-\delta,\qquad \delta>0,
$$

uniformly for sufficiently large real c. This is a substantially stronger claim than the previous stationary calculation.

## 4. The cross-family overlap: independently checked

The phase is

$$
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)
-2\pi(\mu-1/12)t(z)+\nu\{\log[(j-37500)^2+10000^2]-2\log s\}.
$$

The endpoint rate is E(nu)=-(1+8nu)log 2. The report bounds each family's absolute action in its own endpoint layer by a polynomial prefactor times exp[c(E(nu)+3epsilon)]. It then uses the other family's controlled positive action to dominate that entire layer.

At central strengths nu_1=1/20000, nu_2=1/10000, let z_L be family 2's stationary point at mu=r_1 and choose the exact rational high-energy probe z_H=0.0023925802544308. Define

$$
L_2=\Psi_{r_1,\nu_2}(z_L),\quad
H_1=\Psi_{r_2,\nu_1}(z_H)+(1/4+6\nu_1)\log(1-z_H).
$$

Pro reports

$$
L_2-E(\nu_1)\simeq0.00266473549945,
\qquad E(\nu_2)-H_1\simeq0.00266466843403.
$$

Therefore sigma=26647/10^7=0.0026647 lies between them. The proposed final functional is

$$
\mathcal A_c=e^{\sigma c}\Omega_1+\Omega_2.
\tag{3}
$$

Our independent directed-interval calculation used 18 AGM steps, bounding the limiting AGM between geometric and arithmetic iterates. It checked the full parameter boxes nu_i in [nu_i^0,nu_i^0+10^-15], with a bracket for z_L whose endpoint residuals have opposite signs uniformly in both boxes. It obtained the conservative enclosures

$$
\begin{aligned}
L_2-E(\nu_1)-\sigma
&\in[3.54292885948004,3.55696145987309]\times10^{-8},\\
\sigma-[E(\nu_2)-H_1]
&\in[3.15659211932449,3.15660268944450]\times10^{-8}.
\end{aligned}
$$

Both are strictly above 2.9e-8, independently confirming the decisive **finite rate comparison**. This does not, on its own, prove that the exact functional has the asserted upper and lower asymptotics.

The intended complete coverage, reconstructed from the surrounding inequalities because two rows of the public table are malformed, is:

| Dimension ratio | Reason for positivity of (3), conditional on the reported lemmas |
|---|---|
| 0.11759 <= mu <= r_1-h | Both families have positive low-energy actions |
| abs(mu-r_1) <= h | Family 2's positive action dominates exp(sigma c) times family 1's absolute uncertainty, since L_2 > sigma+E_1 |
| r_1+h <= mu <= r_2-h | Family 1 has positive high-energy action and family 2 positive low-energy action |
| abs(mu-r_2) <= h | Weighted family 1 dominates family 2's uncertainty, since sigma+H_1 > E_2 |
| mu >= r_2+h | Both complementary pairs have strictly positive convergent real-integral actions |

Choose the error tolerance smaller than the rate margins, and h>0 small enough to preserve them, before taking c large. The O(1) shifts in the real-integral convergence thresholds are eventually smaller than hc. The claimed kernel prefactors Xi_i=C_(d_i0)d_i0 grow only as sqrt(c), so strict exponential margins can dominate polynomial losses. This is the new proposed mechanism for avoiding a nonuniform saddle approximation in a shrinking endpoint layer.

Our additional stationary checks enclose roots near

| Family | Vacuum stationary point | Primary point at mu=0.11759 |
|---|---|---|
| 1 | 0.887746626566331 | 0.112082709311532 |
| 2 | 0.887918625691884 | 0.111555463293199 |

The leading profile is positive in each of the four tiny root brackets. The family-1 primary value is only about 0.000401192, so a strict but small sign margin matters. These checks do not prove uniqueness of all stationary points or the profile sign on the whole required interval.

## 5. Complete vacuum, normalization, and audit priorities

Pro reports W_c=A_c(F_vac)>0, then normalizes by that actual complete vacuum action. The asserted all-dimension positivity and fixed-c spectral interchange give

$$
0=1+\sum_A d_A\,\frac{\mathcal A_c(\mathscr F_{\Delta_A})}{W_c}>0
$$

under a gap at least 0.11759c. If the preceding lemmas hold, this is the correct contradiction and gives (1); there is no need to assume attainment or nonempty admissible classes.

The report also gives a finite-contour coefficient-variation bound after normalization, O(sqrt(c)exp(-c/20)). Our algebra confirms that the stated component estimates imply a sufficient exponent margin: 0.06-32log(10)/9900 > 0.0525573 > 1/20. We did not verify those component norm or vacuum lower bounds themselves. This is not a compact thermal-seed norm.

Before promoting the reported theorem to an independently checked result, the important outstanding audit items are:

1. Retrieve and reconstruct the full rational/Bernstein and Cauchy-tail certificates for global contour domination and real-piece estimates.
2. Check every step of the uniform exact-kernel Barnes argument, including branches and conditional tails. Verifying the elementary G inequality is insufficient.
3. Check the passage from these estimates to signs over complete compact spectral intervals and the complete vacuum, and then the two endpoint layers with common constants.
4. Make domains explicit. In particular, the visible equation (19), Psi_(0,nu)(z)+(1/4+6nu)log z < 0.05, must be restricted to the relevant second-real-integral interval. It cannot hold on all (0,1), since its left side tends to +infinity as z approaches 1. Context suggests the restricted interval is intended; this is a scope clarification to verify in the full proof, not a demonstrated refutation of that intended estimate.

The public report states that its cumulative program passed all executed assertions. We cannot independently attest to that execution. It also reports a complementary rational-kernel check at analytic c=0, while an optional physical-c quadrature was stopped without a result. Neither is evidence from an admissible c=0 spectrum.

## 6. Assessment

This is a material change in the research trajectory: a concrete proposed way around the endpoint sign obstruction, supported by a strictly positive overlap that survives our interval check. It is more than another optimization of a formal stationary coefficient. The numerical gain is small, but a validated proof would demonstrate that the HMR coefficient can be improved by this enlarged functional construction.

The previous single-family candidate has not been proved positive; its finite-c failures remain valid. The four-functional combination is a different construction. The new report does not advance the congruence-window route or show that integrality, discreteness, and full spin-dependent modular invariance force the BTZ coefficient. Conjecture C remains open, and the immediate evidence gap is complete independent verification of the newly claimed weaker theorem.

## 7. Local verification record

`round-16-checks.py` completed successfully and wrote `round-16-checks.json`. It reconstructs only the checks described above. An initial local symbolic assertion was corrected by simplifying a nested rational expression that `cancel` had left unsimplified; the final exact covariance identity is zero. No mathematical claim was changed by that implementation correction.

No Pro attachments were executed, no full uniform sign theorem is certified by these checks, and no manuscript definitions or baseline survey results were altered.
