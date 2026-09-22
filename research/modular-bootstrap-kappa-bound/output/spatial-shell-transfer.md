# Spatial transfer for a prescribed shell output

Date: 2026-09-23. This note gives a direct relative-output certificate for the actual source plus a signed shell output. It does not add thermal or angular moments and does not require the total compact energy to fit the sufficient observation budget.

There are two proved reductions. At the benchmark, every reserve-bounded shell output already has an exponentially small relative response on \(E\ge9a/4\), using the inherited inverse norm and the much larger vacuum weight there. On the remaining finite observation region, a finite Taylor observation operator and the certified compact inverse give a direct signed-field certificate, with an explicit uniform error. The unresolved quantity is the maximum of this particular finite field divided by the local reserve, rather than a total-energy norm.

No value of that finite maximum is computed here. The result supplies a concrete test of the existing source and shell candidates; it does not prove a new feasible \(\kappa\), certify the actual threshold, or complete a spectrum.

## Object

Fix \(0<\kappa<\beta<\gamma<1\), let
\[
b=\kappa a,\quad B=\beta a,\quad C=\gamma a,\quad D=2C,
\]
\[
L=\Omega_B,\qquad A=\Omega_C\setminus\Omega_B,\qquad X=\Omega_C^c.
\]
For the finite inequalities assume \(a\ge100\) and \(b\ge2\); then \(D>2b\ge4\), so all inherited band bounds apply. These conditions hold eventually for every fixed geometry above.

The source is the actual vacuum-only ordinary deletion
\[
n=-\mathbf1_{0<E\le b}q_a^{\mathrm{vac}}.
\]
Let \(r\) be a real shell numerator satisfying \(|r|\le\varepsilon H_a\), with fixed \(\varepsilon\), and write
\[
f=(n,r),\qquad \sigma=P_C^{-1}f,\qquad
\mathcal F_f(z)=(\mathcal R\sigma)_J(E),\quad z=(E,J)\in X.
\tag{1}
\]
The complete exterior numerator in (1) is the response of this compact seed. Any added ordinary source, anchor output, or prescribed ordinary output must be included in f or added explicitly to the observed field. Atomic markers require their separate ordinary-measure completion; they are not inserted as Hilbert vectors in f.

Use
\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
e^{2\pi\sqrt a\,\mathcal S(E,J)},\qquad
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J}.
\]
The canonical positive compression, ordinary threshold domain, real kernel bound and analytic Taylor bound are those of [operator compression](operator-compression.md). The asymptotic inverse norm used only in the far-region corollary is from [inverse-rate.md](inverse-rate.md).

The objective is the actual spatial norm
\[
\|\mathcal F_f/H_a\|_{L^\infty(X)}.
\]
It is not replaced by the norm of f, the energy of \(\sigma\), or the minimum exterior action times a global correction coefficient. This distinction places the certificate outside the global-energy class excluded by [protection geometry](protection-geometry.md).

## Exact signed observation

For each exterior point z, let \(k_z\in\mathcal H_C\) be the compact kernel column,
\[
k_z(E',J')=\mathcal R_{J,J'}(E,E').
\]
Set \(p_z=P_C^{-1}k_z\). Selfadjointness gives the exact observation identity
\[
\boxed{\mathcal F_f(z)=\langle p_z,f\rangle
=a_z+\langle t_z,r\rangle,\qquad
a_z=\langle(p_z)_L,n\rangle,\quad t_z=(p_z)_A.}
\tag{2}
\]
The source and shell contributions are added before any absolute value.

The column is a legitimate Hilbert vector even at an output spin opening. The compact-input version of (GI5) in the [global inverse constants](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md) gives, for every physical output energy E,
\[
\boxed{\|k_z\|_{\mathcal H_C}\le A_D\sqrt E,\qquad
A_D=\sqrt3K_0D(1+\log D),\quad K_0=345895983.}
\tag{3}
\]
Only the input energies must be at most D in this estimate. Squaring the kernel bound and using \(\int_{\Omega_C}E'\,d\omega\le3D^2\) proves (3). The scalar input vanishing is retained, and nonzero-spin edges are interpreted by numerator continuity.

For the low-shell blocks
\[
P_C=\begin{pmatrix}P_B&K\\K^*&D_A\end{pmatrix},\quad
S=D_A-K^*P_B^{-1}K,\quad
w=P_B^{-1}n,\quad g=K^*w,
\]
one can equivalently compute
\[
h_z=(k_z)_A-K^*P_B^{-1}(k_z)_L,\qquad t_z=S^{-1}h_z,
\]
\[
\boxed{\mathcal F_f(z)=
\langle(k_z)_L,w\rangle+
\langle h_z,S^{-1}(r-g)\rangle.}
\tag{4}
\]
This follows by the compensated lift and keeps its low-shell coupling. The signed cancellation in (4) can be lost by separately bounding either term using the full energy.

## The extreme far region is already controlled

The source estimate and the reserve box give the explicit Hilbert bound
\[
\|f\|\le Z_a:=
1100\sqrt3\,a b^{3/2}e^{4\pi\sqrt{ab}}
+\varepsilon\epsilon_0
\frac{\sqrt{3D^2/B}}{(a+B+1)^{10}}
e^{4\pi\sqrt{aC}}.
\tag{5}
\]
For the first term use (V5), \(E\le b\), and \(\int_0^bE\,d\omega\le3b^2\). For the second use \(\mathcal S\le2\sqrt C\), \(E>B\) on A, and \(\omega(A)\le3D^2/B\). In particular the scalar reference measure at zero is never treated as finite.

Choose a fixed \(\Lambda>2\gamma\), put \(D_o=\Lambda a\), and assume
\[
\pi a\sqrt{2\Lambda}\ge\frac{21}{2}.
\tag{6}
\]
Since \(\mathcal S(E,J)\ge\sqrt{2E}\), equations (1) and (3) imply
\[
\frac{|\mathcal F_f(E,J)|}{H_{a,J}(E)}
\le\frac{A_D}{\epsilon_0}\|P_C^{-1}\|Z_a
\sqrt E(a+E+1)^{10}e^{-2\pi\sqrt{2aE}}.
\]
The last scalar factor decreases for \(E\ge D_o\): its logarithmic derivative multiplied by E is
\[
\frac12+\frac{10E}{a+E+1}-\pi\sqrt{2aE}
\le\frac{21}{2}-\pi\sqrt{2aE}\le0.
\]
Therefore
\[
\boxed{
\sup_{\substack{z\in X\\E\ge D_o}}
\frac{|\mathcal F_f(z)|}{H_a(z)}
\le\mathcal T_a:=
\frac{A_D}{\epsilon_0}\|P_C^{-1}\|Z_a
\sqrt{D_o}(a+D_o+1)^{10}
e^{-4\pi a\sqrt{\Lambda/2}}.}
\tag{7}
\]

For a finite certificate one may replace the inverse norm in (7) by \(m^{-1}\), with the proved finite \(m=e^{-51000D}\), or by any sharper validated finite bound. The sharp asymptotic inverse theorem instead gives
\[
\limsup a^{-1}\log\mathcal T_a
\le4\pi\left(\sqrt\gamma+2\gamma-\sqrt{\Lambda/2}\right).
\tag{8}
\]
The inverse estimate has an \(o(a)\) remainder; a polynomial remainder is not asserted. The strict inequality
\[
\Lambda>2(\sqrt\gamma+2\gamma)^2
\tag{9}
\]
absorbs that remainder. The result is uniform over the entire fixed reserve box. It also holds for subexponentially growing \(\varepsilon\).

At \(\gamma=1/4\), take \(\Lambda=9/4\). Then
\[
\boxed{\limsup a^{-1}\log\mathcal T_a
\le4\pi\left(1-\frac3{2\sqrt2}\right)<0.}
\tag{10}
\]
Thus the relative far-output problem at the benchmark reduces to
\[
Y_a=X\cap\{E\le9a/4\}.
\]
Large energy alone does not obstruct this far-region estimate. The remaining difficulty is the actual signed field on \(Y_a\), where the reserve is weaker.

## Finite observation certificate

This section gives a direct finite expression for that remaining field. Retain any certified finite coercivity constant \(m>0\). Let \(\widetilde P_N^{-1}\) be the selfadjoint inverse proxy in the operator-compression theorem, with
\[
\|\widetilde P_N^{-1}\|\le(m-\tau_N)^{-1},\quad
\|P_C^{-1}-\widetilde P_N^{-1}\|
\le e_N=\frac{\tau_N}{m(m-\tau_N)},\quad \tau_N<m.
\tag{11}
\]

For output rows \(|J|\le D_o\), apply the same analytic row theorem on the larger rectangular band of energy \(D_o\), extending inputs supported in \(\Omega_C\) by zero. Taylor truncation at degree M in \(s=\sqrt{E/D_o}\), with the scalar factor s restored, produces kernel columns \(k_z^{[M]}\) such that
\[
\boxed{\sup_{z\in Y_a}\|k_z-k_z^{[M]}\|
\le\delta_M^{\rm out}:=
\frac{e^{12700D_o}1000^{-M}}{999}.}
\tag{12}
\]
This is a norm estimate for each observation row, obtained by applying the analytic bound to every unit input. It is not an estimate for one particular source response.

Define the finite signed field
\[
\boxed{\mathcal F_{N,M}^{\rm fin}(z)
=\langle k_z^{[M]},\widetilde P_N^{-1}(n,r)\rangle.}
\tag{13}
\]
For each spin row this is a polynomial in s, with the extra factor s on the scalar row. Its coefficients contain the signed source and shell contributions together. No energy norm is evaluated in (13).

The smallest reserve on the observation region has the lower bound
\[
H_{\min,a}:=
\frac{\epsilon_0}{(a+D_o+1)^{10}}e^{4\pi\sqrt{aC}}
\le H_a(z),\qquad z\in Y_a.
\]
Add and subtract \(\langle k_z,\widetilde P_N^{-1}f\rangle\), and use (3), (11), and (12). This gives the explicit uniform error
\[
\boxed{
\sup_{Y_a}\frac{|\mathcal F_f-\mathcal F_{N,M}^{\rm fin}|}{H_a}
\le\mathcal E_{N,M}:=
\frac{Z_a}{H_{\min,a}}
\left(A_D\sqrt{D_o}\,e_N+
\frac{\delta_M^{\rm out}}{m-\tau_N}\right).}
\tag{14}
\]

Consequently the desired complete spatial certificate is
\[
\boxed{
\|\mathcal F_f/H_a\|_{L^\infty(X)}
\le
\max\left\{
\sup_{z\in Y_a}\frac{|\mathcal F_{N,M}^{\rm fin}(z)|}{H_a(z)}
+\mathcal E_{N,M},\
\mathcal T_a
\right\}.}
\tag{15}
\]
Every term has its finite direction specified. In particular a large total energy does not enter the right side as an obligatory multiplicative coefficient of the observed finite field.

For the degree statement choose the canonical \(m=e^{-51000D}\), or a sharper validated lower bound. For any prescribed fixed exponential tolerance, degrees \(N,M=O(a)\) then make \(\mathcal E_{N,M}\) that small. Indeed \(\log m^{-1}=O(a)\), \(\log Z_a=O(a)\), and both Taylor bounds decay geometrically in their degree. The inherited constants are large; this is a finiteness and accuracy statement, not an efficient implementation claim.

The finite observed field has at most
\[
(2\lfloor D_o\rfloor+1)(M+1)=O(a^2)
\]
coefficients. For each row, its physical observation interval is explicit: if \(|J|\le2C\), its lower endpoint is \(C+J^2/(4C)\); if \(|J|>2C\), it is \(|J|\). The upper endpoint is \(D_o\). Endpoints with zero interval length may be omitted. Maximization in (15) is therefore a finite collection of one-dimensional compact-interval problems for a polynomial divided by a known positive elementary weight. Rigorous coefficient enclosures and interval bounds can certify any strict margin, including endpoint values. A few sampled values without an interval remainder do not suffice.

Computing these coefficients still requires the canonical kernel and the continuous coefficient integrals, including the continued central constants. The present theorem does not supply a missing kernel evaluator or claim that these coefficients have been evaluated.

## Use of the existing mixed match

Let \(\Phi_1,\ldots,\Phi_p\) be the already chosen mixed null rows in [mixed-energy-transfer.md](mixed-energy-transfer.md), with
\[
\langle\Phi_i,(n,r)\rangle=0.
\]
No additional moments are introduced. For every observation point and every coefficient vector \(\alpha\), equation (2) gives
\[
\mathcal F_f(z)
=\langle(p_z)_L-\Phi_L\alpha,n\rangle
+\langle(p_z)_A-\Phi_A\alpha,r\rangle.
\]
Hence
\[
\boxed{
\frac{|\mathcal F_f(z)|}{H_a(z)}
\le
\inf_{\alpha\in\mathbb R^p}
\frac{
|\langle(p_z)_L-\Phi_L\alpha,n\rangle|
+\varepsilon\int_AH_a|(p_z)_A-\Phi_A\alpha|\,d\omega
}{H_a(z)}.}
\tag{16}
\]
This is a source-specific, spatial approximation problem. The first term preserves the actual signed source pairing. The second asks for weighted shell approximation of one observation row, not approximation of every Taylor direction in the whole compact Hilbert space.

Thus the polynomial whole-range obstruction in the mixed-energy note does not invalidate (16). It also does not prove that (16) is small. The concrete unexplored quantity is the family of observation rows \(P_C^{-1}k_z\), with their local reserve weights, or equivalently the finite field (13). Counting modes or substituting the weighted shell cost Gram matrix for these observation data would not evaluate it.

For the already proved mixed fit \(N=K_{\mathrm{ang}}=\lfloor a/256\rfloor\), the mixed-energy note, equation (17), supplies the stronger actual-input estimate
\[
\limsup a^{-1}\log\|f\|
\le z_*=4\pi\sqrt{21/100}-9/64<2\pi.
\]
At \(C=a/4\), use this bound in (7) instead of the larger full-box \(Z_a\). Then \(\Lambda=2\) already gives
\[
\boxed{\limsup a^{-1}\log
\sup_{\substack{z\in X\\E\ge2a}}
|\mathcal F_f(z)/H_a(z)|
\le z_*-2\pi<0.}
\tag{16a}
\]
Thus a concrete candidate for the existing mixed construction is the signed field (13) on \(X\cap\{E\le2a\}\), retaining that same moment family. A valid finite bound on its actual \(\|f\|\) may likewise replace \(Z_a\) in (14). No additional moment matching is used in this specialization.

The same far-region conclusion holds for the [complete containing-space fit](ambient-moment-cost.md), including its [scalar rank correction](scalar-rank-correction.md). More generally, suppose the shell output is supported in \(E\le ua\), with \(\kappa<u<1/4\), and put \(W_a=\|r/H_a\|_\infty\). Its shell support still has \(E>B=\beta a\). The cumulative reference-measure bound gives

\[
\omega(\operatorname{supp}r)\le\frac1B\int_0^{ua}E\,d\omega
\le\frac{3u^2a}{\beta},\qquad
\|r\|\le\frac{\epsilon_0W_a}{(a+B+1)^{10}}
\sqrt{\frac{3u^2a}{\beta}}e^{4\pi\sqrt u\,a}.
\tag{16b}
\]

The lower support bound is necessary here because the scalar reference mass near zero is infinite. For the containing-space fit with its rank correction, \(u=21/100\) and the total relative-cost rate is below \(-3/80\). Combining (16b) with the actual-source norm bound in (4) gives

\[
\limsup a^{-1}\log\|f\|\le z_+=4\pi\sqrt{21/100}-3/80<2\pi,
\qquad
\limsup a^{-1}\log\sup_{\substack{z\in X\\E\ge2a}}
|\mathcal F_f(z)/H_a(z)|\le z_+-2\pi<0.
\tag{16c}
\]

Indeed the full \(\Omega_C\) inverse contributes rate \(2\pi\), and the observation weight at \(E=2a\) contributes \(-4\pi\). No inverse cutoff is changed. Even without moment matching, any shell output with this support and subexponential \(W_a\) has far-region rate at most \(4\pi\sqrt u-2\pi<0\). These statements retain the vacuum-only source convention; an additional source must be included in \(\|f\|\). They do not impose a threshold condition or control the remaining finite observation region.

## Simultaneous cancellation and threshold

Pointwise cancellation capacities cannot be optimized independently for different observers, since the same shell output r must serve them all. This has an exact criterion without a global-energy constraint.

Let \(u_A\) be the true shell threshold row from the ordinary-domain construction and
\[
d=s-\langle u_C|_L,n\rangle.
\]
For example, \(s=6\) is the direct MWK threshold target. On the finite shell, \(u_A\) is Hilbert. The shell box, threshold equation, and observation bound
\[
|r|\le\varepsilon H_a,\qquad
\langle u_A,r\rangle=d,\qquad
|\mathcal F_f(z)|\le\delta H_a(z)\quad(z\in Y_a)
\]
are feasible if and only if, for every finite set of observer points, real coefficients \(\lambda_z\), and real \(\xi\),
\[
\boxed{
\left|\sum_z\lambda_z a_z-\xi d\right|
\le
\varepsilon\int_AH_a\left|\sum_z\lambda_z t_z+\xi u_A\right|d\omega
+\delta\sum_z|\lambda_z|H_a(z).}
\tag{17}
\]
For a finite observer set this is separation of the compact convex image of the shell box plus the observation-error box. For all observer points, the shell box is weakly compact in \(\mathcal H_A\), every displayed constraint is weakly closed, and the finite intersection property proves sufficiency. There is no assertion that a fixed sampled set replaces the continuum. Previously prescribed shell moments can be included as additional exact linear coordinates in this same separation argument.

For two observations alone, every admissible r satisfies the useful necessary inequality
\[
\max_{i=1,2}\frac{|\mathcal F_f(z_i)|}{H_a(z_i)}
\ge
\frac{
\left(|a_{z_1}-c a_{z_2}|
-\varepsilon\int_AH_a|t_{z_1}-c t_{z_2}|d\omega\right)_+
}{
H_a(z_1)+|c|H_a(z_2)
}\quad(c\in\mathbb R).
\tag{18}
\]
If the two shell observation rows are proportional but their source responses are not, their difference is exactly invariant under shell output changes. Near proportionality gives the stated quantitative obstruction. This explains why separate successful one-point cancellations are not a spatial certificate.

## Conclusion and scope

The proved spatial reduction is (15), with the benchmark extreme-far exponent (10). It tests the actual source plus signed shell field on a finite observation region, and preserves cancellations that disappear under full-energy Cauchy–Schwarz. Equation (16) links this same test to the existing mixed match, while (17) keeps the genuine threshold and the requirement of simultaneous observations.

The outstanding work is to bound or evaluate the finite observed field, with the real source and true threshold retained. Neither the scalar nor finite-spin energy obstruction settles that field, because both only exclude the stated sufficient global-energy budget. Conversely, the present reduction supplies no small value for it. Even a successful continuous spatial certificate must still satisfy the source/anchor convention and the complete positive-integer spectral completion required by [the problem statement](../input/statement.md) and [relative duality](relative-duality.md).


## Review

The complete note was reviewed by the root agent. Two independent focused reviews passed: one checked the actual-source and shell norm bound, the unbounded-output column estimate, the far-region exponent, and the finite observation error through (15); the other checked the observation dual, threshold signs, mixed-row inequality, and simultaneous-observation criterion through (18). Their finite-scale and inverse-complexity qualifications are incorporated above: the finite formulas assume \(a\ge100\) and \(b\ge2\), and the linear-degree claim uses the canonical coercivity bound or a sharper one. The added specialization (16a) uses the already proved mixed-input norm bound. A further independent review checked (16b)–(16c), including the lower support bound, cumulative measure, unchanged full inverse cutoff and applicability to the containing-space rank correction. This review establishes the displayed reductions, not a computed value of the finite spatial maximum.
