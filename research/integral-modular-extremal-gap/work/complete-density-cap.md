# Complete-density cap and negative excursion

A local norm of the **complete** exterior density can force an actual negative excursion relative to the canonical reserve. The conversion loses no exponential factor from analytic localization. Its obstruction threshold is nevertheless the universal thermal cap, which is strictly above the canonical reserve below energy \(a\). At the scalar shaped boundary \(E=0.15a\), this remaining exponent gap is approximately \(2.358729a\). Thus an unsigned complete-response lower bound merely exceeding the reserve does not yet prove that the coherent initializer becomes negative.

The [entry](../ENTRY.md) was read in full. This note uses the exact canonical vacuum and thermal \(S\) identity, the finite-band analytic structure in [the complete shaped inverse](shaped-inverse.md), the coherent initializer in [shared-anchor cancellation](shared-anchor-cancellation.md), and the positive reference in [the tail theorem](quantitative-lower.md). Every statement concerns the completed density, including the inverse response and the direct anchor. No lower bound on that density or on an actual inverse is asserted.

## Exact thermal identity

Fix \(0<\kappa<1\), let \(a\to\infty\), and put \(g=\kappa a\). Let a real signed, exactly modular primary measure have the form

$$
\mu_a=\sigma_a+\sum_{j\in\mathbb Z}\rho_{a,j}(E)\,d\omega_j(E),
\qquad
d\omega_j(E)=\frac{dE}{\sqrt{E^2-j^2}}.
\tag{1}
$$

Assume:

* The vacuum is exactly the canonical multiplicity-one vacuum, and the scalar threshold is zero.
* The entire nonvacuum measure is supported on \(E\ge g\) and \(E\ge |j|\).
* The prescribed atomic part \(\sigma_a\) is positive; every negative part is therefore in the displayed density.
* The total variation has finite thermal mass at every positive temperature.

The density may be supported only outside a shaped band; set it to zero in the remaining positive-energy region. Direct anchor endpoints and the physical spin opening are harmless measure-zero endpoints.

Write

$$
\begin{aligned}
V_a(y)&=e^{2\pi ay}(1-e^{-2\pi y})^2,\\
P_a(y)&=\int e^{-2\pi yE}\,d\mu_a(E,j),\\
q&=e^{-2\pi},
\qquad
r_v=\frac1{4\pi}+\frac{2q}{1-q}.
\end{aligned}
\tag{2}
$$

Modularity gives the exact identity

$$
V_a(y)+P_a(y)
=\frac1y\bigl[V_a(1/y)+P_a(1/y)\bigr].
\tag{3}
$$

Differentiation at \(y=1\), justified by absolute thermal convergence, yields

$$
\boxed{
\int w(E)\,d\mu_a(E,j)=W_a,
\qquad
w(E)=(4\pi E-1)e^{-2\pi E},
\qquad
W_a=4\pi(a+r_v)(1-q)^2e^{2\pi a}.
}
\tag{4}
$$

For sufficiently large \(a\), \(w\) is positive everywhere on the nonvacuum support. No uninitialized continuum near \(E=0\), vacuum change, or threshold contribution may be omitted when applying (4).

For a positive measure, (4) implies

$$
P_a(1)\le C_gW_a,
\qquad C_g=(4\pi g-1)^{-1}.
\tag{5}
$$

For every fixed \(0<y\le1\), positivity, (3), and \(P_a(1/y)\le P_a(1)\) then give

$$
P_a(y)
\le y^{-1}\bigl[e^{2\pi a/y}+C_gW_a\bigr].
\tag{6}
$$

Consequently, a bounded-length energy cell at \(E=\lambda a+O(1)\) has mass at most

$$
\exp\bigl[\tau(\lambda)a+o(a)\bigr],
\qquad
\boxed{
\tau(\lambda)=
\begin{cases}
2\pi(1+\lambda),&0<\lambda\le1,\\
4\pi\sqrt\lambda,&\lambda\ge1.
\end{cases}
}
\tag{7}
$$

Indeed, minimize \(2\pi(y\lambda+y^{-1})\) over \(0<y\le1\). Using \(y>1\) together with the gap bound \(P_a(y)\le e^{-2\pi g(y-1)}P_a(1)\) does not improve (7) for \(\lambda\ge\kappa\).

## Canonical negative reserve

Let \(R_{a,j}(E)>0\) be a reference numerator on the open physical exterior. Two permitted choices are the tail envelope and the positive \(s=1\) canonical reference:

$$
\begin{aligned}
H_{a,j}^{\epsilon}(E)
&=\epsilon(a+E+1)^{-10}
 \exp A_{a,j}(E),\\
\rho^{(1)}_{a,j}(E)
&=2D_a(E+j)D_a(E-j),\\
A_{a,j}(E)
&=2\pi\sqrt a\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr),\\
D_a(z)
&=\cosh(2\pi\sqrt{az})
 -\cosh(2\pi\sqrt{(a-2)z}).
\end{aligned}
\tag{8}
$$

The second reference retains the true spin-edge zero. Ratios to it are taken on \(E>|j|\); their essential supremum is allowed to be infinite. Both choices obey

$$
\begin{aligned}
U_R(y)&:=\sum_j\int_{E\ge g}e^{-2\pi yE}R_{a,j}(E)\,d\omega_j(E)
 \le \operatorname{poly}_y(a)e^{2\pi a/y},\\
T_R&:=\sum_j\int_{E\ge g}w(E)R_{a,j}(E)\,d\omega_j(E)
 \le \operatorname{poly}(a)e^{2\pi a}.
\end{aligned}
\tag{9}
$$

Restricting the integrals to a smaller exterior only improves these upper bounds.

For a direct proof, use \(A_{a,j}(E)\le4\pi\sqrt{aE}\) and \(\rho^{(1)}\le2e^A\). The total reference measure of each unit energy slab satisfies, for every integer \(n\ge1\),

$$
\sum_j\int_{\max\{n,|j|\}}^{n+1}
 \frac{dE}{\sqrt{E^2-j^2}}
\le5.
\tag{10}
$$

For positive \(j\le n\), bound the integrand by \(n^{-1/2}(E-j)^{-1/2}\) and sum the resulting telescoping square-root differences; include the negative rows and the scalar row. Completing the square,

$$
4\pi\sqrt{aE}-2\pi yE
=\frac{2\pi a}{y}
 -2\pi y\left(\sqrt E-\frac{\sqrt a}{y}\right)^2,
\tag{11}
$$

proves (9), including any fixed polynomial factor in \(E\). For fixed \(y\le1\), a scalar cell around \(E=a/y^2\) gives the matching exponential lower rate whenever that cell belongs to the chosen reference exterior. In particular, it does so outside a shaped cutoff \(B=ba\) with fixed \(b<1\).

Define the actual negative-reserve ratio

$$
\mathcal D_a
=\operatorname*{ess\,sup}_{E,j}
\frac{(-\rho_{a,j}(E))_+}{R_{a,j}(E)}
\in[0,\infty].
\tag{12}
$$

For finite \(\mathcal D_a\), the negative primary measure is at most \(\mathcal D_aR_a\,d\omega\). Equation (4) therefore gives

$$
\int w\,d|\mu_a|
=W_a+2\int w\,d\mu_a^-
\le W_a+2\mathcal D_aT_R.
\tag{13}
$$

Put

$$
\begin{aligned}
\mathsf A_a(y)
&=y^{-1}\bigl[e^{2\pi a/y}+C_gW_a\bigr],\\
\mathsf B_a(y)
&=2y^{-1}C_gT_R+2U_R(y).
\end{aligned}
\tag{14}
$$

For \(0<y\le1\), the **absolute** thermal mass satisfies the explicit bound

$$
\boxed{
\int e^{-2\pi yE}\,d|\mu_a|
\le\mathsf A_a(y)+\mathcal D_a\mathsf B_a(y).
}
\tag{15}
$$

To prove it, (13) first bounds \(|P_a(1/y)|\) by \(C_g(W_a+2\mathcal D_aT_R)\). In (3), discard the nonpositive term \(-V_a(y)\) and use \(V_a(1/y)\le e^{2\pi a/y}\). Finally add \(2\int e^{-2\pi yE}\,d\mu_a^-\) to \(P_a(y)\). This proves (15) without assuming positivity of the completed candidate.

For each fixed \(y\le1\), both quantities in (14) are at most \(\exp[2\pi a/y+o(a)]\). This is the signed form of the canonical cap needed below.

## Analytic localization

Let \(I_a\) be a real energy interval of a fixed positive length \(\ell\), on one output row \(j_a\), with

$$
I_a\subset\{E=\lambda a+O(1)\},
\qquad \lambda\ge\kappa.
\tag{16}
$$

Assume that the full numerator \(f_a=\rho_{a,j_a}\) on this interval is the restriction of one analytic branch satisfying

$$
f_a\text{ holomorphic on }|z-m_a|\le a^\alpha,
\qquad
\sup_{|z-m_a|\le a^\alpha}|f_a(z)|\le e^{Ca},
\tag{17}
$$

where \(m_a\) is the center of \(I_a\) and \(C,\alpha>0\) are fixed. A polynomial prefactor may be absorbed into \(C\).

For every fixed \(L>0\), there is a polynomial \(K_L(a)\) such that

$$
\boxed{
\|f_a\|_{L^\infty(I_a)}
\le K_L(a)
\left[\int_{I_a}|f_a(E)|\,dE+e^{-La}\right].
}
\tag{18}
$$

To see this, truncate the Taylor series in (17) at degree \(N=O_L(a/\log a)\), obtaining a real polynomial \(p_N\) with error at most \(e^{-(L+1)a}\) on \(I_a\). The Legendre reproducing kernel gives

$$
\|p_N\|_\infty
\le\frac{(N+1)^2}{\ell}\|p_N\|_{L^1(I_a)}.
\tag{19}
$$

For completeness, the kernel is a sum of normalized Legendre polynomials, whose absolute values on the interval are bounded by one before normalization; summing its absolute coefficients gives \((N+1)^2/\ell\). Applying (19) and the approximation error proves (18). There is no exponential localization loss.

The same argument applies up to a physical spin opening because it concerns the analytic numerator, and \(dE\le E\,d\omega_j\). At a direct-anchor endpoint, choose a one-sided unit interval in the relevant phase and continue that phase's analytic formula. The direct anchor is included in \(f_a\), even though it changes formula across its endpoint.

For the fixed-parameter coherent initializer, (17) follows from the usual finite-band hypotheses: all seed and anchor supports are \(O(a)\), their total variations and inverse norms are at most \(e^{Ca}\), the remote-anchor multiplier is fixed, and the canonical numerator has its usual analytic exponential bound. The kernel's square-root growth on a disk of radius \(a^{1/2}\) is sublinear in \(a\); the scalar square-root branch is separated from zero since \(\lambda\ge\kappa>0\). Thus one may take \(\alpha=1/2\), after increasing \(C\). If a different construction has superexponential seed size or varying anchor support, (17) must instead be checked explicitly.

## Peak-to-negativity theorem

Let \(E_+=\sup I_a\). Since \(dE\le E_+\,d\omega_{j_a}\), (15) and (18) give, for every fixed \(0<y\le1\),

$$
\boxed{
\|f_a\|_\infty
\le K_L(a)\left[
 E_+e^{2\pi yE_+}
 \bigl(\mathsf A_a(y)+\mathcal D_a\mathsf B_a(y)\bigr)
 +e^{-La}
\right].
}
\tag{20}
$$

This is a cap on the actual full numerator, not on a chosen summand. In particular:

* If the completed spectrum is positive, then \(\mathcal D_a=0\), so

    $$
    \|f_a\|_\infty
    \le\exp[\tau(\lambda)a+o(a)].
    \tag{21}
    $$

* If an actual peak lower bound satisfies

    $$
    \liminf_{a\to\infty}\frac1a\log\|f_a\|_\infty
    \ge s>\tau(\lambda),
    \tag{22}
    $$

    then

    $$
    \boxed{
    \liminf_{a\to\infty}
    \frac1a\log\mathcal D_a
    \ge s-\tau(\lambda)>0.
    }
    \tag{23}
    $$

For (23), minimize the fixed-\(y\) exponent in (20), using \(y=1\) if \(\lambda\le1\) and \(y=\lambda^{-1/2}\) otherwise. The positive term independent of \(\mathcal D_a\) is then exponentially smaller than the assumed peak. Rearranging (20) proves the claim. Thus the conclusion is an actual negative excursion exceeding the chosen positive reserve by an exponential factor, somewhere in the exterior. It does not locate that negative excursion in the observed cell.

A local \(L^2(dE)\) or \(L^2(d\omega)\) lower bound with the same exponential rate also suffices: its norm is at most the supremum times a subexponential measure factor. A norm over polynomially many bounded-length cells must be localized to at least one such cell before comparing its energy with \(\tau(\lambda)\). An unweighted norm over a remote observation band cannot be compared to the reserve at the lowest shaped boundary without this localization.

There is a useful quantitative statement even before choosing a reserve. Let \(E_-=\inf I_a\), and write

$$
\mathcal M_a
=\frac{4\pi E_--1}{E_+}e^{-2\pi E_+}
\left(\frac{\|f_a\|_\infty}{K_L(a)}-e^{-La}\right)_+.
\tag{24}
$$

Equations (18) and (4) imply

$$
\boxed{
\int w(E)\,d\mu_a^-(E,j)
\ge\frac12(\mathcal M_a-W_a)_+,
\qquad
\mathcal D_a\ge
\frac{(\mathcal M_a-W_a)_+}{2T_R}.
}
\tag{25}
$$

Indeed, \(\mathcal M_a\le\int_{I_a}w|f_a|\,d\omega_{j_a}\le\int w\,d|\mu_a|=W_a+2\int w\,d\mu_a^-\). This lower bound is on weighted negative mass of the complete candidate, so it cannot be explained solely by a negligible negative point or by deleting a positive band atom.

## Spin-sensitive cap

The scalar cap can be sharpened while retaining the same negative-excursion conclusion. The [independent-temperature continuation](exponential-spectrum.md) follows from absolute thermal convergence and \(E\ge|j|\): every positive pair of left and right temperatures is bounded below by a positive ordinary temperature, and the physical \(S\) identity continues holomorphically. Parity reflection preserves this identity and the canonical vacuum.

For real fixed \(\theta\), put

$$
c_\theta=\cosh\theta,\qquad
s_\theta=\sinh\theta,\qquad
E_\theta=Ec_\theta+js_\theta.
\tag{26}
$$

Use the parity symmetrization \(\bar\mu_a(E,j)=[\mu_a(E,j)+\mu_a(E,-j)]/2\). Its tilted primary transform and vacuum satisfy

$$
\begin{aligned}
\bar P_{a,\theta}(y)
&=\int e^{-2\pi yE_\theta}\,d\bar\mu_a,\\
V_{a,\theta}(y)
&=e^{2\pi ayc_\theta}
 (1-e^{-2\pi ye^\theta})(1-e^{-2\pi ye^{-\theta}}),\\
V_{a,\theta}(y)+\bar P_{a,\theta}(y)
&=y^{-1}
 [V_{a,\theta}(1/y)+\bar P_{a,\theta}(1/y)].
\end{aligned}
\tag{27}
$$

Before symmetrization, \(S\) sends \(\theta\) to \(-\theta\); this is why a fixed-\(\theta\) self-dual derivative should not be applied directly to a parity-asymmetric spectrum.

The effective gap is at least \(g_\theta=e^{-|\theta|}g\). The exact first-derivative weight is

$$
w_\theta=(4\pi E_\theta-1)e^{-2\pi E_\theta},
\qquad
\int w_\theta\,d\bar\mu_a=W_{a,\theta},
\tag{28}
$$

where, with \(q_\pm=e^{-2\pi e^{\pm\theta}}\),

$$
W_{a,\theta}
=e^{2\pi ac_\theta}(1-q_+)(1-q_-)
\left[
1+4\pi ac_\theta
+\frac{4\pi e^\theta q_+}{1-q_+}
+\frac{4\pi e^{-\theta}q_-}{1-q_-}
\right].
\tag{29}
$$

For fixed \(\theta\), this is positive and has exponent \(2\pi ac_\theta\).

Both reserves in (8) are symmetric in \(j\), so \(\bar\mu_a^-\le\mathcal D_aR_a\,d\omega\). Their tilted thermal masses obey

$$
\begin{aligned}
\int e^{-2\pi yE_\theta}R_a\,d\omega
&\le\operatorname{poly}_{\theta,y}(a)
 e^{2\pi ac_\theta/y},\\
\int w_\theta R_a\,d\omega
&\le\operatorname{poly}_\theta(a)e^{2\pi ac_\theta}.
\end{aligned}
\tag{30}
$$

For example, set \(u=\sqrt{E+j}\), \(v=\sqrt{E-j}\) in the exponent. Completing its two squares gives

$$
A_{a,j}(E)-2\pi yE_\theta
=\frac{2\pi ac_\theta}{y}
-\pi y\left[
e^\theta\left(u-\frac{\sqrt a e^{-\theta}}y\right)^2
+e^{-\theta}\left(v-\frac{\sqrt a e^\theta}y\right)^2
\right].
\tag{31}
$$

The unit-slab bound (10), with the exponentially decaying large-energy tail, absorbs the remaining sums and polynomial factors.

Repeating (13)–(15) with \(E_\theta,g_\theta,W_{a,\theta}\) proves

$$
\int e^{-2\pi yE_\theta}\,d|\bar\mu_a|
\le\operatorname{poly}_{\theta,y}(a)
(1+\mathcal D_a)e^{2\pi ac_\theta/y},
\qquad 0<y\le1.
\tag{32}
$$

Cancellation between the two original spin rows does not invalidate its use for a single original row. Pointwise,

$$
|\rho_{a,j}|
\le2|\bar\rho_{a,j}|+\mathcal D_aR_{a,j}.
\tag{33}
$$

If \(\rho_{a,j}<0\), the last term bounds its absolute value. If \(\rho_{a,j}\ge0\), use \(\rho_{a,j}=2\bar\rho_{a,j}-\rho_{a,-j}\) and \((-\rho_{a,-j})_+\le\mathcal D_aR_{a,j}\). The positive atomic measures likewise satisfy \(\sigma_a\le2\bar\sigma_a\). Thus (32), with a harmless fixed factor and one additional term from (30), bounds the tilted absolute mass of the original measure as well.

For a cell with \(j_a=\xi a+O(1)\), analytic localization now gives

$$
\|f_a\|_\infty
\le(1+\mathcal D_a)
\exp\left[
2\pi a\left(\frac{c_\theta}y
+y(\lambda c_\theta+\xi s_\theta)\right)+o(a)
\right]+e^{-La}.
\tag{34}
$$

Minimize first in \(\theta\) and then in \(0<y\le1\). With \(r=\sqrt{\lambda^2-\xi^2}\), the first minimum is

$$
\sqrt{y^{-2}+2\lambda+y^2r^2},
\qquad
\tanh\theta=-\frac{y^2\xi}{1+y^2\lambda}.
\tag{35}
$$

The optimal temperature is \(y=1\) if \(r\le1\), and \(y=r^{-1/2}\) if \(r\ge1\). Therefore the sharper cap is

$$
\boxed{
\tau_{\rm spin}(\lambda,\xi)=
\begin{cases}
2\pi\sqrt{(1+\lambda)^2-\xi^2},
 &\sqrt{\lambda^2-\xi^2}\le1,\\[2mm]
2\pi\bigl(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}\bigr),
 &\sqrt{\lambda^2-\xi^2}\ge1.
\end{cases}
}
\tag{36}
$$

The two branches agree on their boundary. All optimized parameters are fixed for a fixed macroscopic point, including a physical spin-edge point \(|\xi|=\lambda\), so their polynomial constants remain subexponential in \(a\).

Equations (21)–(23) strengthen accordingly: positivity implies a full-row numerator cap with exponent \(\tau_{\rm spin}(\lambda,\xi)\), and an actual peak rate \(s>\tau_{\rm spin}(\lambda,\xi)\) forces

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log\mathcal D_a
\ge s-\tau_{\rm spin}(\lambda,\xi).
}
\tag{37}
$$

The parity argument in (33) is needed for this signed conclusion. Positivity alone would permit the simpler rowwise inequality \(\rho_{a,j}\le2\bar\rho_{a,j}\).

## Remaining slack at a low shaped boundary

At an interior macroscopic point \(E=\lambda a,\ j=\xi a+O(1)\), the canonical reserve exponent is

$$
S(\lambda,\xi)
=2\pi\bigl(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}\bigr).
\tag{38}
$$

The actual positive \(s=1\) numerator and the envelope in (8) have this same exponent away from the spin edge. In the cold region, the full-spin cap exceeds this exponent by

$$
\tau_{\rm spin}(\lambda,\xi)-S(\lambda,\xi)
=\frac{2\pi(1-r)^2}
 {\sqrt{(1+\lambda)^2-\xi^2}+\sqrt{2\lambda+2r}},
\qquad r=\sqrt{\lambda^2-\xi^2}\le1.
\tag{39}
$$

For a scalar point below \(a\), this becomes

$$
\boxed{
\tau(\lambda)-S(\lambda,0)
=2\pi(\sqrt\lambda-1)^2,
\qquad 0<\lambda<1.
}
\tag{40}
$$

At \(\lambda=0.15\),

$$
\begin{aligned}
S(0.15,0)&=4.866934411168335\ldots,\\
\tau(0.15)&=7.225663103256523\ldots,\\
\tau(0.15)-S(0.15,0)
&=2.358728692088190\ldots.
\end{aligned}
\tag{41}
$$

On the shaped boundary with \(B=ba\), one has \(\lambda=b+\xi^2/(4b)\) and \(S=4\pi\sqrt b\). For \(b<1\), the whole boundary is in the cold region. Writing \(u=\xi^2/(4b)\), the squared full-spin cap divided by \(4\pi^2\) is

$$
(1+\lambda)^2-\xi^2
=(1+b)^2+2(1-b)u+u^2.
\tag{42}
$$

Its smallest slack over the boundary is therefore still in the scalar row. The nonscalar pointwise comparison is sharper than the scalar-only thermal estimate, but it does not reduce this minimum slack.

The optimistic absolute-envelope excess \(0.331564\ldots\) at \(\delta=0.142351,\ \kappa=0.15\), computed in [original capacity](original-capacity.md), is much smaller than (41). Even if a true unsigned boundary peak with that excess were established, this thermal argument would not force a negative completed density. The absolute envelope itself remains an upper-bound model and supplies no such peak.

The distinction also applies to observing a repair \(h_a\) in a decomposition \(\rho_a=\rho_{0,a}+h_a\). A negative repair peak larger than the actual baseline directly proves negativity at that point. An unsigned repair peak can be passed to the theorem only after controlling the baseline and any remaining terms in the same full numerator. If the baseline has exponent at most \(S(\lambda,\xi)\), a repair peak above \(\tau_{\rm spin}(\lambda,\xi)\) retains its rate in the full sum and (37) applies. A peak between \(S\) and \(\tau_{\rm spin}\) has no such consequence here.

Analytic localization does not close this gap: it prevents an exponentially high peak from hiding in an exponentially narrow interval, but the canonical thermal budget still permits the larger cell mass in (7). Obtaining the reserve-scale threshold would require additional signed structure, a stronger local modular inequality, or a direct negative-peak estimate for the complete inverse-and-anchor response. Neither finite-band analyticity nor the first self-dual derivative supplies that missing input.
