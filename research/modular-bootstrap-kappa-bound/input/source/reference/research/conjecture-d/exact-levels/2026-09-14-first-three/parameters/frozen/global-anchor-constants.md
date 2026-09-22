# A uniform explicit threshold-anchor normalization and cost

Date: 2026-09-13. Status: **proved uniform estimates**, with the canonical
kernel, positive compression, and all-spin-bound analytical dependencies
specified in `global-inverse-constants.md`. No individual spinning central
coefficient or numerical anchor has been evaluated here. The existing
`B=1/2` computation in `scalar-inverse.md` remains unchanged.

For every real `B>=2`, the actual anchor in the imported review satisfies

\[
 I_B\ge e^{-256010B},\qquad
 \|\theta_B\|_c+\int\sqrt E\,d|\theta_B|
 +\sup_{2B\le E\le3B}\left|\frac{\zeta_B(E,0)}{I_B}\right|
 \le e^{321000B}.
\tag{GA1}
\]

The direct remote scalar numerator is explicitly included in this sum.
The bound does not depend on `a`. In applications with `B=b=kappa a`,
the exponent is therefore linear in `b`, with no hidden `a`-dependent
constant. The underlying anchor is a signed absolutely continuous seed,
not a positive spectrum.

## 1. Exact objects and dependencies

Use the ordinary measure space `M_B`, Hilbert space `H_B`, endpoint
weights, threshold weights, and `R=Q+12 g tensor g` of
`../../../conjectures/conjecture-d-review.tex`. The threshold functional is
`a(mu)=sum_J c_J int d mu_J`, with `c_0=-1` and `c_J=2d(|J|)` otherwise.
In particular `|a(mu)|<=||mu||_c`. It is applied to ordinary finite
measures, never to an unrestricted scalar `L2(de/e)` vector.

Write `T_B=(P_B^M)^(-1)`. The proved global estimates we use are

\[
 \|T_B\|_{c\to c},\ \|T_B\|_{\mathrm{TV}\to\mathrm{TV}}
 \le e^{51100B},\quad
 D=345895983,\quad
 W(B)=\sum_j\int_{|j|}^B\sqrt e\,d\omega_j\le3B^2,
\tag{GA2}
\]

and `sum_j int e d omega_j<=3B^2`. These are full-space theorems in
`global-inverse-constants.md`; its only new arithmetic input is the reviewed
`C_Z=172947960` bound from `central-route-b.md`. The scalar-input central
coefficient is exactly zero. The entire intact higher bracket is the one
proved in `kernel-effectivity.md`.

For any compact physical seed point define exactly

\[
 \zeta_B(E,J)=c_J-\mathfrak a\!left(
 T_B[R_{\le B,(E,J)}d\omega]\right).
\tag{GA3}
\]

The inverse acts on the complete closed measure band, including any input
edge or upper-endpoint atoms. At zero scalar energy, the induced column
vanishes. The scalar zero-energy atom itself is not in the measure band.

## 2. A numerical complex-disk bound for the extended scalar row

Give `sqrt(Bz^2)` the rank-term branch `sqrt(B)z`. Let

\[
 \mu_B(z)=R_{\le B,(Bz^2,0)}d\omega,\qquad
 F_B(z)=-1-\mathfrak a(T_B\mu_B(z)).
\tag{GA4}
\]

These are entire functions, respectively with values in the complexified
ordinary measure space and in the scalars. The assertion is quantitative:
on `|z|<=1000`, the higher-bracket majorant used in (GI10)–(GI11) gives

\[
 |Q_{j0}(e,Bz^2)|\le320000320 B e\,e^{12650B}
 \qquad(|j|\le e\le B).
\tag{GA5}
\]

It follows by symmetry from the scalar-output estimate; no central term
is present. Its factor `e` makes the scalar ordinary measure integrable.
On every bounded `z` disk the same argument gives a normally convergent
measure-valued Taylor series. The scalar rank column contributes ordinary
weighted variation exactly at most `24B|z|`, using
`int_0^B sqrt(e) de/e=2sqrt(B)`.

Since `|c_j|<=4sqrt(B)` on the low band, (GA5) yields

\[
 \begin{split}
 \|\mu_B(z)\|_c
 &\le3840003840 B^{7/2}e^{12650B}+24000B\\
 &\le4000000000B^4e^{12650B}\le e^{12670B}.
 \end{split}
\tag{GA6}
\]

For the last inequality use `4000000000<e^23`, `23<=11.5B`, and
`4 log B<=2B`. The complex extension of the inverse bound has the same
constant: its proof uses the complex Hilbert norm and absolute variation
throughout. Alternatively the real-valued proof extends directly to
complex input by the same integral majorants.

Equation (GA2) now gives the convenient uniform disk estimate

\[
 \sup_{|z|\le1000}|F_B(z)|
 \le1+e^{63770B}\le e^{64000B},\qquad F_B(0)=-1.
\tag{GA7}
\]

For positive real `z`, this is the canonical row
`F_B(z)=zeta_B(Bz^2,0)`. The rank branch merely specifies its entire
extension; it is not an added scalar atom or a changed canonical
normalization.

## 3. Lower and upper bounds on the actual normalization

Put `I=[sqrt(2),sqrt(3)]` and
`delta=||F_B||_(L2(I))`. The imported propagation lemma, whose radius
and constant are respectively 1000 and 14, implies

\[
 1=|F_B(0)|\le14 e^{(128000/3)B}\delta^{1/3}.
\]

The row is real on the physical interval. Hence its squared anchor
normalization obeys

\[
 \begin{split}
 I_B&=\int_{2B}^{3B}\zeta_B(E,0)^2\frac{dE}{E}
     =2\int_{\sqrt2}^{\sqrt3}\frac{F_B(x)^2}{x}dx\\
 &\ge\frac2{\sqrt3}\delta^2
 >14^{-6}e^{-256000B}\ge e^{-256010B}>0.
 \end{split}
\tag{GA8}
\]

Indeed `14^6<e^16`, `16<=8B`, so even exponent `256008` is enough.
The slight rounding in (GA8) will simplify the costs below. The disk
estimate also gives `I_B<=log(3/2)e^(128000B)<e^(128000B)`.
The interval in (GA8) is an analytical exponential enclosure for the
**actual** normalization, not a finite quadrature approximation to it.

## 4. Individual anchor costs

Define the same anchor as the imported review:

\[
 \begin{split}
 d\psi_B(E,J)&=\mathbf1_{J=0}\mathbf1_{[2B,3B]}(E)
       \frac{\zeta_B(E,0)}{I_B}\frac{dE}{E},\\
 v_B&=T_B[(R\psi_B)_{\le B}d\omega],\qquad
 \theta_B=\psi_B-v_B.
 \end{split}
\tag{GA9}
\]

Cauchy–Schwarz, `log(3/2)<1`, and (GA8) give

\[
 \|\psi_B\|_{\mathrm{TV}}=\|\psi_B\|_c
 \le I_B^{-1/2}\le e^{128005B}.
\tag{GA10}
\]

The input to `R psi_B` is scalar and real, so the complete physical kernel
has the sharper estimate `|R_(j0)(e,E)|<=63sqrt(eE)` from the higher
constant 51 and scalar rank coefficient 12. Consequently

\[
 \begin{split}
 \|(R\psi_B)_{\le B}d\omega\|_c
 &\le63\sqrt{3B}\,(4\sqrt B)W(B)\|\psi_B\|_{\mathrm{TV}}\\
 &\le756\sqrt3 B^3\|\psi_B\|_{\mathrm{TV}}
 <1500B^3\|\psi_B\|_{\mathrm{TV}}.
 \end{split}
\tag{GA11}
\]

Since `1500<e^8` and `3 log B<=1.5B`, the factor `1500B^3` is at most
`exp(6B)`. Combining (GA2), (GA10), and (GA11) gives

\[
 \|v_B\|_c\le e^{179111B},\qquad
 \|\theta_B\|_c\le e^{179112B}.
\tag{GA12}
\]

The second bound uses `2<=e^B`. The support of `theta_B` lies below `3B`;
since `sqrt(3B)<=e^B` for `B>=2`,

\[
 \int\sqrt E\,d|\theta_B|\le e^{179113B}.
\tag{GA13}
\]

Finally (GA7) and (GA8) give the direct remote **numerator** bound

\[
 \sup_{2B\le E\le3B}\left|\frac{\zeta_B(E,0)}{I_B}\right|
 \le e^{320010B}.
\tag{GA14}
\]

Its ordinary density is this numerator divided by `E`, as in (GA9).
The three terms in (GA1) are bounded by `3exp(320010B)`, which is at most
`exp(320011B)` since `3<e^B`. Thus the announced `321000` is sufficient.

The inverse preserves singular parts and the column in (GA11) is
absolutely continuous, so `theta_B` has no atoms. Bounded integration and
Fubini in the measure norm give the exact identities

\[
 \mathfrak a(\theta_B)=\int\zeta_B\,d\psi_B=1,\qquad
 [\theta_B+(R\theta_B)d\omega]_{\le B}=0.
\tag{GA15}
\]

They do not follow from a numerical residual. In particular the first
identity changes the separate scalar threshold, not an ordinary scalar
zero-energy density.

## 5. Full anchor exterior, including its direct remote term

For every physical output `(e,j)` with `e>B`, the support bound and (GI5)
with compact input cutoff `3B` imply

\[
 |(R\theta_B)_j(e)|
 \le3DB\sqrt e\int\sqrt E\,d|\theta_B|
 \le\sqrt e\,e^{179124B}.
\tag{GA16}
\]

Here `3D<e^21`, `log B<=B/2`, and `21<=10.5B` give `3DB<=e^(11B)`.
The full positive-energy exterior of `C(theta_B)` is its direct scalar
remote numerator from (GA14) plus (GA16). Since `e>B>=2`, it obeys

\[
 |q_{\mathscr C(\theta_B),j}(e)|
 \le\sqrt e\,e^{320011B}\le\sqrt e\,e^{321000B}.
\tag{GA17}
\]

This estimate retains the entire direct density on `[2B,3B]`; it is not an
estimate only on `R theta_B`. The completion has threshold one by (GA15).

## 6. Immediate low-gap cancellation corollary

This corollary is useful before any moment cancellation is invoked. For
any ordinary signed measure `nu` in the closed band, set

\[
 \sigma_0=T_B\nu,\qquad
 \sigma=\sigma_0-\mathfrak a(\sigma_0)\theta_B.
\tag{GA18}
\]

Then the complete low positive-energy output is exactly `nu`, its
threshold is zero, and `sigma` preserves the singular part of `nu`.
Thus taking the entire negative low baseline removes its theta atoms as
well as its continuum. This statement by itself establishes no exterior
positivity.

Equations (GA2), (GA12), and (GA13) give

\[
 \|\sigma\|_c\le e^{230213B}\|\nu\|_c,\qquad
 \int\sqrt E\,d|\sigma|\le e^{230214B}\|\nu\|_c.
\tag{GA19}
\]

The second uses `sqrt(B)<=e^B` for `sigma_0`; in both estimates the sum
of two terms costs at most `exp(B)`. On `e>B`, the direct remote term is
bounded by `exp(371110B)||nu||_c`. The induced part is bounded by
`sqrt(e)exp(230225B)||nu||_c` using the same real-kernel estimate as
(GA16). The **full** exterior therefore has the concrete bound

\[
 |q_{\mathscr C(\sigma),j}(e)|
 \le\sqrt e\,e^{371111B}\|\nu\|_c
 \le\sqrt e\,e^{372000B}\|\nu\|_c.
\tag{GA20}
\]

No moment vanishing, smoothness, or absence of input atoms is assumed in
this corollary. A final reference-cost constant must still bound the
actual `||nu||_c`, including the signed low vacuum continuum and theta
atoms. The tail-cell completion uses its additional moment estimates;
(GA20) is not offered as a substitute for those essential small errors.

## 7. Reproduction and precise effectivity limit

```sh
python3 notes/research/conjecture-d/construction/src/anchor_global_certificate.py
```

The standard-library script writes `certificates/anchor-global.json` and
checks the finite arithmetic margins with exact rationals, recording the
analytical source hashes. It does not output an anchor coefficient table.
The mathematical definition and uniform nonzero normalization are now
explicit. To compute a particular spinning-band anchor to arbitrary
precision, the canonical central-value point evaluator is still a
prerequisite for the previously proved finite-band solve algorithm. None
of `kappa`, `K0`, or a spectrum is certified by this note alone.
