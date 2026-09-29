# Delayed correction inside an actual vacuum fiber

## Status

The freedom left by finitely many observations persists inside an instantiated vacuum-feasible family. At \(a=30\), gap \(b=6\), and thermal anchor \(s=1/2\), the construction below gives two positive real measures \(\mu^+,\mu^-\) with:

* The same prescribed integer prefix through energy \(24\), including the unit gap atom.
* Exact full S-crossing at all 146 samples of the certified [prefix witness](../prefix-numerics/README.md).
* Identical thermal value, strictly below the canonical cap \(M=M_{30,6,2}(0)\).
* A common strictly positive infinite scalar tail and convergence at every positive temperature.
* A crossing-residual difference at \(7i/4\) larger than \(10^{-615}\), despite agreement at every old sample.

For every frozen cutoff \(H\ge4100\), at least one of these candidates cannot be corrected at \(7i/4\) by any signed tail change supported above \(H\) with thermal total variation at most \(2M\). In particular, replacing its existing positive high-energy tail by another positive tail while keeping the full cap and its core through \(H\) is impossible. The positive infinite tail prevents this from being merely an append-only obstruction for a finite source.

The actual interval computation gives a residual difference approximately \(1.43025\times10^{-539}\); the weaker displayed lower bound suffices. The obstruction is inside the actual 146-row vacuum fiber, unlike a pair whose common old values are arbitrary. It remains a fixed-stage result. We do not assert integer multiplicities above \(24\), a failure of every integer-prefix selection scheme, an all-stage family with controlled perturbation scale, or full modularity of either source.

## Certified source

Use the exact measure \(\mu_0\), integer prefix \(I\), and positive reserve from [prefix-numerics](../prefix-numerics/README.md#exact-construction). They are defined by analytic linear systems, with Arb enclosures verifying positivity and invertibility. The source has \(a=30\), \(b=6\), support at energies at most \(120\), and

\[
P_{\mu_0}(1/2)<M,
\qquad
1<M<1.1\times10^{164}.
\tag{1}
\]

Let \(z_i=x_i+iy_i\), \(Sz_i=x'_i+iy'_i\), \(1\le i\le146\), be the exact rational [sample manifest](../prefix-numerics/pin20-sample.json), and set

\[
\begin{aligned}
k_i(E,J)&=\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ)
-\sqrt{y'_i}e^{-2\pi y'_iE}\cos(2\pi x'_iJ),\\
\lambda_i&=\exp\!\left(-{60\pi\over\min(y_i,y'_i)}\right).
\end{aligned}
\tag{2}
\]

All measures used here are parity symmetric; the imaginary parts of the full crossing equations vanish. Thus these real rows retain the full complex equations at the specified points.

Write the reserve as \(\sum_j v_j C_j\omega_j\), where \(v_j>0\), \(C_j\) is the source's positive Cardy scaling, and \(\omega_j\) is a unit scalar atom or the half-weighted pair of opposite integer spins. Every reserve energy exceeds \(24\). Let

\[
B_{ij}=\lambda_i C_j\int k_i\,d\omega_j,
\qquad
t_j={C_jP_{\omega_j}(1/2)\over M},
\qquad
h_0={M-P_{\mu_0}(1/2)\over M}>0.
\tag{3}
\]

The matrix

\[
T=\begin{pmatrix}B&0\\t^T&1\end{pmatrix}
\tag{4}
\]

is invertible. Its certificate supplies the conservative normalized right-hand-side radius

\[
r_0=6.84\times10^{-59}.
\tag{5}
\]

For every perturbation vector of infinity norm at most \(r_0\), solving through \(T\) changes the reserve coefficients and unused cap while leaving at least half of every \(v_j\) and half of \(h_0\). The other original weights and the integer prefix remain fixed. These are the exact coordinate conventions used below; \(r_0\) is not an unscaled physical residual radius.

## Null packet in the vacuum fiber

Here is the embedding mechanism. Let \(\xi\) be a finite signed parity-symmetric measure with integer spins and pure support \(E\ge|J|\), supported above \(24\), with total variation at most one, satisfying

\[
\int k_i\,d\xi=0\quad(1\le i\le146),
\qquad
P_\xi(1/2)=0.
\tag{6}
\]

Its Jordan pieces \(\xi^+,\xi^-\) have the same old crossing vector and the same thermal value. Let \(\chi\ge0\) be any common parity-symmetric measure with integer spins and pure support, supported above \(24\), of total mass at most one and with finite old moments. Put

\[
\zeta^\pm=\xi^\pm+\chi,
\qquad
a_i=\lambda_i\int k_i\,d\zeta^+
=\lambda_i\int k_i\,d\zeta^-,
\qquad
q={P_{\zeta^+}(1/2)\over M}
={P_{\zeta^-}(1/2)\over M}.
\tag{7}
\]

Choose

\[
\tau=10^{-60},
\qquad
\binom{\delta v}{\delta h}
=-\tau T^{-1}\binom{a}{q}.
\tag{8}
\]

Every sample height and inverted height lies in \([1/2,2]\), and \(0<\lambda_i\le1\). Consequently

\[
|a_i|\le2(\sqrt{y_i}+\sqrt{y'_i})
\le4\sqrt2<6,
\qquad
0\le q\le2/M<2.
\tag{9}
\]

Thus the augmented right-hand-side perturbation has norm below \(6\tau<r_0\). The two exact candidates

\[
\boxed{\mu^\pm=\mu_0+\tau\zeta^\pm
+\sum_j\delta v_j C_j\omega_j}
\tag{10}
\]

are positive: added packets are positive, and the reserve coefficients stay at least half their original positive values. Their old crossing changes are

\[
\tau a+B\delta v=0.
\tag{11}
\]

They therefore retain the prescribed vacuum equations, not just agreement with each other. The last row of (8) gives

\[
{P_{\mu^\pm}(1/2)\over M}+h_0+\delta h=1,
\qquad h_0+\delta h\ge h_0/2>0.
\tag{12}
\]

The candidates have equal thermal values and obey the same strict cap. All corrections occur above \(24\), so their integer prefix and gap pin stay unchanged. Finally,

\[
\boxed{\mu^+-\mu^-=\tau\xi.}
\tag{13}
\]

No positive density in a scalar band is assumed. The Jordan pieces are added positively, and the existing finite reserve performs a common compensating adjustment. This avoids subtracting atomic mass from a seed with no atom at the desired location.

## Explicit scalar packet

Form the set of distinct exact rational heights

\[
\mathcal H=\{1/2\}\cup\{y_i,y'_i:1\le i\le146\}.
\tag{14}
\]

Direct exact arithmetic on the manifest gives

\[
|\mathcal H|=183,\quad
\min\mathcal H=1/2,\quad
\min(\mathcal H\setminus\{1/2\})=7/8,\quad
\max\mathcal H=2.
\tag{15}
\]

Neither \(7/4\) nor \(4/7\) is in \(\mathcal H\). Define

\[
\begin{aligned}
P(q)&=\prod_{u\in\mathcal H}(q-e^{-2\pi u})
=\sum_{\ell=0}^{183}p_\ell q^\ell,\\
L&=\sum_{\ell=0}^{183}|p_\ell|
=\prod_{u\in\mathcal H}(1+e^{-2\pi u})<2^{183},\\
\xi&={1\over L}\sum_{\ell=0}^{183}p_\ell\delta_{(120+\ell,0)}.
\end{aligned}
\tag{16}
\]

The equality defining \(L\) holds because the coefficients of a polynomial with positive roots alternate in sign. The packet has total variation one, scalar pure support in \([120,303]\), and transform

\[
P_\xi(v)={e^{-240\pi v}\over L}P(e^{-2\pi v}).
\tag{17}
\]

Every old height, inverted height, and the anchor temperature \(1/2\) is a root. Hence (6) holds exactly, including the full off-axis rows: a scalar has no angular phase.

Use the common positive infinite tail

\[
\chi=\sum_{m=1}^\infty2^{-m}\delta_{(303+m,0)},
\qquad
P_\chi(v)={e^{-608\pi v}\over2-e^{-2\pi v}}\quad(v>0).
\tag{18}
\]

It has total mass one, positive mass above every finite cutoff, and finite transform at every positive temperature. Formula (10), with (16) and (18), is therefore an exact explicit definition of both candidates. Their only infinite part is their identical scalar tail \(\tau\chi\); all remaining support lies below or at \(303\). Local finiteness and every-temperature convergence follow immediately. The weights above \(24\) remain positive real weights.

## New observation

At \(z_*=7i/4\), write \(t_*=7/4\), \(q_*=e^{-8\pi/7}\), and \(Q_*=e^{-7\pi/2}\). Every root except the anchor root is below \(q_*\), while the anchor root \(e^{-\pi}\) is above it. Thus \(P(q_*)<0\). The elementary bounds

\[
e^{-\pi}-q_*>{1\over100},
\qquad
q_*-e^{-7\pi/4}>{1\over50}
\tag{19}
\]

give

\[
|P(q_*)|>{1\over100}\,50^{-182},
\qquad
|P(Q_*)|<1.
\tag{20}
\]

The ratio of the absolute direct crossing term to the absolute inverted term of \(\xi\) is

\[
t_*e^{-2\pi(t_*-t_*^{-1})120}
{|P(Q_*)|\over|P(q_*)|}
<200e^{-112}<{1\over2}.
\tag{21}
\]

For the first bound, use \(2\pi(t_*-t_*^{-1})=33\pi/14>7\) and \(\log50<4\): the exponential estimate is \(e^{-840+182\cdot4}=e^{-112}\). The inverted term therefore cannot cancel. Writing \(K_*\xi\) for the signed primary crossing contribution at \(z_*\),

\[
|K_*\xi|
>{e^{-960\pi/7}\over2\sqrt{t_*}L}\,{50^{-182}\over100}
>{1\over6}10^{-366}e^{-960\pi/7}
>10^{-555}.
\tag{22}
\]

Here \(2\sqrt{t_*}<3\), \(L<2^{183}\), and \(e^{-960\pi/7}>10^{-188}\). The final bound deliberately loses precision. By (13), the fixed vacuum and common reserve cancel in the difference, and

\[
\boxed{|R_{30,\mu^+}(z_*)-R_{30,\mu^-}(z_*)|
=\tau|K_*\xi|>10^{-615}.}
\tag{23}
\]

The exact old crossing constraints and exact common cap thus leave a definite new-observation ambiguity inside a verified vacuum-feasible positive family.

## Delayed tail replacement

For a signed measure \(\eta\) supported on \(E>H\), at the new point \(z_*\), purity and the thermal cap norm give

\[
\begin{aligned}
\|\eta\|_{1/2}&=\int e^{-\pi E}\,d|\eta|,\\
|K_*\eta|&\le B_*e^{-\pi H/7}\|\eta\|_{1/2},
\qquad
B_*=\sqrt{7/4}+\sqrt{4/7}<3.
\end{aligned}
\tag{24}
\]

This bound allows all integer spins; imaginary-axis phases are one. Its exponential rate is \(2\pi(4/7-1/2)=\pi/7\).

At least one of the two candidates, denoted \(\mu^\circ\), has

\[
|R_{30,\mu^\circ}(z_*)|>{1\over2}10^{-615}.
\tag{25}
\]

Every signed correction \(\eta\) above \(H\) that restores its new equation must therefore obey

\[
\boxed{\|\eta\|_{1/2}
>{10^{-615}\over2B_*}e^{\pi H/7}.}
\tag{26}
\]

At \(H=4100\), interval evaluation of this conservative lower bound gives more than \(3.2800\times10^{183}\), whereas

\[
2M<2.2\times10^{164}.
\tag{27}
\]

Hence (26) exceeds \(2M\) for every \(H\ge4100\). If the old and proposed new positive spectra both obey the cap and agree on \(E\le H\), their signed difference is supported above \(H\) and has thermal total variation at most \(2M\). Such a replacement cannot restore the new equation for \(\mu^\circ\), even before requiring the replacement to preserve all old equations. Both candidates have a nonzero removable tail at every cutoff; the obstruction includes tail replacement and redistribution.

This establishes the obstruction for at least one member of the explicit pair without claiming that both individually require this correction cost. Equivalently, the new-residual difference requires more than \(4M\) of signed tail norm at this cutoff, which also excludes simultaneous corrections of norm at most \(2M\) for both candidates.

## Scope

The construction strengthens the arbitrary-old-value family in [observation schedule](../prefix-extension/schedule.md): old observations now equal the prescribed vacuum targets, and both candidates obey the same canonical thermal cap with the same nontrivial integer prefix. No hypothetical positive continuous seed is used.

Its cutoff statement concerns freezing a positive real core. Above \(24\), that core need not have integer weights. It is not a counterexample to the all-stage integer hierarchy or to a method that chooses and revises prefixes using additional information. Likewise, the fixed amplitude \(10^{-60}\) comes from one 146-row reserve. If the number of old observations grows, a corresponding family of verified reserves and control of their allowable amplitudes would still be needed. The present result supplies no uniform bound on that dependence.

## Verification

[certify_vacuum_fiber.py](certify_vacuum_fiber.py) first replays the entire original prefix certificate at 2,048-bit precision in a temporary directory. It then checks the exact rational height set, the canonical-cap and reserve-radius bounds, all inequalities used for the packet, the interval value of its new residual, and the delayed-correction lower bound. It writes [vacuum-fiber-certificate.json](vacuum-fiber-certificate.json), recording hashes of the original source and support artifacts and of the new verifier. It does not substitute numerical midpoints for the exact weights defined by (8) and (10).

From the repository root:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/observation-geometry/certify_vacuum_fiber.py
```

For an independent higher-precision replay preserving the canonical JSON, add `--precision 2304 --output /tmp/modular-vacuum-fiber-review.json`.

The initial replay passed on 2026-09-29. An independent reviewer audited the full manuscript and successfully replayed the verifier at 2,304-bit precision. The review checked the augmented reserve correction, the distinction between the pair's common thermal value and the seed's thermal value, the scalar polynomial and infinite-tail identities, the residual bound, and the factor of two in the single-candidate correction cost. The support and parity premises of the reusable embedding statement were made explicit; no mathematical issue remained.
