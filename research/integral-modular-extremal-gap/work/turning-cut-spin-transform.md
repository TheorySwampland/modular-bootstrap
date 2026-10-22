# Exact spin transform of the turning cut

The nonleading signed MWK part of the actual all-spin turning cut has normalized rate below \(7.17\). Its estimate retains the physical relation between spin and shift and includes the finite endpoint distributions. The remaining cut problem can therefore be assigned to the exact leading positive MWK density.

For that density, the complete integer-spin sum has an exact finite-endpoint Poisson representation. The chiral weight also has an explicit convergent product in the physical shift. Neither formula replaces it by its central Gaussian limit. The actual Legendre kernel gives a further concrete restriction: it changes only the \(J\)-branch Laplace parameter, and its effect on the \(I/J\) cancellation can be exponential.

The [entry](../ENTRY.md) was read in full. The source remains [specified-shifted-source.md](specified-shifted-source.md). The endpoint-complete cut distribution and its exact convolution are proved in [turning-cut-distribution.md](turning-cut-distribution.md). The complete source ledger is [finite-shift-source-ledger.md](finite-shift-source-ledger.md). No denominator or scalar multiplicity is retuned.

## Physical cut coordinate

Use \(B=\beta a\), \(\beta=.36\), \(g=\kappa a\), \(\kappa=.15\), and the retained interval \(\epsilon_0a<E\le g\), with \(\epsilon_0=.001\). At a physical spin \(J\), put

$$
\begin{gathered}
x=E/a,\qquad j=J/a,\qquad
\delta_J=\frac{J^2}{4B},\qquad D=\delta_J/a=\frac{j^2}{4\beta},\\
t=B-E',\qquad u=\delta_J-t,\qquad T=t/a,\qquad
0\le T\le D\le\frac{x^2}{4\beta}\le\frac1{64},\\
r=\frac{\delta_J}{ad},\qquad
b=p_0+r,\qquad q_u=p_0+\frac{u}{ad},\qquad
p_0=4.2,\quad d=.025.
\end{gathered}
\tag{1}
$$

The base Bessel factor at \(B-t\) is an \(I\)-branch. The target window at \(B+u\) is its exact \(J\)-continuation. The cut includes the target endpoint \(u=0\); its principal parts cannot be replaced by the regular \(J\)-density alone.

Let \(\mathscr C_{j,a}(E,\delta)\) denote the complete cut contribution to the fixed scale jet of order \(j\), including its endpoint distributions, with the nonscalar denominator specified in the ledger. The source cut is

$$
\mathfrak C_{j,a}
=e^{4\pi\beta a}
\sum_{J\ne0}\int_{\max(|J|,\epsilon_0a)}^{\kappa a}
\mathscr C_{j,a}(E,\delta_J)\,d\mu^{\mathrm{MWK}}_{a,J}(E).
\tag{2}
$$

The prescribed scalar row has its own square finite factor and fixed-jet identity. Neither its selected atom nor its scalar-cut rounding term is replaced by a nonscalar continuation in (2).

## A uniform Padé bound on the actual cut

The real cut lies between the target interval and the translated spectral edge:
\(p_0\le q_u\le b\). A constrained-norm comparison stated only for evaluation points at or to the left of the target cannot be applied directly at \(q_u\). The needed bound follows instead from the actual denominator potential, extended to its edge.

For \(r\in[0,.625]\), let \(\tau_b\) be the coupled target measure from [translated-pade-stability.md](translated-pade-stability.md). Uniformly for retained source points \(\xi=\xi(E)\) and \(p_0\le q\le b\),

$$
\frac1a\log\left|\frac{Q_{r,a}(q)}{Q_{r,a}(\xi)}\right|
=2\lambda\int_{-1}^1
\log\frac{\sqrt{b-q}+\sqrt{b-y}}
{\sqrt{b-\xi}+\sqrt{b-y}}\,d\tau_b(y)+o(1),
\qquad \lambda=.227.
\tag{3}
$$

Here is why the edge and parameter uniformity in (3) are valid. The real finite-degree potential formula and the uniform \(W_1\) estimate determine the limit off \([b,\infty)\), uniformly in the compact \(r\)-range, by the same locally bounded analytic-family argument as in the coupled-potential theorem. The actual denominator zeros interlace the translated positive Bessel support. Their first gap from \(b\) is at least \(c a^{-2}\), and their count in \([b,b+\eta]\) is at most \(C(a\sqrt\eta+1)\). Both bounds are unchanged by translation. Consequently

$$
\frac1m\sum_{0<z_{k,a,r}-b\le\eta}
\left|\log(z_{k,a,r}-b)\right|
\le C\sqrt\eta(1+|\log\eta|)
+C\frac{\log a}{a}.
\tag{4}
$$

This uniform logarithmic tightness extends the off-support potential to \(q=b\), and to the whole compact set used in (3). It is the actual discrete edge estimate, not weak convergence at a singular test function.

Write

$$
I_r(q)=\int
\frac{Q_{r,a}(p)^2}{(p-q)W_{r,a}(p)}\,d\mu_{a,r}(p).
\tag{5}
$$

Positivity and the first-node gap give
\[
1\le\frac{I_r(q)}{I_r(\xi)}\le C a^2.
\]
At \(\xi\), the accepted constrained-norm comparison is applicable. Combining it with (3), the actual target potential, and the last positive ratio gives

$$
\begin{aligned}
&\frac1a\log
\frac{W_{r,a}(q)I_r(q)}
{|Q_{r,a}(q)Q_{r,a}(\xi)|}\\
&\qquad=
2\lambda\int_{-1}^1
\log\frac{\sqrt{b-y}-\sqrt{b-q}}
{\sqrt{b-\xi}+\sqrt{b-y}}\,d\tau_b(y)+o(1)
\le o(1).
\end{aligned}
\tag{6}
$$

Every factor in the last quotient is positive and smaller than one. In particular, the complete positive Padé square factor on the physical cut costs at most \(e^{o(a)}\), uniformly in its two real cut coordinates. Fixed physical derivatives of this factor have only additional polynomial cost: spectral and Padé distances are at least polynomially small, and the derivative order is fixed.

## The signed MWK remainder is below the cap

Decompose the retained source into its exact leading positive density and its signed remainder. The accepted full MWK remainder envelope has at most half of the leading chiral entropy, with its integrable spin-edge factors retained. Thus its exponential contribution is at most

$$
\frac12S(x,j)
=\pi\left(\sqrt{x+j}+\sqrt{x-j}\right)
\le2\pi\sqrt\kappa .
\tag{7}
$$

The endpoint-complete Bessel distribution has the same exponential action as the regular cut density. After the explicit normalization in (2), the source positive-zero product and the \(I\)-branch contribute

$$
4\pi\sqrt{\beta(\beta-x+D)}
+4\pi\sqrt{\beta T}.
\tag{8}
$$

The physical relation in (1) controls these terms jointly. Both increase with \(D,T\), and at \(D=T=x^2/(4\beta)\),

$$
\boxed{
\sqrt{\beta(\beta-x+D)}+\sqrt{\beta T}
\le \left(\beta-\frac x2\right)+\frac x2
=\beta .
}
\tag{9}
$$

This is stronger than estimating the \(I\)-branch by a maximum independent of the spin entropy. The turning ratio satisfies
\[
\left(\frac{t}{B+\delta_J-E}\right)^K\le1,
\]
and (6) bounds the actual Padé square factor. The Legendre remainder contributes at most

$$
\nu\,[g(\epsilon_0)-g(\kappa)],
\qquad
\nu=.2272,\qquad
g(x)=\operatorname{arcosh}\frac{c-x}{d},
\quad c=.255.
\tag{10}
$$

Indeed \(q_u\ge p_0\), so its Legendre function of the second kind decays by at least \(e^{-N\operatorname{arcosh}p_0}\), while the source polynomial grows by at most \(e^{Ng(\epsilon_0)}\).

The endpoint distribution has order at most \(33+j\) for a fixed scale jet. Its derivatives therefore add polynomial factors, not a new exponential action. The same is true of the finite interval lengths and the number of integer spin rows. The signed MWK envelope is integrated on physical intervals, so no pointwise ratio at a spin edge is used. Equations (6)–(10) prove

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log|\mathfrak C_{j,a}^{\mathrm{rem}}|
\le
4\pi\beta+2\pi\sqrt\kappa
+\nu[g(\epsilon_0)-g(\kappa)]
=7.160801565\ldots<7.17.
}
\tag{11}
$$

This includes the nonleading polynomial/arithmetic remainder terms under the same envelope. The remaining all-spin cut obligation is its exact leading positive MWK density paired with the signed cut response.

## Exact chiral weight in the physical shift

For \(a>2\), the leading density is

$$
\rho^{(1)}_{a,J}(E)
=2F_a(E+J)F_a(E-J),\qquad
F_a(v)=\frac{D_a(v)}{\sqrt v},
\quad
D_a(v)=\cosh(2\pi\sqrt{av})
-\cosh(2\pi\sqrt{(a-2)v}).
\tag{12}
$$

It is zero outside \(|J|\le E\), and its limiting value at a spin edge is zero. Define

$$
\alpha_\pm=\pi(\sqrt a\pm\sqrt{a-2}),\qquad
d_{n,\pm}=\left(\frac{\pi n}{\alpha_\pm}\right)^2,\qquad
\delta_E=\frac{E^2}{4B},\qquad
\Delta_{n,\pm}=\frac{(E+d_{n,\pm})^2}{4B}.
\tag{13}
$$

The identity \(D_a(v)=2\sinh(\alpha_+\sqrt v)\sinh(\alpha_-\sqrt v)\), followed by the convergent sinh product, gives the exact physical-shift formula

$$
\boxed{
\frac{\rho^{(1)}_a(E,2\sqrt{B\delta})}
{\rho^{(1)}_a(E,0)}
=\sqrt{1-\frac{\delta}{\delta_E}}\,
\prod_{n\ge1}\prod_{\sigma\in\{+,-\}}
\left(1-\frac{\delta}{\Delta_{n,\sigma}}\right),
\qquad 0\le\delta\le\delta_E .
}
\tag{14}
$$

The notation on the left extends the explicit leading density to a real spin argument. All roots \(\Delta_{n,\sigma}\) lie strictly beyond the physical endpoint \(\delta_E\); the product converges locally uniformly because \(\sum_{n,\sigma}\Delta_{n,\sigma}^{-1}<\infty\). Formula (14) retains both vacuum null factors and the exact chiral entropy. Its square-root endpoint and its entire product are explicit analytic continuation data.

For example, inside the physical interval,

$$
\log\frac{\rho^{(1)}_a(E,2\sqrt{B\delta})}
{\rho^{(1)}_a(E,0)}
=-\sum_{k\ge1}\frac{\delta^k}{k}
\left[\frac1{2\delta_E^k}
+\sum_{n,\sigma}\Delta_{n,\sigma}^{-k}\right].
\tag{15}
$$

The central Gaussian retains only the first coefficient of (15). Terms of all orders contribute to the exponential rate when \(\delta/a\) is fixed. Accordingly, the central weak limit is insufficient for the cut saddle problem.

## Exact integer-spin transform

For any fixed \(a,E\), let \(\Psi_E(\delta)\) be the complete cut response, including its endpoint distributions after they have acted. It is smooth for \(0<\delta\le\delta_E\), and the turning power makes it sufficiently regular at zero for each fixed scale jet once \(a\) is large. The compactly supported even function
\[
J\longmapsto
\rho^{(1)}_a(E,J)\Psi_E(J^2/(4B))
\]
has a square-root zero at \(|J|=E\). Poisson summation therefore gives the exact identity

$$
\boxed{
\begin{aligned}
&\sum_{J\in\mathbb Z}
\rho^{(1)}_{a,J}(E)\Psi_E(\delta_J)\\
&\quad=
2\sqrt B\sum_{n\in\mathbb Z}
\int_0^{\delta_E}
\delta^{-1/2}\rho^{(1)}_a(E,2\sqrt{B\delta})\Psi_E(\delta)
\cos(4\pi n\sqrt{B\delta})\,d\delta .
\end{aligned}}
\tag{16}
$$

For each fixed \(a,E\), the Fourier coefficients have the summable \(O_{a,E}(|n|^{-3/2})\) endpoint bound. This proves exact summation, not a uniform exponential bound on the alias series. The scalar \(J=0\) term of this nonscalar cut continuation vanishes for sufficiently large \(K\); the actual scalar source continues to be treated by its separate identity.

There is also an endpoint-complete two-variable version of (16). With the notation of the cut-distribution note, let \(\mathcal M_B(u)\) be its causal Bessel distribution, and let \(F_Q(t),F_A(t)\) be the analytic coefficient functions independent of the row shift. For the base scale,

$$
\begin{aligned}
\Psi_E(\delta)
={}&-\frac{\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\Big\langle\mathcal M_B(u),\,
\mathbf1_{[0,\delta]}(u)(\delta-u)^K\\
&\quad\times
\big[F_Q(\delta-u)Q_{\delta/(ad),a}(q_u)
+F_A(\delta-u)A_{\delta/(ad),a}(q_u)\big]
\mathcal K_N(q_u,\xi(E))
\Big\rangle .
\end{aligned}
\tag{17}
$$

Substitution of (17) into (16), with \(\delta\) integrated from \(u\) to \(\delta_E\), is an exact transform of the actual leading all-spin cut. The high turning zero makes the exchange with the fixed-order endpoint distribution legitimate. It retains the finite upper endpoint, all aliases, the actual translated denominator and numerator, and the full MWK product (14).

The oscillatory phase has an exact integer resonance:

$$
4\pi\sqrt{B(\delta_J-t)}
=2\pi\sqrt{J^2-4Bt}.
\tag{18}
$$

At \(t=0\) it equals \(2\pi|J|\). Thus the \(n=\pm1\) aliases in (16) match a target Bessel phase at that endpoint. The endpoint itself has the high turning zero and gives no lower bound by this observation. Nevertheless the aliases cannot be discarded merely because they were exponentially small in a separate central Gaussian calculation before the cut transform.

An exact convolution performed before summing spins can cancel such oscillations pointwise in \(\delta\). Equation (18) therefore identifies a requirement for a Poisson-contour approach; it is not an obstruction to every possible convolution approach.

## The actual Legendre kernel changes the cancellation

For a retained source point \(\xi=-v<-1\), the exact kernel has the positive representation

$$
\begin{aligned}
(-1)^N\mathcal K_N(p,-v)
&=\frac{N+1}{p+v}
\big[P_{N+1}(v)Q_N^{\mathrm{Leg}}(p)
+P_N(v)Q_{N+1}^{\mathrm{Leg}}(p)\big]\\
&=\int_0^\infty e^{-(p-p_0)\ell}\,d\eta_{a,E}(\ell),
\qquad p>1,
\end{aligned}
\tag{19}
$$

where \(\eta_{a,E}\) is positive and has total mass
\((-1)^N\mathcal K_N(p_0,-v)\). This follows from the positive Laplace representation of the Legendre \(Q\)-function and the additional factor \(1/(p+v)\).

Normalize \(\eta_{a,E}\) to a probability measure and put \(\sigma=\ell/(ad)\). Uniformly for the retained source interval, logarithmic differentiation of (19) and the fixed-compact Legendre asymptotic give

$$
\mathbb E(\sigma)\longrightarrow
\sigma_*=\frac{\nu}{d\sqrt{p_0^2-1}}
=2.227879295\ldots,\qquad
\operatorname{Var}(\sigma)=O(a^{-1}).
\tag{20}
$$

The kernel therefore shifts the \(J\)-side Laplace parameter by an order-one quantity. This is an exponential effect in an \(I/J\) calculation whose \(\chi=4\pi^2B\) is of order \(a\).

For a concrete exact demonstration, keep this actual kernel but temporarily replace the other cut factors by a separated weight. For fixed nonnegative integers \(\mu,\nu_0\) and fixed \(q>0\), define

$$
\begin{aligned}
\mathcal Z_a(q)
={}&
\frac1{(-1)^N\mathcal K_N(p_0,-v)}
\int_0^\infty\!\!\int_0^\infty
e^{-q(t+u)}
t^{\mu/2}I_\mu(2\sqrt{\chi t})\\
&\qquad\times
u^{\nu_0/2}J_{\nu_0}(2\sqrt{\chi u})
(-1)^N\mathcal K_N(p_0+u/(ad),-v)\,dt\,du .
\end{aligned}
\tag{21}
$$

The positive representation (19) and the exact Bessel Laplace identities evaluate it as

$$
\boxed{
\mathcal Z_a(q)
=\chi^{(\mu+\nu_0)/2}q^{-\mu-1}
\mathbb E_{\eta}\left[
(q+\sigma)^{-\nu_0-1}
\exp\left\{\chi\left(\frac1q-\frac1{q+\sigma}\right)\right\}
\right]>0.
}
\tag{22}
$$

Consequently (20) gives the rigorous positive lower exponent

$$
\liminf_{a\to\infty}\frac1a\log\mathcal Z_a(q)
\ge4\pi^2\beta
\left(\frac1q-\frac1{q+\sigma_*}\right)>0.
\tag{23}
$$

At \(q=q_\kappa=2\pi\beta/\kappa^{3/2}\), the displayed expression is
\(0.0197559379\ldots\). Thus the actual Legendre kernel cannot be carried through the simpler \(e^{\chi/q}e^{-\chi/q}=1\) calculation as a factor with zero exponential rate.

One can strengthen (23) without a surrogate Legendre measure. Exponentially tilt the exact measure in (19) from \(p_0\) to any fixed \(p_1\in(1,p_0)\). Its new typical coordinate is
\(\sigma_1=\nu/[d\sqrt{p_1^2-1}]\). Concentration under the tilted measure gives

$$
\begin{aligned}
\liminf_{a\to\infty}\frac1a\log\mathcal Z_a(q)
\ge{}&
4\pi^2\beta\left(\frac1q-\frac1{q+\sigma_1}\right)\\
&+\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}p_1]
-(p_0-p_1)d\sigma_1 .
\end{aligned}
\tag{24}
$$

This is an exact lower bound for the explicitly defined quantity (21). It is not a lower bound for the actual cut: (21) omits its Padé coefficients, exact MWK weight, finite endpoints, and growing turning power.

## The remaining transform requirement

There are two precise routes that preserve the actual coefficients.

* In the Poisson formula (16)–(17), a contour deformation in \(\delta\) requires quantitative analytic continuation of the actual \(Q_{r,a},A_{r,a}\) coefficient system and separation of \(Q_{r,a}(\xi(E))\) along the complex path \(r=\delta/(ad)\). The real positive construction and its real \(W_1\) stability do not establish this. The exact source product (14), its finite edge, and all alias phases must also be retained.
* In the convolution formula, one may first freeze \(r\) as an independent **real** parameter. For that fixed \(r\), \(Q_{r,a}\) and \(A_{r,a}\) are finite polynomial differential operators in the Laplace variable; the cut-distribution note gives the exact formula with a cutoff beyond the physical interval. Recover the actual row only after inversion, on the diagonal \(r=\delta/(ad)\). A uniform inverse-transform bound for real \(r\in[0,.625]\) is sufficient for this route, so complex-\(r\) continuation is not intrinsically necessary.

For a common Laplace parameter, polynomial multiples of the \(I\)- and endpoint-complete \(J\)-factors have transforms \(e^{\chi/s}\) and \(e^{-\chi/s}\) times Laurent polynomials. Their exponentials cancel pointwise at the transform level. This remains an exact algebraic identity when polynomial degrees grow, but the resulting Laurent polynomials then have degree of order \(m+K\), and their size can have a nonzero exponential rate. The actual Legendre mixture instead leaves \(e^{\chi/s-\chi/(s+\sigma)}\), as (22) makes explicit.

The leading all-spin turning cut therefore remains an actual uniform transform problem, with the exact finite-degree operators and finite endpoints specified. The nonleading signed source has been removed below the cap by (11). No complete upper or lower bound for the leading term, and no failure or repair of the specified candidate, follows from the kernel-retaining auxiliary calculation.
