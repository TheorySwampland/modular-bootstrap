# Convergence and positivity obstruction for compensation towers

Date: 12 September 2026. The explicit correction in [row-compensation-route.md](row-compensation-route.md) extends to a convergent tower with varying rational boost strength. For a fixed starting radius and sufficiently small boosts, this note proves that no nontrivial signed tower can be positive, or make the unreplaced uniform background completion positive. The proof allows endpoint collisions, accumulation, and exact telescoping; it does not assign formal coefficients to an infinite endpoint sum.

The convergence condition is a finite weighted second moment of the boost parameters. It ensures normal modular convergence, convergence of the full state and primary distributions, and both exact zero chiral projections. A dyadic example shows that cancellation of all intermediate negative atoms can leave a derivative of a delta distribution.

## Family and statement

Fix \(K\geq2\), \(\rho=2^{1/4}\), and

\[
d=\frac{\sqrt2}{4},\qquad U=\frac1{32}.
\tag{1}
\]

For \(u\in\mathbb Q\cap(0,U]\), set

\[
c_u=\sqrt{1+u},\qquad s_u=\sqrt u,\qquad
\lambda_u=\frac{s_u}{c_u},\qquad a_u=\operatorname{arsinh}\sqrt u.
\]

Use the four rank-two metric and background pairs

\[
\begin{aligned}
G_0&=\begin{pmatrix}1&0\\0&\sqrt2\end{pmatrix},&B_0&=0,\\
G_L=G_R&=\begin{pmatrix}1&-\lambda_u\rho\\-\lambda_u\rho&\sqrt2\end{pmatrix},&
B_L=-B_R&=\begin{pmatrix}0&-\lambda_u\rho\\\lambda_u\rho&0\end{pmatrix},\\
G_N&=\begin{pmatrix}1+2u&-2\sqrt{u(1+u)}\rho\\-2\sqrt{u(1+u)}\rho&(1+2u)\sqrt2\end{pmatrix},&B_N&=0.
\end{aligned}
\tag{2}
\]

Append \(\sqrt2 I_{K-2}\) and zero spectator backgrounds, and retain the convention \(p-Bn\) of the companion note. Define the actual modular correction

\[
\mathcal R_K(u)=Z_0-Z_L(u)-Z_R(u)+Z_N(u).
\tag{3}
\]

Consider a sequence of real signed weights \(w_j\) and rational parameters \(0<u_j\leq U\), with

\[
\sum_j |w_j|u_j^2<\infty,
\qquad
\mathcal T_K=\sum_j w_j\mathcal R_K(u_j).
\tag{4}
\]

Equal parameters are aggregated in the signed measure \(\Lambda=\sum_jw_j\delta_{u_j}\) on \((0,U]\). Its total variation is finite on every compact subset of that interval. The unrenormalized series defining \(\Lambda\) need not converge as a distribution across zero, and no such convergence is assumed. A tower is called nontrivial when \(\Lambda\ne0\); this excludes repetitions that cancel exactly.

Under (4), \(\mathcal T_K\) is a normally convergent modular function with zero vacuum and both complete chiral projections zero. Its state and primary distributions converge. Nevertheless, its primary distribution cannot be positive unless \(\Lambda=0\). More strongly, if \(\mathcal F_K\) is exactly the unreplaced uniform background completion with the dyadic transport assumptions in [uniform-background-route.md](uniform-background-route.md), then \(\mathcal F_K+\mathcal T_K\) cannot have a positive primary distribution for any nontrivial tower (4).

## Exact row and individual overlap

The positivity and boost interpretation of (2) follow from the companion construction with \(c=\cosh a\), \(s=\sinh a\). The two commuting boosts act on

\[
x=p_1+n_1,\quad v_1=p_1-n_1,\quad
y=p_2/\rho+\rho n_2,\quad v_2=p_2/\rho-\rho n_2
\]

as \((y,v_1)\mapsto(cy+sv_1,sy+cv_1)\) and \((x,v_2)\mapsto(cx+sv_2,sx+cv_2)\). At the base, \(h=(x^2+y^2)/4\) and \(\bar h=(v_1^2+v_2^2)/4\).

Exact chiral cancellation holds for every positive rational \(u\). To see this without a genericity assumption, no nonzero element of \(\mathbb Q(\sqrt2)\) has square equal to a positive rational multiple of \(\sqrt2\): the rational part of \((a+b\sqrt2)^2\) is \(a^2+2b^2\). The quantities \(2\lambda_u\rho\) and \(2\sqrt{u(1+u)}\rho\) have precisely such squares, and hence lie outside \(\mathbb Q(\sqrt2)\).

The triangular chiral equations for the two single boosts therefore give the complete charge row pairs

\[
(\theta_1,\theta_1),\qquad
(\theta_1,1),\qquad
(1,\theta_1),\qquad
(1,1)
\tag{5}
\]

for \(0,L,R,N\), respectively. For the double boost, its first chiral equation forces \(n_2=0\), and its second forces \(n_1=0\). The irrational spectators have no nonzero chiral charges. Thus every correction (3) has both complete charge and state rows zero.

Each individual correction also has primary coefficient \(+4\) at \((1,1)\). The mixed-charge argument in the companion note applies with rational coefficients \(1+u\) and \(1+2u\): the cross term lies outside \(\mathbb Q(\sqrt2)\) unless its charge factor vanishes. Positivity of the remaining irrational coefficient removes the second and spectator charges. The single and double boosts would then require, respectively,

\[
m^2=\frac4{1+u}\quad\hbox{or}\quad m^2=\frac4{1+2u}.
\tag{6}
\]

Neither lies at an integer square for \(0<u\leq1/32\). Only the four base charges contribute, and the zero rows remove the lower oscillator corners. This individual coefficient must not be summed formally when (4) has infinite total weight.

## Convergence and vacuum projection

Let \(Z(a,b)\) denote the two-boost Narain function before setting the boosts equal. The integral charge involutions

\[
(p_1,n_1)\mapsto(n_1,p_1),\qquad
(p_1,n_1)\mapsto(-n_1,-p_1)
\tag{7}
\]

reverse the first and second boost parameters, respectively, without changing the spectrum. Thus \(Z(a,b)\) is separately even in \(a\) and \(b\). Inclusion-exclusion is a mixed second difference of these even functions. On every compact set \(Q\) of the two independent convergence half-planes,

\[
\|\mathcal R_K(u)\|_Q\leq C_Q u^2.
\tag{8}
\]

One proof integrates the mixed derivative \(\partial_a^2\partial_b^2Z\) four times. Gaussian charge bounds are uniform on the compact metric family (2), and \(a_u^4\leq u^2\). The same argument for compactly supported spectral tests gives

\[
|\langle\sigma_{\mathcal R_K(u)},\varphi\rangle|
\leq C_Ru^2\max_{|\alpha|\leq4}\|\partial^\alpha\varphi\|_\infty
\tag{9}
\]

when the test support lies in a fixed bounded energy window. Only finitely many charge labels and oscillator levels can meet that window over the entire metric family; the involutions preserve the charge cutoff. Primary convolution is locally finite and obeys the same kind of estimate. Equations (8)–(9) prove normal modular convergence and convergence of the full spectral distributions under (4). Gaussian bounds also permit exponentially decaying thermal tests, so their transforms agree with the modular series. Spinwise Fourier–Laplace uniqueness identifies these distributions with any putative admissible character expansion.

The infinite vacuum projections need an additional uniform estimate. Here it follows from the algebraic base, rather than normal convergence alone. Write \(Q_\gamma=|p|^2+|n|^2\) for a charge label. Every nonzero opposite weight at the base satisfies

\[
\bar h_0\geq\frac{\kappa}{1+Q_\gamma}
\tag{10}
\]

for a positive constant \(\kappa\), and similarly for \(h_0\). Indeed, either the first right momentum is a nonzero integer, or a spectator-type factor \(p-\sqrt2n\) is nonzero. The integer norm \(|p^2-2n^2|\geq1\) gives the latter bound. The base chiral charges cancel individually in the rectangle (3), because their boosted weights depend on only one of the two boost parameters.

Group every other charge into its finite orbit under (7), preserving \(Q_\gamma\). If \(a\leq\kappa_0/(1+Q_\gamma)\), the opposite momentum bound persists on the entire real Taylor rectangle \(|a'|,|b'|\leq a\): boost displacement is \(O(a\sqrt{Q_\gamma})\), while the base opposite momentum is bounded below by a constant times \((1+Q_\gamma)^{-1/2}\). On a vacuum strip with the retained variable in a fixed compact subset of its upper half-plane and opposite height \(Y\geq1\), each mixed fourth derivative is bounded by

\[
C(1+Q_\gamma)^m e^{-c_Q Q_\gamma}.
\tag{11}
\]

Here powers of \(Y\) are absorbed using the surviving opposite weight in (10); part of the Gaussian is retained to control \(Q_\gamma\). Separate evenness gives an extra factor \(a^4\). In the complementary case \(a>\kappa_0/(1+Q_\gamma)\), a crude Gaussian bound for the four orbit terms gives the same form, since \(1\leq C a^4(1+Q_\gamma)^4\). Summing these bounds proves

\[
\sup_{z\in Q,\,Y\geq1}
\left|e^{-\pi KY/12}\mathcal R_K(u)(z,iY)\right|
\leq C_Q u^2,
\tag{12}
\]

and the mirrored estimate. The normalized oscillator factors are bounded on these strips. Equation (4) therefore permits both termwise vacuum projections, and (5) makes their limits zero. This proof controls the accumulation toward the chiral boundary explicitly.

## Low-energy distribution and injectivity

The low-band classification in the companion note is uniform for \(0<u\leq U\). Indeed \(\lambda_u<1/5\), so any nonzero charge of dimension at most \(11/20\) has base dimension below \(33/40\). If its first-circle charge is nonzero, any additional charge would give base dimension at least \(1/2+d>33/40\); both first-circle momentum and winding nonzero would give at least one. Only primitive pure first-circle momentum or winding remains. If the first-circle charge is zero, the boost cross terms vanish and neither boost lowers the energy. Its base dimension is then \(dN\) for an integer \(N\geq1\); the actual cutoff \(11/20<2d\) forces \(N=1\). Thus only a primitive momentum in one irrational direction remains in this case. Spectator contributions cancel. The primary correction in this band is exactly

\[
\begin{aligned}
2\bigl[\delta_d-2\delta_{d(1+u)}+\delta_{d(1+2u)}\bigr]
\; +\;
4\bigl[\delta_{1/2}-2\delta_{(1+u)/2}+\delta_{(1+2u)/2}\bigr].
\end{aligned}
\tag{13}
\]

All atoms have spin zero. Oscillator and primary shifts begin at dimension one. The entire second-circle part lies in \([d,17d/16]\), separated from the first-circle band beginning at \(1/2\).

In the coordinate \(r=(\Delta-d)/d\), divide the second-circle distribution by two and write

\[
\mu=\sum_j w_j k_{u_j},\qquad
k_u=\delta_0-2\delta_u+\delta_{2u}.
\tag{14}
\]

This series converges as a distribution of order at most two, because

\[
|\langle k_u,\phi\rangle|\leq u^2\|\phi''\|_\infty.
\tag{15}
\]

Its support is contained in \([0,2U]\), and its zeroth and first moments vanish. Moments here mean pairing with a smooth compact cutoff equal to the indicated polynomial near that support. Away from zero, it is the signed atomic measure

\[
\mu=-2\Lambda+(D_2)_*\Lambda,\qquad D_2(r)=2r,
\tag{16}
\]

with locally finite total variation. Its atom set may accumulate or be dense.

The kernel map is injective. If \(\mu=0\), restriction of (16) to \((U,2U]\) forces \(\Lambda=0\) on \((U/2,U]\). Repeating on successive dyadic intervals forces it to vanish on every \((U/2^{n+1},U/2^n]\), hence on \((0,U]\). Absolute weighted convergence in (4) then gives \(\mathcal T_K=0\).

If the full tower primary distribution were positive, its restriction to an interval isolating the second-circle band would make \(\mu\) a positive distribution. A positive distribution is a Radon measure; compact support and zero total mass force it to vanish. Injectivity proves that no nontrivial signed tower (4) is positive.

For nonnegative weights there is an explicit common negative test. Choose a nonnegative smooth test supported below dimension \(1/2\), equal to \(H-(\Delta-d)^2\) throughout \([d,17d/16]\), with \(H\) large enough. Then

\[
\langle\nu_{\mathcal T_K},\phi\rangle
=-4d^2\sum_j w_ju_j^2<0
\tag{17}
\]

for every nontrivial nonnegative tower satisfying (4). If the second moment diverges, the same test on the partial sums tends to \(-\infty\). For nonnegative weights, moment finiteness is therefore also necessary for distributional convergence. Neither conclusion relies on separating individual endpoints.

## Exact telescoping example

Take \(u_j=u_0 2^{-j}\), \(u_0=1/32\), and \(w_j=2^j\). These are admissible rational parameters, and \(\sum_jw_ju_j^2=2u_0^2\). In the energy coordinate put \(L=du_0\). The finite second-circle sum is exactly

\[
2\sum_{j=0}^N2^j
\bigl[\delta_d-2\delta_{d+L2^{-j}}+\delta_{d+2L2^{-j}}\bigr]
=2\left[\delta_{d+2L}-\delta_d
+2^{N+1}(\delta_d-\delta_{d+L2^{-N}})\right].
\tag{18}
\]

Consequently its distributional limit is

\[
2\left[\delta_{d+2L}-\delta_d+2L\delta'_d\right].
\tag{19}
\]

Taylor's theorem bounds the error by \(O(L^2 2^{-N}\|\phi''\|_\infty)\). A nonnegative bump equal to one near \(d\), supported away from \(d+2L\) and the first-circle band, pairs to \(-2\). Thus exact cancellation of every intermediate negative atom leaves a nonpositive distribution at the accumulation point. Equations (8)–(12) nevertheless establish full modular convergence and exact zero chiral projections for this tower.

## Adding the unreplaced background completion

The stronger assertion about \(\mathcal F_K+\mathcal T_K\) uses two properties of the specified background, both established by its transport representation and the endpoint analysis in the companion note.

First, for every fixed rational \(0<r\leq1/16\), its primary shrinking-test limit at

\[
e_r=d(1+r)
\tag{20}
\]

is zero. The original metric energy has the form \(U_M+\sqrt2V_M\), with nonnegative rational coefficients. A nonzero first-block charge with \(U_M=0\) forces \(V_M\geq1/2\). The target coefficient \((1+r)/4\) lies in \((1/4,17/64]\), while spectator coefficients lie in \(\tfrac14\mathbb Z\) and base coefficients in \(\tfrac1{16}\mathbb Z\); none hit this interval. Scalar-perturbed nonzero charges have transcendental energies. For each fixed rational target, the quadratic-norm denominator argument gives original separation \(c_rM^{-6}\). The exponentially summable paired transport then gives

\[
\lim_{\varepsilon\downarrow0}
\langle\nu_{\mathcal F_K},\phi_{\varepsilon,e_r}\rangle=0.
\tag{21}
\]

The nonnegative energy bumps have value one at the target, shrinking support, and derivative bound \(O(\varepsilon^{-1})\); multiply by a compact nonnegative spin cutoff equal to one near zero. Constants may depend on \(r\). No uniform assertion as \(r\downarrow0\) is needed.

Second, the spin-zero background distribution has a locally integrable primitive. This follows directly from the summable interval transport in [integer-flux-route.md](integer-flux-route.md), and survives the locally finite primary convolution. It is a statement across the accumulation point \(d\), not only away from it.

Suppose now that \(\nu_{\mathcal F_K+\mathcal T_K}\) were positive. Every atom of (16) has rational positive location \(r\). On a compact neighborhood away from zero the tower has finite total variation, so its shrinking-test limit is its ordinary aggregate atom mass. Equation (21) and positivity of the sum force each such mass to be nonnegative. Since (16) is purely atomic, this proves

\[
\mu\big|_{(0,\infty)}\geq0.
\tag{22}
\]

On an open energy interval containing the whole second-circle support and excluding the first-circle band, the positive combined distribution is a Radon measure and has a locally integrable primitive. Subtracting the background primitive supplies one for the rescaled distribution \(\mu\), including at \(r=0\).

The following elementary lemma now closes the argument. If a compactly supported distribution \(\mu\) on \([0,2U]\) has zero zeroth and first moments, has a locally integrable primitive across its support, and satisfies (22), then \(\mu=0\). Normalize its primitive \(N\) to vanish below zero. The zero zeroth moment makes \(N\) vanish above \(2U\). On \((0,\infty)\), (22) gives a nondecreasing representative, so \(N\leq0\). The first moment gives

\[
0=\langle\mu,r\rangle=-\int_{\mathbb R}N(r)\,dr.
\tag{23}
\]

Thus \(N=0\) almost everywhere and \(\mu=N'=0\). A derivative of a delta at zero cannot evade the lemma: its primitive is not locally integrable. The primitive hypothesis is supplied by presumed positivity of the combined construction; it does not follow from the second-moment condition alone.

Applying the lemma and kernel injectivity yields \(\Lambda=0\), contradicting nontriviality. Hence no nontrivial signed tower (4) repairs primary positivity of the unreplaced background completion. This conclusion does not assume an isolated background coefficient at \((1,1)\), a locally finite endpoint set, or positive individual tower weights.

## Scope

The obstruction covers a fixed starting radius, bounded rational boost parameters, and the absolute weighted second-moment condition (4). It includes exact telescoping and weights growing toward the zero-boost limit. The background application retains the unreplaced all-index metrics, the specified base, and their dyadic scalar transport assumptions.

Changing the starting radius is a separate possibility. At the abstract second-difference level, moving centers can defeat compact-support arguments: if \(d_n=d_0+nh\), with \(d_0,h>0\), then \(\sum_{n\geq0}(n+1)[\delta_{d_n}-2\delta_{d_n+h}+\delta_{d_n+2h}]\) converges locally to \(\delta_{d_0}\). Realizing those centers as primitive circle momentum energies also sends the corresponding winding energies \(1/(4d_n)\) toward zero. The abstract telescoping identity therefore supplies neither an isolated low band nor convergence and positivity of the full Narain sum. No construction with varying radius or additional external corrections is excluded here.

## Verification

Two independent full-artifact reviewers accepted the rational chiral classification and mixed count, normal and state/primary distribution convergence, both vacuum-strip bounds, exhaustive low-band isolation, kernel injectivity, dyadic derivative remainder, targetwise background extraction, and the locally integrable primitive argument. Additional independent checks covered the strip estimate and the abstract primitive lemma. Lead review made the actual-energy exclusion of multiple irrational-direction charges explicit. Final review corrected the distinction between convergence of the unrenormalized parameter series and existence of a finite-part extension; no extension across zero is used in the proof. Local links, display delimiters, display spacing and trailing whitespace were checked. This note is frozen.
