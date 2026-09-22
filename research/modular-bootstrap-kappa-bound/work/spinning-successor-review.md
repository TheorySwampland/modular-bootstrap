# Review of the next angular functional

Date: 2026-09-23. This independent review confirms the proposed obstruction for the specific three-row correction in [spinning-moment-correction.md](../output/spinning-moment-correction.md). Applying the modular Laplacian once more gives a scalar-zero null row whose source and correction coefficients differ by \(11\pi^2/15\). Therefore the corrected candidate still exceeds the sufficient compact-energy budget at the benchmark.

The conclusion concerns that particular normalized bump on spins \(0,\pm1\), combined with any scalar output. It does not exclude arbitrary three-row profiles, arbitrary finite-spin output, or a sharper remote-observation method allowing a larger compact energy.

## Exact candidate and convention

Use

\[
\kappa=\frac1{10},\quad\beta=\frac15,\quad\gamma=\frac14,
\qquad B=\beta a,\ C=\gamma a.
\]

Let \(v_C=v_{64,C}\) be the same fixed-order compact Bessel window used in [scalar-shell-energy.md](../output/scalar-shell-energy.md), and let

\[
\Psi_J=J^2\left[J^2v_C^{(4)}+6Ev_C^{(3)}+9v_C''\right],
\qquad
\mathscr S_a=\langle\Psi,n_a\rangle>0.
\tag{R1}
\]

Here \(n_a=-\mathbf1_{0<E\le\kappa a}q_a^{\rm vac}\) is the actual all-spin vacuum deletion numerator. Its signed asymptotic is

\[
\mathscr S_a=K_{64}a^{5/2}e^{\Lambda a}(1+o(1)),
\quad K_{64}>0,\quad
\Lambda=4\pi(M_\gamma-\gamma).
\tag{R2}
\]

The certified correction is supported at \(E=B+s\), \(1<s<2\), and has

\[
q_0=-Em_a(E),\qquad
q_{\pm1}=\frac12\sqrt{E^2-1}\,m_a(E),
\qquad m_a\ge0,
\]

\[
\int_{B+1}^{B+2}\Psi_1(E)m_a(E)\,dE=-\mathscr S_a.
\tag{R3}
\]

The density \(m_a\) includes its exact source-dependent normalization. The already proved fixed-spin expansion makes \(\Psi_1<0\) on this support for every sufficiently large a.

Choose \(\Delta=-y^2(\partial_x^2+\partial_y^2)\). Its spectral parameter operator is

\[
\mathsf D_J=\frac14-E\partial_E-E^2\partial_E^2+J^2\partial_E^2,
\qquad \Phi_J=\mathsf D_J\Psi_J.
\tag{R4}
\]

This convention agrees with the scalar-zero angular theorem. Changing the sign of Δ changes Φ's overall sign, but not the nonzero residual or the energy conclusion.

## Exact row and closure

Differentiating (R1) directly gives

\[
\Psi_J'=J^4v_C^{(5)}+6EJ^2v_C^{(4)}+15J^2v_C^{(3)},
\]

\[
\Psi_J''=J^4v_C^{(6)}+6EJ^2v_C^{(5)}+21J^2v_C^{(4)}.
\]

Therefore the exact successor is

\[
\begin{aligned}
\Phi_J={}&J^4(J^2-E^2)v_C^{(6)}
+(5EJ^4-6E^3J^2)v_C^{(5)}\\
&+\left(\frac{85}{4}J^4-27E^2J^2\right)v_C^{(4)}
-\frac{27}{2}EJ^2v_C^{(3)}+\frac94J^2v_C''.
\end{aligned}
\tag{R5}
\]

In particular \(\Phi_0\equiv0\), and \(\Phi_{-1}=\Phi_1\).

For a finite threshold-subtracted odd Laguerre approximation, the previous angular functional annihilates every reduced modular-invariant function. It therefore annihilates \(\Delta Z\), since the Laplacian preserves modular invariance. Parameter derivatives commute with Δ, so its spectral row is exactly (R4). The scalar threshold and reduced constant terms are still annihilated. No assertion that the scalar part of \(\mathsf D_J\) preserves Hankel oddness is needed.

The existing choice \(\nu=64\) already provides enough regularity for passage to the compact window. The proof in the angular theorem gives

\[
\sum_n(1+n)^{40}|a_n|^2<\infty
\]

for its Laguerre coefficients. The recurrence and derivative identity give

\[
\sup_{E\ge0}(1+E)^{12}|\phi_n^{(j)}(E)|
\le C_j(1+n)^{12+j},\qquad 0\le j\le6.
\]

At \(j=6\), Cauchy–Schwarz leaves the summable series \(\sum_n(1+n)^{-4}\). Thus the same zero-origin finite approximants converge in weighted \(C^6\) with weight \((1+E)^{12}\). Every coefficient in (R5) has total degree at most six in E and J. Since \(|J|\le E\), the resulting row error is bounded by

\[
\delta_m(1+E)^{-6},\qquad\delta_m\longrightarrow0.
\tag{R6}
\]

The scalar row is zero, so all physical rows vanish for \(E<1\). The cumulative all-spin measure estimate and the fixed-column kernel bounds justify dominated convergence. The decay in (R6) also suffices for degree-two polynomially bounded repair outputs. Hence

\[
(I+\mathcal R)\Phi=0
\tag{R7}
\]

holds exactly. Neither a new window order nor a larger Laguerre graph domain is required.

## Source coefficient

Define

\[
\tau_y=1-y/\gamma,\qquad
p_y=-\frac{2\pi}{\sqrt{\tau_y}},\qquad
 d_y=-y^2p_y^2=-\frac{4\pi^2y^2}{1-y/\gamma}.
\tag{R8}
\]

The fixed-order Bessel recurrence gives the derivative-controlled interior expansion through order six,

\[
v_C^{(j)}(ay)=p_y^j aA_{64}(y)e^{a f_\gamma(y)}(1+O(a^{-1})),
\qquad0\le j\le6,
\tag{R9}
\]

uniformly on compact subintervals of \(0<y<\gamma\). This follows from exact recurrences; it is not differentiation of an uncontrolled asymptotic remainder.

On the source scale \(E=\kappa a-s\), \(J=\sqrt a\,t\), put \(\alpha=-p_\kappa>0\). The preceding angular source proof gives

\[
\frac{\Psi_J(E)}{a^2v_C(E)}\longrightarrow
P(t):=\alpha^3t^2(\alpha t^2-6\kappa).
\]

From (R5), the only leading terms at the next scale are \(-E^2J^4v_C^{(6)}\) and \(-6E^3J^2v_C^{(5)}\). Thus

\[
\frac{\Phi_J(E)}{a^4v_C(E)}\longrightarrow d_\kappa P(t).
\tag{R10}
\]

This is a polynomial asymptotic, not a pointwise division by Ψ near zeros of \(P(t)\). It therefore remains valid through the sign changes that matter for the Gaussian spin average.

The endpoint Laplace and spin-Gaussian argument in the source theorem applies with the same exponential action. The differentiated amplitudes add only polynomial factors in the scaled variables. A bound of the form \(K(1+t^6)e^{-c s-c t^2}\) dominates the central scaled integrands. Regions a fixed macroscopic distance from the endpoint or with macroscopic spin remain exponentially smaller; the cumulative measure bound handles spin-edge singularities. The actual vacuum remainder has the same strict exponential gap as before. Since the signed Gaussian coefficient in (R2) is nonzero, (R10) proves

\[
\boxed{\langle\Phi,n_a\rangle
=d_\kappa a^2\mathscr S_a(1+o(1)).}
\tag{R11}
\]

The coefficient is negative, because \(d_\kappa<0\) while the deletion-source pairing \(\mathscr S_a\) is positive. Replacing the deletion source by the positive vacuum integral would reverse this sign.

## Fixed-spin correction coefficient

For \(E=B+s\), \(1\le s\le2\), the shell is in a fixed-spin regime. Equation (R9) gives

\[
\Psi_1(E)=6E p_{E/a}^3v_C(E)(1+O(a^{-1}))<0.
\]

The leading term of \(\Phi_1\) is \(-6E^3v_C^{(5)}\), giving the uniform ratio

\[
\frac{\Phi_1(E)}{a^2\Psi_1(E)}
=d_\beta+O(a^{-1}).
\tag{R12}
\]

Because \(m_a\ge0\) and Ψ has a fixed negative sign on the bump, the error can be integrated without any loss from the large normalization of \(m_a\):

\[
\left|\int\left(\frac{\Phi_1}{a^2}-d_\beta\Psi_1\right)m_a\,dE\right|
\le\frac Ka\int|\Psi_1|m_a\,dE
=\frac Ka\mathscr S_a.
\]

Parity and \(\Phi_0=0\) imply \(\langle\Phi,q_a\rangle=\int\Phi_1m_a\,dE\). Using the exact normalization (R3),

\[
\boxed{\langle\Phi,q_a\rangle
=-d_\beta a^2\mathscr S_a(1+O(a^{-1})).}
\tag{R13}
\]

Here \(-d_\beta>0\), so the correction's successor pairing is positive. This argument uses the actual prescribed bump and its sign structure. It does not apply to an arbitrary signed family of shell profiles whose total variation might amplify the asymptotic error.

## Residual and energy consequence

For any scalar-only shell output r, including the actual-source Riesz output, \(\langle\Phi,r\rangle=0\). Equations (R11) and (R13) therefore give

\[
\boxed{\langle\Phi,n_a+r_a+q_a\rangle
=(d_\kappa-d_\beta)a^2\mathscr S_a(1+o(1)).}
\tag{R14}
\]

At the benchmark, exact rational arithmetic yields

\[
d_\kappa=-\frac{\pi^2}{15},\qquad
 d_\beta=-\frac{4\pi^2}{5},\qquad
\boxed{d_\kappa-d_\beta=\frac{11\pi^2}{15}>0.}
\tag{R15}
\]

More generally \(y^2/(1-y/\gamma)\) is strictly increasing on \((0,\gamma)\), so the two endpoint coefficients are distinct whenever \(0<\kappa<\beta<\gamma\). The particular conclusion here nevertheless remains tied to the prescribed correction (R3).

The exterior derivative quotient from the window theorem extends through order six. Combining it with (R5) gives convenient loose tail bounds

\[
|\Phi_J(E)|\le K C^{\nu+31/2}e^{-4\pi C}
\quad(C\le E\le2C),
\]

\[
|\Phi_J(E)|\le K C^{\nu/2+11/2}E^{(5-\nu)/2}e^{-4\pi C}
\quad(E\ge2C),\qquad |J|\le E,
\tag{R16}
\]

with \(\nu=64\). Dyadic integration implies

\[
\int_{E>C}E|\Phi|\,d\omega
\le K C^{\nu+35/2}e^{-4\pi C},\qquad
\int_{E>C}|\Phi|^2\,d\omega
\le K C^{2\nu+32}e^{-8\pi C}.
\]

For \(U_C^\Phi=\mathbf1_{\Omega_C}\Phi\), the exact null identity and kernel symmetry consequently yield

\[
0\le\langle U_C^\Phi,P_CU_C^\Phi\rangle
\le K C^{2\nu+35}e^{-8\pi C}.
\tag{R17}
\]

Let \(Q_a=\langle n_a+r_a+q_a,P_C^{-1}(n_a+r_a+q_a)\rangle\). The correction is inside the shaped cutoff for all sufficiently large a. Energy Cauchy–Schwarz, (R2), (R14), and (R17) prove

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_a}
\ge4\pi M_\gamma>2\pi.}
\tag{R18}
\]

Thus the single three-row bump removes the first angular projection exactly, but leaves a successor projection at the same exponential energy scale. Neither its small reserve norm nor the unchanged thermal moment matches contradict this result. A threshold condition cannot lower the bound for this already specified output, but the argument supplies no lower bound for arbitrary alternative spinning corrections.

## Verification record

The coefficient calculation in (R15) can be replayed with exact rational arithmetic:

```sh
uv run --no-project python - <<'PY'
from fractions import Fraction as F
kappa, beta, gamma = F(1,10), F(1,5), F(1,4)
d = lambda y: -4*y*y/(1-y/gamma)
assert d(kappa) == -F(1,15)
assert d(beta) == -F(4,5)
assert d(kappa)-d(beta) == F(11,15)
print('All three coefficients of pi^2 pass.')
PY
```

The analytical checks distinguish the all-spin source scaling from the fixed-spin bump scaling, preserve the exact source normalization, and use the fixed negative sign on the bump to control errors after integration. The finite arithmetic check alone does not establish these statements or the modular closure. The conclusion is an independent PASS for the proposed successor obstruction within its stated candidate-only scope.

A separate independent check confirmed the complete derivative expansion (R5), the degree-six coefficient bound, weighted C6 closure from the same order-64 window, the absence of cutoff delta terms, and the exterior power in (R16). It confirmed that higher derivatives of the window need not vanish at zero: the scalar threshold is removed by the exact factor \(J^2\). No change of the previously constructed correction is required.
