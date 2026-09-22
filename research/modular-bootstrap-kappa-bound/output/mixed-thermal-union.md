# Mixed thermal and angular moment cost

Date: 2026-09-23. The earlier thermal family through order \(32+\lfloor a/16\rfloor\) can be retained together with the quadratically growing angular family. A single jointly chosen shell output matches the actual all-spin source on their entire union with a relative-cost exponent strictly below \(-3/80\). The proof treats arbitrary cancellations in the union. It uses the full scalar restriction, including its high angular-derivative components, and does not identify that restriction with the original thermal span.

## Statement

Use the benchmark \(\kappa=1/10,\ \beta=1/5,\ \gamma=1/4\), the actual vacuum-only deletion numerator \(n_a\), and the reserve \(H_a\) from [two-variable-moment.md](two-variable-moment.md). Let \(a\ge100\), and let T, N and K be nonnegative integers with \(K\le a/50\). Put

\[
\nu_0=64+4K,\qquad
\mathcal T_{a,T}=\operatorname{span}\{v_{n,C}:32\le n\le32+T\},
\]

\[
\mathcal A_{a,N,K}=\operatorname{span}
\{\mathsf D_J^k v_{n,C}:0\le k\le K,
\ \nu_0\le n\le\nu_0+N\},
\qquad
\mathcal U_{a,T,N,K}=\mathcal T_{a,T}+\mathcal A_{a,N,K}.
\tag{1}
\]

Here \(C=a/4\) and \(\mathsf D_J=1/4-E\partial_E+(J^2-E^2)\partial_E^2\). Every member of the union is a genuine function-valued modular null row: the old thermal rows are undifferentiated, and the growing angular rows use the regular starting order from the two-variable theorem.

Define

\[
L_a=N+65+6K,\qquad L_s=\max\{T+33,L_a\},
\qquad D_s=2L_s,\quad D_a=2L_a+1.
\tag{2}
\]

The subscript s denotes the full scalar restriction, and the subscript a denotes the angular difference; neither denotes a partial estimate on individual windows. Let

\[
w_s=4\pi\left[\frac{\sqrt{21}}{10}+\frac1{10}-M_\gamma\right]>\frac35,
\]

\[
w_a=4\pi\left[\frac1{10}+
\frac12\left(\sqrt{\frac9{40}}+\sqrt{\frac{37}{200}}\right)
-M_\gamma\right]>\frac12,
\qquad M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}.
\tag{3}
\]

Set

\[
A_s=\frac{165000\,3^{10}}{\epsilon_0}
 a^{13}D_s^4\,82^{D_s}e^{-w_sa},
\]

\[
A_a=\frac{330000\,3^{10}}{\epsilon_0}
 a^{13}D_a^4\,166^{D_a}(12e)^{2K}e^{-w_aa}.
\tag{4}
\]

There exists a real signed output r, supported on a scalar patch \(E/a\in(1/5,21/100)\) and finitely many nonzero integer-spin patches

\[
0<|J|\le a/50,\qquad E/a\in(41/200,21/100),
\tag{5}
\]

such that

\[
\boxed{\langle f,n_a+r\rangle=0
\quad\text{for every }f\in\mathcal U_{a,T,N,K},
\qquad \|r/H_a\|_\infty\le A_s+4K A_a.}
\tag{6}
\]

The output vanishes at the energy endpoints; its topological support may contain the corresponding closed endpoints, and the induced measure has no endpoint atoms. The support of its nonzero values lies in \(\Omega_C\setminus\Omega_B\).

In particular, the simultaneous choices

\[
\boxed{T=\lfloor a/16\rfloor,\qquad
N=K=\lfloor a/256\rfloor}
\tag{7}
\]

preserve the entire earlier thermal family and give

\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|r/H_a\|_\infty
<-\frac3{80}.}
\tag{8}
\]

Under (7), for all sufficiently large a, this union has \((T+1)+K(N+1)\) independent moment constraints. Its leading dimension remains quadratic in a. The conclusion concerns exact actual-source moment matching and relative reserve cost; it leaves the full Schur energy and true threshold equation unresolved.

## Scalar restriction and exact clearing index

Take an arbitrary \(f\in\mathcal U_{a,T,N,K}\), and define

\[
f_0(E)=f(E,0),\qquad g(E,J)=f(E,J)-f_0(E).
\tag{9}
\]

The energy-only thermal component cancels in g, so g has only the module complexity of the angular rectangle. However, \(f_0\) includes every \(\mathsf D_0^k v_{n,C}\) occurring in f. These derivatives must be included in its degree count. The two auxiliary functions \(f_0\) and g need not themselves be modular null rows. The interpolation and source estimates below require algebraic module properties, not their nullness.

Use \(x=1-E/C\), \(\lambda=4\pi C\), \(c=\lambda/2\), and

\[
F_0=I_0(\lambda\sqrt x),\qquad
F_1=I_1(\lambda\sqrt x)/\sqrt x,\qquad
S_\lambda=F_1/F_0.
\]

The old thermal part has a polynomial-pair representation with clearing exponent \(T+33\). The complete scalar restriction of the angular rectangle has clearing exponent \(L_a=N+65+6K\), by the exact differential module in the two-variable theorem. Multiplying either numerator pair by \(x^{L_s-L}\), for its original clearing exponent L, preserves the balanced bounds because

\[
\lfloor3L/2\rfloor+(L_s-L)\le\lfloor3L_s/2\rfloor,
\quad
\lceil3L/2\rceil+(L_s-L)\le\lceil3L_s/2\rceil.
\]

Thus

\[
\boxed{\frac{x^{L_s}f_0(x)}{F_0(x)}=p(x)+q(x)S_\lambda(x),
\quad \deg p\le\lfloor3L_s/2\rfloor,
\quad \deg q\le\lceil3L_s/2\rceil.}
\tag{10}
\]

This is also the minimal common clearing power for the scalar family in this rational Bessel basis, not merely the exponent inherited from the old thermal part. Here is an exact check of minimality. Write

\[
P_m=U_mF_0+xV_mF_1,\qquad V_1=1,
\qquad V_{m+1}=xV_{m-1}-(m/c)V_m.
\]

Consequently

\[
V_m(0)=(-1)^{m-1}(m-1)!c^{-(m-1)}\ne0\qquad(m\ge1).
\tag{11}
\]

The last transformed term \(Q_{n+2}=x^{-(n+2)}P_{n+2}\) in \(v_n\) therefore gives its rational \(F_1\) coefficient a pole of exact order \(n+1\) at x=0. No other term in that window has this pole order. Its coefficient is \(V_{n+2}(0)/d_{n+1}\ne0\).

If \(f=x^{-\ell}(pF_0+qF_1)\) with \(q(0)\ne0\), the scalar differential update from the two-variable theorem yields, after increasing the clearing power to \(\ell+2\),

\[
q_{\rm new}(0)=-(\ell+1)(\ell+2)q(0)\ne0.
\tag{12}
\]

Indeed the \(x^2/4\) and \(x(1-x)\mathcal M_\ell\) terms vanish at zero, while the scalar second-derivative coefficient is \(-(1-x)^2\). Thus the rational coefficient of \(\mathsf D_0^kv_n\) has exact pole order \(n+1+2k\). The Stieltjes function \(S_\lambda\) has infinitely many distinct poles and is not rational, so its representation with rational coefficients in the basis \((1,S_\lambda)\) is unique. One cannot remove this pole by choosing a different rational coefficient pair. Taking the maximum over the old thermal and new angular generators gives precisely (2). Their interior analytic continuations are entire in x: this rational coefficient pole is canceled between the two Bessel basis functions. The global physical windows retain their cutoff and are not asserted to be entire across it.

Every term of \(f_0\) vanishes at E=0. For the differentiated terms this follows from

\[
(\mathsf D_0^k v_n)(0)=4^{-k}v_n(0)=0.
\tag{13}
\]

Hence the Markov representative in (10) has an \(L_s\)-fold zero at x=0 and a zero at x=1. Both are exact. It is this second condition that gives scalar interpolation degree \(D_s=2L_s\), even though \(f_0\) need not be Hankel odd.

## Scalar functional bound

Let \(\mathcal L_a(u)=-\langle u,n_a\rangle\) for any of the auxiliary row functions used below. The actual source integral is meaningful because these functions are analytic on the compact source region and the inherited absolute vacuum estimate contains the factor E at the scalar origin.

Define the wide scalar denominator

\[
\mathcal D_s(f_0)=\int_{a/5}^{21a/100}
 |f_0(E)|H_{a,0}(E)\,\frac{dE}{E}.
\tag{14}
\]

The proof of [physical-moment-cost.md](physical-moment-cost.md) applies to the entire constrained Markov space described in (10) and (13). Its cardinal bound uses only the balanced degrees, the prescribed zeros and the positive Stieltjes representation. It does not require membership in the original thermal-window span. The wide scalar interval corresponds to \(x\in[4/25,1/5]\), and gives

\[
\|e^{-\lambda\sqrt x}f_0(x)\|_{L^\infty[3/5,1]}
\le5000D_s^4\,82^{D_s}
\|e^{-\lambda\sqrt x}f_0(x)\|_{L^1[4/25,1/5]}.
\]

Combining this with the actual all-spin source bound and the scalar reserve lower bound gives

\[
\boxed{|\mathcal L_a(f_0)|\le A_s\mathcal D_s(f_0).}
\tag{15}
\]

The functional on the left is the full all-spin source evaluated against the energy-only row \(f_0\); it is not restricted to the scalar part of the source.

## Angular difference bound

For \(K\ge1\), use the same integer nodes as in the two-variable theorem,

\[
\Delta_J=\left\lfloor\frac{a}{50K}\right\rfloor,
\qquad j_r=(r-K)\Delta_J\quad(0\le r\le2K).
\tag{16}
\]

The zero node is \(j_K=0\). When K=0, all union rows are independent of J, so g is identically zero and the subsequent angular contribution is absent.

At each fixed J, g has the balanced energy module with clearing power \(L_a\); subtraction of \(f_0\) cancels all old thermal contributions before this claim is made. Its degree in J is at most \(2K\), and \(g(E,0)=0\). The algebraic tensor proof of the two-variable theorem therefore applies to g, although g need not belong to the original null rectangle. With

\[
\mathcal D_a(g)=\sum_{r=0}^{2K}
\int_{41a/200}^{21a/100}
 |g(E,j_r)|H_{a,j_r}(E)\,d\omega_{j_r}(E),
\]

it gives

\[
\boxed{|\mathcal L_a(g)|\le A_a\mathcal D_a(g).}
\tag{17}
\]

The scalar node contributes zero to \(\mathcal D_a(g)\). This estimate includes arbitrary cancellation among all the new angular orders, and retains the actual distributed source.

## Comparison with the physical union denominator

The appropriate denominator is built from f itself, rather than the two auxiliary functions separately. Put

\[
\mathcal D_p(f)=\sum_{\substack{0\le r\le2K\\r\ne K}}
\int_{41a/200}^{21a/100}
 |f(E,j_r)|H_{a,j_r}(E)\,d\omega_{j_r}(E),
\]

\[
\mathcal D_{\rm mix}(f)=\mathcal D_s(f_0)+\mathcal D_p(f).
\tag{18}
\]

The scalar patch is counted once, and only nonzero spin patches occur in \(\mathcal D_p\). On a narrow spinning patch, concavity of the square root implies

\[
H_{a,J}(E)\le H_{a,0}(E).
\]

Moreover \(|J|/E\le4/41\), so

\[
\frac{d\omega_J}{d\omega_0}
=\frac{E}{\sqrt{E^2-J^2}}
\le\frac{41}{\sqrt{1665}}<2.
\tag{19}
\]

The narrow energy interval lies inside the wide scalar interval. Applying the triangle inequality to \(g(E,j_r)=f(E,j_r)-f_0(E)\), and then summing over the \(2K\) nonzero nodes, proves

\[
\boxed{\mathcal D_a(g)
\le\mathcal D_p(f)+4K\mathcal D_s(f_0).}
\tag{20}
\]

This is the step that protects the estimate against cancellation between old and new families. It bounds their decomposition using the measured values of the complete f on the actual mixed reserve, without bounding any coefficient in a chosen basis.

For \(K\ge1\), equations (15), (17) and (20) imply

\[
\begin{aligned}
|\mathcal L_a(f)|
&\le(A_s+4K A_a)\mathcal D_s(f_0)+A_a\mathcal D_p(f)\\
&\le(A_s+4K A_a)\mathcal D_{\rm mix}(f).
\end{aligned}
\tag{21}
\]

For K=0, g and \(\mathcal D_p\) are zero and (21) follows directly from (15). Thus the same bound holds for all stated parameters.

## Joint exact matching

If a union function restricts to zero on the mixed shell, (21) forces its actual source functional to vanish. Hence \(\mathcal L_a\) is a bounded linear functional on the shell restriction of the finite-dimensional union, even without separately invoking independence. Extend it by Hahn–Banach in the finite sum of weighted \(L^1\) spaces whose norm is \(\mathcal D_{\rm mix}\), then use \((L^1)^*=L^\infty\). The resulting real density \(r/H_a\) has norm at most \(A_s+4K A_a\) and satisfies all equations in (6) simultaneously.

The scalar patch lies outside \(\Omega_B\) for \(E>B\). The narrow spinning patches lie strictly between the shaped cutoffs by the two-variable geometry estimate. Both are inside \(\Omega_C\). Endpoint and exceptional null-set values can be set to zero while keeping every moment and a pointwise reserve bound. This proves the stated support claim. Averaging the output under \(J\mapsto-J\) preserves its bound and every tested moment, so an even output may be chosen.

For the slope choice (7), write \(m=\lfloor a/256\rfloor\). Then \(T\ge16m\), while

\[
L_a=65+7m,\qquad T+33\ge33+16m.
\]

If \(a\ge1024\), then \(m\ge4\), so

\[
\boxed{L_s=T+33.}
\tag{22}
\]

At these scales the new undifferentiated orders are also already within the old thermal interval: their largest order is \(64+5m\le32+T\). The independence proof from the two-variable theorem, applied successively to the highest powers of J, shows that the added k-positive generators contribute exactly \(K(N+1)\) independent constraints. The old \(T+1\) thermal windows are independent. This proves the dimension statement.

Finally, the polynomial prefactors and the extra factor \(4K\) have zero logarithmic rate. Equations (4), (7) and (22) give

\[
\limsup a^{-1}\log\|r/H_a\|_\infty
\le\max\left\{
\frac{\log82}{8}-w_s,
\frac{14\log166+2\log(12e)}{256}-w_a
\right\}.
\tag{23}
\]

The inherited strict estimates \(\log82<9/2\), \(w_s>3/5\), \(\log166<6\), \(\log(12e)<4\), and \(w_a>1/2\) make the first rate less than \(-3/80\) and the second less than \(-9/64\). Thus their maximum is strictly less than \(-3/80\), proving (8).

## Scope and verification

The mixed output is chosen jointly for the full union. The proof retains every earlier thermal moment while adding a quadratically growing number of angular constraints at the same certified decay-rate threshold. It needs no wider spinning patch or smaller angular slope than the two-variable theorem.

The crucial distinctions are exact: the whole union consists of null rows, but its scalar restriction and scalar-subtracted difference need not; the scalar clearing index includes the derivative components; and the cost bound is measured against the actual f rather than an independently bounded decomposition. Full energy and threshold control remain additional requirements.

The complete [independent review](../work/mixed-thermal-union-review.md) records two full audits, the exact scalar clearing-pole calculation, the physical-measure comparison and five reproducible finite rational checks. Both audits passed after clarifying the interior analytic continuation and the overlap count.
