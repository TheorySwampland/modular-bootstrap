# Signed diagonal Bessel integral

Date: 2026-09-29. This note studies an actual noncompact signed temperature integral of the complete parity kernel. It supplies an exact Bessel representation and an all-energy tail obstruction for the second-order spin filter. It does not change the bound on κ or rule out all nonlocal angular functionals.

The notation and exact crossing equation are from [the parity calculation](../../../angular-obstruction/parity/REPORT.md). Write \(A=(c-1)/24>0\), \(\rho=\pi^2\), \(E=x+y\), and \(J=x-y\in\mathbb Z\), with \(x,y\ge0\). The temperature integral below is diagonal, \(u=v=t\), but the spin derivatives are applied at independent \(u,v\) before this restriction.

## Weight and convergence

Choose real \(\nu\), positive \(\alpha,\beta\), and a nonzero finite real Laurent polynomial

\[
P(t)=\sum_{j=m}^{d}c_jt^j,\qquad c_m c_d\ne0.
\]

Set

\[
w(t)=t^{\nu-1}e^{-\alpha t-\beta/t}P(t),\qquad
\alpha>8A,\quad \beta>8A\rho.
\tag{1}
\]

These strict inequalities are sufficient for termwise absolute interchange of the integral and the primary sum of every \(Z\in\mathcal U_c\), for both the unfiltered and second-order filtered kernels. They are convenient sufficient conditions, not claimed optimal.

Indeed, diagonal ordinary \(S\)-crossing and purity give

\[
P_{\mathrm{spec}}(t,t)=O_Z(t^{-1}e^{8A\rho/t})\quad(t\downarrow0),
\qquad P_{\mathrm{spec}}(t,t)=O_Z(1)\quad(t\to\infty).
\]

Every fixed polynomial moment of \(E,J\) is bounded by lowering the temperature by an arbitrarily small fixed relative amount. Thus the same bounds hold with an arbitrarily small increase in the exponential constant and an irrelevant polynomial factor. The most costly crossed absolute sum is the parity-cusp sum at temperature \(\rho/t\), whose exponential bound at \(t\to\infty\) is \(e^{(8A+\epsilon)t}\). The original sum at \(t\downarrow0\) costs \(e^{(8A\rho+\epsilon)/t}\). The strict margins in (1) absorb both costs and all polynomial factors. The complete vacuum integrals converge under the same conditions. No oscillatory cancellation in the spectrum is used to justify swapping.

## Exact transform

For \(p,q>0\) and real \(s\), define

\[
I_s(p,q)=\int_0^\infty t^{s-1}e^{-pt-q/t}\,dt
=2\left(\frac qp\right)^{s/2}K_s(2\sqrt{pq}).
\tag{2}
\]

This is a change of variables in [DLMF 10.32.10](https://dlmf.nist.gov/10.32.E10). Let

\[
\begin{aligned}
M_s(p,q)&=\sum_{j=m}^{d}c_jI_{s+j}(p,q),\\
D(E)&=M_\nu(\alpha+E,\beta),\\
C_k(E)&=M_{\nu-1}(\alpha,\beta+kE),\\
G_k(E,J)&=k^2J^2M_{\nu-5}(\alpha,\beta+kE)
+M_{\nu-3}(\alpha,\beta+kE)\\
&\hspace{12mm}-2kE M_{\nu-4}(\alpha,\beta+kE)
-M_{\nu-1}(\alpha,\beta+kE).
\end{aligned}
\tag{3}
\]

The complete integrated primary kernels are exactly

\[
F_0(E,J)=\mathbf1_{J\text{ odd}}D(E)-\pi C_{4\rho}(E)
+\frac\pi2(-1)^JC_\rho(E),
\tag{4}
\]

\[
F_2(E,J)=(J^2-1)\mathbf1_{J\text{ odd}}D(E)-\pi G_{4\rho}(E,J)
+\frac\pi2(-1)^JG_\rho(E,J).
\tag{5}
\]

To check (5), the transformed differential multiplier at equal temperatures is

\[
H_k(E,J;t,t)=\frac{k^2J^2}{t^4}+\frac1{t^2}-\frac{2kE}{t^3}-1.
\tag{6}
\]

Each of its four terms shifts the Bessel order in (3). Formula (6) is obtained before restricting the temperatures to the diagonal, as required for the spin derivative.

For completeness the vacuum is also a finite exact Bessel combination. Put \(E_{ab}=a+b-2A\), \(J_{ab}=a-b\), for \(a,b\in\{0,1\}\). Then the exact integrated identities are

\[
\sum_\gamma d_\gamma F_\ell(E_\gamma,J_\gamma)=\mathcal V_\ell,
\qquad \ell\in\{0,2\},
\]

with

\[
\begin{aligned}
\mathcal V_0={}&\pi\sum_{a,b=0}^1(-1)^{a+b}C_{4\rho}(E_{ab})
-\frac\pi2\sum_{a,b=0}^1C_\rho(E_{ab})\\
&+2M_\nu(\alpha-2A+1,\beta),\\
\mathcal V_2={}&\pi\sum_{a,b=0}^1(-1)^{a+b}G_{4\rho}(E_{ab},J_{ab})
-\frac\pi2\sum_{a,b=0}^1G_\rho(E_{ab},J_{ab}).
\end{aligned}
\tag{7}
\]

All Bessel arguments in (7) are positive by (1), including \(\beta+4\rho E_{00}=\beta-8A\rho>0\). The original null-descendant vacuum correction is annihilated exactly in \(\mathcal V_2\).

## Filtered obstruction

**Theorem.** Every nonzero weight (1), including every choice of its signed Laurent coefficients, makes \(F_2\) negative eventually on either the scalar ray or the spin-one ray. Consequently no such integral can be a universally nonnegative primary functional above any finite gap.

For fixed real \(s\), [DLMF 10.40.2](https://dlmf.nist.gov/10.40.E2) gives

\[
I_s(\alpha,Q)=\sqrt\pi\,\alpha^{-s/2-1/4}Q^{s/2-1/4}
e^{-2\sqrt{\alpha Q}}\,[1+O(Q^{-1/2})].
\tag{8}
\]

The largest Laurent exponent \(d\) dominates each crossed transform. At every fixed integer \(J\), (3) and (8) give

\[
G_k(E,J)=-c_d I_{\nu+d-1}(\alpha,\beta+kE)
\,[1+O(E^{-1/2})].
\tag{9}
\]

In detail, relative to the final term of \(G_k\), the three other terms in (3) are respectively \(O(E^{-2})\), \(O(E^{-1})\), and \(O(E^{-1/2})\). Lower Laurent powers cost at least \(E^{-1/2}\). This also explains the mechanism directly: the crossed saddle is \(t\sim\sqrt{kE/\alpha}\to\infty\), where (6) tends to \(-1\) at fixed spin.

Moreover,

\[
\frac{G_{4\rho}(E,J)}{G_\rho(E,J)}
=O\!\left(e^{-2\pi\sqrt{\alpha E}+O(E^{-1/2})}\right)
\longrightarrow0.
\tag{10}
\]

A fixed constant depending on the order is absorbed in the \(O\)-term. At \(J=0\) and \(J=1\) the physical first term in (5) vanishes exactly. Therefore

\[
\begin{aligned}
F_2(E,0)&\sim-\frac\pi2c_d I_{\nu+d-1}(\alpha,\beta+\rho E),\\
F_2(E,1)&\sim+\frac\pi2c_d I_{\nu+d-1}(\alpha,\beta+\rho E).
\end{aligned}
\tag{11}
\]

Since \(I_s>0\), one line is strictly negative for all sufficiently large \(E\). The tested labels \(x=(E+J)/2\), \(y=(E-J)/2\) have strict purity whenever \(E>|J|\) and exceed every fixed dimension gap as \(E\to\infty\). The theorem thus does not rely on a boundary primary, on a finite scan, or on the sign of (7). Parameters and coefficients may depend on \(c\): the conclusion applies at each fixed choice. These labels test functional positivity and are not asserted to form a modular spectrum.

## Unfiltered constraint

The same weight in \(F_0\) behaves differently because its spin-one physical term survives. At even spin, (4) and (8) imply

\[
F_0(E,0)\sim\frac\pi2c_d I_{\nu+d-1}(\alpha,\beta+\rho E).
\tag{12}
\]

Thus eventual primary positivity requires \(c_d>0\). Meanwhile the direct transform is controlled by the smallest Laurent exponent,

\[
D(E)\sim c_m I_{\nu+m}(\alpha+E,\beta).
\tag{13}
\]

If \(c_m<0<c_d\), all three leading contributions in the odd kernel are negative: the direct transform is eventually negative, and both crossed transforms are eventually positive before their negative signs in (4). Therefore this endpoint sign pattern fails regardless of the relative exponential rates. The reverse endpoint pattern already fails (12). In particular a nonzero weight whose two endpoint signs are opposite, including \(P(t)=t-s\) or \(s-t\), cannot fix all tails.

With \(c_m,c_d>0\), a necessary rate condition is \(\beta\le\alpha\rho\). If \(\beta>\alpha\rho\), the negative odd cusp decays as \(e^{-2\sqrt{\alpha\rho E}}\), more slowly than the positive direct term \(e^{-2\sqrt{\beta E}}\). If \(\beta<\alpha\rho\), both fixed-parity tails are positive, so this particular asymptotic obstruction disappears. A quadratic \(P\) positive at both endpoints and negative on a middle interval is therefore a remaining possibility for the unfiltered integral. Its global primary positivity and vacuum negativity are not established here. The equal-rate case \(\beta=\alpha\rho\) requires comparison of the Bessel powers and constants and is not decided merely by the rate condition.

## Scope

The filtered theorem is for diagonal temperature integration with the weight (1). It does not cover arbitrary oscillatory endpoint weights or fixed-ratio non-diagonal curves. For example, on \(u=st,v=t/s\), the crossed saddle at fixed spin makes the leading second-order multiplier approach

\[
\alpha^2(s-s^{-1})^2-1.
\]

This expression can vanish at a critical ratio, so the diagonal proof must not be transplanted to that case without examining the subsequent terms. The Bessel calculation nevertheless gives a complete rejection of the simplest signed diagonal gamma/Laurent family, with absolute swapping and exact vacuum retained.

## Verification

Run `uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/integral/bessel/verify.py` from the repository root. The [saved executable result](verification.json) records a successful 70-digit run. Direct numerical integration and the exact Bessel expression agree to relative error below \(6\times10^{-44}\) in the tested scalar, spin-one, and spin-three examples. The normalized scalar and spin-one tail ratios both approach one, reaching approximately \(1.0019123\) at \(E=10^8\). The script also checks the exact ordinary-S spin rescaling \(G_{4\rho}(E,J)=G_\rho(4E,4J)\). These checks diagnose constants and implementation; equations (8)–(11) prove the all-energy tail result.

The parent investigator obtained a stronger theorem for all rapidly integrable diagonal weights whose nonzero tail sign eventually settles. Its exact proof and the two-variable density formulation were independently checked in [the review](parent-review.md). In particular the eventual-sign theorem applies far beyond the explicit Bessel family treated here.
