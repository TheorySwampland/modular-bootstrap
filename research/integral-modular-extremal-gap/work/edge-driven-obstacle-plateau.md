# A plateau of the actual obstacle energy after a strict entry bound

Once the actual restricted repair energy lies strictly below the canonical action at its moving boundary, adding every further constraint through a fixed larger cutoff changes the energy by only an exponentially small relative amount. Negative boundary values can then occur only in exponentially short intervals immediately after physical spin rows open. The exact boundary-energy law integrates those intervals without assuming a fixed contact set.

This is a conditional continuation theorem for the actual minimizers. It does not presume that the full obstacle exists. It reduces continued energy control to an entry estimate at one intermediate cutoff, but the currently proved canonical comparison does not supply that entry. The final approach to the outer support boundary remains separate because the threshold inverse loses its uniform bound there.

The [entry](../ENTRY.md) was reread in full. Use the actual boundary law and source projection inequality from [obstacle boundary energy flow](obstacle-boundary-energy-flow.md), and the complete warm response estimate from [canonical comparison](canonical-comparison-obstacle-envelope.md). The proof retains the full arithmetic kernel, exact threshold, and protected atom. It introduces no kernel approximation or numerical producer. These new deductions await independent review.

## Actual flow and the entry condition

Keep $D=\kappa a$, $C=\beta a$, $\kappa=.15$, $\beta=.36$, and the original compact minimum initializer fixed. Let $\eta_B$ be the actual minimum correction with nonnegative continuum on $\Omega_B\setminus\Omega_D$, zero inner response, and zero threshold. Write

$$
E_a(B)=Q(\eta_B),
\qquad F_a(B)=\sqrt{E_a(B)},
\qquad
g_B=r_{D,C}+P\eta_B
\quad\text{on }\Omega_C\setminus\Omega_B.
\tag{EOP-1}
$$

The pointwise boundary value below is the continuous incoming numerator from the unconstrained side. For fixed

$$
\kappa<b_0<b_1<\beta,
\qquad B_0=b_0a,
\qquad B_1=b_1a,
\qquad E_0=E_a(B_0),\quad F_0=\sqrt{E_0},
\tag{EOP-2}
$$

assume the strict entry bound

$$
\boxed{
H:=\limsup_{a\to\infty}\frac1a\log F_0
<S_0:=4\pi\sqrt{b_0}.}
\tag{EOP-3}
$$

No attained asymptotic rate is required. This is an estimate for the actual minimum, so any admitted positive comparison profile on $\Omega_{B_0}\setminus\Omega_D$ with a sufficient energy margin would establish it.

The conclusion is the relative plateau

$$
\boxed{
\sup_{B_0\le B\le B_1}
\frac{E_a(B)-E_0}{E_0}
\le
\exp\!\left[-\frac{S_0-H}{2}a+o(a)\right].}
\tag{EOP-4}
$$

In particular, the upper root-energy rate at every fixed larger cutoff $b_1<\beta$ is still $H$. Monotonicity gives the reverse inequality for that limsup, so the rate is unchanged.

## Uniform complete observation on the fixed interval

The complete warm estimate can be made uniform for $B\in[B_0,B_1]$:

$$
\sup_{\Omega_C\setminus\Omega_B}|P\eta_B|
\le P(a)F_a(B),
\tag{EOP-5}
$$

where $P$ is one polynomial depending only on the fixed cutoff ratios. To see the uniformity, keep the full outer inverse and price fixed. In the exact coefficient estimate from canonical comparison,
$|\alpha_B|^2\le\gamma_B E_a(B)/(\Gamma\delta_B)$,
one has
$\delta_B=\mathfrak c_B-\mathfrak c_C\ge\mathfrak c_{B_1}-\mathfrak c_C$ and $\gamma_B/\Gamma\le1$.
Thus the analytic branch has one common $e^{O(a)}F_a(B)$ bound, while its extra price term outside $\Omega_C$ is uniformly suppressed by the fixed gap $\beta-b_1$. The same unit right observation interval and polynomial endpoint estimate therefore prove (EOP-5) with one polynomial. This includes all spin openings and arbitrarily short top rows.

The initializer itself obeys
$\sup_X|r_{D,C}-\rho_a^{(1)}|\le e^{R_\kappa a+o(a)}$.
Choose any fixed $s$ with
$\kappa<s<\min\{b_0,\kappa/(1-\kappa)\}$.
The attained initial phase and monotonicity imply
$F_0\ge e^{R_sa+o(a)}$, where $R_s>R_\kappa$. Thus the original error is at most $F_0$ for all sufficiently large charges.

Stop the flow at its first possible doubling, $E_a(B)=2E_0$. Before that point, (EOP-5) and the preceding comparison give

$$
\boxed{
|g_B-\rho_a^{(1)}|\le P(a)F_0,
\qquad
(g_B)_-\le P(a)F_0.}
\tag{EOP-6}
$$

Changing the fixed polynomial absorbs the factor $\sqrt2$. The exact boundary law gives continuity of $E_a(B)$, so the first-doubling argument is legitimate.

## Negative boundary values lie next to row openings

Write $j=|J|$. The moving endpoint on a physical row is

$$
\tau_J(B)=B+\frac{J^2}{4B},
\qquad
\tau_J(B)-j=\frac{(B-j/2)^2}{B}.
\tag{EOP-7}
$$

At this endpoint, the exact canonical exponential action is $4\pi\sqrt{aB}$. Its vacuum null factors give the uniform lower bound

$$
\rho_a^{(1)}(\tau_J(B),J)
\ge P(a)^{-1}
\min\{\tau_J(B)-j,1\}
e^{4\pi\sqrt{aB}}
\ge P(a)^{-1}
\min\{\tau_J(B)-j,1\}e^{S_0a}.
\tag{EOP-8}
$$

If the actual incoming value is negative, (EOP-6)--(EOP-8) imply
$\tau_J(B)-j\le P(a)F_0e^{-S_0a}$.
The right side tends to zero exponentially by the strict entry assumption. Equation (EOP-7) consequently confines every such cutoff to

$$
\boxed{
0\le B-\frac j2
\le L_a,
\qquad
L_a=P(a)F_0^{1/2}e^{-S_0a/2}.}
\tag{EOP-9}
$$

Thus a row can contribute negative boundary cost only within distance $L_a$ to the right of its opening at $B=j/2$. The conclusion does not assert that it stays in contact on that whole interval. There are $O(a)$ relevant rows, with both signs of spin counted. Openings before $B_0$ contribute only the intersection of their interval with $[B_0,B_1]$; openings exactly at an endpoint cause no difficulty. The scalar row cannot satisfy (EOP-9) for large $a$ because its opening is at zero.

This uses the quadratic relation between shaped boundary displacement and physical edge distance. It remains valid for arbitrary real charges and does not require separation of $2B_0$ or $2B_1$ from integers.

## Integrated cost and the doubling contradiction

The exact actual boundary law is

$$
E_a(B)-E_0
=\int_{B_0}^{B}\frac1t
\sum_{|J|<2t}
\bigl[g_t(\tau_J(t),J)_-\bigr]^2\,dt.
\tag{EOP-10}
$$

Before first doubling, each summand is at most $P(a)F_0^2$ and is supported in a cutoff interval of length at most $L_a$. Sum the $O(a)$ row intervals and use $1/t\le1/(b_0a)$. This yields the concrete transport bound

$$
\boxed{
E_a(B)-E_0
\le P(a)F_0^{5/2}e^{-S_0a/2},
\qquad
\frac{E_a(B)-E_0}{E_0}
\le P(a)F_0^{1/2}e^{-S_0a/2}.}
\tag{EOP-11}
$$

The last right-hand side is at most
$e^{-(S_0-H)a/2+o(a)}$ and tends to zero. It is therefore strictly below one at the alleged first-doubling point, a contradiction. The flow never doubles on the fixed cutoff interval, and (EOP-11) holds throughout it. This proves (EOP-4).

All cold readjustment is already included in the actual boundary law. The proof never estimates a separate warm inverse, assumes that old contact points remain active, or replaces the full response by its direct density.

## The actual source also stabilizes in energy

The nested projection inequality gives
$Q(\eta_B-\eta_{B_0})\le E_a(B)-E_0$.
Combining it with (EOP-4) proves the uniform relative source estimate

$$
\boxed{
\sup_{B_0\le B\le B_1}
\frac{\sqrt{Q(\eta_B-\eta_{B_0})}}{\sqrt{Q(\eta_{B_0})}}
\le
\exp\!\left[-\frac{S_0-H}{4}a+o(a)\right].}
\tag{EOP-12}
$$

This is an estimate for the complete ordinary density corrections in the energy norm. It is not a total-variation estimate, and it assigns no Hilbert norm to the protected atom.

Equivalently, if the actual upper energy rate increases between two fixed cutoff ratios, the earlier rate cannot have been strictly below that earlier canonical boundary action. Once a strict crossing occurs, the rate stays fixed on every subsequent compact cutoff interval below $\beta$.

## Entry and endpoint remain distinct requirements

The attained initial phase has $F_a(ba)=e^{R_ba+o(a)}$ for $\kappa<b\le b_*:=\kappa/(1-\kappa)$. At its endpoint the rate is $R_{\rm pos}=4\pi\sqrt\kappa/(1-\kappa)$. By monotonicity, any strict entry as in (EOP-3) must satisfy

$$
\boxed{
b_0>\left(\frac{R_{\rm pos}}{4\pi}\right)^2
=\frac\kappa{(1-\kappa)^2}.}
\tag{EOP-13}
$$

Before $b_*$ the attained rate already exceeds the boundary action. Between $b_*$ and the cutoff in (EOP-13), the lower bound $R_{\rm pos}$ still prevents strict entry. A plateau near the initial transition is compatible with the result, but the present edge argument can certify it only after the canonical boundary has overtaken that plateau.

The current canonical comparison bound $G_\kappa(b)$ remains above $4\pi\sqrt b$ over the stated cutoff range and therefore does not establish (EOP-3). Before the saddle transition this follows from $R_b>4\pi\sqrt b$. On the endpoint branch, the derivative of $\sqrt\kappa+\sqrt{b(b-\kappa)}-\sqrt b$ has the sign of $2y^2-y+\kappa$, with $y=\sqrt{b-\kappa}$. This is positive because $\kappa=.15>1/8$, and the expression starts at zero when $b=\kappa$. A useful new comparison would only need positivity on one intermediate annulus and root-energy rate below its own canonical boundary action. For example, at $b_0=1/4$ the relevant strict target is $H<2\pi$, while the known initial lower rate $R_{\rm pos}$ is smaller than $2\pi$. This illustrates the entry certificate required by the theorem; no such certificate is supplied here.

The conclusion also remains uniform only on $b_1<\beta$ fixed before the charge limit. Its analytic estimate uses the denominator $\mathfrak c_{B_1}-\mathfrak c_C>0$. As $B_1\uparrow C$ at fixed charge that denominator vanishes, and the full threshold compatibility has not been proved. One cannot replace $b_1$ by a charge-dependent approach to $\beta$ or exchange the two limits in (EOP-4).

Thus the theorem establishes an actual transport mechanism for continuing a strict entry bound and keeping the subsequent energy cost negligible. A new entry construction and a full-threshold endpoint completion are still required to control the entire improper boundary integral and invoke integer transfer.
