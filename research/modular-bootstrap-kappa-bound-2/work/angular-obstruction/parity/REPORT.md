# Positive odd-spin Laplace test

Date: 2026-09-29. Scope: the full spectrum in [the problem](../../../input/problem.md), including integer spin, boundary-inclusive purity, and no parity assumption. This calculation supplies an exact positive odd-spin test and identifies its unresolved remainder estimate. It does not prove emptiness or change the bound on κ.

The unfiltered parity-projected vacuum contribution is positive at every pair of positive temperatures precisely when \(c\ge13\). A second-order spin filter removes this obstruction and makes the transformed-vacuum contribution negative in a double limit. The complete nonvacuum remainder has no established upper estimate on the required scale; the dimension-gap self-dual cap is insufficient by itself. More decisively, the corresponding complete functional has a negative high-spin tail on the allowed spectrum. This obstruction persists for every polynomial spin filter nonnegative on odd integers and every finite positive combination evaluated solely at temperature pairs with \(uv>\pi^2\).

## Exact crossing

Write

\[
A=\frac{c-1}{24}=\frac a2,\qquad
x_\alpha=h_\alpha-A\ge0,\quad
y_\alpha=\bar h_\alpha-A\ge0,\quad
J_\alpha=x_\alpha-y_\alpha\in\mathbb Z.
\]

For \(u,v>0\), define

\[
\begin{aligned}
P(u,v)&=\sum_\alpha d_\alpha e^{-ux_\alpha-vy_\alpha},\\
Q(u,v)&=\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-ux_\alpha-vy_\alpha},\\
V_0(u,v)&=e^{A(u+v)}(1-e^{-u})(1-e^{-v}),\\
V_\pi(u,v)&=e^{A(u+v)}(1+e^{-u})(1+e^{-v}).
\end{aligned}
\]

These are the eta-reduced expansions at angular positions zero and one half. The original convergence assumption gives locally uniform absolute convergence in both independent positive-temperature variables, including after any fixed number of derivatives: polynomial factors are absorbed by slightly decreasing both temperatures. The original full modular identities therefore analytically continue to this domain. No equality under \(u\leftrightarrow v\) is assumed.

Put \(U=\pi^2/u\), \(V=\pi^2/v\), and \(r=\pi/\sqrt{uv}\). The exact identities are

\[
V_0(u,v)+P(u,v)=2r\,[V_0(4U,4V)+P(4U,4V)],
\tag{1}
\]

\[
V_\pi(u,v)+Q(u,v)=r\,[V_\pi(U,V)+Q(U,V)].
\tag{2}
\]

For (2), the matrix

\[
\gamma=\begin{pmatrix}1&-1\\2&-1\end{pmatrix}
\]

maps \(1/2+iu/(2\pi)\) to \(1/2+i\pi/(2u)\). Its eta multiplier is \(e^{-i\pi/4}\), while the square root of \(2\tau-1=iu/\pi\) contributes \(e^{i\pi/4}\sqrt{u/\pi}\). Their product is positive. For the antiholomorphic variable, represent the reflected action on \(-\bar\tau=-1/2+iv/(2\pi)\) by \(\left(\begin{smallmatrix}-1&-1\\2&1\end{smallmatrix}\right)\); the same phase cancellation gives \(\sqrt{v/\pi}\). Thus the inverse eta product is exactly \(r\), with no extra sign or central-charge-dependent phase.

The positive odd-spin sum is

\[
O(u,v)=\frac{P(u,v)-Q(u,v)}2
=\sum_{J_\alpha\text{ odd}}d_\alpha e^{-ux_\alpha-vy_\alpha}\ge0.
\]

Subtracting (2) from (1) gives

\[
O=K+R,
\quad
K=rV_0(4U,4V)-\frac r2V_\pi(U,V)
+e^{A(u+v)}(e^{-u}+e^{-v}),
\tag{3}
\]

\[
R=rP(4U,4V)-\frac r2Q(U,V).
\tag{4}
\]

The final positive term in (3) is the exact subtraction of the original vacuum null-descendant factors. Dropping it is unjustified when the two temperatures scale together toward the lightcone boundary.

## Unfiltered positivity theorem

**Proposition.** \(K(u,v)>0\) for every \(u,v>0\) if and only if \(A\ge1/2\).

**Proof of sufficiency.** Denote the three terms in (3) by \(S-C+B\), so all three letters are positive. Set \(p=UV\), \(t=U+V\), and \(d=|U-V|\). Then

\[
\frac SC=2e^{3At}g(U)g(V),
\qquad g(z)=(1-e^{-z})(1+e^{-2z}).
\]

At \(A=1/2\),

\[
e^{3z/2}g(z)=4\cosh z\sinh(z/2)>2z.
\]

Thus \(S/C>8p\) for every \(A\ge1/2\). When \(p\ge1/8\), this proves \(S>C\).

When \(p<1/8\), at \(A=1/2\) one has

\[
B=2\cosh\!\left(\frac{\pi^2d}{2p}\right),
\qquad
C=\frac{2\sqrt p}{\pi}\cosh(U/2)\cosh(V/2).
\]

Using \(t=\sqrt{d^2+4p}\le d+2\sqrt p\),

\[
C\le\frac{2\sqrt p}{\pi}e^{\sqrt p}\cosh(d/2)
<2\cosh(d/2)\le B.
\]

The strict middle inequality follows from \(\sqrt p\,e^{\sqrt p}<\pi\) on \(0<p<1/8\). Increasing \(A\) multiplies \(B/C\) by

\[
\exp\!\left[(A-\tfrac12)t\left(\frac{\pi^2}{p}-1\right)\right]\ge1.
\]

Hence \(B>C\) throughout this second case and \(K>0\) in both cases.

**Necessity.** If \(A<1/2\), set \(u=v=b\to\infty\). Then \(S=O(b^{-3})\), \(C\sim2\pi/b\), and \(B=2e^{(2A-1)b}=o(b^{-1})\). Consequently \(K\sim-2\pi/b<0\).

This proposition rules out vacuum negativity for any nonzero nonnegative, convergent average of the *unfiltered* kernel (3) when \(c\ge13\). It does not rule out bounds that use the remainder, signed or differentiated temperature functionals, or other positive spectral weights.

## Positive spin filter

The integer-spin condition gives a useful escape from unfiltered positivity. Let

\[
D=\partial_u-\partial_v,\qquad \mathcal L=D^2-1.
\]

On an exponential primary contribution, \(D^2\) acts by \(J^2\). Every odd integer satisfies \(J^2-1\ge0\), so

\[
O_2(u,v):=\mathcal L O(u,v)
=\sum_{J_\alpha\text{ odd}}(J_\alpha^2-1)d_\alpha
e^{-ux_\alpha-vy_\alpha}\ge0.
\tag{5}
\]

This sum ignores spins \(\pm1\) and assigns strictly positive weight to every other odd spin. The two exponentials in \(B\) have \(D\)-eigenvalues \(-1\) and \(+1\), respectively. Therefore \(\mathcal L B=0\) exactly, and (3) becomes

\[
O_2=K_2+R_2,\qquad
K_2=\mathcal L(S-C),\qquad R_2=\mathcal L R.
\tag{6}
\]

Unlike a fixed-spin inverse transform, (5) is a directly positive Laplace sum. Its positivity uses integer odd spin; \(D^2-1\) is not nonnegative on arbitrary real spin. The fourth-order alternative \((D^2-1)^2\) is nonnegative on all real spin and also annihilates \(B\), but the second-order form suffices here.

## Negative transformed vacuum

Fix \(A>0\) and \(\lambda>3A\pi^2\). First apply \(\mathcal L\) at independent \(u,v\), then evaluate on

\[
u\longrightarrow0^+,\qquad v=\exp(\lambda/u).
\tag{7}
\]

Write \(k=A\pi^2\). Direct expansion gives

\[
C\sim\pi u^{-1/2}v^{-1/2}e^{k/u},\qquad
S\sim4\pi^3u^{-1/2}v^{-3/2}e^{4k/u}.
\]

In the differentiated expressions, \(\partial_u^2\) supplies the leading factor \(k^2/u^4\) or \(16k^2/u^4\). Mixed and \(v\)-derivatives and the order-zero term are lower order. Thus

\[
\mathcal LC\sim\pi k^2u^{-9/2}v^{-1/2}e^{k/u},
\qquad
\frac{\mathcal LS}{\mathcal LC}
\sim64\pi^2\exp\!\left(\frac{3k-\lambda}{u}\right)\longrightarrow0.
\]

Consequently

\[
\boxed{K_2(u,e^{\lambda/u})
\sim-N_{A,\lambda}(u)<0,\qquad
N_{A,\lambda}(u)=\pi(A\pi^2)^2u^{-9/2}
\exp\!\left(\frac{A\pi^2-\lambda/2}{u}\right).}
\tag{8}
\]

For completeness, the relative corrections for \(\mathcal LC\) are bounded by \(O_A(u)+O_A(e^{-\pi^2/u})+O_A(v^{-1})\) on this path; those for \(\mathcal LS\) obey analogous bounds with \(4\pi^2/u\). These estimates follow by differentiating the exact products of exponentials and \(1\pm e^{-\rho/u}\), \(1\pm e^{-\rho/v}\), with the minus factor at small \(1/v\) expanded using its convergent Taylor series. They are derivative estimates at independent temperatures. Differentiating the already-substituted path expression would be a different operation and would give an incorrect test.

The scale in (8) tends to zero exponentially in \(1/u\), since \(\lambda>3k\). Thus the sign is rigorous for the vacuum part, but its magnitude is very small.

## Exact remainder requirement

For \(\rho>0\), define

\[
\begin{aligned}
\ell_1(\rho;x,y)&=-\frac1{2u}+\frac1{2v}
+\frac{\rho x}{u^2}-\frac{\rho y}{v^2},\\
\ell_2(\rho;x,y)&=\frac1{2u^2}+\frac1{2v^2}
-\frac{2\rho x}{u^3}-\frac{2\rho y}{v^3},\\
H_\rho(x,y;u,v)&=\ell_1^2+\ell_2-1.
\end{aligned}
\]

These are respectively \(D\log g\), \(D^2\log g\), and \(\mathcal Lg/g\) for \(g=(uv)^{-1/2}e^{-\rho(x/u+y/v)}\). Absolute convergence justifies the exact identity

\[
\begin{aligned}
R_2(u,v)=\frac\pi{\sqrt{uv}}\sum_\alpha d_\alpha\bigg[&
e^{-4\pi^2(x_\alpha/u+y_\alpha/v)}H_{4\pi^2}(x_\alpha,y_\alpha;u,v)\\
&-\frac{(-1)^{J_\alpha}}2
e^{-\pi^2(x_\alpha/u+y_\alpha/v)}H_{\pi^2}(x_\alpha,y_\alpha;u,v)\bigg].
\end{aligned}
\tag{9}
\]

Neither polynomial kernel in (9) has a fixed sign on \(x,y\ge0\), and \(Q\) is itself signed. Thus it is invalid to discard (9) by spectral positivity.

For any admissible spectrum, (5), (6), and (8) force the following **necessary remainder inequality**:

\[
R_2(u,e^{\lambda/u})\ge-K_2(u,e^{\lambda/u}),\qquad
\liminf_{u\to0^+}\frac{R_2(u,e^{\lambda/u})}{N_{A,\lambda}(u)}\ge1.
\tag{10}
\]

To obtain a contradiction by this route, it would suffice to prove a one-sided upper estimate with \(\limsup R_2/N_{A,\lambda}<1\). The stronger estimate \(|R_2|=o(N_{A,\lambda})\) would also suffice. No such estimate has been established. Equation (10) is an unavoidable exact obligation, not an assumption or an established violation by physical spectra.

## Dimension-gap cap

Suppose additionally \(x_\alpha+y_\alpha\ge\kappa a\) and \(a>1/(4\pi\kappa)\). The established self-dual derivative cap gives

\[
P(2\pi,2\pi)\le M_{a,\kappa},\qquad
M_{a,\kappa}=\frac{C_aV_0(2\pi,2\pi)}{2\pi\kappa a-1/2},
\quad C_a=2\pi a+\frac12+\frac{4\pi}{e^{2\pi}-1}.
\]

Define the explicit diagonal bound

\[
\mathcal B_{a,\kappa}(m)=
\begin{cases}
M_{a,\kappa}e^{-\kappa a(m-2\pi)},&m\ge2\pi,\\[2mm]
\displaystyle\frac{2\pi}{m}\left[V_0\!\left(\frac{4\pi^2}{m},\frac{4\pi^2}{m}\right)
+M_{a,\kappa}e^{-\kappa a(4\pi^2/m-2\pi)}\right]-V_0(m,m),&0<m<2\pi.
\end{cases}
\tag{11}
\]

Purity, the gap, and diagonal \(S\)-crossing imply

\[
P(u,v)\le P(m,m)\le\mathcal B_{a,\kappa}(m),\qquad m=\min(u,v).
\]

Here is a fully explicit differentiated consequence. Let

\[
b_1=\frac12+\frac2e,\qquad
b_2=\frac34+\frac6e+\frac{16}{e^2},\qquad
\mathcal C(u,v)=b_2(u^{-2}+v^{-2})+\frac{2b_1^2}{uv}+1.
\]

For \(z\ge0\), the elementary moment maxima for \(z^je^{-z/2}\) give

\[
e^{-\rho(x/u+y/v)}|H_\rho(x,y;u,v)|
\le\mathcal C(u,v)e^{-\rho(x/u+y/v)/2},\qquad x,y\ge0.
\]

Applying this to (9) yields the rigorous envelope

\[
|R_2(u,v)|\le r\mathcal C(u,v)
\left[\mathcal B_{a,\kappa}(2\min(U,V))
+\frac12\mathcal B_{a,\kappa}(\min(U,V)/2)\right].
\tag{12}
\]

On (7), the logarithm of the right-hand side is asymptotic to \(8av=16Av\); meanwhile \(\log N_{A,\lambda}=O(1/u)\) and is negative to leading order. Therefore (12) is enormously larger than the scale required in (10), for every fixed positive κ. This calculation establishes failure of this cap-based estimate to resolve the sign. It does not establish that the actual remainder is large, or exclude a sharper argument exploiting its cancellations.

The source of the loss is concrete: the crossed temperatures are \((U,V)\sim(\pi^2/u,\pi^2e^{-\lambda/u})\). The gap constrains \(x+y\), but allows \(x\) arbitrarily close to zero and arbitrarily large \(y\). The latter has an extremely small Laplace coefficient \(V\). Bounding by the smaller diagonal temperature loses precisely the required directional information.

## Complete functional tail

There is an explicit obstruction to certifying the filtered crossing equation merely by nonnegativity of each allowed primary coefficient. Moving (9) to the left in (6) writes

\[
\sum_\alpha d_\alpha\mathcal A_2(x_\alpha,y_\alpha;u,v)=K_2(u,v),
\]

where

\[
\begin{aligned}
\mathcal A_2(x,y;u,v)={}&(J^2-1)\mathbf1_{J\text{ odd}}e^{-ux-vy}\\
&-r\left[e^{-4\pi^2(x/u+y/v)}H_{4\pi^2}(x,y)
-\frac{(-1)^J}{2}e^{-\pi^2(x/u+y/v)}H_{\pi^2}(x,y)\right].
\end{aligned}
\tag{13}
\]

Fix any \(\epsilon\ge0\), let \(x=\epsilon\), \(y=N+\epsilon\), and let the positive odd integer \(N\) tend to infinity. Then \(J=-N\),

\[
H_\rho(\epsilon,N+\epsilon;u,v)
=\frac{\rho^2}{v^4}N^2+O(N).
\]

If \(v>\pi\), the smallest exponential rate in (13) is \(\pi^2/v\), smaller than both \(v\) and \(4\pi^2/v\). Consequently

\[
\boxed{\mathcal A_2(\epsilon,N+\epsilon;u,v)
\sim-\frac r2\frac{\pi^4}{v^4}N^2
e^{-\pi^2[\epsilon/u+(N+\epsilon)/v]}<0.}
\tag{14}
\]

Every point in this sequence satisfies purity, integer spin, and any prescribed lower dimension gap once \(N\) is sufficiently large. Taking \(\epsilon>0\) shows that this is not a boundary-only problem. Interchanging the two orientations gives the same obstruction whenever \(u>\pi\). These points test the claimed functional sign over its allowed domain; they are not asserted to form a modular spectrum.

Thus the negative vacuum in (8) does not combine with all-dimension nonnegative primary coefficients. Some additional information about the actual modular spectrum, a cancellation between other functionals, or a different kernel would be necessary.

### Polynomial extension

Let \(p\) be a nonzero real polynomial satisfying \(p(n)\ge0\) for every odd integer \(n\). Its degree \(m\) is even and its leading coefficient \(c_m\) is positive; this includes a positive constant polynomial. Apply \(p(D)\) to (3). The physical sum remains positive because its primary coefficient is \(p(-J)\mathbf1_{J\text{ odd}}\). If \(p(1)=p(-1)=0\), it also annihilates \(B\), although this condition is not needed for the tail argument.

Define

\[
H_{p,\rho}(x,y;u,v)
=\frac{p(D)\big[(uv)^{-1/2}e^{-\rho(x/u+y/v)}\big]}
{(uv)^{-1/2}e^{-\rho(x/u+y/v)}}.
\]

At \(x=\epsilon,y=N+\epsilon\), its leading term is

\[
H_{p,\rho}=c_m\left(-\frac\rho{v^2}\right)^mN^m+O(N^{m-1}).
\tag{15}
\]

For \(m=0\), (15) means the exact constant \(c_0\). To see (15), repeatedly differentiate the exponential: choosing its first logarithmic derivative in each of the \(m\) differentiations is the only contribution of degree \(m\) in \(N\); all higher logarithmic derivatives have degree one and contribute lower total degree. Since \(m\) is even, the leading coefficient in (15) is positive.

The complete primary coefficient \(\mathcal A_p\) is obtained from (13) by replacing \(J^2-1\) with \(p(-J)\) and \(H_\rho\) with \(H_{p,\rho}\). If \(v>\pi\),

\[
\mathcal A_p(\epsilon,N+\epsilon;u,v)
\sim-\frac r2c_m\left(\frac{\pi^2}{v^2}\right)^mN^m
e^{-\pi^2[\epsilon/u+(N+\epsilon)/v]}<0.
\tag{16}
\]

Therefore changing the polynomial filter cannot repair this tail at any pair with \(\max(u,v)>\pi\).

### Finite positive combination

The obstruction also survives any finite sum

\[
\mathcal A=\sum_{i=1}^nw_i\mathcal A_{p_i}(\cdot;u_i,v_i),
\qquad w_i>0,\quad u_iv_i>\pi^2,
\tag{17}
\]

with each \(p_i\) nonzero and nonnegative on all odd integers. Put \(B_*=\max_i(u_i,v_i)\). Reverse the orientation if needed so that \(v_i=B_*\) for at least one term. Every original right-temperature rate satisfies

\[
v_j>\frac{\pi^2}{u_j}\ge\frac{\pi^2}{B_*}.
\]

The smallest dual cusp rate is \(\pi^2/B_*\), attained precisely by terms with \(v_i=B_*\); their leading coefficients are all negative by (15). The zero-cusp dual rates are at least \(4\pi^2/B_*\). Among the terms with \(v_i=B_*\), select the largest polynomial degree. Its negative coefficients add and cannot cancel under positive weights. This proves \(\mathcal A(\epsilon,N+\epsilon)<0\) for all sufficiently large odd \(N\) in that orientation.

In particular, adding the left-right-reflected test at the same temperatures does not help when \(uv>\pi^2\), as in (7). The theorem is limited to finite positive combinations in (17). It does not exclude signed combinations, combinations using some pair with \(uv\le\pi^2\), nonpolynomial filters, or an argument that controls the actual spectral remainder through additional modular information.

## Source and review

[Benjamin–Ooguri–Shao–Wang, arXiv:1906.04184v2](https://arxiv.org/html/1906.04184v2), Section 4 and Appendix C, motivate rational-cusp crossing and explicitly leave uniform control of the accumulating-twist double limit unresolved. The result above is a direct calculation from modularity and positivity; it does not import their proposed strict twist bound. Its positive spin-filtered sum avoids fixed-spin inverse Laplace transformation, but still demands the exponentially delicate remainder estimate (10).

The independent `parity_check` subagent verified the cusp eta multiplier, complete unfiltered positivity proof and sharpness, second-order filtered asymptotic and derivative kernel, general polynomial tail, and finite positive combination theorem. The parent investigator independently derived the filtered identity, leading asymptotic, and remainder kernel, then checked the complete report including the explicit cap envelope. Neither review found a mathematical defect.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/angular-obstruction/parity/verify.py` from the repository root. The [verification script](verify.py) passed on 2026-09-29, and the parent replay exited zero with [actual saved output](verification.json): symbolic checks establish the derivative kernel and annihilation of the original vacuum correction, and verify the leading transformed polynomial coefficient through degree four. At \(A=1\), \(\lambda=4\pi^2\), and \(u=0.08,0.04,0.02\), the ratios \(K_2/(-N_{A,\lambda})\) are respectively \(1.0243659403\), \(1.0121708349\), and \(1.0060823492\), using 315, 529, and 958 decimal digits to resolve the small-temperature cancellation. The strict-purity tail test at \(\epsilon=0.1,u=\pi,v=2\pi\) is negative for odd \(N=101,1001,10001\); its ratio to (14) tends to one. These numerical samples verify implementation and asymptotic normalization; the analytic proofs establish the stated global conclusions.
