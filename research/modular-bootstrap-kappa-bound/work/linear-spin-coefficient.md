# Linear spin coefficient radius

Date: 2026-09-23. Optimizing the input Cauchy radius gives a negative exponential approximation bound for actual adjoint coefficients on a small but linear interval of output spins. At ordinary degree \(\lfloor18a/25\rfloor\), all \(|j|\le3a/1000\) have raw coefficient error rate less than \(-1/25\). At degree \(\lfloor21a/25\rfloor\), all \(|j|\le a/250\) have rate less than \(-1/15\). The input spin sum remains complete.

The coefficient order is unrestricted in these absolute bounds. This is not a normalized estimate for the growing coefficient span, a low-spectrum angle bound, or an inverse-energy theorem.

## Finite input estimate

Use the canonical definitions and coefficient theorem in [constrained frame transfer](../output/constrained-frame-transfer.md), equations (12)–(17). Here \(a\ge4\), \(C=a/4\), \(D=a/2\), \(L=\lfloor\eta a\rfloor\), and \(a_{j,n}(E,J)=[e^n]Q_{jJ}(e,E)\) is the actual regular-kernel coefficient. The projection \(Q_{a,\eta}\) is onto a matched space containing the ordinary row polynomials through degree L on every physical input spin row. It may also contain \(g_C\), thermal rows and angular rows. Non-Hilbert scalar constants are omitted.

All approximation statements are Hilbert-space facts. Their application to a constructed source requires that source's actual moment equalities and eventual construction onset. In particular, the degree-\(21a/25\) result concerns the ordinary-plus-rank space supplied by [weighted rank cost](../output/weighted-rank-cost.md); no additional thermal construction at that degree is asserted.

Fix \(\eta>0\), \(0<\delta<1/2\), and a dimensionless input radius \(s>1/2\). Set \(R=sa\). For \(|j|\le\delta a\) use \(J_*=\delta a+1\) in the exact coefficient bound. With

\[
\begin{aligned}
\mathcal B_{a,\eta}(\delta,s)
={}&8\pi^2\zeta(2)(\delta a+1)a(s+1/2)
\exp\!\left(4\pi\sqrt{(\delta a+1)a(s+1/2)}\right)\\
&\times\frac{(2s)^{-(L+1)}}{1-(2s)^{-1}}
\left(\frac1{2(L+1)}+a\log a\right)^{1/2},
\end{aligned}
\tag{1}
\]

the full-spin estimate is

\[
\sup_{\substack{|j|\le\delta a\\n\ge0}}
\|(I-Q_{a,\eta})a_{j,n}\|
\le\mathcal B_{a,\eta}(\delta,s).
\tag{2}
\]

The continued central term is retained exactly as a nonzero-spin row constant. The scalar input tail retains its factor \((E/D)^{L+1}\), whose squared integral against \(dE/E\) supplies the first term inside the final square root in (1). Thus (2) does not replace scalar reference mass by a finite measure.

At fixed \(\eta,\delta,s\), the prefactor in (1) is bounded by a polynomial in a and the correction from \(\delta a+1\) in its exponential is \(O(1)\). Therefore

\[
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{|j|\le\delta a\\n\ge0}}
\|(I-Q_{a,\eta})a_{j,n}\|
\le\Phi_{\eta,\delta}(s),
\]
\[
\boxed{\Phi_{\eta,\delta}(s)=
4\pi\sqrt{\delta(s+1/2)}-\eta\log(2s).}
\tag{3}
\]

Here and below \(\log0=-\infty\). This is a bound on the actual coefficient distance, not a claim that its true exponent equals the displayed envelope.

## Optimal macroscopic radius

Differentiate the envelope:

\[
\Phi_{\eta,\delta}'(s)
=\frac{2\pi\sqrt\delta}{\sqrt{s+1/2}}-\frac\eta s.
\tag{4}
\]

Its sign is the sign of \(2\pi\sqrt\delta\,s/\sqrt{s+1/2}-\eta\), a strictly increasing function on \(s>0\). Thus if \(\delta\ge\eta^2/\pi^2\), the infimum over \(s>1/2\) is the boundary value \(4\pi\sqrt\delta>0\). If \(0<\delta<\eta^2/\pi^2\), there is a unique interior minimum:

\[
\boxed{
s_*=\frac{\eta^2}{8\pi^2\delta}
\left(1+\sqrt{1+\frac{8\pi^2\delta}{\eta^2}}\right).
}
\tag{5}
\]

Set \(x=2s_*>1\). The stationary equation and optimized exponent simplify to

\[
\delta=\frac{\eta^2(x+1)}{2\pi^2x^2},\qquad
\min_{s>1/2}\Phi_{\eta,\delta}(s)
=\eta\left(2+\frac2x-\log x\right).
\tag{6}
\]

The bracket decreases strictly from 4 to \(-\infty\) as x runs from 1 to infinity. Let \(x_0>1\) be the unique solution

\[
\log x_0=2+\frac2{x_0},
\qquad
\delta_{\rm crit}(\eta)
=\frac{\eta^2(x_0+1)}{2\pi^2x_0^2}.
\tag{7}
\]

The optimized macroscopic-radius bound has a strictly negative exponent exactly on

\[
\boxed{0<\delta<\delta_{\rm crit}(\eta).}
\tag{8}
\]

At equality it gives zero, and above it this disk estimate gives no negative exponent. Neither statement is an obstruction to better actual coefficient cancellation or to another approximation method.

For orientation, Newton evaluation gives \(x_0\approx9.18631710\), \(\delta_{\rm crit}(18/25)\approx0.00317007530\), and \(\delta_{\rm crit}(21/25)\approx0.00431482471\). These decimals are diagnostics. Equations (7)–(8) are the exact threshold statement; the following useful subintervals use only rational comparisons.

## Explicit rational interval

Choose \(s=5\), so \(R=5a\) and \(2s=10\). The inequalities

\[
\pi<\frac{22}{7},\qquad
\log10>\frac{932}{405}>\frac{23}{10},
\]
\[
\sqrt{\frac{33}{2000}}<\frac{257}{2000},
\qquad
\sqrt{\frac{11}{500}}<\frac{89}{600}
\tag{9}
\]

give

\[
\begin{aligned}
\Phi_{18/25,\,3/1000}(5)
&<4\frac{22}{7}\frac{257}{2000}
-\frac{18}{25}\frac{23}{10}
=-\frac{71}{1750}<-\frac1{25},\\
\Phi_{21/25,\,1/250}(5)
&<4\frac{22}{7}\frac{89}{600}
-\frac{21}{25}\frac{23}{10}
=-\frac{353}{5250}<-\frac1{15}.
\end{aligned}
\tag{10}
\]

The envelope is increasing in δ, so these are uniform bounds for all smaller spin fractions. Consequently

\[
\boxed{
\begin{aligned}
\limsup a^{-1}\log
\sup_{\substack{|j|\le3a/1000\\n\ge0}}
\|(I-Q_{a,18/25})a_{j,n}\|
&<-\frac1{25},\\
\limsup a^{-1}\log
\sup_{\substack{|j|\le a/250\\n\ge0}}
\|(I-Q_{a,21/25})a_{j,n}\|
&<-\frac1{15}.
\end{aligned}}
\tag{11}
\]

For the logarithm in (9), use the positive atanh series:

\[
\log10=3\log2+\log(5/4)
>6\left(\frac13+\frac1{81}+\frac1{1215}\right)+\frac29
=\frac{932}{405}.
\]

The two square-root inequalities are verified by squaring their positive rational sides.

## Normalization limitation

For a finite coefficient family with synthesis map \(V_a\), Gram matrix \(G_a=V_a^*V_a\), cardinality m(a), and span projection \(Q_{V_a}\), the actual angle estimate still reads

\[
\|(I-Q_{a,\eta})Q_{V_a}\|
\le
\frac{\sqrt{m(a)}\,\max_i\|(I-Q_{a,\eta})a_i\|}
{\sqrt{\lambda_{\min}^{+}(G_a)}}.
\tag{12}
\]

The estimate (11) controls its numerator for the stated output spins. It does not control the Gram denominator. In particular, high derivative orders may give very small raw columns, and large coefficients in a normalized linear combination may undo the absolute error gain. The natural physical rescaling \(a_{j,n}\mapsto D^na_{j,n}\) also changes raw errors by \(D^n\).

No implication for the full \(|j|<a/2\) coefficient range or the matched compressed inverse follows from (11) alone. The number of omitted output spin rows remains linear in a. Even a normalized exponential angle for this restricted coefficient family would still need a proved relation to the actual low spectral subspace of \(P_C\).

## Reproduction and review

The following standard-library check verifies the rational comparisons used in (9)–(11). It does not prove the analytic kernel estimate, a numerical value for \(x_0\), any growing Gram lower bound, or an inverse estimate. Run the extracted block using uv run --no-project python -B.

<!-- PYCHECK -->

~~~python
from fractions import Fraction as F

log_lower = 6 * (F(1, 3) + F(1, 81) + F(1, 1215)) + F(2, 9)
assert log_lower == F(932, 405) > F(23, 10)
assert F(257, 2000) ** 2 - F(33, 2000) == F(49, 4_000_000)
assert F(89, 600) ** 2 - F(11, 500) == F(1, 360_000)

upper_72 = 4 * F(22, 7) * F(257, 2000) - F(18, 25) * F(23, 10)
upper_84 = 4 * F(22, 7) * F(89, 600) - F(21, 25) * F(23, 10)
assert upper_72 == -F(71, 1750) < -F(1, 25)
assert upper_84 == -F(353, 5250) < -F(1, 15)
print("PASS: rational logarithm, square roots, and both negative margins")
~~~

An independent derivation checked the finite-bound substitution, stationary equation, uniqueness and boundary case, exact critical interval, and the rational negative margins. The full-spin scalar-origin and continued-central-term controls are inherited from the independently reviewed canonical coefficient theorem. The growing-family normalization limit remains explicit.
