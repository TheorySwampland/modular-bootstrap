# Explicit Narain correction with vanishing chiral rows

Date: 12 September 2026. Four explicit algebraic Narain metrics realize the compensating overlap considered in [the row-overlap identity](row-overlap-route.md). For every integer \(K\geq2\), their inclusion-exclusion combination is modular invariant, has zero vacuum coefficient and identically vanishing complete chiral rows, and adds primary multiplicity \(+4\) at \((h,\bar h)=(1,1)\). All four coefficients are integers.

The correction also adds negative scalar primary multiplicities \(-4\) at dimension \(25\sqrt2/97\) and \(-8\) at dimension \(50/97\). Its entire spectrum below dimension \(11/20\) is calculated below. At the first of these targets, the unreplaced uniform background completion has shrinking-test limit zero. Consequently adding any positive multiple of this correction to that specified completion still fails primary positivity. No positive full spectrum or counterexample to conjecture C is constructed.

## Metric and boost

Use the convention of [the background row construction](background-row-route.md):

\[
\Delta_{G,B}(p,n)=\frac12\left[(p-Bn)^TG^{-1}(p-Bn)+n^TGn\right],
\qquad J=p^Tn,
\qquad (h,\bar h)=\frac12(\Delta+J,\Delta-J).
\tag{1}
\]

Set

\[
\rho=2^{1/4},\qquad
\lambda=\frac{\sqrt3}{10},\qquad
c=\frac{10}{\sqrt{97}},\qquad
s=\frac{\sqrt3}{\sqrt{97}},\qquad
A=\frac{103}{97},\qquad D=\frac{100}{97}.
\tag{2}
\]

Thus \(c^2-s^2=1\), \(\lambda=s/c\), \(A=c^2+s^2\), and \(D=c^2\). The four rank-two theories have matrices

\[
G_0=\begin{pmatrix}1&0\\0&\sqrt2\end{pmatrix},\qquad B_0=0,
\tag{3}
\]

\[
G_L=G_R=
\begin{pmatrix}1&-\lambda\rho\\-\lambda\rho&\sqrt2\end{pmatrix},
\qquad
B_L=-B_R=
\begin{pmatrix}0&-\lambda\rho\\\lambda\rho&0\end{pmatrix},
\tag{4}
\]

\[
G_N=\frac1{97}
\begin{pmatrix}103&-20\sqrt3\rho\\-20\sqrt3\rho&103\sqrt2\end{pmatrix},
\qquad B_N=0.
\tag{5}
\]

The determinants are respectively \(\sqrt2\), \(97\sqrt2/100\), and \(\sqrt2\); their first diagonal entries are positive. Hence all metrics are positive definite. For rank \(K\), append the same spectator blocks \(\sqrt2 I_{K-2}\) to each metric and \(0_{K-2}\) to each background.

The following momentum coordinates verify the construction and will control its low spectrum:

\[
x=p_1+n_1,\qquad u=p_1-n_1,\qquad
y=p_2/\rho+\rho n_2,\qquad v=p_2/\rho-\rho n_2.
\tag{6}
\]

At the base metric, \(h=(x^2+y^2)/4\) and \(\bar h=(u^2+v^2)/4\). Apply either or both of the commuting boosts

\[
(y,u)\longmapsto(cy+su,sy+cu),\qquad
(x,v)\longmapsto(cx+sv,sx+cv).
\tag{7}
\]

The first gives \((G_L,B_L)\), the second gives \((G_R,B_R)\), and both give \((G_N,0)\), in convention (1). These identities follow by substituting (3)–(5) into (1). Each boost preserves \(h-\bar h\); the two act on disjoint coordinate pairs. In particular these are ordinary Narain theories on the same integer charge labels, so each has full modular invariance.

## Exact chiral row

Let \(F=\mathbb Q(\rho)\). The element \(\sqrt3\) is not in \(F\). Indeed, \(F\) has degree four by Eisenstein's criterion for \(X^4-2\). If it contained \(\sqrt3\), it would equal the degree-four normal extension \(\mathbb Q(\sqrt2,\sqrt3)\). But \(F\subset\mathbb R\) contains \(\rho\) and not its conjugate \(i\rho\), so it is not normal. Consequently \(F\cap\sqrt3F=\{0\}\).

For (1), a left chiral charge satisfies \(p=(G+B)n\), and a right chiral charge satisfies \(p=-(G-B)n\). At the base, irrationality of \(\sqrt2\) removes the second and spectator directions from both chiral lattices. The remaining generators are \((p,n)=(e_1,e_1)\) on the left and \((-e_1,e_1)\) on the right, each of unit chiral weight.

For the left seed,

\[
G_L+B_L=\begin{pmatrix}1&-2\lambda\rho\\0&\sqrt2\end{pmatrix},
\qquad
G_L-B_L=\begin{pmatrix}1&0\\-2\lambda\rho&\sqrt2\end{pmatrix}.
\tag{8}
\]

The left equation forces \(n_2=0\), leaving exactly \((p,n)=(m e_1,m e_1)\). In the right equation, its second component would require \(2\lambda\rho n_1-\sqrt2n_2\) to be an integer. Separation of \(F\) and \(\sqrt3F\) forces \(n_1=0\), and irrationality then forces \(n_2=0\). Thus there is no nonzero right chiral charge. Reversing \(B\) exchanges the conclusions for the right seed.

For \(G_N\), the first component of \(p=\pm G_Nn\) forces \(n_2=0\), because \(\sqrt3\rho\) is irrational. The second component then forces \(n_1=0\). The spectators have no nonzero chiral charges in any seed.

With \(\theta_1(q)=\sum_{m\in\mathbb Z}q^{m^2}\), the two complete charge rows are therefore

| Theory | Left row | Right row |
|---|---|---|
| \(0\) | \(\theta_1\) | \(\theta_1\) |
| \(L\) | \(\theta_1\) | \(1\) |
| \(R\) | \(1\) | \(\theta_1\) |
| \(N\) | \(1\) | \(1\) |

Write \(\Theta_i\) and \(Z_i\) for the charge and partition functions of these rank-\(K\) theories. The finite combinations

\[
T_K=\Theta_0-\Theta_L-\Theta_R+\Theta_N,
\qquad
\mathcal R_K=Z_0-Z_L-Z_R+Z_N
\tag{9}
\]

have zero vacuum coefficient and both complete charge rows zero. The oscillator factor is common to all four theories, so both complete chiral state rows vanish as well. Their vacuum projections commute with this finite sum. In particular, adding any multiple of \(\mathcal R_K\) preserves full modular invariance, the vacuum coefficient, and both isolated chiral rows of an existing construction.

## Mixed charge count

Put

\[
d=\frac{\sqrt2}{4},\qquad
N_{\mathrm{sp}}=\sum_{j=3}^K(p_j^2+2n_j^2),\qquad
\Delta_0^{(2)}=\frac{p_1^2+n_1^2}{2}+d(p_2^2+2n_2^2).
\tag{10}
\]

The spectator dimension is \(dN_{\mathrm{sp}}\). Equations (6)–(7) give

\[
\begin{aligned}
\Delta_L&=\Delta_0^{(2)}+\frac{s^2}{2}(u^2+y^2)+cs\,uy+dN_{\mathrm{sp}},\\
\Delta_N&=A\Delta_0^{(2)}+cs(uy+xv)+dN_{\mathrm{sp}}.
\end{aligned}
\tag{11}
\]

All terms other than the displayed terms with factor \(cs=10\sqrt3/97\) lie in \(\mathbb Q(\sqrt2)\). At dimension two, field separation therefore kills the corresponding cross term.

For the left seed this gives \(uy=0\). If \(y=0\), irrationality gives \(p_2=n_2=0\); the irrational part of the energy then forces \(N_{\mathrm{sp}}=0\). Spin zero requires \(p_1n_1=0\), and the remaining equation is \(Dm^2/2=2\) for an integer \(m\), or \(m^2=97/25\), which is impossible. If \(u=0\), write \(p_1=n_1=m\); then

\[
\Delta_L=m^2+s^2p_2n_2+Dd(p_2^2+2n_2^2)+dN_{\mathrm{sp}}.
\tag{12}
\]

Its nonnegative irrational part forces \(p_2=n_2=0\) and \(N_{\mathrm{sp}}=0\). Spin zero then forces \(m=0\), again excluding dimension two. The right seed has the same count by left-right exchange.

For the double boost, field separation sets \(uy+xv=0\). Positivity of the remaining irrational coefficient again removes the second and spectator charges. Spin zero leaves \(Am^2/2=2\), or \(m^2=388/103\), with no integer solution.

At the base, the irrational part removes those same directions, and the remaining solutions are exactly \((p_1,n_1)=(\pm2,0),(0,\pm2)\). Thus the charge counts at \((1,1)\) are

\[
\bigl([\Theta_0]_{11},[\Theta_L]_{11},[\Theta_R]_{11},[\Theta_N]_{11}\bigr)
=(4,0,0,0),\qquad [T_K]_{11}=4.
\tag{13}
\]

Let \(E(q)=\prod_{n\geq1}(1-q^n)^{-1}\). Since \(\mathcal R_K\) has zero vacuum coefficient, its primary correction is

\[
P_{\mathcal R_K}=E(q)^{K-1}E(\bar q)^{K-1}T_K,
\tag{14}
\]

without a vacuum subtraction. Its zero charge rows remove every lower-corner contribution to \((1,1)\), so (13) proves \([P_{\mathcal R_K}]_{11}=4\). Integer coefficients in (9) give signed integer state and primary multiplicities.

## Complete low-energy band

The spectrum of the correction in \(0<\Delta\leq11/20\) is finite and can be classified without a truncation. Let \(\Delta_0=\Delta_0^{(2)}+dN_{\mathrm{sp}}\), and write \(c=\cosh a\), \(s=\sinh a\), so \(\tanh a=\lambda<1/5\). The Euclidean squared norm in (6) decreases by at most a factor \(e^{-2a}\) under either or both boosts. Hence every seed obeys

\[
\Delta_i\geq e^{-2a}\Delta_0,\qquad
e^{2a}=\frac{1+\lambda}{1-\lambda}<\frac32.
\tag{15}
\]

A charge with \(\Delta_i\leq11/20\) therefore has \(\Delta_0<33/40\). If its first-circle charge is nonzero, any additional charge would give \(\Delta_0\geq1/2+d>5/6>33/40\). Both \(p_1,n_1\) nonzero would give \(\Delta_0\geq1\). Thus the only first-circle possibilities are \((p_1,n_1)=(\pm1,0),(0,\pm1)\), with every other charge zero.

If the first-circle charge is zero, both cross terms in (11) vanish and the boosts cannot lower the dimension. The base dimension is then \(dN\), where \(N\) is a nonnegative integer. Since \(2d>11/20\), a nonzero charge in the band has \(N=1\), and is a primitive pure momentum in exactly one irrational direction. Contributions from spectator directions coincide in all four theories and cancel in (9).

The surviving charges give the complete table below. All have spin zero. Oscillator excitations and nontrivial primary convolution shifts start at dimension one, so these are also the exact state and primary multiplicities of the correction in this band.

| Dimension \(\Delta\) | Primary multiplicity in \(\mathcal R_K\) | Origin |
|---|---:|---|
| \(d=\sqrt2/4\) | \(+2\) | Base second-circle momentum |
| \(Dd=25\sqrt2/97\) | \(-4\) | The two single boosts |
| \(Ad=103\sqrt2/388\) | \(+2\) | Double boost |
| \(1/2\) | \(+4\) | Base first-circle momentum and winding |
| \(D/2=50/97\) | \(-8\) | The two single boosts |
| \(A/2=103/194\) | \(+4\) | Double boost |

This profile holds for every \(K\geq2\). In particular \(\mathcal R_K\) is not a positive primary correction. The statement concerns the correction itself: a surrounding signed spectrum could have coincident contributions that compensate these negative masses.

## Compensation and remaining problem

If an existing construction has the coefficient \(-K^2-2K\) at \((1,1)\) under the hypotheses of the row-overlap note, adding

\[
t_K\mathcal R_K,\qquad t_K=\frac{K(K+2)}4,
\tag{16}
\]

cancels that coefficient exactly and preserves both complete chiral rows. For every even \(K\), \(t_K\) is an integer, so this operation preserves signed integer multiplicities. It simultaneously adds multiplicities \(-4t_K\) and \(-8t_K\) at the two negative dimensions in the table. Those contributions must also be compensated to obtain positivity, and every nonzero low-energy contribution must be removed if the intended primary gap exceeds two.

The construction realizes the previously formal overlap with explicit metrics, exact complete row cancellation, and a checked low spectrum. It does not show that these further cancellations can be performed while retaining positivity and a gap proportional to \(K\).

## Application to the unreplaced background completion

Let \(\mathcal F_K\) be exactly the unreplaced family in [the uniform background analysis](uniform-background-route.md), with the base \(G_{\mathrm b}=\sqrt2I_K\), fixed background \(B_*\oplus0\), and scalar perturbations \(t_M=\pi2^{-L_M}>0\) satisfying \(|w_M|t_M\leq2^{-M}\). This subsection keeps its original all-index metric at \(M=1\). Put

\[
x_* = \frac{25\sqrt2}{97}<1,\qquad
B_* = \frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{17}
\]

No original metric in that family has a charge at \(x_*\). To prove this uniformly in \(M\), retain its notation

\[
k=\lfloor\sqrt M\rfloor,\quad
\ell=\lfloor M/k\rfloor,\quad r=M-k\ell,\quad N=k^2+1,\quad
n_M=(k,1),\quad v_M=\tfrac12(2\ell-1,2r+k).
\]

For first-block momentum \(z\), winding \(u\), and \(q=z-B_*u\), its exact energy decomposition is

\[
\begin{aligned}
\Delta_M&=U+\sqrt2V,\\
U&=\frac{(q^Tn_M)^2+(v_M^Tu)^2}{2M},\\
V&=\frac{N\det(v_M,q)^2}{4M^2}
+\frac{\det(n_M,u)^2}{2N}
+\frac{|p_\perp|^2}{4}+\frac{|n_\perp|^2}{2}.
\end{aligned}
\tag{18}
\]

Both rational coefficients are nonnegative. Equality to (17) requires \(U=0\) and \(V=25/97<1/2\). Write \(a_M=2\ell-1\), \(b_M=2r+k\), and \(g=\gcd(a_M,b_M)\). If \(u\ne0\), the equation \(v_M^Tu=0\) gives \(u=j(b_M/g,-a_M/g)\) for a nonzero integer \(j\). Since \(ka_M+b_M=2M\),

\[
|\det(n_M,u)|\geq\frac{2M}{g}
\geq\frac{2k\ell}{2\ell-1}>k.
\tag{19}
\]

This determinant is an integer, so its absolute value is at least \(k+1\); its contribution to \(V\) alone therefore exceeds \(1/2\). If \(u=0\), the other equation in \(U=0\) gives \(z=j(1,-k)\). Then \(\det(v_M,z)=-jM\), and a nonzero first-block momentum contributes \(Nj^2/4\geq1/2\) to \(V\). Thus the entire first-block charge must vanish at (17). The remaining spectator coefficient belongs to \(\tfrac14\mathbb Z_{\geq0}\), which does not contain \(25/97\).

The base also misses \(x_*\): its energy is

\[
\Delta_{\mathrm b}=\sqrt2\left(\frac{|p-Bn|^2}{4}+\frac{|n|^2}{2}\right)
\in\frac{\sqrt2}{16}\mathbb Z_{\geq0},
\tag{20}
\]

because \(p-Bn\) is half-integral. Oscillators cannot contribute at \(x_*<1\). Every nonzero-charge scalar-perturbed endpoint is transcendental: at scale \(\sigma=1+\pi2^{-L_M}\), its energy is \(A_M'/\sigma+C_M'\sigma\), with algebraic nonnegative \(A_M',C_M'\) not both zero. An algebraic value would give a nonzero algebraic polynomial of degree at most two satisfied by \(\sigma\).

These endpoint exclusions admit the same quantitative extraction as the uniform background analysis. Its common denominator \(Q_M=64M^2N\leq128M^3\) writes an original endpoint as \((U_M+\sqrt2V_M)/Q_M\), with nonnegative integer numerators. On any fixed bounded energy window, these numerators are \(O(Q_M)\). The nonzero integer norm of

\[
97U_M+\sqrt2(97V_M-25Q_M)
\]

therefore gives \(|e-x_*|\geq\kappa Q_M^{-2}\geq\kappa'M^{-6}\), now for every original index, with positive constants depending on the bounded window. The uniform compact metric bound and \(|w_M|t_M\leq2^{-M}\) give both an individual displacement \(O(2^{-M})\) and weighted transport \(O_K(2^{-M})\) for the finitely many charge labels that can enter a fixed neighborhood of \(x_*\). Zero-weight groups are omitted; half-integrality of \(w_M\) gives \(t_M\leq2^{1-M}\) on the remaining groups.

Choose nonnegative energy bumps \(\phi_\varepsilon\) centered at \(x_*\), with value one there, support of radius \(\varepsilon\), and derivative bound \(O(\varepsilon^{-1})\). After separating finitely many initial groups, the groups up to \(N(\varepsilon)\asymp\varepsilon^{-1/6}\) miss the support, while the remaining paired tail is bounded by

\[
\frac{C_K}{\varepsilon}\sum_{M>N(\varepsilon)}2^{-M}
\longrightarrow0.
\tag{21}
\]

The finite head has no endpoint at \(x_*\), so its shrinking-test limit is zero. This proves a zero limit for the full state distribution, rather than merely a formal zero coefficient. The test support can remain inside \(0<\Delta<1\), where state and primary distributions agree and only integer spin zero occurs. Multiplying by a compact nonnegative spin cutoff equal to one near zero gives ambient tests. For the primary distribution \(\nu_{\mathcal F_K}\),

\[
\lim_{\varepsilon\downarrow0}
\langle\nu_{\mathcal F_K},\phi_\varepsilon\rangle=0.
\tag{22}
\]

The correction has the ordinary isolated primary coefficient \(-4\) at this same target. Therefore, for every \(t>0\),

\[
\boxed{
\lim_{\varepsilon\downarrow0}
\langle\nu_{\mathcal F_K+t\mathcal R_K},\phi_\varepsilon\rangle=-4t<0.
}
\tag{23}
\]

In particular the multiplier \(t_K\) in (16) gives \(-K(K+2)\); it is an integer multiplier for every even \(K\). This obstruction does not require separately extracting the original completion's coefficient at \((1,1)\). It excludes the unreplaced uniform completion plus this positive multiple of the explicit correction under the stated dyadic assumptions. It does not cover the optional first-metric replacement, other seed families, or additional corrections that contribute at \(x_*\).

The subsequent [compensation-tower theorem](compensation-tower-route.md) treats rational boost parameters \(u=\sinh^2\alpha\in(0,1/32]\) at the same starting radius, with arbitrary signed weights satisfying \(\sum_j|w_j|u_j^2<\infty\). It proves normal and spectral convergence with both zero rows, yet excludes every nontrivial tower from separate positivity or from repairing the unreplaced uniform background. Endpoint collisions and telescoping are included. Varying radii and additional corrections lie outside that result.

## Verification

The commuting boosts, algebraic chiral classification, mixed charge count, and two negative primary coefficients were independently derived and checked. A full-artifact reviewer accepted every formula, the repository background sign convention, and the compensation statement. A second reviewer independently accepted the exhaustive low-band classification, spectator cancellation and primary conversion; an additional algebra check confirmed the metric and boost identities. Both reviewers accepted the added application, including the all-index endpoint exclusion, base denominator \(16\), quadratic-norm separation, scalar transcendence, and full paired-tail estimate. A separate arithmetic check confirmed the original energy decomposition and the \(U=0\) classification. Review clarified the spin-cutoff normalization. Local links, display delimiters, display spacing and trailing whitespace were checked. This note is frozen.
