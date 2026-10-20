# Arithmetic Markov normalization breaks modularity

The prime reduced Hecke operation can be made into a positive Markov kernel on integer-spin spectral rows by dividing each row by its outgoing mass, or by a divisor-function Doob transform. Neither normalization preserves modular invariance. The obstruction below is exact: their images of a nonholomorphic Eisenstein series have incompatible constant and nonconstant Fourier coefficients. More generally, no fixed choice of spin-dependent probabilities on the two prime Hecke branches preserves every smooth modular invariant function.

These are statements about a universal modular operator, not about the action on every individual admissible spectrum. The Eisenstein diagnostic is not an element of the problem's class $\mathcal U_c$. No new spectrum or gap bound follows.

The [entry](../ENTRY.md), [exact problem](../input/59-integral-modular-extremal-gap.md), [input authority](../input/README.md), and [reduced Hecke construction](construction-route.md) were read on 2026-10-20. The argument is complete within the stated scope and has not received a separate independent review.

## Spectral convention

For a prime $p$, use

\[
\mathsf H_pF(z)=\frac1{\sqrt p}
\left[F(pz)+\sum_{b=0}^{p-1}F\left(\frac{z+b}{p}\right)\right].
\tag{1}
\]

On the reduced atom

\[
\Phi_{E,J}(z)=\sqrt y\,e^{-2\pi yE+2\pi ixJ},
\qquad z=x+iy,\quad J\in\mathbb Z,
\]

the action is

\[
\mathsf H_p\Phi_{E,J}
=\Phi_{pE,pJ}+\boldsymbol1_{p\mid J}\Phi_{E/p,J/p}.
\tag{2}
\]

Here $p\mid0$, so the outgoing spectral mass is two on every row divisible by $p$, including the scalar row, and one otherwise. The operation (1) preserves modular invariance but is not Markov for this spectral mass.

Let $D_h$ multiply the Fourier row of spin $J$ by $h(J)>0$. The forward operation on reduced functions

\[
\mathsf T_{p,h}=\frac1\lambda D_h\mathsf H_pD_h^{-1}
\tag{3}
\]

has spectral adjoint

\[
\mathsf A_{p,h}f(E,J)
=\frac{
h(pJ)f(pE,pJ)
+\boldsymbol1_{p\mid J}h(J/p)f(E/p,J/p)}
{\lambda h(J)}.
\tag{4}
\]

Thus (3) is Markov precisely when

\[
h(pJ)+\boldsymbol1_{p\mid J}h(J/p)=\lambda h(J)
\quad(J\in\mathbb Z).
\tag{5}
\]

The orientation of the two $D_h$ factors in (3) follows directly from (4): the output coefficient is multiplied by $h(\text{output spin})/h(\text{input spin})$.

For $h(0)=1$ and $h(J)=\tau(|J|)$ at $J\ne0$, where $\tau$ is the divisor-counting function, (5) holds with $\lambda=2$. Indeed, write $|J|=p^km$ with $p\nmid m$. For $k=0$, the sole term is $h(pJ)=2h(J)$; for $k\ge1$, the two terms are $(k+2)\tau(m)$ and $k\tau(m)$, whose sum is $2(k+1)\tau(m)$. At $J=0$, both terms equal one.

There is also the direct row normalization

\[
\mathsf R_p=\mathsf H_pD_w,\qquad
w(J)=\frac1{1+\boldsymbol1_{p\mid J}}.
\tag{6}
\]

This gives equal probabilities to the available branches. Both (3) with the divisor function and (6) are positive Markov operators on integer-spin rows and preserve the cone $E\ge|J|$. Markovness alone does not supply modularity.

## Eisenstein diagnostic

For real $s>1$, let

\[
\mathcal E_s(z)=\frac12
\sum_{\substack{(c,d)\in\mathbb Z^2\\(c,d)=1}}
\frac{y^s}{|cz+d|^{2s}}.
\tag{7}
\]

It is a smooth modular invariant function with

\[
\Delta\mathcal E_s=s(1-s)\mathcal E_s,\qquad
\Delta=-y^2(\partial_x^2+\partial_y^2).
\tag{8}
\]

Its Fourier expansion is

\[
\mathcal E_s(z)=y^s+\varphi(s)y^{1-s}
+\sum_{m\ne0}c_s(m)\sqrt y\,
K_{s-1/2}(2\pi|m|y)e^{2\pi imx},
\tag{9}
\]

where

\[
\begin{aligned}
\xi(u)&=\pi^{-u/2}\Gamma(u/2)\zeta(u),\\
\varphi(s)&=\frac{\xi(2s-1)}{\xi(2s)},\\
c_s(m)&=\frac2{\xi(2s)}
\sum_{ab=|m|}\left(\frac ba\right)^{s-1/2}.
\end{aligned}
\tag{10}
\]

The convention for $\xi$ in (10) omits the optional factor $u(u-1)/2$. Formula (9) is the weight-zero, level-one, trivial-character specialization of [Matthew P. Young, *Explicit calculations with Eisenstein series*, Proposition 4.1 and equation (4.2)](https://arxiv.org/html/1710.03624#S4.SS1). Only this standard expansion is imported; the normalization obstruction below is derived here.

Put

\[
\lambda_s=p^{s-1/2}+p^{1/2-s}.
\tag{11}
\]

The divisor formula gives

\[
c_s(p)=\lambda_s c_s(1),\qquad
c_s(p^2)=(\lambda_s^2-1)c_s(1),\qquad c_s(1)>0.
\tag{12}
\]

On the constant row, $\mathsf H_p$ sends $y^s$ to $\lambda_s y^s$ and $y^{1-s}$ to $\lambda_s y^{1-s}$. On a nonzero Bessel row of spin $m$, its two possible contributions to the output coefficient are the input coefficients at $m/p$ and $pm$, with the former present only if $p\mid m$. All these operations commute with $\Delta$.

The following elementary uniqueness observation detects failure of modularity. Suppose a transformed function $G$ has eigenvalue $s(1-s)$, has constant term

\[
A\,y^s+B\,\varphi(s)y^{1-s},
\]

and has only exponentially decaying nonconstant Fourier modes at the cusp. If $G$ were modular invariant, then

\[
U=G-A\mathcal E_s
\]

would be a smooth $L^2$ modular function: its only possible remaining constant term is proportional to $y^{1-s}$, and $s>1$. Its first derivatives also decay sufficiently to integrate by parts. Therefore

\[
0\le
\int_{\Gamma\backslash\mathbb H}
\left(|\partial_xU|^2+|\partial_yU|^2\right)\,dx\,dy
=\langle U,\Delta U\rangle
=s(1-s)\|U\|_2^2.
\tag{13}
\]

The right side is negative unless $U=0$. Consequently modularity forces $G=A\mathcal E_s$, including $B=A$ and every nonconstant coefficient. This uses positivity of the Laplacian, not a conjecture about its cuspidal spectrum.

## Divisor-function normalization

Take $h(0)=1$, $h(J)=\tau(|J|)$ for $J\ne0$, and $\lambda=2$ in (3). Since $D_h$ leaves the scalar row unchanged, the constant term of $\mathsf T_{p,h}\mathcal E_s$ is

\[
\frac{\lambda_s}{2}
\left(y^s+\varphi(s)y^{1-s}\right).
\tag{14}
\]

Its spin-one coefficient comes only from input spin $p$, and equals

\[
\frac{h(1)}{2h(p)}c_s(p)
=\frac14c_s(p)
=\frac{\lambda_s}{4}c_s(1).
\tag{15}
\]

If the output were modular, (13) and (14) would force it to equal $(\lambda_s/2)\mathcal E_s$. Its spin-one coefficient would then be $\lambda_sc_s(1)/2$, contradicting (15).

This proof in fact excludes every positive spin-only Doob normalization (3) satisfying (5), with a finite nonzero scalar weight. The $J=0$ equation in (5) forces $\lambda=2$, and the $J=1$ equation forces $h(p)=2h(1)$. These are exactly the two identities used in (14)–(15); the values on the other rows are irrelevant.

For example, $s=2$ alone is an explicit diagnostic for every such Doob normalization and every prime $p$.

## Direct row normalization

For $\mathsf R_p$ in (6), the constant term is again (14). Its spin-$p$ coefficient is

\[
c_s(1)+\frac12c_s(p^2),
\tag{16}
\]

since the input row $1$ has one branch, while the input row $p^2$ has two. The coefficient required by modularity would be

\[
\frac{\lambda_s}{2}c_s(p)
=\frac12\left[c_s(p^2)+c_s(1)\right].
\tag{17}
\]

Equations (16) and (17) differ by $c_s(1)/2>0$. The uniqueness observation again proves that $\mathsf R_p\mathcal E_s$ is not modular.

## Arbitrary branch probability

The obstruction is not confined to these two prescriptions. Give the outgoing branch $(E,J)\mapsto(pE,pJ)$ probability $q_J\in[0,1]$. When $p\mid J$, give the other branch probability $1-q_J$. When $p\nmid J$, Markovness forces $q_J=1$. Assume the probabilities depend only on the spin, not on the input function or the energy.

Call the resulting forward operation $\mathsf P_q$. It commutes with $\Delta$ and is well defined on every $\mathcal E_s$. Its scalar coefficients are

\[
\begin{aligned}
A_s&=q_0p^{s-1/2}+(1-q_0)p^{1/2-s},\\
B_s&=q_0p^{1/2-s}+(1-q_0)p^{s-1/2}.
\end{aligned}
\tag{18}
\]

If $\mathsf P_q\mathcal E_s$ is modular for a real $s>1$, (13) forces $A_s=B_s$. Thus $q_0=1/2$ and $A_s=\lambda_s/2$. Its spin-one coefficient then forces

\[
(1-q_p)c_s(p)=\frac{\lambda_s}{2}c_s(1),
\qquad q_p=\frac12.
\tag{19}
\]

Since $q_1=1$, its spin-$p$ coefficient further forces

\[
c_s(1)+(1-q_{p^2})c_s(p^2)
=\frac12\left[c_s(p^2)+c_s(1)\right],
\]

or

\[
q_{p^2}=
\frac12+\frac1{2\left(p^{2s-1}+1+p^{1-2s}\right)}.
\tag{20}
\]

The right side is strictly decreasing as $s$ ranges over $(1,\infty)$. No fixed $q_{p^2}$ can satisfy it for two distinct such parameters. In particular, no positive Markov kernel of this two-branch, spin-dependent form preserves both $\mathcal E_2$ and $\mathcal E_3$, hence none preserves all smooth modular invariant functions.

This last conclusion allows arbitrary spin arithmetic on the two prime Hecke branches, beyond coefficients constant on rational-cover representatives. It does not classify kernels involving additional branches, energy-dependent weights, or a nonlinear dependence on a chosen seed. Nor does it prove failure on every individual member of $\mathcal U_c$. The finite and countable Hecke vacuum normal form is a separate result already recorded in [the construction note](construction-route.md).
