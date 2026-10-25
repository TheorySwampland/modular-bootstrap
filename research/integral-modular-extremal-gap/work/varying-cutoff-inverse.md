# A causal inverse for varying cutoff maps

The first discrete elimination operator \(d=B_s-B_t\) has a useful causal inverse on the actual scalar row and on a sufficiently small fixed scaled-spin interval. On \(.15a\le E\le.28a\), with \(s=.36a\) and \(t=.35a\), its inverse acts on ordinary densities and finite signed measures. Its source-weighted variation is bounded with every action strictly above the integral of the scalar frozen growth rate \(p_*\); the permitted spin interval depends on that slack. The scalar rate is smaller than the original Klein--Gordon rate, so this first inverse introduces no additional leading propagation cost at the original scalar weight.

The proof does not freeze shifted atoms in total variation. It first inverts the actual atom part by a contracting causal series. The remaining continuous kernel smooths the input before any shifted-map comparison occurs. No derivative, analyticity, or sign assumption is imposed on the source.

This settles the first elimination inverse on the specified cold region only. The second elimination inverse, the full spin range, a compact common filter, its boundary donor, and the full modular repair remain separate requirements.

The [entry](../ENTRY.md) was reread in full. The exact operators and frozen causal-measure theorem are from [approximate cutoff filter](approximate-cutoff-filter.md). The signed source problem is described in [actual annulus redistribution](actual-signed-annulus-repair.md). The deductions below use the physical radial cosine, including its continuous signed density, and have not received independent review.

## Operator and action

Fix

$$
\sigma=\frac9{25},\quad \tau=\frac7{20},\quad
s=\sigma a,\quad t=\tau a,\quad
x_0=\frac3{20},\quad x_1=\frac7{25},\quad
\lambda=4\pi,\quad h=\frac12.
\tag{VCI-1}
$$

All operators in this note act on the physical scalar row \(J=0\). At a physical cutoff \(C\), put

$$
\begin{aligned}
R'_C(E)&=\sqrt{C^2-CE+\tfrac14},\\
\phi_C(E,r)&=E-\frac1{4C}-\frac{2R'_C(E)r+r^2}{C},\\
(B_Cf)(E)&=-2\int f(\phi_C(E,r))\,d\mathcal C_h(r),\\
d\mathcal C_h(r)&=\frac12(\delta_{-h}+\delta_h)(dr)+k(r)\,dr,\\
k(r)&=-\mathbf1_{|r|<h}
\frac{\lambda hJ_1(\lambda\sqrt{h^2-r^2})}
{2\sqrt{h^2-r^2}}.
\end{aligned}
\tag{VCI-2}
$$

The density \(k\) extends smoothly to the endpoints before multiplication by the interval indicator. Let \(d_a=B_s-B_t\), and use its ordinary-measure adjoint \(d_a^*\). The endpoint maps are

$$
L_C(E)=E-\frac1{2C}-\frac{R'_C(E)}C,\qquad
U_C(E)=E-\frac1{2C}+\frac{R'_C(E)}C.
\tag{VCI-3}
$$

On the collar and a fixed slightly larger scaled interval, they are increasing and satisfy
\[
L_s<L_t<U_t<U_s,\qquad
L_C'=1+\frac1{2R'_C},\quad U_C'=1-\frac1{2R'_C}.
\]
Their derivatives are \(1+O(a^{-1})\). All shifts have bounded physical length.

For \(x\in[x_0,x_1]\), define

$$
\begin{aligned}
\ell_s(x)&=\sqrt{1-x/\sigma},&
\ell_t(x)&=\sqrt{1-x/\tau},\\
A(x)&=4\ell_s(x)^2,& B(x)&=4\ell_t(x)^2,\\
p_*(x)^2&=
\frac{3\lambda^2}
{A(x)+B(x)+\sqrt{(A(x)+B(x))^2+3(A(x)-B(x))^2}}.
\end{aligned}
\tag{VCI-4}
$$

This is the unique positive pole rate of the frozen scalar inverse. It obeys

$$
0<p_*(x)<p_{\rm KG}(x):=
\frac{\lambda}{2\ell_s(x)}
=\frac{2\pi}{\sqrt{1-x/\sigma}}.
\tag{VCI-5}
$$

Fix any \(\epsilon>0\), and set

$$
p(x)=p_*(x)+\epsilon,\qquad
\Psi_a(E)=a\int_{x_0}^{E/a}p(x)\,dx.
\tag{VCI-6}
$$

The weight is increasing. Constants may depend on \(\epsilon\) and the fixed collar, but not on \(a\), the source, or a source location.

## Source-weighted theorem

**Theorem.** For all sufficiently large \(a\), the equation \(d_a^*f=\mu\) has a causal inverse on \([x_0a,x_1a]\), with zero past before the source. Write \(f=\mathcal G_a\mu\). For every finite signed source measure supported in the collar,

$$
\boxed{
\int_{x_0a}^{x_1a}e^{-\Psi_a(E)}\,d|\mathcal G_a\mu|(E)
\le C_\epsilon
\int_{x_0a}^{x_1a}e^{-\Psi_a(u)}\,d|\mu|(u).}
\tag{VCI-7}
$$

The solution is restricted to the collar after causal inversion; no upper boundary condition is imposed. If the source is an ordinary density \(m\in L^q\), \(1\le q\le\infty\), the solution is an ordinary density and

$$
\boxed{
\|e^{-\Psi_a}\mathcal G_am\|_{L^q}
\le C_{\epsilon,q}\|e^{-\Psi_a}m\|_{L^q}.}
\tag{VCI-8}
$$

No analytic smoothing or source derivative loss occurs. In particular the source may have both signs, as an actual contact forcing does.

Causality and monotonicity of the weight imply

$$
\begin{aligned}
|\mathcal G_a\delta_u|([u,v])
&\le C_\epsilon e^{\Psi_a(v)-\Psi_a(u)},\\
|\mathcal G_a\mu|([x_0a,v])
&\le C_\epsilon
\int_{x_0a}^{v}e^{\Psi_a(v)-\Psi_a(u)}\,d|\mu|(u).
\end{aligned}
\tag{VCI-9}
$$

Thus, for fixed \(x_0\le u_0<v_0\le x_1\),

$$
\limsup_{a\to\infty}\frac1a
\log|\mathcal G_a\delta_{au_0}|([au_0,av_0])
\le\int_{u_0}^{v_0}p_*(x)\,dx.
\tag{VCI-10}
$$

Take the charge limit first at fixed \(\epsilon\), then let \(\epsilon\downarrow0\). This is an upper bound with the frozen action; a matching lower bound for the varying operator is not asserted.

## Exact inversion of the atom part

Conjugate by \(e^{-\Psi_a}\), and split

$$
\widetilde d_a^*:=e^{-\Psi_a}d_a^*e^{\Psi_a}
=\mathcal A_a+\mathcal K_a,
\tag{VCI-11}
$$

where \(\mathcal A_a\) contains the four endpoint pushforwards and \(\mathcal K_a\) contains the continuous kernels. Before conjugation the atom part is
\[
-\operatorname{push}_{L_s}
-\operatorname{push}_{U_s}
+\operatorname{push}_{L_t}
+\operatorname{push}_{U_t}.
\]
Factor out the isolated negative pushforward by \(L_s\). The three residual maps then move forward in energy. Their limiting delays are \(\ell_s-\ell_t,\ell_s+\ell_t,2\ell_s\), with weighted absolute sum

$$
q_{\rm at}(x,p)=
e^{-p(\ell_s-\ell_t)}
+e^{-p(\ell_s+\ell_t)}
+e^{-2p\ell_s}.
\tag{VCI-12}
$$

There is a uniform contraction already at \(p=p_*\). Elementary bounds on the stated collar are

$$
\ell_s-\ell_t>.0077,\quad p_*>7.12,\quad
p_*(\ell_s+\ell_t)>10.60,\quad
2p_*\ell_s>10.60.
\tag{VCI-13}
$$

For the first, use
\[
\ell_s-\ell_t
=\frac{x(1/\tau-1/\sigma)}{\ell_s+\ell_t}
\]
with the numerator bounded below and denominator above at \(x_0\). For the other bounds, the defining root equation gives
\[
p_*>\frac{\sqrt3\lambda}{4\ell_s},
\qquad \frac{\ell_t}{\ell_s}\ge\sqrt{.9}\quad(x\le.28).
\]
It follows that

$$
q_{\rm at}(x,p_*)
\le e^{-7.12\cdot.0077}+2e^{-10.60}<.947.
\tag{VCI-14}
$$

Increasing \(p\) improves this inequality. The actual weight ratios are
\[
\exp\!\left[-\int_E^{\Phi(E)}p(u/a)\,du\right]
\]
for the forward residual maps. They differ from their frozen expressions by \(O(a^{-1})\); the endpoint Jacobians have the same size of correction. Hence the actual residual has norm at most a fixed \(q<1\), uniformly for large \(a\), on measures, \(L^1\), and \(L^\infty\). For measures and \(L^1\), use its column sum; for \(L^\infty\), use its row sum. The preimages differ by \(O(1)\), so slow variation makes both sums (VCI-12) plus \(O(a^{-1})\).

The atom part therefore has an exact causal inverse by a Neumann series. This estimates the actual pushforwards without comparing their atoms to frozen atoms.

The inverse also preserves \(W^{1,1}\), \(W^{1,\infty}\), and \(BV\), uniformly. Each weighted residual term has the form
\[
c(E)f(\phi(E)),\qquad
\phi'=1+O(a^{-1}),\qquad c'=O(a^{-1}).
\]
Differentiation gives the same contracting sum on \(f'\), plus \(O(a^{-1})\|f\|\). The distributional chain rule gives the analogous \(BV\) estimate. The strict margin in (VCI-14) absorbs these corrections.

This inverse has exponentially decaying weighted memory. If the residual delays are at most \(D_0\), a contribution beyond energy distance \(T\) requires at least \((T-O(1))/D_0\) steps. Its norm is bounded by the corresponding tail of \(\sum q^n\).

## Smoothing before comparison

The continuous part gains one derivative. Put \(R_C(y)=\sqrt{C^2-Cy}\). The continuous test-function kernel of \(B_C\) is

$$
b_C(E,y)=
-\frac{C}{R_C(y)}
k\!\left(R_C(y)-R'_C(E)\right)
\mathbf1_{\{|R_C(y)-R'_C(E)|<h\}}.
\tag{VCI-15}
$$

Inside its support,
\[
\partial_E b_C(E,y)=
-\frac{C^2}{2R_C(y)R'_C(E)}
k'\!\left(R_C(y)-R'_C(E)\right).
\]
This derivative, and the derivative in \(y\), are uniformly bounded. Differentiating the moving interval contributes two endpoint pullbacks with bounded Jacobians. These statements hold for the transposed kernel and after weight conjugation: shifts have bounded length and \(p\) is bounded.

Consequently

$$
\mathcal K_a:L^q\longrightarrow W^{1,q}\quad(q=1,\infty),
\qquad
\mathcal K_a:\mathcal M\longrightarrow BV,
\tag{VCI-16}
$$

uniformly. Here \(\mathcal M\) is the finite signed-measure space, and \(BV\) consists of ordinary densities with derivative a finite measure. Set

$$
\mathcal S_a=\mathcal A_a^{-1}\mathcal K_a.
\tag{VCI-17}
$$

It is causal: the earliest continuous output is at the endpoint used to factor \(\mathcal A_a\), so application of its inverse leaves no negative delay. It retains the smoothing (VCI-16) and exponentially decaying weighted memory.

Freeze the scaled coefficients and weight derivative at a point in a physical block of length \(L=o(a)\), denoting frozen operators by a subscript \(f\). The useful exact comparison is

$$
\boxed{
\mathcal S_a-\mathcal S_f
=\mathcal A_a^{-1}
\left[
(\mathcal A_f-\mathcal A_a)
\mathcal A_f^{-1}\mathcal K_f
+(\mathcal K_a-\mathcal K_f)
\right].}
\tag{VCI-18}
$$

The atom difference acts on an input that has already been smoothed. On the block, maps and coefficients differ by \(O(L/a)\). The elementary inequality
\[
\|f(\,\cdot+\delta)-f\|_1
\le|\delta|\,\operatorname{Var}(f)
\]
extends to these increasing maps with their bounded Jacobians. Thus the atom difference is \(O(L/a)\) from \(BV\) to \(L^1\), and from \(W^{1,\infty}\) to \(L^\infty\). The continuous-kernel difference has row and column \(L^1\) bounds \(O(L/a)\), including the strips swept by its moving endpoints. Therefore, locally,

$$
\|\mathcal S_a-\mathcal S_f\|_{\mathcal M\to\mathcal M}
+\|\mathcal S_a-\mathcal S_f\|_{L^\infty\to L^\infty}
\le C\frac{L}{a}.
\tag{VCI-19}
$$

The comparison never asserts that nearby delta measures are close in variation.

For the nonlocal inverses in (VCI-18), first truncate weighted memory at \(M\log a\), with fixed sufficiently large \(M\). The discarded norm is \(O(a^{-2})\). The retained comparison uses the block enlarged by \(O(\log a)\), replacing \(L/a\) by \((L+\log a)/a\). Equivalently, modify the coefficients outside that enlargement before applying the identity; causality gives the same local estimate.

## Causal localization

At each frozen point, the frozen theorem supplies a causal measure inverse of \(d_f^*\) with rate \(p_*\). Since \(p-p_*=\epsilon\), its weighted kernel has an exponentially decaying tail. Constants are uniform over the compact collar: the pole stays separated from the chosen line, there is no other right-half-plane zero, and (VCI-14) is uniform. Thus, after conjugation,

$$
\mathcal R_f=(I+\mathcal S_f)^{-1}
=(d_f^*)^{-1}\mathcal A_f
\tag{VCI-20}
$$

is a causal measure operator, bounded on measures and every \(L^q\), with finite first memory moment and an exponentially decaying tail.

Take a smooth partition \(\sum_i\chi_i^2=1\), of bounded overlap and block length \(L\), with \(|\chi_i'|\le C/L\). Form

$$
\mathcal P_a=\sum_i\chi_i\mathcal R_i\chi_i.
\tag{VCI-21}
$$

Its measure and \(L^\infty\) norms are uniformly bounded, and multiplication preserves causality. The local difference (VCI-19) and the first memory moment give

$$
\begin{aligned}
(I+\mathcal S_a)\mathcal P_a&=I+\mathcal E_a,\\
\|\mathcal E_a\|_{\mathcal M\to\mathcal M}
+\|\mathcal E_a\|_{L^\infty\to L^\infty}
&\le C\left(\frac{L+\log a}{a}+\frac1L+a^{-2}\right).
\end{aligned}
\tag{VCI-22}
$$

Indeed, the partition commutator contains \(\chi_i(E_{\rm source})-\chi_i(E_{\rm output})\), bounded by propagation distance times \(C/L\). Its norm is controlled by the first memory moment. Bounded overlap controls the source and output sums; truncated tails supply the last term.

Choose \(L=\sqrt a\). The error is \(o(1)\), and
\[
(I+\mathcal S_a)^{-1}
=\mathcal P_a(I+\mathcal E_a)^{-1}
\]
is uniformly bounded and causal by a Neumann series. Compose with \(\mathcal A_a^{-1}\) to prove (VCI-7)--(VCI-8), first on measures and \(L^\infty\), and then on intermediate \(L^q\). Every factor maps ordinary densities to ordinary densities. Alternatively the measure theorem follows by \(L^1\) approximation, local weak-* compactness, and uniqueness of the known large-weight Volterra inverse.

For finite-interval precision, extend the scaled coefficients smoothly to constants outside a slightly larger collar, preserving endpoint ordering, the two strict gaps, and \(O(a^{-1})\) derivatives. Construct the retarded inverse on the full line. Its restriction before \(x_1a\), for a source starting at \(x_0a\), is independent of the upper extension because the factored operators are causal. The zero past fixes the lower boundary. Truncating the completed solution can still create an upper boundary response; no assertion about that donor is part of this theorem.

## Small scaled spin

For each fixed \(\epsilon>0\), there is a fixed \(\delta(\epsilon)>0\) such that (VCI-7)--(VCI-9) hold uniformly on every integer row \(|J|\le\delta(\epsilon)a\), with the same scalar weight \(\Psi_a\). No spin derivative is used: the first elimination operator acts separately on each row.

At fixed \(J\), replace the scalar quantities in (VCI-2) by

$$
a_C(J)=\frac{2J+1}{4C},\qquad
R'_C(E,J)=\sqrt{C^2-CE+(J+1)^2/4}.
\tag{VCI-24}
$$

For \(j=J/a\), the frozen energy map is
\[
E\longmapsto E-\frac{j}{2c}
-2r\sqrt{1-x/c+j^2/(4c^2)},
\qquad c\in\{\sigma,\tau\}.
\]
It depends smoothly on \(j\) near zero. Choose \(\delta<x_0/2\); the physical interior and endpoint ordering then persist. The frozen atom contraction remains strict for sufficiently small \(\delta\).

The massive frozen inverse also persists without a new complex-root classification. Work first at the slightly smaller weight
\[
p_-(x)=p_*(x)+\epsilon/2.
\]
The same screened comparison (VCI-18), with \(j\) in place of \(L/a\), gives

$$
\|\mathcal S_j-\mathcal S_0\|_{\mathcal M\to\mathcal M}
+\|\mathcal S_j-\mathcal S_0\|_{L^\infty\to L^\infty}
\le C_1(\epsilon)|j|.
\tag{VCI-25}
$$

The atom difference again acts only after the \(BV\) or Lipschitz smoothing. If \(\|\mathcal R_0\|\le C_0(\epsilon)\), choose
\[
\delta(\epsilon)<
\min\{x_0/2,\ \delta_{\rm at}(\epsilon),\
[2C_0(\epsilon)C_1(\epsilon)]^{-1}\},
\]
where \(\delta_{\rm at}\) preserves the strict endpoint and atom-contraction margins. Then
\[
(I+\mathcal S_j)^{-1}
=[I+\mathcal R_0(\mathcal S_j-\mathcal S_0)]^{-1}
\mathcal R_0
\]
exists causally with uniform norm. Passing from \(p_-\) to \(p_*+\epsilon\) gives uniform exponential memory with slack \(\epsilon/2\). The preceding localization proof now applies uniformly in \(|J|\le\delta a\), since all energy derivatives and smoothing constants are uniform. Summing the measure bounds over those integer rows, or taking the corresponding counting-measure \(L^q\) norm, preserves the estimate.

This includes the complete spin support of a sufficiently small fixed negative-collar witness: the intrinsic sign estimate gives \(|J|/a<2\sqrt{\kappa\eta}\) on \(\Omega_{\kappa a}^c\cap\{\kappa a<E<(\kappa+\eta)a\}\), for \(\kappa=.15\). Choose \(\eta<\delta(\epsilon)^2/(4\kappa)\). This is an applicability statement for the first inverse, not a construction of the remaining continuation.

The spin interval can shrink as \(\epsilon\downarrow0\). A scalar-action limit for a fixed nonzero scaled spin is therefore not asserted. The cutoff separation \(\sigma-\tau=.01\) is also fixed: the atom-contraction proof is not uniform for cutoff separation \(O(a^{-1})\).

## Cost and scope

Because \(p_*<p_{\rm KG}\) uniformly, a sufficiently small fixed \(\epsilon>0\) satisfies \(p_*+\epsilon<p_{\rm KG}\). Thus (VCI-9) costs less than the original Klein--Gordon action

$$
\int_{u_0}^{v_0}p_{\rm KG}(x)\,dx
=4\pi\sigma
\left[
\sqrt{1-u_0/\sigma}-\sqrt{1-v_0/\sigma}
\right].
\tag{VCI-23}
$$

This is an actual varying-map estimate with source position and source variation retained. It applies to arbitrary signed cold forcing, including a local contact target, without assuming a positive deficit or a purely warm compensator.

The theorem and its small-spin extension supply no full common two-cutoff repair and no application claim for a completed modular source. The second elimination inverse, the full spin range, and the compact continuation and donor bounds remain to be established.

