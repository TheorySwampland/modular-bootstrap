# Temperature triple diagonal dominance

Date: 2026-10-23. Batch 34. This note proves an exact scalar obstruction for a signed temperature triple and a quantitative estimate for general finite temperature grids. Coefficients may depend arbitrarily on the charge. The estimates for moving or growing grids are scalar statements; they do not assert uniformity of a separate raw-functional estimate or residue construction.

## Normalization

Put $b=2\pi$, $a\ge0$, and $x_0=1/(4\pi)$. For $0<t<1$ define

\[
\phi_x(t)=e^{-btx}-t^{-1}e^{-bx/t},
\qquad
W_a(t)=-V_a(t)
=t^{-1}e^{ba/t}(1-e^{-b/t})^2-e^{bat}(1-e^{-bt})^2.
\tag{1}
\]

Then $W_a(t)>0$ and $\phi_x(t)>0$ for $x\ge x_0$. Write

\[
\begin{aligned}
s(t)&=t^{-1}-t,\\
v(t)&=t^{-1}(1-e^{-b/t})^2,\\
\eta(t)&=t\left(\frac{1-e^{-bt}}{1-e^{-b/t}}\right)^2,\\
B_t(x)&=1-t^{-1}e^{-bs(t)x},\\
H_t(a)&=1-\eta(t)e^{-bs(t)a}.
\end{aligned}
\]

The normalized scalar response is exactly

\[
\boxed{
\psi_t(x):=\frac{\phi_x(t)}{W_a(t)}
=\frac1{v(t)}e^{-b(a/t+tx)}\frac{B_t(x)}{H_t(a)}.
}
\tag{2}
\]

For a signed correction $F(x)=\sum_i c_i\phi_x(t_i)$ set $u_i=c_iW_a(t_i)$. Its primary response is $F(x)=\sum_i u_i\psi_{t_i}(x)$, and its complete vacuum response is $-\sum_i u_i$. All null and crossing subtraction terms remain present in (2).

## Exact triple interval

Fix $0<t_3<t_2<t_1<1$ and consider

\[
F(x)=A_1\phi_x(t_1)-A_2\phi_x(t_2)+A_3\phi_x(t_3),
\qquad A_i\ge0.
\tag{3}
\]

The coefficients may depend arbitrarily on $a$. Assume the correction is nonzero and has nonnegative complete vacuum response. With $b_i=A_iW_a(t_i)$ this condition is

\[
b_2\ge b_1+b_3.
\tag{4}
\]

For each adjacent pair let $r_{12}(a)$ and $r_{23}(a)$ be the unique high-energy crossing of the corresponding normalized responses. The exact pair theorem in [vacuum-neutral-temperature-pair.md](vacuum-neutral-temperature-pair.md) gives, for sufficiently large $a$,

\[
\begin{aligned}
\psi_{t_1}(x)&<\psi_{t_2}(x) &&(x>r_{12}),\\
\psi_{t_3}(x)&<\psi_{t_2}(x) &&(x_0\le x<r_{23}),\\
r_{12}(a)&=\frac{a}{t_1t_2}+O(1),
&r_{23}(a)&=\frac{a}{t_2t_3}+O(1).
\end{aligned}
\tag{5}
\]

In particular $r_{12}<r_{23}$ for large $a$. On the entire intervening interval,

\[
\boxed{\quad F(x)<0\qquad(r_{12}(a)<x<r_{23}(a)).\quad}
\tag{6}
\]

Indeed the middle normalized response is strictly larger than both outer responses. Combining this with (4) makes their signed combination strictly negative, including the case with both outer coefficients zero. This rules out positivity on the whole primary half-line for every nonzero triple of this sign pattern with nonnegative vacuum. It identifies an unavoidable negative interval of width

\[
\frac{a}{t_2}\left(\frac1{t_3}-\frac1{t_1}\right)+O(1),
\tag{7}
\]

independently of the coefficient sizes.

The leading interval also has a quantitative amplitude bound. Fix $\zeta>0$ such that

\[
I_{a,\zeta}
=\left[\frac{a}{t_1t_2}+\zeta a,
\frac{a}{t_2t_3}-\zeta a\right]
\]

is nonempty. Put $d=\min(t_1-t_2,t_2-t_3)$. Equation (2) gives a fixed constant $K$ such that, uniformly on this interval for large $a$,

\[
\max\left\{\frac{\psi_{t_1}(x)}{\psi_{t_2}(x)},
\frac{\psi_{t_3}(x)}{\psi_{t_2}(x)}\right\}
\le K e^{-b\zeta a d}.
\]

For the first ratio the exact exponential gap is $(t_1-t_2)(x-a/(t_1t_2))$; for the second it is $(t_2-t_3)(a/(t_2t_3)-x)$. Thus

\[
\boxed{
F(x)\le-\left(1-Ke^{-b\zeta a d}\right)A_2\phi_x(t_2)
\qquad(x\in I_{a,\zeta}).
}
\tag{8}
\]

The negative response retains asymptotically the full middle-temperature amplitude throughout every such interior interval.

## Diagonal estimate

Now let an arbitrary finite grid of distinct temperatures lie in a common compact interval

\[
0<\ell\le t_i\le u<1.
\tag{9}
\]

The grid and its cardinality may depend on $a$. Set $s_{\min}=u^{-1}-u>0$, and assume

\[
a\ge\frac{\log2}{b s_{\min}},
\qquad
x\ge\frac{\log(2/\ell)}{b s_{\min}}.
\tag{10}
\]

Then $1/2\le H_{t_i}(a)\le1$ and $1/2\le B_{t_i}(x)\le1$. Since $v(t)$ is decreasing, one may take the uniform constant

\[
K=\frac{4v(\ell)}{v(u)}.
\tag{11}
\]

At a chosen index $j$, write $x=a/t_j^2+s$. Equation (2) gives the exact ratio and its uniform bound

\[
\frac{\psi_{t_i}(x)}{\psi_{t_j}(x)}
=\frac{v(t_j)}{v(t_i)}
\frac{B_{t_i}(x)H_{t_j}(a)}{B_{t_j}(x)H_{t_i}(a)}
\exp\left[-b\left(
\frac{a(t_i-t_j)^2}{t_i t_j^2}+(t_i-t_j)s
\right)\right]
\]

and

\[
\boxed{
\frac{\psi_{t_i}(a/t_j^2+s)}{\psi_{t_j}(a/t_j^2+s)}
\le K\exp\left[-b\left(
\frac{a(t_i-t_j)^2}{t_i t_j^2}+(t_i-t_j)s
\right)\right].
}
\tag{12}
\]

The quadratic term is strictly positive for every $i\ne j$. Positive shifts help the larger temperatures and hurt the smaller temperatures; equation (12) retains this distinction exactly.

For a grid with at least two points put $\delta=\min_{i\ne j}|t_i-t_j|$. If

\[
|s|\le L\le\frac{a\delta}{u^3},
\tag{13}
\]

then, uniformly for every $i\ne j$,

\[
\boxed{
\frac{\psi_{t_i}(a/t_j^2+s)}{\psi_{t_j}(a/t_j^2+s)}
\le\epsilon_a,
\qquad
\epsilon_a=K\exp\left[-b\left(\frac{a\delta^2}{u^3}-\delta L\right)\right].
}
\tag{14}
\]

Indeed the exponent gap is at least $a|t_i-t_j|^2/u^3-|t_i-t_j|L$, an increasing function of $|t_i-t_j|\ge\delta$ under (13). The useful half-width specialization is

\[
L\le\frac{a\delta}{2u^3}
\quad\Longrightarrow\quad
\epsilon_a\le K e^{-\pi a\delta^2/u^3}.
\tag{15}
\]

The lower bound on $x$ in (10) is automatic for sufficiently large $a$ on these windows: since $\delta\le u-\ell$, their left endpoint is at least $a\ell/u^3$.

## Signed coefficient consequence

Suppose $u_j=-U<0$ is a negative weight of maximal magnitude, and put $P=\sum_i(u_i)_+$. Other negative terms only decrease the response. On a window satisfying (14),

\[
\boxed{
F(x)\le-(U-\epsilon_a P)\psi_{t_j}(x).
}
\tag{16}
\]

More generally than a correction with nonnegative vacuum, allow a total normalized weight bound

\[
\sum_i u_i\le\Omega,
\qquad \Omega\ge0.
\tag{17}
\]

For a grid of cardinality $n$, maximality of $U$ gives $P\le nU+\Omega$. Hence

\[
\boxed{
F(x)\le-
\left[1-\epsilon_a\left(n+\frac\Omega U\right)\right]
U\psi_{t_j}(x).
}
\tag{18}
\]

This permits arbitrary charge dependence and growth of all coefficients. It is quantitative whenever the displayed bracket is positive. The remaining normalized factor has the uniform asymptotic

\[
\psi_{t_j}(a/t_j^2+s)
=\frac{1+O(e^{-ca})}{v(t_j)}
\exp\left[-b\left(\frac{2a}{t_j}+t_js\right)\right]
\tag{19}
\]

on the windows (13), with $c>0$ depending only on the compact temperature interval. Thus the negative amplitude and its variation across a window are explicit.

If $F(x_L)\ge M>0$ at a primary point with $x_0<x_L\le a$, the exact positive-temperature bound in [real-temperature-vacuum-ratio.md](real-temperature-vacuum-ratio.md) also gives

\[
P\ge(1-e^{-2\pi})^2e^{2\pi(a+x_L)}M.
\tag{20}
\]

Combining (17) with this lower bound forces

\[
U\ge\frac{(1-e^{-2\pi})^2e^{2\pi(a+x_L)}M-\Omega}{n}
\tag{21}
\]

whenever the numerator is positive. Equations (18)–(21) express the scalar cost of a positive low-energy repair under an allowed vacuum budget. They do not supply a comparison with any particular raw functional.

## Window and separation scale

For $a=(C-1)/12$ and a window $s\in[-O(1),7\varepsilon C]$, the half-width condition (15) holds for all sufficiently large $C$ on a fixed grid whenever

\[
\varepsilon<\frac{\delta}{168u^3}.
\tag{22}
\]

For moving or growing grids, a sufficient scalar dominance condition is the exact width constraint (13), together with

\[
2\pi\left(\frac{a\delta^2}{u^3}-\delta L\right)
-\log\left(n+\frac\Omega U\right)\longrightarrow+\infty.
\tag{23}
\]

In particular, under (15) and $\Omega/U=O(1)$, the familiar sufficient scale is $a\delta^2\gg\log(n+1)$. If the separation shrinks, the available window width shrinks proportionally to $a\delta$; one cannot retain a fixed positive value of $\varepsilon$ in (22). No conclusion about a separate residue argument with moving temperatures follows without its own uniform estimates.
