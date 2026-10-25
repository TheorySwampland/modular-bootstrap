# An integer cutoff collar and its completion budget

A linear-order finite jet admits a cutoff near $E=N/\pi$ with an atom-free collar. For every fixed power of the collar width, taking the proportionality $N/a$ sufficiently large makes the compact modular defect smaller than that power. This supplies a stable integer prefix, but no lower bound on the occupied energy frame needed to repair its defect.

A separate fixed-charge consequence identifies the necessary first-jet budget for appending an exact positive tail while freezing such a prefix. Its exponential scale agrees with the upper tail scale in [moving-temperature truncation](moving-temperature-laguerre-truncation.md). The fixed-charge onset in that necessary condition is not asserted to be uniform in a simultaneous large-charge limit.

The [entry](../ENTRY.md) was reread in full. The inputs are [positive Laguerre truncation](positive-laguerre-truncation.md), [compact modular accuracy](finite-jet-modular-accuracy.md), and the established width-six lower mass bound (13) of [hot local capacity](hot-local-capacity.md). Only the new cutoff and budget deductions are made here; no old certificate is replayed.

## Stable integer cutoff

Fix $u_0>1$, a nonempty compact physical moduli set $K$, and $\ell>0$. Let $a\to\infty$, let $N$ be odd with $N/a\to C>\pi$, and suppose a finite positive integer measure $\mu$ satisfies the complete mixed crossing jets through order $N$, with $u=4\pi E\ge u_0$, $E\ge|J|$, and integer spin. Put

$$
L=\frac N\pi,\qquad U=L+\ell a,\qquad
t=\sqrt{\frac{\pi a}{N}}.
\tag{ICC-1}
$$

Here $t$ remains in a compact subinterval of $(0,1)$. The fixed-temperature tail estimate is therefore uniform for all sufficiently large $a$:

$$
\int_{E>L}e^{-2\pi E}\,d\mu
\le C_C\exp[-2N+4\sqrt{\pi aN}].
\tag{ICC-2}
$$

Indeed (PLT-15) contributes $e^{-2(1-t)N}$ and its complete vacuum budget is at most $C_Ce^{2\pi a/t}$. Both terms in the exponent evaluate at the same Cardy saddle. The moving-temperature theorem extends the exponential scale to regimes where $N/a$ is unbounded, but that extension is unnecessary for the present fixed-$C$ collar.

The integer count $M=\mu((L,U])$ consequently obeys

$$
M\le C_C\exp[4\sqrt{\pi aN}+2\pi\ell a].
\tag{ICC-3}
$$

There are at most $M$ occupied energy values inside $(L,U)$, even after different spin rows are combined. Partition $[L,U]$ by those energies. An interval of length at least $\ell a/(M+1)$ contains no occupied energy in its interior. At its midpoint choose a radius one quarter of that length. This gives $R\in(L,U)$ and

$$
\boxed{
\mu\{E\in[R-\delta,R+\delta]\}=0,\qquad
\delta\ge\frac{\ell a}{4(M+1)}
\ge c_C a\,e^{-4\sqrt{\pi aN}-2\pi\ell a}.}
\tag{ICC-4}
$$

The quarter-length choice keeps the closed collar away from possible atoms at the interval endpoints. Atoms outside $[L,U]$ also lie outside this collar. Integrality is used precisely in passing from the mass bound to a bound on the number of occupied energies; positive real masses alone would not give that bound.

Let $\mu^{\le R}$ retain the primaries at $E\le R$, leaving the complete unit vacuum unchanged, and let $\mathcal D^{\le R}$ be its reduced crossing defect. Write

$$
m=\min_K\left\{y,\frac{y}{x^2+y^2}\right\}>0.
\tag{ICC-5}
$$

One has $m\le1$, since the product of the two heights at each physical point is at most one. A primary crossing column on $K$ has absolute value at most $C_Ke^{-2\pi mE}$. Combining (ICC-2) with $E\le U$ on the added interval gives

$$
\begin{aligned}
\sup_K|\mathcal D^{\le R}|
&\le C_K e^{Aa-cN}\\
&\quad+C_{K,C}\exp[-2mN+4\sqrt{\pi aN}+2\pi(1-m)\ell a].
\end{aligned}
\tag{ICC-6}
$$

The first term is the FJMA estimate at cutoff $L$; the second is the absolute contribution of the retained atoms between $L$ and $R$. No cancellation of that extra packet is assumed.

Define

$$
\begin{aligned}
q(C)&=4\sqrt{\pi C}+2\pi\ell,\\
d(C)&=\min\{cC-A,\ 2mC-4\sqrt{\pi C}-2\pi(1-m)\ell\}.
\end{aligned}
\tag{ICC-7}
$$

For every prescribed $p>0$, choose a fixed $C>\pi$ so large that $d(C)>p q(C)$. This is possible because $d(C)$ grows linearly and $q(C)$ grows like $\sqrt C$. Equations (ICC-4) and (ICC-6) then give

$$
\boxed{\sup_K|\mathcal D^{\le R}|=o(\delta^p)\qquad(a\to\infty).}
\tag{ICC-8}
$$

The choice of $C$ depends on $K,u_0,\ell,p$. One fixed $C$ is not claimed to beat every power. Movements of size less than $\delta$ cannot transfer an old atom across this cutoff. A protected first primary below $L$ is retained, but (ICC-8) supplies neither an inverse for energy movement nor a lower bound on internal separation or contact rank.

## Necessary budget for a frozen prefix

Now fix $a\ge4$ and a common shifted gap $g>r_0=1/(4\pi)$. Every exact positive modular spectrum in that class obeys

$$
\int h(E)\,d\mu=H_1(a),\qquad
h(E)=(E-r_0)e^{-2\pi E},\qquad
H_1(a)=(a+r_v)e^{2\pi a}(1-e^{-2\pi})^2,
\quad r_v=r_0+\frac2{e^{2\pi}-1}.
\tag{ICC-9}
$$

The width-six scalar-row lower bound in hot local capacity, applied with $y=\sqrt{a/R}$ and center $z=R+4$, gives

$$
\int_{R+1}^{R+7}e^{-2\pi yE}\,d\mu_0(E)
\ge\frac{c_{a,g}}R e^{2\pi\sqrt{aR}}
\tag{ICC-10}
$$

for all sufficiently large $R$, uniformly over the fixed-charge common-gap class. Since this interval lies strictly above the cutoff and $y<1$, multiplying its hot integrand by $(R-r_0)e^{-2\pi(1-y)(R+7)}$ yields

$$
\boxed{\int_{E>R}h(E)\,d\mu
\ge c'_{a,g}\exp[-2\pi R+4\pi\sqrt{aR}].}
\tag{ICC-11}
$$

The omitted factor is bounded below at large $R$: its logarithm is $-14\pi+14\pi\sqrt{a/R}$, and $(R-r_0)/R\to1$. This is a direct deduction from the existing local capacity estimate.

For a proposed frozen head $\nu$ supported at $E\le R$, its available first-jet tail budget is

$$
\delta_R^{\rm jet}=H_1(a)-\int h\,d\nu.
\tag{ICC-12}
$$

A positive exact completion with no changes below $R$ requires $\delta_R^{\rm jet}$ to be at least the right side of (ICC-11). If it is smaller, any completion retaining the cutoff division must decrease the old head's $h$-mass by at least that deficit. The empty collar above makes the division stable under sufficiently small movements, but does not supply those movements.

At $R=N/\pi$ and fixed $a$, the necessary exponential factor in (ICC-11) is $e^{-2N+4\sqrt{\pi aN}}$. The upper bound for the discarded first-jet mass of a finite jet witness has exactly this exponential factor by (MTL-28) with $k=1$, up to powers of $N$. Thus the upper and necessary startup budgets agree at exponential scale. An upper bound does not guarantee that a particular witness leaves the required amount available: its actual residual can be much smaller or zero.

The onset and constant in (ICC-11) are fixed-charge quantities inherited from local capacity. No uniform large-charge lower bound at $R\asymp a$ is inferred from them. Neither the stable collar nor the calibrated first-jet budget establishes the missing positive integer tail or the global inverse needed for an all-level completion.

## Limitation of the positive coefficient cone

There is also an exact limit on one-copy exclusion using the PLT budget alone. Write $f_n(u)=-e^{-u/2}L_n(u)$ for odd $n$. At $a\ge2$, every complete odd vacuum budget satisfies

$$
A_{a,n}\ge A_{a,1}
=e^{2\pi a}\left[(1+4\pi a)(1-r)^2+8\pi r(1-r)\right],
\qquad r=e^{-2\pi}.
\tag{ICC-13}
$$

Indeed $e^{2\pi x}[L_n(-4\pi x)-L_1(-4\pi x)]$ has nonnegative Taylor coefficients for $n\ge1$. Its second derivative is nonnegative for $x\ge0$, so its unit second difference at $a-2,a-1,a$ is nonnegative. This proves (ICC-13) with both vacuum null terms retained.

Let $P$ be any physical positive integer packet of total count $M$, at arbitrary energies and spins. The bound $|f_n(u)|\le1$ implies, for any finitely supported coefficients $c_n\ge0$,

$$
\boxed{
\sum_{n\text{ odd}}c_n A_{a,n}
-P\!\left(\sum_{n\text{ odd}}c_n f_n\right)
\ge(A_{a,1}-M)\sum_{n\text{ odd}}c_n.}
\tag{ICC-14}
$$

In particular, every such residual budget stays nonnegative after removing the response of any packet with $M\le\lfloor A_{a,1}\rfloor$, independently of the available order. This covers the geometrically weighted positive PLT polynomials. Whenever their primary response is nonnegative on the allowed remaining domain, budget nonnegativity alone therefore cannot rule out even a prescribed unit atom in an annulus. Taking more members of this nonnegative-coefficient cone does not change the conclusion.

This is not a positive completion theorem: a residual moment vector can fail other constraints despite passing all these sign tests. Signed coefficient cancellation, a comparison with an already nearly saturated core, or another integer-sensitive observable remains necessary for that stronger conclusion.
