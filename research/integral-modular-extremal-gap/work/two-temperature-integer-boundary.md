# Uniform integer boundary for two thermal responses

Date: 2026-10-23. Status: every positive-real solution of two imaginary-axis crossing equations at a gap proportional to charge has an exact finite integer two-equation witness after an exponentially small gap reduction, uniformly over all distinct temperatures $Y>Z>1$. The temperatures may approach one or infinity and may coalesce at an arbitrary rate. The proof has no inverse temperature-separation loss and does not require concavity of the response curve. A separate fixed-temperature corollary resolves the fractional-count phase across the microscopic optimal boundary. No full modular spectrum or improved physical gap bound is constructed.

The [entry](../ENTRY.md) was read in full. The exact fixed-temperature integer minimum, treatment of infinite configurations and fixed-pair exponential estimate were already proved in [two-temperature integer cost](two-temperature-integer-cost.md); they are not reproved here. The new issue is the temperature-uniform boundary transfer, which the fixed-pair constants did not settle. The [sparse Fourier certificate](fourier-potential-resolution.md) detects the nonintegral relaxed boundary, but does not by itself quantify this moving-parameter transfer. New deductions await separate review.

## Full thermal equation

For $T>1$ define the genuine positive thermal crossing response and complete vacuum source

$$
h_T(E)=e^{-2\pi E/T}-T e^{-2\pi TE},
\qquad
B_T(a)=T e^{2\pi aT}(1-e^{-2\pi T})^2
-e^{2\pi a/T}(1-e^{-2\pi/T})^2.
\tag{1}
$$

Fix any $Y>Z>1$, and abbreviate

$$
q=h_Z,\qquad h=h_Y,\qquad b=B_Z(a),\qquad B=B_Y(a).
\tag{2}
$$

The two equations are $\int q=b$ and $\int h=B$. Their responses are spin independent; a finite construction on the scalar row $J=0$ is allowed on every physical domain $E\ge\max(g,|J|)$. Conversely, inequalities on the full energy half-line retain every spin row. Both vacuum null factors in (1) remain present throughout.

## Uniform decay and ratio monotonicity

Write $\beta_T(E)=-\partial_E\log h_T(E)$. For $2\pi E>3/2$, the response is positive and decreasing, and

$$
\boxed{
\beta_T(E)\ge\frac{2\pi}{T}
\frac{4\pi E-3}{4\pi E-1}>0
\quad\text{for every }T>1.
}
\tag{3}
$$

For a direct proof, put $w=2\pi E$ and $s=\log T$. Differentiating (1) gives

$$
\frac{\beta_T(E)}{2\pi/T}
=1-\frac{e^{2s}-1}{e^{2w\sinh s-s}-1}.
\tag{4}
$$

Since $2\sinh s\ge2s$, the denominator is at least $e^{(2w-1)s}-1$. For $2w-1\ge2$, monotonicity of $(e^x-1)/x$ gives

$$
\frac{e^{2s}-1}{e^{(2w-1)s}-1}\le\frac2{2w-1},
$$

which proves (3). This estimate remains uniform as $T\downarrow1$ and as $T\to\infty$.

A second uniform fact is

$$
\boxed{
E\longmapsto \frac{h_Y(E)}{h_Z(E)}
\text{ is strictly increasing for }E\ge\frac3{2\pi},
\quad Y>Z>1.
}
\tag{5}
$$

To prove it without dividing by $Y-Z$, set $U=\sinh s$, $V=\cosh s$ and $z=wU-s/2$. The exact form

$$
h_T(E)=2e^{s/2-wV}\sinh z,
\qquad
\frac{\beta_T(E)}{2\pi}=V-U\coth z
\tag{6}
$$

shows that the sign of $\partial_s\beta_T$ is the opposite of the sign of

$$
F(w,s)=\sinh(2wU-2s)-2wUV+2U.
\tag{7}
$$

For $w\ge3$, this expression is strictly positive. Indeed, its derivative in $w$ is $2U[\cosh(2wU-2s)-V]\ge0$, since $2wU-2s\ge s$. At $w=3$, using $U\ge s$ gives

$$
F(3,s)\ge\sinh(4s)-6UV+2U
=2U(4V^3-5V+1)>0
\quad(s>0).
\tag{8}
$$

The final polynomial vanishes at $V=1$ and is strictly increasing for $V\ge1$. Thus $\beta_T$ decreases strictly with $T$, and $\partial_E\log(h_Y/h_Z)=\beta_Z-\beta_Y>0$, proving (5).

This monotonicity is qualitative and uniform; it makes no claim that its derivative stays away from zero when temperatures coalesce. The construction below needs no such derivative lower bound.

## An integer count without a separation denominator

Fix $\kappa\in(0,1)$. Let $a$ be sufficiently large depending only on $\kappa$, and suppose a positive-real solution of the two equations has gap at least $g\ge\kappa a$. Define

$$
d=\frac{b}{q(g)},\qquad n=\lfloor d\rfloor,
\qquad f_0=(1-e^{-2\pi})^2,
\qquad
c_a=\frac{4\pi(\kappa a-1)-3}{4\pi(\kappa a-1)-1}>0.
\tag{9}
$$

The complete thermal budget bound proved in [periodic graph resolution](periodic-graph-resolution.md) states, for $0<\kappa<1$,

$$
\frac{B_Z(a)}{h_Z(\kappa a)}
\ge Z(1-e^{-2\pi Z})^2
e^{2\pi a(Z+\kappa/Z)}.
\tag{10}
$$

Monotonicity of $q$ and $g\ge\kappa a$ therefore give

$$
\boxed{
d\ge Z(1-e^{-2\pi Z})^2e^{2\pi a(Z+\kappa/Z)},
\qquad
\frac Zd\le f_0^{-1}e^{-2\pi(1+\kappa)a}.
}
\tag{11}
$$

The second bound uses monotonicity of $Z+\kappa/Z$ on $Z>1$. In particular $d\ge2$ and $n\ge d/2$ for sufficiently large $a$, uniformly over all $Z>1$.

If $d$ is integral, set $g'=g$. Otherwise, there is a unique $g'\in[g-1,g)$ satisfying

$$
q(g')=\frac bn.
\tag{12}
$$

Here is the existence argument, which avoids assuming in advance that the new gap remains in the large-energy range. On $[g-1,g]$, equation (3) gives $\beta_Z\ge2\pi c_a/Z$. Hence

$$
\log\frac{q(g-1)}{q(g)}\ge\frac{2\pi c_a}Z,
\qquad
\log\frac dn\le\frac1n\le\frac2d<\frac{2\pi c_a}Z
\tag{13}
$$

for all sufficiently large $a$, by (11). The target $b/n=q(g)d/n$ lies strictly between $q(g)$ and $q(g-1)$. Strict monotonicity and continuity give (12) and its uniqueness.

Integrating (3) on $[g',g]$ now yields the phase-sensitive and uniform bounds

$$
\begin{aligned}
0\le g-g'
&\le\frac{Z}{2\pi c_a}\log\frac d{\lfloor d\rfloor}\\
&\le\frac{Z\{d\}}{2\pi c_a\lfloor d\rfloor}
\le\frac{\{d\}}{\pi c_a f_0}e^{-2\pi(1+\kappa)a}
\le\frac1{\pi c_a f_0}e^{-2\pi(1+\kappa)a}.
\end{aligned}
\tag{14}
$$

The fractional-part refinement concerns this particular construction. It is not asserted to give the exact optimal displacement near an integer approached from below.

## Matching the hotter source exactly

Monotonicity (5) and positivity of $q$ imply that any positive-real solution at gap $g$ satisfies

$$
\frac Bb
=\frac1b\int q(E)\frac{h(E)}{q(E)}\,d\mu
\ge\frac{h(g)}{q(g)}.
\tag{15}
$$

The $n$ unit scalar primaries at $g'$ have exact cold source $b$, and their hotter cost is

$$
B_0=n h(g')=b\frac{h(g')}{q(g')}
\le b\frac{h(g)}{q(g)}\le B.
\tag{16}
$$

If $B_0=B$, the construction is complete. If $B_0<B$, it can be raised to $B$ while preserving the cold source and the gap, without any concavity assumption.

Let $F(u)=h(q^{-1}(u))$ on $(0,q(g')]$, with $F(0)=0$. It is continuous. For $N>n$, the equal-source configuration of $N$ unit primaries has $q$ values $b/N$ and total hotter cost

$$
N F(b/N)=b\frac{h(E_N)}{q(E_N)},
\qquad q(E_N)=b/N.
\tag{17}
$$

As $N\to\infty$, $E_N\to\infty$ and $h(E_N)/q(E_N)\to\infty$ because $Y>Z$. Thus this hotter cost eventually exceeds $B$, for each fixed parameter pair, however close the temperatures are.

Pad the original list of $n$ values $b/n$ by $N-n$ zeros, then interpolate linearly to the list of $N$ equal values $b/N$. The cold sum remains $b$, all values stay at most $q(g')$, and every value is strictly positive at every positive interpolation parameter. The hotter cost is continuous, begins at $B_0$ and ends above $B$. An intermediate parameter therefore gives the exact hotter source $B$. Its positive cold values correspond to finite energies at least $g'$.

The resulting spectrum is finite, has positive integer multiplicities after coincidences are merged, has spin zero, and is thermally summable at every positive temperature. The auxiliary zeros occur only at the initial padded endpoint; no primary at infinite energy is used. The number of required primaries need not have a useful uniform bound as $Y-Z\to0$. This affects construction size, not existence or the gap estimate.

## Uniform boundary consequence

**Uniform two-temperature transfer theorem.** For every fixed $\kappa\in(0,1)$ and all sufficiently large $a$, depending only on $\kappa$, the following holds simultaneously for every $Y>Z>1$: if the two complete thermal equations admit a positive-real solution with shifted gap $g\ge\kappa a$, then they admit an exact finite positive integer solution with shifted gap at least

$$
\boxed{
g-\frac1{\pi c_a(1-e^{-2\pi})^2}e^{-2\pi(1+\kappa)a}.
}
\tag{18}
$$

This includes temperatures depending on charge, arbitrary coalescence, arbitrarily rapid simultaneous approach to one, and unbounded temperatures. There is no hidden lower bound on $Y-Z$, $Z-1$ or $1/Y$. The only strict temperature requirement is $Y>Z$ at each charge. When $Y=Z$ exactly, the two equations coincide; a scalar integer realization is already available by continuity of the one response.

Let $g_{\mathbb R}^{Y,Z}(a)$ and $g_{\mathbb Z}^{Y,Z}(a)$ denote the supremal nonnegative gaps for these two equations alone, with the latter restricted to finite integer spectra and the value zero assigned to an empty class. Wherever the real boundary is in $g\ge\kappa a$, equations (5) and (15) identify it by $B/b=h(g)/q(g)$, and (18) gives

$$
0\le g_{\mathbb R}^{Y,Z}(a)-g_{\mathbb Z}^{Y,Z}(a)
\le\frac1{\pi c_a f_0}e^{-2\pi(1+\kappa)a}.
\tag{19}
$$

Consequently no charge-dependent pair of these thermal observations can produce a proportional integrality loss in the gap. If a sequence of real boundaries has positive leading slope, (19) applies on every subsequence bounded below by a fixed positive multiple of $a$. A subsequence with real boundary $o(a)$ already has at most $o(a)$ absolute loss. This is a statement about the two-equation relaxation, not about the effect of integrality in the full modular class.

The cancellation of temperature degeneracy is structural. One need not compare the small integer cost penalty to the equally small derivative of $h_Y/h_Z$. Reducing the allowed maximum cold response until its real count becomes an integer avoids that division entirely. Monotonicity of the ratio then pays the hotter cost, and continuous splitting restores its exact value.

## Fixed-temperature fractional boundary profile

For completeness, one can describe the microscopic optimal displacement more precisely at fixed $Y>Z>1$, using the exact integer cost formula already established. This is a phase statement; it is not needed for the uniform theorem.

Let $g_{\mathbb R}$ be the actual two-equation real boundary, put

$$
D=\frac{B_Z(a)}{h_Z(g_{\mathbb R})},
\qquad \theta=\{D\},\qquad p=Z/Y\in(0,1),
\qquad
A_p(t)=\frac{t^p-pt}{1-p}\quad(0\le t\le1).
\tag{20}
$$

$A_p$ is a continuous strictly increasing bijection of $[0,1]$ to itself. Let $\tau_p=A_p^{-1}$ and $\ell_p(\theta)=\theta-\tau_p(\theta)\ge0$. Then

$$
\boxed{
g_{\mathbb R}-g_{\mathbb Z}
=\frac{Z}{2\pi D}
\bigl[\ell_p(\theta)+o(1)\bigr],
}
\tag{21}
$$

where the $o(1)$ is an absolute error uniform over the fractional phase at fixed $Y,Z$. At integral $D$, the displacement is exactly zero.

To derive (21), write $N=\lfloor D\rfloor$. The integer-count construction places the optimal integer boundary between the gap at count $N$ and $g_{\mathbb R}$. At that boundary write $d=N+t$, $0\le t\le\theta$, and $\xi=D-d=\theta-t$. For nonintegral $D$, strict concavity of the fixed-pair response curve makes the packed minimum hotter cost continuous and strictly increasing with the gap, so its value equals $B_Y$ at the boundary. The exact formula is

$$
B_Y=d h_Y(g_{\mathbb Z})+\Phi_{g_{\mathbb Z}}(t).
\tag{22}
$$

Since $D-d\le1$ and $\beta_Z=2\pi/Z+o(1)$ at these large energies,

$$
g_{\mathbb R}-g_{\mathbb Z}
=\frac{Z\xi}{2\pi D}+o(D^{-1}).
\tag{23}
$$

Meanwhile the uniform fractional response asymptotic in the earlier cost note gives $\Phi_g(t)/h_Y(g)=t^p-t+o(1)$ for all $t\in[0,1]$. Expanding the hotter source in (22) from the real boundary using (23) gives

$$
t^p-t=(1-p)(\theta-t)+o(1),
\qquad A_p(t)=\theta+o(1).
\tag{24}
$$

Uniform continuity of the inverse of $A_p$ yields $t=\tau_p(\theta)+o(1)$, proving (21). The phase changes by order one across this exponentially small energy displacement; simply evaluating the arithmetic penalty at the original fractional phase $\theta$ would miss this effect.

The limiting phase function vanishes at both endpoints. Its endpoint behavior is

$$
\begin{aligned}
\ell_p(\theta)
&=\theta-[(1-p)\theta]^{1/p}[1+o(1)]
&& (\theta\downarrow0),\\
\ell_p(\theta)
&=\sqrt{\frac{2(1-\theta)}p}+O(1-\theta)
&& (\theta\uparrow1).
\end{aligned}
\tag{25}
$$

Thus approaching an integer from below produces a square-root edge in the limiting fractional profile. These are expansions of the limiting profile itself. For charge sequences whose fractional phase approaches an endpoint faster than the error in (21), no corresponding relative asymptotic for the actual displacement is asserted.

The fixed-pair phase law and the all-temperature transfer theorem serve different purposes. The former resolves the microscopic arithmetic boundary; the latter shows, without fixing temperatures or phase, that two thermal observations cannot turn this boundary effect into a proportional loss. More observations and their joint physical geometry remain necessary to affect the leading modular-gap slope.
