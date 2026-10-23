# Periodic modular count cut

Date: 2026-10-23. Status: a direct integer-count certificate is derived from periodic subadditivity. For the same scalar response it dominates the adjacent-integer variance inequality, strictly for some positive real measures. Finite physical crossing responses give an exact vacuum source, and a second response majorizing the periodic cost gives an exclusion certificate. A finite core reduction and an explicit thermal tail retain the unbounded physical domain. No favorable large-charge certificate has been constructed.

The [entry](../ENTRY.md) was read in full. The construction applies the group-relaxation viewpoint of integer programming to the [localized counting problem](localized-counting-hierarchy.md). Periodic subadditive valid functions are established tools, not new arithmetic inequalities; see [Köppe–Zhou, Section 1](https://arxiv.org/html/1807.09758#S1). The countable thermally summable extension and the complete modular certificate below are derived directly. New deductions await separate review.

## Asymmetric distance to the integer lattice

Fix $r\in(0,1)$ and define the asymmetric gauge

$$
\ell_r(t)=\begin{cases}t/r,&t\ge0,\\-t/(1-r),&t<0,\end{cases}
\qquad
\pi_r(t)=\min_{n\in\mathbb Z}\ell_r(t-n).
\tag{1}
$$

For $u=\{t\}\in[0,1)$, this is the familiar two-slope function

$$
\pi_r(t)=\begin{cases}u/r,&0\le u\le r,\\(1-u)/(1-r),&r\le u<1.\end{cases}
\tag{2}
$$

It is nonnegative, continuous, one-periodic, bounded by one, and vanishes at every integer. Its Lipschitz constant is

$$
L_r=\frac1{\min(r,1-r)}.
\tag{3}
$$

The gauge is subadditive: it is the maximum of the two linear functions $t/r$ and $-t/(1-r)$. Choosing minimizing integers for $s$ and $t$ therefore gives

$$
\pi_r(s+t)\le\pi_r(s)+\pi_r(t).
\tag{4}
$$

In particular, $\pi_r(r)=1$.

**Count theorem.** Let $\mu$ be a locally finite positive integer counting measure, and let $q$ be real with $\int|q|\,d\mu<\infty$. Set $b=\int q\,d\mu$. If $r=\{b\}\in(0,1)$, then

$$
\boxed{\int\pi_r(q)\,d\mu\ge1.}
\tag{5}
$$

To prove this, enumerate the unit copies of $\mu$. Finite subadditivity gives $\pi_r(\sum_{i\le N}q_i)\le\sum_{i\le N}\pi_r(q_i)$. The left side tends to $\pi_r(b)=1$ by continuity and absolute summability. The right side converges because $\pi_r(q_i)\le L_r|q_i|$. This proves (5) for the actual infinite spectrum. Neither the number of copies nor the ordinary total spectral mass needs to be finite.

The same proof works for any nonnegative continuous periodic subadditive function $\pi$ satisfying $\pi(0)=0$, $\pi(b)=1$, and $\pi(t)\le C|t|$ near zero. Such functions can give other valid cuts. The explicit family (2) is sufficient for all statements below.

## Strict improvement over the scalar variance test

Write $\psi(t)=\{t\}(1-\{t\})$. Independently rounding each $q_i$ to its two adjacent integers gives the signed-response variance inequality

$$
\int\psi(q)\,d\mu\ge\psi(b)=r(1-r).
\tag{6}
$$

For every real $t$,

$$
\pi_r(t)\le\frac{\psi(t)}{r(1-r)}.
\tag{7}
$$

Indeed, when $u=\{t\}\le r$, the ratio of the right side to $u/r$ is $(1-u)/(1-r)\ge1$. When $u\ge r$, the corresponding ratio is $u/r\ge1$. Thus (5) implies (6). Any violation detected by (6) is also detected by (5), at the same response and exact mean.

The implication is strict. Consider an illustrative positive real measure with two atoms of mass $3/2$, at response values $q=1/10$ and $q=9/10$. Then

$$
b=\frac32,\qquad
\int\psi(q)\,d\mu=\frac{27}{100}>\frac14,
\qquad
\int\pi_{1/2}(q)\,d\mu=\frac35<1.
\tag{8}
$$

Every shifted scalar quadratic inequality for this filter passes, while the periodic cut fails. This is a count-geometry example, not a modular spectrum or a gap certificate. It shows that optimizing only the scalar second-moment inequality can discard available arithmetic information.

## Direct modular certificate

Use the complete reduced crossing column

$$
K_{E,J}(\tau)=\sqrt y\,e^{-2\pi Ey+2\pi iJx}
-\sqrt{y_S}\,e^{-2\pi Ey_S+2\pi iJx_S},
\qquad -1/\tau=x_S+iy_S,
\tag{9}
$$

and the full canonical vacuum crossing term

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{10}
$$

Let $A,A_0$ be real linear combinations of finitely many physical evaluations and finite real derivatives. Their points and coefficients may depend on charge. Define

$$
q(E,J)=A[K_{E,J}],\quad b=-A[C_a],\quad
w(E,J)=A_0[K_{E,J}],\quad B=-A_0[C_a].
\tag{11}
$$

On the proposed support

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},
$$

finite physical jets are bounded by a polynomial times a decaying exponential, uniformly in $J$ because $|J|\le E$. All-temperature summability therefore justifies both crossing pairings:

$$
\int q\,d\mu=b,\qquad \int w\,d\mu=B.
\tag{12}
$$

**Certificate.** If $r=\{b\}\in(0,1)$ and

$$
w(E,J)\ge\pi_r(q(E,J))\quad((E,J)\in\Omega_g),
\qquad B<1,
\tag{13}
$$

then there is no admissible integral spectrum with that charge and gap.

The proof combines (5), the pointwise majorant and (12): $1\le\int\pi_r(q)\,d\mu\le B<1$. Every vacuum null term is present in $b$ and $B$. No unknown primary count or separate approximation of its mean appears. The response $q$ may take positive and negative values and approach arbitrary integer contact levels.

The cost function is nonlinear in the response coefficients, so finding $A$ remains a nonlinear design problem. Once $A$ and $r$ are fixed, finding $A_0$ is an ordinary linear modular majorization problem with target $\pi_r(q)$.

The [contact interpolation construction](modular-contact-count-stability.md) can supply integer-valued contact data. If $q(E_i,J_i)=n_i\in\mathbb Z$, $\partial_Eq(E_i,J_i)=0$, and $|\partial_E^2q|\le H_i$ nearby, then

$$
\pi_r(q(E,J_i))\le\frac{L_rH_i}{2}|E-E_i|^2.
\tag{14}
$$

A quadratic nonnegative exposer can thus majorize the periodic cost locally. The full interpolation conditioning, compact complement and every spin-row tail still need payment. When $r$ approaches an integer, $L_r$ diverges; the source normalization has not removed sparse-charge sensitivity.

## Finite core and exact tail

At fixed charge, choose $L>g$. The core $E\le L$ contains only the integer rows $|J|\le L$. On each row, a finite evaluation/jet response is an exponential polynomial

$$
q_J(E)=\sum_{\nu=1}^s P_{\nu,J}(E)e^{-\beta_\nu E},
\qquad \beta_\nu>0.
\tag{15}
$$

On its compact allowed energy interval, $q_J$ is bounded. Split at the finitely many roots of $q_J(E)=n$ or $q_J(E)=n+r$ within that range. Unless the response is identically zero, finiteness follows directly from analyticity; more explicitly, a nonzero real exponential polynomial with multiplicities $\deg P_{\nu,J}+1$ has at most their sum minus one real zeros, counted with multiplicity. Adding a nonzero level to (15) adds one exponent-zero term. The zero bound follows inductively by dividing out one exponential and applying Rolle's theorem, reducing its polynomial multiplicity by differentiation.

On each resulting interval, $\pi_r(q_J(E))$ is an explicit affine function $\alpha q_J(E)+\beta$. Consequently (13) on the finite core reduces to finitely many ordinary analytic inequalities

$$
w_J(E)-\alpha q_J(E)-\beta\ge0.
\tag{16}
$$

The branch endpoints and all touching contacts must be included. This is a finite representation, not a claim that sampled inequalities certify the intervals.

For a sufficiently large $L$, the thermal envelope makes $|q(E,J)|<\min(r,1-r)$ on every tail row. There the periodic cost has exactly two branches, and its full tail majorization is equivalent to

$$
w\ge q/r,\qquad w\ge-q/(1-r),\qquad E>L.
\tag{17}
$$

This reduces the periodic tail to two ordinary linear response inequalities. It does not omit spins growing with $E$.

There is also a certified truncation alternative. Suppose $w\ge\pi_r(q)$ on the core and $w\ge0$ on the tail. If

$$
|q(E,J)|\le C(1+E)^D e^{-\beta E}\quad\text{on }\Omega_g,
$$

then every positive modular candidate obeys

$$
\int_{E>L}\pi_r(q)\,d\mu
\le T_L:=L_r C\sup_{E>L}\big[(1+E)^D e^{-\beta E/2}\big]
P_\mu\!\left(\frac{\beta}{4\pi}\right),
\tag{18}
$$

where $P_\mu(t)=\int e^{-2\pi tE}\,d\mu$. The needed thermal cap is already explicit from imaginary-axis crossing. For $Y>1$ with $1/Y\le t$ and

$$
d_Y=1-Y e^{-2\pi g(Y-1/Y)}>0,
$$

one has

$$
P_\mu(t)\le
\frac{YV_a(iY)-V_a(i/Y)}{d_Y},
\qquad V_a(iy)=e^{2\pi ay}(1-e^{-2\pi y})^2.
\tag{19}
$$

The right side must be nonnegative for any candidate. Equation (19) follows from $P_\mu(1/Y)-YP_\mu(Y)=YV_a(iY)-V_a(i/Y)$ and the gap comparison between the two thermal sums. In (18), insert any such upper cap. Then

$$
B+T_L<1
\tag{20}
$$

is a sufficient exclusion certificate. This tail estimate applies to real candidates too and retains the complete vacuum source.

## What normalization cannot achieve

The periodic cut exposes one exact obstruction to a cheap fractional-source construction. Suppose a real response lies entirely in the interval

$$
-(1-r)\le q(E,J)\le r.
\tag{21}
$$

On this whole interval, $\pi_r(q)=\ell_r(q)$. For any positive real measure with $\int q=b$ and $\{b\}=r$, gauge subadditivity or convexity gives

$$
\int\pi_r(q)\,d\mu
=\int\ell_r(q)\,d\mu
\ge\ell_r(b)\ge1.
\tag{22}
$$

For the last step, write $b=k+r$. If $b>0$, then $b\ge r$; if $b<0$, then $-b\ge1-r$. The claim is independent of the measure's ordinary mass, which may be infinite: decompose the integrable positive and negative parts of $q$ directly.

Thus a response that never leaves this fundamental interval cannot distinguish the real and integral classes by (5). Its periodic folding has never become active. In particular, the [normalized parity cusp response](finite-count-affine-rigidity.md) has $r\to1/2$ and exponentially small $|q|$, so its periodic cut is automatic as well. The obstruction is stronger than the earlier failure of that response's variance test.

An effective use of (13) must exploit excursions toward other integer levels while keeping their integrated fractional cost small. Rescaling a large vacuum source to a fixed fraction, while making all primary responses tiny, cannot provide this effect.

## Scope and next target

For fixed charge and fixed $A$, the exact source $b$ is shared by every modular candidate. Equation (5) is then a linear inequality in the primary measure. It is valid on the convex hull of integral modular spectra, so it cannot distinguish every nonintegral mixture of integral spectra. The complete arbitrary-filter hierarchy remains necessary for an exact characterization of individual integer measures.

The [joint lattice criterion](joint-lattice-count.md) retains covariance and higher-dimensional integer geometry when several responses are available. Its exact example passes every scalar quadratic integer projection, although the present periodic scalar cut also detects that example. A different [algebraic separation mechanism](adaptive-count-margin.md) gives a uniform inverse-count margin for two predictions in the ratio $\sqrt2$; its complete modular errors must beat that shrinking scale. Neither extension currently supplies a favorable exposing budget.

The new certificate nevertheless enlarges the practical arithmetic exclusion target: it permits signed responses with multiple integer contact levels, a strict improvement over their scalar variance cost, and a finite core-plus-tail realization using two physical functionals. No prescribed real candidate is substituted for the full admissible class.

To affect the limsup, such certificates must hold at every sufficiently large charge under a proposed gap. The [charge-tuning theorem](charge-tuning-count.md) still rules out a fixed positive fractional margin from finitely many fixed vacuum responses. Adaptive response families, coupled integer relations, or costs small enough to follow a shrinking margin remain possible. Neither a suitable family nor a matching construction is obtained here; the physical bracket is unchanged.
