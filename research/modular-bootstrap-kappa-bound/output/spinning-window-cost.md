# Cost of a growing angular window family

A three-row output can match a linearly growing family of the first angular null functions while leaving every energy-only pairing unchanged. At the benchmark, the explicit choice

\[
N(a)=\lfloor a/50\rfloor
\]

admits exact matching of the actual all-spin vacuum source for orders \(64,\ldots,64+N(a)\), with

\[
\boxed{\limsup_{a\to\infty}\frac1a\log\|q_a/H_a\|_\infty
<-\frac3{25}.}
\tag{1}
\]

The output uses only spins \(0,\pm1\) and vanishes outside \(41/200<E/a<21/100\). Its topological support may include the shell endpoints; the whole closed shell lies strictly inside \(\Omega_C\setminus\Omega_B\). The proof controls arbitrary linear combinations. Its new step is a differential-equation estimate that transfers the source's fourth derivative to the spin-one angular window; a cardinal bound for the latter alone would not suffice.

This is a moment-matching theorem. It gives no complete energy or threshold bound and does not address angular null functions that vanish on all three supported spin rows. In particular, it does not overcome an energy obstruction for fixed finite-spin support.

## Object and finite condition

Fix \(\kappa=1/10\), \(\beta=1/5\), \(\gamma=1/4\), and put \(b=a/10\), \(B=a/5\), \(C=a/4\), \(\lambda=\pi a\). For the exact adjacent-subtracted Bessel windows \(v_{n,C}\) used in [spinning-moment-correction.md](spinning-moment-correction.md), define

\[
\Psi_{n,J}(E)=J^2[J^2v_{n,C}^{(4)}(E)+6Ev_{n,C}^{(3)}(E)+9v_{n,C}''(E)].
\tag{2}
\]

All derivatives are in E. Let \(n_a=-\mathbf1_{0<E\le b}q_a^{\mathrm{vac}}\) be the actual vacuum-only deletion numerator, including every spin and the signed vacuum remainder. Use the same reserve H and reference measures as in the cited note.

Here are explicit sufficient finite-parameter conditions for the theorem. For \(a\ge100\) and integer \(N\ge0\), set

\[
D_u=2N+131,\quad D_g=2N+134,\quad T=\frac{11a}{50},
\quad r=\pi\left(\sqrt{\frac6{25}}-\sqrt{\frac3{25}}\right),
\]

\[
A_u=2(D_u+1)173^{D_u},
\]

\[
\boxed{\epsilon_{N,a}:=
A_u\left[
\frac{T^2}{4}\exp\left(-\frac{243a^2}{2500}+12+\pi a\right)
+\frac{121}{81}e^{-ra}
\right]\le\frac12.}
\tag{3}
\]

Whenever (3) holds, there is a real signed ordinary Hilbert numerator \(q_a\), with only \(J=0,\pm1\) rows and vanishing outside the open shell above, satisfying

\[
\boxed{\langle\Psi_n,n_a+q_a\rangle=0
\quad(64\le n\le64+N),\qquad
\langle F(E),q_a\rangle=0}
\tag{4}
\]

for every energy-only test whose pairing is defined. Adding any scalar output r does not change the angular identities, since every \(\Psi_{n,0}\) is zero.

Define

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},\qquad
w_{\min}=4\pi\left(\frac{\sqrt{21}}{10}+\frac1{10}-M_\gamma\right)>\frac35,
\]

\[
P_u=\left(11+\frac{5D_u}{C}\right)^2,\qquad
\epsilon_0=(2^{20}66^6)^{-1}.
\]

One explicit finite cost bound is

\[
\boxed{
\|q_a/H_a\|_\infty\le
\frac{330000\,3^{10}}{\epsilon_0}
a^{11}b^2\,840^{D_g}
\left[b^2+2e^6T^2b^4P_u\,173^{D_u}\right]e^{-w_{\min}a}.}
\tag{5}
\]

The condition and conclusion concern the exact functions at that finite a; no individual-window asymptotic is used in (3)–(5).

## Exact Bessel module

For an arbitrary real coefficient vector, write

\[
v=\sum_{n=64}^{64+N}c_nv_{n,C},\qquad
u=v'',\qquad
g=v^{(4)}+6Ev^{(3)}+9v''.
\]

Then

\[
u''+6Eu'+9u=g,\qquad
\Psi_J[v]=J^2g+J^2(J^2-1)u''.
\tag{6}
\]

The last term in (6) explains why controlling g on the source interval alone does not control the actual all-spin source.

Set \(x=1-E/C\), \(c=\lambda/2\), and

\[
P_j(x)=x^{j/2}I_j(\lambda\sqrt x),\quad
Q_j(x)=x^{-j/2}I_j(\lambda\sqrt x),\quad
d_j=I_j(\lambda)-I_{j+1}(\lambda).
\]

With \(s=N+65\), extend \(c_n=0\) outside its original range and put \(b_j=(c_j-c_{j-1})/d_j\). Then

\[
v=\sum_{j=64}^{s}b_j(P_j-Q_{j+1}),\qquad
\sum_{j=64}^{s}b_jd_j=0.
\]

The exact derivative identities are

\[
\partial_x^kP_j=c^kP_{j-k},\qquad
\partial_x^kQ_j=c^kQ_{j+k}
\]

for the derivative orders used here. The Bessel recurrence expresses each \(P_j\) as \(U_jI_0+V_j\sqrt x I_1\), with polynomial degrees bounded by \(\lfloor j/2\rfloor\) and \(\lfloor(j-1)/2\rfloor\); both coefficients in the basis \(I_0,I_0S_\lambda\) contain a factor x for \(j\ge1\), where

\[
S_\lambda(x)=\frac{I_1(\lambda\sqrt x)}{\sqrt x I_0(\lambda\sqrt x)}
=\frac2\lambda\sum_{k\ge1}\frac1{x+j_{0,k}^2/\lambda^2}.
\]

These identities, and the positive interpolation determinant for this Stieltjes transform, are established in [physical-moment-cost.md](physical-moment-cost.md). Differentiation gives the following exact containing spaces:

| Function F | Clearing power L in \(x^LF/I_0=p+qS_\lambda\) | Degree of p | Degree of q | Cardinal degree D |
| --- | --- | --- | --- | --- |
| u | \(N+67\) | \(\lfloor(3N+197)/2\rfloor\) | \(\lceil(3N+197)/2\rceil\) | \(D_u=2N+131\) |
| g | \(N+69\) | \(\lfloor(3N+202)/2\rfloor\) | \(\lceil(3N+202)/2\rceil\) | \(D_g=2N+134\) |

For g, the exact x-coordinate expression is

\[
g=C^{-4}v_{xxxx}-6C^{-2}(1-x)v_{xxx}+9C^{-2}v_{xx}.
\]

The largest Q index is \(s+5\); divisibility by x allows the clearing power \(s+4\). For u, the largest Q index is \(s+3\), and the clearing power is \(s+2\). The degree bounds in the table follow by the same recurrence. Since both functions are entire in x, their cleared representatives have L zeros at zero. No zero at \(x=1\) is imposed on u or g. Subtracting these L independent confluent constraints from the polynomial-pair dimensions gives exactly D + 1 in the table.

These are containing spaces, not an assertion that their cardinal functions belong to the original physical span.

## Uniform interpolation bound

For \(F=u,g\), write \(h_F(x)=e^{-\lambda\sqrt x}F(C(1-x))\). Use

\[
X=[3/25,1],\quad J_0=[6/25,7/25],\quad I=[4/25,9/50].
\]

In this subsection, \(q_u=\lceil(3N+197)/2\rceil\) and \(q_g=\lceil(3N+202)/2\rceil\) are the integer degree bounds from the table; they are distinct from the polynomial q.

The positive confluent Stieltjes determinant gives the exact cardinal identity

\[
h_F(x)=\sum_j
\frac{A_\lambda(x)}{A_\lambda(\xi_j)}
R_j(x)\ell_j(x)h_F(\xi_j),
\qquad A_\lambda(x)=e^{-\lambda\sqrt x}I_0(\lambda\sqrt x),
\tag{7}
\]

where \(\ell_j\) is the ordinary polynomial cardinal function and \(R_j(x)\) is a positive average of
\(\prod_{k=1}^{q_F+1}(\xi_j-t_k)/(x-t_k)\), with \(t_k<0\). The clearing-power factors cancel exactly. The inherited Bessel ratio bound gives

\[
\frac{A_\lambda(x)}{A_\lambda(\xi)}
\le\max(1,\xi/x).
\]

For nodes in \(J_0\) and \(x\in X\), the total amplitude in (7) is at most \((7/3)^{q_u+2}\). Chebyshev extremal nodes on \(J_0\) have affine coordinate \(50x-13\in[-7,37]\); their cardinal sum is at most \(2(D_u+1)74^{D_u}\). Since \(q_u+2\le D_u\) and \(74(7/3)<173\), this proves

\[
\boxed{\|h_u\|_{\infty,X}\le
A_u\|h_u\|_{\infty,J_0}.}
\tag{8}
\]

For g use the smaller interval I, of length \(1/50\). If \(Z=\|h_g\|_{1,I}\), the set \(|h_g|\le100Z\) has measure at least \(1/100\). Its \(D_g+1\) ordered quantile nodes have separation at least \((j-i)/(100D_g)\). The largest numerator distance to \(x\in X\) is \(21/25\). Hence their cardinal sum is at most \((168e)^{D_g}\). The total amplitude in (7) is at most \((3/2)^{q_g+2}\le(3/2)^{D_g}\), so

\[
\boxed{\|h_g\|_{\infty,X}
\le100(252e)^{D_g}Z
\le100\,840^{D_g}Z=:Z_g.}
\tag{9}
\]

All these bounds hold for every coefficient vector, including arbitrarily close cancellation.

The source also requires \(u''\). Differentiate the unweighted identity underlying (7) twice. For \(x\in[3/5,1]\), the node distance is at least \(8/25\),
\(\partial_x^kI_0/I_0\le(c/\sqrt{3/5})^k\), and
\(|R_j^{(k)}|\le(q_u+1)^{\overline k}(5/3)^kR_j\), where the bar denotes a rising factorial. Differentiating the polynomial cardinal product gives the additional factor \((D_u)_{\underline k}(25/8)^k\), with a falling factorial. The product rule therefore bounds the second derivative by the square of

\[
c\sqrt{5/3}+\frac53(q_u+2)+\frac{25}{8}D_u.
\]

After converting E derivatives, this is at most \(P_u\). On this one-sided source interval, \(R_j\le1\), \(A_\lambda(x)/A_\lambda(\xi_j)\le1\), and the cardinal sum is at most \(74^{D_u}\). Consequently

\[
\boxed{\sup_{0\le E\le b}
e^{-\lambda\sqrt{1-E/C}}|u''(E)|
\le P_u\,74^{D_u}\|h_u\|_{\infty,J_0}.}
\tag{10}
\]

The looser factor \(173^{D_u}\) will be used in (5).

## Differential estimate and absorption

This step is independent of the Bessel representation. Suppose \(u\) is any \(C^2\) solution of (6) on \([2,T]\). Define

\[
P(E)=\pi a\sqrt{1-4E/a},\qquad
Z_*=\sup_{2\le E\le T}e^{-P(E)}|g(E)|.
\]

For \(a\ge100\), \(P\) decreases and \(|P'|<20\) on this interval. Then

\[
\boxed{
|u(E)|\le
(E/2)^2e^{-3(E^2-4)}|u(2)|
+(T/E)^2|u(T)|
+e^6T^2Z_*e^{P(E)}.}
\tag{11}
\]

To prove it, set \(z=e^{3E^2/2}u\). The equation becomes
\((-\partial_E^2+9E^2-6)z=-e^{3E^2/2}g\), whose Dirichlet operator is positive. Put

\[
S(E)=\frac32E^2-2\log E,\qquad w(E)=S'(E)=3E-\frac2E.
\]

Both \(e^S\) and \(e^{-S}\) are positive supersolutions on \(E\ge2\), because the corresponding operator factors are \(3-6/E^2\) and \(9-2/E^2\). The kernel

\[
K(E,s)=\frac{e^{-|S(E)-S(s)|}}{2w(s)}
\]

has derivative jump \(-1\) and nonnegative regular image under the Dirichlet operator. The maximum principle therefore bounds its Green function by K. The two supersolutions give precisely the boundary coefficients in (11).

On returning to u, the Green kernel is bounded by

\[
\begin{cases}
\dfrac{E^2}{4s^3}e^{-3(E^2-s^2)},&s\le E,\\[4pt]
\dfrac{s}{4E^2},&s\ge E.
\end{cases}
\]

For \(s\ge E\), the phase difference \(P(s)-P(E)\) is nonpositive. For \(s\le E\), writing \(d=E-s\) gives

\[
-3(E^2-s^2)+P(s)-P(E)
\le-3d^2+8d\le16/3.
\]

Integration bounds the forcing term by \(e^6T^2Z_*e^{P(E)}\), proving (11) with slack.

Now take the physical u, and let \(M=\|h_u\|_{\infty,J_0}\). The interval \(J_0\) corresponds to \(9a/50\le E\le19a/100\), while \(x(T)=3/25\) and \(x(2)\in X\). Equations (8)–(9) imply \(Z_*\le Z_g\), \(|u(2)|\le A_uMe^{P(2)}\), and \(|u(T)|\le A_uMe^{P(T)}\). Dividing (11) by \(e^{P(E)}\) on \(J_0\) gives

\[
M\le\epsilon_{N,a}M+e^6T^2Z_g.
\]

Here the left-boundary factor uses \(E\ge9a/50\), \(E\le T\), and \(P(2)-P(E)\le\pi a\). The right-boundary factor uses \(T/E\le11/9\) and \(P(E)-P(T)\ge ra\). Under (3), it follows that

\[
\boxed{M\le2e^6T^2Z_g.}
\tag{12}
\]

Combining (10) and (12) controls the missing fourth derivative by the shell norm of g, uniformly over every coefficient vector. In particular, this step does not replace an inverse estimate by a pointwise comparison between two different linear functionals.

## Actual source and reserve

The actual vacuum bound inherited by the physical moment theorem is

\[
|q_{a,J}^{\mathrm{vac}}(E)|\le1100aE e^{4\pi\sqrt{aE}},
\qquad
\sum_J\int_0^bE\,d\omega_J(E)\le3b^2.
\]

For physical integer spins, (6) gives
\(|\Psi_J[v]|\le E^2|g|+E^4|u''|\). Since

\[
4\pi\sqrt{aE}+P(E)
=4\pi aF_\gamma(E/a)
\le4\pi aM_\gamma\qquad(0\le E\le b),
\]

equations (9), (10), and (12) yield the exact estimate

\[
\boxed{
|\langle\Psi[v],n_a\rangle|
\le3300ab^2
\left[b^2+2e^6T^2b^4P_u\,173^{D_u}\right]
Z_g e^{4\pi M_\gamma a}.}
\tag{13}
\]

No source endpoint evaluation, denominator-one substitution, or individual-coefficient bound is used.

For the three-row energy-balanced output set

\[
W_a(E)=\min\left\{\frac{H_{a,0}(E)}E,
\frac{2H_{a,1}(E)}{\sqrt{E^2-1}}\right\}.
\]

On the shell \(41a/200<E<21a/100\), one has \(W_a=H_{a,0}/E\) for \(a\ge100\). Indeed
\(2\sqrt E-\sqrt{E+1}-\sqrt{E-1}\le[4(E-1)^{3/2}]^{-1}\), so the exponent loss in \(H_{a,1}/H_{a,0}\) is less than \(5/19<1/3\). Thus that ratio is greater than \(1/2\), and the second branch in W exceeds the first.

In x coordinates the shell denominator is therefore

\[
\mathcal D_a(g)=\int_{41a/200}^{21a/100}W_a(E)|g(E)|\,dE
=\int_I\frac{H_{a,0}(C(1-x))}{1-x}
e^{\lambda\sqrt x}|h_g(x)|\,dx.
\]

Since \(F_\gamma\) decreases for \(E/a>1/5\),

\[
\boxed{\mathcal D_a(g)\ge
\frac{\epsilon_0}{3^{10}a^{10}}
e^{4\pi F_\gamma(21/100)a}Z.}
\tag{14}
\]

Insert (9) into (13) and divide by (14). The resulting uniform functional bound is exactly (5).

## Exact matching and growth rate

On the finite-dimensional image \(g=\Psi_1[v]\), define the linear functional
\(\mathcal B_a(g)=-\langle\Psi[v],n_a\rangle\). It is well defined under (3): if g vanishes on the shell, then (9), (12), and analytic continuation give \(u=0\), so every \(\Psi_J[v]\) vanishes as well. Its norm with denominator \(\mathcal D_a(g)\) is bounded by (5).

Real Hahn–Banach extension in \(L^1(W_a\,dE)\), followed by its \(L^\infty\) duality, gives a real function h supported on the shell such that

\[
\int g(E)h(E)W_a(E)\,dE=\mathcal B_a(g)
\]

for every physical combination, with \(\|h\|_\infty\) at most (5). Put \(m=hW_a\), and define

\[
q_0=-Em,\qquad q_{\pm1}=\frac12\sqrt{E^2-1}\,m.
\]

Their energy pushforward is exactly zero, their angular pairing equals \(\int g m\,dE\), and their relative reserve norm is at most \(\|h\|_\infty\). This proves (4)–(5). The support is strictly inside \(\Omega_C\setminus\Omega_B\): the spin-one inner boundary is \(B+1/(4B)\), below \(41a/200\) already when \(a^2>250\).

More generally, if \(N(a)=\lfloor\theta a\rfloor\), (3) eventually holds whenever \(2\theta\log173<r\). All other factors in (5) are polynomial in a, so

\[
\boxed{
\limsup_{a\to\infty}\frac1a\log\|q_a/H_a\|_\infty
\le2\theta\log(173\cdot840)-w_{\min}.}
\tag{15}
\]

For \(\theta=1/50\), absorption follows from \(r>2/5\) and
\(2\theta\log173<6/25\). Also
\(173\cdot840=145320<160000<e^{12}\); the last inequality follows from \(e^3>20\), using its positive Taylor series through degree eight. Since \(w_{\min}>3/5\), the right side of (15) is strictly less than \(12/25-3/5=-3/25\), proving (1).

For clarity, \(r>2/5\) follows from
\(\sqrt6>61/25\), \(\sqrt3<7/4\), and \(\pi>3\). No numerical scan enters the slope choice.

## Interpretation and review

There is no exact finite-family rank obstruction in the physical spin-one image. Independently of condition (3), let m be the largest nonzero window order in a finite combination. For each fixed a and finite family, its analytic continuation as \(x\to+\infty\) satisfies

\[
v(x)\sim-\frac{c_m}{d_{m+1}\sqrt{2\pi\lambda}}\,
x^{m/2+1/4}e^{\lambda\sqrt x},
\qquad
g(x)\sim\frac{3\lambda^3}{4C^2}x^{-1/2}v(x)\ne0.
\]

This proves injectivity. It is not the quantitative estimate used for the growth result; the latter comes from the module bounds and the absorbed differential equation.

Combining q with the actual-source scalar Riesz profile preserves its already matched thermal moments and simultaneously cancels the angular family above. That finite collection of constraints does not exhaust full S/T modularity, the threshold condition, or the compact energy. Other angular functionals can remain invisible to the three supported spin rows. The present result is therefore a controlled moment subproblem, including in the presence of a separate fixed-spin energy obstruction.

The exact module, interpolation degrees, interval constants, shaped support, and the Green comparison were derived independently and cross-checked before assembly. An additional independent full review passed the assembled argument, including both absorption factors, the integer-spin source bound, the finite cost constant, the real Hahn–Banach step, and the growing-order quantifiers. The degree notation and the distinction between an open zero-extension domain and its closed topological support were clarified during review. No frozen note, numerical matrix, or other research unit was modified.
