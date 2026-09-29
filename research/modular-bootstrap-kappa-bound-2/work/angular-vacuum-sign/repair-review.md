# Independent repair-cost review

Date: 2026-09-29. Reviewer: `two_filtered`. Verdict: **passed** for the complete scope of [repair-cost.md](repair-cost.md). The review read the full proof, the exact [five-angle identity](../nonlocal-angular-dual/filter/finite-angle.md), and the [moving Gaussian calculation](moving-filter/REPORT.md). It did not modify the proof.

## Vacuum bound

The angular Fourier coefficients, modular prefactors, null-state factors, and crossing sign agree with the established parity identity. In particular, the original vacuum correction vanishes exactly at the multiplier's two null frequencies.

For the full interval \(\pi/2\le L<\pi\), one has \(t\le L\), \(t\le\pi/2\), \(c_L\le1/\sqrt2\), and \(\|\nu_L\|_{\mathrm{TV}}=(1+c_L)^2<3\). Thus \(R_{L/2}/R_0\le4/5\), the two negative ordinary-S atoms cost less than \(6r_0e^{8AR_0}e^{-8AR_0/5}\), and the absolute cost of the complete second-cusp part is less than \(6r_0e^{2AR_0}\). These estimates retain the signed middle atoms and the full vacuum-null factors. Dropping the outer ordinary-S atoms is legitimate because their coefficients and factors are nonnegative.

The final numerical bound is strict:

\[
\frac9{32}-\frac6{2^9}-\frac6{2^{36}}>
\frac14.
\]

It follows that \(K_L(A)>(r_0/4)e^{8AR_0}\) for every \(A\ge1\) and every stated \(L\). The proof is a pointwise inequality with uniform constants; it does not rely on an asymptotic expansion that could fail when \(L\) moves with \(A\).

## Mixture bound

At spin one, the physical source coefficient vanishes exactly. Every crossed real rate is at least \(R_L\ge t\), so the triangle inequality gives

\[
|\mathcal A_L(E,1)|
\le\frac32\|\nu_L\|_{\mathrm{TV}}r_0e^{-tE}
<\frac92r_0e^{-tE}.
\]

Dividing by the positive vacuum lower bound gives the factor \(18\). The arithmetic-geometric mean inequality has the exact normalization

\[
tE+\frac{8\pi^2A}{t}
\ge4\pi\sqrt{2AE}.
\]

Consequently finite positive vacuum cost supplies an integrable dominating function for the spin-one kernel, even for an infinite mixing measure accumulating at \(L=\pi\). The absolute convergence and coefficient bound in equation (2) follow without assuming a uniform primary-positivity threshold for the individual endpoint kernels. The proof correctly refrains from claiming full spectral swapping for every such measure.

## Gaussian comparison

The required pointwise Gaussian tail was independently checked from its displayed angular integral. At sufficiently large angular magnitude, both its polynomial Gaussian density and the fixed-spin phase cosine are positive. Any negative contribution is confined to a compact interval and decays exponentially in \(E\). The positive tail has exponent

\[
\frac{\theta^2}{4s}+\frac{q t_0E}{t_0^2+\theta^2},
\]

whose minimum has leading value \(\sqrt{q t_0E/s}\). Polynomial factors do not change this logarithmic rate. For spin one, the physical term vanishes and the crossed terms both carry negative signs. The parity-cusp term therefore yields eventual negativity with rate \(-\pi\sqrt{t_0/s}\) after division by \(\sqrt E\), as used in equation (3).

The strict inequality \(s>t_0/(32A)\) is exactly equivalent to the Gaussian decay constant being smaller than \(4\pi\sqrt{2A}\). The positive endpoint repair bound then becomes negligible relative to any fixed positive multiple of the negative Gaussian tail. This proves failure of primary positivity above every finite gap at each instantiated central charge. Arbitrary dependence of the measure, width, temperature, and finite coefficient on that charge does not affect this pointwise conclusion; no uniform tail threshold in the charge is asserted.

The report correctly leaves the equality case and signed endpoint measures unresolved. Its comparison requires finite positive vacuum cost and the stated natural Gaussian realization, and neither proves a new κ bound nor excludes the target spectral class. No sign error, normalization defect, or missing uniformity assumption was found.

## Admissible scaling extension

The subsequently added section “An admissible negative-vacuum scaling,” equations (4)–(5), and its repair corollary were independently reviewed in full. **This extension also passes.** Fixing \(T>0\), \(0<s<T/32\), and \(\kappa>0\), then taking \(t_0=AT\), satisfies the exact Gaussian absolute-swapping condition at every instantiated central charge. The moving-temperature construction therefore gives an admissible modular functional, rather than relying on a conditional prescription for the noncompact integral.

For \(z=AT+i\theta\), the bounds

\[
\frac{A\pi}{|z|}\le\frac\pi T,
\qquad A\operatorname{Re}\frac\rho z\le\frac\rho T
\]

provide fixed integrable majorants after multiplication by \(|w_s(\theta)|\). The ordinary-S descendant factor is uniformly \(O(A^{-1})\), its square is \(O(A^{-2})\), and its complete vacuum contribution is \(O(A^{-3})\). The second-cusp descendant square tends to four. Since \(\int w_s=1\), its coefficient and the negative one-half crossing sign give exactly

\[
A K_G(A)\longrightarrow-\frac{2\pi}{T}e^{2\rho/T}.
\]

The original vacuum correction vanishes exactly by \(p_s(\pm1)=0\), even though its individual prefactor can be large; it is not being treated as asymptotically negligible.

At \(E=2\kappa A\), \(J=1\), each crossed primary integrand has absolute exponential at most one. Its phase tends to zero, and its real exponent tends to \(-2q\kappa/T\). Dominated convergence thus yields \(A I_q\to(\pi/T)e^{-2q\kappa/T}\), with the complete coefficient \(-I_{4\rho}-I_\rho/2\) giving equation (5), including both numerical factors. The direct source coefficient again vanishes exactly.

Negative complete vacuum for a positive endpoint repair forces \(V_{\mu_A}<\lambda_A|K_G|\). At the proposed gap the established repair bound has exponent \(-4\pi\sqrt{2A(2\kappa A)}=-8\pi A\sqrt\kappa\). Hence its allowed size is exponentially smaller than the negative Gaussian coefficient, whose magnitude is a strictly positive constant times \(A^{-1}\). The factor \(\lambda_A>0\) cancels from this comparison. This proves the corollary for every fixed positive \(\kappa\) and all sufficiently large real \(A\), uniformly over the allowed positive measures and positive coefficient choices. The witness has strict purity once \(2\kappa A>1\).

No arithmetic subsequence, unsupported interchange of a moving measure, or uniformity in \(\kappa,T,s\) is asserted or needed. This extension establishes a negative-vacuum functional inside the absolute-swapping region while identifying its explicit negative gap coefficient; it still gives no new κ bound.
