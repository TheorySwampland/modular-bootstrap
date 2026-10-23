# Fourier direction count and sparse thermal certificate

Date: 2026-10-23. Status: a finite Fourier potential is bounded by the positive-real cost optimum plus a correction controlled by the number of distinct Fourier directions, independently of frequency magnitudes, coefficient sizes and the number of harmonics on each direction. A relative real-slack estimate would force exponentially many directions in an integrality-sensitive certificate. A constructive scalar rounding theorem and a stronger single-concave-arch obstruction are proved. Conversely, two harmonics give an explicit full-domain certificate at every nonintegral relaxed boundary of the exact two-temperature problem, showing why the relative-slack premise cannot be omitted. No improved physical gap bound is obtained.

The [entry](../ENTRY.md) was read in full. This note quantifies the [complete Fourier potential representation](compressed-periodic-cut.md), using the finite real design from [integer cost proximity](integer-cost-proximity.md). The [matrix representation](fourier-potential-matrix.md) gives a separate phase-free verification hierarchy. The positive sparse construction below uses the actual crossing pair and complete vacuum of [two-temperature integer cost](two-temperature-integer-cost.md), rather than a synthetic arithmetic example. New deductions await separate review.

## Actual physical budget

Let $k:\Omega_g\to\mathbb R^m$ be a finite physical evaluation or jet vector, with exact source $b=-A[C_a]$ and

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},
\qquad
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{1}
$$

Choose the hotter positive response and full vacuum budget

$$
\begin{aligned}
h(E)&=e^{-2\pi E/Y}-Y e^{-2\pi YE},\\
B&=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2>0,
\qquad H=\sup_{\Omega_g}h.
\end{aligned}
\tag{2}
$$

Assume $k/h\to0$ uniformly in the physical spin cone. Every energy row of $k$ is continuous and tends to zero at infinity. For the local cost estimates below assume also that $h$ is decreasing on $[g,\infty)$. The actual cost in (2) has this property, uniformly in $Y>1$, whenever $2\pi g>3/2$: its derivative is negative if $2\pi E>3\log Y/(Y-Y^{-1})$, and the right-hand side is at most $3/2$.

Let $H_{\mathbb R}(b)$ be the least positive-real cost for the selected source. Whenever it is finite, an optimum has the form

$$
b=\sum_{i=1}^s d_i k_i,
\qquad
H_{\mathbb R}(b)=\sum_{i=1}^s d_i h_i,
\qquad
k_i=k(E_i,J_i),\quad h_i=h(E_i),\quad s\le r,
\tag{3}
$$

where $r=\dim\operatorname{span}_{\mathbb R}\{k(x):x\in\Omega_g\}\le m$. This is the compact normalized-column argument and finite reduction from the proximity theorem, carried out in the actual response span. For a positive-real modular candidate, define its real cost slack

$$
\Delta=B-H_{\mathbb R}(b)>0.
\tag{4}
$$

Strict positivity at a fixed finite observation level was proved earlier. No uniform lower bound on $\Delta/B$ is assumed unless explicitly stated.

## What one Fourier coefficient sees

Write a real periodic potential as

$$
p(t)=c_0+\sum_{n\in\mathcal F}c_n e^{2\pi i n\cdot t/R},
\qquad
c_{-n}=\overline{c_n},
\qquad \mathcal F\subset\mathbb Z^m\setminus\{0\},
\tag{5}
$$

with finite nonzero support, and suppose its complete physical increment inequality holds:

$$
p(t+k(x))-p(t)\le h(x)
\quad(t\in\mathbb R^m/R\mathbb Z^m,\ x\in\Omega_g).
\tag{6}
$$

The increment has torus average zero. Therefore its nonnegative defect $h(x)-p(t+k(x))+p(t)$ has average $h(x)$, and every nonconstant Fourier coefficient of that defect has absolute value at most its average. In particular,

$$
|c_n|\left|e^{2\pi i n\cdot k(x)/R}-1\right|\le h(x).
\tag{7}
$$

For $0<\alpha<1$, every scalar value $\alpha n\cdot k_i$ occurs on the same physical row at some $E\ge E_i$, because that row tends continuously to zero. Equation (7) consequently bounds the corresponding coefficient of the fractional increment by $h_i$. Summing individual modes would give a bound proportional to $|\mathcal F|$. Positive projection onto a whole Fourier direction improves this to a count of directions.

## Positive projection onto a Fourier direction

Partition $\mathcal F$ into unoriented primitive integer rays. Thus each ray is represented by a primitive $u\in\mathbb Z^m$, with its first nonzero coordinate chosen positive, and contains all supported frequencies $n=\ell u$, $\ell\in\mathbb Z\setminus\{0\}$. Let $\mathcal D$ be the set of these directions and $D=|\mathcal D|$. Define

$$
f_u(q)=\sum_{\ell u\in\mathcal F}c_{\ell u}e^{2\pi i\ell q},
\qquad
p(t)=c_0+\sum_{u\in\mathcal D}f_u(u\cdot t/R).
\tag{8}
$$

Each $f_u$ is real and one-periodic. Average $p$ over the torus subgroup $\{s:u\cdot s/R\in\mathbb Z\}$. Character orthogonality retains exactly its constant coefficient and frequencies in $\mathbb Z u$. Since this averaging is positive, it preserves the upper increment inequality (6). Hence, for every $u$,

$$
f_u(v+q_u(x))-f_u(v)\le h(x)
\quad(v\in\mathbb R/\mathbb Z),
\qquad q_u(x)=u\cdot k(x)/R.
\tag{9}
$$

Equivalently, the translation oscillation $\Psi_u(q)=\max_v[f_u(v+q)-f_u(v)]$ obeys $\Psi_u(q_u(x))\le h(x)$. This controls all harmonics on the ray at once; it is stronger than estimating their coefficients separately.

For a fixed atom $x_i$ and $0<\alpha<1$, if $q_u(x_i)\ne0$, let $e_{ui}(\alpha)$ be the largest root on $[E_i,\infty)$ of

$$
q_u(E,J_i)=\alpha q_u(E_i,J_i).
\tag{10}
$$

At least one root exists by continuity. The root set is compact because its nonzero target is separated from the limit zero, so a largest root exists. Equations (9)–(10) give

$$
\Psi_u(\alpha q_u(x_i))\le h(e_{ui}(\alpha))\le h_i.
\tag{11}
$$

If $q_u(x_i)=0$, the left side is zero and its contribution is omitted. Every root remains on the same allowed spin row at a higher energy; neither a spin cutoff nor an unphysical point has been introduced.

## Direction-count bound

Put $\alpha_i=\{d_i\}$ and let $I=\{i:\alpha_i>0\}$. For each such atom write $D_i=|\{u\in\mathcal D:q_u(x_i)\ne0\}|\le D$. Flooring the real multiplicities in (3) leaves the exact residual $\sum_{i\in I}\alpha_i k_i$ and saves cost $\sum_{i\in I}\alpha_i h_i$.

The translation oscillation $\Psi_p$ is subadditive. Integer copies are paid at their full costs by (6), while a fractional residual is bounded by the sum of its directional oscillations in (11). Therefore

$$
\boxed{
\Psi_p(b)\le H_{\mathbb R}(b)
+\sum_{i\in I}\left[
\sum_{\substack{u\in\mathcal D\\q_u(x_i)\ne0}}
h(e_{ui}(\alpha_i))-\alpha_i h_i\right].
}
\tag{12}
$$

In particular,

$$
\boxed{
p(b)-p(0)\le\Psi_p(b)
\le H_{\mathbb R}(b)+\sum_{i\in I}(D_i-\alpha_i)h_i
\le H_{\mathbb R}(b)+rDH.
}
\tag{13}
$$

The first inequality in (12) retains actual fractional counts and the thermal cost at the later root for each Fourier direction. The simpler final bound is independent of frequency sizes, coefficient magnitudes, phase choices and the number of harmonics on each ray. Increasing only those quantities cannot overcome a fixed violation of the final bound.

If the real optimal weights are all integral, there is no residual and $\Psi_p(b)\le H_{\mathbb R}(b)$ directly. More generally the same proof applies to any explicit finite real design of cost $C$, with its own support count and fractions, replacing the optimum by $C$. Thus a useful bound need not require solving the real optimization exactly.

A strict potential exclusion with margin $\eta=p(b)-p(0)-B>0$ requires

$$
\boxed{\Delta+\eta\le\sum_{i\in I}(D_i-\alpha_i)h_i\le rDH.}
\tag{14}
$$

The coarser necessary inequality $\Delta<rDH$ remains valid for any bounded positive cost, even without monotonicity: the root costs in (11) are then bounded by $H$ instead of $h_i$. Monotonicity provides the sharper local expressions displayed above.

## Actual large-charge consequence

For $g=\kappa a$, $0<\kappa<1$, the complete thermal calculation gives, uniformly over all $Y>1$,

$$
\frac BH\ge\frac{(1-e^{-2\pi})^2}{\kappa}
e^{2\pi(1+\kappa)a}.
\tag{15}
$$

If an observation family separately satisfies the relative real-slack estimate $\Delta\ge e^{-o(a)}B$, then any strict Fourier potential certificate must have

$$
rD\ge e^{2\pi(1+\kappa)a-o(a)}.
\tag{16}
$$

In particular, subexponential response rank forces exponentially many distinct Fourier directions. A few directions with extremely high harmonics or extremely large coefficients do not suffice in this regime. Since the nonzero complex support has at least $2D$ members, (16) also gives a coefficient-count lower bound.

For frequencies in $\|n\|_\infty\le N$, the elementary bound $D\le[(2N+1)^m-1]/2$ turns (14) into a necessary degree bound. For fixed $m$ and the stated relative slack,

$$
\liminf_{a\to\infty}\frac{\log N}{a}
\ge\frac{2\pi(1+\kappa)}m.
\tag{17}
$$

These asymptotic conclusions are conditional on quantitative slack. Fixed-level strict slack alone does not imply them. The explicit two-harmonic construction below illustrates why one cannot replace $\Delta$ by $B$ in (14).

## Exact scalar integer correction

A scalar response admits an actual finite correction, not merely a bound on a cut. Let $q$ be any finite real physical response with $q/h\to0$ and prescribed nonzero source $b_q$. An optimal real scalar design is one atom $d\delta_{(E_*,J_*)}$, with

$$
dq(E_*,J_*)=b_q,
\qquad H_{\mathbb R}^{q}(b_q)=d h(E_*).
\tag{18}
$$

This follows from the same finite-design theorem in dimension one, and permits either sign of $b_q$. Write $d=n+t$, $n\in\mathbb Z_{\ge0}$, $0\le t<1$. If $t>0$, row continuity supplies $E_t\ge E_*$ with $q(E_t,J_*)=tq(E_*,J_*)$. Then

$$
\nu_{\mathbb Z}=n\delta_{(E_*,J_*)}+\delta_{(E_t,J_*)}
\tag{19}
$$

has the exact scalar source and positive integer multiplicities. The final atom is omitted at $t=0$. Monotonicity of $h$ gives, when $t>0$,

$$
\int h\,d\nu_{\mathbb Z}
\le H_{\mathbb R}^{q}(b_q)+(1-t)h(E_*)
\le H_{\mathbb R}^{q}(b_q)+H.
\tag{20}
$$

The spectrum is finite, remains in the physical spin cone, and is thermally summable at every positive temperature. For $b_q=0$, use the empty measure. Thus the scalar capped problem is integer feasible whenever its real slack is at least $H$. This applies to every scalar periodic cut, including ones with arbitrarily complicated profiles.

Equation (20) concerns a cost cap. It does not claim equality with a prescribed hotter moment $B$, or match the other modular observations. The exact equality construction for the special two-temperature pair required additional structure. This scalar correction cannot be passed to infinitely many modular equations without new control.

## A single concave arch is blind above one unit cost

There is a stronger conclusion for a useful scalar subclass, without a real-slack premise. Let $\phi:[0,1]\to\mathbb R_{\ge0}$ be continuous and concave, with $\phi(0)=\phi(1)=0$, positive in the interior, and maximum $M$. Extend it periodically to $\psi(q)=\phi(\{q\})$. Suppose

$$
\psi(q(E,J))\le h(E),
\qquad
b_q=\int q\,d\mu,\qquad B=\int h\,d\mu
\tag{21}
$$

for a positive-real candidate with an absolutely convergent scalar response. If $B\ge H$, then $\psi(b_q)\le B$.

If $M\le B$, this is immediate. Otherwise $M>B\ge H$. Let the central $H$-sublevel interval be $I_H=[-\beta(H),\alpha(H)]$, where $\alpha$ and $\beta$ are the inverse increasing branches measured from the two endpoints of the arch. Every physical row tends to zero and remains in this component of $\{\psi\le H\}$. Concavity gives, on $I_H$,

$$
\psi(q)\ge g_H(q):=H\max\left(\frac q{\alpha(H)},\frac{-q}{\beta(H)}\right).
\tag{22}
$$

The inverse branches are convex and vanish at zero. Hence $(B/H)I_H\subseteq I_B$. Since $g_H$ is convex and positively homogeneous,

$$
g_H(b_q)\le\int g_H(q)\,d\mu\le B,
\qquad
b_q\in(B/H)I_H\subseteq I_B.
\tag{23}
$$

This proves the conclusion. The same proof applies to a one-peak profile with concave monotone branches even if global concavity at the peak is formulated separately. The periodic concave arch is itself subadditive, but that fact is not needed for the positive-real obstruction just proved.

A single nonconstant harmonic $p(t)=A\cos(2\pi n\cdot t/R+\varphi)$ has induced cut

$$
\Psi_p(x)=2|A|\left|\sin\frac{\pi n\cdot x}{R}\right|.
\tag{24}
$$

Its scalar arch is $2|A|\sin(\pi q)$ on $[0,1]$, so a single harmonic cannot exclude a real candidate when $B\ge H$, regardless of amplitude, frequency, phase or charge dependence. This extends the earlier two-slope obstruction to a genuinely curved profile. A useful concave-arch arithmetic certificate therefore needs a different cost budget with $B<H$, as happens after a real supporting cost is subtracted in the two-temperature problem.

## An explicit two-harmonic thermal certificate

Now use the actual two-temperature pair at fixed $Y>Z>1$ and sufficiently large $g$ for its concavity theorem:

$$
q(E)=h_Z(E),\qquad h(E)=h_Y(E),\qquad
u=q(g),\quad H=h(g),\quad s=H/u,
\qquad b=B_Z(a),\quad B=B_Y(a).
\tag{25}
$$

Here $q(E)$ ranges over $(0,u]$. The exact result supplies the nonnegative concave arch

$$
\Phi(v)=h(q^{-1}(uv))-vH,\qquad 0\le v\le1,
\qquad
h(E)=s q(E)+\Phi(q(E)/u).
\tag{26}
$$

Set $d=b/u$, $t=\{d\}$, $H_{\mathbb R}=sb=dH$, and $\Delta=B-H_{\mathbb R}$. Define the positive chord amplitude

$$
C=\frac{2\Phi(1/2)}\pi>0.
\tag{27}
$$

Concavity and the two endpoint zeros imply $\Phi(v)\ge2\Phi(1/2)\min(v,1-v)\ge C\sin(\pi v)$ for $0\le v\le1$.

Choose an integer $L>1$, put $R=Lu$, and consider the real potential with only the two harmonic pairs $\pm1$ and $\pm L$:

$$
\boxed{
p_L(x)=\frac{sR}{2\pi}
\sin\left(\frac{2\pi x}{R}-\frac{\pi b}{R}\right)
+\frac C2\sin\left(\frac{2\pi x}{u}-\pi t\right).
}
\tag{28}
$$

For every phase $x$ and every allowed primary, the first increment is at most $s q(E)$ and the second at most $C\sin(\pi q(E)/u)$. Therefore

$$
p_L(x+q(E))-p_L(x)
\le s q(E)+C\sin(\pi q(E)/u)
\le h(E).
\tag{29}
$$

This is an analytic bound on the full energy half-line and every spin, not a finite sample check. Both full vacuum sources in (25) are retained. At the source the chosen phases give the exact expression

$$
p_L(b)-p_L(0)
=H_{\mathbb R}\operatorname{sinc}\left(\frac{\pi d}{L}\right)
+C\sin(\pi t),
\qquad \operatorname{sinc}x=\frac{\sin x}{x}.
\tag{30}
$$

Consequently, whenever

$$
\delta:=C\sin(\pi t)-\Delta>0,
\tag{31}
$$

the two-mode potential excludes the capped integer problem for sufficiently large $L$. An explicit sufficient choice is

$$
\boxed{
L>\pi d\max\left\{1,\sqrt{\frac{H_{\mathbb R}}{6\delta}}\right\}.
}
\tag{32}
$$

Indeed, $x=\pi d/L<1$ and $1-\operatorname{sinc}x\le x^2/6$, so the loss of the first term in (30) from its linear value is less than $\delta$. Equations (30)–(31) then give $p_L(b)-p_L(0)>B$.

For finite $L$, the first increment is strictly below $sq$ whenever $q>0$; the residual sine comparison is also strict in the interior. Since $h(q^{-1}(uv))\sim(uv)^{Z/Y}$ as $v\downarrow0$, the ratio of the combined increment bound to $h$ tends to zero at that endpoint. A positive relative physical margin thus exists for each fixed successful $L$. The coefficient and parameter approximation procedure of the Fourier-potential note can make the certificate finite and computably reviewable without losing its strict source margin.

At the exact real boundary of the two-temperature problem, $\Delta=0$. Every nonintegral endpoint count $d$ then has $\delta>0$, so (28) excludes it with two harmonic pairs. If $d$ is integral, an actual finite integer witness at the endpoint exists and the sine correction vanishes. At large charge this boundary has $B\ge H$, so (24) rules out every single-harmonic potential there. Two harmonic pairs are therefore minimal for these nonintegral boundary exclusions.

This does not contradict the direction-count theorem: both harmonics lie on the same ray, and the applicable slack is below one unit cost. It also demonstrates why a direction or coefficient-count lower bound growing with $B/H$ alone would be false for arbitrary Fourier potentials. The example does not rule out a large harmonic-index requirement.

For fixed $Y>Z>1$, at the real boundary $g_{\mathbb R}=aYZ+O(1)$ one has

$$
d=\frac{B_Z(a)}{h_Z(g_{\mathbb R})}
=e^{2\pi(Y+Z)a+O(1)}.
\tag{33}
$$

If $t$ stays in a fixed compact subinterval of $(0,1)$, then $\delta\asymp H$, and (32) permits

$$
L=O(d^{3/2})=e^{3\pi(Y+Z)a+O(1)}.
\tag{34}
$$

The harmonic index is exponentially large but requires only $O(a)$ bits to encode; the potential still has only two harmonic pairs. If the fractional count approaches an integer exceptionally closely, the required index and precision must retain that smaller margin. No uniform bound in that case is asserted.

The two-temperature real boundary lies far above the gap regime relevant to the current physical bracket. A real solution of these two equations is not a real solution of all modular equations; no full positive-real modular candidate at that boundary is asserted. These are exact finite-observation exclusions, not an improved universal modular bound. At $g=\kappa a$ with fixed $\kappa<YZ$, the same pair has $H_{\mathbb R}/B$ exponentially small and hence macroscopic real slack, so its scalar integer problem is feasible by the earlier exact cost formula. The new conclusions are a quantitative obstruction for sparse Fourier directions when real slack is large, and an explicit sparse analytic certificate when that slack is small. An asymptotic improvement still requires physical observations whose full real cost geometry and arithmetic margin can be controlled together.
