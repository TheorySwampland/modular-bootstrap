# Swappable periodic heat seed with a negative moving-spin tail

Date: 2026-09-29. This supplements [the continuum vacuum report](REPORT.md) with a genuinely infinite Gaussian family whose spectral swapping is proved in an explicit parameter range. Its vacuum is strictly positive and every fixed-spin high-energy tail is positive. Nevertheless, an allowed spin growing as \(E^{1/4}\) gives a negative tail. It supplies no gap certificate.

## Seed and coefficient

Use \(A=(c-1)/24\), \(E=(p^2+q^2)/2\), \(J=(p^2-q^2)/2\), and choose \(t,\sigma>0\). Define

\[
\Theta_\sigma(J)=\sum_{n\in\mathbb Z}e^{-\sigma n^2}e^{2\pi inJ}
=\sqrt{\frac\pi\sigma}\sum_{k\in\mathbb Z}
e^{-\pi^2(J-k)^2/\sigma}>0,
\]

\[
P_\sigma(J)=(1-\cos(2\pi J))^2\Theta_\sigma(J),
\qquad g(p,q)=e^{-\pi t(p^2+q^2)}P_\sigma(J),
\qquad f=\widehat g-g.
\tag{1}
\]

The positive periodization identity follows by computing its Gaussian Fourier coefficients. Thus \(g\ge0\), and \(g=0\) at every integer spin, including all four vacuum labels. The cosine series \(P_\sigma(J)=c_0+\sum_{n\ge1}c_n\cos(2\pi nJ)\) is absolutely summable. Put \(b_n=e^{-\sigma n^2}\), with \(b_{-n}=b_n\). Then

\[
c_0=\frac32b_0-2b_1+\frac12b_2,
\]

\[
c_n=3b_n-2(b_{n-1}+b_{n+1})
+\frac12(b_{n-2}+b_{n+2}),\qquad n\ge1.
\tag{2}
\]

In particular,

\[
c_n\sim\tfrac12e^{-\sigma(n-2)^2}>0\qquad(n\to\infty).
\tag{3}
\]

For example, any integer \(n_0\ge2\) satisfying \(8e^{-\sigma(2n_0-3)}<1\) has \(c_n>0\) for every \(n\ge n_0\). To see this, divide (2) by \(b_{n-2}/2\); the two negative corrections have total magnitude at most \(8e^{-\sigma(2n-3)}\), while the remaining corrections are positive.

The exact transform is

\[
\widehat g(E,J)=\frac{c_0}{t}e^{-2\pi E/t}
+\sum_{n\ge1}\frac{c_n}{\sqrt{t^2+n^2}}
e^{-2\pi tE/(t^2+n^2)}
\cos\frac{2\pi nJ}{t^2+n^2}.
\tag{4}
\]

The coefficient series permits ordinary Lebesgue Fourier swapping. Since the seed vanishes on every integer spin, the physical action of \(f\) is exactly (4).

## Absolute modular swapping

The sufficient condition is

\[
\boxed{\sigma t>4\pi A.}
\tag{5}
\]

This is a sufficient condition, not a claim of a sharp convergence threshold. Here is a proof valid separately for every target spectrum, without a family-uniform partition-function bound. Define its diagonal reduced primary sum

\[
P_Z(s)=\sum_\alpha d_\alpha e^{-2\pi sE_\alpha},\qquad s>0.
\]

Purity gives \(E_\alpha\ge0\). Diagonal \(S\) crossing and the complete vacuum imply, for \(0<s\le1\),

\[
P_Z(s)\le s^{-1}\left[e^{4\pi A/s}+P_Z(1)\right].
\tag{6}
\]

Indeed \(F_Z(s)=s^{-1}F_Z(1/s)\), \(P_Z(1/s)\le P_Z(1)\), and \(V_A(1/s,1/s)\le e^{4\pi A/s}\); discarding the positive \(V_A(s,s)\) gives (6).

The modulus of the \(n\)-th transformed Gaussian at any primary is

\[
\frac1{\sqrt{t^2+n^2}}e^{-2\pi s_nE},\qquad
s_n=\frac{t}{t^2+n^2}.
\]

For all large \(n\), substitute (6) and use \(|c_n|\le C_\sigma e^{-\sigma(n-2)^2}\). The double absolute sum is bounded by a fixed polynomial in \(n\) times

\[
\exp\left[-\left(\sigma-\frac{4\pi A}{t}\right)n^2+4\sigma n\right],
\]

which is summable under (5). The finitely many other terms are harmless. The direct Gaussian sum is controlled by \(P_Z(t)\sum|c_n|\). The vacuum sum also converges absolutely. This proves every exchange needed to sum the individual complex-temperature crossing equations. Consequently

\[
\mathcal V_A[f]+\sum_\alpha d_\alpha f(E_\alpha,J_\alpha)=0
\tag{7}
\]

is a valid exact modular-functional identity under (5).

The vacuum sign is automatic and strict:

\[
\mathcal V_A[f]=\int_{\mathbb R^2}W_A(p)W_A(q)g(p,q)\,dp\,dq>0.
\tag{8}
\]

Here \(W_A\) is the positive density defined in the companion report. Its integral converges because \(P_\sigma\) is bounded on the real axis and the Gaussian suppresses both momenta. The null-seed vacuum subtraction vanishes, and the Gaussian Fourier integral proves (8) directly. Thus neither the vacuum sign nor modular swapping is the defect of this family.

## Joint energy-spin obstruction

Fix \(t,\sigma>0\), and let

\[
N=\left(\frac{2\pi tE}{\sigma}\right)^{1/4},\qquad
S(E)=\sum_{n\ge n_0}\frac{c_n}{\sqrt{t^2+n^2}}
e^{-2\pi tE/(t^2+n^2)}>0.
\]

**Proposition.** As \(E\to\infty\),

\[
\frac{\widehat g(E,J)}{S(E)}\longrightarrow1
\quad\text{for every fixed integer }J,
\tag{9}
\]

whereas for a nearest integer \(J_E\) to \(N/2\),

\[
\boxed{\frac{\widehat g(E,J_E)}{S(E)}\longrightarrow-1.}
\tag{10}
\]

In particular the swappable functional (7) is negative on admissible primary labels of arbitrarily large energy. This holds for any choice satisfying (5), and also for parameter choices depending on \(A\): at each fixed \(A\), fix those parameters and apply (10).

**Proof.** From (3), the leading logarithm of the positive summand is

\[
-\sigma(n-2)^2-\frac{2\pi tE}{t^2+n^2}-\log n+O(1).
\]

With \(n=Nv\), its \(N^2\)-scale rate is

\[
-\sigma N^2(v^2+v^{-2})+O(N),
\]

uniformly on compact positive \(v\)-intervals. The unique maximum is at \(v=1\). The low- and high-\(v\) regions are suppressed by the reciprocal-square and square terms respectively. A term at an integer nearest to \(N\) gives a lower bound with logarithm \(-2\sigma N^2+O(N+\log N)\). Hence, for every fixed \(\varepsilon>0\), the fraction of \(S(E)\) coming from \(|n/N-1|>\varepsilon\) tends to zero. Standard elementary Gaussian tail bounds control the unbounded high-\(n\) part; no continuum approximation at a lattice-scale width is needed.

Every fixed finite term omitted from \(S(E)\) has \(e^{-\mathrm{const}\,E}\) decay, and is negligible compared with the lower bound just stated. On the concentrated region, the phase in (4) tends to zero for fixed \(J\). For \(J_E=N/2+O(1)\), it tends to \(\pi\) as \(n/N\to1\). Boundedness of the cosine and concentration then give (9) and (10). Finally \(J_E/E\to0\), so \(p^2=E+J_E\), \(q^2=E-J_E\) are strictly positive for large \(E\), and the negative labels exceed every fixed gap. \(\square\)

This construction therefore achieves two desired ingredients in a genuinely infinite family: strict positive vacuum and absolute spectral swapping. Its failure is the third ingredient, positivity on the joint energy-spin support. Checking scalar or any fixed-spin asymptotics would miss the obstruction.

The companion [verifier](verify.py) includes nine heat-family diagnostics in three strictly swappable parameter sets, with an explicit absolute bound on the omitted harmonic sum. All have positive scalar action and negative moving-spin action. [The recorded run](verification.json) passes at 80 decimal digits; the global conclusion rests on the concentration proof above.

[The full independent review](review.md) and [the second independent review](heat-review.md) both pass the coefficient formula, sufficient swapping condition, strict vacuum sign, and joint energy-spin obstruction. These are proofs about the specified heat family, not a universal no-go for nonlocal modular functionals.
