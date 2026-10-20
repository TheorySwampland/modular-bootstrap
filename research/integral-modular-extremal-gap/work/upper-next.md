# Stronger angular certificate and universal upper bound

Date: 2026-10-20. Status: a new complete interval cover and full-box scalar certificate have passed; the cover geometry and mathematical scope received an independent child review. The final analytic transfer below is derived here, retaining the published HMR positive-kernel premise of the accepted [upper-bound audit](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md).

The later [five-shape theorem](upper-shape.md) improves this bound to $0.11657991$. The certificate below remains valid for its original family.

The new universal bound is

\[
\boxed{\gamma_{\mathbb Z}\le\mu_2:=\frac{11674782}{10^8}=0.11674782.}
\tag{1}
\]

More precisely,

\[
\exists C_2<\infty\ \forall c\in\mathbb R,\ c\ge C_2\ \forall Z\in\mathcal U_c:
\qquad \Delta_1(Z)<\mu_2c.
\tag{2}
\]

This improves [the preceding bound](upper-improvement.md) by \(0.00008799\), and the earlier accepted \(0.116837\) by \(0.00008918\). The main new input is a continuous primary angular bound of \(1.65\), replacing \(1.9\), over the same full radial and angular domain and the same independent strength box. This permits a substantially larger multiplier scale. The proof still applies without integrality, so it does not identify the sharp integer constant or provide an extremal construction.

## Parameter

Keep the six accepted shape triples:

| \(l\) | \(J_l\) | \(B_l\) | \(n_l\) |
| --- | --- | --- | --- |
| 1 | 21000 | 6000 | \(11692/10^9\) |
| 2 | 21000 | 16000 | \(231413/10^9\) |
| 3 | 23000 | 2500 | \(121173/10^9\) |
| 4 | 23000 | 6000 | \(46115/10^9\) |
| 5 | 23000 | 10000 | \(197463/10^9\) |
| 6 | 25000 | 2500 | \(57864/10^9\) |

Their total is \(N_0=16643/25000000\). Set

\[
(L_1,L_2,L_3)=(1.23598,1.23599,1.236),
\quad \gamma=\frac{11311494}{10^9},
\quad z_b=\frac{10602078}{10^8},
\tag{3}
\]

\[
(w_1,w_2,w_3)=10^{-18}(1387004915225,693502460741,0).
\tag{4}
\]

Every terminating decimal in this record denotes its exact rational value. For real \(c\), define

\[
m_{il}=\lceil cL_in_l\rceil,\quad \nu_{il}=m_{il}/c,\quad N_i=\sum_l\nu_{il},\quad r_i=1/8+3N_i,\quad \alpha_i=1/4+6N_i.
\]

Take the same transported HMR channels as in the accepted audit, with

\[
d_{ik}=c/8+3\sum_lm_{il}+3k/2,\quad \lambda_{ik}=8\gamma d_{ik},\quad k\in\{0,1\},\qquad
\Omega_i=\omega_{i0}+\omega_{i1}.
\]

The excluding functional is

\[
\mathcal A_c=\sum_{i=1}^3e^{cw_i}\Omega_i.
\tag{5}
\]

For \(c\ge10^{24}\), every rounded strength vector lies in the compact box

\[
\mathcal B_i=\prod_l[L_in_l,L_in_l+10^{-24}].
\tag{6}
\]

The scalar certificate checks these entire boxes. Dividing by fixed \(L_i\) puts each box strictly inside \(u_l\in[0.999n_l,1.001n_l]\). The charge \(10^{24}\) controls rounding alone; it is not asserted to be sufficient for all asymptotic estimates.

## New global angular certificate

Define

\[
W_l(q)=E_4(q)^6-2J_lE_4(q)^3D(q)+(J_l^2+B_l^2)D(q)^2,
\qquad D(q)=q\prod_{n\ge1}(1-q^n)^{24},
\]

and, for \(v=\cos\theta\),

\[
S_u(r,v)=\sum_lu_l\frac{(1+r)^2}{r(1-v)}
\log\frac{|W_l(r^2e^{2i\theta})|}{W_l(r^2)}.
\]

The newly certified inequality is

\[
\boxed{S_u(r,v)<\frac{33}{20}}
\quad
\left(0<r\le\frac1{128},\ -1\le v\le1,\ 0.999n_l\le u_l\le1.001n_l\right).
\tag{7}
\]

The expression at \(v=1\) means its continuous limit, and complex zeros use the extended logarithm \(-\infty\). The denominators are positive, since \(B_l>0\).

The new driver [upper-primary-cover.py](upper-primary-cover.py) imports the exact Fourier and analytic tail enclosure from the accepted [primary certificate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/PROOF.md), read-only with bytecode writes disabled. It uses that enclosure on a new complete adaptive cover against the smaller rational target. This is not a re-execution of the preceding scalar certificate or a promotion of sampled maxima to a bound.

The underlying finite polynomial has exact integer Fourier coefficients through degree 24. With \(P_l(q)=\sum_{j=0}^{24}w_{lj}q^j\), its angular divided difference is the exact identity

\[
\frac{|P_l(r^2e^{2i\theta})|^2-P_l(r^2)^2}{1-v}
=-4(1+v)\sum_{d=1}^{24}r^{2d}
\left(\sum_{j=0}^{24-d}w_{lj}w_{l,j+d}r^{4j}\right)U_{d-1}(v)^2.
\]

The inherited Cauchy majorant on \(|q|=1/1000\) bounds all omitted Fourier coefficients and their first two index moments. It supplies an enclosure of the full divided difference including the infinite tail. The monotonicity of \(\log(1+by)/y\) in \(b\) and \(y=1-v\) then gives a rigorous logarithmic upper bound on each common rectangle, including \(v=1\) and complex zeros. Positive interval strengths preserve all independent variations and the cancellations between different shapes. These enclosure lemmas and their parameters are unchanged; only the target and subdivision are new.

At 128-bit Arb precision, the run visited 1,638,845 nodes and accepted **819,423 rectangles**, with **zero pending rectangles**. The maximal recorded upper endpoint is

\[
1.6499999944087584629911692641900965454\pm1.67\times10^{-40}<1.65.
\]

The inherited analytic prefix gives \(S_u<29/2500\) for \(0<r\le1/10000\). The new leaves partition \([1/10000,1/128]\times[0,1]\). Reflection gives

\[
S_u(r,-v)=\frac{1-v}{1+v}S_u(r,v),\quad0\le v<1,
\qquad S_u(r,-1)=0.
\]

Thus the positive upper bound extends to the entire negative half of the angular interval, even where the original sum is negative.

The [result](upper-primary-165.json) records the rational domain, zero pending count, source hash, and stream checksum. The [compressed rectangle stream](upper-primary-165.rectangle.jsonl.gz) contains exact rational endpoints and outward upper bounds. An independently written [verifier](upper-primary-review.py) checks every leaf's bound, exact binary partition, checksum, and imported source hash. Its [executed result](upper-primary-165-review.json) is `PASS`: all leaves have disjoint interiors and total exact area \(617/80000\), the full rectangle's area. This review checks saved enclosure outputs and geometry; it does not independently rederive the previously accepted Fourier/tail lemma.

Reproduction from the repository root:

```sh
uv run --with python-flint python research/integral-modular-extremal-gap/work/upper-primary-cover.py --r-upper 1/128 --bound 33/20 --limit 3000000 --output research/integral-modular-extremal-gap/work/upper-primary-165.json
uv run --with python-flint python research/integral-modular-extremal-gap/work/upper-primary-review.py
uv run --with mpmath --with sympy python research/integral-modular-extremal-gap/work/upper-next.py
```

## Scaled analytic interface

The new primary damping coefficient, valid for every box (6), is

\[
\delta_P=2+48L_3(0.999N_0)-\frac{33}{20}L_3
=\frac{22007939}{390625000000}>\frac1{20000}.
\tag{8}
\]

The accepted vacuum bound \(S_u<1\) on \(0.1355\le r\le0.137\) is reused. Its scaled damping is

\[
\delta_V=2+48L_3(0.999N_0)-L_3
=\frac{313850132939}{390625000000}>\frac45.
\tag{9}
\]

Consequently the leading phase has full primary contour damping

\[
\operatorname{Re}\Psi(\lambda(x+it))-\Psi(\lambda(it))
\le-\frac{\delta_Pr}{(1+r)^2}(1-\cos\pi x).
\tag{10}
\]

On the vacuum interval, \(r/(1+r)^2>1/10\), so the vacuum coefficient can be taken greater than \(2/25\). The exact complete-vacuum multiplier \((1-q)^2\) removes two inverse even-product factors and retains this bound. The old numerical vacuum coefficient \(1/12\) is not needed.

The accepted [mixed real certificate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/real/README.md) supplies \(P_u>3141/10000\). The exact identity \(P_{Lu}=1+L(P_u-1)\) now gives

\[
P_\nu>1-\frac{6859}{10000}L_3
=\frac{380569}{2500000}>\frac3{20}>0.
\tag{11}
\]

This is below \(1/4\), so the earlier \(z/96\) derivative estimate must be replaced. The exact phase identities are

\[
M_\nu^+(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}\{1+72N+zP_\nu(z)\},
\]

\[
M_\nu^-(z)=\frac1{12}-\frac{K(z)^2}{6\pi^2}\{1+72N+(1-z)P_\nu(1-z)\}.
\]

Since \(K(z)\ge\pi/2\), they imply the sufficient whole-interval bounds

\[
\boxed{M_\nu^+(z)\ge r_\nu+z/160,\qquad M_\nu^-(z)<1/12,\quad0<z<1.}
\tag{12}
\]

All subsequent uses require a fixed positive slope, rather than specifically \(1/96\).

The mixing coefficient satisfies \(0<\gamma<113703/10^7<1/85<\gamma_{\rm HMR}\). The same accepted positive-kernel theorem and convex interpolation with the strictly positive beta kernel therefore apply. The [Barnes estimate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md) is linear in the fixed mixing coefficient. The [fixed-charge swapping theorem](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) allows these integer multiplier powers and fixed real coefficients. Their proofs do not require the former bound \(L\le1.07\); the scale-dependent damping and real inequalities have been replaced explicitly by (8)–(12).

## Executed scalar certificate

The new script [upper-next.py](upper-next.py) checks the entire strength boxes (6) using directed interval arithmetic at 130 decimal digits and rigorous 24-step AGM enclosures. Its [output](upper-next.json) is `PASS` and records hashes of all read-only imported helpers and of the new angular result.

Write \(s=z(1-z)\), \(j(z)=256(1-s)^3/s^2\), \(t(z)=K(1-z)/K(z)\), and

\[
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)-2\pi(\mu-1/12)t(z)
+\sum_l\nu_l\{\log[(j(z)-J_l)^2+B_l^2]-2\log s\}.
\]

Define \(M_\nu\) by \(\partial_z\Psi=-2\pi t'(z)(\mu-M_\nu(z))\), and put \(G_0(z)=s/[4(s+2)]\). Conservative certified scalar bounds are:

| Interface | Bound |
| --- | --- |
| \(\max_iM_{\nu_i}(z_b)\) | \(<0.116747815861<\mu_2\) |
| \(\gamma-G_0(z_b)\) | \(>9.93959\times10^{-10}\) |
| \(\min_i(G_0(v_i)-\gamma)\) | \(>2.62455\times10^{-9}\) |
| Vacuum roots \(M_{\nu_i}(v_i)=0\) | \(0.8939791090<v_i<0.8939791798\) |
| Primary nome at \(z_b\) | \(<0.007004089<1/128\) |
| Vacuum nome | \(0.1367864677<r_v<0.1367865065\) |
| Vacuum saddle rate | \(\Psi_{0,\nu_i}(v_i)>0.0845904294>0.082\) |
| Negative real vacuum rate on \((0,0.894]\) | \(<0.063402982<0.064\) |
| Each weighted endpoint-donor margin | \(>1.84576\times10^{-8}\) |
| Sum of unweighted cycle gains | \(>5.53729\times10^{-8}\) |

The real vacuum bound combines the accepted analytic open-endpoint estimate on \((0,1/50]\) with a new 300-cell monotone enclosure up to \(0.894\). Its maximum-strength constant has been recomputed; it is a continuous bound, not a sample maximum. Every stored root bracket has opposite directed interval signs at its rational endpoints, over the full strength box.

The three endpoint thresholds are separated even with rounding:

\[
r_1\in[0.1274684498168,0.1274684498168+18\times10^{-24}],
\]

\[
r_2\in[0.1274684697884,0.1274684697884+18\times10^{-24}],
\qquad
r_3\in[0.12746848976,0.12746848976+18\times10^{-24}].
\]

The upward donor saddles lie near \(3.133576\times10^{-7}\). The reverse donor uses the explicitly fixed rational probe

\[
z_H=\frac{313357}{500000000000}=0.000000626714.
\tag{13}
\]

Its global optimality is neither assumed nor needed. All these probes are fixed independently of \(c\).

## Transfer over every primary dimension

The following verifies the all-dimension scope of (2), including all endpoint layers, the unbounded high-primary interval, and the complete vacuum.

For fixed small \(h>0\) and \(\mu\in[\mu_2,r_i-h]\), (10) and the Cauchy–Riemann argument from the accepted audit give \(M_\nu'(z)<0\) on \((0,z_b]\). The cusp limit is \(M_\nu(0+)=r_i\), while the new certificate gives \(M_\nu(z_b)<\mu_2\). There is therefore exactly one primary saddle in \((0,z_b)\). Over the fixed compact strength boxes and this closed low-primary range, the saddles lie in a common compact interval away from zero.

The Barnes leading boundary amplitude has sign

\[
(2z-1)[s-4\gamma(s+2)].
\]

The inequality \(\gamma>G_0(z_b)\) makes the leading low-primary saddle amplitude strictly positive. The first real piece is nonnegative by real-kernel positivity. The negative second real piece has phase map \(M^-<1/12<\mu_2\); its phase increases toward the saddle endpoint, where the additional term \(\alpha_i\log z<0\) gives a strict exponential gap. The accepted open-endpoint kernel bound controls its entire integral. Full-contour damping makes the remaining arc exponentially smaller, and the uniform Barnes remainder is smaller by a power of \(c\). Consequently \(\Omega_i>0\) throughout the whole low-primary range, uniformly for sufficiently large real \(c\).

At the vacuum saddle, \(G_0(v_i)>\gamma\) supplies the favorable sign on the other side of \(1/2\). The exact multiplier \((1-q)^2\) is positive there and has the contour damping (9). The negative real vacuum rate is less than \(0.064\), while the saddle rate exceeds \(0.082\). The first real piece is bounded in absolute value: (12) makes its phase decrease from the saddle endpoint at \(\mu=0\), where \(\alpha_i\log(1-v_i)<0\) gives another strict gap. Thus every complete-vacuum action \(\Omega_i(F_0-2F_1+F_2)\) is positive for sufficiently large real \(c\).

For \(\mu>r_i+(k+1)/(2c)\), the exact high-primary formula is unchanged:

\[
\omega_{ik}(F_{\mu c})=[1+(-1)^k\cos(2\pi(\mu c-c/8))]I_{ik}(\mu c),\qquad I_{ik}>0.
\]

The two complementary channels imply

\[
\Omega_i\ge2\min(I_{i0},I_{i1})>0
\tag{14}
\]

above both convergence thresholds. This covers the unbounded dimension half-line exactly and removes common trigonometric zeros.

It remains to bridge the three endpoint layers. Put \(E_i=-(1+8N_i)\log2\). The accepted uniform cusp expansion is

\[
\Psi_{\mu,\nu}(z)=E_i+2(\mu-r_i)\log(z/16)+O(z).
\]

Given a fixed exponential tolerance \(\epsilon>0\), first choose a sufficiently small fixed \(z_\epsilon>0\), then choose \(h>0\) so that the layers are disjoint, the cusp correction is less than \(\epsilon\), and now

\[
h<z_\epsilon/320.
\tag{15}
\]

This is the required replacement of the old \(z_\epsilon/192\) choice. Equation (12) gives \(M^+\ge r_i+z_\epsilon/160>r_i+h\) on the first real integration segment. Its phase therefore decreases; the second increases by \(M^-<1/12\). The fixed-contour arc bound, (10), and the accepted open-endpoint kernel estimates give the same uncertain-layer bound

\[
|\Omega_i(F_{\mu c})|\le C_\epsilon\operatorname{poly}(c)e^{c(E_i+3\epsilon)},
\qquad |\mu-r_i|\le h.
\tag{16}
\]

For donors \(1\to2\) and \(2\to3\), use the positive low-primary saddles at the receiver's endpoint threshold. For \(3\to1\), use (14) and a small fixed interval about (13); the positive real-kernel amplitude supplies a lower rate arbitrarily close to \(\Psi_{r_3,\nu_1}(z_H)+\alpha_1\log(1-z_H)\). Both complementary channels are retained.

The full-box scalar checks with weights (4) establish

\[
w_2+\Psi_{r_1,\nu_2}(z_{21})-E_1-w_1>1.8\times10^{-8},
\]

\[
w_3+\Psi_{r_2,\nu_3}(z_{32})-E_2-w_2>1.8\times10^{-8},
\]

\[
w_1+\Psi_{r_3,\nu_1}(z_H)+\alpha_1\log(1-z_H)-E_3-w_3>1.8\times10^{-8}.
\tag{17}
\]

Choose \(\epsilon\) smaller than this fixed margin by a fixed factor, then shrink \(h\) to retain the inequalities throughout each layer. All contours and layer widths are fixed before taking \(c\to\infty\). In each layer, the selected donor dominates the absolute uncertain contribution (16), while the third family is nonnegative in its low or high range. Outside the layers, all families are nonnegative and at least one is strictly positive. Uniformity on the compact boxes and fixed contours absorbs all polynomial prefactors in the strict exponential margins. Thus (5) is strictly positive for **every real** \(\Delta\ge\mu_2c\), at one sufficiently large real-charge threshold independent of the spectrum and dimension; its complete-vacuum action is positive as well.

Finally, fixed-charge absolute swapping gives, if \(\Delta_1\ge\mu_2c\),

\[
0=\mathcal A_c(F_{\rm vac})+\sum_\alpha d_\alpha\mathcal A_c(F_{\Delta_\alpha})>0,
\]

a contradiction. This proves (2), hence (1).

## Limitation

The certificate genuinely improves a global analytic input and proves the resulting exclusion, but it is not a sharpness theorem. Numerical exploration suggests the true maximum of this same angular sum is near \(1.621795805\); that sampled optimization is recorded separately in [upper-angular-search.json](upper-angular-search.json) and is not used in (1)–(17). No claim is made that the chosen shape, scalar scale, or rational threshold is optimal.

The only retained positive-kernel premise is the same published HMR theorem explicitly accepted in the earlier audit. No numerical sufficient value of \(C_2\) is supplied. The strict fixed margins suffice for its existence. In the former parameterization \(\Delta_1=(1+\kappa)a\), \(c=12a+1\), the necessary asymptotic slope bound is \(\kappa\le12\mu_2-1=0.40097384\); equality and existence remain open.
