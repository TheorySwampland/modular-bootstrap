# Actual Gram control for a growing macroscopic window grid

The complete source estimate for individual macroscopic windows extends to every linear combination on a growing, asymptotically dense parameter grid. The new input is a polynomial lower bound for the actual energy Gram matrix, uniform in its growing dimension. The coefficients of the combination are unrestricted.

Set \(B=\beta a\), \(\beta=9/25\), and fix a nondegenerate compact interval

$$
 \Gamma=[\gamma_-,\gamma_+]\Subset(0,\beta).
 \tag{1}
$$

Let \(N=N(a)\) be a positive integer satisfying

$$
 N\longrightarrow\infty,\qquad
 N=o(a^{2/5}),
 \qquad
 s_\pm=\sqrt{\frac{\gamma_\pm}{\beta-\gamma_\pm}}.
 \tag{2}
$$

Use the index set and genuine compressed windows

$$
 \begin{gathered}
 \mathcal J_a=\{j\in\mathbb Z:\ Ns_-\le j\le Ns_+\},
 \qquad d_a=|\mathcal J_a|\sim(s_+-s_-)N,\\
 \gamma_j=\frac{\beta(j/N)^2}{1+(j/N)^2},
 \qquad
 F_{j,a}=e^{4\pi\gamma_ja}
 \mathbf1_{\Omega_B}V_{\gamma_ja}.
 \end{gathered}
 \tag{3}
$$

There are constants \(c,C>0\), depending on \(\Gamma\) but independent of \(a,N\) and the complex coefficient vector \(b\), such that

$$
 \boxed{
 c a^{-4}\sum_{j\in\mathcal J_a}|b_j|^2
 \le
 Q_B\!\left(\sum_{j\in\mathcal J_a}b_jF_{j,a}\right)
 \le
 C a^C\sum_{j\in\mathcal J_a}|b_j|^2 .
 }
 \tag{4}
$$

Thus the actual energy Gram matrix is positive definite and has polynomial condition number, even though \(d_a\to\infty\). For example, \(N=\lfloor a^{1/3}\rfloor\) is allowed. The parameter mesh is \(O(N^{-1})\) on the whole fixed macroscopic interval \(\Gamma\).

For the unchanged rational compensator \(w^{\mathrm B}\), let \(h_a^{\mathrm B}=(R\nu_a^{\mathrm B})_{\Omega_B}\) be the complete actual signed source. If

$$
 \Gamma\subset
 \left[\kappa,\gamma_*\right],
 \qquad
 \kappa=\frac3{20},\qquad
 \gamma_*=\frac{1503}{5000},
 \tag{5}
$$

then the full growing span satisfies

$$
 \boxed{
 \limsup_{a\to\infty}\frac1a
 \log
 \sup_{\substack{F\in\operatorname{span}\{F_{j,a}:j\in\mathcal J_a\}\\F\ne0}}
 \frac{|\langle F,h_a^{\mathrm B}\rangle|}
      {\sqrt{Q_B(F)}}
 \le 7.536
 <4\pi\sqrt\beta .
 }
 \tag{6}
$$

This includes intervals meeting both sides of the previously treated endpoint \(\gamma=7/25\), and it includes all combinations on the grid in the cancellation interval \([7/25,\gamma_*]\). It is stronger than a collection of pointwise bounds: possible cancellation in the energy denominator of a combination is controlled by (4).

The [entry](../ENTRY.md) was read in full. The fixed-order exterior expansion, rectangular positivity estimate, and rough-coercivity interface are the established ones in [macroscopic-window-energy.md](macroscopic-window-energy.md). The complete source bound on \([7/25,\gamma_*]\) is [radial-contour-source.md](radial-contour-source.md); the interval \([\kappa,7/25]\) is already covered by the former energy note. No previous numerical certificate is rerun here.

## A trigonometric boundary frame

Write

$$
 F_b=\sum_{j\in\mathcal J_a}b_jF_{j,a},
 \qquad
 \mathcal V_b(E)=
 \sum_{j\in\mathcal J_a}
 b_j e^{4\pi\gamma_ja}v_{\gamma_ja}^{\mathrm{osc}}(E).
 \tag{7}
$$

The superscript denotes the entire oscillatory continuation. Near the shaped boundary used below, every \(E\) is greater than every \(\gamma_ja\), so this continuation is the physical window value. It does not replace a discarded tail on the source or target.

Let \(E=\beta a+u\), \(1\le u\le N+1\). The fixed-order expansion with \(\nu=32\), uniform for \(\gamma\in\Gamma\), gives

$$
 \frac{e^{4\pi\gamma a}}{a}
 v_{\gamma a}^{\mathrm{osc}}(\beta a+u)
 =
 A_\gamma
 \cos\!\left(\Phi_{\gamma,a}
 +2\pi u\sqrt{\frac{\gamma}{\beta-\gamma}}\right)
 +O_\Gamma\!\left(\frac{1+u^2}{a}\right),
 \tag{8}
$$

where \(\Phi_{\gamma,a}\) is real and

$$
 \begin{gathered}
 r_\gamma=\frac{\beta-\gamma}{\gamma},\\
 A_\gamma=
 8\pi\gamma\,r_\gamma^{-67/4}
 \sqrt{
 \frac1{(65/2)^2}
 +\frac{r_\gamma^{-1}}{(67/2)^2}
 },
 \qquad
 0<c_\Gamma\le A_\gamma\le C_\Gamma .
 \end{gathered}
 \tag{9}
$$

For completeness, the exterior formula has phase
\[
4\pi\gamma a\sqrt{E/(\gamma a)-1}
-\frac{33\pi}{2}-\frac\pi4.
\]
Its Taylor expansion at \(E=\beta a\) has linear coefficient \(2\pi\sqrt{\gamma/(\beta-\gamma)}\) and error \(O_\Gamma(u^2/a)\). The amplitude varies by \(O_\Gamma(u/a)\), and the Bessel expansion itself has error \(O_\Gamma(a^{-1})\). These give (8) uniformly over the growing interval in \(u\), since \(N=o(a^{2/5})\).

The parameter choice (3) now produces the exact trigonometric polynomial

$$
 T_b(u)=
 \sum_{j\in\mathcal J_a}
 b_jA_{\gamma_j}
 \cos\!\left(\Phi_{\gamma_j,a}+\frac{2\pi j}{N}u\right).
 \tag{10}
$$

All indices are positive for sufficiently large \(a\). On the interval \([1,N+1]\), the positive and negative integer frequencies are distinct. Orthogonality therefore gives, for arbitrary complex coefficients and arbitrary phases,

$$
 \begin{aligned}
 \int_1^{N+1}|T_b(u)|^2\,du
 &=\frac N2\sum_{j\in\mathcal J_a}
       |b_j A_{\gamma_j}|^2,\\
 \int_1^{N+1}|T_b'(u)|^2\,du
 &\le (2\pi s_+)^2
       \int_1^{N+1}|T_b(u)|^2\,du .
 \end{aligned}
 \tag{11}
$$

The varying phases do not cause a conditioning loss.

The actual nonzero integer-spin boundaries are

$$
 \tau_J=B+\frac{J^2}{4B},
 \qquad
 u_J=\frac{J^2}{4\beta a},
 \qquad
 J>0,\quad 1\le u_J\le N+1 .
 \tag{12}
$$

These rows have \(J=O(\sqrt{aN})=o(a)\), and their mesh size, including the distances to the interval endpoints, is at most

$$
 h_a=C\sqrt{\frac Na}=o(1).
 \tag{13}
$$

Give each \(u_J\) its Voronoi cell in \([1,N+1]\), clipped at the two endpoints, and let \(\omega_J\) be the length of that cell. Then \(\sum_J\omega_J=N\), and every point of the cell is within \(h_a\) of its center after enlarging the fixed constant in (13).

For any differentiable function \(T\), the fundamental theorem of calculus and Cauchy--Schwarz on each cell imply
\[
\sum_J\int_{\text{cell }J}|T(u)-T(u_J)|^2\,du
\le h_a^2\int_1^{N+1}|T'(u)|^2\,du.
\]
Apply this to (10), use (11), and absorb the \(O(h_a^2)\) term. For all sufficiently large \(a\),

$$
 \sum_J\omega_J|T_b(u_J)|^2
 \ge cN\|b\|_2^2 .
 \tag{14}
$$

By (8), \(d_a=O(N)\), and Cauchy--Schwarz in the coefficient index,

$$
 \sup_{1\le u\le N+1}
 \left|\frac{\mathcal V_b(\beta a+u)}a-T_b(u)\right|
 \le C\frac{N^{5/2}}a\|b\|_2.
 \tag{15}
$$

The norm of this error in the weighted sample space is at most \(CN^3a^{-1}\|b\|_2\). Its ratio to the lower bound \(c\sqrt N\|b\|_2\) in (14) tends to zero precisely under \(N^{5/2}/a\to0\). Hence

$$
 \boxed{
 \sum_J\omega_J|\mathcal V_b(\tau_J)|^2
 \ge c a^2N\|b\|_2^2 .
 }
 \tag{16}
$$

This is a frame inequality for genuine boundary values at actual integer spins.

## Energy controls every boundary jump

Extend \(F_b\) by zero into the rectangular band of cutoff \(T=3\beta a\), and denote its full positive operator by \(P_T\). The rectangle contains \(\Omega_B\), as well as both intervals \([\tau_J-1,\tau_J]\) and \([\tau_J,\tau_J+1]\) for every selected row and all sufficiently large \(a\). The energy of the extension is \(Q_B(F_b)\).

Positivity and the established norm bound \(\|P_T\|\le Ca^3\) give

$$
 \|P_TF_b\|^2\le Ca^3Q_B(F_b).
 \tag{17}
$$

On a selected row, \(\tau_J-|J|\ge ca\), and ordinary Lebesgue measure on either unit interval is at most \(Ca\) times the reference measure. The analytic functions

$$
 H_J^+(E)=(RF_b)_J(E),\qquad
 H_J^-(E)=\mathcal V_b(E)+(RF_b)_J(E)
 \tag{18}
$$

agree with \(P_TF_b\) on the exterior and interior interval, respectively. Therefore

$$
 \|H_J^\pm\|_{L^2([\tau_J,\tau_J\pm1],\,dE)}
 \le Ca^2\sqrt{Q_B(F_b)} .
 \tag{19}
$$

The notation in (19) means the unoriented unit interval with the indicated endpoints. Both branches are holomorphic on \(|E-\tau_J|\le\sqrt a\). The selected output spin is nonzero, so the scalar output square-root term is absent from this local analytic function. The full rank correction remains in \(P_T\), \(Q_B\), and the estimate (17).

The existing rough inverse estimate and the complex cosine-kernel bound imply

$$
 \sup_{|E-\tau_J|\le\sqrt a}
 |(RF_b)_J(E)|
 \le e^{Ca}\sqrt{Q_B(F_b)} .
 \tag{20}
$$

This holds for every \(F_b\), with no preliminary lower Gram bound. In detail, rough coercivity bounds \(\|F_b\|\) by \(e^{Ca}\sqrt{Q_B(F_b)}\). Every input energy is \(O(a)\), while the imaginary parts of the output square roots on this disk are \(O(1)\), since \(\tau_J\pm J\ge ca\). Thus the additional complex-kernel growth is at most \(e^{C\sqrt a}\), which is absorbed in (20).

The normalized exterior Bessel formula also gives

$$
 \sup_{|E-\tau_J|\le\sqrt a}
 |\mathcal V_b(E)|
 \le e^{C\sqrt a}\|b\|_2 .
 \tag{21}
$$

A fixed polynomial in \(a\) and the factor \(\sqrt{d_a}\) have been absorbed into the exponential. The gap \(\beta-\gamma_+>0\) keeps this entire disk a distance comparable to \(a\) from every turning point. The fixed-order Bessel expansion in the corresponding complex sector has growth \(e^{C\sqrt a}\), uniformly in \(j,J\).

To avoid any circular use of the desired Gram estimate, keep the two normalizations in (20) and (21) separate. Taylor truncate each term in (18), at \(\tau_J\), to degree

$$
 \ell=\left\lceil\frac{C_1a}{\log a}\right\rceil .
 \tag{22}
$$

Choose the fixed constant \(C_1\) sufficiently large. Cauchy's estimate on the disk of radius \(\sqrt a\) gives, on each unit interval, Taylor errors bounded respectively by

$$
 \sqrt{Q_B(F_b)}
 \quad\text{and}\quad
 e^{-a}\|b\|_2 .
 \tag{23}
$$

Indeed, the common geometric factor is at most \(2a^{-(\ell+1)/2}\); it can absorb both \(e^{Ca}\) in (20) and \(e^{C\sqrt a+a}\) in (21).

For a polynomial \(p\) of degree at most \(\ell\) on a unit interval, orthonormal Legendre expansion gives
\[
|p(\text{endpoint})|\le(\ell+1)\|p\|_{L^2}.
\]
The center \(\tau_J\) is an endpoint of each observation interval, so this is an endpoint estimate with no extrapolation. Combining it with (19), (22), and (23) yields

$$
 |H_J^\pm(\tau_J)|
 \le Ca^3\sqrt{Q_B(F_b)}
      +Ca e^{-a}\|b\|_2 .
 \tag{24}
$$

Subtract the two branches in (18) and sum the squared estimate with the weights \(\omega_J\):

$$
 \sum_J\omega_J|\mathcal V_b(\tau_J)|^2
 \le Ca^6NQ_B(F_b)
      +Ca^2Ne^{-2a}\|b\|_2^2 .
 \tag{25}
$$

The lower frame bound (16) absorbs the final term in (25), proving the lower estimate in (4).

For the upper estimate, the established exterior-tail identity gives \(Q_B(F_{j,a})\le Ca^C\), uniformly in \(\gamma_j\in\Gamma\). The triangle inequality for the positive energy norm and Cauchy--Schwarz in \(j\) give
\[
Q_B(F_b)\le
\left(\sum_j|b_j|\sqrt{Q_B(F_{j,a})}\right)^2
\le Ca^C d_a\|b\|_2^2.
\]
Since \(d_a=O(N)\le O(a)\), the extra factor is absorbed into the fixed polynomial. This proves all of (4).

## The complete growing-span source contraction

Let \(\mathsf G_a\) and \(\mathbf I_a\) be the actual energy matrix and source vector,

$$
 (\mathsf G_a)_{jk}=\langle F_{j,a},P_{\Omega_B}F_{k,a}\rangle,
 \qquad
 (\mathbf I_a)_j=\langle F_{j,a},h_a^{\mathrm B}\rangle .
 \tag{26}
$$

For \(\Gamma\) as in (5), the previously proved individual-window bound is uniform:

$$
 \sup_{\gamma\in[\kappa,\gamma_*]}
 \frac{|\langle \mathbf1_{\Omega_B}V_{\gamma a},
                      h_a^{\mathrm B}\rangle|}
      {\sqrt{Q_B(\mathbf1_{\Omega_B}V_{\gamma a})}}
 \le \exp[(7.536+o(1))a].
 \tag{27}
$$

On \([\kappa,7/25]\), the stronger constant is \(7.51349265536\ldots\). On \([7/25,\gamma_*]\), the meromorphic-contour theorem gives \(7.536\). The error terms and parameter uniformity in both established results are unchanged.

The upper estimate in (4), applied to a single coefficient, converts (27) into \(|(\mathbf I_a)_j|\le\operatorname{poly}(a)e^{(7.536+o(1))a}\). The lower estimate in (4) now gives the actual Gram contraction

$$
 \begin{aligned}
 \sup_{b\ne0}
 \frac{|b^*\mathbf I_a|}
      {\sqrt{b^*\mathsf G_ab}}
 &=
 \sqrt{\mathbf I_a^*\mathsf G_a^{-1}\mathbf I_a}\\
 &\le
 c^{-1/2}a^2\|\mathbf I_a\|_2
 \le
 \exp[(7.536+o(1))a],
 \end{aligned}
 \tag{28}
$$

because \(d_a\) has polynomial size. This proves (6).

All pairings in (26)--(28) use the same complete actual \(h_a^{\mathrm B}\). In particular, the signed MWK remainder, every physical spin row, the unit atom, and the retained low block remain present. The actual-to-raw replacement rate below \(6.869\), the second replacement rate below \(6.67\), and the low-block rate below \(5\), already included in (27), do not gain an exponential cost in the growing Gram contraction.

## Scope of the new control

The energy theorem (4) holds on every fixed compact interval in \((0,\beta)\), including intervals above \(\gamma_*\). The source theorem (6) uses the currently proved source interval in (5). It does not control the missing macroscopic parameters merely from the energy conditioning.

The grid becomes dense, but its spacing \(N^{-1}\) is much larger than \(a^{-1}\), and the estimate does not cover arbitrary much more closely spaced windows, arbitrary continuum superpositions, or derivatives obtained by coalescing parameters. No exhaustion of the full near-null space follows. The result establishes a growing family of actual macroscopic combinations with a strict source margin; the full inverse complement remains open. The threshold-coordinate reduction in [threshold-source-reduction.md](threshold-source-reduction.md) continues to make a strict full inverse margin the remaining requirement for the complete augmented bound.
