# Independent third-cusp review

Date: 2026-09-29. Reviewer: `cusp_review`. Scope: the exact third-cusp identity, residue reflection, filtered vacuum asymptotic, and finite signed-mixture theorem in [the report](REPORT.md). The review uses the full spectrum and quantifiers in [the problem](../../../input/problem.md), including integer spin, independent positive temperatures, strict or boundary-inclusive purity, and no parity assumption.

**Verdict:** the mathematical statements and proofs pass independent review. They establish an obstruction for the stated family of angular functionals; they do not establish a new universal κ bound or exclude the target spectrum class.

## Exact identity

The matrices

\[
\begin{pmatrix}-1&0\\3&-1\end{pmatrix},\qquad
\begin{pmatrix}1&0\\3&1\end{pmatrix}
\]

map the holomorphic argument at \(1/3\) and reflected antiholomorphic argument at \(-1/3\) to the opposite cusps. Their transformed imaginary temperatures are \(4\pi^2/(9u)\) and \(4\pi^2/(9v)\). The Dedekind sums \(s(1,3)=1/18\), \(s(-1,3)=-1/18\) give eta multiplier \(e^{-i\pi/4}\) for each matrix; the principal square root of the positive imaginary denominator contributes \(e^{i\pi/4}\). The net reduced crossing factor is therefore precisely \(2\pi/(3\sqrt{uv})\), with no extra phase.

The convergence assumptions give a holomorphic two-variable expansion throughout the product of the upper half-planes and locally uniform convergence after fixed finite derivatives. The physical modular identities extend by uniqueness from their totally real physical locus. This argument uses the full physical angular identity, rather than only the diagonal temperatures at one fixed angle.

An independent discrete Fourier projection gives the crossed residue weight

\[
f(J)\longmapsto f(-J)-\mu,
\qquad \mu=\frac{f(0)+f(1)+f(2)}3.
\]

In particular the individual residue \(r\) projects at the crossed cusp to \(\mathbf 1_{J\equiv-r\pmod3}-1/3\). Reflection is necessary and does not require left-right symmetry. The projected vacuum is

\[
e^{A(u+v)}\bigl[f(0)(1+e^{-u-v})-f(1)e^{-u}-f(-1)e^{-v}\bigr],
\]

which verifies every original-vacuum term in the report.

## Filtered vacuum

For the paired nonzero-residue weight \(f=(0,1,1)\), the original vacuum correction is \(B=e^{A(u+v)}(e^{-u}+e^{-v})\). Direct differentiation verifies \((D^2-1)B=0\), where \(D=\partial_u-\partial_v\). The physical filtered weight \((J^2-1)f(J)\) is nonnegative on every integer spin.

Put \(\rho=4\pi^2/9\) and \(k=A\rho\). Independent asymptotic expansion gives the negative-cusp and positive-thermal magnitudes

\[
C\sim\frac{2\pi}{3}u^{-1/2}v^{-1/2}e^{k/u},\qquad
S\sim\frac{16\pi^3}{3}u^{-1/2}v^{-3/2}e^{9k/u}.
\]

Partial differentiation before restriction to \(v=e^{\lambda/u}\) supplies leading factors \(k^2/u^4\) and \(81k^2/u^4\). Therefore

\[
\frac{(D^2-1)S}{(D^2-1)C}
\sim648\pi^2e^{(8k-\lambda)/u}.
\]

This verifies both the threshold \(\lambda>32A\pi^2/9\) and the coefficient \((2\pi/3)(A\rho)^2\) in the report's negative-vacuum asymptotic. Differentiating after substitution would not be equivalent; the report uses the correct order.

## Signed mixture

The exact complete-primary kernel has the signs stated in the report. For a polynomial \(p(z)=b_mz^m+\cdots\), its transformed derivative factor at \((x,y)=(\epsilon,N+\epsilon)\) has leading term

\[
b_m\left(-\frac{\rho}{v^2}\right)^mN^m.
\]

The leading term arises from selecting the first logarithmic derivative of the exponential at every differentiation. Every other term has lower degree in \(N\). No positivity or even-degree assumption on the signed polynomial is needed.

The minimal-rate proof was checked with unequal temperatures and polynomial degrees. Under \(u_iv_i>\rho_{q_i}\), all direct exponential rates and all thermal crossed rates are strictly greater than the selected minimal rational-cusp rate. After merging identical triples \((q,u,v)\), terms at this rate and the largest remaining polynomial degree have coefficient

\[
f_2(\epsilon)(-1)^N+f_3(\epsilon)\cos(2\pi N/3).
\]

For each fixed denominator \(q\), the selected right temperature is fixed. Distinct remaining left temperatures therefore give distinct real exponential functions of \(\epsilon\), so their nonzero leading coefficients cannot cancel identically. A positive \(\epsilon\) can be chosen with at least one nonzero residue coefficient. The two residue functions are linearly independent and have zero mean modulo six; their nonzero linear combination must have a negative residue value. Faster exponentials and lower polynomial degrees cannot repair this tail. The same proof works in the opposite orientation without assuming parity.

This verifies the theorem for arbitrary finite signed mixtures of the stated paired second- and third-cusp projections. Allowing arbitrary residue vectors additionally permits an exactly constant residue vector, which is a thermal functional. Such a piece must be retained separately. At common temperatures with \(\max(u,v)>\pi\), a surviving nonconstant angular component still has the slow negative residue tail. For different temperatures, arbitrary extra thermal functionals are outside the proved theorem.

## Additional residue check

For a single third-cusp residue \(r=1\) or \(r=2\), a nonzero polynomial filter nonnegative on the source residue class has even degree and positive leading coefficient. On the conjugate residue \(J\equiv-r\pmod3\), its direct source coefficient vanishes, while the crossed third-cusp coefficient is \(+2/3\). The moved-left crossed contribution is consequently negative and dominates the thermal crossed term at every positive temperature pair. This gives a stronger obstruction for the individual nonzero-residue projection, independent of the temperature condition in the signed-mixture theorem.

No numerical sample or finite spectral grid was used as proof of a global sign. The conclusions above follow from exact identities, linear independence, and asymptotic estimates on explicit admissible support points; those points are not claimed to form a modular spectrum.
