# A strict capacity variation from an inverse modular factor

Date: 2026-10-22. Status: an exact positive variation of the complete reference-circle capacity is proved for a rational modular multiplier. The finite-charge meromorphic multiplier defines a crossing functional with positive real kernel and absolute spectral swapping. Its contour deformation has additional residues, so the capacity increase alone is not a new physical exclusion or a new bound on the spectral gap.

This is outside the positive root measure and polynomial classes of [the global shape price](global-shape-adjoint.md) and [the polynomial price](polynomial-modular-price.md). The [entry](../ENTRY.md) was read in full. No numerical producer, parameter scan, or earlier certificate is executed.

## Exact contact response

Fix a calibrated complete-theta contact solution, using the notation of [the complete contact theorem](complete-theta-contact.md):

\[
0<t\le\frac1{20000},\qquad
\frac3{10}\le m\le\frac8{25},\qquad
\kappa-M-48c=0.
\tag{1}
\]

Here \(c=c(t,m)\) is the background price, not the physical central charge; the latter will be denoted by \(C\). Let \(\nu_0\) be the positive-half contact measure, with mass \(n\), complete angular increment \(\mathcal A_{\nu_0}\), and one-sided integrated stationary reward \(R_0\). The established identities are

\[
\mathcal A_{\nu_0}\le\mathcal B_t,
\qquad
\mathcal A_{\nu_0}=\mathcal B_t
\quad (|\phi|\le\theta_m),
\]
\[
48n<1,
\qquad R_0=c(1-48n).
\tag{2}
\]

Choose a nonreal complex shape \(A\) with \(|A-744|\le3000\); for example \(A=744+i\). Write

\[
\mathcal A_A(\phi)
=\log\frac{|j(te^{i\phi})-A|\,|j(te^{i\phi})-\bar A|}
{|j(t)-A|^2},
\]
\[
h_A=2\operatorname{Re}\frac{t j'(t)}{j(t)-A}-\kappa,
\qquad
I_A=\int\mathcal A_A(\phi)K_{t,m}(\phi)\,
\frac{d\phi}{2\pi}.
\tag{3}
\]

The angular function \(V_A(u)=\mathcal A_A(2\arcsin\sqrt u)\) is analytic in the coefficient norm \(\|\cdot\|_{1/2}\) needed by the contact equation. To see this without assuming a complex angular continuation, put

\[
H_A(q)=q[j(q)-A]
=1-(A-744)q+U(q),
\qquad
U(q)=\sum_{k\ge1}c_kq^{k+1}.
\]

The accepted coefficient majorant gives

\[
|H_A(q)-1|
\le3000|q|+
\frac{100(100|q|)^2}{1-100|q|}<1
\quad (|q|\le4t).
\tag{4}
\]

Thus \(\log H_A(q)=\sum_{k\ge1}\ell_kq^k\) is analytic there and

\[
V_A(u)=-2\operatorname{Re}\sum_{k\ge1}\ell_kt^kD_k(u),
\qquad D_k(u)=1-T_k(1-2u).
\tag{5}
\]

The growth rate of the Chebyshev coefficient norm at \(u=1/2\) is \(2+\sqrt3<4\), proving the asserted convergence with all derivatives required below.

Use exactly the complete root-map operator \(\mathcal T_m\) and soft-edge operator \(\mathcal E_m\) of the contact theorem. Since \(\|\mathcal T_m\|<1/180\), there is a unique analytic solution

\[
g_A=(I+\mathcal T_m)^{-1}\mathcal E_mV_A.
\tag{6}
\]

Let \(\sigma_A\) be the signed positive-half circular measure whose line density is \(\sqrt{m-x^2}\,g_A(x^2)/\pi\). Its mass is denoted by \(n_A\). The equilibrium equation and normalization at \(\phi=0\) give the exact contact relation

\[
\mathcal A_{\sigma_A}(\phi)=\mathcal A_A(\phi)
\quad (|\phi|\le\theta_m).
\tag{7}
\]

The one-sided integrated reward \(R_A\) of this signed contact response satisfies

\[
R_A=I_A+(M-\kappa)n_A.
\tag{8}
\]

Indeed the contact pairing with the adjoint is linear, so the proof of the matching identity in the contact theorem applies to a signed analytic density as well. Both its positive and negative parts have the same integrable bounds. The reward in (8) is the inward limit of the integrated reward; replacing it by the pointwise boundary reward would incorrectly discard the central Poisson contribution.

## Capacity increase

For sufficiently small \(\varepsilon>0\), set

\[
Q_\varepsilon=
\frac{2+48\varepsilon(n_A-1)}{1-48n},
\qquad
\nu_\varepsilon^+=Q_\varepsilon\nu_0+\varepsilon\sigma_A,
\qquad
\nu_\varepsilon=\nu_\varepsilon^+-\varepsilon\delta_A.
\tag{9}
\]

The numerator measure \(\nu_\varepsilon^+\) is positive. Its density factor is \(Q_\varepsilon f+\varepsilon g_A\), and the established bound \(f>37A_t/40>0\), with \(A_t=\sqrt t/(1+\sqrt t)^2\), absorbs a sufficiently small fixed multiple of the bounded function \(g_A\). Its net mass

\[
N_\varepsilon=Q_\varepsilon n+\varepsilon(n_A-1)
\]

obeys \(2+48N_\varepsilon=Q_\varepsilon\). Equations (2) and (7) therefore give exact equality on the contact arc:

\[
\mathcal A_{\nu_\varepsilon}
-(2+48N_\varepsilon)\mathcal B_t=0.
\tag{10}
\]

The corresponding whole-circle inequality also persists for all sufficiently small \(\varepsilon\). Here an openness argument must include the soft edge, where the original deficit is zero. The effective line field is

\[
V_\varepsilon
=Q_\varepsilon\mathcal B_t+\varepsilon V_A
-\sum_{k\ge1}a_k(\nu_\varepsilon^+)t^kD_k.
\tag{11}
\]

At \(\varepsilon=0\), its weighted curvature is strictly positive by the complete contact theorem. The perturbation in (11) has bounded \((1-x^2)^{3/2}\)-weighted second derivative: equation (5), the analytic root-map series, and the bound \((1-x^2)^{3/2}|D_k''(x)|\le6k^2\) prove this. Thus \(V_\varepsilon''>0\) for small \(\varepsilon\). Its positive equilibrium density has the same soft edge. Outside the support the deficit has second derivative

\[
(V_\varepsilon-U_{\nu_\varepsilon^+})''(x)
=V_\varepsilon''(x)
+\int\frac{d\nu_\varepsilon^+(s)}{(x-s)^2}>0,
\]

and has zero value and derivative at the edge. This proves

\[
\boxed{
\mathcal A_{\nu_\varepsilon}(\phi)
-(2+48N_\varepsilon)\mathcal B_t(\phi)\le0
\qquad(-\pi\le\phi\le\pi).
}
\tag{12}
\]

The stationary capacity can now be evaluated exactly, not only to first order. Equations (1), (2), (8), and (9) give

\[
\begin{aligned}
S_\varepsilon
&=Q_\varepsilon R_0+\varepsilon R_A-\varepsilon h_A\\
&=2c+\varepsilon\,[I_A-h_A-\kappa+M].
\end{aligned}
\tag{13}
\]

By the compact-shape estimate of the global price,

\[
\boxed{
S_\varepsilon=2c+\varepsilon s(A),
\qquad
s(A):=I_A-h_A-\kappa+M
>\frac{161}{125}+M>1.
}
\tag{14}
\]

Thus the pricing surplus that penalizes a positive compact shape becomes a strict capacity gain when that shape is a denominator. The compensating positive contact response in (6) is essential: merely appending a negative atom does not preserve the active angular constraints.

This also produces strict feasibility at the reference circle for stationary targets just above \(2c\). Scale \(\nu_\varepsilon\) by \(0<a<1\). Its phase is at most \(-2(1-a)\mathcal B_t<0\) away from zero and its reward is \(aS_\varepsilon\). Hence any target between \(2c\) and \(S_\varepsilon\) is obtained with strict damping. Along the calibrated vacuum branch, the established positive derivative of \(F(v)=\kappa(v)b(v)-2c(v)\) means the reference-circle threshold moves to larger \(v\). This is a statement about the phase interface; it does not incorporate pole residues, other radii, or the vacuum action.

The strict one-circle gain survives the usual finite positive-width approximation. First move only the positive circular numerator measure to root radius \(\rho t\), with \(\rho\uparrow1\), keeping its angular density. Its complete potential converges uniformly on the circle and in a twice differentiable norm on a smaller central arc: the boundary contact potential is analytic there, and the Poisson kernel contribution from the complementary arc has derivatives tending to zero. The root-map contribution is analytic as well. Thus the potential increment divided by \(1-\cos\phi\) converges uniformly. The integrated reward converges to the one-sided reward used in (13), including its central Poisson term. Next remove an angular interval of width \(o((1-\rho)^2)\) about zero. Its divided angular cost is \(o(1)\), since the logarithmic kernel's second derivative is \(O((1-\rho)^{-2})\); its stationary cost is also \(o(1)\), since the Poisson kernel is \(O((1-\rho)^{-1})\). The surviving positive measure is supported on a compact nonreal shape set, separated from the reference circle. The divided-angular and stationary kernels are uniformly continuous there, so finite positive rational approximation preserves the strict margin and capacity. A final small overall scaling matches the chosen stationary target. This paragraph establishes finite one-circle data only; it supplies no estimate for the additional pole action.

## Finite-charge realization and missing action

For a finite positive numerator with total integer pair multiplicity \(M_+\), a denominator pair at nonreal \(A\) of integer order \(m_-\) has the balanced transport

\[
b(z)=s(z)^{-2M_++2m_-}
\frac{\prod_l[(j(z)-A_l)(j(z)-\bar A_l)]^{m_l}}
{[(j(z)-A)(j(z)-\bar A)]^{m_-}},
\qquad s(z)=z(1-z),
\]
\[
d_k=\frac C8+3(M_+-m_-)+\frac{3k}{2}>0,
\qquad k=0,1.
\tag{15}
\]

An arbitrary positive normalization constant may multiply each pair. Positive atomic approximation of \(\nu_\varepsilon^+\), followed by integer powers with \(m_-/C\to\varepsilon\), gives the signed mass and angular phase in (9) in the corresponding limit. The factor in (15) is positive on both original defining paths: \(s\) and \(j\) are real there, \(s>0\), and each conjugate product is positive. It tends to a finite nonzero constant at vertical infinity. The same covariance computation as for the positive numerator restores the physical exponent with \(d_k\) as displayed. Consequently it retains the positive real HMR kernel, boundary gluing, and the fixed-charge absolute swapping powers. These statements concern a well-defined meromorphic crossing functional, not its large-charge sign.

The exact deformation now includes residues of \(R(z)f_\Delta(z)\) at the crossed poles. Their multiplicities are proportional to \(C\) in the variation relevant to (14), so they cannot be treated as a fixed polynomial prefactor. The complete oriented formula and the admissibility proof are recorded in [meromorphic-kernel-residue.md](meromorphic-kernel-residue.md).

In particular the pole-free high-primary identity used for polynomial multipliers does not transfer automatically. A residue multiplying \(f_\Delta(p)\) cannot simply be subtracted as a crossing functional: a legal evaluation correction uses \(F_\Delta(p)=f_\Delta(p)-f_\Delta(1-p)\), and introduces the crossed evaluation as well. A successful physical improvement needs a signed estimate for the full residue and crossed-evaluation ledger, in addition to the primary and vacuum contour estimates. No such estimate follows from (14).

## A nonholomorphic factor that leaves the functional unchanged

There is a simple exact limitation on a seemingly stronger negative-curvature deformation. Let \(R(z)\) be an accepted holomorphic kernel on a pole-free deformation region, let \(Y(z)=\operatorname{Im}j(z)\), and consider

\[
R_\lambda(z,\bar z)=e^{-\lambda C Y(z)^2}R(z),
\qquad\lambda\ge0.
\tag{16}
\]

This factor is identically one on both original HMR defining paths, where \(j\) is real. It therefore defines exactly the original functional. Its apparently favorable off-contour angular damping is accompanied by an area term.

For a bounded pole-free region \(\Omega\) with positively oriented boundary \(C_0-C_1\), where \(Y=0\) on \(C_0\), and any holomorphic test function \(f\), Cauchy–Pompeiu gives

\[
\boxed{
\int_{C_0}Rf\,dz
=\int_{C_1}e^{-\lambda C Y^2}Rf\,dz
+2\lambda C\int_\Omega
Y\,\overline{j'(z)}e^{-\lambda C Y^2}R(z)f(z)\,dA(z).
}
\tag{17}
\]

Indeed \(\partial_{\bar z}Y=i\overline{j'}/2\), so \(2i\partial_{\bar z}(e^{-\lambda C Y^2}Rf)=2\lambda C Y\overline{j'}e^{-\lambda C Y^2}Rf\). Bounded truncations suffice, with endpoint limits taken only after the relevant integrability bounds. Differentiating (17) at zero yields the exact cancellation

\[
-C\int_{C_1}Y^2Rf\,dz
+2C\int_\Omega Y\overline{j'}Rf\,dA=0.
\tag{18}
\]

Thus this particular nonholomorphic continuation supplies no new functional at all. More generally, off-path damping cannot be used in a contour proof without the corresponding \(\partial_{\bar z}\) contribution. The rational construction (15) is a genuine change of the functional; its analogous missing term is a discrete residue contribution rather than an area integral.

The established universal bound \(\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11631431\) is unchanged. The new positive result is the exact strict signed-capacity variation (14), together with an admissible finite-charge realization whose remaining physical sign problem is explicit.
