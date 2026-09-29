# Completing an angular separator with the thermal tail

Date: 2026-09-29. This gives an exact sufficient condition for turning a finite odd-spin-window separator into a full-support certificate. It does not claim that the condition has been attained. The thermal input is the [audited HMR functional](../upper-bound-audit/REPORT.md), including its explicitly retained published positive-real-kernel premise. Write \(A=(c-1)/24\), \(E=\Delta-2A\), and \(\mu_*=116837/10^6\).

## A slower lower tail

Fix a real charge beyond the sufficiently-large threshold in that audit. Let

\[
H_A(E)=\mathcal A_c(F_{E+2A}),\qquad
h_A=\mu_*c-2A=0.804088A+0.116837.
\]

The exact crossing identity has the orientation

\[
\sum_\alpha d_\alpha H_A(E_\alpha)=K_H(A),\qquad
K_H(A)=-\mathcal A_c(F_{\rm vac})<0,
\tag{1}
\]

and \(H_A(E)>0\) for every \(E\ge h_A\). Both the strict positivity and absolute spectral interchange are already established in the audit; its threshold is existential, and \(c\ge10^{24}\) alone is not asserted sufficient.

**Lemma.** For every fixed \(\beta>0\), there is \(C_{A,\beta}>0\) such that

\[
\boxed{H_A(E)\ge C_{A,\beta}e^{-\beta E}\qquad(E\ge h_A).}
\tag{2}
\]

**Proof.** Above a fixed finite convergence threshold, each complementary pair in the audit has the exact form

\[
\Omega_i(F_\Delta)=(1+\cos\vartheta)I_{i0}(\Delta)
+(1-\cos\vartheta)I_{i1}(\Delta),\qquad
I_{ik}(\Delta)=\int_0^1Q_{ik}(z)f_\Delta(z)\,dz>0,
\]

where \(\vartheta=2\pi(\Delta-c/8)\). In particular

\[
\Omega_i(F_\Delta)\ge2\min(I_{i0}(\Delta),I_{i1}(\Delta)).
\tag{3}
\]

Choose a closed interval \([z_-,z_+]\subset(0,1)\) sufficiently close to one that \(2\pi t(z)<\beta\) throughout it, where \(t(z)=K(1-z)/K(z)\to0\). On this fixed interval

\[
f_{E+2A}(z)=[256z(1-z)]^{-c/12}\eta(it(z))^{-2}e^{-2\pi t(z)E}.
\]

The prefactor and both transported \(Q_{ik}\) are continuous and strictly positive. Integrating on this interval gives \(I_{ik}(E+2A)\ge c_{ik}e^{-\beta E}\) with positive constants. The positive weights defining \(H_A\), together with (3), give (2) above the convergence threshold. On the remaining compact interval, strict positivity and continuity of \(H_A\) give a positive minimum of \(e^{\beta E}H_A(E)\). Taking the smaller constant proves the lemma. No uniform estimate as \(A\to\infty\), and no asymptotic formula at the real endpoint, has been used. ∎

The distinction between (2) and an exponential upper bound is useful: this thermal tail eventually dominates every fixed finite angular evaluation functional, whose absolute primary coefficient decays at some strictly positive exponential rate.

## Exact completion condition

Fix \(2\le g<h_A\), and choose an integer \(m\) with \(2m-1\ge h_A\). The [odd-window theorem](odd-null/REPORT.md) supplies a finite endpoint functional \(F\), with complete vacuum \(K_F<0\), nonnegative on every even spin and on every odd spin of magnitude at most \(2m-1\), for all allowed energies above \(g\). Add a sufficiently small positive multiple of the strictly positive anchor \(\mathcal A_{1,1}\). This preserves \(K_F<0\) and makes \(F\) strictly positive on that entire controlled set. In particular \(F\) is strictly positive on the compact full-spin band \(g\le E\le h_A\).

There are explicit constants \(C_F,\beta_F>0\) with

\[
|F(E,J)|\le C_Fe^{-\beta_FE}\quad(E\ge\max(g,|J|),\ J\in\mathbb Z).
\tag{4}
\]

For example, equations (16)–(17) of the odd-window report give such constants directly from the finite signed coefficients and angular degree. Define

\[
L(F,H)=\sup_{\substack{E\ge h_A\\J\in\mathbb Z,\ |J|\le E}}
\left(\frac{-F(E,J)}{H_A(E)}\right)_+,
\tag{5}
\]

\[
U(F,H)=\inf_{\substack{g\le E\le h_A\\J\in\mathbb Z,\ |J|\le E\\H_A(E)<0}}
\frac{F(E,J)}{-H_A(E)},
\tag{6}
\]

with the infimum of the empty set equal to \(+\infty\). Then \(0\le L<\infty\) and \(U>0\). Finiteness follows from (2) with any \(0<\beta<\beta_F\). Positivity of \(U\) follows from the positive minimum of \(F\) over the compact band and boundedness of \(H_A\); approaching a zero of \(H_A\) cannot reduce the ratio.

**Proposition.** If \(L(F,H)<U(F,H)\), choose \(L<\lambda<U\). Then

\[
F(E,J)+\lambda H_A(E)\ge0
\quad(E\ge\max(g,|J|)),\qquad
K_F+\lambda K_H<0.
\tag{7}
\]

Thus no target spectrum has gap at least \(g\) at this charge. The two identities are absolutely swappable, so summing the nonnegative primary coefficients contradicts the negative right side. The same argument gives an all-large-real-charge upper-gap exclusion if the premise \(L<U\) is established at every sufficiently large real charge with \(g=2\kappa A\). No uniform choice of \(\lambda\), degree, or endpoint locations is necessary.

For an explicit sufficient comparison, let \(m_{\rm band}>0\) be a lower bound for \(F\) on the compact band, and \(M_H\) an upper bound for \((-H_A)_+\) there. Since any negative angular coefficient must have odd \(|J|\ge2m+1\), equations (2) and (4) give

\[
L(F,H)\le\frac{C_F}{C_{A,\beta}}
e^{-(\beta_F-\beta)(2m+1)},\qquad
U(F,H)\ge\frac{m_{\rm band}}{M_H}.
\tag{8}
\]

The second bound is read as infinity when \(M_H=0\). These are global tail bounds rather than a truncated spin test. A finite computation can reduce the first supremum to a bounded domain using (8) beyond a chosen cutoff, and can then certify the remaining finitely many spin curves by interval bounds. Obtaining a favorable comparison is a separate task.

## Remaining quantitative issue

The odd-window existence theorem places no bound on the signed coefficient norm, on its minimum temperature, or on its strict band margin. Consequently it does not prove \(L<U\) or (8). The exact exponential growth of the normalized product-filter angular norm also does not settle this comparison: as \(r\downarrow0\), its rate satisfies \(c_{L(r)}\sim8r^2\log(1/r)\), whereas \(2t(r)\sim2\pi r\). The direct angular-norm loss alone can therefore be smaller than the available tail exponent near the endpoint; uncontrolled separator coefficients remain essential.

The bounded design experiment accompanying this note evaluates finite-charge, finite-node combinations to expose that coefficient issue. Such data cannot replace the global positivity, complete-vacuum sign, and all-large-real-charge conditions in (7).

## Fixed-charge high-energy scale

The exact kernel also identifies where a numerical tail search must look. Fix the charge, transported integer degrees, and mixing \(\gamma\). Write \(M_i=\sum_lm_{il}\), \(d_{ik}=c/8+3M_i+3k/2\), and use the normalization from the kernel audit,

\[
X_d=\frac{\Gamma(4d+4)}{2^{8d+5}\Gamma(d+1)^3\Gamma(d+2)}.
\]

The constant terms of the five hypergeometric series at \(z=\infty\) give

\[
R_d^\beta(z)+8\gamma dR_d^{\widetilde\alpha}(z)
=-2X_d\left(1-\frac{4\gamma d}{d+1}\right)z^{-2}(1+O(z^{-1})).
\]

The transported factor tends to \(65536^{M_i}\), and covariance yields, with \(\epsilon=1-z\),

\[
Q_{ik}(1-\epsilon)
=q_{ik}\epsilon^{c/4+2k}(1+O(\epsilon)),\quad
q_{ik}=2X_{d_{ik}}\left(1-\frac{4\gamma d_{ik}}{d_{ik}+1}\right)
65536^{M_i}256^{-k}>0.
\tag{9}
\]

All parameters are fixed in these limits. Use \(t=K(1-z)/K(z)\),

\[
\epsilon=16e^{-\pi/t}(1+O(e^{-\pi/t})),\qquad
|d\epsilon|=16\pi t^{-2}e^{-\pi/t}(1+O(e^{-\pi/t}))\,dt,
\]

and \(\eta(it)^{-2}=t e^{\pi/(6t)}(1+O(e^{-2\pi/t}))\). Equation (9) then gives the asymptotic Laplace integral

\[
I_{ik}(E+2A)\sim C_{ik}
\int_0^\infty t^{-1}
e^{-\pi(4A+2k+1)/t-2\pi Et}\,dt,
\]

\[
C_{ik}=32\pi X_{d_{ik}}
\left(1-\frac{4\gamma d_{ik}}{d_{ik}+1}\right)65536^{M_i}.
\]

Extending the small-\(t\) integral to infinity changes it by an exponentially small term relative to its saddle; the original integral away from \(z=1\) is exponentially small in \(E\) as well. On the saddle \(t\asymp E^{-1/2}\), all displayed local remainders tend to zero exponentially in \(\sqrt E\). The ordinary Gaussian saddle estimate therefore proves

\[
\boxed{I_{ik}(E+2A)\sim
C_{ik}(D_kE)^{-1/4}e^{-2\pi\sqrt{D_kE}},\qquad
D_k=8A+4k+2.}
\tag{10}
\]

The extra two in \(D_0=8A+2\) includes the integration Jacobian; replacing it by \(8A\) would be incorrect at fixed charge. Complementary channels must also be retained. Their shared phase is \(\vartheta=2\pi(E-A-1/8)\). Along

\[
E\in A+5/8+\mathbb Z,
\tag{11}
\]

the entire \(k=0\) contribution vanishes exactly and the positive \(k=1\) channel has \(D_1=8A+6\).

For a negative direct angular term with rate \(t_r=\pi r/(1+r^2)\), the leading logarithmic ratio to channel \(k\) is

\[
-t_rE+2\pi\sqrt{D_kE}.
\]

Its maximum occurs at

\[
E_{r,k}=\frac{\pi^2D_k}{t_r^2},\qquad
\max(-t_rE+2\pi\sqrt{D_kE})=\frac{\pi^2D_k}{t_r}.
\tag{12}
\]

For \(A=100,r=0.1\), this energy is about \(8.2\times10^4\), well beyond a scan ending at \(100A=10^4\). Formula (12) locates a diagnostic scale; at a fixed finite energy it is not an error-certified substitute for evaluating the exact integral. Along a small-\(r\) limit at fixed charge, the saddle energies do tend to infinity, and the asymptotic (10) applies. The endpoint vacuum has dominant exponent \(8A\pi^2/t_r\), so that normalizing by this vacuum cancels only the \(8A\) part of (12). The remaining \((4k+2)\pi^2/t_r\) is a potentially large repair cost. This explains why observing an angular negative tail many orders of magnitude below its vacuum is not sufficient to deem that tail inexpensive.
