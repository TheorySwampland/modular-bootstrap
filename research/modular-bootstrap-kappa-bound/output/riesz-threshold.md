# Riesz output and exact threshold cost

Date: 2026-09-22. This note studies the actual threshold of the explicit scalar Riesz output in [physical-cost-gram.md](physical-cost-gram.md), equations (34)–(41). The main new result is a quantitative threshold-energy obstruction for every subsequent output whose ordinary energy pushforward vanishes. It also gives an explicit finite integral diagnostic for the Riesz output, without computing the full threshold row.

The input is the canonical symmetric completion, positive compression, and all-spin kernel estimate used in [inverse-rate.md](inverse-rate.md), together with the ordinary threshold domain in [operator-compression.md](operator-compression.md). The conclusions concern compact Hilbert repair seeds and their actual thresholds. They do not prove a new feasible \(\kappa\), a successful threshold correction, or a complete spectrum.

## Value-one thermal window

Fix \(C\ge2\). Use the order-\(\nu\) compact window from the inverse theorem, with \(\nu=32\):

\[
\lambda=4\pi C,\qquad
f_{\nu,C}(E)=\mathbf1_{0\le E\le C}
(1-E/C)^{\nu/2}I_\nu(\lambda\sqrt{1-E/C}),
\]

\[
d_\nu=I_\nu(\lambda)-I_{\nu+1}(\lambda),\qquad
w_C(E)=\frac{f_{\nu,C}(E)-(Hf_{\nu,C})(E)}{d_\nu}.
\tag{1}
\]

Here \(H\) is the auxiliary thermal Hankel involution, not a block of the canonical kernel. Its normalization is exactly that of the inverse theorem. The positive number \(d_\nu\) may be enclosed directly at a finite \(C\). This window satisfies

\[
Hw_C=-w_C,\qquad w_C(0)=1.
\tag{2}
\]

The adjacent-window moment basis consists of differences of these normalized windows. Retaining the individual window in (1) retains the scalar threshold term in the modular thermal identity.

For a finite odd Laguerre combination \(w\), the exact thermal modular identity is

\[
w(E,J)+(\mathcal Rw)(E,J)=-w(0)c_J.
\]

Indeed the positive-energy spectral contribution gives the odd Laguerre coefficients, the threshold contributes the same coefficient in each odd order, and a constant reduced modular term contributes only even coefficients. The weighted Laguerre closure proof of the inverse theorem also applies when \(w(0)\ne0\): the finite partial sums converge in the same weighted \(C^1\) norm and their values at zero converge to \(w(0)\). Absolute integration at the scalar origin uses the kernel's \(\sqrt E\) factor and does not require \(w\) to vanish there. The un-subtracted window (1) satisfies the same oscillator-domain estimate as the two terms used in that theorem. Consequently,

\[
\boxed{w_C+\mathcal Rw_C=-c.}
\tag{3}
\]

This is an ordinary column identity. Neither \(w_C\) nor \(c\) is a scalar Hilbert vector on the full band.

## Compact threshold identity

Let \(P_C=I+\mathcal R_C\) act on the full shaped band \(\Omega_C\), and put

\[
W=\mathbf1_{\Omega_C^c}w_C,\qquad
K W=\mathbf1_{\Omega_C}\mathcal R W.
\]

Write the true extended threshold row as

\[
u_C=c-P_C^{-1}h,\qquad h=\mathcal R_Cc
\]

in the ordinary-domain sense justified by the smoothed threshold row. Then \(P_Cu_C=c\), also in that sense. Adding (3) gives

\[
\boxed{u_C+w_C|_{\Omega_C}=-P_C^{-1}K W.}
\tag{4}
\]

This is an equality in the Hilbert space. More explicitly, \(c+w_C|_{\Omega_C}\) is a Hilbert vector, and (3) gives \(P_C(c+w_C|_{\Omega_C})=h-KW\). Applying the inverse only to this Hilbert identity proves (4), without applying it separately to \(c\) or \(w_C\). On the scalar row, \(u_{C,0}(E)=-1+O(\sqrt E)\), whereas \(w_C(E)=1+O(E)\), so their sum is \(O(\sqrt E)\) and is square integrable against \(dE/E\). All nonzero rows have finite reference mass. The separate smoothing operations in (4) are absolutely defined before the constants cancel.

Let \(y\) be an ordinary Hilbert numerator supported in \(\Omega_C\), and let \(\sigma=P_C^{-1}y\). Its actual threshold and total compact energy are

\[
\theta(y)=\mathfrak a(\sigma\,d\omega)=\langle u_C,y\rangle,\qquad
Q(y)=\langle y,P_C^{-1}y\rangle.
\]

Pairing (4) with \(y\) proves

\[
\boxed{\theta(y)+\langle w_C,y\rangle=-\langle K W,P_C^{-1}y\rangle.}
\tag{5}
\]

The pairing with \(u_C\) is ordinary at the scalar origin. The pairing with its right side is a genuine Hilbert pairing.

Define the exterior positive form

\[
\mathcal T_C^2=\langle W,(I+\mathcal R)W\rangle.
\tag{6}
\]

It is finite and nonnegative. To see positivity and the relevant Cauchy inequality, truncate \(W\) at finite energy, apply positive compression to the union of that region with \(\Omega_C\), and pass to the limit. The all-spin tail estimates in the inverse theorem control both the Hilbert norm and the double kernel integral absolutely. Positivity of the resulting block form yields

\[
\langle K W,P_C^{-1}K W\rangle\le\mathcal T_C^2.
\]

Thus (5) gives the exact bound

\[
\boxed{|\theta(y)+\langle w_C,y\rangle|
\le\mathcal T_C\sqrt{Q(y)}.}
\tag{7}
\]

This estimate involves total compact energy, rather than the norm of a selected shell coefficient vector.

## Spin-balanced correction

Let \(q\) be a shell output with zero ordinary energy pushforward:

\[
\sum_J q_J(E)\frac{d\omega_J}{dE}=0
\quad\text{for almost every }E.
\tag{8}
\]

Then every energy-only window pairs to zero with \(q\), including \(w_C\). Equation (7) therefore gives

\[
|\langle u_C,q\rangle|
\le\mathcal T_C\sqrt{\langle q,P_C^{-1}q\rangle}.
\tag{9}
\]

The exterior estimates for the un-subtracted window are the same as those for either individual term in [inverse-rate.md](inverse-rate.md), (22)–(25). In particular,

\[
\mathcal T_C\le \exp[-4\pi C+O(\log C)].
\]

An exact threshold change \(e\) in this correction class consequently requires

\[
\boxed{\sqrt{\langle q,P_C^{-1}q\rangle}
\ge |e|\exp[4\pi C-O(\log C)].}
\tag{10}
\]

The shell block of \(P_C^{-1}\) is the full Schur inverse, so this is exactly the correction energy appearing in the shell problem. It is a necessary cost, not an upper bound or a nonexistence theorem. At \(C=a/4\), a fixed nonzero threshold change requires root-energy rate at least \(\pi\); more generally the same conclusion holds when \(\liminf a^{-1}\log|e(a)|\ge0\). This alone is below the remote-observation allowance and does not exclude the benchmark.

## Explicit finite tail factor

The factor in (7) can be bounded using only Bessel values and the inherited real kernel constant. Put

\[
p=(\nu+1)/2,\qquad
A_\nu(C)=\frac{\lambda^{\nu+1}}{2^{\nu+1}(\nu+1)!\,d_\nu},
\qquad K_0=345895983.
\]

For \(E\ge C\), the Bessel transform formula and the elementary bounds on \(J_{\nu+1}\) give

\[
|w_C(E)|\le A_\nu(C),\qquad
|w_C(E)|\le d_\nu^{-1}(E/C-1)^{-p}.
\tag{11}
\]

Using \(N(R)=\int_0^R E\,d\mu(E)\le3R^2\), splitting at \(2C\), and summing the subsequent dyadic intervals gives

\[
\int_{\Omega_C^c}E|W|\,d\omega
\le M_1:=
12A_\nu(C)C^2+\frac{48C^2}{d_\nu(1-2^{2-p})},
\]

\[
\int_{\Omega_C^c}|W|^2\,d\omega
\le L_2:=
12C A_\nu(C)^2+\frac{24C}{d_\nu^2(1-2^{1-2p})}.
\tag{12}
\]

For example, on \([2^kC,2^{k+1}C]\), \(k\ge1\), the first integral is bounded by
\(12\,2^p C^2d_\nu^{-1}2^{(2-p)k}\); the second is bounded by
\(12\,2^{2p}Cd_\nu^{-2}2^{(1-2p)k}\). On \([C,2C]\), use respectively \(N(2C)\le12C^2\) and \(\mu([C,2C])\le12C\). These estimates handle integer spin edges through the cumulative measure, without a pointwise density bound.

For physical \(e,E\ge C\ge2\), kernel symmetry and (GI5) imply

\[
|\mathcal R_{jJ}(e,E)|
\le K_0(1+\log\min\{e,E\})\sqrt{eE}
\le K_0eE.
\]

Consequently the explicit usable factor is

\[
\boxed{\mathcal T_C\le\overline{\mathcal T}_C:=
\sqrt{L_2+K_0M_1^2}.}
\tag{13}
\]

The fixed-order asymptotic of \(d_\nu\) shows directly that this expression has logarithm at most \(-4\pi C+O(\log C)\). At finite \(C\) its polynomial prefactor is conservative and must be retained.

## Diagnostic for the Riesz output

Write \(n\) for the signed vacuum-deletion numerator. Adopt the physical moment convention

\[
b_i=-\langle v_i,n\rangle,\qquad
z=\sum_i(G^{-1}b)_i k_i,\qquad
r_{0,0}(E)=H_{a,0}(E)z(1-4E/a).
\]

Here \(v_i=w_{32+i,C}-w_{33+i,C}\), and the scalar shell and its weight are exactly those of the Riesz construction. Define

\[
c_w=-\langle w_{32,C},n\rangle,\qquad
k_w(x)=\frac{H_{a,0}(a(1-x)/4)}{1-x}w_{32,C}(a(1-x)/4),
\]

\[
\alpha_i=\int_I k_w(x)k_i(x)\,dx,\qquad
I=[4/25,1/5].
\tag{14}
\]

Then

\[
\langle w_{32,C},r_0\rangle=\alpha^{\mathsf T}G^{-1}b.
\]

For a target full threshold \(s\), the invariant residual is therefore

\[
\boxed{\mathcal D_s=s-c_w+\alpha^{\mathsf T}G^{-1}b.}
\tag{15}
\]

For every later correction \(q\) satisfying (8), if the full seed for \(y=n+r_0+q\) has threshold \(s\), equations (7) and (13) force

\[
\boxed{\sqrt{Q(n+r_0+q)}
\ge\frac{|\mathcal D_s|}{\overline{\mathcal T}_C}.}
\tag{16}
\]

Thus the missing common moment gives a necessary total-energy test for the entire class of spin-balanced threshold completions of this particular Riesz output. It does not exclude replacing that output by one with different moments outside the prescribed finite family. For direct initialization from the MWK threshold \(-6\), the desired repair threshold is \(s=6\); for a zero-threshold local repair it is \(s=0\).

The physical moment constraints only imply

\[
\langle w_{32,C},n+r_0\rangle
=\langle w_{33,C},n+r_0\rangle
=\cdots
=\langle w_{33+N,C},n+r_0\rangle.
\tag{17}
\]

They do not set this common value to \(-s\). Equation (15) measures precisely that omitted value-one thermal component.

There is a rigorous denominator-one certificate for (15). Compute \(b^{(1)}\) and \(c_w^{(1)}\) from the same exact all-spin denominator-one integrand, and enclose \(\alpha\) by the same validated shell integration as \(G\). Let \(T_a^{\rm up}\) and \(E_{N,a}^{\rm up}\) be the mass and inverse-Gram remainder bounds in the Gram note. Set

\[
K_w=\frac{I_{32}(\lambda)+I_{33}(\lambda)}{d_{32}},
\qquad
\mathcal D_s^{(1)}=s-c_w^{(1)}
+\alpha^{\mathsf T}G^{-1}b^{(1)}.
\]

The source pointwise bound gives \(|c_w-c_w^{(1)}|\le T_a^{\rm up}K_w\), while Cauchy in the \(G^{-1}\) norm gives

\[
\boxed{|\mathcal D_s-\mathcal D_s^{(1)}|
\le T_a^{\rm up}K_w+
\sqrt{\alpha^{\mathsf T}G^{-1}\alpha}\,E_{N,a}^{\rm up}.}
\tag{18}
\]

Every quantity in (13), (15), and (18) is an explicit finite integral or a Bessel value. The separate [finite residual certificate](riesz-residual.md) evaluates this diagnostic with a sharper exterior factor and validated actual-source data.

## Actual spin contrast

For completeness, the true spin contrast has more structure than an arbitrary bounded threshold row. Put

\[
M_C=\int_{\Omega_C}\mathbf1_{J=0}\sqrt E\,u_C(E,J)\,d\omega
=\mathfrak a(P_C^{-1}g_C\,d\omega),
\quad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\tag{19}
\]

The equality follows from \(u_C=c-P_C^{-1}h\), symmetry, and the ordinary identity
\(\mathfrak a(P_C^{-1}g_C\,d\omega)=\mathfrak a(g_C\,d\omega)-\langle h,P_C^{-1}g_C\rangle\).
Writing \(\mathcal R=\mathcal Q+12g\otimes g\) in \(u_C+\mathcal R_Cu_C=c\) gives

\[
\boxed{u_{C,1}(E)-u_{C,0}(E)
=3-\bigl[(\mathcal Q_Cu_C)_1-(\mathcal Q_Cu_C)_0\bigr](E)
+12M_C\sqrt E.}
\tag{20}
\]

The bracket is entire in \(E\), by the inherited kernel series and its normally convergent ordinary/Hilbert integrals. Hence \(M_C\ne0\) would force a nonzero contrast on every common physical interval: an entire function of \(E\) cannot cancel a nonzero \(\sqrt E\) term on such an interval. Spin reflection of the kernel, region, and threshold data also gives \(u_{C,1}=u_{C,-1}\) exactly.

However, the available nonvanishing arguments for a rectangular-cutoff constant-response denominator do not establish \(M_C\ne0\) at a prescribed shaped cutoff. In particular the shaped nonzero-spin rapidity length is \(\log(2C/|J|)\), so its continuation at \(C=0\) differs from the rectangular \(\operatorname{arcosh}(C/|J|)\) argument. No unproved transfer of that nonvanishing or of its quantitative bounds is used here.

On a common physical shell interval, a parity-symmetric paired correction can be written

\[
q_0(E)=-Em(E),\qquad
q_{\pm1}(E)=\tfrac12\sqrt{E^2-1}\,m(E).
\]

Let

\[
W_{01}(E)=\min\left\{\frac{H_0(E)}E,
\frac{2H_1(E)}{\sqrt{E^2-1}}\right\},\qquad
\Delta u(E)=u_1(E)-u_0(E).
\]

Then the exact unit-relative-norm threshold capacity is

\[
\mathcal C_{01}=\int W_{01}|\Delta u|\,dE.
\]

If it is positive, choosing \(m=eW_{01}\operatorname{sgn}(\Delta u)/\mathcal C_{01}\) realizes threshold change \(e\) and preserves every energy-only moment. Its relative cost is \(|e|/\mathcal C_{01}\). Its actual Schur energy has the explicit upper estimate

\[
\sqrt{\langle q,P_C^{-1}q\rangle}
\le\frac{|e|}{\mathcal C_{01}}\sqrt{\|P_C^{-1}\|}
\left[\int\left(E+\tfrac12\sqrt{E^2-1}\right)W_{01}(E)^2\,dE\right]^{1/2}.
\tag{21}
\]

This follows by computing the exact Hilbert norm of the three rows before applying the inverse bound. Equation (10) supplies the complementary necessary lower estimate. The missing estimate is a useful lower bound for the actual \(\mathcal C_{01}\), together with enough cancellation in the inverse response to improve the coarse upper bound (21). Neither the direct coefficient difference \(3\) nor analyticity alone supplies that lower bound.

## Review status

An independent derivation checked the value-one thermal identity, cancellation of the scalar non-Hilbert constants, the positive-form argument, the exact rank-term contrast, and the shaped-cutoff nonvanishing caveat. The combined finite residual diagnostic and explicit constants passed the separate review in [riesz-diagnostic-review.md](../work/riesz-diagnostic-review.md).
