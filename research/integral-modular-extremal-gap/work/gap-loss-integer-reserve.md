# Integer reserve after a loss of gap

Date: 2026-10-23. Status: an exact actual-support norm criterion plants a prescribed positive integer packet by bounded changes of the original real multiplicities, without assuming an integer tail. A finite new energy band can complete a bounded derivative frame precisely when the old tail has only a finite-dimensional defect detected by that band. An independent thermal theorem shows that placing even one integer unit a distance proportional to charge below the old gap requires exponentially large cumulative count deficits elsewhere. These results give a conditional transfer mechanism and its necessary costs; they do not establish the required norm and frame bounds for an arbitrary real input or change the asymptotic gap bracket.

The [entry](../ENTRY.md) was read in full. The existing [finite coefficient surgery](global-integer-tail-surgery.md) begins with literal integer tail controls. The mechanism here instead changes the multiplicities of an arbitrary actual discrete real input to install a designated integer packet. The [source-range collapse](source-range-collapse.md) and [weighted cell collapse](weighted-cell-collapse.md) address subsequent integerization by different control norms. The helper supplied the actual-support planting criterion and its finite-dimensional capacity version. New deductions await separate review.

## Actual input and prescribed packet

Fix a charge $a>0$ and an actual positive-real modular primary measure $\nu$ with gap at least $g>0$. Its support is discrete with finitely many distinct pairs in every compact energy interval, integer spin, and every positive-temperature transform finite. Permit a smaller gap $0<g'<g$.

Let $P$ be a prescribed positive integer counting measure on $\Omega_{g'}$. It may be finite, or infinite provided it is locally finite and thermally summable at every positive temperature. The intended reserve has some nodes in the newly permitted band $g'\le E<g$, and may also contain an infinite tail. No modularity is assumed for $P$.

Let $V$ be the real span of finite physical crossing evaluations and jets. For definiteness the basic crossing column is

$$
K_{E,J}(\tau)=
\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y_S}\,e^{-2\pi y_SE+2\pi ix_SJ},
\qquad
x_S+iy_S=-1/\tau.
\tag{1}
$$

Real and imaginary parts and their finite derivatives are included. The complete vacuum source is the quartet

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{2}
$$

Writing $F(E,J)=A[K_{E,J}]$, exact modularity of $\nu$ means $\nu(F)=-A[C_a]$. All finite physical tests are integrable against both $\nu$ and $P$: on the physical spin cone they are bounded by a polynomial times $e^{-\beta E}$ for some $\beta>0$, and all-temperature convergence absorbs the polynomial.

## Exact planting by relative coefficient change

Define the actual-support norm

$$
\Lambda_\nu(P)=
\sup_{F\in V}
\frac{|P(F)|}{\nu(|F|)}.
\tag{3}
$$

A zero numerator and denominator contribute zero; a nonzero numerator with zero denominator gives $+\infty$.

**Planting theorem.** For $\alpha>0$ and $\delta\ge0$, the inequality $\alpha\Lambda_\nu(P)\le\delta$ is equivalent to the existence of a real function $u$ on the original support with

$$
\|u\|_{L^\infty(\nu)}\le\delta,
\qquad
\nu(uF)=-\alpha P(F)\quad(F\in V).
\tag{4}
$$

Thus the minimum possible norm of a relative coefficient correction solving the entire inserted source is exactly $\alpha\Lambda_\nu(P)$, and a finite minimum is attained. The case $\alpha=0$ has the trivial solution $u=0$.

Necessity follows from $|\nu(uF)|\le\|u\|_\infty\nu(|F|)$. For sufficiency, map the image of $V$ in $L^1(\nu)$ to the real numbers by $F\mapsto-\alpha P(F)$. The bound in (3) makes this functional well defined and bounded by $\delta$. Real Hahn–Banach extends it to all of $L^1(\nu)$ with the same bound. The original measure is a countable discrete measure, so the dual is $L^\infty(\nu)$; its representing function gives (4).

If $\delta<1$, the measure

$$
\boxed{\nu'=\alpha P+(1+u)\nu}
\tag{5}
$$

is positive, discrete, thermally summable and exactly modular at the same charge and unit vacuum. Every old coefficient $d_i$ stays between $(1-\delta)d_i$ and $(1+\delta)d_i$. The support is the union of two locally finite supports. These facts preserve local finiteness and all thermal bounds. Equation (4) cancels the complete new crossing source for every evaluation; continuity gives full $S$ invariance, and integer spin gives $T$ invariance.

In particular,

$$
\boxed{\Lambda_\nu(P)<1}
\tag{6}
$$

installs the integer packet at unit strength in an actual positive-real modular spectrum. The donor measure $(1+u)\nu$ generally remains fractional. If a node of $P$ coincides with an original node, retain copy labels: the merged positive coefficient still contains the designated integer packet as a literal submeasure. The same proof permits an infinite integer frame packet with the stated convergence properties. It does not estimate (3) for such a packet.

This mechanism differs from adding a positive homogeneous modular reserve. The old coefficients change with both signs, and their complete source cancels that of $P$. It also differs from the existing derivative surgery: no integer control frame is assumed to prove (5). A nonzero completed change is compatible with the finite-Jordan-part rigidity theorem only because its signed changes may have infinite mass in both directions.

For nested finite test spaces $V_N$ exhausting $V$, the restricted norms satisfy

$$
\Lambda_{\nu,N}(P)\uparrow\Lambda_\nu(P).
\tag{7}
$$

Each finite norm is finite. Indeed, the [actual-support uniqueness theorem](continuous-integer-semigroup.md) makes restriction to $\operatorname{supp}\nu$ injective after exact null functions are removed. Choose a basis $F_1,\ldots,F_r$ and actual atoms $x_1,\ldots,x_r$ such that $M_{ji}=F_j(x_i)$ is invertible. With $d_i=\nu(\{x_i\})>0$ and $z=M^{-1}(P(F_j))_j$,

$$
\Lambda_{\nu,N}(P)\le\max_i\frac{|z_i|}{d_i}<\infty.
\tag{8}
$$

A physical function vanishing on the old support also vanishes below $g$ on every row by uniqueness and rowwise analyticity, so the quotient is well defined even for a newly permitted packet. Neither (8) nor the extra energy interval controls the supremum in (7). It may be infinite. Finite-level feasibility must not be substituted for (6).

## Directional capacity at a finite observation level

The same distinction is visible in a finite positive moment problem. Choose a finite response vector $k$, a hotter positive cost $h$ on $\Omega_{g'}$, and the exact sources

$$
b=\nu(k),\qquad B=\nu(h),\qquad
p=P(k),\qquad c=P(h)>0.
\tag{9}
$$

Require $k/h\to0$ on the physical cone. Let $X$ be either the whole old domain $\Omega_g$ or the actual discrete support of $\nu$, and let

$$
\mathcal C_X=\operatorname{conv}
\left(\{0\}\cup\overline{\{k(x)/h(x):x\in X\}}\right).
\tag{10}
$$

This body is compact. The escaping limit is zero, and on a bounded energy interval there are only finitely many spin rows. A positive tail supported on $X$ with response $b-\alpha p$ and cost at most $B-\alpha c$ exists exactly when

$$
0\le\alpha\le B/c,\qquad
b-\alpha p\in(B-\alpha c)\mathcal C_X.
\tag{11}
$$

It can then be represented by a finite positive real measure. The exact largest planting scale is

$$
\alpha_X^*=
\min\left\{\frac Bc,\
\inf_{\substack{\ell\cdot k(x)\le h(x)\ (x\in X)\\
c-\ell\cdot p>0}}
\frac{B-\ell\cdot b}{c-\ell\cdot p}\right\}.
\tag{12}
$$

The infimum over no constraints is $+\infty$. Apply the polar inequalities to (11) to obtain
$\alpha(c-\ell\cdot p)\le B-\ell\cdot b$; constraints with nonpositive denominator impose no upper restriction. Conversely these inequalities recover (11) by closed convex separation.

If the radius-$\rho$ ball around $y=b/B$ in the response span lies in $\mathcal C_X$, then

$$
\boxed{\alpha_X^*\ge
\frac{B\rho}{\|p-cy\|+\rho c}.}
\tag{13}
$$

Indeed, the displaced normalized source differs from $y$ by
$\alpha(cy-p)/(B-\alpha c)$. In particular, $c<B$ and
$\|p-cy\|\le\rho(B-c)$ suffice for unit planting at this level.

Such a positive radius exists for either choice of $X$. The actual normalized columns span the full physical response space by support uniqueness, and the probability $h\,d\nu/B$ has a barycenter in the relative interior of their compact convex hull. New-band columns lie in the same span by rowwise analyticity. The radius is qualitative and input dependent.

Equation (12) pays both the response direction and the thermal cost of the packet. Radial slack alone does not do so. Equations (11)–(13) are finite cost-cap statements; they neither prove unit capacity nor provide an all-level discrete completion. In contrast, (3)–(6) preserve the original discrete support in the donor part and impose the full crossing system at once.

## Exponential cumulative cost of using the new band

A separate necessary condition explains why ordinary bounded-discrepancy rounding cannot create a macroscopic lower-band reserve.

Let $\widetilde\nu$ be any other positive canonical spectrum at the same charge with gap at least $g'$. Define the rowwise cumulative difference

$$
D_J(E)=
\widetilde\nu_J([|J|,E])-\nu_J([|J|,E]),
\qquad
D_-=\sup_{\substack{J\in\mathbb Z\\E\ge\max(g,|J|)}}
(-D_J(E))_+.
\tag{14}
$$

The quantity $D_-$ may be infinite. It measures cumulative deficits, not total variation and not relative coefficient size.

Assume $2\pi g'>3/2$ and choose any $Y>1$. This ensures the usual thermal cost

$$
h_Y(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}
\tag{15}
$$

is positive and strictly decreasing on all relevant support. Both spectra have the same exact cost $B_Y(a)$, including the vacuum null factors. Stieltjes integration by parts therefore gives

$$
0=-\sum_J\int_{\max(g',|J|)}^\infty h_Y'(E)D_J(E)\,dE.
\tag{16}
$$

The identity is justified separately for the two positive spectra, whose thermal costs are finite. The weighted integral of $|D_J|$ is consequently summable. Below $g$ the original spectrum is empty, so $D_J\ge0$ there.

Every atom of $\widetilde\nu$ at $x<g$ contributes its multiplicity times $h_Y(x)-h_Y(g)$ to the nonnegative part of (16). Above $g$, the negative part is bounded by $D_-$. It follows that

$$
\boxed{
\sum_{\substack{(x,J)\in\operatorname{supp}\widetilde\nu\\x<g}}
\widetilde d_{x,J}\,[h_Y(x)-h_Y(g)]
\le D_-\,\Sigma_Y(g),
\qquad
\Sigma_Y(g)=\sum_{J\in\mathbb Z}h_Y(\max(g,|J|)).
}
\tag{17}
$$

The sum on the left is finite by local finiteness. This is a necessary all-spin donor budget for new lower primaries, with no restriction on the remainder's locations or multiplicities.

For $\alpha=2\pi/Y$,

$$
\Sigma_Y(g)\le
e^{-\alpha g}
\left(2\lfloor g\rfloor+1+
\frac{2}{1-e^{-\alpha}}\right).
\tag{18}
$$

The exact sum is $A_\alpha(g)-Y A_{2\pi Y}(g)$, where
$A_\lambda(g)=(2\lfloor g\rfloor+1)e^{-\lambda g}
+2e^{-\lambda(\lfloor g\rfloor+1)}/(1-e^{-\lambda})$.

Now take a sequence with $g_a/a\to\kappa>0$, with the new allowed gap bounded below by another fixed positive multiple of $a$. If $\widetilde\nu_a$ contains even one integer unit at $x_a\le g_a-\varepsilon a$, where $0<\varepsilon<\kappa$, then (17)–(18) imply for every fixed $Y>1$

$$
\liminf_{a\to\infty}\frac{\log D_{-,a}}a
\ge\frac{2\pi\varepsilon}{Y}.
$$

Letting $Y\downarrow1$ after taking the limit gives

$$
\boxed{
\liminf_{a\to\infty}\frac{\log D_{-,a}}a
\ge2\pi\varepsilon.
}
\tag{19}
$$

Thus planting a unit a proportional distance below the old gap requires an exponentially large cumulative deficit somewhere in the old spectral rows. With only polynomial cumulative discrepancy, a new unit may penetrate only $O(\log a)$ below the old gap. Subexponential discrepancy permits no fixed proportional penetration.

This does not obstruct a general integerization or equality of asymptotic slopes. A desired integer spectrum may retain the old gap, and a globally coordinated construction may have enormous cumulative count changes while its thermal error is small. In particular, bounded relative coefficient change in (4) is compatible with exponential $D_-$, because the original counts are themselves large. What (19) rules out is treating the entire newly permitted band as a freely available integer reserve while retaining the $O(1)$ rowwise count discrepancy of ordinary quantile rounding.

## What a finite new band can repair in a derivative frame

At a fixed charge, any integer packet in a bounded energy band has only finitely many distinct nodes and finite total multiplicity. Its derivative observations therefore add a finite-rank operator. This yields an exact limitation for the bounded full-frame approach.

Let $\mathcal H$ be the physical trace Hilbert space of the source-frame construction. Suppose the existing tail observations define a bounded operator
$T:\mathcal H\to\ell^2$. Let a finite packet in the allowed band give

$$
Sf=(\sqrt{w_i}\,\partial_E f(y_i,J_i))_{i=1}^N,
\qquad w_i>0.
\tag{20}
$$

The weights include the chosen multiplicities and movement scales.

**Finite-band completion criterion.** Some such finite packet gives a full lower frame bound

$$
\|f\|_{\mathcal H}^2
\le K\bigl(\|Tf\|_2^2+\|Sf\|_2^2\bigr)
\tag{21}
$$

if and only if both of the following hold:

* $T$ has closed range and a finite-dimensional kernel.
* The derivative evaluations at allowed interior band nodes separate $\ker T$.

Necessity of the second condition is immediate. For the first, (21) bounds $T$ below on $\ker S$, a finite-codimensional subspace. This implies finite-dimensional kernel and closed range. For a direct proof of closed range, if no lower bound held on $(\ker T)^\perp$, take unit vectors there with $Tf_n\to0$. Their projections to $(\ker S)^\perp$ have a convergent subsequence. Applying the lower bound on $\ker S$ to their differences shows that the whole subsequence is Cauchy. Its limit would be a unit vector in both $\ker T$ and its orthogonal complement, a contradiction.

For sufficiency, let $K_0=\ker T$. Closed range supplies $c>0$ with
$\|Tv\|\ge c\|v\|$ on $K_0^\perp$. If the allowed evaluations separate the finite-dimensional $K_0$, at most $\dim K_0$ of them can be selected to be jointly injective there. For the resulting $S$, put
$\beta=\inf_{\|u\|=1,u\in K_0}\|Su\|>0$ and $M=\|S\|$. Decomposing $f=u+v$ gives

$$
\|v\|\le c^{-1}\|Tf\|,
\qquad
\beta\|u\|\le\|Sf\|+(M/c)\|Tf\|.
$$

Hence one explicit constant is

$$
K=\beta^{-2}+c^{-2}(1+M/\beta)^2.
\tag{22}
$$

If $\ker T=0$, the original bound $K=c^{-2}$ suffices without any new packet.

Equivalently, a finite packet cannot repair an essential loss of the tail lower bound. If there are unit vectors $f_n\rightharpoonup0$ with $Tf_n\to0$, every finite-rank $S$ also has $Sf_n\to0$, contradicting (21). Very large but finite packet multiplicities do not change this conclusion. The number of added nodes may grow with charge; at each fixed charge it remains finite while the physical test order is unbounded.

This criterion concerns bounded full-frame operators. It does not exclude a source-specific inverse, the unbounded observation formulation in source-range collapse, or a new infinite control packet. Nor does it show that the actual tail operator has such an essential defect. It identifies exactly which missing frame property cannot be supplied solely by a bounded new band.

## A conditional transfer with the original gap in the source bound

The planting and frame criteria fit a concrete positive construction without an initially integer tail.

Suppose an integer packet $P$ on $\Omega_{g'}$ satisfies (6). Choose the actual bounded relative correction from (4) and write the resulting canonical spectrum as

$$
\nu'=P+\sigma,\qquad \sigma=(1+u)\nu.
\tag{23}
$$

The donor part $\sigma$ still has gap at least the original $g$. Quantile-round it row by row to an integer counting measure $Q$, retaining the labeled packet $P$. Cumulative-floor rounding gives a rowwise CDF error bounded by one, and preserves local finiteness, physical support and every thermal sum. The preliminary spectrum $P+Q$ is integral.

Use the trace weight

$$
W_J(E)=(1+E)^s
\exp\!\left[2\pi\theta\sqrt a
\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right],
\qquad s>6,\quad0<\theta<1.
$$

The entire modular error is $b=Q-\sigma$ on physical tests. Integration by parts and Cauchy–Schwarz give

$$
\|b\|_{\mathcal H_W^*}\le D_g,\qquad
D_g^2=\sum_J\int_{\max(g,|J|)}^\infty W_J(E)^{-1}\,dE.
\tag{24}
$$

The lower limit is the old gap $g$, because the planted packet is unchanged during this rounding. This is the useful distinction from simply rounding a newly formed lower-gap background.

Assume the actual integer nodes of $P+Q$ admit a bounded full derivative frame with right inverse norm at most $\sqrt K$, safe movement radius $r_*$, and nonlinear curvature bound $C_2$ in the notation of the finite coefficient surgery theorem. For a finite new-band packet, (21)–(22) describe precisely when it can complete the rounded tail frame. If

$$
\boxed{
2\sqrt K D_g\le r_*,
\qquad
4K C_2D_g<1,
}
\tag{25}
$$

the same contraction, now applied to the complete rounding source $b$, moves integer atoms to give an exact admissible integer spectrum with gap at least $g'$. Positivity, local finiteness and thermal convergence follow from the safe bounded movements. The fixed unit vacuum follows from cancellation of all physical crossing equations.

For $g=\kappa a$, the existing source estimate yields

$$
D_g\le
\exp[-\pi\theta\sqrt{2\kappa}\,a+o(a)].
\tag{26}
$$

No corresponding bound for $K,C_2,r_*$ or $\Lambda_\nu(P)$ is proved here. Equations (6), (21) and (25) are additional actual-input conditions, not consequences of gap loss. They retain the cost of planting, the complete physical frame, the new boundary in the safe movement scales, and the entire all-level source.

The remaining problem is now separated into two concrete tasks: plant an integer packet by a uniform upper bound on the actual-support norm (3), and prove that the resulting rounded tail plus packet has enough control to satisfy (25). A finite lower band can repair only a finite-dimensional frame defect; an essential tail defect needs an infinite reserve or a different source-specific mechanism. The thermal count bound (19) further requires large coordinated donor changes whenever the reserve uses a macroscopic part of the new band. None of these quantitative steps is established for arbitrary near-optimal real spectra, so no integral-versus-real slope equality or improved spectral sequence is claimed.

