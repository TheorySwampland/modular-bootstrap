# Conjecture C — Pro research round 20

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message b43bf03a-1bc7-4bf4-90a9-8f0b213d64af, following user message e6637398-b7b5-4a21-bc4d-e4da6998e14c and the [round 20 prompt](round-20-prompt.md). Title: “A uniform 0.11688c bound; Conjecture C remains unresolved.”  
**Status:** Pro reports a uniform **0.11688** gap coefficient from jointly certified mixed-shape contours, and proves a necessary shape-center growth condition for the reflected-vacuum-saddle mechanism. **The complete gap theorem has not been independently audited here. Conjecture C remains unresolved.**

The entire public reply was read with its formulas preserved. Its final research-file labels exposed no attachment hyperlinks in the retrieved reply; only HMR and DLMF citations were links. No Pro attachment was retrieved or executed. The separately written [selective reconstruction](round-20-checks.py) actually completed with exit code 0 and saved [its output](round-20-checks.json). An earlier inspection of this same share still showed round 19; that was not recorded as a new research round.

**Subsequent update:** [Round 21](round-21.md) reports 0.116837 by exploiting certified room for common strength scaling, and proves a further necessary relative-root condition for positive-center mixtures on the horizontal vacuum contour near BTZ. The new gap theorem still awaits full independent audit.

## 1. New bound and evidence levels

The reported theorem is

$$
\exists C_*<\infty\quad\forall\text{ real }c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{1461}{12500}c=0.11688c.
\tag{1}
$$

The convention is still c_L=c_R=c, and Delta_1 includes all spins. The construction is claimed for positive thermal measures, with the unique complete Virasoro vacuum. It does not require discrete support, integer spin, integer nonvacuum multiplicities, or extra full angular modular crossing.

| Coefficient | Status |
|---|---|
| 0.117600781342389937... | Specific published Virasoro HMR benchmark, [section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) |
| 0.11714 | Round 19's reported uniform theorem; full independent audit pending |
| 0.11687923573801519... | Previous mixed-shape stationary diagnostic, not itself a gap bound |
| 0.11688 | New reported uniform theorem, using rationalized mixed-shape parameters and joint contour certificates; full independent audit pending |
| 0.11560881025515786... | Necessary lower limit on the reflected stationary coefficient with shape centers at most 25000; **not an achieved upper bound or a spectral lower bound** |
| 1/12 | Conjecture C target, unresolved |

The improvement from round 19 is 0.00026 in the coefficient. No numerical sufficient C_* is evaluated. The condition c>=10^24 only controls parameter rounding and is not an established starting charge for the full theorem. No priority or literature-wide optimality claim is made.

## 2. Rational mixed-shape construction

Let s=z(1-z), t(z)=K(1-z)/K(z), and j(z)=256(1-s)^3/s^2, with elliptic parameter z. The exact shape strengths are

| l | J_l | B_l | n_l |
|---|---|---|---|
| 1 | 21000 | 6000 | 11692/10^9 |
| 2 | 21000 | 16000 | 231413/10^9 |
| 3 | 23000 | 2500 | 121173/10^9 |
| 4 | 23000 | 6000 | 46115/10^9 |
| 5 | 23000 | 10000 | 197463/10^9 |
| 6 | 25000 | 2500 | 57864/10^9 |

Their sum is N_0=0.00066572. These n_l are deformation strengths, not spectral multiplicities; J_l denotes a shape center, not physical spin.

Use L_1=1, L_2=10001/10000, L_3=5001/5000, m_(il)=ceil(c L_i n_l), M_i=sum_l m_(il), and nu_(il)=m_(il)/c. The multiplier for family i is

$$
b_i(z)=s^{-2M_i}\prod_{l=1}^6[(j(z)-J_l)^2+B_l^2]^{m_{il}}.
\tag{2}
$$

There are three families, each with complementary channels kappa=0,1. Multiply both exact HMR kernels by b_i(256s)^(-kappa), using d_(ik)=c/8+3M_i+3kappa/2 and the common gamma=113989/10^7. Physical c is unchanged. Covariance follows from j(z/(z-1))=j(z) and s(z/(z-1))=-s/(1-z)^3.

The complete vacuum is F_0-2F_1+F_2. In the convergent real-integral region, each action is [1+(-1)^kappa cos(2pi(Delta-c/8))] I_(ik), with I_(ik)>0. Thus Omega_i=omega_(i0)+omega_(i1) has no common high-energy zeros. This phase depends on dimension, not spin. Below convergence the exact finite-contour representation is used.

## 3. Main advance: joint primary and vacuum contour certificates

Write D=eta^24 and W_l=E_4^6-2J_l E_4^3D+(J_l^2+B_l^2)D^2. For r=exp(-pi Im tau) and u=cos theta, define

$$
G_l(r,u)=\frac{(1+r)^2}{r(1-u)}
\log\frac{|W_l(r^2e^{2i\theta})|}{W_l(r^2)}.
\tag{3}
$$

Pro reports, uniformly in the independent strength box 0.999n_l<=nu_l<=1.001n_l,

$$
\sum_l\nu_lG_l(r,u)\le\begin{cases}
1.9,&0<r\le1/128,\quad -1\le u\le1,\\
1,&0.1355\le r\le0.137,\quad -1\le u\le1.
\end{cases}
\tag{4}
$$

All rounding boxes [L_i n_l,L_i n_l+10^-24] lie strictly inside this domain; this containment is independently checked.

The exact product has odd-theta exponent 2c+48M_i and inverse even-product exponent 48M_i+2. Combining (4) with the first odd factor gives primary damping exp[-c r(1+r)^(-2)(1-cos theta)/10] and vacuum damping exp[-c(1-cos theta)/10]. All other odd and inverse even factors help. The complete vacuum (1-q)^2 removes two inverse factors at n=1 without spoiling these estimates.

The primary cover has **48,640 rectangles**, maximum upper bound 1.8999994269633815. Four vacuum slabs have **77,629 rectangles** altogether, maximum below 0.999996. These are reported outward-rounded continuous-domain covers with analytic infinite tails, not sampled signs. They have **not been independently reconstructed here**.

For a polynomial W_N(q)=sum_i w_i q^i, Pro uses the exact divided difference

$$
\frac{|W_N(r^2e^{2i\theta})|^2-W_N(r^2)^2}{1-u}
=-4(1+u)\sum_{d=1}^N r^{2d}
\left(\sum_{j=0}^{N-d}w_jw_{j+d}r^{4j}\right)U_{d-1}(u)^2.
\tag{5}
$$

We independently verified the Chebyshev identity underlying (5), exactly for all separations 1 through 48. The cutoffs and Cauchy radii are (N,R)=(24,1/1000) for primaries and (48,1/20) for the vacuum.

The whole analytic tail is controlled using

$$
E_R=1+480R(1+4R+R^2)/(1-R)^4,\quad D_R=4R,
\quad M_R=E_R^6+2J E_R^3D_R+(J^2+B^2)D_R^2.
$$

With zeta=r^2/R, use T_0=M_R zeta^(N+1)/(1-zeta), T_1=M_R(N+1)zeta^(N+1)/(1-zeta)^2, T_2=M_R(N+1)^2 zeta^(N+1)(1+zeta)/(1-zeta)^3, and P_k=sum_(i<=N)|w_i|r^(2i)i^k. The omitted divided difference is bounded by

$$8(P_0T_2+P_2T_0+2P_1T_1+T_0T_2).$$

The new D_R bound is independently justified by |D(q)|<=R exp(24R/(1-R))<4R at both radii. Logarithms in the reported cover use range reduction and a convergent atanh series with a remainder. The six contributions are combined on each common rectangle, so one shape's favorable contribution can offset another's cost. The prefix r<=1/10000 is handled analytically, with a reported joint upper bound below 0.011600.

Pro also reports that paying separately for each shape's worst value gives sum_l n_l sup G_l>6.02587436135, while the first odd factor supplies only 2+48N_0=2.03195456. This excludes that particular separate-worst-cost strategy, not the multiplier or estimates using additional factors. We did not independently reconstruct these six witness points.

## 4. Real pieces, stationary signs, and the positive cycle

For H_l(s)=[(1-s)^3-J_l s^2/256]^2+B_l^2 s^4/65536, Pro proves H_l>0 and H_l<128. We independently certify these bounds with exact rational Bernstein subdivision. The report additionally gives, on all 0<=z<=1 and the full strength box,

$$
1-72\sum_l\nu_l-12(1-z)(1-2z)\sum_l\nu_l H_l'(s)/H_l(s)>0.3141>1/4.
\tag{6}
$$

This full mixed derivative inequality is outside our reconstruction. It gives the primary real-piece controls M^+>=r_nu+z/96 and M^-<1/12, with r_nu=1/8+3sum nu_l.

For F_nu=sum_l nu_l[log((j-J_l)^2+B_l^2)-2log s], let

$$
\Psi_{\mu,\nu}=-\tfrac1{12}\log(256s)-2\pi(\mu-1/12)t+F_\nu,
\qquad \alpha=1/4+6\sum_l\nu_l.
$$

The second real vacuum contribution satisfies Psi_(0,nu)+alpha log z<0.06 for 0<z<=0.894. We independently reconstruct the 300-cell estimate and enclose its maximum upper value in **[0.0587780285621436691765,0.0587780285621436691766]**. No corresponding estimate near z=1 is claimed.

At the common primary endpoint z_b=0.1069921, the report gives

| Family | Vacuum stationary point | Upper bound for M_i(z_b) | Lower vacuum phase |
|---|---|---|---|
| 1 | 0.89300000437073325... | 0.116879995159859610 | 0.08100184530591116 |
| 2 | 0.89300048087960652... | 0.116879885501179691 | 0.08100336712670424 |
| 3 | 0.89300095733876245... | 0.116879775842499772 | 0.08100488894646322 |

Our independent interval reconstruction confirms root brackets over the entire rounding boxes, M_i(z_b)<0.11688, vacuum phases above 0.08, the primary and vacuum nome domains, and both gamma sign margins above 1/4000000.

The inherited uniform 3F2=1+O_K(1/d) lemma is reused only on fixed compact argument sets away from q=1, with specified cut boundary values. Pro rechecks its Barnes continuation and far-tail argument; our full audit of that lemma remains unfinished. The contours and endpoint-layer widths are fixed before taking large c. No estimate is claimed for arguments approaching 1 or infinity with c.

For the endpoint layers, use E(N)=-(1+8N)log2 and the same three-family mechanism as in rounds 18–19. The positive cycle is 1->2->3->1, where the destination family supplies positivity at the source's uncertain layer. The reported gains are approximately

$$A_{12}=6.19839492479\times10^{-6},\quad
A_{23}=6.19839555283\times10^{-6},\quad
A_{31}=-1.18430651983117\times10^{-5}.$$

With weights w_1=300691/25000000000, w_2=300691/50000000000, w_3=0, our independent reconstruction encloses their sum in

$$[5.537252790912760,5.537252795355270]\times10^{-7},$$

and every weighted cycle margin exceeds **1.84e-7**. We use a fixed rational high-energy probe for the 3->1 edge, which does not require identifying a global real maximum. These finite comparisons do not by themselves establish the uniform signs of the exact full actions.

The reported combined action A_c=sum_i exp(cw_i)Omega_i is positive for every real Delta>=0.11688c, including all endpoint layers, and on the complete vacuum for all sufficiently large real c.

## 5. Normalization and swapping

Normalization uses the actual W_c=A_c(F_vac)>0. The report bounds each finite-contour coefficient variation by C Xi_i(c)10^(25M_i), and each vacuum action below by C'Xi_i(c)c^(-1/2)exp(0.08c). The new arithmetic is

$$25\log10\,(1.001N_0)-0.08
=-0.0416397543735973977785\ldots<-1/25.$$

We independently check this. Hence the reported normalized variation bound is C''sqrt(c)exp(-c/25); the earlier exp(-c/20) estimate is not reused.

At fixed c and spectrum, thermal convergence, positivity and S crossing provide spectral majorants on the original contours. The vertical tail is O_(c,Z,m)(T^(-2-2kappa)(1+log T)^2). Swapping constants may depend on that fixed spectrum, while the starting charge for the sign result is claimed spectrum-independent. These full analytic swapping arguments remain outside our selective reconstruction.

## 6. New structural result: bounded shape centers cannot reach BTZ by this reflected saddle

Consider any finite mixture with nu_l>=0 and B_l>0. For z>1/2, one shape obeys

$$
f'_{J,B}(z)=2\left(-\frac{s'}s\right)
\left[1+\frac{(2+s)j(j-J)}{(1-s)((j-J)^2+B^2)}\right].
\tag{7}
$$

We verified this identity exactly. If the deformed real vacuum stationary point v lies to the right of the undeformed HMR point v_0, its stationary equation requires F'(v)<0. Indeed, the undeformed map M_0=1/12+K(z)^2(1-2z)/(6pi^2) is strictly decreasing on z>1/2, so M_0(v)<0, and the vacuum equation gives F'(v)=pi^2 M_0(v)/(2s(v)K(v)^2)<0.

Nonnegative mixture weights then require an active component with negative derivative. Since the prefactor in (7) is positive, some x=J_l-j(v)>0 must satisfy

$$
x^2+B_l^2<\frac{2+s(v)}{1-s(v)}j(v)x.
\tag{8}
$$

In particular **J_max>j(v)**. This is a necessary condition, not a sufficient construction.

For any symmetric differentiable deformation, the exact reflection identity is

$$
M_F(1-v)=\frac{1+t(v)^2}{12}\quad\text{if }M_F(v)=0.
\tag{9}
$$

For the modular j invariant, j(v)=j(i/t(v))>exp(2pi/t(v)): on the positive imaginary axis E_4>1 and eta^24<exp(-2pi/t). Therefore, for a stationary point beyond v_0 and reflected coefficient at most 1/12+epsilon,

$$
\boxed{J_{\max}>\exp\!\left(\frac{\pi}{\sqrt{3\epsilon}}\right).}
\tag{10}
$$

This proof does not assume a conjectured thermal optimum. For sufficiently small epsilon, the reflected-coefficient condition itself places v beyond v_0. Our independent review confirms the algebra, signs, reflection argument and exponential consequence.

For the current library J_max=25000, we enclose the unique right-hand solution of j(v_*)=25000 near

$$v_*=0.902347095533287951444540836249983\ldots,$$

and its reflected coefficient in

$$[0.1156088102551578631595,\ 0.1156088102551578631596].$$

Thus v<v_* and the reflected coefficient is strictly above that limiting value. Allowing different nonnegative weights or widths while keeping all centers at most 25000 does not remove this necessary restriction.

At epsilon=10^-4, the independently enclosed necessary logarithm is

$$\log_{10}J_{\max}>78.7723055166547194601703\ldots.$$

J_max is a multiplier-shape parameter, not a physical spin or a degeneracy. This is a limitation on this quadratic-mixture reflected-saddle mechanism, **not** a lower bound on an actual spectral gap, a theorem about the thermal optimum, or a no-go for every multi-family functional, contour or kernel. C permits parameters depending on fixed epsilon, so their rapid growth is not itself a contradiction with C's quantifiers.

## 7. Assessment and verification scope

The principal advance is completion, in Pro's reported proof, of the joint primary and complete-vacuum contour certificates for the previous numerical proposal. This is more substantial than reporting a slightly smaller formal saddle value. The bounded-center condition also identifies a real restriction on weight optimization within the present ansatz and supplies a concrete parameter cost for approaching BTZ.

There is still no new gap consequence from discreteness, integer multiplicities or extra angular modular constraints. The positive thermal upper-bound program remains productive; its relationship to a proof of C remains unresolved. The new bounded-library obstruction is unconditional within its stated family, unlike the earlier conditional obstruction based on Conjecture B, and must not be broadened beyond that scope.

Pro reports eight successful runner scopes with internal labels `--round18 identities`, `primary`, `vacuum0`, `vacuum1`, `vacuum2`, `vacuum3`, `geometry`, and `structural`. Initial full-domain vacuum attempts timed out; their partial outputs are preserved and not counted as completed. No complete historical rerun is claimed. Internal Pro numbering differs from repository round numbers.

Our executed checks establish exact identities, rational H_l bounds, the real vacuum estimate, rounding-box geometry, selected cycle rates, necessary center constants and normalization arithmetic. The output explicitly sets `full_0_11688_gap_theorem_independently_verified` to false. The joint 126,269 complex rectangles, inequality (6), full uniform kernel lemma, and final all-dimension/spectral-interchange chain were not independently verified here. Incomplete independent verification is not a discovered counterexample or a retraction of Pro's theorem.
