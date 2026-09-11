# Spin coupling through angular positivity and exact orbit evaluation

Date: 11 September 2026. Scope: the complete torus spectrum in the [authoritative statement](../input/statement.md), with no parity assumption. This note tests angular filters, Toeplitz quadratic forms, and the exact mixed generating family from [the linear-order investigation](linear-order-route.md).

Three precise restrictions result. An angular filter that is nonnegative both in angle and in Fourier coefficient retains the leading exponential mass of the scalar sector. More flexible Toeplitz filters can remove that sector, but a first-order energy test on the positive \(S\)-vacuum orbit still obeys an exact lower bound in every spin. Finally, one resummed mixed generator together with one lower thermal evaluation pair has a fixed-parameter asymptotic gap coefficient at least \(1/3\).

These are restrictions on specified positive-filter and evaluation architectures. They are not a general obstruction to spin-dependent functionals, and they provide no proof or counterexample for Conjecture C. No numerical search is used.

## Angular filter and its distinction from a Toeplitz test

Set \(a=(c-1)/12\), and write

\[
M_J(y)=\sum_{j:J_j=J}d_j e^{-2\pi y\Delta_j},
\qquad
M(y)=\sum_{J\in\mathbb Z}M_J(y).
\tag{1}
\]

These are nonvacuum primary masses. All sums converge absolutely for \(y>0\).

Let \(K\) be a real, nonnegative, integrable function on the unit circle. Normalize \(\widehat K(0)=\int_0^1K(x)\,dx=1\), and impose the additional condition \(\widehat K(J)\geq0\) for every integer \(J\). Positivity in angle gives \(|\widehat K(J)|\leq1\), so

\[
0\leq\widehat K(J)\leq1,\qquad
M_0(y)\leq
\mathcal M_K(y):=\sum_J\widehat K(J)M_J(y)
\leq M(y).
\tag{2}
\]

This is exact. The filter may depend on \(c\), and no finite-bandwidth assumption is necessary. Absolute Fubini against \(K\) identifies the sum with the corresponding angular average.

For a hypothetical sequence with gap at least \((1/12+\varepsilon)c\), the reviewed [angular asymptotic](angular-integral-route.md) gives, for every fixed \(0<y<\sqrt3/2\),

\[
\frac{M_0(y)}{M(y)}
=\frac{y^{3/2}}{\sqrt{2a}}[1+o(1)].
\tag{3}
\]

Consequently, uniformly over all filters satisfying the hypotheses above,

\[
\frac1c\log\frac{\mathcal M_K(y)}{M(y)}\longrightarrow0.
\tag{4}
\]

Thus this form of angular averaging cannot improve a leading exponential mass estimate. Equation (4) does not exclude finer information in the average or combinations with signed height weights.

The two positivity conditions on \(K\) matter. For arbitrary angular points \(x_\ell\) and complex numbers \(z_\ell\), spectral positivity gives the distinct Toeplitz quadratic test

\[
\sum_{\ell,m}z_\ell\overline{z_m}
\sum_jd_j e^{-2\pi y\Delta_j}
e^{2\pi iJ_j(x_\ell-x_m)}
=\sum_J Q(J)M_J(y)\geq0,
\qquad
Q(J)=\left|\sum_\ell z_\ell e^{2\pi iJx_\ell}\right|^2.
\tag{5}
\]

Here \(Q\) is nonnegative and bounded, but the angular measure realizing (5) can have signed coefficients. For example, \(Q(J)=|1-e^{2\pi iJ/q}|^2\) removes the scalar sector. For an integer \(q\geq4\), the choice

\[
Q(J)=|P(e^{2\pi iJ/q})|^2,\qquad
P(z)=(z-1)(z-e^{2\pi i/q})(z-e^{-2\pi i/q})
\tag{6}
\]

removes \(J=0,\pm1\), including every spin in the vacuum numerator, while retaining some other integer spins. It is a finite test of the form (5). The sandwich (2) does not apply to it.

The next calculation tests whether this genuine escape from scalar retention helps a first-order energy functional.

## A positive vacuum orbit in every spin

Assume \(a>2\), which suffices for the large-\(c\) question. Let \(E=\Delta-a\), and for \(t>0\) define

\[
D_a(t)=\cosh(2\pi\sqrt{at})-\cosh(2\pi\sqrt{(a-2)t}),
\qquad
w_a(t)=\frac{D_a(t)}{\sqrt t}.
\tag{7}
\]

The Gaussian integral gives the exact Laplace identity

\[
\int_0^\infty w_a(t)e^{-\pi zt}\,dt
=z^{-1/2}
\left(e^{\pi a/z}-e^{\pi(a-2)/z}\right),
\qquad \operatorname{Re}z>0,
\tag{8}
\]

with the square root analytic in the right half-plane. One may first prove it for positive real \(z\) by substituting \(t=u^2\), then continue analytically.

The reduced vacuum is

\[
V(\tau)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi i\tau}|^2,
\qquad \tau=x+iy.
\]

Use \(t_\pm=E\pm J\) and \(dE\,dJ=\tfrac12dt_+dt_-\). Applying (8) at \(z=y\mp ix\) yields

\[
\frac{V(-1/\tau)}{\sqrt y}
=\int_{\mathbb R}\int_{|J|}^\infty
\rho_a(E,J)e^{-2\pi yE}e^{2\pi ixJ}\,dE\,dJ,
\qquad
\boxed{\rho_a(E,J)=2w_a(E+J)w_a(E-J)>0.}
\tag{9}
\]

This is an ordinary, absolutely convergent integral. Its shifted energies satisfy \(E>|J|\). It is the exact continuous density of this single \(S\)-transformed vacuum, including the vacuum null subtraction.

To retain integer spin, periodize this one image:

\[
P_1(\tau)=\sum_{n\in\mathbb Z}V\!\left(-\frac1{\tau+n}\right).
\tag{10}
\]

At fixed height, the summand is \(O(|n|^{-3})\): the square-root height contributes \(O(|n|^{-1})\), and the vacuum null factor contributes \(O(|n|^{-2})\). The sum therefore converges normally on compact subsets of the upper half-plane. Integrating its Fourier coefficient over one period unfolds to the ordinary real-line Fourier transform in (9). Thus

\[
\frac{P_1(x+iy)}{\sqrt y}
=\sum_{J\in\mathbb Z}e^{2\pi ixJ}
\int_{|J|}^\infty\rho_a(E,J)e^{-2\pi yE}\,dE.
\tag{11}
\]

The Fourier coefficients in (11) are positive. Their absolute convergence can also be checked from the density bound below. In particular, this orbit passes every Toeplitz positivity test (5) at every positive height. The function \(P_1\) is \(T\)-invariant; it is only one part of a modular completion and is not asserted to be \(S\)-invariant or an eligible spectrum.

### Exact canonical energy inequality

Put

\[
b=\pi(\sqrt a+\sqrt{a-2}),\qquad
d=\pi(\sqrt a-\sqrt{a-2}),\qquad
\nu_a=\frac{b^2}{4\pi^2}
=\frac{(\sqrt a+\sqrt{a-2})^2}{4}.
\tag{12}
\]

Factoring the difference of coshes gives

\[
w_a(t)=\frac{2\sinh(b\sqrt t)\sinh(d\sqrt t)}{\sqrt t}.
\]

For positive \(u\), \(u\coth u\geq1\) and \(\coth u\geq1\). Hence

\[
\begin{aligned}
\partial_t\log w_a(t)
&=\frac{b\sqrt t\coth(b\sqrt t)
+d\sqrt t\coth(d\sqrt t)-1}{2t}\\
&\geq\frac{b}{2\sqrt t},
\end{aligned}
\]

and convexity of \(t^{-1/2}\) gives

\[
\boxed{
\partial_E\log\rho_a(E,J)
\geq\frac b2
\left((E+J)^{-1/2}+(E-J)^{-1/2}\right)
\geq\frac b{\sqrt E}.
}
\tag{13}
\]

Fix a real spin \(J\), and normalize \(\rho_a(E,J)e^{-2\pi yE}\,dE\) to a probability measure on \(E>|J|\). At its lower endpoint, the density vanishes as a square root when \(J\ne0\), and linearly when \(J=0\). Its derivative is integrable there. At infinity all boundary terms vanish exponentially. Integration by parts and then Jensen's inequality therefore give

\[
2\pi y
=\left\langle\partial_E\log\rho_a\right\rangle_{J,y}
\geq b\left\langle E^{-1/2}\right\rangle_{J,y}
\geq \frac b{\sqrt{\langle E\rangle_{J,y}}}.
\]

Thus the following bound holds in every real spin, and in particular every integer spin:

\[
\boxed{\langle E\rangle_{J,y}\geq\frac{\nu_a}{y^2}.}
\tag{14}
\]

This is an exact inequality, with

\[
\nu_a=a-1-\frac1{4a}+O(a^{-2}).
\tag{15}
\]

Let \(Q(J)\geq0\) be any energy-independent spin filter for which the filtered mass and first moment are finite. If it is nonzero on some integer spin, the filtered mean is a positive weighted average of the means in (14); it obeys the same lower bound. A filter vanishing on every integer spin has zero action.

Every finite Toeplitz quadratic qualifies. Indeed, integrating the derivative of the cosh difference with respect to its parameter yields

\[
w_a(t)\leq4\pi^2\sqrt t\,e^{2\pi\sqrt{at}},
\qquad
\rho_a(E,J)\leq32\pi^4E\,e^{4\pi\sqrt{aE}}.
\tag{16}
\]

There are at most \(2E+1\) allowed integer spins at energy \(E\), so every bounded \(Q\) has finite mass and all polynomial energy moments at every \(y>0\).

### Consequence for a first-order gap action

If the proposed shifted gap is \(E_0>0\), the primary kernel \((E_0-E)Q(J)\) is nonpositive throughout \(E\geq E_0\). Its action on the orbit (11) satisfies

\[
\boxed{
\sum_{J\in\mathbb Z}Q(J)
\int_{|J|}^\infty(E_0-E)\rho_a(E,J)e^{-2\pi yE}\,dE
\leq0
\quad\text{if }E_0\leq\nu_a/y^2.
}
\tag{17}
\]

For every fixed \(0<\varepsilon<1/12\), \(E_0=\varepsilon c+O(1)\) satisfies this condition at all \(y\leq1\) once \(c\) is sufficiently large. Thus removing scalar or vacuum spins through a nonnegative filter does not produce a positive low-energy signal from this orbit in that height range.

This statement extends the first-order test to arbitrary nonnegative spin filters, including filters depending on \(c\); it does not bound a general energy-dependent filter, a growing-order energy polynomial, or the action of the complete modular remainder. It also does not extend the scalar variational ceiling to a general mixed functional.

## The resummed mixed generator is an exact orbit evaluation

The projected family in [linear-order-route.md](linear-order-route.md#a-genuinely-mixed-generating-family) uses

\[
r=\frac{\sqrt3}{2},\qquad \beta=2\pi r,\qquad
X=\beta(E+J),\quad Y=\beta(E-J),
\]

and \(R_n(E,J)\) is the sum of \(L_p^{(-1/2)}(X)L_q^{(-1/2)}(Y)\) with \(p+q=n\) and \(p-q\not\equiv0\pmod3\). Restore the primary prefactor and take a real \(-1<z<1\). Define

\[
\begin{aligned}
y_1&=r\frac{1+z}{1-z},&
y_2&=r\frac{1-z^2}{1+z+z^2},\\
x_\pm&=-\frac12\pm\frac{3z}{2(1+z+z^2)},&
\mathcal K_{x,y}(E,J)&=\sqrt y\,e^{-2\pi yE}e^{2\pi ixJ}.
\end{aligned}
\tag{18}
\]

The exact generating identity simplifies to

\[
\boxed{
(-1)^J\sqrt r\,e^{-\beta E}\sum_{n\geq0}R_n(E,J)z^n
=\frac{2}{3\sqrt{1-z^2}}
\left[
\mathcal K_{-1/2,y_1}
-\frac12\mathcal K_{x_+,y_2}
-\frac12\mathcal K_{x_-,y_2}
\right].
}
\tag{19}
\]

The three points are \(\tau,ST\tau,(ST)^2\tau\), with \(\tau=-1/2+iy_1\), modulo period one. Equation (19) is consequently a genuine finite evaluation functional annihilating every modular partition function. Defining it by the right side requires no exchange of an infinite derivative sum with a spectral sum: each positive-height evaluation converges under the torus hypotheses.

This identity identifies what the geometric-series resummation does. It does not imply that truncating its series gives a positive polynomial certificate.

For \(z<0\), \(y_1<y_2\), and the slow primary term retains \((-1)^J\). For \(z>0\), \(y_2<y_1\), and the slow term has a nonconstant cosine of integer spin. In particular, the orientation with positive dominant vacuum action has negative large-\(E\) action already at spin zero. A single resummed generator is therefore insufficient for an all-primary-positive, vacuum-positive certificate.

### One additional thermal evaluation

Fix \(z\ne0\), independent of \(c\), and write

\[
m=\min(y_1,y_2),\qquad M=\max(y_1,y_2).
\]

Fix a thermal height \(0<y<m\), also independent of \(c\), and add

\[
H_y(E)=\sqrt y\,e^{-2\pi yE}
-y^{-1/2}e^{-2\pi E/y}.
\tag{20}
\]

Allow arbitrary real coefficients depending on \(c\) for \(H_y\) and the orbit functional. Orient the latter so its dominant vacuum action is positive. Suppose their combination is nonnegative on every primary with \(\Delta\geq g(c)\), every integer spin \(|J|<\Delta\), and strictly positive on the exact vacuum.

The coefficient \(A\) of \(H_y\) must be positive: it is the slowest exponential at large \(E\), and a zero coefficient leaves the adverse spin-zero action of the positive-vacuum orbit orientation. The orbit coefficient \(B\) must also be positive for sufficiently large \(c\), because the thermal vacuum action is negative while the chosen orbit vacuum action is positive.

Choose any test threshold \(\widetilde g(c)\geq g(c)\) with \(t=\widetilde g(c)-a\to\infty\). At spin zero and \(E=t\), positivity gives

\[
\frac BA\leq C_{z,y}\,e^{2\pi(m-y)t}.
\tag{21}
\]

Indeed, the orbit's slow term is a fixed negative multiple of \(\sqrt m\,e^{-2\pi mE}\), and its other term has height \(M>m\). On the vacuum, all exact null factors at the fixed evaluation points are positive constants. Its positive orbit term has exponential rate \(2\pi aM\), while the negative thermal term has rate \(2\pi a/y\). Therefore strict positive vacuum action requires

\[
\frac BA\geq c_{z,y}\,e^{2\pi a(1/y-M)}
\tag{22}
\]

for sufficiently large \(c\). Both constants are positive and independent of the functional coefficients.

If the proposed gap is at most \(\gamma c+O(1)\), for a fixed \(\gamma>1/12\), testing that dimension in (21) and combining it with (22) yields

\[
\gamma\geq\frac1{12}
+\frac{1/y-M}{12(m-y)}.
\tag{23}
\]

This uses an allowed scalar primary as a positivity test, rather than a parity argument or an assumption about scalar states in a physical spectrum.

To optimize (23), put \(Y=y_1\). Directly from (18),

\[
y_2=\frac{Y}{Y^2+1/4},
\qquad
mM=\frac{Y^2}{Y^2+1/4}<1.
\]

The best anchor is \(y=m/(1+\sqrt{1-mM})\), giving

\[
\gamma\geq\frac1{12}
+\frac{(1+\sqrt{1-mM})^2}{12m^2}.
\tag{24}
\]

Let \(u=\sqrt{Y^2+1/4}\). The last ratio, before division by \(12\), equals

\[
\frac{(1+\sqrt{1-mM})^2}{m^2}
=
\begin{cases}
\displaystyle\frac{u+1/2}{u^2(u-1/2)},&1/2<u\leq1,\\[6pt]
\displaystyle\frac{u^2(u+1/2)}{u-1/2},&u\geq1.
\end{cases}
\tag{25}
\]

The first expression decreases to \(3\); the second increases from \(3\). Thus every fixed-parameter architecture above satisfies

\[
\boxed{\gamma\geq\frac13.}
\tag{26}
\]

The infimum is approached as \(z\to0\), \(y\to1/\sqrt3\). After the vanishing orbit difference is rescaled, this recovers the previously studied first elliptic derivative.

The bounds here are for fixed parameters, or uniformly on compact parameter sets where the relevant differences and height separations stay nonzero. Arbitrary \(c\)-dependent approaches to \(z=0,\pm1\), or to a degenerate thermal anchor, require separate control of the prefactors in (21)–(22). Multiple orbit generators and integral mixtures are also outside this argument.

## Consequence for the next attempt

The natural positive angular averages, first-order Toeplitz energy tests, and one exact resummed mixed generator have now been tested at the level of their full spin kernels. None supplies an exclusion for every fixed positive margin above \(1/12\).

The results specify what an additional attempt must use. A positive angular average needs more than its leading mass rate. A Toeplitz construction needs energy dependence beyond the first-order action on one positive vacuum orbit, or information coupling that orbit to the rest of the modular function. The projected generating route needs interacting orbit evaluations or a separately controlled parameter limit. Signed angular measures are allowed by spectral positivity through (5), so they should not be discarded merely because pointwise nonnegative angular weights obey (2).

These are remaining possibilities, not positive certificates. In particular, no estimate on the unknown full modular remainder has been inferred from positivity of the orbit (11).

## Verification

An independent calculation checked the ordinary Laplace normalization of (9), the density's endpoint behavior, both logarithmic-derivative inequalities, integration by parts, the Jensen step and the summability of bounded Toeplitz filters. A separate independent calculation identified (19) with the exact \(ST\) orbit, derived (21)–(24), and checked both branches of (25) and their parameter scope.

The proofs use ordinary convergent character and Gaussian integrals. No sampled positivity condition, uncontrolled spectral limit, or finite-spin cutoff substitutes for the full-domain statements.
