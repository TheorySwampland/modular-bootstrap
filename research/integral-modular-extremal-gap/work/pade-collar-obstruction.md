# Location of the actual Padé obstruction

The proved failure of the current modified source is carried by its screened outer collar and by actual small eigenvalues of the complete modular operator. It also forces the explicit finite Schur contraction to exceed the desired cap. These conclusions locate the obstruction in the operator formulations that were previously only sufficient tests.

For the fixed modified source, put
\[
R_*=7.8814,\qquad
T_*=4\pi\sqrt{.28}=6.649498305652\ldots .
\]
The actual inverse norm, the screened collar norm, and the square root of the finite Schur contraction all have lower exponential rate at least \(R_*\). A source-coupled eigenvector has eigenvalue of rate at most
\[
-2(R_*-T_*)<-2.4638.
\]
The known small derivative and angular responses therefore do not identify the entire dangerous spectral space.

The [entry](../ENTRY.md) was read in full. This note combines the [actual radial obstruction](radial-window-obstruction.md), the [complete interior estimate](interior-source-bound.md), the [relative collar theorem](relative-collar-stability.md), and the [finite small-spectral-rank theorem](full-boundary-frame.md). It introduces no new numerical computation or approximation certificate. All assertions below concern the same fixed modified source; they are not universal obstructions to a different initialization.

## Fixed source and norm

Let
\[
B=.36a,\qquad C=.281a,\qquad
\nu_a=-\mu^{\rm MWK}_{0<E\le.15a}
+M(a)\delta_{(.15a,0)}+\widetilde w_a\,d\omega,
\]
\[
P_B=I+R_{\Omega_B},\qquad
h_a=(R\nu_a)|_{\Omega_B},\qquad
F_B=\|P_B^{-1/2}h_a\|.
\tag{1}
\]
The multiplicity and actual dual-column compensator are exactly those in [the modified module](augmented-source-module.md). The full MWK remainder, scalar rank term and every integer-spin row remain present.

The radial theorem proves a stronger bound than the following convenient rounded statement:
\[
\liminf_{a\to\infty}\frac1a\log F_B\ge R_*,
\qquad
R_*<7.881463< R_{\rm jet}-\mathfrak m-4\pi\,10^{-6}.
\tag{2}
\]
Its witness is the supremum of genuine single windows over a fixed real interval. No fixed maximizing parameter is needed in this note.

The source total variation and the accepted complete-column estimate also give
\[
\|h_a\|\le\operatorname{poly}(a)\|\nu_a\|_{\rm TV},
\qquad
\limsup_{a\to\infty}\frac1a\log\|h_a\|\le T_*.
\tag{3}
\]
The modified atom obeys \(M(a)\asymp a^{-1}e^{4\pi\sqrt{.15}a}\), whose exponent is smaller than \(T_*\). Thus the original Hilbert-source bound transfers unchanged. No \(L^2\) norm is assigned to the atomic measure itself.

## Exact collar lower bound

Decompose \(\Omega_B=I\cup X\), where \(I=\Omega_C\). In the accepted block notation,
\[
P_B=
\begin{pmatrix} A&D\\D^*&T\end{pmatrix},
\qquad S=T-D^*A^{-1}D,
\]
\[
c=h_X-D^*A^{-1}h_I,\qquad
F_C=\|A^{-1/2}h_I\|,\qquad
G=\|S^{-1/2}c\|.
\tag{4}
\]
The exact positive block identity is
\[
F_B^2=F_C^2+G^2.
\tag{5}
\]
The established complete interior bound is
\[
\limsup_{a\to\infty}\frac1a\log F_C
\le7.530966936497\ldots<R_*.
\tag{6}
\]
Subtracting the smaller nonnegative term in (5) therefore proves
\[
\boxed{
\liminf_{a\to\infty}\frac1a\log G\ge R_*.
}
\tag{7}
\]

In particular, the exact cutoff-flow representation now has a lower bound:
\[
G^2=
\int_{.281a}^{.36a}\frac{dt}{t}
\sum_{|J|<2t}|h_t(x_J(t))|^2,
\qquad
x_J(t)=\left(t+\frac{J^2}{4t},J\right),
\tag{8}
\]
\[
\liminf_{a\to\infty}\frac1a\log
\left[
\int_{.281a}^{.36a}\frac{dt}{t}
\sum_{|J|<2t}|h_t(x_J(t))|^2
\right]^{1/2}\ge R_*.
\tag{9}
\]
Here \(h_t\) is the actual screened source, including the entire inner inverse. It is not the unscreened transport density.

Since the measure \(dt/t\) has fixed total mass and there are \(O(a)\) active rows, (9) implies that some actual boundary value in this collar has magnitude at least \(e^{R_*a-o(a)}\). The cutoff and row can both depend on \(a\). This is a consequence of the nonnegative integral, not an estimate of its sign or a fixed-row theorem.

## The finite Schur contraction is large

Take the relative cosine model with \(N=\lceil35B\rceil\), retaining the full arithmetic matrix and scalar rank term. In the notation of the relative collar theorem, its explicit finite contraction is
\[
G_N^2=\mathbf c_N^*\mathsf S_N^{-1}\mathbf c_N,
\]
\[
\mathsf S_N=\mathsf T_N-\mathsf D_N^*
\mathsf A_N^{-1}\mathsf D_N,\qquad
\mathbf c_N=\mathbf b_X-\mathsf D_N^*
\mathsf A_N^{-1}\mathbf b_I.
\tag{10}
\]
The relative form error \(\epsilon_a\to0\) and screened source error \(\delta_a\) satisfy
\[
G\le\sqrt{1+\epsilon_a}\,G_N+\delta_a,
\qquad
\limsup_{a\to\infty}\frac1a\log\delta_a
\le6.918006810590\ldots<R_*.
\tag{11}
\]
Consequently,
\[
\boxed{
\liminf_{a\to\infty}\frac1a\log G_N\ge R_*,
\qquad
\liminf_{a\to\infty}\frac1a
\log(\mathbf c_N^*\mathsf S_N^{-1}\mathbf c_N)
\ge2R_*=15.7628.
}
\tag{12}
\]
The required squared-norm cap would have rate
\(8\pi\sqrt{.36}=15.0796447372\ldots\). Thus this particular finite contraction cannot satisfy it. Better numerical conditioning or more accurate evaluation of the same matrix and source cannot change that conclusion.

The matrix dimension is at most \(18.144a^2+O(a)\), with inner block dimension at most \(14.1624a^2+O(a)\). The lower bound uses its actual signed source vector and follows without evaluating its entries. The matrix formulation remains useful for a different source or for designing a correction.

## A smaller actual spectral block

For \(\sigma>0\), let
\[
\Pi_{a,\sigma}=\mathbf1_{(0,e^{-\sigma a}]}(P_B).
\tag{13}
\]
The inverse-energy decomposition is orthogonal, and
\[
\|P_B^{-1/2}(I-\Pi_{a,\sigma})h_a\|
\le e^{\sigma a/2}\|h_a\|.
\tag{14}
\]
At the fixed choice \(\sigma=2.46\), (3) gives the complementary rate
\[
T_*+\frac{2.46}{2}
=7.879498305652\ldots<R_*.
\tag{15}
\]
Subtracting this smaller energy from (2) proves
\[
\boxed{
\liminf_{a\to\infty}\frac1a\log
\|P_B^{-1/2}\Pi_{a,2.46}h_a\|\ge R_*.
}
\tag{16}
\]
Thus the obstruction is already present below the smaller spectral threshold \(e^{-2.46a}\), rather than only below \(e^{-a}\).

The complete-kernel finite-rank theorem gives
\(\operatorname{rank}\Pi_{a,2.46}=O(a^2)\). Write its actual eigenpairs as
\((\lambda_{j,a},e_{j,a})\), with \(\|e_{j,a}\|=1\). Then
\[
\|P_B^{-1/2}\Pi_{a,2.46}h_a\|^2
=\sum_j\frac{|\langle e_{j,a},h_a\rangle|^2}{\lambda_{j,a}}.
\tag{17}
\]
The number of terms has zero exponential rate. For each sufficiently large \(a\), choose an index maximizing the summand. Equations (3), (16), and (17) give
\[
\liminf_{a\to\infty}\frac1a
\log\frac{|\langle e_{j(a),a},h_a\rangle|}
{\sqrt{\lambda_{j(a),a}}}\ge R_*,
\]
\[
\boxed{
\limsup_{a\to\infty}\frac1a\log\lambda_{j(a),a}
\le-2(R_*-T_*)<-2.4638.
}
\tag{18}
\]
This is a source-coupled actual eigenvector of the full operator. It is not merely an entire-function example obeying a similar growth bound.

## Distance from the controlled span

Let \(\mathcal V_a\) be the genuine growing angular span from [the modified-source theorem](augmented-source-module.md), and set
\[
y_a=P_B^{-1/2}h_a,\qquad
\mathcal W_a=P_B^{1/2}\mathcal V_a.
\tag{19}
\]
If \(\mathsf P_{\mathcal W_a}\) is orthogonal projection in the ordinary Hilbert norm, then exactly
\[
\|\mathsf P_{\mathcal W_a}y_a\|
=\sup_{F\in\mathcal V_a,\ F\ne0}
\frac{|\langle F,h_a\rangle|}{\sqrt{Q_B(F)}}.
\tag{20}
\]
The right side has upper rate \(R_{\rm act}<7.519653\). Equations (2) and (20) imply
\[
\boxed{
\liminf_{a\to\infty}\frac1a\log
\|(I-\mathsf P_{\mathcal W_a})y_a\|\ge R_*.
}
\tag{21}
\]
This locates a large component outside the controlled span in the correct energy geometry. It does not assert that the eigenvector selected in (18) is individually orthogonal to that span; the spectral and span projections need not commute.

Finally, suppose a changed source \(\nu_a+\Delta\nu_a\) has inverse norm of upper rate strictly below the cap. The triangle inequality and (2) force
\[
\liminf_{a\to\infty}\frac1a
\log\|P_B^{-1/2}(R\Delta\nu_a)|_{\Omega_B}\|
\ge R_*.
\tag{22}
\]
This is a necessary correction size in the actual inverse metric. It does not bound the ordinary mass, pointwise amplitude, or canonical reserve consumed by \(\Delta\nu_a\): amplification by small eigenvalues is precisely what distinguishes those quantities.

The new source must therefore cancel a large response in a genuine finite dangerous block. The collar and finite-matrix reductions still provide exact coordinates for that design problem, but their original fixed source is now excluded.
