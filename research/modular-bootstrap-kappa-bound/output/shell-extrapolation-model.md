# Signed shell extrapolation model

For the limiting hyperbolic moment functions, the signed extrapolation cost has an exact exponential rate in the number of matched orders. At the rational benchmark, a bounded density on the single energy interval \([1/5,21/100]\) can match \(N+1\) consecutive limiting moments with cost \(\exp(2.589698241\ldots N+o(N))\). Thus \(N=\lfloor0.23a\rfloor\) fits the limiting pointwise reserve budget. This is a theorem about the limiting functions, not a construction for physical windows whose order grows with a.

The starting window formula and its strict total positivity are proved in [finite-shell-moment.md](finite-shell-moment.md). The exact physical moment target and available variation are specified in [spatial-construction.md](../work/spatial-construction.md), equations (25)–(27). No parameter search is used here. The complete argument passed [independent review](../work/shell-extrapolation-review.md).

## Model

Fix an integer \(m\ge0\) and points

\[
1<X_0<A<B.
\]

For an integer \(\nu\ge0\), let \(U_\nu\) be the Chebyshev polynomial of the second kind and define

\[
I_\nu(X)=\int_1^X\sqrt{\frac{s-1}{2}}\,U_\nu(s)\,ds,
\qquad R_\nu(X)=\frac{I_\nu(X)}{I_m(X)}.
\tag{1}
\]

These are exactly the normalized hyperbolic functions from the fixed-order window limit. Indeed, for \(z>0\), \(x=e^{-2z}\), and \(X=\cosh z\),

\[
G_\nu(x)=4e^{z/2}\int_0^z\sinh((\nu+1)t)\sinh(t/2)\,dt
=4e^{z/2}I_\nu(X).
\tag{2}
\]

Here \(\sinh((\nu+1)t)=\sinh t\,U_\nu(\cosh t)\). Equivalently, \(X=(q+q^{-1})/2\) with \(q=e^z\). The symmetric coordinate X converts the Laurent-polynomial structure in q into ordinary polynomials:

\[
I_\nu(X)=(X-1)^{3/2}P_\nu(X),\qquad
\deg P_\nu=\nu,\qquad P_m(X)>0\quad(X>1).
\tag{3}
\]

The degree statement follows by integrating the polynomial \(U_\nu(1+t)\) against \(t^{1/2}/\sqrt2\). Positivity follows from \(U_m(X)>0\) for \(X>1\).

Let \(T_N\) be the minimum total variation of a real signed Borel measure \(\mu\) on \([A,B]\) satisfying

\[
\int_A^B R_{m+j}(X)\,d\mu(X)=R_{m+j}(X_0),
\qquad 0\le j\le N.
\tag{4}
\]

Let \(D_N\) be the minimum \(L^\infty(dX)\) norm among real densities satisfying the same equations. In particular \(\mu([A,B])=1\). Both problems allow signed output and impose exact equality of the limiting moments.

## Cost theorem

Put

\[
L(X)=\frac{2X-A-B}{B-A},\qquad
\eta=\operatorname{arcosh}\frac{A+B-2X_0}{B-A}>0.
\tag{5}
\]

There are positive constants c and C, depending only on \(m,X_0,A,B\), such that for all sufficiently large N,

\[
\frac{c}{N}e^{(N-1)\eta}
\le T_N\le Ce^{(N+m)\eta},
\tag{6}
\]

\[
\frac{T_N}{B-A}\le D_N
\le C(N+m+1)^2e^{(N+m)\eta}.
\tag{7}
\]

Both minima are attained. Consequently

\[
\boxed{\lim_{N\to\infty}\frac{\log T_N}{N}
=\lim_{N\to\infty}\frac{\log D_N}{N}=\eta.}
\tag{8}
\]

The fixed value of m is essential. The proof does not replace the span of the consecutive orders \(m,\ldots,m+N\) by the larger space containing all lower orders.

### Duality and upper estimate

Write

\[
V_N=\operatorname{span}_{\mathbb R}\{R_m,\ldots,R_{m+N}\}.
\]

Finite-dimensional Hahn–Banach extension, followed respectively by the Riesz representation theorem and \((L^1)^*=L^\infty\), gives the exact formulas

\[
T_N=\sup_{0\ne v\in V_N}
\frac{|v(X_0)|}{\|v\|_{L^\infty[A,B]}},\qquad
D_N=\sup_{0\ne v\in V_N}
\frac{|v(X_0)|}{\|v\|_{L^1[A,B]}}.
\tag{9}
\]

The extensions preserve the norm and supply minimizing measures or densities, so these formulas include attainment. The evaluation functional is well-defined because (3) gives independence of the functions on every interval.

Every \(v\in V_N\) has the form \(P/P_m\), with \(\deg P\le d=m+N\). Chebyshev extrapolation outside an interval gives

\[
|P(X_0)|\le |T_d(L(X_0))|\,\|P\|_{L^\infty[A,B]}
\le e^{d\eta}\|P\|_{L^\infty[A,B]}.
\tag{10}
\]

Since \(P_m\) is fixed and strictly positive on the interval and at \(X_0\), this proves the upper bound in (6). The polynomial estimate

\[
\|P\|_{L^\infty[A,B]}
\le C(d+1)^2\|P\|_{L^1[A,B]}
\tag{11}
\]

also gives the upper bound in (7). For completeness, (11) follows from Markov's derivative inequality: near a point where \(|P|\) is maximal, it stays at least half its maximum on a one-sided interval of length at least \(c(B-A)/(d+1)^2\). Integrate there. The lower bound in (7) is the elementary inequality \(\|f\|_1\le(B-A)\|f\|_\infty\).

### Lower estimate with the missing orders retained

Let \(n=N-1\) and

\[
Q_n(X)=T_n(L(X)).
\]

This polynomial has constant sign \((-1)^n\) on \(( -\infty,A)\). Choose the monic polynomial \(\pi_n\) of degree \(m+1\) satisfying

\[
\int_{-1}^1 X^k\pi_n(X)|Q_n(X)|\sqrt{1-X^2}\,dX=0,
\qquad 0\le k<m,
\tag{12}
\]

\[
\int_1^A\pi_n(X)|Q_n(X)|\sqrt{\frac{X-1}{2}}\,dX=0.
\tag{13}
\]

This square linear system is nonsingular. A nonzero polynomial of degree at most m satisfying its homogeneous equations would have at least m sign-changing zeros in \((-1,1)\), by (12), and at least one more in \((1,A)\), by (13). That is impossible. The same sign argument shows that the monic solution has exactly m simple roots in \((-1,1)\) and one simple root \(\xi_n\in(1,A)\). Write

\[
\pi_n(X)=(X-\xi_n)r_n(X).
\]

All m roots of the monic \(r_n\) lie in \((-1,1)\); therefore

\[
(X-1)^m\le r_n(X)\le(X+1)^m\quad(X\ge1).
\tag{14}
\]

Equation (13) says that \(\xi_n\) is the mean of X for the positive weight

\[
r_n(X)|Q_n(X)|\sqrt{(X-1)/2}\,dX
\quad\hbox{on }[1,A].
\]

These probability measures concentrate at 1, uniformly over the possible moving roots of \(r_n\). To see this, write

\[
|Q_n(X)|=\cosh\!\left(n\operatorname{arcosh}(-L(X))\right)
\quad(1\le X\le A).
\]

The exponential rate is strictly decreasing in X. For any fixed \(\varepsilon>0\), compare the integral over \([1+\varepsilon,A]\) with the integral over a fixed interval inside \((1,1+\varepsilon)\), using (14). The first is exponentially smaller; all remaining factors have uniform fixed upper and lower bounds on the comparison intervals. Thus

\[
\xi_n\longrightarrow1.
\tag{15}
\]

Set \(q_n=\pi_nQ_n\). Its degree is \(m+N\), and (12) implies that it is orthogonal to \(U_0,\ldots,U_{m-1}\) for the weight \(\sqrt{1-X^2}\) on \([-1,1]\). Hence

\[
q_n\in\operatorname{span}\{U_m,\ldots,U_{m+N}\}.
\]

It follows that

\[
v_n(X)=\frac{1}{I_m(X)}
\int_1^X\sqrt{\frac{s-1}{2}}\,q_n(s)\,ds
\in V_N.
\tag{16}
\]

Equation (13) makes the numerator in (16) vanish at A. On \([A,B]\), integrate from A instead of 1. The bounds \(|Q_n|\le1\) and

\[
|\pi_n(X)|\le(B+1)^m(B-1)
\]

give \(\|v_n\|_{L^\infty[A,B]}\le C\), independently of n.

At \(X_0\), integrate from A back to \(X_0\). By (15), eventually \(\xi_n<(1+X_0)/2\), so the integrand has one sign throughout \([X_0,A]\). On \([X_0,X_0+1/n]\), the other factors have positive lower bounds independent of n, while

\[
|Q_n(X)|\ge c e^{n\eta}.
\]

The last estimate follows from smoothness of \(\operatorname{arcosh}(-L(X))\) near the fixed point \(X_0<A\). Consequently

\[
|v_n(X_0)|\ge c n^{-1}e^{n\eta}.
\tag{17}
\]

Equations (9) and (17) prove the lower bound in (6). This construction is what prevents omitted low orders or N-dependent coefficient cancellation from invalidating the exponent.

## Required sign change

Every real integrable density satisfying (4) has at least N sign changes. More precisely, it cannot be partitioned, up to null sets and zero gaps, into at most N successive intervals on each of which f has constant sign almost everywhere, with alternating signs between successive nonzero intervals.

Suppose instead that f has \(K\le N-1\) sign changes. The signed measure \(\sigma=f\,dX-\delta_{X_0}\) has \(r\le K+1\le N\) sign separators \(s_1<\cdots<s_r\), none at \(X_0\). If needed, choose its first separator in the gap \((X_0,A)\). Strict total positivity of the kernel in (2), preserved by the positive normalization in (1), implies that

\[
v(X)=\det\bigl[R_{m+i}(s_1),\ldots,R_{m+i}(s_r),R_{m+i}(X)\bigr]_{i=0}^r
\]

is nonzero away from the separators and alternates sign across each one. This follows directly by ordering the columns and using the positive ordered determinant. After an overall sign choice, \(v\,d\sigma\) is nonnegative and its atom at \(X_0\) is strictly positive. Yet \(v\in V_N\), so (4) requires \(\int v\,d\sigma=0\), a contradiction.

The sign-count bound is sharp without a norm constraint. Choose \(N+1\) ordered disjoint intervals inside \([A,B]\) and solve for the coefficients of their positive unit-mass bumps. The averaged moment matrix is strictly totally positive, and Cramer's rule with the source column to the left of all shell columns gives alternating coefficient signs \(+,-,+,\ldots\). This statement supplies no uniform bound on those particular coefficients; the cost theorem above supplies the separate norm control.

## Benchmark budget

Take the benchmark

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad
\gamma=\frac14,\qquad m=32,
\]

and restrict the shell to the single fixed interval \(y=E/a\in[1/5,21/100]\). Under

\[
X(y)=\cosh\!\left[-\frac12\log(1-y/\gamma)\right],
\]

the source and interval endpoints are

\[
X_0=\frac4{\sqrt{15}},\qquad A=\frac3{\sqrt5},\qquad B=\frac{29}{20}.
\tag{18}
\]

Thus

\[
\eta=2.58969824104398\ldots.
\tag{19}
\]

Define the limiting reserve exponent

\[
w(y)=4\pi\left[F_\gamma(y)-M_\gamma\right],\qquad
F_\gamma(y)=\sqrt y+\sqrt{\gamma(\gamma-y)},\qquad
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}.
\tag{20}
\]

On this interval, w decreases from its global maximum at \(y=\beta\). Its extreme values are

\[
w_{\min}=4\pi\left[\frac{\sqrt{21}}{10}+\frac1{10}-M_\gamma\right]
=0.60796900465027\ldots,
\]

\[
w_{\max}=4\pi\left[\frac{\sqrt5}{4}-M_\gamma\right]
=0.61751221913812\ldots.
\tag{21}
\]

There is also an exact weighted dual at every fixed \((a,N)\). If \(W_{N,a}\) is the minimum of \(\|f(X)e^{-aw(y(X))}\|_\infty\) subject to (4), then

\[
W_{N,a}=\sup_{0\ne v\in V_N}
\frac{|v(X_0)|}{\displaystyle\int_A^B e^{aw(y(X))}|v(X)|\,dX}.
\]

The same Hahn–Banach argument proves attainment, using the weighted \(L^1\) norm. In particular \(e^{-aw_{\max}}D_N\le W_{N,a}\le e^{-aw_{\min}}D_N\). Thus the remaining weighted optimization is a precise extremal problem, rather than an unspecified condition-number estimate.

Consider the precise model envelope

\[
|f_a(X)|\le a^{-K}\exp\{a\,w(y(X))\},\qquad A\le X\le B,
\tag{22}
\]

where K is any fixed real number. If \(N(a)=\lfloor\theta a\rfloor\), (7) supplies exact moment-matching densities obeying (22) for all sufficiently large a whenever

\[
\boxed{\theta<\frac{w_{\min}}{\eta}
=0.23476441965886\ldots.}
\tag{23}
\]

Indeed their norm is at most \(\exp\{\theta\eta a+O(\log a)\}\), and the strict exponential margin absorbs any fixed power of a. Conversely, (6) and the total variation bound obtained by integrating (22) make such densities impossible for all sufficiently large a if

\[
\boxed{\theta>\frac{w_{\max}}{\eta}
=0.23844948780178\ldots.}
\tag{24}
\]

The interval between (23) and (24) remains undecided; this note does not solve the weighted extremal problem. Changing between the fixed coordinates X and y only introduces a bounded positive Jacobian on this interval and does not change either exponential conclusion.

There is a simple strict certificate for \(\theta=23/100\), independent of rounded decimals. The radical bounds

\[
A<\frac{13417}{10000},\qquad X_0>\frac{10327}{10000}
\]

give \((A+B-2X_0)/(B-A)<27/4\). The Taylor polynomial for \(\cosh(13/5)\) through degree eight equals \(11838590369/1750000000>27/4\), so \(\eta<13/5\). Also

\[
\frac{\sqrt{21}}{10}>\frac{1833}{4000},\qquad
M_\gamma<\frac{31623+19365}{100000}
=\frac{12747}{25000},\qquad \pi>\frac{157}{50}
\]

imply \(w_{\min}>759409/1250000>3/5\). Therefore

\[
\frac{23}{100}\eta<\frac{299}{500}<\frac35<w_{\min}.
\tag{25}
\]

The [exact checker](verify-extrapolation.py) reproduces these eleven rational comparisons, including a Machin-series lower bound for π; its [certificate](extrapolation-certificate.json) passes. These finite checks support only the benchmark inequalities. The cost theorem and the physical transfer gap remain separate analytic questions.

For reproducibility, the displayed decimals come from this single benchmark evaluation, without optimization over shell endpoints:

```sh
uv run --no-project python - <<'PY'
from math import acosh, pi, sqrt
X0, A, B = 4/sqrt(15), 3/sqrt(5), 29/20
eta = acosh((A+B-2*X0)/(B-A))
M = 1/sqrt(10) + sqrt(3/80)
w_min = 4*pi*(sqrt(21)/10 + 1/10 - M)
w_max = 4*pi*(sqrt(5)/4 - M)
for name, value in [('eta', eta), ('w_min', w_min), ('w_max', w_max),
                    ('w_min/eta', w_min/eta), ('w_max/eta', w_max/eta)]:
    print(f'{name} = {value:.14f}')
PY
```

## Saturated alternating profile

The weighted optimum has a concrete form. For every fixed \((a,N)\), its unique minimizing density, up to null sets, is

\[
f_{N,a}(X)=W_{N,a}e^{aw(y(X))}\operatorname{sgn}v_*(X),
\tag{26}
\]

where \(v_*\in V_N\) is a maximizing weighted dual function oriented by \(v_*(X_0)>0\). The sign in (26) starts positive and changes exactly N times in \((A,B)\). The unweighted optimum has the same description with the exponential factor omitted and \(W_{N,a}\) replaced by \(D_N\).

Here is a direct proof, including exact feasibility. The finite-dimensional weighted \(L^1\) unit sphere is compact, so the dual maximum is attained. A nonzero \(v_*\) has only finitely many zeros on the interval. Differentiating the maximizing inequality

\[
v_*(X_0)+t h(X_0)
\le W_{N,a}\int_A^B e^{aw(y(X))}|v_*(X)+t h(X)|\,dX
\]

at \(t=0\) from both sides gives

\[
h(X_0)=W_{N,a}\int_A^B e^{aw(y(X))}
\operatorname{sgn}v_*(X)h(X)\,dX
\quad(h\in V_N).
\]

Thus (26) matches every required moment. Equality in this dual pairing forces every minimizing density to equal (26) wherever \(v_*\ne0\), proving uniqueness almost everywhere.

Strict total positivity implies that a nonzero function in \(V_N\) has at most N distinct zeros: otherwise evaluation at \(N+1\) distinct nodes would contradict invertibility. The required-sign-change argument then forces exactly N interior sign switches for (26). Its first sign must be positive. If it were negative, adding the negative source atom would give only N sign separators, and the same annihilation contradiction would apply. This reasoning concerns sign switches and does not assert the analytic multiplicity of a zero.

In particular, there are switch points \(A=t_0<t_1<\cdots<t_N<t_{N+1}=B\) characterized by the exact finite system

\[
W_{N,a}\sum_{i=0}^N(-1)^i
\int_{t_i}^{t_{i+1}}e^{aw(y(X))}R_{m+j}(X)\,dX
=R_{m+j}(X_0),\qquad 0\le j\le N.
\tag{27}
\]

This supplies an alternating profile with exactly N switches in the limiting model. Equations (23)–(25) bound its relative amplitude when N grows linearly with a; they do not determine the asymptotic switch locations or close the remaining weighted slope interval.

## Physical transfer gap

Equations (6)–(25) concern exact functions \(G_\nu/G_{32}\) and exact evaluation at the fixed source point. They do not claim that these functions approximate the physical ratios \(R_{\nu,a}\) uniformly when \(\nu\) is proportional to a. The fixed-order asymptotic theorem cannot be applied in that regime.

The exact vacuum-source targets likewise converge to the evaluation data only one fixed order at a time. Ordinary asymptotic errors are insufficient: the physical complete-energy criterion already requires, for each fixed order, relative moment errors of size \(\exp[-0.656314030320821\ldots a+o(a)]\). Applying a signed profile of exponentially large variation can magnify approximation errors. One therefore needs a uniform theorem for the actual windows and source targets, with the approximation error controlled in the relevant weighted dual norm, before transferring this model result.

Finally, bounded model density is not itself a complete S-repair with the required Schur energy or threshold equation. The new quantitative conclusion is narrower: the limiting consecutive-moment problem permits a linearly growing number of matched orders within the available exponential variation budget, and its exact unweighted extrapolation cost is now known. Every density achieving that model match must develop at least N sign changes.

The subsequent [physical-window theorem](physical-window-moment.md) proves exact positivity for every a ≥ 200 through the proposed linear order band and gives the true finite-a moment dual. It does not yet supply the growing determinant or norm estimate needed for this model transfer. The [full physical optimizer](shell-optimizer.md) separately includes Schur energy and threshold; its output need not have the globally saturated form (26).
