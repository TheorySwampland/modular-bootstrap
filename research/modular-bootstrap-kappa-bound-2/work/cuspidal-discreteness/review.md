# Independent review

The conditional obstruction is valid. Absolute summability of the Maass coefficients after multiplication by each fixed Fourier coefficient makes every nonzero spin inverse Laplace measure absolutely continuous. It therefore excludes a nonzero purely atomic spectrum with zero scalar part. The proposed sufficient weighted square summability condition has the correct exponential weight and polynomial exponent. Neither condition follows here from ordinary smoothness or thermal summability.

## Assumption

Consider a modular invariant function

\[
F(x+iy)=\sqrt y\sum_\alpha d_\alpha
e^{-2\pi yE_\alpha+2\pi ixJ_\alpha},
\qquad
E_\alpha\ge |J_\alpha|,\quad E_\alpha\ge b>0,\quad J_\alpha\in\mathbb Z.
\]

The coefficients may be signed or complex. Assume the counting measure is purely atomic and locally finite and that

\[
\sum_\alpha |d_\alpha|e^{-tE_\alpha}<\infty
\quad\text{for every }t>0.
\]

Assume also that the scalar Fourier component is identically zero. Coefficients at coincident spectral points are combined.

These conditions imply smoothness and rapid decay at the cusp. Every derivative inserts only powers of \(E_\alpha,J_\alpha,y\), together with powers of \(y^{-1}\). On compact sets, thermal summability dominates these powers because \(|J|\le E\). At large \(y\), splitting the Boltzmann factor and using \(E\ge b\) gives exponential decay for every derivative. Hence \(F\in L^2(\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H)\).

The zero scalar component puts \(F\) in the cuspidal subspace. One direct justification is to unfold its inner product against an incomplete Eisenstein series with a compactly supported height test function: the result is the integral of the zero scalar component. The usual cuspidal spectral resolution consequently gives

\[
F=\sum_k c_k u_k\quad\text{in }L^2,
\qquad
u_k(x+iy)=\sqrt y\sum_{n\ne0}\rho_k(n)
K_{ir_k}(2\pi|n|y)e^{2\pi inx},
\]

where the \(u_k\) have norm one. No simplicity of the Maass eigenspectrum, Hecke normalization, parity assumption, or nonvanishing of a designated Fourier coefficient is required. The standard spectral framework and Fourier expansion are reviewed in [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, Section 2 and Appendix A](https://arxiv.org/html/2107.10744).

Real spectral parameters are taken nonnegative. Any exceptional parameters \(r_k=i\sigma_k\), \(0<\sigma_k<1/2\), form a finite set and can be treated separately throughout. Their inclusion does not change the conclusion.

## Inverse measure

For each fixed \(n\ne0\), impose

\[
A_n:=\sum_{k:\,r_k\in\mathbb R}|c_k\rho_k(n)|<\infty.
\]

The integral representation [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9), followed by \(E=|n|\cosh u\), gives

\[
K_{ir}(2\pi|n|y)
=\int_{|n|}^\infty e^{-2\pi yE}
\frac{\cos(r\,\operatorname{arcosh}(E/|n|))}
{\sqrt{E^2-n^2}}\,dE.
\]

For real \(r\), the cosine has absolute value at most one. Thus the coefficient assumption defines the density

\[
g_n(E)=\frac{\mathbf1_{E>|n|}}{\sqrt{E^2-n^2}}
\left[
\sum_{k:\,r_k\in\mathbb R}c_k\rho_k(n)
\cos\!\left(r_k\operatorname{arcosh}\frac E{|n|}\right)
+
\sum_{k:\,r_k=i\sigma_k}c_k\rho_k(n)
\cosh\!\left(\sigma_k\operatorname{arcosh}\frac E{|n|}\right)
\right].
\]

The real-parameter series is uniformly convergent in the variable \(u=\operatorname{arcosh}(E/|n|)\). Its absolute value is bounded by \(A_n\). The exceptional sum is finite and grows at most polynomially in \(E\). Therefore \(g_n\) is locally integrable, including at \(E=|n|\), and

\[
\int_{|n|}^\infty e^{-2\pi yE}|g_n(E)|\,dE<\infty
\quad(y>0).
\]

There is no threshold atom: the possible singularity is only an integrable inverse square root. Fubini's theorem now identifies the Laplace transform of this density with \(\sum_kc_k\rho_k(n)K_{ir_k}(2\pi|n|y)\).

The connection to the original atomic spectrum needs more than a formal termwise spectral expansion. Restrict the \(L^2\) expansion to the cusp strip
\(-1/2\le x\le1/2,\ 1\le y\le2\), which lies in the fundamental domain, and project onto its \(n\)-th Fourier component. The projected partial sums converge in \(L^2([1,2],dy/y^2)\). On the other hand,

\[
|K_{ir}(2\pi|n|y)|\le K_0(2\pi|n|y)
\]

for real \(r\), so the same projected series converges uniformly on every compact positive \(y\) interval by the assumed \(A_n<\infty\). Consequently the two Fourier coefficients agree almost everywhere on \([1,2]\), and continuity makes the agreement pointwise there.

Divide the identified Fourier coefficient by \(\sqrt y\), in accordance with the reduced partition convention. Let \(\mu_n=\sum_{\alpha:J_\alpha=n}d_\alpha\delta_{E_\alpha}\). Both
\(\int e^{-2\pi yE}\,d\mu_n(E)\) and \(\int e^{-2\pi yE}g_n(E)\,dE\) are holomorphic for \(\Re y>0\). Their equality on \([1,2]\) therefore extends to that half-plane. Uniqueness of the Laplace transform for exponentially integrable signed or complex measures yields

\[
\mu_n=g_n(E)\,dE.
\]

The left side is purely atomic, while the right side is absolutely continuous, so both vanish. Applying this argument to every \(n\ne0\), together with the zero scalar component, proves

\[
\boxed{F=0.}
\]

In particular, a nonzero atomic cusp spectrum must fail the displayed absolute coefficient summability for at least one spin where its atomic measure is nonzero.

## Fourier coefficient bound

The normalization matters. For a norm one cusp form and fixed nonzero \(n\), Parseval on the cusp strip gives

\[
|\rho_k(n)|^2 I_n(r_k)\le1,\qquad
I_n(r):=\int_1^2|K_{ir}(2\pi|n|y)|^2\,\frac{dy}{y}.
\]

For real \(r\to\infty\), the defining series [DLMF 10.25.2](https://dlmf.nist.gov/10.25.E2) gives

\[
I_{ir}(z)=\frac{(z/2)^{ir}}{\Gamma(1+ir)}
\left[1+\epsilon_r(z)\right],
\qquad
|\epsilon_r(z)|
\le \exp\!\left(\frac{z^2}{4r}\right)-1
=O_n(r^{-1})
\]

uniformly on \(2\pi|n|\le z\le4\pi|n|\). The explicit bound follows from \(|(1+ir)_m|\ge r^m\) in every nonconstant series term.

The connection formula [DLMF 10.27.4](https://dlmf.nist.gov/10.27.E4) and the gamma identity
\(|\Gamma(1+ir)|^2=\pi r/\sinh(\pi r)\), obtained from [DLMF 5.4.3](https://dlmf.nist.gov/5.4.E3) by the gamma recurrence, imply

\[
K_{ir}(z)=-B(r)
\left[\sin\!\left(r\log(z/2)-\arg\Gamma(1+ir)\right)
+O_n(r^{-1})\right],
\qquad
B(r)^2=\frac{\pi}{r\sinh(\pi r)}.
\]

The sign is immaterial, but the normalization \(B(r)\) fixes the exponential weight. With \(z=2\pi|n|y\), the phase is \(r\log y\) plus a constant. Thus

\[
\int_1^2\sin^2(r\log y+\vartheta)\,\frac{dy}{y}
=\frac{\log2}{2}+O(r^{-1})
\]

uniformly in \(\vartheta\). The uniform error in the preceding Bessel approximation gives

\[
I_n(r)=\frac{\pi}{r\sinh(\pi r)}
\left[\frac{\log2}{2}+O_n(r^{-1})\right]
\asymp_n\frac{e^{-\pi r}}r.
\]

For \(r\) in a bounded interval, \(I_n(r)\) is continuous and strictly positive: the Bessel function cannot vanish identically on the integration interval. Compactness supplies a positive lower bound there. Combining both regimes proves

\[
\boxed{|\rho_k(n)|\le C_n\sqrt{1+r_k}\,e^{\pi r_k/2}}
\]

for real \(r_k\ge0\). The constant may depend on the fixed spin \(n\); no uniform estimate as \(|n|\to\infty\) is being claimed.

## Sufficient condition

Suppose, for some \(\epsilon>0\),

\[
\sum_{k:\,r_k\in\mathbb R}|c_k|^2
e^{\pi r_k}(1+r_k)^{3+\epsilon}<\infty.
\]

The Fourier coefficient bound and Cauchy–Schwarz give, for every fixed nonzero \(n\),

\[
\sum_k|c_k\rho_k(n)|
\le C_n
\left[\sum_k|c_k|^2e^{\pi r_k}(1+r_k)^{3+\epsilon}\right]^{1/2}
\left[\sum_k(1+r_k)^{-2-\epsilon}\right]^{1/2}.
\]

The last sum converges by \(N(R)=\#\{k:0\le r_k\le R\}=O(R^2)\), with eigenvalues counted with multiplicity. This follows from the classical Weyl law, stated with the Laplace eigenvalue as counting variable in [Miller, Theorem 1.1](https://sites.math.rutgers.edu/~sdmiller/sl3/sl3spectrum.pdf). Dyadic summation leaves a convergent geometric series with ratio \(2^{-\epsilon}\). Finitely many exceptional modes add a finite contribution. Hence the sufficient condition implies the atomic obstruction.

The exponent \(3+\epsilon\) is therefore correct for this argument: one power comes from the squared Fourier coefficient bound and a further \(2+\epsilon\) makes the spectral count summable. No sharpness claim is made.

## Limitation

Smooth rapid cusp decay gives control of polynomial spectral weights through powers of the Laplacian. It does not establish the critical exponential condition above. Even decay faster than every polynomial in \(r_k\) is insufficient for the weighted square sum containing \(e^{\pi r_k}\). The atomic thermal representation has not been shown here to bridge that gap.

The unrestricted question must remain open in this unit. [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, Section 4.4](https://arxiv.org/html/2107.10744#S4.SS4) explicitly raises the possibility of an atomic inverse Laplace transform of an infinite cuspidal combination as the missing step in scalar spectral determinacy. The present conditional theorem controls a convergent subclass; it does not settle that question or prove universal uniqueness from scalar data.
