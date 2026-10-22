# Real-temperature vacuum ratio

Date: 2026-10-22. Batch 32. This note proves an exact, uniform ratio bound for positive real-temperature evaluations and their positive mixtures. It does not concern signed mixtures or derivative evaluations. The separate comparison with compact inverse-pole corrections is not assumed here.

## Exact statement

Let

\[
a\ge x>\frac1{4\pi},
\qquad
\Delta=a+x,
\qquad
0<t<1.
\]

Define

\[
\phi_x(t)=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t}
\]

and

\[
V_a(t)=e^{2\pi at}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2.
\]

Then $\phi_x(t)>0$ and $V_a(t)<0$ for every $0<t<1$. Moreover,

\[
\boxed{
\frac{-V_a(t)}{\phi_x(t)}
\ge
\frac1t(1-e^{-2\pi/t})^2
\exp\!\left(2\pi\left(\frac at+xt\right)\right)
\ge
(1-e^{-2\pi})^2e^{2\pi\Delta}.
}
\tag{1}
\]

Thus the requested uniform exponential lower bound holds with the absolute positive constant $(1-e^{-2\pi})^2$, with no inverse polynomial loss and no cutoff near either endpoint.

## Proof

Put

\[
y=\frac1t>1,
\qquad
S=y-t>0,
\qquad
u(v)=1-e^{-2\pi v}.
\]

If $L=\log y>0$, then

\[
S=e^L-e^{-L}=2\sinh L>2L.
\]

Consequently $2\pi xS>\log y$, because $4\pi x>1$. Factoring the primary response gives

\[
\phi_x(t)
=e^{-2\pi tx}\left(1-y e^{-2\pi xS}\right)>0.
\tag{2}
\]

Factoring the negative vacuum response gives

\[
-V_a(t)
=y e^{2\pi ay}u(y)^2
\left[
1-t e^{-2\pi aS}\left(\frac{u(t)}{u(y)}\right)^2
\right].
\tag{3}
\]

The factor subtracted in the square bracket is less than one, since $t<1$, $a>0$, and $u(t)<u(y)$. This proves $V_a(t)<0$.

Since $a\ge x$, $t<y$, and $u(t)<u(y)$, one has

\[
t e^{-2\pi aS}\left(\frac{u(t)}{u(y)}\right)^2
\le y e^{-2\pi xS}<1.
\tag{4}
\]

Dividing (3) by (2) therefore yields

\[
\frac{-V_a(t)}{\phi_x(t)}
=y u(y)^2 e^{2\pi(ay+xt)}
\frac{
1-t e^{-2\pi aS}(u(t)/u(y))^2
}{1-y e^{-2\pi xS}}
\ge y u(y)^2e^{2\pi(ay+xt)}.
\tag{5}
\]

Finally,

\[
ay+xt-(a+x)
=(1-t)\left(\frac at-x\right)\ge0,
\qquad
y u(y)^2\ge u(1)^2.
\tag{6}
\]

These two inequalities prove (1). Every step is exact at finite $a,x,t$.

## Charge range

For the intended parameters

\[
a=\frac{C-1}{12},
\qquad
\frac\Delta C\in[0.124,0.130],
\qquad
x=\Delta-a,
\]

the hypotheses hold for every $C\ge5$. Indeed,

\[
x\ge\left(\frac{31}{250}-\frac1{12}\right)C+\frac1{12}
=\frac{61}{1500}C+\frac1{12}
>\frac1{4\pi}.
\tag{7}
\]

Also,

\[
\Delta\le0.130C\le\frac{C-1}{6}=2a
\qquad\text{when } C\ge\frac{50}{11},
\tag{8}
\]

which is equivalent to $x\le a$. More generally, the exact lemma applies throughout the finite-charge range

\[
a+\frac1{4\pi}<\Delta\le2a.
\tag{9}
\]

Any asymptotic compact interval for $\Delta/C$ contained strictly between $1/12$ and $1/6$ eventually satisfies this condition.

## Endpoint behavior

The proof of (1) already includes arbitrary charge-dependent sequences $t=t_C\in(0,1)$, however rapidly they approach either endpoint. For completeness, at a fixed admissible $a,x$ the ratio has the finite positive limit

\[
\lim_{t\uparrow1}\frac{-V_a(t)}{\phi_x(t)}
=(1-e^{-2\pi})^2e^{2\pi\Delta}
\frac{4\pi a+1+8\pi/(e^{2\pi}-1)}{4\pi x-1}.
\tag{10}
\]

This follows by differentiating the two functions at $t=1$, where both vanish. At $t\downarrow0$, the first lower bound in (1) diverges. No interchange of a large-charge limit with either endpoint limit is needed.

## Positive measure corollary

Let $\mu=\mu_{C,\Delta}$ be any nonzero positive Borel measure on $(0,1)$, allowed to depend arbitrarily on the charge and primary dimension. Define

\[
P_\mu(x)=\int_{(0,1)}\phi_x(t)\,d\mu(t),
\qquad
W_\mu(a)=\int_{(0,1)}[-V_a(t)]\,d\mu(t).
\tag{11}
\]

For admissible parameters, both integrands are strictly positive. Whenever $0<P_\mu(x)<\infty$, integration of (1) gives the extended-real inequality

\[
\boxed{
\frac{W_\mu(a)}{P_\mu(x)}
\ge(1-e^{-2\pi})^2e^{2\pi\Delta}.
}
\tag{12}
\]

In particular this applies whenever both responses are finite. Arbitrary positive normalization factors or positive temperature weights can be absorbed into $\mu$, and its support may approach zero or one with $C$. If the vacuum integral is infinite, (12) holds in the extended sense and does not yield a finite ratio. A ratio of two infinite integrals is not asserted.

The sign restriction on the measure is essential to the argument. Equation (12) makes no claim for signed temperature measures, cancellations between evaluations, derivative distributions, or an evaluation with complex temperature.
