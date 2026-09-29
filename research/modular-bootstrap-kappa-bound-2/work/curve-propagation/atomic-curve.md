# Atomic uniqueness on the modular image circle

A countable atomic spectrum with pure support and absolute thermal convergence is uniquely determined by its transform on any open arc of the \(S\)-image of a horizontal line. In particular, there is no nonzero signed integer atomic counterpart to the [continuous line-and-circle kernel](../angular-curve/curve-rigidity.md). Integer coefficients, integer spins, positivity, and local finiteness are not needed for this uniqueness theorem.

The theorem concerns a transform that vanishes on the circle. It does not yet prove that a nonzero spectrum satisfying crossing between one horizontal line and that circle must be fully modular. A useful intermediate consequence is that the warm trace is injective within the class of atomic spectra satisfying that curve-crossing identity.

## Statement

Let

\[
\mu=\sum_{j\in I}c_j\delta_{(E_j,J_j)}
\]

have countable support, with coincident support points combined, and suppose

\[
E_j\ge |J_j|,\qquad
\sum_j|c_j|e^{-2\pi tE_j}<\infty
\quad\text{for every }t>0.
\tag{1}
\]

The coefficients may be real signed or complex. Define

\[
\Theta_\mu(x,y)
=\sum_jc_j e^{-2\pi E_jy+2\pi iJ_jx}.
\tag{2}
\]

Fix \(v>0\), and let

\[
\mathcal C_v
=\{(x,y):x^2+y^2=y/v,\ y>0\}.
\tag{3}
\]

This is the image of the horizontal line \(\operatorname{Im}\tau=v\) under \(S:\tau\mapsto-1/\tau\).

**Theorem.** If \(\Theta_\mu\) vanishes on a nonempty open arc of \(\mathcal C_v\), then \(\mu=0\).

The same conclusion holds if the purity defect is uniformly bounded, \(E_j\ge |J_j|-C\), while (1)'s convergence condition remains true. It therefore applies after adjoining any finite polar atomic part, including the prescribed vacuum.

## Complex circle

Parameterize the complexified circle by

\[
x(\zeta)=\frac{\zeta-\zeta^{-1}}{4iv},
\qquad
y(\zeta)=\frac{2+\zeta+\zeta^{-1}}{4v}.
\tag{4}
\]

For \(\zeta=e^{i\theta}\ne-1\), these coordinates are real and describe \(\mathcal C_v\). Set

\[
\alpha_j=\frac{\pi(E_j-J_j)}{2v},\qquad
\beta_j=\frac{\pi(E_j+J_j)}{2v},\qquad
d_j=c_j e^{-\alpha_j-\beta_j}.
\tag{5}
\]

Both \(\alpha_j,\beta_j\) are nonnegative, and

\[
\alpha_j+\beta_j=\frac{\pi E_j}{v}.
\]

Substituting (4) into (2) gives exactly

\[
F(\zeta)
=\sum_jd_j e^{-\alpha_j\zeta-\beta_j/\zeta}.
\tag{6}
\]

This series is holomorphic on

\[
\Omega
=\{\zeta\ne0:
1+\operatorname{Re}\zeta>0,\
1+\operatorname{Re}(\zeta^{-1})>0\}.
\tag{7}
\]

Indeed, on a compact subset of \(\Omega\), the summand's absolute value is at most

\[
|c_j|e^{-\varepsilon(\alpha_j+\beta_j)}
\]

for some \(\varepsilon>0\), and (1) makes this a summable bound. The unit circle with \(-1\) removed lies in \(\Omega\) and is connected; it meets the positive real axis at \(1\). The whole positive axis lies in the same connected component. Thus vanishing on a physical arc and the one-variable identity theorem imply

\[
F(\lambda)=0\qquad(\lambda>0).
\tag{8}
\]

This continuation step uses no two-variable identity theorem.

## Inverse Laplace decomposition

For each integer \(n\ge0\), define the finite atomic measure on \([0,\infty)\)

\[
\mu_n=\sum_jd_j(-\beta_j)^n\delta_{\alpha_j}.
\tag{9}
\]

These are finite because exponential damping dominates every fixed power of \(\beta_j\), and (1) applies to every positive damping exponent. The projection \(\{\alpha_j\}\) may have accumulation points or be dense. Countability still makes every \(\mu_n\) purely atomic and singular with respect to Lebesgue measure.

For \(k\ge0\), define a function, extended by zero to \(s<0\), by

\[
R_k(s)
=\sum_jd_j\mathbf1_{\{s\ge\alpha_j\}}
\sum_{n\ge k+1}
\frac{(-\beta_j)^n(s-\alpha_j)^{n-k-1}}
{n!(n-k-1)!}.
\tag{10}
\]

The value of the indicator at its endpoint is immaterial. Each series is absolutely and uniformly bounded on every compact \(s\)-interval. For \(0\le s\le S\), its absolute sum is bounded by

\[
\begin{aligned}
&\sum_j\frac{|d_j|\beta_j^{k+1}}{(k+1)!}
\sum_{\ell\ge0}\frac{(\beta_jS)^\ell}{(\ell!)^2}\\
&\hspace{1cm}\le
\frac1{(k+1)!}
\sum_j|d_j|\beta_j^{k+1}e^{2\sqrt{\beta_jS}}
<\infty.
\end{aligned}
\tag{11}
\]

For the first inequality, \((k+1+\ell)!\ge(k+1)!\ell!\). For the second, compare the even terms of \(e^{2\sqrt u}\) with \(\sum_{\ell\ge0}u^\ell/(\ell!)^2\). Finally,

\[
2\sqrt{\beta S}\le\frac{\beta}{2}+2S
\]

and a further small exponential absorbs \(\beta^{k+1}\), leaving a summable bound from (1). Hence \(R_k\) is a locally bounded measurable function and defines an absolutely continuous, locally finite measure \(R_k(s)\,ds\).

The first tail is the familiar Bessel kernel

\[
\mathbf1_{\{s\ge\alpha\}}
\sum_{n\ge1}\frac{(-\beta)^n(s-\alpha)^{n-1}}
{n!(n-1)!}
=-\mathbf1_{\{s\ge\alpha\}}
\sqrt{\frac{\beta}{s-\alpha}}\,
J_1\!\left(2\sqrt{\beta(s-\alpha)}\right),
\tag{12}
\]

with its finite endpoint limit understood. This identification follows directly from the [defining Bessel series](https://dlmf.nist.gov/10.2.E2); only the explicit power series, rather than a Bessel asymptotic estimate, is needed below.

For real \(\lambda>1\), termwise absolute Laplace integration is justified by

\[
\begin{aligned}
\int_0^\infty e^{-\lambda s}|R_0(s)|\,ds
&\le\sum_j|d_j|e^{-\lambda\alpha_j}
\sum_{n\ge1}\frac{\beta_j^n}{n!\lambda^n}\\
&=\sum_j|d_j|e^{-\lambda\alpha_j}
\bigl(e^{\beta_j/\lambda}-1\bigr)
<\infty.
\end{aligned}
\tag{13}
\]

For the last convergence, replace \(d_j\) using (5); both damping coefficients \(1+\lambda\) and \(1-1/\lambda\) are strictly positive. Integrating the signed series therefore yields

\[
\mathcal L\{\mu_0+R_0(s)\,ds\}(\lambda)
=\sum_jd_j e^{-\lambda\alpha_j-\beta_j/\lambda}
=F(\lambda)=0.
\tag{14}
\]

For completeness, uniqueness here needs only finite-measure Laplace uniqueness, not a distributional inversion theorem. Fix \(\lambda_0>1\) and weight the measure in braces by \(e^{-\lambda_0s}\), making it finite by (13). Push it forward under \(u=e^{-s}\) to \((0,1]\), and give the endpoint \(0\) zero mass. Equation (14) at \(\lambda=\lambda_0+n\), \(n=0,1,\ldots\), says that all polynomial moments of this finite measure on \([0,1]\) vanish. Polynomial density in continuous functions implies that the measure is zero. Undoing the positive weight gives

\[
\mu_0+R_0(s)\,ds=0.
\tag{15}
\]

The first term is atomic and the second absolutely continuous, so uniqueness of the singular/absolutely-continuous decomposition implies

\[
\mu_0=0,\qquad R_0=0\text{ almost everywhere}.
\tag{16}
\]

## Recovering every conditional moment

Distributional differentiation of (10), on the whole real \(s\)-axis, gives

\[
R_k'
=\frac{\mu_{k+1}}{(k+1)!}+R_{k+1}.
\tag{17}
\]

Here the displayed functions on the right represent their corresponding absolutely continuous distributions. The endpoint term is the constant term \((-\beta_j)^{k+1}/(k+1)!\) times \(\delta_{\alpha_j}\). The remaining differentiated series is exactly \(R_{k+1}\). The compact bounds (11), the same bounds for \(R_{k+1}\), and finiteness of \(\mu_{k+1}\) justify the termwise identity against every smooth compactly supported test function.

Starting with (16), differentiate and apply the atomic/absolutely-continuous split to (17). Induction gives

\[
\boxed{\mu_n=0\quad\text{for every }n\ge0.}
\tag{18}
\]

There is no separation assumption on the projected atoms in this step. In particular, it remains valid when infinitely many large-spin atoms approach one chiral-energy threshold.

Fix a value \(\alpha\) attained by the support, and form the finite signed measure

\[
\nu_\alpha
=\sum_{\alpha_j=\alpha}d_j\delta_{\beta_j}.
\tag{19}
\]

The mass of \(\mu_n\) at the singleton \(\{\alpha\}\) is zero. Thus every moment of \(\nu_\alpha\) vanishes. Moreover, for each \(0<\eta<1\),

\[
\int e^{\eta\beta}\,d|\nu_\alpha|(\beta)
\le\sum_{\alpha_j=\alpha}|c_j|
e^{-\alpha-(1-\eta)\beta_j}<\infty.
\tag{20}
\]

The moment-generating function is therefore holomorphic for \(\operatorname{Re}z<\eta\). Every derivative at \(z=0\) is zero, so it vanishes near zero and then throughout this connected half-plane. In particular its Laplace transform vanishes for every nonnegative real argument. The finite-measure uniqueness argument used after (14) gives \(\nu_\alpha=0\).

This holds for each projected atom \(\alpha\). Since \((E,J)\mapsto(\alpha,\beta)\) is one-to-one and coincident original points were combined, every \(d_j\), hence every \(c_j\), is zero. This proves the theorem.

## Single cap

The argument also gives a useful strengthening. Instead of all-temperature convergence in (1), suppose only

\[
P_{\mathrm{abs}}(s)
=\sum_j|c_j|e^{-2\pi sE_j}<\infty,
\qquad
0<s<\frac1{2v}.
\tag{21}
\]

If the transform vanishes on a nonempty open arc of \(\mathcal C_v\) contained in \(y>s\), it is again zero.

To verify this, put \(\rho=2vs<1\). The holomorphy domain in (7) becomes

\[
\Omega_\rho
=\{\zeta\ne0:
1+\operatorname{Re}\zeta>\rho,\
1+\operatorname{Re}(\zeta^{-1})>\rho\}.
\tag{22}
\]

The accessible physical arc is \(1+\cos\theta>\rho\). It is connected and contains \(\zeta=1\); the whole positive axis lies in the same component. Thus the same identity theorem gives (8).

Choose \(0<\eta<1-\rho\). Then

\[
C_\eta:=\sum_j|d_j|e^{\eta\beta_j}
\le P_{\mathrm{abs}}(s)<\infty,
\qquad
\|\mu_n\|_{\mathrm{TV}}
\le C_\eta n!\eta^{-n}.
\tag{23}
\]

The second inequality follows by retaining the \(n\)-th term of \(e^{\eta\beta}\). It supplies the direct bounds

\[
\|R_k\|_{L^1([0,L])}
\le C_\eta\eta^{-k}(e^{L/\eta}-1),
\qquad
\|R_k\|_{L^\infty([0,L])}
\le C_\eta\eta^{-(k+1)}e^{L/\eta}.
\tag{24}
\]

These follow by integrating or bounding the shifted power kernels in (10) and summing the resulting exponential series. The weighted Laplace interchange is absolutely convergent for \(\lambda>1/\eta\), and the conditional measures (19) have an exponential moment of width \(\eta\). Every subsequent uniqueness and derivative step therefore applies unchanged.

The strict inequality \(s<1/(2v)\) is a sufficient hypothesis for this argument; no assertion is made at its boundary. For the frequently used \(s=v=1/2\), the condition holds and the accessible circle arc is \(y>1/2\).

## Polar extension and curve crossing

If \(E_j\ge|J_j|-C\), shift every energy to \(E_j+C\). The shifted spectrum is pure and still obeys (1), while its transform is \(e^{-2\pi Cy}\Theta_\mu(x,y)\). That factor never vanishes on \(\mathcal C_v\), so the theorem applies. A finite polar part has bounded defect and is covered in this way.

For reduced physical transforms \(F_\mu(x+iy)=\sqrt y\,\Theta_\mu(x,y)\), the square-root factor is also nonzero on the circle, so their circle restrictions are injective under the same hypotheses.

Consequently:

* No nonzero signed locally finite integer atomic spectrum with the stated convergence and bounded purity defect can vanish both on the warm line and its \(S\)-image circle. Vanishing on the circle alone already forces zero.
* Suppose two atomic spectra obey \(F_\ell(x+iv)=F_\ell(S(x+iv))\) for all real \(x\). If their warm traces agree, their difference vanishes on the image circle, so their complete spectral measures agree. This also applies with the same prescribed vacuum.
* With integer spins and a fixed common vacuum, equality of warm traces is equivalent to equality of every spin-resolved thermal sum \(\sum_{j:J_j=J}c_j e^{-2\pi vE_j}\). Absolute convergence justifies Fourier uniqueness. Thus these sums determine at most one atomic completion satisfying the entire curve-crossing identity.

**Fully modular corollary.** At any fixed \(v>0\), two target-class spectra with the same prescribed vacuum are identical if

\[
A_J(v)=\sum_{j:J_j=J}d_j e^{-2\pi vE_j}
\]

agrees between them for every signed integer spin \(J\). Indeed, these equalities identify their entire warm traces by absolute Fourier convergence; full S invariance then identifies their traces on \(\mathcal C_v\), and the atomic-circle theorem identifies their spectral measures. Coincident atoms are compared by total multiplicity. This requires all spin-resolved values, not just the scalar thermal sum \(P(v)=\sum_J A_J(v)\) or the spin-zero sector. No parity assumption is made.

The theorem does not identify that completion or prove its full modularity. For a single spectrum with nonzero warm trace, crossing asserts equality of two different restrictions, not that its circle restriction vanishes. In particular, the transformed term cannot simply be assumed to possess an atomic pure spectral representation, and the theorem cannot yet be applied to a general crossing residual.

The known continuous counterexample is consistent with the proof: its inverse-Laplace projection has an absolutely continuous part, which can cancel the Volterra density in (15). The atomic/singular decomposition used here is precisely the extra information absent there. This is a discreteness-based rigidity result, without a new existence theorem or bound on \(\kappa_*\).

## Review status

Independent review passed for both the full theorem and its single-cap strengthening. The review checked the circle parameterization, compact convergence bound, Laplace interchange, elementary transform uniqueness, zero-extended derivative induction including \(\alpha=0\), dense projected support, conditional moment determinacy, polar extension, accessible arc, and all cap-dependent constants. The strict condition \(2vs<1\) and the distinction between circle injectivity and modular propagation remain part of the result.
