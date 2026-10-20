# Variational angular pricing by positive polynomials

Date: 2026-10-20. Status: a general full-modular pricing theorem reduces a family of global shape duals to two polynomial inequalities on one interval. A rational degree-24 witness, certified on both complete intervals, proves the enlarged-class method floor

\[
\boxed{\inf\mu\ge
0.1163018511493197678257377214899493711512\ldots
>0.11630185.}
\tag{1}
\]

Every feasible positive-mass candidate has a strictly larger coefficient than the critical value in (1). This improves the preceding method floor \(0.11603952442\ldots\). The achieved sufficient coefficient remains \(0.11642054266\ldots\), leaving a method interval of approximately \(0.00011869\). This interval does not bracket the physical spectral constant: the new result is a limitation on the stated multiplier class, not a spectral lower bound.

The structural change is to price all harmonics together through the maximum of one harmonic polynomial. Alternating coefficients can then cancel in the pricing polynomial while lowering the angular cost. The corresponding kernel positivity and pricing conditions are both exact real polynomial inequalities. The companion [variational-structure note](angular-variational-structure.md) develops their contact geometry, finite-dimensional dual, and a positive-measure relaxation.

## Setting

Retain the enlarged positive-shape class and notation of [angular-equilibrium.md](angular-equilibrium.md). In particular,

\[
\begin{gathered}
r(v)=\exp[-\pi K(v)/K(1-v)],\quad t=r^2,\quad
L(v)=\frac{r}{\pi(1+r)^2},\\
\kappa(v)=\frac{4(2v-1)K(1-v)^2}{\pi^2},\qquad
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},\\
\mu(v)=\frac1{12}\left[1+\frac{K(1-v)^2}{K(v)^2}\right].
\end{gathered}
\tag{2}
\]

Here \(K\) uses the elliptic parameter. A finite positive measure \(\nu\), supported on a compact subset of \(\{J+iB:J\in\mathbb R,\ B>0\}\), has mass \(N>0\), stationary reward

\[
\int f_v(a)\,d\nu(a)=b_v,
\]

and weak primary angular bound

\[
\int[G_a(r,\cos(\phi/2))-48]\,d\nu(a)\le2,
\qquad-\pi\le\phi\le\pi.
\tag{3}
\]

Write

\[
D(q)=q\prod_{n\ge1}(1-q^n)^{24},\qquad
j(q)=E_4(q)^3/D(q),
\]

\[
W_a(q)=D(q)^2(j(q)-a)(j(q)-\bar a),\qquad
u_a(q)=\log|W_a(q)|.
\]

The renormalized kernel \(K_0(\phi)=1/(1-\cos\phi)\) satisfies the inherited global inequality

\[
I_a=\left\langle K_0(\phi)
[u_a(te^{i\phi})-u_a(t)]\right\rangle
\ge\kappa f_v(a)+\kappa+2[h_t-E_2(t)].
\tag{4}
\]

Angle brackets denote normalized integration over \([-\pi,\pi]\). The previous proof includes every zero of \(W_a\), both components of the \(j\)-image curve, and the full modular functions. For

\[
0<t\le T:=\frac1{20000},
\]

its sharpened positive-series estimates give

\[
h_t-E_2(t)>2t>0,\qquad
\beta_t:=\sum_{n\ge1}n c_nt^{n+1}
<\beta:=\frac{501599}{10^9},
\tag{5}
\]

where \(j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n\), \(c_n\ge0\). These analytic lemmas are used as established identities. No earlier angular cover is replayed.

## Polynomial dual theorem

Choose a degree \(d\), real coefficients \(\alpha_1,\ldots,\alpha_d\), and \(M\ge0\). Define

\[
\mathcal K_\alpha(\phi)=K_0(\phi)+
\sum_{n=1}^d\alpha_n\cos n\phi,\qquad
F_\alpha(z)=\sum_{n=1}^d\frac{\alpha_n}{n}z^n.
\tag{6}
\]

Let \(T_n(x)\) be the Chebyshev polynomial of the first kind. Suppose the two polynomials

\[
\boxed{
P_\alpha(x)=1+(1-x)\sum_{n=1}^d\alpha_nT_n(x)\ge0,
\qquad
Q_{\alpha,M}(x)=M-\sum_{n=1}^d\frac{\alpha_n}{n}T_n(x)\ge0
}
\tag{7}
\]

on the whole interval \([-1,1]\). The first condition is precisely positivity of \(\mathcal K_\alpha\). The second, followed by the harmonic maximum principle, gives

\[
\operatorname{Re}F_\alpha(z)\le M\qquad(|z|\le1).
\tag{8}
\]

Put

\[
c_\alpha=
1+\sum_{n=1}^d\frac{2(-1)^n\alpha_n}{4n^2-1},
\tag{9}
\]

\[
\epsilon_T(\alpha)=
\sum_{n=1}^d|\alpha_n|
\left[\frac{\beta}{1-\beta}
+\frac{24\sigma_1(n)}nT^n\right].
\tag{10}
\]

Here \(\sigma_1(n)=\sum_{d\mid n}d\).

Then, for every shape \(J\in\mathbb R,\ B>0\), the new angular integral obeys

\[
\boxed{
\left\langle\mathcal K_\alpha
[u_a(te^{i\phi})-u_a(t)]\right\rangle
\ge\kappa f_v(a)+\kappa-M-\epsilon_T(\alpha).}
\tag{11}
\]

Its positive finite dual measure has mass \(c_\alpha L\). Consequently every measure satisfying (3) obeys

\[
\boxed{
\kappa(v)b_v+
\bigl[\kappa(v)-M-\epsilon_T(\alpha)
-48c_\alpha L(v)\bigr]N
\le2c_\alpha L(v).}
\tag{12}
\]

The theorem is valid for arbitrary degree and signed harmonic coefficients. Its pricing bound uses the single ceiling \(M\) in (8), allowing cancellations among harmonics.

### Full modular proof

The dual measure is

\[
d\lambda_\alpha=
\frac{r}{(1+r)^2}(1-\cos(\phi/2))
\mathcal K_\alpha(\phi)\frac{d\phi}{2\pi}.
\]

The pole at zero is canceled by the quadratic prefactor. The cosine integral

\[
\left\langle(1-\cos(\phi/2))\cos n\phi\right\rangle
=\frac{2(-1)^n}{\pi(4n^2-1)}
\]

gives its total mass \(c_\alpha L\) exactly.

It remains to control

\[
\sum_{n=1}^d\alpha_n M_n(a),\qquad
M_n(a)=\langle\cos n\phi\,u_a(te^{i\phi})\rangle.
\]

First let \(a\) be outside the Jordan curve \(\Gamma_t=j(\{|q|=t\})\). Meromorphic univalence gives \(a=j(tz)\), \(|z|<1\). The exact difference factor is

\[
j(t\zeta)-j(tz)=\frac{z-\zeta}{t\zeta z}\,\mathcal F_z(\zeta),
\]

\[
\mathcal F_z(\zeta)=
1-\sum_{m\ge1}c_mt^{m+1}\zeta z
\sum_{k=0}^{m-1}\zeta^kz^{m-1-k}.
\tag{13}
\]

For \(|z|,|\zeta|\le1\), \(|\mathcal F_z(\zeta)-1|\le\beta_t<\beta\). Hence its analytic logarithm has expansion

\[
\log\mathcal F_z(\zeta)=\sum_{n\ge1}\ell_n(z)\zeta^n,
\qquad
|\ell_n(z)|\le\frac{\beta}{1-\beta}.
\tag{14}
\]

The coefficient bound follows from Cauchy's formula and
\(|\log(1+\xi)|\le-\log(1-|\xi|)\le|\xi|/(1-|\xi|)\).

On \(|\zeta|=1\), the two zero factors contribute \(-\operatorname{Re}z^n/n\) to \(M_n\). The factor \(D^2\) contributes \(-24\sigma_1(n)t^n/n\). The two factors \(\mathcal F_z,\mathcal F_{\bar z}\) together contribute \(\operatorname{Re}\ell_n(z)\). Thus the exact identity is

\[
\boxed{
M_n(a)=-\frac{\operatorname{Re}z^n}{n}
-\frac{24\sigma_1(n)}n t^n
+\operatorname{Re}\ell_n(z).}
\tag{15}
\]

The first term includes all interior zeros; (13) includes the complete infinite \(j\)-series. Summing (15), then using (8), (10), and (14), proves

\[
\sum\alpha_n M_n(a)\ge-M-\epsilon_T(\alpha)
\tag{16}
\]

throughout the exterior, including boundary limits.

For the bounded interior of \(\Gamma_t\), the same moment sum is harmonic in the shape parameter \(a\), up to a constant independent of \(a\). Indeed the conjugation symmetry and even weights turn its two root terms into twice the logarithmic layer

\[
\left\langle
\left(\sum\alpha_n\cos n\phi\right)
\log|j(te^{i\phi})-a|\right\rangle.
\]

Its density is smooth on a regular analytic Jordan curve, so it is continuous across the curve and harmonic away from it. The harmonic minimum principle therefore transfers (16) to the bounded interior. This also handles the real boundary point \(a=j(t)\): the logarithmic layer remains integrable there because the added harmonics have zero mean and contain no separately divergent normalization term.

Combining (16) with (4) and the favorable sign (5) proves (11). Integrating the positive angular constraint proves (12). All interchanges are justified on each compact shape support as in the preceding continuous-dual theorem; the bounds themselves are uniform over all shapes.

## Variational formulation

At a fixed base parameter \(v_0\) with \(t(v_0)\le T\), choose a positive mass margin \(\delta\). A concrete convex problem is

\[
\begin{aligned}
\text{minimize}\quad &c_\alpha,\\
\text{subject to}\quad
&P_\alpha\ge0,\quad Q_{\alpha,M}\ge0
\quad\text{on }[-1,1],\\
&M+\epsilon_T(\alpha)+48L(v_0)c_\alpha
\le\kappa(v_0)-\delta.
\end{aligned}
\tag{17}
\]

Both interval constraints are affine in the coefficients, and \(\epsilon_T\) is a weighted absolute-value seminorm. A feasible solution gives a globally valid shape dual. Since \(\kappa\) increases and \(L\) decreases, the same \(\delta\) applies for all \(v\ge v_0\). Thus finite-dimensional optimization of angular polynomials has a continuous, all-shape interpretation.

The [structural analysis](angular-variational-structure.md) explains why the two positivity constraints have different contact sets. Writing \(f(\phi)=\operatorname{Re}F_\alpha(e^{i\phi})\), the relation \(\mathcal K_\alpha=K_0+|D|f\) makes (7) a mixed nonlocal obstacle problem. At a regular pricing contact \(f=M>0\), the boundary Harnack estimate gives \(|D|f\ge M/2\); hence that point cannot also be a zero of \(\mathcal K_\alpha\). The note gives the finite-dimensional measure dual and complementarity conditions, and an attained positive-measure relaxation of the ideal angular objective. Its infinite-degree attainment statement is explicitly separated from the modular seminorm in (17) and does not prove approximation by feasible finite polynomials.

## Frozen witness

Two small exploratory LPs discretized only the polynomial interval in (17), at degrees 12 and 24. Their [degree-12](angular-variational-search-12.json) and [degree-24](angular-variational-search-24.json) records are diagnostics, not certificates. The new [search producer](angular-variational-search.py) is retained. Each proposed coefficient vector was moved slightly toward the baseline and rounded to rational coefficients before any final positivity claim.

The selected input is [angular-variational-candidate-24.json](angular-variational-candidate-24.json), with

\[
d=24,\qquad M=\frac{39217}{50000}=0.78434,\qquad
\alpha_n=\frac{a_n}{10^9},
\]

and the following exact numerators:

| \(n\) | \(a_n\) | \(n\) | \(a_n\) |
| ---: | ---: | ---: | ---: |
| 1 | 873561852 | 13 | -67679059 |
| 2 | 218787201 | 14 | -154660832 |
| 3 | -503571299 | 15 | -53635716 |
| 4 | -436751854 | 16 | 76040291 |
| 5 | 126044881 | 17 | 89339778 |
| 6 | 417210308 | 18 | 9000816 |
| 7 | 164267690 | 19 | -52145094 |
| 8 | -224326818 | 20 | -41625355 |
| 9 | -275692132 | 21 | 760518 |
| 10 | -3751657 | 22 | 22050111 |
| 11 | 213662271 | 23 | 15651619 |
| 12 | 144631008 | 24 | 4099629 |

Its exact rational cost and error, retained without decimal rounding in the candidate and certificate, satisfy

\[
c_\alpha=0.462822114479722\ldots,\qquad
\epsilon_T(\alpha)=0.0031505204119856305\ldots .
\tag{18}
\]

The earlier [degree-12 candidate](angular-variational-candidate.json) and its [completed certificate](angular-variational-certificate.json) are preserved. They establish a valid intermediate floor \(0.1162830769621118\ldots\). No claim is made that either degree is variationally optimal.

## Exact interval certificate

The new [certificate producer](angular-variational-certificate.py) verifies the selected rational input with exact fractions for polynomial positivity and modular constants, and 256-bit Arb arithmetic for the new scalar root. Its [degree-24 record](angular-variational-certificate-24.json) is `PASS`.

For each polynomial in (7), the driver converts its exact power coefficients on \([-1,1]\) into Bernstein coefficients on \([0,1]\). Positive Bernstein coefficients certify positivity on that whole interval because the Bernstein basis is nonnegative and sums to one. Where this does not immediately succeed, exact midpoint de Casteljau subdivision produces the Bernstein coefficients on the two closed children. The accepted leaves cover the entire interval.

| Polynomial | Degree | Visited nodes | Accepted intervals | Maximum depth | Pending |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(P_\alpha\) | 25 | 27 | 14 | 6 | 0 |
| \(Q_{\alpha,M}\) | 24 | 21 | 11 | 6 | 0 |

Thus 25 exact one-dimensional leaves certify both complete interval constraints. Every leaf records its rational endpoints and positive minimum Bernstein coefficient. The global shape pricing is analytic, so no subdivision over \(J,B\) is needed.

The script separately verifies the rational majorant behind (5). It uses \(qj(q)<3\) at \(q=1/1000\), the exact coefficients \(196884,21493760,864299970\), and the positive Cauchy tail from degree five onward. This bounds \(\beta_t\) below \(501599/10^9\) and proves \(h_t-E_2(t)>2t\). No omitted Fourier term is discarded.

At the base \(v_0=112/125=0.896\), the new Arb calculation proves

\[
t(v_0)<T,\quad
\kappa(v_0)>\frac{83638}{100000},\quad
L(v_0)<\frac{21549}{10^7}.
\tag{19}
\]

The exact rational expression

\[
\frac{83638}{100000}-M-\epsilon_T(\alpha)
-48c_\alpha\frac{21549}{10^7}
=0.0010173816123814265\ldots
>\frac1{1000}
\tag{20}
\]

then gives the uniform inequality

\[
\kappa(v)b_v+\frac{N}{1000}<2c_\alpha L(v),
\qquad v_0\le v<1.
\tag{21}
\]

The strictness follows from the strict certified margin in (20) and \(N>0\), even though the original angular inequality is weak.

The frozen SHA-256 values are:

* Selected rational input: `91e646476375a1ef9014b69a35cbc938a76dc967136093f0e8701c8de1069c5a`.
* Exact certificate producer: `b609c6d78710094b55d3e88c61669642024c4f11c6d11af0a2a5c46d74ee6031`.
* Exploratory LP producer: `4933af5506a59461881f955b115a883c5b6c86f8e1beed183b58a34ee07ff069`.

## Mass and critical value

The [localized Poisson inequality](angular-equilibrium-concentration.md) remains valid whenever \(t\le T\). The new base scalars also certify

\[
\kappa(v_0)b_{v_0}>\frac{17}{10000},\qquad
\mathcal A(v_0):=\frac{r(v_0)}{(1+r(v_0))^2}
<\frac{17}{2500}.
\tag{22}
\]

Monotonicity extends these bounds to all \(v\ge v_0\). Use the same explicit Poisson choice \(h=1/8\). The numerator of the mass lower bound exceeds

\[
\frac{17}{10000}-\frac3{16}\frac{17}{2500}
=\frac{17}{40000}.
\]

Its denominator is less than

\[
\frac{112}{15}\left(\frac{21}{5}+\frac1{25}\right)
+\frac92\frac{17}{2500}+\frac{120}{3401}<32.
\]

Hence

\[
N>\frac{17}{1280000}>\frac1{80000}.
\tag{23}
\]

These rational comparisons and the required new base values are included in the certificate. Combining (21) and (23) gives

\[
\boxed{\kappa(v)b_v+\frac1{80000000}
<2c_\alpha L(v).}
\tag{24}
\]

Let \(v_\alpha\) be the unique solution in \((v_0,1)\) of equality in (24). The left side minus the right side is strictly increasing there, because \(b_v>0\), \(\kappa,b_v\) increase, and \(L\) decreases. The certificate gives opposite endpoint signs and a rational bracket of width below \(10^{-40}\). It proves

\[
v_\alpha
=0.8972807168456160442852253801698045917123\ldots,
\]

\[
\mu(v_\alpha)
=0.1163018511493197678257377214899493711512\ldots .
\tag{25}
\]

Thus every candidate with \(v\ge v_0\) has \(v<v_\alpha\); candidates with \(v<v_0\) satisfy this automatically. The monotonicity of \(\mu\) proves (1) on the full original range \(1/2<v<1\). The exact critical-value infimum bound is weak, while the simpler rational inequality \(\inf\mu>0.11630185\) is strict.

The generic certificate record retains the common conservative assertion `rational_method_floor_decimal: 0.11628307` used for the degree-12 witness. Its selected degree-24 root enclosure in `root_scalar.mu` is the stronger result (25), and directly implies \(>0.11630185\). The certificate was not replayed to change this descriptive field.

## Reproduction and remaining question

The selected witness is reproduced directly from its frozen input:

```sh
uv run --with python-flint python \
    research/integral-modular-extremal-gap/work/angular-variational-certificate.py \
    --candidate research/integral-modular-extremal-gap/work/angular-variational-candidate-24.json \
    --output /tmp/angular-variational-certificate-24.json
```

Both new polynomial certificates completed without a long-running process. The attained 26-atom measure and all its old scalar and angular records remain untouched. No further optimization was run after selecting and certifying the degree-24 witness.

The remaining gap to the achieved sufficient coefficient is approximately \(0.00011869\). The new variational theorem isolates two distinct tasks: optimize the coupled positive angular and pricing polynomials with their full modular error, or construct a feasible positive shape measure reflecting the contact geometry. The structural note gives an attained ideal positive-measure relaxation and disjoint-contact mechanism, but it leaves polynomial approximation and the full modular infinite-degree problem open. The present certificate supplies no matching primal construction and no claim of optimality for the multiplier method.
