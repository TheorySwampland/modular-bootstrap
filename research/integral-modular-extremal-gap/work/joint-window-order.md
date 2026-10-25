# Joint Bessel and cutoff order

Growing cutoff derivatives have an exact discrete-order representation. A derivative of order $r$ is a positive binomial mixture of Bessel windows with orders between $n-r$ and $n+r$. Consequently nonnegative differential filters cannot improve the cold-to-turning contrast of the lowest retained Bessel order, even when both orders grow linearly with charge. A useful new filter must use cancellations between those orders.

Signed filters do have genuine large-order cancellation: their value at the turning point is an explicit generalized Laguerre polynomial. That value alone does not control the full tail. A separate contour calculation rules out a natural real-root branch at the proposed outer cutoff: with $b=9/25$, no single dominant positive real saddle can put the vacuum contribution inside $x\le3/20$ if every filter root lies to the right of its active contour symbol and the compact seed retains the required regularity. This obstruction is independent of the root distribution. It does not exclude general signed filters, complex saddles or clipping that pays their full tail cost.

The [entry](../ENTRY.md) was read in full. The exact seed and ordinary modular pairing are those of [threshold source reduction](threshold-source-reduction.md). The fixed-derivative recurrences and Laguerre-domain closure are in [actual window derivatives](window-derivative.md); the distinction between Bessel order and cutoff order is developed in [growing Bessel order](annulus-window-separation.md). The existing [common-filter contour](window-filter-normalization.md) concerns shifted cutoffs with fixed seed orders. Here the cutoff is fixed after differentiation, the seed order grows, and the actual differential symbol is retained. These deductions use no new numerical certificate and have not received an independent review.

## Exact order calculus

For every integer $m$, define the entire coefficient function

$$
H_m(B,E)
=[z^m]\exp\left(2\pi Bz+\frac{2\pi(B-E)}z\right).
\tag{JWO-1}
$$

For $E<B$, this is $(B/(B-E))^{m/2}I_m(4\pi\sqrt{B(B-E)})$, with the same coefficient definition at the turning point and on its oscillatory side. Thus the compact seed and its Hankel transform are

$$
f_{n,B}=\mathbf1_{[0,B]}H_{-n}(B,\cdot),
\qquad Hf_{n,B}=H_{n+1}(B,\cdot),
\qquad u_{n,B}=f_{n,B}-Hf_{n,B}.
\tag{JWO-2}
$$

Differentiating the generating function gives

$$
\partial_BH_m=2\pi(H_{m-1}+H_{m+1}).
\tag{JWO-3}
$$

The compact factor has a zero of order $n$ at its moving endpoint. Therefore, for $0\le r\le n$, no endpoint distribution occurs and

$$
\boxed{
\partial_B^r u_{n,B}
=(2\pi)^r\sum_{k=0}^r\binom rk
u_{n+r-2k,B}.}
\tag{JWO-4}
$$

For the compact part, reverse the binomial index after applying (JWO-3); the transformed part already has the displayed order. This proves (JWO-4) exactly at each charge, without assuming that $r$ is fixed.

Let $\mathsf S$ shift the seed-order index by one. Every real differential polynomial of degree $r$ consequently satisfies

$$
\boxed{
p(\partial_B)u_{n,B}
=p\bigl(2\pi(\mathsf S+\mathsf S^{-1})\bigr)u_{n,B},
\qquad r\le n.}
\tag{JWO-5}
$$

It is a finite signed order filter. Normalized unit-origin windows can be handled by conjugating the differential operator through their nonzero scalar normalizer; this changes the polynomial coefficients at the chosen cutoff, not the finite-order representation. It is simpler to retain the raw window and its actual origin value throughout.

The smallest possible residual seed order is $n-r$. Absolute all-spin pairing against the physical $\sqrt E$ kernel weight requires $n-r\ge2$, as proved in the preceding order note. For applications of the already accepted twelfth-Laguerre-domain closure, one may take the stronger fixed margin

$$
n-r\ge32.
\tag{JWO-6}
$$

Then every window on the right of (JWO-5) has that closure separately. The sum is finite at every charge, so its full completion identity is exact even if its coefficients are exponentially large. No uniform Laguerre-domain norm is assumed. At $n/a\to\lambda$, $r/a\to\sigma$, the fixed margin in (JWO-6) leaves the same leading restriction $\lambda\ge\sigma$.

## What a nonnegative filter cannot gain

For $m\ge1$, put $h_{m,B}=H_m(B,\cdot)$ and

$$
h_{m,B}(B)=\frac{(2\pi B)^m}{m!},
\qquad
\frac{h_{m,B}(E)}{h_{m,B}(B)}
=\sum_{k\ge0}\frac{[4\pi^2B(B-E)]^k}{k!(m+1)_k},
\quad 0<E<B.
\tag{JWO-7}
$$

Each nonconstant term strictly decreases with $m$. For any finite mixture $T=\sum_m c_mh_{m,B}$, $c_m\ge0$, not all zero, its normalized cold value is a convex combination of these ratios:

$$
\frac{T(E)}{T(B)}
=\sum_m\frac{c_mh_{m,B}(B)}{T(B)}
\frac{h_{m,B}(E)}{h_{m,B}(B)}
\le\frac{h_{m_{\min},B}(E)}{h_{m_{\min},B}(B)}.
\tag{JWO-8}
$$

This is uniform in the number and sizes of the coefficients. By (JWO-4), it applies to every pure growing cutoff derivative and to every polynomial in $\partial_B$ with nonnegative coefficients. The corresponding compact part is nonnegative, so the magnitude of the negative part of its cold odd window is at most $T(E)$. Its tail supremum is at least $T(B)$. Thus there is no hidden cold-to-tail contrast gain over the lowest retained order. This statement does not by itself decide the sign after another signed filter; it identifies exactly where cancellation must enter a proposed improvement.

## Turning-point cancellation is a Laguerre polynomial

Consider the repeated signed factor $(4\pi-\partial_B)^r$ and write $m=n+1$, $\alpha=2\pi B$. At $E=B$, the contour multiplier is

$$
4\pi-2\pi(z+z^{-1})
=-2\pi\frac{(z-1)^2}{z}.
\tag{JWO-9}
$$

Coefficient extraction therefore gives the exact identity

$$
\boxed{
\left[(4\pi-\partial_B)^rH_m(B,E)\right]_{E=B}
=(-2\pi)^r\frac{(2r)!}{(m+r)!}
\alpha^{m-r}L_{2r}^{(m-r)}(\alpha).}
\tag{JWO-10}
$$

Here evaluation at $E=B$ occurs after differentiating at fixed $E$. The identity follows by expanding $(z-1)^{2r}e^{\alpha z}$ and using the finite defining sum of $L_{2r}^{(m-r)}$. It holds in the regime $r\le n$ under discussion. For a general repeated factor $q-\partial_B$, the corresponding value is

$$
\sum_{\ell=0}^r\binom r\ell(q-4\pi)^{r-\ell}
(-2\pi)^\ell\frac{(2\ell)!}{(m+\ell)!}
\alpha^{m-\ell}L_{2\ell}^{(m-\ell)}(\alpha).
\tag{JWO-11}
$$

Thus the turning value can have actual high-degree zeros. A fixed-order prefactor estimate cannot be extrapolated through them. Conversely, a small or zero value in (JWO-10) does not imply a small supremum or weighted integral on $E>B$. Those are norms on an interval and the entire infinite tail, and are the quantities entering the ordinary variation-dual error. No bound for those norms follows merely from a Laguerre zero.

## A real-root contour obstruction

The raw Hankel term of the filtered window has the exact contour representation

$$
p(\partial_B)H_m(B,E)
=\frac1{2\pi i}\oint
e^{2\pi Bz+2\pi(B-E)/z}
p\bigl(2\pi(z+z^{-1})\bigr)z^{-m}\frac{dz}{z}.
\tag{JWO-12}
$$

Set $B=ba$, $E=xa$, $\lambda=m/a$, and suppose the degree-$r$ filter has real roots $q_1,\ldots,q_r$. Its nonzero leading coefficient adds only a constant to the logarithmic phase. At a proposed positive real saddle $z=y<1$, assume every root lies to the right of the active symbol:

$$
C=2\pi(y+y^{-1}),\quad
D=2\pi(y-y^{-1})<0,\quad
\delta_i=q_i-C>0,\quad
\sigma=r/a\le\lambda.
\tag{JWO-13}
$$

The last inequality follows in particular from (JWO-6). No hypothesis about the distribution of the positive $\delta_i$ is made.

For a single dominant positive real contour saddle, its radial phase at general $z=e^t$ is

$$
\phi_x(t)=2\pi be^t+2\pi(b-x)e^{-t}
-\lambda t+\frac1a\sum_{i=1}^r
\log\left(q_i-2\pi(e^t+e^{-t})\right).
\tag{JWO-14}
$$

The scalar canonical action adds $4\pi\sqrt x$. At a joint interior vacuum saddle, differentiation in $x$ forces $y=\sqrt x$. Define

$$
A_0=2\pi[(b+1)y-b/y],\qquad
K=2\pi[(b-1)y+b/y],\qquad
s_1=\frac1a\sum_i\delta_i^{-1},\quad
s_2=\frac1a\sum_i\delta_i^{-2}.
\tag{JWO-15}
$$

Radial stationarity and radial curvature at that point are exactly

$$
\lambda=A_0+|D|s_1,
\qquad
\mathcal H=K-Cs_1-D^2s_2.
\tag{JWO-16}
$$

The angular second derivative of the real part of the phase on $|z|=y$ is $-\mathcal H$. Consequently a nondegenerate dominant point on that circle requires $\mathcal H>0$. A negative $\mathcal H$ makes the real point a local angular minimum and excludes this positive-circle saddle mechanism, irrespective of global contour estimates.

Suppose the desired saddle is below the unfiltered vacuum saddle, so $A=-A_0>0$. Cauchy--Schwarz gives $s_2\ge s_1^2/\sigma$, and (JWO-16) then yields

$$
\mathcal H
\le K-\frac C{|D|}(\lambda+A)
-\frac{(\lambda+A)^2}{\sigma}
\le K-\frac C{|D|}(\lambda+A)
-\frac{(\lambda+A)^2}{\lambda}.
\tag{JWO-17}
$$

Minimizing the last penalty over $\lambda>0$ proves the necessary condition

$$
\boxed{
\mathcal H\le K-A\left(1+\sqrt{1+\frac C{|D|}}\right)^2,
\qquad
\frac KA>
\left(1+\sqrt{\frac2{1-x}}\right)^2
\quad\text{if }\mathcal H>0.}
\tag{JWO-18}
$$

For degree zero, stationarity with $A_0<0$ is already impossible; no division by $\sigma=0$ is needed. Multiple roots and a charge-dependent root distribution do not change the argument. The calculation also permits $n-r$ to grow sublinearly instead of staying fixed.

At the proposed outer cutoff $b=9/25$ and any candidate saddle $0<x\le3/20$,

$$
\frac KA
=\frac{(1+x)b-x}{(1-x)b-x}
\le\frac{22}{13}
<(1+\sqrt2)^2
\le\left(1+\sqrt{\frac2{1-x}}\right)^2.
\tag{JWO-19}
$$

The ratio on the left increases with $x$ on this interval. Equation (JWO-19) contradicts the necessary condition in (JWO-18) with a fixed margin. Therefore the whole branch (JWO-13) has no dominant positive real contour saddle capable of moving the vacuum contribution into the desired gap at this cutoff. The exact vacuum null factors change only subexponential factors at a fixed positive scalar saddle, so they do not remove that strict phase obstruction.

This conclusion is deliberately about a contour mechanism. It does not prove that the complete filtered integral is small, or that its other saddles cannot contribute with a useful sign. The compact term in the odd window has relative contour amplitude $y^{2n+1}$ at such a positive saddle; the argument concerns the Hankel-dominated branch used by the preceding cold-window tests. Filters with roots in other positions, saddle mergers, or several complex contributions require their actual signed sum and tail norm.

## Remaining issue

The identities above turn the joint-order proposal into an explicit finite order-filter problem. Positive coefficient filters have no contrast advantage. The natural signed real-root branch that tries to suppress the outer cold vacuum region cannot do so through one stable positive real saddle at $b=.36$. Signed filters can instead enter oscillatory or competing-saddle regimes, and their Laguerre turning zeros show why neither the fixed-order tail estimate nor a single turning value settles those regimes.

A decisive extension would need a uniform sign-valid annulus test together with a norm bound for its complete turning and oscillatory tail, or a theorem excluding that joint possibility. Those requirements remain unresolved. No new variation cap violation, positive initializer, or primary-gap bound is claimed.
