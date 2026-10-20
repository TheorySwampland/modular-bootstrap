# Positive-resolvent Padé transport

The complete signed real spectrum can be treated by one positive Stieltjes function. Its Frobenius–Padé denominator removes the first \(m\) unwanted Fourier coefficients beyond those required by the transport, while the transport itself still uses only \(m+O(1)\) moments. This replaces prescribed real-pole capture by a denominator chosen from the whole actual spectrum.

For \(m=\lfloor a/5\rfloor\), the construction below is an actual full-source compensator with the rigorous box bound

$$
\boxed{
|w^{\mathrm P}|\le\operatorname{poly}(a)e^{-\eta_{\mathrm P}a}H_a,
\qquad
\eta_{\mathrm P}>.00022 .
}
\tag{1}
$$

Its complete normalized derivative-window pairing satisfies the upper bound

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\left|e^{4\pi\beta a}
\langle\dot G,\mathbf1_{\Omega_{\beta a}}R\nu^{\mathrm P}\rangle\right|
\le
R_{\mathrm P}
=8.32211508423\ldots-\frac25\operatorname{arcosh}\frac{29}{13}
=7.74572221646\ldots .
}
\tag{2}
$$

This is an upper bound on the actual aggregate pairing, including all spins, the full MWK source, the unit atom, and the physical small-source cutoff. It is still above the required cap \(4\pi\sqrt\beta=7.53982236861\ldots\). It is not an upper bound on the full inverse energy or its threshold-anchor coordinate.

The [entry](../ENTRY.md) was read in full. The new companion [resolvent-orthogonality.md](resolvent-orthogonality.md) proves the exact residue sign theorem, the weighted Padé theorem, and the transport identity. This note proves (1), supplies a stronger finite-error estimate, and identifies exactly what a sharper asymptotic estimate would need to control.

## Actual positive resolvent

Keep the wide target and source parameters

$$
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},
\quad
\xi(x)=\frac{x-c}{d},\quad p_0=\frac{21}{5}.
\tag{3}
$$

Let \(p_{n,a}\) be every real zero above \(B=\beta a\) of the entire window, in target coordinates. The companion theorem strengthens the previous velocity asymptotic to the exact factorization

$$
r_{n,a}:=-E_n'(\beta a)/d
=(p_{n,a}-q_a)h_{n,a},
\qquad
q_a=\frac{93}{5}+O(a^{-1}),
\qquad
h_{n,a}=\beta^{-1}(1+O(a^{-1}))>0,
\tag{4}
$$

uniformly over the complete infinite spectrum. There is exactly one real residue sign change. The proof uses the explicit rational zero-velocity function and a uniform derivative bound on the whole positive half-line, rather than checking signs at selected poles.

Define

$$
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},
\qquad
F_a(\xi)=\int\frac{d\mu_a(p)}{p-\xi}.
\tag{5}
$$

The zero count \(p_{n,a}\asymp1+(n/a)^2\) implies

$$
\int\frac{d\mu_a(p)}{1+p}\le Ca .
\tag{6}
$$

Thus \(F_a\) is a positive Stieltjes function, even though \(\mu_a\) has infinite total mass.

Let \(L_a\) contain the two nonzero origin zeros and every nonreal window zero, with multiplicity, as in the previous finite augmentation. Its degree \(k\le68\) is even. It is positive on the target and on the retained source \(E>2\). The exact genus-zero logarithmic derivative is

$$
\boxed{
\ell_a(\xi)=C_a+\frac{J_a(\xi)}{L_a(\xi)}
+(q_a-\xi)F_a(\xi),
\qquad \deg J_a\le k-1 .
}
\tag{7}
$$

The scalar \(C_a\) includes the convergent regularization of the infinite real product. Neither \(C_a\) nor \(J_a/L_a\) will be estimated: the transport removes them exactly.

## Whole-spectrum denominator

For each \(m\), use the positive target weight

$$
d\rho_a(x)=L_a(x)(q_a-x)\,dx,\qquad -1\le x\le1 .
\tag{8}
$$

Its density has uniform positive upper and lower bounds for all sufficiently large \(a\). Let \(Q_{m,a}\) be monic of degree \(m\), and \(A_{m,a}\) have degree at most \(m\), satisfying

$$
\int_{-1}^1
\bigl[Q_{m,a}(x)F_a(x)-A_{m,a}(x)\bigr]P(x)\,d\rho_a(x)=0
\qquad(\deg P\le2m).
\tag{9}
$$

The companion proof establishes existence and uniqueness directly for the noncompact measure (5). Every zero of \(Q_{m,a}\) is simple, real, and greater than \(p_0\).

The error \(Q_{m,a}F_a-A_{m,a}\) has exactly \(2m+1\) simple zeros \(x_{j,a}\in(-1,1)\). Set

$$
W_{m,a}(\xi)=\prod_{j=1}^{2m+1}(\xi-x_{j,a}).
\tag{10}
$$

The exact whole-spectrum error is

$$
\boxed{
F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}
=
\frac{W_{m,a}(\xi)}{Q_{m,a}(\xi)^2}
\int\frac{Q_{m,a}(p)^2}
{(p-\xi)W_{m,a}(p)}\,d\mu_a(p).
}
\tag{11}
$$

For \(\xi<-1\), the integral is strictly positive and \(W_{m,a}(\xi)<0\). Equation (11) therefore fixes the sign of the complete aggregate error. It includes the cancellations among individual real-pole responses exactly.

Frobenius–Padé approximation is an established construction, and its limiting zero measures are governed by coupled equilibrium problems in the fixed-measure setting. The [primary analysis by Aptekarev, Bogolubsky, and Yattselev](https://arxiv.org/abs/1605.09672) treats separated compact intervals with analytic densities. Those hypotheses do not cover the present unbounded, discrete, \(a\)-dependent measure, so its asymptotic rate theorem is not applied here. All finite-\(a\) identities used in this note are proved in the companion.

## Exact physical transport

Put

$$
D_{m,a}=L_aQ_{m,a},\qquad
n=m+k+1,\qquad m\ge k+1 .
\tag{12}
$$

The additional one degree handles the factor \(q_a-\xi\). With ordinary Legendre projection \(\Pi_n\), equations (7)–(9) give

$$
\boxed{
\ell_a-\frac{\Pi_n(D_{m,a}\ell_a)}{D_{m,a}}
=(q_a-\xi)
\left(F_a-\frac{A_{m,a}}{Q_{m,a}}\right).
}
\tag{13}
$$

Indeed the finite rational terms in (7), after multiplication by \(D_{m,a}\), are polynomials of degree at most \(n\). The remaining difference is
\(L_a(q_a-\xi)(Q_{m,a}F_a-A_{m,a})\), which is orthogonal to every ordinary polynomial of degree at most \(2m\), and \(n\le2m\).

Use the full source

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)},\qquad
\sigma_>=\mathbf1_{E>2}\sigma,\qquad
q_{\beta,J}=-(R\mathbf1_{\Omega_{\beta a}}V_{\beta a})_J.
\tag{14}
$$

The new actual-kernel correction is

$$
\boxed{
w^{\mathrm P}_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_{m,a}(\xi(E/a))}{q_{\beta,J}(E)}
\int_{y>2}
K_n(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{D_{m,a}(\xi(y/a))}
\,d\sigma_J(y).
}
\tag{15}
$$

It is supported on the same physical target \(sa<E<za\) and source rows. The full initialization is
\(\nu^{\mathrm P}=-\sigma+w^{\mathrm P}d\omega\); the block \(E\le2\) remains present. The kernel gives exact moments against \(q_{\beta,J}p(\xi)/D_{m,a}\) for every \(\deg p\le n\).

There is no denominator zero on the target or the integration domain. The finite origin factors are protected by the cutoff, the nonreal factors are separated from the physical intervals, and every zero of \(Q_{m,a}\) is to their right. No prescribed subset of real zeros is captured.

## Certified box degree

For a target point \(u\in[-1,1]\), a source point \(\xi\le-p_0\), and any zero \(\zeta>p_0\) of \(Q_{m,a}\),

$$
0<\frac{\zeta-u}{\zeta-\xi}\le1.
\tag{16}
$$

Hence \(|Q_{m,a}(u)/Q_{m,a}(\xi)|\le1\). The corresponding ratio of \(L_a\) is polynomially bounded after the fixed cutoff. With

$$
f_\beta(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\qquad
\Phi(x)=4\pi\sqrt x+f_\beta(x),\qquad
g(x)=\operatorname{arcosh}\frac{c-x}{d},
\tag{17}
$$

the same all-spin entropy estimate as in the earlier weighted transport gives the amplitude exponent

$$
\max_{0\le x\le\kappa}\bigl[\Phi(x)+\lambda g(x)\bigr]
-\min_{s\le t\le z}\Phi(t),
\qquad \lambda=\lim m/a .
\tag{18}
$$

At \(\lambda=1/5\), the source phase is strictly increasing:
\(\Phi'(x)>7\pi/3\) and \(\lambda|g'(x)|<2\). The target phase is concave and has its smaller endpoint at \(s\). Thus the margin is

$$
\eta_{\mathrm P}
=\Phi(s)-\Phi(\kappa)-\frac15g(\kappa)
=.000276517967\ldots .
\tag{19}
$$

A strict rational comparison follows from the earlier proved wide-band certificate:
\(\Phi(s)-\Phi(\kappa)-.18g(\kappa)>.0425\) and \(g(\kappa)<2.114\). Therefore

$$
\eta_{\mathrm P}>.0425-.02(2.114)=.00022 .
\tag{20}
$$

Taking \(m=\lfloor a/5\rfloor\) proves (1), including the full signed source. The fixed exceptional degree and the additional projection degree contribute only polynomial factors. In particular, the new denominator is used at a rigorously admissible linear degree before any denominator-distribution asymptotic is assumed.

## A finite Chebyshev error bound

The square in (11) has a stronger variational interpretation than its monic norm. Fix \(\xi<-1\). Orthogonality of \(Q_{m,a}\) with respect to \(d\mu_a/W_{m,a}\) implies

$$
\boxed{
\frac1{Q_{m,a}(\xi)^2}
\int\frac{Q_{m,a}(p)^2}
{(p-\xi)W_{m,a}(p)}\,d\mu_a(p)
=
\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int\frac{P(p)^2}
{(p-\xi)W_{m,a}(p)}\,d\mu_a(p).
}
\tag{21}
$$

To verify this, subtract \(Q_{m,a}(p)/Q_{m,a}(\xi)\) from any competitor. The difference is \((p-\xi)S(p)\), with \(\deg S\le m-1\); the cross term vanishes by orthogonality. All integrals converge under (6).

Let \(T_m\) be the Chebyshev polynomial and put

$$
\mathfrak a(\xi)
=1+\frac{2(p_0-1)}{1-\xi}.
\tag{22}
$$

Choose the explicit polynomial competitor

$$
P_\xi(p)=
\left(\frac{p-1}{\xi-1}\right)^m
\frac{
T_m\!\left(\frac{2(p_0-1)}{p-1}-1\right)
}{
T_m\!\left(\frac{2(p_0-1)}{\xi-1}-1\right)
}.
\tag{23}
$$

Multiplication by \((p-1)^m\) clears all inverse powers, so \(P_\xi\) is a polynomial of degree at most \(m\), and \(P_\xi(\xi)=1\). For \(p\ge p_0\), the numerator argument lies in \([-1,1]\), while the denominator has absolute value \(T_m(\mathfrak a(\xi))\). Also

$$
W_{m,a}(p)\ge(p-1)^{2m+1},\qquad
|W_{m,a}(\xi)|\le(1-\xi)^{2m+1}.
\tag{24}
$$

Equations (11), (21), and (23) yield

$$
\begin{aligned}
\left|F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right|
&\le
\frac{1-\xi}{T_m(\mathfrak a(\xi))^2}
\int\frac{d\mu_a(p)}{(p-\xi)(p-1)}\\
&\le
Ca\,T_m(\mathfrak a(\xi))^{-2}
\end{aligned}
\tag{25}
$$

uniformly over the retained source. This estimate uses every actual real pole and weight, with no replacement by a continuous measure.

At the source endpoint \(\xi_\kappa=-p_0\),

$$
\mathfrak a(\xi_\kappa)
=1+\frac{2(p_0-1)}{p_0+1}
=\frac{29}{13}.
\tag{26}
$$

Since \(T_m(\cosh h)=\cosh(mh)\), define

$$
\varepsilon_a
=(q_a+p_0)
\left|F_a(-p_0)-\frac{A_{m,a}(-p_0)}{Q_{m,a}(-p_0)}\right|>0 .
\tag{27}
$$

For \(m=\lfloor a/5\rfloor\),

$$
\boxed{
\varepsilon_a
\le\operatorname{poly}(a)
\exp\!\left\{-\frac25
\operatorname{arcosh}\frac{29}{13}\,a\right\}.
}
\tag{28}
$$

The decay exponent here is \(.576392867770\ldots\). It is a rigorous lower bound on the amount of decay, not a claimed exact rate.

## Full-source normalization

Let \(\mathcal E_a(\xi)\) denote the residual in (13). It is strictly negative throughout the retained source, and \(|\mathcal E_a(-p_0)|=\varepsilon_a\). The positive integral in (11) gives a useful comparison for \(\xi\le-p_0\):

$$
\frac{|\mathcal E_a(\xi)|}{\varepsilon_a}
\le
C\left(\frac{-\xi-1}{p_0-1}\right)^{2m+1}.
\tag{29}
$$

Indeed \(Q_{m,a}(\xi)^2\ge Q_{m,a}(-p_0)^2\), the integral factor decreases as \(\xi\) moves left, and
\((x_j-\xi)/(x_j+p_0)\le(-\xi-1)/(p_0-1)\) for each target zero \(x_j\in[-1,1]\). The factor \(q_a-\xi\) has a uniformly bounded ratio.

In physical source coordinates the extra exponent is

$$
\frac25\log\frac{s-x}{s-\kappa}.
\tag{30}
$$

The normalized leading-source phase remains strictly increasing:

$$
\frac{d}{dx}
\left[
\Phi(x)+\frac25\log\frac{s-x}{s-\kappa}
\right]
>
\frac{7\pi}{3}-\frac{2/5}{s-\kappa}
=\frac{7\pi}{3}-5>0 .
\tag{31}
$$

Thus the full all-spin denominator-one source is bounded above by
\(\varepsilon_a\exp\{\Phi(\kappa)a+o(a)\}\). A scalar-row fixed physical-width interval below \(\kappa a\) gives the matching lower bound: the logarithmic derivative of the error in (11) is \(O(m)\) on a compact source neighborhood, so the error changes by only a fixed factor on such an interval.

The MWK remainder has the same estimate with its source entropy reduced from \(4\pi\sqrt x\) to \(2\pi\sqrt x\). Equation (31) and compactness give a strict relative exponential deficit. The unit atom has no source entropy and also has a strict deficit. Therefore the raw complete source pairing obeys

$$
\boxed{
\mathcal T_a^{\mathrm P}
:=\sum_J\int_{E>2}
v_{\beta a}(E)\mathcal E_a(\xi(E/a))\,d\sigma_J(E)
=-\varepsilon_a
\exp\{\Phi(\kappa)a+o(a)\}.
}
\tag{32}
$$

This identity expresses the whole source asymptotic in terms of the exact endpoint error \(\varepsilon_a\), without assuming that \(\log\varepsilon_a/a\) has a limit. It also proves that the positive square formula controls the complete signed source, not just the scalar density or one isolated pole.

## Actual pairing and limitation

Let

$$
\dot G=
\left.\partial_\gamma
\bigl[\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\bigr]
\right|_{\gamma=\beta},
\qquad
h^{\mathrm P}=\mathbf1_{\Omega_{\beta a}}R\nu^{\mathrm P}.
\tag{33}
$$

The same complete replacement argument used for the rational transports applies to (15). The only large-degree denominator ratio is bounded by one in (16). The normalized replacement error therefore has rate at most

$$
L_{\mathrm P}
=\Phi(\kappa)+\frac15g(\kappa)-f_\beta(z)
=6.61228092010\ldots<6.613 .
\tag{34}
$$

The fixed block \(E\le2\) has actual augmented-energy rate below \(4.524\), using the same fixed shaped anchor and \(q=4\pi+10^{-6}\) chosen before taking \(a\to\infty\). Consequently

$$
\boxed{
e^{4\pi\beta a}\langle\dot G,h^{\mathrm P}\rangle
=-\varepsilon_a\exp\{R_0a+o(a)\}
+O\!\left(e^{L_{\mathrm P}a+o(a)}\right),
\qquad
R_0=4\pi\beta+\Phi(\kappa)
=8.32211508423\ldots .
}
\tag{35}
$$

Equations (28) and (35) prove (2). The transfer error is strictly below both the cap and the displayed derivative-pairing upper bound.

To certify this one derivative direction below the cap, it would suffice to sharpen the actual Padé estimate to

$$
\limsup_{a\to\infty}\frac1a\log\varepsilon_a
<
-\bigl(R_0-4\pi\sqrt\beta\bigr)
=-.78229271562\ldots .
\tag{36}
$$

The finite Chebyshev estimate proves only \(-.57639286777\ldots\). The gap is quantitative and concerns a positive, explicitly defined quadratic integral, rather than uncontrolled signs in an infinite residue sum.

Even (36) would control only this derivative-window observable. The actual objective remains

$$
\mathcal J_{\beta a}(w^{\mathrm P})
=\|P_{\beta a}^{-1/2}h^{\mathrm P}\|^2
+Q(\theta)|6-z_{\nu^{\mathrm P}}|^2 .
\tag{37}
$$

No upper bound for the other inverse-energy directions or the normalized threshold coordinate follows from (35). Ordinary row masses and the scalar square-root moment have not been restored, so the finite arithmetic and threshold terms also remain part of the actual problem.

## Separate continuous model

There is a useful analytic proxy, but its favorable exponent is not a theorem about (15). Replace the discrete Stieltjes function by
\(F_{\mathrm c}(\xi)=(p_0-\xi)^{-1/2}\), and replace weighted Fourier–Padé approximation by ordinary Taylor Padé at \(\xi=0\).

Writing \(y=\sqrt{1-\xi/p_0}\), the diagonal approximant to \(1/y\) is

$$
\frac{(1+y)^{2m+1}-(1-y)^{2m+1}}
{y\bigl[(1+y)^{2m+1}+(1-y)^{2m+1}\bigr]}.
\tag{38}
$$

Its denominator zeros have limiting distribution
\(p=p_0\sec^2\theta\), with \(\theta\) uniform on \((0,\pi/2)\). At \(\xi=-p_0\), its error decay per denominator degree is
\(4\log(1+\sqrt2)=2\operatorname{arcosh}3\). More explicitly, with

$$
G_{\mathrm c}=\operatorname{arcosh}3=1.76274717403\ldots,
\tag{39}
$$

the decay exponent is \(2\lambda G_{\mathrm c}\) for \(m/a\to\lambda\).

For that denominator distribution, the left-target box cost per degree would be

$$
b_{\mathrm c}
=g(\kappa)
-2\log
\frac{\sqrt{p_0}+\sqrt{2p_0}}
{\sqrt{p_0}+\sqrt{p_0+1}}
=1.84693198312\ldots .
\tag{40}
$$

The formal zero-reserve degree and corresponding normalized rate are

$$
\lambda_{\mathrm c}
=\frac{\Phi(s)-\Phi(\kappa)}{b_{\mathrm c}}
=.22904263287\ldots,
\qquad
R_0-2\lambda_{\mathrm c}G_{\mathrm c}
=7.51462657657\ldots .
\tag{41}
$$

Thus this proxy has a small strict gap below the cap, and a slightly smaller degree would leave a positive formal box reserve. It cannot be substituted into (35): Taylor Padé is not the weighted Fourier–Padé projection implemented by the transport, and the actual discrete measure varies with \(a\) on the same scale as the degree. The continuous proxy does not estimate the full inverse or the anchor either.

## Denominator-potential requirement

The bound by one in (16) deliberately discards the exponential gain from finite denominator zeros. If \(\zeta_{j,a}>p_0\) are the zeros of \(Q_{m,a}\), define

$$
\begin{aligned}
\mathcal G_a
&=\frac1a\sum_{j=1}^m
\log\frac{\zeta_{j,a}+p_0}{\zeta_{j,a}+1}\\
&=\int_1^{p_0}\frac1a
\sum_{j=1}^m\frac{dt}{\zeta_{j,a}+t}.
\end{aligned}
\tag{42}
$$

For any proposed degree \(m/a\to\lambda\le.24\), the exact source phase remains increasing and the weighted target phase remains concave, independently of the zero distribution. Indeed, the source derivative is bounded below by \(7\pi/3-2.4\), while the positive target curvature contributed by the denominator is at most
\(.24/[d^2(p_0-1)^2]=37.5<43\). The smaller target endpoint remains \(s\). Consequently the available box margin is at least

$$
\Phi(s)-\Phi(\kappa)-\lambda g(\kappa)
+\liminf_{a\to\infty}\mathcal G_a .
\tag{43}
$$

A quantitative finite-root fraction would give a direct sufficient bound. If at least a fraction \(\vartheta\) of the \(m\) zeros satisfies \(\zeta_{j,a}\le P\), then

$$
\liminf\mathcal G_a
\ge\lambda\vartheta
\log\frac{P+p_0}{P+1}.
\tag{44}
$$

For reference, the required mean gain \(\mathcal G_a/\lambda\) to obtain a positive margin is approximately \(.099338\), \(.274504\), and \(.351139\) at degrees \(.21a\), \(.23a\), and \(.24a\), respectively. Positivity alone proves none of these lower bounds; the positive measure and orthogonality must supply the required root distribution. The single-fraction bound can also be weak compared with integrating several finite-root ranges in (42).

The useful next quantitative problem is to prove compatible bounds on (42) and the actual square integral in (11). The positive measure, unique approximant, exact full-source normalization, and certified initial box degree are already available. No improved \(\kappa\) or \(\gamma_{\mathbb Z}\) is claimed.
