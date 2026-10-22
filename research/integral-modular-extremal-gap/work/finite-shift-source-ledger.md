# Complete source ledger for the finite-shift diagnostic

The specified shifted transport now has a complete fixed-jet source decomposition with two distinct remaining questions: the turning-cut contribution at unbounded physical shifts, and cancellation among the spin-integrated determinant-pole columns. The direct Padé error and the complete target projection, including the target-weight mismatch, are below the required cap. Bounded physical shifts also have a superexponentially small turning cut.

The actual origin-pole row weights have a uniform physical-shift bound and an integrable full-spin tail. This removes the earlier weak-limit extrapolation at the origin cluster. It does not remove either of the two remaining questions, and no actual obstruction or complete inverse upper bound for this candidate is asserted.

The [entry](../ENTRY.md) was read in full. The candidate remains exactly [specified-shifted-source.md](specified-shifted-source.md). The new inputs are [finite-shift-pole-reduction.md](finite-shift-pole-reduction.md) and [translated-pade-stability.md](translated-pade-stability.md).

## Actual source and scale jet

Keep the source measure and operators

$$
\begin{gathered}
\sigma_{a,J}=\mu_{a,J}^{>}-\mathbf1_{J=0}M(a)\delta_g,
\qquad
\nu_{a,J}^{>}=(\mathcal T_J^*-I)\sigma_{a,J},\\
\nu_a^{\mathrm{full}}=\nu_a^{>}-\mu_a^{<},
\qquad h_a=(R\nu_a^{\mathrm{full}})|_{\Omega_B},\\
\delta_J=\frac{J^2}{4B},\qquad
0\le\frac{\delta_J}{a}\le\frac{\kappa^2}{4\beta}=.015625.
\end{gathered}
\tag{1}
$$

The scalar denominator includes the prescribed \(\mathcal P_\Lambda^2\); the nonscalar denominator has no additional finite factor. The integer \(M(a)\) is the prescribed nearest integer to the scalar-cut quotient. No value of \(M\), target weight, or projection degree is changed here.

For a genuine radial scale, define

$$
\mathcal B_a(\gamma)
=\sum_J\int(I-\mathcal T_J)v_{\gamma a}\,d\sigma_{a,J},
\qquad
V_j=\left.\partial_{\lambda_H}^{\,j}\widetilde v_H\right|_{H=B},
\quad \lambda_H=4\pi H.
\tag{2}
$$

Every fixed \(j\) gives the exact normalized raw coefficient

$$
\mathfrak b_{j,a}
=e^{4\pi\beta a}\sum_J\int(I-\mathcal T_J)V_j\,d\sigma_{a,J}.
\tag{3}
$$

The coefficient of \((\gamma-\beta)^j\) in \(e^{4\pi\beta a}\mathcal B_a(\gamma)\) is \((4\pi a)^j\mathfrak b_{j,a}/j!\). The row shifts are held fixed in this genuine scale derivative.

## Every part of the nonscalar row

Use the exact functions \(Y_{j,\delta}\), \(Z_{j,\delta}\), complete principal parts, and turning-cut function \(C_{j,\delta}\) of the pole-reduction note. For each nonscalar row write

$$
\begin{aligned}
\mathscr P_{j,\delta}(E)
&=\frac{\Pi_B(E-\delta)}{P_\delta(E)}
\sum_{\alpha,h}c_{\alpha,h}^{(j,\delta)}
\mathcal K_{N,h}(q_{\alpha,\delta},\xi(E)),\\
\mathscr C_{j,\delta}(E)
&=\frac{\Pi_B(E-\delta)}{P_\delta(E)}
(I-\Pi_N)C_{j,\delta}(\xi(E)),\\
\mathscr D_{j,\delta}(E)
&=\frac{\Pi_B(E-\delta)}{P_\delta(E)}
Z_{j,\delta}(\xi(E)),\\
\mathscr T_{j,\delta}(E)
&=-\frac{\Pi_B(E-\delta)}{P_\delta(E)}
\Pi_N Z_{j,\delta}(\xi(E)).
\end{aligned}
\tag{4}
$$

The exact row identity is

$$
(I-\mathcal T_\delta)V_j
=\mathscr P_{j,\delta}+\mathscr C_{j,\delta}
+\mathscr D_{j,\delta}+\mathscr T_{j,\delta}.
\tag{5}
$$

All determinant principal parts, including multiplicities, are retained in \(\mathscr P\). The finite-cut contour encloses \([B-\delta,B]\) in the shifted energy. At each fixed \(a\), the equal-scale fixed-jet entire remainder is a polynomial of degree at most \(m+K+k_a+C_j\); it is reproduced by the actual \(N\) for large \(a\). This algebraic identity still makes sense for the whole physical shift range. Uniform estimates for its separate terms have different scopes.

The direct and target-projection estimates extend to the whole physical spin sum:

$$
\begin{aligned}
\limsup_{a\to\infty}\frac1a\log
\left|e^{4\pi\beta a}
\sum_{J\ne0}\int\mathscr D_{j,\delta_J}\,d\mu_{a,J}^{>}\right|
&<7.522,\\
\limsup_{a\to\infty}\frac1a\log
\left|e^{4\pi\beta a}
\sum_{J\ne0}\int\mathscr T_{j,\delta_J}\,d\mu_{a,J}^{>}\right|
&<7.39.
\end{aligned}
\tag{6}
$$

The uniform transfer costs are at most \(e^{16.454\delta}\) for the direct error and \(e^{21.556\delta}\) for the target projection. Both are integrable against the exact leading spin envelope \(e^{-q_\kappa\delta}\), where \(q_\kappa>38.935\). The signed MWK remainder retains its separate strict entropy deficit. Thus (6) includes the full MWK source, not only its positive leading part.

In contrast, for every fixed \(D<\infty\) the proved cut estimate is only

$$
\left|e^{4\pi\beta a}
\sum_{\substack{J\ne0\\\delta_J\le D}}
\int\mathscr C_{j,\delta_J}\,d\mu_{a,J}^{>}\right|
\le\exp[-\rho a\log a+O_{D,j}(a)].
\tag{7}
$$

For physical shifts of order \(a\), the turning factor is a fixed ratio raised to \(K\), rather than \(a^{-K}\) times a bounded constant. The \(O_D(a)\) in (7) is not uniform as \(D\) grows with \(a\). The origin-pole bound \(e^{9.19\delta}\) does not apply to this turning-cut term.

## Scalar row, atom, and cut

The scalar row is not the zero-shift continuation of the nonscalar row. Its finite square factor clears every fixed determinant principal part. For each fixed \(j\), eventually \(j\le K\), and the same finite-degree module calculation applies with the actual scalar \(N=m+k_a+2K+208\). It leaves the scalar Padé error multiplied by a fixed-jet transfer coefficient. Therefore

$$
\limsup_{a\to\infty}\frac1a\log
\left|e^{4\pi\beta a}
\int(I-\mathcal T_0^{\mathrm{scalar}})V_j\,
d\left(\mu_{a,0}^{>}-M(a)\delta_g\right)\right|
<7.522.
\tag{8}
$$

For \(j=0\), this raw scalar residual is exactly zero. For fixed \(j>0\), the upper bound includes the actual \(M(a)\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}\). Multiplication by this \(M\) changes the endpoint polynomial factor, not the established exponential source rate. It is not replaced by a unit atom or discarded by a full-spin comparison.

The scalar cut has its own exact rounding identity:

$$
M_*=\frac{\int r_a(E)\,d\mu_{a,0}^{>}(E)}{r_a(g)},
\qquad |M-M_*|\le\frac12,
\qquad
\left|\int S_B\,d\nu_{a,0}^{>}\right|\le\frac12r_a(g).
\tag{9}
$$

It remains present in the full sample identity

$$
\int Rf\,d\nu_a^{>}
=\sum_{J,k}d_{J,k}(Rf)_J(E_k(B)+\delta_J)
-12\mathcal M(f)\int S_B\,d\nu_{a,0}^{>}.
\tag{10}
$$

Neither (8) nor (9) cancels a nonscalar turning-cut term. The low block also remains explicit. With \(\phi_J=(Rf)_J-s_0\zeta_J\), the augmented source is

$$
\mathcal A_a(f,s_0)
=6s_0+\sum_J\int(\mathcal T_J\phi_J-\phi_J)\,d\sigma_{a,J}
-\sum_J\int\phi_J\,d\mu_{a,J}^{<}.
\tag{11}
$$

Its norm is measured using \(Q_B(f)+|s_0|^2/Q(\theta)\). The genuine radial test has \(s_0=0\); the threshold coordinate cannot be silently used to cancel that test.

## Complete unresolved expression

Define the all-spin pole and cut source terms

$$
\begin{aligned}
\mathfrak P_{j,a}
&=e^{4\pi\beta a}
\sum_{J\ne0}\int\mathscr P_{j,\delta_J}\,d\mu_{a,J}^{>},\\
\mathfrak C_{j,a}
&=e^{4\pi\beta a}
\sum_{J\ne0}\int\mathscr C_{j,\delta_J}\,d\mu_{a,J}^{>}.
\end{aligned}
\tag{12}
$$

Equations (3)–(8) give the complete fixed-jet ledger

$$
\boxed{\mathfrak b_{j,a}=\mathfrak P_{j,a}+\mathfrak C_{j,a}
+\mathfrak E_{j,a},\qquad
\limsup_{a\to\infty}a^{-1}\log|\mathfrak E_{j,a}|<7.522.}
\tag{13}
$$

The scalar atom, scalar retained measure, direct error, and full target mismatch are included in \(\mathfrak E\). Equation (13) has two separate open obligations.

* The unbounded-shift part of \(\mathfrak C_{j,a}\) requires an estimate retaining the joint signed Bessel phase and the full physical spin sum. Equation (7) only controls its bounded-shift part.
* The complete \(\mathfrak P_{j,a}\) requires control of cancellation among all integrated pole columns. Conjugate macroscopic poles have coincident leading scale slopes. A leading-slope Vandermonde calculation alone does not separate them, and an isolated positive origin contribution is not a lower bound for (13).

The finite-dimensional evaluation lemma in the pole-reduction note explains a possible subexponential separation after the actual integrated column asymptotics have been proved. Those asymptotics, and the needed scale-uniform remainder, are not currently established.

For genuine windows on \(\beta-10^{-6}\le\gamma\le\beta\), the unchanged actual-to-raw interface is

$$
\left|
\frac{\langle G_{\gamma,a},h_a\rangle-\mathcal B_a(\gamma)}
{\sqrt{Q_B(G_{\gamma,a})}}
\right|
\le e^{(6.68+o(1))a}+e^{(5+o(1))a}.
\tag{14}
$$

Thus a complete raw lower bound obtained from (13) could transfer to an actual inverse obstruction. Equations (6)–(13) do not supply that lower bound.

## An exact spin-and-cut proxy

There is a cancellation mechanism that is lost by estimating the cut Bessel branches separately. The following identities are exact integral identities; their application to the actual candidate remains unproved.

For \(q,c>0\) and fixed nonnegative integers \(\mu,\nu\), expansion of the Bessel series and termwise Laplace integration give

$$
\begin{aligned}
\int_0^\infty e^{-qt}t^{\mu/2}I_\mu(2\sqrt{ct})\,dt
&=c^{\mu/2}q^{-\mu-1}e^{c/q},\\
\int_0^\infty e^{-qu}u^{\nu/2}J_\nu(2\sqrt{cu})\,du
&=c^{\nu/2}q^{-\nu-1}e^{-c/q}.
\end{aligned}
\tag{15}
$$

The positive \(I\)-branch growth and the signed \(J\)-branch decay therefore cancel in the triangular shift integral \(\delta=t+u\):

$$
\int_0^\infty\!\!\int_0^\infty
e^{-q(t+u)}t^{\mu/2}I_\mu(2\sqrt{ct})
u^{\nu/2}J_\nu(2\sqrt{cu})\,dt\,du
=c^{(\mu+\nu)/2}q^{-\mu-\nu-2}.
\tag{16}
$$

Even the Gamma-\(1/2\) shift weight of the central spin law preserves this cancellation. Use
\((t+u)^{-1/2}=\pi^{-1/2}\int_0^\infty s^{-1/2}e^{-s(t+u)}\,ds\) in (16), with \(q\) replaced by \(q+s\). The result is

$$
\boxed{
\begin{aligned}
&\int_0^\infty\!\!\int_0^\infty
\frac{e^{-q(t+u)}}{\sqrt{t+u}}\,
t^{\mu/2}I_\mu(2\sqrt{ct})
u^{\nu/2}J_\nu(2\sqrt{cu})\,dt\,du\\
&\qquad=
c^{(\mu+\nu)/2}q^{-\mu-\nu-3/2}
\frac{\Gamma(\mu+\nu+3/2)}{\Gamma(\mu+\nu+2)}.
\end{aligned}}
\tag{17}
$$

Absolute integrability justifies the intervening Fubini steps before the signed \(J\)-integral is evaluated.

A growing turning power must still be retained. For an integer \(K\ge0\), insertion of \(t^K\) into the left side of (17) gives exactly

$$
\frac{c^{(\mu+\nu)/2}K!}{\sqrt\pi}
\int_0^\infty
s^{-1/2}(q+s)^{-\mu-\nu-K-2}
L_K^{(\mu)}\!\left(-\frac{c}{q+s}\right)\,ds.
\tag{18}
$$

This follows by differentiating the first Laplace identity in (15) \(K\) times. In particular, the cancellation of \(e^{\pm c/(q+s)}\) does not justify replacing the right side by a fixed-degree polynomial when \(K\sim\rho a\).

For the actual turning geometry, the schematic correspondence is \(c=4\pi^2B\), \(t=B-E'\), and \(u=\delta-t\). The current candidate additionally has the actual row-dependent \(Q_{r,a}\), its Padé numerator and error, the Legendre projection, the finite cut endpoints, the exact non-Gaussian MWK entropy and null factors, the integer spin sum, and \(K\sim\rho a\). These factors do not separate as in (17). A proof would need a uniform signed estimate with those factors retained, or an exact transform that incorporates them. The central Gaussian weak limit alone cannot supply exponential accuracy on the macroscopic spin range.

No finite denominator factor is retuned in this batch. The proved reductions identify which complete terms must be settled before deciding whether the specified candidate fails or which change would repair it.
