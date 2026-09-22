# Three-denominator source enclosure for the mixed row profile

Date: 2026-09-23. This note treats the narrow-shell mixed family in [refined row cost](row-cost-refinement.md): nonzero rows have ordinary energy degree \(L=\lfloor a/2\rfloor\), while the scalar row has independent square-root degree \(D=\lfloor a/2\rfloor\). The actual-source profile is unchanged, including its proved negative relative-cost rate. The calculation below improves the source approximation used to evaluate its direct field.

Only the first three ordinary vacuum denominators are needed to make the actual-source uncertainty have Hilbert exponential rate strictly below \(\pi\). The continued central source term is bounded separately; no pointwise continued-central evaluator is needed at this accuracy. A fixed kernel denominator cutoff \(Q=256\) also gives a tail with rate below \(\pi\), including either parity of \(D\).

No direct-field center is evaluated here. No inverse-energy, threshold-response, or complete-spectrum conclusion follows.

## Parameter and actual profile

Set

\[
a\ge100,\quad \kappa=\frac1{10},\quad
b=\kappa a,\quad C=\frac a4,\quad
\alpha=\frac9{40},\quad v=\frac6{25},\quad U=va,
\quad L=D=\lfloor a/2\rfloor.
\tag{1}
\]

The source is the actual continuous vacuum deletion
\(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\), on the finitely many integer rows \(|J|\le b\). There are no atoms. Let \(r_a\) be the mixed Legendre output supported in \(I=(\alpha a,U)\), and write \(F_a=n_a+r_a\). Its exact moment equations are

\[
\int E^kF_{a,J}(E)d\omega_J(E)=0
\quad(J\ne0,\ 0\le k\le L),\qquad
\int E^{k/2}F_{a,0}(E)\frac{dE}{E}=0
\quad(0\le k\le D).
\tag{2}
\]

The constant scalar equation is an ordinary finite-mass identity. In particular every row has zero ordinary mass, and \(D\ge1\) gives \(\langle g_C,F_a\rangle=0\). The full continuum operator and its regular part therefore satisfy

\[
\mathcal R_CF_a=\mathcal Q_CF_a,\qquad
\mathcal R_C=\mathcal Q_C+12|g_C\rangle\langle g_C|.
\tag{3}
\]

The same statements hold for the mixed output constructed linearly from any ordinary source with finite mass and the required finite moments on the same source intervals.

Let \(\Pi_J\) be the degree-\(L\) Lebesgue Legendre projection on \(I\) for \(J\ne0\), and the degree-\(D\) Lebesgue projection in \(s=\sqrt E\) on \((\sqrt{\alpha a},\sqrt U)\) for \(J=0\). The projected polynomial is evaluated at the source argument. Substitution of the exact output coefficients gives

\[
\int h(E)F_{a,J}(E)d\omega_J(E)
=\int_0^b[h(t)-(\Pi_Jh)(t)]n_{a,J}(t)d\omega_J(t).
\tag{4}
\]

For a nonzero row the lower integration endpoint is always \(|J|\). The scalar integral is improper at zero but absolutely convergent under the bounds used below. Equation (4) retains the correlation between a source and its own output.

For \(z=(e,j)\), \(e\ge|j|\), define

\[
c_{q,z,J}(E)=
\cos\left(\frac{2\pi\sqrt{(E+J)(e+j)}}q\right)
\cos\left(\frac{2\pi\sqrt{(E-J)(e-j)}}q\right),
\]

\[
W_{Q,z,J}(t)=
2\sum_{q=1}^{Q}\frac{S(j,J;q)}q
[c_{q,z,J}(t)-(\Pi_Jc_{q,z,J})(t)].
\tag{5}
\]

We also use \(W_{\infty,z,J}\), defined by the absolutely convergent series. The action-kernel central term and the subtracted constants disappear by (2). These are the same definitions as [row field evaluation](row-field-evaluation.md), with the independently specified scalar degree.

## Finite vacuum source and separate central uncertainty

The four vacuum seeds are \((E_i,J_i)=(-a,0),(1-a,1),(1-a,-1),(2-a,0)\), with signs \(\varepsilon_i=+1,-1,-1,+1\). Since \(a\ge100\), put \(A_i=-(E_i+J_i)\ge0\), \(B_i=-(E_i-J_i)\ge0\). The finite normal-series approximation through source denominator three is

\[
q^{[3]}_{a,J}(t)=
2\sum_{q=1}^{3}\sum_{i=1}^{4}
\varepsilon_i\frac{S(J,J_i;q)}q
\left[
\cosh\left(\frac{2\pi\sqrt{A_i(t+J)}}q\right)
\cosh\left(\frac{2\pi\sqrt{B_i(t-J)}}q\right)-1
\right].
\tag{6}
\]

It includes no continued central coefficient. Every quantity in (6) is a finite elementary or Kloosterman evaluation. The denominator-one part may instead use the stable sinhc factorization from the companion evaluator.

The exact source decomposition is

\[
q^{\rm vac}_{a,J}(t)=q^{[3]}_{a,J}(t)
+\eta_{a,J}(t)+c_J,
\tag{7}
\]

where the inherited canonical formulas and [vacuum constants (V1)–(V4)](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md) give

\[
|\eta_{a,J}(t)|
\le\frac{64\pi^2}{3}at\,e^{\pi\sqrt{at}},
\tag{8}
\]

\[
c_0=0,\qquad
c_J=-2[Z_{J,1}(1/2)+Z_{J,-1}(1/2)],\qquad
|c_J|\le4C_Z\sqrt{|J|},\quad C_Z=172947960.
\tag{9}
\]

To prove (8), the intact four-seed bracket at denominator \(q\) is at most
\(64\pi^2at\,q^{-2}e^{4\pi\sqrt{at}/q}\).
For \(q\ge4\), its exponential is at most \(e^{\pi\sqrt{at}}\), and
\(\sum_{q\ge4}q^{-2}\le1/3\).
Retaining the variable \(t\) in the exponential, rather than replacing it by \(b\) before pairing, is necessary for the following improvement. On the scalar source row, (8) preserves its factor \(t\) down to zero.

Let \(n_a^{[3]}=-\mathbf1_{0<E\le b}q_a^{[3]}\), and let \(F_a^{[3]}\) denote that source plus its own mixed Legendre output. Both \(F_a\) and \(F_a^{[3]}\) satisfy (2). Thus their difference has zero mass on each row and zero scalar square-root moment. No rank error is missing from the comparison of their full direct \(\mathcal R_C\) fields.

## Uniform paired kernel bound

Put \(C_0=8\pi^4/3\). Define

\[
\rho_E(x)=
\frac{\alpha+v-2x+2\sqrt{(\alpha-x)(v-x)}}{v-\alpha},
\qquad
\rho_s(y)=
\frac{\sqrt\alpha+\sqrt v-2y+
2\sqrt{(\sqrt\alpha-y)(\sqrt v-y)}}{\sqrt v-\sqrt\alpha}.
\tag{10}
\]

The projection evaluation norms may be bounded by

\[
\Lambda_J(t)\le
\begin{cases}
(L+1)^2\rho_E(t/a)^L,&J\ne0,\\
(D+1)^2\rho_s(\sqrt{t/a})^D,&J=0.
\end{cases}
\tag{11}
\]

For every finite \(Q\), and also for \(Q=\infty\),

\[
\boxed{
|W_{Q,z,J}(t)|
\le C_0e[t+U\Lambda_J(t)].
}
\tag{12}
\]

Indeed \(c_q-\Pi_Jc_q=(c_q-1)-\Pi_J(c_q-1)\) and
\(|c_q(E)-1|\le8\pi^2eE/q^2\).
Summing with the canonical prefactor 2, \(|S|/q\le1\), and
\(\zeta(2)=\pi^2/6\) proves (12). The proof uses only that the projection reproduces constants, so the independent scalar degree causes no change.

The factor \(e\) is retained on the complete output cone, including the scalar origin. On the shaped cutoff,

\[
\|e\|_{\mathcal H_C}\le\sqrt{24}\,C^{3/2},
\tag{13}
\]

because \(e\le2C\) and \(\int_{\Omega_C}e\,d\omega\le12C^2\).

## Normal-series source error

Write

\[
R_E=\rho_E(\kappa),\qquad R_s=\rho_s(\sqrt\kappa),\qquad
B_a=\max\{(L+1)^2R_E^L,\ (D+1)^2R_s^D\}.
\tag{14}
\]

The source phases in the normal error are

\[
\pi\sqrt x+\frac La\log\rho_E(x),\qquad
\pi y+\frac Da\log\rho_s(y).
\tag{15}
\]

Both increase through their complete source intervals. In the first, the positive derivative is at least
\(\pi/(2\sqrt\kappa)>9/2\), whereas the negative term is at most
\(10/\sqrt7<4\). For the second, the denominator in the negative derivative obeys

\[
\sqrt{(\sqrt\alpha-\sqrt\kappa)(\sqrt v-\sqrt\kappa)}
>\frac4{25}.
\tag{16}
\]

For example \(\sqrt\alpha>0.474\), \(\sqrt v>0.489\), and
\(\sqrt\kappa<0.317\) give the squared lower bound
\(0.157\cdot0.172=0.027004>16/625\).
The scalar derivative is therefore greater than
\(\pi-25/8>0\).
The latter elementary pi comparison also follows from the Machin bound already certified in the refined-cost theorem.

Combining (8), (11), and this joint monotonicity with
\(\sum_J\int_0^b t\,d\omega_J\le3b^2\) gives the finite quantity

\[
N_a=
64\pi^2ab^2e^{\pi\sqrt{ab}}\,[b+UB_a],
\tag{17}
\]

such that the normal-series contribution to either finite-\(Q\) or complete source-field error is at most \(C_0eN_a\).

The refined-cost theorem proves
\(\log R_E<713/200\) and \(\log R_s<3753/1000\). Consequently

\[
\limsup_{a\to\infty}\frac1a\log N_a
\le\pi\sqrt\kappa+
\frac12\max\{\log R_E,\log R_s\}
<\pi-\frac{347}{2000}.
\tag{18}
\]

For the last comparison, use \(\sqrt\kappa<19/60\) and \(\pi>3\), so
\(\pi(1-\sqrt\kappa)>41/20\).
Even the coarser independent bounds \(R_E<36<e^4\), \(R_s<43<e^4\) would give the weaker sufficient margin \(1/20\).

## Continued central source error

There is no scalar central source term. On the remaining rows,

\[
\rho_E(t/a)\le\rho_E(0)<62.
\]

The source row's reference mass is finite:

\[
\int_{|J|}^b d\omega_J
=\operatorname{arcosh}(b/|J|)
\le\log(2b)\qquad(1\le|J|\le b).
\tag{19}
\]

This bound includes a zero-length endpoint row without difficulty. Since there are at most \(2b\) nonzero rows and \(\sqrt{|J|}\le\sqrt b\),

\[
\sum_{0<|J|\le b}\sqrt{|J|}
\int_{|J|}^b d\omega_J
\le2b^{3/2}\log(2b).
\tag{20}
\]

Define

\[
Z_a=
8C_Zb^{3/2}\log(2b)
[b+U(L+1)^2 62^L].
\tag{21}
\]

Equations (9), (12), and (20) bound the central source contribution by \(C_0eZ_a\), uniformly in the kernel denominator cutoff. This argument does not claim that the central source weights vanish. It bounds them without evaluating the continued coefficients.

Since \(\log62<21/5\),

\[
\limsup_{a\to\infty}\frac1a\log Z_a
\le\tfrac12\log62<\frac{21}{10}<\pi.
\tag{22}
\]

The source central uncertainty is exponentially smaller than the permitted \(e^{\pi a}\) error scale, despite not tending to zero by increasing the normal-series cutoff at fixed \(a\).

Combining all source contributions proves the full direct-field bound

\[
\boxed{
\|\mathcal R_CF_a-\mathcal R_CF_a^{[3]}\|_{\mathcal H_C}
\le C_0\sqrt{24}\,C^{3/2}(N_a+Z_a).
}
\tag{23}
\]

Its upper logarithmic rate is strictly below \(\pi-347/2000\). The scalar rank term is absent on both sides by (2); this is a full \(\mathcal R_C\) comparison, not just a regular-\(\mathcal Q_C\) comparison.

## Kernel tail with either scalar parity

The different projection degrees require care. Put

\[
p_0=\left\lfloor\frac{D+1}{2}\right\rfloor,\qquad
k_0=2p_0,\qquad X(e)=4\pi\sqrt{eU}.
\tag{24}
\]

On a nonzero input row, the energy projection has \(L+1\) interpolation zeros in the shell. The derivative argument in the companion evaluator gives the residual bound

\[
|c_{q,z,J}(t)-\Pi_Jc_{q,z,J}(t)|
\le
\frac{X(e)^{2(L+1)}}{2(2L+2)!q^{2(L+1)}}.
\tag{25}
\]

On the scalar input row, let \(d=D+1\), which may be odd. In the variable \(s=\sqrt E\), the two product-to-sum frequencies are

\[
f_\pm=\frac{2\pi}{q}
(\sqrt{e+j}\pm\sqrt{e-j}).
\]

For every integer \(d\ge2\),

\[
\left|\frac{d^d}{ds^d}c_{q,z,0}(s^2)\right|
\le\frac{|f_+|^d+|f_-|^d}{2}
\le\frac{(4\pi\sqrt e/q)^d}{2}.
\tag{26}
\]

The final step uses
\(|f_+|^2+|f_-|^2=16\pi^2e/q^2\)
and the elementary power inequality with exponent \(d/2\ge1\). Orthogonality supplies \(d\) sign-changing interpolation zeros for the degree-\(D\) projection. Rolle's remainder therefore gives

\[
|c_{q,z,0}(t)-\Pi_0c_{q,z,0}(t)|
\le\frac{X(e)^d}{2d!q^d}.
\tag{27}
\]

This argument retains the odd derivative when \(D\) is even. It does not apply a lower-order interpolation remainder to a polynomial of excessive degree.

For \(z\in\Omega_C\), one has
\(X(e)\le(22/5)a\), while \(k_0+1>a/2\).
For every \(q\ge16\), this implies \(X(e)/q<k_0+1\).
Thus \( [X(e)/q]^k/k!\) decreases for all integers \(k\ge k_0\).
Both orders in (25) and (27) are at least \(k_0\), so either residual is bounded by

\[
\frac{X(e)^{k_0}}{2k_0!q^{k_0}}.
\]

The actual source total variation is at most
\(M_a=3300ab^2e^{4\pi\sqrt{ab}}\).
After the canonical factor 2 cancels the displayed \(1/2\), any integer kernel cutoff \(Q\ge16\) obeys

\[
\boxed{
\mathcal T_{a,Q}(e)=
\frac{M_a X(e)^{k_0}}
 {k_0!(k_0-1)Q^{k_0-1}}
\ \ge\
|(\mathcal Q^{>Q}F_a)_j(e)|.
}
\tag{28}
\]

The source-only improvement uses the exact mixed Legendre output through (4). No \(62^L\) or \(124^D\) factor enters this tail.

Its retained \(e^{p_0}\) gives

\[
\|\mathcal Q^{>Q}F_a\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C).
\tag{29}
\]

As \(a\to\infty\), \(k_0/a\to1/2\). At the fixed cutoff \(Q=256\), Stirling's formula gives the upper tail rate

\[
r_K=
4\pi\sqrt\kappa+
\frac12\left[1+\log\frac{8\pi\sqrt{v/2}}{256}\right]
<4\pi\sqrt\kappa-1
<\pi-\frac{17}{105}.
\tag{30}
\]

For the first strict inequality use
\(8\pi\sqrt{v/2}<44/5\), whose ratio to 256 is below \(1/25\), and \(\log25>3\). For the second use
\(4\sqrt\kappa-1<4/15\) and \(\pi<22/7\).

## Finite center and complete error

Define the finite source-and-kernel center

\[
V_{Q,3}(z)=
-\sum_{|J|\le b}\int_0^b
q^{[3]}_{a,J}(t)W_{Q,z,J}(t)d\omega_J(t).
\tag{31}
\]

Only source denominators 1, 2, 3 and kernel denominators up to \(Q\) occur. All source/output dependence remains inside the mixed projection residual. Equation (31) is a formula for a finite computation, not a claimed small main value.

Split the actual field into its actual-source kernel tail and its finite-\(Q\) part. Then replace the source only inside that finite part. The previous bounds prove

\[
\boxed{
\|\mathcal R_CF_a-V_{Q,3}\|_{\mathcal H_C}
\le
\sqrt{6C}\,\mathcal T_{a,Q}(2C)
+C_0\sqrt{24}\,C^{3/2}(N_a+Z_a),
\qquad Q\ge16.
}
\tag{32}
\]

For \(Q=256\), its upper logarithmic rate is strictly below
\(\pi-17/105\), since the normal and central source error rates are smaller. Every finite term in (32) is explicit for \(a\ge100\), without evaluating a continued central coefficient.

The source in (31) is a finite sum of entire hyperbolic products. It can be integrated with the same finite Taylor and polynomial-moment recurrence as the companion evaluator, or with validated quadrature after its regular endpoint substitutions. When adapting that evaluator, apply the independent projection degrees coefficientwise: nonzero rows first retain cosine order \(r=L+1\), whereas the scalar row first retains \(r=\lfloor D/2\rfloor+1\). The old common lower summation index must not be copied into this mixed family. Any numerical enclosure must add its own pointwise or Hilbert error. For a Hilbert certificate, the scalar-output vanishing factor must be preserved rather than integrating a constant rounding bound against \(de/e\). No such field calculation is performed here.

The actual mixed profile still has the reserve-cost bound from the refined-cost theorem. The center (31) is only an approximation for evaluating its direct field; it does not replace the actual physical output. The signed main field, its inverse response, the independent threshold equation, and full Schur energy remain unproved by these error estimates.

## Review

Two existing independent reviewers read and passed the complete draft through (32). Both checked the four-seed orientation and signs, the variable-energy normal remainder, both joint phases, the finite central row masses, and the actual-versus-truncated-source rank cancellation. They separately verified the odd scalar derivative, the factorial comparison for both parities, the scalar-origin Hilbert bounds, and the exact rate margins \(347/2000>17/105\). The split in (32) was checked to use the actual-source kernel tail, so no extra tail from the truncated-source profile is omitted. No proof correction was required. Ten additional exact rational comparisons for the displayed square bounds, monotonicity constants, and rate margins were replayed; these are finite arithmetic checks accompanying the analytic proof, not a direct-field calculation.
