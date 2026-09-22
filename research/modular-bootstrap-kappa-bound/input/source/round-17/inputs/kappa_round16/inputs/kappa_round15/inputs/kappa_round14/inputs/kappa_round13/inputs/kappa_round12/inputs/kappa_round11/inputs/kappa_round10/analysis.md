# Conjecture D, round 10: an energy-dependent repair norm

Date: 17 September 2026.

## 0. Result, scope, and changes

Use the project conventions

\[
a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]

Under the explicitly inherited canonical-kernel, all-spin arithmetic,
positive-compression/Gram, quantitative inverse, scalar normalization, and
signed-quadrature premises, the variant developed here admits

\[
\boxed{\kappa=361/20000=0.01805,\quad a_0=10^{10},\quad K_0=3100000000.}
\tag{0.1}
\]

Every integer K >= K0 is covered at the same fixed parameters. Its complete
gap-opening relative error is less than exp(-41000). The new exact-rational
verifier checks 110 numerical comparisons, at two arithmetic precisions.
These are checks of the numerical inequalities in the analytic argument,
not formal verification of its operator theorems or computation of a spectrum.

For fixed numerical parameters in this note, the sufficient open endpoint is

\[
0.0180501060811348042195642021<\kappa_{\rm fixed}
<0.0180501060811348042195642022.
\tag{0.2}
\]

Allowing the fixed proof geometry and comparison exponents to be chosen before
K, every fixed kappa in the following stronger open interval is covered:

\[
\boxed{0<\kappa<\kappa_{10},\qquad
8\kappa_{10}^3+76\kappa_{10}^2+54\kappa_{10}-1=0,
\quad\kappa_{10}>0.}
\tag{0.3}
\]

The polynomial has exactly one nonnegative zero. Its enclosure is

\[
\boxed{0.0180586686532565140179455211<\kappa_{10}
<0.0180586686532565140179455212.}
\tag{0.4}
\]

Neither endpoint is asserted to be attained. The cubic is the optimization of
a **sufficient error model**, not a necessary spectral obstruction. The
conclusion for an attainable supremum is kappa_* >= kappa_10, not the reverse.

### What is new

The previous bound charged a uniform exponential for every prescribed source
energy E <= B. We instead prove the weighted estimate

\[
\boxed{|r_B[\nu]_j(e)|\le 10^{120}B^8(e+2)^2
\sum_J\int e^{c_w\sqrt{B(B-E)}}\,d|\nu_J|(E),
\quad c_w=12567/1000=12.567.}
\tag{0.5}
\]

It holds for B >= 10^6 and every ordinary signed input in the closed low band,
including its atoms, with physical exterior output e>B, |j|<=e. Input energies
near the protecting cutoff have a smaller exponential cost. Their distance
from the cutoff is not discarded before integrating the source.

To achieve this, the anchor strips are now the **common energy interval**
[B,MB] in every row |J|<=B, rather than [|J|+B,|J|+MB]. For the explicit
example M=10^16. This is a change of anchor, generally changing the limiting
spectrum. The canonical kernel and the low inverse are unchanged. The delayed
gap repair and all-short-cell schedule of round 9 are retained. The gap cutoff
is B_gap=(621/5000)a; the harmless previous +4 is unnecessary here.

The new analytic steps are a target-dependent polynomial reconstruction, its
application to the normalized threshold, and an energy-duality argument for
the low inverse's exterior. The new pointwise estimates are not inferred from
L2 estimates without a separate analytic approximation.

### What is not claimed

No primitive Gram identity or canonical continuation is independently proved
here. No actual inverse matrix, continued coefficient, mass, ceiling, moment,
node, or spectrum is evaluated. No effective all-m algorithm, repository write,
or adopted-instance change is made. There are 361000001 initial fronts at b
in (0.1), and the first anchor support extends to 1.242e25 in energy. This is
an analytic improvement, not a numerical-spectrum or runtime improvement.

## 1. Precise inherited premises and provenance

The complete round-9 package is preserved unchanged under inputs/kappa_round9/.
It includes rounds 4--8 and their scripts. The round-9 text was retrieved and
read in full, and its arithmetic certificate and preceding replays were run.
Preservation and replay are not independent verification of the analytic claims.

The following current repository file was also reread:

`research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md`,
Git blob `a97d926fa304eea10732d4c815cfd02d9cd8b92a`, GI3--GI8.

Other primitive versions are bound in the inherited source ledgers. In
particular the exact low repair is the one in the counterexample TeX, blob
`5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`, with its threshold removed by the
anchor defined below. The physical real kernel, symmetry, ordinary-measure
transfer, and vacuum source bounds retain their original conventions.

Write

\[
\mathcal R=Q+12g\otimes g,\qquad g_j(e)=\mathbf1_{j=0}\sqrt e,
\qquad P_B=I+\mathcal R_B.
\]

The Hilbert numerator weights are

\[
d\omega_0=de/e,\qquad d\omega_j=de/\sqrt{e^2-j^2}\quad(j\ne0).
\]

For an arbitrary Hilbert vector f, Rcal f denotes the convergent weighted
kernel integral; this does not assert that f d omega has finite ordinary total
variation. Finiteness is used only for the actual inverse-transfer vector,
where the inherited ordinary-measure theorem supplies it.

The scalar zero atom is separate. The ordinary positive-energy measure band
is **closed** at E=B and permits atoms at E=|J|>0. The threshold functional is
applied to finite ordinary measures, not unrestricted scalar Hilbert vectors.

For all finite D>=2, and for B>=B_*=10^6 where indicated, inherit

\[
P_D\succeq0,\qquad \|P_D\|\le L_0D^3,\quad L_0=2\cdot10^9,
\tag{1.1}
\]

\[
P_B\succeq e^{-25.3B}I,\qquad
\|T_B\|_{c\to c},\ \|T_B\|_{\rm TV\to TV}\le e^{25.4B},
\tag{1.2}
\]

where T_B is the singular-part-preserving ordinary-measure inverse. Also

\[
D_0=345895983,\qquad C_Z=172947960,
\]

\[
|\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}\quad(E\le C),
\tag{1.3}
\]

\[
\sum_j\int e\,d\omega_j\le3B^2,\quad
\sum_j\int e^2d\omega_j\le3B^3,\quad
\sum_j\int\sqrt e\,d\omega_j\le3B^2,
\quad |c_j|\le4\sqrt B\ (|j|\le B).
\tag{1.4}
\]

The scalar-strip normalization on [B,10^8B] from round 7 is >= exp(-25.5B).
It will be a subintegral of the new normalization. No stronger independent
normalization lower bound is assumed.

The intact cosine bracket and continued central term remain separate. On
complex-energy ellipses, the former is estimated using

\[
2|\cos u\cos v-1|\le\min(4,|u|^2+|v|^2)
 e^{|\Im u|+|\Im v|},\qquad
\sum_{d\ge1}\min(4,X/d^2)\le4\sqrt X.
\tag{1.5}
\]

No ordinary truncation is substituted for the continued central coefficient.

The elementary Chebyshev identity was cross-checked at NIST DLMF 18.5.1,
`https://dlmf.nist.gov/18.5`. Its consequences below follow by Cauchy's
estimate. Hyperbolic definitions used in the inherited vacuum estimate can
be checked at `https://dlmf.nist.gov/4.28`. No new external approximation
theorem is imported.

## 2. Common-energy all-spin anchor

Retain the general threshold row

\[
\zeta_B(E,J)=c_J-\mathfrak a\left(T_B[
\mathcal R_{\le B,(E,J)}d\omega]\right).
\tag{2.1}
\]

For every integer |J|<=B, let its high strip be [B,MB], M=10^16. Define

\[
I_B=\sum_{|J|\le B}\int_B^{MB}\zeta_B(E,J)^2d\omega_J(E),
\quad
\psi_{B,J}^{\rm num}(E)=\mathbf1_{[B,MB]}(E)\frac{\zeta_B(E,J)}{I_B},
\tag{2.2}
\]

\[
v_B=T_B[(\mathcal R\psi_B)_{\le B}d\omega],\qquad
\theta_B=\psi_B-v_B.
\tag{2.3}
\]

The strips are physical since E>=B>=|J|. At |J|=B the lower endpoint is a spin
edge with an integrable square-root weight; it is not an atom. The closed low
band therefore still has zero direct seed measure. Including |J|=B ensures
coverage of possible prescribed upper spin-edge atoms.

For m>0, the reference mass of a strip is

\[
\operatorname{arcosh}(MB/m)-\operatorname{arcosh}(B/m)
\le\operatorname{arcosh}M\le\log(2M)<40.
\tag{2.4}
\]

Indeed, its expression as a function of v=B/m>=1 decreases, because
1/sqrt(v^2-1/M^2) < 1/sqrt(v^2-1). The scalar strip mass is log M.
Consequently all weights, including the lower spin edge, are finite, and

\[
\|\psi_B\|_{\mathcal H}=I_B^{-1/2}=:A_\psi,
\quad\|\psi_B\|_{\rm TV}\le\sqrt{120B}\,A_\psi,
\quad\|\psi_B\|_c\le44B A_\psi.
\tag{2.5}
\]

The scalar strip contains the round-7 scalar interval, so

\[
I_B\ge e^{-25.5B}>0.
\tag{2.6}
\]

The column identity, bounded inverse, and finite integration prove exactly

\[
[\theta_B+(\mathcal R\theta_B)d\omega]_{\le B}=0,
\qquad \mathfrak a(\theta_B)=I_B^{-1}\sum_J\int_B^{MB}\zeta_B^2d\omega_J=1.
\tag{2.7}
\]

Thus the complete repair remains

\[
w=T_B\nu,\qquad \sigma=w-\mathfrak a(w)\theta_B,
\quad
r_B[\nu]=\mathcal Rw-\mathfrak a(w)\mathcal R\theta_B
             -\mathfrak a(w)\psi_B^{\rm num}\quad(e>B).
\tag{2.8}
\]

It preserves the vacuum, prescribed low output, and all input atoms, with zero
threshold change. This is a changed anchor, not a reinterpretation of the old
spin-shifted strips.

## 3. Target-dependent polynomial extrapolation

Set H=10^8, M=H^2, rho=101/100. For 0<=t<=1 define

\[
A(t)=\frac{\sqrt{M-t}+\sqrt{1-t}}{\sqrt{M-t}-\sqrt{1-t}},
\quad A(0)=\frac{H+1}{H-1}.
\tag{3.1}
\]

This is the exact real Chebyshev extrapolation factor from [1,M] to [t,1].
It decreases to one as t increases to one. The useful identity is

\[
\log A(t)=2\operatorname{arsinh}\sqrt{\frac{1-t}{M-1}}
\le\frac{2\sqrt{1-t}}{\sqrt{M-1}}.
\tag{3.2}
\]

### 3.1 Reconstruct from the right endpoint, not from zero

Suppose F(z)=A_an(z)+c sqrt(z), with A_an entire and the square root kept exact.
Approximate only A_an by a degree-N energy polynomial p_N. On s in [1,H],

\[
q_N(s)=p_N(s^2)+cs,\qquad
(s\partial_s-1)q_N(s)=r_N(s^2),\quad
r_N(z)=(2z\partial_z-1)p_N(z).
\tag{3.3}
\]

The exceptional term cancels exactly, and r_N has degree N in energy.
For 0<z<=1 the exact reconstruction of the *full approximant* is

\[
\boxed{p_N(z)+c\sqrt z
=\sqrt z\,q_N(1)-\frac{\sqrt z}{2}
  \int_z^1 r_N(v)v^{-3/2}dv.}
\tag{3.4}
\]

Since (sqrt(z)/2) int_z^1 v^(-3/2)dv=1-sqrt(z),

\[
\|p_N+c\sqrt z\|_{[t,1]}
\le\|q_N\|_{[1,H]}+\|r_N\|_{[t,1]}.
\tag{3.5}
\]

At z=0 this bound follows by the continuous limit, not by asserting convergence
of the unmultiplied integral to zero. The limit is -r_N(0)=p_N(0).
Equation (3.4) avoids propagating back to zero when evaluating at positive t.
This is why the target-dependent factor A(t)^N survives in the scalar row too.
For nonzero spin c=0; the same argument applies.

The elementary Legendre norm and cubic derivative bounds on [1,H] imply,
with n=N+1,

\[
\|q_N\|_\infty\le n\|q_N\|_2,\qquad
\|q_N'\|_\infty\le n^3\|q_N\|_\infty,
\quad\|r_N\|_{[1,M]}\le(H+1)n^4\|q_N\|_2.
\]

If |A_an|<=mathcal M on the rho ellipse and
Delta=||F(s^2)||_L2([1,H],ds), Chebyshev approximation gives

\[
\|q_N\|_2\le\Delta+2\cdot10^6\mathcal M\rho^{-N}.
\]

Extrapolate r_N and add the analytic target remainder. Uniformly in 0<=t<=1,

\[
\boxed{\sup_{z\in[t,1]}|F(z)|
\le2\cdot10^8 n^4 A(t)^N\Delta
 +5\cdot10^{14}n^4\mathcal M(A(t)/\rho)^N.}
\tag{3.6}
\]

Here the target remainder factor 2A(t)/(rho-A(t)) is <202. All constants are
checked, including the scalar case and t tending to zero or one.

## 4. Analytic growth for the common-energy strips

For a fixed input/output spin with |J|<=B use energy E=Bz, not |J|+Bz.
The chiral factors are B(z+r), B(z-r), where 0<=r<=1. The maximal imaginary
square root is controlled by z-1. On the chosen ellipse, its squared maximum
is exactly

\[
a_e-c+1=\frac{M-1}{4}\frac{(\rho-1)^2}{\rho}.
\]

The left-endpoint regime holds uniformly for all r: a_e-c>sqrt(M), a checked
inequality. Therefore the imaginary-argument sum of a physical kernel is at
most g_0 B/d at denominator d, where

\[
g_0=2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho)
<6252004=:G_0.
\tag{4.1}
\]

The complex modulus is less than 2M. The intact bracket, symmetry, and the
separate continued central bound give, retaining the scalar output factor e,

\[
|Q_{jJ}(e,Bz)|\le2\cdot10^{19}Be\,e^{G_0B},
\quad |j|\le e\le B,\ |J|\le B.
\tag{4.2}
\]

Its threshold-weighted ordinary measure norm is at most
3*10^20 B^4 exp(G0 B). Applying the inherited measure inverse to the analytic
column, and including c_J, yields

\[
\zeta_B(Bz,J)=A_J(z)+\mathbf1_{J=0}c_B\sqrt z,
\quad
\sup_{\mathcal E}|A_J|\le e^{GB},\quad G=6252032.
\tag{4.3}
\]

The rank term is separated before asserting energy-entireness. For scalar
output the continued central term is zero, and the factor e in (4.2) ensures
ordinary integrability against de/e. No scalar constant Hilbert functional is
introduced.

There is a parallel energy-normalized bound. For any f in H_B, set
Q_f=<f,P_B f>. Its analytic output A_f,j(z)=Rcal(f d omega)_j(Bz) with the
scalar rank term removed satisfies

\[
\sup_{\mathcal E}|A_{f,j}|\le e^{G_fB}\sqrt{Q_f},
\quad G_f=6252018.
\tag{4.4}
\]

Indeed the direct complex kernel estimate and Cauchy--Schwarz give
10^12 B^3 exp(G0 B)||f||, while coercivity implies
||f||<=exp(12.65B)sqrt(Q_f). The remaining polynomial is explicitly absorbed
on B>=10^6. This is not a new inverse estimate.

## 5. Weighted normalized threshold and weighted inverse energy

Take

\[
N=\lceil n_0B\rceil,\quad n_0=628330000,\quad n\le630000000B,
\quad \ell(t)=n_0\log A(t).
\tag{5.1}
\]

The two uniform approximation-tail margins are positive:

\[
n_0\log(\rho/A(0))-G-12.75>30,
\quad
n_0\log(\rho/A(0))-G_f>50.
\tag{5.2}
\]

All polynomial prefactors of these tails are also below one at B_* and
decrease thereafter. The verifier checks the full finite inequalities.

### 5.1 Threshold functional

On E=Bs^2, d omega_J>=ds/H, even for |J|=B at the lower endpoint. Therefore
the observed norm of each threshold row is <=sqrt(H)sqrt(I_B)=10000sqrt(I_B).
Use (3.6), (4.3), I_B^(-1/2)<=exp(12.75B), and (5.2) to obtain

\[
\boxed{\frac{|\zeta_B(E,J)|}{\sqrt{I_B}}
\le10^{50}B^4e^{\ell(E/B)B},\quad 0<E\le B,\quad |J|\le E.}
\tag{5.3}
\]

This includes the closed upper band and spin-edge inputs. On the high strips,
no extrapolation is needed, and the same-interval polynomial estimate gives

\[
\sup_{J,E\in[B,MB]}|\zeta_B(E,J)|\le10^{14}B\sqrt{I_B}.
\tag{5.4}
\]

From the exact ordinary-measure identity

\[
\mathfrak a(T_B\nu)=\sum_J\int\zeta_B(E,J)d\nu_J(E),
\]

(5.3) bounds the threshold after normalization by a *weighted* ordinary total
variation, without treating the atomic input as a Hilbert vector.

### 5.2 A pointwise bound in the P-energy norm

Extend any f in H_B by zero to H_(MB). Positive compression gives

\[
\|P_{MB}f\|\le\sqrt{L_0(MB)^3}\sqrt{Q_f}.
\]

Above B, its direct f vanishes. The observed norm in any row |J|<=B is thus
at most 5*10^32 B^(3/2)sqrt(Q_f). Use (3.6), (4.4) and (5.2):

\[
\boxed{|(\mathcal R f)_J(E)|
\le10^{78}B^6e^{\ell(E/B)B}\sqrt{Q_f},
\quad0<E\le B,\quad |J|\le E.}
\tag{5.5}
\]

This assertion is uniform for arbitrary f, not merely the inverse of a
particular numerical source.

For any ordinary signed nu, let

\[
h_\nu=(\mathcal R\nu)_{\le B},\quad f=P_B^{-1}h_\nu,
\quad T_B\nu=\nu-fd\omega.
\]

The smoothed h_nu is a genuine Hilbert vector, including when nu has atoms.
Kernel symmetry and Fubini give

\[
Q_f=\langle f,P_Bf\rangle
=\sum_J\int \overline{(\mathcal R f)_J(E)}\,d\nu_J(E).
\tag{5.6}
\]

All integrations are legitimate by (1.3)--(1.4), finite total variation and
Cauchy--Schwarz. Apply (5.5). If Q_f=0 there is nothing to divide; otherwise
cancel its square root to obtain

\[
\boxed{\sqrt{Q_f}\le10^{78}B^6
\sum_J\int e^{\ell(E/B)B}\,d|\nu_J|(E).}
\tag{5.7}
\]

This is the new energy-duality step. It replaces a uniform worst-case
half-inverse norm by an energy-dependent one.

### 5.3 Simpler square-root weight

By (3.2),

\[
\ell(t)\le q_M\sqrt{1-t},\quad
q_M=\frac{2n_0}{\sqrt{M-1}}
=12.5666000000000006\ldots< c_w=12.567.
\tag{5.8}
\]

Define

\[
\mathcal W_B(\nu)=\sum_J\int
 e^{c_w\sqrt{B(B-E)}}\,d|\nu_J|(E).
\tag{5.9}
\]

Equations (5.3) and (5.7) then have respectively the upper bounds
10^50 B^4 W_B(nu) for |a(T_B nu)|/sqrt(I_B), and
10^78 B^6 W_B(nu) for sqrt(Q_f).

## 6. The complete weighted repair, including pointwise and direct outputs

An L2 estimate is not a pointwise statement. Both conversions needed here are
specified separately.

### 6.1 The changed anchor

Its Schur-complement identity in H_(MB) is

\[
0\le\langle\theta_B,P_{MB}\theta_B\rangle
=\langle\psi_B,P_{\rm high}\psi_B\rangle
 -\langle h_B,P_B^{-1}h_B\rangle
\le L_0(MB)^3 A_\psi^2.
\tag{6.1}
\]

For D>=MB, zero extension yields
||P_D theta||<=L0(MB D)^(3/2) A_psi. On [e,e+1], e>B, subtract the direct
psi in L2. Since d omega_j>=dE/(e+1), this implies

\[
\|\mathcal R\theta_B\|_{L^2([e,e+1],dE)}
\le[1+L_0(MB)^3](e+2)^2 A_\psi.
\tag{6.2}
\]

For the approximation remainder only, the general all-spin column bound,
(2.5), and the measure inverse give

\[
\|h_Bd\omega\|_c\le10^{20}B^4 A_\psi\le e^{0.01B}A_\psi,
\]

\[
\|v_B\|_c\le e^{25.41B}A_\psi,\quad
\|\theta_B\|_c\le e^{25.42B}A_\psi,\quad
\int\sqrt E\,d|\theta_B|\le e^{25.43B}A_\psi.
\]

The local parameter-2 ellipse of [e,e+1] has both chiral square-root imaginary
parts squared <=5/16. The entire numerator there is bounded by
sqrt(e+2) exp(1260000B) A_psi on B>=10^6; this includes the large support
M=10^16 via 4pi sqrt(MB). A degree-ceil(2000000B) approximant has exponentially
small remainder. Apply the unit-interval Legendre L2-to-sup estimate to the
polynomial, not the unapproximated analytic function. Combining with (6.2),

\[
\boxed{|(\mathcal R\theta_B)_j(e)|
\le10^{65}B^4(e+2)^2 A_\psi.}
\tag{6.3}
\]

The coefficient bounds (2000001)(1+L0 M^3) plus the approximation remainder.
Direct density jumps, including the lower spin-edge endpoint, do not spoil
analyticity of Rcal theta; the direct psi was subtracted only in L2.

### 6.2 Exterior of a Hilbert vector, measured in Q_f

For the low f in (5.6), observe [e,e+1] outside B and extend to D=e+1:

\[
\|\mathcal R f\|_{L^2([e,e+1],dE)}
\le50000(e+2)^2\sqrt{Q_f}.
\]

Only for a remainder use ||f||<=exp(12.65B)sqrt(Q_f). The same local ellipse
now has input cutoff B, not MB. Its analytic bound is
sqrt(e+2) exp(13B)sqrt(Q_f). Truncate at ceil(100B), use the polynomial
L2-to-sup inequality, and retain the exponentially small remainder:

\[
|(\mathcal R f)_j(e)|\le10^8B(e+2)^2\sqrt{Q_f}.
\tag{6.4}
\]

Combining (5.7), (5.8), and the real raw kernel for Rcal nu gives

\[
|(\mathcal R T_B\nu)_j(e)|
\le10^{87}B^7(e+2)^2\mathcal W_B(\nu).
\tag{6.5}
\]

Atomic nu was smoothed before entering the Hilbert argument.

### 6.3 Complete output

Use (5.3), (5.4), (6.3), and (6.5) in (2.8). The three coefficients are bounded
by 10^87 B^7, 10^115 B^8, and 10^64 B^5, respectively. Consequently

\[
\boxed{|r_B[\nu]_j(e)|\le10^{120}B^8(e+2)^2\mathcal W_B(\nu).}
\tag{6.6}
\]

The large prefactor is deliberately loose and explicitly retained. All
exterior spins, direct anchor rows, upper-band atoms and spin-edge inputs are
included. There is no assumed high-moment cancellation in this bound.

For later short cells it is useful that the NEW operator still has the uniform
bound

\[
|r_B[\nu]_j(e)|\le(e+2)^2 e^{13B}\|\nu\|_{\rm TV}.
\tag{6.7}
\]

Indeed W_B(nu)<=exp(c_w B)||nu||TV, and
10^120 B^8 <= exp((13-c_w)B) for all B>=10^6. The finite endpoint and derivative
checks are in the verifier. Thus (6.7) is proved for this anchor, not borrowed
without justification from the previous one.

## 7. Integrate the actual low-gap source before taking its worst bound

The low-band source includes the continuous vacuum and all unwanted theta
atoms. Its inherited pointwise bound is

\[
|q^{\rm vac}_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}},
\quad a\ge100,\quad E>|J|,
\tag{7.1}
\]

with the scalar E factor at zero. The low theta multiplicity is at most 108b.
For B>b, set

\[
S(E)=4\pi\sqrt{aE}+c_w\sqrt{B(B-E)}.
\]

It increases on [0,b] whenever

\[
\boxed{16\pi^2a(B-b)>c_w^2Bb.}
\tag{7.2}
\]

This follows by differentiating, squaring the two nonnegative terms and
checking the worst endpoint. Under (7.2), weight integration of (7.1) gives
at most 3300ab^2 exp(S(b)). The theta atoms obey the same exponent because
S(0)<=S(b) and their weights are <=exp(c_w B); 108b<=ab^2. Therefore

\[
\boxed{\mathcal W_B(\nu_b)\le3301ab^2
 e^{4\pi\sqrt{ab}+c_w\sqrt{B(B-b)}},
\quad\nu_b=-(\mu^{\rm base})_{0<E\le b}.}
\tag{7.3}
\]

It would be incorrect to replace exp(c_w B)||nu_b||TV by the right side without
this weighted integral argument. Energies below b, where repair amplification
is larger, are included; their smaller vacuum source mass is what controls
them. Atoms and the scalar near-zero region are not discarded.

Retain the delayed-gap definition

\[
F_0=F_{\rm base}+\mathcal D_B[\nu_b],\quad B>b.
\]

The baseline is unchanged on (b,B], and the full new error occurs above B.
For H_a(e)=exp(h sqrt(ae)), with h sqrt(aB)>4, the exterior maximum of
(e+2)^2/H_a occurs at B. Equations (6.6)--(7.3) imply

\[
\boxed{\mathcal E_{\rm gap}\le
3301\cdot10^{120}ab^2B^8(B+2)^2
\exp\{4\pi\sqrt{ab}+c_w\sqrt{B(B-b)}-h\sqrt{aB}\}.}
\tag{7.4}
\]

For B=beta*a this has the leading rate

\[
\boxed{\Phi(\kappa,\beta;h,c_w)
=4\pi\sqrt\kappa+c_w\sqrt{\beta(\beta-\kappa)}-h\sqrt\beta.}
\tag{7.5}
\]

The old uniform inverse/anchor cost was proportional to beta, not
sqrt(beta(beta-kappa)). This is the main structural gain.

## 8. A finite example and the entire infinite discretization

Choose

\[
\kappa=361/20000,\quad a_0=10^{10},\quad K_0=3100000000,
\quad\beta=621/5000,\quad c_w=12567/1000,
\]

\[
h=1777/200=8.885,\quad\ell=17771/2000=8.8855,
\quad c_0=81/31250000000.
\tag{8.1}
\]

The positive background q1 >= c0(e^2-j^2)exp(ell sqrt(ae)) and its scalar/spin
edge treatment are inherited from round 9. Its coefficient and domains are
rechecked. The gap parameters are exactly

\[
b=180500000,\qquad B_{\rm gap}=1242000000.
\]

No +4 is needed in B_gap because protection B_gap>b has ample strict margin.
All operator bands exceed B_*. The weighted source monotonicity (7.2) is also
strict. The complete bound (7.4), including the large polynomial prefactor,
has logarithm at most

\[
-41846.14135164923\ldots<-41000.
\tag{8.2}
\]

The vacuum remainder is <=H/4 at all e>=b from the usual finite test

\[
(h-2\pi)\sqrt{ab}>\log(2048ab).
\]

Together with (8.2), this establishes |q0-q1|<=H/2 at every unprocessed e>b.
The numerator below b is zero and all higher theta atoms are retained.

### 8.1 All short cells and the new anchor's tail bound

There is no long-cell initialization. Start fronts at max(b,|j|), always
choose the least front with the same tie rule, use width in [1/2,1], and set

\[
B_{\rm cell}=L+2,\qquad k(L)=\lceil64(a+L)\rceil,\qquad k+1\le66(a+L).
\tag{8.3}
\]

For a moment-cancelled residual nu let mu=[(Rcal nu)d omega]_{<=B}. The exact
identity r_B[nu]=Rcal nu-r_B[mu] includes the direct anchor. It holds for the
new normalization because it uses only linearity, the inverse identity, and
a(nu)=0. Apply the newly proved (6.7), plus the unchanged raw fixed-ellipse
estimate. The same calculation as in round 9 gives

\[
\frac{|r_B[\nu]|}{H_a}\le\|\nu\|_{\rm TV}B e^{14B}2^{-k}
\le e^{43(a+L)}2^{-k}
<\frac1{64}(L+2)^{-4}.
\tag{8.4}
\]

The shell sum is <=9/128<1/8. This is not an old operator theorem silently
applied to a changed anchor; the only operator bound used in its derivation,
(6.7), was just proved for the new one.

The two inherited short-cell positive-moment/reserve endpoint tests are

\[
\frac1{4000}\sqrt{ab}>\log(6\cdot10^{13})+6\log[66(a+b)],
\]

\[
\ell\sqrt{ab}>\log(640000000000000)+\log(b+1)+11\log[66(a+b)].
\tag{8.5}
\]

Their derivatives cover every L>=b for sufficiently large a, with the exact
domains checked at (8.1). Endpoint positivity and half-interval mass increase
are checked as well. Hence prescribed-count signed quadrature remains solvable
at all steps. There is no reliance on a finite grid of spins or energies.

Under a->r*a with r>=1, the logarithmic prefactor of (7.4) grows by at most
13 log r (the B^8 is included), whereas the strict negative rate grows by r.
The verifier checks -a0*Phi>13. The vacuum and two positivity/reserve tests
have logarithmic growth bounded by 2,6,12 times log r. Their linear margins
are checked separately. All conditions therefore persist for every K>=K0.

Local stabilization and complete thermal convergence follow by the inherited
repair/quadrature framework and (8.4). Later cutoffs protect inserted endpoints,
not the upper continuous support of an earlier anchor. The first cell is
scalar and lies in [b,b+1], with positive integer mass. Thus

\[
\boxed{a+b\le\Delta_1\le a+b+1,\qquad
\Delta_1/c\longrightarrow(1+\kappa)/12=0.0848375.}
\tag{8.6}
\]

No actual first node or its multiplicity has been computed. The first degree
is 651552000000, and the number of rows initially at b is 361000001.

### 8.2 Fixed sufficient endpoint

For the constants (8.1) and beta=621/5000, the function (7.5) is strictly
increasing through its first zero; its derivative condition is exactly (7.2).
The exact sign checks enclose the endpoint by (0.2). Every fixed smaller
positive kappa is covered once a is sufficiently large. The numerical example
(0.1) is below this root with a finite negative error margin.

## 9. Joint optimization and the stronger algebraic open endpoint

### 9.1 The propagation coefficient can approach 4pi

This is a family of fixed geometries, not a limit taken inside a fixed spectrum.
For large H choose M=H^2 and rho=1+H^(-1/4), taking H to be a suitable integer
fourth power when rational geometry is desired. The left-endpoint condition
for the ellipse holds eventually. Its worst complex growth coefficient is

\[
g(H,\rho)=2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho).
\]

The threshold analytic bound costs g+25.4+O(1); normalization uses the same
inherited scalar subintegral and adds at most 12.75 in the tail estimate.
Choose a fixed integer n greater than

\[
\frac{g(H,\rho)+25.4+12.75+2}{\log\rho-\log((H+1)/(H-1))}.
\]

Polynomial factors are absorbed only into a sufficiently large starting B,
which may depend on the fixed geometry. The energy-normalized output has a
smaller additive cost, so the same choice suffices there. The weighted
propagation rate is at most 2n/sqrt(M-1), which tends to 4pi because

\[
\frac{\sqrt\rho-1/\sqrt\rho}{\log\rho}\to1,
\quad\frac{\log((H+1)/(H-1))}{\log\rho}\to0,
\quad H\log\rho\to\infty.
\]

The common-strip anchor, Schur estimate and local polynomial approximation all
have finite geometry-dependent prefactors. Accordingly, for **every fixed**
c_w>4pi there is a fixed common-strip repair with

\[
|r_B[\nu]_j(e)|\le P(B)(e+2)^2
\sum_J\int e^{c_w\sqrt{B(B-E)}}d|\nu_J|(E)
\tag{9.1}
\]

on all sufficiently large B, where P is a fixed polynomial. No estimate with
c_w=4pi itself is asserted. One can keep c_w<13, so the full all-short-cell tail
bound follows after polynomial absorption at sufficiently large B.

Independently, round 9's exact vacuum argument permits any fixed
h<2sqrt(2)pi, with a positive leading exponent ell>h and a sufficiently large
starting a. No zero-margin short-cell theorem at equality is used.

### 9.2 Optimize the energy-sensitive cost

Put A=h/(4pi), y=sqrt(beta), and t=sqrt(kappa/beta). The inequality Phi<0
becomes

\[
y<\frac{h-4\pi t}{c_w\sqrt{1-t^2}},\qquad 0<t<A<1.
\]

Hence its maximum sufficient kappa for fixed h,c_w is

\[
\left(\frac{4\pi}{c_w}\right)^2
\max_{0<t<A}\frac{t^2(A-t)^2}{1-t^2}.
\tag{9.2}
\]

The positive square root has derivative with sign A-2t+t^3. For
A<=1/sqrt(2), this polynomial decreases strictly on [0,A] and changes sign
there. The unique interior critical point is the global maximum.

At the limiting values h->2sqrt(2)pi and c_w->4pi, let t_* be the unique root
in (0,1/sqrt(2)) of

\[
t_*^3-2t_*+1/\sqrt2=0.
\]

Then

\[
\beta_*=t_*^2(1-t_*^2),\qquad
\kappa_{10}=t_*^4(1-t_*^2).
\tag{9.3}
\]

Numerically t_*=0.38126410830491057434... and beta_*=0.12423211612390597788....
Writing z=t_*^2 gives 2z^3-8z^2+8z-1=0; eliminating z yields exactly the
cubic (0.3). The verifier checks its polynomial elimination identity by
coefficient arithmetic and brackets its unique positive root by exact signs.

The weighted source monotonicity constraint is not forgotten in this
optimization. At the critical model point it reduces to 1>A*t, which has a
strict margin. Protection beta>kappa also holds since t<1. They therefore
remain true for nearby fixed admissible h,c_w,beta.

For each fixed kappa strictly below kappa_10, choose fixed rational h below
2sqrt(2)pi, c_w above 4pi (and below 13), and beta close enough to their
limiting choices to make Phi<0 with the source monotonicity and protection
conditions strict. Then choose a fixed common-strip geometry proving (9.1),
a positive-background exponent ell>h, and a sufficiently large K0. This proves
(0.3) with the required quantifier order. The value of K0 and the anchor
geometry need not be uniform as kappa approaches the endpoint.

The cubic is therefore an optimized sufficient-model endpoint. It is **not**
a universal inequality obeyed by all possible torus spectra or all repairs.

## 10. Reproduction, validation and limits

Run with Python's standard library:

```sh
python -B verify_round10.py --verify --replay-prior
python -B verify_round10.py --precision 256 --output verification_256.json --verify
```

Without --verify the chosen numerical certificate is regenerated. Exact
Fraction intervals, integer-square-root enclosures, atanh logarithm series and
Machin pi intervals decide comparisons. Floating output is for display only.
The prior arithmetic library is copied unchanged. The previous package and
its source-bound numerical results are preserved byte for byte.

The 110 comparisons cover fixed ellipse domains, polynomial reconstruction
coefficients, normalized and energy-duality estimates, both pointwise
conversions, the complete weighted repair, source monotonicity, finite gap
error, all-larger-K conditions, all-energy tail tests, and endpoint signs.
They are not a formal verification of the analytic lemmas or a tally of
independently proved theorems. A higher-precision replay is not independent
mathematical review.

The most important points for independent scrutiny are: the reconstruction
(3.4) for the scalar exception; normalization on common energy strips including
the spin-edge endpoint; the uniform-in-t estimate needed before integrating
an arbitrary signed source; the energy duality (5.6)--(5.7); and the local
L2-to-pointwise steps. All are included explicitly rather than inferred from
finite numerical tests.

The smaller prefactor-driven practical bound and the limiting open-family
statement have different auxiliary constants. No single finite tuple is
asserted to realize the limiting cubic root. No spectral data, OPE data,
higher-genus completion, sharp obstruction, or effective all-m query is
computed. All construction conclusions remain conditional on the inherited
canonical/Gram and quadrature premises named at the start.
