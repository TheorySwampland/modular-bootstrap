# Growing order in the annulus window test

Increasing the Bessel order linearly with charge does not strengthen the sign-compatible annulus obstruction. It improves the remote tail relative to the turning point, but also changes the turning-point normalization. After that normalization is retained, the cold vacuum action decreases pointwise and its maximizing saddle moves outward. The enlarged family consisting of a linearly growing Bessel order and one sign-changing cutoff derivative has exactly the same optimal limiting lower rate as the fixed-order construction.

There is also an elementary restriction on genuinely growing cutoff derivatives: an order-$r$ derivative of an order-$n$ window has the all-spin absolute pairing needed here only when $r\le n-2$. Thus a fixed order-$32$ window cannot be differentiated to arbitrarily growing order while retaining this completion argument. Simultaneously growing both orders remains a different unresolved family; the result below does not exclude it.

The [entry](../ENTRY.md) was read in full. The exact compact Bessel function and its Hankel transform are from [threshold source reduction](threshold-source-reduction.md), and the sign-compatible cutoff test and full-source pairing are from [the positive-annulus bound](neutral-dual-bound.md). The source class is the full [one-threshold variation problem](threshold-source-variation.md). All asymptotics below are derived from positive Bessel series and elementary tail bounds; no numerical certificate or independent audit of previous work is used.

## Order parameter

Fix $b>0$, let $B=ba$, and choose an integer $n_a=\lfloor\lambda a\rfloor$ with fixed $\lambda>0$. The odd window is

$$
\begin{aligned}
U_{n,B}(E)&=\frac{f_{n,B}(E)-Hf_{n,B}(E)}{d_n(4\pi B)},\\
f_{n,B}(E)&=\mathbf1_{[0,B]}(E)
(1-E/B)^{n/2}I_n(4\pi B\sqrt{1-E/B}),\\
(Hf_{n,B})(E)&=
\frac{J_{n+1}(4\pi B\sqrt{E/B-1})}
{(E/B-1)^{(n+1)/2}},\\
d_n(z)&=I_n(z)-I_{n+1}(z).
\end{aligned}
\tag{AWS-1}
$$

The entire quotient specifies $Hf$ on either side of $E=B$. The first term is compactly supported: it is not analytically continued to $E>B$. Each sufficiently large $n_a$ gives the same exact ordinary completion identity, with $U_{n,B}(0)=1$. The order grows with $a$ but is held fixed when the cutoff $b$ is differentiated at that charge.

Define

$$
\Phi_\lambda(z)=\sqrt{\lambda^2+z^2}
+\lambda\log\frac{z}{\lambda+\sqrt{\lambda^2+z^2}},
\qquad D_{\lambda,b}=\Phi_\lambda(4\pi b).
\tag{AWS-2}
$$

The positive series of $I_n(az)$ and Stirling's formula give

$$
\frac1a\log I_{n_a}(az)\longrightarrow\Phi_\lambda(z),
\qquad
\frac{I_{n_a+1}(az)}{I_{n_a}(az)}
\longrightarrow\frac{z}{\lambda+\sqrt{\lambda^2+z^2}}<1.
\tag{AWS-3}
$$

For the first limit, the maximizing series index satisfies $k/a=(\sqrt{\lambda^2+z^2}-\lambda)/2$; terms outside a fixed neighborhood have a strictly smaller rate, and the remaining number of terms costs only a subexponential factor. The neighboring-order ratio follows from the same concentration, or from the positive-series recurrence. Consequently

$$
d_{n_a}(4\pi ba)=\exp[aD_{\lambda,b}+o(a)].
\tag{AWS-4}
$$

These statements are uniform when the fixed parameters stay in compact subsets of their stated open domains. No fixed-order $I_n$ approximation is used at $n\asymp a$.

## Cold action and exact tail scale

Put $E=ax$, with $0<x<b$, and define

$$
S_{\lambda,b}(x)=\sqrt{\lambda^2+16\pi^2b(b-x)}.
\tag{AWS-5}
$$

The ratio of the first term in (AWS-1) to its positive cold Hankel transform contains $(1-x/b)^{n_a+1/2}$. Therefore the first term is exponentially smaller on every compact subinterval of $0<x<b$. The window is negative there and has action

$$
\begin{aligned}
u_{\lambda,b}(x)
&=S_{\lambda,b}(x)
+\lambda\log\frac{4\pi b}{\lambda+S_{\lambda,b}(x)}
-D_{\lambda,b},\\
\frac1a\log[-U_{n_a,ba}(ax)]&\longrightarrow u_{\lambda,b}(x).
\end{aligned}
\tag{AWS-6}
$$

For the oscillatory tail set $s=E/(ba)-1\ge0$. The elementary real Bessel bounds give

$$
|Hf_{n_a,ba}(E)|
\le\min\left\{
\frac{(2\pi ba)^{n_a+1}}{\Gamma(n_a+2)},
s^{-(n_a+1)/2}\right\}.
\tag{AWS-7}
$$

Write

$$
A_{\lambda,b}=\lambda\left[1+\log\frac{2\pi b}{\lambda}\right],
\qquad T_{\lambda,b}=A_{\lambda,b}-D_{\lambda,b}.
\tag{AWS-8}
$$

Choose a fixed sufficiently large splitting value of $s$ in (AWS-7). The bounded part has polynomial physical volume in $a$, while the remaining dyadic shells converge geometrically with an order proportional to $n_a$. It follows that both the tail supremum and its full-spin weighted moment have upper rate $T_{\lambda,b}$:

$$
\begin{aligned}
\sup_{E\ge ba}|U_{n_a,ba}(E)|
&\le e^{aT_{\lambda,b}+o(a)},\\
\sum_J\int_{\max(ba,|J|)}^\infty
|U_{n_a,ba}(E)|\sqrt E\,d\omega_J(E)
&\le e^{aT_{\lambda,b}+o(a)}.
\end{aligned}
\tag{AWS-9}
$$

The exponent is attained already on the scalar interval $E=ba+v$, $1\le v\le2$. Indeed, the alternating series for the Bessel quotient, divided by its value at zero, converges there to $\exp(-4\pi^2bv/\lambda)>0$. That interval contributes only polynomial measure factors. Thus neither norm in (AWS-9) can replace $T_{\lambda,b}$ by a smaller rate. One fixed cutoff derivative adds only polynomial factors and does not change this tail rate. The latter follows by differentiating the entire quotient and using (AWS-7) for its adjacent orders; a fixed derivative loses only a fixed tail power.

The parameter $\lambda$ improves the decay farther beyond the turning point. It does not preserve the fixed-order turning scale $e^{-4\pi ba}$. This distinction matters when normalizing a clipped window into a variation-dual test. In fact, the exact positive series gives the underlying monotonicity before taking a charge limit:

$$
\frac{Hf_{n,B}(E)}{Hf_{n,B}(B)}
=\sum_{k\ge0}\frac{[4\pi^2B(B-E)]^k}{k!(n+2)_k}
={}_0F_1(;n+2;4\pi^2B(B-E)),\qquad 0<E<B.
\tag{AWS-9a}
$$

Every nonconstant term strictly decreases with $n$. Thus the dominant negative cold term becomes smaller relative to its own turning-point tail, even though its far tail becomes more localized.

## Vacuum saddle and normalization loss

The full denominator-one vacuum has scalar action $4\pi\sqrt x$, and every nonzero scaled spin has an action no larger than that. Hence the cold vacuum action is

$$
L_{\lambda,b}=\max_{0\le x\le b}
\{4\pi\sqrt x+u_{\lambda,b}(x)\}.
\tag{AWS-10}
$$

When its maximum lies in $0<x<b$, write $x_{\lambda,b}=y_{\lambda,b}^2$. Since

$$
\partial_xu_{\lambda,b}(x)
=-\frac{8\pi^2b}{\lambda+S_{\lambda,b}(x)},
\tag{AWS-11}
$$

the unique saddle is

$$
y_{\lambda,b}
=\frac{\lambda+\sqrt{\lambda^2+16\pi^2b(b+1)}}{4\pi(b+1)}.
\tag{AWS-12}
$$

It strictly increases with $\lambda$. Fix $0<\kappa<1$ and $\beta>\kappa$. The condition that the saddle lie strictly inside the empty interior, $x_{\lambda,b}<\kappa<b$, is equivalent to

$$
0<\lambda<
\frac{2\pi[\kappa-b(1-\kappa)]}{\sqrt\kappa}.
\tag{AWS-13}
$$

It already requires $b<\kappa/(1-\kappa)$, and positive order makes the admissible region smaller.

More directly, subtracting the true tail action from the cold vacuum integrand gives

$$
\begin{aligned}
F_{\lambda,b}(x)
&=4\pi\sqrt x+u_{\lambda,b}(x)-T_{\lambda,b}\\
&=4\pi\sqrt x+S_{\lambda,b}(x)-\lambda
+\lambda\log\frac{2\lambda}{\lambda+S_{\lambda,b}(x)},\\
\partial_\lambda F_{\lambda,b}(x)
&=\log\frac{2\lambda}{\lambda+S_{\lambda,b}(x)}<0
\qquad(0<x<b).
\end{aligned}
\tag{AWS-14}
$$

Thus increasing order reduces the tail-normalized vacuum action at every cold energy, before any maximization. At the interior saddle its value is

$$
G_{\lambda,b}:=L_{\lambda,b}-T_{\lambda,b}
=4\pi(1+b)y_{\lambda,b}-2\lambda
-\lambda\log\frac{2\pi b y_{\lambda,b}}\lambda.
\tag{AWS-15}
$$

The continuous zero-order limit is $G_{0,b}=4\pi\sqrt{b(1+b)}$. The envelope derivative of (AWS-15) is $\log[\lambda/(2\pi b y_{\lambda,b})]<0$ while the saddle is cold, consistently with (AWS-14).

## The sign-compatible derivative family

The same one-cutoff-derivative test remains available in the smaller admissible region (AWS-13). One has

$$
\partial_x\partial_bu_{\lambda,b}(x)
=\frac{8\pi^2[8\pi^2bx-\lambda(\lambda+S_{\lambda,b}(x))]}
{S_{\lambda,b}(x)(\lambda+S_{\lambda,b}(x))^2}.
\tag{AWS-16}
$$

In the admissible regime, its sign is positive for $x>\lambda/(2\pi)$, and $x_{\lambda,b}>\lambda/(2\pi)$. For the second assertion, use $y<1$, $b>y^2$ and the saddle equation to obtain

$$
y^2-\frac\lambda{2\pi}
=\frac{(1-y)[b(1+y)-y^2]}y>0.
\tag{AWS-17}
$$

Choose $q$ strictly between $\partial_bu_{\lambda,b}(x_{\lambda,b})$ and $\partial_bu_{\lambda,b}(\kappa)$, and set $W_a=aqU_{n_a,ba}-\partial_bU_{n_a,ba}$. It is negative near the vacuum saddle and positive on the cold annulus. The positive-series saddle asymptotics, including their one-derivative form, justify these signs uniformly on fixed cold subintervals. The positive separation persists through the turning region because $S_{\lambda,b}(b)=\lambda>0$ and the cold Hankel quotient is entire there.

Clip $W_a$ at the turning point as in the fixed-order proof. Its complete-source error has rate $T_{\lambda,b}$ by (AWS-9), while its negative full-vacuum pairing has rate $L_{\lambda,b}$. The higher vacuum denominators have strictly smaller rate: replacing $4\pi\sqrt x$ by $2\pi\sqrt x$ in (AWS-10) strictly reduces the maximum. The fixed sign at the unique scalar saddle therefore survives the full MWK remainder. The ordinary window identity still has only the polynomial threshold term $-6aq$. The resulting necessary source-variation rate is $G_{\lambda,b}$.

Equations (AWS-13)--(AWS-15) prove the structural limitation

$$
\sup_{\substack{\lambda\ge0,\ \kappa<b<\beta\\x_{\lambda,b}<\kappa}}
G_{\lambda,b}
=4\pi\sqrt{b_*(1+b_*)},
\qquad b_*=
\min\left\{\beta,\frac\kappa{1-\kappa}\right\}.
\tag{AWS-18}
$$

The supremum is approached with the fixed-order limit $\lambda\downarrow0$ and $b\uparrow b_*$. In particular, the larger family gives exactly the already established $4\pi\sqrt\kappa/(1-\kappa)$ at the proposed outer cutoff. It cannot violate the proposed exterior cap when the previous test does not. This is a statement about this explicit window family, not an upper bound for the full variation dual.

## A separate constraint on cutoff differentiation

Let the cutoff derivative order be $r$ at a fixed charge. Above the turning point, the large-$E$ Bessel expansion in (AWS-1) has size $E^{-n/2-3/4}$ times a nontrivial oscillating factor. Each cutoff derivative can hit its phase $4\pi\sqrt{B(E-B)}$, whose derivative is of size $\sqrt E$. The highest nonzero derivative therefore has leading size

$$
\partial_b^r U_{n,ba}(E)
=c_{a,b,n,r}\,E^{(r-n)/2-3/4}
\cos(4\pi\sqrt{baE}+\phi_{a,b,n,r})
+O(E^{(r-n)/2-5/4}),
\quad c_{a,b,n,r}\ne0.
\tag{AWS-19}
$$

The all-spin physical measure has energy-shell mass comparable to the shell length; multiplying by $\sqrt E$ gives absolute tail integrability precisely when

$$
\int^\infty E^{(r-n)/2-1/4}
|\cos(4\pi\sqrt{baE}+\phi)|\,dE<\infty
\quad\Longleftrightarrow\quad r\le n-2.
\tag{AWS-20}
$$

The comparison remains valid near individual spin openings by their integrable reference measure. Equivalently, summing over $|J|\le E/2$ already gives the lower comparison needed for divergence, while the full-shell estimate gives convergence. Lower cutoff derivatives have smaller powers and cannot cancel the leading oscillation of a finite polynomial whose highest derivative coefficient is nonzero. Multiplying that polynomial by a charge-dependent normalization does not change convergence at a fixed charge.

Thus order $r\asymp a$ requires Bessel order at least comparable to $a$ for this absolute completion pairing. Equations (AWS-14) and (AWS-20) show two costs that must be included together in any such extension. They do not evaluate a general simultaneously growing differential polynomial: its own turning-point amplification, sign changes and vacuum saddle need a joint large-order argument. No cap violation, positive initializer, or new primary-gap bound follows from the present calculation.
