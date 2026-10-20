# Spin-preserving preconditioner

A positive Feller Markov kernel on real momentum space that preserves the quadratic spin exactly, respects separate parity, and commutes with the modular Fourier transform acts on physical even tests as one common positive Lorentz-boost average. This is a nonlocal classification: no semigroup, differential generator, compact boost support, or prescribed dependence on rapidity is assumed.

Protecting a positive input gap then forces that boost average to have compact support. The canonical vacuum-fixing equation makes it the identity. Thus a nontrivial positive preconditioner in the [global interface](global-preconditioner.md) must change integer spin or leave one of the specified kernel/domain hypotheses. This is a method restriction, not a new bound on $\gamma_{\mathbb Z}$.

The [entry](../ENTRY.md) and current [result](../output/RESULT.md) were read for this batch. The local and compact common-rapidity exclusions in [local preconditioner](local-preconditioner.md) are accepted inputs. The classification below is new and does not assume that the entire modular commutant consists of boost mixtures.

## Hypothesis

Write

$$
Q(x,y)=x^2-y^2,\qquad E(x,y)=\frac{x^2+y^2}{2},
$$

$$
(\mathcal F_Qf)(\xi,\eta)
=\int_{\mathbb R^2}e^{-2\pi i(x\xi-y\eta)}f(x,y)\,dx\,dy.
$$

Let

$$
(Af)(r)=\int_{\mathbb R^2}f(z)K_r(dz)
\tag{1}
$$

be a Feller Markov operator: every $K_r$ is a probability measure and $A:C_0(\mathbb R^2)\to C_0(\mathbb R^2)$ is a positive contraction. Assume:

1. The kernel preserves the real quadratic value exactly:
   $$
   K_r\{z:Q(z)=Q(r)\}=1.
   \tag{2}
   $$
2. The operator commutes with each separate sign reflection.
3. For every Schwartz test,
   $$
   \mathcal F_QAf=A\mathcal F_Qf
   \tag{3}
   $$
   as tempered distributions.

The left side of (3) is meaningful because $Af$ is bounded. No assertion that $A$ preserves the Schwartz space is required. Equation (2) is stronger than the physical phase condition $Q(z)-Q(r)\in2\mathbb Z$: it forbids changes of integer spin. That distinction is essential.

**Theorem.** There is an even probability measure $\kappa$ on $\mathbb R$ such that for every separately even $f\in C_0(\mathbb R^2)$,

$$
(Af)(r)=\int_{\mathbb R}f(B_t r)\,\kappa(dt),
\qquad
B_t=
\begin{pmatrix}
\cosh t&\sinh t\\
\sinh t&\cosh t
\end{pmatrix}.
\tag{4}
$$

The same law $\kappa$ applies on both signs of $Q$ and on the real null cone. The conclusion concerns the separately even sector used by primary spectra; it does not classify the action on every odd sector.

## Dilation covariance

Condition (2) gives $A(Qf)=QAf$ for Schwartz $f$. Fourier conjugation then gives

$$
A\Box f=\Box Af,
\qquad
\Box=\partial_x^2-\partial_y^2,
\tag{5}
$$

distributionally. For example, apply $\mathcal F_Q$ to both sides and use

$$
\mathcal F_Q\Box f=-4\pi^2Q\,\mathcal F_Qf.
$$

This computation only uses (3) on Schwartz inputs.

The commutator identity

$$
[\Box,Q]=4\mathcal E+4,
\qquad
\mathcal E=x\partial_x+y\partial_y,
$$

therefore implies

$$
A\mathcal E f=\mathcal E Af.
$$

Exponentiating this identity is legitimate in the distributional sense, while $A$ is bounded on $C_0$. If $D_sf(r)=f(e^sr)$, differentiation of $D_{-s}AD_sf$ gives zero. Consequently

$$
AD_s=D_sA.
\tag{6}
$$

Equivalently, the kernels satisfy $K_{\lambda r}=\lambda_\#K_r$ for $\lambda>0$.

## Hyperbolic reduction

First restrict to globally even functions, so the two components exchanged by $r\mapsto-r$ can be identified. For $Q>0$, use

$$
r=(R\cosh u,R\sinh u),\qquad R>0,\quad u\in\mathbb R.
$$

For $Q<0$, use

$$
r=(R\sinh u,R\cosh u).
$$

Exact preservation of $Q$ fixes $R$ in either chart. Dilation covariance makes the resulting Markov kernel in $u$ independent of $R$. Denote its two possibilities by $K^+_u(dv)$ and $K^-_u(dv)$.

In these coordinates,

$$
\Box=
\pm\left[
\partial_R^2+\frac1R\partial_R-\frac1{R^2}\partial_u^2
\right].
$$

Using separated tests $\phi(R)g(u)$ compactly supported away from the null cone, equation (5) now gives

$$
\partial_u^2K^\pm= \partial_v^2K^\pm
\tag{7}
$$

for the distribution kernels $du\,K^\pm_u(dv)$. Their row masses are one. Separate parity induces the reflection covariance $u\mapsto-u$.

The following positivity fact solves (7).

**Wave-kernel lemma.** Let $K_u(dv)$ be a Feller Markov kernel on the real line whose distribution kernel satisfies $\partial_u^2K=\partial_v^2K$. There exist finite positive measures $F,G$ with $F(\mathbb R)+G(\mathbb R)=1$ such that

$$
(Kg)(u)=\int g(u+t)F(dt)+\int g(-u+t)G(dt).
\tag{8}
$$

If $K$ commutes with reflection, both $F$ and $G$ are even. On even tests, (8) is therefore convolution by the even probability measure $F+G$.

To prove the lemma, mollify the positive kernel in both variables by product approximate identities. This preserves its wave equation, positivity, and row mass. Every resulting smooth kernel has the d'Alembert form

$$
k_\epsilon(u,v)=f_\epsilon(v-u)+g_\epsilon(v+u).
$$

Because $(v-u,v+u)$ ranges over all of $\mathbb R^2$, positivity bounds both functions below. Put $m_\epsilon=\inf f_\epsilon$ and $n_\epsilon=\inf g_\epsilon$. Positivity gives $m_\epsilon+n_\epsilon\ge0$; finite row mass forces equality. Subtracting these infima yields nonnegative functions $F_\epsilon,G_\epsilon$ of total combined mass one. Vague subsequential limits are finite positive measures $F,G$, and their translated kernel converges to the original distribution kernel. The original row normalization then gives total combined mass one, and Feller continuity extends the representation from almost every $u$ to every $u$.

The representation is unique among pairs of finite measures: a difference would be simultaneously a function of $v-u$ and minus a function of $v+u$, hence a constant Lebesgue density, which cannot be a nonzero finite measure. Reflection covariance therefore implies that $F,G$ are individually even.

Applying the lemma in both hyperbolic charts proves (4) away from $Q=0$, initially with potentially different even probability laws $\kappa_+$ and $\kappa_-$.

## Null-cone matching

Feller continuity identifies those two laws. Approach a nonzero null point $r_0=(z,z)$, $z>0$, from $Q>0$ and from $Q<0$, and use the radial Gaussian $f(r)=e^{-\pi|r|^2}$. For every fixed boost time, $B_tr\to B_tr_0$, and the integrand is bounded by one. Hence the two limits are

$$
\int e^{-2\pi z^2e^{2t}}\kappa_+(dt),
\qquad
\int e^{-2\pi z^2e^{2t}}\kappa_-(dt).
$$

They agree for every $z>0$. Uniqueness of the Laplace transform of finite positive measures, under the bijection $t\mapsto e^{2t}$, gives $\kappa_+=\kappa_-$. Call the common law $\kappa$.

For any bounded continuous separately even test, dominated convergence now extends (4) to the null cone. It also extends to the origin. This completes the theorem.

## Gap protection and vacuum fixation

Suppose the kernel protects every allowed input with energy at least $g>0$, in the sense that

$$
K_r\{E(z)<g'\}=0
\quad\text{whenever}\quad
E(r)\ge g,\quad Q(r)\in2\mathbb Z,
\qquad 0<g'\le g.
\tag{9}
$$

Apply this to a scalar input $r=(\sqrt g,\sqrt g)$, for which $E(r)=g$ and $Q(r)=0$. Its boost has energy $ge^{2t}$. Formula (4) determines the energy pushforward even though it only classifies the physical even sector. Thus

$$
\operatorname{supp}\kappa\subset
\left[
-\frac12\log\frac g{g'},
\frac12\log\frac g{g'}
\right],
\tag{10}
$$

where the upper endpoint follows from the evenness of $\kappa$. If $g=\kappa_0a$ and $g'=g-o(a)$, the permitted boost width is $o(1)$.

In particular, any positive protected output gap makes the boost law compactly supported. Its action on entire Gaussian tests then has the ordinary entire continuation in the momentum variables; no unproved continuation of an unbounded boost integral is needed.

For $a>2$, retain the canonical vacuum

$$
\nu_a=
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr)
\otimes
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr).
$$

Suppose the operator's analytic polar action is compatible with its real action and satisfies $\nu_aA=\nu_a$ on polynomial multiples of physical Gaussians. Multiplication by $1-Q^2/4$ isolates the two positive scalar vacuum terms. Since boosts preserve $Q$, the vacuum identity implies, for every $y>0$,

$$
\int\left[
e^{2\pi yae^{2t}}+
e^{2\pi y(a-2)e^{2t}}
\right]\kappa(dt)
=
e^{2\pi ya}+e^{2\pi y(a-2)}.
\tag{11}
$$

The integral is finite by (10). For every $b>0$ and $t\ne0$,

$$
\frac{e^{be^{2t}}+e^{be^{-2t}}}{2}
=e^{b\cosh(2t)}\cosh\!\bigl(b\sinh(2t)\bigr)>e^b.
$$

Evenness and positivity of $\kappa$ make (11) possible only for $\kappa=\delta_0$.

**Corollary.** Under (1)–(3), separate parity, positive uniform gap protection (9), and the canonical analytic polar equation, $A$ is the identity on physical separately even tests.

This corollary does not assume a local generator, a semigroup, or a compact common-rapidity ansatz. Compact common rapidity behavior was derived from the kernel equations and the gap condition.

## Consequence for the search

The obvious orbit-dependent alternative—choose a different positive rapidity law on each energy or spin hyperbola and make it vanish on the polar rows—cannot satisfy the theorem's modular Fourier and Feller conditions. Dilation covariance removes the radial dependence, the wave equation removes the arbitrary rapidity dependence, and continuity across the null cone identifies the two signs.

The companion [spin-jump theorem](spin-jump-preconditioner.md) supplies a complementary restriction on certain kernels that initially preserve only $Q$ modulo $2$. Neither theorem covers every positive modular operator. Relevant escape routes still include genuine integer-spin-changing kernels outside the companion theorem's analytic-tail conditions, operators defined only on the discrete union of physical spin rows rather than all real momentum space, or a construction that is affine or nonlinear in the spectral measure. In particular, arithmetic Hecke-type selection by spin divisibility is discontinuous as an operation on the full real plane and is not excluded by this Feller classification merely because its physical action is positive. Such an operation would still need its own canonical-vacuum and gap analysis.

These are specific remaining mechanisms, not assertions of feasibility. The original discrete integral spectral problem and the equality of the integral and real slopes remain unresolved.
