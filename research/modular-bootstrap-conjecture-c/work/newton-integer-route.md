# Newton coefficient test for integer thermal spectra

Date: 12 September 2026. This note gives an exact infinite hierarchy for integer multiplicities and a sharp limitation on its finite initial segment. It supplements [the nonlinear thermal cuts](nonlinear-source-route.md) and [integer-transform-route.md](integer-transform-route.md). The dimension-only hierarchy characterizes integer dimension multiplicities; applying it separately at every integer spin characterizes the joint multiplicities. Neither hierarchy supplies modular crossing or resolves Conjecture C.

## Positive measure and generating function

Let \(\mu\) be a positive Borel measure on \((0,1]\), possibly of infinite total mass, with

\[
A=\int z\,d\mu(z)<\infty,
\qquad
S_n=\int z^n\,d\mu(z)\quad(n\geq1).
\tag{1}
\]

The physical substitution at one inverse temperature \(\beta>0\) and lower gap \(g>0\) is

\[
z=e^{-\beta(\Delta-g)},\qquad
d\mu(z)=\sum_\alpha d_\alpha\delta_{e^{-\beta(\Delta_\alpha-g)}}(dz),
\qquad
S_n=e^{n\beta g}\mathcal M(n\beta).
\tag{2}
\]

Positive real or continuous spectral weights are permitted for the comparison class. The assumed lower gap gives \(z\leq1\); finite thermal mass gives (1). Define

\[
\mathscr D_\mu(t)
=\exp\!\left(\int\log(1+tz)\,d\mu(z)\right)
=\exp\!\left(\sum_{n\geq1}\frac{(-1)^{n-1}}nS_nt^n\right)
=\sum_{k\geq0}e_k(\mu)t^k.
\tag{3}
\]

The logarithm is the branch real on \(t>-1\). Its integral is holomorphic on

\[
\Omega=\mathbb C\setminus(-\infty,-1].
\]

On every compact subset of \(\Omega\), \(|\log(1+tz)|\leq C z\), so infinite total mass causes no difficulty. The Taylor formula in (3) converges for \(|t|<1\). Differentiation gives the exact Newton recursion

\[
e_0=1,\qquad
k e_k=\sum_{n=1}^k(-1)^{n-1}S_n e_{k-n}.
\tag{4}
\]

For example \(e_1=S_1\), \(2e_2=S_1^2-S_2\), and \(6e_3=S_1^3-3S_1S_2+2S_3\). The order-\(k\) condition uses only the masses at \(\beta,2\beta,\ldots,k\beta\).

## Exact characterization

**Theorem.** Under (1), the following conditions are equivalent:

* Every coefficient \(e_k(\mu)\) is nonnegative.
* The germ \(\mathscr D_\mu\) extends to an entire function.
* The measure has the form

    \[
    \mu=\sum_j m_j\delta_{z_j},
    \qquad m_j\in\mathbb Z_{>0},\quad
    z_j\in(0,1],\quad
    \sum_jm_jz_j=A.
    \tag{5}
    \]

    The distinct atoms are locally finite away from zero.

The empty measure is allowed. For (5), normal convergence of the product gives

\[
\mathscr D_\mu(t)=\prod_j(1+z_jt)^{m_j}.
\tag{6}
\]

Every finite product has nonnegative coefficients, and local uniform convergence transfers that sign to every coefficient of the infinite product. This proves both forward implications from (5).

For the converse from coefficient positivity, suppose the Taylor radius were finite, \(R>0\). The function is analytic near the positive point \(R\) by its integral representation. Write its coefficients as \(e_k\geq0\). For every \(n\), monotone convergence as \(x\uparrow R\) gives

\[
\sum_{k\geq n}\binom{k}{n}e_kR^{k-n}
=\frac{\mathscr D_\mu^{(n)}(R)}{n!}.
\tag{7}
\]

Cauchy estimates on a fixed disc about \(R\) bound the right side by \(C\delta^{-n}\). For \(0<h<\delta\), expand \((R+h)^k\), apply Tonelli, and use (7):

\[
\sum_{k\geq0}e_k(R+h)^k
=\sum_{n\geq0}\frac{h^n}{n!}\mathscr D_\mu^{(n)}(R)
\leq\frac{C}{1-h/\delta}<\infty.
\tag{8}
\]

This contradicts the radius \(R\). Thus the function is entire. This is the positive-real singularity argument underlying Pringsheim's theorem.

It remains to show that an entire extension forces (5). Push \(\mu\) forward by \(\lambda=1/z\), obtaining a positive measure \(\nu\) on \([1,\infty)\) with \(\int\lambda^{-1}\,d\nu=A\). On \(\Omega\),

\[
\frac{\mathscr D_\mu'(t)}{\mathscr D_\mu(t)}
=\int\frac{d\nu(\lambda)}{t+\lambda}.
\tag{9}
\]

The entire function is nonzero on \(\Omega\) by (3). Its zeros therefore lie on the negative ray. Its logarithmic derivative is meromorphic, with a simple pole of positive integer residue \(m\) at each zero of order \(m\), and no other poles.

For completeness, the required inversion remains valid even though \(\nu\) may have infinite total mass. For \(\epsilon>0\),

\[
-\operatorname{Im}\frac{\mathscr D_\mu'(-x+i\epsilon)}
{\mathscr D_\mu(-x+i\epsilon)}
=\int\frac{\epsilon}{(\lambda-x)^2+\epsilon^2}\,d\nu(\lambda).
\tag{10}
\]

On every bounded \(x\)-interval, the part with large \(\lambda\) is bounded after integration by \(C\epsilon\int\lambda^{-2}\,d\nu\), which tends to zero. The remaining measure is finite, so the ordinary Poisson approximate identity applies. If a closed interval contains no pole and its endpoints are not atoms, integrating (10) and taking \(\epsilon\downarrow0\) shows that its \(\nu\)-mass is zero: the logarithmic derivative is analytic and real on that interval of the real axis.

At a pole \(-\lambda_0\) of residue \(m\), multiply (10) at \(x=\lambda_0\) by \(\epsilon\). Local dominated convergence, with the same integrable tail bound, gives

\[
\nu(\{\lambda_0\})
=\lim_{\epsilon\downarrow0}
\left[-\epsilon\,\operatorname{Im}
\frac{\mathscr D_\mu'(-\lambda_0+i\epsilon)}
{\mathscr D_\mu(-\lambda_0+i\epsilon)}\right]
=m.
\tag{11}
\]

Isolated zeros are finite on each compact interval. The intervals avoiding them exhaust their complement, so (11) accounts for all of \(\nu\), including a possible atom at \(\lambda=1\). This proves (5).

No atom at \(z=0\) is included in the theorem. If one instead starts from a finite weighted measure \(\rho=z\mu\) on the closed interval \([0,1]\) and defines \(\log(1+tz)/z=t\) at zero, a mass \(b\) there contributes \(e^{bt}\). That factor has nonnegative coefficients and need not represent finite-energy integer atoms. Excluding this endpoint is essential when using a compactified moment space.

## Sharp finite-order limitation

**Theorem.** For every positive measure satisfying (1),

\[
e_k(\mu)\geq\binom Ak\geq0
\qquad
\text{for every integer }0\leq k\leq A+1.
\tag{12}
\]

The coefficient range is optimal for each \(A>0\) among positive real-weight measures with that first moment.

To prove (12), set \(u=t/(1+t)\). Combine the logarithms pointwise before integration, so no separately divergent integral is introduced. Near the origin, exact rearrangement gives

\[
\mathscr D_\mu(t)=(1+t)^A H(u),
\qquad
H(u)=\exp\!\left(\sum_{n\geq2}c_nu^n\right),
\tag{13}
\]

where

\[
c_n=\frac1n\int\big[(1-z)-(1-z)^n\big]\,d\mu(z)\geq0.
\tag{14}
\]

The integral is finite because its integrand lies between zero and \((n-1)z\). Thus \(c_n\leq(n-1)A/n\), the series has radius at least one, and every coefficient \(h_m=[u^m]H(u)\) is nonnegative, with \(h_0=1\), \(h_1=0\). Extracting any fixed coefficient in (13) is a finite algebraic identity:

\[
e_k(\mu)=
\sum_{m=0}^k h_m\binom{A-m}{k-m}.
\tag{15}
\]

When \(k\leq A+1\), all generalized binomial coefficients on the right are nonnegative. For \(k-m\geq1\), their last factor is \(A-k+1\geq0\); for \(m=k\), the coefficient is one. The \(m=0\) term proves (12).

For noninteger \(A\), the real-weight measure \(A\delta_1\) gives \(\mathscr D_\mu=(1+t)^A\). Its first negative coefficient is at \(k=\lfloor A\rfloor+2\), immediately beyond the guaranteed range. If \(A\) is a positive integer, choose \(z_0\in(A/(A+1),1)\) and take \(\mu=(A/z_0)\delta_{z_0}\). Then \(A<A/z_0<A+1\), the first moment is still \(A\), and the first negative coefficient is at \(k=A+2\). The optimality examples are kinematic real-weight spectra, not modular spectra.

In particular, checking only \(e_k\geq0\) through any order at most \(\lfloor A\rfloor+1\) adds no restriction to positive real weights with first moment \(A\) and cap \(z\leq1\). This does not describe every nonlinear inequality using the same thermal coordinates. Other joint moment constraints can be stronger than the initial Newton signs.

There is also no upper bound on the first failing index that depends only on \(A>0\). For any prescribed finite \(N\), choose \(z_0\) sufficiently small that \(d=A/z_0>N\) is noninteger. The measure \(d\delta_{z_0}\) has first moment \(A\), and every coefficient through order \(N\) is positive, yet a later coefficient is negative. Even requiring an atom at the cap does not give such an upper bound when \(A>1\): use \(\mu=\delta_1+d\delta_{z_0}\), with \(dz_0=A-1\) and noninteger \(d>\max\{N,A-1\}\). Both factors of \((1+t)(1+z_0t)^d\) have nonnegative coefficients through order \(N\); the characterization theorem ensures a later failure. Thus the full hierarchy detects every noninteger measure in the stated class at some finite order, but this existence statement has no uniform cutoff from \(A\) alone.

## Thermal scale and spin

For a fixed violating gap \(g\geq(1/12+\varepsilon)c\), the [thermal law](thermal-control.md) at fixed \(\beta=2\pi y\), \(0<y<1\), gives

\[
\log\mathcal M(\beta)
=\frac{\pi c}{6}(1/y-y)+o(c).
\]

Consequently the first moment in (1) obeys

\[
\log A=\beta g+\log\mathcal M(\beta)
\geq c\left[\frac{\pi}{6y}+2\pi\varepsilon y\right]+o(c).
\tag{16}
\]

The same thermal law uses positive real weights and full crossing, without requiring integrality. Hence every such real-weight high-gap candidate automatically passes the dimension-only Newton coefficient tests through any subexponential order \(k(c)\), meaning \(\log k(c)=o(c)\). More quantitatively, every rate strictly below the right-side coefficient in (16) remains within the automatic range for large \(c\). This is an order barrier for the specific sign hierarchy (4), not a precision lower bound or an obstruction to every nonlinear integer method.

At fixed \(\beta\), the full infinite hierarchy nevertheless characterizes the integer dimension counting measure exactly. It does not resolve spin: two primaries at the same dimension with distinct integer spins and multiplicity \(1/2\) each have integer aggregated dimension mass and pass this dimension-only hierarchy. They need not have integer joint multiplicities.

Apply (1)–(11) separately to the positive measure at every fixed integer \(J\). Then the infinite family \(e_{k,J}\geq0\), for all \(k,J\), is equivalent to positive integer atomic multiplicities in each spin sector. If the total thermal mass is finite and the physical condition \(\Delta>|J|\) holds, this also gives local finiteness of the joint spectrum: a bounded dimension window has only finitely many integer spins, and each has finitely many atoms. The bound (16) concerns the total mass; it gives no exponential lower bound on an individual sector's \(A_J\). Thus the same automatic order range cannot be asserted uniformly spin by spin.

The characterization requires an underlying positive spectral measure. It does not turn an arbitrary formal list of power sums into one, establish all-temperature convergence from a single temperature, impose the strict chiral condition, or prove modular invariance. Its contribution is an exact formulation of integrality and a sharp reason why a natural initial segment may be insensitive at large central charge.

## Source and verification

The generating-function recursion and both theorems are derived above. The analytic ingredients were checked against [Flajolet–Sedgewick, *Analytic Combinatorics*, Theorem IV.6](https://algo.inria.fr/flajolet/Publications/book.pdf), PDF version dated 26 June 2009, and [Bordenave, *Lecture notes on random matrix theory*, Lemma 3.2](https://www.i2m.univ-amu.fr/perso/charles.bordenave/_media/impa-rmt.pdf), dated 11 January 2019, accessed 12 September 2026. The latter states finite-measure inversion and the atom formula; (10) supplies the weighted infinite-tail extension needed here. No novelty claim is made for the analytic characterization.

An independent complete reviewer accepted the characterization, including infinite total mass, the endpoint \(\lambda=1\), and dimension versus spin aggregation. A separate subreview accepted the finite-order bound, both sharpness examples and thermal rate. The additional no-uniform-cutoff examples were reviewed separately; the cap-attained construction was clarified to require \(d>\max\{N,A-1\}\). Review also made explicit that the logarithms in (13) are combined before integration. No numerical optimization, physical counterexample, or all-class gap bound is claimed.
