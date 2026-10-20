# New multiplier shape and asymptotic exclusion

Date: 2026-10-20. Status: the new primary, vacuum, mixed-real, and scalar certificates have all passed. The analytic transfer below is derived here and has not received a separate independent review. The accepted published HMR positive-kernel premise is retained.

The new bound is

\[
\gamma_{\mathbb Z}\le\mu_3:=\frac{11657991}{10^8}=0.11657991.
\tag{1}
\]

The precise exclusion statement is that some finite \(C_3\) satisfies

\[
\forall c\in\mathbb R,\quad c\ge C_3,\quad Z\in\mathcal U_c
\quad\Longrightarrow\quad \Delta_1(Z)<\mu_3c.
\tag{2}
\]

This improves the previous certified \(0.11674782\) by \(0.00016791\). The new input is a different five-shape multiplier, together with new primary, vacuum, and real continuous-domain certificates. It does not come from further scalar optimization of the earlier six-shape family. The published HMR positive-real-kernel premise of the accepted [upper-bound audit](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md) is retained explicitly.

## Variational mechanism

For a positive measure \(\nu\) on shape parameters \((J,B)\), with \(B>0\), define

\[
s=z(1-z),\qquad j(z)=256(1-s)^3/s^2,
\]

\[
F_\nu(z)=\int\{\log[(j(z)-J)^2+B^2]-2\log s\}\,d\nu(J,B).
\]

Finite positive atomic measures give the multiplier families used here. The phase and stationary map are

\[
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)-2\pi(\mu-1/12)\frac{K(1-z)}{K(z)}+F_\nu(z),
\]

\[
M_\nu(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}\{1-2z-12sF_\nu'(z)\}.
\tag{3}
\]

At a fixed prospective vacuum saddle \(v>1/2\), put \(j_v=j(v)\), \(s_v=v(1-v)\), \(A_v=(2+s_v)/(1-s_v)\), and

\[
f_v(J,B)=\frac{A_vj_v(J-j_v)}{(J-j_v)^2+B^2}-1.
\]

Direct differentiation gives the exact linear constraint

\[
M_\nu(v)=0
\quad\Longleftrightarrow\quad
\int f_v\,d\nu=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{4}
\]

Moreover \(F_\nu(1-z)=F_\nu(z)\), so a vacuum root obeys the exact reflected identity

\[
M_\nu(1-v)=\frac1{12}\left[1+\frac{K(1-v)^2}{K(v)^2}\right].
\tag{5}
\]

Thus moving the vacuum saddle to the right directly lowers the limiting candidate gap. At fixed \(v\), all primary and vacuum angular damping inequalities and all mixed-real inequalities are linear in the positive measure. The search can therefore be organized as a semi-infinite linear feasibility problem over measures, with (4) fixing the stationary budget. Finite sampling gives a numerical LP; its dual prices suggest new \((J,B)\) columns. Such a sampled dual is not a continuous-domain optimality certificate.

The numerical dictionary LP used 290 shapes. Its first apparent optimum missed a narrow angular peak: a dense challenge found a cost \(2.10945490\), above the allowed value. Contracting that candidate produced a weaker valid-looking fallback. A separate nonlinear movement of the old centers and widths found the stronger five-shape family below. The selected rational weights reserve margin rather than saturating the sampled constraints. Numerical search and challenge records are preserved in [upper-shape-search.json](upper-shape-search.json), [upper-shape-lp-candidate.json](upper-shape-lp-candidate.json), and [upper-shape-nonlinear.json](upper-shape-nonlinear.json); they are not premises of the exclusion proof.

## Exact family

The rational multiplier data are:

| \(l\) | \(J_l\) | \(B_l\) | \(n_l\) |
| --- | --- | --- | --- |
| 1 | 23904 | 6935 | \(263952/10^9\) |
| 2 | 17958 | 17189 | \(225789/10^9\) |
| 3 | 23705 | 2835 | \(150458/10^9\) |
| 4 | 21795 | 12059 | \(267097/10^9\) |
| 5 | 22798 | 674 | \(33849/10^9\) |

They sum to \(N_0=188229/200000000\). The input is [upper-shape-candidate.json](upper-shape-candidate.json). Set

\[
(L_1,L_2,L_3)=(0.99998,0.99999,1),\quad
\gamma=\frac{55996517}{5000000000}=0.0111993034,\quad
z_b=\frac{10477373}{10^8},
\tag{6}
\]

\[
(w_1,w_2,w_3)=10^{-18}(1922055469211,961027740842,0).
\tag{7}
\]

Define, for every real charge,

\[
m_{il}=\lceil cL_in_l\rceil,\quad \nu_{il}=m_{il}/c,\quad
N_i=\sum_l\nu_{il},\quad r_i=1/8+3N_i,\quad \alpha_i=1/4+6N_i.
\]

Use the two accepted transported HMR channels

\[
d_{ik}=c/8+3\sum_lm_{il}+3k/2,\qquad \lambda_{ik}=8\gamma d_{ik},\qquad k=0,1,
\]

and set

\[
\Omega_i=\omega_{i0}+\omega_{i1},\qquad
\mathcal A_c=\sum_{i=1}^3e^{cw_i}\Omega_i.
\tag{8}
\]

For \(c\ge10^{24}\), the rounded strengths lie in the compact boxes

\[
\mathcal B_i=\prod_{l=1}^5[L_in_l,L_in_l+10^{-24}].
\tag{9}
\]

Dividing by fixed \(L_i\) embeds each box strictly into the independent box \(u_l\in[0.999n_l,1.001n_l]\). The value \(10^{24}\) controls rounding only, not the final asymptotic threshold.

## Continuous certificate

For each new shape, define

\[
W_l(q)=E_4(q)^6-2J_lE_4(q)^3D(q)+(J_l^2+B_l^2)D(q)^2,
\qquad D(q)=q\prod_{m\ge1}(1-q^m)^{24},
\]

\[
S_u(r,x)=\sum_lu_l\frac{(1+r)^2}{r(1-x)}
\log\frac{|W_l(r^2e^{2i\theta})|}{W_l(r^2)},\qquad x=\cos\theta.
\tag{10}
\]

The certificate targets are

\[
S_u(r,x)<\frac{51}{25}\quad(0<r\le1/128),
\qquad
S_u(r,x)<1\quad(0.1373\le r\le0.1377),
\tag{11}
\]

for every \(-1\le x\le1\) and every independent strength in the displayed box. The endpoint \(x=1\) uses the continuous divided-difference limit; complex zeros use the extended logarithm \(-\infty\).

The driver [upper-shape-cover.py](upper-shape-cover.py) imports the accepted exact Fourier/tail enclosure read-only and substitutes the new shape parameters. Each bound includes the analytic infinite tail. The primary cover uses degree 24 and Cauchy radius \(1/1000\); the vacuum cover uses degree 48 and radius \(1/20\). Both use 160-bit Arb arithmetic. The positive real denominator can be enclosed in the better-conditioned exact form

\[
W_l(q)=(E_4(q)^3-J_lD(q))^2+B_l^2D(q)^2.
\tag{12}
\]

For this form, the truncated \(E_4,D\) polynomials each receive their own Cauchy tail: at radius \(R\), their majorants are \(E_R=1+480R(1+4R+R^2)/(1-R)^4\) and \(D_R=4R\). The tail bounds are \(E_R\zeta^{N+1}/(1-\zeta)\) and \(D_R\zeta^{N+1}/(1-\zeta)\), with \(\zeta=r_{\max}^2/R<1\). Thus (12) sharpens interval conditioning without discarding any tail or changing the mathematical shape.

The new primary prefix \(0<r\le1/10000\) is analytically bounded by \(0.015918390\), including all angles and independent strengths. On the remaining domain, recursive rational rectangles are accepted only when their whole Arb enclosure is below the target. Reflection

\[
S_u(r,-x)=\frac{1-x}{1+x}S_u(r,x),\quad0\le x<1,
\qquad S_u(r,-1)=0
\]

extends the positive bound from \(x\in[0,1]\) to every angle. The vacuum cover completed with 114,551 accepted rectangles and zero pending rectangles; its largest upper endpoint is below \(0.999998572\). The primary cover completed with 2,703,677 accepted rectangles, 5,407,353 visited nodes, and zero pending rectangles; its largest upper endpoint is below \(2.039999991\). The records are [upper-shape-primary.json](upper-shape-primary.json) and [upper-shape-vacuum.json](upper-shape-vacuum.json), accompanied by their compressed exact-rational rectangle streams. The first primary batch reached its computational limit after 5,000,000 nodes; its certified leaves were retained and only its pending rectangles were continued using (12). Producer hashes identify both batches. Only their completed union is used in the theorem.

The mixed-real polynomial is

\[
H_l(s)=[(1-s)^3-J_ls^2/256]^2+B_l^2s^4/65536,
\]

\[
P_u(z)=1-72\sum_lu_l-12(1-z)(1-2z)\sum_lu_l\frac{H_l'(z(1-z))}{H_l(z(1-z))}.
\tag{13}
\]

The new [direct rational Arb certificate](upper-shape-real.py) proves

\[
P_u(z)>1/20,\qquad0\le z\le1,
\tag{14}
\]

on the entire independent strength box. It completed after 203 nodes with 102 accepted closed intervals, zero pending intervals, and minimum recorded lower endpoint greater than \(0.050137204\). Every interval encloses the rational expression and verifies its denominators positive. The recursive bisection covers the whole closed interval by construction; it is not a grid evaluation. The result is [upper-shape-real.json](upper-shape-real.json).

Equations (11) give the scaled leading-phase damping constants

\[
\delta_P=2+48(0.999N_0)-51/25
=\frac{64122313}{12500000000}>\frac1{250},
\]

\[
\delta_V=2+48(0.999N_0)-1
=\frac{13064122313}{12500000000}>\frac{26}{25}.
\tag{15}
\]

The maximum scale is one; smaller scales only improve these lower bounds. Thus the full primary contour has decrement at least \(\delta_Pr(1-\cos\pi x)/(1+r)^2\). The complete-vacuum factor \((1-q)^2\) retains the vacuum damping by removing two inverse even-product factors. On the new vacuum radial interval \(r/(1+r)^2>1/10\), so a constant \(13/125\) suffices in front of \(1-\cos\pi x\).

By \(P_{Lu}=1+L(P_u-1)\) and \(L\le1\), (14) holds for every box (9). The exact real-phase formulas from the accepted proof therefore yield

\[
M_\nu^+(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}[1+72N+zP_\nu(z)]\ge r_\nu+z/480,
\]

\[
M_\nu^-(z)=\frac1{12}-\frac{K(z)^2}{6\pi^2}[1+72N+(1-z)P_\nu(1-z)]<1/12.
\tag{16}
\]

The new numerical constant \(1/480\) replaces the previous \(1/160\).

## Scalar certificate

The script [upper-shape-scalar.py](upper-shape-scalar.py) substitutes the five new shapes into the accepted exact phase formulas, without writing to their source directory. Its [executed result](upper-shape-scalar.json) is `PASS`. All bounds use the complete boxes (9), 130 decimal digits of directed interval arithmetic, and rigorous 24-step AGM enclosures.

| Interface | Certified bound |
| --- | --- |
| \(\max_iM_{\nu_i}(z_b)\) | \(<0.116579896801<\mu_3\) |
| \(\gamma-G_0(z_b)\), \(G_0(z)=s/[4(s+2)]\) | \(>4.76441\times10^{-9}\) |
| \(\min_i[G_0(v_i)-\gamma]\) | \(>4.89003\times10^{-9}\) |
| Vacuum root range | \(0.8952259877<v_i<0.8952261630\) |
| Primary nome at \(z_b\) | \(<0.006916983<1/128\) |
| Vacuum nome | \(0.1374727524<r_v<0.1374728495\) |
| Vacuum saddle phase | \(>0.0873686664>0.086\) |
| Negative real vacuum phase on \((0,0.896]\) | \(<0.067635908<0.07\) |
| Each weighted donor margin | \(>2.60940\times10^{-8}\) |
| Sum of unweighted cycle gains | \(>7.82820\times10^{-8}\) |

The negative real-vacuum estimate includes the open endpoint analytically, followed by 300 monotone interval cells. The bound \(H_l<128\) is checked for the new shapes using

\[
H_l\le(1+J_{\max}/4096)^2+(B_{\max}/4096)^2<128.
\]

Thus the old auxiliary estimate is re-established at the new inputs rather than silently reused outside its former parameter list. Every vacuum and upward donor root has a rational bracket with opposite directed signs. The reverse donor uses the fixed rational probe

\[
z_H=\frac{220885067}{250000000000000}.
\tag{17}
\]

Its optimality is not required.

## All-dimension transfer

The [Barnes kernel lemma](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md) and [fixed-charge swapping theorem](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) apply to the new finite polynomial multipliers. Their proofs use positive quadratic factors, integer multiplier powers, compact contours, and fixed mixing coefficients; they do not require the old centers, widths, or count of shapes. The new vacuum nomes still correspond to heights strictly between \(1/2\) and one, so their contours avoid the same hypergeometric singularity. The primary contours retain heights greater than one.

The retained HMR kernel premise supplies strict positive real kernels because

\[
0<\gamma<1/85<\gamma_{\rm HMR},
\]

by convex interpolation with the positive beta kernel. No claim is made to reprove this published premise.

Fix small \(h>0\). On \(\mu\in[\mu_3,r_i-h]\), full primary damping and Cauchy–Riemann imply \(M_\nu'<0\) on \((0,z_b]\). The cusp value \(M_\nu(0+)=r_i\), together with the new boundary check, gives a unique saddle. For this closed low-primary range and the compact strength boxes, all saddles lie in a fixed compact subinterval away from zero. The leading Barnes amplitude has sign \((2z-1)[s-4\gamma(s+2)]\); the primary sign margin makes it strictly positive. The first real contribution is nonnegative by kernel positivity. The second real phase increases by \(M^-<1/12<\mu_3\), and its extra endpoint term \(\alpha_i\log z<0\) gives a strict rate gap. The accepted open-endpoint kernel estimate controls its full integral. The arc tail is smaller by full-contour damping and the kernel remainder by the uniform Barnes estimate. Hence \(\Omega_i>0\) throughout the whole low-primary interval.

For the complete vacuum, the new bracket and sign margin give a positive saddle amplitude. The exact factor \((1-q)^2\) is positive at the saddle and retains full contour damping. The negative real piece has rate below \(0.07\), while the saddle rate exceeds \(0.086\). The other real piece is bounded in absolute value: (16) makes its phase decrease from the vacuum endpoint, where \(\alpha_i\log(1-v_i)<0\) gives a strict rate gap. Therefore every \(\Omega_i(F_0-2F_1+F_2)\) is positive for sufficiently large real \(c\).

For \(\mu>r_i+(k+1)/(2c)\), the exact formula is

\[
\omega_{ik}(F_{\mu c})=[1+(-1)^k\cos(2\pi(\mu c-c/8))]I_{ik}(\mu c),\qquad I_{ik}>0.
\]

Both channels give \(\Omega_i\ge2\min(I_{i0},I_{i1})>0\) above their convergence thresholds, on the entire unbounded dimension half-line.

To bridge the endpoint layers, use \(E_i=-(1+8N_i)\log2\) and the uniform cusp expansion. For a fixed exponential tolerance \(\epsilon>0\), choose a small fixed \(z_\epsilon\), then choose disjoint layers \(|\mu-r_i|\le h\) with

\[
h<z_\epsilon/960.
\tag{18}
\]

This is the required new layer constant: (16) makes the first real phase decrease from the fixed contour, and \(M^-<1/12\) makes the second increase. The full contour and open-endpoint estimates give

\[
|\Omega_i(F_{\mu c})|\le C_\epsilon\operatorname{poly}(c)e^{c(E_i+3\epsilon)}.
\tag{19}
\]

Use donors \(1\to2\), \(2\to3\), \(3\to1\). The first two use their positive low-primary saddles; the reverse donor uses (17), a fixed small real interval around it, and the exact complementary high-channel formula. The full-box checks prove, for each donor, that its weighted rate exceeds \(E_i+w_i\) by more than \(2.6\times10^{-8}\). Choose \(\epsilon\) smaller than this margin by a fixed factor and shrink \(h\) to preserve it throughout each layer. All choices precede the large-charge limit. In layer \(i\), its selected donor dominates (19), while the third family is nonnegative. Outside the three layers, every family is nonnegative and strict positivity is available. The layers are disjoint because their central thresholds

\[
0.1278233785313,\quad0.12782340676565,\quad0.127823435
\]

are separated, and each box adds at most \(15\times10^{-24}\).

These fixed margins absorb the polynomial factors and produce one sufficiently large charge threshold valid for **every real** \(\Delta\ge\mu_3c\). The complete-vacuum action is positive as well. If the gap were at least \(\mu_3c\), absolute fixed-charge swapping would give

\[
0=\mathcal A_c(F_{\rm vac})+\sum_\alpha d_\alpha\mathcal A_c(F_{\Delta_\alpha})>0,
\]

a contradiction. This proves (2), hence (1).

## Endpoint mechanism

A useful consequence for future shape optimization is that small three-scale endpoint cycles are not a separate generic obstruction. For any fixed finite shape measure with total mass \(N>0\), its cusp expansion sharpens to

\[
\Psi_{\mu,\nu}(z)=E(N)+2(\mu-r)\log(z/16)+\mu z+O(z^2),\qquad r=1/8+3N,
\tag{20}
\]

uniformly on a fixed compact family of shape parameters. The linear term of each shape deformation vanishes: \(\log[(j-J)^2+B^2]-2\log s=2\log256-6\log z+O(z^2)\). The elliptic nome expansion supplies the displayed \(\mu z\) term.

For two adjacent scales separated by \(\eta\), their threshold difference is \(\delta=3N_0\eta\). The upward donor optimum has \(z=2\delta/\mu+O(\delta^2)\), giving a gain with leading nonlinear term \(-2\delta\log\delta\). The reverse donor over two scale steps has the positive-real optimum \(z=4\delta/(2r_1-r_3)+O(\delta^2)\) and term \(4\delta\log(2\delta)\). The endpoint constants and the other first-order terms cancel around the cycle. Its total is therefore

\[
12N_0\eta\log2+O(\eta^2)>0
\tag{21}
\]

for sufficiently small fixed \(\eta>0\). The stationary expansions follow by applying the implicit function theorem after rescaling \(z=\delta y\); the denominators remain positive as \(\eta\to0\). Rational exponential weights then distribute the strict total gain among all three edges. The explicit full-box cycle check above is retained in the present theorem; (21) explains why the variational search can focus on the angular and real constraints.

## Reproduction

The following are the executed certificate commands, from the repository root. The first command intentionally stops with exit code 2 at its node budget; the second resumes its saved pending rectangles and completes the cover. The original producer is preserved so its source hash remains reproducible. No old accepted certificate is rerun.

```sh
task_unit=research/integral-modular-extremal-gap/work
uv run --with python-flint python "$task_unit/upper-shape-cover-v1.py" --shape "$task_unit/upper-shape-candidate.json" --mode primary --r-lower 1/10000 --r-upper 1/128 --bound 51/25 --limit 5000000 --output "$task_unit/upper-shape-primary.json"
uv run --with python-flint python "$task_unit/upper-shape-cover.py" --shape "$task_unit/upper-shape-candidate.json" --mode primary --r-lower 1/10000 --r-upper 1/128 --bound 51/25 --limit 5000000 --radial-balance 1/8 --resume --output "$task_unit/upper-shape-primary.json"
uv run --with python-flint python "$task_unit/upper-shape-cover-v1.py" --shape "$task_unit/upper-shape-candidate.json" --mode vacuum --r-lower 1373/10000 --r-upper 1377/10000 --bound 1 --limit 1000000 --output "$task_unit/upper-shape-vacuum.json"
uv run --with python-flint python "$task_unit/upper-shape-real.py" --shape "$task_unit/upper-shape-candidate.json" --bound 1/20 --output "$task_unit/upper-shape-real.json"
uv run --with mpmath --with sympy python "$task_unit/upper-shape-scalar.py"
```

All producer summaries record exact shape inputs, interval precision, bounds, and source hashes. The angular outputs also record the uncompressed stream hashes; the continued primary output retains the original producer hash in its history. No separate optional review or duplicate certificate replay was performed.

## Limitation

No numerical value of \(C_3\) is supplied. The result uses fixed positive margins and gives its existence. The exclusion does not use integrality and supplies no matching construction. In the former fixed-gap parameterization it gives

\[
\kappa\le12\mu_3-1=0.39895892.
\]

The sharp value of \(\gamma_{\mathbb Z}\), optimality within the positive-shape measure family, and existence at any displayed endpoint remain undetermined.
