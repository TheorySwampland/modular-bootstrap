# Old thermal source capacity

Preserving the first thermal crossing coordinate by thermal-mean rounding does not remove the need to budget the actual old source. The accepted Peano formula in [thermal-pair-obstruction.md](thermal-pair-obstruction.md) gives a one-sign defect in the third physical coordinate. This note compares that measured defect with the total nonlinear response of **arbitrary bounded movements in a hot donor pool**, charged against its actual thermal mass.

The earlier pair result restricts the correcting moves to pairs and measures a physical \(\ell^2\) displacement. The bound here imposes no pairing, no coincidence, and no separate rowwise preservation. It therefore supplies a necessary condition for any simultaneous old/new correction using the specified donor pool. It is not an obstruction to all correlated quantization schemes or to the existence of integral modular spectra.

The centroid version for the first old coordinate is [centroid-old-source-budget.md](centroid-old-source-budget.md). The source and schedule distinctions here are the same: the total known old residual must be included, and no lower bound on actual cell variance is assumed.

## Accepted actual source

Set \(\beta=2\pi\), and use the thermal mean

\[
\psi(E)=(1-2\beta E)e^{-\beta E},
\qquad
\psi(x_i)=\int\psi(E)\,d\mu_i(E)
\]

for each complete unit-mass cell \(\mu_i\). This preserves the first thermal crossing coordinate exactly on each row, as proved in [thermal-mean-rounding.md](thermal-mean-rounding.md).

The third coordinate is

\[
\Phi_3(E)=e^{-\beta E}L_3(2\beta E),
\tag{1}
\]

where \(L_3=L_3^0\). For cells above \(7/(2\beta)\), the actual source formula is

\[
D_3:=\sum_i\left[\int\Phi_3\,d\mu_i-\Phi_3(x_i)\right]
=\sum_i\int P_i(E)w(E)\,dE\ge0,
\tag{2}
\]

with \(P_i\ge0\) and

\[
w(E)=(2\beta)^2e^{-x/2}
\frac{x^3-12x^2+45x-60}{6(x-3)},
\qquad x=2\beta E.
\tag{3}
\]

For a cell supported on \([\ell_i,u_i]\), of width \(h_i\le h_0\), the existing Peano variance estimate gives

\[
D_{3,i}\ge\frac12e^{-2\beta h_i}
\left(\min_{[\ell_i,u_i]}w\right)
\operatorname{Var}_{\mu_i}(E).
\tag{4}
\]

There is a simple explicit lower bound for this quantity. Polynomial division gives

\[
\frac{x^3-12x^2+45x-60}{x-3}
=x^2-9x+18-\frac6{x-3}.
\]

This is increasing for \(x\ge7\) and equals \(5/2\) at \(x=7\). Consequently, for every selected actual cell with \(\ell_i\ge7/(2\beta)\) and \(h_i\le h_0\),

\[
\boxed{
D_{3,i}\ge
\frac{5\beta^2}{6}e^{-2\beta h_0}
e^{-\beta u_i}\operatorname{Var}_{\mu_i}(E).
}
\tag{5}
\]

All other eligible cells contribute the same nonnegative sign, so any selected subset gives a lower bound on the total source. No generic variance floor is used.

If the old third-coordinate residual before this rounding operation is \(b_{3,\mathrm{known}}\), including every previous update, then afterwards it is

\[
b_3=b_{3,\mathrm{known}}-D_3.
\tag{6}
\]

The correction must supply \(D_3-b_{3,\mathrm{known}}\) when that number is positive. A source analysis that discards \(b_{3,\mathrm{known}}\), or substitutes a fresh-cell norm for the full residual, does not establish this requirement.

## Nonlinear hot-pool response

Let the actual donor nodes have energies \(E_j\ge R\), multiplicities \(d_j>0\), fixed integer spins, and movements

\[
|\delta_j|\le h.
\]

Assume \(R\ge h\). Allowing movements that would violate the purity boundary only enlarges the upper bound below, so the result remains a necessary condition when the actual moves must preserve uncensored support.

Direct differentiation of (1) gives, with \(z=\beta E\),

\[
\Phi_3'(E)=\beta e^{-\beta E}
\left[-7+18z-10z^2+\frac43z^3\right].
\]

For \(E\ge0\),

\[
|\Phi_3'(E)|\le7\beta(1+\beta E)^3e^{-\beta E}.
\tag{7}
\]

Thus the exact nonlinear change obeys

\[
\left|\sum_jd_j[\Phi_3(E_j+\delta_j)-\Phi_3(E_j)]\right|
\le7\beta h e^{\beta h}(1+\beta h)^3
\sum_jd_j(1+\beta E_j)^3e^{-\beta E_j}.
\tag{8}
\]

Define the **actual** donor thermal mass

\[
T_s=\sum_jd_je^{-sE_j},\qquad 0<s<\beta.
\]

If \(R\ge3/(\beta-s)\), the factor \((1+\beta E)^3e^{-(\beta-s)E}\) decreases for \(E\ge R\). Hence

\[
\boxed{
|\Delta\Phi_3|\le
C_{3,\mathrm{hot}}:=
7\beta h e^{\beta h}(1+\beta h)^3(1+\beta R)^3
T_s e^{-(\beta-s)R}.
}
\tag{9}
\]

This estimate already permits arbitrary coordination among all donor rows and all old/new equations. It is not a bound on only a pairwise or projected subclass of moves.

Combining (5), (6), and (9) gives a directly testable sufficient certificate of infeasibility:

\[
\boxed{
\frac{5\beta^2}{6}e^{-2\beta h_0}
\sum_i e^{-\beta u_i}\operatorname{Var}_{\mu_i}(E)
-b_{3,\mathrm{known}}
>C_{3,\mathrm{hot}}.
}
\tag{10}
\]

If (10) holds for any eligible subset of the newly rounded cells, no update with the specified pool and movement cap can restore the old third coordinate. Therefore it cannot solve the full simultaneous growing block either. The test uses actual variances, the actual old offset, and the actual donor thermal mass.

## Cardy specialization and scale

For a canonical donor spectrum with shifted gap at least \(B>0\), exact modularity gives

\[
T_s\le
\frac{\beta/s}{1-r_s}\exp\left(\frac{\beta^2a}{s}\right),
\qquad
r_s=\frac\beta s
\exp\left[-B\left(\frac{\beta^2}{s}-s\right)\right],
\tag{11}
\]

once \(r_s<1\). For a current integer approximation that is not itself modular, equation (11) must be replaced by its actual thermal mass or by a separately proved transport bound. Modularity of the original input alone is not a license to use (11) unchanged for every later donor pool.

When (11), or a bound with the same exponential rate, is available, choose

\[
s=\beta\sqrt{a/R},\qquad R>a.
\]

Equation (9) becomes

\[
C_{3,\mathrm{hot}}
\le\operatorname{poly}_{\beta,h}(R,a^{-1})
(1-r_s)^{-1}
\exp[-\beta R+2\beta\sqrt{aR}+\beta h].
\tag{12}
\]

Suppose the selected actual cells satisfy \(u_i\le\rho R\), \(\rho<1\), and put

\[
V_R=\sum_i\operatorname{Var}_{\mu_i}(E).
\]

If the known offset does not cancel their source, the necessary variance budget has exponential scale

\[
\boxed{
V_R\lesssim\operatorname{poly}(R,a,h)
\exp[-\beta(1-\rho)R+2\beta\sqrt{aR}+\beta h].
}
\tag{13}
\]

Equation (10), rather than the schematic notation in (13), is the exact test when an offset is present.

At fixed charge, bounded \(h\), and \(R\to\infty\), the right side of (13) is exponentially small in \(R\). A measured variance that is only subexponentially small then certifies failure of this hot-only update. This is conditional on the measured variance; no theorem here supplies such a lower bound for every nonintegral canonical input.

If instead \(a/R\to\vartheta\) and \(h=o(R)\), the exponent per \(R\) is

\[
\beta[-(1-\rho)+2\sqrt\vartheta].
\tag{14}
\]

Exponential suppression occurs only when

\[
\vartheta<\frac{(1-\rho)^2}{4}.
\tag{15}
\]

For the prefix-to-donor ratio \(\rho=1/40\), this threshold is \(1521/6400\). The fixed-charge tail conclusion must not be transplanted to an arbitrary \(a\asymp R\) regime without this comparison.

## Consequence for a protected update

Thermal-mean rounding removes the centroid deficit in the first old coordinate, but the actual third-coordinate source (2) remains. The new estimate says exactly when even arbitrarily coordinated hot moves cannot pay that source with the allowed mass and displacement. Thus the known first-row remedy alone does not justify a full protected correction.

A correlated prefix rule may preserve more old coordinates, include nearer reserves, or change the actual variance/source offset so that (10) does not apply. Such a rule must be evaluated on its resulting full old residual. The present certificate makes that requirement quantitative; it does not replace the still-missing paired source/Schur estimate for a successful general construction.
