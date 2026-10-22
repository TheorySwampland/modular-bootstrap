# Actual spin-edge trace and window coupling

The specified initializer is not known to vanish at a nonzero-spin edge. Its numerator has an exact finite edge trace; a negative trace produces an integrable inverse-square-root deficit in ordinary energy measure. Such a deficit obstructs the existing repair that cancels the two window channels separately while removing only canonical reserve. The [edge window obstruction](edge-window-obstruction.md) proves this obstruction and a stronger singular-sheet failure for the compact causal cutoff family.

The sign of the actual trace remains unresolved. This note records its exact source formula, distinguishes separate-channel cancellation from the full tilted-window identity at the edge, and bounds the actual weighted mass of a very thin edge strip. The same full inverse, complete anchor, and protected gap atom are retained throughout.

The [entry](../ENTRY.md) was reread in full. The initializer is [annulus reservoir geometry](annulus-reservoir-geometry.md), its screened source formula is [screened vacuum deficit](screened-vacuum-deficit.md), and the window normalization is [angular window moment](angular-window-moment.md). The exact kernel and its holomorphy are accepted from [canonical completion](../input/paper/sections/03-local-repair.tex). No claim about the already established interior reserve is changed.

## Exact initializer trace

Fix the chosen remote-anchor initializer, with

$$
\kappa=.15,\quad \beta=.36,\quad
D=\kappa a,\quad C=\beta a,\quad
\lambda=4\pi,\quad g=D.
\tag{1}
$$

Let

$$
\begin{aligned}
\nu_D&=M_a\delta_{(g,0)}-\mu_a^{\rm MWK}|_{\Omega_D},\\
w_D&=\mathcal I_D\nu_D,\\
\sigma_a&=w_D+(6-t(w_D))\theta_D.
\end{aligned}
\tag{2}
$$

The seed \(\theta_D\) is the same complete remote unit-threshold anchor as before. In particular its direct observation density is retained. All seed rows in (2) satisfy \(|J'|\le2D\), although its energy support includes the fixed remote observation range. The protected scalar atom is not assigned a Hilbert norm.

Consider first a row \(J=sj\), where \(s\in\{-1,1\}\) and
\[
2D<j<2C,\qquad j\in\mathbb Z_{>0}.
\]
There is no direct seed density on this row. The scalar rank term of the corrected kernel also vanishes at this output. The actual exterior numerator is therefore

$$
r_{{\rm init},sj}(E)
=\rho^{\rm MWK}_{a,sj}(E)
 +\sum_{J'}\int Q_{sj,J'}(E,E')\,d\sigma_{a,J'}(E').
\tag{3}
$$

The kernel is entire in output energy, locally uniformly on the compact input support. The same is true of the four censored vacuum columns. Hence, at fixed \(a,j\),

$$
r_{{\rm init},sj}(j+x)=T_{a,sj}+B_{a,sj}x+O_{a,j}(x^2),
\qquad x\downarrow0.
\tag{4}
$$

The edge trace is explicit. Define the real chiral-edge kernel

$$
\begin{aligned}
Q^{\rm edge}_{sj,J'}(E')
={}&2\mathbf1_{J'\ne0}\mathcal Z_{sj,J'}(1/2)\\
&+2\sum_{m\ge1}\frac{S(sj,J';m)}m
 \left[
 \cos\!\left(\frac{2\pi}{m}
           \sqrt{2j(E'+sJ')}\right)-1
 \right].
\end{aligned}
\tag{5}
$$

The subtraction inside the series is retained. Then

$$
\boxed{
T_{a,sj}=\rho^{\rm MWK}_{a,sj}(j)
 +\sum_{J'}\int Q^{\rm edge}_{sj,J'}(E')
                 \,d\sigma_{a,J'}(E').
}
\tag{6}
$$

There is no established vanishing or sign identity for (6). The exact canonical denominator-one density has trace zero, but the rest of (6) does not. For example, the second arithmetic image of the vacuum alone has trace
\[
(-1)^j\left[
2\cosh(\pi\sqrt{2aj})
+2\cosh(\pi\sqrt{2(a-2)j})-4
\right].
\]
This example does not determine the initializer's trace: its compact induced correction can be larger in the charge scaling under study.

If \(j=2D\) is an integer, the direct observation interval starts exactly at \(E=j\); add its one-sided direct anchor trace to (6). Its right-hand numerator is still analytic near that endpoint. For \(j<2D\), the initializer is exactly zero on the nonempty interval from the spin edge to the old shaped boundary. Thus its actual edge trace is zero on that row. The annulus may nevertheless begin extremely close to the edge when \(2D\) is extremely close to an integer; the uniform strip bound below includes this case.

## Deficit singularity and its actual mass

Fix \(0\le\varepsilon<1\) and put
\[
d_{a,J}(E)=
\bigl(\varepsilon\rho^{(1)}_{a,J}(E)
      -r_{{\rm init},J}(E)\bigr)_+.
\]
The canonical factor satisfies

$$
\rho^{(1)}_{a,sj}(j+x)
=8\pi^2D_a(2j)x+O_{a,j}(x^2),
\tag{7}
$$

where \(D_a\) is the canonical difference of hyperbolic cosines. Consequently, if \(T_{a,sj}<0\),

$$
d\mu_{a,sj}(j+x)
=\frac{-T_{a,sj}}{\sqrt{2j}}x^{-1/2}\,dx
  +O_{a,j}(x^{1/2})\,dx.
\tag{8}
$$

If \(T_{a,sj}>0\), the deficit vanishes on a sufficiently small edge interval. If the trace is zero, its numerator is \(O(x)\) and its ordinary density is \(O(x^{1/2})\). The source in (8) is a legitimate Hilbert density relative to \(d\omega\): its numerator is bounded and \(d\omega\) is integrable. Its ordinary density is unbounded.

Let
\[
r_j=C-j/2>0,
\qquad R_C(E,J)=\sqrt{C^2-CE+J^2/4}.
\]
At fixed \(a,j\), the exact small-width weighted mass is

$$
\int_j^{j+\ell}e^{\lambda R_C(E,sj)}d_{a,sj}(E)\,d\omega_{sj}(E)
=e^{\lambda r_j}\sqrt{\frac2j}
  (-T_{a,sj})_+\sqrt\ell
 +O_{a,j}(\ell^{3/2}).
\tag{9}
$$

Equation (9) takes \(\ell\downarrow0\) at fixed charge. No bound uniform in charge for the Taylor remainder is assumed.

## Two distinct window constraints

Write \(n=32\), \(q=n+3/2\), and let \(y\) be a finite ordinary response with compact band closure, bounded away from \(R=0\), and with the preserved positive ordinary energy gap. Suppose its numerator has edge traces \(t_J\). For the separate transform
\[
\mathcal T y(\xi)=\int e^{i\xi J/2}
 {}_0F_1\!\left(;q;R^2(\lambda^2-\xi^2)/4\right)dy,
\]
analytic continuation to \(\xi=it\), followed by \(t\to+\infty\), gives the necessary condition

$$
\sum_{0<j<2C}\frac{t_{-j}}{\sqrt j}\,r_j^{1-q}=0
\quad\text{if }\mathcal Ty=0.
\tag{10}
$$

The second channel \(\mathcal T(R^{2q-2}y)=0\) similarly gives

$$
\sum_{0<j<2C}\frac{t_{-j}}{\sqrt j}\,r_j^{q-1}=0.
\tag{11}
$$

The opposite imaginary direction gives the corresponding positive-spin conditions. The weights are positive. Thus a positive filled edge trace cannot be balanced by removals bounded by the canonical density, whose trace is zero. If actual positive initializer traces are used instead, (10) and (11) are two necessary edge budgets; their feasibility and an admissible realization have not been proved.

The separate-channel requirement is material. The proof separating the two components of the actual tilted window used an open interval where its compact component vanished. That interval is lost when support reaches the spin edge.

Here is the exact replacement at the endpoint. Assume parity symmetry and set
\[
u=\tanh\theta,
\quad B=C\sqrt{1-u^2},
\quad v_u=C^2(1-u^2)-C(E+uJ),
\quad F_{n+1}(v)=v^{-(n+1)/2}I_{n+1}(\lambda\sqrt v).
\]
Define
\[
D_y(u)=\int F_{n+1}(v_u)\,dy,
\quad
H_y(u)=\int\mathbf1_{v_u\ge0}
       v_u^{n/2}I_n(\lambda\sqrt{v_u})\,dy.
\]
The actual normalized window identity is exactly

$$
\boxed{H_y(u)=B^{2n+1}D_y(u),\qquad -1<u<1.}
\tag{12}
$$

The entire function \(D_y\) need not be zero. Put \(s=1-u\). On the negative-spin edge row \(J=-j\), with \(E=j+x\),
\[
v_u=C\bigl((2C-j)s-Cs^2-x\bigr).
\]
The leading compact integral is a beta integral against \(x^{-1/2}\). Dividing by \(B^{2n+1}\) yields the necessary endpoint coupling

$$
\boxed{
D_y(1)=
\frac{(\lambda/2)^n\sqrt\pi}
     {\Gamma(q)C^{n+1}}
\sum_{0<j<2C}\frac{t_{-j}}{\sqrt{2j}}\,r_j^{q-1}.
}
\tag{13}
$$

Indeed, the leading term uses
\[
\int_0^A(A-x)^n x^{-1/2}\,dx
=A^{n+1/2}\frac{\sqrt\pi\,\Gamma(n+1)}{\Gamma(q)}.
\]
Both sides of (12) have the same endpoint power \(s^{n+1/2}\). It would therefore be incorrect to infer a vanishing edge budget from a fractional-power mismatch. Formula (13), and its \(u=-1\) counterpart, identifies a boundary coupling that a repair beyond the two-channel construction would have to use. It does not construct such a repair.

## Uniform bound for a shrinking edge strip

Let
\[
\mathcal S_{a,\ell}=
(\Omega_C\setminus\Omega_D)\cap\{0<E-|J|<\ell\},
\qquad 0<\ell\le1,
\]
and define the actual positive weighted deficit moment on this set by
\[
\mathcal M^{\rm edge}_{a,\ell}
=\sum_J\int_{\mathcal S_{a,\ell}\cap\{J\}}
 e^{\lambda R_C(E,J)}d_{a,J}(E)\,d\omega_J(E).
\]
The complete initializer error and the sharp spin-dependent MWK remainder imply
\[
d_{a,J}(E)\le
\operatorname{poly}_{\eta}(a)e^{(R_0+\eta+o(1))a},
\qquad R_0=4\pi\sqrt{\kappa(1+\kappa)},
\]
uniformly throughout the annulus. Here the remainder action is at most \(2\pi\sqrt{ab}\le2\pi\sqrt\beta\,a<R_0a\). This uses the same fixed initializer and its fixed small propagation loss \(\eta\).

On the strip, \(b\ge D\) implies
\[
|J|\ge2D-O(\sqrt{a\ell}+\ell),
\qquad
R_C\le C-D+O(\sqrt{a\ell}+\ell).
\]
All contributing rows have \(|J|\asymp a\), and their reference masses are at most a polynomial times \(\sqrt\ell\). Therefore

$$
\boxed{
\mathcal M^{\rm edge}_{a,\ell}
\le\operatorname{poly}_{\eta}(a)\sqrt\ell\,
\exp\!\left[
\bigl(R_0+\lambda(\beta-\kappa)+\eta+o(1)\bigr)a
\right].
}
\tag{14}
$$

The error in the exponent is uniform for \(0<\ell\le1\). In particular, for \(\ell=e^{-\chi a}\), its rate is at most

$$
7.858143529790\ldots+\eta-\frac\chi2.
\tag{15}
$$

It is strictly below the exterior cap \(4\pi\sqrt\beta=7.539822368615\ldots\) whenever
\[
\chi>.636642322350\ldots+2\eta.
\]
This is a bound on the actual source moment, not a positivity repair of that source. Even an arbitrarily small nonzero negative trace still meets the structural obstruction to canonical-reserve two-channel repair.

There is also a row restriction improvement: on \(|J|\ge2ta\), the rate in (14) is at most \(R_0+\lambda(\beta-t)+\eta\). For \(|J|\ge.36a\), this is
\[
7.481152411360\ldots+\eta<4\pi\sqrt\beta
\]
for sufficiently small fixed \(\eta\), even without an exponential width gain. The unresolved upper envelope is concentrated toward the edge rows nearest \(|J|=2D\).

## Same screened-source comparison on the full edge

The full-MWK versus canonical-screened moment comparison of [screened vacuum deficit](screened-vacuum-deficit.md), equations (28)--(33), extends to the whole annulus and to every measurable subset of it. Keep the fixed anchor parameters satisfying condition (24) of that note. No polynomial collar is needed for this comparison. The reference measure is integrable: for a nonzero row,
\[
\int_{|J|}^{C+J^2/(4C)}d\omega_J
=\log\frac{2C}{|J|},
\]
and summing over \(1\le|J|<2C\) is \(O(a)\). The scalar annulus has finite logarithmic volume because \(E\ge D\).

Thus the Lipschitz inequality for the positive part and the same pointwise source-tail bound give, for every measurable \(\mathcal S_a\subset\Omega_C\setminus\Omega_D\),

$$
\limsup_{a\to\infty}a^{-1}
\log\left|
\mathcal M_a(\mathcal S_a)
-\mathcal M_a^{[1]}(\mathcal S_a)
\right|<6.54.
\tag{16}
$$

The superscript \([1]\) changes only the source density in the exterior screened formula. It retains the full arithmetic inverse, the same complete anchor with its direct density, and the same protected gap column. Therefore their strict source-moment caps are equivalent even on the omitted edge. This does not fix the canonical-screened trace sign, prove an inverse-energy lower bound, or supply a new edge completion.
