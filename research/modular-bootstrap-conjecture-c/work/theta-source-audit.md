# Scalar theta source audit and an endpoint obstruction

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/statement.md), with \(c_L=c_R=c>1\), \(a=(c-1)/12\), and the ordinary scalar height pairing used in [scalar-functional-route.md](scalar-functional-route.md).

## Result

Exact scalar annihilators of the constant and Eisenstein spectrum exist. The elementary completed-zeta construction has endpoint rates \(\pi\) at both ends and an ordinary vacuum action only for \(c<7\). Its construction, primary sign, and precise divergence are proved in [theta-functional-route.md](theta-functional-route.md).

This note adds an obstruction with weaker regularity assumptions. If a nonzero locally integrable height weight is an exact Eisenstein annihilator and satisfies absolute envelopes

\[
|\psi(y)|\leq C y^m e^{-Ay}\quad(y\geq1),
\qquad
|\psi(y)|\leq C y^{-n}e^{-B/y}\quad(0<y\leq1),
\tag{1}
\]

where \(A,B>0\) and \(m,n\) are fixed, then

\[
\boxed{AB\leq4\pi^2.}
\tag{2}
\]

The proof uses the zeros forced by scattering, the Riemann–von Mangoldt formula, and Jensen's formula. It does not require smoothness, a division estimate for completed zeta, or a contour shift for an inverse Mellin transform. The constant in (2) is not asserted to be sharp.

The primary sources inspected do not supply a positive, ordinarily convergent scalar sum rule at arbitrary central charge that excludes a fixed violation of C. Conditional convergence, subtraction, and analytic continuation remain distinct from such a sum rule.

## Functional convention

For the scalar Fourier mode \(F_0\) of the reduced partition function, define

\[
\alpha_\psi(F_0)=
\int_0^\infty\psi(y)F_0(y)\frac{dy}{y^2},
\qquad
W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy.
\tag{3}
\]

Use

\[
\Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s),
\qquad
E_{s,0}(y)=y^s+\varphi(s)y^{1-s},
\qquad
\varphi(s)=\frac{\Lambda(1-s)}{\Lambda(s)}.
\tag{4}
\]

The endpoint hypothesis (1) makes \(W\) entire, by dominated differentiation on every compact \(s\)-set. Exact annihilation on the critical line means

\[
W(s)+\varphi(s)W(1-s)=0,
\qquad \operatorname{Re}s=\frac12.
\tag{5}
\]

It suffices that this hold almost everywhere there: the identity theorem, after clearing meromorphic factors, gives

\[
\Lambda(s)W(s)+\Lambda(1-s)W(1-s)=0
\tag{6}
\]

meromorphically on the plane. At \(s=1\), the second completed-zeta factor has a simple pole and the first is finite. Its residue forces \(W(0)=0\). Thus constant annihilation follows automatically within the entire-Mellin class considered here.

For a real weight, \(W(0)=\int\psi(y)y^{-2}dy=0\) also shows that a nonzero annihilator must change sign on sets of positive measure. This is a statement about the height weight. It does not prevent its Laplace action on primaries above a gap from having one sign.

## Proof of the endpoint obstruction

### Forced zero

Let \(\rho\) be a nontrivial zero of \(\zeta\), with its multiplicity. At \(s=\rho/2\), \(\Lambda(s)\) vanishes with that multiplicity. On the other hand,

\[
\Lambda(1-\rho/2)
=\pi^{-1+\rho/2}\Gamma(1-\rho/2)\zeta(2-\rho)
\ne0,
\tag{7}
\]

because \(0<\operatorname{Re}\rho<1\), the gamma function has no zero, and the argument \(2-\rho\) of the zeta factor has real part greater than one. Equation (6) therefore forces a zero of \(W\) at

\[
1-\frac{\rho}{2}
\tag{8}
\]

with at least the multiplicity of \(\rho\). No assertion about the Riemann hypothesis or simplicity of zeta zeros is used.

If \(\psi\) is not zero almost everywhere, Mellin uniqueness implies \(W\not\equiv0\). Choose a real \(s_0\) with \(W(s_0)\ne0\). The forced zeros (8) have real parts in a fixed bounded interval, and their imaginary heights are half those of the original zeta zeros.

### Jensen lower bound

Let \(N_\zeta(T)\) count nontrivial zeta zeros with \(0<\operatorname{Im}\rho\leq T\), including multiplicity. The needed classical asymptotic is

\[
N_\zeta(T)
=\frac{T}{2\pi}\log\frac{T}{2\pi}
-\frac{T}{2\pi}+O(\log T).
\tag{9}
\]

A primary source with a stronger explicit error bound is [Hasanalizade–Shen–Wong, arXiv:2107.06506v1, 14 July 2021, equation (1.1) and Corollary 1.2](https://arxiv.org/pdf/2107.06506v1). Only the \(O(\log T)\) remainder in (9) is needed.

Let \(n_W(R)\) count all zeros of \(W\) in \(|s-s_0|\leq R\), with multiplicity. Counting both signs of the imaginary part in (8) gives

\[
n_W(R)\geq
\frac{2R}{\pi}\bigl(\log R-\log\pi-1\bigr)
-O(\log R).
\tag{10}
\]

Indeed, all zeta zeros of height at most \(2R-K\), for a fixed sufficiently large \(K\), give zeros in that disk. Replacing \(2R-K\) by \(2R\) in the main term of (9) changes it by \(O(\log R)\).

Jensen's formula and (10) yield, along radii avoiding boundary zeros,

\[
\begin{aligned}
\frac1{2\pi}\int_0^{2\pi}
\log|W(s_0+Re^{i\theta})|\,d\theta
&=\log|W(s_0)|+\int_0^R\frac{n_W(t)}{t}\,dt\\
&\geq
\frac{2R}{\pi}\log R
-\frac{2R}{\pi}(\log\pi+2)+o(R).
\end{aligned}
\tag{11}
\]

The integrated error is \(O((\log R)^2)\), which is \(o(R)\).

### Endpoint upper bound

Absolute convergence gives a bound independent of \(t=\operatorname{Im}s\):

\[
|W(\sigma+it)|
\leq\int_0^\infty|\psi(y)|y^{\sigma-2}\,dy.
\tag{12}
\]

For \(\sigma\to+\infty\), the large-height part is bounded by a constant multiple of

\[
A^{-(\sigma+m-1)}\Gamma(\sigma+m-1).
\]

For \(\sigma\to-\infty\), substitute \(v=1/y\) in the small-height part; it is bounded by a constant multiple of

\[
B^{-(n+1-\sigma)}\Gamma(n+1-\sigma).
\]

The other endpoint contributes a uniformly bounded term in each limit. Stirling's formula therefore gives

\[
\begin{aligned}
\log|W(\sigma+it)|
&\leq \sigma\log\sigma-\sigma(1+\log A)+O(\log\sigma),
&&\sigma\to+\infty,\\
\log|W(\sigma+it)|
&\leq |\sigma|\log|\sigma|-|\sigma|(1+\log B)+O(\log|\sigma|),
&&\sigma\to-\infty.
\end{aligned}
\tag{13}
\]

On bounded \(\sigma\)-intervals, (12) gives a uniform constant instead. The constants in these estimates may depend on the fixed weight.

Average (13) over \(\sigma=s_0+R\cos\theta\). The fixed shift \(s_0\) changes the result by \(o(R)\). The two elementary integrals needed are

\[
\int_0^{\pi/2}\cos\theta\,d\theta=1,
\qquad
\int_0^{\pi/2}\cos\theta\log(\cos\theta)\,d\theta
=\log2-1.
\tag{14}
\]

The resulting upper bound is

\[
\frac1{2\pi}\int_0^{2\pi}
\log|W(s_0+Re^{i\theta})|\,d\theta
\leq
\frac{2R}{\pi}\log R
+\frac{2R}{\pi}(\log2-2)
-\frac{R}{\pi}\log(AB)+o(R).
\tag{15}
\]

Comparing (11) and (15) gives

\[
0\leq \frac{R}{\pi}\log\frac{4\pi^2}{AB}+o(R).
\tag{16}
\]

Division by \(R\) and passage to infinity prove (2).

## Consequence and scope

There is no nonzero compactly supported exact annihilator with support in a closed subinterval of \((0,\infty)\): it satisfies (1) for arbitrarily large \(A,B\). More generally, no nonzero exact annihilator can satisfy arbitrarily large linear exponential rates at both ends. This includes envelopes of the form \(\operatorname{poly}(y,y^{-1})e^{-Ay^p-B/y^p}\) with \(p>1\).

The fixed-\(c\) scalar majorants established in [theta-functional-route.md](theta-functional-route.md#gaussian-envelope-obstruction-for-a-general-theta-seed) have exponential rates \(2\pi a\) at both ends. Thus \(A>2\pi a\) and \(B>2\pi a\) are sufficient strict margins for absolute pairing with the physical scalar partition function. For \(c\geq13\), these margins imply \(AB>4\pi^2\); the present theorem excludes every nonzero exact annihilator possessing them, even if its coefficients and endpoint powers depend on \(c\).

These margins are sufficient conditions. A finite integral by itself does not imply a pointwise exponential envelope, and it certainly does not imply matching bounds for all Euler derivatives. Spikes, oscillation, and nonuniform cancellations cannot be excluded from an integrability statement alone. Accordingly, (2) is not a theorem that every absolutely convergent exact annihilator vanishes at \(c\geq13\).

The theorem also does not exclude \(A,B>\pi\) whenever \(AB\leq4\pi^2\). The separate [smooth-converse theorem](hardy-scalar-route.md) proves \(A\leq\pi\) under bounds on every Euler derivative, by identifying a radial Fourier self-dual function in four dimensions. Within the explicit Schwartz theta-lift class, [theta-functional-route.md](theta-functional-route.md#gaussian-envelope-obstruction-for-a-general-theta-seed) proves the sharper unnormalized product bound \(AB\leq\pi^2\), using absolute Möbius inversion and Hardy uncertainty. These are different hypothesis classes and should remain separately stated.

## Source comparison

### Scalar crossing

The current record of [Benjamin–Chang–Fitzpatrick–Ramella, arXiv:2505.18314](https://arxiv.org/abs/2505.18314) still lists only v1, submitted 23 May 2025. The full text was inspected, particularly §2, §3.3 and Appendix C.

Equations (3.37)–(3.39) impose \(\sum_i\alpha_i=\sum_i\alpha_i/r_i=0\). Their Mellin multiplier kills the discrete powers associated with zeta zeros, but a mean contribution proportional to \(\sum_i\alpha_i/r_i^2\) remains. That operation alone is not annihilation of every Eisenstein mode plus the constant. Radius differentiation of the normalized §2 theta seed does give the latter cancellation. Equations (1.7)–(1.9) expose the strict \(c<7\) convergence regime. Appendix C changes the character prefactor and may produce signed primary coefficients. [Full primary text, v1](https://arxiv.org/html/2505.18314v1).

The exact completed-zeta example and its radius-derivative identification are independently derived in [theta-functional-route.md](theta-functional-route.md). The positive MWK scalar comparison and its missing signed correction are analyzed in [scalar-crossing-route.md](scalar-crossing-route.md).

### Approximate functional equation

The current [Perlmutter record](https://arxiv.org/abs/2509.21672) lists only arXiv:2509.21672v1, submitted 25 September 2025. In §8.2, simultaneous absolute convergence requires

\[
\frac{c-1}{6}<X<\frac6{c-1},
\tag{17}
\]

hence \(c<7\). The extension to arbitrary \(c\) assumes convergence of the subtracted signed \(L\)-series. Appendix H supports the claimed smoothing obstruction (8.28) with a final analyticity argument that is not justified by the stated bounded-strip assumptions. [Primary text, equations (8.18)–(8.23) and Appendix H](https://arxiv.org/html/2509.21672v1).

Here is a direct check of that last issue. Set

\[
G(u)=e^{-u^4}.
\tag{18}
\]

It is even and entire, with \(G(0)=1\), and decays on both real rays. On any fixed vertical strip \(|\operatorname{Re}u|\leq L\), write \(u=x+it\). Then

\[
\log|G(x+it)|=-x^4+6x^2t^2-t^4
\leq -t^4+6L^2t^2,
\tag{19}
\]

so it is bounded on that strip. Thus analyticity and separate boundedness on every vertical strip do not imply the global bound needed for the stated Liouville step. Equation (18) refutes that intermediate implication, not the claimed smoothing bound itself: other complex saddles can govern its inverse Mellin kernel. This audit therefore does not use Appendix H as an established universal impossibility theorem.

### Lorentzian modular integral

The current [Baccianti–Chandra–Eberhardt–Hartman–Mizera record](https://arxiv.org/abs/2501.13827) is arXiv:2501.13827v2, revised 3 April 2025; the journal publication is SciPost Physics 19, 103 (2025).

Appendix B proves convergence under a uniform Ford-circle hypothesis, for some \(\delta>0\),

\[
|\tau+\widetilde\tau|^{2+\delta}
|\eta(\tau)\eta(\widetilde\tau)|^{2\delta}
|f(\tau,\widetilde\tau)|\leq C.
\tag{20}
\]

Section 3.6 explicitly treats ordinary CFT partition integrals as outside that convergence guarantee. The compact-boson example has numerical evidence for conditional convergence; the Monster discussion also exposes missing finite terms in a naive polar reconstruction. The complex contour formula does not establish nonnegative action on each physical scalar primary. [Primary text, v2, §3.6 and Appendix B](https://arxiv.org/pdf/2501.13827v2).

This supplies a useful modular-integral method, with convergence and contour hypotheses that must be checked separately. It does not replace the positive scalar-measure estimate required by C.

### Current search boundary

The targeted update found no source that supplies the missing positive completion or an applicable large-\(c\) gap theorem from these annihilators. This is a report of the inspected source set, not an exhaustive nonexistence assertion. The September 2026 publication [Descending into the modular bootstrap](https://link.springer.com/article/10.1007/JHEP09(2026)029) concerns candidate truncated spectra near \(c=1\); the integrality and truncation scope of that route is recorded in [integer-transform-route.md](integer-transform-route.md). It does not change the asymptotic conclusion of this audit.

## Verification record

An independent reviewer checked the forced-zero multiplicity, the factor of two from the conjugate zeta zeros, both Jensen constants, and the resulting \(AB\leq4\pi^2\) normalization. The source comparison received a separate focused reading, including the distinction between zeta-residue cancellation and full scattering cancellation. The counterexample (18) was checked only against the stated intermediate analytic implication; no faster inverse Mellin smoothing rate is claimed.

This note establishes an obstruction to a specified class of convergent scalar functionals. Conjecture C remains unresolved.
