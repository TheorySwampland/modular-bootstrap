# Exponentially accurate relative crossing beyond the true bound

This note constructs positive finite integer spectra whose reduced modular crossing error is exponentially small, uniformly on a fixed two-dimensional neighborhood of the self-dual point, even though their gap slope exceeds the established universal bound. Thus this strong-looking relative accuracy does not supply the exact spectra required by the problem. The construction is a new application of the positive periodized S-vacuum density in the cited [prior reference analysis](../../modular-bootstrap-kappa-bound-2/work/selected-injection/profile.md), equations (20)–(23), and cumulative integer rounding. It does not improve the bounds on $\gamma_{\mathbb Z}$.

## Statement

Set $a=(c-1)/12$ and use the shifted primary energy $E=\Delta-a$. Write

$$
V_a(\tau)=e^{2\pi a\operatorname{Im}\tau}|1-e^{2\pi i\tau}|^2,
\qquad
\widehat V_a(\tau)=\sqrt{\operatorname{Im}\tau}\,V_a(\tau).
$$

For a primary measure $\nu$, put

$$
P_\nu(x+iy)=\int e^{-2\pi yE+2\pi ixJ}\,d\nu(E,J),
\qquad F_{a,\nu}(\tau)=\widehat V_a(\tau)+\sqrt y\,P_\nu(\tau).
$$

**Theorem.** For every fixed $0<\kappa<1$, there exist a compact neighborhood $K$ of $i$ with nonempty interior, constants $L>\kappa$ and $\delta>0$, and, for every sufficiently large real $a$, a finite positive integer measure $\nu_a$ such that

* $J\in\mathbb Z$ and $E\ge |J|$ at every atom;
* the exact lowest shifted energy is $\kappa a$, with a scalar unit atom there;
* every atom lies below $La$;
* $F_{a,\nu_a}$ is exactly $T$ invariant and

    $$
    \sup_{\tau\in K}
    \frac{|F_{a,\nu_a}(\tau)-F_{a,\nu_a}(-1/\tau)|}
    {\widehat V_a(\tau)+\widehat V_a(-1/\tau)}
    \le e^{-\delta a}.
    \tag{1}
    $$

For the concrete choice $\kappa=1/2$, one may take

$$
K=\{x+iy:|x|\le1/100,\ |y-1|\le1/100\},
\qquad L=4,\qquad\delta=2/5.
\tag{2}
$$

The threshold in $a$ is finite but is not evaluated. These finite spectra have positive integer multiplicities, the vacuum with multiplicity one, uncensored support, local finiteness and all-temperature convergence. They are not exactly $S$ invariant. In (2), their gaps satisfy

$$
\frac{\Delta_1}{c}=\frac{3a/2}{12a+1}\longrightarrow\frac18>0.116837.
$$

Consequently, even exponentially accurate relative crossing on this entire open patch is compatible with a slope that is universally excluded for exact modular spectra.

## Positive reference

For $a>2$ and $X>0$, define

$$
w_a(X)=\sqrt2 X^{-1/2}
\left[\cosh(2\pi\sqrt{2aX})-\cosh(2\pi\sqrt{2(a-2)X})\right].
$$

It is positive, and direct Gaussian integration gives

$$
\int_0^\infty e^{-2\pi pX}w_a(X)\,dX
=p^{-1/2}e^{\pi a/p}(1-e^{-2\pi/p}),\qquad \operatorname{Re}p>0.
\tag{3}
$$

On each integer spin row let

$$
d\mu_{a,J}(E)=\frac12w_a\left(\frac{E+J}{2}\right)
w_a\left(\frac{E-J}{2}\right)\mathbf1_{E>|J|}\,dE.
$$

As established in the cited prior analysis, its primary transform is the absolutely convergent periodization

$$
P_{\mu_a}(\tau)=\sum_{n\in\mathbb Z}\frac1{|\tau+n|}
V_a\left(-\frac1{\tau+n}\right).
\tag{4}
$$

The $n=0$ summand obeys $\sqrt y\,|\tau|^{-1}V_a(-1/\tau)=\widehat V_a(-1/\tau)$. Therefore

$$
F_{a,\mu_a}(\tau)=\widehat V_a(\tau)+\widehat V_a(-1/\tau)+D_a(\tau),
\qquad
D_a(\tau)=\sqrt y\sum_{n\ne0}\frac1{|\tau+n|}V_a\left(-\frac1{\tau+n}\right).
\tag{5}
$$

The first two terms are exactly $S$ invariant. Only $D_a$ contributes to their crossing residual.

Choose a sufficiently small compact neighborhood $K$ of $i$, and set $K'=K\cup S(K)$. There are constants $m>0$ and $q<m$ such that

$$
\operatorname{Im}\tau\ge m,
\qquad
\sup_{n\ne0}\frac{\operatorname{Im}\tau}{|\tau+n|^2}\le q
\qquad(\tau\in K').
\tag{6}
$$

Here $m$ may be chosen arbitrarily close to $1$; at $i$ the second supremum is $1/2$. The prefactor of the $n$th summand in $D_a$ is uniformly $O((1+|n|)^{-3})$: use $|1-e^z|\le |z|e^{\max(\operatorname{Re}z,0)}$ with $z=-2\pi i/(\tau+n)$. Hence

$$
\sup_{K'}|D_a|\le C_K e^{2\pi qa}.
\tag{7}
$$

Also, since $|1-e^{2\pi i\tau}|\ge1-e^{-2\pi m}$ on $K'$,

$$
\widehat V_a(\tau)+\widehat V_a(-1/\tau)\ge C_K' e^{2\pi ma},\qquad \tau\in K,
\tag{8}
$$

where $C_K'>0$ is independent of $a$.

## Gap and cutoff cost

The density admits a simple global upper bound. By differentiating the cosh in its parameter and using $\sinh u\le ue^u$ for $u\ge0$,

$$
w_a(X)\le8\sqrt2\pi^2\sqrt X\,e^{2\pi\sqrt{2aX}}.
$$

Cauchy–Schwarz gives $\sqrt{E+J}+\sqrt{E-J}\le2\sqrt E$. Summing over the at most $2E+1$ integer rows that meet energy $E$ yields, with an absolute constant $C$,

$$
\sum_{J\in\mathbb Z}\frac{d\mu_{a,J}}{dE}(E)
\le C(E+1)^2e^{4\pi\sqrt{aE}}.
\tag{9}
$$

Choose $m<1$ sufficiently near $1$ that

$$
2\sqrt\kappa-m\kappa<m.
\tag{10}
$$

This is possible precisely because $(1-\sqrt\kappa)^2>0$. For $y\ge m$, the absolute transform of the removed low band $E\le\kappa a$ is bounded by

$$
C(1+a)^3\exp\{2\pi a(2\sqrt\kappa-m\kappa)\}.
\tag{11}
$$

Indeed, $4\pi\sqrt{aE}-2\pi mE$ is increasing through that interval because $m\sqrt\kappa<1$.

Choose a fixed $L>1/m^2$ sufficiently large that

$$
2\sqrt L-mL<m.
\tag{12}
$$

Above $La$, the exponent in (9) minus $2\pi mE$ has derivative at most $-2\pi(m-1/\sqrt L)<0$. Integration of its polynomial prefactor then bounds the removed high tail by

$$
C_L(1+a)^2\exp\{2\pi a(2\sqrt L-mL)\}.
\tag{13}
$$

Let $\widetilde\mu_a$ be the restriction of $\mu_a$ to $\kappa a<E\le La$. Equations (11)–(13) control $P_{\widetilde\mu_a}-P_{\mu_a}$ uniformly on $K'$, including every angular coordinate, since the spin phase has modulus one.

## Integer rounding

For each of the finitely many rows $|J|<La$, cumulatively round $\widetilde\mu_{a,J}$ downward to unit atoms. More explicitly, if $M_J(E)$ is its cumulative mass, put one atom at the first energy at which $M_J$ reaches $k$, for each integer $1\le k\le\lfloor M_J(La)\rfloor$. The cumulative error lies in $[0,1)$, and integration by parts gives

$$
0\le\int e^{-2\pi yE}\,d(\widetilde\mu_{a,J}-\nu_{a,J}^{\rm round})(E)
\le e^{-2\pi y\kappa a}.
\tag{14}
$$

This remains true at row openings $E=|J|$; the density vanishes there and carries no boundary atom. The inverse cumulative nodes lie strictly above $\kappa a$. Their integer spins and uncensored support are unchanged.

Add one scalar unit atom at $E=\kappa a$ and call the result $\nu_a$. On $K'$,

$$
|P_{\nu_a}-P_{\widetilde\mu_a}|
\le(2La+2)e^{-2\pi m\kappa a}.
\tag{15}
$$

This bound is independent of the reference's exponentially large total mass. The number of distinct output nodes may be exponentially large; no efficient enumeration is claimed.

Combining (5), (7), (11), (13), (15), and (8), the normalized crossing residual is a polynomial in $a$ times at most $e^{-\delta_0a}$, where any smaller positive constant than

$$
\delta_0=2\pi\min\{m-q,\ m-2\sqrt\kappa+m\kappa,\ m-2\sqrt L+mL,\ m(1+\kappa)\}
\tag{16}
$$

can be used after increasing the charge threshold. This proves (1).

## Concrete rate

For (2), the union $K'$ lies inside

$$
|x|\le11/1000,\qquad99/100\le y\le1011/1000.
$$

Thus (6) holds with $m=99/100$ and $q=253/500$. For the nonzero translate bound, the worst possible $|n+x|$ is $989/1000$, and

$$
\frac{99/100}{(989/1000)^2+(99/100)^2}<\frac{253}{500}.
$$

The function $y/((989/1000)^2+y^2)$ decreases on this height interval. With $\kappa=1/2$ and $L=4$, the four entries in the minimum in (16) are

$$
0.484,\qquad1.485-\sqrt2,\qquad0.95,\qquad1.485.
$$

The smallest is $1.485-\sqrt2>0.07$, so $\delta_0>0.14\pi>0.4$. This strict margin absorbs all polynomial prefactors and proves the stated rate.

## Consequence for the extremal problem

The accepted universal upper theorem excludes exact admissible spectra with the gap slope in (2) at sufficiently large $a$. The constructed finite functions are therefore concrete examples of misleading asymptotic feasibility if crossing errors are only measured relative to the growing vacuum. The theorem controls a full patch, rather than a finite grid, so making a relative-error grid denser does not repair the issue.

For every fixed $p>0$, the left side of (1) is also $o(c^{-p})$. Thus crossing to every algebraic relative order in $1/c$ on this patch is compatible with an excluded primary-gap slope. This statement concerns the actual error bound and does not assume that the charge-dependent atom locations or integer multiplicities have a smooth asymptotic expansion.

Absolute crossing at a fixed charge, or at charges remaining within one fixed compact window while accuracy tends to zero, is different. The [compact-window criterion](integrality-transfer.md) then gives an exact target. Here the charge itself tends to infinity, and (1) permits a residual whose absolute scale still grows exponentially. No contradiction with that criterion occurs. The construction supplies neither a new lower bound nor a value of $\gamma_{\mathbb Z}$.
