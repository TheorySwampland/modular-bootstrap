# Independent audit of the 0.116837 thermal bound

Date: 2026-09-29. Status: **established, retaining the explicitly stated published HMR positive-kernel theorem**. The component proofs, continuous-domain certificates, and assembled all-dimension argument passed [independent integration review](integration-review.md). The resulting universal necessary bound is \(\kappa_*\le0.402044\).

## Claim and imported fact

The proved statement is

\[
\exists C_*<\infty\ \forall c\in\mathbb R,\ c\ge C_*\ \forall Z\in\mathcal U_c:
\qquad\Delta_1(Z)<\mu_*c,\qquad\mu_*=116837/10^6.
\tag{1}
\]

This is stronger than the retained published HMR coefficient, but still far from determining the exploration's optimal \(\kappa_*\). It implies \(\kappa_*\le0.402044\); it does not establish existence at that endpoint.

The imported analytic input is the exact HMR functional pair and its positive-real-kernel theorem: for the optimized Virasoro mixing value \(\gamma_{\rm HMR}\), the kernel \(Q_d^\beta+8\gamma_{\rm HMR}dQ_d^{\widetilde\alpha}\) is nonnegative on \((0,1)\); \(Q_d^\beta\) is positive there. This is the inequality stated immediately after equation (233) of [HMR](https://arxiv.org/html/1905.01319v2#S7.SS3), together with its beta-kernel positivity after equation (118). Convex interpolation supplies strict positivity for \(0\le\gamma<\gamma_{\rm HMR}\). The required comparison has an elementary exact check: the rational sum

\[
S=\sum_{n=0}^{23}\frac{\binom{2n}{n}^2}{16^n}\left(\frac89\right)^n
\quad\text{satisfies}\quad S^2>18/7.
\]

Thus the positive elliptic series gives \(K(8/9)^2>(\pi^2/4)(18/7)\). The strictly increasing vacuum equation \((2v-1)K(v)^2=\pi^2/2\) has its root below \(8/9\), so \(x=1-v>1/9\) and \(\gamma_{\rm HMR}=x(1-x)/[4(2-x)(1+x)]>1/85\). Finally \(1/85-113703/10^7=67049/170000000>0\). Both rational inequalities were executed with exact `Fraction` arithmetic and independently checked in the integration review. A sufficiently-large-real-\(d\) version of the imported kernel positivity is enough here.

The new degree-growing contour, uniform kernel, and swapping steps are proved independently below or in linked component records. Thus the use of HMR is explicit; the inaccessible Pro proof attachments are not premises.

## Exact family

Use the following rational data:

| \(l\) | \(J_l\) | \(B_l\) | \(n_l\) |
| --- | --- | --- | --- |
| 1 | 21000 | 6000 | 11692/10^9 |
| 2 | 21000 | 16000 | 231413/10^9 |
| 3 | 23000 | 2500 | 121173/10^9 |
| 4 | 23000 | 6000 | 46115/10^9 |
| 5 | 23000 | 10000 | 197463/10^9 |
| 6 | 25000 | 2500 | 57864/10^9 |

Set \(N_0=\sum_ln_l=16643/25000000\),

\[
(L_1,L_2,L_3)=(5349/5000,10699/10000,107/100),\quad
\gamma=113703/10^7,
\]

\[
m_{il}=\lceil cL_in_l\rceil,\quad\nu_{il}=m_{il}/c,\quad N_i=\sum_l\nu_{il},\quad
r_i=1/8+3N_i,\quad\alpha_i=1/4+6N_i.
\]

For each \(i\) and \(k\in\{0,1\}\), set \(d_{ik}=c/8+3\sum_lm_{il}+3k/2\), \(\lambda_{ik}=8\gamma d_{ik}\), and use the transported pair defined in [swapping.md](swapping.md). Denote its functional by \(\omega_{ik}\), and put \(\Omega_i=\omega_{i0}+\omega_{i1}\). The final combination is

\[
\mathcal A_c=\sum_{i=1}^3e^{cw_i}\Omega_i,\qquad
(w_1,w_2,w_3)=\left(\frac{601425843}{50000000000000},\frac{601425843}{10^{14}},0\right).
\tag{2}
\]

For \(c\ge10^{24}\), all actual strength vectors lie in the compact boxes

\[
\mathcal B_i=\prod_l[L_in_l,L_in_l+10^{-24}].
\tag{3}
\]

Dividing by \(L_i\) embeds each box strictly into \(u_l\in[0.999n_l,1.001n_l]\). The charge \(10^{24}\) controls this rounding alone; it is not a sufficient threshold for all asymptotic estimates.

## Reconstructed certificate

The following are actual executed local certificates, not a repetition of the upstream success claims.

| Input | Independent evidence |
| --- | --- |
| Five exact HMR hypergeometric limits, uniformly on fixed slit-plane compacts and cut boundaries | [Barnes proof and review](barnes/PROOF.md) |
| Fixed-charge spectral interchange and exact transported covariance/finite contour | [Swapping proof](swapping.md), [review](swapping-review.md) |
| Full six-strength primary angular inequality \(\sum u_lG_l\le1.9\) | [Primary certificate](primary/PROOF.md) |
| Full six-strength vacuum angular inequality \(\sum u_lG_l\le1\) | [Vacuum certificate and replay](vacuum/README.md) |
| Mixed rational real inequality \(P_u>0.3141\) | [Exact Bernstein proof and independent replay](real/README.md) |
| Rounding containment, stationary brackets, leading signs, real vacuum estimate, cycle margins | [Pinned scalar script](source/round-21-checks.py), [actual local output](source/round-21-checks.json) |

The scalar script was replayed using `uv run --with mpmath --with sympy python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/source/round-21-checks.py`; it imports the archived round-16 through round-20 helper scripts. Its historical fields saying that the complex covers and full theorem were not reconstructed describe that script's scope and are intentionally unmodified.

Here are the exact interfaces supplied by these checks. Write \(s=z(1-z)\), \(t(z)=K(1-z)/K(z)\),

\[
F_\nu(z)=\sum_l\nu_l\{\log[(j(z)-J_l)^2+B_l^2]-2\log s\},
\]

\[
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)-2\pi(\mu-1/12)t(z)+F_\nu(z).
\tag{4}
\]

The stationary map is characterized by

\[
\partial_z\Psi_{\mu,\nu}=-2\pi t'(z)[\mu-M_\nu(z)],\qquad
M_\nu=\frac1{12}+\frac{K(z)^2}{6\pi^2}[1-2z-12sF_\nu'(z)].
\tag{5}
\]

The angular certificates and exact nome product give, for the **leading exponential** \(e^{c\Psi}\),

\[
\operatorname{Re}\Psi(\lambda(x+it))-\Psi(\lambda(it))
\le-\frac{r}{1000(1+r)^2}(1-\cos\pi x)
\tag{6}
\]

for \(0<r=e^{-\pi t}\le1/128\), \(0\le x\le1\), and every scaled box (3). On \(0.1355\le r\le0.137\), the right side may be replaced by \(-(1-\cos\pi x)/12\). To see that the leading phase itself has this estimate, divide the exact nome-product logarithm by \(c\): its odd-factor exponent is \(2+48N\), its even inverse-factor exponent is \(48N\), and each remaining factor has nonpositive log-modulus increment. The finite extra inverse exponent two is not needed. The shape cost is at most \(1.9L\) or \(L\). The exact margins are

\[
2+48L\sum u_l-1.9L\ge\frac{180810597}{156250000000}>10^{-3},
\]

and \(2+48L\sum u_l-L>0.93\), with \(r/(1+r)^2>0.1\) on the vacuum interval. The complete vacuum factor \((1-q)^2\) simply removes two inverse even-product factors and obeys the same bounds.

The real certificate gives \(P_\nu>0.266087>1/4\) after scaling. Algebraic differentiation of (4) then gives the phase maps for the two real pieces,

\[
\partial_z[\Psi+\alpha\log(1-z)]=-2\pi t'(z)(\mu-M^+_\nu(z)),\quad
M^+_\nu(z)\ge r_\nu+z/96,
\tag{7}
\]

\[
\partial_z[\Psi+\alpha\log z]=-2\pi t'(z)(\mu-M^-_\nu(z)),\quad
M^-_\nu(z)<1/12.
\tag{8}
\]

These inequalities hold on the whole \(0<z<1\). For completeness, if \(H_l=[(1-s)^3-J_ls^2/256]^2+B_l^2s^4/65536\), then

\[
M^+_\nu=\frac1{12}+\frac{K(z)^2}{6\pi^2}\{1+72N+zP_\nu(z)\},
\quad
P_\nu=1-72N-12(1-z)(1-2z)\sum_l\nu_lH_l'/H_l.
\]

Using \(K(z)\ge\pi/2\) gives (7). Direct reflection of the bracket, while retaining the original elliptic factor, gives

\[
M^-_\nu(z)=\frac1{12}-\frac{K(z)^2}{6\pi^2}\{1+72N+(1-z)P_\nu(1-z)\}<\frac1{12},
\]

which proves (8).

At \(z_b=21334703/200000000\), all three boxes satisfy \(M_\nu(z_b)<\mu_*\), \(e^{-\pi t(z_b)}<1/128\), and

\[
\gamma-\frac{z_b(1-z_b)}{4[z_b(1-z_b)+2]}>2\cdot10^{-7}.
\tag{9}
\]

Each box has a bracketed vacuum root \(v_i\in(0.893,0.894)\), with \(M_\nu(v_i)=0\), vacuum nome in \((0.1355,0.137)\),

\[
\frac{v_i(1-v_i)}{4[v_i(1-v_i)+2]}-\gamma>2\cdot10^{-7},\qquad
\Psi_{0,\nu}(v_i)>0.082.
\tag{10}
\]

The second real vacuum exponent is uniformly less than \(0.061\) on \(0<z\le0.894\); its 300-cell upper enclosure is below \(0.060150\).

## Uniform kernel bound on every retained contour

Let

\[
X_d=\frac{\Gamma(4d+4)}{2^{8d+5}\Gamma(d+1)^3\Gamma(d+2)}
\sim\frac{\sqrt{2d}}{\pi^{3/2}}.
\]

The Barnes lemma, with the regularizing gamma factors retained, gives locally uniformly away from \(z=0,1,1/2\)

\[
\frac{R_d^\beta(z)+8\gamma dR_d^{\widetilde\alpha}(z)}{X_d}
\longrightarrow
\frac{(2z-1)[-w+4\gamma(z-2)(z+1)]}{w^{5/2}},\quad w=z(z-1),
\tag{11}
\]

where the branch is fixed by \(\sqrt{w}\sim z\) at infinity. On the upper edge of \((0,1)\),

\[
-\operatorname{Im}\lim\frac{R}{X_d}
=\frac{(2z-1)[s-4\gamma(s+2)]}{s^{5/2}}.
\tag{12}
\]

All primary saddle sets used below are compact subsets of \((0,z_b]\); vacuum saddles stay in their compact brackets. The horizontal \(\tau\) contours have \(t>1/2\) and stay in the upper \(z\) half-plane. Their only possible preimage of the hypergeometric singular argument one would be \(z=1/2\), which is absent: the primary heights exceed \(t(z_b)>1\), while vacuum heights lie strictly between \(1/2\) and one, away from one. Moreover \(1/[4z(1-z)]\) maps the upper \(z\) half-plane to the principal slit plane: when it is real in the interior, \(\operatorname{Re}z=1/2\), and its value belongs to \((0,1)\). Thus no unproved sheet continuation is involved.

The real integrals do not require a Barnes estimate at physical \(z=1/2\). Covariance evaluates their base \(R\) kernel at a negative real argument. Uniformly on \(z_0\le z<1\), where \(z_0>0\) is fixed,

\[
|Q_{ik}(z)|\le C X_{d_{ik}}b_i(z)z^{-2-k}(1-z)^{\alpha_ic+2k}.
\tag{13}
\]

Uniformly on \(0<z\le z_0<1\),

\[
|Q_{ik}(1-z)|\le C X_{d_{ik}}b_i(z)z^{\alpha_ic+2k}(1-z)^{-2-k}.
\tag{14}
\]

Indeed the transformed arguments are \(Tz\le Tz_0<0\) and \(T(1-z)\le T(1-z_0)<0\), respectively. Their hypergeometric arguments range over fixed negative compact intervals including zero. The explicit rational factors in (11) have weighted bound \(O(u^{-2})\) as \(u\to-\infty\), uniformly in large \(d\). This proves (13)–(14) even at their open endpoints. The small factors \(256^{-k}\) are absorbed in \(C\). No bound with hypergeometric argument tending to infinity is used.

The character's nonexponential factor is \(h_0(z)=\prod_{n\ge1}(1-q^n)^{-2}\). It is bounded on every real segment \(0<z\le z_0<1\). On the first real integral the eta transformation gives \(h_0(z)=O((1-z)^{-1/6})\) as \(z\uparrow1\), while its exponent \(\Phi^+=\Psi+\alpha\log(1-z)=\tfrac16\log(1-z)+O(1)\), uniformly for bounded \(\mu\) and the compact strength boxes. Thus \(e^{2\Phi^+}h_0\) is uniformly integrable there. Whenever (7) makes \(\Phi^+\) decreasing, factor \(e^{c\Phi^+}=e^{(c-2)\Phi^+}e^{2\Phi^+}\), bound the first factor by its value at \(z_0\), and integrate the second. This proves an upper bound \(CX_d e^{c\Phi^+(z_0)}\) for all sufficiently large \(c\), with no uncontrolled endpoint remainder. The remaining powers in (13) are bounded or improve the endpoint. The corresponding second real integral uses bounded \(h_0\) and (14) directly.

## Low primary and complete vacuum

Fix \(h>0\). For every actual strength vector and \(\mu\in[\mu_*,r_i-h]\), there is a unique primary saddle in \((0,z_b)\), varying continuously and contained in a common compact subinterval bounded away from zero.

This assertion is stronger than a list of selected stationary roots and follows from (6). In the variable \(t\), let \(\phi(t)=\Psi_{\mu,\nu}(z(t))\). Cauchy–Riemann and the second derivative of (6) at \(x=0\) give \(\phi''(t)>0\). But (5) gives \(\phi''(t)=2\pi M_\nu'(z)/t'(z)\), and \(t'(z)<0\); hence \(M_\nu'(z)<0\) throughout \((0,z_b]\). The cusp expansion gives \(M_\nu(0+)=r_i\), while the certified endpoint has \(M_\nu(z_b)<\mu_*\). Existence, uniqueness, and compactness now follow uniformly in the compact boxes.

At this saddle, (9), monotonicity of \(s/[4(s+2)]\) on \((0,1/2)\), and (12) give strictly positive leading endpoint amplitude. The real part of the arc integral is an ordinary one-sided Gaussian saddle: \(dz/dx\) is positive imaginary at \(x=0\), so its leading sign is \(-\operatorname{Im}R\). Its size is bounded below by \(C X_d c^{-1/2}e^{c\Psi(z_\mu)}\), uniformly on the stated compact parameter set. The tails of the arc are exponentially smaller by (6), and the uniform kernel remainder is smaller by a power of \(c\). These conclusions follow by Taylor expansion in a fixed neighborhood of zero, a uniform Gaussian bound there, and (6) on its complement.

The first real piece is nonnegative by imported \(Q\) positivity and the complementary prefactor. The negative second real piece is exponentially smaller: (8) makes its phase \(\Psi+\alpha\log z\) increasing when \(\mu\ge\mu_*>1/12\), and at its upper endpoint it is \(\Psi(z_\mu)+\alpha\log z_\mu<\Psi(z_\mu)\). Equation (14) controls its full open endpoint. Thus each \(\omega_{ik}\), and hence \(\Omega_i\), is strictly positive on the whole low-primary interval for sufficiently large real \(c\).

At the vacuum root, (10) and (12) likewise give positive saddle amplitude. The exact multiplier \((1-q)^2\) is positive at the saddle and analytic nearby. Its full contour has the same damping estimate. The negative real vacuum piece has exponent below \(0.061\), strictly below the saddle's \(0.082\); the first real piece is nonnegative after combining the three vacuum characters only if its phase coefficient is treated carefully, so it is safer to bound its absolute value. Equation (7) and \(\mu=0\) make its exponent decrease from the saddle endpoint, and the extra \(\alpha\log(1-v_i)<0\) supplies a strict gap. Therefore each complete vacuum action \(\Omega_i(F_0-2F_1+F_2)\) is positive for sufficiently large real \(c\).

## Endpoint layer and high primary

For \(\mu>r_i+(k+1)/(2c)\), the exact real-integral formula is

\[
\omega_{ik}(F_{\mu c})=[1+(-1)^k\cos(2\pi(\mu c-c/8))]I_{ik}(\mu c),\qquad I_{ik}>0.
\]

Consequently, above both convergence thresholds,

\[
\Omega_i\ge2\min(I_{i0},I_{i1})>0.
\tag{15}
\]

This is uniform over the unbounded dimension half-line and removes common zeros. It relies on global \(Q\) positivity, not merely its compact asymptotics.

Let \(E(N)=-(1+8N)\log2\). The exact cusp expansion of (4) is

\[
\Psi_{\mu,\nu}(z)=E(N)+2(\mu-r_\nu)\log(z/16)+O(z),\qquad z\downarrow0,
\tag{16}
\]

uniformly in the compact strength boxes and a bounded \(\mu\) interval. Given \(\epsilon>0\), choose a small fixed \(z_\epsilon\) so that \(|\Psi_{r_\nu,\nu}(z_\epsilon)-E(N)|<\epsilon\), then choose a fixed \(h>0\) small enough that the layers \(|\mu-r_i|\le h\) are disjoint, \(h<z_\epsilon/192\), and the extra term in (16) is less than \(\epsilon\) there. These choices precede the limit in \(c\).

Use the finite formula on the fixed contour through \(z_\epsilon\). Its arc is bounded by a fixed polynomial times \(e^{c(E_i+2\epsilon)}\) using (6) and the compact kernel bound. The first real phase is decreasing by (7), since \(M^+\ge r_i+z_\epsilon/96>r_i+h\); the second is increasing by (8). Equations (13)–(14), with a possible arbitrarily small exponential tolerance for integrable endpoint prefactors, therefore prove

\[
|\Omega_i(F_{\mu c})|\le C_\epsilon\operatorname{poly}(c)e^{c(E_i+3\epsilon)}
\qquad(|\mu-r_i|\le h).
\tag{17}
\]

For an upward donor \(i\to j\) with \(r_j>r_i\), the preceding low-primary saddle estimate at \(\mu=r_i\) gives rate \(\Psi_{r_i,\nu_j}(z_{ji})\). For the downward donor \(3\to1\), use the fixed rational real probe stored in the scalar certificate. A small fixed interval about that probe, (11) and covariance, and (15) give lower rate arbitrarily close to

\[
\Psi_{r_3,\nu_1}(z_H)+\alpha_1\log(1-z_H).
\]

The leading real \(Q\) amplitude at a fixed probe is strictly positive: for \(u=Tz_H<0\), the numerator in (11) is \(-(1-4\gamma)u(u-1)-8\gamma<0\), with the covariance and branch signs giving positive \(Q\). Both channel factors are handled by (15); no lower bound on either trigonometric factor separately is needed.

The executed full-box rate checks give the three weighted donor margins

\[
\begin{aligned}
w_2+\Psi_{r_1,\nu_2}(z_{21})-E_1-w_1>1.8\cdot10^{-7},\\
&w_3+\Psi_{r_2,\nu_3}(z_{32})-E_2-w_2>1.8\cdot10^{-7},\\
&w_1+\Psi_{r_3,\nu_1}(z_H)+\alpha_1\log(1-z_H)-E_3-w_3>1.8\cdot10^{-7}.
\end{aligned}
\tag{18}
\]

Choose \(\epsilon\) smaller than this margin by a fixed factor, then shrink \(h\) to preserve the strict margins throughout each layer. In layer \(i\), the selected donor dominates the absolute uncertain contribution (17), while the third family is nonnegative by its low or high interval. Outside all three layers every family is nonnegative, with strict positivity available. The bounded polynomial factors are absorbed by these strict exponential margins. Thus (2) is positive for every real \(\Delta\ge\mu_*c\), for one sufficiently large real-charge threshold independent of \(\Delta\) and of the spectrum. Its complete vacuum action is also positive.

## Crossing and transfer

Fixed-charge swapping now yields

\[
0=\mathcal A_c(F_{\rm vac})+\sum_\alpha d_\alpha\mathcal A_c(F_{\Delta_\alpha})>0
\]

if the gap is at least \(\mu_*c\). This proves (1), retaining the published HMR positive-kernel theorem stated at the beginning. Independent integration review accepted the new analytic steps and checked the scope and strict interpolation of that imported input. Neither discreteness nor integrality strengthens the argument; the target class is a subset of the thermal class used here.

Since \(c=12a+1\) and \(\Delta_1=(1+\kappa)a\), any fixed \(\kappa>12\mu_*-1\) contradicts (1) for all sufficiently large \(a\). Hence the transferred necessary bound is

\[
\kappa_*\le12\mu_*-1=0.402044.
\]

The additive \(\mu_*\) in \(\mu_*(12a+1)\) prevents this argument from excluding exact equality \(\kappa=0.402044\). It gives no endpoint construction and no lower-bound improvement.

## Provenance and limitation

The upstream reports and helper programs are pinned to `cab0bd30072d431e98c73019602580531cd4713a`; [the source manifest](source/manifest.json) records hashes and retrieval method. Their internal relative links refer to the original upstream repository and are not a promise that every historical document was copied here. Archived source contents are unchanged. Fresh certificates and analytic proofs are independently authored in the present audit directory, with distinct scope and review records.

No numerical sufficient \(C_*\) has been computed. The proof requires an existential common threshold after fixing all compact contours and layer widths. Establishing that threshold's existence is essential; estimating its practical magnitude is a separate task.
