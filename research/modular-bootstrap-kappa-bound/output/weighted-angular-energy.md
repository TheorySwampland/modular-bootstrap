# Energy after weighted angular matching

Date: 2026-09-23. The growing angular correction leaves an exact radial inverse-energy lower bound unchanged. Its unmatched thermal moments are explicit residual determinants of the actual weighted profile and the scalar thermal probe. For a root-energy rate at most \(2\pi\), each fixed unmatched thermal residual must have rate at most \(\pi\). The presently proved absolute residual estimate has exponent \(174761179/51975000>\pi+219/1000\); this is a quantified missing cancellation estimate, not a residual lower bound.

The note also gives an exact finite energy-Gram certificate and a sufficient compression estimate on the orthogonal complement of the matched rows. Neither the number of fitted angular equations nor their small reserve cost supplies that compression estimate. No old Legendre source-survival assertion is used.

## Actual profile

Use the physical Hilbert space \(\mathcal H_C\), canonical positive invertible operator \(P=P_C=I+\mathcal R_C\), and shaped domain \(\Omega_C\) of [the inverse theorem](inverse-rate.md). Here

\[
C=a/4,\qquad b=a/10,\qquad L=\lfloor18a/25\rfloor.
\]

Let \(r_a\) be the attained ordinary-plus-\(g_C\) profile in [weighted rank cost](weighted-rank-cost.md), and set \(f_a^0=n_a+r_a\). The source \(n_a\) is the actual vacuum deletion. With the scalar density \(h_a\) from [weighted thermal dual](weighted-thermal-dual.md), equation (18), put

\[
U_{m,a}=\mathbf1_{\Omega_C}v_{m,C},\qquad
d_{m,a}=\langle U_{m,a},f_a^0\rangle,\qquad
B_{m,a}=\int_{I_0}v_{m,C}(E)h_a(E)\,dE,
\]
\[
t_{a,0}=-\frac{d_{32,a}}{B_{32,a}}E h_a,
\qquad t_{a,J}=0\quad(J\ne0),\qquad B_{32,a}>0.
\tag{1}
\]

All eventual assertions start after the established positive-probe onset. If \(d_{32,a}=0\), the displayed correction is zero. The density \(h_a\) annihilates the ordinary scalar polynomials through degree L and \(\sqrt E\).

Let \(q_a\) be the balanced angular correction in [weighted angular transfer](weighted-angular-transfer.md), and write

\[
f_a=f_a^0+t_a+q_a,\qquad
\mathcal Q_a=\langle f_a,P_C^{-1}f_a\rangle.
\tag{2}
\]

The proved construction allows any integer-valued \(R(a)\ge1\) with \(R(a)^2\log a=o(a)\), matching R angular rows at raised window order \(64+8R\). This includes \(R=\lfloor a^{1/4}\rfloor\) and \(R=\lfloor\sqrt a/\log a\rfloor\) eventually. Everything below that concerns \(q_a\) uses only its exact zero energy pushforward and its proved cost bound. In particular it does not infer that an interior differential expression is globally modular-null.

On its common interval the correction is

\[
q_{a,\pm i}(E)=\frac{c_i}{2}\sqrt{E^2-i^2}\,h_a^{\rm ang}(E),
\qquad \sum_i c_i=0.
\]

Both members of each spin pair are present in the shaped domain throughout that interval. Consequently

\[
\boxed{\sum_J q_{a,J}(E)\,d\omega_J(E)=0}
\tag{3}
\]

as an ordinary signed measure, not just after testing finitely many energies. The common angular density differs from the two-order scalar density in (1).

## Radial compression

For each physical spin row define

\[
D_{J,C}=\{E:|J|<E<C+J^2/(4C)\},\qquad |J|<2C,
\]

with the scalar interval \(D_{0,C}=(0,C)\). Write

\[
\omega'_0(E)=E^{-1},\qquad
\omega'_J(E)=(E^2-J^2)^{-1/2}\quad(J\ne0),
\]
\[
\rho_C(E)=\sum_{|J|<2C}\mathbf1_{D_{J,C}}(E)\omega'_J(E),
\qquad d\mu_C(E)=\rho_C(E)\,dE.
\tag{4}
\]

Endpoint values are immaterial. This is the shaped all-spin measure; it is neither Lebesgue measure nor the scalar measure \(dE/E\). Let

\[
\mathcal E_C=L^2(d\mu_C),\qquad
\mathsf J_C:\mathcal E_C\longrightarrow\mathcal H_C,
\qquad (\mathsf J_C u)_J(E)=u(E).
\]

The map \(\mathsf J_C\) is an isometry. Its adjoint is the weighted row average

\[
(\mathsf J_C^*f)(E)=
\frac{\sum_J\mathbf1_{D_{J,C}}(E)\omega'_J(E)f_J(E)}{\rho_C(E)}
\quad\text{for }\rho_C(E)>0.
\tag{5}
\]

Thus the numerator of (5), multiplied by \(dE\), is the complete ordinary energy pushforward. Set

\[
K_C=\mathsf J_C^*P_C\mathsf J_C,
\qquad z_a=\mathsf J_C^*f_a
=\mathsf J_C^*(f_a^0+t_a).
\tag{6}
\]

The last equality is (3). At each fixed a, if \(P_C\ge m_C I>0\), then \(K_C\ge m_C I\). In particular \(K_C^{-1}\) exists. This radial operator includes the full arithmetic kernel and scalar rank term. It is not the scalar block of \(P_C\), nor is its inverse \(\mathsf J_C^*P_C^{-1}\mathsf J_C\).

For an explicit kernel description, define

\[
\overline{\mathcal R}_C(E,F)=
\frac{\sum_{j,J}\mathbf1_{D_{j,C}}(E)\mathbf1_{D_{J,C}}(F)
\omega'_j(E)\omega'_J(F)\mathcal R_{jJ}(E,F)}
{\rho_C(E)\rho_C(F)}.
\]

Then \(K_C=I+\overline{\mathcal R}_C\), with integration against \(d\mu_C(F)\). The formula holds in the inherited bounded-operator sense, with the same canonical kernel conventions as \(P_C\).

For every \(f\in\mathcal H_C\), putting \(z=\mathsf J_C^*f\) gives the exact identity

\[
\boxed{
\langle f,P_C^{-1}f\rangle
=\langle z,K_C^{-1}z\rangle
+\left\|P_C^{-1/2}f-P_C^{1/2}\mathsf J_CK_C^{-1}z\right\|^2.
}
\tag{7}
\]

Indeed the second vector subtracted from \(P_C^{-1/2}f\) is its orthogonal projection onto the closed range of \(P_C^{1/2}\mathsf J_C\): their difference pairs to zero with every \(P_C^{1/2}\mathsf J_Cu\). Closedness follows from the fixed-a lower bound on P. Expanding the squared norm also proves (7) directly.

It follows that

\[
\boxed{\mathcal Q_a\ge\mathcal Q_a^{\rm rad}:=
\langle z_a,K_C^{-1}z_a\rangle,}
\qquad
\mathcal Q_a^{\rm rad}
=\inf_{\mathsf J_C^*F=z_a}\langle F,P_C^{-1}F\rangle.
\tag{8}
\]

The unique minimizer in this relaxed class is

\[
F_{\min}=P_C\mathsf J_CK_C^{-1}z_a.
\tag{9}
\]

It may change the low source, support, reserve, ordinary row constraints and scalar rank equation. Thus (9) is not an allowed shell construction. Equations (7)–(8) say exactly what the balanced angular operation can improve: the orthogonal remainder can change, while the radial floor cannot.

## Actual unmatched thermal residual

Every integer \(m\ge32\) gives a Hilbert row \(U_{m,a}\). It vanishes linearly at the scalar origin and satisfies the established all-spin thermal closure at each fixed pair \((a,m)\). Since it depends only on energy, (1) and (3) give

\[
\boxed{
M_{m,a}:=\langle U_{m,a},f_a\rangle
=d_{m,a}-\beta_{m,a}d_{32,a},\qquad
\beta_{m,a}=\frac{B_{m,a}}{B_{32,a}}.
}
\tag{10}
\]

In particular \(M_{32,a}=0\). Equivalently,

\[
M_{m,a}=\langle U_{m,a}-\beta_{m,a}U_{32,a},n_a+r_a\rangle.
\tag{11}
\]

This is the exact residual determinant divided by \(B_{32,a}\). Both rows in (11) are actual compact thermal rows. Formula (10) uses the actual weighted profile, including its scalar augmented optimizer; it makes no polynomial-density or source-survival assumption. The scalar probe coefficient is not a projection coefficient for the operator P.

Here is a finite energy certificate. Use \(\overline{\mathcal E}_{m,C}\) from [Riesz residual](riesz-residual.md), equations (10)–(15). In its notation, with \(\lambda=4\pi C\),

\[
A_k=(\lambda/2)^k/k!,\quad \tau_k=A_k^{-2/k},\quad
b_k=A_{k+1}/d_k,\qquad d_k=I_k(\lambda)-I_{k+1}(\lambda),
\]
\[
L_k=3C\left(1+\frac{2k\tau_k}{k-1}\right),\qquad
N_k=3C^2\left(1+\frac{k\tau_k}{k/2-1}
+\frac{(k/2)\tau_k^2}{k/2-2}\right),
\]
\[
\overline{\mathcal E}_{m,C}
=\left(\sum_{k=m}^{m+1}b_k\sqrt{L_{k+1}}\right)^2
+\frac{345895983(1+\log C)}C
\left(\sum_{k=m}^{m+1}b_kN_{k+1}\right)^2.
\tag{12}
\]

The letter \(N_k\) in (12) denotes a tail factor, not the derivative order \(L+1\). This positive majorant retains both the identity and complete kernel terms of the exterior energy. For all finite \(C\ge2\) and \(m\ge32\),

\[
0<\langle U_{m,a},P_CU_{m,a}\rangle
\le\overline{\mathcal E}_{m,C}.
\]

The positivity is strict since \(U_{m,a}\ne0\) and \(P_C>0\). Energy Cauchy–Schwarz, or (8) applied to this radial test, now gives

\[
\boxed{
\mathcal Q_a\ge\mathcal Q_a^{\rm rad}
\ge\frac{|d_{m,a}-\beta_{m,a}d_{32,a}|^2}
{\overline{\mathcal E}_{m,C}}.
}
\tag{13}
\]

An interval enclosure of the numerator that includes zero gives no positive certificate. Computing the denominator-one source alone does not identify that numerator: its errors must be propagated through both the actual optimizer and the probe ratio. The old finite Riesz residual values belong to a different profile and cannot be inserted here.

There is a finite signed-integral representation of the actual target. Write each nonzero attained row as \(r_{a,J}=b_JH_{a,J}\operatorname{sign}F_J\), where \(b_J\ge0\), \(F_J\) is a degree-L polynomial for \(J\ne0\), and \(F_0=p+c\sqrt E\) for the scalar row. Let \(l_J=z_{J,0}<\cdots<z_{J,s_J+1}=u_J\) partition that row at the distinct interior zeros of \(F_J\), and let \(\varepsilon_{J,i}\) be its sign on each interval. With the physical, possibly cutoff-crossing primitive

\[
\mathscr V_{m,J}(x)=\int_{l_J}^{x}v_{m,C}(E)H_{a,J}(E)\,d\omega_J(E),
\]

one has exactly

\[
d_{m,a}=\langle U_{m,a},n_a\rangle
+\sum_J b_J\sum_{i=0}^{s_J}\varepsilon_{J,i}
\bigl[\mathscr V_{m,J}(z_{J,i+1})-\mathscr V_{m,J}(z_{J,i})\bigr].
\tag{13a}
\]

Rows of zero amplitude are omitted. There are at most L nonzero-spin zeros and at most \(L+1\) scalar zeros: the latter follows by Rolle's theorem from the nonvanishing \((L+1)\)st derivative of \(c\sqrt E\) when \(c\ne0\). This formula does not require every allowed zero to occur, or an unproved alternation theorem for the augmented scalar space. The [weighted optimizer](weighted-optimizer.md) provides exact finite moment equations and signed-transform error bounds for its ordinary subcase. Formula (13a), the scalar probe integral, and (12) specify what a certificate of (13) would have to enclose; no such residual has been evaluated in this note.

## Uniform sublinear diagnostic

Let \(M(a)\ge64\) be integer valued, with \(M(a)^2/a\to0\). There are constants independent of a and the integer \(32\le m\le M(a)\) such that, eventually,

\[
\boxed{
\overline{\mathcal E}_{m,C}
\le\exp\{-2\pi a+C_1M(a)\log a\},\qquad
e^{-C_2M(a)}\le\beta_{m,a}\le e^{C_2M(a)}.
}
\tag{14}
\]

For the first estimate, the positive normalizer identity of [weighted angular matrix](weighted-angular-matrix.md), equations (32)–(33), gives

\[
d_m(\pi a)=\frac{(m+1/2)e^{\pi a}}{\sqrt{2\pi}(\pi a)^{3/2}}
\left[1+O\left(\frac{(m+1)^2}{a}\right)\right]
\]

uniformly in this range. Also \(1\le A_k\le(\pi a/2)^k\) for \(k\le M+2\) eventually: use \(k!\le k^k\) for the lower bound. Thus \(\tau_k\le1\), the tail factors in (12) are polynomial in a uniformly for \(k\ge33\), and \(b_k\le e^{-\pi a+O(M\log a)}\). Inserting these finite inequalities in (12) proves the first assertion without extrapolating fixed-order asymptotics.

For the second assertion, let \(N=L+1\), \(K=N+1\), and write the common positive weight in the scalar probe as \(\mathcal W\). Integration by parts gives the exact expression

\[
B_{m,a}=\frac1{d^K K!}\int_{I_0}\mathcal W(E)
\left[S_{m,K}(E)-R_gS_{m,N}(E)\right]dE,
\qquad S_{m,k}=(-1)^kv_{m,C}^{(k)}.
\tag{15}
\]

All endpoint terms vanish and \(0<R_g<15/4\). The actual four-Q identity and the growing-shift expansion in weighted angular matrix, equations (34)–(36), apply also at \(k=N,K\): the proof only needs \(k/a\) in a fixed positive compact interval and shifts of size at most \(m+2\). Here these ratios lie eventually in \([2/3,3/4]\), and the positive shell variable \(1-4E/a\) lies in a fixed compact subset of \((0,1)\). The relative error is \(O((m+2)^2/a)\).

The positive four-Q amplitude is bounded above and below by \(e^{\pm C m}\) relative to its fixed order-32 amplitude. For \(m\ge64\), this follows directly from the positive bounds (35) in that note, and the finitely many orders 32 through 63 follow from continuity and strict positivity on the compact derivative-ratio range. Moreover

\[
\frac{S_{m,K}(E)}{S_{m,N}(E)}
=2\pi q_{N/a}(1-4E/a)[1+o(1)]>7
\]

uniformly, with a fixed upper bound as well. The variation of the amplitude between N and K is \(1+O((m+1)/a)\), and the displayed uniform relative errors tend to zero. Thus the bracket in (15) is positive and comparable to \(S_{m,N}\), uniformly. Comparison with order 32 under the same positive integral proves the ratio assertion of (14), including its sign.

The same weighted interpolation argument as in [weighted thermal dual](weighted-thermal-dual.md), equations (11)–(17), yields

\[
\max_{32\le m\le M(a)}|d_{m,a}|
\le\exp\{\mathcal E a+C_3M(a)\log a\},
\qquad \mathcal E=\frac{174761179}{51975000}.
\tag{16}
\]

Indeed the positive entire P/Q series on the fixed row ellipse cost \(e^{O(M)}\), the normalizer just bounded contributes only polynomial factors, and the compact-seed continuation defect still has rate \(-\pi\). On the source, the same positive-series bound gives \(e^{\pi a(\sqrt{1-4E/a}-1)+O(M\log a)}\), whose product with the actual-source bound has its maximum at \(E=a/10\). The scalar source retains its factor E, so no nonintegrable constant is introduced at zero. Every interpolation, reserve and source exponent is therefore the same as in that theorem, with the additional uniform subexponential factor shown in (16). Equations (10), (14) and (16) bound \(\max|M_{m,a}|\) by the same exponential rate \(\mathcal E\).

In contrast, a root-energy cap

\[
\limsup_{a\to\infty}a^{-1}\log\sqrt{\mathcal Q_a}\le\Lambda
\]

necessarily implies, by (13)–(14),

\[
\boxed{
\limsup_{a\to\infty}\frac1a\log
\max_{32\le m\le M(a)}
|d_{m,a}-\beta_{m,a}d_{32,a}|\le\Lambda-\pi.
}
\tag{17}
\]

The convention is \(\log0=-\infty\). The term \(M(a)\log a=o(a)\) follows from the stated order range. For the remote-estimate threshold \(\Lambda=2\pi\), the right side is \(\pi\), whereas

\[
\mathcal E-\pi>\mathcal E-22/7
=\frac{11411179}{51975000}>\frac{219}{1000}.
\tag{18}
\]

Thus the existing absolute upper estimate is more than \(219/1000\) above the necessary residual rate. This comparison does not prove that any residual has that larger rate, or even that a particular unmatched residual is nonzero. It locates the missing signed-correlation estimate. Fitting more balanced angular rows alone cannot change its left side.

## Energy Gram and matched projection

For independent radial tests \(u_1,\ldots,u_s\in\mathcal E_C\), let

\[
G_{ij}=\langle\mathsf J_Cu_i,P_C\mathsf J_Cu_j\rangle,
\qquad m_i=\langle u_i,z_a\rangle_{\mathcal E_C}.
\]

Finite-dimensional energy projection gives

\[
\boxed{\mathcal Q_a\ge\mathcal Q_a^{\rm rad}\ge m^{\mathsf T}G^{-1}m.}
\tag{19}
\]

Taking the supremum over all finite radial test spaces gives exactly \(\mathcal Q_a^{\rm rad}\). Taking only the thermal windows gives a lower bound; no completeness of that family in \(\mathcal E_C\) is assumed. The matrix G is a P-energy matrix. The scalar-shell reserve Gram used to construct an output is a different matrix and cannot replace G.

An additional exact improvement can use every already matched Hilbert row. Let \(\Phi\) synthesize a finite independent basis of those rows, so \(\Phi^*f_a=0\), and let \(\Psi\) synthesize proposed residual tests. Define

\[
A=\Phi^*P_C\Phi,\quad
V=\Psi-\Phi A^{-1}\Phi^*P_C\Psi,\quad
G_\perp=V^*P_CV,\quad m=\Psi^*f_a.
\tag{20}
\]

Then \(V^*f_a=m\) and

\[
\boxed{
\mathcal Q_a=m^{\mathsf T}G_\perp^\dagger m
+\|P_C^{-1}f_a-VG_\perp^\dagger m\|_{P_C}^2.
}
\tag{21}
\]

Here \(\dagger\) is the finite Moore–Penrose inverse, and \(m\in\operatorname{ran}G_\perp\). If the residual rows are independent after the subtraction, an ordinary inverse suffices. This is P-orthogonal subtraction of the matched tests, not their ordinary Hilbert projection. It yields a stronger residual lower bound when the finite energy matrix is known.

The scalar ordinary constant is not a Hilbert row: \(\int_0^C dE/E=\infty\). Its ordinary matching equation remains valid but is omitted from \(\Phi\). Scalar \(E^k\) for \(k\ge1\), \(g_C\), the thermal row and the scalar-zero angular rows are legitimate; constants on nonzero-spin rows are also legitimate. The equalities are on the actual compact numerator, including all of its shell support. No threshold equation is inferred.

## A sufficient inverse estimate still needed

The present construction already gives a useful Hilbert bound independently of energy. Its correction is supported in \(\Omega_C\setminus\Omega_{a/5}\), where

\[
H_a\le\epsilon_0a^{-10}e^{2\pi a},\qquad
\mu(\Omega_C\setminus\Omega_{a/5})
\le\frac{3(2C)^2}{a/5}=\frac{15a}{4}.
\]

The source bound \(|n_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}}\) implies \(\|n_a\|\le\operatorname{poly}(a)e^{(4\pi/\sqrt{10})a}\). Consequently the strict reserve rate from weighted angular transfer proves

\[
\boxed{\limsup a^{-1}\log\|f_a\|<z_0:=2\pi-1/20.}
\tag{22}
\]

Let \(Q_a^{\rm match}\) be the ordinary Hilbert orthogonal projection onto the finite matched Hilbert span in (20). Define the compressed inverse norm

\[
\Gamma_a=\|(I-Q_a^{\rm match})P_C^{-1}(I-Q_a^{\rm match})\|.
\]

Since \(f_a\) is orthogonal to this span,

\[
\mathcal Q_a\le\Gamma_a\|f_a\|^2.
\tag{23}
\]

Thus the concrete estimate

\[
\boxed{\limsup a^{-1}\log\Gamma_a\le1/10}
\tag{24}
\]

would combine with (22) to give a strict root-energy rate below \(2\pi\). The unrestricted inverse has rate \(a^{-1}\log\|P_C^{-1}\|\to2\pi\), by the inverse theorem, so (24) is a substantial new assertion. Moment reproduction and the triangular angular interpolation matrix do not prove it.

A spectral form makes the missing estimate more geometric. Let \(\Pi_a=\mathbf1_{(0,1/2)}(P_C)\). The sharp lower eigenvalue scale gives

\[
\mathcal Q_a\le e^{2\pi a+o(a)}\|\Pi_a f_a\|^2
+2\|(I-\Pi_a)f_a\|^2.
\tag{25}
\]

For any fixed \(0<\delta<1/20\), it is sufficient to establish

\[
\|\Pi_a f_a\|\le e^{(\pi-\delta)a+o(a)}.
\]

Together with (22), this gives root-energy rate at most \(2\pi-\delta\). One uniform, stronger way to obtain it is the subspace-angle estimate

\[
\boxed{
\|(I-Q_a^{\rm match})\Pi_a\|
\le e^{-(\pi-1/20+\delta)a+o(a)}.
}
\tag{26}
\]

Indeed \(\Pi_af_a=\Pi_a(I-Q_a^{\rm match})f_a\), and adjoint invariance of operator norm applies. The finite-rank operator approximation in [operator compression](operator-compression.md) and the eigenvalue count in [concentration transfer](concentration-transfer.md) provide possible tools for studying (24) or (26); neither currently supplies this alignment estimate. The ordinary matched space already has order \(a^2\) dimension, so a comparison between the sublinear number of extra angular rows and an \(O(a^2)\) eigenvalue count cannot decide the issue.

## Scope

The exact radial floor (8), actual residual formula (10), necessary accuracy (17), and finite energy-Gram inequality (21) apply to the new weighted profile. They identify an invariant obstruction that must be controlled before the growing angular construction can certify the full energy. No positive lower bound for its unmatched residuals has been proved here. Conversely, eliminating any finite list of these residuals would still leave the orthogonal remainder in (7) and the full compression estimate (24) unproved.

The value \(2\pi\) is the threshold of an available sufficient remote-field estimate. Failure to reach it by this route would not itself disprove a direct signed-field construction or full spectral feasibility. All statements retain the canonical positivity, actual-source and fixed-parameter thermal closure premises. No source quadrature, optimizer root enumeration, parameter scan or inverse-energy computation was performed.

## Review

An independent reviewer read equations (1)–(26), including (13a), in full and passed the complete written proof without corrections. The root reviewer performed a separate full read and also passed it. These reviews checked the shaped radial measure, isometric embedding and relaxed minimizer, actual residual signs and finite signed primitive, uniform growing-order estimates, finite P-Gram subtraction, scalar constant exclusion, Hilbert norm, compressed inverse and spectral-angle criteria. The angular growth range was synchronized with the independently frozen transfer theorem.

A separate independent component derivation verified the positive growing-order normalizer, actual four-Q noncancellation, uniform positive probe ratio, finite exterior energy bound, and interpolation bound for every \(32\le m\le M(a)\) with \(M(a)^2/a\to0\). Exact Fraction arithmetic checked (18) and the shell-mass constant in (22). Equation numbering, local links, control characters and trailing whitespace were checked.

Canonical promotion changed only local links and this review record. No actual residual, optimizer roots, radial inverse or full inverse energy was computed. The missing cancellation and inverse estimates remain explicit open conditions.
