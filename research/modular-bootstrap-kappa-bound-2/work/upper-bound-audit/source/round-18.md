# Conjecture C — Pro research round 18

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message 0fb1593c-9c27-46cd-b275-b81095eb9999, following user message fc4fb7b8-f8f2-4601-98c4-94a87c96c7a2 and the [round 18 prompt](round-18-prompt.md). The report is titled “A three-family construction gives 0.11719c; Conjecture C remains unresolved.”  
**Status:** Pro reports a uniform coefficient **0.11719**, using a changed multiplier and three families with two complementary channels each. Its principal structural result is a positive three-family comparison cycle even though all three pair comparisons fail for the selected parameters. **The complete new gap theorem has not been independently verified here. Conjecture C remains unresolved.**

The public report was read in full. File labels appear at its end, but the retrieved rendered reply did not expose corresponding attachment hyperlinks; only its HMR and DLMF citation links were available. No Pro attachments were retrieved or executed. Our separately reconstructed [selective checks](round-18-checks.py) completed with exit code 0 and wrote [their actual output](round-18-checks.json).

**Subsequent update:** [Round 19](round-19.md) reports a stronger coefficient 0.11714 using the same shape at larger certified strengths, plus an exact mixed-shape contour reduction and an unproved numerical stationary candidate. The full reported theorem still awaits independent audit.

## 1. Reported theorem, conventions, and comparison

The claim is

$$
\exists C_*<\infty\quad\forall\text{ real }c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{11719}{100000}c=0.11719c.
\tag{1}
$$

Here c_L=c_R=c, and the gap includes all spins. The claimed proof retains the complete Virasoro vacuum and applies to the larger positive thermal-measure class. It does not use integer spin, integer multiplicities, discrete support, or extra full angular modular-crossing information.

| Coefficient of c | Role |
|---|---|
| 0.117600781342389937... | Specific published Virasoro HMR benchmark, [section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) |
| 0.11756 | Previous round's reported uniform theorem, complete independent audit pending |
| 0.11719 | This round's stronger reported uniform theorem, complete independent audit pending |
| 1/12 = 0.083333... | Conjecture C target, still unproved |

The coefficient decreases by 0.00037 from round 17, and by approximately 0.00041078134239 from the quoted HMR benchmark. Neither Pro nor this record claims a literature-wide optimum or priority.

No numerical sufficient C_* is supplied. The condition c>=10^24 only places rounded strengths in the parameter boxes used by the finite certificates. It does not establish a starting charge for the full theorem.

## 2. The main new mechanism: a positive cycle

Suppose each family i has uncertain sign only near its own threshold r_i c. Let E_i bound the exponential rate of its absolute action there, and let R_(j,i) be a positive donor rate supplied by family j in that interval. Define

$$
A_{ij}=R_{j,i}-E_i.
$$

For weights exp(c w_i), a sufficient domination condition is

$$
w_j+A_{ij}>w_i.
\tag{2}
$$

The comparison assumes disjoint uncertain intervals, nonnegativity of every other family outside its own interval, and uniformly subexponential prefactors.

For a finite complete directed graph of available comparisons, weights satisfying

$$
\max_{j\ne i}(w_j+A_{ij})>w_i\qquad\text{for every }i
\tag{3}
$$

exist if and only if there is a positive directed cycle. The elementary proof checks out independently: following one strict donor from each vertex eventually reaches a cycle, and summing cancels the vertex weights. Conversely, distribute the positive cycle sum as strict margins around that cycle, solve the resulting weight differences, and give any other vertex a sufficiently small weight to be dominated by a cycle vertex. Completeness matters for that last direct extension; no claim for arbitrary disconnected graphs is made.

This is an equivalence for the comparison inequalities, not a necessary condition for positivity of the exact functionals. Their absolute bounds could be loose or their apparently uncertain actions could already be positive.

The selected cycle is 1 -> 2 -> 3 -> 1, with an arrow i -> j meaning **j donates at i's problematic interval**. Thus family 2 covers family 1, family 3 covers family 2, and family 1 covers family 3. Three-family feasibility does not require a feasible two-family subsystem.

## 3. Why the local obstruction can be bypassed

Let r_nu=1/8+3nu and E(nu)=-(1+8nu)log 2. For the quadratic multiplier class,

$$
\Psi_{r_\nu+v,\nu}(z)=E(\nu)+2v\log(z/16)+F_\nu(z)+2v g(z),
$$

with F_nu(z)=r_nu z+O(z^2) and g(z)=z/2+O(z^2). For nearby strengths nu and nu+delta, delta>0, denote the stronger-to-weaker gain by U and the reverse gain by D. Rescaling z=delta y gives nondegenerate limiting stationary equations at y=6/r_nu. Consequently, at fixed nu,

$$
\begin{aligned}
U(\nu,\delta)&=-6\delta\log\delta+A(\nu)\delta+O_\nu(\delta^2),\\
D(\nu,\delta)&=6\delta\log\delta-A(\nu)\delta+O_\nu(\delta^2),\\
A(\nu)&=6+6\log(8r_\nu/3)-8\log2.
\end{aligned}
$$

The adjacent three-cycle therefore has

$$
U(\nu,\delta)+U(\nu+\delta,\delta)+D(\nu,2\delta)
=12\delta\log2+O_\nu(\delta^2)>0
\tag{4}
$$

for sufficiently small positive delta. We checked the leading cancellation symbolically and reviewed the rescaled stationary-branch justification. In a pair cycle the leading delta log delta and delta terms cancel, leaving the order-delta^2 obstruction from round 17. The three-cycle has a positive order-delta term.

This does not contradict the earlier local theorem. For the changed J_0=23000, its pair threshold becomes 7/44344, below all three strengths used here. Nor does (4) alone establish a uniform gap theorem: actual strengths and contours must first be fixed, with all global estimates verified. No simultaneous delta -> 0 and c -> infinity limit is used in the reported proof of (1).

## 4. Changed multiplier and six exact functionals

Retain s=z(1-z), t(z)=K(1-z)/K(z), tau=it, j=256(1-s)^3/s^2, with z the elliptic parameter. The multiplier is now

$$
b_m(z)=s^{-2m}\big[(j(z)-23000)^2+4000^2\big]^m.
\tag{5}
$$

The previous shape had J_0=37500 and B_0=10000. The new parameters are

| Family i | m_i(c) | gamma_i, exact decimal |
|---|---|---|
| 1 | ceil(33c/200000) | 0.0116039312 |
| 2 | ceil(331c/2000000) | 0.0116024236 |
| 3 | ceil(83c/500000) | 0.0116009216 |

For each kappa=0,1, set d_(i,kappa)=c/8+3m_i+3kappa/2 and lambda_(i,kappa)=8gamma_i d_(i,kappa). Multiply both kernels of the HMR beta + lambda alpha-tilde pair by b_(m_i)(256s)^(-kappa). The physical character remains

$$
f_\Delta(z)=[256s]^{-c/12}
\frac{e^{2\pi i\tau(z)(\Delta-(c-1)/12)}}{\eta(\tau(z))^2}.
$$

The covariance, complementary sign, and finite-contour identity are those of rounds 16–17, with the new multiplier. Since j(z/(z-1))=j(z), the changed polynomial preserves the same covariance algebra. In the convergent real-integral region,

$$
\omega_{i\kappa}(\Delta)=
\big[1+(-1)^\kappa\cos2\pi(\Delta-c/8)\big]I_{i\kappa}(\Delta),
\qquad I_{i\kappa}>0,
$$

for Delta>r_i c+(kappa+1)/2, where nu_i=m_i/c and r_i=1/8+3nu_i. Thus

$$
\Omega_i=\omega_{i0}+\omega_{i1}\ge2\min(I_{i0},I_{i1})>0.
$$

The two channels avoid common high-energy zeros. Below real-integral convergence, Pro uses the exact finite contour, not a value assigned to a divergent integral. The imported positive-Q input remains the HMR inequality following equation (233), interpolated with the positive beta kernel for smaller gamma. Its full analytic dependence is not re-proved in our selective checks.

## 5. Independent finite rate and sign checks

The parameter boxes are nu_i in [nu_i^0,nu_i^0+10^-24], with centers 0.000165, 0.0001655, and 0.000166. Our directed calculations use 24 AGM steps, bounding the limiting AGM between the geometric and arithmetic iterates, and 150 interval decimal digits.

For stronger donors, we enclose the small-z root of M_(nu_j)(z)=r_i and evaluate Psi_(r_i,nu_j)(z)-E_i. For a weaker donor, the high-real rate is Psi_(r_i,nu_j)(z)+(1/4+6nu_j)log(1-z)-E_i. The actual sufficient three-cycle check uses a **fixed rational probe** for the high-real 3 -> 1 edge, whose full value is saved in the output. It does not require independent proof that this probe is the global maximum.

Our conservative enclosures are

$$
\begin{aligned}
A_{12}&\in[0.0000404694213390318105,\ 0.0000404694213390600312],\\
A_{23}&\in[0.0000404694571471305182,\ 0.0000404694571471587403],\\
A_{31}&\in[-0.0000767799997929528888,\ -0.0000767799997929528885].
\end{aligned}
$$

Their sum is enclosed by

$$
[0.0000041588786932094401,\ 0.0000041588786932658828]>4\times10^{-6}.
$$

The chosen weights are

$$
w_1=\frac{39083}{500000000}=0.000078166,\quad
w_2=\frac{39083}{1000000000}=0.000039083,\quad w_3=0,
$$

and the proposed combination is

$$
\mathcal A_c=e^{cw_1}\Omega_1+e^{cw_2}\Omega_2+\Omega_3.
\tag{6}
$$

The three strict margins w_j+A_(ij)-w_i are approximately 1.386421339e-6, 1.386457147e-6, and 1.386000207e-6; all are independently enclosed above 1.385e-6. These are finite exponential-rate comparisons, not independently proved asymptotics of the exact actions.

Pro also reports **optimized** pair gains of approximately -1.463675e-12, -1.562626e-12, and -6.052622e-12 for pairs (1,2), (2,3), and (1,3). We independently enclose negative pair sums at the corresponding stationary branches. We have not independently established that those high-real stationary points are global maxima, so the global optimality part of this particular pair-failure assertion retains Pro's reported status.

The independent selected-sign checks are:

| Family | Vacuum stationary point, approximately | Primary boundary z_b | Upper enclosure for M_nu(z_b) |
|---|---|---|---|
| 1 | 0.890690477765805710 | 0.109281548315 | 0.1171899999999935931628 |
| 2 | 0.890699574781904319 | 0.109256700780 | 0.1171899999999401975948 |
| 3 | 0.890708664671622189 | 0.109231973756 | 0.1171899999999550273331 |

Every row has gamma_i-G(z_b)>10^-6 and G(z_vac)-gamma_i>10^-6, where G(z)=s/[4(s+2)]. The vacuum phases exceed 0.0693, hence exceed 3/50. Primary nomes are below 1/128; vacuum nomes lie in (0.134,0.136). Root existence is certified by strict interval residual signs, but global uniqueness and full interval signs are not established by these selected checks.

## 6. New real-piece certificates: independently reconstructed

For the new multiplier, define

$$
H(s)=(1-s)^6-\frac{46000}{256}s^2(1-s)^3
+\frac{545000000}{256^2}s^4,
$$

$$
P_\nu=(1-72\nu)H-12\nu(1-z)(1-2z)H_s.
$$

Our exact rational Bernstein subdivision certifies 1/100<H<34 on [0,1/4] using five pieces, and P_nu>1/100 on [0,1] using ten pieces at each endpoint nu=0 and nu=1/6000. Affine dependence covers all intermediate nu. The same algebra as in round 17 yields

$$
M^+_\nu\ge r_\nu+\frac z{81600},\qquad M^-_\nu<\frac1{12},
\quad0<z<1,\quad0\le\nu\le1/6000,
$$

where M^+ and M^- are the phase maps modified by the two real-integral logarithmic terms. The denominator is 24*100*34.

The changed vacuum contour requires its own domain estimate:

$$
\Psi_{0,\nu}(z)+(1/4+6\nu)\log z<\frac1{20},
\quad0<z\le0.891,\quad0\le\nu\le1/6000.
\tag{7}
$$

Using the exact identity with g(z)=log(16/z)-pi t(z), g(0)=0, and increasing g, the small interval (0,1/50] has an upper bound below 0.00414. Two hundred equal rational cells on [1/50,0.891] give the maximum upper enclosure

$$
[0.0435670222751589031222,\ 0.0435670222751589031223]<0.05.
$$

This independently certifies (7) over its full stated domain. The previous z<=0.888 estimate is not silently extended or reused for the new shape.

## 7. New complex-contour certificates: reported, not independently reconstructed

For q=exp(2pi i tau) and D=eta^24, the changed modular form is

$$
\mathcal W=E_4^6-46000E_4^3D+545000000D^2.
$$

The nome-product identity from round 16 retains its form with this W. For r=exp(-pi t), the reported full-angle modulus bounds are

$$
\frac{|b_m f_\Delta(\lambda(x+it))|}{b_m f_\Delta(\lambda(it))}
\le\begin{cases}
\exp[-\frac c{13}\frac r{(1+r)^2}(1-\cos\pi x)],&r\le1/128,\\
\exp[-\frac c{25}(1-\cos\pi x)],&0.134\le r\le0.136,
\end{cases}
$$

for 0<=x<=1 and 0<=m/c<=1/6000, including every real Delta and the complete vacuum. The small-nome decay constant is weaker than in the previous shape and requires a new certificate.

The small-nome certificate uses W_16(q)=sum_(i=0)^16 w_i q^i, r=u/128, K_l(t)=(1-T_l(t))/(1-t), and C=23000. The exact polynomial is

$$
\begin{aligned}
\mathcal P(u,v)={}&W_{16}(r^2)^2\sum_{j=1}^6
\frac{C^j2^{j-1}}{j!}r^{j-1}(1+r)^{2(6-j)}v^{j-1}\\
&+2\sum_{i>j}w_iw_jr^{2(i+j)-1}(1+r)^{12}K_{2(i-j)}(1-2v).
\end{aligned}
$$

Pro reports bidegree (74,31), 39 Bernstein pieces with coefficients above 3, a normalized margin above 2.807, and an entire omitted-series error below 0.003904 using a Cauchy radius 1/1000.

For the vacuum nome, the report uses degree-32 W, C=2000, and 400 rational cells [r_l,r_h] in [0.134,0.136]. With q_m=((r_l+r_h)/2)^2, a sign-separated lower bound L for W, absolute coefficient moments P_j, and full Cauchy tails T_j at radius 1/20, it gives the polynomial

$$
L^2[C+C^2v+(2/3)C^3v^2]
+2\sum_{i>j}w_iw_jq_m^{i+j}K_{2(i-j)}(1-2v)
-E_{\rm tail}-E_{\rm rad},
$$

where

$$
E_{\rm tail}=8(P_0T_2+P_2T_0+2P_1T_1+T_0T_2),\qquad
E_{\rm rad}=\frac{16}{r_l}(P_0P_3-P_1P_2)\frac{r_h-r_l}{2}.
$$

Pro reports degree 63 and every Bernstein coefficient above 2e10. This is claimed to control the full angular interval and infinite series, not merely a finite grid. Our checks do not reconstruct either complex polynomial or its Cauchy error bound.

## 8. Remaining analytic chain and normalization

Pro reuses and rechecks its Barnes-contour estimate for the five exact hypergeometric kernels on fixed compact argument sets away from q=1, with specified cut boundary values. The elementary G(u) rate inequality was independently checked in round 16; the full uniform remainder, parameter continuation, and conditional-tail argument remain outside this audit. [DLMF 5.11](https://dlmf.nist.gov/5.11) supplies general gamma-asymptotic tools rather than the new kernel theorem itself.

The claimed low-energy and vacuum signs follow from whole-contour domination, the uniform limiting profile, compact stationary sets, and the real-piece estimates above. In an endpoint layer |mu-r_i|<=h, Pro bounds absolute actions by C_epsilon Xi_i(c) exp[c(E_i+3epsilon)], with Xi_i asymptotic to sqrt(c). Below its own endpoint a donor uses its positive saddle action; above it a donor uses the complementary positive real integrals and a fixed probe.

Choose epsilon=10^-8 and a sufficiently small fixed h so the three layers are disjoint and the margins persist. In each layer the selected donor dominates the one uncertain family, while the remaining family is nonnegative. Outside the layers every family is individually positive. All parameter boxes and contours are fixed before c grows. If the analytic lemmas hold, these finite positive margins yield one spectrum-independent sufficiently large-c threshold for every real Delta>=0.11719c.

Pro normalizes by the actual positive complete vacuum action

$$
W_c=\mathcal A_c(\mathscr F_0-2\mathscr F_1+\mathscr F_2)>0.
$$

The reported component coefficient cost is at most C Xi_i(c) 10^(25m_i), while each vacuum action is at least C' Xi_i(c)c^(-1/2)exp(0.06c). Our independent arithmetic verifies

$$
0.06-\frac{25\log10}{6000}
\in[0.0504058954458581429832,\ 0.0504058954458581429833]>1/20.
$$

Thus those component estimates imply the stated normalized finite-contour variation O(sqrt(c)exp(-c/20)). We have not independently proved the component estimates. This is not a compact thermal-seed total-variation norm.

The reported fixed-c interchange majorants are (1-z)^(2kappa) times logarithms at the real endpoint and O_(c,Z,m)(T^(-2-2kappa)(1+log T)^2) on the original vertical contour. Spectrum-dependent interchange constants are compatible with spectrum-independent functional signs. Combined with all-dimension positivity, the normalized crossing contradiction is 0=1+sum_A d_A alpha_c(F_(Delta_A))>0, or the analogous positive integral. This final full analytic chain is still a reported proof, not certified by our local program.

## 9. Failed shapes, execution provenance, and assessment

A narrower trial shape with J_0=22500, B_0=3000 and nu=161/10^6 fails the proposed real-saddle modulus condition at r=67/10000, theta=3/20. Pro reports a rigorous positive off-axis log-modulus gain near 0.00006290837681205204>1/20000. Our independent nome-product evaluations at 100 and 160 decimal digits reproduce

$$
0.00006290837681205203959870078473593589694\ldots.
$$

These local evaluations use finite series and are recorded as numerical diagnostics, without an independently certified entire-tail bound. The failure concerns this saddle-domination condition, not a theorem that every exact functional with that multiplier is negative.

Pro reports an intermediate two-family coefficient 0.11722 for a broader shape before the final three-cycle improvement. Its parameters and full intermediate proof were not independently audited here. The accepted shape still requires newly certified global contour costs, and the current proof does not authorize nu>1/6000. That is a limitation of the available certificate, not a universal no-go theorem.

Pro reports five successful separate invocations of its exported checker: internal `--round16 primary`, `vacuum`, `geometry`, `structural`, and `three`, all with exit code 0. It also reports a separate successful rerun of its unchanged internal round-14–15 suite. Two earlier combined invocations timed out during the vacuum certificate and are explicitly not reported as completed. No complete historical round-1–16 rerun is claimed. Those internal numbers differ from this repository's numbering, and we did not execute those attachments.

Our own program completed successfully. It certifies the real polynomial/domain statements, selected rate intervals and stationary signs, and elementary cycle algebra described above. Ordinary root finding only proposes brackets; interval signs establish the recorded root existence. Negative pair sums are verified at the relevant stationary branches, with the global-maximum limitation explicitly retained. The saved output sets `full_0_11719_gap_theorem_independently_verified` to false.

This is a stronger structural advance than another nearby-parameter adjustment. It gives a concrete way around the previous local two-family comparison obstruction and a better proposed coefficient, with substantially larger checked cycle margins. The active bottleneck shifts toward simultaneous multiplier optimization and global complex-contour control. It remains far from proving the BTZ coefficient, and the full reported gap theorem still needs independent analytic and certificate review.
