# Physical tail obstruction to prefix rounding

## Status

Two rigorous obstructions prevent deriving a universal prefix-extension rule from a thermal cap and finite crossing feasibility alone. First, an actual positive real measure satisfying the vacuum crossing equations at two physical imaginary-axis points can lose every positive higher-energy completion after cumulative downward rounding of its newly protected prefix. This example exists for every sufficiently large real \(a\), for each fixed \(0<\kappa<6\), retains a unit atom at the exact gap \(b=\kappa a\), and obeys the canonical thermal cap with strict slack. Second, under a fixed thermal cap, the interior radius of the physical tail moment set admits exponentially decaying upper bounds both with a growing cutoff and with an increasing number of samples in a fixed interval.

These are statements about the finite-sample positive-real relaxation in [prefix reduction](../transport-lift/prefix-reduction.md). The counterexample source satisfies the actual vacuum equations at the two stated samples; it is not claimed to be a full modular spectrum. The conclusion excludes preserving the particular downward-rounded prefix and adding only positive mass above the cutoff. It does not exclude changing that prefix, transporting its energies, choosing another rounding rule, or finding a different integer spectrum. In particular, neither result bounds \(\kappa_*\).

## Tail coordinate

Use the problem's shifted energy \(E=\widehat E\), purity \(E\ge |J|\), and integer spin \(J\). At \(z=ti\), \(t>1\), the contribution of a nonvacuum primary to the S-crossing residual is \(-k_t(E)\), where

\[
k_t(E)=t^{-1/2}e^{-2\pi E/t}-t^{1/2}e^{-2\pi tE}.
\tag{1}
\]

The expression is independent of spin. Thus every spinful positive tail has the same imaginary-axis moment restrictions as its positive energy marginal. No parity assumption is used.

For \(t=2,3\) and \(E\ge1\), both \(k_t(E)\) are positive and strictly decreasing. Explicitly,

\[
\begin{aligned}
k_2(E)&=2^{-1/2}e^{-\pi E}(1-2e^{-3\pi E}),\\
k_3(E)&=3^{-1/2}e^{-2\pi E/3}(1-3e^{-16\pi E/3}),\\
k'_2(E)&={\pi\over\sqrt2}e^{-\pi E}(-1+8e^{-3\pi E})<0,\\
k'_3(E)&={2\pi\over3\sqrt3}e^{-2\pi E/3}(-1+27e^{-16\pi E/3})<0.
\end{aligned}
\tag{2}
\]

Define

\[
r(E)={k_2(E)\over k_3(E)}
=\sqrt{3\over2}e^{-\pi E/3}
{1-2e^{-3\pi E}\over1-3e^{-16\pi E/3}}.
\tag{3}
\]

This ratio is strictly decreasing on \([1,\infty)\). Indeed,

\[
{d\over dE}\log r(E)
=-{\pi\over3}
 +{6\pi e^{-3\pi E}\over1-2e^{-3\pi E}}
 -{16\pi e^{-16\pi E/3}\over1-3e^{-16\pi E/3}}
\le-{\pi\over3}+{6\pi e^{-3\pi}\over1-2e^{-3\pi}}<0,
\tag{4}
\]

where the last inequality follows from \(20e^{-3\pi}<1\).

Consequently, for any nonzero positive tail \(\rho\) supported on \(E>H\ge1\), with finite \(k_3\) moment,

\[
0< {\int k_2\,d\rho\over\int k_3\,d\rho}<r(H).
\tag{5}
\]

The ratio is a \(k_3\)-weighted average of the strictly smaller values \(r(E)\). The strict support boundary matters only for the strict inequality; the closed half-space restriction below also holds for the closure of the tail moment cone.

Set

\[
\ell_H(x_2,x_3)=x_2-r(H)x_3.
\tag{6}
\]

Every positive tail moment vector has \(\ell_H\le0\). A deficit \(w\) with \(\ell_H(w)>0\) therefore lies outside this cone, regardless of how much thermal budget is allowed. Its distance from the cone is at least

\[
\operatorname{dist}_\infty(w,\mathcal C_H)
\ge {\ell_H(w)\over1+r(H)},
\qquad
\operatorname{dist}_2(w,\mathcal C_H)
\ge {\ell_H(w)\over\sqrt{1+r(H)^2}}.
\tag{7}
\]

Here \(\mathcal C_H\) is the cone of finite moment vectors of positive tails supported above \(H\). The bounds follow by applying the linear functional to the difference between \(w\) and any feasible vector, using its respective dual norms.

## Actual rounding deficit

The simplest source has a scalar atom of noninteger weight \(d=N+\theta\), \(N\in\mathbb Z_{\ge0}\), \(0<\theta<1\), at \(1\le e<H\). If all preceding scalar mass is integer, cumulative downward rounding replaces \(d\) by \(N\). To preserve the source's two crossing values, a new positive tail above \(H\) would have to provide

\[
w=\theta(k_2(e),k_3(e)).
\tag{8}
\]

But

\[
\ell_H(w)=\theta k_3(e)(r(e)-r(H))>0.
\tag{9}
\]

This is a rounding residual of a physical positive measure, rather than an arbitrary analytic function. The next construction makes its prescribed crossing values precisely the vacuum targets and removes exceptional parameter values where a single coefficient happens to be an integer.

## Vacuum-feasible source

**Proposition.** Fix \(0<\kappa<6\) and \(s=1/4\). For every sufficiently large real \(a\), there exist a finite positive scalar measure \(\mu\) and a cutoff \(H\) with all of the following properties, using the canonical cap \(M=M_{a,b,4}(0)\) from [integer compactness](../../output/integer-compactness.md#two-temperature-estimate).

* \(\mu\) is supported in the pure domain \(E\ge b=\kappa a\) and has a unit gap atom at \(E=b\).
* The fixed unique vacuum together with \(\mu\) has zero crossing residual at \(2i\) and \(3i\).
* \(P_\mu(s)<M\). A prefix below the two additional atoms is already an integer prefix with the gap pin.
* Cumulative downward rounding of \(\mu\) through \(H\) preserves the unit gap atom and decreases its thermal transform. Nevertheless, no positive real tail supported on \(E>H\), even with unlimited cap, restores both crossing equations.

**Proof.** The vacuum contribution at \(ti\) is

\[
v_t(a)=\sqrt t\,e^{2\pi at}(1-e^{-2\pi t})^2
-{1\over\sqrt t}e^{2\pi a/t}(1-e^{-2\pi/t})^2.
\tag{10}
\]

After inserting the unit scalar gap atom, the remaining positive moment target is

\[
B_t(a)=v_t(a)-k_t(\kappa a),\qquad t=2,3.
\tag{11}
\]

Write \(Q_t=(1-e^{-2\pi t})^2\). As \(a\to\infty\),

\[
B_t(a)\sim\sqrt t\,Q_t e^{2\pi ta},\qquad
{B_2(a)\over B_3(a)}
\sim\sqrt{2\over3}{Q_2\over Q_3}e^{-2\pi a}.
\tag{12}
\]

For all sufficiently large \(a\), \(b\ge1\), both targets are positive, and

\[
0<{B_2(a)\over B_3(a)}<r(b),
\tag{13}
\]

because \(r(b)\sim\sqrt{3/2}\,e^{-\pi\kappa a/3}\) and \(\kappa<6\). The strictly decreasing ratio \(r\), with limit zero, supplies a unique \(e=e(a)>b\) with

\[
r(e)={B_2(a)\over B_3(a)}.
\tag{14}
\]

A single positive coefficient \(d=B_3/k_3(e)\) then gives \(d k_t(e)=B_t\). In particular,

\[
e(a)=6a+{3\over\pi}\log\!\left({3Q_3\over2Q_2}\right)+o(1),
\qquad
d(a)\sim {27\over4}{Q_3^3\over Q_2^2}e^{10\pi a}.
\tag{15}
\]

To obtain a definite rounding obstruction even when \(d\) is an integer, take \(e_+=e+1\) and choose \(\max(b,e-1)<e_-<e\) sufficiently close to \(e\). Since

\[
r(e_-)>r(e)>r(e_+),
\]

there are unique positive \(d_-,d_+\) satisfying

\[
d_-k_t(e_-)+d_+k_t(e_+)=B_t,\qquad t=2,3.
\tag{16}
\]

For example, setting \(r_\pm=r(e_\pm)\) and \(r_*=B_2/B_3\),

\[
d_-k_3(e_-)=B_3{r_*-r_+\over r_--r_+},
\qquad
d_+k_3(e_+)=B_3{r_--r_*\over r_--r_+}.
\tag{17}
\]

As \(e_-\uparrow e\), the second weight tends to zero while remaining positive. Thus choose \(e_-\) so that \(0<d_+<1\), and set

\[
\mu=\delta_{(b,0)}+d_-\delta_{(e_-,0)}+d_+\delta_{(e_+,0)}.
\tag{18}
\]

Equation (16) verifies the actual vacuum crossing equations exactly. Choose any \(H>e_+\). The prefix through any \(H_0\in[b,e_-)\) is the integer unit gap atom. All atoms are pure and scalar.

The source obeys the prescribed canonical cap, rather than only a cap chosen to fit its mass. Indeed, for \(E\ge1\),

\[
{e^{-\pi E/2}\over k_3(E)}
={\sqrt3\,e^{\pi E/6}\over1-3e^{-16\pi E/3}}.
\tag{18a}
\]

Since \(e_\pm\le e+1\), positivity and (16) give

\[
\begin{aligned}
P_\mu(1/4)
&\le e^{-\pi b/2}+C_0 B_3(a)e^{\pi e(a)/6},\\
C_0&={\sqrt3\,e^{\pi/6}\over1-3e^{-16\pi/3}},
\end{aligned}
\tag{18b}
\]

which is \(O_\kappa(e^{7\pi a})\) by (12) and (15). Meanwhile,

\[
M_{a,b,4}(0)
={2v_4(a)\over1-4e^{-(15\pi/2)b}}
\sim4Q_4e^{8\pi a}.
\tag{18c}
\]

For fixed \(\kappa>0\), the denominator is positive for all sufficiently large \(a\), and (18b) divided by (18c) tends to zero. Increasing the threshold in \(a\) therefore ensures \(P_\mu(1/4)<M_{a,b,4}(0)\). This argument is uniform over the permitted choice of \(e_-\) and uses no crossing equation at \(4i\).

Now let

\[
N=\lfloor d_-\rfloor,\qquad
\theta=d_--N\in[0,1),\qquad
q=\lfloor\theta+d_+\rfloor\in\{0,1\}.
\tag{19}
\]

Cumulative downward rounding, starting after the unit gap atom, produces the integer prefix

\[
I=\delta_{(b,0)}+N\delta_{(e_-,0)}+q\delta_{(e_+,0)}.
\tag{20}
\]

The rounding deficit in positive moment coordinates is

\[
\Delta_t=B_t-\int k_t\,d(I-\delta_{(b,0)})
=\theta k_t(e_-)+(d_+-q)k_t(e_+).
\tag{21}
\]

If \(q=0\), this is a nonzero positive combination and

\[
\Delta_t>0,\qquad {\Delta_2\over\Delta_3}\ge r(e_+)>r(H).
\tag{22}
\]

If \(q=1\), then \(\theta\ge1-d_+>0\). Since each \(k_t\) is strictly decreasing,

\[
\Delta_t\ge(1-d_+)\bigl(k_t(e_-)-k_t(e_+)\bigr)>0.
\tag{23}
\]

The negative second coefficient must be retained in the argument; cumulative rounding need not round each atom downward separately. Nevertheless,

\[
\Delta_2-r(e_-)\Delta_3
=(d_+-1)k_3(e_+)\bigl(r(e_+)-r(e_-)\bigr)>0.
\tag{24}
\]

Thus \(\Delta_2/\Delta_3>r(e_-)>r(H)\) in this case as well. A new positive tail would need moment vector \((\Delta_2,\Delta_3)\), which violates (5). This excludes every positive higher-energy completion, without using the cap constraint.

Cumulative downward rounding decreases every finite thermal transform by the positive cumulative-integral identity in [prefix reduction](../transport-lift/prefix-reduction.md#thermal-cap-and-transport-estimate). Hence the rounded prefix still obeys the same strictly slack cap and retains the unit gap atom. This completes the proof. ∎

The proposition is not a counterexample to the all-stage hierarchy: it has only two exact samples, and a prescribed rounding operation makes a bad prefix. It shows that a feasible real tail, a common cap, a fixed exact gap pin, and cumulative rounding do not by themselves imply a valid next prefix. The value \(6\) is a feature of these chosen temperatures and this witness, not a proposed existence interval for the target problem.

## Cutoff-dependent interior radius

Fix \(0<s<1/3\) and a thermal tail budget \(M>0\). Let

\[
C_{H,2}(M)=\left\{\left(\int k_2\,d\rho,\int k_3\,d\rho\right):
\rho\ge0,\ E>H,\ P_\rho(s)\le M\right\},\qquad H\ge1.
\tag{25}
\]

Using \(d\gamma=e^{-2\pi sE}d\rho\), this is the set of moments of the thermally normalized features \(e^{2\pi sE}(k_2(E),k_3(E))\) under a positive measure of total mass at most \(M\). It has full affine span \(\mathbb R^2\): zero and the cap-normalized vectors at any two distinct energies are noncollinear by strict monotonicity of \(r\).

Every \((x,y)\in C_{H,2}(M)\) lies in the triangle

\[
0\le x\le r(H)y,\qquad 0\le y\le Y_H,
\qquad
Y_H={M\over\sqrt3}e^{-2\pi(1/3-s)H}.
\tag{26}
\]

The zero-centered interior radius is exactly zero. More strongly, the radius \(R_2\) of any Euclidean ball contained in this set, at any center, satisfies

\[
\boxed{
R_2\le {Y_Hr(H)\over1+r(H)+\sqrt{1+r(H)^2}}
\sim {M\over2\sqrt2}e^{-2\pi(1/2-s)H}
\quad(H\to\infty).}
\tag{27}
\]

The displayed expression is the inradius of the containing right triangle with vertices \((0,0),(0,Y_H),(r(H)Y_H,Y_H)\): divide twice its area by its perimeter. Inclusion gives the upper bound. The asymptotic concerns this upper bound, not the unknown exact inradius of \(C_{H,2}(M)\). Therefore even a strictly interior feasible tail cannot have a cutoff-independent absolute correction margin under the one fixed thermal budget.

## Sample-dependent interior radius

There is a stronger loss of margin as the number of samples increases, even with a fixed cutoff. Fix \(s=1/4\), \(H\ge1\), \(M>0\), and any \(n\ge2\) distinct real temperatures

\[
t_1,\ldots,t_n\in[2,9/4].
\tag{28}
\]

These are genuine physical samples in the same lens \(\Omega_s\), since both \(t_j\) and \(1/t_j\) exceed \(s\). Define the positive tail set

\[
C_{H,n}(M)=\left\{\left(\int k_{t_j}\,d\rho\right)_{j=1}^n:
\rho\ge0,\ E>H,\ P_\rho(s)\le M\right\}.
\tag{29}
\]

Let \(R_\infty(C)\) and \(R_2(C)\) denote the supremum of radii of balls contained in \(C\), allowing any center, in the indicated norm. Then

\[
\boxed{
\begin{aligned}
R_\infty(C_{H,n}(M))
&\le {4AM\over3}\,e^{-2\pi\delta H}\,4^{-(n-1)},\\
R_2(C_{H,n}(M))
&\le {4AM\sqrt n\over3}\,e^{-2\pi\delta H}\,4^{-(n-1)},\\
A&=\sqrt{8\over13}+\sqrt{21\over8},\qquad
\delta={11\over84}.
\end{aligned}}
\tag{30}
\]

This does not exploit repeated samples or redundant coordinates. The set has full affine dimension \(n\), as verified below. The bounds hold for any distinct samples in this interval, including an arbitrary nested sequence.

**Proof.** In thermal mass coordinates, the analytic feature is

\[
f(t,E)=e^{2\pi sE}k_t(E)
=t^{-1/2}e^{-2\pi(1/t-s)E}
-t^{1/2}e^{-2\pi(t-s)E}.
\tag{31}
\]

Use the principal square root in the complex disk

\[
|t-c|\le R,\qquad c={17\over8},\quad R={1\over2}.
\tag{32}
\]

On this disk,

\[
\operatorname{Re}t\ge{13\over8},\qquad
{13\over8}\le|t|\le{21\over8},\qquad
\operatorname{Re}{1\over t}\ge{8\over21}.
\tag{33}
\]

The last inequality follows by inverting the disk: its reciprocal is the disk centered at \(c/(c^2-R^2)\) with radius \(R/(c^2-R^2)\), whose left edge is \(1/(c+R)=8/21\). It follows that, uniformly for \(E>H\),

\[
|f(t,E)|\le A e^{-2\pi\delta E}\le A e^{-2\pi\delta H}.
\tag{34}
\]

Indeed, the two real exponential rates after subtracting \(s\) are at least \(8/21-1/4=\delta\) and \(13/8-1/4>\delta\), and the two square-root prefactors sum to at most \(A\).

Let \(p_{n-2}(t,E)\) be the degree \(n-2\) Taylor polynomial in \(t-c\). Every sample obeys \(|t_j-c|\le1/8=R/4\). The Cauchy coefficient estimate and a geometric sum give

\[
\max_j|f(t_j,E)-p_{n-2}(t_j,E)|
\le {4A\over3}e^{-2\pi\delta H}4^{-(n-1)}
=:\epsilon_{H,n}.
\tag{35}
\]

Choose a nonzero real vector \(u\in\mathbb R^n\) that annihilates all sampled monomials through degree \(n-2\):

\[
\sum_{j=1}^n u_j(t_j-c)^m=0,\qquad 0\le m\le n-2.
\tag{36}
\]

Such a vector exists because there are \(n-1\) homogeneous linear equations. It follows that

\[
\left|\sum_j u_j f(t_j,E)\right|
\le\|u\|_1\epsilon_{H,n}.
\tag{37}
\]

Integrating against \(d\gamma=e^{-2\pi sE}d\rho\), whose mass is at most \(M\), puts the entire feasible set into the thin slab

\[
|u\mathbin{\cdot} x|\le M\|u\|_1\epsilon_{H,n}.
\tag{38}
\]

An \(\ell^\infty\) ball of radius \(r\) has width \(2r\|u\|_1\) in this functional. Inclusion in (38) forces \(r\le M\epsilon_{H,n}\). A Euclidean ball similarly gives

\[
r\le M{\|u\|_1\over\|u\|_2}\epsilon_{H,n}
\le M\sqrt n\,\epsilon_{H,n}.
\tag{39}
\]

This proves (30).

Finally, the \(n\) functions \(E\mapsto f(t_j,E)\) are linearly independent. Their slow exponents \(1/t_j-s\) are distinct and lie in \([7/36,1/4]\); their fast exponents \(t_j-s\) lie in the disjoint interval \([7/4,2]\). In any purported zero linear combination, multiply by the exponential of the smallest slow rate and let \(E\to\infty\). Only its nonzero prefactor survives, so its coefficient is zero. Repeating eliminates every coefficient. Thus the vectors \((f(t_j,E))_j\), \(E>H\), span \(\mathbb R^n\). The capped set contains zero and arbitrarily small positive multiples of each such vector, giving full affine dimension. ∎

## Consequence for extension

The cap-normalized positive tail has no uniform ball of correctable residuals in the natural sampled norm. The loss can be exponential in sample depth even before the energy cutoff grows. This is a bound on the actual physical moment set, not merely on an arbitrary polynomial test family or a numerically ill-conditioned parameterization.

The thin-slab estimate alone does not show that rounding residuals point in a forbidden direction: residuals could have a special correlation with the tail geometry. The explicit vacuum-feasible source above supplies that missing direction for a concrete cumulative-rounding operation. Conversely, neither argument excludes a carefully designed method that controls those directions, revises the prefix, or supplies a quantitative reservoir whose available correction exceeds the actual rounding error. Such a method requires additional structure beyond positivity, finite sampled crossing, and one thermal cap.

## Review

An independent proof reviewer checked the entire manuscript on 2026-09-29, including ratio monotonicity, the actual-vacuum source and its large-\(a\) asymptotics, the canonical-cap comparison, the containing-triangle bound, the analytic disk constants and Taylor remainder, the dual-norm argument, and full dimensionality. The two-atom cumulative-rounding case split was checked separately and is recorded explicitly because its second individual atom can round upward even though the cumulative count rounds downward. Two wording points were corrected; no mathematical issue remained. No conclusion in this note assumes full modularity of the finite source or claims feasibility at unbounded sample depth.
