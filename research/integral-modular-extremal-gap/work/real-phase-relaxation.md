# Direct real-phase replacement

Date: 2026-10-20. Status: an analytic replacement for the mixed-real condition \(P_\nu>0\) is established below, retaining the accepted HMR positive-kernel, Barnes, contour, and swapping premises. No new feasible multiplier, continuous angular certificate, or numerical spectral bound is claimed. The floor in [measure-dual.md](measure-dual.md) applies to its explicitly \(P\)-positive class; it does not apply to the enlarged class here.

## Exact finite-contour sign

For each finite multiplier family \(i\), retain both actual channels

\[
m_{il}=\lceil cL_i n_l\rceil,\quad N_i=\frac1c\sum_lm_{il},\quad
r_i=\frac18+3N_i,\quad \alpha_i=\frac14+6N_i=2r_i,
\]

\[
d_{ik}=\frac c8+3\sum_lm_{il}+\frac{3k}2,\qquad
\lambda_{ik}=8\gamma d_{ik},\qquad
\Omega_i=\omega_{i0}+\omega_{i1},\quad k=0,1.
\tag{1}
\]

The multiplier is the same positive symmetric product in both channels, with the additional factor \([256z(1-z)]^{-k}\) of the accepted construction. The [fixed-charge finite-contour identity](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) is

\[
\begin{aligned}
\omega_{ik}(F_\Delta)={}&C_k(\Delta,c)
\int_{z_0}^1Q_{ik}(z)f_\Delta(z)\,dz\\
&-\int_0^{z_0}Q_{ik}(1-z)f_\Delta(z)\,dz
+\operatorname{Re}\int_\Gamma R_{ik}(z)f_\Delta(z)\,dz,\\
C_k(\Delta,c)={}&1+(-1)^k\cos\bigl(2\pi(\Delta-c/8)\bigr)\in[0,2].
\end{aligned}
\tag{2}
\]

Here \(z_0\in(0,1)\), the retained horizontal contour has \(t(z_0)>1/2\), and \(t(z)=K(1-z)/K(z)\). The imported HMR theorem and convex interpolation give \(Q_{ik}(z)>0\) for \(0<z<1\), with the same fixed \(0<\gamma<1/85\). Therefore the first line's real contribution is nonnegative for every primary dimension, at every finite charge where the kernel positivity applies. It can be discarded in a lower bound even if its phase has large interior maxima.

This sign is also exact for the complete vacuum. For every integer \(j\),

\[
C_k(j,c)=1+(-1)^k\cos(2\pi c/8)=C_k(0,c),
\qquad f_j(z)=e^{-2\pi jt(z)}f_0(z).
\]

Thus the combined first real term of \(F_0-2F_1+F_2\) is

\[
C_k(0,c)\int_{z_0}^1Q_{ik}(z)f_0(z)
\bigl(1-e^{-2\pi t(z)}\bigr)^2\,dz\ge0.
\tag{3}
\]

The integer-shift period is exactly one in \(\Delta\). This calculation holds separately for \(k=0,1\), for every actual integer multiplier vector, and hence for their sum and for the positive weighted sum \(\sum_i e^{cw_i}\Omega_i\). No cancellation between different scales is needed for (3). The earlier absolute estimate on the first real vacuum contribution was sufficient but unnecessary.

## Phase and local behavior

Write \(\Psi_{\mu,\nu}\) and \(M_\nu\) as in [upper-measure.md](upper-measure.md), and set

\[
A(z)=-2\pi t'(z)=\frac{\pi^2}{2z(1-z)K(z)^2}>0,
\qquad \partial_z\Psi_{\mu,\nu}=A(z)(\mu-M_\nu(z)).
\]

The two real phases and maps satisfy the exact identities

\[
\Phi^+_{\mu,\nu}=\Psi_{\mu,\nu}+\alpha\log(1-z),\quad
M^+_\nu=M_\nu+\frac{\alpha}{A(z)(1-z)},
\]

\[
\Phi^-_{\mu,\nu}=\Psi_{\mu,\nu}+\alpha\log z,\quad
M^-_\nu=M_\nu-\frac{\alpha}{A(z)z},\quad \alpha=2r.
\tag{4}
\]

At any saddle \(M_\nu(z_s)=\mu\),

\[
(\Phi^+_{\mu,\nu})'(z_s)=-\frac\alpha{1-z_s}<0,
\qquad
(\Phi^-_{\mu,\nu})'(z_s)=\frac\alpha{z_s}>0.
\tag{5}
\]

In particular this holds at the reflected primary saddle \(z_s=w=1-v\), \(\mu=\mu(v)\), and at the vacuum saddle \(z_s=v\), \(\mu=0\), independently of the sign of \(P_\nu(w)\). Each real phase has a strictly lower endpoint value than the saddle phase, by its added logarithm. Hence \(P_\nu(w)\le0\) is not a local phase or local amplitude obstruction. A possible obstruction must come from an interior maximum of the negative real phase, an angular constraint, or another retained premise.

## Optional monotonicity bound

Even if one retains the unnecessary global condition \(M^+_\nu\ge r\), it is weaker than \(P_\nu>0\). Its exact equivalent is

\[
P_\nu(z)\ge-\frac{1+72N}{z}
\left(1-\frac{\pi^2}{4K(z)^2}\right),
\tag{6}
\]

whose right side is negative. At \(w=1-v\), stationarity gives

\[
M^+_\nu(w)-r=A_0(v)-D(v)N,
\]

\[
A_0(v)=\mu(v)-\frac18+\frac{wK(w)^2}{2\pi^2},\qquad
D(v)=3-\frac{12wK(w)^2}{\pi^2}>0.
\tag{7}
\]

The last sign follows from \(w<1/2\) and \(K(w)<\pi/[2\sqrt{1-w}]\). Thus this optional condition would require \(N\le A_0(v)/D(v)\). The function \(A_0\) is strictly decreasing: both \(\mu(v)\) and \((1-v)K(1-v)^2\) are strictly decreasing. It is positive at \(v=1/2\) and tends to \(-1/24\) at one. Its unique zero is numerically

\[
v_+\simeq0.9147483831783493359,\qquad
\mu(v_+)\simeq0.1138607985200567113.
\tag{8}
\]

These decimals are exploratory scalar evaluations; the exact statement is (7) and the unique-root characterization. At the earlier \(P\)-positive threshold \(v_{\rm real}\), \(A_0(v_{\rm real})\) is positive, numerically about \(0.00206222\). Thus even the optional stronger monotonicity route has no obstruction there for sufficiently small positive mass. The complete replacement below does not impose (6) or (7), so (8) is not its floor either.

## Negative-primary envelope

For a compact low-primary range with saddle \(z_\mu\), the direct phase condition sufficient for saddle dominance is precisely a strict envelope separation

\[
\sup_{0<z\le z_\mu}\Phi^-_{\mu,\nu}(z)
\le\Psi_{\mu,\nu}(z_\mu)-\rho_P,
\qquad \rho_P>0,
\tag{9}
\]

uniformly in that range and the retained strength boxes. This controls the contribution with the negative sign in (2). It makes no monotonicity assumption on either real phase. It is the direct sufficient inequality for exponential domination; equality of the rates could require a separate prefactor analysis and is not addressed here.

There is a simple scalar way to obtain (9) from the angular certificate already required. Primary angular damping implies \(M_\nu'(z)<0\) on \((0,z_b]\), and the cusp limit is \(M_\nu(0+)=r\). Equation (4) therefore gives

\[
M^-_\nu(z)\le rH(z),\qquad
H(z)=1-\frac{4(1-z)K(z)^2}{\pi^2},\qquad 0<H(z)<z.
\tag{10}
\]

The function \(H\) is strictly increasing. For example, \(\sqrt{1-z}K(z)\) is the integral of \(\sqrt{(1-z)/(1-z\sin^2\theta)}\), whose integrand decreases with \(z\); squaring proves the assertion. The elementary bounds on \(K\) give \(0<H(z)<z\).

Consequently either of the following strict scalar conditions suffices:

\[
\boxed{rH(z_b)<\mu_{\min},}
\qquad\text{or the simpler stronger condition}\qquad
rz_b<\mu_{\min}.
\tag{11}
\]

Then \(\Phi^-\) increases throughout every relevant segment \((0,z_\mu]\), and its maximum is the endpoint value \(\Psi(z_\mu)+\alpha\log z_\mu\). For compact saddle sets with \(z_\mu\le z_b<1\), this gives a uniform positive gap. The accepted open-endpoint kernel estimate bounds the whole integral. Alternatively, (9) may be certified directly if (11) fails; negative \(P\) on any controlled interval presents no additional difficulty.

## Negative-vacuum envelope

For the vacuum retain the whole direct condition

\[
\boxed{\sup_{0\le z\le v}
\left[\Psi_{0,\nu}(z)+\alpha\log z\right]
<\Psi_{0,\nu}(v).}
\tag{12}
\]

The expression at zero has the continuous value \(16N\log2\). This is the existing negative-vacuum envelope, with a fixed strict margin uniformly over the strength boxes. In the negative real integral the complete-vacuum factor is \((1-e^{-2\pi t})^2\in[0,1]\), so (12) bounds it by the pure \(f_0\) phase. Its endpoint is controlled by the same accepted kernel estimate. At the saddle the complete-vacuum factor is strictly positive, while the full angular certificate and favorable Barnes amplitude give a positive saddle contribution. Equation (3) discards the remaining real contribution. Thus no \(\Phi^+\) bound, no \(M^+\) bound, and no \(P\) bound is needed for the complete vacuum.

## Endpoint layer

The earlier endpoint-cycle proof bounded the absolute value of the uncertain family. Only a lower bound is necessary. Fix small \(z_\epsilon>0\), use the contour through that point, and discard the nonnegative first real term of (2). With \(E_i=-(1+8N_i)\log2\), the uniform cusp expansions are

\[
\Psi_{\mu,\nu_i}(z)=E_i+2(\mu-r_i)\log(z/16)+O(z),
\]

\[
\Phi^-_{\mu,\nu_i}(z)
=E_i+2\mu\log z-2(\mu-r_i)\log16+O(z).
\tag{13}
\]

Choose \(z_\epsilon\) small and then \(h>0\) small, so \(|\mu-r_i|\le h\) implies \(\Psi_{\mu,\nu_i}(z_\epsilon)\le E_i+2\epsilon\), the layers are disjoint, and \(r_iH(z_\epsilon)<r_i-h\) uniformly over their compact strength boxes. The last condition is automatic for sufficiently small \(z_\epsilon,h\), since \(H(0)=0\) and \(r_i>0\). Equation (10) makes the second real phase increase on \((0,z_\epsilon]\); alternatively (13) gives the same cusp control directly. The full primary angular bound controls the arc. Hence

\[
\boxed{\Omega_i(F_{\mu c})\ge
-C_\epsilon\operatorname{poly}(c)e^{c(E_i+3\epsilon)},
\qquad |\mu-r_i|\le h.}
\tag{14}
\]

There is no upper estimate on the positive first real contribution, and none is needed. A positive donor whose weighted rate exceeds \(E_i+w_i\) dominates the possible negative part in (14), exactly as in the original cycle argument.

Explicitly, if donor \(j\) has weighted rate at least \(E_i+w_i+\delta\) throughout layer \(i\), choose \(3\epsilon<\delta\). The third family is outside its own layer and nonnegative. For fixed positive constants and polynomial exponents, the total then obeys

\[
\sum_\ell e^{cw_\ell}\Omega_\ell(F_{\mu c})
\ge C_jc^{-p}e^{c(E_i+w_i+\delta)}
-C_ic^q e^{c(E_i+w_i+3\epsilon)}>0
\]

for all sufficiently large \(c\), uniformly throughout the layer. A possibly enormous positive part of \(\Omega_i\) only improves this lower bound.

The upward donor uses the positive low-primary saddle established by (9). The downward donor uses a small fixed positive real interval and the exact high-primary formula. Its rate is \(\Phi^+\) at that probe; only a lower bound there is needed. The local cusp expansion and the small-scale cycle gain \(12N\eta\log2+O(\eta^2)>0\) from [upper-shape.md](upper-shape.md) are unchanged. Global monotonicity of \(\Phi^+\) is not used to obtain that local probe or gain.

## Unbounded primary range

Above the actual channel convergence threshold, the exact formula remains

\[
\omega_{ik}(F_{\mu c})=C_k(\mu c,c)I_{ik}(\mu c),
\quad I_{ik}>0,\quad
\mu>r_i+\frac{k+1}{2c}.
\]

Since \(C_0+C_1=2\),

\[
\Omega_i\ge2\min(I_{i0},I_{i1})>0
\tag{15}
\]

above both thresholds. Convergence follows from the fixed-charge cusp powers, and positivity from the exact real kernel. Neither uses \(P\) or either real-phase monotonicity condition. Both channels must be retained; a single channel can vanish at its trigonometric zeros.

## Replacement theorem

Let \(\nu\) be a positive finite measure of mass \(N>0\) on a compact shape rectangle with \(B_->0\). Put \(r=1/8+3N\). Assume:

* A vacuum root \(v\in(1/2,1)\) satisfies \(M_\nu(v)=0\); its nome lies inside an allowed compact vacuum interval with heights \(1/2<t<1\).
* The full strict primary and vacuum angular inequalities of the measure theorem hold, with the primary radial interval containing the reflected nome of \(w=1-v\) in its interior.
* The scalar inequality \(rH(w)<\mu(v)\) holds. It may instead be replaced by uniform direct primary-envelope inequalities (9) on the contours chosen for every target \(\mu(v)+\varepsilon\), stable under the finite approximation and scale variations.
* The whole negative-vacuum envelope (12) has a strict positive gap.
* \(G_0(v)=v(1-v)/[4(v(1-v)+2)]<1/85\), so a nearby mixing parameter lies in the retained positive HMR kernel range.

Then, retaining the same HMR positive-kernel and analytic contour premises as the accepted upper-bound audit,

\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v).}
\tag{16}
\]

For clarity, this is an all-primary-dimension exclusion statement. For any \(\varepsilon>0\), the measure approximation argument in [upper-measure.md](upper-measure.md) supplies a finite positive rational atomic approximation with nearby simple vacuum root. Its angular margins, scalar mass inequality, and vacuum envelope persist. Choose \(z_b<1-v\) sufficiently close to the reflected root and a target \(\mu_0<\mu(v)+\varepsilon\) with \(M(z_b)<\mu_0\). Choose \(\gamma\) strictly between \(G_0(z_b)\) and the nearby vacuum \(G_0\) values. Take three sufficiently close scales, for example \(L_1=1-2\eta,L_2=1-\eta,L_3=1\), and the actual channels (1). All choices precede the large-charge limit. Integer ceiling powers eventually lie in preserved compact strength boxes.

On every closed low-primary range below \(r_i-h\), the angular saddle estimate, (9), and the nonnegative first real term give strict positivity. The vacuum is positive by (3) and (12). Equation (15) handles the whole unbounded high-primary range. The local cycle chooses fixed rational exponential weights \(w_i\) with strict donor margins; equation (14) patches all three disjoint endpoint layers. These margins absorb the polynomial prefactors uniformly for sufficiently large real charge. The fixed-charge swapping theorem then contradicts any spectrum with gap at least \(\mu_0c\). Letting \(\varepsilon\downarrow0\) proves (16).

The direct negative-vacuum envelope is still a substantive global condition; local signs alone do not establish it. Full angular damping and favorable saddle amplitudes also remain indispensable. What has been removed is the entire \(P_\nu>0\) family and every global upper envelope for the positive first real integral. The elementary condition \(rH(w)<\mu(v)\) does not itself impose a universal upper threshold on \(v\): for arbitrarily small mass, \(r\downarrow1/8\), while \(H(w)<w<1/2\) and \(\mu(v)>1/12\). This observation supplies no complete feasible measure, since stationarity and the remaining global constraints must still hold.

No numerical bound beyond the established \(0.11648080\) is claimed. The next meaningful search can replace the old whole-real \(P\)-positivity constraints by the scalar mass condition and the direct negative-vacuum envelope, while retaining all angular challenges. The previous real-dual floor and the optional root (8) are not obstructions to this enlarged theorem.
