# Conjecture D, round 11: protect a constant-vacuum-action region rather than a constant-energy band

Date: 17 September 2026.

## 0. Result and logical scope

Use `a=(c-1)/12=100K/31`, `b=kappa*a`, and `c_L=c_R=c`. Conditional on the canonical continued kernel, its all-spin arithmetic estimate, the positive-compression/Gram identity, the previously proved rectangular-band quantitative inverse, and the signed prescribed-count quadrature framework, this note gives a new construction variant with

\[
\boxed{\kappa=\frac{9}{100}=0.09,\quad a_0=10^{10},\quad K_0=3100000000.}
\tag{0.1}
\]

All its numerical parameter conditions persist for every integer `K>=K0` with the same auxiliary constants. Its complete gap-opening relative error is less than `exp(-9000000)`. The computed rational upper enclosure of its logarithm is approximately `-9310557.833063161`.

For a family of fixed auxiliary geometries and comparison exponents, every fixed

\[
\boxed{0<\kappa<\kappa_{11},\qquad
\kappa_{11}=\frac{5\sqrt5-11}{2}}
\tag{0.2}
\]

is covered for sufficiently large K. Equivalently,

\[
\kappa_{11}^2+11\kappa_{11}-1=0,\qquad \kappa_{11}>0,
\]

and

\[
0.0901699437494742410229341718
<\kappa_{11}<
0.0901699437494742410229341719.
\tag{0.3}
\]

This is a **sufficient open-family endpoint**, not a necessary upper bound on spectra, not attainment of its endpoint, and not a global optimality theorem. For the supremum over the enlarged mechanism the conclusion is `kappa_* >= kappa_11`.

The finite example uses a fixed, slightly smaller endpoint: at its fixed cutoff ratio, comparison exponent and repair exponent, the first zero is approximately `0.09007190112257850`. This must not be confused with (0.2).

### Changes and nonchanges

The new protected region is bounded by a curve of constant chiral square-root action. Consequently the inverse is now the inverse of a **different compression** of the same kernel. Its quantitative bound is proved by compression of the inherited rectangular `2B` inverse; it is not asserted equal to the previous `T_B`. The threshold row, anchor and exact repair are redefined for this compression.

The all-spin anchor uses a row-dependent interval beginning at the boundary of the new region. The error comparison is spin dependent. The delayed gap opening and the all-short-cell schedule of rounds 9--10 remain, with `B_cell=L+2` now interpreted as the parameter of the new region. The degree `ceil(64(a+L))` is sufficient, but its positive-moment proof is redone for the new comparison.

No repository write, adopted-instance change, actual source moment, ceiling, node, inverse matrix or spectrum has been computed. New analytical statements below, particularly the shaped compression and its weighted repair estimate, remain subject to independent mathematical scrutiny. The verifier checks numerical inequalities, not the primitive Gram identity or the truth of an operator theorem by finite samples.

## 1. Primitive inputs and source provenance

The round-10 archive is preserved unchanged under `inputs/kappa_round10/`, including preceding rounds and their arithmetic certificates. Its full analysis was retrieved and read. The source repository was also read through GitHub:

* `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md`, blob `a97d926fa304eea10732d4c815cfd02d9cd8b92a`: GI6--GI8, weights and positive-compression operator bounds.
* `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`: the exact denominator-one vacuum factorization and its endpoint factors.

The canonical completion and exact spectral formula are the original ones. Write

\[
\mathcal R=Q+12g\otimes g,\quad g_j(e)=\mathbf1_{j=0}\sqrt e,
\quad d\omega_0=de/e,\quad d\omega_j=de/\sqrt{e^2-j^2}.
\]

The scalar zero-energy atom is separate. All ordinary positive-energy measure domains include their upper and nonzero-spin edge atoms. For rectangular energy cutoffs D, use

\[
P_D\succeq0,\quad \|P_D\|\le L_0D^3,\quad L_0=2\cdot10^9,
\tag{1.1}
\]

and the round-7 rectangular coercivity

\[
P_D\succeq e^{-25.3D}I\quad(D\ge10^6).
\tag{1.2}
\]

Also retain `D_0=345895983`, `C_Z=172947960`,

\[
|\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}\quad(E\le C),
\tag{1.3}
\]

and, on a rectangular energy band D,

\[
\sum_j\int e\,d\omega_j\le3D^2,\quad
\sum_j\int e^2d\omega_j\le3D^3,\quad
\sum_j\int\sqrt e\,d\omega_j\le3D^2.
\tag{1.4}
\]

The continued central coefficient is always treated separately from the normally convergent intact cosine bracket. The latter obeys

\[
2|\cos u\cos v-1|\le\min(4,|u|^2+|v|^2)e^{|\Im u|+|\Im v|},
\quad \sum_{d\ge1}\min(4,X/d^2)\le4\sqrt X.
\tag{1.5}
\]

The elementary approximation input is the Chebyshev representation checked at NIST DLMF 18.5.1, `https://dlmf.nist.gov/18.5`. Its use is through Cauchy's estimate, together with the polynomial Legendre-norm and cubic derivative bounds already derived in the included notes. No new black-box approximation theorem is assumed.

## 2. The shaped protected region and its inverse

Define the chiral square-root action

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J}.
\]

For B>0, set

\[
\boxed{\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\}.}
\tag{2.1}
\]

This region is nested in B. It contains the entire rectangular band `0<E<=B` and is contained in `0<E<=2B`. Its row boundaries are

\[
\boxed{\tau_J=B+\frac{J^2}{4B},\quad |J|\le2B,\quad |J|\le E\le\tau_J.}
\tag{2.2}
\]

To verify this, square `S^2=2(E+sqrt(E^2-J^2))` and solve `E+sqrt(E^2-J^2)=2B`. The condition `|J|<=2B` selects the physical branch. At `|J|=2B`, the Hilbert row is empty, but its boundary atom `(2B,J)` remains allowed in the ordinary measure domain.

Let `H_Omega` be the Hilbert numerator space on this region, and

\[
P_\Omega=I+\mathcal R_\Omega.
\]

It is a compression of the rectangular `P_{2B}`. Therefore, for `B>=B_*=10^6`,

\[
\boxed{P_\Omega\succeq e^{-50.6B}I.}
\tag{2.3}
\]

A bounded self-adjoint operator with this strictly positive lower bound is onto as well as injective. Thus it has a bounded inverse on the full shaped Hilbert space. This does not assume that compressing an inverse equals inverting a compression.

For an ordinary finite measure nu on the closed shaped domain, the same singular-part-preserving transfer works:

\[
h=(\mathcal R\nu)|_{\Omega_B},\quad
f=P_\Omega^{-1}h,\quad
T_\Omega\nu=\nu-fd\omega.
\tag{2.4}
\]

The real kernel smooths nu into a Hilbert numerator even if nu has atoms. Its identity `f=h-Rcal_Omega f` proves that `f d omega` is an ordinary finite measure. All transfer estimates can be bounded on the larger `2B` band. In particular, the weighted inverse norm is at most

\[
64D_0^2(2B)^{15/2}e^{50.6B}\le e^{50.8B}.
\tag{2.5}
\]

The last inequality and its extension to all B>=B_* are checked exactly. Thus

\[
\boxed{\|T_\Omega\|_{\mathrm{TV}\to\mathrm{TV}},\ 
\|T_\Omega\|_{c\to c}\le e^{50.8B}.}
\tag{2.6}
\]

In particular, the low inverse bound is actually worse than the old rectangular bound when measured using B. The improvement below comes from the **shape-dependent analytic growth and exterior vacuum action**, not a false claim of a smaller generic inverse.

## 3. Threshold row and anchor for the new compression

Define afresh

\[
\zeta_\Omega(E,J)=c_J-\mathfrak a\!\left(T_\Omega[
(\mathcal R_{\Omega_B,(E,J)})d\omega]\right).
\tag{3.1}
\]

Use all integer rows `|J|<=2B`, with high intervals

\[
[\tau_J,M\tau_J],\qquad M=10^{16}.
\]

They are physical and lie outside Omega up to a measure-zero boundary. The lower endpoint at `|J|=2B` has an integrable square-root weight, not an atom. Each interval has reference mass at most `arcosh M <= log(2M)<40`. There are at most 5B rows. Set

\[
I_\Omega=\sum_{|J|\le2B}\int_{\tau_J}^{M\tau_J}\zeta_\Omega(E,J)^2d\omega_J(E),
\]

\[
\psi_J^{\rm num}=\mathbf1_{[\tau_J,M\tau_J]}\frac{\zeta_\Omega(E,J)}{I_\Omega},
\quad v=T_\Omega[(\mathcal R\psi)d\omega|_\Omega],\quad\theta=\psi-v.
\tag{3.2}
\]

The normalization is **not** the previous scalar normalization: its inverse has changed. Positivity and the quantitative lower bound for this new I are proved in Section 4.

Once I>0, the bounded column identities and Fubini give exactly

\[
[\theta+(\mathcal R\theta)d\omega]|_{\Omega_B}=0,\qquad
\mathfrak a(\theta)=1.
\tag{3.3}
\]

For any target nu on Omega,

\[
w=T_\Omega\nu,\quad\sigma=w-\mathfrak a(w)\theta
\tag{3.4}
\]

has complete low output nu, zero threshold change, and the same singular part as nu. Its full canonical modular completion is therefore an exact local repair. Its ordinary seed support is contained in energy `2MB`. The vacuum is unchanged. The anchor is continuous, with no atoms at its new boundaries.

## 4. Analytic growth adapted to the shape

Retain the fixed real observation interval `[1,M]`, square-root interval `[1,H]`, and ellipse parameter

\[
H=10^8,\quad M=H^2,\quad\rho=101/100,
\quad A_0=(H+1)/(H-1).
\]

For target row J, write `E=tau_J z` and `s_J=sqrt(tau_J/B)` in `[1,sqrt2]`. The other, integrated low point lies in Omega, and hence has `S(e,j)<=2sqrt(B)`.

Both complex input chiral factors are `tau_J(z +/- J/tau_J)`, where `|J|/tau_J<=1`. Let Y be the largest imaginary square root of `z-1` on the ellipse. The intact kernel's imaginary-argument sum is bounded by

\[
\frac{2\pi\sqrt{\tau_J}}d Y\,[\sqrt{e+j}+\sqrt{e-j}]
\le\frac{4\pi\sqrt{B\tau_J}}dY.
\tag{4.1}
\]

Here is the decisive use of the **shaped** low domain. Replacing it by the full `2B` band in this exponential bound would lose the improvement.

The ellipse's left-endpoint regime holds, and

\[
4\pi Y=2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho)<G_0,
\quad G_0=6252004,
\quad\max|z|<2M.
\tag{4.2}
\]

The normally convergent bracket, weak continued-central bound and scalar endpoint factor imply

\[
|Q_{jJ}(e,\tau_J z)|\le10^{20}Be\,e^{G_0Bs_J}\quad((e,j)\in\Omega_B).
\tag{4.3}
\]

For example, before rounding, sum the squared-argument estimate with `tau_J<=2B`; the coefficient is less than `16pi^2(max|z|+1)zeta(2)+8C_Z`. For scalar output the central term is zero and the factor e in (4.3) ensures ordinary integrability against de/e.

On the shaped low band, `sum int e d omega<=12B^2` and `|c_j|<=6sqrt(B)`. Thus its weighted column norm is at most `10^22B^4 exp(G0 B s_J)`. Applying (2.6) and including c_J gives the entire analytic part of the threshold row the bound

\[
\zeta_\Omega(\tau_Jz,J)=A_J(z)+\mathbf1_{J=0}c\sqrt z,
\quad \sup|A_J|\le e^{G_0Bs_J+54B}.
\tag{4.4}
\]

Only A_J is asserted entire. The exceptional scalar rank term is kept exact.

For any `f in H_Omega`, `Q_f=<f,P_Omega f>`, coercivity gives `||f||<=exp(25.3B)sqrt(Q_f)`. The same kernel bound with Cauchy--Schwarz gives its analytic output part the bound

\[
\sup|A_{f,J}|\le e^{G_0Bs_J+28B}\sqrt{Q_f}.
\tag{4.5}
\]

Both additive exponents are deliberately conservative; their absorptions are checked on B>=B_*.

### 4.1 Target-dependent reconstruction

For target `t=E/tau_J` in `[0,1]`, the real energy extrapolation factor is

\[
A(t)=\frac{\sqrt{M-t}+\sqrt{1-t}}{\sqrt{M-t}-\sqrt{1-t}},
\quad \log A(t)\le\frac{2\sqrt{1-t}}{\sqrt{M-1}}.
\tag{4.6}
\]

Use the exact reconstruction from round 10. If `F=A_an+c sqrt(z)` and p_N approximates only A_an, set

\[
q_N(s)=p_N(s^2)+cs,\quad r_N(z)=(2z\partial_z-1)p_N(z).
\]

Then `(s partial_s-1)q_N=r_N(s^2)` and

\[
p_N(z)+c\sqrt z=\sqrt z\,q_N(1)-\frac{\sqrt z}{2}\int_z^1r_N(v)v^{-3/2}dv.
\tag{4.7}
\]

This preserves the target-dependent factor instead of always propagating to zero. The continuous limit at zero is legitimate; the unmultiplied integral is not asserted finite there.

With `n=N+1`, high-interval observed L2 norm Delta, and analytic ellipse bound Mcal, the resulting uniform estimate is

\[
\sup_{[t,1]}|F|\le2\cdot10^8n^4 A(t)^N\Delta
+5\cdot10^{14}n^4\mathcal M(A(t)/\rho)^N.
\tag{4.8}
\]

This follows from the Chebyshev tail, the polynomial L2-to-sup and cubic derivative bounds on `[1,H]`, and (4.7). Its proof does not depend on the low-region shape. Use

\[
N_J=\lceil n_0\sqrt{B\tau_J}\rceil,\quad
n_0=628340000,\quad n_J\le900000000B.
\tag{4.9}
\]

The degree varies by row; it is a proof truncation, not a quadrature degree in the final spectrum.

### 4.2 Prove the new normalization before normalizing any other bound

In the scalar row tau_0=B and `zeta_Omega(0,0)=-1`. Apply (4.8) at zero with the analytic bound (4.4), using `N_0=ceil(n0 B)`. Its error is below 1/2 because

\[
n_0\log(\rho/A_0)-G_0-54>120
\]

and the entire polynomial prefactor is checked at B_*. If delta is the scalar observed norm on `[1,H]`, this gives

\[
\delta\ge[4\cdot10^8 n_0'{}^4 A_0^{N_0}]^{-1},\quad n_0'=N_0+1.
\]

Since `dE/E=2ds/s>=ds/H`, the new all-row normalization satisfies

\[
I_\Omega\ge\delta^2/H\ge
[H(4\cdot10^8)^2 n_0'{}^8 A_0^{2N_0}]^{-1}\ge e^{-25.2B}.
\tag{4.10}
\]

The last step includes the polynomial factor and is checked for all B>=B_*; its main rate is `2n0 log A0 =25.133600000... <25.2`. Thus

\[
\boxed{I_\Omega>0,\qquad A_\psi:=I_\Omega^{-1/2}\le e^{12.6B}.}
\tag{4.11}
\]

No normalization theorem for the old compression was silently substituted.

### 4.3 Normalized threshold and energy-dual evaluation

On `E=tau_J s^2`, `d omega_J>=ds/H`, so each threshold row has observed norm at most `10000 sqrt(I_Omega)`. Divide (4.8) by sqrt(I) and use (4.4), (4.11). The worst normalized tail has positive rate

\[
n_0\log(\rho/A_0)-G_0-54-12.6>100.
\]

The same argument for an arbitrary f observes its output above Omega and extends it to the rectangular band `2MB`. Positivity gives an observed norm at most `2*10^33 B^(3/2) sqrt(Q_f)`. Equation (4.5) has still more tail margin.

The common weight coefficient is

\[
q_M=\frac{2n_0}{\sqrt{M-1}}=12.5668000000000006\ldots<q=12.567.
\]

By (4.6), the exponent is `q sqrt(B(tau_J-E))`. Define

\[
\boxed{\mathcal W_B(\nu)=\sum_J\int_{\Omega_B}
 e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E).}
\tag{4.12}
\]

The square root is real on Omega. The polynomial coefficient comparisons in the verifier give

\[
\frac{|\zeta_\Omega(E,J)|}{\sqrt{I_\Omega}}
\le10^{50}B^4e^{q\sqrt{B^2-BE+J^2/4}},
\tag{4.13}
\]

\[
|(\mathcal R f)_J(E)|\le10^{80}B^6
 e^{q\sqrt{B^2-BE+J^2/4}}\sqrt{Q_f}.
\tag{4.14}
\]

All closed-domain atoms, including the empty-Hilbert-row edge atom, are included as targets. Same-interval approximation without extrapolation also gives

\[
\sup_{J,E\in[\tau_J,M\tau_J]}|\zeta_\Omega(E,J)|
\le10^{14}B\sqrt{I_\Omega}.
\tag{4.15}
\]

The ordinary inverse identity implies

\[
\mathfrak a(T_\Omega\nu)=\sum_J\int\zeta_\Omega(E,J)d\nu_J(E).
\]

For `f=P_Omega^{-1}(Rcal nu)|_Omega`, symmetry and Fubini give

\[
Q_f=\sum_J\int\overline{(\mathcal R f)_J(E)}d\nu_J(E).
\]

Apply (4.14), handling Q_f=0 separately before division. Hence

\[
|\mathfrak a(T_\Omega\nu)|A_\psi\le10^{50}B^4\mathcal W_B(\nu),\quad
\sqrt{Q_f}\le10^{80}B^6\mathcal W_B(\nu).
\tag{4.16}
\]

The atomic input was smoothed before entering a Hilbert argument.

## 5. Complete pointwise repair outside the shaped region

Here 'exterior' means outside Omega, not merely E>B. In row j this is `e>tau_j` when `|j|<=2B`; all physical points in larger-spin rows are exterior.

### 5.1 The anchor's Schur bound and its pointwise conversion

The high strip reference masses and row count give

\[
\|\psi\|_H=A_\psi,\quad \|\psi\|_{TV}\le15\sqrt B A_\psi,
\quad\|\psi\|_c\le90B A_\psi.
\]

Embed in the rectangular band `C_s=2MB`. With `h_psi=(Rcal psi)|_Omega` and `v=P_Omega^{-1}h_psi`, the exact block identity is

\[
0\le\langle\theta,P_{C_s}\theta\rangle
=\langle\psi,P_{\mathrm{high}}\psi\rangle
-\langle h_\psi,P_\Omega^{-1}h_\psi\rangle
\le L_0C_s^3 A_\psi^2.
\tag{5.1}
\]

At an exterior point (e,j), the whole interval `[e,e+1]` in that row is exterior. On it the direct numerator of theta is psi. Zero extension to `D=max(C_s,e+1)`, subtraction of psi in L2, and `d omega_j>=dE/(e+1)` give

\[
\|\mathcal R\theta\|_{L^2([e,e+1],dE)}
\le(1+L_0C_s^3)(e+2)^2 A_\psi.
\tag{5.2}
\]

A separate analytic approximation is necessary. On a parameter-2 ellipse of this unit interval, chiral square-root imaginary parts squared are at most 5/16, including spin edges. The real column bound and (2.6) imply, only for this approximation remainder,

\[
\|h_\psi d\omega\|_c\le10^{22}B^4A_\psi\le e^{0.01B}A_\psi,
\]

\[
\|\theta\|_c\le e^{50.82B}A_\psi,\quad
\int\sqrt E\,d|\theta|\le e^{50.83B}A_\psi.
\]

Its local analytic bound is at most `sqrt(e+2) exp(1780000 B) A_psi`; the large rate includes `4pi sqrt(2MB)`. Truncation at `ceil(3000000B)` makes the remainder exponentially small. Applying the unit-interval polynomial L2-to-sup bound to (5.2) yields

\[
|(\mathcal R\theta)_j(e)|\le10^{67}B^4(e+2)^2 A_\psi.
\tag{5.3}
\]

The coefficient bounds `(3000001)(1+L0(2M)^3)` plus the remainder. Direct-density jumps are not approximated as analytic: psi was subtracted only in L2, while Rcal theta itself is analytic locally.

### 5.2 The low solve's exterior

For a low Hilbert f, observe `[e,e+1]` outside Omega and extend it to `D=max(2B,e+1)`. One must not use `D=e+1` here, because another row of f may extend to 2B. Since e>B, `D<=2(e+1)`. In the observed row its direct numerator vanishes, so positivity gives

\[
\|\mathcal R f\|_{L^2([e,e+1],dE)}\le200000(e+2)^2\sqrt{Q_f}.
\]

Only for a local remainder use coercivity `||f||<=exp(25.3B)sqrt(Q_f)` and support below 2B. The local analytic bound is at most `sqrt(e+2) exp(27B)sqrt(Q_f)`. A degree `ceil(100B)` approximant and its strictly decaying tail give

\[
|(\mathcal R f)_j(e)|\le10^8B(e+2)^2\sqrt{Q_f}.
\]

Combine this with (4.16) and the real kernel term Rcal nu:

\[
|(\mathcal R T_\Omega\nu)_j(e)|\le10^{90}B^7(e+2)^2\mathcal W_B(\nu).
\tag{5.4}
\]

### 5.3 Full output

The exterior numerator is

\[
r_\Omega[\nu]=\mathcal R T_\Omega\nu
-\mathfrak a(T_\Omega\nu)\mathcal R\theta
-\mathfrak a(T_\Omega\nu)\psi^{\rm num}.
\]

Equations (4.15)--(4.16), (5.3)--(5.4) bound the three coefficients by `10^90 B^7`, `10^117 B^8`, and `10^64 B^5`. Consequently the conservative full bound is

\[
\boxed{|r_\Omega[\nu]_j(e)|\le10^{130}B^{10}(e+2)^2\mathcal W_B(\nu)
\quad((e,j)\notin\Omega_B).}
\tag{5.5}
\]

There is no moment-vanishing hypothesis in (5.5). All direct anchor rows are included. On physical Omega, `B^2-BE+J^2/4<=B^2`. Thus the same new operator also has

\[
\boxed{|r_\Omega[\nu]_j(e)|\le(e+2)^2e^{13B}\|\nu\|_{TV}}
\tag{5.6}
\]

on B>=B_*, by the explicitly checked absorption `10^130B^10<=exp((13-q)B)`.

## 6. Keep the vacuum action spin resolved

The exact positive denominator-one term is

\[
q^{(1)}_{a,j}(e)=2D_a(e+j)D_a(e-j),\quad
D_a(v)=2\sinh(A\sqrt v)\sinh(A'\sqrt v),
\]

where `A=pi(sqrt(a)+sqrt(a-2))` and `AA'=2pi^2`. Retaining the full hyperbolic-argument sum in the elementary four-seed estimates gives

\[
|q^{\mathrm{vac}}_{a,j}(e)|\le1100ae\,e^{2\pi\sqrt a\mathcal S(e,j)},
\tag{6.1}
\]

\[
|q^{\mathrm{vac}}_{a,j}(e)-q^{(1)}_{a,j}(e)|
\le512ae\,e^{\pi\sqrt a\mathcal S(e,j)}\quad(e\ge\max(1,|j|)).
\tag{6.2}
\]

The normally convergent squared-argument prefactors are the same ones as V1--V2. The nonzero-spin continued term `4 C_Z sqrt(|j|)` is absorbed because `pi sqrt(a)S >= pi sqrt(2ae)>40` at a>=100,e>=1, and `4C_Z<100*2^40`. Scalar output has no such central term and retains its e factor near zero. These are rederived spin-resolved bounds, not a substitution of a smaller exponent into the old spinless statement.

Use the elementary global inequality

\[
\sinh r\ge(r/10^6)e^{(99999/100000)r},\qquad r\ge0.
\]

It follows by separating r<=1 and r>=1, as in round 9. Applying it only to the first sinh gives, for a>=10^6,

\[
\boxed{q^{(1)}_{a,j}(e)\ge c_0(e^2-j^2)
 e^{\ell\sqrt a\mathcal S(e,j)},\quad
c_0=81/31250000000,\quad \ell=6283/1000=6.283.}
\tag{6.3}
\]

The checked coefficient inequality is `sigma*pi*(1+sqrt(1-2/10^6))>ell`. Choose the spin-dependent comparison

\[
\boxed{H_{a,j}(e)=e^{h\sqrt a\mathcal S(e,j)},\qquad h=3141/500=6.282<\ell.}
\tag{6.4}
\]

The factor `e^2-j^2` is not removed. Pointwise positivity at a spin opening is not claimed. The comparison has at most `exp(2h sqrt(ae))` growth, so it is thermally integrable for each a.

## 7. Integrate the gap source with its spin-dependent repair weight

Let `nu_b=-(mu_base)|_{0<E<=b}`, including the negative of all unwanted theta atoms, and take B>b. The target is contained in Omega_B. For each input E and spin J, the combined exponent in the continuous source is

\[
F(E,J)=2\pi\sqrt a\,\mathcal S(E,J)
+q\sqrt{B^2-BE+J^2/4}.
\tag{7.1}
\]

The first term decreases with |J|, while the second increases. Their separate maxima cannot simply be combined; the following calculation controls the sum.

At fixed E put `w=sqrt(E^2-J^2)` in `[0,E]`. Then

\[
F=2\pi\sqrt{2a(E+w)}
+q\sqrt{(B-E/2)^2-w^2/4}.
\]

It is concave in w. Its derivative at w=E is nonnegative if

\[
16\pi^2aB(B-E)\ge q^2 E^3.
\tag{7.2}
\]

This proves its maximum is at J=0, not at a high-spin endpoint. The condition at E=b suffices for all smaller E. In the scalar row the exponent is

\[
F(E,0)=4\pi\sqrt{aE}+q\sqrt{B(B-E)},
\]

which increases on `[0,b]` if

\[
\boxed{16\pi^2a(B-b)>q^2Bb.}
\tag{7.3}
\]

Condition (7.3) implies (7.2) at b because B>b; both are explicitly checked in the finite certificate. Integration using `sum int E d omega<=3b^2` gives the continuous coefficient 3300ab^2. The theta count is at most 108b; its repair weight is at most exp(qB)<=exp(F(b,0)), and `108b<=ab^2`. Therefore

\[
\boxed{\mathcal W_B(\nu_b)\le3301ab^2
 e^{4\pi\sqrt{ab}+q\sqrt{B(B-b)}}.}
\tag{7.4}
\]

Neither low-energy contributions nor nonzero spins nor theta atoms were discarded.

## 8. Delayed gap opening with the shaped exact repair

Set

\[
F_0=F_{\mathrm{base}}+\mathcal D_{\Omega_B}[\nu_b].
\tag{8.1}
\]

The band `E<=b` is empty. On `Omega_B` outside that band, the full baseline is preserved exactly. New error occurs only outside Omega. Threshold and vacuum remain unchanged.

The gain over a rectangular protecting band is

\[
\mathcal S(e,j)>2\sqrt B\quad((e,j)\notin\Omega_B),
\]

rather than having to use only `S>=sqrt(2B)` at its worst spin edge. Moreover,

\[
\sup_{(e,j)\notin\Omega_B}(e+2)^2e^{-h\sqrt a S(e,j)}
\le(2B+2)^2e^{-2h\sqrt{aB}},
\tag{8.2}
\]

provided `2h sqrt(aB)>4`. For B<e<=2B, bound the polynomial by its value at 2B and use S>2sqrt(B). For e>=2B, use `S>=sqrt(2e)` and monotonicity of the polynomial times that exponential. This checks the whole unbounded exterior, including rows |j|>2B.

Equations (5.5), (7.4), and (8.2) give the complete gap error

\[
\boxed{\mathcal E_{\mathrm{gap}}\le
3301\cdot10^{130}ab^2B^{10}(2B+2)^2
\exp\{4\pi\sqrt{ab}+q\sqrt{B(B-b)}-2h\sqrt{aB}\}.}
\tag{8.3}
\]

For `b=kappa*a`, `B=beta*a`, its leading rate is

\[
\boxed{\Phi(\kappa,\beta)=4\pi\sqrt\kappa
+q\sqrt{\beta(\beta-\kappa)}-2h\sqrt\beta.}
\tag{8.4}
\]

The repair amplification at the dominant scalar source is the same function as in round 10. The exterior comparison has improved from a limiting coefficient `2sqrt(2)pi` to `4pi`. This is justified by a changed protected region, not by claiming the old rectangular exterior has a stronger uniform vacuum lower bound.

The vacuum remainder ratio is at most `512ae exp(-(h-pi)sqrt(a)S)` and hence at most its scalar-in-energy lower bound using `S>=sqrt(2e)`. The finite condition

\[
(h-\pi)\sqrt{2ab}>\log(2048ab)
\tag{8.5}
\]

makes it <H/4 for all e>=b; its bounding function decreases there. Together with (8.3)<1/4 this starts the invariant `|q0-q1|<=H/2` at every unprocessed point above b.

## 9. Reprove short-cell moment positivity with the spin-dependent comparison

A larger spin-dependent comparison cannot be inserted into the old spin-independent positivity lemma without proof. Fix a cell `[L,V]`, m=|j|<=L, width in `[1/2,1]`, and set `xi=sqrt(E-m)`, `S_L=S(L,j)`. On the interval,

\[
0\le S(V,j)-S_L\le2.
\tag{9.1}
\]

Indeed each of the two square roots changes by at most sqrt(V-L). The exact xi-density, (6.3), and the invariant give

\[
\frac{d\mu^\xi}{d\xi}\ge
\frac{\sqrt L\,\xi^2}{200000000}e^{\ell\sqrt a S_L}
-2L^{-1/2}e^{h\sqrt a(S_L+2)}.
\tag{9.2}
\]

The inherited polynomial inequalities, valid at a spin opening, are

\[
\int\xi^2p\ge\frac{3d^2}{4096n^6}\int p,
\quad \operatorname{Var}(p)\le\frac{8n^4}{d}\int p,
\quad d\ge\frac1{4\sqrt{L+1}},\quad n=k+1.
\]

Thus

\[
\mathcal L(p)\ge\frac1{\sqrt{L+1}}
\left[\frac{e^{\ell\sqrt a S_L}}{10^{13}n^6}
-3e^{h\sqrt a(S_L+2)}\right]\int p.
\tag{9.3}
\]

For `L>=320000000`, the fixed constants satisfy

\[
(\ell-h)\sqrt{2L}-2h
\ge\frac{\ell-h}{2}\sqrt{2L}\ge\frac1{2000}\sqrt L.
\tag{9.4}
\]

Both numerical comparisons and the domain are checked. Consequently it suffices that

\[
\frac1{2000}\sqrt{aL}>\log(6\cdot10^{13})+6\log n.
\tag{9.5}
\]

The positive moment functional then has reserve

\[
\beta_{a,L}\ge\frac{e^{\ell\sqrt a S_L}}
{640000000000000(L+1)n^{10}}.
\tag{9.6}
\]

Take `k=ceil(64(a+L))`, `n<=66(a+L)`. It is enough to check (9.5) at L=b and

\[
\ell\sqrt{2ab}>\log(640000000000000)+\log(b+1)+11\log[66(a+b)].
\tag{9.7}
\]

Their derivative bounds cover every L>=b: the first difference increases when `(1/2000)a>6`, and the second has derivative at least `[ell sqrt(2aL)/2-12]/L>0`. These are not grid tests.

On the movable final half interval, `E^2-j^2>=L`. The finite comparisons

\[
\log(c_0b)+(\ell-h)\sqrt{2ab}>\log2,
\quad \log(c_0/4)+\tfrac12\log b+\ell\sqrt{2ab}>0
\tag{9.8}
\]

ensure pointwise positive density there and mass increase greater than one. They improve with L. The integer-mass endpoint and prescribed-count signed quadrature therefore exist, including at spin openings. Exact ceilings remain mathematical choices; no new effective algorithm for them is claimed.

### 9.1 Complete tail error for the changed repair

Initialize fronts at `max(b,|j|)` and select the least front, breaking ties by `(|j|,j)`. For each short cell use the shaped repair parameter

\[
B_{\mathrm{cell}}=L+2.
\tag{9.9}
\]

Omega contains the rectangular band E<=B_cell. Every prior endpoint is <=L+1, so it is protected. Previous anchor support endpoints need not be protected: they carry continuous, unprocessed data, not inserted atoms.

For a vanishing-moment residual nu, put `mu=[(Rcal nu)d omega]|_Omega`. The exact full-output identity outside Omega is

\[
r_\Omega[\nu]=\mathcal R\nu-r_\Omega[\mu].
\]

It follows from the inverse identity and a(nu)=0 and includes the direct anchor with the correct sign. On a parameter-2 xi ellipse the raw estimate has

\[
\epsilon=\|\nu\|_{TV}\sqrt B\,2^{-k},\quad
|\mathcal R\nu|\le128\epsilon\sqrt e\,e^{5\sqrt e}.
\]

Integration over Omega, which is contained in E<=2B, gives

\[
\|\mu\|_{TV}\le1536\epsilon B^2e^{5\sqrt{2B}}.
\]

Apply the **newly proved** uniform repair (5.6). Since globally `H_j(e)>=exp(h sqrt(2ae))`, all exterior ratios can be bounded by their monotone rectangular suprema over e>B. The factor `exp(5sqrt(2B)-h sqrt(2aB))` is at most one. The polynomial absorption and raw term give

\[
\text{relative cell error}\le\|\nu\|_{TV}B e^{14B}2^{-k}.
\tag{9.10}
\]

The source still obeys `||nu||TV<=exp(14(a+L))`, because `q1+H_j<=3exp(4pi sqrt(ae))`. With B=L+2<=2(a+L), (9.10) is at most

\[
e^{43(a+L)}2^{-k}<\frac1{64}(L+2)^{-4}.
\tag{9.11}
\]

The shell count sums it to at most 9/128<1/8. Hence the invariant closes with `1/2+9/128<1`.

The exact local repair identities preserve all vacuum and threshold data. Every bounded energy region has finitely many spins and is eventually exhausted by short cells. All inserted multiplicities are positive integers. Full thermal total-variation convergence follows from the square-root exponential source bound, polynomial shell count, and summable exterior budget. The changed comparison remains thermally integrable. The first scalar cell is in `[b,b+1]` and has positive integer mass, so

\[
\boxed{a+b\le\Delta_1\le a+b+1,\qquad\Delta_1/c\longrightarrow(1+\kappa)/12.}
\tag{9.12}
\]

## 10. Fixed finite example and the limiting golden-ratio endpoint

Use the rational constants

\[
\kappa=9/100,\quad\beta=59/250,\quad q=12567/1000,
\quad h=3141/500,\quad\ell=6283/1000,
\quad a_0=10^{10}.
\]

Thus `b=900000000`, `B_gap=2360000000`. The new inverse/anchor proof applies to every required shaped band. In particular b>=320000000 as required for (9.4).

The logarithm of (8.3), with all its polynomial factors retained, is bounded by approximately `-9310557.833063161`, less than -9000000. The first degree is `697600000000`; the number of initial rows at front b is `1800000001`. The anchor support for the gap repair is below `2 M B_gap=4.72e25`. None of those actual moments or nodes has been evaluated.

At fixed beta,q,h the first zero of (8.4) is approximately `0.09007190112257850`. Exact interval bisection and signs enclose it in the saved certificate. This is distinct from optimizing beta or passing to limiting proof geometries.

For the limiting open-family result, the same shaped argument permits every fixed q>4pi with a fixed sufficiently large M and an ellipse sufficiently close to the interval. Specifically take H large, M=H^2 and rho=1+H^(-1/4). The leading shape-adapted complex rate is

\[
g_0=2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho).
\]

Take a fixed n0 above `(g0+constant)/(log rho-log A0)`. The additive constants come from (2.6), normalization and polynomial absorptions, not from B-dependent geometry. Then `2n0/sqrt(M-1)` tends to 4pi. The scalar normalization can still be bounded by some fixed exponential in B; the proof proceeds first without normalizing, then includes its half-exponent in the normalized truncation. All polynomial prefactors remain finite once geometry is fixed.

Independently the exact vacuum factorization permits each fixed h<2pi, with a fixed positive-background exponent ell>h, a sufficiently close sigma<1 and a finite positive c0. The short-cell domain may grow as ell-h shrinks, but is finite before K tends to infinity. Nothing sets h equal to 2pi in a zero-margin tail theorem.

Let `A=h/(2pi)`, `y=sqrt(beta)`, `t=sqrt(kappa/beta)`. The strict inequality Phi<0 is

\[
y<\frac{4\pi}{q}\frac{A-t}{\sqrt{1-t^2}},\quad0<t<A<1.
\]

Therefore the endpoint of this sufficient model is

\[
\left(\frac{4\pi}{q}\right)^2
\max_{0<t<A}\frac{t^2(A-t)^2}{1-t^2}.
\tag{10.1}
\]

In the limit A->1 and q->4pi, the derivative of the positive square root has sign

\[
1-2t+t^3=(t-1)(t^2+t-1).
\]

The unique interior maximum is

\[
t_*=(\sqrt5-1)/2.
\]

At this maximum `1-t_*^2=t_*`, and

\[
\boxed{\beta_*=t_*^3=\sqrt5-2,\qquad
\kappa_{11}=t_*^5=(5\sqrt5-11)/2.}
\tag{10.2}
\]

Protection beta>kappa and source monotonicity (7.3) have strict margins there; the latter reduces to `t_*^4>t_*^8`. Thus, for each fixed smaller kappa, fixed rational q>4pi, h<2pi and beta near this model point can be chosen with every inequality strict. Fix the geometry, positive-background constants and tail domains, then choose sufficiently large K. No single K0 uniform as kappa approaches (0.2) is claimed.

The constant is approximately 4.993 times the round-10 optimized endpoint. It is the optimum of this new sufficient error model, not a universal condition obeyed by every possible repair shape or spectrum.

### 10.1 All larger K and all later energies

At fixed kappa,beta,q,h the prefactor of (8.3) grows under `a->r a` by at most `15 log r`; its negative exponent grows by r. The verifier checks `-a0 Phi>15`. Vacuum, moment and reserve logarithms grow by at most 2,6,12 times log r and their positive linear coefficients dominate these at a0. All band, source-monotonicity and endpoint conditions persist. The independent derivative arguments in Section 9 cover every L>=b. No finite grid replaces either universal quantifier.

## 11. An investigated route that did not produce the gain

Before changing the protection geometry, we considered partitioning the gap source into many energy shells, assigning a different rectangular protecting cutoff to each. In the absolute weighted-error model of round 10, the upper shell still has the same minimum over its cutoff as the endpoint calculation for E=b. Merely partitioning the source therefore does not improve that model's bottleneck at exponential order. This is not an impossibility statement about cancellations between actual repairs. The gain reported here instead comes from the constant-action boundary and retaining spin dependence simultaneously in the kernel and vacuum estimates.

## 12. Verification and limitations

Run with Python's standard library:

```sh
python -B verify_round11.py --verify --replay-prior
python -B verify_round11.py --precision 256 --output verification_256.json --verify
```

The script passes 128 rational comparisons at both precisions. Its fractions, dyadic square-root enclosures, reduced atanh logarithm series and Machin pi intervals decide comparisons; floating values are displays. The entire prior archive was replayed without changing inherited files. Preservation is documented by hashes.

The numerical comparisons support the constants in the written proof; they do not independently prove the canonical/Gram premises or replace analytical review. In particular the new shaped inverse must be justified as a compression before it is inverted, its new normalization must be proved rather than inherited from the wrong threshold row, and its spin-dependent short-cell moment argument must not be replaced by the old uniform-majorant lemma. Those steps have been made explicit.

The new region changes both the inverse operator and its anchor. No claim of an unchanged limiting spectrum, an effective all-m computation, OPE or higher-genus consistency, a sharp upper obstruction, or actual node evaluation is made. This is a stronger conditional analytical construction and an exact numerical-inequality certificate.
