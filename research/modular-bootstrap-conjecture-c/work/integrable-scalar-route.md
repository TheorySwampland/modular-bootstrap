# Ordinarily integrable scalar annihilator

Date: 12 September 2026, including the hot-end extension. Scope: the complete torus class in the [authoritative statement](../input/statement.md). This note extends the [smooth scalar converse](hardy-scalar-route.md) to measurable weights with ordinary absolute action. Pointwise envelopes, derivative bounds and a chosen theta representation are not hypotheses. The endpoint theorem also constrains vacuum subtraction when the nonvacuum height action is kept absolutely convergent.

## Result

Let \(Z\) be any admissible spectrum at fixed \(c\geq7\), and let \(F_0(y)\) be the scalar Fourier coefficient of \(F=\sqrt y\,|\eta|^2Z\). There is no measurable weight \(\psi\), nonzero modulo null sets, such that both

\[
\int_0^\infty |\psi(y)|F_0(y)\frac{dy}{y^2}<\infty
\tag{1}
\]

and exact annihilation of every scalar Eisenstein mode hold. Equivalently, it cannot annihilate every smooth compact spectral Eisenstein packet. Constant annihilation follows automatically.

This first application assumes absolute action on the full physical scalar function. Absolute action on the vacuum alone is weaker. The hot-end extension below needs only absolute action on the nonvacuum scalar part near zero, together with one positive exponential moment of the weight at infinity. The conclusion concerns universal packet cancellation; it does not identify physical remainders with all packets, exclude inequalities on physical overlaps, or settle Conjecture C.

Here is the analytic theorem used. For fixed \(A,B>0\), define

\[
\begin{aligned}
M_+&=\int_1^\infty|\psi(y)|y^{-3/2}e^{Ay}\,dy,\\
M_-&=\int_0^1|\psi(y)|y^{-1}e^{B/y}\,dy.
\end{aligned}
\tag{2}
\]

Let \(M_++M_-<\infty\), and set

\[
W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy,\qquad
\zeta^*(z)=\pi^{-z/2}\Gamma(z/2)\zeta(z),\qquad
\varphi(s)=\frac{\zeta^*(2s-1)}{\zeta^*(2s)}.
\tag{3}
\]

Suppose

\[
W(s)+\varphi(s)W(1-s)=0,\qquad
s=\tfrac12+it,
\tag{4}
\]

with removable points understood by continuation. Then

\[
\boxed{\max(A,B)\geq\pi\quad\Longrightarrow\quad\psi=0
\text{ almost everywhere}.}
\tag{5}
\]

Either endpoint reaching the critical value suffices; the other parameter may be any positive number. The polynomial powers in the weighted integrals (2) matter at equality. This theorem does not say that an exponential envelope with rate exactly \(\pi\) is impossible: the explicit theta annihilator has such envelopes, but fails both weighted moments at their critical rates.

## Entire Mellin transform from integral bounds

Every polynomial moment of \(|\psi|\) is finite by (2), including moments containing any fixed power of \(|\log y|\). Dominated differentiation therefore makes \(W\) entire. For \(\sigma\in\mathbb R\),

\[
|W(\sigma+it)|
\leq
M_+\sup_{y\geq1}y^{\sigma-1/2}e^{-Ay}
+M_-\sup_{v\geq1}v^{1-\sigma}e^{-Bv}.
\tag{6}
\]

For \(p>0\), the unrestricted maximum of \(x^pe^{-Ax}\) occurs at \(x=p/A\); the restriction \(x\geq1\) adds only the boundary case. It follows that

\[
\log\max_{|s|\leq R}(1+|W(s)|)
=O(R\log(2+R)).
\tag{7}
\]

In particular, its entire order is at most one. This estimate uses integral bounds directly; it makes no inference about pointwise values of \(\psi\).

Equation (4) extends meromorphically to the plane after clearing its scattering factors. At \(s=1\), the simple pole of \(\varphi(s)\) forces \(W(0)=0\). The packet equivalence follows by Fubini against compact spectral support: the mode kernels there have an absolute majorant \(C\sqrt y\), and \(\int|\psi|y^{-3/2}dy<\infty\). Scattering symmetry then gives the same mode-to-packet argument as in the [compact-height proof](scalar-functional-route.md#compact-height-functional).

## An integrable radial Möbius transform

Define for almost every \(r>0\)

\[
g(r)=r^{-3}\sum_{n\geq1}\frac{\mu(n)}n\psi(n^2r^2).
\tag{8}
\]

The sum is absolutely convergent almost everywhere. Indeed, for every real \(\sigma>3\), Tonelli and \(y=n^2r^2\) give

\[
\begin{aligned}
\int_0^\infty r^{\sigma-1}
\left[r^{-3}\sum_{n\geq1}\frac{|\mu(n)|}{n}
|\psi(n^2r^2)|\right]dr
&\leq
\frac{\zeta(\sigma-2)}2
\int_0^\infty|\psi(y)|y^{(\sigma-5)/2}\,dy\\
&<\infty.
\end{aligned}
\tag{9}
\]

Changing the representative of \(\psi\) on a null set changes (8) only on a countable union of null sets. Regard \(g(x)=g(|x|)\) as a function on \(\mathbb R^4\), whose radial volume measure is \(2\pi^2r^3dr\). The case \(\sigma=4\) in (9) proves \(g\in L^1(\mathbb R^4)\).

Its radial Mellin transform, in the absolute-convergence region \(\Re u>3\), is

\[
G(u)=\int_0^\infty g(r)r^{u-1}\,dr
=\frac{W((u-1)/2)}{2\zeta(u-2)}.
\tag{10}
\]

The Möbius Dirichlet series here is absolutely convergent. On each fixed vertical line in this region, \(G\) is bounded. No rapid decay or differentiability is assumed.

## Continuation and Fourier symmetry

The cancellation of denominator zeros in (10) is algebraic and does not use smoothness. If \(\rho\) is a nontrivial zeta zero, then \(\varphi(s)\) has a zero of the same multiplicity at \(s=(1+\rho)/2\); its denominator there is \(\zeta^*(1+\rho)\ne0\). Equation (4) forces the corresponding zero of \(W\). All nontrivial denominator zeros of (10) are therefore canceled. The trivial zeros occur at \(u=0,-2,\ldots\), and the pole of zeta at \(u=3\) is harmless. Thus \(G\) extends holomorphically to \(\Re u>0\).

Put

\[
H(s)=\frac{W(s)}{\zeta^*(2s-1)}.
\tag{11}
\]

The same multiplicities make \(H\) entire; the poles of completed zeta give zeros of \(H\). The entire function \(\Xi(z)=z(z-1)\zeta^*(z)/2\) has order one. Writing

\[
H(s)=\frac{(2s-1)(2s-2)W(s)}{2\Xi(2s-1)}
\]

and canceling its denominator zeros in the genus-one Hadamard products shows that \(H\) has order at most one. This is the quotient argument in the [smooth converse](hardy-scalar-route.md#analytic-continuation-supplied-by-exact-cancellation), now justified by (7) in place of derivative envelopes. Consequently

\[
G(u)=\frac12\pi^{-(u-2)/2}
\Gamma((u-2)/2)H((u-1)/2)
\tag{12}
\]

has, on every fixed vertical strip in \(\Re u>0\), a bound of the form \(\exp(C(1+|\Im u|)^{3/2})\). Its apparent pole at \(u=2\) is removable.

The completed-zeta functional equation gives \(H(1-s)=-H(s)\). The normalized radial Mellin symmetry is therefore

\[
G(u)=
\pi^{2-u}\frac{\Gamma(u/2)}{\Gamma(2-u/2)}G(4-u),
\qquad 0<\Re u<4.
\tag{13}
\]

Use the Fourier convention

\[
\widehat g(\xi)=\int_{\mathbb R^4}g(x)e^{-2\pi i x\cdot\xi}\,dx.
\]

The radial formula is

\[
\widehat g(r)=\frac{2\pi}{r}
\int_0^\infty g(t)t^2J_1(2\pi rt)\,dt.
\tag{14}
\]

For \(0<\sigma<1\), Fourier-Mellin Fubini is absolute: the Bessel integral \(\int_0^\infty v^{\sigma-2}|J_1(v)|\,dv\) is finite, and the remaining radial moment is \(\int|g(t)|t^{3-\sigma}dt<\infty\) by (9). The ordinary Bessel Mellin identity then gives

\[
\mathcal M\widehat g(u)=
\pi^{2-u}\frac{\Gamma(u/2)}{\Gamma(2-u/2)}G(4-u)
=G(u),
\qquad 0<\Re u<1.
\tag{15}
\]

The normalization is the same as [DLMF 10.22.43](https://dlmf.nist.gov/10.22.E43). On \(\Re u=1/2\), the reflected transform lies on \(\Re(4-u)=7/2\), where it is bounded. The gamma quotient is \(O((1+|\Im u|)^{-3/2})\). Thus \(G\) is integrable on the line \(\Re u=1/2\).

## Damped Mellin inversion without derivative bounds

For each \(\delta>0\), the factor \(e^{\delta u^2}\) permits a contour shift between \(\sigma_+=7/2\) and \(\sigma_-=1/2\). On the horizontal sides at imaginary height \(T\), the product is bounded by a constant times \(\exp(-\delta T^2+O(|T|^{3/2}))\), which tends to zero. There are no enclosed poles.

To remove the damping, write \(x=\log r\) and

\[
h(x)=e^{\sigma_+x}g(e^x)\in L^1(\mathbb R),\qquad
K_\delta(x)=\frac{e^{-x^2/(4\delta)}}{\sqrt{4\pi\delta}}.
\]

The inverse on the right-hand line is exactly

\[
\frac1{2\pi i}\int_{\sigma_+-i\infty}^{\sigma_++i\infty}
G(u)e^{\delta u^2}r^{-u}\,du
=
e^{-\sigma_+x+\delta\sigma_+^2}
(K_\delta*h)(x-2\delta\sigma_+).
\tag{16}
\]

Gaussian convolution and the translation by \(2\delta\sigma_+\) converge to \(h\) in \(L^1\). Hence (16) converges to \(g(e^x)\) locally in \(L^1(dx)\). One may also take an almost-everywhere convergent subsequence.

On the left-hand line, the just-proved integrability of \(G\) permits dominated convergence as \(\delta\downarrow0\). Equation (15) and ordinary Mellin inversion identify the limit with \(\widehat g(r)\), locally uniformly for \(r>0\). Both boundary inverses agree before this limit, so

\[
\boxed{g=\widehat g\quad\text{almost everywhere on }\mathbb R^4.}
\tag{17}
\]

The continuous Fourier transform supplies a representative through the origin. In particular, \(g\) is bounded and \(g\in L^2\), because it was already in \(L^1\). No distribution at the origin or derivative hypothesis is introduced.

## Critical large-height bound

Assume \(A\geq\pi\). The weight in (2) transfers through the Möbius sum with precisely the polynomial loss needed at the critical Gaussian rate:

\[
I_g=\int_{\mathbb R^4}
\frac{|g(x)|e^{\pi|x|^2}}{1+|x|^2}\,dx<\infty.
\tag{18}
\]

Indeed, Tonelli gives

\[
I_g\leq\pi^2\sum_{n\geq1}\frac1{n^2}
\int_0^\infty
|\psi(y)|y^{-1/2}
\frac{e^{\pi y/n^2}}{1+y/n^2}\,dy.
\tag{19}
\]

For \(y\geq1\), the ratio to the \(M_+\) integrand is

\[
\frac{y\,e^{-(A-\pi/n^2)y}}{1+y/n^2}.
\]

For \(n=1\) this is at most one. For \(n\geq2\), it is bounded uniformly by \(y e^{-3\pi y/4}\). For \(0<y<1\), comparison with the \(M_-\) integrand gives a uniformly bounded ratio \(y^{1/2}e^{\pi y/n^2-B/y}/(1+y/n^2)\). Summing \(n^{-2}\) proves (18).

By (17), the same bound holds for \(\widehat g\). For \(r=|x|\), \(s=|\xi|\),

\[
2|x\cdot\xi|\leq r^2+s^2,\qquad
(1+r+s)^4\geq(1+r^2)(1+s^2).
\]

Consequently

\[
\iint_{\mathbb R^4\times\mathbb R^4}
\frac{|g(x)|\,|\widehat g(\xi)|e^{2\pi|x\cdot\xi|}}
{(1+|x|+|\xi|)^4}\,dx\,d\xi
\leq I_g^2<\infty.
\tag{20}
\]

[Bonami–Demange–Jaming, arXiv:math/0102111v1, 14 February 2001, Theorem 1.1, printed page 2](https://arxiv.org/pdf/math/0102111v1) proves that an \(L^2(\mathbb R^d)\) function with this weighted Fourier product integral is zero when the denominator power \(N\) satisfies \(N\leq d\). Its Fourier convention is exactly the one above. Here \(N=d=4\), so \(g=0\). Equation (10) then gives \(W=0\), and Mellin uniqueness gives \(\psi=0\) almost everywhere. This proves the \(A\geq\pi\) part of (5), including equality.

## Critical small-height bound

Now suppose \(B\geq\pi\), retaining only \(A>0\). The construction through (17) used \(A,B>0\), without requiring either to reach \(\pi\). We transfer the small-height moment to the same four-dimensional critical norm (18).

### Regularity supplied by self-duality

Equation (9), with \(\sigma=N+4\), gives \(\int_{\mathbb R^4}|x|^N|g(x)|\,dx<\infty\) for every nonnegative integer \(N\). Self-duality therefore makes every Cartesian derivative of \(g\) bounded and continuous. These facts imply that \(g\) is Schwartz, without differentiating the original measurable weight.

Here is an elementary justification of the decay step. Let \(C\geq1\) bound both \(|g|\) and \(|\nabla g|\). If \(|g(x)|=v>0\), a ball of radius \(v/(2C)\leq1/2\) about \(x\) has \(|g|\geq v/2\). The weighted \(L^1\) moments then give \(v^5\leq C_N(1+|x|)^{-N}\). Thus \(g\) decreases faster than every inverse power. For any smooth function \(h\) with bounded second derivatives, Taylor's formula gives

\[
|\partial_e h(x)|
\leq \frac{|h(x+te)|+|h(x)|}{t}
+\frac t2\|\partial_e^2h\|_\infty
\]

for a coordinate unit vector \(e\). Taking \(t=(1+|x|)^{-M}\) and applying this successively to derivatives proves their rapid decay as well.

Define the even Schwartz function on \(\mathbb R\)

\[
f(t)=t^2g(|t|).
\tag{21}
\]

The now ordinary Mellin transform of \(g\) is holomorphic on \(\Re u>0\). Equation (10) continues to \(u=3\), where the pole of \(\zeta(u-2)\) gives \(G(3)=0\). Hence

\[
f(0)=0,\qquad
\widehat f(0)=2\int_0^\infty r^2g(r)\,dr=2G(3)=0.
\tag{22}
\]

### Two theta inversions

Möbius inversion in (8) gives an almost-everywhere representative

\[
\psi(r^2)=r^3\sum_{n\geq1}n^2g(nr)
=r\sum_{n\geq1}f(nr).
\tag{23}
\]

The interchange is absolute almost everywhere. Indeed, for every \(\sigma>0\), the grouped absolute double sum obeys

\[
\int_0^\infty r^{\sigma-1}
\sum_{k\geq1}\frac{d(k)}k|\psi(k^2r^2)|\,dr
=\frac{\zeta(\sigma+1)^2}{2}
\int_0^\infty|\psi(y)|y^{\sigma/2-1}\,dy<\infty,
\tag{24}
\]

where \(d(k)\) counts divisors. The inner Möbius coefficient is \(\sum_{m\mid k}\mu(m)\), so it cancels every \(k>1\). Countably many dilation exceptional sets still have measure zero. The right side of (23) defines a smooth representative \(\psi_*\) on \((0,\infty)\), with the same weighted moments as \(\psi\).

Poisson summation for \(f\), using (22), now yields

\[
\psi_*(y)=\sum_{n\geq1}\widehat f(n/\sqrt y).
\]

A second, ordinarily absolutely convergent Möbius inversion gives

\[
\widehat f(t)=\sum_{n\geq1}\mu(n)\psi_*(1/(n^2t^2)),
\qquad t>0.
\tag{25}
\]

Put \(H_\pi=\int_0^1|\psi(y)|y^{-1}e^{\pi/y}\,dy<\infty\). Tonelli and \(s=nt\) give

\[
\begin{aligned}
J_f&:=\int_1^\infty|\widehat f(t)|e^{\pi t^2}\frac{dt}{t}\\
&\leq\int_1^\infty|\psi_*(s^{-2})|
\left(\sum_{n\leq s}e^{\pi s^2/n^2}\right)\frac{ds}{s}
\leq C H_\pi.
\end{aligned}
\tag{26}
\]

For the last step, the \(n=1\) term is \(e^{\pi s^2}\), and all remaining terms sum to at most \(s e^{\pi s^2/4}\leq C e^{\pi s^2}\).

### Recovering the radial Gaussian moment

Let \(p(s)=\int_{\mathbb R^3}g(s,v)\,dv\). Fourier projection and \(g=\widehat g\) show that \(p\) is the one-dimensional Fourier transform of the restriction \(s\mapsto g(|s|)\). Thus

\[
\widehat f(s)=-\frac{p''(s)}{4\pi^2},
\qquad
p'(s)=4\pi^2\int_s^\infty\widehat f(t)\,dt.
\tag{27}
\]

Both boundary values used here vanish at infinity. Write \(\mathcal G(u)=g(\sqrt u)\) and \(P(u)=p(\sqrt u)\). Radial integration gives

\[
P(u)=2\pi\int_u^\infty \mathcal G(v)\sqrt{v-u}\,dv,
\qquad
\mathcal G(u)=\frac1{\pi^2}
\int_u^\infty\frac{P''(v)}{\sqrt{v-u}}\,dv.
\tag{28}
\]

For completeness, substitute the first formula into the second and differentiate under the integral after writing \(v=u+t\). The inner beta integral is \(\int_u^w(v-u)^{-1/2}(w-v)^{1/2}dv=\pi(w-u)/2\). Two integrations by parts in \(\int_u^\infty(w-u)\mathcal G''(w)dw\) recover \(\mathcal G(u)\). Schwartz decay justifies all operations at \(u>0\).

Equations (27)–(28) imply

\[
P''(v)=-\pi^2\left[
\frac{\widehat f(\sqrt v)}v
+\frac1{v^{3/2}}\int_{\sqrt v}^\infty\widehat f(t)\,dt
\right].
\tag{29}
\]

Tonelli on the absolute majorant and \(\int_0^\infty e^{-\pi w}w^{-1/2}dw=1\) bound the first term by \(2J_f\) after integration of \(|\mathcal G(u)|e^{\pi u}\) over \(u\geq1\). For the second term, use

\[
\int_1^{t^2}\frac{e^{\pi v}}{v^{3/2}}\,dv
\leq\frac1{\pi-1/2}\frac{e^{\pi t^2}}{t},
\qquad t\geq1.
\tag{30}
\]

This follows by differentiating \(e^{\pi v}/\sqrt v\). It bounds the second term by a constant times \(J_f\). Consequently,

\[
\int_1^\infty|g(\sqrt u)|e^{\pi u}\,du<\infty,
\qquad
\int_{\mathbb R^4}
\frac{|g(x)|e^{\pi|x|^2}}{1+|x|^2}\,dx<\infty.
\tag{31}
\]

The second conclusion uses \(r^3dr/(1+r^2)\leq r\,dr=du/2\) for \(r\geq1\); boundedness handles the origin. The same critical product estimate (20) and the same \(N=d=4\) uncertainty theorem now force \(g=0\). Mellin uniqueness proves \(\psi=0\) almost everywhere. This completes (5).

As a corollary, every nonzero locally integrable exact annihilator with polynomial-times-\(e^{-Ay}\) and polynomial-times-\(e^{-B/y}\) envelopes, \(A,B>0\), has both \(A\leq\pi\) and \(B\leq\pi\). If either envelope rate were larger, choose a strictly smaller rate still above \(\pi\), and a smaller positive rate at the other endpoint, to absorb the polynomial prefactors and apply (5). This also strengthens the [earlier smooth converse](hardy-scalar-route.md) without requiring its derivative hypotheses. The nonzero theta example attains both envelope rates, but not the critical weighted moments.

## Application to the full torus scalar function

Put \(a=(c-1)/12\). The fixed-\(c\) calculation in [scalar cusp control](scalar-cusp-route.md) proves

\[
\begin{aligned}
F_0(y)&\sim \sqrt y\,e^{2\pi ay},
&&y\to\infty,\\
F_0(y)&\sim \frac{y}{\sqrt{2a}}e^{2\pi a/y},
&&y\downarrow0.
\end{aligned}
\tag{32}
\]

The first asymptotic uses the isolated vacuum; the second uses the dominant modular \(S\) arc and a strict exponential bound on every other arc. Both are at fixed \(c\) and fixed spectrum, without parity or a positive uniform twist gap.

The scalar coefficient \(F_0\) is positive and continuous. Thus (1) is equivalent to (2) with \(A=B=2\pi a\), including local integrability on compact height intervals. When \(c\geq7\), one has \(A\geq\pi\), and (5) proves the stated ordinary-action obstruction.

For \(1<c<7\), the [explicit theta weight](theta-functional-route.md) is nonzero, obeys exact cancellation, and satisfies (2) with \(A=B=2\pi a<\pi\). Thus \(c=7\) is the precise transition for this class of measurable exact annihilators with absolute full-scalar action.

This does not justify splitting a conditionally convergent or analytically continued formula. It does not exclude distributions that are not represented by measurable height weights, or functionals based on a physical inequality rather than cancellation of every packet. The [bounded scalar gap functional](growing-scalar-route.md) is outside the exact-annihilation premise. No conclusion that the torus spectrum class is empty, and no proof of C, follows.

## Vacuum subtraction and positive summation

Let \(c\geq7\) and let \(Z\) be an admissible spectrum at that fixed central charge. Its nonvacuum scalar contribution is

\[
P_0(y)=F_0(y)-\sqrt y
\left[e^{2\pi ay}+e^{2\pi(a-2)y}\right]
=\sqrt y\sum_{J_\alpha=0}d_\alpha e^{-2\pi(\Delta_\alpha-a)y}.
\tag{33}
\]

The subtracted vacuum is \(O(\sqrt y)\) at zero. Thus (32) gives \(P_0(y)\sim y e^{2\pi a/y}/\sqrt{2a}\). If a measurable exact annihilator has a large-height moment \(M_+(A)<\infty\) for some \(A>0\), and its nonvacuum action allows the absolute interchange

\[
\sum_{J_\alpha=0}d_\alpha
\int_0^\infty|\psi(y)|y^{-3/2}
e^{-2\pi(\Delta_\alpha-a)y}\,dy<\infty,
\tag{34}
\]

then Tonelli and the small-height lower bound give \(M_-(2\pi a)<\infty\). Since \(2\pi a\geq\pi\), (5) forces \(\psi=0\). No absolute vacuum action at large height was assumed. Assigning that vacuum a finite part therefore cannot make (34) valid for a nonzero weight in this class.

This does not exclude mere absolute convergence of the series of already integrated kernels \(\sum d_\alpha|k(\Delta_\alpha-a)|\): cancellation inside each primary integral can make that requirement weaker than (34). Nor does it cover exact annihilators lacking every positive exponential moment at large height, arbitrary complex contours, or spectrum-dependent subtractions.

A stronger spectral conclusion holds for real weights with one sign near zero. Let \(\psi\ne0\) satisfy (2)–(4) for some \(A,B>0\), and suppose \(\sigma\psi\geq0\) almost everywhere on \((0,\eta)\), for \(\sigma\in\{-1,1\}\). The moment conditions give \(\int_0^\infty|\psi|y^{-3/2}dy<\infty\), so each kernel \(k_\psi(E)=\int_0^\infty\psi(y)y^{-3/2}e^{-2\pi Ey}dy\) is ordinary for \(E\geq0\).

For \(c\geq7\), contraposition of (5) gives \(M_-(2\pi a)=\infty\). In particular, \(\psi\) cannot vanish on \((0,\eta)\). Choose \(0<l<u<\eta\) with \(m=\int_l^u\sigma\psi(y)y^{-3/2}dy>0\), and put \(C=\int_\eta^\infty|\psi(y)|y^{-3/2}dy<\infty\). Then

\[
\sigma k_\psi(E)\geq
m e^{-2\pi uE}-C e^{-2\pi\eta E}>0
\]

for all sufficiently large \(E\). Remove the finitely many scalar primaries with \(E=\Delta-a\leq E_0\), choosing \(E_0>0\) above that threshold. Their contribution is \(O(\sqrt y)\) at zero. The remaining mode \(P_{\mathrm{tail}}\) has the same leading asymptotic as \(P_0\), so \(\int_0^\eta\sigma\psi(y)P_{\mathrm{tail}}(y)dy/y^2=\infty\). The aggregate absolute integral on \([\eta,\infty)\) is finite by thermal convergence, \(E>E_0>0\), and the moment assumptions. Tonelli on \((0,\eta)\), followed by this finite complementary contribution, proves

\[
\sum_{\substack{J_\alpha=0\\\Delta_\alpha-a>E_0}}
d_\alpha\,\sigma k_\psi(\Delta_\alpha-a)=+\infty.
\]

Thus any nonzero real exact annihilator in this moment class with a convergent scalar kernel series must have both positive and negative weight on sets of positive measure arbitrarily close to zero. This is a necessary condition, not a construction of such an annihilator.

For the explicit [theta kernel](theta-functional-route.md#primary-kernel-and-the-old-radius-derivative), \(\sigma=-1\), and the divergence is visible directly. Its weight satisfies

\[
\psi(y)\sim-\pi^3y^{-3}e^{-\pi/y}
\quad(y\downarrow0),
\]

and \(k(E)<0\) for \(E>E_*\), where \(E_*\) is the zero specified in that note. Choose \(E_0>E_*>0\) and remove the finitely many scalar primaries with \(\Delta-a\leq E_0\). Local finiteness makes this a finite subtraction, which is again \(O(\sqrt y)\) at zero. The remaining scalar mode \(P_{\mathrm{tail}}\) has the same leading cusp asymptotic as \(P_0\).

For sufficiently small fixed \(\eta>0\), \(-\psi(y)>0\) on \((0,\eta)\), and

\[
\frac{[-\psi(y)]P_{\mathrm{tail}}(y)}{y^2}
\sim\frac{\pi^3}{\sqrt{2a}}y^{-4}
e^{(2\pi a-\pi)/y}.
\tag{35}
\]

Its integral diverges for \(a\geq1/2\), including equality. The aggregate absolute integral on \(y\geq\eta\) is finite: thermal convergence and \(E>E_0>0\) bound the primary sum by its value at \(\eta\) times \(e^{-2\pi E_0(y-\eta)}\), while the theta weight decays exponentially at infinity. Tonelli on \((0,\eta)\), followed by this finite complementary contribution, proves

\[
\boxed{\sum_{\substack{J_\alpha=0\\\Delta_\alpha-a>E_0}}
d_\alpha[-k(\Delta_\alpha-a)]=+\infty.}
\tag{36}
\]

No primary gap above \(a\) is needed for this tail assertion; the finitely many omitted kernels need not be assigned values. For a hypothetical violating spectrum, all its primary energies are eventually positive as well.

For any of the divergent nonnegative tails just proved, there is no finite order-preserving extension of finite summation whose domain contains that summand sequence and its finite truncations: its value would have to dominate every partial sum. In particular, no positive linear extension on that domain repairs the divergence. A prescription defined only on complete modular spectra might omit those truncations from its domain; these tail results do not by themselves rule out such a prescription, but it cannot then be justified by this termwise positivity argument.

## Verification

The lead derived the weighted Möbius estimates and damped inversion. An independent reviewer checked the measurable representative, absolute Mellin and Bessel domains, quotient growth, contour damping, approximate identity and equality through the origin. The scalar cusp asymptotic and weighted-action equivalence received a separate derivation and review.

The critical uncertainty theorem was inspected in its primary PDF by the lead and source investigator. Two independent checks verified \(L^2\) membership, the product majorant and the exact \(N=d=4\) application. The direct theorem avoids an unnecessary Gaussian smoothing and polynomial-Hardy argument. The result is a restriction on ordinary exact scalar elimination, with the full Conjecture C objective still unresolved.

The hot-end extension received an independent check of the measurable-to-Schwartz implication, both Möbius inversions, exceptional sets, \(G(3)=0\), Fourier projection, Abel constants, weighted estimates (26) and (30), and the critical uncertainty transfer. The primary theorem was reread at the linked v1. A separate investigator checked the nonvacuum subtraction, the distinction between (34) and the series of kernels, theta divergence including \(c=7\), and the domain requirement for an order-preserving extension. Both reviewers checked the fixed-sign hot-weight corollary and its eventual kernel sign. No numerical experiment is used.
