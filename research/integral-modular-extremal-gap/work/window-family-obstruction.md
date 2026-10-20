# A lower window rejects the logarithmic transport

The explicit logarithmic-family compensator of [window-energy.md](window-energy.md) fails the actual full inverse-energy criterion. Its growing list of exact window cancellations and ordinary moments remains valid. A genuine window with a slightly smaller macroscopic parameter retains the low source while seeing an exponentially smaller transported contribution. The same argument rejects the fixed derivative alternative in that note.

Keep the transport parameters

$$
 \kappa=\frac3{20},\quad\beta=\frac9{25},\quad
 s=\frac{13}{50},\quad z=\frac{27}{100},\quad
 M=\left\lfloor\frac{\log a}{100}\right\rfloor,
 \tag{1}
$$

and any fixed ordinary-moment order $L\ge1$. For the exact transport, full MWK source, prescribed unit atom, and fixed threshold anchor,

$$
 \boxed{
 \liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{\beta a}(w)}
 \ge4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
 =8.322115084238\ldots
 >4\pi\sqrt\beta=7.539822368615\ldots .}
 \tag{2}
$$

This is a lower bound on the actual inverse energy, not merely on a majorant used to estimate it. It rejects this particular transport at $\kappa=.15$, but does not exclude all compensators in the allowed box or a sharper physical exterior method.

There is also an independent obstruction to the uniform complementary inverse condition proposed in the transport note. One additional small shifted window forces that inverse norm to have rate at least $4.523893421169\ldots$, exceeding the proposed sufficient rate $2.959307989923\ldots$. That result is proved below; the actual-source conclusion (2) uses the macroscopic lower window.

## Exact lower test on the same domain

For a fixed parameter

$$
 z<\gamma<\beta,
 \qquad
 f_\gamma(x)=4\pi\left[\sqrt{\gamma(\gamma-x)}-\gamma\right],
 \quad
 \Phi_\gamma(x)=4\pi\sqrt x+f_\gamma(x),
 \tag{3}
$$

use the genuine all-spin null window $V_{\gamma a}$ from [correlated-energy.md](correlated-energy.md), with the unchanged Bessel seed order $32$. Compress it to the original domain, not to its own window scale:

$$
 G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a},
 \quad W_\gamma=V_{\gamma a}-G_\gamma,
 \quad q_\gamma=-RG_\gamma=V_{\gamma a}+RW_\gamma.
 \tag{4}
$$

The last identity follows from $(I+R)V_{\gamma a}=0$; it applies to compact source evaluations using the convergent null-window identities. Every point in $\Omega_{\beta a}^{\,c}$ has energy at least $\beta a>\gamma a$. Hence the discarded part lies entirely in the oscillatory Bessel region. Its weighted $L^1$ and $L^2$ bounds, kernel symmetry, and positivity give

$$
 Q(G_\gamma)=Q(W_\gamma)
 \le\operatorname{poly}_\gamma(a)e^{-8\pi\gamma a},
 \tag{5}
$$

$$
 |(RW_\gamma)_J(E)|
 \le\operatorname{poly}_\gamma(a)\sqrt E\,e^{-4\pi\gamma a}
 \quad(0\le E\le za,\ |J|\le E).
 \tag{6}
$$

The harmless square-root factor includes the compact-column scalar vanishing at zero. Equations (5)–(6) are the original oscillatory-tail bounds with a smaller integration region. There is no intervening nonoscillatory strip.

On a fixed compact subinterval of $0<x<\gamma$, the actual Bessel asymptotic is

$$
 (V_{\gamma a})_J(ax)
 =a\,c_\gamma(x)e^{af_\gamma(x)}(1+O_\gamma(a^{-1})),
 \qquad c_\gamma(x)>0.
 \tag{7}
$$

It is independent of the spin. Equation (6) is exponentially smaller than (7) on the target and on a neighborhood of $x=\kappa$. Uniform absolute bounds with the same exponential factor hold throughout the low source.

## The full low source survives

Put

$$
 \sigma=\mu_L^{\rm MWK}-\delta_{(\kappa a,0)},
 \qquad \nu=-\sigma+w\,d\omega.
 \tag{8}
$$

For every fixed $\gamma\in(z,\beta)$,

$$
 \int q_\gamma\,d\sigma
 =\exp\left[(\Phi_\gamma(\kappa)+o(1))a\right]>0
 \quad\text{eventually}.
 \tag{9}
$$

Here and below the displayed positive exponential equality specifies the logarithmic rate and eventual sign. To prove it, first use the positive denominator-one MWK measure. The source phase is strictly increasing:

$$
 \Phi_\gamma'(x)
 =\frac{2\pi}{\sqrt x}
   -2\pi\sqrt{\frac{\gamma}{\gamma-x}}>0
 \quad(0<x\le\kappa),
 \tag{10}
$$

because $\kappa<z/(1+z)\le\gamma/(1+\gamma)$. The scalar source row in a fixed physical interval just below $\kappa a$ gives the lower exponent in (9), by (7). All source rows near that endpoint have the same positive leading sign. The all-spin entropy estimate supplies the matching upper exponent; all energies bounded away from the endpoint have a strict phase deficit. A possible sign change of the window near zero therefore cannot cancel the endpoint contribution.

The full MWK remainder has the strictly smaller upper rate

$$
 \max_{0\le x\le\kappa}
       \left[2\pi\sqrt x+f_\gamma(x)\right]
 <\Phi_\gamma(\kappa).
 \tag{11}
$$

Indeed, $\Phi_\gamma$ has its unique maximum at $\kappa$, and the remainder loses $2\pi\sqrt x$ at every $x>0$; its value at zero is $0<\Phi_\gamma(\kappa)$. Compactness makes the strict gap uniform for a fixed $\gamma$. The prescribed atom has rate $f_\gamma(\kappa)$, also strictly smaller. Finally, integrating (6) against the full low source gives upper rate $4\pi\sqrt\kappa-4\pi\gamma$, below the rate in (9) by $4\pi\sqrt{\gamma(\gamma-\kappa)}$. These facts prove (9) for the actual signed measure, without identifying its atom with an $L^2$ density.

## The transport cannot follow the lower scale

The proved pointwise estimate (27) in the transport note implies

$$
 |w_J(at)|
 \le\operatorname{poly}_L(a)
 \exp\left[a\{A_j(\kappa)+f_\beta(\kappa)-f_\beta(t)\}\right],
 \quad
 A_j(x)=2\pi(\sqrt{x+j}+\sqrt{x-j}),
 \quad j=J/a,
 \tag{12}
$$

for $s\le t\le z$, $|J|\le\kappa a$. All dependence on the exact feature Gram, ordinary block, and logarithmic dimension has already been included in its polynomial factor. The fixed derivative version has the same estimate.

Define $\Delta_\gamma(x)=f_\gamma(x)-f_\beta(x)$. Since $\gamma<\beta$,

$$
 \Delta_\gamma'(x)
 =-2\pi\left[
       \sqrt{\frac{\gamma}{\gamma-x}}
       -\sqrt{\frac{\beta}{\beta-x}}\right]<0
 \quad(0<x<\gamma).
 \tag{13}
$$

Combining (6)–(7), (12), $A_j(\kappa)\le4\pi\sqrt\kappa$, and the polynomial all-spin target volume gives

$$
 \left|\int q_\gamma w\,d\omega\right|
 \le\operatorname{poly}_{\gamma,L}(a)
 \exp\left[a\{\Phi_\beta(\kappa)+\Delta_\gamma(s)\}\right].
 \tag{14}
$$

The source rate from (9) is

$$
 \Phi_\gamma(\kappa)
 =\Phi_\beta(\kappa)+\Delta_\gamma(\kappa).
 \tag{15}
$$

Thus (13) gives a strict exponential gap

$$
 d_\gamma
 :=\Delta_\gamma(\kappa)-\Delta_\gamma(s)>0.
 \tag{16}
$$

This comparison uses an absolute upper bound on the entire transported contribution. No sign theorem for its Gram coefficients or its spin rows is needed. It also shows that the conclusion holds for any other compensator supported on this target and satisfying (12) with a subexponential prefactor.

By kernel symmetry, (8)–(9), and (14)–(16),

$$
 |\langle G_\gamma,R_\Omega\nu\rangle|
 =\left|\int q_\gamma\,d\sigma
             -\int q_\gamma w\,d\omega\right|
 =\exp\left[(\Phi_\gamma(\kappa)+o(1))a\right].
 \tag{17}
$$

For the concrete choice $\gamma=7/20$, the source rate is $3.793453848969\ldots$, the upper transport rate is $3.769893719578\ldots$, and $d_\gamma=0.023560129390\ldots$. The [rational constant checker](window-family-obstruction-check.py) proves $d_\gamma>0.0235$.

## Actual inverse energy and fixed anchor

Energy Cauchy–Schwarz in the fixed operator $P=P_{\Omega_{\beta a}}$, together with (5) and (17), yields

$$
 \liminf_{a\to\infty}\frac1a
       \log\|P^{-1/2}R_\Omega\nu\|
 \ge\Phi_\gamma(\kappa)+4\pi\gamma
 =4\pi\left[\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}\right].
 \tag{18}
$$

The exact initialization objective is

$$
 \mathcal J_{\beta a}(w)
 =\|P^{-1/2}R_\Omega\nu\|^2
       +Q(\theta)|6-z_\nu|^2.
 \tag{19}
$$

Its second term is nonnegative. Thus (18) already gives an actual root-energy lower rate $8.191683563994\ldots>7.539822368615\ldots$ at the concrete $\gamma=7/20$.

More strongly, (18) holds for every fixed $\gamma\in(z,\beta)$. The compensator, compression operator, and threshold anchor are unchanged as $\gamma$ varies; only the test function changes. Take the supremum of these lower bounds as $\gamma\uparrow\beta$ to obtain (2). Constants in (5)–(17) need not be uniform in this limit: each fixed $\gamma$ first gives its own asymptotic lower bound on the same left side. This avoids changing any anchor after $a$ or using a shrinking asymptotic gap in (16).

The obstruction explains why exactly matching many nearby windows did not improve the actual energy. The constructed family tracks parameters $\beta+m/a$ with $m=O(\log a)$, while its pointwise transport envelope still belongs to the single scale $\beta$. A fixed lower scale has a different decay across the separated source and target intervals. All its low-source overlap remains at leading exponential order.

## Capacity of the full target box

Every test in this proof whose individual energy lower rate exceeds the cap still has enough capacity in the full allowed box. To see this, the scalar target row alone gives

$$
 \lim_{a\to\infty}\frac1a
 \log\int_{sa}^{za}\frac{H_{a,0}(E)}4
                         |q_{\gamma,0}(E)|\,d\omega_0(E)
 =\max_{s\le t\le z}\Phi_\gamma(t).
 \tag{19a}
$$

The rate in (18) exceeds $4\pi\sqrt\beta$ precisely when

$$
 \gamma>\gamma_E
 :=\frac{\kappa+
       \sqrt{\kappa^2+4(\sqrt\beta-\sqrt\kappa)^2}}2
 =0.300537133206\ldots.
 \tag{19b}
$$

For each fixed $t>\kappa$, the surplus $\Phi_\gamma(t)-\Phi_\gamma(\kappa)$ is strictly increasing in $\gamma$: differentiating its two square-root terms reduces to the fact that $(2\gamma-x)/\sqrt{\gamma(\gamma-x)}$ increases with $x>0$. The constant checker proves $\gamma_E>3/10$ and

$$
 \Phi_{3/10}(s)-\Phi_{3/10}(\kappa)>\frac14.
 \tag{19c}
$$

Thus every cap-violating $\gamma$ in this argument has full-box capacity surplus greater than $a/4$ in the exponent. A scalar correction proportional to $(H_{a,0}/4)\operatorname{sgn}q_{\gamma,0}$ on the target can cancel that one actual projection using an exponentially small fraction of the box. This does not prove simultaneous control of a macroscopic family. It identifies why the obstruction is specific to the envelope (12), and motivates transporting source mass across genuinely different window scales.

## The uniform complementary inverse criterion also fails

There is an independent obstruction to condition (35) in the transport note. Extend the small-shift family by one window, to $G_{M+1}$. On the scalar target, the ordinary $L^2$ Gram of $v_{\beta a+m}/v_{\beta a}$ has the same exponential-monomial lower bound as before, with one extra index. Consequently, for every coefficient vector $c\in\mathbb R^{M+2}$,

$$
 \left\|\sum_{m=0}^{M+1}c_mG_m\right\|^2
 \ge e^{2f_\beta(z)a-o(a)}\|c\|_2^2,
 \qquad
 Q\!\left(\sum_{m=0}^{M+1}c_mG_m\right)
 \le e^{-8\pi\beta a+o(a)}\|c\|_2^2.
 \tag{20}
$$

For the first inequality, restrict to $s\le E/a\le z$ in the scalar row, where $d\omega_0=dx/x$. The positive base amplitude is bounded below by a fixed power of $a$ times $e^{af_\beta(z)}$. The relative shifted-window errors are $O((M+2)^2/a)$, so the same perturbed polynomial Gram proof applies to the actual window ratios. Its lower bound loses only a fixed power of $a$. The second inequality follows from positivity, Cauchy–Schwarz for $Q$, and the uniform diagonal energy bounds.

There is a nonzero combination of these $M+2$ independent vectors orthogonal to $\mathcal W_a=\operatorname{span}(G_0,\ldots,G_M)$. Its Rayleigh quotient in the complement is at most

$$
 \exp\left[-(8\pi\beta+2f_\beta(z))a+o(a)\right].
 \tag{21}
$$

The exact complementary Schur operator $\mathcal P_\perp$ is no larger than the ordinary compression of $P$. Therefore

$$
 \boxed{
 \liminf\frac1a\log\|\mathcal P_\perp^{-1}\|
 \ge8\pi\beta+2f_\beta(z)
 =8\pi\sqrt{\beta(\beta-z)}
 =4.523893421169\ldots .}
 \tag{22}
$$

This exceeds the proposed sufficient uniform exponent $2.959307989923\ldots$. It rules out that uniform complementary-operator estimate even without examining the actual source.

The two conclusions have different scopes. Equation (22) rejects a uniform operator estimate; equation (2) rejects the actual source produced by the explicit transport and every other transport satisfying (12). Neither is a universal modular separator or a proof that the sufficient energy cap cannot be reached by a different bounded compensator. The separate [upper-window endpoint calculation](window-endpoint.md) remains an ancillary exact residual formula; it is not needed for either conclusion here.
