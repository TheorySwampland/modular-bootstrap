# Linear root floor for the radial transform

Date: 12 September 2026. This note sharpens the sufficient coefficient condition in [signed-radial-resummation-route.md](signed-radial-resummation-route.md). If a degree-\(d\) polynomial has the form \(\prod_j(r_j-x)\), a minimum root greater than \(2sd\) suffices for every monomial coefficient of its inverse Gaussian transform to be positive. The constant \(2sd\) is the sharp uniform threshold for this coefficient property. The proof also gives a coefficientwise lower bound.

For odd degree and one simple lowest sign transition with all other roots paired, this supplies the primary tail sign of an actual signed radial functional at degree proportional to central charge, provided the roots retain a suitable linear floor. Positive full vacuum action still requires a separate proof. Neither the coefficient theorem nor the resulting sign condition proves Conjecture C.

## Transform and statement

For \(s>0\), define the polynomial transform used in the linked note by

\[
T_s[x^k]
=\left(\frac2s\right)^k k!L_k^{(0)}\!\left(\frac{x}{2s}\right),
\qquad T_{1/s}T_s=I.
\tag{1}
\]

It is the polynomial part of the radial Gaussian Fourier transform. Let \(d\geq1\), let \(r_1,\ldots,r_d\) be real roots, and put

\[
Q(x)=\prod_{j=1}^d(r_j-x),\qquad
P(x)=T_{1/s}Q(x),\qquad
R=\min_jr_j.
\tag{2}
\]

For real polynomials, write \(A\succeq B\) when every monomial coefficient of \(A-B\) is nonnegative.

**Theorem.** If \(R\geq2sd\), then

\[
\boxed{
P(x)\succeq\prod_{j=1}^d(s^2x+r_j-2sd)\succeq0.
}
\tag{3}
\]

If \(R>2sd\), every coefficient of \(P\), from degree zero through degree \(d\), is strictly positive. A simpler explicit bound is

\[
[x^\ell]P(x)
\geq \binom d\ell s^{2\ell}(R-2sd)^{d-\ell},
\qquad 0\leq\ell\leq d.
\tag{4}
\]

At equality \(R=2sd\), nonnegative coefficients are guaranteed, but strict positivity of every coefficient need not hold. Oddness of \(d\) is not needed for the theorem; it is used only in the later functional application.

## Equal roots and a positive generating function

First take \(Q(x)=(R-x)^m\), where \(0\leq m\leq d\), and put \(t=R/(2s)\). Direct expansion of (1) gives

\[
[x^\ell]T_{1/s}(R-x)^m
=s^{2\ell}\frac{m!}{\ell!}(2s)^{m-\ell}
L_{m-\ell}^{(-m-1)}(-t),
\qquad 0\leq\ell\leq m.
\tag{5}
\]

Here a generalized Laguerre polynomial with negative integer parameter is only a finite polynomial; no positive orthogonality measure for that parameter is assumed. For clarity, its defining coefficient identity is

\[
L_n^{(-m-1)}(-t)
=\sum_{j=0}^n(-1)^j
\binom{m-n+j}{j}\frac{t^{n-j}}{(n-j)!}.
\tag{6}
\]

For \(n>m\), (6) uses generalized binomial coefficients. The coefficient proof only needs \(n=m-\ell\leq m\); multiplying (6) by the prefactor in (5) then agrees term by term with the monomial expansion of (1) and the binomial expansion of \((R-x)^m\). This verifies (5) directly.

The Laguerre generating identity gives

\[
\begin{aligned}
\sum_{n\geq0}L_n^{(-m-1)}(-t)z^n
&=(1-z)^m\exp\!\left(\frac{tz}{1-z}\right)\\
&=\exp\!\left[\sum_{n\geq1}
\left(t-\frac mn\right)z^n\right].
\end{aligned}
\tag{7}
\]

The identity can be read as a formal power series at zero. When \(t\geq m\), all coefficients inside the last exponential are nonnegative. Consequently every coefficient on the left is nonnegative. Moreover, separating the linear exponential proves

\[
L_n^{(-m-1)}(-t)
\geq\frac{(t-m)^n}{n!},
\qquad t\geq m.
\tag{8}
\]

Equations (5) and (8) therefore imply

\[
T_{1/s}(R-x)^m
\succeq(s^2x+R-2sm)^m
\quad(R\geq2sm).
\tag{9}
\]

The degree-zero case is the identity \(T_{1/s}1=1\). This argument keeps all cancellations in the transform. Bounding only the first alternating correction would instead require a root floor quadratic in degree.

## Unequal roots by a positive expansion

Write \(r_j=R+u_j\), where \(u_j\geq0\). The product expands as

\[
Q(x)=
\sum_{S\subseteq\{1,\ldots,d\}}
\left(\prod_{j\in S}u_j\right)(R-x)^{d-|S|}.
\tag{10}
\]

Every multiplier in this sum is nonnegative. For \(m=d-|S|\), the hypothesis \(R\geq2sd\) implies \(R\geq2sm\). Equations (9) and \(R-2sm\geq R-2sd\geq0\) give

\[
T_{1/s}(R-x)^m
\succeq(s^2x+R-2sd)^m.
\tag{11}
\]

Applying (11) termwise to (10) and recombining the subset expansion proves

\[
P(x)\succeq
\sum_S\left(\prod_{j\in S}u_j\right)
(s^2x+R-2sd)^{d-|S|}
=\prod_{j=1}^d(s^2x+r_j-2sd).
\]

This is (3). Its right side has strictly positive coefficients when \(R>2sd\), and is coefficientwise at least \((s^2x+R-2sd)^d\). Both the strict claim and (4) follow.

## Sharpness of the uniform root criterion

The two highest coefficients can be read directly from (1):

\[
[x^d]P=s^{2d},
\qquad
[x^{d-1}]P
=s^{2d-2}\left(\sum_{j=1}^dr_j-2sd^2\right).
\tag{12}
\]

In particular, if all roots equal \(R\), then

\[
[x^{d-1}]P
=d\,s^{2d-2}(R-2sd).
\tag{13}
\]

Every smaller proposed uniform lower-root threshold admits equal roots below \(2sd\), for which this coefficient is negative. At the exact threshold, the same coefficient is zero. Thus \(R\geq2sd\) and \(R>2sd\) are respectively sharp uniform guarantees of nonnegative coefficients and strictly positive coefficients.

This sharpness is about a guarantee based only on the smallest root. It does not say that every polynomial with a root below \(2sd\) has a negative coefficient, or that every valid radial functional must have nonnegative monomial coefficients.

## Consequence for signed radial functionals

Take odd degree \(d=2n+1\) and

\[
Q(x)=-(x-r)\prod_{i=1}^{n}(x-u_i)^2,
\qquad
P=T_{1/s}Q.
\tag{14}
\]

If all the listed roots satisfy

\[
\min(r,u_1,\ldots,u_n)>2s(2n+1),
\tag{15}
\]

then \(P\) has positive monomial coefficients. Also \(Q(x)\leq0\) whenever \(x\geq r\), regardless of the positions of the paired roots relative to \(r\). In this case \(r>0\), so the actual Fourier-odd functional

\[
f_{s,P}(x)
=e^{-sx/2}P(x)-s^{-1}e^{-x/(2s)}Q(x)
\tag{16}
\]

is strictly positive for every \(x\geq r\). This is the full unbounded primary ray, including zeros of \(Q\); no coefficient or energy grid is sampled. The linked resummation note proves exact modular action and convergence for every fixed finite polynomial and positive \(s\).

For \(A=4\pi a\), suppose the roots stay above \(\gamma A\), and \(s\leq s_{\max}\), with fixed positive \(\gamma,s_{\max}\). Every degree schedule satisfying

\[
\limsup_{A\to\infty}\frac dA
<\frac{\gamma}{2s_{\max}}
\tag{17}
\]

then satisfies (15) eventually. This includes a positive linear degree range, in addition to every sublinear schedule under the same root-floor hypothesis. The earlier sufficient bound \(R>s(d+1)^2/2\) only reached a square-root degree scale.

The vacuum sign is separate. A certificate for gap \(g=a+r/(4\pi)\) also needs the exact full action

\[
f_{s,P}(-A)-2f_{s,P}(4\pi-A)+f_{s,P}(8\pi-A)>0.
\tag{18}
\]

The coefficientwise lower bound is on nonnegative powers and does not control cancellations at these negative arguments. It cannot replace the reference expectation and hot-vacuum comparison in the linked construction. Nor does it by itself produce roots with a specified small threshold \(r\). The subsequent [growing radial certificate](growing-radial-certificate-route.md) supplies those additional estimates in a positive linear degree range, obtaining an eventual coefficient \(1/6-1/30000\), still weaker than the published baseline. The coefficient theorem alone does not imply that bound or Conjecture C.

The later [small-root theorem](small-root-transform-route.md) treats one simple root separately: \(r\geq2s\) and \(m\) other roots at least \(2s(m+2)\) suffice for nonnegative coefficients. Its full primary-ray sign can start at \(r=2s\). A separate vacuum estimate nevertheless constrains the parameter \(r\); approaching C through that root-sign threshold requires additional degree and root degeneration. Earlier positivity of the same functional through Gaussian cancellation remains outside that obstruction.

## Source and verification

The generalized Laguerre generating identity in (7) is [DLMF 18.12.13](https://dlmf.nist.gov/18.12.E13), with parameter \(-m-1\). It is used as a power-series identity, without importing an orthogonality claim for that parameter. The identity and its domain were checked in DLMF version 1.2.7, released 15 June 2026, during this exploration on 12 September 2026. Equations (5)–(13) are derived explicitly above.

No numerical experiment, external root-location theorem or classification result is used. Independent complete proof review and a separate algebra review accepted the transform scaling, formal-series positivity, unequal-root expansion, coefficientwise margin and sharp threshold without mathematical correction. Review also checked the full-ray application and its separate vacuum requirement. The generalized-binomial convention is explicit.
