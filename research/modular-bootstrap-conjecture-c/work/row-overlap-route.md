# Mixed charge requirement for chiral row cancellation

Date: 12 September 2026. A finite signed combination of rank-\(K\) Narain theories with unit vacuum coefficient and cancelled level-one chiral state rows has Virasoro-primary coefficient \(H-K^2\) at \((h,\bar h)=(1,1)\), where \(H\) is its signed charge multiplicity there. The bilateral unit-root seed used in [the background row construction](background-row-route.md) contributes \(H=-2K\) before other mixed charges are included. This gives a deficit of \(K^2+2K\).

The finite identity is unconditional under its stated row assumptions. Its application to an infinite grouped sum requires local distribution control, specified below. It does not exclude every signed row completion or establish a bound for conjecture C.

## Finite identity

Fix an integer \(K\geq2\), and take finitely many rank-\(K\) Narain partition functions with real signed coefficients \(v_i\) satisfying \(\sum_i v_i=1\). Let \(\Theta_i\) be their charge series, including the zero charge once, and put

\[
\Theta=\sum_i v_i\Theta_i,\qquad
E(q)=\prod_{n\geq1}(1-q^n)^{-1},\qquad
S(q,\bar q)=E(q)^KE(\bar q)^K\Theta(q,\bar q).
\tag{1}
\]

Here \(S\) is the state series with the common vacuum exponent removed. All coefficients below are well-defined because a finite union of Narain charge spectra is locally finite. The charge weights may be nonintegral.

Let \(L,R,H\) be the signed charge multiplicities at \((1,0),(0,1),(1,1)\), respectively. Each theory has only its zero charge at \((0,0)\), so the vacuum coefficient of \(\Theta\) and \(S\) is one. Since oscillator levels are nonnegative integers and \([E^K]_1=K\),

\[
[S]_{10}=K+L,\qquad
[S]_{01}=K+R,\qquad
[S]_{11}=K^2+K(L+R)+H.
\tag{2}
\]

Only the four charge corners \((0,0),(1,0),(0,1),(1,1)\) can contribute to these coefficients. Other fractional charge weights cannot reach \((1,1)\) by adding integer oscillator levels.

Assume that the two level-one chiral state coefficients vanish. This is exactly the condition

\[
L=R=-K.
\tag{3}
\]

Write \(C=E^{-1}\). The candidate nonvacuum Virasoro-primary series is

\[
P=C(q)C(\bar q)S-(1-q)(1-\bar q).
\tag{4}
\]

Because \([C]_0=1\) and \([C]_1=-1\), equations (2)–(3) give

\[
\boxed{
[P]_{11}=[S]_{11}=H-K^2.
}
\tag{5}
\]

Indeed, \([P]_{11}=[S]_{11}-[S]_{10}-[S]_{01}+[S]_{00}-1\). Thus positivity requires \(H\geq K^2\), and a primary gap strictly greater than two requires \(H=K^2\). The theorem uses only level-one row cancellation; it does not assume that a finite theta sum realizes the complete isolated vacuum rows.

## Bilateral seed deficit

For a finite sum, consider the paired form

\[
Z=Z_{\mathrm b}+\sum_M w_M(Z_M-\widetilde Z_M).
\tag{6}
\]

Suppose that only the original \(M=1\) theory has unit chiral charges: one line on each axis, with primitive generators \(r_L,r_R\) of weights \((1,0),(0,1)\). Its unit charge multiplicity is two on each axis. Equation (3) forces \(w_1=-K/2\), as in the background construction.

Lattice closure supplies the four charges

\[
r_L+r_R,\quad r_L-r_R,\quad -r_L+r_R,\quad -r_L-r_R.
\tag{7}
\]

Their weights are all \((1,1)\), because the left component of \(r_R\) and the right component of \(r_L\) vanish. They are distinct: a linear dependence between \(r_L\) and \(r_R\) would contradict these nonzero complementary components.

Let \(H_{\mathrm{extra}}\) denote every other signed charge contribution at \((1,1)\), including any additional original \(M=1\) charges. Then

\[
H=4w_1+H_{\mathrm{extra}}=-2K+H_{\mathrm{extra}},
\qquad
[P]_{11}=-K^2-2K+H_{\mathrm{extra}}.
\tag{8}
\]

In particular, absence of other mixed contributions gives a negative primary coefficient \(-K^2-2K\). Extra charges from the same original \(M=1\) theory alone increase the deficit because \(w_1<0\). Repair requires a net additional mixed charge contribution of at least \(K^2+2K\) for positivity, and exactly \(K^2+2K\) for a primary gap greater than two.

## Infinite grouped sum

An infinite version of (6) can supply a grouped spectral distribution without supplying a locally finite endpoint measure. Normal convergence of partition functions and absence of exact endpoint coincidences do not by themselves justify (5) or (8) as coefficients of that distribution.

Here is an explicit sufficient local hypothesis. Let the grouped charge distributions converge in the space of distributions on the ambient \((h,\bar h)\)-plane, with support in the closed nonnegative quadrant. Fix a finite head of the series. Assume that, for some \(\varepsilon>0\), every grouped tail term vanishes on the union of the four open \(\varepsilon\)-boxes centered at the charge corners in (2). This may be checked after cancellation inside each grouped difference; the common zero-charge contribution already cancels there.

The limiting tail also vanishes on those boxes. The finite head may have arbitrarily close perturbed charge endpoints there. Since it is locally finite, smaller neighborhoods isolate its exact corner coefficients. Consequently the finite calculation applies to the full distribution, using those corner coefficients. In particular, if the head has the unit-row counts (3) and no mixed charge contribution beyond the four in (7), it gives the isolated negative primary atom in (8). The hypothesis places no uniform separation requirement on the finitely many perturbed theories in the head.

A more general sufficient condition uses shrinking tests directly. Choose a nonnegative smooth compactly supported function \(\phi\) on \(\mathbb R^2\), with \(\phi(0)=1\), and write

\[
\phi_{\varepsilon,x}(y)=\phi((y-x)/\varepsilon).
\]

Let \(\mu\) be the grouped charge distribution. Suppose, along one sequence \(\varepsilon\downarrow0\), that its tests at the four corners satisfy

\[
\begin{aligned}
\langle\mu,\phi_{\varepsilon,(0,0)}\rangle&\longrightarrow1,\qquad
\langle\mu,\phi_{\varepsilon,(1,0)}\rangle\longrightarrow-K,\\
\langle\mu,\phi_{\varepsilon,(0,1)}\rangle&\longrightarrow-K,\qquad
\langle\mu,\phi_{\varepsilon,(1,1)}\rangle\longrightarrow H.
\end{aligned}
\tag{9}
\]

Oscillator convolution is locally finite on the closed quadrant. For sufficiently small \(\varepsilon\), only the same four translates contribute to a test centered at \((1,1)\). Using the equivalent primary expression \(P=E(q)^{K-1}E(\bar q)^{K-1}\Theta-(1-q)(1-\bar q)\), its distribution \(\nu\) therefore obeys, along the same sequence,

\[
\lim_{\varepsilon\downarrow0}
\langle\nu,\phi_{\varepsilon,(1,1)}\rangle
=H-2K(K-1)+(K-1)^2-1
=H-K^2.
\tag{10}
\]

A negative value excludes positivity against nonnegative ambient tests, without assigning a formal atom to the infinite sum. Under the same corner-count assumptions, the finite-head hypothesis above implies (9); a separate transport and separation argument can also establish (9). The [background positivity analysis](background-positivity-route.md) illustrates such a shrinking-test argument at a different target. Exact analytic vacuum projections alone are not a substitute for (9).

## Separate axis and compensating overlap

Suppose each relevant seed has at most one unit root line on either axis. Assume its only \((1,1)\) charges are the four forced sums when both lines are present; a seed with only one line has none there. Let \(b,\ell,r\) be the aggregate signed weights of bilateral, left-only and right-only seeds, with other corner contributions absent. Then

\[
b+\ell=b+r=-K/2,\qquad
[P]_{11}=4b-K^2.
\tag{11}
\]

Separate axis families have \(b=0\) and the deficit \(-K^2\). Bilateral families alone have \(b=-K/2\) and the deficit \(-K^2-2K\). Thus splitting the two rows does not by itself remove the obstruction.

Arbitrary signed mixtures are different. The variation \((b,\ell,r)\mapsto(b+t,\ell-t,r-t)\) preserves both degree-one row conditions and increases the mixed charge count by \(4t\). If the corresponding paired seeds have the same complete \(\theta_1-1\) row on each populated axis, this variation preserves both full chiral rows as well. It is then a correction with vanishing chiral rows.

For example, the aggregate weights \(b=K^2/2\) and \(\ell=r=-K(K+1)/2\) satisfy (11) and give \([P]_{11}=K^2>0\). This is an algebraic illustration of the permitted compensation, not a construction of a positive full spectrum. The identity does not bound \(b\), establish the required low-charge isolation for an arbitrary family, or control other primary coefficients.

The subsequent [explicit compensation](row-compensation-route.md) realizes the signed overlap using four algebraic Narain seeds with both complete chiral rows cancelling. It contributes \(+4\) at \((1,1)\), but its exact low spectrum has negative scalar coefficients. A separate application proves a negative primary shrinking-test limit when this correction is added with positive weight to the unreplaced uniform background completion. These results supply an actual compensating ingredient and exclude that specified combined construction; the general overlap freedom above remains.

## Scope and verification

The result identifies an order-\(K^2\) mixed charge requirement that is invisible to cancellation of the separate chiral rows. It obstructs seed strategies with insufficient mixed contributions when the finite or distributional hypotheses above hold. It does not establish those hypotheses for the full background family or rule out additional modular corrections.

The finite coefficient identity, forced lattice sums, separate-axis deficit and freedom of signed overlap were independently checked before this note was written. A full-artifact reviewer accepted all formulas and scope statements. A further independent review accepted the four-corner test identity and the finite-head tail-vanishing argument. The infinite statement is expressly conditional on local distribution control; the finite head is allowed to contain nearby perturbed charges. Local links, display delimiters, display spacing and trailing whitespace were checked. This note is frozen.
