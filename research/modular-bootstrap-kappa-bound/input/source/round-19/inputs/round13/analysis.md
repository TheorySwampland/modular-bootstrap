# Conjecture D, round 13: use the exact critical vacuum exponent

Date: 17 September 2026.

## 0. Result and its limits

Let
\[
a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]
Under the inherited canonical-kernel, all-spin arithmetic, positive-compression,
quantitative-inverse, and signed prescribed-count quadrature premises, the
following finite tuple satisfies the numerical conditions proved here:
\[
\boxed{\kappa=0.090169943749,\quad a_0=10^{16},\quad
K_0=3100000000000000.}
\tag{0.1}
\]
Every integer K >= K0 is covered at the same fixed auxiliary parameters.
The complete gap-opening relative error is less than exp(-21000).

**No larger asymptotic endpoint is proved.** The strongest inherited open-family
endpoint remains
\[
\kappa_*^{\mathrm{cert}}=(5\sqrt5-11)/2
 =0.0901699437494742410229341718\ldots.
\]
The new explicit value is below it by approximately 4.74241022934e-13.
At the fixed geometry of this round, the scalar rate's first zero is
\[
0.090169943749175352244719000655\ldots.
\tag{0.2}
\]
The finite point, fixed-geometry root, and unchanged asymptotic endpoint are
three different quantities. In particular, an increase of the explicit point
does not establish a larger lower bound on the attainable supremum than the
open-family statement already established conditionally in round 11.

The substantive new lemma is that the comparison can use **exactly 2 pi**, the
critical vacuum action exponent, if it includes a polynomial factor. A weighted
moment argument replaces the previous requirement of a strictly smaller
exponential rate. This eliminates the huge lower energy imposed previously by
comparing the action at opposite endpoints of a cell. The new a0 is 20000 times
smaller than round 12's sufficient a0, despite the closer finite kappa.
This comparison is not a minimum-central-charge theorem or an overall runtime
claim: the anchor in the present round extends considerably farther.

The exact-rational verifier checks 124 inequalities at 128- and 256-bit square-root
precision. These are arithmetic checks within the written conditional argument,
not a proof-assistant verification and not independent proof of the inherited
operator theorems. No moment, integer ceiling, node, or actual spectrum has been
computed. No repository file or adopted instance has been changed.

## 1. Source ledger and the inherited construction

The full preceding package is preserved byte-for-byte in `inputs/kappa_round12/`.
The preceding note was read in full with Files. Its exact arithmetic certificate
and the embedded earlier certificates are replayed by `--replay-prior`.

Current GitHub reads in this round include the following parts of
`notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, blob
`5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`:

- The canonical cosine/Kloosterman numerator (source lines 970--1005).
- The physical scalar refinement and induced measure (1000--1075).
- The Gram identity and its dense Laplace-test argument (3460--3900).
- The exact vacuum factorization and original lower bound (2395--2475).

The primitive real-kernel, ordinary-measure transfer, inverse, vacuum and
quadrature versions are those identified in the preserved prior source ledger.
The exact vacuum factorization is also present in the preceding round-11 input.
The hyperbolic and Chebyshev definitions were cross-checked with NIST DLMF
4.28 and 18.5. Only their elementary consequences are used here.

As before,
\[
\mathcal R=Q+12g\otimes g,\quad g_j(e)=\mathbf1_{j=0}\sqrt e,
\quad d\omega_0=de/e,\quad d\omega_j=de/\sqrt{e^2-j^2}.
\]
The scalar zero atom is a separate object. All ordinary low measure domains
include upper-endpoint and nonzero-spin-edge atoms. Atomic targets are smoothed
by the kernel before entering a Hilbert-space argument.

The protected domain is unchanged:
\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\}.
\]
Its row endpoints are
\[
\tau_J=B+J^2/(4B),\quad |J|\le2B,
\qquad \{E\le B\}\subset\Omega_B\subset\{E\le2B\}.
\]
The inherited shaped inverse bounds, obtained by compression and then inversion,
are
\[
P_{\Omega_B}\succeq e^{-50.6B}I,\qquad
\|T_{\Omega_B}\|_{\mathrm{TV}\to\mathrm{TV}},\ \|T_{\Omega_B}\|_{c\to c}
\le e^{50.8B}\quad(B\ge10^6).
\tag{1.1}
\]
They are **not** improved in this round. We retain the all-short-cell scheme,
with fronts initially max(b,|j|), least-front selection, widths in [1/2,1],
B_cell=L+2, and k(L)=ceil(64(a+L)).

## 2. An exact critical-action vacuum lower bound

The exact denominator-one vacuum numerator is
\[
q^{(1)}_{a,j}(e)=2D_a(e+j)D_a(e-j),\qquad
D_a(t)=\cosh(2\pi\sqrt{at})-\cosh(2\pi\sqrt{(a-2)t}).
\tag{2.1}
\]
Take a >= 2 and t >= 0. Put
\[
\alpha=2\pi\sqrt{at},\quad \beta=2\pi\sqrt{(a-2)t},
\quad u=\alpha-\beta,\quad v=\alpha+\beta.
\]
Both u,v are nonnegative, and
\[
D_a(t)=\tfrac12e^\alpha(1-e^{-u})(1-e^{-v}),\quad
uv=8\pi^2t,\quad u+v=4\pi\sqrt{at}.
\]
For every nonnegative x, e^x >= 1+x implies
\[
1-e^{-x}\ge x/(1+x).
\]
Thus
\[
D_a(t)\ge
\frac{4\pi^2t}{1+4\pi\sqrt{at}+8\pi^2t}\,e^{2\pi\sqrt{at}}.
\tag{2.2}
\]
Use 2 sqrt(at) <= a+t and pi < 22/7. The denominator is at most
1+7a+87t, which is at most 100(a+1)(t+1). Since 4 pi^2/100 > 1/4,
\[
\boxed{D_a(t)\ge\frac{t}{4(a+1)(t+1)}e^{2\pi\sqrt{at}}.}
\tag{2.3}
\]
The statement includes t=0. Multiplication in (2.1) gives
\[
\boxed{q^{(1)}_{a,j}(e)\ge
\frac{e^2-j^2}{8(a+1)^2(e+1)^2}
\exp\{2\pi\sqrt a\,\mathcal S(e,j)\}.}
\tag{2.4}
\]
Here (e+j+1)(e-j+1) <= (e+1)^2 was used in the safe direction.

Unlike previous lower bounds with exponent ell < 2 pi, (2.4) has the exact
critical exponent. It pays only polynomial factors. The spin-edge zero is
retained, so no pointwise positivity of an arbitrary repaired density exactly
at the edge is claimed.

## 3. A weighted moment inequality removes the action-increment loss

Let p >= 0 be a nonzero polynomial on a compact xi interval I in [0,infinity).
Let w(xi) be positive and increasing there. Normalize the measure p(xi) dxi to
a probability measure. For any increasing function f,
\[
\operatorname{Cov}(f,w)
=\tfrac12\iint(f(x)-f(y))(w(x)-w(y))\,d\sigma(x)d\sigma(y)\ge0.
\]
Using f(xi)=xi^2 proves
\[
\frac{\int\xi^2wp}{\int wp}\ge\frac{\int\xi^2p}{\int p}.
\tag{3.1}
\]
No monotonicity of p is needed. Its nonnegativity makes the base measure positive.

The inherited elementary polynomial inequality, for degree at most k, n=k+1,
and interval length d, is
\[
\int\xi^2p\ge\frac{3d^2}{4096n^6}\int p.
\]
Combining it with (3.1) gives the useful new form
\[
\boxed{\int\xi^2w(\xi)p(\xi)\,d\xi
\ge\frac{3d^2}{4096n^6}\int w(\xi)p(\xi)\,d\xi.}
\tag{3.2}
\]
The rapidly varying vacuum exponential can stay **inside both integrals**.
There is no need to replace it by its minimum in the positive term and its
maximum in the negative term.

### 3.1 The critical polynomially weakened comparison

Fix
\[
\boxed{\varepsilon=\frac1{2^{20}66^6},\qquad
H_{a,j}(e)=\frac{\varepsilon}{(a+e+1)^{10}}
\exp\{2\pi\sqrt a\,\mathcal S(e,j)\}.}
\tag{3.3}
\]
Its exponential rate is exactly 2 pi, not an a-dependent rate approaching it.
It is smaller by a specified polynomial factor than the critical exponential.
For each fixed a it is still thermally integrable. Also
q1+H <= 3 exp(4 pi sqrt(ae)), as required by the source estimates.

Suppose |q-q1| <= H on the unprocessed continuum. On a short cell [L,V],
L >= 1, |j|=m <= L, and 1/2 <= V-L <= 1, put
\[
\xi=\sqrt{E-m},\quad S=a+L+1,\quad
w(\xi)=\exp\{2\pi\sqrt a[\xi+\sqrt{\xi^2+2m}]\}.
\]
This w increases for every m, including m=0 and a new-spin opening.
For a >= 2 and k=ceil(64(a+L)), n=k+1 <= 66S. Equation (2.4) and the exact
ordinary xi-density give
\[
\frac{d\mu^\xi}{d\xi}\ge w(\xi)
\left[\frac{\sqrt L\,\xi^2}{4(a+1)^2(L+2)^2}
-\frac{2\varepsilon}{\sqrt L S^{10}}\right].
\tag{3.4}
\]
The interval length satisfies d >= 1/(4 sqrt(L+1)). Applying (3.2), the positive
coefficient in the functional is at least
\[
\frac{3\sqrt L}{262144(a+1)^2(L+2)^2(L+1)n^6}
\ge\frac3{524288\,66^6\sqrt L S^{10}}
=\frac{6\varepsilon}{\sqrt L S^{10}}.
\]
Here sqrt(L)/(L+1) >= 1/(2 sqrt(L)), a+1 <= S and L+2 <= S were used.
After subtracting the error term,
\[
\boxed{\mathcal L(p)\ge
\frac{4\varepsilon}{\sqrt L S^{10}}\int_I w(\xi)p(\xi)d\xi>0.}
\tag{3.5}
\]
This is strict positivity on every nonzero nonnegative degree-k polynomial,
including at a spin opening, without any positive gap ell-h between two
exponential rates. The old lower bound L of order (ell-h)^(-2) has disappeared.

### 3.2 Prescribed-count reserve and endpoints

The old variation inequality is Var(p) <= 8n^4 d^(-1) int p. Hence
\[
\boxed{\beta_{a,L}\ge
\frac{\varepsilon e^{2\pi\sqrt a\mathcal S(L,j)}}
{8\,66^4(L+1)(a+L+1)^{14}}.}
\tag{3.6}
\]
A sufficient condition for beta > k+1/2 is
\[
2\pi\sqrt{2ab}>
\log(8\,66^5/\varepsilon)+\log(b+1)+15\log(a+b+1).
\tag{3.7}
\]
Its difference increases for every L >= b if
pi sqrt(2aL) > 16: its derivative is bounded below by
[pi sqrt(2aL)-16]/L. Thus (3.7) is an all-energy test, not a grid test.

On the movable endpoint half-interval, E^2-j^2 >= L. From (2.4),(3.3),
q1/H >= L S^6/(8 epsilon), which is greater than two in our domain.
Consequently the ordinary energy density is at least
\[
\frac{\sqrt L}{16S^4}\,e^{2\pi\sqrt a\mathcal S(L,j)}.
\]
Its half-interval mass exceeds one if
\[
2\pi\sqrt{2ab}+\tfrac12\log b-4\log(a+b+1)-\log32>0.
\tag{3.8}
\]
Both tests and their monotonicity conditions are checked at the finite tuple.
They preserve the original integer-mass endpoint and prescribed-count
quadrature mechanism. No exact ceiling is computed.

## 4. Requantify propagation for a closer finite kappa

This section uses the same shaped-propagation proof as rounds 11--12, but
**changes the finite high-strip geometry**, so its constants and normalization
are rechecked rather than transferred by substitution.

Use fixed parameters
\[
H_g=10^{20},\quad M=10^{40},\quad\rho=1000001/1000000,
\quad A_0=(H_g+1)/(H_g-1),
\]
\[
G_0=628318216558929,\quad
n_0=628318530718197486117,\quad\bar n=900000000000000000000,
\]
\[
\boxed{q=12.56637061438>4\pi.}
\tag{4.1}
\]
The new anchor uses [tau_J,M tau_J] in every |J| <= 2B row. It is defined by
the threshold row of the same shaped inverse, normalized by the sum of its
squared high-strip norms. The exact low-output and unit-threshold identities
are unchanged in form. A boundary at |J|=2B carries no anchor atom.

On the chosen ellipse, the maximal imaginary square-root regime and
\[
2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho)<G_0,\qquad |z|<2M
\]
are checked exactly. For s_J=sqrt(tau_J/B) in [1,sqrt(2)], a safe analytic
kernel bound is 10^44 B e exp(G0 B s_J), with the scalar e factor retained.
Its weighted low column is bounded by 10^46 B^4 exp(G0 B s_J). Thus the entire
analytic part of the threshold row has bound exp(G0 B s_J+54B); the
Q_f-normalized output part has bound exp(G0 B s_J+28B). Both are the same
additive exponential rates as before, with new and explicitly bounded
polynomial coefficients.

The scalar square-root term is kept exact. With N_J=ceil(n0 sqrt(B tau_J)) and
n_J=N_J+1 <= nbar B, the right-endpoint reconstruction in the inherited proof
now has coefficients
\[
2\cdot10^{20}n_J^4 A(t)^{N_J}\Delta
+5\cdot10^{36}n_J^4\mathcal M[A(t)/\rho]^{N_J}.
\tag{4.2}
\]
Indeed the high-interval approximation remainder in L2 has coefficient
2e16, the polynomial derivative reconstruction costs at most (Hg+1)n^4,
and the target remainder coefficient is below 2000002.

### 4.1 New normalization and normalized output bounds

The scalar value at zero is -1. Before normalizing, (4.2) at zero proves
\[
I_{\Omega_B}\ge
[H_g(4\cdot10^{20})^2(\bar n B)^8 A_0^{2\lceil n_0B\rceil}]^{-1}
\ge e^{-25.2B}.
\tag{4.3}
\]
The scalar reconstruction, normalized-threshold and energy-evaluation tail
rates are strictly positive. The check includes their full polynomial factors
at B*=10^6 and their derivative continuation. The normalized target rate is
\[
\frac{2n_0}{\sqrt{M-1}}
=12.56637061436394972234\ldots<q.
\]
The resulting convenient coefficient bounds are
\[
\frac{|\zeta_\Omega(E,J)|}{\sqrt I}
\le10^{120}B^4e^{q\sqrt{B^2-BE+J^2/4}},
\]
\[
|(\mathcal R f)_J(E)|\le10^{185}B^6
e^{q\sqrt{B^2-BE+J^2/4}}\sqrt{Q_f}.
\tag{4.4}
\]
The high observation constants are sqrt(Hg)=1e10 for the normalized threshold
and 2e75 B^(3/2) for the energy norm. The same-interval direct-numerator bound
is 1e32 B sqrt(I). These replace, rather than silently reuse, smaller-M
constants.

### 4.2 Full exterior output and the enlarged support

Each high strip has reference mass below 100. There are at most 5B rows, so
||psi||TV <= 23 sqrt(B) I^(-1/2) and ||psi||c <= 140B I^(-1/2).
For the anchor's local analytic approximation the input support is contained
in 2MB. Its rough low column has coefficient 1e40 B^4; the local complex
exponential rate can be 1800000000000000000 B. A proof truncation of degree
ceil(3000000000000000000 B) suppresses the remainder.
The Schur energy bound and a separate polynomial L2-to-sup step consequently give
\[
|(\mathcal R\theta)_j(e)|\le10^{150}B^4(e+2)^2 I^{-1/2}
\quad((e,j)\notin\Omega_B).
\]
For the low solve's exterior the embedding remains max(2B,e+1), not merely
e+1. The unchanged local energy estimate contributes 1e8 B times sqrt(Q_f).
After the energy-duality step its bound has coefficient at most 1e195 B^7.
The threshold times induced-anchor coefficient is 1e270 B^8 and the direct
coefficient is 1e152 B^5. All are included in
\[
\boxed{|r_{\Omega_B}[\nu]_j(e)|\le
10^{280}B^{10}(e+2)^2
\sum_J\int_{\Omega_B}e^{q\sqrt{B^2-BE+J^2/4}}d|\nu_J|(E).}
\tag{4.5}
\]
It holds for arbitrary ordinary finite low measures, including atoms.
There is no vanishing-moment hypothesis here.
The arithmetic absorption 10^280 B^10 <= exp((13-q)B) for all B>=B* gives
\[
|r_{\Omega_B}[\nu]_j(e)|\le(e+2)^2e^{13B}\|\nu\|_{\rm TV}.
\tag{4.6}
\]
This uniform theorem is proved for the new anchor and will be used below.
The large proof truncation degrees are not spectral moment degrees.

## 5. Gap opening with the new critical comparison

Use the full unwanted low source nu_b=-(mu_base)|_{0<E<=b}, including all low
theta atoms, and take B>b. The weighted source maximization from round 11
applies: the sum of the vacuum action and repair weight is maximized at
(E,J)=(b,0), under the sufficient inequalities
\[
16\pi^2a(B-b)>q^2Bb,\qquad
16\pi^2aB(B-b)>q^2b^3.
\tag{5.1}
\]
Both are checked; the first implies the second when B>b. Correct ordinary
weight integration then gives the factor
3301 a b^2 exp(4pi sqrt(ab)+q sqrt(B(B-b))).

The exact reference is F_base + D_Omega[nu_b]. It is empty below b and exactly
baseline on the rest of Omega. Its entire new error is outside Omega.
For B<e<=2B, bound the polynomial prefactor at 2B and use S(e,j)>2 sqrt(B).
For e>=2B, use S(e,j)>=sqrt(2e). The polynomial-weighted exponential decreases
provided 4pi sqrt(aB)>24. Consequently (3.3),(4.5) imply
\[
\boxed{\mathcal E_{\rm gap}\le
\frac{3301\cdot10^{280}}{\varepsilon}
 a b^2 B^{10}(2B+2)^2(a+2B+1)^{10}
 e^{4\pi\sqrt{ab}+q\sqrt{B(B-b)}-4\pi\sqrt{aB}}.}
\tag{5.2}
\]
This includes the additional polynomial cost of the critical comparison.

The vacuum remainder is controlled by the rederived spin-resolved estimate
512 a e exp(pi sqrt(a) S(e,j)). Its ratio to (3.3) decreases above b once
pi sqrt(2ab)>22. The finite quarter-budget test is
\[
\pi\sqrt{2ab}>
\log(2048ab/\varepsilon)+10\log(a+b+1).
\tag{5.3}
\]
Together with (5.2)<1/4, it starts the invariant |q0-q1| <= H/2.

## 6. The complete infinite tail for this comparison and anchor

It is not legitimate to quote an old relative error without accounting for
the new polynomial factor in H. Here is the accounting.

On each cell let B=L+2 and k=ceil(64(a+L)). With vanishing square-root moments,
put mu=[(Rcal nu)domega]|_Omega. The exact identity outside Omega is
\[
r_\Omega[\nu]=\mathcal R\nu-r_\Omega[\mu].
\]
It includes the direct anchor with its correct sign. The raw fixed-ellipse bound
and the shaped weight integral give
\[
\delta=\|\nu\|_{TV}\sqrt B\,2^{-k},\quad
|\mathcal R\nu|\le128\delta\sqrt e\,e^{5\sqrt e},\quad
\|\mu\|_{TV}\le1536\delta B^2 e^{5\sqrt{2B}}.
\]
Apply the newly proved (4.6). After division by H, the relevant polynomial
expressions decrease above B; their elementary logarithmic derivative tests
are verified. Using B>=B*, a>=B*, and 2pi sqrt(a)>5, their sum is bounded by
\[
\varepsilon^{-1}(a+B+1)^{10}
\|\nu\|_{TV} B e^{14B}2^{-k}.
\tag{6.1}
\]
Let S0=a+L. The source has ||nu||TV <= exp(14S0), B<=2S0 and B<=exp(S0).
Moreover a+B+1=S0+3<=2S0 and
\[
\varepsilon^{-1}(2S0)^{10}\le e^{S0}\quad(S0\ge2\cdot10^6).
\]
Thus
\[
\boxed{\text{relative cell error}\le e^{44(a+L)}2^{-k}
\le e^{-4(a+L)/25}<\frac1{64}(L+2)^{-4}.}
\tag{6.2}
\]
For the middle inequality use log2>0.69. For the last one it suffices that
log64<a/25 and 4log(L+2)<3L/25, true throughout the domain.
The shell sum is at most 9/128, so the invariant closes with 1/2+9/128<1.
The positive moment and integer reserve proof is Section 3; it is valid for
the exact critical exponent and all spins, not just a finite set of samples.

The inherited exact local repair and least-front schedule protect all earlier
endpoints. Every bounded energy region stabilizes. The polynomially weakened
critical comparison is thermally integrable for fixed a, and the source and
full exterior corrections have the required summable thermal variation.
The complete modular limit retains the vacuum, threshold and positive integer
multiplicities. Its first scalar cell lies in [b,b+1] and has positive mass,
so
\[
a+b\le\Delta_1\le a+b+1,\qquad
\Delta_1/c\longrightarrow(1+\kappa)/12.
\]
No uncomputed partial Poincare output is substituted for a complete correction.

## 7. Finite tuple, error and all-larger-K continuation

Fix
\[
\kappa=0.090169943749,\quad\beta=0.2360679775,\quad
q=12.56637061438,\quad a_0=10^{16}.
\tag{7.1}
\]
All displayed decimals are exact rationals. The majorant's 2pi is used exactly
through a rigorous pi interval, not a smaller decimal surrogate.

The scales are
\[
b_0=901699437490000,\quad B_{\rm gap}=2360679775000000,
\quad K_0=3100000000000000.
\]
The number of initial fronts at b is 1803398874980001, and the first cell degree
is 697708763999360000. The gap anchor has upper support bounded by
2M B_gap=4.72135955e55. These numbers are not costs of any executed node search.

For B=beta a, the leading rate in (5.2) is
\[
\Phi=4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta.
\]
At the tuple,
\[
\Phi\simeq-2.2676324255949863\cdot10^{-12},
\]
while the full logarithm of (5.2), including every prefactor, has upper enclosure
approximately
\[
\boxed{-21080.34584574256925\ldots<-21000.}
\tag{7.2}
\]
The reserve, endpoint mass, vacuum remainder, source monotonicity, all operator
band domains and complete cell budget are separately checked.

Under a -> r a, r>=1, the gap's negative term grows by r. Its polynomial
logarithm grows by at most 25 log r. The verifier checks -a0 Phi>25.
The vacuum logarithm grows by at most 12 log r, the integer-reserve logarithm
by at most 16 log r, and the endpoint mass's negative logarithmic terms by
at most 4 log r. The corresponding positive linear coefficients dominate
these at a0. All band and monotonicity conditions persist. Independent
derivatives in L prove the all-energy statements. No finite grid substitutes
for either quantifier.

The exact bisection certificate places the first zero at the value (0.2).
It is below the unchanged golden-ratio endpoint. The new finite value exceeds
round 12's 0.0901699 but does not improve the previous asymptotic attainable-
supremum lower bound. The limiting rate model is still
4pi[sqrt(kappa)+sqrt(beta(beta-kappa))-sqrt(beta)], whose best endpoint is the
same golden-ratio value. Taking the exact critical comparison removed one
finite-parameter loss, not the repair exponent q>=4pi bottleneck.

## 8. Diagnostics that did not produce a larger endpoint

A separate floating-point scalar-kernel experiment is retained under
`exploratory/`. It evaluates the genuine scalar kernel, for which the continued
central term vanishes and S(0,0;m)=phi(m):
\[
\mathcal R_{00}(e,E)=12\sqrt{eE}
+\sum_{m\ge1}\frac{\varphi(m)}m
[\cos(4\pi\sqrt{eE}/m)-1].
\]
The code uses a finite denominator sum and a Taylor expansion of its tail,
with exact Dirichlet-tail coefficients evaluated at high working precision.
The matrix itself and its eigenvalues are ordinary floating-point Nyström
approximations. They are **not** full-space operator certificates; very small
eigenvalues at roundoff scale cannot support an asymptotic exponent claim.
The scalar sector also does not include coupling to nonzero spins.
No improved canonical repair estimate is inferred from this experiment.

The current result therefore should not be described as a proof of q<4pi,
as a resolution of the rate-model barrier, or as a newly computed spectrum.
The new lemma is instead a rigorous polynomially weighted critical-exponent
moment argument and its finite consequences. The actual kernel-range or
signed-cancellation problem needed for a larger asymptotic endpoint remains.

## 9. Reproduction and review scope

Run with Python's standard library:

```sh
python -B verify_round13.py --verify --replay-prior
python -B verify_round13.py --precision 256 --output verification_256.json --verify
```

Without --verify, the chosen certificate is regenerated. All comparisons use
Fraction intervals; square roots use integer square-root enclosures; logarithms
use reduced atanh series with a positive remainder; pi uses Machin's identity
and alternating-series bounds. Floating fields are displays only.

The previous package is preserved byte-for-byte and its arithmetic replay is
retained. These operations do not independently establish the primitive Gram
identity or the preceding analytic reconstruction lemmas. The new covariance
argument is proved as an integral identity, not by numerical sampling.

The main new review points are (2.4), the weighted inequality (3.2), the
coefficient ledger leading to (3.5), and the additional polynomial factor in
both the gap error (5.2) and tail error (6.1). The larger-M anchor and its
normalization were rechecked with all new prefactors. All old and new numerical
claims are conditional on the exact spectral and operator framework identified
at the beginning. No OPE or higher-genus consistency is asserted.
