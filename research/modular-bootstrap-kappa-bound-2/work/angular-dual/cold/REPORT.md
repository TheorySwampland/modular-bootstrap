# Reciprocal pairing of the parity functional

Date: 2026-09-29. This note uses the full boundary-inclusive pure spectrum from [the problem](../../../input/problem.md) and the exact crossing equations in the [parity calculation](../../angular-obstruction/parity/REPORT.md). The reciprocal pair repairs the primary tail at order zero, but its vacuum contribution is strictly positive for every \(c>1\). Matching a positive polynomial spin filter covariantly does not preserve positivity of the two physical odd-spin sums. These statements do not exclude higher-order signed functionals applied to the paired identity.

## Exact pair

Write

\[
\rho=\pi^2,\quad U=\rho/u,\quad V=\rho/v,\quad r=\pi/\sqrt{uv},
\quad A=(c-1)/24,
\]

and let \(x,y\ge0\), \(J=x-y\in\mathbb Z\). Put \(s=ux+vy\), \(t=Ux+Vy\), and \(f(z)=\tfrac12e^{-z}-e^{-4z}\). The unfiltered complete primary coefficient is

\[
\mathcal A_0(u,v;x,y)
=\mathbf1_{J\text{ odd}}e^{-s}-re^{-4t}
+\frac r2(-1)^Je^{-t}.
\]

Because \(r(U,V)=1/r\), the reciprocal pair is exactly

\[
\boxed{\mathcal B=\mathcal A_0(u,v)+r\mathcal A_0(U,V)
=f(s)+rf(t).}
\tag{1}
\]

All parity dependence cancels. Define the reduced vacuum

\[
V_0(u,v)=e^{A(u+v)}(1-e^{-u})(1-e^{-v}).
\]

The paired crossing equation is

\[
\sum_\alpha d_\alpha\mathcal B(x_\alpha,y_\alpha;u,v)
=\mathcal K(u,v),
\tag{2}
\]

where its exact vacuum contribution is

\[
\boxed{\mathcal K=V_0(4u,4v)-\tfrac12V_0(u,v)
+r\big[V_0(4U,4V)-\tfrac12V_0(U,V)\big].}
\tag{3}
\]

One can obtain (3) directly by adding the two original parity vacuum contributions. The original null-descendant correction \(e^{A(u+v)}(e^{-u}+e^{-v})\) combines with \(-V_\pi(u,v)/2\) to give \(-V_0(u,v)/2\); the same identity holds at the reciprocal pair. Keeping this correction is essential.

There is a simpler interpretation. If

\[
F(u,v)=V_0(u,v)+P(u,v),\qquad
C(u,v)=F(u,v)-2rF(4U,4V)=0,
\]

then (2) is precisely \(\tfrac12[C(u,v)+rC(U,V)]=0\). The repaired functional contains only ordinary \(S\)-crossing information.

## Primary sign and vacuum obstruction

Let \(q=\log 2/3\) and \(m=\min(u,v,U,V)\). Since \(f(z)\ge0\) exactly for \(z\ge q\),

\[
x+y\ge q/m\quad\Longrightarrow\quad\mathcal B(x,y;u,v)\ge0.
\tag{4}
\]

Equation (4) is a global sufficient threshold; it is not asserted to be the best threshold for fixed temperatures. The sum of two terms with different decay rates need not have only one zero. At \(u=v=\pi\), the exact threshold is \(x+y\ge q/\pi\). At the particularly simple pair \(u=v=2\pi\), \(U=V=\pi/2\), the intermediate exponentials cancel:

\[
\mathcal B=\frac14e^{-\pi(x+y)/2}-e^{-8\pi(x+y)},
\qquad
\mathcal B\ge0\ \Longleftrightarrow\ x+y\ge\frac{4\log2}{15\pi}.
\tag{5}
\]

For every \(A>0\), however, each factor in \(V_0(4u,4v)/V_0(u,v)\) is strictly larger than one. Therefore

\[
\boxed{\mathcal K(u,v)>0\qquad(u,v>0,\ c>1).}
\tag{6}
\]

Consequently the paired order-zero functional cannot rule out any dimension gap through pointwise nonnegative primary coefficients and a negative vacuum contribution. This is an exact obstruction at every central charge in the target class, so no large-\(c\) bound on κ follows from this pair. It also applies to every nonzero positive combination of these pairs whose sums or integrals converge. Allowing the temperatures to depend on \(a\) does not change (6).

## Covariant derivative matching

Let the involution on temperature-dependent functions be

\[
(Tg)(u,v)=r\,g(U,V),\qquad T^2=1.
\]

For any finite differential operator \(L\), the direct conjugate matching rule gives

\[
L\mathcal A_0+T[(TLT)\mathcal A_0]
=L(\mathcal A_0+T\mathcal A_0)=L\mathcal B.
\tag{7}
\]

Thus parity cancellation survives every common derivative when the reciprocal filter is conjugated correctly. Applying the same untransformed physical-spin polynomial at both pairs generally does not implement (7).

The convenient covariant logarithmic derivatives

\[
X=u\partial_u+\tfrac14,\qquad Y=v\partial_v+\tfrac14
\]

satisfy \(TXT=-X\), \(TYT=-Y\). A polynomial \(L(X,Y)\) even under \((X,Y)\mapsto(-X,-Y)\) therefore uses the same filter on both sides of (7). Multiplication by \((uv)^{1/4}\) conjugates \(T\) to ordinary inversion and \(X,Y\) to logarithmic derivatives.

For the physical spin derivative \(D=\partial_u-\partial_v\), the conjugation is instead

\[
\boxed{TDT=-\frac1\rho
\left(u^2\partial_u-v^2\partial_v+\frac{u-v}{2}\right).}
\tag{8}
\]

In particular, at \(u=v=\pi\), the physical primary multiplier of the conjugate to \(D^2-1\) is

\[
\frac{[T(D^2-1)T]e^{-ux-vy}}{e^{-ux-vy}}
=J^2-\frac{2(x+y)}\pi+\frac1{\pi^2}-1.
\tag{9}
\]

This is negative at \(J=\pm1\) and all sufficiently large \(x+y\). Although \(D^2-1\) is nonnegative on every original odd-spin primary, its reciprocal covariant match is not.

## Polynomial matching obstruction

**Proposition.** Fix any \(u,v>0\). Let \(p\) be a nonconstant real polynomial nonnegative on every odd integer. There are strict-purity points \(x,y>0\), with odd integer \(J=x-y\) and arbitrarily large \(x+y\), such that

\[
\frac{[Tp(D)T]e^{-ux-vy}}{e^{-ux-vy}}<0.
\tag{10}
\]

Thus no nonconstant physical-spin polynomial that makes the first odd-spin sum positive also makes its conjugate matching sum pointwise positive throughout any prescribed pure dimension-gap region.

**Proof.** Write \(C=TDT\). Its flow on a primary exponential has the exact local generating function

\[
\begin{aligned}
\frac{e^{wC}e^{-ux-vy}}{e^{-ux-vy}}
={}&[(1+uw/\rho)(1-vw/\rho)]^{-1/2}\\
&\times\exp\!\left[
ux-\frac{ux}{1+uw/\rho}
+vy-\frac{vy}{1-vw/\rho}\right].
\end{aligned}
\tag{11}
\]

The first two derivatives of its logarithm at \(w=0\) are

\[
b_1=\frac{u^2x-v^2y-(u-v)/2}\rho,
\qquad
b_2=-\frac{2(u^3x+v^3y)}{\rho^2}
+\frac{u^2+v^2}{2\rho^2}.
\tag{12}
\]

Every higher fixed-order derivative of that logarithm is \(O(x+y+1)\). Set

\[
\sigma^2=\frac{2u^2v^2(u+v)}{\rho^2},\quad
x=Rv^2+\frac{z\sigma\rho}{u^2}\sqrt R+\delta_R,
\quad y=Ru^2,
\tag{13}
\]

where \(|\delta_R|\le1\) is chosen so that \(x-y\) is an odd integer. Both coordinates are strictly positive for large \(R\). Then

\[
b_1=z\sigma\sqrt R+O(1),\quad
b_2=-\sigma^2R+O(\sqrt R),\quad
b_j=O(R)\ (j\ge3).
\]

Taylor coefficients of (11), equivalently the finite Bell-polynomial expression in these logarithmic derivatives, give

\[
\frac{C^m e^{-ux-vy}}{e^{-ux-vy}}
=(\sigma\sqrt R)^m\operatorname{He}_m(z)
+O(R^{(m-1)/2}),
\tag{14}
\]

where the probabilists' Hermite polynomial is defined by

\[
e^{zw-w^2/2}=\sum_{m\ge0}\operatorname{He}_m(z)\frac{w^m}{m!}.
\]

Nonnegativity of \(p\) on all positive and negative odd integers forces its degree \(m\ge2\) to be even and its leading coefficient \(c_m\) to be positive. The polynomial \(\operatorname{He}_m\) has positive tails and Gaussian mean zero: the latter follows either by differentiating the displayed generating function under the Gaussian integral or by integration by parts. It therefore takes a strictly negative value at some real \(z\). Choose that \(z\) in (13). Lower powers in \(p(C)\) contribute only \(O(R^{(m-1)/2})\), and (14) proves (10).

The negative points in this proof test the coefficient domain; they are not claimed to constitute a modular spectrum. The proposition does not prove that \(p(D)\mathcal B\) itself has a negative tail: cancellation between its terms can change that sign. More general differential filters and signed modular functionals remain separate possibilities.

## Review and continuation

The independent `raw_review` agent checked (1)–(6), including the exact simplified threshold (5). The same reviewer independently verified the conjugate flow, every cumulant sign, the finite coefficient extraction leading to (14), the integer-spin rounding, and the scope of the general polynomial matching proposition. The [covariant quadratic-filter calculation](filter-note.md) proves that every local covariant quadratic filter at \(u=v=\pi\) has optimal asymptotic gap threshold \(4a\), far weaker than the established universal bound. Its exact obstruction covers every \(a\ge1\) and arbitrary dependence of the coefficients on \(a\), and passed a separate independent review.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/cold/verify.py` from the repository root. The [verification script](verify.py) checks exact parity cancellation, the second conjugate derivative, the leading Hermite polynomial through degree six, the exact threshold in (5), and the quadratic filter's primary symbols, complete-vacuum symbols, and scalar normalization. Its run exited zero; [saved output](verification.json) records the checks. The analytic proof establishes the all-degree assertion.

The useful next question is whether a higher-order signed functional applied to the parity-free identity can do better than existing thermal modular bounds. Reciprocal pairing alone supplies no new angular information and no κ bound.
