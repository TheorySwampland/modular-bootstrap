# A signed scalar residual for the ordinary weighted optimizer

Date: 2026-09-23. This note proves a source-sized lower bound for one fixed thermal residual of the attained **ordinary scalar** optimizer at degree \(\lfloor0.72a\rfloor\). The extrapolation estimate is uniform over arbitrary shell interpolation nodes, including clustering and endpoint approach.

It does not apply to the augmented scalar optimizer with a square-root equation, to the sum over all spin rows, or to the first omitted window after thermal corrections. Those remain open for the current ordinary-plus-\(g_C\) construction. No inverse-energy or feasibility conclusion for that construction is inferred.

## Statement

Set
\[
\kappa=\frac1{10},\quad \alpha=\frac{2001}{10000},\quad
v_+=\frac{2499}{10000},\quad b=\kappa a,\quad l=\alpha a,\quad
u=v_+a,\quad C=\frac a4,\quad L=\lfloor18a/25\rfloor,\quad N=L+1.
\tag{1}
\]
Let \(v_a=v_{32,C}\), and define the actual scalar source functional
\[
\Lambda_a(h)=\int_0^b h(F)q^{\rm vac}_{a,0}(F)\,\frac{dF}{F}.
\]
Let \(r_a^{\rm ord}\) be the attained reserve-weighted optimizer for ordinary scalar polynomials of degree at most \(L\), without the square-root constraint. Put
\[
d_a^{\rm ord}=\int_l^u v_a r_a^{\rm ord}\,\frac{dE}{E}
-\Lambda_a(v_a).
\tag{2}
\]
Then, for all sufficiently large \(a\),
\[
\boxed{
d_a^{\rm ord}\le-[1-O(a^{-1})]\Lambda_a(v_a)<0,\qquad
\liminf a^{-1}\log|d_a^{\rm ord}|\ge S,
}
\quad
S=\frac{4\pi}{\sqrt{10}}+\pi\left(\sqrt{\frac35}-1\right)>\pi.
\tag{3}
\]
The onset is not evaluated. This is a lower bound, not equality of the residual's exponential rate. The source remains the actual signed vacuum source.

## Derivative normalization

All source and scalar-shell energies lie below \(C\). The entire expression from [thermal projection lift](../output/spin-shell-thermal-lift.md), (7)–(13), agrees with the physical window:
\[
v_a(E)=\frac{P_{32}(X)-Q_{33}(X)}{d_{32}}
-\frac{P_{33}(X)-Q_{34}(X)}{d_{33}},\quad X=1-\frac{4E}{a},
\]
\[
P_j(X)=X^{j/2}I_j(\pi a\sqrt X),\quad
Q_j(X)=X^{-j/2}I_j(\pi a\sqrt X),\quad
d_j=I_j(\pi a)-I_{j+1}(\pi a).
\tag{4}
\]
Power series resolve apparent singularities. For \(N>33\),
\[
S_N(E):=(-1)^Nv_a^{(N)}(E)
=(2\pi)^N\left[
\frac{Q_{N-32}-Q_{N+33}}{d_{32}}
-\frac{Q_{N-33}-Q_{N+34}}{d_{33}}
\right](X).
\tag{5}
\]
Allow any integer \(N\) with \(71/100\le\theta:=N/a\le73/100\); (1) is included for \(a\ge100\). Define
\[
D_\theta(X)=\sqrt{\theta^2+\pi^2X},\quad
q_\theta(X)=\frac{\pi}{\theta+D_\theta(X)},\quad
F_\theta(X)=D_\theta(X)+\theta\log q_\theta(X),
\]
\[
\mathcal A(q)=\frac{q^{-32}-q^{33}}{65}
-\frac{q^{-33}-q^{34}}{67}
=\frac{q^{-33}}{4355}(65q^{67}-67q^{66}+67q-65).
\tag{6}
\]
The uniform expansion [DLMF 10.41.3 and 10.41.7](https://dlmf.nist.gov/10.41#ii), checked on 2026-09-23, and the fixed-order normalizer expansion give
\[
\boxed{
S_N(ax)=(2\pi)^N\frac{2\pi^{3/2}a}{\sqrt{D_\theta(1-4x)}}
e^{a[F_\theta(1-4x)-\pi]}
[\mathcal A(q_\theta(1-4x))+O(a^{-1})].
}
\tag{7}
\]
The bracket error is additive and uniform on \(0\le x\le v_+\), \(71/100\le\theta\le73/100\). Here \(1-4v_+=1/2500>0\). Absolute bounds remain valid at zeros of \(\mathcal A\); relative errors are used only near a saddle with positive amplitude.

For \(G(q)=4355q^{33}\mathcal A(q)\),
\[
G(1)=G'(1)=0,\qquad G''(q)=287430q^{64}(q-1).
\]
Thus \(\mathcal A(q)\) has the sign of \(q-1\). Its turning point is \(x=\theta/(2\pi)\), by \((1-4x)q^2+(2\theta/\pi)q=1\). It lies between source and shell. On the shell \(q>1\) uniformly, and consequently
\[
S_N(E)>0\qquad(l\le E\le u)
\tag{8}
\]
eventually and uniformly in \(N\). A same-sign high derivative across the whole source-to-shell interval would be false.

The fixed-order expansion is, uniformly for \(9/100\le f\le1/10\),
\[
v_a(af)=2\pi a(1-4f)^{-1/4}
\mathcal A((1-4f)^{-1/2})e^{aV(f)}[1+O(a^{-1})],
\quad V(f)=\pi(\sqrt{1-4f}-1).
\tag{9}
\]
Its leading amplitude after removing \(a\) is bounded above and below by positive constants.

## Exact simplex reduction

Choose any \(N\) distinct nodes \(t_i\in[l,u]\), and let \(\mathcal I_{\boldsymbol t}v_a\) be their degree-\((N-1)\) interpolant. Repeated-node Hermite limits will obey the same estimates. Let \(Y=\sum_i\lambda_i t_i\), with Dirichlet \((1,\ldots,1)\) weights on the simplex of dimension \(N-1\). Define
\[
J_N(F,Y)=\int_F^Y(E-F)^{N-1}S_N(E)\,dE,\qquad
\Pi_{\boldsymbol t}(F)=\prod_i(t_i-F).
\]
The divided-difference remainder and Hermite–Genocchi formula yield exactly
\[
\boxed{
\mathcal R_{\boldsymbol t}(F):=
v_a(F)-\mathcal I_{\boldsymbol t}v_a(F)
=\frac{\Pi_{\boldsymbol t}(F)}{(N-1)!}
\mathbb E[(Y-F)^{-N}J_N(F,Y)].
}
\tag{10}
\]
Indeed, in the simplex with source vertex \(F\) and \(N\) shell vertices, the total shell weight \(s\) has density \(Ns^{N-1}\), independently of \(Y\). Substitute \(E=F+s(Y-F)\) into the normalized formula \(v[F,t_1,\ldots,t_N]=\mathbb E[v^{(N)}]/N!\). The sign \((-1)^N\) of the source nodal product cancels the same sign in \(v^{(N)}\).

The exact identity
\[
\boxed{\mathbb E[(Y-F)^{-N}]=\prod_i(t_i-F)^{-1}}
\tag{11}
\]
makes (10) a positive weighted average of \(J_N(F,Y)/(N-1)!\), with total weight one. To prove (11), write the right side as a product of positive exponential integrals, change variables on the positive orthant to its radial sum and normalized weights, and evaluate the radial gamma integral. All \(t_i-F\ge(\alpha-\kappa)a\). No inverse Vandermonde or node-separation bound is involved.

## Saddle independent of the nodes

Write \(F=af\), \(Y=ay\). Regardless of the nodes, \(y\in[\alpha,v_+]\). The phase of \(J_N\), using (7), is
\[
\psi_{\theta,f}(x)=\theta\log(x-f)+F_\theta(1-4x)-\pi,
\quad f<x\le y,
\tag{12}
\]
\[
\psi'(x)=\frac{\theta}{x-f}-2\pi q_\theta(1-4x),\qquad
\psi''(x)=-\frac{\theta}{(x-f)^2}
-\frac{4\pi^2q_\theta(1-4x)^2}{D_\theta(1-4x)}<0.
\tag{13}
\]
The unique critical point is
\[
\boxed{
q_*=(1-4f)^{-1/2},\qquad
x_*=f+\frac{\theta\sqrt{1-4f}}{2\pi},\qquad
D_*=\pi\sqrt{1-4f}-\theta.
}
\tag{14}
\]
For \(0\le f\le1/10\), it stays a fixed positive distance from \(f\) and every \(y\ge\alpha\). In fact \(x_*\) increases with \(f\), and
\[
x_*\le\frac1{10}+\frac{73}{100}\frac{31}{40}\frac16
<\frac15<\alpha,
\]
using \(\sqrt{3/5}<31/40\) and \(\pi>3\). Also \(D_*>0\). If \(f\ge9/100\), then \(q_*>1\) uniformly and the saddle amplitude is positive.

Uniform Laplace expansion and Stirling give
\[
\boxed{
\frac{J_N(af,ay)}{(N-1)!}
=v_a(af)[1+O(a^{-1})]
\quad(9/100\le f\le1/10,\ \alpha\le y\le v_+).
}
\tag{15}
\]
The normalization can be checked without suppressing prefactors:
\[
-\psi''(x_*)=\frac{4\pi^3q_*}{\theta D_*},\qquad
\psi(x_*)+\theta\log(2\pi e/\theta)=V(f).
\]
The integral amplitude, apart from \(a^N(2\pi)^N2\pi^{3/2}a\), is \(\mathcal A(q)/[(x-f)\sqrt D]\). Its Gaussian integral is
\[
\frac{\mathcal A(q_*)\sqrt{2q_*}}{\sqrt{a\theta}}
e^{a\psi(x_*)}[1+O(a^{-1})].
\]
Division by \(\Gamma(N)\) leaves exactly \(2\pi a\sqrt{q_*}\mathcal A(q_*)e^{aV(f)}[1+O(a^{-1})]\), as in (9).

An absolute version holds on the full source interval:
\[
\boxed{
\left|\frac{J_N(af,ay)}{(N-1)!}\right|
\le Ca^M e^{aV(f)}
\quad(0\le f\le\kappa,\ \alpha\le y\le v_+).
}
\tag{16}
\]
Here \(C,M\) are fixed. Use the additive absolute bound in (7), not division by the amplitude that vanishes at \(f=0\). On \(x-f\ge\delta\), all amplitudes are bounded and strict concavity gives a uniform Gaussian upper bound. Choose a fixed sufficiently small \(\delta>0\) by compactness of the parameters so that \(\theta\log\delta+F_\theta(1-4f)-\pi\) lies uniformly below the saddle phase. On \(0<x-f<\delta\), retain \((x-f)^{N-1}\) and integrate it directly; \(F_\theta(1-4x)\le F_\theta(1-4f)\). This part is exponentially smaller. Stirling gives (16). The same estimates control the negative-amplitude region; it cannot cancel the positive saddle in (15).

Combining (10)–(16),
\[
\boxed{
\mathcal R_{\boldsymbol t}(af)=v_a(af)[1+O(a^{-1})]
\quad(9/100\le f\le1/10),\qquad
|\mathcal R_{\boldsymbol t}(af)|\le Ca^M e^{aV(f)}
\quad(0\le f\le1/10).
}
\tag{17}
\]
The constants are independent of all node locations and all allowed integer \(N\), including the floor offsets in (1).

## Actual signed source

The exact scalar denominator-one formula and full arithmetic remainder recalled in [weighted optimizer](../output/weighted-optimizer.md), (7), are
\[
q^{(1)}_{a,0}(F)=8\sinh^2(A_a\sqrt F)\sinh^2(A'_a\sqrt F)\ge0,
\quad
A_a=\pi(\sqrt a+\sqrt{a-2}),\quad
A'_a=\frac{2\pi}{\sqrt a+\sqrt{a-2}},
\]
\[
|q^{\rm vac}_{a,0}-q^{(1)}_{a,0}|
\le512aF e^{2\pi\sqrt{aF}}.
\tag{18}
\]
This remainder includes the scalar origin. Its factor \(F\) is kept until after applying \(dF/F\).

On compact positive source intervals, \(q^{(1)}_{a,0}(af)e^{-4\pi a\sqrt f}\) has a positive smooth limiting prefactor. Also
\[
\frac{d}{df}[4\pi\sqrt f+V(f)]
=\frac{2\pi}{\sqrt f}-\frac{2\pi}{\sqrt{1-4f}}>0
\quad(0<f\le\kappa).
\]
Together with (9), the endpoint strip \(b-1\le F\le b\) gives a lower contribution \(ce^{Sa}\), for fixed \(c>0\). Standard endpoint integration gives matching upper rate. Near zero one may use the finite bound
\[
q^{(1)}_{a,0}(F)/F\le(8\pi^2/a)e^{4\pi\sqrt{aF}}.
\]
Indeed \(\sinh t\le e^t/2\) on the first factor, \(\sinh t\le te^t\) on the second, \(A_a+A'_a=2\pi\sqrt a\), and \(A'_a\le2\pi/\sqrt a\) give this bound.

Equation (17) compares the denominator-one integrals of \(\mathcal R_{\boldsymbol t}\) and \(v_a\) on \(9/100\le f\le\kappa\), with relative error \(O(a^{-1})\). Their integrals over \(f\le9/100\) have strictly smaller rate. For the window itself, the fixed-order expansion gives the uniform absolute bound \(|v_a(af)|\le Ca^Me^{aV(f)}\) on \(0\le f\le\kappa\).

The full signed arithmetic error in either integral is at most
\[
Ca^{M+2}\exp\left\{a\max_{0\le f\le\kappa}
[2\pi\sqrt f+V(f)]\right\}
=Ca^{M+2}e^{a[S-2\pi\sqrt\kappa]}.
\tag{19}
\]
The last phase increases for \(f<1/8\), as its derivative is \(\pi/\sqrt f-2\pi/\sqrt{1-4f}\). The factor \(F\) in (18) cancels the reference denominator, so the bound is integrable even if \(\mathcal R_{\boldsymbol t}(0)\ne0\). Thus, uniformly over all nodes,
\[
\boxed{
\Lambda_a(\mathcal R_{\boldsymbol t})
=[1+O(a^{-1})]\Lambda_a(v_a)>0,\qquad
\lim a^{-1}\log\Lambda_a(v_a)=S.
}
\tag{20}
\]
This uses the distributed actual source; it assumes neither point-source replacement nor positivity of the full vacuum measure.

## Optimizer sign

The actual scalar root-cone theorem in [weighted optimizer](../output/weighted-optimizer.md), (5)–(12), applies for \(a\ge100\), \(L\le21a/25\). It gives
\[
r_a^{\rm ord}(E)=B_aH_{a,0}(E)\operatorname{sgn}\Pi_L(E)\mathbf1_{(l,u)}(E),
\quad \Pi_L(E)=\prod_{i=1}^L(x_i-E),
\quad l<x_1<\cdots<x_L<u,\quad B_a>0.
\tag{21}
\]
Choose the \(N\) interpolation nodes to be \(l,x_1,\ldots,x_L\), and let \(p=\mathcal I_{\boldsymbol t}v_a\). Equation (20) applies without evaluating these roots.

On the shell, every node of the divided difference for \(v_a(E)-p(E)\) lies in \([l,u]\). Equation (8) and
\[
(-1)^N(E-l)\prod_i(E-x_i)=-(E-l)\Pi_L(E)
\]
therefore give
\[
[v_a(E)-p(E)]\operatorname{sgn}\Pi_L(E)\le0.
\tag{22}
\]
Exact ordinary matching retains both terms and their signs:
\[
d_a^{\rm ord}
=\int_l^u[v_a-p]r_a^{\rm ord}\,\frac{dE}{E}
-\Lambda_a(v_a-p)
\le-\Lambda_a(\mathcal R_{\boldsymbol t}).
\tag{23}
\]
This proves (3). Finally \(1/\sqrt{10}>316/1000\) and \(\sqrt{3/5}>77/100\) give \(4/\sqrt{10}+\sqrt{3/5}>2034/1000>2\), hence \(S>\pi\).

## Limitation

The current full construction uses ordinary optimizers on nonzero rows and an augmented \(\mathcal P_L+\mathbb R\sqrt E\) optimizer on the scalar row. Equation (21), including its full alternation and orientation, is proved only for the ordinary scalar problem. Thus (3) cannot be summed into a lower bound for the current all-spin residual.

After fixed-window corrections, the next residual tests a signed linear combination of windows. The positive saddle amplitude, shell derivative sign, and optimizer-aligned interpolation sign must then be re-established for that combination. Invertibility of the finite correction matrix does not establish these facts.

The new usable input is (20), which is uniform in every interpolation node and treats the complete actual scalar source. Extending it to the augmented square-root interpolant and proving appropriate nonzero-row root-cone inequalities remain separate concrete tasks.

## Review

Two independent reviewers read equations (1)–(23) in full after separately deriving the simplex normalization and the saddle. Both reviews passed without mathematical corrections. They checked the exact Dirichlet cancellation, the Gaussian–Stirling amplitude, uniformity under arbitrary node clustering and endpoint approach, every floor offset, the additive error at the vanishing amplitude, the scalar-origin arithmetic remainder, the relative actual-source comparison, and the optimizer's shell sign. The parent also read the whole proof and independently checked these normalizations and signs.

Exact rational comparisons for saddle separation, the turning point, positive \(D_*\), and \(S>\pi\), together with equation-sequence and control-character checks, passed. These finite checks only verify the displayed arithmetic; the uniform asymptotic and actual-source statements rest on the analytic proof above. No quadrature, optimizer root, numerical profile or inverse computation was performed. The note remains a work result, restricted to the ordinary scalar problem.
