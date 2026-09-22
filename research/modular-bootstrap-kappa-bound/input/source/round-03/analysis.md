# Conjecture D: the next kappa-optimization round

Date: 17 September 2026.

## Result, scope, and what has not changed

This round replaces the very expensive analytic-continuation estimates for the **same** finite-band inverse and **same** threshold anchor. It then optimizes the initial approximation ellipse and the auxiliary energy scales. No repository file is modified. The canonical completion, closed-band measure inverse, anchor supported on `[2B,3B]`, initial degree `floor(sqrt(aU))`, moment coordinate, integer-quadrature requirements, and tail mechanism remain unchanged. Changing numerical parameters does not preserve the previously adopted individual spectrum; no previously computed level or multiplicity is transferred to the new tuple.

Conditional on the canonical kernel, its all-spin arithmetic bound, positive compression of the energy-space operator, and the remaining signed-quadrature/recursion theorems used in the repository, we obtain:

\[
\boxed{\kappa=8.5\times10^{-9}}
\]

with a fully checked finite starting tuple. This is 4250 times the previous explicitly checked value `2e-12`. Jointly optimizing the **new sufficient inequalities**, including the auxiliary scales, gives the open endpoint

\[
\boxed{\kappa_{\rm cert}^{\rm joint}
=8.538029984432845\ldots\times10^{-9}.}
\]

For every fixed `0 < kappa < kappa_cert_joint`, suitable fixed auxiliary constants and a sufficiently large starting K exist. This is **not** a sharp obstruction to the construction. If `kappa_*` is the actual supremum attainable by the mechanism, the conclusion is `kappa_* >= kappa_cert_joint`, not the reverse inequality.

The new quantitative inverse and anchor bounds are proved below from more primitive repository inputs; we no longer assume their old exponential constants. The arithmetic verification is not a formal verification of the analytic proofs, does not independently establish the foundational Gram identity, and computes no spectrum.

## Source ledger

Repository: `chimingchang/modular-bootstrap`. The frozen files below were retrieved by the connected GitHub reader. Paths are relative to `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/` unless otherwise stated.

| Source | Relevant inputs | Git blob SHA |
|---|---|---|
| `global-inverse-constants.md` | GI3–GI10, GI17–GI20; kernel estimates, positive compression, measure transfer | `a97d926fa304eea10732d4c815cfd02d9cd8b92a` |
| `global-anchor-constants.md` | GA3–GA4, GA9; definition of the actual anchor and exact repair identities | `545c5c5ba49aa144f0eb9aaffffaace2f7556026` |
| `completion-global-constants.md` | CG4–CG19; zero moments, complete four-term repair, kernel approximation | `111577955fcf268a7d854c50058894b93e9a5ee7` |
| `vacuum-global-constants.md` | V6–V11, I2–I6, T1–T7; vacuum, source mass, initial/tail moment estimates | `9e9a032f643b18b2c855ce2e6b0264484a99ee10` |
| `research/conjecture-d/exact-levels/2026-09-15-parameter-selection/theory/auxiliary-bounds.md` (full repository path) | finite-size and all-larger-a bookkeeping | `6f07eb4a753545e5fac1e134ccacc08a42bc7117` |

The previous round's supplied `conjecture_D_kappa_research.zip` was also inspected. Its rational interval routines are reused, with outward-rounded rational bounds in the new saved report.

For the elementary Legendre integral representation used below, see NIST DLMF 14.12.7, specialized to integer degree and order zero: https://dlmf.nist.gov/14.12.E7 . The Chebyshev coefficient bound is derived directly from Cauchy's estimate, not imported as an additional spectral theorem.

## 1. Elementary analytic approximation used twice

For an interval `I=[c-h,c+h]`, let

\[
\mathcal E_\rho(I):\quad z=c+\frac h2(w+w^{-1}),\qquad |w|=\rho>1.
\]

If F is analytic inside this ellipse and bounded by M there, the Chebyshev coefficients of `F(c+ht)` satisfy

\[
|a_n|\le 2M\rho^{-n}\quad(n\ge1).
\tag{1.1}
\]

Indeed `F(c+h(w+w^{-1})/2)` is analytic in the corresponding annulus. Its symmetric Laurent coefficients are bounded by Cauchy's integral formula. If `p_N` is the first N Chebyshev terms, then

\[
\|F-p_N\|_I\le\frac{2M}{\rho-1}\rho^{-N}.
\tag{1.2}
\]

At a real target where `|T_n(t)| <= A^n`, with `A<rho`,

\[
|F-p_N|\le\frac{2A}{\rho-A}M(A/\rho)^N.
\tag{1.3}
\]

The polynomial extrapolation estimate follows by expanding an arbitrary degree-N polynomial in the orthonormal Legendre basis. The norm identity is `integral_{-1}^1 P_n^2 = 2/(2n+1)`, and

\[
|P_n(t)|\le (|t|+\sqrt{t^2-1})^n\quad(|t|\ge1),
\]

with `|P_n(t)|<=1` on `[-1,1]`. The first bound follows from the order-zero Laplace integral for `P_n`, and the latter also follows from its continuation with an imaginary square root. Cauchy–Schwarz then gives

\[
|p_N(z)|\le\frac{N+1}{\sqrt{|I|}}A^N\|p_N\|_{L^2(I)}.
\tag{1.4}
\]

These estimates hold for complex coefficients as well.

## 2. A much cheaper inverse on the same full space

Retain the repository notation `P_B=I+R_B`, `R=Q+12 g tensor g`, and the weighted Hilbert space `H_B`. Its real-kernel/weight bounds give

\[
D=345895983,\qquad L=2000000000,
\]
\[
\|P_B\|\le LB^3,\qquad
\sum_j\int_{|j|}^B e\,d\omega_j\le3B^2,
\quad \sum_j\int_{|j|}^B e^2d\omega_j\le3B^3.
\tag{2.1}
\]

We use positive compression of `P_B` on **every** finite band as an analytic input. No finite matrix approximation is involved.

### 2.1 The smaller analytic domain

For `||f||_{H_B}=1`, define exactly as in GI9

\[
F_j(z)=\sum_J\int Q_{jJ}(Bz^2,E)f_J(E)d\omega_J(E)
 +12\mathbf1_{j=0}\sqrt B\,z\,m_g(f),
\]
\[
H_j=F_j\ (j\ne0),\qquad H_0=F_0/z.
\tag{2.2}
\]

The scalar quotient is entire with its removable value at zero. Instead of using the disk of radius 1000, use the ellipse `E_12([1,3])`. On it

\[
|z|\le 2+\frac{12+12^{-1}}2=\frac{193}{24}.
\]

On its boundary `|z| >= 97/24 > 4`. To verify the latter, write its semiaxes as `145/24` and `143/24`; the squared distance to zero is a quadratic in the cosine of the ellipse parameter, minimized at the left endpoint. Thus division by z in the scalar row costs no large constant.

The general entire majorant GI10 gives

\[
|Q_{jJ}(Bz^2,E)|
\le 7\times10^8 BE\,e^{102B},\qquad E\le B.
\tag{2.3}
\]

Here `sqrt(16 pi^2(1+(193/24)^2))<102`; the continued central term is bounded by the same all-spin arithmetic estimate as in GI12. It is not replaced by a divergent denominator sum.

Cauchy–Schwarz and `|m_g(f)|<=sqrt(B)` yield, in all old rows,

\[
\sup_{\mathcal E_{12}([1,3])}|H_j|
\le 2\times10^9B^3e^{102B}\le e^{116B}=:M_B.
\tag{2.4}
\]

For the scalar quotient, apply the maximum modulus principle on this same ellipse; its boundary stays away from zero. All estimates hold for every real `B>=2`.

### 2.2 Observe on a wider exterior interval

Write `q=<f,P_B f>`, extend f by zero to the band `9B`, and use positivity:

\[
\|P_{9B}f\|^2\le729LB^3q.
\]

On `B<e<9B`, the direct f vanishes. Under `e=Bt^2`, the observation interval is now `1<t<3`, and

\[
d\omega_j\ge\frac23dt.
\]

Consequently, for `delta_j=||H_j||_{L^2([1,3])}`,

\[
\sum_{|j|<B}\delta_j^2
\le\frac{2187}{2}LB^3q
<(1.5\times10^6)^2 B^3q.
\tag{2.5}
\]

The observation interval is used only in the proof of the inverse. It does **not** change any construction cutoff or the anchor's support.

For target `z in [0,1]`, the normalized variable of `[1,3]` lies in `[-2,-1]`. We may take `A=4` in (1.3)–(1.4). Equations (1.1)–(1.4) give

\[
\|H_j\|_{[0,1]}
\le(N+1)4^N\delta_j+(N+2)M_B3^{-N}.
\tag{2.6}
\]

Choose the integer `N=ceil(112B)`. The scalar low-band norm is

\[
\int_0^B|F_0(\sqrt{e/B})|^2\frac{de}{e}
=2\int_0^1t|H_0(t)|^2dt,
\]

so the infinite scalar measure has not been replaced by a finite weight. The other rows have weight at most `log(2B)<=B`, and there are at most `3B` rows. Combining (2.4)–(2.6) with `f=P_B f-R_B f` gives

\[
1\le2\times10^9B^{7/2}e^{112(\log4)B}\sqrt q
 +200B^2e^{-(112\log3-116)B}.
\tag{2.7}
\]

The last term is below `1/4` at `B=2` and decreases thereafter, since `112 log3-116>1`. The remaining prefactor obeys

\[
\frac43\,2\times10^9B^{7/2}e^{112(\log4)B}\le e^{170B}.
\]

Thus

\[
\boxed{P_B\succeq e^{-340B}I,\qquad
\|P_B^{-1}\|_{H_B\to H_B}\le e^{340B}.}
\tag{2.8}
\]

### 2.3 Ordinary signed measures, including atoms

Use the singular-part-preserving inverse formula GI19, which follows algebraically from the kernel bounds and the Hilbert inverse. Replacing its old exponent by 340 gives the TV bound

\[
\|(P_B^{\mathcal M})^{-1}\|_{\rm TV\to TV}
\le16D^2B^7e^{340B}.
\]

The threshold-weighted norm differs by at most `4 sqrt(B) <= e^B`. Therefore

\[
\boxed{\|T_B\|_{c\to c},\ \|T_B\|_{\rm TV\to TV}
\le e^{370B}.}
\tag{2.9}
\]

This is still the complete closed measure band, including atoms at `E=|J|=B`. The inverse itself and its action on singular parts have not changed.

## 3. Re-estimating the original threshold anchor

Keep the exact original definitions

\[
F_B(z)=-1-\mathfrak a(T_B[R_{\le B,(Bz^2,0)}d\omega]),
\quad F_B(0)=-1,
\]
\[
I_B=\int_{2B}^{3B}\zeta_B(E,0)^2\frac{dE}{E}.
\tag{3.1}
\]

For positive real z, `F_B(z)=zeta_B(Bz^2,0)`. The anchor remains on `[2B,3B]`.

### 3.1 A better lower bound for its normalization

Let `I=[sqrt(2),sqrt(3)]` and use `E_200(I)`. Its center c and halfwidth h satisfy

\[
\max|z|\le c+\frac h2(200+200^{-1})<18.
\]

Its normalized target at zero has magnitude `c/h=5+2sqrt(6)<10`, so Chebyshev and Legendre extrapolation growth is less than `20^n`. The scalar column has zero central term and obeys the same normal-series majorant; with `|z|<18`,

\[
\|R_{\le B,(Bz^2,0)}d\omega\|_c
\le2\times10^6B^4e^{227B}\le e^{237B}.
\]

The scalar rank term is included here; its weighted variation is `24B|z|`. Equation (2.9) gives

\[
\sup_{\mathcal E_{200}(I)}|F_B|\le e^{610B}.
\tag{3.2}
\]

Since `|I|>3/10`, the same polynomial argument gives, writing `delta=||F_B||_{L^2(I)}`,

\[
1\le2(N+1)20^N\delta+(2N+3)e^{610B}10^{-N}.
\tag{3.3}
\]

Take `N=ceil(270B)`. The second term is at most

\[
543B e^{-(270\log10-610)B}<\frac14
\]

for all `B>=2`, by a lower-endpoint check and a negative derivative. Hence

\[
I_B=2\int_I\frac{F_B(t)^2}{t}dt>\delta^2
\ge\frac9{64(N+1)^2 20^{2N}}\ge e^{-1640B}.
\]

We have proved

\[
\boxed{I_B\ge e^{-1640B}.}
\tag{3.4}
\]

### 3.2 Do not bound the direct numerator by an unrelated large supremum

A second use of approximation improves the direct-anchor numerator. Let `p_N` approximate F on the same ellipse, now with `N=ceil(300B)`. On I,

\[
\|F_B-p_N\|_I
\le e^{-(300\log200-610)B}.
\]

Also `||F_B||_{L^2(I)} <= sqrt(I_B)`. The polynomial norm inequality on the interval itself has no exponential extrapolation factor:

\[
\|p_N\|_I\le2(N+1)\|p_N\|_{L^2(I)}.
\]

Because `sqrt(I_B)>=e^{-820B}`, the approximation error is exponentially smaller than this norm. In detail, its relative exponential rate is `300 log200-610-820>159`; the remaining linear factor is absorbed for all `B>=2`. Therefore

\[
\sup_I|F_B|\le(2N+3)\sqrt{I_B}
\le e^{5B}\sqrt{I_B},
\]

and

\[
\boxed{\sup_{2B\le E\le3B}\left|\frac{\zeta_B(E,0)}{I_B}\right|
\le e^{825B}.}
\tag{3.5}
\]

The important improvement is the dependence on `I_B^{-1/2}`, rather than bounding an unrelated supremum and multiplying it by `I_B^{-1}`.

### 3.3 Propagate the costs without changing the anchor

Define the original scalar remote measure psi, low correction v, and anchor theta:

\[
d\psi_B=\mathbf1_{J=0,[2B,3B]}\frac{\zeta_B}{I_B}\frac{dE}{E},
\quad v_B=T_B[(R\psi_B)_{\le B}d\omega],\quad\theta_B=\psi_B-v_B.
\]

Cauchy–Schwarz, (3.4), and the scalar kernel constant 63 give

\[
\|\psi_B\|_c\le e^{820B},\qquad
\|v_B\|_c\le e^{1196B},
\]
\[
\boxed{\|\theta_B\|_c\le e^{1197B},\quad
\int\sqrt E\,d|\theta_B|\le e^{1198B},\quad
|(R\theta_B)_j(e)|\le\sqrt e\,e^{1209B}.}
\tag{3.6}
\]

The polynomial scalar-column factor `1500B^3` costs at most `e^{6B}`, and the real compact-kernel factor `3DB` at most `e^{11B}`. Both inequalities are verified uniformly for `B>=2`. The exact threshold and zero-low-output identities are unchanged.

## 4. Full local repair and gap-opening costs

For a moment-cancelled residual nu, write the exact repair as

\[
R\nu-Ru+tR\theta_B
+t\mathbf1_{j=0,[2B,3B]}\zeta_B/I_B,
\qquad u=T_B[(R\nu)_{\le B}d\omega],\quad t=\mathfrak a(u).
\]

Suppose the raw estimate has the form

\[
|(R\nu)_j(e)|\le128\epsilon\sqrt e\,e^{\gamma\sqrt{ae}}.
\]

Then CG17's polynomial integration, now using (2.9), gives
`||u||_c,|t| <= epsilon exp(376B+gamma sqrt(aB))`. All four complete terms obey

\[
\begin{aligned}
|r_{\rm raw}|&\le128\epsilon\sqrt e\,e^{\gamma\sqrt{ae}},\\
|r_{\rm inv}|&\le\epsilon\sqrt e\,e^{388B+\gamma\sqrt{aB}},\\
|r_{\rm ind}|&\le\epsilon\sqrt e\,e^{1585B+\gamma\sqrt{aB}},\\
|r_{\rm dir}|&\le\epsilon\sqrt e\,e^{1201B+\gamma\sqrt{aB}},
\qquad\operatorname{supp}r_{\rm dir}\subset[2B,3B].
\end{aligned}
\tag{4.1}
\]

No exterior component is omitted.

For arbitrary low-gap input nu without moment vanishing, the complete correcting seed has weighted norm at most `e^{1568B}||nu||_c`, half-moment at most `e^{1569B}||nu||_c`, induced numerator bounded by `sqrt(e)e^{1580B}||nu||_c`, and direct numerator bounded by `e^{1195B}||nu||_c`. The full exterior is therefore at most `sqrt(e)e^{1581B}||nu||_c`.

Using the entire low source, including theta atoms, from V9,

\[
\|\nu_b\|_c\le13400ab^{5/2}e^{4\pi\sqrt{ab}},
\]

we obtain

\[
\boxed{|q^{\rm ref}_j(e)-q^{\rm vac}_j(e)|
\le a\sqrt e\,e^{4\pi\sqrt{ab}+1590b}.}
\tag{4.2}
\]

The associated initial source-mass bound is

\[
\sum_i\|\nu_i\|_{\rm TV}
\le6608aW^2e^{4\pi\sqrt{aW}+1590b},\qquad W=U+1.
\tag{4.3}
\]

This is already a sum over initial rows; no extra row-count factor is required.

## 5. Optimize the approximation ellipse height exactly

Keep the moment coordinate `xi=sqrt(E-|J|)` and every degree rule unchanged. On a cell with xi-length d, specify the ellipse by its **height**:

\[
\frac d4(\rho-\rho^{-1})=\frac\gamma{4\pi}\sqrt a.
\tag{5.1}
\]

Then the cosine arguments have total imaginary part at most `gamma sqrt(ae)` at denominator one. Also

\[
\rho\ge\frac\gamma\pi\frac{\sqrt a}{d}
\ge\frac\gamma\pi\sqrt{\frac aW}=:\rho_*.
\tag{5.2}
\]

For `V<=a/64`, `gamma<=1`, and `pi>3`,

\[
|z|\le\sqrt V+\frac\gamma{4\pi}\sqrt a,
\quad |z|^2+2|J|\le\frac{43}{576}a<a.
\]

The same higher-kernel coefficient bound used in CG12–CG15 therefore applies. At `gamma=1/sqrt(2)`, even the geometric worst case has `rho>=2`, because `8/(pi sqrt(2))>3/2`. Moment cancellation gives (4.1) with

\[
\epsilon=\|\nu\|_{\rm TV}\sqrt a\,\rho^{-k}.
\]

Let `delta=sqrt(R kappa)`. For the induced anchor, the asymptotic margin is

\[
\log\frac\gamma{\pi\delta}
 -4\pi+(7-\gamma)\sqrt2
 -\left(3170+\frac{1590}{R}\right)\delta.
\tag{5.3}
\]

Its gamma-dependent part is `log(gamma)-sqrt(2)gamma`, strictly concave and uniquely maximized at

\[
\boxed{\gamma=\frac1{\sqrt2},\qquad
\eta_{\rm eff}=\frac1{\pi\sqrt2}.}
\tag{5.4}
\]

This is a proof-side optimization, not a different spectral selector. The old parameter called eta should not be silently identified with eta_eff: the ellipse is now specified by (5.1).

## 6. Auxiliary scales and their true constraints

Choose a prospective envelope `0<kappa<=8.6e-9`. For the finite instance take

\[
R_0=\frac{33}{10},\qquad R=16R_0=\frac{264}{5},\qquad C_N=13.
\tag{6.1}
\]

The reference-repair exponent satisfies the uniform positive margin

\[
7\sqrt{R_0}-4\pi-1590\sqrt{8.6\times10^{-9}}>\frac1{500}.
\tag{6.2}
\]

As in the previous round, estimate the **negative part**, not the total variation of the positive denominator-one background:

\[
(q^{\rm ref})_-\le|q^{\rm vac}-q^{(1)}|+|q^{\rm ref}-q^{\rm vac}|.
\]

Together with V6 and (4.2), this gives

\[
N_-\le a(T+1)^2\left[
1536e^{2\pi\sqrt{a(T+1)}}
+3e^{4\pi\sqrt{ab}+1590b}\right].
\]

Since `b>=2`, `T+1<=(R0+1/2)b`. Both exponential coefficients are below 13 throughout the envelope:

\[
2\pi\sqrt{R_0+1/2}<13,\qquad
4\pi+1590\sqrt{8.6\times10^{-9}}<13.
\]

Thus

\[
\boxed{N_-\le3304a(T+1)^2e^{13\sqrt{ab}}.}
\tag{6.3}
\]

The initial positivity condition is `(4-log6)sqrt(R)>C_N`, not the stronger convenient choice `R>=C_N^2`. It holds here, as does the unchanged geometry `R>=16R0`. This follows directly from I3–I6.

## 7. New asymptotic endpoints

Put

\[
A=4\pi-7\sqrt2+1,
\qquad C(R)=3170+1590/R.
\]

For fixed R, the decisive inequality is

\[
\boxed{\log\frac1{\pi\sqrt2\,\delta}>A+C(R)\delta,
\qquad\delta=\sqrt{R\kappa}.}
\tag{7.1}
\]

The direct anchor has a smaller constant term by `14-7sqrt(2)>0` and a smaller linear coefficient (`2402+1590/R` instead of `3170+1590/R`). The raw and inverse terms are weaker as well. Thus there is no second competing exterior constraint in this domain.

For fixed `R=264/5`,

\[
C(R)=\frac{140805}{44},\qquad
\boxed{\kappa_{\rm cert}(R)
=\frac{W_0(C(R)\eta_{\rm eff}e^{-A})^2}{R C(R)^2}
=8.534262262637361\ldots\times10^{-9}.}
\tag{7.2}
\]

### 7.1 Joint optimization of R and R0 in these estimates

We can also optimize the reference scale, allowing any strictly positive reference margin rather than fixing the particular `1/500` reserve. Necessarily for **these sufficient inequalities**,

\[
R_0>\left(\frac{4\pi+1590\sqrt\kappa}{7}\right)^2,
\qquad R\ge16R_0.
\tag{7.3}
\]

The right side is already greater than 3 at kappa zero. At fixed kappa, the margin in (7.1) decreases with R for `R>=48`: its derivative is

\[
-\frac1{2R}-\frac{\sqrt\kappa}{2R^{3/2}}(3170R-1590)<0.
\]

Hence its supremal value uses the limiting smallest R in (7.3). Write

\[
z=\sqrt\kappa,\qquad u(z)=\frac47(4\pi+1590z),
\]

and define

\[
G(z)=\log\frac1{\pi\sqrt2\,u(z)z}
-A-3170u(z)z-\frac{1590z}{u(z)}.
\tag{7.4}
\]

Each subtracted variable expression increases strictly with z; `z/u(z)` has positive derivative because u is positive affine with positive intercept. Thus G decreases strictly from positive infinity and has a unique positive root. We find

\[
\boxed{\kappa_{\rm cert}^{\rm joint}=z_*^2
=8.538029984432845\ldots\times10^{-9}.}
\tag{7.5}
\]

The limiting scales are approximately `R0=3.298524808208724` and `R=52.77639693133958`. The verifier encloses (7.5) between

\[
8.53802998443284\times10^{-9}
\quad\text{and}\quad
8.53802998443285\times10^{-9}
\]

by exact rational interval sign tests, without evaluating Lambert W.

The limit itself is excluded: both the reference condition and initial-error decay require strict margins. For any fixed kappa below it, choose a slightly larger prospective kappa envelope, choose R0 slightly above its reference threshold with `R0<=3.3`, and choose R sufficiently close to `16R0`. Strictness and continuity retain positive margins. This respects the order of parameter choices. The bound `C_N=13` remains uniform, and `(4-log6)-13/sqrt(48)>0` supplies the moment margin throughout this optimized family. All remaining elementary restrictions hold for sufficiently large a.

The joint endpoint is optimal **only within this stated sufficient-inequality family, holding the new inverse/anchor constants and the moment-degree/geometry framework fixed**. It is not an upper bound on the actual construction.

## 8. A finite certificate and persistence for all larger K

Use

\[
\boxed{
\kappa=\frac{17}{2\times10^9}=8.5\times10^{-9},\quad
K_0=3\,100\,000\,000,\quad a_0=10\,000\,000\,000,\quad b_0=85.
}
\]

With (6.1), the exact initial scales are

\[
T=\frac{561}{2},\quad U=4488,\quad W=4489,\quad B_0=8980,
\quad k=6699253.
\tag{8.1}
\]

Retain `tau0=1/64`, `K_star=1500000`, and tail budget `1/64`. There are 561 initial rows. No array of the millions of moments or of the much larger node count is allocated.

Let `x=a delta`, `lambda=log(eta_eff/delta)`, and

\[
P=\log\left(6608aW^2\sqrt{aB_0}\right).
\]

For a non-direct term of coefficient c in (4.1), define `A_c=A`; for the direct term use `A_c=4pi-13`. Let `extra=log128` for the raw term, `extra=(log2)/2` for the direct term, and zero otherwise. Its total initial error is bounded **both** directly and by the floor-independent form

\[
\log\mathcal E_c
\le-x\left[\lambda-A_c-(2c+1590/R)\delta\right]
+4c+7/\delta+\lambda+P+\mathrm{extra}.
\tag{8.2}
\]

The `7/delta` bound includes both the `U+1` square-root correction and the moment-degree floor. It follows from `2pi+1/2<7`. Direct-anchor support is still used at `e>=2B0`. The logarithmic prefactor includes all initial residuals through (4.3).

For the chosen finite tuple, the certified logarithmic upper bounds from (8.2) are:

| Term | Uniform logarithmic upper bound (rounded for display) |
|---|---:|
| raw | -14,258,827.0968 |
| inverse | -10,774,591.9489 |
| induced anchor | -25,531.9489 |
| direct anchor | -30,944,175.2781 |

The saved report retains outward rational enclosures. In particular, exact comparisons establish

\[
\boxed{\mathcal E_{\rm init}<e^{-25000}<1/8.}
\tag{8.3}
\]

The other finite checks include

\[
\frac57\sqrt{aT}>\log(2048aT),\qquad
\frac1{500}\sqrt{ab}>\log(4a\sqrt T),
\]
\[
(4-\log6)x>\log12288+5\log(x+1),
\]
\[
(4-\log6)x-13\sqrt{ab}>
\log(12288\cdot3304)+\log a+2\log(T+1)+3\log(x+1),
\]

and the unchanged tail tests, with `A_tail=3000002`,

\[
\frac12\sqrt{aT}>\log600000+6\log(A_{\rm tail}(a+T)),
\]
\[
8\sqrt{aT}>\log6400000+\log(T+1)+11\log(A_{\rm tail}(a+T)).
\]

These imply the endpoint mass-increment reserves by the same pointwise upper-end comparisons as I2 and T7. Tail positivity is uniform to infinite energy: the two derivatives used in the repository are positive for `a>12, T>=10`; no finite grid in energy is substituted.

The old tail completion estimate remains valid for the unchanged operators and degrees. Its error degree margin is `750000-746015=3985>5`. The shell count gives total tail error at most `9/(2*64)<1/8`, so the full invariant closes with `1/2+1/8+9/128<1`.

For `a -> r a0`, `r>=1`, the linear reserves scale by r; the logarithmic losses grow at most by `2, 3/2, 5, 6, 6, 12` times log r in the six reference/moment/tail tests. The prefactor in (8.2) grows by at most `4 log r`; its linear decay coefficient is verified greater than 4. Thus every condition persists for **all** larger K, at fixed kappa and auxiliary tuple. This includes the moment floor and all subsequent energy rows.

## 9. Verification and remaining limitations

`python verify_round3.py` produces `verification.json`; `python verify_round3.py --verify` recomputes it and compares with the saved result. Python's standard library is sufficient. Logarithms are bounded by a power-of-two-reduced atanh series with a positive tail estimate, square roots by exact integer-square-root bounds, and pi by Machin's identity with alternating-series remainders. Passing decisions use Fractions, not floating-point approximations. Display decimals are not used to decide inequalities.

The verifier passes **102 checks**. They cover the uniform analytic-constant absorptions, their lower-endpoint/derivative implications, the finite numerical parameter chain, scaling, and the two endpoint root enclosures. This arithmetic supports the analytic proofs written here; it is not a proof assistant formalization. A small numerical residual, source-hash check, or discrete grid is never used to assert positivity of the full operator.

The next unresolved sharpness question is substantially clearer: the large constants `51000, 256010, 230230` were artifacts of a wasteful propagation domain, not demonstrated physical obstructions. The new constants `340, 1640, 1585` are much better but are still deliberately rounded estimates. The fixed choices of extrapolation intervals, ellipse parameters, truncation slopes, and worst-case kernel bounds remain non-optimal. Neither these bounds nor this round supplies an impossibility certificate above `8.538e-9`.

No actual inverse matrix, individual continued central coefficient, exact cell moment, selected node, or new spectrum has been numerically evaluated in this round. The finite starting tuple is a parameter certificate for the mechanism, not a claim about the adopted program's accepted input domain or an all-m execution at the new tuple.
