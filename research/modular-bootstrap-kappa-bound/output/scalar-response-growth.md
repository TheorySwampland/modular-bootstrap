# Growth of the scalar response coefficient

Date: 2026-09-23. The scalar response coefficient grows at least linearly with the shaped cutoff. Thus no cutoff-independent positive rank domination is possible. The known thermal witnesses for the exponentially large full inverse do not, by themselves, establish exponential growth of this coefficient: their scalar rank overlaps are exponentially small, with precisely the same half-exponent as their recorded energy bounds. An exact positive integral makes this cancellation explicit for both fixed and growing Bessel orders.

The full coefficient is not bounded above by the scalar block inverse. The latter has a zero exponential rate on the linear cutoff scale; a separate nonzero-spin Schur term contains any possible positive exponential growth. No bound on that term sufficient to determine the full coefficient's exponential rate is proved here.

## Operator and scalar block

Let
\[
P_C=I+\mathcal R_C>0,
\qquad g_C(E,J)=\mathbf1_{J=0}\sqrt E,
\qquad \eta_C=\langle g_C,P_C^{-1}g_C\rangle,
\qquad \|g_C\|^2=C.
\tag{1}
\]
The shaped band has scalar row \(0<E\le C\), with measure \(dE/E\). Write its scalar and spinning block decomposition as
\[
P_C=\begin{pmatrix}B_C&K_C\\K_C^*&D_C\end{pmatrix}.
\tag{2}
\]
The notation \(B_C\) here means the corrected scalar compression. It is neither the full rank-removed operator \(P_C-12|g_C\rangle\langle g_C|\) nor an uncorrected cosine kernel.

The additional inherited scalar premise is precisely [round 16, statement (0.1), Section 1 and equation (2.1)](../input/source/round-17/inputs/kappa_round16/analysis.md): on \(L^2((0,\infty),dE/E)\), the actual corrected scalar kernel has a bounded selfadjoint unitary realization \(\mathsf K\), and
\[
B_C=I+\chi_C\mathsf K\chi_C,
\qquad \chi_C=\mathbf1_{(0,C]}.
\tag{3}
\]
The inherited Mellin symbol is
\[
\widehat{\mathsf Kf}(t)=m(it)\widehat f(-t),
\qquad m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)},
\qquad |m(it)|=1.
\]
Round 16's equation (4.1) identifies this realization with the same physical scalar kernel
\[
k(eE)=12\sqrt{eE}+\sum_{l\ge1}\frac{\varphi(l)}l
[\cos(4\pi\sqrt{eE}/l)-1].
\]
In particular it includes the displayed positive rank term. The compact integral and this Mellin realization agree on compact inputs, including \(g_C\).

It follows that \(0<B_C\le2I\). Testing the full positive inverse variational formula on the scalar vector \(g_C\) gives
\[
\boxed{
\eta_C\ge\frac{|\langle g_C,g_C\rangle|^2}
{\langle g_C,P_Cg_C\rangle}
=\frac{C^2}{\langle g_C,B_Cg_C\rangle}
\ge\frac C2.}
\tag{4}
\]
This conclusion uses the exact scalar realization, not a claimed projection onto the most dangerous thermal eigenvectors. The coefficient is unnormalized: the same statement for \(g_C/\sqrt C\) is only \(\eta_C/C\ge1/2\). Thus (4) alone does not show growing amplification of the normalized direction.

Thus every valid rank domination \(P_C\succeq c_C|g_C\rangle\langle g_C|\) satisfies
\[
\boxed{c_C\le\eta_C^{-1}\le\frac2C.}
\tag{5}
\]
In fact the optimal coefficient is \(\eta_C^{-1}\). No fixed positive \(c_C=c\) works for all large C. The response row from [scalar-response-row.md](scalar-response-row.md) consequently has the stronger origin estimate
\[
\psi_C=P_C^{-1}g_C,
\qquad (\psi_C)_0(e)=\alpha_C\sqrt e+O(e),
\qquad
\boxed{\alpha_C=1-12\eta_C\le1-6C.}
\tag{6}
\]
The earlier negative uniform margin remains valid; (6) adds a cutoff-dependent bound under the scalar Mellin premise.

## What the scalar block does and does not control

Set
\[
\eta_C^{(0)}=\langle g_C,B_C^{-1}g_C\rangle,
\quad S_C=D_C-K_C^*B_C^{-1}K_C>0,
\quad z_C=K_C^*B_C^{-1}g_C.
\]
The block inverse gives the exact source-specific split
\[
\boxed{\eta_C=\eta_C^{(0)}+
\langle z_C,S_C^{-1}z_C\rangle.}
\tag{7}
\]
Here \(g_C\) in the scalar formulas denotes its scalar component. No upper bound for the full \(\eta_C\) is obtained by dropping the second, nonnegative term.

The corrected scalar inverse theorem in round 16, (0.1), gives
\[
\boxed{\frac C2\le\eta_C^{(0)}\le C e^{300\sqrt C}
\quad(C\ge1000),\qquad
\lim_{C\to\infty}\frac{\log\eta_C^{(0)}}C=0.}
\tag{8}
\]
The upper inequality inherits that theorem's scalar Mellin and regularity premises; it is not reproved here. The lower inequality only uses (3). Positivity of the block matrix also gives
\[
\|z_C\|^2\le\|D_C\|\eta_C^{(0)}.
\tag{9}
\]
Indeed \(K_C^*B_C^{-1}K_C\preceq D_C\), and apply the operator norm bound for \(K_C^*B_C^{-1/2}\) to \(B_C^{-1/2}g_C\). Round 16, Section 7, gives the finite bound \(\|D_C\|\le2\cdot10^9(2C)^3\). Thus (8)–(9) give \(\|z_C\|^2\le2\cdot10^9(2C)^3C e^{300\sqrt C}\) for \(C\ge1000\), so this particular coupling vector has subexponential norm on the linear C scale. Its projection onto the small eigenvalues of \(S_C\), with their inverse weights, remains uncontrolled.

At present the general full upper bound is only
\[
\eta_C\le C\|P_C^{-1}\|,
\qquad
0\le\liminf C^{-1}\log\eta_C
\le\limsup C^{-1}\log\eta_C\le8\pi,
\tag{10}
\]
using the premises of [the sharp full inverse theorem](inverse-rate.md). At a fixed finite cutoff one may instead use \(\eta_C\le C/m_C\) for a certified coercivity constant \(P_C\succeq m_CI\). Equation (7) identifies exactly where the gap between (8) and (10) lies.

## The global constant and thermal null pairing

The ordinary scalar measure associated with the uncut rank function is
\[
g(E,0)d\omega_0(E)=E^{-1/2}dE.
\]
Its reduced character sum is the constant
\[
\sqrt y\int_0^\infty E^{-1/2}e^{-2\pi yE}\,dE=\frac1{\sqrt2}.
\tag{11}
\]
Therefore a genuine modular-null functional applicable to this ordinary measure must annihilate it. This observation does not identify g as a Hilbert vector on the infinite band: it is not one. Absolute integrability of the functional pairing is required.

For the thermal closure class used in the inverse theorem, the identity can be checked directly. Put \(\phi_n(E)=e^{-2\pi E}L_n(4\pi E)\). The exact generating integral is
\[
\int_0^\infty E^{-1/2}
\sum_{n\ge0}\phi_n(E)z^n\,dE
=\frac1{\sqrt2}(1-z^2)^{-1/2},\qquad |z|<1.
\tag{12}
\]
Thus every odd Laguerre row has zero pairing. The weighted \(C^1\) closure in the inverse theorem permits passing to each compact Bessel null window at its fixed parameters. Hence
\[
\boxed{\int_0^\infty v_{n,C}(E)\,\frac{dE}{\sqrt E}=0
\qquad(n\ge32).}
\tag{13}
\]
At zero \(v_{n,C}=O(E)\); at infinity its exact transformed Bessel tail has sufficient power decay. The ordinary pairing is absolute. Closure is taken separately at each finite n and C, and does not require uniform Laguerre approximation constants as the orders subsequently grow.

For \(U_{n,C}=\mathbf1_{\Omega_C}V_{n,C}\), with \(V_{n,C;J}(E)=v_{n,C}(E)\), the scalar row of the shaped band is exactly \((0,C]\). Therefore
\[
\boxed{M_{n,C}:=\langle g_C,U_{n,C}\rangle
=-\int_C^\infty v_{n,C}(E)\,\frac{dE}{\sqrt E}.}
\tag{14}
\]
This is the ordinary scalar tail, not the all-spin tail used to bound the window energy.

## An exact positive tail formula

Write \(\lambda=4\pi C\) and use the compact seed and Hankel transform of the inverse theorem:
\[
f_{n,C}(E)=\mathbf1_{[0,C]}(E)(1-E/C)^{n/2}
I_n(\lambda\sqrt{1-E/C}),
\]
\[
(Hf_{n,C})(E)=\frac{J_{n+1}(\lambda\sqrt{E/C-1})}
{(E/C-1)^{(n+1)/2}}\quad(E>C),
\qquad d_n=I_n(\lambda)-I_{n+1}(\lambda)>0.
\]
Define
\[
T_{n,C}=\int_C^\infty(Hf_{n,C})(E)\,\frac{dE}{\sqrt E}.
\]
Although its displayed integrand oscillates, the integral is positive and has the exact elementary representation
\[
\boxed{T_{n,C}=2\sqrt C\frac{(\lambda/2)^n}{n!}
J_n^{\rm tail}(\lambda),\qquad
J_n^{\rm tail}(\lambda)=\int_0^1(1-t^2)^n e^{-\lambda t}\,dt>0.}
\tag{15}
\]
The superscript distinguishes this positive integral from the ordinary Bessel function \(J_n\).

Here is a derivation retaining the convergence issue. Substitute \(E=C(1+y^2)\) and use the exact Sonine identity, obtained by the Bessel series and a beta integral,
\[
\frac{J_{n+1}(\lambda y)}{y^{n+1}}
=\frac{\lambda^{n+1}}{2^n n!}
\int_0^1t(1-t^2)^n J_0(\lambda ty)\,dt.
\]
The auxiliary Hankel integral is
\[
\int_0^\infty\frac{yJ_0(ky)}{\sqrt{1+y^2}}\,dy
=\frac{e^{-k}}k\qquad(k>0).
\]
For a justified interchange insert \(e^{-\epsilon y^2}\). The inner integral then has the positive Gaussian representation
\[
\frac1{2\sqrt\pi}\int_0^\infty
\frac{s^{-1/2}e^{-s}}{s+\epsilon}
\exp\left(-\frac{k^2}{4(s+\epsilon)}\right)ds.
\]
After integration in t, the bound
\[
\int_0^1t\exp\left(-\frac{\lambda^2t^2}{4(s+\epsilon)}\right)dt
\le\frac{2(s+\epsilon)}{\lambda^2}
\]
provides an integrable majorant proportional to \(s^{-1/2}e^{-s}\), uniform in \(\epsilon\). The original transformed tail is absolutely integrable for every integer \(n\ge0\), so its Abel-regularized integral also converges to it. Taking \(\epsilon\downarrow0\) proves (15) with all constants displayed.

The normalized adjacent definition of the thermal window and (14) now give
\[
\boxed{M_{n,C}=\frac{T_{n,C}}{d_n}
-\frac{T_{n+1,C}}{d_{n+1}}.}
\tag{16}
\]
This is an exact scalar overlap formula at every finite C and \(n\ge32\), with no full inverse or numerical quadrature required.

A useful uniform finite estimate follows from \(0\le1-(1-t^2)^n\le nt^2\):
\[
\boxed{0\le1-\lambda J_n^{\rm tail}(\lambda)
\le e^{-\lambda}+\frac{2n}{\lambda^2}.}
\tag{17}
\]
In particular \(J_n^{\rm tail}=\lambda^{-1}(1+O(\lambda^{-1}))\) whenever \(n=O(\lambda)\). This estimate, rather than a fixed-order constant hidden in a tail bound, will handle growing n.

## Fixed window and growing window

First fix \(n\ge32\) and let \(C\to\infty\). The fixed-order normalizer expansion and (15)–(17) yield
\[
\frac{T_{n,C}}{d_n}
=\frac{\sqrt2\,\lambda(\lambda/2)^n}
{n!(n+1/2)}e^{-\lambda}(1+O_n(\lambda^{-1})).
\]
The next order is larger by a positive factor of order \(\lambda\). Therefore
\[
\boxed{M_{n,C}=
-\frac{\sqrt2\,\lambda(\lambda/2)^{n+1}}
{(n+1)!(n+3/2)}e^{-\lambda}
(1+O_n(\lambda^{-1})),}
\tag{18}
\]
\[
\lim_{C\to\infty}C^{-1}\log|M_{n,C}|=-4\pi.
\tag{19}
\]
The sign is eventually negative. It follows from an exact global cancellation and the positive tail representation, despite positivity of the window on some interior macroscopic intervals. The constants in (18) are allowed to depend on this fixed n.

For growing order, set \(C=\gamma a\), \(\ell=4\pi\gamma\), and \(\theta_a=n/a\). Allow \(\theta_a\) to range in a fixed compact subset of \((0,\infty)\). Define, as in [growing-compact-window.md](growing-compact-window.md),
\[
\Psi_\theta(\ell)=\sqrt{\ell^2+\theta^2}
-\theta\operatorname{arsinh}(\theta/\ell),
\]
\[
\tau_\ell(\theta)=\theta\left[1+\log\frac\ell{2\theta}\right]
-\Psi_\theta(\ell)<0.
\tag{20}
\]
Its order-uniform positive-integral estimates give
\[
\log d_n=a\Psi_{\theta_a}(\ell)+O(\log a),
\qquad \frac{d_{n+1}}{d_n}\longrightarrow
r_\theta=\frac\ell{\sqrt{\ell^2+\theta^2}+\theta}
\]
when \(\theta_a\to\theta>0\), uniformly over the prescribed compact order ranges. Equation (17) gives the matching uniform estimate for \(T_n\). In particular
\[
\frac{T_{n+1,C}/d_{n+1}}{T_{n,C}/d_n}
\longrightarrow q_\theta=
\frac{\sqrt{\ell^2+\theta^2}+\theta}{2\theta}>1.
\]
There is no exponential cancellation in (16), and
\[
\boxed{M_{n,C}<0\ \text{eventually},\qquad
\log|M_{n,C}|=a\tau_\ell(\theta_a)+O(\log a).}
\tag{21}
\]
This proof does not substitute growing n into (18). In particular the fixed-order exponent \(-4\pi\gamma\) changes to \(\tau_\ell(\theta)\) at proportional order.

## What the thermal Rayleigh certificate proves

For every thermal window, positivity gives
\[
\eta_C\ge
\frac{|M_{n,C}|^2}{\langle U_{n,C},P_CU_{n,C}\rangle}.
\tag{22}
\]
The known fixed-order thermal argument bounds the denominator above by a polynomial times \(e^{-8\pi C}\). Equation (18) shows that its numerator also has the factor \(e^{-8\pi C}\). Substituting this recorded upper bound into (22) therefore supplies only a polynomial-scale lower certificate, not a positive linear-C exponential rate.

The same conclusion holds for the recorded growing-order certificate. The explicit all-spin tail envelope in the growing-window note bounds the denominator by a positive expression with logarithmic rate \(2\tau_\ell(\theta)\). Equation (21) gives exactly that rate for the numerator. The certified quotient formed from those estimates has zero exponential rate. The large full inverse is witnessed by the window's much larger interior norm; g does not have a correspondingly large pairing with that window.

This conclusion is deliberately about the available certificate, not an upper bound on the exact quotient in (22). The actual energy might be smaller than its tail upper bound. No matching lower estimate for that energy is known here. Likewise, these single-window formulas do not control the inverse of a thermal Gram matrix for arbitrary scale-dependent combinations. Such additional cancellations could require a separate analysis. A missing projection estimate cannot be supplied merely by calling the Rayleigh eigenvalue small.

## Dependence on the cutoff and scope

The coefficient \(\eta_C\) is nondecreasing under increasing shaped cutoff. Extend any smaller-band test by zero in its inverse variational formula; its pairing with g and its P form are unchanged. More explicitly, if \(C'>C\), block inversion across the added region gives
\[
\eta_{C'}=\eta_C+
\langle h,S_{C',C}^{-1}h\rangle,
\qquad
h=(g_{C'})_{\Omega_{C'}\setminus\Omega_C}
-K_{C',C}^*P_C^{-1}g_C.
\tag{23}
\]
For \(C\ge3/8\) it is strictly increasing: on the added scalar interval,
\[
h_0(e)=\alpha_C\sqrt e-(Q\psi_C)_0(e).
\]
An entire function vanishing at zero cannot equal the nonzero square-root term on that whole open interval. Thus h is nonzero and its positive Schur energy is strictly positive. This identity still gives no quantitative growth rate for the added energy.

The established information is consequently specific: \(\eta_C\) diverges at least linearly, its purely scalar contribution has zero linear-cutoff exponential rate, and the standard full-spin thermal witnesses have exponentially suppressed g overlap. Any stronger full response growth must be proved through an appropriate source-specific inverse-weighted coupling or another actual overlap, not inferred from the norm of the full inverse. No uniform rank domination or affordable response-matching cost follows from the current estimates.

## Review

An independent full-note audit checked the corrected scalar Mellin premise directly in round 16, the scalar block inequalities, the source-specific Schur decomposition, the constant-function normalization and closure, the positive tail formula including its Abel limit, both order regimes, the limitation of the Rayleigh certificate, and strict monotonicity in the cutoff. All passed. The audit independently recomputed the Sonine prefactor and the negative sign in (18). No numerical integration, inverse computation, or coefficient fitting was performed; the results and their limitations are analytic. Local links and file formatting were checked after the final revisions.
