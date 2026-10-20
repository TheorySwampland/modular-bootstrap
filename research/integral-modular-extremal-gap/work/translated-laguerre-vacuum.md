# Translated Laguerre vacuum phase

Date: 2026-10-20. Status: a complete asymptotic vacuum-sign decision for one fixed-parameter, growing-degree family in the [vacuum-null projection](vacuum-null-projection.md). The complete Virasoro null difference and all three imposed vacuum zeros are retained. The companion [actual primary-sign proof](translated-laguerre-primary.md) resolves the remaining reflected sign and excludes this family below shifted-gap ratio one.

The [entry](../ENTRY.md) was read in full. No numerical search, previous check replay, or independent review was used.

## Family and exact vacuum

Use \(A=2\pi a\), \(\delta=2\pi\), \(A>2\delta\), and

\[
C_A(u)=(u+A)(u+A-\delta)(u+A-2\delta).
\tag{1}
\]

Fix \(\rho>0\) and \(\tau>0\), and let \(N=N(A)\) be integers with \(N/A\to\rho\). Define

\[
r_A(u)=L_N(u-\tau A),\qquad
Q_A(u)=(b-u)C_A(u)^2r_A(u)^2,\qquad
P_A=TQ_A-Q_A,
\tag{2}
\]

where \(\mathcal H[e^{-u}Q]=e^{-u}TQ\) and
\(\mathcal H f(v)=\int_0^\infty J_0(2\sqrt{uv})f(u)\,du\).

The complete vacuum is exactly

\[
\mathcal V_A[P_A]=bM_0-M_1,
\qquad
M_j=\int_0^\infty u^jC_A(u)^2r_A(u)^2e^{-u}W_A(u)\,du,
\tag{3}
\]

\[
W_A(u)=I_0(2\sqrt{Au})
-2I_0(2\sqrt{(A-\delta)u})
+I_0(2\sqrt{(A-2\delta)u})>0
\quad(u>0).
\tag{4}
\]

Thus the vacuum decision is the positive Rayleigh quotient
\(\lambda_A=M_1/M_0\). In particular, the analysis below concerns the full null difference, rather than the leading vacuum term alone.

## Two possible dominant points

Set \(u=Ax\). Away from the two endpoints of the Laguerre root band, the exponential envelope of \(L_N(Ay)\), \(y=x-\tau\), is \(e^{AH_\rho(y)}\). On the two exterior components it is given explicitly by

\[
\begin{array}{lll}
y<0:
&y=-\rho(1-\eta)^2/\eta,
&H_\rho(y)=\rho(1-\eta)-\rho\log\eta,\\[2mm]
y>4\rho:
&y=\rho(1+\eta)^2/\eta,
&H_\rho(y)=\rho(1+\eta)-\rho\log\eta,
\end{array}
\qquad 0<\eta<1.
\tag{5}
\]

Inside \(0\le y\le4\rho\), use the exponential upper envelope \(H_\rho(y)=y/2\). This is not a pointwise logarithmic asymptotic at polynomial zeros.

The generating function

\[
\sum_{n\ge0}L_n(Ay)z^n
=\frac{1}{1-z}\exp\!\left(-\frac{Ay z}{1-z}\right)
\tag{6}
\]

proves (5) by a circle saddle at \(z=\eta\) on the left and \(z=-\eta\) on the right. Each exponential phase has a unique modulus maximum on its circle. The interior envelope follows by taking the circle radius to \(1\) from below. These estimates also give an exponential gap away from the exterior maxima found below.

Uniformly on compact subsets of \(x>0\), the complete null factor has the asymptotic

\[
W_A(Ax)
=\frac{e^{2A\sqrt x}}{\sqrt{4\pi A}\,x^{1/4}}
(1-e^{-\delta\sqrt x})^2
\bigl(1+O(A^{-1})\bigr),
\tag{7}
\]

and \(C_A(Ax)^2=A^6(x+1)^6(1+O(A^{-1}))\). Consequently the relevant common phase is

\[
F(x)=-x+2\sqrt x+2H_\rho(x-\tau).
\tag{8}
\]

In the root band \([\tau,\tau+4\rho]\), its envelope is
\(-\tau+2\sqrt x\), which increases strictly. On the left and right exterior components,

\[
F'(x)=
\begin{cases}
\displaystyle\frac1{\sqrt x}
-\sqrt{1+\frac{4\rho}{\tau-x}},&0<x<\tau,\\[3mm]
\displaystyle\frac1{\sqrt x}
-\sqrt{1-\frac{4\rho}{x-\tau}},&x>\tau+4\rho.
\end{cases}
\tag{9}
\]

Each exterior component has one strict maximum. Denote their locations by \(\kappa\) and \(x_2\), respectively. They are the two roots of

\[
x^2-(\tau+1+4\rho)x+\tau=0,
\tag{10}
\]

with

\[
0<\kappa<\min(1,\tau),
\qquad
x_2>\max(1,\tau+4\rho),
\qquad
\kappa x_2=\tau.
\tag{11}
\]

There are no other candidates for the global maximum. The root-band envelope is smaller than the right exterior maximum, and \(F(x)\to-\infty\) as \(x\to\infty\).

## Exact phase comparison

Write

\[
\kappa=s^2,\qquad x_2=t^2,\qquad
0<s<1<t.
\tag{12}
\]

Equation (10) is equivalent to

\[
\tau=s^2t^2,\qquad
4\rho=(1-s^2)(t^2-1).
\tag{13}
\]

The exterior saddle parameters in (5) are
\(\eta_L=(1-s)/(1+s)\) and
\(\eta_R=(t-1)/(t+1)\). Substitution gives

\[
\begin{aligned}
F(\kappa)
&=s+s(1-s)t^2
+2\rho\log\frac{1+s}{1-s},\\
F(x_2)
&=t+s^2t-s^2t^2
+2\rho\log\frac{t+1}{t-1}.
\end{aligned}
\tag{14}
\]

Hence

\[
\boxed{\quad
F(\kappa)-F(x_2)
=(t-s)(st-1)
+2\rho\log
\frac{(1+s)(t-1)}{(1-s)(t+1)}.
\quad}
\tag{15}
\]

The logarithm has the same sign as \(st-1\). Since \(t>s\) and \(st=\sqrt\tau\), both terms in (15) have the same sign:

\[
\operatorname{sign}\bigl(F(\kappa)-F(x_2)\bigr)
=\operatorname{sign}(\tau-1).
\tag{16}
\]

All additional factors in the full vacuum measure are positive smooth amplitudes at these two points. Standard one-dimensional Laplace localization, with (6) supplying the polynomial asymptotic and tail envelope, therefore yields

\[
\boxed{
\frac{\lambda_A}{A}\longrightarrow
\begin{cases}
\kappa,&\tau>1,\\
x_2,&0<\tau<1.
\end{cases}}
\tag{17}
\]

For a general sequence \(N/A\to\rho\), one can apply these estimates with the exact parameter \(\rho_A=N/A\) at each \(A\), then pass to the limit. No assumption about a limiting integer-rounding offset is needed.

## Full amplitude at the transition

When \(\tau=1\), the two phases agree exactly, including when \(\rho\) is replaced by \(\rho_A\). Now \(t=1/s\), \(x_2=s^{-2}\), and

\[
4\rho=\frac{(1-s^2)^2}{s^2}.
\tag{18}
\]

The two saddle masses must both be retained. Their ratio can be computed without dropping any null factor.

At the left stationary point, the squared Laguerre prefactor is

\[
\frac{(1+s)^2}{8\pi A\rho s}.
\tag{19}
\]

At the right point it is \((1+t)^2/(8\pi A\rho t)\), which equals (19) when \(t=1/s\). The remaining left-to-right prefactor ratios are

\[
\begin{array}{c|c}
\text{factor}&\text{left/right ratio}\\ \hline
C_A(Ax)^2&s^{12}\\
x^{-1/4}\text{ in }W_A&s^{-1}\\
\text{Laplace width}&s^2\\
\text{complete null amplitude}
&\displaystyle
\left(\frac{1-e^{-\delta s}}{1-e^{-\delta/s}}\right)^2 .
\end{array}
\tag{20}
\]

For the width ratio, the two curvatures are

\[
F''(s^2)=-\frac{1+s^2}{2s^3},
\qquad
F''(s^{-2})=-\frac{s(1+s^2)}2.
\tag{21}
\]

Thus the full saddle mass ratio is

\[
\boxed{\quad
\chi:=\lim\frac{M_{0,L}}{M_{0,R}}
=s^{13}
\left(\frac{1-e^{-\delta s}}{1-e^{-\delta/s}}\right)^2
<1.
\quad}
\tag{22}
\]

It follows that

\[
\boxed{\quad
\frac{\lambda_A}{A}
\longrightarrow
\frac{\chi s^2+s^{-2}}{1+\chi}>1
\qquad(\tau=1).
\quad}
\tag{23}
\]

The strict inequality follows from \(\chi<1<s^{-2}\). The exact transition therefore does not supply a vacuum-positive threshold \(b/A<1\).

## Consequence and scope

For fixed \(\rho,\tau>0\) and \(b/A\to\beta<1\), positive complete vacuum is possible in this family only when \(\tau>1\). In that case \(\beta>\kappa\) gives positive vacuum for all sufficiently large \(A\), while \(\beta<\kappa\) gives negative vacuum. The boundary \(\beta=\kappa\) requires a higher-order decision.

This is a vacuum result. Neither the exponential phase comparison nor the Rayleigh limit implies \(P_A(u)\ge0\) on \(u\ge b\). In particular, sign changes of the transformed Christoffel factors can occur far beyond the vacuum saddle.

The proof treats fixed positive \(\rho,\tau\). It does not cover a charge-dependent transition window \(\tau-1=O(A^{-1})\), limits \(\rho\to0\) or \(\rho\to\infty\), or mixtures of different translated families. No improved spectral bound follows from this note.

The [primary-sign proof](translated-laguerre-primary.md) independently covers \(\tau\ge1\) and also the transition window \(\tau_A\to1\). Combined with the vacuum failure for fixed \(\tau<1\), it closes this translated rank-one family without replacing any null term or assuming an energy cutoff.
