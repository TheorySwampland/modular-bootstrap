# Gram update for the scalar rank constraint

Date: 2026-09-23. Adding the square-root row to the mixed test space has a polynomially bounded Hilbert Schur pivot and an exact rank-one update of the compression residual matrix. This quantifies its independence. It does not bound the remaining inverse-weighted spectrum or establish a full-energy estimate.

## Hilbert independence

Let \(\mathcal M\subset\mathcal H_C\) be the finite mixed thermal-angular union from [mixed-thermal-union.md](mixed-thermal-union.md), restricted to the compact region. Let Q be its Hilbert orthogonal projection, and put

\[
g=g_C=\mathbf1_{J=0}\sqrt E,\qquad \|g\|^2=C.
\]

Use

\[
L_s=\max\{T+33,N+65+6K\},\quad D=2L_s+1,
\quad q_{\deg}=\lceil3L_s/2\rceil,\quad\lambda=4\pi C,
\]

\[
k_0=\lambda+2(q_{\deg}+1)+3,
\qquad\mathcal A=6(D+1)k_0(1+D^2).
\tag{1}
\]

The full scalar restriction has the balanced Markov module with clearing exponent \(L_s\). Therefore the origin derivative estimate in [mixed-energy-transfer.md, equations (10)–(12)](mixed-energy-transfer.md) applies with this L. It only uses that module and the exact zero at E=0. Ignoring the additional Markov constraint at x=1 gives the harmless interpolation degree \(D=2L_s+1\) used here.

Applying its unit-vector distance bound to \(w_C=g/\sqrt C\) gives

\[
\|(I-Q)w_C\|\ge\frac{\sqrt5}{16\mathcal A^{3/2}}.
\]

Consequently the augmented row's Hilbert Schur pivot satisfies

\[
\boxed{\delta_g:=\|(I-Q)g\|^2
\ge\frac{5C}{256\mathcal A^3}>0.}
\tag{2}
\]

For linearly growing T, N and K, \(\mathcal A=O(a^4)\), so \(\delta_g=\Omega(a^{-11})\). This prevents an additional exponential loss from normalizing this new residual direction. It says nothing about the condition number of the original mixed basis.

## Exact projector update

Choose an independent synthesis map \(\Phi:\mathbb R^p\to\mathcal H_C\) for \(\mathcal M\), so

\[
G=\Phi^*\Phi,\qquad Q=\Phi G^{-1}\Phi^*.
\]

Dependencies between the old thermal and angular k=0 rows must be removed first, or the following formulas interpreted on the Gram range. Put \(d=\Phi^*g\). The augmented Gram matrix is

\[
G_+=\begin{pmatrix}G&d\\d^*&C\end{pmatrix},
\qquad C-d^*G^{-1}d=\delta_g.
\tag{3}
\]

Define the normalized residual

\[
h=\frac{(I-Q)g}{\sqrt{\delta_g}}.
\]

Then \(h\perp\mathcal M\), \(\|h\|=1\), and the projection onto \(\mathcal M_+=\mathcal M+\operatorname{span}\{g\}\) is exactly

\[
\boxed{Q_+=Q+|h\rangle\langle h|.}
\tag{4}
\]

The [scalar rank correction](scalar-rank-correction.md) provides a numerator orthogonal to \(\mathcal M_+\) whenever the original output already matches \(\mathcal M\). It preserves the relative-cost exponent, so this is an attained extra moment condition rather than an unimplemented projection requirement.

## Compression residual update

Use the orthonormal Taylor-compression synthesis map U and the proxy inverse from the energy-transfer note:

\[
\widetilde P_d^{-1}=I+UM_dU^*,\qquad U^*U=I.
\]

The matrix \(M_d\) may be indefinite. The original and augmented compression residual matrices are

\[
C_d=U^*(I-Q)U,
\qquad C_d^+=U^*(I-Q_+)U.
\]

Writing \(v=U^*h\), equation (4) proves

\[
\boxed{C_d^+=C_d-vv^*\succeq0.}
\tag{5}
\]

No new inversion of the full augmented Gram matrix is needed to identify this update. The canonical Taylor range contains g, as proved in the energy-transfer note. In particular, with \(s=U^*g\), one has the exact finite-coordinate formulas

\[
\delta_g=s^*C_ds,\qquad
v=\frac{C_ds}{\sqrt{s^*C_ds}},\qquad
C_d^+=C_d-\frac{C_dss^*C_d}{s^*C_ds},
\qquad C_d^+s=0.
\tag{5a}
\]

Thus the scalar coordinate is eliminated explicitly. Also

\[
\sqrt{\delta_g}=\langle g,h\rangle
=\langle U^*g,U^*h\rangle,
\]

which further yields

\[
\boxed{\|v\|^2\ge\delta_g/C
\ge\frac5{256\mathcal A^3}.}
\tag{6}
\]

Thus the unweighted residual matrix changes by a nonzero rank-one amount whose norm has a polynomial lower bound. Its location relative to the positive spectral directions of \(M_d\) remains unevaluated.

## Inverse-weighted certificate

Define

\[
\nu_d^+=1+\max\left\{0,
\lambda_{\max}\left((C_d^+)^{1/2}M_d(C_d^+)^{1/2}\right)\right\}.
\tag{7}
\]

With the same certified inverse-approximation error \(e_d\) as in the energy-transfer note, every corrected numerator \(F\perp\mathcal M_+\) satisfies

\[
Q_{\rm total}(F)\le(\nu_d^++e_d)\|F\|^2.
\tag{8}
\]

There is a qualitative monotonicity statement even when \(M_d\) is indefinite:

\[
\boxed{\nu_d^+\le\nu_d.}
\tag{9}
\]

Indeed \(\nu_d\) is the supremum of the proxy inverse quadratic form over unit vectors in \(\mathcal M^\perp\); the analogous supremum over its smaller subspace \(\mathcal M_+^\perp\) is \(\nu_d^+\). The identity direction on the remaining infinite-dimensional complement accounts for the maximum with zero in both formulas. This variational argument does not assert a false general Loewner monotonicity for square-root congruences with an indefinite middle matrix.

Equations (2) and (6) quantify ordinary Hilbert independence and the rank-one projector update. They provide no strict improvement factor in (9), no upper estimate for \(\nu_d^+\), and no replacement for the required inverse-weighted energy calculation. The scalar rank correction removes the identified square-root direction; the remaining matrix spectrum is still the energy question.

## Independent review

A full independent read checked equations (1)–(9), including the union-module substitution, polynomial Schur-pivot bound, exact projector and finite-coordinate updates, the lower bound on the update size, and the variational monotonicity with an indefinite middle matrix. No correction was required. The review explicitly confirms that these statements do not estimate the remaining inverse-weighted spectrum.
