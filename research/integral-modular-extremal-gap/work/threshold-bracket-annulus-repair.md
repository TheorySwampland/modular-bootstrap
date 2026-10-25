# Full annulus repair by bracketing the threshold

Two compact corrections that make the entire annulus nonnegative can be combined into an exact threshold-free repair when their threshold errors have opposite signs. The combination preserves positivity and costs no more energy than the more expensive endpoint. It is therefore unnecessary to solve the singular full-annulus obstacle exactly, or to follow its constrained cutoff to the outer endpoint, to certify a concrete repair.

The endpoints can be constructed with the ordinary positive Schur operator and a scalar threshold multiplier. The exact multiplier residual is continuous and nonincreasing. If the inverse threshold mode has both signs, its two tails have opposite signs with explicit nonzero linear slopes. Buffered finite-moment candidates give a certificate without requiring an exact multiplier root, an exact moment root, or a stable contact set.

This is a constructive certificate for the complete physical problem. No affordable large-charge pair of endpoints is supplied here. In particular, the existence of a finite bracket does not bound its energy at the scale required for an improved gap.

The [entry](../ENTRY.md) was reread in full. The full Schur operator, ordinary lift and threshold identities are from [positive annulus completion](annulus-positive-completion.md); its inverse threshold mode is identified in [positive-cone coercivity](positive-cone-coercivity.md). The source is the compact minimum initializer in [intrinsic initialization](intrinsic-initialization.md). The finite-moment construction adapts [the restricted obstacle certificate](finite-moment-obstacle-certificate.md) to the full unprojected Schur operator. These new deductions await independent review.

## Full operator and threshold error

Fix one charge and $D<C$. Write $I=\Omega_D$, $X=\Omega_C\setminus\Omega_D$, and use the physical measure $d\omega$. Let $f=r_{D,C}|_X$ be the actual complete continuum of the compact minimum initializer. Its protected scalar unit remains separate from every density norm.

Retain the full positive Schur operator and its inverse threshold mode:

$$
S=I_X+K_D|_{X\times X}>0,
\qquad
\zeta=\zeta_D|_X,
\qquad
h=S^{-1}\zeta=\zeta_C|_X,
\qquad
\Gamma=\langle\zeta,h\rangle
=\mathfrak c_D-\mathfrak c_C>0.
\tag{TBR-1}
$$

Here strict positivity means bounded coercivity at this fixed charge. The ordinary lift $\mathcal L$ obeys

$$
(P\mathcal Lu)|_I=0,
\qquad
(P\mathcal Lu)|_X=Su,
\qquad
t(\mathcal Lu)=\langle\zeta,u\rangle,
\qquad
Q(\mathcal Lu)=\langle u,Su\rangle.
\tag{TBR-2}
$$

For arbitrary $v\in L^2(X)$ and $\alpha\in\mathbb R$, put

$$
\begin{aligned}
\xi(v,\alpha)&=\mathcal L(v-\alpha h),\\
p(v,\alpha)&=f+Sv-\alpha\zeta,\\
r(v,\alpha)&=\langle\zeta,v\rangle-\alpha\Gamma.
\end{aligned}
\tag{TBR-3}
$$

Thus $p$ is the actual final continuum on all of $X$, and $r=t(\xi)$ is its threshold error. The inner response is unchanged. No approximate inverse is used in this definition. Its exact energy is

$$
Q(\xi(v,\alpha))
=\langle v,Sv\rangle
-2\alpha\langle\zeta,v\rangle
+\alpha^2\Gamma.
\tag{TBR-4}
$$

The individual candidates may change the threshold. Only their final combination below is used as a modular repair of the initialized source.

## Exact repair from a pair of positive candidates

Suppose two candidates, indexed by $-$ and $+$ according to their threshold errors, satisfy

$$
p_-\ge0,\qquad p_+\ge0
\quad\hbox{almost everywhere on }X,
\qquad
r_-<0<r_+.
\tag{TBR-5}
$$

No obstacle optimality or sign condition on $v_\pm$ is required for this implication. Define the exact scalar weight and correction

$$
\theta=\frac{r_+}{r_+-r_-}\in(0,1),
\qquad
\xi=\theta\xi_-+(1-\theta)\xi_+.
\tag{TBR-6}
$$

Linearity proves

$$
\boxed{
t(\xi)=0,
\qquad
(P\xi)|_I=0,
\qquad
f+(P\xi)|_X
=\theta p_-+(1-\theta)p_+\ge0.}
\tag{TBR-7}
$$

All lifts are admitted ordinary compact densities by (TBR-2); convex combination preserves that property. A zero-error endpoint can instead be used directly. The exact quadratic identity gives

$$
\begin{aligned}
Q(\xi)
&=\theta Q(\xi_-)+(1-\theta)Q(\xi_+)
-\theta(1-\theta)Q(\xi_--\xi_+)\\
&\le\max\{Q(\xi_-),Q(\xi_+)\}.
\end{aligned}
\tag{TBR-8}
$$

Consequently a certified sign bracket and upper energy bounds suffice. The exact weight in (TBR-6) can be defined by the actual integrals even when numerical work supplies only enclosing intervals for them. Its interval enclosure can sharpen (TBR-8), but is unnecessary for the maximum bound.

If $q_{D,C}$ is the original compact minimum density, its orthogonality to inner-preserving threshold-free corrections gives

$$
Q(q_{D,C}+\xi)=Q(q_{D,C})+Q(\xi).
\tag{TBR-9}
$$

This identity applies to the final combination, whose threshold is zero. It need not hold for either endpoint separately. For $D=\kappa a$, $C=\beta a$, a family of brackets with

$$
\limsup_{a\to\infty}\frac1a
\log\max_{i\in\{-,+\}}\sqrt{Q(\xi_i)}
<4\pi\sqrt\beta
\tag{TBR-10}
$$

and the established initial exterior margin would give the full repair required by [nonnegative-annulus integer transfer](nonnegative-annulus-integer-transfer.md). The complete annulus inequalities in (TBR-5) are essential; finitely many sampled signs do not establish them.

## A monotone scalar residual

There is a canonical way to generate positive endpoints using only the nonsingular operator $S$. For each $\alpha\in\mathbb R$, solve

$$
v_\alpha
=\operatorname*{argmin}_{v\ge0}
\left\{\frac12\langle v,Sv\rangle
+\langle f-\alpha\zeta,v\rangle\right\}.
\tag{TBR-11}
$$

Coercivity supplies a unique solution. Its variational inequality gives
$p_\alpha=f+Sv_\alpha-\alpha\zeta\ge0$ and
$\langle p_\alpha,v_\alpha\rangle=0$ on the entire annulus. Define

$$
r(\alpha)=\langle\zeta,v_\alpha\rangle-\alpha\Gamma.
\tag{TBR-12}
$$

For $\alpha_2>\alpha_1$, adding the two variational inequalities and then using energy Cauchy--Schwarz yields

$$
\begin{aligned}
\|v_{\alpha_2}-v_{\alpha_1}\|_S^2
&\le(\alpha_2-\alpha_1)
\langle\zeta,v_{\alpha_2}-v_{\alpha_1}\rangle,\\
0&\le\langle\zeta,v_{\alpha_2}-v_{\alpha_1}\rangle
\le\Gamma(\alpha_2-\alpha_1).
\end{aligned}
\tag{TBR-13}
$$

It follows that

$$
\boxed{
-\Gamma(\alpha_2-\alpha_1)
\le r(\alpha_2)-r(\alpha_1)\le0.}
\tag{TBR-14}
$$

Thus $r$ is continuous, nonincreasing and Lipschitz. Strict monotonicity is not asserted: different contact multipliers can represent the same final repair. At any zero of $r$, the equations in (TBR-11) are exactly the full threshold-free obstacle equations, since $\alpha=\langle\zeta,v_\alpha\rangle/\Gamma$.

To determine both tails, let $K=\{v\in L^2(X):v\ge0\}$ and let $\Pi_K^S$ denote projection in the $S$ norm. With $u=S^{-1}f$,

$$
v_\alpha=\Pi_K^S(\alpha h-u),
\qquad
d_+=\operatorname{dist}_S(h,K),
\qquad
d_-=\operatorname{dist}_S(-h,K).
\tag{TBR-15}
$$

Projection is nonexpansive and positively homogeneous. Its cone orthogonality gives
$\langle\zeta,\Pi_K^S h\rangle=\|\Pi_K^S h\|_S^2$
and
$\langle\zeta,\Pi_K^S(-h)\rangle=-\|\Pi_K^S(-h)\|_S^2$.
Consequently

$$
\boxed{
\lim_{\alpha\to+\infty}\frac{r(\alpha)}{\alpha}=-d_+^2,
\qquad
\lim_{t\to+\infty}\frac{r(-t)}t=d_-^2.}
\tag{TBR-16}
$$

If $h$ has both signs on sets of positive physical measure, both distances are positive because $K$ is closed. Thus opposite-sign endpoints exist at finite multipliers. More explicitly, with $F=\|f\|_{S^{-1}}$,

$$
\begin{aligned}
|r(\alpha)+\alpha d_+^2|&\le\sqrt\Gamma F
&& (\alpha\ge0),\\
|r(-t)-t d_-^2|&\le\sqrt\Gamma F
&& (t\ge0).
\end{aligned}
\tag{TBR-17}
$$

These bounds follow by comparing the two projections in (TBR-15), with and without $u$, and pairing their difference with $\zeta$. They give a finite bracket but may be exponentially expensive. They are not a replacement for estimating the actual coherent source. If $h$ has one sign, one of the distances vanishes and this bracketing proof does not apply; the exact one-sign compatibility criterion remains the one in positive annulus completion.

## Buffered finite-moment endpoint

The full positive candidates can be certified by a finite separable approximation without inverting the singular projected operator. Suppose the complete screened data on $X$ obey

$$
\begin{aligned}
S_N&=I+\Phi H\Phi^*,\qquad H=H^{\mathsf T},\\
|f-f_N|&\le\delta_f,\qquad
|\zeta-\zeta_N|\le\delta_\zeta,\\
|K_D(x,z)-(\Phi H\Phi^*)(x,z)|&\le\epsilon
\quad(x,z\in X).
\end{aligned}
\tag{TBR-18}
$$

Here $\Phi m=\sum_j\phi_jm_j$, and $\Phi^*$ integrates against the complete physical measure. The errors must include the inner inverse and its threshold functional, all physical spin rows, the full MWK source, the protected atom column, and every arithmetic and expansion remainder. A bare kernel truncation error does not imply (TBR-18).

For a real $\alpha$, a buffer $b\ge0$ and any finite vector $m$, set

$$
\begin{aligned}
v&=(-f_N+\alpha\zeta_N+b-\Phi Hm)_+,\\
p_N&=(f_N-\alpha\zeta_N-b+\Phi Hm)_+,\\
e_m&=m-\Phi^*v,\qquad M=\int_Xv\,d\omega.
\end{aligned}
\tag{TBR-19}
$$

Substitution, with the identity part of $S_N$ retained exactly, gives

$$
f+Sv-\alpha\zeta
=p_N+b+(f-f_N)-\alpha(\zeta-\zeta_N)
+(S-S_N)v-\Phi He_m.
\tag{TBR-20}
$$

Therefore the single verified inequality

$$
\boxed{
b\ge\delta_f+|\alpha|\delta_\zeta
+\epsilon M+\|\Phi He_m\|_\infty}
\tag{TBR-21}
$$

proves full-annulus nonnegativity of this endpoint. It requires neither an exact moment root nor a lower eigenvalue bound for the projected operator. The positive parts and their moments must be enclosed on complete sign intervals, or by direct interval integration; sampled quadrature alone remains diagnostic.

The threshold error to enclose is still the exact scalar

$$
r=\langle\zeta,v\rangle-\alpha\Gamma,
\qquad
\left|\langle\zeta,v\rangle-\langle\zeta_N,v\rangle\right|
\le\delta_\zeta M.
\tag{TBR-22}
$$

The capacity $\Gamma$ also needs an actual enclosure. Using $\widetilde m=\Phi^*v$, the endpoint energy has the rigorous upper bound

$$
\boxed{
Q(\xi(v,\alpha))
\le\|v\|_2^2+\widetilde m^{\mathsf T}H\widetilde m
+\epsilon M^2
-2\alpha\langle\zeta,v\rangle+\alpha^2\Gamma.}
\tag{TBR-23}
$$

The last two scalar terms are evaluated with their enclosing intervals and the known sign of $\alpha$. Correlations can be retained to sharpen the result, but discarding them outward is valid. Once two such endpoints have strictly opposite enclosed threshold signs, (TBR-6)--(TBR-8) produce the exact ordinary repair and its energy bound.

The certificate separates finite feasibility from the asymptotic price. It removes the need to approach $B=C$ through degenerating restricted inverses, while retaining all positivity and threshold requirements. The open research target is a family of concrete positive endpoints whose complete energies satisfy (TBR-10), or another source-sensitive estimate proving that the exact scalar root has that price.
