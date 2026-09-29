# Covariant filter for the paired cusp identity

Date: 2026-09-29. This note concerns only the local filter class defined below. It does not exclude general angular functionals, higher derivative order, or evaluations away from the reciprocal fixed point.

## Identity and covariance

Use the variables of [the spectral problem](../../../input/problem.md): \(a=(c-1)/12\), \(x=h-a/2\ge0\), \(y=\bar h-a/2\ge0\), \(E=x+y\), and \(J=x-y\in\mathbb Z\). Write

\[
U=\pi^2/u,\qquad V=\pi^2/v,\qquad r=\frac\pi{\sqrt{uv}},
\qquad (Tf)(u,v)=r f(U,V).
\]

Then \(T^2=1\). The primary coefficient in the unfiltered odd-spin crossing identity is

\[
A_0(x,y;u,v)
=\mathbf1_{J\text{ odd}}e^{-ux-vy}
-r e^{-4Ux-4Vy}+\frac r2(-1)^Je^{-Ux-Vy}.
\]

Pairing the two reciprocal temperature evaluations cancels spin parity exactly:

\[
\begin{aligned}
B=(1+T)A_0
={}&\frac12e^{-ux-vy}-e^{-4ux-4vy}\\
&+r\left(\frac12e^{-Ux-Vy}-e^{-4Ux-4Vy}\right).
\end{aligned}
\tag{1}
\]

In fact the resulting equation is already a linear combination of thermal \(S\) crossing. With

\[
V_0(u,v)=e^{a(u+v)/2}(1-e^{-u})(1-e^{-v}),
\]

its vacuum side is

\[
K=(1+T)\left[V_0(4u,4v)-\frac12V_0(u,v)\right],
\qquad \sum_\alpha d_\alpha B(x_\alpha,y_\alpha)=K.
\tag{2}
\]

Thus the cancellation itself retains no extra integer-spin constraint beyond what was used to form the original identity.

The covariant logarithmic derivatives

\[
X=u\partial_u+\frac14,\qquad Y=v\partial_v+\frac14
\]

satisfy \(XT=-TX\) and \(YT=-TY\). Consequently every constant-coefficient polynomial \(L(X,Y)\) containing only monomials of even total degree commutes with \(T\), and

\[
L A_0+T L A_0=L B
\tag{3}
\]

preserves parity cancellation. For an arbitrary differential operator the appropriately matched expression is \(L A_0+T(TLT)A_0=L B\). Multiplication of functions by \((uv)^{1/4}\) conjugates \(T\) to plain inversion and \(X,Y\) to logarithmic derivatives. These are logarithmic covariant derivatives, not the physical spin derivative \(\partial_u-\partial_v\).

## Quadratic obstruction

**Proposition.** Let \(a\ge1\). Apply an arbitrary real polynomial \(L(X,Y)\) of total degree at most two that commutes with \(T\), and evaluate at \(u=v=\pi\). Its coefficients may depend arbitrarily on \(a\). If the resulting primary coefficient is nonnegative for every \(x,y\ge0\), \(x-y\in\mathbb Z\), \(x+y\ge g\), with \(g\le4a\), then the resulting vacuum side cannot be negative.

In particular this quadratic class cannot prove any universal gap bound \(E_1\le\kappa a+o(a)\) with \(\kappa<4\) by the negative-vacuum/nonnegative-primary sign mechanism. The currently established universal bound is much stronger; this filter class does not improve it.

**Proof.** The original primary domain and the vacuum are symmetric under \(x\leftrightarrow y\). Averaging \(L\) with its image under \(X\leftrightarrow Y\) preserves primary nonnegativity and vacuum negativity, if present. Every resulting quadratic operator has the form

\[
L=c+d\mathcal D^2+s\mathcal S^2,
\qquad \mathcal D=X+Y,\quad\mathcal S=X-Y.
\tag{4}
\]

At the reciprocal fixed point,

\[
B(E)=e^{-\pi E}-2e^{-4\pi E},
\qquad K=2V_{4\pi}-V_\pi,
\qquad V_\beta=e^{\beta a}(1-e^{-\beta})^2.
\tag{5}
\]

Since \(L\) commutes with \(T\), applying it first and then evaluating (1) gives the difference of its two direct exponential contributions. On an exponential at equal temperature \(\beta\),

\[
\mathcal D^2\longmapsto (\beta E)^2-2\beta E+\frac14,
\qquad
\mathcal S^2\longmapsto (\beta J)^2-\beta E.
\tag{6}
\]

The scalar tail \(J=0,E\to\infty\) forces \(d\ge0\). The boundary tail \(J=E=N\in\mathbb Z_{>0}\), \(N\to\infty\), forces \(d+s\ge0\). Both tails are permitted by boundary-inclusive purity, and the slower \(e^{-\pi E}\) factor determines their leading signs. If \(d=0\), these inequalities give \(s\ge0\), while the scalar tail with multiplier \(c-s\pi E\) forces \(s=0\). It then forces \(c\ge0\), and \(LK=cK\ge0\) since \(V_{4\pi}>V_\pi>0\). Thus a negative vacuum requires \(d>0\).

Divide the filter by \(d\). Write

\[
s=-1+\eta,\qquad \eta\ge0,\qquad w=c+\frac14.
\]

For a scalar primary, (6) becomes

\[
p(z)=z^2-(1+\eta)z+w,\qquad z=\beta E.
\tag{7}
\]

For the complete vacuum define

\[
\begin{aligned}
b_\beta&=\frac{2\beta}{e^\beta-1},\\
C_\beta&=b_\beta-\frac{2\beta^2e^\beta}{(e^\beta-1)^2},\\
m_\beta&=\beta a+b_\beta,\qquad
n_\beta=\beta a+C_\beta.
\end{aligned}
\]

Differentiating before setting the two temperatures equal gives

\[
\frac{\mathcal D^2V_0}{V_0}
=\left(m_\beta+\frac12\right)^2+n_\beta,
\qquad
\frac{\mathcal S^2V_0}{V_0}=n_\beta.
\]

The same expressions hold for \(V_0(4u,4v)\) with \(\beta=4\pi\); the constant shifts in the covariant derivatives are unchanged. Hence

\[
\frac{LV_\beta}{V_\beta}
=w+m_\beta^2+m_\beta+\eta n_\beta.
\tag{8}
\]

Define

\[
\begin{aligned}
H_0&=\frac{2V_{4\pi}(m_{4\pi}^2+m_{4\pi})-V_\pi(m_\pi^2+m_\pi)}{2V_{4\pi}-V_\pi},\\
H_1&=\frac{2V_{4\pi}n_{4\pi}-V_\pi n_\pi}{2V_{4\pi}-V_\pi}.
\end{aligned}
\]

Equation (8) shows that vacuum negativity is exactly

\[
w<-H_0-\eta H_1.
\tag{9}
\]

Set \(z=4\pi a\), corresponding to the allowed scalar primary \(E=4a,J=0\). The elementary bounds \(0<b_\beta<2\) and \(-2<C_\beta<2\) follow from \(e^\beta-1>\beta\) and \(2\sinh(\beta/2)>\beta\). For \(a\ge1\), they imply

\[
m_{4\pi}>m_\pi>0,\qquad m_{4\pi}>z,
\qquad n_{4\pi}>n_\pi,\qquad n_{4\pi}>0.
\]

Indeed the differences are bounded below respectively by \(3\pi a-2\) and \(3\pi a-4\), and \(n_{4\pi}>4\pi a-2\). A weighted difference with weights \(2V_{4\pi},-V_\pi\) is strictly greater than the larger entry when its denominator is positive. Consequently

\[
H_0>z^2+z,\qquad H_1>0.
\tag{10}
\]

Divide the filtered scalar primary coefficient by \(M_0=e^{-z}-2e^{-4z}>0\). Equations (5) and (7) give

\[
\frac{LB(4a,0)}{M_0}=w+g(z)-\eta q(z),
\]

where the notation on the left denotes energy and spin, and

\[
\begin{aligned}
g(z)&=z^2-z-\frac{2e^{-3z}}{1-2e^{-3z}}(15z^2-3z),\\
q(z)&=z-\frac{6ze^{-3z}}{1-2e^{-3z}}.
\end{aligned}
\tag{11}
\]

Since \(z\ge4\pi\), one has \(g(z)<z^2-z\) and \(q(z)>0\). Combining (9)–(11) yields

\[
\frac{LB(4a,0)}{M_0}
<g(z)-H_0-\eta\bigl(q(z)+H_1\bigr)<-2z<0.
\]

This contradicts primary nonnegativity because the scalar point \(x=y=2a\) lies in the asserted domain whenever \(g\le4a\). This proves the proposition.

## Attained asymptotic slope

The slope four is attained within this filter class, so the obstruction does not merely reflect an absence of useful coefficients. Put

\[
\lambda=\frac{(\mathcal D^2K)(\pi,\pi)}{K(\pi,\pi)}+1,
\qquad L=\mathcal D^2-\lambda.
\]

Then \(LK=-K<0\). The inequalities used above show \(\lambda>1/4\) for \(a\ge1\), and the exact vacuum formula gives

\[
\lambda=16\pi^2a^2+O(a),\qquad a\longrightarrow\infty.
\]

Let \(R=1+\sqrt{\lambda+3/4}>2\) and \(P(z)=z^2-2z+1/4-\lambda=(z-R)(z+R-2)\). If \(z\ge R+1\), then \(P(z)\ge z\) and \(P(4z)\le16z^2\). Therefore the primary coefficient obeys

\[
LB(E)\ge e^{-z}\left[z-32z^2e^{-3z}\right]>0,
\qquad z=\pi E\ge R+1,
\]

because \(32ze^{-3z}<1\) for \(z\ge2\). The crossing equation consequently implies an actual upper bound

\[
E_1<\frac{R+1}{\pi}=4a+O(1).
\]

This argument is much weaker than the established universal bound and adds no restriction on the current optimal interval. Together with the proposition it identifies the optimal asymptotic threshold of this particular local quadratic class as four.

## Scope

The proof is exact for every \(a\ge1\), covers degenerate leading coefficients and arbitrary dependence of the coefficients on \(a\), and uses the full complete vacuum including null descendants. It requires only a local \(T\)-even quadratic functional at \(u=v=\pi\). It makes no claim about higher derivative degree, other evaluation points, nonlocal signed combinations, or a proof that controls the summed remainder without imposing pointwise primary positivity. The scalar witness has integer spin zero, so integrality does not remove the obstruction.

Symbolic checks using `uv run --with sympy python` passed for both primary symbols in (6), both complete-vacuum derivative ratios in (8), and the normalized scalar expression (11). The inequalities in the proof are analytic and do not depend on those checks.

These symbolic checks are also included in the persisted [verification script](verify.py), with its successful [saved output](verification.json).

The independent `quadratic_check` subagent read this complete note and separately verified the symbols with SymPy. Its review passed the covariance normalization, left/right symmetrization, both tail constraints, the \(d=0\) case, complete-vacuum differentiation, uniform scalar witness, and attained-slope argument. In particular it independently checked \(\lambda=H_0+H_1+5/4>1/4\) and \(P(z)-z>0\) for \(z\ge R+1\). No mathematical objection remained after review on 2026-09-29.
