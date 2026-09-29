# Moment depth near κ equal to one

Status: derived by the moment-order subagent and independently reviewed by `/root/direct_primal_route/moment_order/check_laguerre_obstruction` on 2026-09-29. The parent direct-primal-route subagent separately checked the Taylor remainder, exponent reduction, and the near-one coefficient. This sharpens the [isolated-vacuum moment ceiling](moment-ceiling.md), without changing its restricted scope.

For the stronger problem of matching the full jet of the isolated S-vacuum target, a derivative order of size \(O((1-\kappa)^2a)\) already detects the forbidden low-energy mass as \(\kappa\uparrow1\). This is an upper bound on the moment depth needed for that surrogate problem. It is not a bound on crossing-only feasibility or on \(\kappa_*\).

## Exact Taylor certificate

Retain \(Q_a\), \(d\mu_a=e^{-2\pi E}h_a(E)dE\), and \(b=\kappa a\) from [moment-ceiling.md](moment-ceiling.md). Put \(u=2\pi\). Choose

\[
t>\frac u2(\kappa^{-1/2}-1),
\qquad 2t<s<u,
\qquad u_1=u+2t.
\tag{1}
\]

Such parameters exist when \(\kappa>1/4\). Define

\[
\begin{aligned}
X&=E-a,\\
f(E)&=e^{-tE},\\
p_N(E)&=e^{-ta}\sum_{j=0}^{N-1}\frac{[-t(E-a)]^j}{j!},\\
R(E)&=f(E)-p_N(E),\\
F_a(v)&=-Q_a'(v)+\kappa a Q_a(v).
\end{aligned}
\tag{2}
\]

The real Taylor remainder gives

\[
|R(E)|\le e^{-ta}\frac{(t|X|)^N}{N!}e^{t(-X)_+}.
\]

The inequality \((s|X|)^{2N}/(N!)^2\le4^N e^{s|X|}\), obtained from \(\binom{2N}{N}\le4^N\) and the exponential series, then implies the exact bound

\[
\boxed{
J_R:=\int(E+\kappa a)R^2\,d\mu_a
\le\left(\frac{2t}{s}\right)^{2N}
\left[
e^{-(2t+s)a}F_a(u-s)
+e^{sa}F_a(u+s+2t)
\right].
}
\tag{3}
\]

To check both signs in (3), split into \(X\ge0\) and \(X<0\). On the first region the bound contains \(e^{sX}\); on the second it contains \(e^{-(s+2t)X}\). Dropping the two region indicators after inserting these positive bounds gives the two displayed Laplace transforms. All their arguments are positive by (1).

This supplies a finite-a numerical certificate involving only elementary functions. Define

\[
\begin{aligned}
T_a&=\left(\frac{2t}{s}\right)^{2N}
\frac{e^{-(2t+s)a}F_a(u-s)+e^{sa}F_a(u+s+2t)}{Q_a(u_1)},\\
\eta&=\left(\frac{u}{u_1}\right)^2,\\
c_1&=\frac1{u_1}+\frac{2u^2}{u_1^2(e^{u^2/u_1}-1)},\\
D_a&=(\kappa-\eta)a-c_1,\\
B_a&=(\kappa+\eta)a+c_1.
\end{aligned}
\tag{4}
\]

If

\[
D_a>0,
\qquad 2\sqrt{B_aT_a}+T_a<D_a,
\tag{5}
\]

then \(\int(E-\kappa a)p_N(E)^2d\mu_a<0\). Indeed, the target weighted by \(f^2\) has mean \(\eta a+c_1\), and the same Cauchy–Schwarz argument as the coarse ceiling gives

\[
\frac{\int(E-\kappa a)p_N^2d\mu_a}{Q_a(u_1)}
\le-D_a+2\sqrt{B_aT_a}+T_a.
\]

Consequently (5) excludes matching target moments through degree \(2N-1\) by a positive measure supported on \([\kappa a,\infty)\).

## Linear-order coefficient

For fixed positive v,

\[
Q_a(v)=g(v)e^{u^2a/v},
\qquad
F_a(v)=\left[\left(\frac{u^2}{v^2}+\kappa\right)a+c(v)\right]Q_a(v),
\]

where \(g(v)>0\) and \(c(v)=v^{-1}+2u^2/[v^2(e^{u^2/v}-1)]\) are independent of a. Thus (3) gives

\[
\frac{J_R}{Q_a(u_1)}
=O_{\kappa,t,s}\!\left(ae^{aD-2N\log[s/(2t)]}\right),
\tag{6}
\]

with

\[
\begin{aligned}
D&=\max(D_1,D_2),\\
D_1&=\frac{s^2}{u-s}-\frac{4t^2}{u+2t},\\
D_2&=\frac{(s+2t)^2}{u+s+2t}-\frac{4t^2}{u+2t}.
\end{aligned}
\tag{7}
\]

These exponents follow by the exact identities

\[
\begin{aligned}
-(2t+s)+\frac{u^2}{u-s}-\frac{u^2}{u+2t}&=D_1,\\
s+\frac{u^2}{u+s+2t}-\frac{u^2}{u+2t}&=D_2.
\end{aligned}
\]

For any fixed

\[
C>\frac{D}{2\log[s/(2t)]},
\]

take \(N=\lceil Ca\rceil\). Then \(J_R/Q_a(u_1)=o(a)\), whereas \(D_a=(\kappa-\eta)a+O(1)\) has strictly positive linear coefficient by (1). Hence (5) holds for every sufficiently large real a. This conclusion needs no integrality or a discrete subsequence of a.

## Near-one consequence

Suppose \(36/49<\kappa\le1\), and write \(k=\sqrt\kappa\). Let

\[
t_0=\frac u2(k^{-1}-1).
\]

Choose \(t>t_0\) sufficiently close to \(t_0\), and set \(s=4t\). At \(t=t_0\), and in a sufficiently small right neighborhood, \(s<u\) and \(D=D_2\). Indeed, for \(s=4t\), \(D_2>D_1\) is equivalent to \(t/u<1/12\), and \(t_0/u<1/12\) is equivalent to \(k>6/7\).

The limiting coefficient from (7) is

\[
\boxed{
C_\kappa^{\rm Taylor}
=\frac{2\pi(1-k)^2(3+k)}{k(3-2k)\log2}.
}
\tag{8}
\]

For every fixed \(C>C_\kappa^{\rm Taylor}\), continuity allows the choice of \(t>t_0\) such that the preceding proof applies with \(N=\lceil Ca\rceil\). The negative separating polynomial then has degree \(2N-1<2Ca+1\). In particular,

\[
C_\kappa^{\rm Taylor}
\sim\frac{2\pi}{\log2}(1-\kappa)^2
\qquad(\kappa\uparrow1).
\tag{9}
\]

At \(\kappa=1\), (8) equals zero: every fixed \(C>0\) gives an obstruction for all sufficiently large a, by taking a sufficiently small fixed \(t>0\). This is not an assertion that degree zero suffices, or that the threshold in a is uniform as C tends to zero.

The independently reviewed coarse ceiling already excludes a fixed-a all-order extension. This refinement describes how quickly the forbidden part becomes visible near κ equal to one; it supplies no new way to solve the actual crossing hierarchy.
