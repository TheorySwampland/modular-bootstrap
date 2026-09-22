# Physical window moment

Date: 2026-09-22. This note studies the exact finite-a windows needed to transfer [the shell extrapolation model](shell-extrapolation-model.md) to the physical moment problem. All identities and inequalities below are uniform in the order ranges explicitly stated; no fixed-order large-argument expansion is substituted at an order proportional to a. No numerical determinant or positivity inference is used.

## Result and remaining question

At the benchmark \(\gamma=1/4\), the shell \(y=E/a\in[1/5,21/100]\) corresponds to

\[
\lambda=4\pi\gamma a=\pi a,
\qquad x=1-y/\gamma\in[4/25,1/5].
\]

For every \(a\ge200\) and every integer

\[
32\le n\le32+\frac{23}{100}a,
\]

the exact physical window is strictly positive throughout this shell. More precisely, with the definitions below,

\[
\boxed{
\frac15\frac{Q_{n+2}(x)}{d_{n+1}}
\le v_n(x)<\frac{Q_{n+2}(x)}{d_{n+1}}.}
\tag{1}
\]

There is also exact linear independence of every finite family of distinct window orders, for every \(a>0\). These results give a positive physical reserve weight and a well-defined finite-dimensional exact moment problem. They do not prove the required Chebyshev determinant signs or the exponential conditioning bound when the number of orders grows linearly with a.

The underlying \(Q_n\) kernel is strictly totally positive in increasing order and increasing energy. An exact bordered determinant identity isolates the additional positivity statement required for the physical windows. An unconditional claim covering every finite \(a>0\) is false: an explicit analytic counterexample has a zero of \(v_{32}\) inside the shell. That counterexample occurs at very small a and does not refute the eventual large-a property needed for the model transfer.

## Exact definition

Write \(c=\lambda/2\), and for integers \(n\ge0\) define

\[
P_n(x)=x^{n/2}I_n(\lambda\sqrt x),\qquad
Q_n(x)=x^{-n/2}I_n(\lambda\sqrt x),
\]

\[
A_n(x)=P_n(x)-Q_{n+1}(x),\qquad
 d_n=A_n(1)=I_n(\lambda)-I_{n+1}(\lambda),
\]

\[
\boxed{v_n(x)=\frac{A_n(x)}{d_n}-\frac{A_{n+1}(x)}{d_{n+1}}.}
\tag{2}
\]

These are exactly \(v_{n,\gamma a}(E)\) from [the compact-window definition](inverse-rate.md), evaluated at \(E=\gamma a(1-x)\), below the cutoff. No limit has been taken.

The convergent power series give

\[
P_n(x)=\sum_{k\ge0}\frac{c^{2k+n}x^{k+n}}{k!(k+n)!},
\qquad
Q_n(x)=\sum_{k\ge0}\frac{c^{2k+n}x^k}{k!(k+n)!}.
\tag{3}
\]

Consequently each function in (2) extends to an entire function of x once the positive constants \(d_n\) are fixed. This is an analytic continuation of the interior formula, not a replacement for the compact seed outside its physical support.

If

\[
F_n(x)={}_0F_1(n+1;c^2x)
=\sum_{k\ge0}\frac{c^{2k}x^k}{k!(n+1)_k},
\]

then a convenient exact normalized expression is

\[
\boxed{
\frac{A_n(x)}{d_n}
=\frac{x^nF_n(x)-\dfrac{c}{n+1}F_{n+1}(x)}
{F_n(1)-\dfrac{c}{n+1}F_{n+1}(1)}.}
\tag{4}
\]

This is a signed combination of positive series. The sign of a determinant of normalized adjacent differences does not follow from positivity of those series.

## Integral and generating representation

An exact Poisson integral valid for every \(n\ge0\), \(\lambda>0\), and \(x>0\) is

\[
\boxed{
A_n(x)=\frac{c^n}{\sqrt\pi\,\Gamma(n+1/2)}
\int_{-1}^{1}e^{\lambda\sqrt x\,t}(1-t^2)^{n-1/2}
\left(x^n-\frac{t}{\sqrt x}\right)dt.}
\tag{5}
\]

To verify it, expand the exponential and integrate even powers against the beta weight to obtain the series for \(I_n\). Differentiating that integral in its argument and subtracting the derivative of its power prefactor gives the corresponding integral for \(I_{n+1}\), with the extra factor t. Combining the two produces (5). At \(x=1\), the factor in parentheses is \(1-t\), so

\[
\boxed{d_n>0\quad(n\ge0,\lambda>0).}
\tag{6}
\]

In particular, no large-a hypothesis is required merely to define the normalization.

Extending the algebraic definition of \(A_n\) to all integer n, its bilateral generating function is

\[
\boxed{
\sum_{n\in\mathbb Z}A_n(x)z^n
=e^{c(xz+z^{-1})}-z^{-1}e^{c(z+xz^{-1})},\qquad z\ne0.}
\tag{7}
\]

Both Laurent series converge locally uniformly on \(\mathbb C\setminus\{0\}\). This follows directly from the Bessel generating series, or by multiplying the two exponential series in (7). For positive n, the exact differential relations are

\[
P_n'=cP_{n-1},\qquad Q_n'=cQ_{n+1},\qquad
A_n'=c(P_{n-1}-Q_{n+2}).
\tag{8}
\]

All these identities retain the entire dependence on n and \(\lambda\).

## A positive kernel before subtraction

For \(n\ge1\), beta integration in (3) gives

\[
\boxed{
Q_n(x)=\frac{c^n}{(n-1)!}
\int_0^1(1-t)^{n-1}I_0(2c\sqrt{xt})\,dt.}
\tag{9}
\]

The kernel \(I_0(2c\sqrt{xt})\) is strictly totally positive for increasing positive x and t: its series is \(\sum_{k\ge0}c^{2k}x^kt^k/(k!)^2\), and Cauchy–Binet expresses each ordered minor as a sum of products of positive generalized Vandermonde determinants. A finite initial set of distinct powers already gives a strictly positive summand.

The kernel \((1-t)^{n-1}\) is strictly sign-regular in increasing n and increasing t, with sign \((-1)^{k(k-1)/2}\) for a minor of size k. This is the generalized Vandermonde sign obtained by reversing the decreasing positive coordinate \(1-t\). The continuous Cauchy–Binet formula in (9) therefore proves

\[
\det[Q_{n_i}(x_j)]_{i,j=1}^k>0
\quad\text{when }1\le n_1<\cdots<n_k,\quad x_1>\cdots>x_k>0.
\tag{10}
\]

Strictness follows because both determinants in the ordered integral are strictly positive after the sign convention, on an open set of integration points. Decreasing x is increasing physical energy, so (10) has exactly the order orientation needed on the shell.

For context, strict total positivity of the unscaled kernel \(I_n(s)\) in integer order and argument is independently known: Buchstaber and Glutsyuk, [Theorem 1.4, arXiv:1708.02154v3](https://arxiv.org/html/1708.02154v3), inspected on 2026-09-22. Neither that theorem nor (10) permits an arbitrary signed adjacent-order subtraction. The physical function (2) includes both such a subtraction and the \(P_n\) term; a separate proof is required.

## Uniform shell positivity

The following estimates are exact. Put

\[
r_n(z)=\frac{I_{n+1}(z)}{I_n(z)},\qquad n\ge0,\ z>0.
\]

The Bessel recurrence, obtained by shifting the series, gives the Riccati equation

\[
r_n'=1-r_n^2-\frac{2n+1}{z}r_n.
\]

Comparison with the two explicit rational functions yields

\[
\boxed{\frac{z}{z+2n+2}<r_n(z)<\frac{z}{z+n+1/2}.}
\tag{11}
\]

Here is a direct comparison proof. For the lower comparison \(k=z/(z+2n+2)\), the Riccati right side evaluated at k minus \(k'\) is

\[
\frac{(2n+3)z}{(z+2n+2)^2}>0.
\]

The series at zero gives \(r_n(z)>k(z)\) initially. A first downward contact is impossible. For the upper comparison \(h=z/(z+\alpha)\), \(\alpha=n+1/2\), the difference of \(h'\) minus the Riccati right side at h is

\[
\frac{\alpha+\alpha^2}{(z+\alpha)^2}>0.
\]

Again the zero-argument series orders the two functions correctly, and a first upward contact is impossible. This proves (11) on the full positive axis.

The same recurrence gives

\[
\begin{aligned}
(2n+3)d_n-(2n+1)d_{n+1}
=4(n+1)\left[I_n(\lambda)-
\left(1+\frac{2n+1}{2\lambda}\right)I_{n+1}(\lambda)\right]>0.
\end{aligned}
\]

Hence, using (6),

\[
\frac{d_{n+1}}{d_n}<\frac{2n+3}{2n+1}\le\frac{67}{65}
\quad(n\ge32).
\tag{12}
\]

Let

\[
T_n(x)=\frac{Q_{n+1}(x)}{d_n}>0,
\qquad b_n(x)=\sqrt x+\frac{2(n+2)}{\lambda}.
\]

Equations (11)–(12) imply

\[
\frac{T_n}{T_{n+1}}
=\frac{\sqrt x}{r_{n+1}(\lambda\sqrt x)}\frac{d_{n+1}}{d_n}
\le\frac{67}{65}b_n,
\]

\[
\frac{P_{n+1}}{d_{n+1}T_{n+1}}
=\frac{x^{n+1}\sqrt x}{r_{n+1}(\lambda\sqrt x)}
\le b_nx^{n+1}.
\tag{13}
\]

Suppose \(n\ge32\), \(0<x\le1/5\), and \(b_n\le3/4\). Dropping the positive \(P_n/d_n\) term in (2) gives

\[
v_n\ge T_{n+1}\left[1-\frac{67}{65}b_n-b_nx^{n+1}\right]
\ge T_{n+1}\left[1-\frac{201}{260}-\frac3{500}\right]
>\frac15T_{n+1}.
\tag{14}
\]

The deliberately coarse \(x^{n+1}\le1/125\) suffices. Also

\[
\frac{P_n}{Q_{n+1}}
=\frac{x^n\sqrt x}{r_n(\lambda\sqrt x)}\le b_nx^n<1,
\]

so \(A_n<0\) and (2) gives \(v_n<T_{n+1}\). This proves (1) under the simple condition \(b_n\le3/4\).

At the benchmark, for \(a\ge200\) and \(n\le32+(23/100)a\), use \(\sqrt{1/5}<9/20\) and \(\pi>3\) to obtain

\[
b_n<\frac9{20}+\frac{68}{3a}+\frac{23}{150}
\le\frac{43}{60}<\frac34.
\tag{15}
\]

This proves the announced order-uniform theorem, including every fixed low order and every intermediate order. In particular it does not leave a gap between fixed-order and proportional-order asymptotics.

## Exact independence at every finite a

For every fixed \(\lambda>0\), every finite family \(\{v_{n_1},\ldots,v_{n_k}\}\) with distinct nonnegative integer orders is linearly independent on every nonempty open x-interval.

Indeed the functions are entire by (3). An identity on any open interval would therefore hold for all real x. For this proof only, let \(x\to+\infty\) while \(\lambda\) and the finitely many orders are fixed. The elementary positive saddle of the Bessel integral gives

\[
P_n(x)\sim\frac{e^{\lambda\sqrt x}}{\sqrt{2\pi\lambda}}
 x^{n/2-1/4},\qquad
Q_n(x)\sim\frac{e^{\lambda\sqrt x}}{\sqrt{2\pi\lambda}}
 x^{-n/2-1/4}.
\tag{16}
\]

These asymptotics can be obtained directly by expanding \(\cos\theta\) near zero in the exact integer-order Fourier integral for \(I_n\); the remainder away from that point is exponentially smaller. In a nontrivial finite relation, let m be the largest order with nonzero coefficient. The term \(-P_{m+1}/d_{m+1}\) in \(v_m\) has a strictly larger power of x than every other term in the relation. Its coefficient is nonzero by (6), a contradiction.

This use of a fixed-order asymptotic at an auxiliary \(x\to\infty\) proves an exact finite-dimensional identity statement for each chosen a and N. It does not approximate the physical windows when \(n\) grows with a and does not bound any determinant from below.

As consequences, evaluation vectors span the whole moment space, some exact evaluation matrix is invertible on every shell interval, and every nonzero finite combination has only finitely many zeros on a compact shell. None of these assertions bounds the number of zeros by N or controls the inverse matrix when \(N\) grows.

## An exact determinant reduction

For any \(m\ge0\), \(k\ge1\), and shell nodes \(x_1>\cdots>x_k\), one has

\[
\boxed{
\det[v_{m+i}(x_j)]_{i=0,\ldots,k-1;\ j=1,\ldots,k}
=
\frac{
\det\begin{bmatrix}
A_m(x_1)&\cdots&A_m(x_k)&d_m\\
A_{m+1}(x_1)&\cdots&A_{m+1}(x_k)&d_{m+1}\\
\vdots&&\vdots&\vdots\\
A_{m+k}(x_1)&\cdots&A_{m+k}(x_k)&d_{m+k}
\end{bmatrix}}
{\prod_{i=0}^{k}d_{m+i}}.}
\tag{17}
\]

To verify it, divide row i of the bordered matrix by \(d_{m+i}\), then replace each of the first k rows by that row minus its next row, in order from top to bottom. The last column becomes \((0,\ldots,0,1)^T\), and expansion along that column gives the determinant on the left.

For the requested consecutive family, strict positivity of these bordered determinants with \(m=32\), all \(1\le k\le N+1\), and all ordered shell nodes would prove the positive orientation of every initial Chebyshev determinant. This is a concrete sufficient statement, rather than an appeal to conditioning of a sampled matrix. Strict total positivity for all subsets of orders would require the corresponding additional minors.

The present bounds prove the case \(k=1\) in the benchmark range. They do not establish \(k\ge2\) with \(k\) proportional to a. Although the \(P_n\) correction is very small relative to \(Q_{n+1}\) in the pointwise estimate (13), a small entrywise perturbation need not preserve a determinant whose size also grows. Likewise the positive normalizations and adjacent subtraction cannot be discarded inside (17).

## A signed normalizer obstruction

There is a further exact reason not to treat the normalized \(Q_n\) differences as a positive-kernel composition. Set

\[
K_x(q)=I_0(2c\sqrt{x(1-q)}),\qquad
M_n(x)=\int_0^1q^nK_x(q)\,dq,\qquad
D_n=\frac{n!d_n}{c^{n+1}}.
\]

Equation (9) and one integration by parts give

\[
Q_{n+1}(x)=\frac{c^{n+1}}{n!}M_n(x),\qquad
D_n=\int_0^1q^n\,d\tau_c(q),
\]

\[
\boxed{d\tau_c(q)=\frac1c\,d\delta_1(q)+h_c(1-q)\,dq,\quad
h_c(t)=\frac{I_1(2c\sqrt t)}{\sqrt t}-I_0(2c\sqrt t).}
\tag{17a}
\]

The continuous value at \(t=0\) is \(h_c(0)=c-1\). For \(n\ge1\), the integration by parts follows from

\[
D_n=\frac nc M_{n-1}(1)-M_n(1),\qquad
K_1'(q)=-c\frac{I_1(2c\sqrt{1-q})}{\sqrt{1-q}}.
\]

For \(n=0\), direct integration of the convergent series gives the same formula.

For \(c>1\), the density in (17a) is genuinely negative near \(q=0\) and positive near \(q=1\), with exactly one sign change. To prove uniqueness, write \(z=2c\sqrt t\). The ratio

\[
\frac{I_1(2c\sqrt t)}{\sqrt t\,I_0(2c\sqrt t)}
=2c\frac{I_1(z)}{zI_0(z)}
\]

is strictly decreasing in t. Indeed, the ratio of the coefficients of the positive power series for \(I_1(z)/z\) and \(I_0(z)\), in the variable \(z^2/4\), is \(1/[2(k+1)]\), strictly decreasing in k. Differentiating the ratio and pairing the \((i,j)\) and \((j,i)\) terms proves the strict decrease. Its endpoint values are c at zero and \(I_1(2c)/I_0(2c)<1\) at one, the latter by (6).

For the pure \(Q\) difference \(W_n=T_{n+1}-T_n\), this gives the exact signed composition

\[
W_n(x)=\frac{M_{n+1}(x)}{D_{n+1}}-\frac{M_n(x)}{D_n},
\]

\[
D_nD_{n+1}W_n(x)=
\int_0^1\!\int_0^1(qs)^n(q-s)K_x(q)\,dq\,d\tau_c(s).
\tag{17b}
\]

There cannot be a different positive Hausdorff measure representing the entire shifted sequence \((D_{N+n})_{n\ge0}\). Its representing finite signed measure \(q^N d\tau_c\) is negative on an open interval; uniqueness follows because polynomials are dense in continuous functions on \([0,1]\). Similarly, no positive measure \(\mu\) on \(x\ge0\) can satisfy \(d_n=\int Q_{n+1}(x)\,d\mu(x)\) for every \(n\ge N\). After scaling this would give \(D_n=\int M_n(x)\,d\mu(x)\). Since \(M_N\ge1/(N+1)\), \(M_n\le M_N\) for \(n\ge N\), and \(M_n(x)\to0\) pointwise, dominated convergence would force \(D_n\to0\). But (17a) gives \(D_n\to1/c\).

These are obstructions to an all-orders positive-measure proof mechanism. They do not exclude a positive representation of a particular finite block, do not establish failure of the finite-block Chebyshev property, and do not replace the missing determinant estimate in (17).

## Why a qualification in a is necessary

An explicit small-\(\lambda\) counterexample rules out a theorem covering every finite \(a>0\). For \(0<c\le1/4\), the exact series satisfies

\[
0\le F_n(x)-1\le2c^2
\quad(n\ge0,\ 0\le x\le1).
\]

In (4), put \(q=c/(n+1)\). The numerator differs from \(x^n-q\) by at most \((5/2)c^2\), and the denominator differs from \(1-q\) by the same amount and is at least \(1/2\). Subtracting \(x^n+q(x^n-1)\) from the ratio shows that its error is at most \(14c^2\). Subtract adjacent orders to obtain

\[
v_n=x^n(1-x)+
\frac{c\{x^n[(n+2)-(n+1)x]-1\}}{(n+1)(n+2)}
+\mathcal R_n,
\qquad |\mathcal R_n|\le28c^2.
\tag{18}
\]

Choose exactly

\[
h=5^{-32},\qquad c=2h,\qquad\lambda=4h,
\qquad a=\frac{4h}{\pi}.
\]

Since \((4/5)^{32}<1/625\) and \(h<10^{-8}\), (18) gives

\[
v_{32}(4/25)
<h\left(\frac1{625}-\frac1{561}\right)+113h^2
<-\frac h{10000}+113h^2<0,
\]

whereas

\[
v_{32}(1/5)\ge h\left(\frac45-\frac1{561}\right)-112h^2>0.
\tag{19}
\]

Thus \(v_{32}\) has a zero inside the exact physical shell. Strict total positivity and a complete Chebyshev sequence beginning with that function fail at this a. If \(N=\lfloor(23/100)a\rfloor\), then \(N=0\) in this example, so the ordinary singleton Chebyshev property also fails. A zero of one member would not by itself refute the ordinary Chebyshev property of a prescribed larger-dimensional family.

The counterexample is outside the eventual large-a range of interest. It does not settle the higher-minor question under (15), and must not be used as an impossibility result for physical growing-order moment matching.

## Exact finite-a optimization that survives

For \(a\ge200\), write \(R_{n,a}=v_n/v_{32}\) on the shell and let \(V_{N,a}\) be their finite-dimensional span. By (1) and the independence theorem, every element is real analytic near the compact shell, every nonzero element has only finitely many zeros, and the prescribed physical target moments define a well-defined linear functional \(\mathcal L_a\) on this span.

For any positive continuous physical reserve density b on the shell, the exact minimum relative density norm is

\[
\boxed{W_{N,a}=\sup_{0\ne v\in V_{N,a}}
\frac{|\mathcal L_a(v)|}{\int b(y)|v(y)|\,dy}.}
\tag{20}
\]

Finite-dimensional Hahn–Banach extension and \((L^1)^*=L^\infty\) give attainment of the primal moment problem. A maximizing dual function exists by compactness of the finite-dimensional unit sphere. Orient it so that \(\mathcal L_a(v_*)>0\). Differentiating its maximizing inequality in every direction h gives

\[
\mathcal L_a(h)=W_{N,a}\int b(y)\operatorname{sgn}v_*(y)h(y)\,dy.
\]

Thus the exact optimal density is \(W_{N,a}b\operatorname{sgn}v_*\), uniquely up to null sets, whenever the target functional is nonzero. The finite zero set justifies differentiation and uniqueness. This is the finite thermal-moment optimization only; it does not assert saturation of the full physical Schur-energy optimizer.

For a physical specialization valid whenever \(a\ge200\), use unnormalized targets \(\mathcal L_a(R_{n,a})=-\langle v_{n,\gamma a},\nu_a\rangle\) and the scalar-shell reserve

\[
b_a(y)=\frac{v_{32}(1-4y)H_{a,0}(ay)}{y}>0.
\]

Indeed \(d\omega_0=dE/E=dy/y\); the corresponding moment density is \(v_{32}(1-4y)r_{a,0}(ay)/y\). The reserve \(b_a\) is positive by (1) without a source-sign assumption; the moment density can have either sign. Dividing both the targets and reserve by the positive source normalization \(J_a\) gives the spatial note's equivalent normalized formulation whenever \(J_a>0\), which is known for all sufficiently large a. No explicit threshold of 200 for that separate source-sign assertion is claimed. Equation (20) uses the actual target functional, not evaluation at the limiting source point. No total-positivity hypothesis is needed for this convex reduction. Such a hypothesis would control the number of switches; a quantitative norm theorem would additionally be needed to compare (20) with the available exponential budget.

## Transfer status

The exact representation, order-uniform shell positivity, and finite-a analytic independence are established. The remaining mathematical target is a bound for the bordered determinants (17), or another direct estimate of the weighted dual norm (20), for \(N=\lfloor\theta a\rfloor\). A proof of nonvanishing determinants alone would still not supply their exponential conditioning or replace the actual vacuum-source functional by point evaluation with a controlled error. The full Schur-energy and threshold conditions remain separate from these thermal moments.

The independent shift-check derivation verified (11)–(15), including every normalization and the stronger upper bound in (1). An independent integral derivation supplied (5), (7), (9), and (17). The small-parameter obstruction was independently checked directly from the exact series with a uniform remainder bound.

The finite arithmetic is reproduced by [verify-physical-window.py](verify-physical-window.py), using only the standard-library `Fraction` type, with [the exact certificate](physical-window-certificate.json). All 21 rational checks pass. The checker verifies the explicit parameter margin, remainder constants, and signs of the small-parameter bounds; it does not evaluate Bessel functions or certify a determinant. Its analytic premises are listed in the JSON.

```sh
uv run --no-project python research/modular-bootstrap-kappa-bound/output/verify-physical-window.py
```

The full independent [physical-window review](../work/physical-window-review.md) passes the mathematical argument and reproduces all 21 certificate entries exactly. It explicitly retains the distinction between positive entries, higher minors, and an order-uniform physical transfer theorem.
