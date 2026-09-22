# A weighted shell profile used as a compact seed

Date: 2026-09-23. The proposed small-band correction is a valid exact modular construction under the inherited compact-column premises. Its energy is small on the required remote scale. However, a sharper block identity shows that this energy conclusion was already available from the standard Schur lift, even with the original protected band. The reserve-bounded weighted profile is used as a shell seed, not retained as the complete shell output. No new annular reserve estimate or feasible spectrum is obtained.

This note records the exact signs, ordinary domain, threshold and quantitative comparison. It is an unevaluated alternative seed, not a new feasibility result.

## Definition and exact completion

Use the actual source and attained ordinary-plus-g profile in [weighted rank cost](../output/weighted-rank-cost.md), with
\[
\kappa=1/10,\quad C=a/4,\quad L=\lfloor18a/25\rfloor,
\qquad f=n+r.
\tag{1}
\]
No scalar thermal or angular augmentation is included. The source is the vacuum-only continuous deletion on \(0<E\le a/10\); r is supported in the prescribed shaped shell strictly outside \(\Omega_{a/5}\) and inside \(\Omega_C\). Both are ordinary finite measures and Hilbert numerators. Every ordinary row mass of f is zero, and \(\langle g_C,f\rangle=0\).

Initially take \(B=\beta a\), \(\beta=101/1000\). Let \(\iota:\mathcal H_B\to\mathcal H_C\) be zero extension and \(\rho=\iota^*\) restriction. With the canonical symmetric kernel,
\[
P_C=I+R_C,\quad P_B=\rho P_C\iota,
\qquad d=\rho R_Cf,\quad \eta=P_B^{-1}d,
\quad \boxed{\sigma=f-\iota\eta.}
\tag{2}
\]
The input to d is the entire f on \(\Omega_C\). Replacing it by \(f|_{\Omega_B}\) would discard its moment and g cancellations.

Since \(\rho f=n\), exact compression proves
\[
\boxed{\rho P_C\sigma=n+d-P_B\eta=n.}
\tag{3}
\]
Thus the complete positive-energy ordinary numerator is exactly n on \(\Omega_B\), including the part of that shaped band above the scalar boundary B. Only the seed \(\sigma\) is compactly supported.

The canonical kernel bound makes d ordinary with scalar \(O(\sqrt E)\) behavior at zero; the direct-field cancellation below in fact gives \(O(E)\) for d. The identity \(\eta=d-R_B\eta\) makes \(\eta\), and therefore \(\sigma\), ordinary as well. All nonzero rows have finite reference mass on a fixed band, and \(\int_0^B\sqrt E\,dE/E<\infty\).

The inherited [round-18 spectral identity](../input/source/round-18/analysis.md), (1.1), then applies. Its positive-energy part is \((\sigma+R\sigma)d\omega\), with the separate scalar threshold coefficient \(\mathfrak a(\sigma d\omega)\). This complete canonical function is modular. The continuum numerator alone is not asserted modular after discarding that threshold. The rank term is already included in R and is not a second threshold atom.

## Energy identity and stronger bound

Write \(A=\Omega_C\setminus\Omega_B\) and use block notation
\[
P_C=\begin{pmatrix}P_B&K\\K^*&D\end{pmatrix},\qquad
S=D-K^*P_B^{-1}K>0,\quad w=P_B^{-1}n.
\]
Here r denotes its shell restriction. Since
\(d=(P_B-I)n+Kr\), (2) is exactly
\[
\boxed{\sigma=(w-P_B^{-1}Kr,r).}
\tag{4}
\]
The two terms \((w,0)\) and \((-P_B^{-1}Kr,r)\) are orthogonal in the positive \(P_C\) form. Consequently the seed energy satisfies
\[
\boxed{\mathcal E_C(\sigma):=\langle\sigma,P_C\sigma\rangle
=\langle n,P_B^{-1}n\rangle+\langle r,Sr\rangle
\le\langle n,P_B^{-1}n\rangle+\|P_C\|\|r\|^2.}
\tag{5}
\]
This is the existing [spatial Schur identity](spatial-construction.md), (5). In particular \(\mathcal E_C(\sigma)\ge\langle n,P_B^{-1}n\rangle\): adding this shell seed cannot improve the minimum low-band energy. It can change the spatial output.

The proposed triangle bound is also correct:
\[
\sqrt{\mathcal E_C(\sigma)}
\le\sqrt{\langle f,P_Cf\rangle}
+\sqrt{\langle d,P_B^{-1}d\rangle},
\tag{6}
\]
because \(\langle\iota\eta,P_C\iota\eta\rangle
=\langle d,P_B^{-1}d\rangle\). It is weaker than retaining the block cancellation in (5). These are direct seed energies; none is the inverse-form energy \(\langle f,P_C^{-1}f\rangle\) of the previously prescribed output f.

Let \(S_0=4\pi/\sqrt{10}\) and let \(b_\theta\) be its certified upper relative exponent at \(\theta=18/25\). The certified bounds in [weighted direct field](../output/weighted-direct-field.md) give
\[
b_\theta<-\frac{14724887}{51975000}<-\frac7{25},\qquad
\limsup a^{-1}\log\|r\|\le2\pi+b_\theta,
\quad\limsup a^{-1}\log\|n\|\le S_0.
\tag{7}
\]
The norm bound uses the shaped reserve upper bound \(H\le\operatorname{poly}(a)e^{2\pi a}\) and finite shell reference mass; it does not integrate the scalar reference measure alone through zero. Positivity and the inherited kernel bound give \(\|P_C\|\le L_0(2C)^3\), with \(L_0=2\cdot10^9\), so its norm has no positive exponential rate.

The already proved source-specific energy formula is
\[
\lim a^{-1}\log\sqrt{\langle n,P_B^{-1}n\rangle}
=4\pi M(\kappa,\beta),\quad
M(\kappa,\beta)=\max_{0\le x\le\kappa}
\left[\sqrt x+\sqrt{\beta(\beta-x)}\right].
\tag{8}
\]
For \(\beta=101/1000\), its interior maximum is
\(M=\sqrt{\beta(1+\beta)}=\sqrt{111201/10^6}\).
Equation (5) therefore proves
\[
\limsup a^{-1}\log\sqrt{\mathcal E_C(\sigma)}
\le\max\{4\pi M(\kappa,\beta),2\pi+b_\theta\}
<2\pi-\frac7{25}.
\tag{9}
\]

In fact there is no need to shrink B for this conclusion. Taking the original \(B=a/5\) leaves every support statement valid. Now
\(M=\sqrt{1/10}+\sqrt{1/50}\), and again
\(4\pi M<2\pi-7/25\). Thus (9) holds with exact matching on the larger original protected band as well. This stronger observation uses only (5), not the direct-field estimate below.

## Check of the proposed smaller-band estimate

For completeness, the numerical rate calculation motivating (2) is valid. The row-mass and g equations of f cancel the continued central and rank kernels before output restriction, so \(R_Cf=K_Cf\) for the intact-bracket regular kernel.

On \(\Omega_B\), the shaped observation inequality is
\(\sqrt{e+s}+\sqrt{e-s}\le2\sqrt B\).
Accordingly the parameter-six kernel exponent of weighted direct field scales by \(\sqrt{B/C}\). At \(\beta=101/1000\),
\[
\mu_B<\frac{913}{1440}\sqrt{\frac{101}{250}}
<\frac{913}{1440}\frac{159}{250}<\frac{41}{100}.
\tag{10}
\]
Replacing the original exponent \(16/25\) by \(41/100\) reduces both interpolation terms by \(23/100\); the direct-source term is unchanged and remains smaller. The pointwise bound retains a factor e, and the full shaped-band conversion is
\(\|d\|\le\sqrt{24}B^{3/2}(D_n+D_p+D_r)\)
with the finite constants of that theorem at the new exponent. Therefore
\[
\limsup a^{-1}\log\|d\|<
\chi_B:=\frac{254823469}{51975000}.
\tag{11}
\]
The sharp full-spin inverse rate is
\(\lim B^{-1}\log\|P_B^{-1}\|=8\pi\), under the explicit premises of [inverse rate](../output/inverse-rate.md). It implies only an asymptotic statement here, not a chosen finite coercivity certificate:
\[
\limsup a^{-1}\log\sqrt{\langle d,P_B^{-1}d\rangle}
\le\limsup a^{-1}\log\|d\|+4\pi\beta
<2\pi-\frac1{10}.
\tag{12}
\]
The last comparison follows from \(\pi>157/50\) and the positive exact margin in the replay below. Thus (6) also gives the proposed \(2\pi-1/10\) energy rate. Equation (9) is stronger and requires no such field calculation.

## Remaining output and threshold

The exact annular output is
\[
\boxed{(P_C\sigma)|_A=g+Sr,
\qquad g=K^*P_B^{-1}n.}
\tag{13}
\]
It is not r. In particular the already proved reserve bound, ordinary moments and g equation for \(n+r\) do not automatically transfer to \(n+g+Sr\). Neither an estimate for \(\|Sr/H\|_\infty\) nor the needed cancellation between g and Sr is available. The weighted optimizer was chosen for source moments, not for this Schur output.

Beyond \(\Omega_C\) the output is \(R\sigma\). The inherited exterior energy estimate and (9) give an exponentially small relative tail there, with upper rate below \(-7/25\). This is the familiar energy-to-remote-field implication, not control of the entire annulus A.

The true threshold is also explicit but unmatched. Since every ordinary row mass of f is zero, \(\mathfrak a(f d\omega)=0\). Let \(h_B\) represent the smoothed bounded functional \(u\mapsto\mathfrak a((R_Bu)d\omega)\). Then
\[
\boxed{\mathfrak a(\sigma d\omega)
=-\mathfrak a(d\,d\omega)
+\langle h_B,P_B^{-1}d\rangle.}
\tag{14}
\]
No value or sign of (14) is supplied by the direct g equation. For direct MWK initialization its required correction is 6; for a zero-threshold local repair it is 0. No atomic marker or anchor is silently included in n.

The zero-shell seed \((P_B^{-1}n,0)\) was already an exact low-band repair with energy (8), and its remote relative bound is available once the observing action exceeds that energy rate. Thus the present computation does not establish a new energy-small existence result, and its bound (9) can be worse than that baseline. It only specifies a different seed carrying the weighted r and identifies its unevaluated annular output (13). No provable annular improvement over the low-seed baseline follows from the estimates recorded here.

## Exact comparison and review

The following finite replay checks only the elementary constants used above. It does not certify the inherited inverse or modular-completion premises, nor evaluate the output or threshold.

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
beta=F(101,1000)
chi=F(254823469,51975000)
assert F(159,250)**2 > F(101,250)
assert F(913,1440)*F(159,250) < F(41,100)
assert F(266777719,51975000)-F(23,100) == chi
assert (2-4*beta)*F(157,50)-F(1,10)-chi == F(3589,415800)>0
assert F(14724887,51975000)-F(7,25)==F(171887,51975000)>0
assert beta/(1+beta)<F(1,10)
assert beta*(1+beta)<F(2,5)**2
assert F(1,10)<F(317,1000)**2
assert F(1,50)<F(142,1000)**2
assert (2-4*F(459,1000))*3>F(7,25)
print('PASS: observer exponent, inverse margin and both source-energy comparisons')
PY
```

Two independent full-note reviews passed equations (1)–(14), checking the exact compressed-operator algebra, ordinary completion and separate threshold, stronger Schur energy identity, both protected-band source rates, smaller-band full-field estimate, all physical measures and every embedded rational comparison. No mathematical correction was required. The finite replay, local links, whitespace and control-character checks passed. This artifact is frozen and deliberately retained in work; it establishes no annular positivity or complete feasible spectrum.
