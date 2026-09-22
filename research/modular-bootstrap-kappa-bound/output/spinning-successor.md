# Successor angular witness for the three-row correction

Date: 2026-09-23. The explicit three-row correction in [spinning-moment-correction.md](spinning-moment-correction.md) cancels its chosen angular functional exactly, but a second exact modular null functional forces the same excessive total-energy exponent. This diagnoses that particular correction, including its addition to any scalar Riesz output. It does not exclude arbitrary outputs on spins 0 and ±1.

## Object and conclusion

Fix the benchmark \(\kappa=1/10,\ \beta=1/5,\ \gamma=1/4\), with \(b=\kappa a,\ B=\beta a,\ C=\gamma a\). Let \(n_a\) be the actual all-spin vacuum-only deletion numerator, and use the fixed-order-\(\nu=64\) window \(v_C\) and angular null row from the [scalar-output theorem](scalar-shell-energy.md):

\[
\Psi_J=J^2[J^2v_C^{(4)}+6Ev_C^{(3)}+9v_C''],\qquad
\mathscr S_a=\langle\Psi,n_a\rangle
=K_{64}a^{5/2}e^{4\pi(M_\gamma-\gamma)a}(1+o(1)),
\]

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},\qquad K_{64}>0.
\tag{1}
\]

The three-row correction is the exact one defined in the cited construction:

\[
q_0=-Em_a,\qquad q_{\pm1}=\tfrac12\sqrt{E^2-1}\,m_a,
\qquad
m_a=\eta_a\varphi(E-B)W_a(E)\ge0,
\]

\[
\operatorname{supp}m_a\subset[B+1,B+2],\qquad
\langle\Psi,q_a\rangle=-\mathscr S_a.
\tag{2}
\]

The amplitude uses the actual source, not its leading approximation. Let \(r_a\) be any real Hilbert scalar-only shell output, with arbitrary scale dependence. Put

\[
y_a=n_a+r_a+q_a,\qquad
Q_a=\langle y_a,P_C^{-1}y_a\rangle.
\]

Then

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_a}
\ge4\pi M_\gamma>2\pi.}
\tag{3}
\]

Thus the particular three-row extension of the growing Riesz family does not meet the proposed sufficient remote-observation energy budget. Its exact thermal and first angular matches, and its exponentially small relative reserve cost, remain valid.

## Exact successor functional

Use the Laplacian spectral operator

\[
\mathsf D_J=\tfrac14-E\partial_E-E^2\partial_E^2+J^2\partial_E^2
\]

from the scalar-output theorem, and define

\[
\Phi_J=\mathsf D_J\Psi_J.
\tag{4}
\]

For finite zero-origin Hankel-odd Laguerre tests, the functional giving \(\Psi\) annihilates every modular-invariant reduced function. Composing that functional with the invariant hyperbolic Laplacian gives the row (4) and again annihilates the canonical completed column. Threshold and reduced constant terms remain annihilated. Consequently

\[
(I+\mathcal R)\Phi=0.
\tag{5}
\]

The operator has the explicit form

\[
\Phi_J=(J^6-E^2J^4)v_C^{(6)}
+(5EJ^4-6E^3J^2)v_C^{(5)}
+(\tfrac{85}{4}J^4-27E^2J^2)v_C^{(4)}
-\tfrac{27}{2}EJ^2v_C^{(3)}
+\tfrac94J^2v_C''.
\tag{6}
\]

In particular \(\Phi_0=0\) identically and \(\Phi_{-J}=\Phi_J\).

The closure passage requires two more derivatives than for \(\Psi\), but the same order 64 suffices. The compact window lies in the twentieth Laguerre-oscillator domain, so its coefficients satisfy
\(\sum_n(1+n)^{40}|a_n|^2<\infty\). With weight \((1+E)^{12}\), the derivative bound through order six grows at most as \((1+n)^{18}\). Cauchy–Schwarz leaves the summable series \(\sum_n(1+n)^{-4}\), giving weighted \(C^6\) convergence. Correcting each odd partial sum by its origin value times the first odd Laguerre function preserves this convergence and makes that value exactly zero.

Every monomial in (6) has physical polynomial degree at most six in E and J. The induced row errors are therefore \(o(1)(1+E)^{-6}\) on \(|J|\le E\). Every scalar row is zero, so there is no origin singularity; nonzero physical rows start at \(E\ge1\). The inherited cumulative measure and fixed-column kernel bounds allow the column pairing, and pairings with degree-two polynomial outputs, to pass to the limit. This proves (5) for the actual window.

## Small compressed energy

The exact exterior Hankel quotient and derivative identity from the scalar-output theorem hold through order six. The fixed-order Bessel normalizer contributes \(e^{-4\pi C}\), and each additional derivative contributes only powers of C and E. For some constant K and all sufficiently large C, one may use the loose bounds

\[
|\Phi_J(E)|\le K e^{-4\pi C}C^{\nu+31/2}
\quad(C\le E\le2C),
\]

\[
|\Phi_J(E)|\le K e^{-4\pi C}C^{\nu/2+11/2}E^{(5-\nu)/2}
\quad(E\ge2C),\qquad |J|\le E.
\tag{7}
\]

The first uses the bounded Bessel quotient at its removable origin and the degree-six coefficients in (6). The second uses \(|J_m(s)|\le1\), \(s\gtrsim\sqrt{CE}\), and the exact differentiated quotient. Both normalized adjacent terms are included; the displayed powers are deliberately loose.

Since \(\Omega_C^c\subset\{E>C\}\), the cumulative estimate \(\int_0^R E\,d\mu\le3R^2\) yields

\[
\int_{\Omega_C^c}E|\Phi|\,d\omega
\le K C^{\nu+35/2}e^{-4\pi C},\qquad
\int_{\Omega_C^c}|\Phi|^2\,d\omega
\le K C^{2\nu+32}e^{-8\pi C}.
\]

Let \(U=\mathbf1_{\Omega_C}\Phi\) and \(W=\mathbf1_{\Omega_C^c}\Phi\). Global closure, kernel symmetry, positivity and the tail bound \(|\mathcal R(e,E)|\le D_0eE\) give

\[
\boxed{0\le\langle U,P_CU\rangle
=\langle W,(I+\mathcal R)W\rangle
\le K C^{2\nu+35}e^{-8\pi C}.}
\tag{8}
\]

All pairings are absolute. This is an upper bound on the witness form, not a matching energy asymptotic.

## Source and correction pairing

Define

\[
\alpha_y=\frac{2\pi}{\sqrt{1-y/\gamma}},\qquad
d_y=-y^2\alpha_y^2=-\frac{4\pi^2y^2}{1-y/\gamma}.
\tag{9}
\]

The source saddle in the scalar-output theorem uses \(E=\kappa a-s\), \(J=\sqrt a\,t\), with a fixed-width energy layer and Gaussian spin scale. Its normalized angular polynomial is

\[
\frac{\Psi_J(E)}{a^2v_C(E)}
\longrightarrow P_\kappa(t)
=\alpha_\kappa^3t^2(\alpha_\kappa t^2-6\kappa).
\]

For the successor, the \(-E^2\partial_E^2\) term is leading in (4). Exact fixed-order recurrences give the derivative expansion through order six. Hence

\[
\frac{\Phi_J(E)}{a^4v_C(E)}
\longrightarrow d_\kappa P_\kappa(t).
\tag{10}
\]

This is convergence of the polynomial expression, not a relative estimate at zeros of \(P_\kappa\). Its error and the exact scaled integrands have an integrable bound of the form \(K(1+|t|^6)e^{-c(s+t^2)}\). The same macroscopic-spin and energy-complement bounds as before apply, while the actual vacuum remainder retains a strict exponential gap. Dominated integer-spin Riemann-sum convergence therefore gives the signed actual-source asymptotic

\[
\langle\Phi,n_a\rangle
=d_\kappa a^2\mathscr S_a(1+o(1)).
\tag{11}
\]

On the correction support, \(J=1\) is fixed and \(E=\beta a+s\), \(1\le s\le2\). The already proved shell asymptotic has \(\Psi_1<0\) uniformly. Applying (6) gives

\[
\frac{\Phi_1(E)}{a^2\Psi_1(E)}
=d_\beta+O(a^{-1})
\tag{12}
\]

uniformly there. The common sign matters: with \(m_a\ge0\), equation (2) implies
\(\int|\Psi_1|m_a\,dE=\mathscr S_a\). Consequently the integrated error in (12) is at most \(O(a^{-1})a^2\mathscr S_a\), despite the source-dependent amplitude \(\eta_a\). Thus

\[
\langle\Phi,q_a\rangle
=-d_\beta a^2\mathscr S_a(1+O(a^{-1})).
\tag{13}
\]

Every scalar \(r_a\) pairs to zero with \(\Phi\). Combining (11) and (13) gives

\[
\boxed{\langle\Phi,y_a\rangle
=(d_\kappa-d_\beta)a^2\mathscr S_a(1+o(1)),}
\]

\[
d_\kappa=-\frac{\pi^2}{15},\qquad
d_\beta=-\frac{4\pi^2}{5},\qquad
d_\kappa-d_\beta=\frac{11\pi^2}{15}>0.
\tag{14}
\]

Energy Cauchy–Schwarz with (8) and the actual source rate in (1) proves (3).

## Consequence and review

The first angular cancellation leaves a successor residual with exactly the same exponential size as the original angular source, multiplied by two further powers of a. This conclusion uses the explicit energy location and common sign of the particular bump in (2). A different three-row output can change the successor pairing, so (3) is not a finite-spin-support impossibility theorem.

The necessary next step is simultaneous control of further angular directions and the full energy. Removing a finite list of detected projections does not by itself produce an energy upper bound. The separate true-threshold requirement also remains in force.

The independent derivation is retained in [spinning-successor-review.md](../work/spinning-successor-review.md). It checks the coefficient and sign, the existing order-64 closure through six derivatives, the integrated correction error and the candidate-specific scope.

The separate [finite-spin theorem](finite-spin-energy.md) now excludes every output on these three rows from the same sufficient energy budget. Its proof uses a different witness that vanishes identically on all allowed output rows.

The [exact checker](verify-spinning-successor.py) reproduces the operator identity, scalar parity, two benchmark factors, positive residual coefficient and Laguerre summability margin. Its [six-check record](spinning-successor-certificate.json) does not certify the analytic closure or asymptotic argument. Run from the repository root:

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-spinning-successor.py
```
