# Continuous cusp counterexample

There is a nonzero homogeneous modular function with a real signed, atomless spectral measure, integer spins, support \(E\ge |J|\), positive gap at least 1, zero scalar component, and a global total-variation thermal bound \(P_{\mathrm{abs}}(t)\le Dt^{-2}\), for which both of the additional regularity hypotheses in the [atomic cusp obstruction](../cuspidal-discreteness/REPORT.md) fail. It extends holomorphically to the full product of left and right upper half-planes. Thus open-domain analyticity and even this polynomial thermal cap do not imply the critical regularity condition.

The measure is absolutely continuous in energy. It is not a discrete integer spectrum, and it does not resolve the atomic cuspidal question or the target existence problem. The construction isolates the role of atomicity: a proof of the missing regularity implication must use that extra structure, or a stronger hypothesis than the analytic and thermal properties exhibited here.

## Spectral choice

Choose an orthonormal sequence of simultaneous Laplace, Hecke, and reflection eigenforms for \(\mathrm{PSL}_2(\mathbb Z)\), with real spectral parameters satisfying

\[
r_j\ge2^j,\qquad r_{j+1}-r_j\ge1.
\tag{1}
\]

The unbounded cuspidal spectrum permits this subsequence; no assumption of spectral simplicity is needed. The underlying Weyl law is stated, with eigenvalue as counting variable, in [Miller, Theorem 1.1](https://sites.math.rutgers.edu/~sdmiller/sl3/sl3spectrum.pdf). Normalize each form's phase so that \(\rho_j(1)>0\), and write

\[
u_j(x+iy)=\rho_j(1)\sqrt y
\sum_{n\ne0}\lambda_j(n)K_{ir_j}(2\pi|n|y)e^{2\pi inx},
\qquad \lambda_j(1)=1.
\tag{2}
\]

The eigenvalues \(\lambda_j(n)\) are real for positive \(n\), and reflection gives \(\lambda_j(-n)=\epsilon_j\lambda_j(n)\), \(\epsilon_j\in\{1,-1\}\). Consequently all the coefficients used below are real. If an odd form is present, the chosen phase makes its function purely imaginary on the real upper half-plane; this is consistent with real signed spectral coefficients and does not require parity symmetry of a spectral partition function. The standard Fourier and normalization conventions are recorded in the [source audit](../cuspidal-discreteness/source.md).

Uniformly in \(j\), the elementary Hecke bound is

\[
|\lambda_j(n)|\le H_{|n|}:=\frac{\sigma_1(|n|)}{\sqrt{|n|}}
\le d(|n|)\sqrt{|n|}.
\tag{3}
\]

For clarity, no constant depending on \(j\) is hidden here. The normalized Hecke operator is

\[
T_nf(z)=\frac1{\sqrt n}\sum_{ad=n}\sum_{b=0}^{d-1}
f\!\left(\frac{az+b}{d}\right).
\]

There are \(\sigma_1(n)\) summands. A cusp form is globally bounded, so taking the supremum norm in \(T_nu_j=\lambda_j(n)u_j\) proves (3). This is the normalization used, for example, in [*Rigorous computation of Maass cusp forms of squarefree level*, Section 2](https://link.springer.com/article/10.1007/s40993-022-00393-y).

Set

\[
b_j=\frac1j,\qquad c_j=\frac{b_j}{\rho_j(1)},
\qquad F_L=\sum_{j=1}^L c_j u_j.
\tag{4}
\]

Every \(F_L\) is a homogeneous modular cusp function. The remainder of the proof constructs a nonzero limit with the stated spectral measure and determines its actual orthonormal coefficients.

## Gaussian estimate

If real frequencies \(\xi_k\) are separated by at least 1, then

\[
\int_{\mathbb R}e^{-(u-v)^2}
\left|\sum_k a_ke^{i\xi_ku}\right|^2du
\le C\sum_k|a_k|^2
\tag{5}
\]

for every finite coefficient family and every \(v\in\mathbb R\), with an absolute constant. Indeed the Gram matrix is

\[
\sqrt\pi\,e^{-(\xi_k-\xi_\ell)^2/4}
e^{i(\xi_k-\xi_\ell)v}.
\]

Its absolute row sums are at most \(\sqrt\pi[1+2\sum_{m\ge1}e^{-m^2/4}]\); the Schur bound proves (5). On a unit interval centered at \(v\), the Gaussian is at least \(e^{-1/4}\). Apply this to the separated frequency set \(\{\pm r_j\}\). It follows that for each \(n\ne0\) the cosine series

\[
A_n(u)=\sum_{j\ge1}b_j\lambda_j(n)\cos(r_ju)
\tag{6}
\]

converges in \(L^2\) on every bounded interval, and

\[
\sup_{v\in\mathbb R}\|A_n\|_{L^2([v,v+1])}
\le C H_{|n|}\|b\|_{\ell^2}.
\tag{7}
\]

The same inequality holds for every tail, with \(\|b\|_{\ell^2}\) replaced by \((\sum_{j>L}|b_j|^2)^{1/2}\). This tail estimate is essential: no pointwise convergence, boundedness of \(A_n\), or absolute summation over \(j\) is being presumed.

## Atomless inverse measure

For \(N=|n|\), push the locally integrable signed measure \(A_n(u)\,du\) on \([0,\infty)\) forward by \(E=N\cosh u\). The resulting measure is

\[
d\mu_n(E)=g_n(E)\,dE,
\qquad
g_n(E)=\mathbf1_{E>N}
\frac{A_n(\operatorname{arcosh}(E/N))}{\sqrt{E^2-N^2}}.
\tag{8}
\]

It has no threshold atom: the source measure assigns zero mass to \(u=0\), and its mass on a compact energy interval is the integral of an \(L^1\) function on the corresponding finite \(u\)-interval. Absolute continuity follows by the smooth change of variable away from the threshold, together with the absence of a threshold atom. The formula holds almost everywhere and does not assume a bounded threshold value of \(A_n\).

For \(t>0\), Cauchy–Schwarz on successive unit intervals gives

\[
\begin{aligned}
\int e^{-2\pi tE}\,d|\mu_n|(E)
&=\int_0^\infty e^{-2\pi tN\cosh u}|A_n(u)|\,du\\
&\le C H_N\|b\|_2\sum_{k\ge0}e^{-2\pi tN\cosh k}
\le C_t H_N\|b\|_2e^{-2\pi tN}.
\end{aligned}
\tag{9}
\]

For the last inequality, convexity yields \(\cosh k\ge1+\gamma k\) for integers \(k\ge0\), with \(\gamma=\cosh1-1>0\); sum the resulting geometric series and use \(N\ge1\). Therefore the full signed measure

\[
\mu(dE,dJ)=\sum_{n\ne0}\mu_n(dE)\,\delta_n(dJ)
\tag{10}
\]

satisfies

\[
\int e^{-2\pi tE}\,d|\mu|(E,J)
\le 2C_t\|b\|_2\sum_{N\ge1}H_Ne^{-2\pi tN}<\infty.
\tag{11}
\]

It is supported on \(E\ge|J|\ge1\), and has no scalar part. Replacing \(b\) by a tail proves convergence of the finite-sum measures \(\mu^{(L)}\) to \(\mu\) in every thermal total-variation norm. In particular, the interchange below follows from norm convergence rather than an unjustified interchange of a nonabsolutely convergent coefficient series.

The [Bessel integral](https://dlmf.nist.gov/10.32.E9)

\[
K_{ir}(z)=\int_0^\infty e^{-z\cosh u}\cos(ru)\,du
\]

identifies the transform of \(\mu^{(L)}\) with the finite cusp sum \(F_L\). Hence

\[
F(x+iy):=\sqrt y\sum_{n\ne0}e^{2\pi inx}
\int e^{-2\pi yE}\,d\mu_n(E)
=\lim_{L\to\infty}F_L(x+iy),
\tag{12}
\]

locally uniformly on the upper half-plane. Full modular invariance passes to this limit, and its scalar Fourier coefficient is zero.

## Analyticity and actual coefficient

The measure gives a direct holomorphic extension, without assuming a boundary regularity theorem. For independent \(z,w\in\mathbb H\), define

\[
\mathcal F(z,w)=
\left(\frac{z+w}{2i}\right)^{1/2}
\sum_{n\ne0}\int
e^{\pi i[z(E+n)+w(E-n)]}\,d\mu_n(E).
\tag{13}
\]

The square root has its holomorphic branch on the right half-plane. Purity implies

\[
\left|e^{\pi i[z(E+n)+w(E-n)]}\right|
\le e^{-2\pi E\min(\operatorname{Im}z,\operatorname{Im}w)}.
\]

Equation (11) therefore gives locally normal convergence of (13) and of the finite-sum approximants throughout \(\mathbb H\times\mathbb H\). The physical slice is \((z,w)=(\tau,-\bar\tau)\), where \(\mathcal F=F\). This is the full open left-right domain, equivalently the rank-one crown written with the second half-plane reflected. Nothing here asserts a uniform norm at its boundary.

The coefficients in (4) really are the \(L^2\) spectral coefficients of \(F\). To check this directly, let \(y_0=\sqrt3/2\). The constants in (9) may be chosen uniformly for \(y\ge y_0\), and (11) bounds each tail transform by

\[
|F-F_L|(x+iy)
\le C\sqrt y\left(\sum_{j>L}|b_j|^2\right)^{1/2}
\sum_{N\ge1}H_Ne^{-2\pi yN}.
\tag{14}
\]

The squared right side is integrable against \(dx\,dy/y^2\) on the standard fundamental domain: its width is at most 1, its height is at least \(y_0\), and it decays exponentially at infinity. Thus \(F_L\to F\) in \(L^2\). Orthonormality proves that the coefficients are exactly \(c_j\), with zero coefficients on the unused basis vectors. They are nonzero, so \(F\ne0\).

## Subcritical and critical norm

For every \(0<\alpha<\pi/2\), the Fourier expansion and the Hecke bound give an elementary lower bound

\[
\rho_j(1)\ge C_\alpha e^{\alpha r_j}.
\tag{15}
\]

Indeed, shift the contour by \(i\alpha\) in the whole-line representation of \(K_{ir}(z)\). For \(z>0\) and \(r\ge0\), the vertical sides vanish and

\[
|K_{ir}(z)|\le e^{-\alpha r}K_0(z\cos\alpha).
\]

Consequently

\[
|u_j(x+iy)|\le
2\rho_j(1)e^{-\alpha r_j}\sqrt y
\sum_{N\ge1}H_N K_0(2\pi Ny\cos\alpha).
\]

The squared expression after removing \(\rho_j(1)e^{-\alpha r_j}\) has a finite integral on the strip \(|x|\le1/2\), \(y\ge y_0\), independently of \(j\). Since the fundamental-domain norm of \(u_j\) equals 1, (15) follows. This argument retains the normalization factor; it does not assume polynomial bounds on unit-norm Fourier coefficients.

Thus, for every \(\beta<\pi\) and every fixed real \(m\),

\[
\sum_j|c_j|^2e^{\beta r_j}(1+r_j)^m<\infty,
\tag{16}
\]

by choosing \(\beta/2<\alpha<\pi/2\) and using (1). On the other hand, the previously [proved and independently reviewed Fourier bound](../cuspidal-discreteness/review.md) is

\[
\rho_j(1)\le C\sqrt{1+r_j}\,e^{\pi r_j/2}.
\]

Therefore, for every \(q>1\),

\[
\sum_j|c_j|^2e^{\pi r_j}(1+r_j)^q
\ge C^{-2}\sum_j\frac{(1+r_j)^{q-1}}{j^2}
=\infty.
\tag{17}
\]

In particular every sufficient norm with exponent \(q=3+\epsilon\) diverges. The direct spin-one absolute coefficient condition also fails exactly:

\[
\sum_j|c_j\rho_j(1)|=\sum_j\frac1j=\infty.
\tag{18}
\]

Equations (11), (13), (16), (17), and (18) show the distinction precisely: all thermal total-variation integrals and all subcritical spectral exponential norms are finite, while both proposed critical regularity criteria fail. The energy measure remains atomless throughout; no conclusion about a discrete integer cusp spectrum follows.

## Polynomial thermal cap

The example obeys a stronger uniform estimate than mere finiteness of (11). Since \(d(N)\le2\sqrt N\), (3) gives \(H_N\le2N\). Retain the first bound in (9), whose constant is independent of \(t\). Summing over both spin signs gives

\[
P_{\mathrm{abs}}(t):=\int e^{-2\pi tE}\,d|\mu|(E,J)
\le4C\|b\|_2\sum_{k\ge0}\sum_{N\ge1}
N e^{-2\pi tN\cosh k}.
\tag{19}
\]

For \(s>0\),

\[
\sum_{N\ge1}Ne^{-sN}
=\frac1{4\sinh^2(s/2)}\le\frac1{s^2}.
\]

Applying this with \(s=2\pi t\cosh k\) proves the global polynomial cap

\[
P_{\mathrm{abs}}(t)
\le \frac{C\|b\|_2}{\pi^2t^2}
\sum_{k\ge0}\operatorname{sech}^2k
=\frac D{t^2}
\qquad(t>0),
\tag{20}
\]

where \(D<\infty\) is independent of \(t\). For every fixed \(a>0\), the elementary maximum \(\sup_{x>0}xe^{-x}=e^{-1}\) then gives

\[
P_{\mathrm{abs}}(t)
\le\frac{D}{2\pi ae}\,t^{-1}e^{2\pi a/t}
\qquad(t>0).
\tag{21}
\]

Thus the counterexample satisfies the same form of Cardy upper estimate available for the signed difference of an actual positive pair. For any fixed \(a>0\) and any prescribed positive coefficient in that upper estimate, a sufficiently small positive scalar multiple of \(\mu\) satisfies it; nonzero rescaling preserves atomlessness and both critical-regularity failures. No uniform choice of that coefficient as \(a\to0\) is inferred. Satisfying this upper estimate does not assert that \(\mu\) is a difference of positive target partitions.

The [independent review](review.md) checked the full construction, including normalization, the Gaussian tail estimate, absence of a threshold atom, thermal convergence, identification of the actual \(L^2\) coefficients, the contour bound, the critical divergence, and the polynomial thermal cap. Equation (17) asserts divergence for \(q>1\); it does not establish divergence of the unweighted critical sum \(\sum_j|c_j|^2e^{\pi r_j}\).
