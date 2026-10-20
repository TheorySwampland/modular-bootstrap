# Vacuum-null Fourier projection

Date: 2026-10-20. Status: an exact constructive subcone of the radial Fourier-odd problem, with a positive moment formula for the complete vacuum. Physical feasibility at an improved asymptotic gap remains unresolved. The elementary entrywise Laguerre-product positivity cone is proved empty for this construction, including positive semidefinite mixtures.

The [entry](../ENTRY.md) was read in full. This note introduces no numerical certificate and replays no previous check. Its relation to the unrestricted Gaussian polynomial formulation in [growing-jet-variational.md](growing-jet-variational.md) is stated explicitly below.

## Exact projection

Put

\[
a=\frac{c-1}{12}>2,\qquad A=2\pi a,\qquad
\delta=2\pi,\qquad u=2\pi E.
\tag{1}
\]

The radial two-dimensional Fourier transform is the Hankel involution

\[
(\mathcal H f)(v)
=\int_0^\infty J_0(2\sqrt{uv})f(u)\,du.
\tag{2}
\]

Define the polynomial involution \(T\) by

\[
\mathcal H[e^{-u}Q(u)](v)=e^{-v}(TQ)(v).
\tag{3}
\]

Useful exact formulas are

\[
T[u^k]=k!L_k(u),\qquad
T[L_k(2u)]=(-1)^kL_k(2u).
\tag{4}
\]

Let \(b>0\), choose a nonnegative integer \(N\), and set

\[
C_A(u)=(u+A)(u+A-\delta)(u+A-2\delta),
\qquad v_N(u)=(1,u,\ldots,u^N)^{\mathsf T}.
\tag{5}
\]

For a real matrix \(R\succeq0\), define

\[
S_R(u)=v_N(u)^{\mathsf T}Rv_N(u),\qquad
Q_R(u)=(b-u)C_A(u)^2S_R(u),
\qquad P_R=TQ_R-Q_R.
\tag{6}
\]

Then \(TP_R=-P_R\) exactly. The physical functional \(e^{-u}P_R(u)\) therefore obeys radial Fourier crossing without an additional coefficient constraint. Its degree is at most \(2N+7\), and \(N\) may depend arbitrarily on charge.

Since \(Q_R(u)\le0\) for \(u\ge b\), the stronger condition

\[
TQ_R(u)\ge0\quad(u\ge b)
\tag{7}
\]

implies the desired whole-primary condition

\[
P_R(u)\ge0\quad(u\ge b).
\tag{8}
\]

The latter is the actual constraint; (7) is only one sufficient route. The corresponding dimension threshold is \(\Delta\ge a+b/(2\pi)\). If \(b/A\to\kappa\), its asymptotic ratio to \(c\) is \((1+\kappa)/12\).

## Complete vacuum as a positive moment

For a polynomial \(P\), retain the full vacuum action

\[
\mathcal V_A[P]
=e^A\left[
P(-A)-2e^{-\delta}P(\delta-A)
+e^{-2\delta}P(2\delta-A)
\right].
\tag{9}
\]

Every \(Q_R\) in (6) vanishes at all three arguments in (9). Imaginary-argument evaluation of (2) consequently gives the exact identity

\[
\boxed{\quad
\mathcal V_A[P_R]
=\int_0^\infty (b-u)S_R(u)\,d\mu_A(u),
\quad}
\tag{10}
\]

where

\[
d\mu_A(u)=C_A(u)^2e^{-u}W_A(u)\,du,
\tag{11}
\]

\[
W_A(u)
=I_0(2\sqrt{Au})
-2I_0(2\sqrt{(A-\delta)u})
+I_0(2\sqrt{(A-2\delta)u}).
\tag{12}
\]

This weight is strictly positive for \(u>0\). Indeed,
\(I_0(2\sqrt{tu})=\sum_{k\ge0}(tu)^k/(k!)^2\), and the second finite difference of \(t^k\) is nonnegative for \(t\ge0\), strictly positive for \(k\ge2\). The assumptions \(A>2\delta\) and \(u>0\) therefore prove the claim directly. Gaussian decay justifies every transform and imaginary-vacuum interchange at finite degree.

Let

\[
(M_0)_{ij}=\int_0^\infty u^{i+j}\,d\mu_A(u),
\qquad
(M_1)_{ij}=\int_0^\infty u^{i+j+1}\,d\mu_A(u),
\quad 0\le i,j\le N.
\tag{13}
\]

Both matrices are positive definite, and

\[
\boxed{\quad
\mathcal V_A[P_R]
=\operatorname{tr}\bigl[(bM_0-M_1)R\bigr].
\quad}
\tag{14}
\]

All entries are explicit finite sums. Writing \(C_A(u)^2=\sum_{\ell=0}^6c_\ell u^\ell\), use

\[
\begin{aligned}
m_k:=\int_0^\infty u^ke^{-u}W_A(u)\,du
=k!\bigl[
&e^AL_k(-A)\\
&-2e^{A-\delta}L_k(\delta-A)\\
&+e^{A-2\delta}L_k(2\delta-A)
\bigr].
\end{aligned}
\tag{15}
\]

Then \((M_j)_{rs}=\sum_{\ell=0}^6c_\ell m_{r+s+j+\ell}\) for \(j=0,1\). Formula (15) follows from
\(\int_0^\infty u^ke^{-u}I_0(2\sqrt{tu})\,du=k!e^tL_k(-t)\).

## Canonical candidate and its remaining condition

The smallest generalized eigenvalue

\[
\lambda_0
=\min_{x\ne0}\frac{x^{\mathsf T}M_1x}{x^{\mathsf T}M_0x}
\tag{16}
\]

gives a canonical candidate. Normalize an eigenvector by \(x_0^{\mathsf T}M_0x_0=1\) and set \(R=x_0x_0^{\mathsf T}\). Its complete vacuum is exactly \(b-\lambda_0\), hence positive whenever \(b>\lambda_0\).

More generally, for an \(M_0\)-orthonormal generalized eigenbasis \(x_j\), the diagonal mixture \(R=\sum_j\omega_jx_jx_j^{\mathsf T}\), \(\omega_j\ge0\), has vacuum \(\sum_j\omega_j(b-\lambda_j)\). Off-diagonal positive semidefinite choices of \(R\) remain available; restricting to this diagonal mixture is an additional ansatz.

The moment condition does not establish (8). In particular, neither the smallest Rayleigh state nor a positive mixture of low states has a proved whole-primary sign. A smallest-zero asymptotic for the measure (11), even if established, would only solve the vacuum part of this construction.

## Exact whole-primary constraint

Let \(w(u)=(1,u,\ldots,u^{N+3})^{\mathsf T}\). The half-line polynomial positivity theorem gives

\[
P_R(u)\ge0\quad(u\ge b)
\quad\Longleftrightarrow\quad
P_R(u)=w(u)^{\mathsf T}H_0w(u)
+(u-b)w(u)^{\mathsf T}H_1w(u)
\tag{17}
\]

for some \(H_0,H_1\succeq0\). Thus the following coefficient identities and matrix inequalities are exact:

\[
\begin{cases}
R\succeq0,\quad H_0\succeq0,\quad H_1\succeq0,\\
TQ_R-Q_R=w^{\mathsf T}H_0w+(u-b)w^{\mathsf T}H_1w,\\
\operatorname{tr}[(bM_0-M_1)R]\ge1.
\end{cases}
\tag{18}
\]

The vacuum normalization loses nothing by homogeneity. Replacing \(TQ_R-Q_R\) by \(TQ_R\) in the second line imposes the stronger route (7). No energy sampling is involved in either formulation.

This is a structured subcone of the earlier unrestricted odd-Laguerre semidefinite problem, not a completeness result or a new bound. Its additional content is the generator with three exact vacuum zeros, automatic crossing, and the positive trace formula (14). It separates a fully solved vacuum-sign decision from the unresolved simultaneous primary sign.

## Finite diagnostic

One exploratory instance used \(a=10\), \(A=20\pi\), \(N=20\), and \(b=2A/5\), so the projected polynomial has degree at most \(47\). Its first two Rayleigh eigenvalues, computed at 200 decimal digits, were
\[
\frac{\lambda_0}{A}\simeq0.271894416195,\qquad
\frac{\lambda_1}{A}\simeq0.378535856119.
\]
The canonical moment construction therefore supplies positive-vacuum directions at this threshold. It does not supply their primary signs.

A first sampled test of nonnegative diagonal Rayleigh mixtures returned numerical infeasibility. This was a diagnostic about that restricted sampled problem, not a rigorous infeasibility certificate. The follow-up retained the full \(21\)-by-\(21\) positive semidefinite Gram matrix in the same Rayleigh basis. It imposed positive normalized vacuum trace and sampled \(P_R\ge0\) at 131 uniformly spaced points of \(u/A\in[.4,3]\), together with 30 logarithmically spaced points from \(3\) to \(50\). Each sampled polynomial matrix was divided by its largest absolute entry, a positive normalization.

The polynomial coefficients and sampled matrices were constructed successfully at 200 decimal digits and then passed to a floating-point semidefinite solver. The objective minimized the Gram trace, with the normalized vacuum trace fixed to one. `CLARABEL`, through `cvxpy`, used an iteration limit of 250 and absolute-gap, relative-gap, and feasibility tolerances \(10^{-9}\). It terminated with `Solver 'CLARABEL' failed` and returned no candidate. This numerical failure proves neither feasibility nor infeasibility of the sampled problem, and gives no conclusion about (18). No whole-halfline certificate was extracted, and no parameter scan or repeat solve was performed.

The self-contained [archived producer](vacuum-null-projection-pilot.py) includes the moment and basis construction. The [failure record](vacuum-null-projection-pilot.json) transcribes the observed output and records the producer hash. Archival preservation did not rerun the calculation.

## Entrywise Laguerre-product obstruction

There is a coordinate-free obstruction to every globally nonnegative-transform cone. By \(T^2=1\) and imaginary Hankel evaluation,

\[
e^AQ_R(-A)
=\int_0^\infty e^{-u}(TQ_R)(u)I_0(2\sqrt{Au})\,du.
\tag{19a}
\]

The left side vanishes. Since the kernel is strictly positive, \(TQ_R(u)\ge0\) for every \(u\ge0\) would force \(Q_R\equiv0\). Thus any nonzero transform satisfying the stronger route (7) must have a negative part below \(b\). Under the actual condition (8), negative transformed values may also be compensated by \(-Q_R\) above \(b\). The following coefficient argument locates the global-positivity obstruction directly in the proposed Gram representation.

The elementary product identity is

\[
K_{mn}(u):=T[L_m(u)L_n(u)]
=\frac{m!}{n!}u^{n-m}[L_m^{n-m}(u)]^2
\quad(m\le n).
\tag{19}
\]

Every \(K_{mn}\) is nonnegative on \(u\ge0\). Nevertheless, demanding nonnegative coefficients in the natural expansion in these kernels cannot certify any nonzero generator (6).

To prove this for the full positive semidefinite mixture, expand

\[
C_A(u)^2S_R(u)
=\sum_{m,n=0}^{d}G_{mn}L_m(u)L_n(u),
\qquad G\succeq0.
\tag{20}
\]

Such a Gram matrix is obtained by expressing each square in a factorization of \(R\) in the Laguerre basis. Since the left side vanishes at \(-A\), positivity implies

\[
G\ell=0,\qquad \ell_m=L_m(-A)>0.
\tag{21}
\]

Let \(d\) be the largest index with \(G_{dd}>0\), so every higher row of \(G\) vanishes. Multiplication by \(u\) has the Jacobi matrix \(J\),

\[
uL_n=(2n+1)L_n-(n+1)L_{n+1}-nL_{n-1}.
\tag{22}
\]

Extend \(G\) by a zero row and column at \(d+1\). The coefficient matrix for the natural kernel expansion of \(TQ_R\) is

\[
D=bG-\frac12(JG+GJ).
\tag{23}
\]

Its top boundary satisfies

\[
2D_{m,d+1}=(d+1)G_{md}
\qquad(0\le m\le d).
\tag{24}
\]

If all natural kernel coefficients were nonnegative, then every \(G_{md}\ge0\). But the \(d\)-th row of (21) would give
\(\sum_mG_{dm}\ell_m=0\), impossible because every summand is nonnegative and \(G_{dd}\ell_d>0\).

Thus entrywise positivity fails even after positive semidefinite mixing and cancellation between individual squares. It already fails with a single imposed negative vacuum root. This obstruction concerns the proposed sufficient coefficient cone only; it does not exclude (7), (8), or (18).

Signed kernel coefficients can in principle be handled by identities such as

\[
K_{mn}(u)
=\frac{n!}{m!}u^{-(n-m)}
\left[
\sum_{j=0}^{n-m}(-1)^j
\binom{n-m}{j}L_{m+j}(u)
\right]^2.
\tag{25}
\]

They yield a rational Gram matrix on \(u\ge b\), or a matrix polynomial after \(u=b/t\), \(0<t\le1\). No nonzero full-vacuum instance with the required exterior matrix positivity is established here.
