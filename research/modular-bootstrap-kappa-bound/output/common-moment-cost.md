# Cost of the common thermal moment

Date: 2026-09-23. The growing physical moment construction can impose the additional value-one thermal condition
\(\langle w_{32,C},n_a+r_a\rangle=-s\) at the same strictly negative relative-reserve exponent. For \(s=6\), this sets the necessary residual \(\mathcal D_6\) in [riesz-threshold.md](riesz-threshold.md) to zero exactly. Adding the existing three-row angular correction preserves this equality and the entire matched thermal family. Neither operation is an exact evaluation or completion of the full inverse threshold.

The proof uses the exact positive Stieltjes interpolation argument of [physical-moment-cost.md](physical-moment-cost.md), with one prescribed zero removed. It also supplies a finite Gram update for the actual-source Riesz output; it does not replace source integrals by asymptotic evaluations.

## Statement

Fix

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14,
\qquad C=\gamma a,\qquad a\ge100.
\]

Let \(n_a\,d\omega\) be the actual all-spin vacuum-only deletion source, with its inherited signed-source bound, and let \(H_a\) be the same critical reserve as in the physical moment theorem. The theta addition and separate marker atoms are excluded from this source. For \(x=1-E/C\), write

\[
w_n(x)=\frac{P_n(x)-Q_{n+1}(x)}{d_n},\qquad
v_n(x)=w_n(x)-w_{n+1}(x),
\]

\[
P_n(x)=x^{n/2}I_n(\pi a\sqrt x),\quad
Q_n(x)=x^{-n/2}I_n(\pi a\sqrt x),\quad
d_n=I_n(\pi a)-I_{n+1}(\pi a)>0.
\tag{1}
\]

All these functions have their entire power-series continuations in \(x\). In particular \(w_n(1)=1\) and \(v_n(1)=0\). Set

\[
L=N+33,\qquad D=2N+67=2L+1,\qquad
\mathcal W_N=\operatorname{span}\{w_{32},v_{32},\ldots,v_{32+N}\}.
\]

For every real \(s\), there is a real signed scalar shell numerator \(r_a^{\,s}\), vanishing outside \(a/5<E<21a/100\), such that

\[
\boxed{\langle v_{n,C},n_a+r_a^{\,s}\rangle=0
\quad(32\le n\le32+N),\qquad
\langle w_{32,C},n_a+r_a^{\,s}\rangle=-s.}
\tag{2}
\]

Every pairing of numerators includes the reference measure \(d\omega\). Let

\[
F_*=\frac{\sqrt{21}}{10}+\frac1{10},\qquad
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},\qquad
w_{\min}=4\pi(F_*-M_\gamma),\qquad
w_{\rm th}=4\pi F_*-\pi.
\]

The minimum relative cost of (2) is at most

\[
\boxed{\mathcal E_{N,a,s}:=
\frac{5000\,3^{10}}{\epsilon_0}
a^{10}D^4\,82^D
\left(33a^3e^{-w_{\min}a}
+|s|e^{-w_{\rm th}a}\right),\qquad
\epsilon_0=(2^{20}66^6)^{-1}.}
\tag{3}
\]

Since \(w_{\rm th}>w_{\min}>3/5\), for every fixed \(s\), or every \(s(a)\) with \(\log(1+|s(a)|)=o(a)\), the upper logarithmic cost rate at \(N(a)=\lfloor\theta a\rfloor\) is still

\[
2\theta\log82-w_{\min}.
\tag{4}
\]

For \(|s|\le6\), the simpler all-\(a\ge100\) bound is

\[
\mathcal E_{N,a,s}\le
\frac{170000\,3^{10}}{\epsilon_0}
a^{13}D^4\,82^D e^{-w_{\min}a}.
\tag{5}
\]

The explicitly defined Riesz profile below has at most a further polynomial cost factor. In particular, \(N(a)=\lfloor a/16\rfloor\), \(s=6\) retains the strict rate \(<-3/80\) for that explicit profile.

## Independence and exact module

The elementary telescoping relation gives

\[
\mathcal W_N=\operatorname{span}\{w_{32},w_{33},\ldots,w_L\}.
\tag{6}
\]

These \(N+2\) functions are strictly independent. A relation in the first displayed basis, evaluated at \(x=1\), first sets the \(w_{32}\) coefficient to zero. The exact independence of the adjacent physical windows then sets every other coefficient to zero. Analyticity makes their restrictions independent on the open scalar shell as well. Multiplication by any of the positive physical weights does not change this assertion.

Let \(I=[4/25,1/5]\), \(\lambda=\pi a\), and

\[
S_\lambda(x)=\frac{I_1(\lambda\sqrt x)}
{\sqrt x I_0(\lambda\sqrt x)}
=\frac2\lambda\sum_{j\ge1}
\frac1{x+j_{0,j}^2/\lambda^2}.
\]

The Bessel recurrence and its polynomial degree bounds are identical to those in the base moment theorem. Every \(f\in\mathcal W_N\) obeys

\[
g(x):=\frac{x^Lf(x)}{I_0(\lambda\sqrt x)}
=p(x)+q(x)S_\lambda(x),\qquad
\deg p\le\lfloor3L/2\rfloor,\quad
\deg q\le\lceil3L/2\rceil.
\tag{7}
\]

For clarity, the largest new term is still \(Q_{L+1}\). If
\(P_n=U_n I_0+V_n\sqrt x I_1\), then

\[
\frac{x^L(P_n-Q_{n+1})}{I_0}
=x^LU_n-x^{L-n-1}U_{n+1}
+\bigl(x^{L+1}V_n-x^{L-n}V_{n+1}\bigr)S_\lambda.
\]

At \(n=L\), divisibility of \(U_{L+1}\) by \(x\) clears the apparent negative power. This proves (7) with the same clearing exponent and the same two degree bounds as before.

Every \(g\) in (7) has its prescribed \(L\)-fold zero at zero. There is now no prescribed zero at \(x=1\). The full Markov space has dimension \(3L+2\); the positive confluent determinant shows that the \(L\) zero constraints are independent, leaving a constrained space of dimension \(2L+2=D+1\).

For \(D+1\) distinct shell nodes \(\xi_j\), let \(\psi_j\) be its exact cardinal functions. The same positive determinant integral, with only the zero-node confluence retained, gives

\[
|\psi_j(x)|\le(x/\xi_j)^L|\ell_j(x)|,\qquad x\ge1/5,
\tag{8}
\]

where \(\ell_j\) is the ordinary polynomial cardinal function. The former factor \((1-x)/(1-\xi_j)\) is absent because the node at one has been removed. In particular, (8) remains valid at \(x=1\).

With \(h(x)=e^{-\lambda\sqrt x}f(x)\), multiply the cardinal identity by
\(x^{-L}e^{-\lambda\sqrt x}I_0(\lambda\sqrt x)\). The clearing powers cancel, and \(e^{-z}I_0(z)\) is decreasing for \(z>0\). Thus

\[
|h(x)|\le\sum_{j=0}^D|\ell_j(x)|\,|h(\xi_j)|,\qquad
1/5\le x\le1.
\]

The perturbed Chebyshev-node proof in the base theorem consequently applies without change:

\[
\boxed{\|h\|_{L^\infty[3/5,1]}
\le5000D^4\,82^D\|h\|_{L^1[I]}.}
\tag{9}
\]

This is an exact inequality for all coefficient combinations. It does not use a fixed-order Bessel approximation, bounded coefficient conditioning, or an assertion of total positivity for the original physical window sequence.

## Target and reserve

The augmented target functional on \(\mathcal W_N\) is

\[
\mathcal L_{a,s}(f)
=-\sum_J\int f(1-E/C)n_{a,J}(E)\,d\omega_J(E)-s f(1).
\tag{10}
\]

It gives the usual source target on every adjacent window and subtracts \(s\) on every value-one window. The exact source estimate from the physical moment theorem gives

\[
|\mathcal L_{a,s}(f)|
\le\left[33a^3e^{4\pi M_\gamma a}
+|s|e^{\pi a}\right]\|h\|_{L^\infty[3/5,1]}.
\tag{11}
\]

The endpoint factor is \(f(1)=e^{\pi a}h(1)\); discarding this factor would give an incorrect threshold-target estimate. The full all-spin source, its signed remainder, and scalar integrability are included in the first term of (11).

The actual scalar-shell denominator remains

\[
\mathcal D_a(f)=\int_{a/5}^{21a/100}
H_{a,0}(E)|f(1-E/C)|\,\frac{dE}{E}
\ge\frac{\epsilon_0}{3^{10}a^{10}}
e^{4\pi F_*a}\|h\|_{L^1[I]}.
\tag{12}
\]

Combining (9), (11), and (12) proves (3) as an upper bound on the exact weighted dual norm. Finite-dimensional independence ensures that the data are consistent, and weighted \(L^1\) duality attains them by a real bounded relative profile. This establishes (2). For (5), use \(w_{\rm th}>w_{\min}\) and \(33a^3+6\le34a^3\). The strict rate in (4) uses the same rational bounds \(w_{\min}>3/5\), \(\log82<9/2\) as the original theorem.

## Explicit augmented Riesz output

Use the basis \((v_{32},\ldots,v_{32+N},w_{32})\). Its shell-weighted functions are \(k_i=\rho_a h_i\), including \(k_w\) for the final row. The positive Gram matrix and exact source target are

\[
G_+=
\begin{pmatrix}G&\alpha\\ \alpha^{\mathsf T}&\beta_w\end{pmatrix},
\qquad
b_+=\binom{b}{c_w-s},
\]

\[
\alpha_i=\int_I k_i k_w\,dx,\qquad
\beta_w=\int_I k_w^2\,dx,\qquad
b_i=-\langle v_i,n_a\rangle,\quad
c_w=-\langle w_{32},n_a\rangle.
\tag{13}
\]

Strict independence makes \(G_+\) positive definite. Its Schur complement is

\[
\delta_w=\beta_w-\alpha^{\mathsf T}G^{-1}\alpha>0.
\]

Writing \(z_0=\sum_i(G^{-1}b)_i k_i\) for the original Riesz profile, set

\[
k_\perp=k_w-\sum_i(G^{-1}\alpha)_i k_i,\qquad
\mathcal D_s=s-c_w+\alpha^{\mathsf T}G^{-1}b.
\]

Then the exact updated profile is

\[
\boxed{z_s=z_0-\frac{\mathcal D_s}{\delta_w}k_\perp,\qquad
r_{a,0}^{\,s}(E)=H_{a,0}(E)z_s(1-4E/a).}
\tag{14}
\]

Set it to zero off the scalar shell and at the endpoints. The orthogonality of \(k_\perp\) to all original \(k_i\) proves the old moments are unchanged, and \(\int k_wk_\perp=\delta_w\) proves the new moment in (2). Also

\[
\boxed{B_+^2:=b_+^{\mathsf T}G_+^{-1}b_+
=b^{\mathsf T}G^{-1}b+\frac{\mathcal D_s^2}{\delta_w}
=\|z_s\|_{L^2[I]}^2.}
\tag{15}
\]

These are formulas for the actual source vector. Using only the denominator-one vector gives only its corresponding approximate source match until the rigorous remainder is included.

## New derivative constant

The pointwise Riesz bound needs a degree constant for the augmented space. It must not be obtained by using the old degree without checking the lost factor. Put \(q_*=\lceil3L/2\rceil\) and \(A=4/25\).

The exact cardinal amplitude for \(h\) is now

\[
B_j(x)=
\frac{e^{-\lambda\sqrt x}I_0(\lambda\sqrt x)}
{e^{-\lambda\sqrt{\xi_j}}I_0(\lambda\sqrt{\xi_j})}
R_j(x),
\]

where \(R_j\) is the same positive determinant average of \(q_*+1\) reciprocal factors. The factor \((1-x)/(1-\xi_j)\) is absent. Therefore, throughout \(I\),

\[
|(\log B_j)'|\le\frac{q_*+2}{A}\le5D.
\tag{16}
\]

Indeed \(q_*\le3D/4-1/4\), so the middle term is at most
\(75D/16+175/16\le5D\) for \(D\ge35\); here \(D\ge67\). The physical weight still obeys \(0<(\log\rho_a)'<a+10/3\). The exact local cardinal differentiation proof thus gives

\[
\|z'\|_\infty\le M_+\|z\|_\infty,\qquad
M_+=6(D+1)(5D+a+4)(1+D^2)
\tag{17}
\]

for every augmented weighted function \(z\). Integrating the triangular lower envelope at its maximum gives

\[
\|z\|_\infty\le\sqrt{3M_+}\|z\|_2.
\]

Consequently,

\[
\boxed{\|r_a^{\,s}/H_a\|_\infty
\le\sqrt{3M_+}\,B_+
\le\sqrt{3M_+/25}\,\mathcal E_{N,a,s}.}
\tag{18}
\]

The final inequality uses \(B_+\le\sqrt{|I|}\) times the exact \(L^1\) dual cost, with \(|I|=1/25\). For \(N=\lfloor\theta a\rfloor\), \(M_+\) is polynomial in \(a\), proving the claimed Riesz rate. In the finite diagnostic \(a=200,N=12\), the required degree is \(D=91\), not 90.

## Three-row extension

Let \(\Psi_a\) and \(q_a\) be the angular row and explicit spin-balanced correction of [spinning-moment-correction.md](spinning-moment-correction.md). That result proves, for every sufficiently large \(a\), that \(\Psi_{a,0}=0\), \(\Psi_{a,1}=\Psi_{a,-1}\) is nonzero on the selected bump interval, and

\[
\langle\Psi_a,n_a+r_a^{\,s}+q_a\rangle=0,\qquad
\langle F(E),q_a\rangle=0
\]

for every energy-only test \(F\), since \(r_a^{\,s}\) is scalar and \(q_a\) has zero ordinary energy pushforward. In particular, \(q_a\) preserves the newly imposed value-one moment exactly.

The actual moment family \(\mathcal W_N\cup\{\Psi_a\}\) is strictly independent on this three-row region. Restriction of a relation to the scalar row first makes its \(\mathcal W_N\) component vanish; scalar independence eliminates its coefficients. Restriction to row one then eliminates the coefficient of \(\Psi_a\). Positive reserve weights preserve this independence.

The angular correction has relative cost rate \(-\delta_{\rm ang}\), with the already proved \(\delta_{\rm ang}>3/5\). Hence the explicit sum \(\widetilde r_a^{\,s}=r_a^{\,s}+q_a\) satisfies all \(N+3\) constraints and

\[
\boxed{\limsup_{a\to\infty}a^{-1}\log
\|\widetilde r_a^{\,6}/H_a\|_\infty
\le\max\{\log82/8-w_{\min},-\delta_{\rm ang}\}
<-3/80,\quad N=\lfloor a/16\rfloor.}
\tag{19}
\]

This assertion uses the explicit scalar Riesz output plus the explicit angular bump. It does not assert a pointwise estimate for an independently chosen joint three-row Gram minimizer. The angular part has a sufficiently-large-\(a\) quantifier; it is not automatically a numerical statement at \(a=200\).

## Relation to the true threshold

For either output in (2) or (19), put \(y=n_a+r\), \(\sigma=P_C^{-1}y\), and \(\theta(y)=\mathfrak a(\sigma\,d\omega)\). The exact identity from the threshold note now reduces to

\[
\boxed{\theta(y)-s
=-\langle K W,P_C^{-1}y\rangle,\qquad
|\theta(y)-s|\le\mathcal T_C\sqrt{Q(y)},}
\tag{20}
\]

where \(W=\mathbf1_{\Omega_C^c}w_{32,C}\), \(KW=\mathbf1_{\Omega_C}\mathcal RW\), and
\(\mathcal T_C\le e^{-4\pi C+O(\log C)}\). This is the available control of the true remainder row \(u_C+w_{32,C}\); the sign is a sum, not \(u_C-w_{32,C}\).

No upper bound for \(Q(y)\) is supplied by the relative-reserve estimate, so (20) does not currently give a small absolute threshold defect. Even an independently established root-energy exponent \(r>4\pi\gamma\) would give only the upper exponent \(r-4\pi\gamma\) for that defect. Thus setting the common moment removes a necessary energy witness and prepares a better specified threshold problem; it does not solve that problem.

In particular, the previous scalar endpoint argument for independence of the true threshold row no longer applies unchanged. Previously every selected window vanished at \(E=0\), whereas \(u_{C,0}(0)=-1\). The augmented space contains \(w_{32,C}(0)=1\), so this endpoint distinction has been consumed. A further exact threshold correction preserving the new moment requires a new independence and quantitative capacity estimate for the actual remainder row, or a direct controlled evaluation of (20). No such estimate is assumed here.

The subsequent [augmented threshold theorem](augmented-threshold-capacity.md) proves the required strict independence by entire continuation and supplies an attained optimal correction quotient. Its asymptotic capacity bound remains open, so it does not upgrade the reserve certificate here to affordable true-threshold completion.

## Finite certificate route

The stored refined matrix, single-window cross vector, and single-window source moment already determine every entry of (13) except \(\beta_w\). Therefore one additional validated integral of \(k_w^2\) suffices to evaluate this augmentation at \(a=200,N=12,s=6\). The original Gram and source certificates need not be recomputed.

For the actual-source error, let \(b=b^{(1)}+\Delta b\), \(c_w=c_w^{(1)}+\Delta c_w\), and \(t=G^{-1}\alpha\). The exact block norm is

\[
\|\Delta b_+\|_{G_+^{-1}}^2
=\|\Delta b\|_{G^{-1}}^2
+\frac{(\Delta c_w-t^{\mathsf T}\Delta b)^2}{\delta_w}.
\]

The existing componentwise source estimate gives

\[
E_+^{\rm up}=
\sqrt{(E_{\rm base}^{\rm up})^2+
\frac{(T_a^{\rm up})^2
\left(K_w+\sum_i|t_i|K_i\right)^2}{\delta_w}}
\tag{21}
\]

as a valid upper bound for this error norm. Here \(K_i\), \(K_w\), and \(T_a^{\rm up}\) are the uniform source-window and vacuum-remainder bounds from the existing certificate. Combining a validated enclosure of the denominator-one augmented norm \(B_+^{(1)}\) with (18) gives

\[
\|r_a^{\,s}/H_a\|_\infty
\le\sqrt{3M_+}\bigl(B_+^{(1)}+E_+^{\rm up}\bigr).
\tag{22}
\]

The companion source [verify-common-moment.py](verify-common-moment.py) and [record](common-moment-certificate.json) implement this narrow diagnostic. Its scope is the augmented finite moment problem; neither a successful reserve bound nor a positive Schur complement certifies the actual inverse threshold or the full compact energy.

## Finite result

At \(a=200\), \(N=12\), and \(s=6\), the verified \(14\times14\) augmentation uses exactly one new integral, \(\beta_w\), and retains all original source and Gram records unchanged. With python-flint 0.9.0, FLINT 3.6.0, one thread, 768 working bits, and a requested 520-bit quadrature tolerance, the saved outward balls prove

\[
\delta_w>0,\qquad
1.56611885\times10^{-6}<W_+<0.034384647,\qquad
\boxed{\|r_{200}^{\,6}/H_{200}\|_\infty<0.029777978<0.03.}
\tag{23}
\]

Here \(W_+\) is the actual-source optimal relative cost for these fourteen moments, and the last inequality applies to the explicitly defined actual-source Riesz output. The source remainder in the augmented quadratic norm is bounded by \(4.071\times10^{-104}\), whereas the leading augmented norm is about \(3.13224\times10^{-7}\).

Thus this construction occupies less than three percent of the full reserve while eliminating the omitted common moment exactly. The displayed upper bounds do not certify the smaller \(0.001\) budget. Since the certified lower cost is below \(0.001\), they do not prove that the smaller budget is impossible. The certificate's two original-budget booleans are tests of sufficient upper bounds and must be interpreted this way.

The new scalar Gram entry has about 539 internal accuracy bits. Its Schur complement is only about \(1.21149\times10^{-35}\) times that entry, so the direct Schur-expression interval is much wider relatively. This is interval propagation through cancellation, not an assertion that the input data intrinsically contain only the resulting 56 bits. Independent full augmented-matrix inversion yields narrower enclosures and confirms the same strict bounds (23).

The finite audit checked the single-window formula and analyticity flag, source-target sign, Schur update, exact remainder norm, coefficient consistency, and precision-preserving serialization. A pure-arithmetic replay at 896 bits used zero new integrals. A separate 1024-bit calculation inverted the stored augmented matrix directly, without importing the verifier, and reproduced (23) using the independent inverse-diagonal triangle remainder. A second independent direct-matrix check at 896 bits also agrees. All dependency hashes remained unchanged.

The saved coefficient vector is explicitly labeled as the denominator-one coefficient vector. Formula (14) and the source-error bounds control the exact actual-source vector; the approximate coefficients alone do not match the full source. Likewise the saved quantity named threshold residual is the base-profile common-moment residual canceled by (14), not a computed true inverse-threshold defect of the augmented profile.

The accepted working verifier has SHA-256 `9de32839e5e38e9980ceaf11ca0ab0cd95628cbeddab2718772671a1936eba33`; the record has SHA-256 `ddcb32978e480d5bb61211bb38cfffd6ad8486f32693bdca054f5aa8ca9f4725`.

Both files were promoted without changing their bytes. From the repository root, replay the saved integral and all arithmetic into a separate file:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-common-moment.py --replay research/modular-bootstrap-kappa-bound/output/common-moment-certificate.json --output /tmp/common-moment-replay.json
```

This performs zero quadrature and preserves the canonical record. Omitting `--replay` recomputes the single new Gram integral; pass a separate `--output` path. The root replay after promotion reproduced the strict profile bound below 0.03. The recorded original work-directory paths are provenance; input hashes determine dependency identity.

## Review status

An independent derivation, with a second algebraic check, confirmed the unchanged clearing power, the loss of exactly one prescribed zero, strict scalar independence, the new degree \(2N+67\), the endpoint factor in (11), and the unchanged exponential rate. The complete analytic argument (1)–(22) passed [independent review](../work/common-moment-review.md), including a second check of the new derivative and Riesz constants. The finite arithmetic validation and independent replays are recorded separately above. No true-threshold, full-energy, or spectrum feasibility conclusion follows from either review.
