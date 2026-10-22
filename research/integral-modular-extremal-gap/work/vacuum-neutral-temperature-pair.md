# Vacuum-neutral temperature pair

Date: 2026-10-23. Batch 33. This note gives the exact scalar primary sign and vacuum response of a signed pair of fixed real-temperature evaluations. It keeps both primary crossing terms and the complete vacuum null subtraction. The final section records rates needed to compare this correction with a separate functional; it does not establish a complete functional repair.

## Definition

Fix

\[
0<t_2<t_1<1,
\qquad
b=2\pi,
\qquad
\delta=t_1-t_2,
\qquad
p=t_1t_2,
\qquad
s_i=t_i^{-1}-t_i.
\]

For $a\ge0$ define the full vacuum and primary responses

\[
V_a(t)=e^{bat}(1-e^{-bt})^2
-t^{-1}e^{ba/t}(1-e^{-b/t})^2,
\qquad
\phi_x(t)=e^{-btx}-t^{-1}e^{-bx/t}.
\tag{1}
\]

Write $W_a(t)=-V_a(t)>0$ and

\[
k_a=\frac{V_a(t_1)}{V_a(t_2)}
=\frac{W_a(t_1)}{W_a(t_2)}>0.
\tag{2}
\]

For any fixed $\varkappa_T>0$, consider

\[
D_{a,\varkappa_T}(x)
=\phi_x(t_1)-\varkappa_T k_a\phi_x(t_2).
\tag{3}
\]

The requested vacuum-neutral pair is $\varkappa_T=1$. The multiplier $\varkappa_T$ is fixed as $a\to\infty$ in every statement below; an exponentially charge-dependent multiplier is not covered by these leading rates.

## Exact vacuum coefficient

Put $u(t)=1-e^{-bt}$ and define fixed constants

\[
v_i=t_i^{-1}u(t_i^{-1})^2,
\qquad
\eta_i=t_i\left(\frac{u(t_i)}{u(t_i^{-1})}\right)^2,
\qquad
K_0=\frac{v_1}{v_2}
=\frac{t_2}{t_1}\left(\frac{u(t_1^{-1})}{u(t_2^{-1})}\right)^2.
\tag{4}
\]

Then $0<\eta_2<\eta_1<1$, $0<K_0<1$, $s_1<s_2$, and

\[
W_a(t_i)=v_i e^{ba/t_i}\left(1-\eta_i e^{-ba s_i}\right).
\tag{5}
\]

The ordering of the $\eta_i$ follows because $t$, $u(t)$, and $1/u(t^{-1})$ are all strictly increasing positive functions of $t$. In particular the parenthesis in (5) is positive, including at $a=0$.

The coefficient ratio is exactly

\[
\boxed{
k_a=K_0e^{-ba\delta/p}
\frac{1-\eta_1e^{-ba s_1}}{1-\eta_2e^{-ba s_2}}.
}
\tag{6}
\]

The quotient of parentheses lies between $1-\eta_1$ and one. Therefore

\[
K_0(1-\eta_1)e^{-ba\delta/p}
\le k_a\le K_0e^{-ba\delta/p},
\qquad
k_a=K_0e^{-ba\delta/p}\left(1+O(e^{-ba s_1})\right).
\tag{7}
\]

The evaluation pair has the exact complete vacuum response

\[
\boxed{
V_a(t_1)-\varkappa_T k_aV_a(t_2)
=(1-\varkappa_T)V_a(t_1)
=(\varkappa_T-1)W_a(t_1).
}
\tag{8}
\]

It is zero for $\varkappa_T=1$ and strictly positive for every fixed $\varkappa_T>1$. This is a signed temperature measure; the positive-measure ratio bound from the previous batch does not apply to it.

## Unique high-energy zero

Let

\[
x_0=\frac1{4\pi}=\frac1{2b},
\qquad
c(t)=\frac{\log(1/t)}{b(t^{-1}-t)}.
\tag{9}
\]

The primary response $\phi_x(t)$ has exactly one real zero, at $x=c(t)$, and has the sign of $x-c(t)$. If $t=e^{-u}$, then $c(t)=u/(2b\sinh u)$. This implies

\[
0<c(t_2)<c(t_1)<x_0.
\tag{10}
\]

In particular both primary responses are strictly positive for $x\ge x_0$. Define the fixed positive ratio

\[
R_0=\frac{\phi_{x_0}(t_1)}{\phi_{x_0}(t_2)}>0
\]

and the sufficient charge threshold

\[
a_0=\max\left\{0,
\frac{p}{b\delta}\log\left(\frac{2\varkappa_TK_0}{R_0}\right)
\right\}.
\tag{11}
\]

For $a\ge a_0$, equation (7) gives $\varkappa_T k_a\le R_0/2$, hence $D_{a,\varkappa_T}(x_0)>0$.

For every such $a$, there is exactly one zero $x_{*,\varkappa_T}>x_0$, and it is simple. The complete sign on the requested half-line is

\[
\boxed{
D_{a,\varkappa_T}(x)>0\quad(x_0\le x<x_{*,\varkappa_T}),
\qquad
D_{a,\varkappa_T}(x)<0\quad(x>x_{*,\varkappa_T}).
}
\tag{12}
\]

To prove uniqueness, expand the four exact exponential terms:

\[
D_{a,\varkappa_T}(x)
=e^{-bt_1x}-\varkappa_T k_a e^{-bt_2x}
-t_1^{-1}e^{-bx/t_1}
+\varkappa_T k_a t_2^{-1}e^{-bx/t_2}.
\tag{13}
\]

Their four exponents are distinct and real. A nonzero sum of four exponentials with distinct real exponents has at most three real zeros, counting multiplicity. One elementary proof divides by the exponential with the smallest exponent and differentiates; induction and Rolle's theorem give the general bound of $n-1$ zeros for $n$ terms.

As $x\to-\infty$, the last term of (13) dominates, so $D$ is positive. At $x=c(t_2)$, one has $D=\phi_x(t_1)<0$. At $x=c(t_1)$, one still has $D=-\varkappa_Tk_a\phi_x(t_2)<0$. At $x_0$, $D$ is positive, and as $x\to+\infty$, the second term of (13) dominates, so $D$ is negative. There are therefore three distinct sign-changing zeros in

\[
(-\infty,c(t_2)),
\qquad
(c(t_1),x_0),
\qquad
(x_0,\infty).
\]

The three-zero bound proves that these are all the zeros and that each is simple. It also proves (12).

Global monotonicity of $\phi_x(t_1)/\phi_x(t_2)$ on $[x_0,\infty)$ is not needed and is false in general. For example, writing $t=e^{-u}$ gives

\[
\partial_x\log\phi_x(t)
=b\left[-\cosh u+\sinh u\,\coth\left(bx\sinh u-\frac u2\right)\right].
\]

At $x=x_0$ this is $12b/u^2+O(1)$ as $u\downarrow0$. Thus the logarithmic derivative of the ratio is positive near $x_0$ for $t_1=e^{-u}$, $t_2=e^{-2u}$ and sufficiently small $u$, while it is negative for large $x$.

## Root location

Set

\[
\widetilde k_a=\varkappa_T k_a,
\qquad
\xi_a=-\frac{\log\widetilde k_a}{b\delta},
\qquad
B_i(x)=1-t_i^{-1}e^{-bs_i x}.
\tag{14}
\]

For $x\ge x_0$, both $B_i$ are positive. In fact $B_1(x)<B_2(x)$. To see this, the crossing point of $t_1^{-1}e^{-bs_1x}$ and $t_2^{-1}e^{-bs_2x}$ is

\[
\frac{\log(t_1/t_2)}{b(s_2-s_1)}
=\frac{u_2-u_1}{2b(\sinh u_2-\sinh u_1)}<x_0,
\qquad u_i=-\log t_i.
\tag{15}
\]

The high root consequently satisfies the exact equation

\[
e^{b\delta(x_{*,\varkappa_T}-\xi_a)}
=\frac{B_1(x_{*,\varkappa_T})}{B_2(x_{*,\varkappa_T})}<1.
\tag{16}
\]

Since $B_1(x_0)\le B_1(x)/B_2(x)<1$ on this half-line,

\[
\xi_a+\frac{\log B_1(x_0)}{b\delta}
\le x_{*,\varkappa_T}<\xi_a.
\tag{17}
\]

The exact coefficient formula gives

\[
\xi_a=
\frac ap-\frac{\log(\varkappa_TK_0)}{b\delta}
-\frac1{b\delta}
\log\left(\frac{1-\eta_1e^{-ba s_1}}{1-\eta_2e^{-ba s_2}}\right).
\tag{18}
\]

Moreover,

\[
0<\xi_a-x_{*,\varkappa_T}
\le\frac{t_1^{-1}}{b\delta B_1(x_0)}
e^{-bs_1x_{*,\varkappa_T}}
=O(e^{-bs_1\xi_a}).
\tag{19}
\]

For the inequality, take logarithms in (16) and bound $\log B_2-\log B_1$ by $(B_2-B_1)/B_1(x_0)$. The last equality uses (17). Combining (18) and (19) proves the fixed-temperature expansion

\[
\boxed{
x_{*,\varkappa_T}
=\frac{a}{t_1t_2}
-\frac{\log(\varkappa_TK_0)}{2\pi(t_1-t_2)}
+O(e^{-2\pi a(t_1^{-1}-t_1)}).
}
\tag{20}
\]

Thus a fixed multiplier changes the root by a constant at leading subextensive order. The temperatures are fixed here; the constants are not asserted uniform as the temperatures collide or approach an endpoint.

## Uniform response estimate

Define the two positive envelopes

\[
E_1(x)=e^{-bt_1x},
\qquad
E_2(x)=\widetilde k_a e^{-bt_2x}.
\tag{21}
\]

The exact response satisfies, for every $x\ge x_0$,

\[
\boxed{
\left|D_{a,\varkappa_T}(x)-(E_1(x)-E_2(x))\right|
\le t_2^{-1}e^{-bs_1x}(E_1(x)+E_2(x)).
}
\tag{22}
\]

This follows directly by retaining the last two terms of (13), using $s_2>s_1$ and $t_2^{-1}>t_1^{-1}$. It is an additive estimate and remains valid through the cancellation region. In particular it gives exponentially small error relative to $E_1+E_2$ whenever $x\ge\gamma C$ for a fixed $\gamma>0$.

For any $w\ge0$, it also gives the explicit relative estimates

\[
\left|\frac{D_{a,\varkappa_T}(x)}{E_1(x)}-1\right|
\le e^{-b\delta w}+2t_2^{-1}e^{-bs_1x}
\quad(x_0\le x\le\xi_a-w),
\tag{23}
\]

and

\[
\left|\frac{D_{a,\varkappa_T}(x)}{-E_2(x)}-1\right|
\le e^{-b\delta w}+2t_2^{-1}e^{-bs_1x}
\quad(x\ge\max\{x_0,\xi_a+w\}).
\tag{24}
\]

Consequently these relative approximations remain uniform on charge-dependent intervals that approach the transition, provided their distance $w=w_C$ from $\xi_a$ tends to infinity and their lower endpoint is at least $\gamma C$. No relative approximation is asserted at the zero itself.

The exact one-sided envelopes, valid without an asymptotic restriction, are

\[
\boxed{
(D_{a,\varkappa_T}(x))_+\le e^{-bt_1x},
\qquad
(-D_{a,\varkappa_T}(x))_+\le\widetilde k_a e^{-bt_2x}
\quad(x\ge x_0).
}
\tag{25}
\]

Indeed the two primary responses in (3) are positive and individually bounded above by their first exponential terms. For fixed $a$, the negative response is asymptotic to $-\widetilde k_a e^{-bt_2x}$ as $x\to\infty$.

## Charge-scaled rate

Now set

\[
C=12a+1,
\qquad
\Delta=\mu C,
\qquad
x=\Delta-a=\left(\mu-\frac1{12}\right)C+\frac1{12},
\qquad
\mu_T=\frac{1+p^{-1}}{12}>\frac16.
\tag{26}
\]

Equation (20) gives

\[
\frac{a+x_{*,\varkappa_T}}C
=\mu_T+
\frac{-\log(\varkappa_TK_0)/(b\delta)-\mu_T}{C}
+O(e^{-ba s_1}/C).
\tag{27}
\]

For every fixed compact interval $I\subset(1/12,\mu_T)$, uniformly for all $\mu\in I$ and all charge-dependent choices within it,

\[
D_{a,\varkappa_T}(x)
=e^{-bt_1x}\left(1+O(e^{-c_I C})\right),
\qquad c_I>0.
\tag{28}
\]

In particular this holds throughout any fixed interval around $\mu\in[0.116,0.129]$. At the other end, for every fixed $\varepsilon>0$, uniformly for the entire unbounded range $\mu\ge\mu_T+\varepsilon$,

\[
D_{a,\varkappa_T}(x)
=-\varkappa_T k_a e^{-bt_2x}\left(1+O(e^{-c_\varepsilon C})\right),
\qquad c_\varepsilon>0.
\tag{29}
\]

Both statements follow from (23)–(24), since the distance from $\xi_a$ is linear in $C$. Within the half-line $x\ge x_0$, the negative range starts beyond $\mu_T+O(C^{-1})$, outside the intended lower-gap window. If $p<25/26$, then $\mu_T>0.17$, so for sufficiently large $C$ every negative primary response on this half-line lies at $\Delta/C>0.17$.

For an additional positive amplitude $A_C=e^{\rho C+o(C)}$, the scalar exponential rates are

\[
\begin{aligned}
\frac1C\log(A_CD_{a,\varkappa_T}(x))
&=\rho-bt_1\left(\mu-\frac1{12}\right)+o(1),
&&\mu\in I\subset(1/12,\mu_T),\\
\frac1C\log(-A_CD_{a,\varkappa_T}(x))
&=\rho-b\left[t_2\left(\mu-\frac1{12}\right)+\frac{\delta}{12p}\right]+o(1),
&&\mu\ge\mu_T+\varepsilon.
\end{aligned}
\tag{30}
\]

The error is uniform on the ranges stated above, including the unbounded second range. For $\varkappa_T>1$, the complete positive vacuum response has rate

\[
\frac1C\log\left(A_C(\varkappa_T-1)W_a(t_1)\right)
=\rho+\frac{b}{12t_1}+o(1).
\tag{31}
\]

These rates and the exact upper bound (25) provide the correction's contribution to any subsequent amplitude comparison. A complete repaired functional still requires control of the original vacuum response and all original primary regions, including comparison against this pair's negative tail. No such control is supplied by the pair construction alone.
