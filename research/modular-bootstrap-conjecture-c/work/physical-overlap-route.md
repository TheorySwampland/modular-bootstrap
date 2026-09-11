# Physical overlap and the full scalar completion

Date: 11 September 2026. Scope: a hypothetical fixed-margin violating family in the [full torus class](../input/statement.md). This investigation tests whether higher modular denominators or angular positive definiteness supply information beyond the scalar variational ceiling. It derives an exact coupled inequality, extends the scalar ceiling to all vacuum denominators, and constructs comparison spectra showing why leading angular saddle data do not yet give a contradiction.

## Result

Write \(a=(c-1)/12\), \(E=\Delta-a\), \(E_0=\varepsilon c+1/12\), and \(R=\pi\sqrt{\varepsilon/3}\), with \(\varepsilon>0\) fixed.

The \(2R\) certification ceiling from [scalar-variational-route.md](scalar-variational-route.md) extends to the **entire scalar vacuum cutoff completion**, with all modular denominators used together. Every denominator has a positive continuum. An ordinary convergent difference of vacuum orbits gives an exact transfer to the cutoff completion, with an error whose rate vanishes as the cutoff is removed. Thus the previously open option of using further scalar vacuum denominators on fixed compact height intervals does not escape that ceiling.

Physical angular positivity also gives, for every finite set of angular nodes, the matrix inequality

$$
K_{y+s}\preceq e^{-2\pi E_0s}K_y,
\qquad y,s>0.
\tag{1}
$$

This couples angular data at different temperatures and is stronger than an entrywise absolute bound. Nevertheless, an explicit positive gapped comparison spectrum obeys these inequalities and reproduces the central \(S\)-vacuum angular profile with exponentially small absolute error. It can be made discrete with unit integer multiplicities while preserving those conclusions. The comparison spectrum fails modular crossing at the rational cusp \(1/2\), so it is not a counterexample in the full torus class.

No improved upper bound on the physical \(\Gamma_{\mathrm{nc}}\) is proved. The results distinguish the scalar completion mechanism now excluded from a possible use of genuinely coupled angular crossing data.

## Every scalar denominator is positive

For \(a>2\), put

$$
A_\pm=\frac{a-1\pm\sqrt{a(a-2)}}2.
$$

The denominator-\(q\) scalar continuum, \(q\geq1\), is

$$
\begin{aligned}
\rho_{q,a}(E)=\frac1{qE}\bigg\{&
\varphi_{\mathrm E}(q)
\left[
\cosh\frac{4\pi\sqrt{aE}}q
+\cosh\frac{4\pi\sqrt{(a-2)E}}q-2
\right]\\
&-2\mu(q)
\left[
\cosh\frac{4\pi\sqrt{A_+E}}q
+\cosh\frac{4\pi\sqrt{A_-E}}q-2
\right]\bigg\},
\qquad E>0.
\end{aligned}
\tag{2}
$$

Here \(\varphi_{\mathrm E}\) is Euler's totient and \(\mu\) is the Möbius function. Its coefficient of \(E^{m-1}\), \(m\geq1\), is

$$
\frac{(16\pi^2)^m}{(2m)!q^{2m+1}}
\left\{
\varphi_{\mathrm E}(q)[a^m+(a-2)^m]
-2\mu(q)[A_+^m+A_-^m]
\right\}.
\tag{3}
$$

Majorization, as in the preceding density proof, gives

$$
a^m+(a-2)^m\geq2(A_+^m+A_-^m)\geq0.
$$

Together with \(\varphi_{\mathrm E}(q)\geq1\geq\mu(q)\), this makes every coefficient in (3) nonnegative. Each density is strictly positive on \(E>0\); for \(q=1\) the first nonzero coefficient has \(m=2\).

The ordinarily convergent sum

$$
\rho_{\mathrm{full},a}(E)=\sum_{q\geq1}\rho_{q,a}(E)
\tag{4}
$$

is exactly the positive continuum in [the scalar-crossing calculation](scalar-crossing-route.md), obtained by the absolutely convergent identities

$$
\sum_{q\geq1}\frac{\varphi_{\mathrm E}(q)}{q^{2m+1}}
=\frac{\zeta(2m)}{\zeta(2m+1)},
\qquad
\sum_{q\geq1}\frac{\mu(q)}{q^{2m+1}}
=\frac1{\zeta(2m+1)}.
$$

Its leading large-charge density at \(E=ua\) has the same prefactor as denominator one:

$$
\rho_{\mathrm{full},a}(ua)
\sim\frac{(1-e^{-2\pi\sqrt u})^2}{2ua}
e^{4\pi a\sqrt u}.
\tag{5}
$$

Unlike denominator one, it has a nonzero threshold limit,

$$
\rho_{\mathrm{full},a}(0+)
=\frac{16\pi^2(a-1)(\zeta(2)-1)}{\zeta(3)}.
\tag{6}
$$

A bound valid down to zero is \(0\leq\rho_{\mathrm{full},a}(E)\leq Ca e^{4\pi\sqrt{aE}}\). It follows from (3), starting at \(m=1\). This difference at zero does not affect the endpoint argument below.

## An ordinary transfer to the cutoff completion

Define the vacuum seed for any real parameter by

$$
V^{[a]}(\tau)=\sqrt t\,e^{2\pi at}|1-e^{2\pi i\tau}|^2,
\qquad t=\operatorname{Im}\tau.
$$

The reference \(V^{[0]}\) is only a mathematical seed, not an asserted admissible \(c=1\) spectrum. For \(a>0\), the modular difference

$$
D_a(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash PSL_2(\mathbb Z)}
\left[V^{[a]}(\gamma\tau)-V^{[0]}(\gamma\tau)\right]
\tag{7}
$$

converges absolutely and locally uniformly. At a shallow image height \(t\), its nonnegative summand is bounded by \(8\pi a t^{3/2}e^{2\pi at}\), and the height sum of exponent \(3/2\) converges.

For the signed fixed baseline at \(a=0\), define (2) by its real Taylor series; equivalently, interpret the square-root hyperbolic cosines as entire functions of their radicands. Its sum has a bound \(|\rho_{\mathrm{full},0}(E)|\leq C e^{C\sqrt E}\). Thus

$$
A_{\mathrm{full},a}(y)
=\sqrt y\int_0^\infty
\rho_{\mathrm{full},a}(E)e^{-2\pi Ey}\,dE
\tag{8}
$$

is well defined also for the fixed signed baseline \(a=0\).

Direct unfolding of (7) gives the exact identity

$$
(D_a)_0-(V^{[a]})_0+(V^{[0]})_0
=A_{\mathrm{full},a}-A_{\mathrm{full},0}.
\tag{9}
$$

One can check all normalization factors before summing. For a primitive bottom row \((q,d)\),

$$
\gamma\tau=\frac{\alpha}{q}
-\frac1{q^2(\tau+d/q)}.
$$

The spin-zero virtual seeds sum the residue-class phase to \(\varphi_{\mathrm E}(q)\); the spin-one seeds give \(\mu(q)\). Image height contributes \(q^{-1}\) to the square-root amplitude and \(q^{-2}\) to each Taylor order, producing (3). The order-zero terms cancel seed by seed in the difference between \(a\) and zero before the angular integral or denominator sum. The remaining orders have absolute \(q^{-3}\varphi_{\mathrm E}(q)\) and factorial control. This proves (9) without a regularized Poincaré series or an untracked threshold atom.

Let \(P_{a,\eta}\) be the cutoff vacuum completion. Put

$$
S_{a,\eta}(\tau)=
\sum_\gamma(1-\chi_\eta(\operatorname{Im}\gamma\tau))
\left[V^{[a]}(\gamma\tau)-V^{[0]}(\gamma\tau)\right].
$$

The omitted image heights are at most \(\eta\), so

$$
0\leq S_{a,\eta}(\tau)
\leq8\pi a e^{2\pi a\eta}\mathcal E_{3/2}(\tau),
\qquad
\mathcal E_{3/2}(\tau)=\sum_\gamma
(\operatorname{Im}\gamma\tau)^{3/2}.
\tag{10}
$$

Define the completion contribution after removing the direct vacuum by

$$
A_{c,\eta}=(P_{a,\eta})_0-(V^{[a]})_0.
$$

On every fixed compact height interval \(I=[Y,U]\) and fixed \(0<\eta<\min(1,Y)\), it therefore obeys

$$
\boxed{
A_{c,\eta}
=A_{\mathrm{full},a}+B_\eta-(S_{a,\eta})_0,
}
\tag{11}
$$

where

$$
B_\eta=(P_{0,\eta})_0-(V^{[0]})_0-A_{\mathrm{full},0}
$$

is independent of \(c\). In particular, the correction on \(I\) is \(O_{I,\eta}(1+a e^{2\pi a\eta})\). All quantities in (11) are ordinary convergent functions. No convention about a regularized baseline threshold is required.

## The full scalar ceiling

For real \(h\in L^2(I)\), write \(L_h[f]=\int_Ih(y)f(y)dy\). Let \(N_h\) be the exact operator norm of \(R\mapsto L_h[R_0]\) on the full constant-plus-Eisenstein subspace of ordinary automorphic \(L^2\). Its primary kernel is \(k_h(E)=L_h[\sqrt y e^{-2\pi Ey}]\); assume \(k_h(E)\leq0\) for \(E\geq E_0\).

Apply the endpoint-subtraction inequality of [scalar-variational-route.md](scalar-variational-route.md) to the positive density (4). The positive signal divided by \(C_h\), where \(C_h^2=(3/\pi)|\int_Ih|^2+2\int_Iy^2|h|^2dy\), is at most

$$
J_{\mathrm{full},a}(E_0)
=\frac1{\sqrt2}\int_0^{E_0}\rho_{\mathrm{full},a}(E)
\sqrt{\log\frac{(E+E_0)^2}{4EE_0}}\,dE.
\tag{12}
$$

Equation (6) makes its integrand \(O_a(\sqrt{|\log E|})\) near zero, which is integrable. Equation (5) gives exactly the same endpoint asymptotic as before:

$$
J_{\mathrm{full},a}(E_0)
\sim
\frac{(1-e^{-2\pi\sqrt{E_0/a}})^2}
{16\sqrt2\pi^2aE_0}
e^{4\pi\sqrt{aE_0}},
\qquad
\lim_{c\to\infty}\frac1c\log J_{\mathrm{full},a}(E_0)=2R.
\tag{13}
$$

On a fixed interval \(I\), exact noncuspidal norm coercivity transfers this bound to the true functional norm \(N_h\). It also bounds the normalized action of the correction in (11) by \(C_{I,\eta}(1+a e^{2\pi a\eta})\), independently of the weight, its degree, and its coefficient size. Consequently every such family \(h_{c,\eta}\) satisfies

$$
\boxed{
\limsup_{c\to\infty}\frac1c
\log\left(1+\frac{(L_{h_{c,\eta}}[A_{c,\eta}])_+}{N_{h_{c,\eta}}}\right)
\leq\max\left(2R,\frac{\pi\eta}{6}\right).
}
\tag{14}
$$

Zero weights can be omitted. The interval is fixed throughout the limit; the weights may depend arbitrarily on \(c\) and \(\eta\). Taking the central-charge limit first and then \(\eta\downarrow0\) leaves the ceiling \(2R\). The earlier lower rate \(1.0397R\) is unchanged.

Thus all scalar vacuum denominators together still cannot contradict the available physical norm upper bound for \(0<\varepsilon<1/36\) within this mechanism. This conclusion strengthens the earlier denominator-one limitation. It is not an upper estimate on the actual \(\Gamma_{\mathrm{nc}}\).

## Coupled angular positivity

For a physical primary measure and arbitrary real angular nodes \(x_1,\ldots,x_m\), define

$$
(K_y)_{jk}
=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}
e^{2\pi iJ_\alpha(x_j-x_k)}.
\tag{15}
$$

Each spectral term is a positive weight times a rank-one Hermitian matrix. Hence \(K_y\succeq0\), with no parity assumption. If \(E_\alpha\geq E_0\), then

$$
e^{-2\pi E_0s}K_y-K_{y+s}
=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}
\left(e^{-2\pi E_0s}-e^{-2\pi E_\alpha s}\right)
u_\alpha u_\alpha^*\succeq0,
$$

where \((u_\alpha)_j=e^{2\pi iJ_\alpha x_j}\). This proves (1) for every finite node set and every \(y,s>0\), uniformly in its size. Equal rational spacing diagonalizes the matrix into positive spin-residue Laplace sums.

For the actual remainder, the entries in (15) are

$$
\frac{R_{c,\eta}(x_j-x_k+iy)
+P_{c,\eta}(x_j-x_k+iy)-V^{[a]}(x_j-x_k+iy)}{\sqrt y}.
$$

Thus (1) is a genuine constraint coupling the angular remainder and known completion. It does not assign a sign to individual Eisenstein coefficients. Point evaluation is also not a bounded functional on arbitrary automorphic \(L^2\); a norm inference would require justified smearing or additional regularity estimates.

The positive-definite matrix here samples angular differences. Positivity of primary Fourier coefficients does not imply that the reduced angular function is pointwise nonnegative, nor that the matrix formed directly from its Fourier coefficients is positive semidefinite. Those different claims would introduce an unjustified positivity assumption.

## A positive model of the complete central saddle

There is an exact comparison showing that the leading \(S\)-arc data are compatible with (1), even after imposing the gap. For \(\Re t>0\), set

$$
f_a(t)=t^{-1/2}
\left(e^{\pi a/t}-e^{\pi(a-2)/t}\right).
$$

Its ordinary Laplace density is positive:

$$
\begin{aligned}
f_a(t)&=\int_0^\infty r_a(v)e^{-2\pi tv}\,dv,\\
r_a(v)&=\sqrt2\,v^{-1/2}
\left[
\cosh(2\pi\sqrt{2av})
-\cosh(2\pi\sqrt{2(a-2)v})
\right]>0.
\end{aligned}
\tag{16}
$$

The integral follows by substituting \(v=u^2\) in the Gaussian integral. Consequently \(f_a(y-ix)f_a(y+ix)/f_a(y)^2\) is the characteristic function of the difference of two independent positive random variables, after thermal weighting. It is positive definite for all angular nodes. Direct multiplication gives the exact identity

$$
f_a(y-ix)f_a(y+ix)
=\frac1{\sqrt y}V^{[a]}\!\left(-\frac1{x+iy}\right).
\tag{17}
$$

Thus it retains the full vacuum null factor, not just the Gaussian approximation.

The convergent periodization

$$
\Theta_a(x,y)=\sum_{n\in\mathbb Z}
f_a(y-i(x+n))f_a(y+i(x+n))
\tag{18}
$$

has integer spins. Its positive joint density is

$$
\begin{aligned}
\Theta_a(x,y)
&=\sum_{J\in\mathbb Z}e^{2\pi iJx}
\int_{|J|}^\infty\nu_{a,J}(E)e^{-2\pi yE}\,dE,\\
\nu_{a,J}(E)
&=\frac12
r_a\!\left(\frac{E+J}{2}\right)
r_a\!\left(\frac{E-J}{2}\right)
\mathbf1_{E>|J|}.
\end{aligned}
\tag{19}
$$

This follows by changing the two positive energies to their sum and difference, with Jacobian \(1/2\), and taking the Fourier coefficients of (18). The large-\(|n|\) summands are \(O_{a,y}(|n|^{-3})\), so the periodization is ordinary. The nonnegative spectral side converges at every positive temperature.

For later control, the elementary bound

$$
r_a(v)\leq4\sqrt2\pi^2a\sqrt v\,e^{2\pi\sqrt{2av}}
$$

implies

$$
\sum_J\nu_{a,J}(E)
\leq8\pi^4a^2 E(2E+1)e^{4\pi\sqrt{aE}}.
\tag{20}
$$

The untruncated normalized characteristic function
\(\Theta_a(x,y)/\Theta_a(0,y)\) has central limit

$$
\frac{\Theta_a(u/\sqrt a,y)}{\Theta_a(0,y)}
\longrightarrow e^{-2\pi u^2/y^3}
\tag{21}
$$

for fixed \(y>0\) and bounded \(u\). This is the same central Gaussian as the physical angular saddle. Nonzero translates in (18) are exponentially smaller there.

## Gap truncation and its error

Truncate (19) at \(E\geq E_0\), independently of temperature, and call the result \(\Theta_a^{\geq E_0}\). Its physical dimensions are

$$
\Delta=a+E,\qquad
h=\frac{a+E+J}{2},\qquad
\bar h=\frac{a+E-J}{2}.
$$

It has gap at least \(a+E_0=(1/12+\varepsilon)c\), integer spin, positive weights and no chiral boundary states. In fact \(E>|J|\) makes both chiral weights exceed \(a/2\).

Let \(r_c(y)\) be the fraction of the positive thermal mass removed by this truncation. At any fixed \(y>0\) with

$$
\tau=y\sqrt{12\varepsilon}<1,
$$

one has

$$
\limsup_{c\to\infty}\frac1c\log r_c(y)
\leq-\kappa_{\varepsilon,y},
\qquad
\kappa_{\varepsilon,y}
=R\frac{(1-\tau)^2}{\tau}>0.
\tag{22}
$$

The numerator is bounded with (20). Its exponent is maximized at the upper endpoint \(E_0\), because \(E_0<a/y^2\) eventually, giving rate at most \(R(2-\tau)\). The denominator is at least

$$
f_a(y)^2
=y^{-1}e^{2\pi a/y}(1-e^{-2\pi/y})^2,
$$

whose rate is \(R/\tau\). Their difference proves (22). Polynomial prefactors are retained by the rate statement; a bare bound with precisely \(e^{-\kappa_{\varepsilon,y}c}\) is not asserted.

Positive measure truncation gives the uniform angular estimate

$$
\sup_x\left|
\frac{\Theta_a^{\geq E_0}(x,y)}{\Theta_a^{\geq E_0}(0,y)}
-\frac{\Theta_a(x,y)}{\Theta_a(0,y)}
\right|
\leq\frac{2r_c(y)}{1-r_c(y)}.
\tag{23}
$$

The gapped comparator therefore retains (21) and satisfies every matrix inequality (1). Equation (23) is an absolute normalized error, not a relative estimate at angular points where the leading profile is exponentially smaller. It does not reproduce all rational-cusp amplitudes of an exactly modular spectrum.

## Integer multiplicity can be imposed on the comparison

The preceding comparator is continuous. A simple quantile construction shows that integrality does not itself change the leading comparison. For each integer \(J\), set \(b_J=\max(E_0,|J|)\), and define

$$
C_J(E)=\int_{b_J}^E\nu_{a,J}(u)du,
\qquad
E_{J,n}=C_J^{-1}(n),\quad n=1,2,\ldots.
\tag{24}
$$

The function \(C_J\) is strictly increasing above \(b_J\) and tends to infinity. Give each \((E_{J,n},J)\) multiplicity one. Its cumulative count is \(\lfloor C_J(E)\rfloor\), and integration by parts gives, for every \(y>0\),

$$
0\leq
\int_{b_J}^\infty e^{-2\pi yE}\nu_{a,J}(E)dE
-\sum_n e^{-2\pi yE_{J,n}}
\leq e^{-2\pi yb_J}.
\tag{25}
$$

On a bounded energy interval, only finitely many spins and quantiles occur. Thus this is a locally finite discrete primary spectrum with positive integer multiplicities. Summing (25) proves all-temperature convergence and a uniform angular error at most

$$
C_y(1+E_0)e^{-2\pi yE_0}.
\tag{26}
$$

After normalization, this error has a strictly smaller exponential rate than the truncation error in (22). The discrete model consequently preserves the same leading angular comparison and all matrix gap inequalities.

Adding the exact Virasoro vacuum gives a positive discrete character expansion with a unique vacuum, the prescribed gap, strict chiral exclusion and integer spin. Its thermal primary mass satisfies

$$
M(1)\leq e^{-2\pi a}\Theta_a(0,1)
=(1-e^{-2\pi})^2+O(e^{-\pi a}),
$$

because the zero translate in (18) dominates and the remaining translates have image height at most \(1/2\). The gap then gives the usual thermal decay inequalities above temperature height one. These statements do not include exact thermal \(S\) crossing or the self-dual derivative identity.

## The comparison fails a rational cusp

Its failure of full modularity is explicit. At fixed \(a>2\), as \(y\downarrow0\), the untruncated periodization \(\Theta_a(1/2,y)\) is bounded: none of the arguments \(y\pm i(n+1/2)\) approaches zero, and the \(|n|^{-3}\) tail is uniform. Removing \(E<E_0\) subtracts a finite measure, so the continuous reduced comparison function is \(O(\sqrt y)\) there.

For the integer version, (25) gives the cruder bound

$$
\sum_J e^{-2\pi yb_J}
\leq1+\frac2{e^{2\pi y}-1}=O(y^{-1}).
$$

Its full reduced comparison function, including the vacuum, is therefore only \(O(y^{-1/2})\) at \(1/2+iy\). Full modular invariance would instead use the matrix \(\left(\begin{smallmatrix}1&0\\-2&1\end{smallmatrix}\right)\), whose transformed height is \(1/(4y)\). The isolated vacuum would force

$$
F(1/2+iy)
\sim\frac1{2\sqrt y}e^{\pi a/(2y)}.
\tag{27}
$$

This contradicts the polynomial bound. Both comparison models are therefore nonmodular, not merely unverified candidates. No conclusion about existence of a full modular high-gap spectrum follows from them.

## What remains uncontrolled

The exact all-denominator transfer closes one proposed scalar escape from the \(2R\) ceiling. The matrix inequality (1) is additional physical information, but its leading central-saddle data and elementary thermal control are compatible with the explicit nonmodular integer comparison above. They cannot alone supply the desired contradiction.

A useful further inequality would need to combine sufficiently accurate data from different rational cusp arcs, or otherwise constrain the actual modular remainder beyond these common leading data. The examples do not satisfy those other cusp relations. They do not show that all positive-definite constraints together with full modular crossing are insufficient.

No vanishing or improved upper rate for \(\Gamma_{\mathrm{nc}}\) has been obtained here. Moving height supports with controlled exact norms, genuinely coupled nonzero-spin constraints, and additional information about physical overlap amplitudes remain outside the scalar ceiling. The [ordinary-integrability theorem](integrable-scalar-route.md) separately excludes universal exact packet cancellation with absolute full-scalar action at \(c\geq7\); it does not exclude such physical inequalities.

## Verification

The all-denominator density, positivity, ordinary orbit-difference identity and cutoff estimate were independently derived and checked, including cancellation before summation and the nonzero continuum value at threshold. The endpoint ceiling uses the independently reviewed subtraction and coercivity theorems in the variational note.

The positive chiral Laplace density, joint spin-energy measure, periodization, gap-truncation rate, matrix inequality and quantile construction received an independent calculation and review. No numerical optimization is used. The comparison spectra are explicitly separated from the full modular class, and the claimed progress is the full scalar ceiling and the coupled positivity analysis, not a resolution of C.
