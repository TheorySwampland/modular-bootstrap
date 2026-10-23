# Actual transition variance of a thermal polynomial filter

The localized quadratic counting hierarchy has a uniform obstruction at sufficiently small linear filter degree. For every actual admissible real spectrum with a fixed positive proportional gap, a bounded thermal polynomial filter of the class below has transition variance exponentially larger than its amplitude. Consequently every shifted quadratic counting inequality is automatically satisfied, including after an arbitrarily small amplitude rescaling. The conclusion does not assume a continuous input density or a particular location of the filter's transition.

This is an actual-spectrum consequence of the existing modular moment reserve. It is not a bound on a majorant of the variance. It identifies a necessary increase in spectral resolution for the new arithmetic mechanism, without changing the physical gap bracket.

The [entry](../ENTRY.md) was read in full. The input is the actual row moment theorem in [input reserve](input-reserve.md), used at its recorded degree and with its original constants. The application is to [localized counting](localized-counting-hierarchy.md) and the [finite physical separator](local-atomic-separation.md). The new deductions have complete derivations below and await separate review.

## Statement

Fix $0<\kappa\le1$ and $\theta>0$. Put

$$
D_\theta=1+\theta+|\log\theta|,
\qquad
\eta_\theta=\frac1{1000D_\theta}.
\tag{1}
$$

Let $\nu$ be the primary measure of any member of $\mathcal U^{\mathbb R}_{12a+1}$ with shifted gap $E\ge\kappa a$. Choose any $b\in[0,\kappa]$ and any real polynomial $p$ satisfying

$$
p(0)=0,\qquad
0\le p(x)\le1\quad(0\le x\le1),\qquad
1\le n:=\deg p\le\eta_\theta a.
\tag{2}
$$

Define

$$
f(E)=p\left(e^{-\theta(E/a-b)}\right),
\qquad
A=\max_{0\le x\le1}p(x),
\qquad
V_J[f]=\int f(E)(1-f(E))\,d\nu_J(E).
\tag{3}
$$

The gap makes the argument of $p$ lie in $[0,1]$, so $0\le f\le A\le1$ on the physical support. The zero constant term and thermal summability make all integrals finite.

**Theorem.** For all sufficiently large $a$, depending only on $\kappa,\theta$, uniformly over the actual input $\nu$, the polynomial $p$, the normalization shift $b\in[0,\kappa]$, and every integer $|J|\le a/2$,

$$
\boxed{V_J[f]\ge A e^{15a}.}
\tag{4}
$$

The numerical exponent and degree coefficient are deliberately conservative. Their role is to exhibit an exponential lower bound at a positive linear degree scale, not to optimize that scale. The thermal scale $\theta$ is fixed as $a\to\infty$.

The normalization $b=0$ gives the variable used in the preceding local detector. The choice $b=\kappa$ allows a polynomial bounded only after the variable has been normalized at the actual proposed gap. Thus the conclusion does not depend on imposing an unnecessary bound at unphysical energies below the gap.

## Actual moment input

Use the raw scaled energy $e=E/a$, and set

$$
N=\lfloor2a/5\rfloor,
\qquad
\alpha_* =\frac{31\pi}{8},
\qquad
L_J(R)=\int_{a\le E\le9a}e^{-\pi E}R(E/a)\,d\nu_J(E).
\tag{5}
$$

The Gaussian anchors of [input reserve, equations (1)--(4)](input-reserve.md) imply the following inequality for every real polynomial $R$ of degree at most $N$ that is nonnegative on $[1,9]$:

$$
L_J(R)\ge\frac{e^{\alpha_*a}}{640}
\int_{7/2}^{9/2}R(e)\,de,
\qquad |J|\le a/2.
\tag{6}
$$

Indeed, the positive representing measure contains Gauss--Legendre atoms at $e_i=4+s_i/2$ with weights at least $e^{\alpha_*a}w_i/1280$. The remaining representing measure is positive. Gaussian quadrature integrates $R(4+s/2)$ exactly, giving (6). These are moments of the actual input; (6) does not assert pointwise density or the presence of the Gaussian nodes in its actual support.

The same input supplies a uniform thermal cap

$$
L_J(1)\le P_\nu(i/2)
\le C_\kappa e^{4\pi a},
\tag{7}
$$

where $C_\kappa$ is independent of $a,J,\nu$ after increasing the fixed charge threshold.

## An amplitude-preserving approximation

Write

$$
h(e)=p\left(e^{-\theta(e-b)}\right)
\left[1-p\left(e^{-\theta(e-b)}\right)\right].
\tag{8}
$$

It is nonnegative on $[1,9]$. Approximate it there by a real degree-$N$ polynomial $T_N$. The Bernstein ellipse of parameter $4$ for $[1,9]$, centered at $5$ with half-length $4$, has leftmost real part $-7/2$. Consequently

$$
\left|e^{-\theta(e-b)}\right|
\le e^{\theta(b+7/2)}
\quad\text{on this ellipse}.
\tag{9}
$$

Let

$$
B_{\theta,b}=7e^{\theta(b+7/2)}.
\tag{10}
$$

The Chebyshev expansion of $p$ on $[0,1]$ has coefficients bounded in absolute value by $2A$. Since $|T_k(z)|\le(2|z|+1)^k$, substitution of the thermal variable gives

$$
|p(e^{-\theta(e-b)})|
\le2A(n+1)B_{\theta,b}^{n}.
\tag{11}
$$

Using $A^2\le A$, the modulus of (8) on the ellipse is at most $6A(n+1)^2B_{\theta,b}^{2n}$. The Chebyshev coefficient bound from the circle of radius $4$ therefore gives an approximation with

$$
\|T_N-h\|_{[1,9]}\le\epsilon,
\qquad
\epsilon=4A(n+1)^2B_{\theta,b}^{2n}4^{-N}.
\tag{12}
$$

For completeness, the tail estimate used here is $\sum_{k>N}2M4^{-k}=(2M/3)4^{-N}$ when the ellipse supremum is at most $M$. The coefficients are real because $h$ is real on the interval. The factor $A$ in (12) is retained; replacing it by one would lose the small-amplitude conclusion.

The polynomial $R=T_N+\epsilon$ satisfies $R\ge h\ge0$ on $[1,9]$ and $0\le R-h\le2\epsilon$. Apply (6) to this positive majorant and use (7):

$$
\boxed{
L_J(h)\ge\frac{e^{\alpha_*a}}{640}
\int_{7/2}^{9/2}h(e)\,de
-2C_\kappa\epsilon e^{4\pi a}.}
\tag{13}
$$

This is the step that transfers the polynomial moment reserve to the actual thermal polynomial filter. Its sign follows from a positive majorant and an explicit error, rather than an assumed density approximation.

## Propagation into the Cardy core

Let

$$
H(x)=p(x)(1-p(x)),\qquad
I=[u,v]=[e^{-\theta(9/2-b)},e^{-\theta(7/2-b)}],
\qquad \ell=v-u.
\tag{14}
$$

The interval lies in $(0,1)$ because $b\le1$. Since $p(0)=0$ and its maximum is $A$, one has

$$
\max_{[0,1]}H\ge A/4.
\tag{15}
$$

If $A\le1/2$, evaluate at a maximum of $p$. If $A>1/2$, continuity supplies a point with $p=1/2$.

Put

$$
C_{\theta,b}=\frac4\ell
=\frac{4e^{\theta(7/2-b)}}{1-e^{-\theta}}.
\tag{16}
$$

A degree-$d$ polynomial bounded by $M$ on $I$ is bounded by $M C_{\theta,b}^d$ on $[0,1]$. To see this, rescale $I$ to $[-1,1]$; the whole unit interval then has rescaled coordinate of modulus at most $2/\ell$. The Chebyshev extrapolation inequality bounds an exterior evaluation by $M|T_d(z)|\le M(2|z|)^d$. Its elementary proof compares the polynomial with a multiple of $T_d$: a larger exterior value would create a sign change at every consecutive Chebyshev extremum and an additional exterior zero, exceeding the degree.

Apply this to $H$, whose degree is at most $2n$. Equations (15)--(16) give

$$
M_I:=\max_I H\ge\frac A4 C_{\theta,b}^{-2n}.
\tag{17}
$$

An elementary derivative estimate turns this peak into an integral. On rescaling $I$ to $[-1,1]$, each Chebyshev coefficient of $H$ has modulus at most $2M_I$, while $|T_k'|\le k^2$ on that interval. Thus

$$
\|H'\|_I\le\frac{4M_I(2n)^3}{\ell}.
\tag{18}
$$

On a one-sided interval of length $\ell/[8(2n)^3]$ adjoining a maximum, $H\ge M_I/2$. Using $de=|dx|/(\theta x)\ge|dx|/(\theta v)$ therefore gives

$$
\boxed{
\int_{7/2}^{9/2}h(e)\,de
\ge\frac{A\ell}{512\theta v\,n^3}
C_{\theta,b}^{-2n}.}
\tag{19}
$$

This estimate has no premise about where the transition of $p$ occurs. Even a filter intended to select a low-energy cluster has a quantitatively nonzero tail of transition variance in the core unless its degree is large enough.

## Completion of the actual lower bound

The decisive growth product is independent of the gap normalization shift:

$$
B_{\theta,b}C_{\theta,b}
=\frac{28e^{7\theta}}{1-e^{-\theta}},
\qquad
\log(B_{\theta,b}C_{\theta,b})
\le8D_\theta.
\tag{20}
$$

For $\theta\le1$, use $1-e^{-\theta}\ge\theta/2$; for $\theta\ge1$, use $1-e^{-\theta}\ge1-e^{-1}$. These inequalities give the stated bound directly. Also $\ell/v=1-e^{-\theta}$, so the prefactor in (19) is independent of $b$.

The ratio of the error term in (13) to its positive main term, using (12) and (19), is at most

$$
\operatorname{poly}_{\kappa,\theta}(n+1)
\exp\left[
\frac\pi8a-N\log4
+2n\log(B_{\theta,b}C_{\theta,b})
\right].
\tag{21}
$$

By (1)--(2), its exponent is at most

$$
\left[\frac\pi8-\frac25\log4+\frac{16}{1000}\right]a+O(1)
<-0.14a+O(1).
\tag{22}
$$

Thus the error is eventually at most half the main term, uniformly in $p,b,J,\nu$. Since $E\ge a$ on the band in (5), positivity also gives

$$
V_J[f]\ge e^{\pi a}L_J(h)
\ge c_\theta A n^{-3}
\exp\left[\frac{39\pi}{8}a-2n\log C_{\theta,b}\right].
\tag{23}
$$

Here $c_\theta>0$ is fixed. Equation (20) bounds the additional exponent loss by $16a/1000$. Since $39\pi/8-16/1000>15$, the polynomial prefactor is absorbed at all sufficiently large $a$. This proves (4). No upper estimate was treated as an attained value, and no continuous replacement was substituted for the actual spectrum.

## Every shifted quadratic is automatic

Take the exact row filter $F(E,L)=\mathbf1_{L=J}f(E)$ and write

$$
S=\int F\,d\nu,\qquad Q=\int F^2\,d\nu,
\qquad V=S-Q.
\tag{24}
$$

The actual lower bound implies $V\ge A$ at sufficiently large $a$, while $0\le F\le A$ gives $Q\le AS$.

If $S\le1$, then $S\ge V\ge A$, and hence $S^2-Q\ge S(S-A)\ge0$. This is the strongest shifted quadratic inequality in this range. If $S\ge1$, then

$$
V\ge\max\{A,(1-A)S\}
\ge\max\{A,1-A\}\ge\frac12.
\tag{25}
$$

The arithmetic requirement $V\ge\{S\}(1-\{S\})$ is then automatic because its right side is at most $1/4$. Consequently

$$
\boxed{(S-k)^2+k-Q\ge0
\quad\text{for every integer }k\ge0}
\tag{26}
$$

holds for every actual real modular input in this filter class, regardless of whether its multiplicities are integral.

There is no escape by multiplying the filter by an arbitrarily small charge-dependent amplitude: the proof retained $A$ throughout. The zero polynomial is trivial.

The same conclusion holds for a residue mask $F(E,L)=\mathbf1_{L\equiv J\pmod m}f(E)$ if the residue class contains one row with $|J|\le a/2$. Other selected rows add nonnegative transition variance, and $Q\le AS$ still holds. Thus the finite spin projection used in the physical separator cannot remove this obstruction through its high-energy aliases. Likewise, a filter formed by assigning one such polynomial to each of finitely many selected central rows obeys the same conclusion if each polynomial has the displayed degree bound: use the largest amplitude and its row in (24)--(25).

## Consequence for the new arithmetic route

The previous finite separator can resolve an isolated fractional atom with degree polynomial in $a$ under fixed isolation assumptions. The present result supplies a complementary necessary resolution statement: at the fixed scaled temperature $\theta/a$, the sufficiently small linear-degree class (2) cannot yield a localized quadratic exclusion at all. This is an obstruction for the actual input class, uniform over arbitrary coefficient cancellations and filter amplitudes.

It does not show that every linear degree fails, identify a sharp degree threshold, or exclude cold filters with a different charge-dependent thermal scale. It also does not exclude a filter outside this polynomial class, a row not covered by the reserve, or a higher-degree construction whose transition variance is genuinely small on the actual spectrum. No relation between the two asymptotic gap slopes follows from this result alone.

The remaining mechanism must combine sufficient spectral resolution with modular information forcing a fractional local count. For the present polynomial family, increasing localization order is mathematically necessary before the three-functional arithmetic certificate can become informative. Whether that increased resolution can be paired with a useful uniform modular localization theorem remains open.
