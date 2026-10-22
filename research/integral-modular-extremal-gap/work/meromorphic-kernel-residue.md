# Meromorphic HMR kernel and residue obstruction

Date: 2026-10-22. Status: an admissible meromorphic extension of the accepted contour functional, an exact oriented residue ledger, and a large-charge obstruction for one balanced inverse conjugate pair with no numerator roots. The original complementary pair has a negative primary action near its moving cusp threshold for every sufficiently large charge in the stated construction. This does not exclude separately designed crossing-evaluation corrections or sums of several meromorphic families.

The [entry](../ENTRY.md) was reread in full. No numerical producer, scan, or previous check was executed. The imported inputs are the exact HMR kernels and positive-real-kernel premise, the [uniform Barnes estimate](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md), and the endpoint estimates of the [accepted audit](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md). The archived HMR source was read to retain its exact endpoint normalization and covariance.

The companion [meromorphic-capacity-variation.md](meromorphic-capacity-variation.md) concerns a signed contact-capacity variation before the residues below are included. A favorable signed variation alone is not a physical functional certificate.

## Actual balanced pair

Put \(s=z(1-z)\),

\[
j(z)=256\frac{(1-s)^3}{s^2},\qquad Tz=\frac z{z-1}.
\tag{1}
\]

Let the accepted positive numerator multiplier have total integer multiplicity \(M_+\):

\[
b_+(z)=s^{-2M_+}
\prod_l[(j(z)-J_l)^2+B_l^2]^{m_l},
\qquad M_+=\sum_lm_l.
\tag{2}
\]

Fix a nonreal number \(A\), a positive normalization \(K_A\), and an integer \(m\ge1\). One may take \(K_A=|j(z_{\rm ref})-A|^2\) at any fixed real reference point. The balanced inverse factor is

\[
b_-(z)=s^{2m}
\left[\frac{K_A}{(j(z)-A)(j(z)-\overline A)}\right]^m.
\tag{3}
\]

For \(k=0,1\), set

\[
d_k=\frac c8+3M_+-3m+\frac{3k}{2}>0,
\qquad \lambda_k=8\gamma d_k,
\qquad 0<\gamma<\frac1{85},
\]

\[
(Q_k,R_k)=b_+b_-[256s]^{-k}
\bigl(Q_{d_k}^{\beta}+\lambda_kQ_{d_k}^{\widetilde\alpha},
R_{d_k}^{\beta}+\lambda_kR_{d_k}^{\widetilde\alpha}\bigr).
\tag{4}
\]

The exact covariance is unchanged:

\[
\boxed{
R_k(z)=-(-1)^k(1-z)^{c/4-2}Q_k(Tz).
}
\tag{5}
\]

Indeed \(j(Tz)=j(z)\) and \(s(Tz)=-s(z)/(1-z)^3\). The signed degree \(M_+-m\) in (4) cancels the resulting power of \(1-z\). Multiplication by the same real symmetric factor also preserves the boundary gluing relation

\[
Q_k(x)+Q_k(1-x)+\operatorname{Re}R_k(x+i0)=0
\qquad(0<x<1).
\tag{6}
\]

Both \(s\) and \(j\) are real on the original vertical path \(z=1/2+iy\), with \(s>0\); they are also real on \((0,1)\). Thus the inverse factor is positive there, and no nonreal pole lies on either original path. In particular \(Q_k>0\) on \((0,1)\) under the retained HMR premise.

At vertical infinity, \(j(z)\sim256z^2\), so

\[
b_-(z)\longrightarrow(K_A/65536)^m>0.
\tag{7}
\]

The bounds remain \(R_k(z)=O(|z|^{-2-2k})\) and, by (5),
\(Q_k(1-\epsilon)=O(\epsilon^{c/4+2k})\).
The [fixed-charge swapping proof](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) therefore applies with the same absolute endpoint majorants. On compact pieces of the original paths the new multiplier is bounded. This proves absolute spectral interchange at every fixed charge at which the kernel premise applies, including \(F_0-2F_1+F_2\).

The resulting functional is the actual contour functional

\[
\omega_k(F)=\int_{1/2}^1Q_k(z)F(z)\,dz
+\frac12\int_{1/2}^{1/2+i\infty}R_k(z)F(z)\,dz.
\tag{8}
\]

It annihilates the complete crossing equation by linearity and absolute swapping. No deletion of residues is part of its definition.

A bare invariant factor \([K_A/((j-A)(j-\overline A))]^m\), without \(s^{2m}\), is also admissible when one keeps the original \(d_k=c/8+3M_++3k/2\). It improves vertical decay by \(|z|^{-4m}\). The balanced and bare transports have different cusp thresholds and must not be interchanged.

## Oriented finite-contour ledger

Use the exact individual character

\[
f_\Delta(z)=[256s]^{-c/12}
\frac{e^{2\pi i\tau(z)(\Delta-(c-1)/12)}}{\eta(\tau(z))^2},
\quad F_\Delta=f_\Delta-f_\Delta(1-z),
\quad \tau(z)=i\frac{K(1-z)}{K(z)}.
\tag{9}
\]

Let \(V\) run upward from \(1/2\) to \(1/2+i\infty\). Choose a compact upper-half-plane arc \(\Gamma\) from \(z_0\in(0,1)\) to \(Tz_0<0\), avoiding every pole. Define the oriented deformation cycle by

\[
\mathscr C_\Gamma
=V-\bigl([1/2,z_0]+\Gamma+[Tz_0,-\infty]\bigr),
\tag{10}
\]

closed at infinity in the same way as the accepted deformation. Let \(n_\Gamma(p)\) be its winding number about an off-real pole. The original endpoint regularization is unchanged. Cauchy's theorem now gives

\[
\begin{aligned}
\omega_k(F_\Delta)={}&C_k(\Delta,c)
\int_{z_0}^1Q_k(z)f_\Delta(z)\,dz
-\int_0^{z_0}Q_k(1-z)f_\Delta(z)\,dz\\
&+\operatorname{Re}\int_\Gamma R_k(z)f_\Delta(z)\,dz
+\mathcal P_{k,\Gamma}(\Delta),
\end{aligned}
\tag{11}
\]

\[
C_k=1+(-1)^k\cos(2\pi(\Delta-c/8)),
\qquad
\boxed{
\mathcal P_{k,\Gamma}(\Delta)
=\operatorname{Re}\left[
2\pi i\sum_p n_\Gamma(p)
\operatorname*{Res}_{z=p}(R_k(z)f_\Delta(z))\right].
}
\tag{12}
\]

The sign in (12) follows from \(V-\text{new path}\) in (10). In the limit that the small primary arc shrinks to zero, the cycle has positive winding around the poles in

\[
\mathbb H_L=\{\operatorname{Im}z>0,\ \operatorname{Re}z<1/2\}.
\tag{13}
\]

Above the real-integral convergence threshold
\(\Delta>c/8+3M_+-3m+(k+1)/2\), this yields

\[
\omega_k(F_\Delta)
=C_k\int_0^1Q_kf_\Delta
+\operatorname{Re}\left[
2\pi i\sum_{p\in\mathbb H_L}
\operatorname*{Res}_{p}(R_kf_\Delta)\right].
\tag{14}
\]

The threshold follows from the exact HMR asymptotics
\(Q_d^\beta\sim(2/\pi^2)z^{-2}\) and
\(Q_d^{\widetilde\alpha}=O(z^{-2}(1+|\log z|))\) at zero, together with the signed multiplier power and \(f_\Delta=O(z^{2\Delta-c/4})\).

For a simple inverse pair, let \(p\) satisfy \(j(p)=A\), and let \(\widehat R_k\) denote the kernel in (4) before multiplication by \(b_-\). Then

\[
\boxed{
\operatorname*{Res}_{p}(R_k f_\Delta)
=\frac{K_A s(p)^2\widehat R_k(p)}
{(A-\overline A)j'(p)}\,f_\Delta(p)
\qquad(m=1).
}
\tag{15}
\]

For arbitrary integer \(m\), put

\[
h_p(z)=\frac{K_As(z)^2(z-p)}
{(j(z)-A)(j(z)-\overline A)}.
\]

This is analytic and nonzero at \(p\), and the exact residue is

\[
\operatorname*{Res}_{p}(R_k f_\Delta)
=\frac1{(m-1)!}
\left[\partial_z^{m-1}
\bigl(h_p(z)^m\widehat R_k(z)f_\Delta(z)\bigr)\right]_{z=p}.
\tag{16}
\]

All six preimages of a nonreal \(j\)-value are simple. The conjugate pair has poles on both sides of the original vertical contour. Every finite such pair has poles in (13), so the entire primary half-line cannot be covered by deformation formulas which omit all pole contributions.

## Legal evaluation correction

The residue in (15) multiplies \(f_\Delta(p)\), not automatically \(F_\Delta(p)\). Subtracting a raw \(f\)-evaluation generally does not annihilate a modular crossing equation: the summed character function is invariant, rather than zero.

A legal added functional is

\[
\mathcal E_{p,a}(F)=\operatorname{Re}[aF(p)]
\tag{17}
\]

or a finite derivative of such an evaluation. It is absolutely swappable on compact points of the thermal analytic domain. If its coefficient cancels a residue proportional to \(f_\Delta(p)\), it introduces the corresponding crossed term proportional to \(f_\Delta(1-p)\). The complete orbit of these terms must be retained. There is no general license to remove (12) without a replacement contribution.

## Fixed-charge high-primary sign

Oscillatory residues alone do not imply eventual negativity at a fixed charge. Every finite-order residue has the form

\[
e^{2\pi i\tau(p)\Delta}P_{p,c}(\Delta),
\tag{18}
\]

where \(P_{p,c}\) is a polynomial of degree at most \(m-1\), with coefficients depending on the fixed charge. Since \(\operatorname{Im}\tau(p)>0\), the sum in (14) is bounded by
\(C_c(1+\Delta)^{m-1}e^{-\delta_c\Delta}\) for some \(\delta_c>0\).

On the other hand, for every \(\beta>0\), a compact real interval sufficiently close to \(z=1\) has \(2\pi\operatorname{Im}\tau(z)<\beta\). Strict positivity and continuity of both real kernels imply

\[
I_k(\Delta):=\int_0^1Q_kf_\Delta
\ge b_{k,c,\beta}e^{-\beta\Delta},
\qquad b_{k,c,\beta}>0.
\tag{19}
\]

Since \(C_0+C_1=2\), choose \(\beta<\delta_c\) in (19). Equations (14), (18), and (19) prove

\[
\boxed{\omega_0(F_\Delta)+\omega_1(F_\Delta)>0
\quad\hbox{for all sufficiently large }\Delta,
\quad c\hbox{ fixed}.}
\tag{20}
\]

The same statement survives finitely many fixed crossing-evaluation corrections. It is not uniform in charge, pole order, or pole location. A single channel lacks the complementary lower bound at its trigonometric zeros.

## A genuine large-charge negative window

The following construction shows why (20) does not settle the required large-charge primary sign. Set \(M_+=0\). Fix

\[
\tau_p=\frac14+iY,\qquad
p=\lambda_{\rm mod}(\tau_p),\qquad A=j(p),
\tag{21}
\]

where \(Y\) is sufficiently large and fixed. Choose any fixed \(K_A>0\) and \(0<\gamma<1/85\). There exists \(\lambda_0(A)>0\) such that, for every sufficiently small fixed \(0<\lambda<\lambda_0(A)\), the balanced family

\[
m=\lfloor\lambda c\rfloor,
\quad \lambda_c=m/c,
\quad r_c=\frac18-3\lambda_c,
\quad d_k=cr_c+\frac{3k}{2}
\tag{22}
\]

has, for every sufficiently large real \(c\), some

\[
\boxed{
\Delta_c\in[cr_c+2,cr_c+8]
\quad\hbox{with}\quad
\omega_0(F_{\Delta_c})+\omega_1(F_{\Delta_c})<0.
}
\tag{23}
\]

This is a statement about the original contour functionals (8), including their residues. It rules out positivity on the whole primary half-line beginning below this family's moving cusp threshold. It does not assert (23) for an arbitrary compact pole such as \(744+i\).

## Entire real contribution

Here is a global bound, rather than a comparison with the cusp value alone. For \(z\in(0,1)\), define

\[
g(z)=\log(16/z)-\pi\frac{K(1-z)}{K(z)},
\quad
H_A(s)=\left|(1-s)^3-\frac{As^2}{256}\right|^2,
\]

\[
L_A=\sup_{0<z<1}
\frac{[-\log H_A(z(1-z))]_+}{-\log(1-z)}<\infty.
\tag{24}
\]

Finiteness follows from \(A\notin\mathbb R\), continuity in the interior, and the endpoint limits of the ratio, which are six at zero and zero at one.

The exact theta products, with \(r=e^{-\pi K(1-z)/K(z)}\), give

\[
g(z)=8\sum_{n\ge1}\log(1+r^{2n-1})
-8\sum_{n\ge1}\log(1+r^{2n}),
\]

\[
-\log(1-z)=8\sum_{n\ge1}
\log\frac{1+r^{2n-1}}{1-r^{2n-1}}.
\tag{25}
\]

Since \(2\log(1+x)\le\log[(1+x)/(1-x)]\),

\[
0\le g(z)\le-\frac12\log(1-z).
\tag{26}
\]

At \(\mu=r_\lambda=1/8-3\lambda\), the cusp constant and the positive real phase obey the exact identity

\[
C_\lambda=-\log2+8\lambda\log2+\lambda\log K_A,
\]

\[
\Phi^+_\lambda(z)-C_\lambda
=\left(\frac1{12}-6\lambda\right)g(z)
+\frac16\log(1-z)-\lambda\log H_A(s).
\tag{27}
\]

Choose, in addition to the smallness conditions imposed below,

\[
\lambda<\min\left\{\frac1{72},\frac1{16(1+L_A)}\right\}.
\tag{28}
\]

Equations (24)–(28) imply the strict whole-interval envelope

\[
\boxed{
\Phi^+_\lambda(z)
\le C_\lambda+\frac1{16}\log(1-z)<C_\lambda.
}
\tag{29}
\]

The same bound holds uniformly for \(\lambda_c\) near the selected \(\lambda\), after making (28) strict. This supplies the missing global control of the positive real piece.

For application to (11), choose a fixed small \(z_0\) whose primary arc lies below all poles in the \(z\)-plane, or equivalently above their heights in the \(\tau\)-plane. The accepted covariance-based open-endpoint kernel bound applies on \([z_0,1)\), also after multiplication by the positive rational factor. Equation (29) bounds its entire contribution by \(e^{cC_{\lambda_c}+o(c)}\).
The negative real phase is \(\Psi_{\lambda_c}+\alpha_{\lambda_c}\log z\), with \(\alpha_{\lambda_c}=1/4-6\lambda_c>0\), so its small real segment is lower still. Finally \(\Psi_{\lambda_c}=C_{\lambda_c}+O(z)\) uniformly on a sufficiently small fixed primary arc. Therefore, for any fixed \(\eta>0\), one can choose \(z_0\) so that all non-residue terms in (11) have total absolute upper bound

\[
\exp[c(C_{\lambda_c}+\eta)+o(c)],
\tag{30}
\]

uniformly for \(\Delta=cr_c+\xi\), \(2\le\xi\le8\).
This uses a fixed finite contour and the accepted endpoint bounds; no unproved uniform hypergeometric limit at \(z=0\) is invoked.

## Dominant pole and its images

At \(\lambda=0\), \(\mu=1/8\), the analytic phase is

\[
\Psi_0(z)=-\frac1{12}\log[256z(1-z)]
+\frac{\pi i}{12}\tau(z).
\tag{31}
\]

Write \(q_p=e^{2\pi i\tau_p}\). The exact odd product gives near the cusp

\[
\Psi_0(p)=-\log2+2\sqrt{q_p}+O(q_p).
\tag{32}
\]

For (21), \(\operatorname{Re}\sqrt{q_p}>0\), so its real part is strictly above \(C_0=-\log2\).

For sufficiently large fixed \(Y\), the three poles of the conjugate pair in \(\mathbb H_L\) are

\[
p,\qquad p_2=T\overline p,\qquad p_3=1-1/p.
\tag{33}
\]

Their thermal parameters are
\(\tau_p\), \(1-\overline{\tau_p}\), and \(1-1/\tau_p\).
The second sends \(\sqrt{q_p}\) to \(-\overline{\sqrt{q_p}}\), so

\[
\operatorname{Re}\Psi_0(p_2)
=-\log2-2\operatorname{Re}\sqrt{q_p}+O(|q_p|)
<\operatorname{Re}\Psi_0(p).
\tag{34}
\]

For the third, \(s(p_3)=-s(p)/p^3\), giving exactly

\[
\operatorname{Re}[\Psi_0(p_3)-\Psi_0(p)]
=\frac14\log|p|
+\frac{\pi Y}{12}\left(1-\frac1{|\tau_p|^2}\right)
=\log2-\frac{\pi Y}{6}
-\frac{\pi Y}{12|\tau_p|^2}+O(e^{-\pi Y}).
\tag{35}
\]

This is negative for all sufficiently large \(Y\). Thus the pole \(p\) has a strict real-phase gap over the cusp and the other two left poles before \(\lambda\) is turned on.

## Local high-order residue saddle

Remove the order-\(m\) pole from the leading phase by writing

\[
\Psi_\lambda(z)=S_\lambda(z)-\lambda\log(z-p),
\]

\[
S_\lambda(z)=
-\frac1{12}\log[256s]
+2\pi i\tau(z)(r_\lambda-1/12)
+\lambda\log
\frac{K_As^2}{[(j(z)-A)/(z-p)](j(z)-\overline A)}.
\tag{36}
\]

The function \(S_\lambda\) is analytic near \(p\). Since
\(S_0'(p)=1/8+O(p)\ne0\), the local residue saddle is

\[
z_\lambda=p+h_\lambda,
\qquad h_\lambda S_\lambda'(p+h_\lambda)=\lambda,
\qquad h_\lambda=\frac{\lambda}{S_0'(p)}+O(\lambda^2).
\tag{37}
\]

Its action satisfies

\[
\mathcal A_\lambda
=S_\lambda(z_\lambda)-\lambda\log h_\lambda
=\Psi_0(p)-\lambda\log\lambda+O(\lambda).
\tag{38}
\]

All constants here may depend on the fixed pole. In particular \(\lambda\) is taken small after the pole is fixed; no joint near-cusp scaling is asserted.

The Cauchy residue integral can be taken on
\(z=p+h_\lambda e^{i\theta}\). Its phase has a stationary point at zero, with negative second derivative

\[
-D_\lambda,
\qquad D_\lambda=\lambda+h_\lambda^2S_\lambda''(z_\lambda)
=\lambda+O(\lambda^2),\qquad \operatorname{Re}D_\lambda>0.
\tag{39}
\]

For small fixed \(\lambda\), the real part has its unique maximum there. Away from zero its leading difference is \(\lambda(\cos\theta-1)\); in a neighborhood of zero (39) supplies the strict quadratic maximum. This proves dominance on the entire residue circle, not only a formal local saddle equation.

The actual uniform Barnes amplitude is needed because \(m\sim\lambda c\). With \(\mathfrak r(z)=\sqrt z\sqrt{z-1}\) on the accepted branch,

\[
\frac{R_d^\beta+8\gamma dR_d^{\widetilde\alpha}}{X_d}
\longrightarrow
\mathcal A_\gamma(z)
:=-\frac{2z-1}{\mathfrak r(z)^3}
\left[1-\frac{4\gamma(s+2)}s\right],
\quad
X_d\sim\frac{\sqrt{2d}}{\pi^{3/2}}.
\tag{40}
\]

This is uniform on the fixed residue circle and its neighborhood. The second alpha hypergeometric row contributes at the same order \(1/d\) as the first; omitting it would give the wrong amplitude.
Because \(X_{d_1}/X_{d_0}\to1\), the complementary sum has limiting analytic amplitude

\[
\mathcal A_\gamma(z)
\left[1+\frac1{256s(z)}\right]h_0(z),
\qquad h_0(z)=\prod_{n\ge1}(1-e^{2\pi i n\tau(z)})^{-2}.
\tag{41}
\]

It is nonzero near the chosen sufficiently small nonreal pole, and remains nonzero at \(z_\lambda\) for sufficiently small \(\lambda\). The two channels therefore do not cancel the dominant residue.

Applying steepest descent to this fixed circle gives a nonzero residue coefficient proportional to

\[
X_{d_0}\frac{h_{\lambda_c}}
{\sqrt{2\pi cD_{\lambda_c}}}
\mathcal A_\gamma(z_{\lambda_c})
\left[1+\frac1{256s(z_{\lambda_c})}\right]
h_0(z_{\lambda_c})
e^{c\mathcal A_{\lambda_c}}
e^{2\pi i\tau(z_{\lambda_c})\xi},
\tag{42}
\]

with relative error \(o(1)\), uniformly for \(2\le\xi\le8\). This is a large-order Cauchy integral argument; it does not use a fixed-order derivative asymptotic for (16).

The gaps in (32)–(35) persist after choosing \(\lambda\) sufficiently small. The other residues are bounded on fixed small circles about their poles; their exponential rates stay strictly below (38). Choose \(\eta\) in (30) smaller than the remaining cusp gap. All non-residue terms and the other two residues are then exponentially smaller than (42).

Finally \(\operatorname{Re}\tau(z_{\lambda_c})\) remains in \((1/8,3/8)\). On \(2\le\xi\le8\), its phase traverses more than \(3\pi/2\), so for every initial complex phase one can choose \(\xi_c\) making the real part of \(2\pi i\) times (42) strictly negative, bounded away from zero relative to its modulus by a fixed constant. The factor from the imaginary part of \(\tau\) is positive and bounded below on this fixed interval. The exponentially smaller remainder cannot change that sign. This proves (23).

## Scope

The balanced rational kernel is a legitimate fixed-charge crossing functional. Meromorphicity does not itself invalidate swapping, and its fixed-charge far tail is eventually positive. The obstruction (23) concerns a different limit: pole order proportional to charge, followed by the primary dimension near the moving cusp threshold.

The proof uses a sufficiently near-cusp fixed pole and the numerator-free base, for which the entire positive real contribution was controlled in (29). A positive numerator base with a suitable strict global real-phase cusp cap admits the same perturbative mechanism, but no such assertion is made here for every existing optimized multiplier. A separately engineered collection of crossing-evaluation corrections or several positively weighted meromorphic families requires its own complete residue comparison. The signed contact-capacity improvement alone supplies none of those missing signs.
