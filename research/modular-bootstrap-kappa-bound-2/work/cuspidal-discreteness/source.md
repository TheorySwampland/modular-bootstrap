# Cuspidal discreteness source audit

Date: 2026-09-29. Question: must a modular function

\[
F(x+iy)=\sqrt y\sum_{E,J}d(E,J)e^{-2\pi yE+2\pi ixJ}
\]

vanish if its signed spectrum is pure point, \(J\in\mathbb Z\), \(E\geq |J|\), \(E\geq b>0\), every positive-temperature total-variation sum converges, and the entire \(J=0\) Fourier coefficient vanishes? The audit establishes no such general theorem.

## Explicit open problem

Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, [*Harmonic analysis of 2d CFT partition functions*, arXiv:2107.10744v3](https://arxiv.org/html/2107.10744v3), §4.4, explicitly identify the relevant unresolved step: whether a linear combination of Maass cusp forms can have an inverse Laplace transform consisting of delta functions. Their scalar-only spectral-determinacy proposal depends on excluding this possibility; they do not prove it.

Their proved conditional reconstruction instead uses light data, all scalar data, and spin-one data, together with simplicity of the cuspidal Laplacian spectrum. Substituting another fixed nonzero spin needs an additional Fourier-coefficient nonvanishing assumption. Equation (2.11) explains why a zero scalar mode kills the Eisenstein overlap. It does not kill the cuspidal subspace. Appendix A.2 also specifies that their first-Fourier-coefficient normalization is not unit \(L^2\) normalization.

The present pure-cone hypothesis is stronger than the general difference of spectra contemplated there. Thus their unresolved statement is not a proof that this narrower question is open in every possible formulation; it does rule out citing their spectral decomposition as a solution.

The later [*Properties of scalar partition functions of 2d CFTs*, arXiv:2505.18314, §8](https://arxiv.org/html/2505.18314) still retains cusp overlaps in the spinning-sector reconstruction, equations (8.2)–(8.3). Its scalar projection does not determine those terms.

## Normalization issue

For a unit-\(L^2\)-norm Hecke–Maass form written as

\[
u_n(z)=\rho_n(1)\sqrt y\sum_{j\ne0}\lambda_n(j)K_{ir_n}(2\pi |j|y)e^{2\pi ijx},
\]

the standard normalization is

\[
|\rho_n(1)|^2=\frac{2\cosh(\pi r_n)}{L(1,\operatorname{sym}^2u_n)}.
\]

This exact convention appears in [Buttcane–Khan, arXiv:1606.06703, §4, equation (4.1)](https://arxiv.org/html/1606.06703). The identity is an unconditional normalization identity; their separate fourth-moment theorem's conditional hypothesis is irrelevant to it. [Blomer–Corbett, *A symplectic restriction problem*, equation (3.4)](https://link.springer.com/article/10.1007/s00208-021-02268-6) gives the corresponding Rankin–Selberg norm identity in Whittaker normalization.

Consequently, the coefficient multiplying a Bessel function in a Fourier mode is \(c_n\rho_n(1)\lambda_n(j)\), where \(c_n=(F,u_n)\). It is not merely \(c_n\). The \(\cosh(\pi r_n)^{1/2}\) factor must be retained.

Under the question's assumptions, every hyperbolic Laplacian power of \(F\) is in \(L^2\): differentiation costs powers of \(E,J,y\), and the absolutely convergent thermal sums plus \(E\geq b\) give exponential cusp decay. Integration by parts therefore gives

\[
|c_n|\leq\|(1+\Delta)^NF\|_2(1+\tfrac14+r_n^2)^{-N}
\]

for every integer \(N\geq0\). This familiar rapid polynomial decay does not establish absolute summability after multiplication by \(\rho_n(1)\). A proof using stronger analytic continuation estimates would have to supply the needed exponential rate explicitly. Smoothness alone does not justify exchanging inverse Laplace transformation with the cuspidal sum.

## A valid restricted lemma

Fix \(j\ne0\). For real spectral parameters, suppose as an additional hypothesis that the Fourier mode has an expansion

\[
\frac{F_j(y)}{\sqrt y}=\sum_n b_{n,j}K_{ir_n}(2\pi |j|y),
\qquad \sum_n|b_{n,j}|<\infty.
\]

Then its inverse Laplace measure is absolutely continuous. Indeed, [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9), followed by \(E=|j|\cosh t\), gives

\[
K_{ir}(2\pi |j|y)=\int_{|j|}^{\infty}e^{-2\pi yE}
\frac{\cos(r\operatorname{arcosh}(E/|j|))}{\sqrt{E^2-j^2}}\,dE.
\]

The summability assumption permits the interchange and bounds the resulting density by

\[
\frac{\sum_n|b_{n,j}|}{\sqrt{E^2-j^2}}.
\]

This bound is locally integrable, including at the threshold, and has finite Laplace integral at every \(y>0\). Uniqueness of the Laplace transform then implies that if the same Fourier mode has a pure-point inverse Laplace measure, both measures vanish. If this additional summability condition holds for every nonzero \(j\), and \(F_0=0\), then \(F=0\).

The finitely many possible exceptional imaginary spectral parameters can be added separately; each gives an atomless density with polynomial growth, so the conclusion persists. The lemma covers finite cuspidal sums. It also identifies exactly the missing hypothesis in an attempted general proof: convergence of the modular spectral expansion in \(L^2\), or even smooth convergence on compact sets, is insufficient to establish the displayed absolute summability of the inverse-Laplace coefficients. This audit does not show that the question's physical thermal condition supplies it.
