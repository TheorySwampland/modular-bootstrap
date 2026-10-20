# Improved universal upper bound

Date: 2026-10-20. Status: derived here with executed interval checks of every changed scalar interface; not independently reviewed. The unchanged analytic and continuous-domain inputs are the accepted [upper-bound audit](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md), including its explicitly retained HMR positive-kernel theorem.

The improved bound is

\[
\boxed{\gamma_{\mathbb Z}\le\mu_1:=\frac{11683581}{10^8}=0.11683581.}
\tag{1}
\]

More precisely, there is a finite \(C_1\) such that every real \(c\ge C_1\) and every \(Z\in\mathcal U_c\) satisfy

\[
\Delta_1(Z)<\mu_1c.
\tag{2}
\]

The improvement over \(0.116837\) is \(1.19\times10^{-6}\). It comes from new rational scalar parameters inside the already certified multiplier family. It is not a numerical search result promoted to an upper bound: the argument below verifies the changed interfaces and transfers the accepted proof over the entire primary-dimension half-line. No matching construction is supplied, and the sharp value of \(\gamma_{\mathbb Z}\) remains undetermined.

The subsequent [stronger angular certificate](upper-next.md) improves this bound further to \(0.11674782\). This note preserves the earlier scalar-only derivation.

## Parameter

Keep the accepted six triples \((J_l,B_l,n_l)\):

| \(l\) | \(J_l\) | \(B_l\) | \(n_l\) |
| --- | --- | --- | --- |
| 1 | 21000 | 6000 | \(11692/10^9\) |
| 2 | 21000 | 16000 | \(231413/10^9\) |
| 3 | 23000 | 2500 | \(121173/10^9\) |
| 4 | 23000 | 6000 | \(46115/10^9\) |
| 5 | 23000 | 10000 | \(197463/10^9\) |
| 6 | 25000 | 2500 | \(57864/10^9\) |

Thus \(N_0=\sum_l n_l=16643/25000000\). Replace the scale, mixing, and primary-contour parameters by

\[
(L_1,L_2,L_3)=
\left(\frac{10706188}{10^7},\frac{10706189}{10^7},\frac{1070619}{10^6}\right),
\quad
\gamma=\frac{11370275}{10^9},
\quad
z_b=\frac{10667619}{10^8}.
\tag{3}
\]

Use exponential weights

\[
(w_1,w_2,w_3)=10^{-18}(17546881057,8773440529,0).
\tag{4}
\]

For each real charge set

\[
m_{il}=\lceil cL_in_l\rceil,\quad
\nu_{il}=m_{il}/c,\quad
N_i=\sum_l\nu_{il},\quad
r_i=1/8+3N_i,\quad
\alpha_i=1/4+6N_i.
\]

As in the accepted audit, take the two transported HMR channels

\[
d_{ik}=c/8+3\sum_lm_{il}+3k/2,\qquad
\lambda_{ik}=8\gamma d_{ik},\qquad k\in\{0,1\},
\]

and let \(\Omega_i=\omega_{i0}+\omega_{i1}\). The excluding functional is

\[
\mathcal A_c=\sum_{i=1}^3e^{cw_i}\Omega_i.
\tag{5}
\]

For \(c\ge10^{24}\), the rounded strengths belong to

\[
\mathcal B_i=\prod_l[L_in_l,L_in_l+10^{-24}].
\tag{6}
\]

This charge threshold controls rounding only; it is not claimed sufficient for all large-charge asymptotics.

## Reused global certificate

The accepted [primary certificate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/PROOF.md) gives \(\sum_lu_lG_l<1.9\) for every independent \(u_l\in[0.999n_l,1.001n_l]\), every primary nome \(0<r\le1/128\), and every angle. The [vacuum certificate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/README.md) gives \(\sum_lu_lG_l<1\) on \(0.1355\le r\le0.137\), with the same strength box and full angle range. Both certificates include their analytic infinite tails. They are used unchanged.

Dividing any box (6) by its fixed \(L_i\) embeds it strictly in that independent strength box. The new scales are slightly larger than the former \(1.07\), so their damping must be checked again. The exact new primary coefficient is

\[
2+48L_3(0.999N_0)-1.9L_3
=\frac{1324864949}{1562500000000000}
>\frac1{2000000}>0.
\tag{7}
\]

Therefore the leading primary phase obeys the same full-contour damping estimate with the old coefficient \(10^{-3}\) replaced, conservatively, by \(1/2000000\). The vacuum coefficient satisfies

\[
2+48L_3(0.999N_0)-L_3
=\frac{1505559293614949}{1562500000000000}>0.93.
\tag{8}
\]

The accepted [mixed real certificate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/real/README.md) gives \(P_u>3141/10000\). Its exact scaling identity \(P_{Lu}=1+L(P_u-1)\) yields, for every box (6),

\[
P_\nu>1-\frac{6859}{10000}L_3
=\frac{2656624279}{10^{10}}>\frac{17}{64}>\frac14.
\tag{9}
\]

The exact margin above \(17/64\) is \(374279/10^{10}\), also checked in the scalar certificate.

Thus the real-piece derivative bounds remain

\[
M_\nu^+(z)\ge r_\nu+z/96,
\qquad M_\nu^-(z)<1/12,
\qquad0<z<1.
\tag{10}
\]

The precise inherited identity is

\[
M_\nu^+(z)=\frac1{12}
+\frac{K(z)^2}{6\pi^2}\{1+72N_\nu+zP_\nu(z)\}.
\]

Since the bracket is positive and \(K(z)\ge\pi/2\), it implies \(M_\nu^+\ge r_\nu+zP_\nu/24\). Thus \(P_\nu\ge1/4\) alone suffices for the displayed \(z/96\) term; (9) also records the stronger \(17/64\) interface.

No stronger angular or real certificate is assumed. In particular, the extension beyond \(L=1.07\) uses the positive rational margins (7)–(9), not an assertion that the old scale interval already included the new values.

The mixing parameter has decreased:

\[
0<\frac{11370275}{10^9}<\frac{113703}{10^7}<\frac1{85}<\gamma_{\rm HMR}.
\]

The new real kernel is a positive convex combination of the old mixed kernel and the positive beta kernel. Its positivity therefore follows from the same accepted HMR theorem. The [Barnes estimate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md) and [fixed-charge swapping theorem](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) apply to these parameters without modification; the former is linear in the fixed mixing parameter, and the latter permits any fixed real mixing coefficient and the displayed integer multiplier powers.

## Executed scalar certificate

The script [upper-improvement.py](upper-improvement.py) uses directed interval arithmetic at 130 decimal digits, with rigorous 24-step AGM enclosures. It imports the accepted scalar formulas read-only and disables bytecode writes for those imports. It checks the full boxes (6), not just their centers, and writes [upper-improvement.json](upper-improvement.json). The source hashes of all imported helpers are recorded there.

The executed command was

```sh
uv run --with mpmath --with sympy python research/integral-modular-extremal-gap/work/upper-improvement.py
```

It returned `PASS`. The following are conservative bounds from the interval output. Define

\[
s=z(1-z),\quad j(z)=256(1-s)^3/s^2,\quad t(z)=K(1-z)/K(z),
\]

\[
\Psi_{\mu,\nu}(z)
=-\frac1{12}\log(256s)-2\pi(\mu-1/12)t(z)
+\sum_l\nu_l\{\log[(j(z)-J_l)^2+B_l^2]-2\log s\},
\]

and \(M_\nu\) by \(\partial_z\Psi_{\mu,\nu}=-2\pi t'(z)(\mu-M_\nu(z))\). Write \(G_0(z)=s/[4(s+2)]\).

| Interface | Certified bound |
| --- | --- |
| Maximum \(M_{\nu_i}(z_b)\) | \(<0.116835809522589172<\mu_1\) |
| Primary amplitude margin \(\gamma-G_0(z_b)\) | \(>4.44267365\times10^{-10}\) |
| Vacuum amplitude margin \(G_0(v_i)-\gamma\) | \(>5.16466784\times10^{-10}\) |
| Vacuum root range, \(M_{\nu_i}(v_i)=0\) | \(0.8933237983<v_i<0.8933237994\) |
| Primary nome at \(z_b\) | \(<0.007049918<1/128\) |
| Vacuum nome | \(0.1364288112<r_v<0.1364288119\) |
| Vacuum saddle phase | \(\Psi_{0,\nu_i}(v_i)>0.0820762863>0.082\) |
| Negative real vacuum phase on \((0,0.894]\) | \(<0.060161968<0.061\) |
| Each weighted endpoint-donor margin | \(>1.84465\times10^{-10}\) |
| Sum of unweighted cycle gains | \(>5.53507\times10^{-10}\) |

The real-vacuum bound uses the accepted open-endpoint estimate and its 300-cell monotone upper enclosure, recomputed with the new maximum strength. It therefore controls the whole real interval, not a set of sampled points. The primary and vacuum root brackets have opposite interval signs at their rational endpoints.

For completeness, the downward donor uses the fixed rational probe

\[
z_H=0.000000006283430206013088272650709145291279842263742539736863674850755307191430126750574380739.
\]

The upward donor saddle locations are approximately \(3.14171516\times10^{-9}\); their rational brackets and directed sign checks are stored in the JSON. These points are small but fixed independently of \(c\). No kernel asymptotic with an escaping contour is being used.

The three endpoint thresholds remain separated. Their central values are

\[
0.127138197042608,\quad
0.127138197242324,\quad
0.127138197442040,
\]

and each box adds at most \(18\times10^{-24}\). Narrow disjoint endpoint layers can therefore be chosen uniformly over all rounded strengths.

## Transfer over every primary dimension

Here is the transfer from the scalar and global certificates to (2). It retains the complete vacuum and both complementary channels throughout.

For fixed small \(h>0\), consider \(\mu\in[\mu_1,r_i-h]\). The strict primary angular damping (7) gives \(M_\nu'<0\) throughout \((0,z_b]\), exactly by the Cauchy–Riemann argument in the accepted audit. The cusp value is \(M_\nu(0+)=r_i\), and the new boundary check has \(M_\nu(z_b)<\mu_1\). Thus there is one primary saddle in \((0,z_b)\), uniformly contained in a compact subinterval when \(\mu\le r_i-h\).

The Barnes limit has boundary sign proportional to

\[
(2z-1)[s-4\gamma(s+2)]/s^{5/2}.
\]

The new inequality \(\gamma>G_0(z_b)\) makes the leading primary saddle amplitude strictly positive. The first real contribution is nonnegative by real-kernel positivity; (10) makes the negative second real contribution exponentially smaller than the saddle. The full-contour damping suppresses the remaining arc. These facts prove \(\Omega_i>0\) throughout the entire low-primary interval for sufficiently large real \(c\), uniformly over (6).

At the complete-vacuum saddle, \(G_0(v_i)>\gamma\) gives the favorable sign on the other side of \(1/2\). The exact multiplier \((1-q)^2\) remains positive at the saddle and has the same accepted contour damping. The negative real piece has rate below \(0.061\), while the saddle rate exceeds \(0.082\). The other real piece is bounded by (10) with a strictly smaller endpoint exponent. Hence every complete-vacuum action \(\Omega_i(F_0-2F_1+F_2)\) is positive.

For \(\mu>r_i+(k+1)/(2c)\), the exact high-primary formula is unchanged:

\[
\omega_{ik}(F_{\mu c})
=[1+(-1)^k\cos(2\pi(\mu c-c/8))]I_{ik}(\mu c),
\qquad I_{ik}>0.
\]

The two channels give

\[
\Omega_i\ge2\min(I_{i0},I_{i1})>0
\]

above their convergence thresholds. This is an exact sign statement on the unbounded high-dimension half-line, not an asymptotic check at finitely many dimensions.

It remains to pass the three endpoint layers. Their uncertain contributions have the accepted cusp-rate bound with

\[
E_i=-(1+8N_i)\log2.
\]

Use donors \(1\to2\), \(2\to3\), and \(3\to1\), with weights (4). The first two have positive low-saddle rates; the last has a positive exact high-channel integral with a lower rate supplied by the fixed probe \(z_H\). The executed full-box cycle inequalities exceed \(1.8\times10^{-10}\). Choose the exponential error tolerance smaller than this fixed margin, then choose \(h\) small enough that the layers are disjoint and all donor inequalities retain a positive margin throughout them. These choices precede the large-\(c\) limit. Continuity on the compact strength boxes permits them, even though the layers are much narrower than in the previous parameter set.

In each layer, the selected donor dominates the absolute uncertain contribution of that family; the third family is nonnegative by its low or high range. Outside the layers all families are nonnegative and strict positivity is available. Polynomial prefactors are absorbed by the fixed exponential margins. Therefore (5) is strictly positive for **every real** \(\Delta\ge\mu_1c\), for one sufficiently large real-charge threshold independent of \(\Delta\) and the spectrum. Its complete-vacuum action is positive as well.

Finally, the accepted fixed-charge absolute-swapping theorem gives, if \(\Delta_1\ge\mu_1c\),

\[
0=\mathcal A_c(F_{\rm vac})
+\sum_\alpha d_\alpha\mathcal A_c(F_{\Delta_\alpha})>0,
\]

a contradiction. This proves (2) and then (1). Discreteness and integrality are not needed for the exclusion; they only restrict the class to which it is applied.

## Limitation

The new bound retains exactly the published HMR kernel premise already accepted in the previous upper theorem. Its new numerical evidence certifies the changed scalar data; the global contour, kernel, real-domain, and interchange proofs are reused at their explicitly stated scopes. No new continuous cover was needed.

No numerical value of \(C_1\) is supplied. The smaller positive margins may make a practical threshold very large, but they are fixed and uniformly positive, which is sufficient for the requested asymptotic upper bound. Expressed in the former fixed-gap parameter \(\Delta_1=(1+\kappa)a\), the necessary slope bound becomes \(\kappa\le12\mu_1-1=0.40202972\). This does not assert existence at that endpoint or determine the sharp constant.
