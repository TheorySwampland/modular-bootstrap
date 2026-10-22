# Analytic suppression from the solved radial germ

Vanishing old physical jets suppresses the actual radial modular defect exponentially on every fixed compact temperature interval. The estimate below retains the full accumulated CDF discrepancy of the current spectrum. It does not yet bound the cost of raising the solved order: the next source must still be compared with the actual node response after preserving the old constraints.

The [entry](../ENTRY.md) was reread in full. This note uses the actual-source convention of [transport source](transport-source.md) and the protected Gram formula in [movable cascade](movable-cascade.md). The helper polar_lift supplied the generating-function argument. The result is radial; no full angular sampling or order-raising theorem is asserted.

## Actual source

Let the positive canonical input be \(\nu\), and let \(Q\) be the current spectrum with the same vacuum. It may be fully integral or retain an unprocessed real tail. Put

$$
\sigma=Q-\nu,
\qquad
H_J(E)=N_{Q,J}(E)-N_{\nu,J}(E).
\tag{1}
$$

All previous rounding, donor movements, and earlier repairs are included in \(H_J\). Assume the usual physical support \(E\ge|J|\), a positive gap, thermal summability, and, for some \(\varepsilon>0\),

$$
D_\varepsilon
=\sum_J\int_0^\infty
|H_J(E)|e^{-\varepsilon\sqrt E}\,dE<\infty.
\tag{2}
$$

For \(\operatorname{Re}t>0\), define the primary thermal discrepancy

$$
P_\sigma(t)=\sum_J\int e^{-2\pi tE}\,d\sigma_J(E).
\tag{3}
$$

Integration by parts gives

$$
P_\sigma(t)
=2\pi t\sum_J\int_0^\infty
H_J(E)e^{-2\pi tE}\,dE.
\tag{4}
$$

The endpoint terms vanish by the gap and thermal domination. The right side is absolutely convergent by (2).

## Exact generating identity

Write

$$
a_n=\sum_J\int
e^{-2\pi E}L_n(4\pi E)\,d\sigma_J(E),
\qquad
t(z)=\frac{1+z}{1-z}.
\tag{5}
$$

The Laguerre generating identity gives the analytic function

$$
A(z)=\sum_{n\ge0}a_nz^n
=\frac{P_\sigma(t(z))}{1-z},
\qquad |z|<1.
\tag{6}
$$

Termwise differentiation at the origin follows from thermal domination. For \(0<\rho<1\),

$$
\operatorname{Re}t(z)\ge\tau_\rho
:=\frac{1-\rho}{1+\rho},
\qquad
\frac{|t(z)|}{|1-z|}
\le\frac{1+\rho}{(1-\rho)^2}
\quad (|z|\le\rho).
\tag{7}
$$

Using (4) and completing the square in \(\sqrt E\),

$$
\sup_{|z|\le\rho}|A(z)|
\le M_\varepsilon(\rho),
\tag{8}
$$

where

$$
\boxed{
M_\varepsilon(\rho)
=2\pi D_\varepsilon
\frac{1+\rho}{(1-\rho)^2}
\exp\!\left[
\frac{\varepsilon^2(1+\rho)}{8\pi(1-\rho)}
\right].
}
\tag{9}
$$

Indeed,
\[
\sup_{E\ge0}
e^{-2\pi\tau_\rho E+\varepsilon\sqrt E}
=\exp\!\left[\frac{\varepsilon^2}{8\pi\tau_\rho}\right].
\]

## Consequence of the old constraint

Suppose the radial physical crossing germ of the current spectrum vanishes through order \(K\). Since the original input is exactly modular and the vacuum is unchanged, this is equivalent to

$$
a_n=0\quad\text{for every odd }n\le K.
\tag{10}
$$

Let \(m\) be the smallest odd integer greater than \(K\). The odd part

$$
A_-(z)=\frac{A(z)-A(-z)}2
\tag{11}
$$

is divisible by \(z^m\). The maximum principle applied to \(A_-(z)/z^m\) yields, for \(0<r<\rho<1\),

$$
\boxed{
\sup_{|z|\le r}|A_-(z)|
\le M_\varepsilon(\rho)(r/\rho)^m.
}
\tag{12}
$$

This directly controls the complete radial crossing function. With \(z=\tanh(u/2)\),

$$
\begin{aligned}
\mathcal C_\sigma(u)
&=e^{u/2}P_\sigma(e^u)
-e^{-u/2}P_\sigma(e^{-u})\\
&=2\operatorname{sech}(u/2)A_-(z).
\end{aligned}
\tag{13}
$$

The factor \(\operatorname{sech}(u/2)\) is even and nonzero at the origin, and \(z(u)\) has a nonzero linear term. This also proves the equivalence in (10). On a real interval \(|u|\le U\), take \(r=\tanh(U/2)\) in (12) to obtain

$$
\sup_{|u|\le U}|\mathcal C_\sigma(u)|
\le2M_\varepsilon(\rho)(r/\rho)^m.
\tag{14}
$$

For a family of current spectra with uniformly bounded \(D_\varepsilon\), the radial defect therefore tends to zero exponentially on every fixed compact temperature interval as the solved order tends to infinity. This is an estimate on the actual total source, rather than on only the most recent rounding increment. It does not produce the family of increasing solved orders.

## The remaining response comparison

The compact factor in (12) is lost when extracting the next coefficient. Cauchy's estimate gives only

$$
|a_{m+\ell}|
\le M_\varepsilon(\rho)\rho^{-(m+\ell)}.
\tag{15}
$$

This estimate has no additional small factor from the number of old coefficients that vanish.

More precisely, let \(b\) be the actual new defect vector after quotienting the old physical constraints, and let \(S\) be its Schur Gram on the actual available integer labels, as in [movable cascade](movable-cascade.md). The minimum squared linear correction cost is

$$
\mathfrak d^2=b^{\mathsf T}S^\dagger b
\quad\text{if }b\in\operatorname{ran}S,
\tag{16}
$$

and is infinite otherwise. An invertible change of coordinates \(D\) gives

$$
b'=Db,\qquad S'=DSD^{\mathsf T},
\qquad
b'^{\mathsf T}(S')^\dagger b'
=b^{\mathsf T}S^\dagger b
\tag{17}
$$

on the response range. This follows directly from the equivalent least-norm node correction problem; it does not require an unrestricted congruence rule for the pseudoinverse.

Thus factorial normalization, conversion to Laguerre coefficients, or multiplication by powers \(r^n\) cannot by itself reduce the actual protected cost. A proof of order raising still requires a quantitative estimate comparing the remaining actual source with this Schur response, together with the nonlinear curvature and summability conditions. Equations (12)–(14) establish compact radial suppression but leave that estimate unproved.

The fixed-order [correlated prefix sweep](correlated-prefix-sweep.md) remains available, including its control of the total weighted CDF history. Its fixed-charge front condition is of order \(K^2\), and it preserves rather than raises the solved order. No improvement of that condition or of the integral gap bound is claimed here.
