# Mixed moment to energy transfer

The mixed null family has an exact transfer formula to small Schur modes, but its moment-cost theorem does not yet bound the remainder in that formula. This note isolates the missing quantity, gives a finite matrix certificate for it, and proves that one natural stronger route cannot work: for linearly growing mixed orders, the distance of the whole canonical Taylor compression space from the mixed span has a polynomial lower bound, ruling out exponentially accurate approximation.

The obstruction concerns approximation of the whole compression space. It does not prove a lower bound for the actual dangerous eigenspace, and it does not exclude the mixed construction. The inverse-weighted cross-Gram matrix below distinguishes these two questions.

## Operator and moment space

Assume \(a\ge100\), \(N\ge0\), and \(0\le K_{\mathrm{ang}}\le a/50\), with both orders integral. Use \(B=a/5\), \(C=a/4\), \(\mathcal H_C=\mathcal H_B\oplus\mathcal H_A\), and the canonical operators from [operator-compression.md](operator-compression.md):

\[
P=P_C=
\begin{pmatrix}P_B&K\\K^*&D_A\end{pmatrix}\succeq mI,\qquad
S=D_A-K^*P_B^{-1}K.
\]

At a fixed scale, m must be a valid finite lower bound. The explicit conservative choice in that theorem is \(m=e^{-51000(2C)}\); the sharper asymptotic exponent can be used only in an asymptotic statement with its starting-scale quantifier.

Let \(\mathcal M\subset\mathcal H_C\) be the restrictions to \(\Omega_C\) of the mixed null family in [two-variable-moment.md](two-variable-moment.md), with \(n=64+4K_{\mathrm{ang}},\ldots,64+4K_{\mathrm{ang}}+N\) and angular orders \(0,\ldots,K_{\mathrm{ang}}\). Its members are genuine Hilbert rows by the growing-start closure argument there. Denote its orthogonal projection by Q. For the exactly matched ordinary numerator \(f=(n_a,r)\),

\[
Qf=0.
\tag{1}
\]

All statements may be restricted to the spin-even Hilbert sector. The source and a symmetrized mixed-moment output lie in that sector. The scalar obstruction proved below also lies there, so it is not an artifact of ignoring odd-spin functions.

Define the compensated lift and the shell residual

\[
T\eta=(-P_B^{-1}K\eta,\eta),\qquad
h=T^*f=r-K^*P_B^{-1}n_a.
\]

The exact identities are

\[
PT=\iota_AS,\qquad T^*PT=S,\qquad
Q_{\mathrm{total}}(f)=
\langle n_a,P_B^{-1}n_a\rangle+\langle h,S^{-1}h\rangle.
\tag{2}
\]

These identities retain the low-shell coupling.

## Exact small-mode transfer

Choose \(0<\varepsilon<1\) and let \(\Pi=\mathbf1_{(0,\varepsilon)}(S)\). If \(\Phi:\mathbb R^p\to\mathcal H_C\) is the synthesis map of the independent mixed rows, put

\[
G=\Phi^*\Phi,\qquad Q=\Phi G^{-1}\Phi^*,\qquad
\ell=\Phi^*f.
\]

For each shell mode \(\eta\), the exact finite-moment decomposition is

\[
\boxed{
\langle\eta,h\rangle=
\langle G^{-1}\Phi^*T\eta,\ell\rangle
+\langle(I-Q)T\eta,f\rangle.}
\tag{3}
\]

Thus the relevant remainder is the error in approximating the compensated lift, not merely the shell eigenvector. Define

\[
\delta=\|(I-Q)T\Pi\|,\qquad
\delta_w=\|(I-Q)T\Pi S^{-1/2}\|.
\tag{4}
\]

For exact mixed matching, (3) gives

\[
\|\Pi h\|\le\delta\|f\|,\qquad
\boxed{\langle\Pi h,S^{-1}\Pi h\rangle\le\delta_w^2\|f\|^2.}
\tag{5}
\]

The weighted constant \(\delta_w\) is sharp as a uniform operator bound over \(f\perp\mathcal M\). The full Schur energy satisfies

\[
\boxed{
\langle h,S^{-1}h\rangle
\le\delta_w^2\|f\|^2
+\varepsilon^{-1}\|(I-\Pi)h\|^2.}
\tag{6}
\]

The unweighted alternative replaces \(\delta_w^2\) by \(\delta^2/m\). Neither constant is bounded by counting the dimensions of \(\Pi\) and \(\mathcal M\).

The lift's size is controlled, but can be exponentially large:

\[
\|T\Pi\|\le\sqrt{\varepsilon/m},\qquad
\|T\Pi S^{-1/2}\|\le m^{-1/2}.
\tag{7}
\]

These follow directly from \(T^*PT=S\). Omitting these factors would turn a small shell error into an unjustified small full-space error.

## What Taylor compression transfers

Let \(F_d\) be the exact row Taylor approximation from the operator-compression theorem, with

\[
\|R_C-F_d\|\le\tau_d
=\frac{\sqrt{1+2(2C)\log(4C)}}{999}
e^{12700(2C)}1000^{-d}.
\]

Let \(\mathcal U_d=\operatorname{ran}F_d+\operatorname{ran}F_d^*\), and denote its orthogonal projection by \(P_{\mathcal U_d}\). Set

\[
\alpha_d=\|(I-Q)P_{\mathcal U_d}\|.
\]

Since \(PT=\iota_AS\), approximation of \(R_C\) gives

\[
\|(I-P_{\mathcal U_d})T\Pi\|
\le\tau_d\sqrt{\varepsilon/m}+\varepsilon,
\]

\[
\boxed{
\delta\le(\alpha_d+\tau_d)\sqrt{\varepsilon/m}+\varepsilon,\qquad
\delta_w\le\frac{\alpha_d+\tau_d}{\sqrt m}+\sqrt\varepsilon.}
\tag{8}
\]

For example, the weighted inequality follows by applying
\(T\Pi S^{-1/2}=-R_CT\Pi S^{-1/2}+\iota_A\Pi S^{1/2}\), then projecting outside \(\mathcal U_d\). This is an actual transfer inequality, with both the approximation error and the inverse amplification explicit. The mixed moment-cost theorem supplies no upper bound for \(\alpha_d\) or \(\delta_w\).

A useful full-energy variant avoids estimating h. Put

\[
\rho_d=\tau_d+\|(I-Q)F_d\|.
\]

For \(f\perp\mathcal M\), self-adjointness gives
\(\|R_Cf\|\le\rho_d\|f\|\), using \(F_d^*(I-Q)\) to approximate \(R_C(I-Q)\). The exact resolvent identity
\(P^{-1}=I-R_C+R_CP^{-1}R_C\) therefore proves

\[
\boxed{
Q_{\mathrm{total}}(f)
\le(1+\rho_d+\rho_d^2/m)\|f\|^2.}
\tag{9}
\]

One has
\(\rho_d\le\tau_d+\alpha_d(3K_0(2C)^3+\tau_d)\), with \(K_0=345895983\), by the inherited Hilbert–Schmidt kernel bound. This sufficient estimate is crude precisely where whole-range alignment is stronger than inverse-weighted alignment.

## A polynomial whole-range obstruction

The mixed scalar traces vanish linearly at the origin, whereas the canonical scalar rank row contains a square root. This alone is not a Hilbert non-density statement: functions vanishing linearly can approximate \(\sqrt E\) in \(L^2(dE/E)\). The finite Bessel module, however, supplies a quantitative bound.

Write

\[
L=N+65+6K_{\mathrm{ang}},\quad D_{\mathrm{mix}}=2L+1,\quad
q_{\deg}=\lceil3L/2\rceil,\quad\lambda=4\pi C,
\]

\[
k_0=\lambda+2(q_{\deg}+1)+3,\qquad
\mathcal A=6(D_{\mathrm{mix}}+1)k_0(1+D_{\mathrm{mix}}^2),
\qquad
\Gamma=\frac4{\sqrt5}\frac{\mathcal A^{3/2}}C.
\tag{10}
\]

For every \(v\in\mathcal M\), its scalar row obeys

\[
\boxed{|v_0(E)|\le\Gamma E\|v\|_{\mathcal H_C}
\qquad(0\le E\le2C/5).}
\tag{11}
\]

Here is a proof with the actual mixed module. In \(x=1-E/C\), the scalar trace lies in the constrained polynomial-pair Stieltjes space of dimension \(D_{\mathrm{mix}}+1\), with clearing power L, from the mixed-moment theorem. Use its exact cardinal identity on \([3/5,1]\), retaining the L zeros at x = 0 but not the additional zero at x = 1. Its amplitude is \(I_0(\lambda\sqrt x)/I_0(\lambda\sqrt\xi)\) times the positive determinant ratio. Its logarithmic derivative has modulus at most \(k_0\).

Choose a local interval of length \(1/k_0\) containing the point of differentiation and use its Chebyshev extremal nodes. The cardinal derivative argument from [physical-cost-gram.md, equations (16)–(17)](physical-cost-gram.md) gives

\[
\|\partial_x v_0\|_{\infty,[3/5,1]}
\le\mathcal A\|v_0\|_{\infty,[3/5,1]}.
\]

At a maximizer, a one-sided interval of length \(1/(2\mathcal A)\) has modulus at least half the maximum. Since \(dE/E=dx/(1-x)\ge(5/2)dx\),

\[
\|v_0\|_{\infty,[3/5,1]}
\le\frac4{\sqrt5}\sqrt{\mathcal A}\,
\|v_0\|_{L^2(dE/E)}.
\]

Every mixed scalar trace has \(v_0(0)=0\), because
\((\mathsf D_0^kv_n)(0)=4^{-k}v_n(0)=0\). Integrate the E derivative from zero to obtain (11).

Now define the unit Hilbert vector

\[
w_C(E,J)=\mathbf1_{J=0}\sqrt{E/C}
\quad(0<E<C).
\]

If \(v=Qw_C\), then \(\|v\|\le1\). For
\(0<E\le E_*=(4C\Gamma^2)^{-1}\), (11) gives
\(|v_0(E)|\le\tfrac12\sqrt{E/C}\). For the parameters here \(E_*\le2C/5\). Consequently

\[
\boxed{\|(I-Q)w_C\|\ge\frac1{4C\Gamma}
=\frac{\sqrt5}{16\mathcal A^{3/2}}.}
\tag{12}
\]

This direction belongs to the actual symmetric Taylor space, not just its polynomial envelope. The canonical kernel displayed in [concentration-transfer.md, equation (5)](concentration-transfer.md) gives the exact scalar decomposition

\[
(R_Cf)_0(e)
=12\sqrt e\,\langle g_C,f\rangle+\text{an entire function of e vanishing at zero},
\qquad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\]

The continued central term is absent in the scalar output row; the intact cosine bracket is entire in e and begins at order e. Hence for every finite d,

\[
(F_df)_0(e)=12\sqrt e\,\langle g_C,f\rangle
+\sum_{\ell=1}^{\lfloor(d+1)/2\rfloor}e^\ell b_\ell(f).
\]

Choose a scalar Hilbert test orthogonal to these finitely many integer powers, but not to \(\sqrt e\). Applying \(F_d^*\) to it gives a nonzero multiple of \(g_C\). Thus \(w_C\in\operatorname{ran}F_d^*\subset\mathcal U_d\), and (12) implies

\[
\boxed{\alpha_d\ge\frac{\sqrt5}{16\mathcal A^{3/2}}
\qquad\text{for every finite Taylor degree d}.}
\tag{13}
\]

When \(N,K_{\mathrm{ang}}=O(a)\), \(\mathcal A=O(a^4)\). The right side is therefore \(\Omega(a^{-6})\). No choice of Taylor degree makes whole-space alignment exponentially accurate for this linearly growing mixed family.

Equation (13) does not give a lower bound for \(\delta\) or \(\delta_w\): \(w_C\) need not be a dangerous mode. For a compensated lift, the scalar equation near zero instead reads
\((T\eta)_0(e)=-12\langle g_C,T\eta\rangle\sqrt e+O(e)\). Whether that coefficient is small on the relevant low spectral subspace is additional operator information, not a consequence of matching the mixed moments.

There is a finite constant for this last statement. The exact scalar kernel and the elementary real cosine bound give

\[
|R_{0J}(e,E)-12\mathbf1_{J=0}\sqrt{eE}|
\le\frac{4\pi^4}{3}eE<130eE.
\]

Indeed \(|S(0,J;s)|\le s\), the intact bracket is bounded by \(4\pi^2eE/s^2\), and summing the remaining factor two uses \(\sum s^{-2}=\pi^2/6\). For a nonzero lift \(u=T\eta\), its low scalar equation consequently has

\[
u_0(e)=A(u)\sqrt e+r_u(e),\quad
A(u)=-12\langle g_C,u\rangle,\quad
|r_u(e)|\le h_Ce\|u\|,\quad
h_C=130\sqrt3(2C)^{3/2}.
\]

Applying (11) to \(Qu\), and integrating over
\(0<e\le |A(u)|^2/[4(h_C+\Gamma)^2\|u\|^2]\), yields

\[
\boxed{\operatorname{dist}(u,\mathcal M)
\ge\frac{|A(u)|^2}{4(h_C+\Gamma)\|u\|}.}
\tag{13a}
\]

This integration interval is inside \(e\le2C/5\) here: use \(|A(u)|\le12\sqrt C\|u\|\) and the stated \(h_C\). For \(N,K_{\mathrm{ang}}=O(a)\), exponential approximation of normalized actual lifts would in particular require an exponentially small scalar overlap \(A(u)\). No lower bound for that overlap on an actual bad mode has been established.

## A finite inverse-weighted certificate

The whole-range obstruction can be avoided at the level of a certificate by retaining the actual inverse weights. Suppose \(\tau_d<m\), and use the symmetric approximation from the operator theorem:

\[
\widetilde P_d^{-1}=I+UM_dU^*,\qquad U^*U=I,
\qquad
\|P^{-1}-\widetilde P_d^{-1}\|\le
e_d=\frac{\tau_d}{m(m-\tau_d)}.
\]

This is exactly the finite inverse perturbation bound in [operator-compression.md, equations (3) and (6)](operator-compression.md), with its proved finite lower gap. It does not insert the sharp asymptotic inverse exponent into a fixed-scale error bound.

Here U spans \(\mathcal U_d\), and \(M_d\) is symmetric; it is not necessarily positive. With the mixed synthesis map \(\Phi\) and Gram matrix G above, define the finite cross-Gram matrix

\[
B_d=U^*\Phi,\qquad
C_d=I-B_dG^{-1}B_d^*\succeq0.
\]

No orthogonality of the original mixed basis is assumed: \(G^{-1}\) is essential. If the compression itself is supplied through independent, nonorthogonal generators Y with \(H=Y^*Y\) and \(\widetilde P_d-I=YAY^*\), use

\[
U=YH^{-1/2},\qquad
M_d=(I+H^{1/2}AH^{1/2})^{-1}-I,\qquad
B_d=H^{-1/2}Y^*\Phi.
\]

Linear dependencies must first be removed, or the equivalent operations performed on the Gram range. Changing the mixed basis by an invertible matrix leaves \(B_dG^{-1}B_d^*\) unchanged. Orthogonal changes of U only conjugate the finite matrices.

Set

\[
\boxed{\nu_d=
1+\max\{0,\lambda_{\max}(C_d^{1/2}M_dC_d^{1/2})\}.}
\tag{14}
\]

Then the following is an exact finite-parameter energy certificate for every exactly matched f:

\[
\boxed{Q_{\mathrm{total}}(f)\le(\nu_d+e_d)\|f\|^2.}
\tag{15}
\]

To prove it, let \(L_d=(I-Q)U\), so \(L_d^*L_d=C_d\). The compression of the proxy inverse to \(\mathcal M^\perp\) is \(I+L_dM_dL_d^*\); this subspace need not be invariant under the uncompressed proxy inverse. Polar decomposition on the support of \(C_d\) identifies the nonzero perturbation eigenvalues with those of \(C_d^{1/2}M_dC_d^{1/2}\), with zero eigenvalues added on its kernel. The remaining infinite-dimensional complement has eigenvalue one, giving exactly (14). The resolvent error adds \(e_d\|f\|^2\).

For imperfect mixed moments, let \(d_\ell=\ell^*G^{-1}\ell=\|Qf\|^2\). The same argument and the triangle inequality in the true inverse norm give

\[
\boxed{
\sqrt{Q_{\mathrm{total}}(f)}
\le\sqrt{\nu_d+e_d}\sqrt{\|f\|^2-d_\ell}
+m^{-1/2}\sqrt{d_\ell}.}
\tag{16}
\]

Thus finite-moment errors, inverse approximation errors, and the missing alignment are separated quantitatively.

The matrix in (14) is the precise unevaluated term. The mixed-moment theorem bounds a source functional in a weighted shell norm; it supplies neither \(B_d\) nor the positive spectrum of the inverse-weighted matrix. Formula (13) does not obstruct (15), because a poorly approximated direction can have harmless or negative correction weight in \(M_d\). Replacing that weighted matrix by its dimension or by the whole-range gap loses this distinction.

Here G is the Hilbert Gram matrix of the mixed rows on the whole \(\Omega_C\). It is not their weighted shell cost Gram matrix; substituting the latter would invalidate (14) and (16).

Only Hilbert rows may be appended to \(\Phi\). In particular, a value-one thermal window has a scalar constant at zero and is not in \(L^2(dE/E)\); it cannot be inserted into this Gram matrix. Its common moment or the actual threshold requires the separate ordinary-domain or smoothed-row treatment.

## Required exponential scale

For the proved mixed fit \(N=K_{\mathrm{ang}}=\lfloor a/256\rfloor\), its reserve rate gives a concrete Hilbert-norm scale. If \(\ell_0=41/200\) and \(u_0=21/100\), the inherited source and cumulative measure bounds imply

\[
\|n_a\|\le1100\sqrt3\,a b^{3/2}e^{4\pi\sqrt{ab}},
\]

\[
\|H\|_{\mathrm{shell}}\le
\epsilon_0\sqrt{3u_0^2/\ell_0}\,
a^{-19/2}e^{4\pi\sqrt{u_0}\,a}.
\]

Therefore

\[
\limsup_{a\to\infty}a^{-1}\log\|f\|
\le z:=4\pi\sqrt{21/100}-\frac9{64}<2\pi.
\tag{17}
\]

The source's exponent \(4\pi/\sqrt{10}\) is smaller than this bound. In the finite matrix route, a sufficient additional estimate for the remote-tail energy criterion in [relative-control.md, equation (5)](relative-control.md) is

\[
\limsup a^{-1}\log(\nu_d+e_d)<2(2\pi-z).
\tag{18}
\]

The Taylor theorem allows \(e_d\) to meet any prescribed exponential error by taking \(d=O(a)\). It does not bound \(\nu_d\).

For comparison, if one could prove
\(\alpha_d+\tau_d\le e^{-\eta a+o(a)}\), then (9), the polynomial norm bound on \(F_d\), and the sharp asymptotic lower bound \(m=e^{-(2\pi+o(1))a}\) from [inverse-rate.md, equations (2) and (7)](inverse-rate.md) would give

\[
\limsup a^{-1}\log\sqrt{Q_{\mathrm{total}}(f)}
\le z+\max\{0,\pi-\eta\}.
\tag{19}
\]

Thus \(\eta>z-\pi\) would suffice for a strict rate below \(2\pi\). But (13) rules out this particular whole-range premise for linearly growing mixed orders. The needed weaker estimate is the inverse-weighted one in (18), or a corresponding direct bound for (4), not an exponentially small whole Taylor-range gap.

The value \(2\pi\) here is the threshold of the available sufficient remote-tail estimate. An energy bound above it does not prove physical infeasibility, and a bound below it still leaves the actual threshold equation and the remaining completion requirements.

## Review and remaining term

The Schur transfer, lift normalization, and inverse-weighted finite matrix formula were independently derived. The scalar origin derivative bound and extraction of \(w_C\) from the actual Taylor adjoint range were checked separately. A further full read-only audit passed the assembled argument against the cited operator-compression and mixed-moment inputs, including the source and reserve scales. The finite matrix formula was checked for a nonorthogonal mixed basis, singular \(C_d\), and indefinite \(M_d\); it is a quadratic compression to \(\mathcal M^\perp\), which need not be invariant. These reviews establish the conditional certificate formulas, not any numerical value of \(B_d\), \(\nu_d\), or the dangerous-mode overlap.

The present quantitative conclusion is (3)–(8) and (14)–(16), together with the concrete obstruction (13) to a stronger unweighted route. The unresolved term is the actual inverse-weighted cross-Gram spectrum in (14), or equivalently sufficient control of the mixed span on the dangerous compensated lifts. No heavy quadrature, canonical-kernel evaluation, or new \(\kappa\) claim is part of this note.
