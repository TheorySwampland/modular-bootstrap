# Conjecture D, round 8: normalize the whole threshold row and pay only a half-inverse exterior cost

Date: 17 September 2026.

## 0. Result and scope

Let

\[
a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]

Under the explicitly retained analytic premises below, an enlarged variant of
the same modular-repair construction admits every fixed

\[
\boxed{0<\kappa<\kappa_8,
\qquad \kappa_8=\left(\frac{121}{325\pi\sqrt{49/20}}\right)^2.}
\tag{0.1}
\]

Exact rational sign tests enclose this fixed sufficient endpoint by

\[
\boxed{
0.0057324224599250034989391202<\kappa_8
<0.0057324224599250034989391203.}
\tag{0.2}
\]

A fully checked finite example is

\[
\boxed{\kappa=\frac{573}{100000}=0.00573,
\quad K_0=3100000000,\quad a_0=10^{10}.}
\tag{0.3}
\]

Its numerical parameter conditions persist for every integer K >= K0 with the
same kappa and auxiliary constants. The complete initial relative exterior
error is less than exp(-3000000). Its certified uniform logarithmic upper
bound at a0 is approximately -3146761.985992599.

The explicit kappa is 573/65 = 8.8153846... times the preceding explicit
0.00065. The gap slope of this new family is

\[
\frac{1+\kappa}{12}=\frac{100573}{1200000}
=0.0838108333333\ldots.
\]

The endpoint (0.1) is the endpoint of the fixed sufficient estimate developed
here. It is not an upper impossibility bound, an optimum over all constructions,
or a claim that the endpoint itself is attained. If kappa_* is the attainable
supremum over the mechanism allowing this new anchor, the conclusion is
kappa_* >= kappa_8, not the reverse inequality.

### What changes

* The anchor now uses **all integer input spins |J| <= B**, not only J=0.
  In row J it is supported on [|J|+B, |J|+10^8 B]. Its normalization sums
  the squared threshold row over all these strips.
* The common initial cutoff is B_init=(22/65)^2 a+4.

The low inverse and canonical kernel are unchanged. The first-degree, one
repeated node per initial row, is retained from round 7, as are the tail
moment degree, integer-mass rule and local-stabilization mechanism. The
comparison function remains exp(8.8 sqrt(ae)). This new anchor generally
changes the limiting spectrum. No earlier adopted instance, level or
multiplicity is transferred.

### What is inherited, and what is new

The substantive premises are the canonical continuation and its all-spin
arithmetic bound, positive compression/Gram identity, the round-7 full-space
inverse and scalar-strip normalization estimates, and the prescribed-count
tail quadrature and complete modular-limit framework. This round does not
independently prove those premises. In particular, it inherits rather than
further sharpens the inverse exponents 25.3 and 25.4.

The new proofs concern:

1. An all-input-spin threshold-row normalization and a bound on its **normalized
   low-band evaluation functional**.
2. A half-inverse bound for the exterior output of the low solve, including
   atomic prescribed inputs.
3. Schur and local analytic bounds for the changed, multi-spin anchor.
4. The full arbitrary-input repair with exponent 13, and its propagation through
   the finite initialization and infinite tail.

The exact verifier passes 135 comparisons at both 128-bit and 256-bit
square-root precision. Those are numerical inequality checks in these
analytic arguments, not formal proofs of operators, not independent
verification of every analytic lemma, and not a computed spectrum. The new
normalized functional and exterior estimates should be independently reviewed.

## 1. Primitive objects and precise input versions

Write the symmetric real kernel as Rcal = Q + 12 g tensor g, where

\[
g_j(e)=\mathbf1_{j=0}\sqrt e,
\quad d\omega_0=de/e,
\quad d\omega_j=de/\sqrt{e^2-j^2}\ (j\ne0).
\]

P_B=I+Rcal_B acts on the Hilbert numerator space H_B. T_B is the corresponding
inverse on ordinary finite measures on the **closed** positive-energy band
0<E<=B, |J|<=E. Input atoms at E=|J| and E=B are retained. The scalar
zero-energy atom is separate.

The retained bounds, from round 7, are

\[
P_D\succeq0,\quad \|P_D\|\le L_0D^3,\quad L_0=2\cdot10^9,\quad D\ge2,
\tag{1.1}
\]

and, on B>=B_* = 10^6,

\[
\|P_B^{-1}\|\le e^{25.3B},\qquad
\|T_B\|_{\mathrm{TV}\to\mathrm{TV}},\ \|T_B\|_{c\to c}\le e^{25.4B}.
\tag{1.2}
\]

The threshold functional on ordinary measures is

\[
\mathfrak a(\mu)=\sum_J c_J\int d\mu_J,
\quad c_0=-1,\quad c_J=2d(|J|)\ (J\ne0),\quad |c_J|\le4\sqrt B\ (|J|\le B).
\]

It is not applied to an arbitrary scalar L2(de/e) vector. The column measures
and inverses below are ordinary finite measures, so the functional is defined.

Set D_0=345895983, C_Z=172947960. Retain

\[
|\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}\quad(E\le C),
\tag{1.3}
\]

\[
\sum_j\int_{|j|}^B e\,d\omega_j\le3B^2,\quad
\sum_j\int e^2d\omega_j\le3B^3,\quad
\sum_j\int\sqrt e\,d\omega_j\le3B^2.
\tag{1.4}
\]

The all-spin continued central coefficient is bounded separately; it is never
replaced by a divergent ordinary denominator sum. The input-space scalar
endpoint factors in the higher kernel remain in all integrals.

### Source ledger

The entire round-7 package is preserved in inputs/round7/, including rounds
4--6. Its analysis was read in full. The current general-input threshold
formula was also reread through GitHub:

* research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md,
  Git blob 545c5c5ba49aa144f0eb9aaffffaace2f7556026, GA3--GA4.

Other primitive versions are bound in the inherited ledger:

* global-inverse-constants.md: a97d926fa304eea10732d4c815cfd02d9cd8b92a;
* vacuum-global-constants.md: 9e9a032f643b18b2c855ce2e6b0264484a99ee10;
* completion-global-constants.md: 111577955fcf268a7d854c50058894b93e9a5ee7;
* counterexample TeX: 5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d.

Version hashes identify premises, not formal verification of their content.
The elementary Chebyshev identity used below was checked at NIST DLMF 18.5.1,
https://dlmf.nist.gov/18.5 . Its approximation consequences follow by Cauchy's
estimate, with the Legendre norm and derivative arguments recorded in the
included preceding notes. No new sharp approximation theorem is imported.

## 2. A threshold anchor containing every possible low input spin

The actual threshold row is independent of the eventual anchor choice:

\[
\zeta_B(E,J)=c_J-\mathfrak a\!\left(T_B[
\mathcal R_{\le B,(E,J)}d\omega]\right).
\tag{2.1}
\]

Set M=10^8 and, for every integer |J|<=B, define the high strip

\[
\mathcal A_{B,J}=[|J|+B,\ |J|+MB].
\]

All these strips are outside the low band, up to the single scalar endpoint
E=B. All seeds are absolutely continuous, so that point has zero measure.
Including |J|=B is intentional: a closed-band target can contain its edge atom.
The high strips are bounded away from each spin threshold, so their reference
weights are finite.

Define

\[
\boxed{I_B^{\mathrm{all}}=
\sum_{|J|\le B}\int_{\mathcal A_{B,J}}\zeta_B(E,J)^2d\omega_J(E),
\qquad
\psi_{B,J}^{\mathrm{num}}(E)=
\mathbf1_{\mathcal A_{B,J}}(E)\frac{\zeta_B(E,J)}{I_B^{\mathrm{all}}}.}
\tag{2.2}
\]

Write psi_B=psi_B^num d omega and

\[
v_B=T_B[(\mathcal R\psi_B)_{\le B}d\omega],\qquad
\theta_B=\psi_B-v_B.
\tag{2.3}
\]

The scalar term in (2.2) is exactly the round-7 scalar-strip integral. Thus

\[
I_B^{\mathrm{all}}\ge I_B^{\mathrm{scalar}}\ge e^{-25.5B}>0,
\qquad A_\psi:=\|\psi_B\|_{\mathcal H}= (I_B^{\mathrm{all}})^{-1/2}.
\tag{2.4}
\]

This lower bound is inherited from round 7. No new numerical normalization
value has been computed.

The usual column identity, boundedness and Fubini give exactly

\[
[\theta_B+(\mathcal R\theta_B)d\omega]_{\le B}=0,
\quad
\mathfrak a(\theta_B)=\sum_J\int\zeta_B\,d\psi_{B,J}=1.
\tag{2.5}
\]

The anchor is continuous, signed, supported below (M+1)B, and introduces no
atoms. The repair sigma=T_B nu-a(T_B nu)theta_B has the prescribed low output,
zero scalar threshold change, and unchanged vacuum as before.

The key new quantity is not a bound on a(T_B nu) alone, but the ratio

\[
\frac{|\mathfrak a(T_B\nu)|}{\sqrt{I_B^{\mathrm{all}}}}.
\]

## 3. Control the normalized threshold functional directly

Since T_B(I+Rcal_low)=I on ordinary measures,

\[
T_B\nu=\nu-T_B[(\mathcal R\nu)_{\le B}d\omega].
\]

Applying the bounded threshold functional and passing it through the finite
column integral proves

\[
\boxed{\mathfrak a(T_B\nu)=\sum_{|J|\le B}\int\zeta_B(E,J)\,d\nu_J(E).}
\tag{3.1}
\]

This includes low-band atoms. It is not a Hilbert representation of the
unbounded scalar constant functional.

We now prove, uniformly on the entire closed low band,

\[
\boxed{\sup_{0<E\le B,\ |J|\le E}
\frac{|\zeta_B(E,J)|}{\sqrt{I_B^{\mathrm{all}}}}
\le e^{12.85B}.}
\tag{3.2}
\]

Together, (3.1)--(3.2) imply

\[
\boxed{|\mathfrak a(T_B\nu)|A_\psi
\le e^{12.85B}\|\nu\|_{\mathrm{TV}}.}
\tag{3.3}
\]

### 3.1 Uniform analytic bound for all input spins

Fix J, m=|J|<=B, and set E=m+Bz. The threshold row has the structure

\[
\zeta_B(m+Bz,J)=A_J(z)+\mathbf1_{J=0}c_B\sqrt z.
\]

Only A_J is asserted to be entire in energy. The exceptional scalar term is
retained exactly; no branch analyticity through z=0 is assumed.

Use the round-7 observation interval [1,M], square-root interval [1,H] with
H=10000, and Bernstein parameter rho=21/20. The extrapolation factor to [0,1]
is A_*=(H+1)/(H-1)=10001/9999. On this ellipse,

\[
4\pi\max|\operatorname{Im}\sqrt z|<3066,
\qquad \max|z|<100060000.
\]

For real low output e and any physical output spin, symmetry and the two
input chiral factors Bz and Bz+2m give the intact-bracket estimate

\[
|Q^{(\ge1)}_{jJ}(e,m+Bz)|\le2\cdot10^{10}Be\,e^{3066B}.
\]

Indeed the squared argument bound is
8 pi^2 B e (|z|+2)/d^2; sum it using zeta(2)<5/3. The continued central
term is at most 4 C_Z |jJ| <=4 C_Z Be and is zero for scalar output. Hence
the full analytic column is bounded by 3*10^10 B e exp(3066B), retaining the
factor e at the scalar output endpoint. Its threshold-weighted measure norm
is at most 4*10^11 B^4 exp(3066B). Apply (1.2) and include c_J to obtain

\[
\boxed{\sup_{\mathcal E}|A_J|\le e^{3094B}=:\mathcal M_B.}
\tag{3.4}
\]

Every bound is uniform in |J|<=B. Polynomial absorptions are verified at
B_*=10^6 and extended by elementary derivatives.

### 3.2 Observation norm and exact scalar elimination

Let F_J(s)=zeta_B(m+Bs^2,J), 1<=s<=H. Since

\[
d\omega_J\ge\frac{2Bs}{m+Bs^2}ds
\ge\frac{2s}{1+s^2}ds\ge\frac1H ds,
\]

its norm delta_J satisfies

\[
\delta_J=\|F_J\|_{L^2(ds)}\le100\sqrt{I_B^{\mathrm{all}}}.
\tag{3.5}
\]

Approximate A_J by a degree-N energy polynomial p_N. Write
q_N(s)=p_N(s^2)+c_B s for J=0, or just p_N(s^2) otherwise. Put n=N+1.
The elementary polynomial estimates give

\[
\|q_N\|_2\le\delta_J+4000\mathcal M_B\rho^{-N},\quad
\|q_N\|_\infty\le n\|q_N\|_2,\quad
\|q_N'\|_\infty\le n^3\|q_N\|_\infty.
\]

The polynomial identity

\[
(s\partial_s-1)q_N(s)=r_N(s^2),\qquad
r_N(z)=(2z\partial_z-1)p_N(z)
\]

removes the scalar rank term. The degree of r_N in energy is N, so
extrapolation costs A_*^N, not A_*^(2N). Its high-interval supremum is at
most (H+1)n^4||q_N||_2. The reconstruction identity

\[
p_N(z)=-r_N(0)+\frac{\sqrt z}{2}
\int_0^z\frac{r_N(v)-r_N(0)}{v^{3/2}}\,dv
\]

is polynomial term by term and gives ||p_N||_[0,1]<=3n^3||r_N||_[0,1].
Recover c_B from q_N(1)-p_N(1). Including the target approximation error,

\[
\sup_{[0,1]}|\zeta_B(m+Bz,J)|
\le60007 n^7 A_*^N\delta_J+
10^9 n^7\mathcal M_B(A_*/\rho)^N.
\]

Divide by sqrt(I), use (2.4) and (3.5), and take N=ceil(64000B),
n<=64001B. The normalized bound is

\[
10^7 n^7 A_*^N+
10^9 n^7 e^{-[64000\log(\rho/A_*)-3094-12.75]B}.
\tag{3.6}
\]

The error rate exceeds 3.02. The signal rate is
64000 log(A_*)=12.800000042... . With the displayed polynomial factors,
(3.6) is at most exp(12.85B) for every B>=B_*. This proves (3.2), including
input spin-edge atoms, upper-band atoms and scalar E approaching zero.

This argument does not obtain a generic half-inverse threshold estimate from
Schur positivity. It uses the **new normalization containing every row being
extrapolated**. A scalar-only normalization would not justify (3.5) for J!=0.

### 3.3 Direct numerator on the high strips

A degree-ceil(64000B) approximation on the same real interval, without low
extrapolation, has error relative to sqrt(I) exponentially small because
64000 log(rho)-3094-12.75>0. Equations (3.5) and the polynomial supremum bound
give

\[
\boxed{\sup_{J,E\in\mathcal A_{B,J}}|\zeta_B(E,J)|
\le10^7B\sqrt{I_B^{\mathrm{all}}}.}
\tag{3.7}
\]

Thus, after multiplication by t=a(T_B nu), the entire direct anchor term is
bounded by 10^7 B exp(12.85B)||nu||TV. There is no extra factor I^(-1/2)
left to pay after using the normalized threshold estimate.

## 4. Schur control of the multi-spin anchor, including pointwise output

Let C_s=(M+1)B. On every high strip E>=m+B>=2m, so d omega_J<=2dE/E.
Each strip has reference mass at most 2 log M<40. There are at most 3B rows,
and hence

\[
\|\psi_B\|_{\mathrm{TV}}\le\sqrt{120B}\,A_\psi,
\qquad \|\psi_B\|_c\le44B A_\psi.
\tag{4.1}
\]

The Schur identity applies to theta=(-v,psi) in H_(C_s):

\[
0\le\langle\theta,P_{C_s}\theta\rangle
=\langle\psi,P_{\mathrm{high}}\psi\rangle
-\langle h_B,P_B^{-1}h_B\rangle
\le L_0 C_s^3 A_\psi^2,
\tag{4.2}
\]

where h_B=(Rcal psi)_low. For D>=C_s, zero extension and positivity imply

\[
\|P_D\theta\|\le L_0(C_sD)^{3/2} A_\psi.
\]

On [e,e+1], e>B, in any physical spin row, choose D=max(C_s,e+1).
There theta's direct numerator is psi, not the low v. Subtract psi in L2
and use d omega_j>=dE/(e+1). Since D<=C_s(e+2),

\[
\|\mathcal R\theta\|_{L^2([e,e+1],dE)}
\le[1+L_0C_s^3](e+2)^2 A_\psi.
\tag{4.3}
\]

This is not yet a pointwise bound. A parameter-2 ellipse over [e,e+1]
has |Im sqrt(z +/- j)|^2<=5/16, including an output spin edge. The complex
kernel there obeys

\[
|\mathcal R_{jJ}(z,E)|\le D_0(1+\log C_s)
\sqrt{(e+2)E}\,e^{4\pi\sqrt{C_s}}.
\tag{4.4}
\]

For the approximation remainder only, the general (not scalar-only) real
column estimate and (4.1) give

\[
\|h_Bd\omega\|_c\le10^{18}B^4 A_\psi\le e^{0.01B}A_\psi.
\]

One may use 1+log(C_s)<=sqrt(B) on B>=B_* in this estimate. Thus

\[
\|v\|_c\le e^{25.41B}A_\psi,\quad
\|\theta\|_c\le e^{25.42B}A_\psi,\quad
\int\sqrt E\,d|\theta|\le e^{25.43B}A_\psi.
\]

Equations (4.4) and 4 pi sqrt(C_s)<=4 pi sqrt((M+1)/B_*) B imply the
local complex bound sqrt(e+2) exp(152B) A_psi. Truncate at degree
ceil(300B). Its remainder has rate 300 log2-152>55. The unit-interval
polynomial L2-to-sup estimate, applied to (4.3), now proves

\[
\boxed{|(\mathcal R\theta_B)_j(e)|
\le10^{37}B^4(e+2)^2 A_\psi,
\quad e>B,\quad |j|\le e.}
\tag{4.5}
\]

The constant follows from 301 L_0(M+1)^3+302<10^37. Thus the larger number
of seed spin rows is included in the rough norms and all constants. It is
not silently treated as a scalar anchor. Direct density jumps at high-strip
endpoints do not affect this analytic approximation: Rcal theta is analytic
there, and the direct seed was subtracted only in L2.

## 5. A half-inverse bound for the exterior of the low solve

This second new observation is independent of anchor normalization.
Let nu be any ordinary signed low-band measure, including atoms. Set

\[
h=(\mathcal R\nu)_{\le B}\in\mathcal H_B,
\quad f=P_B^{-1}h,
\quad w=T_B\nu=\nu-fd\omega.
\tag{5.1}
\]

The real kernel/weight transfer gives
||h||_H<=2D_0 B^3||nu||TV. The positive energy of f satisfies

\[
\langle f,P_Bf\rangle=\langle h,P_B^{-1}h\rangle
\le e^{25.3B}\|h\|^2.
\tag{5.2}
\]

Extend f by zero. For D>B, positivity implies

\[
\|P_D f\|\le\sqrt{L_0D^3}\,e^{12.65B}\|h\|.
\]

Observe [e,e+1] in any physical row, e>B, and take D=e+1. There f vanishes
as a direct numerator, so P_D f=Rcal(f d omega). Hence

\[
\|\mathcal R(fd\omega)\|_{L^2([e,e+1],dE)}
\le10^{14}B^3(e+2)^2 e^{12.65B}\|\nu\|_{\mathrm{TV}}.
\tag{5.3}
\]

The constant uses 2 D_0 sqrt(L_0)<10^14. This is a true half-inverse loss
because the positive energy involves one inverse and then a square root.

For the local approximation remainder only, ||f||_H<=e^{25.3B}||h|| and
Cauchy--Schwarz imply

\[
\int\sqrt E|f(E)|d\omega\le4D_0B^4e^{25.3B}\|\nu\|_{\mathrm{TV}}.
\]

Using the unit-interval complex kernel bound with input cutoff B gives
sqrt(e+2) exp(26B)||nu||TV. Approximate with degree ceil(100B); the
remainder rate 100 log2-26 exceeds 43. Combining with (5.3),

\[
|\mathcal R(fd\omega)_j(e)|
\le10^{17}B^4(e+2)^2 e^{12.65B}\|\nu\|_{\mathrm{TV}}.
\]

Add the real raw kernel bound for Rcal nu to obtain

\[
\boxed{|(\mathcal Rw)_j(e)|
\le10^{18}B^4(e+2)^2e^{12.65B}\|\nu\|_{\mathrm{TV}}.}
\tag{5.4}
\]

The input nu itself was never regarded as an L2 function. Only its smoothed
column h is in the Hilbert space. This is why atomic low changes are included.

## 6. The complete arbitrary-input repair costs exp(13 B)

At e>B the complete output is

\[
r_B[\nu]=\mathcal Rw-
\mathfrak a(w)\mathcal R\theta_B-
\mathfrak a(w)\psi_B^{\mathrm{num}}.
\tag{6.1}
\]

Use (5.4), (3.3), (4.5) and (3.7), respectively. The three bounds have
coefficients 10^18 B^4 exp(12.65B), 10^37 B^4 exp(12.85B), and
10^7 B exp(12.85B), with the last harmlessly enlarged by (e+2)^2.
Since 10^38 B^4 <= exp(0.15B) on B>=B_*,

\[
\boxed{|r_B[\nu]_j(e)|
\le(e+2)^2e^{13B}\|\nu\|_{\mathrm{TV}},
\quad e>B,\quad |j|\le e.}
\tag{6.2}
\]

This is the full repair, valid without vanishing moments. It uses TV, not the
larger threshold-weighted norm. The direct anchor begins at B in the scalar
row; no old 2B thermal bonus is retained.

For comparison, the previous independent bounds paid 25.4 for the low solve
and 12.75 for inverse normalization. The current argument does not improve
these two bounds separately. It controls their correlated normalized
functional directly and controls the low solve's exterior by its energy.

The low-gap source, including theta atoms, has TV at most
3301 a b^2 exp(4 pi sqrt(ab)). Absorb 3301 b^2 <= exp(0.1b) to obtain

\[
\boxed{|q_j^{\mathrm{ref}}(e)-q_j^{\mathrm{vac}}(e)|
\le a(e+2)^2 e^{4\pi\sqrt{ab}+13.1b}.}
\tag{6.3}
\]

## 7. Initial signed rows and their one repeated node

Retain

\[
H_a(e)=e^{h\sqrt{ae}},\quad h=44/5,
\quad q^{(1)}\ge c_0(e^2-j^2)e^{8.85\sqrt{ae}},\quad c_0=81/31250.
\tag{7.1}
\]

The positive-background proof and its spin-edge factor are unchanged. Fix
before the final kappa

\[
0<\kappa\le\bar\kappa=0.00575,
\quad R_0=12/5,\quad R=49/20,\quad T=R_0b,\quad U=Rb,\quad W=U+1.
\tag{7.2}
\]

The new reference exponent satisfies the uniform comparisons

\[
h\sqrt{R_0}-4\pi-13.1\sqrt{\bar\kappa}>1/20,
\quad h-2\pi>5/2,
\tag{7.3}
\]

\[
\frac{4\pi+13.1\sqrt{\bar\kappa}}{\sqrt R}<8.7,
\quad2\pi\sqrt{1+1/(RB_*)}<8.7,
\quad4\pi+13.1\sqrt{\bar\kappa}<4\pi\sqrt R.
\tag{7.4}
\]

With the finite tests

\[
\frac52\sqrt{aT}>\log(2048aT),\qquad
\frac1{20}\sqrt{ab}>\log(4a(T+2)^2),
\tag{7.5}
\]

both ratios decrease for e>=T, giving |q_ref-q^(1)|<=H/2 uniformly in spin.
The full multi-spin direct anchor is included in this statement.

Ordinary weight integration through W gives

\[
\|q^{\mathrm{ref}}-q^{(1)}\|_{\mathrm{TV},\le W}
\le1548aW^3e^{8.7x},\qquad x=\sqrt{aU},
\tag{7.6}
\]

and, for all initial mass-matching residuals,

\[
\boxed{\sum_j\|\nu_j\|_{\mathrm{TV}}
\le6626aW^3 e^{4\pi\sqrt{aW}}.}
\tag{7.7}
\]

There is no extra row-count factor: these estimates already sum over all rows.
They replace only the continuum; retained theta atoms may be harmlessly counted
in an upper bound but are not subtracted.

### 7.1 Positivity of affine moments, not positivity of the whole density

Each initial row is [max(b,|j|),V], V in [U,U+1], with degree k=1. Use
xi=sqrt(E-|j|) and its upper fraction 1-t, t=4/5, only in the proof of a positive
integral. The minimum whole-cell xi-length is sqrt((R-R0)b). The exact vacuum
action, uniformly in all spins, has the lower coefficient

\[
s_0=\frac{999}{1000}2\pi
\min_{m\in\{1/R,R_0/R\}}
\{t\sqrt{1-m}+\sqrt{2m+t^2(1-m)}\}
=9.532430483\ldots.
\]

The smaller value is at m=R0/R. For spins below b the action decreases up to
b; above b it is concave, so two endpoint checks control the entire spin range.
This reasoning is inherited from the previous one-node proof and does not
rely on finite spin sampling. The integral prefactor satisfies
(2 pi^2/9)t(1-t)(R-R0)>1/100.

For any nonzero nonnegative affine p, with S_+ its maximum on that upper part,

\[
\mathcal L(p)\ge S_+\left[
\frac\kappa{800}e^{s_0x}
-1548aW^3e^{8.7x+\chi}\right],
\quad\chi=\log\frac{1+\sqrt{4/5}}{1-\sqrt{4/5}}.
\tag{7.8}
\]

A sufficient finite condition is

\[
(s_0-8.7)x>
\log(309600/\kappa)+\log a+3\log W+3\log2+\chi.
\tag{7.9}
\]

The margin s0-8.7 exceeds 0.83. Endpoint density on [U,U+1] is positive and
its integrated mass increases by more than one, as checked using (7.1), (7.5)
and U>T.

Use the original ceiling rule for the positive integer cell mass M_j and its
unique endpoint V_j. Define

\[
\bar\xi_j=M_j^{-1}\int\sqrt{E-|j|}\,d\mu_j(E),\qquad
\mathcal Q_j=M_j\delta_{(|j|+\bar\xi_j^2,j)}.
\tag{7.10}
\]

Strict positivity of the two affine endpoint distances proves that the signed
barycenter lies strictly inside the xi-cell. The atom has a positive integer
multiplicity and exactly matches mass and the first xi moment. No higher initial
moments are claimed. Actual masses, ceilings and coordinates remain unevaluated.

## 8. Complete initial error and the new endpoint

For a common cutoff B>W, (6.2) and (7.7) give

\[
\boxed{\mathfrak E_{\mathrm{init}}\le
6626aW^3(B+2)^2
\exp\{4\pi\sqrt{aW}+13B-h\sqrt{aB}\}.}
\tag{8.1}
\]

The exterior maximum is at e=B since (e+2)^2 exp(-h sqrt(ae)) decreases when
h sqrt(aB)>4. No uncomputed moment residual or individual anchor component is
omitted.

Write B=u^2a+4. Its leading rate is

\[
\Phi(\kappa,u)=4\pi\sqrt{R\kappa}+13u^2-hu.
\tag{8.2}
\]

At fixed kappa this quadratic is minimized exactly at

\[
\boxed{u=h/26=22/65.}
\tag{8.3}
\]

The protecting-cutoff condition holds throughout (7.2). Since
hu-13u^2=484/325, Phi<0 is equivalent to (0.1). This is an exact optimization
in u for this fixed bound, not a global optimization of anchor strips,
propagation or R. All other asymptotic margins are strict throughout the
preselected envelope.

For each fixed kappa below (0.1), constant and logarithmic finite losses are
overcome at sufficiently large a. This does not supply a K0 uniform in kappa
as kappa tends to zero or its endpoint.

### 8.1 A fully finite example

At (0.3) the scales are

\[
\begin{gathered}
b=57300000,\quad T=137520000,\quad U=140385000,\quad k_{\rm init}=1,\\
B_{\rm init}=\frac{193600000676}{169},\qquad
\#\{\text{initial rows}\}=275040001.
\end{gathered}
\]

Every repair band is above B_*=10^6. Also b<a/100, W<a/64, U<a and B_init>W.
The all-spin anchor at the first repair has support bounded above by
(M+1)B_init, approximately 1.15*10^17. This is analytically finite but not a
claim of computational practicality.

Put delta=sqrt(R kappa). Square-root concavity gives the complete uniform bound

\[
\boxed{\log\mathfrak E_{\mathrm{init}}
\le a\Phi+52+\frac{2\pi}{\delta}
+\log\{6626aW^3(B+2)^2\}.}
\tag{8.4}
\]

The shifts W=U+1 and B=u^2a+4 are both included. There is no high-degree floor
loss in this initialization. At a0 its upper endpoint is approximately
-3146761.985992599. A separate, tighter evaluation of the direct finite formula
(8.1) gives approximately -3146813.985992648. Both imply the stated
exp(-3000000) bound.

Under a -> r a, r>=1, the negative linear term scales by r and the logarithmic
prefactor grows by at most 6 log r. The verifier checks -a0 Phi>6. Thus (8.4)
persists for every larger a. The reference, affine-positivity and two tail
logarithmic growth coefficients are respectively 2,3,4,6,12; all corresponding
positive linear coefficients exceed these values at a0. Domains and endpoint
positivity also persist.

## 9. The changed anchor's complete infinite tail

A new anchor needs a new tail completion bound. It cannot borrow the earlier
scalar-anchor estimate without proof.

For a single tail cell with vanishing xi moments through degree k>=1, set

\[
\epsilon=\|\nu\|_{\mathrm{TV}}\sqrt B\,2^{-k},\qquad
\mu=[(\mathcal R\nu)d\omega]_{\le B}.
\]

Mass cancellation gives a(nu)=0; the first scalar xi moment removes the rank
term from the raw analytic bound. The usual fixed ellipse gives

\[
|(\mathcal R\nu)_j(e)|\le128\epsilon\sqrt e\,e^{5\sqrt e},
\qquad \|\mu\|_{\mathrm{TV}}\le384\epsilon B^2e^{5\sqrt B}.
\tag{9.1}
\]

There is a useful exact identity, valid for this changed repair too:

\[
\boxed{r_B[\nu]=\mathcal R\nu-r_B[\mu]\quad(e>B).}
\tag{9.2}
\]

Indeed T nu=nu-T mu and a(T nu)=-a(T mu). Substituting into the full repair
formula proves (9.2), including the complete direct anchor term and its signs.

Apply (6.2) to mu. After dividing by H, all exterior maxima occur at B, and

\[
384B^2(B+2)^2\le\sqrt B\,e^{0.1B},\qquad
128+e^{13.1B}\le e^{14B}
\]

on B>=B_*. Since h sqrt(a)>5, this gives

\[
\boxed{\text{relative tail error}\le
\|\nu\|_{\mathrm{TV}}B\,e^{14B}2^{-k}.}
\tag{9.3}
\]

For S=a+L, the unchanged invariant bounds the source by exp(14S), the original
least-front tail cutoff obeys B<=2S, and B<=exp(S). Therefore

\[
\text{relative tail error}\le e^{43S}2^{-k}.
\tag{9.4}
\]

The retained K_*=1500000 gives k>=1500000 S. With log2>1/2, its negative rate
exceeds 749957 S, easily ensuring (1/64)(2+L)^(-4). The old shell count sums
this to at most 9/128<1/8.

The positive-background and signed-tail estimates are unchanged, but their
finite lower-end tests are checked at the new tuple:

\[
\frac1{40}\sqrt{aT}>\log60000000+6\log[3000002(a+T)],
\]

\[
8.85\sqrt{aT}>\log640000000+\log(T+1)+11\log[3000002(a+T)].
\tag{9.5}
\]

Their derivative arguments cover every L>=T, including new spin rows. Together
with the reference half-budget and the initial budget below 1/8, the invariant
closes with 1/2+1/8+9/128<1.

A later cutoff need protect only already inserted endpoints, not the support
of an earlier continuous anchor. The multi-spin high strips introduce no atoms
at their endpoints. Thus the local-stabilization, least-front exhaustion,
positive integer weights and complete modular-limit reasoning continue under
the named premises. The polynomial (e+2)^2 is harmless in every positive
thermal norm; the controlling H still grows only exponentially in sqrt(e).
The retained theta atoms give the same two-sided gap squeeze.

## 10. Reproduction, review and limitations

Run with Python's standard library only:

```sh
python -B verify_round8.py --verify --replay-prior
python -B verify_round8.py --precision 256 --output verification_256.json --verify
```

Without --verify a certificate is regenerated. All comparisons use exact
Fraction intervals. Square roots use dyadic integer-square-root enclosures;
logarithms use a power-of-two-reduced atanh series with a positive tail;
pi uses Machin's identity and alternating-series remainders. Decimal displays
do not decide inequalities. Endpoints are enclosed by rational signs of a
strictly increasing rate function.

The 135 checks include the all-spin analytic prefactors, normalized functional,
both pointwise conversions, full three-term repair, finite parameters, endpoint
root signs, all-larger-a conditions and all-L tail monotonicity. They do not
replace the analytic proofs with a finite sample of spins or matrix eigenvalues.

The preceding round-7, round-6, round-5 and round-4 arithmetic certificates were
replayed successfully (189,197,146,121 checks respectively), without changing
any inherited file. Replaying is not independent proof of their analytic
claims. The included preservation and SHA-256 manifests bind the dependencies
and new outputs.

The main new argument requiring independent scrutiny is the normalized
threshold functional: every low row must be represented in I_all, the scalar
square-root term must be eliminated exactly, and the resulting estimate must
include the closed-band edge inputs. The half-inverse output argument must be
applied to the smoothed column h, not an atomic target directly. The local
L2-to-pointwise steps and all anchor components have been retained explicitly.

No actual source moment, mass ceiling, node coordinate, spectrum, sharp upper
obstruction, or all-m effective query has been computed. There are more than
275 million initial rows in the displayed tuple, and the multi-spin anchor is
very large. This is a larger conditional analytic family, not a runtime or
numerical-spectrum achievement. No repository write or adoption change was made.
