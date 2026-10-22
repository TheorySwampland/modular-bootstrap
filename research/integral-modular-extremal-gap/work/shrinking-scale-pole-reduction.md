# Pole reduction on the shrinking genuine scale

The finite-pole reduction extends from fixed scale jets to the genuine windows

$$
H=B-\tau\sqrt a,\qquad 0\le\tau\le T,
$$

for every fixed $T$. The entire nonpolynomial remainder is superexponentially small after the complete physical spin sum. The direct Padé error and its target projection retain their strict rates below $7.522$. The moving turning cut is also superexponentially small for physical shifts $\delta\le c_0\log a$.

The resulting ledger retains every integrated determinant pole and the full turning cut at $\delta>c_0\log a$. Those are the two remaining terms; the fixed-jet restriction on the entire remainder is removed. No estimate for the large-shift cut is inferred from its bounded-shift part.

The [entry](../ENTRY.md) was read in full. All source and operator conventions are those of [finite-shift pole reduction](finite-shift-pole-reduction.md) and [the finite-shift source ledger](finite-shift-source-ledger.md). The actual origin amplitude is treated in [the integrated origin column](integrated-origin-column.md), and the local macroscopic Bessel columns in [the macroscopic pole calculation](macroscopic-pole-bessel.md). This note changes no denominator, projection degree, weight, or scalar multiplicity. The new scale-uniform deduction awaits independent review.

## Exact moving-scale decomposition

Retain $B=\beta a$, $\beta=.36$, $\Lambda=4\pi B$, $m=\lfloor .227a\rfloor$, $K=\lfloor\rho a\rfloor$, $\rho=.0001$, and

$$
N=m+k_a+2K+208.
\tag{1}
$$

Every physical nonscalar row satisfies

$$
0\le\delta=\frac{J^2}{4B}\le\frac a{64},\qquad
r=\frac\delta{ad}\le\frac58,
\qquad E'=E-\delta.
\tag{2}
$$

Let $a_{H,\delta},b_{H,\delta}$ be the exact paired Bessel transfer coefficients, and retain the actual translated Padé logarithmic-derivative error $e_r=r_{1,r}-r_{1,r}^{\mathrm P}$. Define

$$
\begin{aligned}
Y_{H,\delta}
&=P_\delta U_\delta
\left(a_{H,\delta}+b_{H,\delta}r_{1,r}^{\mathrm P}\right),\\
Z_{H,\delta}&=P_\delta U_\delta b_{H,\delta}e_r.
\end{aligned}
\tag{3}
$$

The exact row identity is

$$
(I-\mathcal T_\delta)V_H
=\frac{\Pi_B(E')}{P_\delta(E)}
\left[Z_{H,\delta}-\Pi_NZ_{H,\delta}
+(I-\Pi_N)Y_{H,\delta}\right].
\tag{4}
$$

The base determinant denominator is independent of $H$. Retain every principal part of $Y_{H,\delta}$ at its determinant zeros, with its actual multiplicity, and denote their sum by $\operatorname{PP}Y_{H,\delta}$. At a collision with a spectral node, this means the principal part of the actual rational model, not a separately evaluated off-support residue formula.

The paired transfer's remaining cut joins $E'=H-\delta$ to $E'=B$. Take a counterclockwise contour $\Gamma_{H,\delta}$ enclosing this segment and no determinant zero, and set

$$
C_{H,\delta}(\xi)
=\frac1{2\pi i}\oint_{\Gamma_{H,\delta}}
\frac{Y_{H,\delta}(q)}{\xi-q}\,dq,
\qquad
\mathcal H_{H,\delta}
=Y_{H,\delta}-\operatorname{PP}Y_{H,\delta}-C_{H,\delta}.
\tag{5}
$$

The function $\mathcal H_{H,\delta}$ is entire. It need not be a polynomial when $H\ne B$. The paired nature of the transfer is essential: the two companion-branch monodromies cancel beyond both turning points, leaving only the segment just specified. Endpoint singularities are included inside $\Gamma_{H,\delta}$.

For estimates, one may use a circle in the $E'$ plane centered at $B$ with radius

$$
R_{\rm cut}=2(T\sqrt a+\delta+1).
\tag{6}
$$

For all sufficiently large $a$, this circle encloses the cut and no determinant zero, uniformly for (2). Indeed, its radius is at most $a/32+o(a)$, whereas the macroscopic determinant zeros have distance $B+O(1)$ from $B$, and the origin zeros have the same limiting distance. Its target-coordinate image remains a fixed distance to the right of $[-1,1]$ and of every retained physical source point.

## Uniform transfer growth on a large circle

Use an outer target-coordinate circle $|\xi|=R$, with $R$ larger than a fixed constant. There $|E|\asymp aR$. The two Bessel phase arguments are

$$
z_H(E)=4\pi\sqrt{H(H-E)},\qquad
z_B(E-\delta)=4\pi\sqrt{B(B-E+\delta)}.
\tag{7}
$$

Choosing their square-root branches consistently on each sector gives

$$
|z_H-z_B|
\le C_T\left[
\sqrt a\sqrt R+\frac{\sqrt a+\delta}{\sqrt R}\right].
\tag{8}
$$

For example, subtract their squares and divide by their sum. The squared difference is $16\pi^2[(H-B)(H+B-E)-B\delta]$, while the sum has magnitude comparable to $a\sqrt R$ on these sectors.

Every paired transfer numerator is a cross product of the two Bessel solutions, or a fixed base-parameter derivative of such a cross product. Its exponential factors are therefore differences of the two arguments in (7). In adjacent sectors the exact constant connection matrices change both bases together, so the cross product is unchanged and no sum-of-actions exponential appears. Fixed coefficient polynomials, base derivatives, and the exact determinant denominator contribute only fixed powers of $a$ and $R$ outside a fixed circle containing their zeros. The normalization ratio contributes $e^{O_T(\sqrt a)}$.

Consequently, for fixed constants $C_1,C_2$,

$$
|a_{H,\delta}|+|b_{H,\delta}|
\le a^{C_1}R^{C_2}
\exp\!\left\{C_T\left[
\sqrt a+\sqrt a\sqrt R+
\frac{\sqrt a+\delta}{\sqrt R}\right]\right\}
\tag{9}
$$

on the outer circle, uniformly over the full physical range (2). In particular, at $R=a$ the exponential cost is $e^{O_T(a)}$. The term from a physical translation of order $a$ is only $O(\sqrt a)$ there.

This argument bounds the paired transfer. Bounding its two unpaired Bessel products separately by their sum of absolute actions would not give (9).

## Actual Padé numerator bound

Fix a retained physical source point $E$ on a row satisfying (2), and write $\xi_E=(E/a-c)/d<-1$. Every zero of the actual $Q_{r,a}$ is to the right of the target. Hence

$$
\sup_{[-1,1]}|Q_{r,a}|\le|Q_{r,a}(\xi_E)|,
\qquad
\sup_{|\xi|=R}|Q_{r,a}(\xi)|
\le(CR)^m|Q_{r,a}(\xi_E)|.
\tag{10}
$$

The second bound follows root by root; the source-to-root distance has a uniform positive lower bound. No upper bound on the largest Padé root is required.

The actual Padé equations imply that its numerator $A_{r,a}$ is the weighted polynomial projection of $Q_{r,a}F_r$ onto degrees at most $m-1$, using the unchanged positive target weight. That weight has bounded condition number after scalar normalization, uniformly over (2), while $F_r$ has a polynomial bound on the target. Weighted norm contraction, followed by the ordinary polynomial extrapolation inequality, gives

$$
\sup_{|\xi|=R}|A_{r,a}(\xi)|
\le\operatorname{poly}(a)(CR)^m
|Q_{r,a}(\xi_E)|.
\tag{11}
$$

Multiplication by $P_\delta U_\delta$ in (3) cancels the $Q_{r,a}$ and shifted finite-polynomial denominators in $r_{1,r}^{\mathrm P}$ exactly. The turning factors have normalized outer-circle bound $(CR)^K$, and every remaining fixed-degree factor costs a fixed power of $a,R$. Combining (9)–(11), one obtains at $R=a$

$$
\sup_{|\xi|=a}
\frac{|Y_{H,\delta}(\xi)|}{|P_\delta(E)|}
\le e^{O_T(a)}a^{m+K+k_a+C_0},
\tag{12}
$$

where $C_0$ is fixed. The estimate is uniform over all physical rows and their retained source points.

## Entire remainder over every physical row

Subtracting the principal parts and the cut in (5) preserves the bound (12), after enlarging $C_0$ and its $O_T(a)$ constant. Here is the required uniformity.

All determinant poles remain in a fixed target-coordinate compact set. Their base locations have fixed algebraic asymptotic expansions; the origin separations can cost powers of $a$, and the nonreal and real macroscopic zeros are simple and separated. Cauchy bounds for their complete principal parts therefore cost at most $e^{O_T(a)}$ after division by $P_\delta(E)$. This estimate uses the canceled polynomial numerator from (11), so it does not divide by a Padé value at a possible spectral collision.

On the cut contour (6), all normalized energies stay in a fixed compact set. The Bessel arguments have size $O_T(a)$ uniformly over (2), the base determinant has no zero there, and the canceled numerator estimates cost $e^{O_T(a)}$. Thus the contour integral defining $C_{H,\delta}$ also has outer-circle norm $e^{O_T(a)}$ relative to $P_\delta(E)$. Its norm need not be small for this subtraction argument.

It follows that

$$
\sup_{|\xi|=a}
\frac{|\mathcal H_{H,\delta}(\xi)|}{|P_\delta(E)|}
\le e^{O_T(a)}a^{D_a},
\qquad D_a=m+K+k_a+C_0.
\tag{13}
$$

Subtract the Taylor polynomial of $\mathcal H_{H,\delta}$ through degree $N$. It is exactly reproduced by $\Pi_N$. Cauchy's estimate from $|\xi|=a$ to the fixed compact containing the target and all retained source coordinates gives a factor $a^{-N-1}e^{O(N)}$. The exterior Legendre projection adds only another $e^{O(N)}$. Therefore

$$
\frac{|(I-\Pi_N)\mathcal H_{H,\delta}(\xi_E)|}{|P_\delta(E)|}
\le\exp[-K\log a+O_T(a)].
\tag{14}
$$

The fixed difference $208-C_0$ does not change this estimate. The positive-zero product, the accepted complete retained-source integral bounds, the scalar multiplicity when present, and the $O(a)$ physical spin rows cost $e^{O(a)}$ in total. Thus the whole entire contribution satisfies

$$
\boxed{
\sup_{0\le\tau\le T}
\left|e^\Lambda\sum_{J\ne0}\int
\frac{\Pi_B(E-\delta_J)}{P_{\delta_J}(E)}
(I-\Pi_N)\mathcal H_{H,\delta_J}\,d\mu_{a,J}^{>}(E)\right|
\le\exp[-\rho a\log a+O_T(a)].
}
\tag{15}
$$

This is uniform over the entire physical shift range $\delta_J\le a/64$. It requires no Taylor truncation in the physical translation and no growing list of fixed scale-jet estimates.

## The moving cut on logarithmic shifts

Fix $c_0>0$. If $0\le\delta\le c_0\log a$, equation (6) gives $R_{\rm cut}=O_{T,c_0}(\sqrt a)$. On this contour the turning factors, relative to the retained source, satisfy

$$
\left|\frac{B-E'}{B+\delta-E}\right|^K
\le(C_{T,c_0}a^{-1/2})^K.
\tag{16}
$$

All other factors in the cut integral and its exterior Legendre projection have the same coarse $e^{O_{T,c_0}(a)}$ bounds used above. For example, the individual Bessel arguments are now $O_{T,c_0}(a^{3/4})$, and their common normalization and exact determinant denominator add at most an exponential $e^{O(a)}$ cost. The contour stays uniformly separated from target and source coordinates.

After the complete retained-source sum over these rows,

$$
\boxed{
\sup_{0\le\tau\le T}
\left|e^\Lambda\sum_{\delta_J\le c_0\log a}\int
\frac{\Pi_B(E-\delta_J)}{P_{\delta_J}(E)}
(I-\Pi_N)C_{H,\delta_J}\,d\mu_{a,J}^{>}(E)\right|
\le\exp\left[-\frac\rho2 a\log a+O_{T,c_0}(a)\right].
}
\tag{17}
$$

For $\delta$ of order $a$, the same turning ratio gives only an exponential gain. Equation (17) does not bound that part of the cut; it remains in the ledger below with its full sign and spin dependence.

## Direct error and target projection at the moving scale

On the physical source and target, the scale displacement changes each Bessel phase by $O_T(\sqrt a)$ uniformly over (2). The fixed-scale paired estimates therefore extend to

$$
\begin{aligned}
|b_{H,\delta}(E-\delta)|
&\le\operatorname{poly}(a)e^{8.23\delta+O_T(\sqrt a)},
&&\epsilon_0a\le E\le\kappa a,\\
|b_{H,\delta}(E-\delta)|
&\le\operatorname{poly}(a)e^{13.33\delta+O_T(\sqrt a)},
&&sa\le E\le za.
\end{aligned}
\tag{18}
$$

The base determinant remains separated from these compact real ranges. The direct error still costs at most $e^{16.46\delta+O_T(\sqrt a)}$ and the target projection at most $e^{21.56\delta+O_T(\sqrt a)}$. Their actual positive Padé error bounds are independent of $H$ and remain uniform for $r\le5/8$.

The complete Gaussian spin estimate, the endpoint monotonicity, and the integrated signed-MWK remainder argument from equations (27a)–(27f) of the finite-shift reduction therefore apply unchanged at the exponential-rate level. They give, uniformly in $0\le\tau\le T$,

$$
R_{\rm direct}<7.521824,\qquad R_{\rm projection}<7.39.
\tag{19}
$$

The additional $e^{O_T(\sqrt a)}$ factor has zero exponential rate. This argument retains the full target-weight mismatch; it does not claim that its projection vanishes at a moving scale.

## Actual scalar row

The prescribed scalar denominator contains the fixed square $\mathcal P_\Lambda^2$. It clears every determinant denominator in the exact moving-scale pair, so no finite determinant principal part survives on that row. Its entire part is no longer generally a polynomial, but the added fixed degree only changes $C_0$ in (13); the bound (15) still applies. Its moving cut has $\delta=0$ and is covered by (17).

The scalar direct error and target projection obey (19) by the same estimates, with the scalar finite-factor ratios bounded on the retained source and target. The prescribed integer multiplicity $M\asymp a^{-1}e^{4\pi\sqrt\kappa a}$ is included in the source endpoint bound. Its exact rounding, the low block, and the scalar-cut coordinate retain their separate identities from the source ledger. No scalar operator is replaced by a nonscalar zero-shift continuation.

## Scale-uniform retained-source ledger

Let $\mathfrak B_a^{>}(\tau)$ be the complete retained raw genuine-window source at $H=B-\tau\sqrt a$, normalized by $e^\Lambda$, with the prescribed scalar measure and atom. Let $\mathfrak P_a(\tau)$ be the sum of every actual nonscalar determinant principal part integrated with its exact row weight, including multiplicity. Let $\mathfrak C_a^{>c_0\log a}(\tau)$ retain the complete nonscalar turning-cut contribution on the complementary shifts. Then

$$
\boxed{
\mathfrak B_a^{>}(\tau)
=\mathfrak P_a(\tau)
+\mathfrak C_a^{>c_0\log a}(\tau)
+\mathfrak E_a(\tau),
\qquad
\limsup_{a\to\infty}\frac1a
\log\sup_{0\le\tau\le T}|\mathfrak E_a(\tau)|<7.522.
}
\tag{20}
$$

The error includes the entire remainder over every physical row, the logarithmic-shift cut, the all-spin direct and target-projection errors, and the complete retained scalar row. Replacing the normalization by $e^{4\pi H}$ multiplies the identity by $e^{-4\pi\tau\sqrt a}$ and leaves all asserted exponential rates unchanged.

The explicit origin amplitude and the Bessel pole-column expansions can now be used at the same genuine scales as (20). A complete lower bound still requires control of cancellation with all other integrated pole columns and with the large-shift turning cut. Equation (20) isolates those terms without treating an isolated origin contribution as the complete source.
