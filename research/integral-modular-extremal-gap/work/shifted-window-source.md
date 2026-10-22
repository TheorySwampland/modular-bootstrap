# Complete radial source of the specified shifted transport

The specified shifted raw transport has an exact genuine-window source identity, with real-axis replacement errors below rate \(6.68\). Its radial diagnostic is therefore a definite signed source problem. The former unshifted turning coefficient does not evaluate that problem: the nonscalar rows already have a zeroth-jet translation residual and a separate target-weight mismatch.

Two positive origin-pole terms survive the full spin average in the first variation at zero shift, with normalized rate above \(7.5596\). This remains a component of that variation. It is not a lower bound for the actual finite-shift source: the other finite poles, entire propagation and evolution to the specified shifts have not been dominated.

The [entry](../ENTRY.md) was read in full. The candidate is fixed in [specified-shifted-source.md](specified-shifted-source.md). Its exact row decomposition is in [shifted-radial-residual.md](shifted-radial-residual.md). This note supplies the complete physical source, actual-energy replacement and full-spin interpretation. No denominator or multiplicity is changed.

## Fixed source and genuine test

Keep

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad B=\beta a,\quad g=\kappa a,
\quad\epsilon_0=.001,\quad c=.255,\quad d=.025,\\
m=\lfloor .227a\rfloor,\quad K=\lfloor .0001a\rfloor,\quad
N=m+\deg L_a+2K+208,\quad N/a\to\nu=.2272,\\
\delta_J=\frac{J^2}{4B},\quad\tau_J=B+\delta_J,\quad
r_J=\frac{\delta_J}{ad},\quad\Pi_J(E)=\Pi_B(E-\delta_J).
\end{gathered}
\tag{1}
$$

Every \(Q_{J,a}\) uses the exact translated positive measure \(\mu_{a,r_J}\) and the same original scalar target weight \(L_a(x)(q_a-x)\). Up to irrelevant constants,

$$
P_0(E)=\mathcal P_\Lambda(E/B-1)^2(B-E)^KQ_{0,a}(\xi(E)),
\qquad
P_J(E)=(\tau_J-E)^KQ_{J,a}(\xi(E))
\quad(J\ne0).
\tag{2}
$$

The nonscalar continuation at zero shift is therefore different from the scalar row. Define

$$
\begin{gathered}
\sigma_{a,J}
=\mathbf1_{\max(|J|,\epsilon_0a)<E\le g}\mu^{\rm MWK}_{a,J}
-\mathbf1_{J=0}M(a)\delta_g,\\
\mathcal T_Jf=\frac{\Pi_J}{P_J}
\Pi_N\left(\frac{P_Jf}{\Pi_J}\right),\qquad
\nu_{a,J}^{>}=(\mathcal T_J^*-I)\sigma_{a,J},\\
\mu^{<}_{a,J}=\mathbf1_{0<E\le\epsilon_0a}\mu^{\rm MWK}_{a,J},
\qquad \nu_a^{\rm full}=\nu_a^{>}-\mu_a^{<},
\qquad h_a=(R\nu_a^{\rm full})|_{\Omega_B}.
\end{gathered}
\tag{3}
$$

All integrals use the physical support \(|J|\le E\). The genuine radial window and actual dual response are

$$
G_{\gamma,a}=\mathbf1_{\Omega_B}V_{\gamma a},
\qquad (V_{\gamma a})_J(E)=v_{\gamma a}(E),
\qquad q_{\gamma,J}=-(RG_{\gamma,a})_J .
\tag{4}
$$

Its physical trace is independent of \(J\). A polynomial times \(\Pi_J\) is an interpolation coordinate, not an identified genuine null vector.

## Exact complete response

Duality with this directly defined transport gives

$$
\boxed{
\langle G_{\gamma,a},h_a\rangle
=\sum_J\int(I-\mathcal T_J)q_{\gamma,J}\,d\sigma_{a,J}
+\sum_J\int q_{\gamma,J}\,d\mu^{<}_{a,J}.
}
\tag{5}
$$

The retained raw term is

$$
\mathcal B_a(\gamma)
=\sum_J\int[v_{\gamma a}-\mathcal T_Jv_{\gamma a}]
\,d\sigma_{a,J}.
\tag{6}
$$

For \(\gamma\) near \(\beta\), source and target lie below both turning points. Their physical windows equal the entire interior formulas. The exact raw scale coefficient is consequently

$$
c_{k,a}
=e^{4\pi\beta a}\frac{(4\pi a)^k}{k!}
\sum_J\int(I-\mathcal T_J)
[\partial_\Lambda^k\widetilde v_B](E)\,d\sigma_{a,J}(E).
\tag{7}
$$

The row shifts and denominators remain fixed in this genuine scale derivative. Formula (7), rather than a coefficient of the old actual-\(q_\beta\) transport, is what a radial Markov argument would require.

The threshold coordinate also remains explicit. For \(\phi_J=(Rf)_J-s_0\zeta_J\), the complete augmented functional is

$$
\boxed{
\mathcal A_a(f,s_0)
=6s_0+\sum_J\int(\mathcal T_J\phi_J-\phi_J)\,d\sigma_{a,J}
-\sum_J\int\phi_J\,d\mu^{<}_{a,J}.
}
\tag{8}
$$

Its dual norm uses \(Q_B(f)+|s_0|^2/Q(\theta)\). Equation (8) does not declare the entire threshold response reproduced. The physical test (5) has \(s_0=0\), so the threshold coordinate cannot cancel a lower bound obtained in that subspace.

## Scalar multiplicity and cut

The scalar \(P_0,N\) are exactly those of the existing cut prescription. Its positive residual \(r_a(E)\) gives

$$
M_*=\frac{\int r_a(E)\,d\mu^{>}_{a,0}(E)}{r_a(g)},
\qquad |M-M_*|\le\frac12,\qquad
\left|\int S_B\,d\nu_{a,0}^{>}\right|\le\frac12r_a(g).
\tag{9}
$$

Because the scalar operator is unchanged, its sharper multiplicity estimate is

$$
M(a)\asymp M_*(a)\asymp\rho^{(1)}_{a,0}(g)
\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}.
\tag{10}
$$

The positive cut integral supplies a direct proof: its weight has bounded physical logarithmic derivative on the retained source, and its phase \(\Phi_0(x)+\nu\operatorname{arcosh}((c-x)/d)\) has derivative greater than \(5\). The lower comparison on a fixed endpoint interval and the integrated upper comparison yield (10).

The scalar-cut coordinate is separate from the entire sample sum:

$$
\int Rf\,d\nu_a^{>}
=\sum_{J,k}d_{J,k}(Rf)_J(E_k(B)+\delta_J)
-12\mathcal M(f)\int S_B\,d\nu_{a,0}^{>}.
\tag{11}
$$

Neither (9) nor (10) cancels the nonscalar terms in (6). In particular, (10) alone does not show that the atom is negligible relative to a signed transported radial response.

## Actual-to-raw error

On \(\beta-10^{-6}\le\gamma\le\beta\), the genuine discarded-tail estimate is

$$
q_{\gamma,J}(E)=v_{\gamma a}(E)+\varepsilon_{\gamma,J}(E),
\qquad
|\varepsilon_{\gamma,J}(E)|
\le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\gamma a}.
\tag{12}
$$

It is uniform on source and target. The unchanged coercivity and positive interior mass give \(Q_B(G_{\gamma,a})\ge e^{-8\pi\beta a-o(a)}\) uniformly on this closed interval.

No transport-weight replacement is needed here: the candidate is defined with \(\Pi_J/P_J\). Only the response in (12) is replaced. All growing-root ratios obey
\[
|P_J(ay)/P_J(ax)|\le\operatorname{poly}(a),
\qquad \epsilon_0\le x\le\kappa,\quad s\le y\le z;
\]
the fixed scalar factor has the accepted same bound. Put

$$
\begin{gathered}
S(x,j)=2\pi(\sqrt{x+j}+\sqrt{x-j}),\qquad
f_j(x)=4\pi\sqrt{\beta^2-\beta x+j^2/4}-4\pi\beta,\\
j=J/a,\qquad
g(x)=\operatorname{arcosh}\frac{c-x}{d},\qquad
\Phi_0(x)=S(x,0)+f_0(x).
\end{gathered}
\tag{13}
$$

The shifted product action and Legendre bound place the source maximum of the projected error at \(x=\kappa\), with exponent \(S(\kappa,j)+f_j(\kappa)-f_j(z)+\nu g(\kappa)\). Its maximum over spins is scalar: the entropy decreases with \(j^2\), and

$$
\partial_{j^2}[f_j(\kappa)-f_j(z)]
=\frac\pi2\left[
\frac1{\sqrt{\beta^2-\beta\kappa+j^2/4}}
-\frac1{\sqrt{\beta^2-\beta z+j^2/4}}
\right]<0 .
\tag{14}
$$

The normalized projected error therefore has rate at most
\[
\Phi_0(\kappa)+\nu g(\kappa)-f_0(z)+4\pi10^{-6}<6.68.
\]
The direct error has rate at most \(4\pi\sqrt\kappa+4\pi10^{-6}<4.87\). The complete MWK envelope retains the scalar-origin factor, all integrable spin edges and the signed remainder; (10) includes the full atom. The separate low block still has augmented rate below \(5\). Thus

$$
\boxed{
\left|
\frac{\langle G_{\gamma,a},h_a\rangle-\mathcal B_a(\gamma)}
{\sqrt{Q_B(G_{\gamma,a})}}
\right|
\le e^{(6.68+o(1))a}+e^{(5+o(1))a}.
}
\tag{15}
$$

The physical upper energy estimate \(Q_B(G_{\gamma,a})\le\operatorname{poly}(a)e^{-8\pi\gamma a}\) also remains valid. A complete signed lower bound for (6) could therefore transfer to an actual inverse obstruction; (15) supplies the interface, not that missing lower bound.

## What shifted rows reproduce

For the nonscalar continuation with arbitrary physical shift \(\delta\), let

$$
P_\delta(E)=(B+\delta-E)^KQ_{\delta/(ad),a}(\xi(E)),
\qquad
\mathcal T_\delta f=
\frac{\Pi_B(E-\delta)}{P_\delta(E)}
\Pi_N\left(\frac{P_\delta f}{\Pi_B(E-\delta)}\right).
\tag{16}
$$

It exactly reproduces \(V(E-\delta)\), since its weighted quotient is a polynomial. The genuine base test is \(V(E)\), whose quotient contains the entire product ratio \(\Pi_B(E)/\Pi_B(E-\delta)\). It is not generally reproduced.

Moreover the natural translated Padé error has target multiplier

$$
\kappa_r(\xi)=
\frac{L_a(\xi-r)(q_a+r-\xi)}
{L_a(\xi)(q_a-\xi)}.
\tag{17}
$$

The actual row target weight is the denominator weight in (17). Its orthogonality does not remove the projection of this rational multiplier times the error. The finite Cauchy terms and both Bessel branches are retained explicitly in [shifted-radial-residual.md](shifted-radial-residual.md).

The exact local shift identity is

$$
\left.\partial_\delta[(I-\mathcal T_\delta)V]\right|_{\delta=0}
=(I-\mathcal T_{\rm ns,0})\partial_EV .
\tag{18}
$$

Every derivative of \(Q_{\delta/(ad),a}\) cancels, because its contribution is a reproduced polynomial. Equation (18) differentiates the interpolation operator; it is not the genuine scale derivative in (7).

## Full-spin first variation

For bookkeeping, multiply all nonscalar shifts by a parameter \(\epsilon\), retaining the specified scalar row and source measure. Write \(\mathcal B_a^\epsilon(\beta)\) for the resulting expression (6). At \(\epsilon=0\), every base window is reproduced. Differentiating the finite source integral gives

$$
\boxed{
\left.\partial_\epsilon\mathcal B_a^\epsilon(\beta)\right|_0
=\sum_{J\ne0}\delta_J
\int(I-\mathcal T_{\rm ns,0})\partial_EV(E)
\,d\mu_{a,J}^{>}(E).
}
\tag{19}
$$

The scalar atom contributes exactly zero. The low source is fixed and is not differentiated.

The companion note retains every term of the common residual in (19). Two origin terms, \(\mathcal O_{+,a}\) and \(\mathcal O_{-,a}\) in its equation (29), are pointwise positive on the retained source. Their real determinant poles lie at distance of order \(a^{-2}\) from the nonzero origin zeros, and their combined residues after the natural finite factor are positive of order \(a^{-4}\).

Their spin average is definite. At \(E=ax\), the leading MWK distribution of \(J/\sqrt a\) has density \(\sqrt{\alpha_x/\pi}e^{-\alpha_xt^2}\), with \(\alpha_x=\pi/(2x^{3/2})\), by the uniform Gaussian expansion in [angular-source-bandwidth.md](angular-source-bandwidth.md). Hence, for every bounded continuous \(\psi\),

$$
\frac{\sum_J\rho^{(1)}_{a,J}(ax)\psi(\delta_J)}
{\sum_J\rho^{(1)}_{a,J}(ax)}
\longrightarrow
\sqrt{\frac{q_x}{\pi}}
\int_0^\infty\psi(\delta)\delta^{-1/2}e^{-q_x\delta}\,d\delta,
\qquad q_x=\frac{2\pi\beta}{x^{3/2}} .
\tag{20}
$$

The Gaussian tail bound also permits the first moment:

$$
\frac{\sum_J\delta_J\rho^{(1)}_{a,J}(ax)}
{\sum_J\rho^{(1)}_{a,J}(ax)}
\longrightarrow\frac{x^{3/2}}{4\pi\beta}>0 .
\tag{21}
$$

The positive origin terms have bounded physical logarithmic derivative and the same increasing endpoint phase as in the companion calculation. Multiplication by the mean shift loses no exponential rate. The integrated all-spin MWK remainder is exponentially smaller. Consequently

$$
\begin{aligned}
&\lim_{a\to\infty}\frac1a\log\left[
e^{4\pi\beta a}\sum_{J\ne0}\delta_J
\int(\mathcal O_{+,a}+\mathcal O_{-,a})\,d\mu_{a,J}^{>}
\right]\\
&\qquad=R_{\rm origin}
\ge7.559623\ldots>4\pi\sqrt\beta .
\end{aligned}
\tag{22}
$$

The bracket is eventually positive, and it contains no atom. The exact exponent is equation (31) of the companion note; its elementary lower bound uses the established unshifted potential only at the zero-shift operator.

Equation (22) is a full-spin statement about this positive part of (19). It is not a lower bound for the whole first variation, because its other finite-pole and projection terms have not been bounded below this rate.

## Finite-shift quantity still required

At the source endpoint, (20) has mean shift \(\kappa^{3/2}/(4\pi\beta)\), approximately \(0.01284\). The physical shifts thus do not tend to zero on the leading spin scale. The small scaled displacement \(r_J=O(a^{-1})\) does not make the physical translation negligible.

The exact quantity remaining is

$$
\begin{aligned}
\mathcal B_a(\gamma)
={}&\sum_{J\ne0}\int
(I-\mathcal T_{\delta_J})v_{\gamma a}\,d\mu_{a,J}^{>}\\
&+\int(I-\mathcal T_0^{\rm scalar})v_{\gamma a}\,d\mu_{a,0}^{>}
-M(a)(I-\mathcal T_0^{\rm scalar})v_{\gamma a}(g).
\end{aligned}
\tag{23}
$$

The scalar operator retains its square factor. The nonscalar operator retains its entire product quotient, translated denominator and target-weight mismatch. The weak limit (20) does not justify replacing these \(a\)-dependent signed residuals by their derivative at zero, nor control higher shift terms on the required exponential scale.

An actual obstruction requires a complete signed coefficient lower bound for (7), or control of the sum in (23), including the other finite poles and finite-shift propagation. An upper estimate must retain those same terms. Neither complete bound is proved here.

The finite spectral-window theorem concerns the same specified source and remains compatible with this diagnosis. The positive first-variation component does not contradict that theorem and does not locate an actual high-frequency tail by itself. The scalar cut, low block, threshold coordinate and entire response remain explicit in (5), (8), (11) and (23).
