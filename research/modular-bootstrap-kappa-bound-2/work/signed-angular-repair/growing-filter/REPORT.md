# Uniform vacuum sign for growing cosine filters

Date: 2026-09-29. The exact continuous vacuum density proves strict positive vacuum for every degree in the endpoint-circle cosine-power family, including degrees that grow arbitrarily fast with the central charge. This resolves the failure of the earlier center-atom approximation at small angular spacing: no center-atom approximation is needed. The result excludes obtaining negative vacuum from one member or a nonnegative mixture of these filters. It does not exclude signed combinations, and establishes no new κ bound.

The unit's `ENTRY.md` and [precise problem](../../../input/problem.md) were reread. Write \(A=(c-1)/24\ge1\), \(\rho=\pi^2\), and use the exact continuous densities from the [moving-filter calculation](../../angular-vacuum-sign/moving-filter/density.md).

## Family and statement

For an arbitrary integer \(n\ge1\), choose \(0<L<\pi\), put \(b=L/(2n)\), and define

\[
p_n(J)=(\cos(bJ)-\cos b)^{2n},\qquad
p_0:=p_n(0)=(1-\cos b)^{2n}>0.
\tag{1}
\]

This is nonnegative at every real spin and annihilates \(J=\pm1\). Its Fourier representation is a finite real even measure on the angular grid \(kb\), \(-2n\le k\le2n\), supported in \([-L,L]\). Applied to the exact parity identity at symmetric temperature \(t>0\), it therefore gives a swappable finite-evaluation functional with the original vacuum correction removed exactly. The number of evaluations may depend on the central charge; each instantiated functional is finite.

Let \(K_n(A,t,L)\) be its transformed vacuum \(S-C\), in the convention where the sum of complete primary coefficients equals \(K_n\). Its exact continuous-spin representation is

\[
K_n(A,t,L)=\int_{\mathbb R}p_n(J)W_{A,t}(J)\,dJ.
\tag{2}
\]

This is the same vacuum action as the finite angular measure, because finite Fourier summation interchanges with the absolutely integrable continuous densities. Define

\[
R=\frac{\rho A}{t},\qquad x_0=\frac{\rho A}{t^2}.
\]

**Theorem.** For all \(A\ge1\), \(0<t\le\pi/2\), \(0<L<\pi\), and every integer \(n\ge1\),

\[
\boxed{
K_n(A,t,L)\ge p_0\left[
\frac{e^{6R-6t}}{128(x_0+4)}
-\frac{2\pi}{t}e^{2R}\right]>0.}
\tag{3}
\]

In particular the result covers the entire endpoint circle \(t^2+L^2=\pi L\), which has \(t\le\pi/2\), and every choice \(n=n(A)\), \(L=L(A)\), \(t=t(A)\) there. No condition on \(n^2t^3/A\), spacing between atoms, or growth rate of the parameters is imposed.

## Conditional density comparison

For \(x>0\), put

\[
\begin{aligned}
D_A(x)&=\cosh(4\pi\sqrt{Ax})-\cosh(4\pi\sqrt{(A-1)x}),\\
C_A(x)&=\cosh(2\pi\sqrt{Ax})+\cosh(2\pi\sqrt{(A-1)x}),\\
h_A(x)&=\cosh(2\pi\sqrt{Ax})-\cosh(2\pi\sqrt{(A-1)x}).
\end{aligned}
\]

The double-angle identity and the positive Taylor coefficients give

\[
D_A(x)=2h_A(x)C_A(x),\qquad h_A(x)\ge2\pi^2x.
\tag{4}
\]

For \(j=|J|>0\), the exact conditional pieces are

\[
\begin{aligned}
S_t(j)&=\int_0^\infty e^{-t(j+2y)}
\frac{D_A(y+j)D_A(y)}{\sqrt{y(y+j)}}\,dy,\\
C_t(j)&=\frac12\int_0^\infty e^{-t(j+2y)}
\frac{C_A(y+j)C_A(y)}{\sqrt{y(y+j)}}\,dy,
\end{aligned}
\qquad W_{A,t}(J)=S_t(j)-C_t(j).
\tag{5}
\]

**Lemma.** For every \(A\ge1\), \(t>0\), and \(j>0\),

\[
\boxed{\frac{S_t(j)}{C_t(j)}\ge\frac{8\pi^4j}{t}.}
\tag{6}
\]

**Proof.** Normalize the positive base measure

\[
d\nu_0(y)\propto\frac{e^{-2ty}}{\sqrt{y(y+j)}}\,dy.
\]

Both \(F(y)=y(y+j)\) and \(H(y)=C_A(y+j)C_A(y)\) are increasing. The elementary positive-covariance identity therefore gives \(\mathbb E_HF\ge\mathbb E_0F\), where \(\mathbb E_H\) denotes weighting \(\nu_0\) by \(H\). All moments converge because exponential decay in \(y\) dominates the hyperbolic-cosine growth in \(\sqrt y\).

The numerator and denominator of the base expectation satisfy

\[
\int_0^\infty e^{-2ty}\sqrt{y(y+j)}\,dy
\ge\sqrt j\int_0^\infty e^{-2ty}\sqrt y\,dy,
\]

\[
\int_0^\infty\frac{e^{-2ty}}{\sqrt{y(y+j)}}\,dy
\le\frac1{\sqrt j}\int_0^\infty\frac{e^{-2ty}}{\sqrt y}\,dy.
\]

Their ratio is at least \(j/(4t)\), using the two elementary Gamma integrals. Equation (4) then gives

\[
\frac{S_t(j)}{C_t(j)}
=8\mathbb E_H[h_A(y+j)h_A(y)]
\ge32\pi^4\mathbb E_H[y(y+j)]
\ge\frac{8\pi^4j}{t}.
\]

This proves (6). ∎

Consequently the negative conditional density is confined to

\[
|J|<\delta_t:=\frac{t}{8\pi^4}.
\tag{7}
\]

For \(t\le\pi/2\), this interval lies strictly inside \((-1,1)\). On \(2\le J\le5/2\), equation (6) also gives \(W_{A,t}(J)\ge S_t(J)/2\). The zero-spin logarithmic singularity remains, but it occupies an explicitly controlled interval; (6) makes no assertion at the singular point itself.

## Filter comparison

The cosine-power filters satisfy the degree-independent bounds

\[
0\le p_n(J)\le p_0\quad(|J|\le1),\qquad
p_n(J)\ge\frac12p_0\quad(2\le J\le5/2).
\tag{8}
\]

For the first inequality, \(\cos(bJ)-\cos b\) lies between zero and \(1-\cos b\). If \(n\ge2\), then \(b<\pi/4\), so throughout the second interval the cosine decreases and

\[
\cos b-\cos(bJ)\ge\cos b-\cos(2b)
=(1-\cos b)(1+2\cos b)\ge1-\cos b.
\]

This proves the stronger bound \(p_n\ge p_0\) there for every \(n\ge2\). For \(n=1\), the same argument applies if \(bJ\le\pi\). Otherwise \(\pi\le bJ<5\pi/4\), so \(\cos b-\cos(bJ)\ge1/\sqrt2\ge(1-\cos b)/\sqrt2\), giving the stated factor one half after squaring.

## Proof of the vacuum theorem

The entire negative contribution to (2), by (7)–(8), is at worst

\[
-p_0\int_{\mathbb R}C_t(J)\,dJ
=-p_0C(t,t)
\ge-p_0\frac{2\pi}{t}e^{2R}.
\tag{9}
\]

Here \(C(t,t)=(\pi/(2t))e^{2R}(1+e^{-\rho/t})^2\). Everywhere outside (7) the integrand in (2) is nonnegative.

For a quantitative positive contribution, restrict to \(2\le J\le5/2\) and \(x_0+3\le x\le x_0+4\), with \(y=x-J\). Both \(x,y\ge x_0\), while \(x+y\le2x_0+6\) and \(\sqrt{xy}\le x_0+4\). If \(x\ge x_0\), the two growing hyperbolic-cosine arguments in \(D_A(x)\) differ by at least

\[
4\pi\sqrt{x}(\sqrt A-\sqrt{A-1})\ge\frac{2\pi^2}{t}\ge4\pi,
\]

and hence \(D_A(x)\ge\tfrac14e^{4\pi\sqrt{Ax}}\). The same holds for \(y\). Thus the integral of the \(S\)-density on this rectangle is at least

\[
\frac{e^{6R-6t}}{32(x_0+4)}.
\]

The rectangle has area one half in \((x,J)\), whose Jacobian to \((x,y)\) is one. The factors \(W\ge S/2\) and \(p_n\ge p_0/2\) then give positive contribution at least \(p_0e^{6R-6t}/[128(x_0+4)]\). Together with (9), this proves the first inequality in (3).

For strict positivity, the ratio of the positive bound to the magnitude of the negative bound is

\[
\frac{t^2}{256\pi(R+4t)}e^{4R-6t}.
\]

Since \(R\ge2\pi A\), \(R+4t\le2R\), and \(e^{4R}/R^3\) increases for \(R\ge3/4\), this ratio is at least

\[
\frac{e^{8\pi A-3\pi}}{4096A}>1\qquad(A\ge1).
\tag{10}
\]

The last function increases for \(A\ge1\); at one it exceeds \(2^{15}/4096=8\), using only \(\pi>3\) and \(e>2\). This completes the proof. ∎

## Consequence and limitation

The estimate is pointwise in every real \(A\ge1\), with no degree-dependent threshold. It therefore covers arbitrary real-central-charge parameter choices and arbitrary finite degree at each charge, even when neighboring angular contributions cannot be separated asymptotically. A nonzero positive mixture of these vacuum actions remains positive whenever its action is well-defined; a finite mixture needs no additional convergence argument. Merely increasing the number of positive terms cannot reverse this sign.

Signed combinations remain a separate question: positive vacuum values can cancel under negative coefficients, while their complete primary kernels need a joint sign proof. Nor does (3) provide a degree-independent lower bound relative to the outermost angular coefficient. In fact the factor \(p_0=(1-\cos(L/(2n)))^{2n}\) becomes very small as \(n\) grows. Thus this theorem does not automatically extend the previous positive-mixture repair-cost estimate to arbitrary degree. It closes the proposed route to a negative vacuum within a single growing cosine-power filter, while leaving that potentially important quantitative repair question open.

The calculations are analytic. The [verification script](verify.py) passed at 160 decimal digits, with [saved output](verification.json). It checks the conditional-density normalization and lower bound, the exact finite Fourier representation, and vacuum values through degree parameter \(n=32\), including cases beyond the center-atom dominance regime. The [independent review](review.md) and [parent review](../child-review.md) passed the full proof, including the covariance estimate, the order of the conditional-density and rectangle restrictions, the cosine wraparound case at \(n=1\), and all constants. No finite primary scan is used as a substitute for the theorem.
