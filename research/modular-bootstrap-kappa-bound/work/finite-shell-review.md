# Independent finite thermal moment review

**Verdict: ACCEPT.** The [finite thermal moment theorem](../output/finite-shell-moment.md) was read in full and independently checked against the fixed-order window formula and scalar measure convention. No correction is required. This review verifies the new interpolation argument conditional on the inherited thermal-window, vacuum-source, and positive-compression estimates; it does not independently reprove those inputs.

## Normalization

For \(m=N+1\) increasing shell energies \(y_i\), the scalar numerator \(\rho_{i,a}(E)=E\mathbf1_{[ay_i,ay_i+1]}(E)\) has unit ordinary mass because \(d\omega_0=dE/E\). Thus its moment is exactly \(K_{ji}(a)=\int_{ay_i}^{ay_i+1}v_{j,a}(E)\,dE\).

Put \(x_i=1-y_i/\gamma\), \(\lambda=4\pi\gamma a\), and \(s_i=2\pi/\sqrt{x_i}\). The correct positive column factor is

\[
L_i=\int_0^1e^{-s_i u}\,du=\frac{1-e^{-s_i}}{s_i},
\qquad
D_i(a)=\lambda x_i^{-1/4}e^{-\lambda(1-\sqrt{x_i})}L_i.
\]

The phase changes by \(-s_i u+O(a^{-1})\) across the interval, so \(L_i\) cannot be replaced by one. For fixed N, the exact matrix satisfies \(K(a)\operatorname{diag}(D_i^{-1})=A+O_N(a^{-1})\), where \(A_{ji}=G_{32+j}(x_i)\). Its eventual invertibility follows from \(\det A>0\).

## Determinant and source

The positive odd-power expansion of \(\sinh(nt)\), Cauchy–Binet, and positive generalized Vandermonde determinants prove strict total positivity. Integration against \(\mathbf1_{t<z}\sinh(t/2)\) preserves strict positivity: the ordered determinant integral has a positive integrand on \(0<t_1<z_1<t_2<z_2<\cdots<t_m<z_m\). Since increasing energy gives increasing z, the theorem has the correct orientation \(\det A>0\).

Let \(x_\kappa=1-\kappa/\gamma\), \(g_\kappa=(G_{32+j}(x_\kappa))_{j=0}^{m-1}\), and \(t_j=-\langle v_{j,a},\nu_a\rangle\). Source concentration gives \(t/t_0\to g_\kappa/G_{32}(x_\kappa)\), with \(t_0>0\) eventually. Therefore the exact interpolation coefficients obey

\[
\frac{D_i(a)c_i(a)}{t_0(a)}
\longrightarrow
\frac{(A^{-1}g_\kappa)_i}{G_{32}(x_\kappa)}.
\]

Cramer's rule gives sign \((-1)^i\), for \(i=0,\ldots,m-1\), with every limiting coefficient nonzero. The positive diagonal scaling and positive source normalization preserve the eventual signs \((+,-,+,\ldots)\) of the exact coefficients.

For the next row, the augmented determinant gives \(\operatorname{sgn}\Delta_m=(-1)^m\). In particular, the exact unmatched overlap has the normalization

\[
\frac{\langle v_{m,a},\nu_a+r_a\,d\omega\rangle}{t_0(a)}
\longrightarrow
-\frac{\Delta_m}{G_{32}(x_\kappa)}\ne0.
\]

This verifies the retained source exponent and, through energy Cauchy–Schwarz and the next window's energy upper rate, the compact-seed energy lower rate \(4\pi M_\gamma\).

## Cost and scope

The polynomial bookkeeping and explicit margin are correct.

* The window contributes \(O(a)\), the vacuum numerator contributes \(O(aE)\), and \(\sum_J\int_0^b E\,d\omega_J=O(a^2)\). Thus the target bound has prefactor \(a^4\); the factor E is retained at scalar zero.
* Dividing by \(D_i\), whose prefactor is proportional to a, gives \(a^3\). Multiplication by the scalar bump numerator contributes another a, and division by the reserve contributes \(a^{10}\), giving the stated \(a^{14}\) relative bound.
* On \(I=(1/5,21/100)\), \(F_\gamma\) decreases and \(F_\gamma(y)>F_\gamma(21/100)>11/20\), while \(M_\gamma<13/25\). Hence \(F_\gamma(y)-M_\gamma>3/100\), giving decay rate strictly larger than \(3\pi/25\).

The result holds for each fixed N and fixed node configuration. Conditioning constants and the starting scale may depend on both. The next-window obstruction applies to this square m-bump/m-window prescription; it does not exclude a growing number of bumps or general signed distributed profiles. The theorem neither imposes the threshold equation nor proves the Schur-energy upper bound required by the complete shell criterion. It therefore proves affordable finite signed moment matching, with an explicit obstruction to this fixed architecture, and claims no improved feasible κ.

Only this review file was written by the independent reviewer. No numerical quadrature, Schur-matrix truncation, or spectral enumeration is used as proof evidence.
