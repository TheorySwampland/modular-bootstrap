# Uniform ratio for coalescing thermal evaluations

This note proves a charge-uniform comparison for every pair of temperatures in a fixed compact subinterval of \((0,1)\). Their separation may depend arbitrarily on the charge, including exponential or faster decay. After exact vacuum normalization, the same small separation occurs in the low and high primary actions and cancels from their ratio. A fixed additive displacement of the high primary dimension costs only a factor \(C^{-1}\), with no loss in the exponential rate. The endpoint \(t\to1\) is recorded through an exact hyperbolic identity, but is not included in the compact-temperature theorem.

The correction is the actual legal pair used in [signed-thermal-feasibility.md](signed-thermal-feasibility.md). Its complete vacuum null factor is retained throughout. No producer or numerical scan is run.

## Exact normalization

Let \(a=(C-1)/12\), \(x=\Delta-a\), and

\[
\phi_x(t)=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\qquad L(t)=(1-e^{-2\pi t})^2.
\tag{1}
\]

The full vacuum action and its positive negative are

\[
V_a(t)=e^{2\pi at}L(t)-t^{-1}e^{2\pi a/t}L(1/t),
\qquad W_C(t)=-V_a(t)>0.
\tag{2}
\]

Positivity holds uniformly on the compact temperature interval below for sufficiently large \(C\). Define

\[
h_C(t;x)=\frac{\phi_x(t)}{W_C(t)}.
\tag{3}
\]

For \(0<t_2<t_1<1\), the exact vacuum-neutral repair is

\[
\begin{aligned}
\mathcal L_C(x)
&=\lambda_C\left[\phi_x(t_1)-\frac{W_C(t_1)}{W_C(t_2)}\phi_x(t_2)\right]\\
&=\lambda_CW_C(t_1)
\left[h_C(t_1;x)-h_C(t_2;x)\right],\qquad \lambda_C\ge0.
\end{aligned}
\tag{4}
\]

The factor \(\lambda_CW_C(t_1)\) cancels from every ratio of two primary actions. This remains true when the repair coefficient compensates an arbitrarily small temperature separation.

## Uniform logarithmic derivative

Fix \(0<\tau_-<\tau_+<1\). All constants in this section may depend on this interval. For \(t\in[\tau_-,\tau_+]\), put \(D(t)=t^{-1}-t>0\). The exact factorization is

\[
h_C(t;x)
=\frac{t}{L(1/t)}e^{-2\pi(a/t+tx)}
\frac{1-R_x(t)}{1-R_a(t)},
\tag{5}
\]

\[
R_x(t)=t^{-1}e^{-2\pi xD(t)},\qquad
R_a(t)=t\frac{L(t)}{L(1/t)}e^{-2\pi aD(t)}.
\tag{6}
\]

For any fixed \(0<\xi_-<M<\infty\), uniformly for \(\xi_-C\le x\le MC\), both remainders and their first derivatives are bounded by \(KCe^{-\kappa C}\), with \(\kappa>0\). Thus \(h_C>0\) and

\[
\boxed{
\partial_t\log h_C(t;x)
=2\pi\left(\frac a{t^2}-x\right)+b(t)
+O(Ce^{-\kappa C}),}
\tag{7}
\]

where the exact bounded prefactor derivative is

\[
b(t)=\frac1t+\frac{4\pi}{t^2(e^{2\pi/t}-1)}>0.
\tag{8}
\]

The estimate in (7) holds pointwise throughout the interval. Integrating it therefore does not require a lower bound on the separation of two evaluation temperatures.

Let the low energy obey

\[
0<\xi_-\le x_L/C\le\xi_+
<\frac1{12\tau_+^2}.
\tag{9}
\]

The actual compact-pole negative window has \(x_L/C<0.046\) for sufficiently large \(C\), so it fits (9). There are positive constants \(c,K\) such that

\[
cC\le\partial_t\log h_C(t;x_L)\le KC
\tag{10}
\]

uniformly throughout \([\tau_-,\tau_+]\). Hence the low action of the pair is strictly positive.

## Saturated difference at a shifted high energy

Choose any \(\eta>0\), fixed independently of \(C\), and define

\[
x_F=\frac a{t_2^2}+\eta C,
\qquad \delta=t_1-t_2>0.
\tag{11}
\]

For \(t\in[t_2,t_1]\), (7) gives

\[
\partial_t\log h_C(t;x_F)\le-\pi\eta C
\tag{12}
\]

for sufficiently large \(C\). This proves a negative high action. More quantitatively, define

\[
D_L=h_C(t_1;x_L)-h_C(t_2;x_L)>0,
\quad
N_F=h_C(t_2;x_F)-h_C(t_1;x_F)>0.
\]

Equations (10) and (12) imply

\[
D_L\le K\min(1,C\delta)h_C(t_1;x_L),
\]

\[
N_F\ge h_C(t_2;x_F)(1-e^{-\pi\eta C\delta})
\ge c_\eta\min(1,C\delta)h_C(t_2;x_F).
\tag{13}
\]

The same saturation factor appears on both sides, so

\[
\boxed{
\frac{-\mathcal L_C(x_F)}{\mathcal L_C(x_L)}
=\frac{N_F}{D_L}
\ge c_\eta\frac{h_C(t_2;x_F)}{h_C(t_1;x_L)}.}
\tag{14}
\]

Using the exact factorization (5), whose nonexponential factors are uniformly bounded above and below, gives

\[
\frac{-\mathcal L_C(x_F)}{\mathcal L_C(x_L)}
\ge c_\eta
\exp\left\{2\pi\left[
\frac a{t_1}+t_1x_L-\frac{2a}{t_2}-\eta Ct_2
\right]\right\}.
\tag{15}
\]

There is no factor involving \(\delta\) left in this bound. In particular, it applies unchanged when \(\delta\) is exponentially small. A choice such as \(\eta=10^{-3}\) costs at most \(2\pi\eta\) in the rate divided by \(C\).

## Fixed-displacement comparison for every compact pair

A stronger rate statement uses a fixed additive displacement instead. Choose \(D_*>0\) such that

\[
2\pi D_*>\sup_{t\in[\tau_-,\tau_+]}b(t)+2,
\qquad
D_*>\frac{1+\tau_-^{-2}}{12}.
\tag{16}
\]

Set

\[
x_* =\frac a{t_2^2}+D_*.
\tag{17}
\]

Then (7) gives \(\partial_t\log h_C(t;x_*)\le-1\) on \([t_2,t_1]\), for all sufficiently large \(C\). Consequently

\[
h_C(t_2;x_*)-h_C(t_1;x_*)
\ge(1-e^{-\delta})h_C(t_2;x_*)
\ge c\delta\,h_C(t_2;x_*).
\tag{18}
\]

Because \(\delta/\min(1,C\delta)\ge C^{-1}\), the low bound in (13) now gives

\[
\boxed{
\frac{-\mathcal L_C(x_*)}{\mathcal L_C(x_L)}
\ge\frac cC\frac{h_C(t_2;x_*)}{h_C(t_1;x_L)}
\ge\frac{c'}C
\exp\left\{2\pi\left[
\frac a{t_1}+t_1x_L-\frac{2a}{t_2}-t_2D_*
\right]\right\}.}
\tag{19}
\]

This theorem covers all pairs in the compact interval, including pairs whose separation does not tend to zero. It has the same exponential rate as the fixed-temperature comparison, with only a polynomial loss. The second condition in (16) ensures that the physical dimension is in the region controlled by the actual real-integral upper bound:

\[
a+x_*=\frac{C(1+t_2^{-2})}{12}
+D_*-\frac{1+t_2^{-2}}{12}
\ge\mu_2C,
\qquad \mu_2=\frac{1+t_2^{-2}}{12}.
\tag{20}
\]

For any \(s\ge0\) in a bounded scaled window, the same argument at \(x_*+s\) gives

\[
\frac{-\mathcal L_C(x_*+s)}{\mathcal L_C(x_L)}
\ge\frac{c'}C
\exp\left\{2\pi\left[
\frac a{t_1}+t_1x_L-\frac{2a}{t_2}-t_2D_*-t_2s
\right]\right\}.
\tag{21}
\]

In particular, a positive averaging operator of total mass one, supported on \(0\le s\le7m\), preserves this negative lower magnitude with at most the exponential loss \(e^{-14\pi t_2m}\). No small-separation factor returns after averaging.

## Sharp coalescing rate

If \(\delta_C=t_{1,C}-t_{2,C}\to0\), the logarithmic ratio in (19) has the uniform estimate

\[
\frac1C\log\frac{-\mathcal L_C(x_*)}{\mathcal L_C(x_L)}
=2\pi t_{2,C}\frac{x_L}{C}-\frac\pi{6t_{2,C}}
+O\left(\delta_C+\frac{\log C}{C}\right).
\tag{22}
\]

For the upper side of this estimate, use the positive derivative at \(x_L\) as an integration weight. The logarithmic derivative at \(x_*\) has absolute value at most \(KC\), while the low derivative is at least \(cC\). At each intermediate temperature,

\[
\frac{h_C(t;x_*)}{h_C(t;x_L)}
\le K e^{-2\pi t(x_*-x_L)}.
\]

Integrating the pointwise derivative ratio bounds the action ratio above by \(K e^{-2\pi t_2(x_*-x_L)}\). Combined with (19), this proves (22). The error contains no \(\log\delta_C\) term. Thus exponential or faster coalescence does not create an additional rate advantage in this compact regime.

## Exact input at the self-dual endpoint

The compact theorem does not claim uniformity when \(t\to1\). An exact representation makes the relevant degeneracy explicit. Put \(t=e^{-u}\), and define

\[
P(u)=(1-e^{-2\pi e^u})(1-e^{-2\pi e^{-u}}),
\]

\[
\eta(u)=\frac u2+
\log\frac{1-e^{-2\pi e^u}}{1-e^{-2\pi e^{-u}}}.
\tag{23}
\]

Then the full normalized evaluation is exactly

\[
\boxed{
h_C(e^{-u};x)
=\frac{e^{-2\pi(x+a)\cosh u}}{P(u)}
\frac{\sinh(2\pi x\sinh u-u/2)}
{\sinh(2\pi a\sinh u+\eta(u))}.}
\tag{24}
\]

This is even in \(u\). Its removable value at \(u=0\) is

\[
h_C(1;x)
=\frac{e^{-2\pi(x+a)}}{(1-e^{-2\pi})^2}
\frac{2\pi x-1/2}{2\pi a+\eta'(0)},
\qquad
\eta'(0)=\frac12+\frac{4\pi}{e^{2\pi}-1}.
\tag{25}
\]

For each fixed charge, it is analytic in \(v=u^2\) near zero. If \(t_1>t_2\) correspond to \(u_1<u_2\), their normalized difference is exactly the integral of this analytic derivative over \([u_1^2,u_2^2]\), with the appropriate negative orientation. Thus the natural endpoint separation is \(u_2^2-u_1^2\). Equations (24)–(25) retain both vacuum null factors and provide an input for a separate boundary analysis; no charge-uniform endpoint estimate is inferred from fixed-charge analyticity alone.
