# An actual radial obstruction to the present compensator

The present Padé compensator fails the required full inverse estimate. A high Taylor coefficient of its complete signed radial source forces a large response on a real interval of genuine windows. Polynomial truncation and an endpoint derivative inequality retain every cancellation in the analytic response; no lower bound is inferred from a modulus envelope or from one isolated residue.

The conclusion applies both to the original unit-atom module source \(h^{\mathrm B}\) and to the modified large-multiplicity source \(\widetilde h\) of [the augmentation theorem](augmented-source-module.md). With \(\delta=10^{-6}\) and \(G_{\gamma,a}=\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\), it is

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log
\sup_{\beta-\delta\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},h_a\rangle|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
>7.88>4\pi\sqrt\beta ,
\qquad
h_a\in\{h_a^{\mathrm B},\widetilde h_a\}.
}
\tag{1}
$$

Consequently the actual inverse norm of either source has the same strict lower obstruction. The maximizing real parameter may depend on \(a\); no fixed-\(\gamma\) lower limit is claimed. This excludes these particular compensators from the desired full inverse estimate. It does not bound the optimal gap or exclude a different compensator.

The [entry](../ENTRY.md) was read in full. The new analytic input is the complete turning coefficient proved in [radial-turning-coefficient.md](radial-turning-coefficient.md), which uses the source concentration lemma below. The analytic disk and whole-source amplification bounds are those already proved in [fixed-radial-window.md](fixed-radial-window.md). The source multiplicity estimate is from [large-multiplicity-derivative.md](large-multiplicity-derivative.md). The argument below does not run a numerical certificate.

## Common source convention

Keep

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad c=.255,\quad d=.025,
\quad \epsilon_0=.001,\quad p_0=4.2,\\
\lambda=.227,\quad \rho=.0001,\quad
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad \nu=\lambda+2\rho=.2272,\\
\xi(x)=\frac{x-c}{d},\quad u(x)=-\xi(x),\quad
t(\xi)=\frac{c+d\xi}{\beta}-1,\quad
\Lambda=4\pi\beta a .
\end{gathered}
\tag{2}
$$

Write \(D=L_a\mathcal P_\Lambda t^KQ_{m,a}\), \(n=m+\deg L_a+2K+68\). To handle both sources with one notation, let

$$
(\widehat D,\widehat n,\widehat M)=
\begin{cases}
(D,n,1),&\text{original module},\\
(A_aD,n+140,M(a)),&\text{modified source},
\end{cases}
\qquad
A_a(\xi)=(c+d\xi)\mathcal P_\Lambda(t(\xi)).
\tag{3}
$$

Thus \(\widehat n/a\to\nu\). The finite normalized factors have polynomial size and inverse size on the retained source and target. They have fixed sign on the source interval and uniformly bounded logarithmic derivatives in the scaled coordinate. The growing roots of \(\widehat D\) are at or to the right of \(p_0\); its factor \(t^K\) also has its root there.

Set

$$
\begin{gathered}
\widehat\sigma_a=
\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\widehat M\delta_{(\kappa a,0)},\qquad
\widehat\sigma_{>,a}=\mathbf1_{E>\epsilon_0a}\widehat\sigma_a,\\
\mathscr L_{\widehat D}F
=F-\frac{\Pi_{\widehat n}(\widehat DF)}{\widehat D},\qquad
\mathcal R_{\gamma,a}(\xi)=
\frac{\widetilde v_{\gamma a}(a(c+d\xi))}
{\widetilde v_{\beta a}(a(c+d\xi))},\\
\mathcal B_a(\gamma)
=\sum_J\int v_{\beta a}(E)
\mathscr L_{\widehat D}\mathcal R_{\gamma,a}(\xi(E/a))
\,d\widehat\sigma_{>,a,J}(E).
\end{gathered}
\tag{4}
$$

Every spin row, the full signed MWK remainder, and the selected atom are present in (4). Throughout the real interval used in (1), the retained source and target lie below both turning points, so the entire interior formulas in (4) equal the physical windows there.

## Complete source concentration

This section proves the source fact used by the turning-coefficient theorem. It also removes the unknown normalized source-prefactor derivative from the stationary equation in [radial-signed-phase.md](radial-signed-phase.md).

Let \(\rho^{(1)}_{a,J}\) denote the positive denominator-one MWK density and define a positive measure on the retained physical source by

$$
d\mu_a(E)=
\sum_J
\frac{v_{\beta a}(E)P_{\widehat n}(u(E/a))}
{|\widehat D(\xi(E/a))|}
\rho^{(1)}_{a,J}(E)\,dE,\qquad
\mathsf M_a=\int d\mu_a .
\tag{5}
$$

For all sufficiently large \(a\), every factor in (5) is positive. The energy weight multiplying the leading density has bounded physical logarithmic derivative:

$$
\left|\frac d{dE}\log
\frac{v_{\beta a}(E)P_{\widehat n}(u(E/a))}
{|\widehat D(\xi(E/a))|}\right|
\le C,\qquad \epsilon_0a\le E\le\kappa a .
\tag{6}
$$

Indeed, the source stays a fixed scaled distance from every growing denominator root, so its \(O(a)\) roots give an \(O(a)\) derivative in \(\xi\), which becomes \(O(1)\) in \(E\). The same statement holds for \(t^K\). Fixed-degree factors contribute \(O(a^{-1})\). The fixed-order interior Bessel expansion and the uniform large-degree Legendre expansion give the remaining bounds.

The measure (5), after scaling and normalization, concentrates at the right endpoint:

$$
\frac1{\mathsf M_a}\int F(E/a)\,d\mu_a(E)
\longrightarrow F(\kappa)
\quad\text{for every continuous }F
\text{ on }[\epsilon_0,\kappa].
\tag{7}
$$

Here is an estimate that proves (7) without an assumption about the limiting Padé zeros. Put

$$
S(x)=4\pi\sqrt x,\qquad
f(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\qquad
h(x)=\operatorname{arcosh}\frac{c-x}{d}.
\tag{8}
$$

The leading full spin sum has a positive uniform polynomial prefactor times \(e^{aS(x)}\). Its precise prefactor is \(a^{-1/2}(1-e^{-2\pi\sqrt x})^2/(\sqrt2\,x^{1/4})\), as proved in [angular-source-bandwidth.md](angular-source-bandwidth.md). Uniform Bessel and Legendre comparisons, cancellation of their common polynomial prefactors, and monotonicity of every growing denominator factor give

$$
\frac{
v_{\beta a}(ax)P_{\widehat n}(u(x))
/|\widehat D(\xi(x))|}
{
v_{\beta a}(\kappa a)P_{\widehat n}(p_0)
/|\widehat D(-p_0)|}
\le C
\exp\{a[f(x)-f(\kappa)]
+\widehat n[h(x)-h(\kappa)]\}.
\tag{9}
$$

The relevant limiting derivative obeys

$$
S'(x)+f'(x)+\nu h'(x)
=\frac{2\pi}{\sqrt x}
-\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
-\frac{\nu}{\sqrt{(c-x)^2-d^2}}
>5
\quad(\epsilon_0\le x\le\kappa).
\tag{10}
$$

The same bound with a slightly smaller positive constant holds with \(\widehat n/a\) in place of \(\nu\). Equations (6), (9), and (10) show that a fixed physical interval below \(\kappa a\) has mass comparable to the endpoint weight times the leading full spin density, while a scaled interval ending below \(\kappa\) loses an exponential factor. This proves (7). It also proves

$$
\mathsf M_a\asymp
\sqrt a\,\rho^{(1)}_{a,0}(\kappa a)
\frac{v_{\beta a}(\kappa a)P_{\widehat n}(p_0)}
{|\widehat D(-p_0)|}.
\tag{11}
$$

Only a lower constant in (11) is needed for atom comparison; the upper constant follows by integrating the positive slope estimate in physical energy.

The MWK remainder remains negligible with this weight. Partition the retained physical interval into intervals of lengths between one and two. By (6), its weight varies by bounded factors on each interval. The accepted integrated full-spin remainder estimate there is at most \(\operatorname{poly}(a)e^{2\pi a\sqrt x}\), whereas the positive leading measure has exponent \(4\pi a\sqrt x\). This gives a relative bound \(\operatorname{poly}(a)e^{-2\pi\sqrt{\epsilon_0}a}\) after summing the partition. It retains the integrable singularities at spin edges; no pointwise remainder comparison at an edge is used.

For the original unit atom its relative contribution to (11) is exponentially small. For the modified atom, the exact scalar multiplicity theorem gives

$$
M(a)\asymp \rho^{(1)}_{a,0}(\kappa a)
\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}.
\tag{12}
$$

Consequently its relative contribution is \(O(a^{-1/2})\). Both conclusions persist if the weight in (5) is multiplied by a function with bounded modulus and a nonzero endpoint limit. A complex multiplier is allowed when its normalized leading integral is evaluated using (7), before estimating the smaller signed terms.

For an explicit analytic version, put

$$
w(p)=p+\sqrt{p^2-1},\qquad w_0=w(p_0),
\tag{13}
$$

where the square root is the branch asymptotic to \(p\). Let \(\widehat{\mathfrak C}_a(p)\) be the source prefactor of the signed phase representation with \(D,n,\sigma\) replaced by their hatted versions:

$$
\widehat{\mathfrak C}_a(p)
=\sum_J\int
\frac{v_{\beta a}(E)P_{\widehat n}(u)}
{\widehat D(\xi)(p+u)}
\left[
\frac{P_{\widehat n+1}(u)}{P_{\widehat n}(u)}
+\frac{Q_{\widehat n+1}^{\mathrm{Leg}}(p)}
{Q_{\widehat n}^{\mathrm{Leg}}(p)}
\right]\,d\widehat\sigma_{>,a,J}(E).
\tag{14}
$$

Here \(u=u(E/a)\) and \(\xi=\xi(E/a)\). On compact subsets of
\(\mathbb C\setminus([-u(\epsilon_0),-p_0]\cup[-1,1])\), the uniform Legendre ratio asymptotics and (7), (11), (12) imply

$$
\boxed{
\frac{\widehat{\mathfrak C}_a(p)}
{\operatorname{sgn}(\widehat D|_{\rm source})\,\mathsf M_a}
\longrightarrow
\frac{w_0+w(p)^{-1}}{p+p_0}
}
\tag{15}
$$

locally uniformly. This limit is nonzero: \(|w(p)^{-1}|<1<w_0\), and \(p=-p_0\) is excluded. Local uniform analyticity then gives

$$
\frac1a\frac{\widehat{\mathfrak C}_a'(p)}
{\widehat{\mathfrak C}_a(p)}
\longrightarrow0
\tag{16}
$$

on the same compact sets. In particular the complete source prefactor at \(p=p_0\) is nonzero with the exponent of its positive leading mass. This is the source input for the first turning coefficient below.

## Actual Taylor coefficient

Define the analytic normalized complete source

$$
F_a(s)=e^{4\pi\beta a}\mathcal B_a(\beta+s),
\qquad
F_a(s)=\sum_{j=0}^{\infty}c_{j,a}s^j,\qquad
k_a=K+2.
\tag{17}
$$

The turning-coefficient theorem proves, for both choices in (3),

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|c_{k_a,a}|
=R_{\rm jet}
=R_0-J_{\rm edge}-\rho\log(\beta-\kappa)>7.8849,
}
\tag{18}
$$

where

$$
\begin{gathered}
R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right],\\
J_{\rm edge}
=2\lambda\int_{-1}^1
\log\left(1+\frac{\sqrt{2p_0}}{\sqrt{p_0-x}}\right)d\tau(x).
\end{gathered}
\tag{19}
$$

The measure \(\tau\) is the actual coupled target-zero limit from [pade-coupled-potential.md](pade-coupled-potential.md). The simple bound \(\sqrt{p_0-x}\ge\sqrt{p_0-1}\) gives the displayed strict numerical lower bound in (18); computing \(\tau\) is unnecessary for this obstruction.

Equation (18) is a coefficient of the entire complete source (17), after summing all physical rows and the selected atom. The theorem proves that its endpoint pole term dominates the remaining polynomial-times-Padé-error term and the target-square term. It is therefore not a large coefficient of an isolated piece whose cancellation is left open.

## Real interval extraction

The already proved analytic disk estimate for the actual interior ratio is

$$
|\mathcal R_{\gamma,a}(\xi)|
\le C_*e^{8|\Delta|},\qquad
\Delta=4\pi a(\gamma-\beta),\qquad
|\Delta|\le a/1000,
\tag{20}
$$

uniformly on the retained source and target. The complete source amplification bound has exponent

$$
\mathfrak A=R_0+\nu\operatorname{arcosh}p_0.
\tag{21}
$$

For the modified source the fixed polynomial augmentation changes only polynomial factors, and (12) fits the same full source entropy bound. Thus (20) and (21) give

$$
\sup_{|s|\le r}|F_a(s)|
\le \exp[(\mathfrak A+.008+o(1))a],
\qquad r=\frac1{4000\pi}.
\tag{22}
$$

Choose

$$
\delta=10^{-6},\qquad N_a=\lceil a\rceil,\qquad
P_a(s)=\sum_{j=0}^{N_a}c_{j,a}s^j .
\tag{23}
$$

Cauchy's estimate on (22) bounds the entire Taylor tail on the real interval:

$$
\begin{aligned}
\sup_{-\delta\le s\le0}|F_a(s)-P_a(s)|
&\le
\exp[(\mathfrak A+.008+o(1))a]\,
\frac{(\delta/r)^{N_a+1}}{1-\delta/r}\\
&\le e^{(4.46+o(1))a}.
\end{aligned}
\tag{24}
$$

The coarse numerical bound follows already from
\(\mathfrak A<8.82\) and \(\log(4000\pi\delta)<-4.37\).
Truncation preserves \(c_{k_a,a}\) exactly, because \(k_a<N_a\) for large \(a\).

For completeness, the required polynomial derivative estimate can be proved directly. For degree at most \(N\), interpolate at \(x_j=\cos(j\pi/N)\), \(0\le j\le N\). The coefficient of \(h^k\), \(k\ge1\), in the \(j\)-th cardinal polynomial evaluated at \(1+h\) has sign \((-1)^j\). Indeed, all numerator factors other than the factor \(h\) for \(j>0\) have positive constant term, and the denominator has exactly \(j\) negative factors. Since \(T_N(x_j)=(-1)^j\), summing the absolute endpoint derivatives of the cardinal polynomials gives exactly \(T_N^{(k)}(1)\). This proves the inequality for real or complex polynomials. The Chebyshev differential equation gives its derivative explicitly:

$$
|p^{(k)}(1)|
\le T_N^{(k)}(1)\|p\|_{[-1,1]},
\qquad
T_N^{(k)}(1)=
\frac{\prod_{j=0}^{k-1}(N^2-j^2)}
{(2k-1)!!}.
\tag{25}
$$

Rescaling \(s=\delta(x-1)/2\), dividing by \(k!\), and bounding every numerator factor by \(N^2\) gives

$$
|[s^k]P(s)|
\le
\frac{(4N^2/\delta)^k}{(2k)!}
\|P\|_{[-\delta,0]} .
\tag{26}
$$

For \(N=N_a\) and \(k=k_a\), Stirling's formula and \(k_a/a\to\rho\) show that the multiplier in (26) has limiting exponential rate

$$
\mathfrak m
=\rho\left[2+\log\frac1{\rho^2\delta}\right]
<.003424.
\tag{27}
$$

Apply (26) to (23), use (18), and then subtract the much smaller tail (24). The result is a lower bound for the full real analytic response:

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log
\sup_{-\delta\le s\le0}|F_a(s)|
\ge R_{\rm jet}-\mathfrak m
>7.881476 .
}
\tag{28}
$$

Every higher Taylor coefficient and every possible cancellation between them are retained in the left side of (28). The role of polynomial truncation is to constrain their combined effect on a real interval.

## Return to the physical energy

The physical upper energy bound extends uniformly to the closed endpoint interval:

$$
Q_{\beta a}(G_{\gamma,a})
\le \operatorname{poly}(a)e^{-8\pi\gamma a},
\qquad \beta-\delta\le\gamma\le\beta .
\tag{29}
$$

To see the endpoint extension, use the same exact discarded-tail identity as in [macroscopic-window-energy.md](macroscopic-window-energy.md). Outside \(\Omega_{\beta a}\), one has \(E\ge\beta a\ge\gamma a\), so the compact seed is absent. On \(\beta a\le E\le2\beta a\), the entire fixed-order quotients \(J_\ell(y)/y^\ell\) are bounded for all real \(y\ge0\), including \(y=0\); their normalization and coefficients have only polynomial size times \(e^{-4\pi\gamma a}\). The cumulative all-spin measure has polynomial mass there. On \(E\ge2\beta a\), the ordinary decaying exterior estimate is uniform because \(E/(\gamma a)-1\ge1\). The same weighted tail norm and kernel estimates that prove the upper energy bound on a compact interval below \(\beta\) now prove (29), without dividing by \(\beta-\gamma\).

The complementary lower energy estimate
\(Q_{\beta a}(G_{\gamma,a})\ge e^{-8\pi\beta a-o(a)}\)
is already uniform on this closed interval by the coercivity and positive interior-window argument in the fixed-radial proof. Hence its two real-axis replacements apply uniformly here. More precisely, the exact source identity and those estimates give

$$
\left|
\frac{\langle G_{\gamma,a},h_a\rangle}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
-
\frac{\mathcal B_a(\gamma)}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
\right|
\le e^{(6.869+o(1))a}+e^{(5+o(1))a}.
\tag{30}
$$

An overall source sign, if chosen oppositely in the response convention, is immaterial to (30) and to the conclusion. The first error contains both replacement terms; the second is the complete retained low block. For the modified source, the generic weight replacement has the same rate because the extra denominator factor has fixed degree and its atom has the bound (12). The projected physical tail replacement has rate below \(6.68\) for \(\delta\le10^{-4}\), and its direct atom term has rate at most \(4\pi\sqrt\kappa+4\pi\delta\), so it is also contained in the displayed bound.

At a point attaining the real supremum in (28), equations (17) and (29) imply

$$
\frac{|\mathcal B_a(\gamma)|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
\ge
e^{-4\pi\delta a-o(a)}|F_a(\gamma-\beta)|.
\tag{31}
$$

Since \(4\pi\delta<.000013\), the lower rate in (28) loses less than this amount. The errors in (30) are exponentially smaller. Therefore the left side of (1) is at least

$$
R_{\rm jet}-\mathfrak m-4\pi\delta
>7.881463>7.88 ,
\tag{32}
$$

which proves (1).

Finally, duality for the positive compressed form gives

$$
\|P_{\Omega_{\beta a}}^{-1/2}h_a\|
\ge
\sup_{\beta-\delta\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},h_a\rangle|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}.
\tag{33}
$$

The full augmented objective is the square of this inverse norm plus a nonnegative anchor term. It therefore fails the required \(8\pi\sqrt\beta\) squared-norm cap for these compensators. The previously proved strict upper bounds on the derivative, growing angular span, shrinking radial neighborhood, and sufficiently small fixed endpoint interval remain compatible with (1): the interval here is fixed and much wider than the proved endpoint interval. A new compensator or a different construction is needed to obtain the full estimate.
