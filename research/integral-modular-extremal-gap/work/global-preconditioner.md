# Global preconditioner

No new admissible spectrum or asymptotic gap bound is established here. The useful successor problem is an exact positive operator equation: find a nontrivial positive kernel that commutes with the modular Fourier and phase operators, has an analytic action on the polar vacuum, and fixes that vacuum. Such an operator could smooth an existing higher-gap real spectrum without the signed vacuum restoration required by the Lorentz-boost construction. It would still leave the passage from a smooth positive spectrum to an integral discrete spectrum to be proved.

The [entry](../ENTRY.md) and [exact class](../input/59-integral-modular-extremal-gap.md) were read first. The discussion below reuses the exact thermal crossing identity and the Fourier realization already proved in [Fourier support](exponential-spectrum.md). Its thermal estimate is a direct form of the positivity argument used in [integrality transfer](integrality-transfer.md), not a new upper-bound mechanism. The distributional counterexample and the operator interface below are the new clarifications in this note.

## Thermal limitation

Let

$$
H_a(y)=V_a(y)+P_a(y),\qquad
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad
P_a(y)=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}.
$$

Here $E_\alpha=\Delta_\alpha-a$, and assume $E_\alpha\ge\kappa a$ for a fixed $\kappa>0$. The same argument applies to positive continuous measures. Exact modularity gives

$$
H_a(1/y)=yH_a(y).
$$

For $y>1$, put $q_a(y)=e^{-2\pi\kappa a(y-1/y)}$. Positivity gives

$$
P_a(y)\le q_a(y)P_a(1/y)
=q_a(y)\bigl[yP_a(y)+yV_a(y)-V_a(1/y)\bigr].
$$

Whenever $yq_a(y)<1$, it follows that

$$
0\le\frac{P_a(y)}{V_a(y)}
\le\frac{q_a(y)[y-V_a(1/y)/V_a(y)]}{1-yq_a(y)}
\le\frac{yq_a(y)}{1-yq_a(y)}.
\tag{1}
$$

Consequently every sequence with $a\to\infty$ and this uniform proportional gap has

$$
\frac1a\log H_a(y)\longrightarrow
2\pi\max(y,1/y),\qquad y>0.
\tag{2}
$$

At $y=1$, the lower bound is the vacuum. For the upper bound, $P_a(1)\le P_a(t)$ for each fixed $t<1$, and the already proved limit at $t$ gives $\limsup a^{-1}\log P_a(1)\le2\pi/t$. Letting $t\uparrow1$ proves the remaining case. This derivation does not interchange a charge limit with a temperature limit.

The standard pointwise entropy envelope extracted from (2) is

$$
s(e)\le
\begin{cases}
2\pi(e+1),&0\le e\le1,\\
4\pi\sqrt e,&e\ge1.
\end{cases}
\tag{3}
$$

More precisely, the number or weighted mass in a scaled energy window $E/a\in[e-\delta,e+\delta]$ is bounded by $e^{2\pi ya(e+\delta)}H_a(y)$, after which one takes the charge limsup, the infimum over fixed $y>0$, and finally $\delta\downarrow0$. The bound is not an asserted microcanonical asymptotic.

Thus the leading positive-temperature pressure does not distinguish different positive values of $\kappa$. This observation does not prove feasibility for any gap: all of the difficult information may reside in subleading exponential terms or in the angular dependence.

## Exact operator interface

Use rescaled momenta

$$
r_L=\sqrt{2h-a},\qquad r_R=\sqrt{2\bar h-a},
\qquad
E(r)=\frac{r_L^2+r_R^2}{2},
\qquad
Q(r)=r_L^2-r_R^2=2J.
$$

The physical support is real and satisfies $Q(r)\in2\mathbb Z$. Work with separately even lifts so that sign choices do not change a primary. Let

$$
(\mathscr F_Q f)(x)=
\int_{\mathbb R^2}e^{-2\pi i(x_Lz_L-x_Rz_R)}f(z)\,dz,
\qquad
(\mathscr T f)(r)=e^{\pi iQ(r)}f(r).
\tag{4}
$$

The physical Gaussian is

$$
G_\tau(r)=
e^{\pi i\tau r_L^2-\pi i\bar\tau r_R^2}.
$$

It obeys $\mathscr F_QG_\tau=|\tau|^{-1}G_{-1/\tau}$. The full lifted spectral functional, including the finite imaginary vacuum evaluations, is therefore fixed by $\mathscr F_Q$ and $\mathscr T$. Its real primary part has exponential momentum growth, so this statement is made on Gaussian-decaying analytic tests, not by incorrectly treating the entire spectrum as tempered.

For $a>2$, define the even point evaluation

$$
\epsilon_z(f)=\frac{f(z)+f(-z)}2,
$$

and write the polar functional as

$$
\nu_a=
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr)
\otimes
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr).
\tag{5}
$$

The two diagonal scalar terms in (5) have positive signs; the two off-diagonal terms have negative signs and spin $\pm1$.

An implementable candidate is a positive Markov kernel on real momentum space,

$$
(Af)(x)=\int_{\mathbb R^2}f(z)K_x(dz),
\qquad K_x\ge0,\qquad K_x(\mathbb R^2)=1.
\tag{6}
$$

The following are the required equations and support conditions, rather than conclusions already established:

1. The operator respects separate sign symmetrization and satisfies $A\mathscr F_Q=\mathscr F_QA$ and $A\mathscr T=\mathscr TA$.
2. Its action on Gaussian-decaying entire tests extends analytically in the input variable to the four polar locations in (5), and
   $$
   \nu_a(Af)=\nu_a(f)
   \tag{7}
   $$
   on that test space.
3. For a desired input gap $g$, the kernel has $K_x\{E(z)<g-\delta_a\}=0$ whenever $E(x)\ge g$ and $Q(x)\in2\mathbb Z$, with $\delta_a=o(a)$ if leading-slope preservation is intended.
4. The resulting physical measure has all-temperature convergence. For the constructive purpose, it must also have an actual continuous reserve on usable spin rows, with quantitative density and variation estimates.

If these statements hold and $\mu$ is a positive modular primary measure with vacuum $\nu_a$, define $A^*\mu$ by $(A^*\mu)(f)=\mu(Af)$. Then

$$
A^*(\nu_a+\mu)=\nu_a+A^*\mu
$$

is exactly modular, has the same canonical vacuum, and has a positive primary part with the stated gap. This is the reason for imposing the polar equation separately. Positivity of $A$ on real inputs does not imply (7).

The phase equation in item 1 has the explicit necessary and sufficient kernel form

$$
Q(z)-Q(x)\in2\mathbb Z
\quad\text{for }K_x\text{-almost every }z.
\tag{8}
$$

In particular, a useful kernel must be a measure on hyperbolic spin rows, rather than an ordinary two-dimensional smoothing density. The Fourier equation has the following distributional kernel form:

$$
\left[\int e^{-2\pi iz^TDw}K_x(dz)\right]\,dw
=
\int e^{-2\pi ix^TDy}K_y(dw)\,dy,
\qquad D=\operatorname{diag}(1,-1).
\tag{9}
$$

Equation (9) is interpreted after Gaussian regulation or against suitable test functions. It is simply the equality of the two kernels in $A\mathscr F_Q=\mathscr F_QA$; no convergence of its unregulated oscillatory integrals is assumed.

Equations (7)–(9), together with positivity and the energy support condition, specify the next operator-search problem. A practical finite ansatz can place positive quadrature on the hyperbolas in (8), impose (9) on Gaussian tests, and test (7) using the analytic continuation of that same ansatz. Such a finite calculation is only a candidate search: exact equations, the analytic domain, and a uniform gap estimate would still need proof. A distributional solution that has no polar continuation does not meet the interface.

## Counterexample to an unrestricted commutant claim

Positivity and commutation with the two modular generators alone do not imply that a distributional kernel is a mixture of Lorentz boosts.

Consider the lattice

$$
L=\left\{
\left(\frac{m+n}{\sqrt2},\frac{m-n}{\sqrt2}\right):
m,n\in\mathbb Z
\right\},
\qquad
\mu_L=\sum_{\ell\in L}\delta_\ell.
$$

This lattice has Euclidean covolume one, is Euclidean self-dual, and satisfies $DL=L$. Its quadratic values are $Q(\ell)=2mn$. Poisson summation therefore gives

$$
\mathscr F_Q\mu_L=\mu_L,
\qquad
\mathscr T\mu_L=\mu_L.
\tag{10}
$$

Define a rank-one operator from Schwartz functions to tempered distributions by

$$
Bf=\mu_L(f)\,\mu_L.
\tag{11}
$$

For nonnegative real $f$, $Bf$ is a positive measure. Equation (10) gives

$$
B\mathscr F_Q=\mathscr F_QB,
\qquad
B\mathscr T=\mathscr TB.
$$

Thus $\mu_L\otimes\mu_L$ is a positive modular-commuting distribution kernel. It is not an ordinary mixture of Lorentz composition operators: it maps a generic smooth positive test to an atomic distribution. In particular, it is not a Markov operator of the form (6), and evaluating its output at an imaginary vacuum momentum is undefined. It supplies neither a smoothing map nor an admissible polar spectrum.

This counterexample only rejects an unrestricted distributional classification. It does not disprove a classification with an explicitly specified Markov property and analytic polar domain. No such classification is proved here.

## Current decision

The leading thermal limit is not a promising route to a sharper gap bound by itself. The next global construction question is the nontrivial solvability of (7)–(9) with the real positivity, gap, and analytic-domain conditions above. The identity kernel solves the equations but gives no reserve. A positive Lorentz average supplies real smoothing and modular commutation but changes the polar vacuum; its restoration difficulty is already documented elsewhere in this unit.

Even a successful new operator would be an intermediate positive continuous background construction. It would not by itself determine $\gamma_{\mathbb Z}$, establish equality with $\gamma_{\mathbb R}$, or remove the subsequent exact integer-design obligation.
