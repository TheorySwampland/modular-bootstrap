# Correlated integer replacement and its complete response

The long-band initialization admits substantially better correlated integer replacements than a total-mass estimate suggests. Starting from the actual measure, midpoint quantile rounding followed by small motions of its unit atoms matches all half-thermal polynomial moments through degree $\lfloor a/5\rfloor$. The construction permits arbitrary real row masses, rounds each to the nearest integer, and does not replace the original measure by a synthetic Gaussian representation. Its transport cost after removing the resulting bounded mass defect has exponential rate $11.791070283\ldots$, half the rate obtained from a reserved-fraction polynomial correction. The complete modular response, including the threshold anchor and the mass defect, is bounded in terms of that cost and an explicit inverse-and-anchor factor.

This is not a completed initialization. At cutoff $C=10a$, the remaining factor must have exponential rate less than $10.344873338\ldots$ per $a$ for the displayed estimate to close. The accepted qualitative inverse theorem gives a finite exponential rate without this numerical upper bound. Exact deflation removes that factor, but the current moment reserve does not justify the additional exact design constraints. A separate [deflation calculation](deflation.md) proves both that statement and a rigorous obstruction to the earlier raw-kernel uniform-approximation route.

The [entry](../ENTRY.md) was read in full. The input moments and their canonical mass cap are those of [the actual-input reserve](input-reserve.md). The complete repair, finite-measure inverse, and threshold normalization are taken from [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The unit-weight theorem used in the comparison construction is the accepted [Appendix C](../input/paper/appendices/C-integer-moments.tex), based on [Kane's interval design theorem](https://arxiv.org/abs/1112.4900). Results derived here have not received a separate independent review.

## Quantile error and an ordinary-moment comparison

Let $\sigma$ be a positive measure on an interval $I=[L,V]$ with integer mass $M$. Its midpoint-quantile measure $Q_0$ consists of one unit atom at each quantile $j-1/2$, $1\le j\le M$. Repeated positions are allowed, including at atoms of $\sigma$. For every $x\in I$,

\[
\left|Q_0([L,x])-\sigma([L,x])\right|\le\frac12.
\tag{1}
\]

Consequently, for every absolutely continuous $f$,

\[
\left|\int f\,d(Q_0-\sigma)\right|
\le\frac12\operatorname{Var}_I f,
\qquad
W_1(Q_0,\sigma)\le\frac{V-L}{2}.
\tag{2}
\]

Here $W_1$ is the unnormalized one-dimensional transport cost for equal-mass positive measures. Equation (2) follows either by integration by parts against the cumulative difference or by the monotone transport formula. It is independent of the size of $M$.

For an arbitrary real mass $m_\sigma$, choose $M=\lfloor m_\sigma+1/2\rfloor$ and the same quantiles $j-1/2$, $1\le j\le M$. They are defined because $M-1/2\le m_\sigma$. Equation (1) still holds. With $\delta=M-m_\sigma$, one has $|\delta|\le1/2$ and the precise integration-by-parts bound

\[
\left|\int f\,d(Q_0-\sigma)-\delta f(V)\right|
\le\frac12\operatorname{Var}_I f.
\tag{2a}
\]

The signed measure $Q_0-\sigma-\delta\delta_V$ has zero total mass and cumulative integral norm at most $(V-L)/2$. This formulation remains valid when $\delta<0$; it does not regard a signed mass adjustment as a positive transport measure.

In the integer-mass case there is a simple exact ordinary-polynomial variant. Suppose

\[
\int p\,d\sigma\ge\beta\operatorname{Var}_I p
\quad(p\in\Pi_N,\ p\ge0\text{ on }I),\qquad \beta>2.
\tag{3}
\]

Set $m=\lfloor M/\beta\rfloor+1$, and quantile-round $(1-m/M)\sigma$ to $M-m$ unit atoms. The remaining degree-$N$ functional has integer mass $m$ and variation reserve strictly greater than $1/2$, since its value on a nonnegative polynomial is at least

\[
\left(\frac{m\beta}{M}-\frac12\right)\operatorname{Var}_I p.
\]

The accepted unit-weight theorem supplies the other $m$ atoms. The resulting exact degree-$N$ design $Q$ obeys

\[
\sup_x|(Q-\sigma)([L,x])|\le m+\frac12
\le\frac M\beta+\frac32.
\tag{4}
\]

The assumption $N\ge1$ implies $M\ge2\beta$ by testing the two affine ramps; hence $m\le M$. This proves the construction without assuming that $\sigma$ has a density.

For the reserve already proved on $[a,9a]$, with $N=\lfloor2a/5\rfloor$, the rates are

\[
b_*:=\frac{39\pi}{8}-\frac25\log20
=14.1169712768\ldots,
\qquad
d_*:=12\pi-b_*=23.5821405662\ldots.
\tag{5}
\]

Thus (4), together with the canonical mass cap, gives a discrepancy bound of order $\operatorname{poly}(a)e^{d_*a}$. The rate $d_*$ exceeds $7\sqrt{10}$ by $1.4461969450\ldots$. This particular sufficient estimate does not close at $C=10a$, even after replacing the inverse-and-anchor factor by a polynomial. It is a limitation of this estimate, not a lower bound on the best possible design residual.

## A design obtained by moving the actual quantile atoms

Fix a row $|J|\le a/2$ and let $\sigma$ be its positive measure on $[a,9a]$, with arbitrary real mass $m_\sigma$. Put $V=9a$, $M=\lfloor m_\sigma+1/2\rfloor$, $\delta=M-m_\sigma$, and

\[
\alpha_* =\frac{31\pi}{8},\qquad
n=N+1,\qquad N=\lfloor a/5\rfloor,
\qquad s(E)=2E/a-8.
\tag{6}
\]

Let $\ell_0,\ldots,\ell_N$ be the orthonormal Legendre basis on $[-1,1]$, and write $\ell(s)$ for its column vector. The actual-input reserve through degree $2N$ implies the quadratic inequality

\[
\int e^{-\pi E}p(s(E))^2\,d\sigma(E)
\ge\frac{e^{\alpha_*a}}{1280}
\int_{-1}^{1}p(s)^2\,ds
\qquad(p\in\Pi_N).
\tag{7}
\]

Indeed, apply the positive Gaussian-anchor representation to $p^2$, using Gaussian exactness. The anchors in that representation are used only to prove (7); no atoms of $\sigma$ are removed or relocated to those anchors.

Let $Q_0=\sum_{i=1}^M\delta_{E_i}$ be the quantile measure in (1). Its thermal Gram matrix is

\[
G=\sum_{i=1}^M e^{-\pi E_i}\ell(s(E_i))\ell(s(E_i))^{\mathsf T}.
\tag{8}
\]

For all sufficiently large $a$,

\[
G\succeq\frac{e^{\alpha_*a}}{2560}I.
\tag{9}
\]

Here and below a polynomial factor in $a$ may depend on the fixed input-gap parameter but has degree independent of $a$ and of the input spectrum. To prove (9), a polynomial of unit $L^2[-1,1]$ norm has core supremum at most $n/\sqrt2$, by the Legendre reproducing kernel. Chebyshev extrapolation to $s\in[-10,10]$ bounds its supremum by $\operatorname{poly}(a)20^N$. Markov's inequality bounds its derivative there by another polynomial factor times $20^N$. Equation (2a), applied to $e^{-\pi E}p(s(E))^2$, therefore gives

\[
\left|\int e^{-\pi E}p(s(E))^2\,d(Q_0-\sigma)\right|
\le\operatorname{poly}(a)e^{-\pi a}20^{2N}.
\tag{10}
\]

The additional endpoint term in (2a) is at most $\operatorname{poly}(a)e^{-9\pi a}20^{2N}$ and is included in (10). Its rate is strictly smaller than $\alpha_*$, uniformly in $p$, proving (9).

Use the primitive basis

\[
F_l(E)=\int_V^E e^{-\pi t/2}\ell_l(s(t))\,dt,
\qquad 0\le l\le N.
\tag{11}
\]

With the constant function included on both sides, this basis spans the same space as the half-thermal polynomials:

\[
\operatorname{span}\{1,F_0,\ldots,F_N\}
=\operatorname{span}\{1,e^{-\pi E/2}p(E/a):p\in\Pi_N\}.
\]

To see this, differentiation on the half-thermal polynomial space acts on its polynomial part as $T=(2/a)D_s-\pi/2$, an invertible triangular operator. If $q_l=T^{-1}\ell_l$, then

\[
F_l(E)=e^{-\pi E/2}q_l(s(E))-e^{-\pi V/2}q_l(10).
\tag{11a}
\]

Because the integer count differs from the source mass by $\delta$, the exact target for the primitive residual is $-\delta e^{-\pi V/2}q_l(10)$. This endpoint target is negligible at the rates below. In fact,

\[
q_l(10)=-\int_0^\infty e^{-\pi t/2}\ell_l(10+2t/a)\,dt,
\qquad
\|q(10)\|\le\operatorname{poly}(a)20^N.
\tag{11b}
\]

For the bound, Chebyshev extrapolation gives $\|\ell(s)\|\le\operatorname{poly}(a)e^{N\operatorname{arcosh}s}$ for $s\ge10$. Concavity yields $\operatorname{arcosh}(10+2t/a)\le\operatorname{arcosh}10+2t/(a\sqrt{99})$. Since $N\le a/5$, the integral in (11b) is bounded by a fixed constant times $\operatorname{poly}(a)20^N$. Thus no inverse-derivative exponential is needed even for the changed mass.

Define vectors

\[
v_i=e^{-\pi E_i/2}G^{-1/2}\ell(s(E_i)),
\qquad \sum_{i=1}^M v_i v_i^{\mathsf T}=I.
\tag{12}
\]

For $x\in\mathbb R^n$, move the $i$th unit atom to $E_i+v_i\cdot x$, giving $Q_x$. Define the adjusted error vector by

\[
\mathcal F_l(x)=\int F_l\,d(Q_x-\sigma)
+\delta e^{-\pi V/2}q_l(10).
\tag{12a}
\]

By (11a), vanishing of this vector is equivalent to exact half-thermal moments. At zero,

\[
D\mathcal F(0)=G^{1/2},
\qquad
\|\mathcal F(0)\|
\le\operatorname{poly}(a)e^{-\pi a/2}20^N.
\tag{13}
\]

The error estimate is (2a), now using $F_l(V)=0$ and the known derivatives $F_l'=e^{-\pi E/2}\ell_l$. The added target in (12a) has size at most $\operatorname{poly}(a)e^{-9\pi a/2}20^N$, smaller by $e^{-4\pi a}$ than the displayed bound. This is an estimate for rounding the original measure with its arbitrary real mass.

Consider the fixed-point map

\[
x\longmapsto-G^{-1/2}\mathcal F(0)
-G^{-1/2}\bigl[\mathcal F(x)-\mathcal F(0)-G^{1/2}x\bigr].
\tag{14}
\]

It maps a ball of radius

\[
R_a=\operatorname{poly}(a)
\exp\left[-\frac{\alpha_*+\pi}{2}a+N\log20\right]
\tag{15}
\]

into itself and is a contraction for large $a$. The following estimates supply the nonlinear control. For displacements of magnitude at most one, $s(E)$ lies in $[-11,11]$, so

\[
\sup_E\|F''(E)\|
\le S_a:=\operatorname{poly}(a)e^{-\pi a/2}22^N.
\]

Equation (12) gives $\sum_i(v_i\cdot x)^2=\|x\|^2$. Taylor's theorem and Cauchy–Schwarz then bound the nonlinear remainder by $S_a\|x\|^2/2$, and its derivative by $S_a\|x\|$. Moreover,

\[
\max_i\|v_i\|
\le\operatorname{poly}(a)
e^{-(\alpha_*+\pi)a/2}20^N.
\]

Thus all displacements in the ball are smaller than one, while
$\|G^{-1/2}\|S_aR_a$ decays exponentially. Increasing the fixed polynomial factor in (15) makes its first term at most $R_a/2$, completing the contraction proof.

The resulting integer measure $Q$ has mass $M$, differs from the source mass by at most $1/2$, and satisfies

\[
\int e^{-\pi E/2}p(E/a)\,dQ
=\int e^{-\pi E/2}p(E/a)\,d\sigma,
\qquad p\in\Pi_N.
\tag{16}
\]

Every atom remains within an exponentially small distance of its original quantile position. More precisely,

\[
\max_i|E_i^{\rm new}-E_i|
\le\operatorname{poly}(a)e^{-b_*a},
\qquad
\sum_i|E_i^{\rm new}-E_i|
\le\sqrt M\,R_a.
\tag{17}
\]

The first rate is the same $b_*$ as in (5), since $2N\le2a/5$. The second inequality is Cauchy–Schwarz and (12). The permitted support is $[a-\varepsilon_a,9a+\varepsilon_a]$, with the first bound in (17) as $\varepsilon_a$; it lies inside the cutoff $10a$, remains uncensored, and stays well above a fixed protected gap below $a$. Strict confinement to the original cell endpoints is not claimed.

Apply this construction in every selected spin row. The canonical cap bounds the aggregate rounded mass by $\operatorname{poly}(a)e^{12\pi a}$; the rounding adds only $O(a)$. For a compactly supported signed measure $\rho$ with zero total mass, write $\|\rho\|_{\rm KR}=\int_{\mathbb R}|\rho((-\infty,x])|\,dx$ for its cumulative integral norm. It equals $W_1$ for the difference of equal-mass positive measures. In the present case it is exactly $W_1(Q_J+(\delta_J)_-\delta_V,\sigma_J+(\delta_J)_+\delta_V)$, where $\delta_\pm=\max(\pm\delta,0)$. Summing (17) over $O(a)$ rows and using Cauchy–Schwarz yields

\[
\sum_J\|Q_J-\sigma_J-\delta_J\delta_V\|_{\rm KR}
\le\operatorname{poly}(a)e^{\gamma_*a},
\qquad
\boxed{\displaystyle
\gamma_* =\frac{57\pi}{16}+\frac15\log20
=11.7910702831\ldots=\frac{d_*}{2}.}
\tag{18}
\]

The $O(a^2)$ cost of the original quantile rounding is included. Equations (7)–(18) also apply to initialized positive measures satisfying the same Gram and mass bounds; the actual-input theorem supplies those hypotheses before any modification. No preliminary adjustment making the row masses integer is required. The bounded defects $\delta_J$ are retained in the complete response below.

## Transport bound for the complete repair

Let $\nu=\sum_J(Q_J-\sigma_J)$, with row mass defects $|\delta_J|\le1/2$, input energies in $[a-1,9a+1]$, and input spins $|J'|\le a/2$. Split $\nu=\bar\nu+\xi$, where $\xi=\sum_J\delta_J\delta_{(V,J)}$ and each row of $\bar\nu$ has zero mass. Write

\[
W=\sum_{J'}\|\bar\nu_{J'}\|_{\rm KR},\qquad
D=\sum_{J'}|\delta_{J'}|=O(a),\qquad C>9a+1.
\]

For all physical output points, differentiating the intact cosine kernel gives

\[
\left|\partial_{E'}R_{J,J'}(E,E')\right|
\le K\sqrt{E/a}\,[1+\log(2+aE)].
\tag{19}
\]

The estimate is uniform in the output spin. For each denominator $m$, the derivative of the product of cosines is bounded by

\[
K\sqrt{E/a}\min\left(\frac1m,\frac{\sqrt{aE}}{m^2}\right).
\]

Sum below and above $m\asymp\sqrt{aE}$. The arithmetic constant has zero energy derivative; the scalar rank-one correction has derivative $O(\sqrt{E/a})$. This proves (19) and preserves convergence of the differentiated series. Transport duality bounds $R\bar\nu$ by the derivative, while the compact-input kernel bound controls the $D$ units of signed endpoint mass. Thus

\[
|(R\nu)_J(E)|\le K W\sqrt{E/a}\,[1+\log(2+aE)]
+K D\sqrt{aE}\log(2+a).
\tag{20}
\]

Put $h=(R\nu)_{\le C}$ and $u=P_C^{-1}h$. The band integrals from the source imply

\[
\|h\|_{\mathcal H_C}\le\operatorname{poly}(a,C)(W+D),
\qquad
\|h\,d\omega\|_{\rm TV}\le\operatorname{poly}(a,C)(W+D).
\tag{21}
\]

In particular, the scalar row is integrable; (20) vanishes at least as $\sqrt E$. Use $u=h-R_Cu$ to obtain an $L^1$ bound rather than applying an invalid $L^2\to L^1$ embedding at the scalar origin:

\[
\|u\,d\omega\|_{\rm TV}
\le\operatorname{poly}(a,C)(1+\|P_C^{-1}\|)(W+D).
\tag{22}
\]

Let $\mathcal A_C$ be the source's normalized threshold anchor, and let $A_{C,J}(E)$ denote its complete exterior density, including the direct remote seed. Define

\[
A_C^* =\sup_{E>C,\,E>|J|}\frac{|A_{C,J}(E)|}{\sqrt E},
\qquad
\mathcal H_C=(1+\|P_C^{-1}\|)(1+A_C^*).
\tag{23}
\]

Both quantities are finite, and the accepted estimates imply $\mathcal H_C\le e^{K_0C}$ for some finite absolute $K_0$ and sufficiently large $C$. Keeping them explicit avoids absorbing the unknown anchor normalization into a numerical constant.

The mass defects contribute $t(\nu)=\sum_Jc_J\delta_J$, with $|t(\nu)|\le4\sqrt C D$. Retaining this extra threshold term, the complete exterior density is exactly

\[
r_C[\nu]=R\nu-R[u\,d\omega]
+[t(u\,d\omega)-t(\nu)]A_C.
\tag{24}
\]

The compact-input kernel estimate, the bound $|t(v)|\le4\sqrt C\|v\|_{\rm TV}$, and (20)–(23) now give the full bound

\[
\boxed{\displaystyle
\sup_{E>C,\,E>|J|}
e^{-7\sqrt{aE}}|r_{C,J}[\nu](E)|
\le\operatorname{poly}(a,C)\,
(W+D)\,\mathcal H_C\,e^{-7\sqrt{aC}}.}
\tag{25}
\]

The elementary logarithm and square-root factors in (20) are decreasing after multiplication by the displayed exponential once $aC$ is large, so the unbounded output range introduces no further exponential loss. Formula (24) shows explicitly that (25) pays the whole anchor and inverse cost, including the new threshold term from rounding each row mass. Since $D=O(a)$, all exponential rates in (18) and below are unchanged.

## The achieved budget and the missing estimate

For the actual-input integer designs (16), $C=ca$ with $c>9$, and large $a$, equations (18) and (25) yield

\[
\mathfrak E_a^{\rm half}\le\operatorname{poly}(a)\mathcal H_{ca}
\exp[(\gamma_*-7\sqrt c)a].
\tag{26}
\]

Here $\mathfrak E_a^{\rm half}$ takes the infimum over the integer designs satisfying (16). Its admissible moment space differs from the ordinary degree-$\lfloor2a/5\rfloor$ space in equation (22) of the input-reserve note; no identification of those two infima is made. An actual bound on the complete response is sufficient for initialization regardless of which auxiliary moments produced it.

At $c=10$ the available exponent is

\[
7\sqrt{10}-\gamma_*
=10.3448733380\ldots.
\tag{27}
\]

Thus any proven bound $\mathcal H_C\le e^{hC+o(C)}$ with $h<1.0344873338\ldots$ would make these particular replacements pay the $1/64$ initialization budget eventually. No such numerical bound is obtained from the accepted qualitative inverse theorem. Plain quantile rounding, without the exact moments (16), has polynomial $W$ and the corresponding sufficient coefficient $h<7/\sqrt{10}$; its exact full response is still subject to the same unbounded inverse-and-anchor factor.

The [deflation note](deflation.md) proves that matching the finitely many eigenfunctions of $P_C$ with eigenvalue below a fixed $\eta>0$, plus the single exact threshold-response function, replaces $\mathcal H_C$ in the response estimate by a polynomial times $\eta^{-1}$. The number of these eigenfunctions has a proved $O(C^2)$ upper bound. With that enlarged exact design space, the transport rate (18) would leave the strict margin (27). But (7) controls polynomial squares, not squares of the additional eigenfunctions; the current Gram argument does not extend to them. The deflation note gives an explicit general counterexample to inferring even one additional analytic moment from a large ordinary-polynomial reserve.

That note also proves that the actual raw scalar kernel on $[a,9a]$ has best ordinary-polynomial error at least $c a^{-1/3}$ at degree $\lfloor0.4a\rfloor$, using a Chebyshev coefficient near its first-denominator oscillation frequency. Hence the earlier mass-times-uniform-raw-approximation route cannot be repaired merely by removing the inverse exponential. This is not a counterexample to the complete response, whose Schur-complement term may cancel that coefficient, or to correlated integer choices such as (16).

The new unconditional construction is (7)–(18), and its complete response estimate is (25)–(26). The remaining quantitative choice is precise: control the actual inverse-and-anchor factor at the rate (27), or establish enough input reserve for exact or approximate deflation. Neither has been proved here, and no new asymptotic lower slope is claimed.
