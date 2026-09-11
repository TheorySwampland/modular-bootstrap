# Exact modular norm for finite angular bandwidth

Date: 11 September 2026. Scope: ordinary compact-height weights acting on the full modular \(L^2\) space. This extends the scalar Gram calculation in [the variational note](scalar-variational-route.md), where only the constant and Eisenstein spectrum is seen. Nonzero angular modes also couple to cusp forms, so the full norm is used here.

Three conclusions hold. Every fixed finite angular bandwidth gives an injective, coercive periodization operator on a fixed height interval. Its Gram operator is the identity plus an explicit compact matrix of Kloosterman kernels. If the interval reaches below height one, the coercivity constants tend to zero at least exponentially as the bandwidth grows. Above height one the operator is isometric at every bandwidth.

The last conclusion is an upper bound on the least Rayleigh quotient; no matching decay rate is proved. These are operator statements, not a proof or counterexample for Conjecture C.

## Seed and modular periodization

Write \(\Gamma=\operatorname{PSL}_2(\mathbb Z)\), let \(\Gamma_\infty\) be its translation subgroup, and fix

\[
I=[Y,U],\qquad 0<Y<U<\infty.
\]

For a translation-periodic seed \(f\) supported in \(I\), put

\[
\|f\|_{\mathrm{seed}}^2
=\int_Y^U\int_0^1|f(x,y)|^2\,dx\,\frac{dy}{y^2},
\qquad
\mathcal Pf(\tau)
=\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}f(\gamma\tau).
\tag{1}
\]

Initially a bounded measurable seed is sufficient. On the standard fundamental domain, a contributing nonidentity bottom row \((q,d)\), \(q\geq1\), satisfies

\[
\operatorname{Im}(\gamma\tau)
=\frac{y}{(qx+d)^2+q^2y^2}\geq Y.
\tag{2}
\]

Consequently \(y\leq1/Y\), \(q^2\leq1/(Yy)\), and \(|qx+d|^2\leq y/Y\). The identity can contribute only at \(y\leq U\). Since \(y\geq\sqrt3/2\) on this fundamental domain, the number of terms is uniformly bounded by a constant \(B_I<\infty\), and the result is supported below \(\max(U,1/Y)\).

Cauchy–Schwarz for this finite sum, followed by unfolding, gives

\[
\|\mathcal Pf\|_{L^2(\Gamma\backslash\mathbb H)}^2
\leq B_I\|f\|_{\mathrm{seed}}^2.
\tag{3}
\]

Thus \(\mathcal P\) extends to the whole seed \(L^2\) space. This upper bound is independent of any angular bandwidth. It also justifies the ordinary \(L^2\) unfolding identity

\[
\langle R,\mathcal Pf\rangle_{\Gamma\backslash\mathbb H}
=\int_I\int_0^1 R(x+iy)\overline{f(x,y)}\,dx\,\frac{dy}{y^2}
\tag{4}
\]

for modular \(R\in L^2\). The exact norm of this functional on the full modular space is \(\|\mathcal Pf\|_2\).

For an integer \(N\geq0\), restrict to

\[
f(x,y)=\sum_{|m|\leq N}f_m(y)e^{2\pi imx},
\qquad
\lambda_N(I)
=\inf_{f\ne0}
\frac{\|\mathcal Pf\|_2^2}{\|f\|_{\mathrm{seed}}^2}.
\tag{5}
\]

The coefficients \(f_m\) may be arbitrary measurable \(L^2(I,dy/y^2)\) functions. In particular, no smoothness in height is assumed.

## Injectivity from the extreme support height

Suppose \(\mathcal Pf=0\) almost everywhere for a finite-band seed. If \(f\ne0\), let \(a<b\) be the essential infimum and supremum of the combined height support of its coefficients. Both lie in \(I\). Equality \(a=b\) would support an \(L^2\) function on a null set and is impossible.

The vanishing of \(\mathcal Pf\) lifts from the quotient to almost every point of \(\mathbb H\). Modular transformations preserve the measure class. At almost every fixed height, \(f(x,y)\) is a trigonometric polynomial; vanishing on any open angular interval forces it to vanish identically.

There are three cases.

* If \(ab>1\), choose \(y<b\) sufficiently close to \(b\) that \(1/y<a\). Every nonidentity image has height at most \(1/y<a\). Hence \(\mathcal Pf(x+iy)=f(x,y)\) on the entire angular period. This kills a whole strip at the upper edge, contradicting the definition of \(b\).
* If \(ab=1\), then \(b>1\). For \(y<b\) near \(b\), rows with \(q\geq2\) have height at most \(1/(4y)<a\). A row with \(q=1\) can reach height \(a\) only when

    \[
    \operatorname{dist}(x,\mathbb Z)^2\leq y(b-y).
    \tag{6}
    \]

    A fixed open angular interval outside these shrinking neighborhoods therefore sees only the identity seed. Trigonometric-polynomial uniqueness again kills a whole upper strip.
* If \(ab<1\), examine \(\tau_*=i/a\). Its identity height is greater than \(b\). The \(S\) image has height \(a\), while all other images are strictly below \(a\): rows with \(q\geq2\) have height at most \(a/4\), and rows \((1,d)\), \(d\ne0\), have height at most \(a/(1+a^2)\). These strict separations persist on a neighborhood; the estimates are uniform over the omitted rows. After pulling back by \(S\), there is a rectangle \(|x'|<\delta\), \(a<y'<a+\delta\) in which

    \[
    \mathcal Pf(S\tau')=f(\tau').
    \tag{7}
    \]

    Fubini and angular uniqueness kill a whole lower strip, contradicting the definition of \(a\).

Every case is impossible. Therefore

\[
\boxed{\mathcal Pf=0,\quad \operatorname{bandwidth}(f)<\infty
\quad\Longrightarrow\quad f=0\ \text{almost everywhere}.}
\tag{8}
\]

The argument uses the combined essential height support; the different Fourier coefficients need not have the same support. It does not apply to arbitrary smooth angular functions or to point-supported angular distributions.

## The compact Gram correction

Set \(g_m(y)=f_m(y)/y\). Then \(\|f\|_{\mathrm{seed}}^2=\sum_m\|g_m\|_{L^2(I,dy)}^2\). Unfolding one copy of (1) gives

\[
\boxed{\|\mathcal Pf\|_2^2
=\langle g,(\operatorname{Id}+K_{N,I})g\rangle.}
\tag{9}
\]

The matrix kernel, with output index \(n\) and input index \(m\), is

\[
\begin{aligned}
K_{nm}(y,v)
={}&\sum_{1\leq q\leq1/Y}
\frac{S(m,n;q)\,\mathbf1_{\{q^2yv<1\}}}
{q\sqrt{yv}\sqrt{1-q^2yv}}\\
&{}\times\cos\left[
\frac{2\pi}{q}\sqrt{1-q^2yv}
\left(n\sqrt{\frac yv}+m\sqrt{\frac vy}\right)
\right],
\end{aligned}
\tag{10}
\]

where

\[
S(m,n;q)
=\sum_{\substack{d\bmod q\\(d,q)=1}}
\exp\left(\frac{2\pi i}{q}(m d^{-1}+nd)\right).
\tag{11}
\]

For \(q=1\) this sum is one. The sum is real by \(d\mapsto-d\), symmetric in \(m,n\) by inversion, and bounded in absolute value by the Euler totient \(\varphi_{\mathrm E}(q)\). Formula (10) thus has the required Hermitian symmetry. At \(m=n=0\), it is exactly the scalar kernel in the earlier variational note.

For completeness, write a primitive bottom row as \((q,d)\), split \(d\) into its residue modulo \(q\), and put \(z=x+d/q\). If \(\alpha d\equiv1\pmod q\), then

\[
\operatorname{Re}(\gamma\tau)=\frac\alpha q-\frac{zv}{y},
\qquad
v=\frac{y}{q^2(z^2+y^2)}.
\]

The Fourier phase is \(e^{2\pi i(m\alpha+nd)/q}e^{-2\pi iz(n+mv/y)}\). Summing residues gives (11). The two inverse branches are

\[
z=\pm\frac1q\sqrt{\frac yv}\sqrt{1-q^2yv}.
\]

Adding their Jacobians produces the cosine and the factor in (10). The two factors \(f/y\) supply its symmetric normalization. Only \(q\leq1/Y\) can meet \(y,v\in I\); boundary equalities have measure zero.

Each summand is dominated in absolute value by

\[
\frac{\varphi_{\mathrm E}(q)\,\mathbf1_{\{q^2yv<1\}}}
{q\sqrt{yv}\sqrt{1-q^2yv}}.
\tag{12}
\]

On the thin strip \(0<1-q^2yv<\delta\leq1/2\), its row and column integrals are at most

\[
\frac{2\sqrt2\,\varphi_{\mathrm E}(q)}{q^2Y}\sqrt\delta.
\tag{13}
\]

Schur's bound makes that part small in operator norm. Off the strip the kernel is bounded on a compact square and hence Hilbert–Schmidt. The finite matrix \(K_{N,I}\) is therefore compact and selfadjoint.

Equation (9), not pointwise kernel positivity, makes \(\operatorname{Id}+K_{N,I}\) nonnegative. Equation (8) removes its kernel. Compactness then excludes zero as a spectral accumulation point and proves

\[
\boxed{0<\lambda_N(I)\leq B_I\qquad\text{for each fixed }N,I.}
\tag{14}
\]

If \(Y\geq1\), the correction (10) is zero almost everywhere, so

\[
\boxed{\lambda_N(I)=1\quad(Y\geq1).}
\tag{15}
\]

In fact the isometry in this last case holds on the entire seed space, by density of finite Fourier sums and (3).

## Exponentially small Rayleigh quotient at growing bandwidth

Suppose now \(Y<1\). Choose

\[
y_0\in(Y,\min(U,1)),\qquad
x_0=\sqrt{1-y_0^2},\qquad 2x_0\notin\mathbb Z.
\tag{16}
\]

The excluded choices are discrete, so this is always possible. The point \(\tau_0=x_0+iy_0\) lies on the unit circle, and \(S\tau_0=-x_0+iy_0\) is distinct from it modulo translation.

Define the proper, nonnegative potential

\[
Q(x,y)=(x-x_0)^2+\frac{(y-y_0)^2}{y},
\qquad \phi_n(\tau)=e^{-nQ(\tau)},\quad n\geq1.
\tag{17}
\]

It has the unique zero \(\tau_0\), and its sublevel sets are compact in \(\mathbb H\). Consider the periodic coboundary

\[
f_n(\tau)
=\sum_{k\in\mathbb Z}
\left[\phi_n(T^k\tau)-\phi_n(ST^k\tau)\right].
\tag{18}
\]

This exact kernel element is neither height compact nor a finite angular polynomial. The following estimates produce a finite-band compact-height approximation.

### Absolute convergence and exact cancellation

The full group sum

\[
\Phi(\tau)=\sum_{\gamma\in\Gamma}\phi_1(\gamma\tau)
\tag{19}
\]

converges normally and belongs to \(L^2(\Gamma\backslash\mathbb H)\). To see this, first sum left translations at height \(v\); the horizontal Gaussian sum is uniformly bounded, leaving a constant times

\[
\exp[-v-y_0^2/v].
\]

For nonidentity bottom rows on the fundamental domain this is at most a constant times

\[
\exp\left[-y_0^2\frac{(qx+d)^2+q^2y^2}{y}\right].
\]

Summing \(d\) gives at most \(C\sqrt y\), and summing \(q\geq1\) gives exponential decay. Retaining the first height term for the identity yields, uniformly in the cusp,

\[
\Phi(x+iy)\leq C\left(e^{-y}+\sqrt y\,e^{-y_0^2y}\right).
\tag{20}
\]

The same Gaussian estimates give uniform convergence on compact sets. Since \(\phi_n\leq\phi_1\), all group rearrangements in (18) are absolute. Left multiplication by \(S\) permutes the group, so

\[
\mathcal Pf_n=0.
\tag{21}
\]

### Removing the height tail

Both \(Q(T^k\tau)\) and \(Q(ST^k\tau)\) have a uniform positive lower bound \(\delta\) when \(y\notin I\). For the first this follows from its vertical term. For the second, use properness of \(Q\circ S\): its unique zero also has height \(y_0\), strictly inside \(I\); translation does not change height.

Consequently, after taking absolute values and periodizing,

\[
\left|\mathcal P\bigl((1-\mathbf1_I)f_n\bigr)\right|
\leq2e^{-\delta(n-1)}\Phi.
\]

Combining this with (21) gives

\[
\|\mathcal P(\mathbf1_I f_n)\|_2
\leq C e^{-\delta(n-1)}.
\tag{22}
\]

No cancellation estimate for a conditionally convergent orbit sum is used.

### Removing the angular tail

For real \(y\in I\), horizontally complexify (17) and the following rational expression:

\[
Q_S(z,y)
=\left(-\frac{z}{z^2+y^2}-x_0\right)^2
+\frac{y}{z^2+y^2}-2y_0
+\frac{y_0^2(z^2+y^2)}{y}.
\tag{23}
\]

On the real axis this is \(Q(S(x+iy))\). This formula defines the complex extension; it does not take an imaginary-part operation at a complex-shifted argument.

The poles \(z=\pm iy\) stay outside a fixed strip \(|\operatorname{Im}z|\leq\sigma_0<Y/2\). The second horizontal derivatives of \(Q\) and \(Q_S\) are uniformly bounded there, for all real parts and \(y\in I\). Their first derivatives are real on the real axis. Thus, for \(|\eta|\leq\sigma_0\),

\[
\operatorname{Re}Q_S(x+i\eta,y)\geq Q_S(x,y)-C_I\eta^2,
\tag{24}
\]

and the same estimate holds for \(Q\). The real periodic sums of \(e^{-Q}\) and \(e^{-Q_S}\) are uniformly bounded on the compact cylinder. Hence the analytic continuation of (18) obeys

\[
|f_n(x+i\eta,y)|\leq C_I e^{C_In\eta^2}.
\tag{25}
\]

If \(a_{m,n}(y)\) are its Fourier coefficients, shifting the contour gives

\[
|a_{m,n}(y)|
\leq C_Ie^{C_In\sigma^2-2\pi\sigma|m|}.
\tag{26}
\]

Choose one sufficiently small fixed \(\sigma>0\) so that \(C_I\sigma^2<\pi\sigma\). If \(\Pi_n\) retains modes \(|m|\leq n\), summing the squared tail proves

\[
\|\mathbf1_I(f_n-\Pi_n f_n)\|_{\mathrm{seed}}
\leq C e^{-\pi\sigma n}.
\tag{27}
\]

### The seed norm survives

In a rectangle of side proportional to \(n^{-1/2}\) centered at \(\tau_0\), the \(k=0\) positive packet in (18) is bounded below by a positive constant. Every negative packet has a uniformly positive potential on a fixed neighborhood: its centers are translates of \(S\tau_0\), distinct from \(\tau_0\) by (16). Their sum is exponentially small in \(n\). The other positive packets can only increase this lower bound.

The rectangle lies in \(I\) for large \(n\) and has hyperbolic area proportional to \(n^{-1}\). Therefore

\[
\|\mathbf1_I f_n\|_{\mathrm{seed}}\geq c_0n^{-1/2}.
\tag{28}
\]

Let \(F_n=\mathbf1_I\Pi_n f_n\). Equations (27)–(28) retain this lower bound for \(F_n\), while (3), (22), and (27) give

\[
\|\mathcal PF_n\|_2\leq C e^{-\kappa_0n}.
\]

Absorbing the polynomial factor from (28) into a smaller exponential rate proves

\[
\boxed{0<\lambda_N(I)\leq C_Ie^{-\kappa_I N}
\quad\text{for all sufficiently large }N,\quad Y<1.}
\tag{29}
\]

All constants depend only on the fixed interval and the chosen interior point. The construction can be real, since (18) is real on the real cylinder and symmetric Fourier truncation preserves reality.

## Consequence and remaining question

For each fixed \(N\), annihilating the entire modular \(L^2\) space with an ordinary finite-band, compact-height weight forces zero. Nevertheless, the comparison between its elementary seed norm and its exact modular functional norm can lose an exponential factor when \(N\) grows proportionally to \(c\), even with fixed height support below one.

Thus the fixed-interval scalar coercivity theorem cannot be extended with a bandwidth-independent lower constant. A spin-dependent certificate must track its actual modular norm or otherwise control this cancellation. Conversely, (29) does not show that the constructed weights have a favorable primary sign or a useful vacuum action. An almost vanishing modular functional alone is not a gap certificate.

The theorem concerns the full modular space, whereas a physical remainder obeys additional positivity and crossing information. Exploiting that information, or constructing a finite-band weight with the needed all-primary sign while controlling its exact norm, remains open.

## Verification

Independent review checked all three support cases, including the essential-support and almost-everywhere qualifications. A separate review checked the matrix Gram kernel, its unfolding normalization, compactness and fixed-band coercivity. The exponential construction was checked independently through absolute group convergence, the height-cutoff estimate, horizontal analytic continuation, the Fourier tail and the surviving seed norm.

No numerical eigenvalue extrapolation, finite-spin positivity sample or assumption of uniform coercivity enters these conclusions.
