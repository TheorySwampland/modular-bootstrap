# Retuning the two degrees does not remove the radial obstruction

Changing the Padé degree and the turning multiplicity cannot repair the present transport family while retaining its actual positive target box and its polynomial orthogonality budget. The box itself limits how much turning multiplicity can be added. Throughout the remaining parameter range, the complete turning coefficient still forces a genuine real-window response above the required cap.

This conclusion covers the original unit-atom source and the scalar-cut modification with its prescribed large integer multiplicity. It concerns this fixed geometry and this transport formula. It does not exclude a different denominator, projection scheme, source modification, or target geometry.

The [entry](../ENTRY.md) was read in full. The new parameter restriction is proved in [transport-degree-tradeoff.md](transport-degree-tradeoff.md). The complete coefficient and real-interval mechanism are the established results in [radial-turning-coefficient.md](radial-turning-coefficient.md) and [radial-window-obstruction.md](radial-window-obstruction.md). This note keeps their parameter dependence rather than repeating those proofs. No old numerical certificate is rerun.

## Retuned family

Keep the geometry

$$
\beta=.36,\quad\kappa=.15,\quad s=.23,\quad z=.28,
\quad c=.255,\quad d=.025,\quad p_0=4.2,
\tag{1}
$$

and the same actual Padé construction, with

$$
\frac ma\longrightarrow\lambda>0,\qquad
\frac Ka\longrightarrow\rho\ge0,\qquad
D=L_a\mathcal P_\Lambda t^KQ_{m,a},\qquad
n=m+\deg L_a+2K+68 .
\tag{2}
$$

For the modified family use exactly
\(\widetilde D=(c+d\xi)\mathcal P_\Lambda(t)D\) and
\(\widetilde n=n+140\), with the scalar-cut integer selected by the same rule. Assume the corresponding finite-\(a\) polynomial degree budget holds. Its limiting necessary inequality is \(4\rho\le\lambda\).

Write

$$
\begin{gathered}
\nu=\lambda+2\rho,\qquad
C_\beta=4\pi\sqrt\beta,\qquad
R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right],\\
g_0=\operatorname{arcosh}p_0,\qquad
j_{\rm edge}
=2\int_{-1}^1
\log\left(1+\frac{\sqrt{2p_0}}{\sqrt{p_0-x}}\right)d\tau(x).
\end{gathered}
\tag{3}
$$

The actual coupled target measure \(\tau\) is independent of \(\lambda\) throughout the admitted sampling range: its fixed-point equation involves the ratio \((2m+1)/m\to2\), not \(m/a\). The same is true of its Padé gain \(g_{\rm act}\).

Suppose the retuned source obeys the actual target box. The companion necessary-tradeoff theorem first uses only the location of the Padé roots to force \(\lambda<.260\). This lies inside the established varying-denominator sampling range, so the actual coupled potential applies. Its sharper box restriction gives

$$
\lambda<.232.
\tag{4}
$$

The exact actual derivative rate is still \(R_0-2\lambda g_{\rm act}\). If it exceeds \(C_\beta\), the desired full inverse cap already fails on that derivative. In the only remaining case,

$$
R_0-2\lambda g_{\rm act}\le C_\beta,
\tag{5}
$$

the actual box and the existing bound \(g_{\rm act}<1.774\) imply

$$
\boxed{
.220<\lambda<.232,\qquad
0\le\rho<.006,\qquad
\nu<.244 .
}
\tag{6}
$$

These constants are deliberately loose. The companion note gives the sharper necessary upper bound \(\rho<.005093\). The following argument needs only (6).

## Uniform complete coefficient

Let \(F_a(u)\) be the complete signed raw response to the scale \(\beta+u\), normalized by \(e^{4\pi\beta a}\), as in equation (17) of the original obstruction note. It uses the retuned \(D,n\), or their prescribed modified versions. Put

$$
k_a=K+2,\qquad c_{k_a,a}=[u^{k_a}]F_a(u).
\tag{7}
$$

The complete turning-coefficient calculation retains the same exact exponent:

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|c_{k_a,a}|
 =R_{\rm jet}(\lambda,\rho)
 :=R_0-\lambda j_{\rm edge}
-\rho\log(\beta-\kappa).
}
\tag{8}
$$

The relevant uniform margins are recorded here to check that no discarded term becomes leading after retuning.

First, the source endpoint phase now has degree coefficient \(\nu<.244\). Its derivative remains greater than \(5\) on the retained source interval. The positive source concentration and the full-spin comparison therefore hold with the same proof. The modified multiplicity remains comparable to \(a^{-1}e^{4\pi\sqrt\kappa a}\); its atom is again \(O(a^{-1/2})\) of the positive full-spin endpoint integral. The actual edge error has rate zero, and its denominator transfer is \(-\lambda j_{\rm edge}\), by the same logarithmic-integrability argument.

Second, the target-square suppression exponent becomes

$$
\begin{aligned}
\mathfrak d(\lambda,\rho)
&=4\lambda\log[2(p_0-1)]-2(\lambda+2\rho)g_0\\
&>.60
\qquad\text{throughout (6)}.
\end{aligned}
\tag{9}
$$

The modified finite-factor identity for the target Cauchy integral is unchanged, so (9) applies to both source variants.

Third, the Cauchy radius \(k_a/8\) for the analytic scale-transfer coefficient remains inside the established disk of radius \(a/1000\), since \(\rho<.006<.008\). Its normalized coefficient cost is

$$
\sigma(\rho)=
\begin{cases}
\rho\log(32\pi e/\rho),&\rho>0,\\
0,&\rho=0.
\end{cases}
\qquad
0\le\sigma(\rho)<.065 .
\tag{10}
$$

Consequently the polynomial-times-Padé-error part of the complete coefficient has rate at most
\(R_0-2\lambda g_{\rm act}+\sigma(\rho)<7.605\)
under (5). The other source-side Padé term has rate at most
\(C_\beta-\rho\log(\beta-\kappa)<7.550\).
These are strict bounds for the complete source integrals, including the modified atom.

Finally,

$$
j_{\rm edge}
\le
2\log\left(1+\sqrt{\frac{2p_0}{p_0-1}}\right)
<1.927
\tag{11}
$$

and \(R_0>8.322\), while \(-\rho\log(\beta-\kappa)\ge0\). Thus the endpoint term has the uniform lower rate

$$
R_{\rm jet}(\lambda,\rho)
>8.322-.232(1.927)>7.875 .
\tag{12}
$$

The competing source terms in (9)–(10) are exponentially smaller. This proves that (8) remains the exponent of the complete coefficient, not merely of its endpoint component.

The formulas include \(\rho=0\). In that case \(k_a=o(a)\), the factorial quotient in the exact turning residue has zero exponential rate, and both coefficient costs in (10) and below tend to zero. Bounded \(K\) causes no extra exponential factor. No claim about the first nonzero paired boundary derivative is needed here.

## Real interval and physical normalization

Fix again

$$
\delta=10^{-6},\qquad r=\frac1{4000\pi},\qquad
N_a=\lceil a\rceil .
\tag{13}
$$

The analytic ratio bound is independent of \(m,K\). The whole-source amplification has exponent \(R_0+\nu g_0\), so (6) gives

$$
\sup_{|u|\le r}|F_a(u)|
\le e^{(R_0+\nu g_0+.008+o(1))a},
\qquad R_0+\nu g_0<8.84 .
\tag{14}
$$

The degree-\(N_a\) Taylor truncation preserves \(c_{k_a,a}\). Its uniform error on \([-\delta,0]\) has rate at most
\[
R_0+\nu g_0+.008+\log(4000\pi\delta)<4.50.
\]

The endpoint polynomial inequality already proved in the obstruction note gives the coefficient-to-supremum cost

$$
\mathfrak m(\rho)=
\begin{cases}
\rho\left[2+\log\frac1{\rho^2\delta}\right],&\rho>0,\\
0,&\rho=0.
\end{cases}
\qquad
\mathfrak m(\rho)<.157
\quad(0\le\rho<.006).
\tag{15}
$$

This function is increasing on the displayed range. For \(\rho=0\), the same conclusion follows directly from
\((4N_a^2/\delta)^{k_a}/(2k_a)!\):
the normalized logarithm is bounded by a constant times
\((k_a/a)[1+\log(a/k_a)]\), which tends to zero.

Subtracting the exponentially smaller Taylor tail therefore yields

$$
\liminf_{a\to\infty}\frac1a\log
\sup_{-\delta\le u\le0}|F_a(u)|
\ge R_{\rm jet}(\lambda,\rho)-\mathfrak m(\rho)
>7.718 .
\tag{16}
$$

The physical windows and their upper energy estimate are independent of the transport degrees. Thus their real normalization loses at most \(4\pi\delta<.000013\), exactly as before.

For clarity, the actual-to-raw source error also remains strictly smaller after retuning. Its larger exponent is

$$
L_2(\nu)
=\Phi_\beta(\kappa)+\nu g_0-f_\beta(z)+\chi_*
<6.91,
\qquad
\chi_*=.19897767703\ldots ,
\tag{17}
$$

using the unchanged real-axis replacement formula in [generic-response-projection.md](generic-response-projection.md) and \(\nu<.244\). The physical discarded-tail replacement is smaller than this, and the complete low block still has rate below \(5\). The fixed augmentation changes no exponent. Its atom fits the same source entropy bound by the retained multiplicity comparison.

Equations (12), (15)–(17) now give, for either retuned source,

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log
\sup_{\beta-10^{-6}\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},h_a\rangle|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
>7.71>C_\beta .
}
\tag{18}
$$

This statement applies whenever the actual box, orthogonality budget, and derivative-compatible condition (5) hold. If (5) fails, the derivative itself gives the strict inverse-norm obstruction. The two cases exhaust all fixed positive linear Padé degrees and nonnegative limiting turning multiplicities admitted by this transport family.

The tradeoff is therefore necessary and incompatible with the desired cap: increasing \(\rho\) enough to evade the present real-interval estimate would violate the actual target box before it could help. Retuning \(\lambda\) downward instead loses the derivative cap. This conclusion is specific to the present algebraic transport family; a successful construction must change more than these two degree constants.
