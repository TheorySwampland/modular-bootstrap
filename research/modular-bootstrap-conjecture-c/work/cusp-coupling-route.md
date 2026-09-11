# Thermal anchors coupled to rational cusps

Date: 12 September 2026. Scope: exact finite relaxations of the [full torus problem](../input/statement.md), and a separate restriction on positive repairs of the finite-denominator comparison. This note asks whether one thermal derivative or finitely many thermal anchors repair the missing information in [rational-cusp-route.md](rational-cusp-route.md).

## Result

Adding the exact first self-dual derivative and finitely many fixed thermal crossing pairs still leaves positive integer high-gap witnesses. More precisely, for the fixed finite system specified below, with largest sampled hot height \(U<1\), its optimal asymptotic gap slope is exactly

$$
\boxed{\frac{1+1/U}{12}.}
\tag{1}
$$

The upper bound follows from a monotone ratio of the largest thermal anchor and the derivative kernel. The lower construction extends the exact finite cusp witness by adding one scalar tier for the derivative. Integer rounding is corrected in the full coupled system. Because the derivative identity now holds, the witnesses obey the usual order-one thermal mass bound and attain the **absolute transformed-heavy error bound at every sampled cusp point**. They match no open arc and remain explicitly nonmodular.

For any fixed \(U<1\), (1) exceeds \(1/6\), and hence cannot establish C's slope \(1/12\). Taking fixed anchors successively closer to one gives an infimum of \(1/6\) for this finite-system barrier. No uniform construction or derivative estimate is claimed when the anchors themselves move with \(c\).

A second result excludes **every nonnegative additive repair** of the fixed finite-denominator signed continuum at sufficiently small fixed thermal height, independently of the spin-packet choice. Its odd-spin negative edge forces a positive repair cost exceeding the allowed absolute transformed-heavy error. Quantile discretizations with the established small thermal loss inherit this obstruction. Arbitrary signed redistribution is not excluded. Neither result supplies a physical remainder norm bound or resolves C.

## The exact finite system

Write

$$
a=\frac{c-1}{12},\qquad b=\frac1{4\pi},\qquad
v(y)=(1-e^{-2\pi y})^2,
$$

and retain the exact vacuum derivative

$$
A_c=(a+b)v(1)+2e^{-2\pi}(1-e^{-2\pi}).
\tag{2}
$$

Fix an integer \(m\geq2\) and finitely many distinct heights \(y_j\in(0,m^{-2})\). At each height impose all the rational-grid crossing equations

$$
F(p/m+iy_j)=F(\gamma_p(p/m+iy_j)),\qquad 0\leq p<m,
\tag{3}
$$

where \(\gamma_p\) sends the reduced rational \(p/m\) to the cusp at infinity, as in the preceding note. Also fix finitely many thermal heights \(t_\ell\in(0,1)\) and impose

$$
F(it_\ell)=F(i/t_\ell).
\tag{4}
$$

Delete duplicate thermal heights and those already among the \(y_j\), where (4) is the \(p=0\) equation in (3). The combined set of distinct heights is nonempty. Let

$$
U=\max(\{y_j\}\cup\{t_\ell\})<1.
$$

Finally impose the exact self-dual derivative identity

$$
\sum_\alpha d_\alpha
e^{-2\pi(a+E_\alpha)}(E_\alpha-b)=A_c,
\qquad E_\alpha=\Delta_\alpha-a.
\tag{5}
$$

The relaxed class retains the unique Virasoro vacuum, positive integer multiplicities, integer spin, strict chiral exclusion, local finiteness and all-temperature convergence. It imposes (3)–(5) in place of full modular invariance. Let \(G_{\rm fin}(c)\) be its supremum gap, with zero included if needed. The theorem is

$$
\lim_{c\to\infty}\frac{G_{\rm fin}(c)}c
=\frac{1+1/U}{12}.
\tag{6}
$$

The upper proof also holds in the positive-measure relaxation. The lower proof uses finite positive integer spectra for every sufficiently large real \(c\). This is a supremum statement; no endpoint-attaining spectrum is claimed.

## The anchor gives the sharp upper slope

Since \(U\) is among the sampled heights, the thermal pair at \(U\) is included, either directly or as \(p=0\) in (3). Its primary kernel is

$$
H_U(E)=\sqrt U\,e^{-2\pi UE}
-U^{-1/2}e^{-2\pi E/U},
$$

and crossing requires

$$
\sum_\alpha d_\alpha H_U(E_\alpha)
=W_U:=U^{-1/2}e^{2\pi a/U}v(1/U)
-\sqrt U\,e^{2\pi aU}v(U).
\tag{7}
$$

Let \(p_c(E)=e^{-2\pi(a+E)}(E-b)\). For \(E>b\),

$$
\frac{H_U(E)}{p_c(E)}
=\sqrt U\,e^{2\pi a}
\frac{e^{uE}-U^{-1}e^{-wE}}{E-b},
\qquad
u=2\pi(1-U),\quad w=2\pi(U^{-1}-1).
\tag{8}
$$

The derivative of the last quotient has numerator

$$
e^{uE}[u(E-b)-1]
+U^{-1}e^{-wE}[w(E-b)+1].
$$

It is nonnegative for \(E\geq b+1/u\). If the shifted gap \(E_{\min}\) is at least this threshold, positivity and (5) imply

$$
W_U\geq A_c\frac{H_U(E_{\min})}{p_c(E_{\min})}.
\tag{9}
$$

Taking \(E_{\min}\geq\beta a\) with any fixed \(\beta>1/U\) contradicts (9) for large \(c\): its right-hand exponential rate per \(a\) is \(2\pi[1+(1-U)\beta]\), exceeding the left-hand rate \(2\pi/U\). Gaps below the monotonicity threshold already satisfy the asymptotic upper bound. This proves the upper half of (6), uniformly over the relaxed class.

For completeness, retaining the vacuum factors gives the sharper fixed-\(U\) bound

$$
E_{\min}\leq\frac aU+C_U+o(1),\qquad
C_U=\frac{\log[v(1/U)/(U^2v(1))]}{2\pi(1-U)}.
\tag{10}
$$

Indeed, at \(E=a/U+d\), the ratio of the right side of (9) to \(W_U\) tends to \(U^2v(1)e^{2\pi(1-U)d}/v(1/U)\). Monotonicity excludes each fixed \(d>C_U\). The error statement here is for fixed \(U\), not for a simultaneous limit \(U\to1\).

## Exact witnesses with the derivative included

Fix any

$$
0<\beta<1/U.
\tag{11}
$$

The construction will have shifted gap \(\beta a+o(1)\). It follows that every prescribed violating margin \(\varepsilon>0\) with \(12\varepsilon<1/U\) can be realized by first choosing \(12\varepsilon<\beta<1/U\).

### The old tiers and the new scalar tier

For each rational height \(y_j\), retain the parity-paired residue construction from [rational-cusp-route.md](rational-cusp-route.md): spins \(0,\pm1,\ldots,\pm\lfloor m/2\rfloor\), with common energy within each pair and preliminary tier energy \(a/y_j^2\). The inverse discrete Fourier vacuum targets satisfy

$$
T_{r,j}=\frac{v(1/y_j)}{my_j}
e^{2\pi a/y_j}[1+O(e^{-\kappa c})]>0.
$$

The even-grid residue \(r=m/2\) uses target \(T_{r,j}/2\) per member of the pair. Every other nonzero residue uses target \(T_{r,j}\) per member; spin zero occurs once.

For each additional thermal height \(t_\ell\), introduce just one scalar tier at \(a/t_\ell^2\). At any such hot height \(h\), the corresponding multiplicities have baseline size

$$
w_h^0\asymp e^{4\pi a/h}.
\tag{12}
$$

Finally introduce one additional scalar primary with preliminary shifted energy and real multiplicity

$$
E_*^0=\beta a,\qquad
w_*^0=\frac{A_c}{\beta a-b}e^{2\pi a(1+\beta)}.
\tag{13}
$$

Its contribution to the derivative row (5) is exactly \(A_c\). It will be the lightest tier, since \(\beta<1/U<1/U^2\).

### Exponential separation in the full system

Normalize every hot crossing row by its exact vacuum target, every multiplicity by its baseline, and the derivative row by \(A_c\). The same-height primary blocks are the identity after the fixed cosine transforms. A tier at a different height \(h'\) contributes to a hot row at \(h\) with exponential factor

$$
\exp\left[-\frac{2\pi a(h-h')^2}{h(h')^2}\right].
\tag{14}
$$

Crossing also includes the primaries at the cold image. If its height is \(Y>1\), the corresponding normalized tier exponent is

$$
2\pi a\left[\frac2{h'}-\frac{Y}{(h')^2}-\frac1h\right]
\leq-2\pi a\left(\frac1h-\frac1Y\right)<0.
\tag{15}
$$

All rational images have \(Y>1\) because \(y_j<m^{-2}\); the additional thermal images have \(Y=1/t_\ell>1\). Equation (15) is a normalized estimate. Cold contributions from an anchor near one need not be small before normalization.

The new scalar tier (13) contributes to a hot row with exponent

$$
2\pi a\left[1+\beta(1-h)-\frac1h\right]
=-2\pi a(1-h)\left(\frac1h-\beta\right)<0.
\tag{16}
$$

Its cold-image exponent is \(2\pi a[1+\beta(1-Y)-1/h]<0\). Conversely, a tier (12) contributes to the normalized derivative row with exponential factor

$$
\exp\left[-2\pi a\left(\frac1h-1\right)^2\right].
\tag{17}
$$

The derivative row uses factor two for every nonzero parity pair. The hot residue row uses factor two only at the even-grid self-residue and factor one for ordinary nonzero residues. All these finite factors are retained in the linear system and do not alter (14)–(17).

The finite normalized hot-plus-derivative system is therefore \((I+O(e^{-\kappa c}))u=\mathbf1\). Solving the full system first gives strictly positive real multiplicities and includes all cold-side primaries. The constants depend on the fixed sample set and \(\beta\).

### Integer rounding and energy correction

Round each shared per-spin multiplicity to a positive integer, retaining the same count for each parity pair. Every baseline grows exponentially by (12)–(13), so the normalized rounding residual is exponentially small. Hold all integer counts fixed and vary one energy per independent tier or parity pair.

The matching hot-row energy derivative is \(-2\pi h+o(1)\). In the matching derivative row, the new scalar tier has logarithmic derivative

$$
\frac{p_c'(E_*^0)}{p_c(E_*^0)}
=-2\pi+\frac1{\beta a-b}\longrightarrow-2\pi.
\tag{18}
$$

Every other derivative is exponentially small by (14)–(17). The actual image heights, rather than hot heights, enter derivatives of cold-side terms; all are fixed, so the bounds persist. The Jacobian has a uniformly bounded inverse, and second derivatives are uniformly bounded on a fixed small box. A contraction argument removes the rounding residual with energy corrections \(O(e^{-\kappa'c})\).

The resulting finite spectrum satisfies (3)–(5) exactly and has

$$
\Delta_1=(1+\beta)a+O(e^{-\kappa'c}).
\tag{19}
$$

Its bounded integer spins obey \(\Delta>|J|\) for large \(c\); hence both chiral weights are strictly positive. Positive integer multiplicity, the exact unique vacuum, local finiteness and all-temperature convergence hold. Taking \(c\to\infty\), then \(\beta\uparrow1/U\), proves the lower half of (6).

## The sampled error now has physical absolute precision

Let \(E_{\min}\) be the witness's shifted gap. Unlike the earlier finite witness, it obeys the exact derivative (5). Therefore

$$
M(1)\leq\frac{A_c}{E_{\min}-b}=O_\beta(1),
\qquad
|K_Y(\xi)|\leq\frac{A_c}{E_{\min}-b}
e^{2\pi a-2\pi E_{\min}(Y-1)},\quad Y\geq1.
\tag{20}
$$

Here \(K_Y(\xi)=\sum d\,e^{-2\pi YE}e^{2\pi iJ\xi}\). Both inequalities use the entire positive spectrum. At every rational point selected in (3), exact crossing gives

$$
\left|K_y(p/q)
-\frac1{qy}e^{2\pi aY}v_{r/q}(Y)
+e^{2\pi ay}v_{p/q}(y)\right|
\leq\frac{A_c}{qy(E_{\min}-b)}
e^{2\pi a-2\pi E_{\min}(Y-1)},
\quad Y=\frac1{q^2y},
\tag{21}
$$

where \(v_x(y)=|1-e^{2\pi ix-2\pi y}|^2\) and \(rp\equiv-1\pmod q\). Thus the witness meets the same absolute transformed-heavy bound that modularity would impose at these sample points. The additional thermal anchors have the analogous bound.

This supplies no crossing estimate between the sampled points. In particular, when \(\beta>1\), the new scalar tier violates the modular high-temperature exponential bound at unsampled heights \(1/\beta<h<1\): its exponent \(2\pi a[1+\beta(1-h)]\) exceeds \(2\pi a/h\). The theorem does not claim the high-temperature consequences that require full \(S\) crossing.

Every witness is nonmodular even without this last observation. At fixed constructed \(c\), its finite primary sum makes \(F(iy)=O(\sqrt y)\) as \(y\downarrow0\), while exact \(S\) crossing and the isolated vacuum would require \(y^{-1/2}e^{2\pi a/y}\). Matching (5) has removed the earlier first-derivative defect, not this full-cusp failure.

## Every nonnegative additive repair pays a thermal cost

This section has separate quantifiers. Fix \(Q\geq2\) and \(\varepsilon>0\), and use the signed finite-denominator joint densities \(\nu_{Q,a,J}\) defined in [rational-arc-model.md](rational-arc-model.md), including its ordinary spin-zero subtraction. Put

$$
E_0=\varepsilon c+\frac1{12},\qquad
\mu_{B,J}(dE)=\mathbf1_{E\geq E_0}\nu_{Q,a,J}(E)dE.
$$

The baseline has support \(E>|J|\); its total variation converges at every positive temperature. Its reduced function, including the vacuum, is denoted \(F_B\).

Let \(\sigma_c\) be any nonnegative spectral measure with all-temperature convergence such that \(\mu_B+\sigma_c\) is nonnegative and has the required gap. The addition can have arbitrary spin distribution and need not be a polynomial packet. Denote its positive reduced thermal contribution by

$$
\mathcal H_c(y)=\sqrt y\sum_J\int e^{-2\pi yE}\,\sigma_{c,J}(dE).
\tag{22}
$$

Then, at every fixed \(y>0\),

$$
\liminf_{c\to\infty}\frac1c\log\mathcal H_c(y)
\geq H_\varepsilon(y):=
\sup_{j\geq\varepsilon}
\left[\pi\sqrt{\frac j{24}}-2\pi yj\right].
\tag{23}
$$

Explicitly,

$$
H_\varepsilon(y)=
\begin{cases}
\displaystyle\frac{\pi}{192y},
&y\leq(384\varepsilon)^{-1/2},\\[5pt]
\displaystyle\pi\sqrt{\frac\varepsilon{24}}-2\pi\varepsilon y,
&y\geq(384\varepsilon)^{-1/2}.
\end{cases}
\tag{24}
$$

### A simultaneous large-charge odd-spin edge

Choose odd positive integers \(J_c\) with \(J_c/c\to j>\varepsilon\). Define

$$
\begin{aligned}
X_c&=2\pi\sqrt{2aJ_c},\\
z_c&=\exp\{-\pi[\sqrt{2aJ_c}-\sqrt{2(a-2)J_c}]\}
\longrightarrow e^{-\pi\sqrt{24j}}\in(0,1),\\
s_c&=\frac{e^{-X_c/2}}{4\pi^2(1-z_c)}.
\end{aligned}
\tag{25}
$$

At \(E=J_c+s_ct\), uniformly for \(t\) in a fixed compact subset of \((0,\infty)\), the first two denominator densities obey

$$
\begin{aligned}
\nu_{1,a,J_c}(E)
&=\frac{2\sqrt2\pi^2}{\sqrt{J_c}}
(1-z_c^2)e^{X_c}\sqrt{s_ct}\,[1+o(1)],\\
\nu_{2,a,J_c}(E)
&=-\frac{(1+z_c)e^{X_c/2}}
{\sqrt{2J_c}\sqrt{s_ct}}\,[1+o(1)].
\end{aligned}
\tag{26}
$$

These are simultaneous \(c,J_c\to\infty\) estimates, not the fixed-\(a\) edge expansion reused without control. In the denominator-one factorization, the large chiral difference is \(\tfrac12(1-z_c^2)e^{X_c}[1+o(1)]\); the small difference is \(4\pi^2s_ct[1+o(1)]\), since \(a s_c\to0\). For odd \(J_c\), denominator two has Kloosterman signs \((-1,1,1)\), so its large chiral sum is \(\tfrac12(1+z_c)e^{X_c/2}[1+o(1)]\), and its small chiral sum is \(2[1+o(1)]\). This proves (26) with the common threshold factor included.

With

$$
B_c=\frac{(1+z_c)e^{X_c/2}}{\sqrt{2J_cs_c}},
$$

their sum is \(B_c[\sqrt t-t^{-1/2}+o(1)]\). Every fixed denominator \(q\geq3\) is smaller than \(B_c\) by \(O_Q(e^{-X_c(1/2-1/q)})\). Thus \(\nu_{Q,a,J_c}\) is negative throughout \(1/4\leq t\leq1/2\) for large \(c\). Its negative mass on this slab is

$$
\begin{aligned}
D_c(j)&=(I+o(1))B_cs_c,\\
I&=\int_{1/4}^{1/2}(t^{-1/2}-\sqrt t)dt
=\frac{10\sqrt2-11}{12}>0,\\
B_cs_c&=
\frac{1+z_c}{2\pi\sqrt{2J_c}\sqrt{1-z_c}}
e^{X_c/4},\\
\lim_{c\to\infty}\frac1c\log D_c(j)
&=\pi\sqrt{\frac j{24}}.
\end{aligned}
\tag{27}
$$

The entire slab lies above \(E_0\) because \(j>\varepsilon\). Positivity of \(\mu_B+\sigma_c\) forces the nonnegative addition to dominate the negative measure on that slab. Thermal weighting then gives the lower rate \(\pi\sqrt{j/24}-2\pi yj\). Taking the supremum over fixed \(j>\varepsilon\) proves (23), including a boundary maximum by continuity. The optimizing spin density is \(j=1/(384y^2)\) when that point lies above \(\varepsilon\), proving (24).

### Comparison with the permitted absolute error

Let \(R_\varepsilon=\pi\sqrt{\varepsilon/3}\). For fixed \(0<y<1\) with \(y\sqrt{12\varepsilon}<1\), the signed baseline discrepancy satisfies

$$
\limsup_{c\to\infty}\frac1c
\log|F_B(iy)-V^{[a]}(i/y)|
\leq B_\varepsilon(y):=
\max\left\{\frac{\pi y}{6},\,
2R_\varepsilon-2\pi\varepsilon y\right\}.
\tag{28}
$$

To check the first rate, use the ordinary parameter-zero orbit difference from the arc-model note. At \(x=0\), the principal row is \((1,0)\). Every other row has \(d\ne0\), image height at most \(y/d^2\), and a summable height power of order \(3/2\). Their total rate is at most \(\pi y/6\). The direct vacuum has that rate as well; the parameter-zero terms have rate zero. Deleting the spectrum below \(E_0\) has total-variation rate at most \(2R_\varepsilon-2\pi\varepsilon y\), by the integrated all-spin estimate in the same note. This proves (28).

By contrast, the gap, the exact self-dual derivative and thermal crossing would require the absolute discrepancy to have rate at most

$$
G_\varepsilon(y)=\frac\pi6
-2\pi\varepsilon(1/y-1).
\tag{29}
$$

This is the full transformed-heavy allowance, rather than a relative error compared with the principal vacuum. Whenever

$$
H_\varepsilon(y)>
\max\{B_\varepsilon(y),G_\varepsilon(y)\},
\tag{30}
$$

the positive addition in (22) overwhelms the baseline discrepancy. The reverse triangle inequality and (23), (28) give

$$
\liminf_{c\to\infty}\frac1c
\log|F_B(iy)+\mathcal H_c(y)-V^{[a]}(i/y)|
\geq H_\varepsilon(y)>G_\varepsilon(y).
\tag{31}
$$

The conditions hold for every sufficiently small fixed \(y\). One explicit sufficient choice is

$$
0<y<\min\left\{
Q^{-2},\frac{\sqrt3}{384\sqrt\varepsilon},
\frac1{32(1+12\varepsilon)}\right\}.
\tag{32}
$$

It ensures the first case of (24), \(H_\varepsilon>2R_\varepsilon\), \(H_\varepsilon>\pi y/6\), and \(H_\varepsilon>\pi/6+2\pi\varepsilon>G_\varepsilon\), as well as the assumption in (28). Thus no nonnegative additive repair can meet absolute thermal precision at such a height. This exclusion is independent of any behavior at the other rational arcs.

### Scope of the repair obstruction

The statement concerns nonnegative additions to the specified signed continuum. It includes all choices of the positive spin packets used previously and every other nonnegative repair, with arbitrary correlations between spins. It does not assume that a repair is the minimal clipping of the negative part.

A purely additive repair still retains the baseline's positive continuous component, so it cannot by itself produce a wholly atomic spectrum. However, any subsequent discretization whose reduced thermal error is \(O_y(\operatorname{poly}(c))e^{-2\pi yE_0}\) inherits (31), since that loss has rate \(-2\pi\varepsilon y<H_\varepsilon(y)\) under (32). This includes the spinwise quantile construction of the arc-model note. It is not an exclusion of arbitrary positive integer spectra.

For a general signed redistribution \(\tau_c\) with \(\mu_B+\tau_c\geq0\), the same edge argument forces the positive part \(\tau_c^+\) to have thermal mass rate at least \(H_\varepsilon(y)\). If the final function meets (29), then (28) forces the negative part \(\tau_c^-\) to have thermal mass rate at least \(H_\varepsilon(y)\) as well. Such cancellation is allowed. In particular, replacing a positive continuous component by an atomic measure already involves signed redistribution. These total-variation costs do not yield a norm bound on the actual modular remainder.

## Remaining question

The coupled finite witnesses attain exact crossing and the physical absolute error at the sampled cusps, even after imposing the first thermal derivative and fixed thermal anchors. Their sharp finite-system barrier shows that those additions cannot prove C. The additive-repair theorem independently excludes a broad way of improving the leading-arc comparator to full absolute precision.

What remains is the interaction of an increasing family of crossing constraints with signed spectral redistribution, or an inequality for the actual physical remainder. Neither the finite witness nor the nonnegative-repair obstruction controls that interaction. No conclusion about \(\Gamma_{\mathrm{nc}}\), existence of a full modular high-gap spectrum, or C follows.

## Verification

The enlarged finite witness and the monotone upper bound received two independent algebra reviews. They checked the additional scalar tier, exact vacuum factors, merged duplicate heights, parity factors, normalized cold contributions, full energy Jacobian and integer correction. The fixed-\(U\) correction in (10) is an upper bound only; its attainability and uniformity as \(U\to1\) are not asserted.

The simultaneous odd-spin edge, integrated negative mass, optimized thermal rate, baseline discrepancy, explicit height condition and measure-theoretic repair scope were independently checked by two reviewers. The proof uses no numerical optimization and does not infer exact crossing from relative arc accuracy.
