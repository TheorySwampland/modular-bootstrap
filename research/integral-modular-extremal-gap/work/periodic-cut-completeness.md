# Periodic cut completeness

Date: 2026-10-23. Status: continuous periodic subadditive cuts of finite physical crossing vectors are complete for fixed-charge integer infeasibility, provided a positive hotter crossing response pays their pointwise cost. The same construction gives finitely many fixed cuts covering any empty compact charge window. The proof retains arbitrarily high energy, every integer spin, the complete vacuum, and infinite locally finite integer measures. It is an existence theorem for a cut; its defining value function is itself an integer optimization problem. No favorable asymptotic complexity or new gap bound follows.

The [entry](../ENTRY.md) was read in full. This note develops the [periodic modular cut](periodic-modular-count-cut.md) beyond a sufficient interface, using the already established [compact-window integer feasibility theorem](integrality-transfer.md#compact-charge-window). The finite graph realization is developed separately in [finite periodic cut graph](finite-periodic-cut-graph.md). The new deductions await separate review.

## A positive physical cost

Let

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},\qquad g>0,
$$

and use the complete crossing column

$$
K_{E,J}(\tau)=\sqrt y\,e^{-2\pi Ey+2\pi iJx}
-\sqrt{y_S}\,e^{-2\pi Ey_S+2\pi iJx_S}.
\tag{1}
$$

The vacuum crossing term is

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0},\qquad a>0.
\tag{2}
$$

Choose $Y>1$ so large that

$$
d_Y=1-Y e^{-2\pi g(Y-1/Y)}>0.
$$

The imaginary-axis response

$$
h_Y(E)=-\sqrt Y\,K_{E,J}(iY)
=e^{-2\pi E/Y}-Y e^{-2\pi YE}
\tag{3}
$$

is independent of spin and satisfies

$$
d_Ye^{-2\pi E/Y}\le h_Y(E)\le e^{-2\pi E/Y}
\qquad(E\ge g).
\tag{4}
$$

For an exact modular candidate its total cost is the explicit complete vacuum source

$$
\begin{aligned}
\int h_Y\,d\mu&=B_Y(a),\\
B_Y(a)&=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2.
\end{aligned}
\tag{5}
$$

At any fixed positive charge, $Y$ can also be chosen so that $B_Y(a)>0$. This holds uniformly on a compact positive charge window after increasing $Y$. Both vacuum null factors are retained.

Let $k=(k_1,\ldots,k_m)$ be any finite real vector of physical evaluation or jet responses. Write

$$
k_j(E,J)=A_j[K_{E,J}],\qquad b_j(a)=-A_j[C_a].
\tag{6}
$$

For some $t_*>0$ and finite $C,D$,

$$
\|k(E,J)\|_\infty\le C(1+E)^D e^{-2\pi t_*E}
\quad((E,J)\in\Omega_g).
\tag{7}
$$

Indeed, all evaluation heights and their $S$ images are positive, and $|J|\le E$ absorbs every finite derivative factor into a polynomial in $E$. Choose $Y$ still larger so that $1/Y<t_*$. Then

$$
M:=\sup_{\Omega_g}\frac{\|k\|_\infty}{h_Y}<\infty,
\qquad
\lim_{R\to\infty}\sup_{E>R}\frac{\|k(E,J)\|_\infty}{h_Y(E)}=0.
\tag{8}
$$

The extra response $h_Y$ is a cost, not a component of $k$: including it in $k$ would destroy the vanishing ratio in (8). It remains a finite physical crossing functional with the exact source (5).

## Compact image of an integer thermal budget

For $B\ge0$, let $\mathcal M_B$ be the set of positive locally finite integer counting measures on $\Omega_g$ satisfying $\int h_Y\,d\mu\le B$. It includes the zero measure. Only this one thermal integrability condition is imposed at this finite stage. Define

$$
\mathcal C_B=\left\{\int k\,d\mu:\mu\in\mathcal M_B\right\}
\subset\mathbb R^m.
\tag{9}
$$

**Compactness lemma.** The set $\mathcal C_B$ is compact. It equals the closure of the responses of finite integer counting measures with the same cost cap.

On every bounded energy region, $h_Y$ has a positive minimum. Hence the cost cap bounds the number of unit atoms there. Diagonal vague compactness gives a subsequential integer counting measure; coincident limiting atoms add their integer multiplicities. The support is closed, and lower semicontinuity gives the same cost cap in the limit.

Equation (8) gives the uniform tail estimate

$$
\left\|\int_{E>R}k\,d\mu\right\|_\infty
\le B\sup_{E>R}\frac{\|k(E,J)\|_\infty}{h_Y(E)}
\longrightarrow0.
\tag{10}
$$

Vague convergence on compact regions therefore implies convergence of every component of $\int k$. This proves compactness. Conversely, truncating any measure in $\mathcal M_B$ preserves its cost cap and converges in these responses by (10). This proves the closure assertion.

The same argument gives the following right continuity in the budget:

$$
b\notin\mathcal C_B
\quad\Longrightarrow\quad
b\notin\mathcal C_{B+\eta}\text{ for some }\eta>0.
\tag{11}
$$

Otherwise choose measures with response exactly $b$ and costs at most $B+1/n$. Compactness at cost $B+1$, followed by lower semicontinuity, would place $b$ in $\mathcal C_B$.

These statements do not require a common energy cutoff or a finite total number of primaries. Allowing the intermediate measures only one thermal moment does not assert that they are physical spectra. It makes the finite relaxation large enough to contain every physical candidate while remaining compact in the selected observations.

## Periodic cost-distance envelope

Fix a target $b\notin\mathcal C_B$. Choose $\eta>0$ as in (11). Let $R>0$ be a torus period satisfying

$$
R>2\bigl(\|b\|_\infty+M(B+\eta)+1\bigr),
\tag{12}
$$

and write

$$
d_R(x)=\inf_{n\in\mathbb Z^m}\|x-Rn\|_\infty.
$$

The bound $\|s\|_\infty\le M(B+\eta)$ on $\mathcal C_{B+\eta}$ prevents $b$ from being an alias of any point of that compact set. Consequently

$$
\delta:=\min_{s\in\mathcal C_{B+\eta}}d_R(b-s)>0.
\tag{13}
$$

Choose $L>0$ with $L\delta>B+\eta$. For every $x\in\mathbb R^m$, define

$$
\boxed{
\Pi_L(x)=\inf_{\mu\text{ finite integer}}
\left\{\int h_Y\,d\mu+
L\,d_R\!\left(x-\int k\,d\mu\right)\right\},
}
\tag{14}
$$

where all atoms lie in $\Omega_g$ and the empty measure is allowed. This is a finite-valued, nonnegative, $R\mathbb Z^m$-periodic, $L$-Lipschitz function. The empty measure bounds it by $L d_R(x)$, and the infimum of functions with the same Lipschitz bound retains that bound. In particular, $\Pi_L(0)=0$.

It is subadditive. Concatenate finite configurations that nearly attain the two infima, use additivity of their costs, and use the triangle inequality for $d_R$. Letting the two approximation errors tend to zero gives

$$
\Pi_L(x+y)\le\Pi_L(x)+\Pi_L(y).
\tag{15}
$$

The one-atom configuration gives the exact pointwise majorant

$$
\Pi_L(k(E,J))\le h_Y(E)
\qquad((E,J)\in\Omega_g).
\tag{16}
$$

At the target, every finite configuration of cost at most $B+\eta$ has residual torus distance at least $\delta$, while every configuration of larger cost already exceeds $B+\eta$. Therefore

$$
\boxed{\Pi_L(b)\ge B+\eta>B.}
\tag{17}
$$

For an integer measure of finite cost, finite subadditivity, continuity and (16) imply

$$
\Pi_L\!\left(\int k\,d\mu\right)
\le\int\Pi_L(k)\,d\mu
\le\int h_Y\,d\mu.
\tag{18}
$$

The selected response is absolutely summable by (8), and the cost in (16) controls the other sum. Equation (18) thus holds for the actual infinite counting measure, not merely its truncations.

Equations (16)–(17) are the desired periodic cut. Rescaling the response to $q=k/R$ and the function to $\pi(u)=\Pi_L(Ru)/\Pi_L(b)$ gives a $\mathbb Z^m$-periodic subadditive function with $\pi(b/R)=1$. Its physical majorant is $h_Y/\Pi_L(b)$, whose budget is $B/\Pi_L(b)<1$.

The envelope (14) is not a closed formula obtained without solving an integer problem. Its role here is to prove that a continuous periodic cut exists whenever the finite capped problem is infeasible. It retains an integer configuration infimum rather than replacing that problem by its positive-real convex hull.

## Fixed-charge completeness

**Theorem.** Fix $a>0$ and $g>0$. The admissible integer modular class with this charge and shifted gap at least $g$ is empty if and only if there exist:

* A finite physical response vector $k$ with exact vacuum source $b$.
* A hotter positive imaginary-axis crossing response $h_Y$, with full vacuum budget $B_Y(a)>0$.
* A nonnegative Lipschitz periodic subadditive function $\Pi$ with $\Pi(0)=0$.

such that

$$
\Pi(k(E,J))\le h_Y(E)\quad\text{on }\Omega_g,
\qquad \Pi(b)>B_Y(a).
\tag{19}
$$

The reverse implication is (18) and exact crossing. For the forward implication, apply the compact-window integer feasibility theorem to the singleton charge window. If the class is empty, there are a finite vector of physical observations and an $\epsilon>0$ such that no finite integer measure has

$$
\left\|\int k\,d\mu-b\right\|_\infty<\epsilon.
\tag{20}
$$

Complex evaluations are replaced by their real and imaginary coordinates. The vector can include the imaginary-axis observations required by the compactness theorem. Choose an additional $Y$ satisfying (3)–(8). If $b\in\mathcal C_{B_Y(a)}$, truncating its representing measure would contradict (20). Thus the finite capped problem is infeasible, and (14)–(17) construct the cut.

This proof shows that finite evaluations already suffice; finite derivatives are optional. The cut dimension, torus period, Lipschitz constant, and thermal cost can be very large. No charge-uniform upper bound for them is supplied. The theorem concerns feasibility, not a complete description of individual integer measures: a linear cut valid at a fixed modular source may still hold for nonintegral mixtures of integral spectra.

## A finite cover of an empty charge window

Let $K\subset(0,\infty)$ be compact and let $g:K\to(0,\infty)$ be continuous. Suppose there is no admissible integer spectrum at any $a\in K$ with shifted gap at least $g(a)$.

At each $a_0\in K$, take the finite capped infeasibility problem from the preceding proof. Choose its $h_Y$ positive already on $E\ge g(a_0)/2$. Write $b_0=b(a_0)$ and $B_0=B_Y(a_0)$.

Infeasibility is robust under a small downward relaxation of the gap, an upward relaxation of the budget, and a perturbation of the target. Indeed, if for every $\epsilon\downarrow0$ there were integer measures satisfying

$$
\operatorname{supp}\mu_\epsilon\subset\Omega_{g(a_0)-\epsilon},
\qquad \int h_Y\,d\mu_\epsilon\le B_0+\epsilon,
\qquad \left\|\int k\,d\mu_\epsilon-b_0\right\|_\infty\le\epsilon,
\tag{21}
$$

the same compactness argument on $\Omega_{g(a_0)/2}$ would give a forbidden measure at the original gap, budget and target.

Hence one can construct the envelope on a fixed enlarged domain $\Omega_{g(a_0)-\epsilon_0}$ so that

$$
\Pi(k)\le h_Y\text{ on that domain},\qquad
\Pi(b_0)>B_0+\eta_0
\tag{22}
$$

for some $\epsilon_0,\eta_0>0$. The sources $b(a)$ and $B_Y(a)$ are continuous in charge, and $\Pi$ is Lipschitz. Therefore the same response vector, cost and periodic function satisfy

$$
\Pi(b(a))-B_Y(a)\ge\eta_0/2,
\qquad g(a)>g(a_0)-\epsilon_0,
\tag{23}
$$

on a neighborhood of $a_0$ in $K$. The pointwise bound then covers the required support for all those charges.

Compactness of $K$ supplies a finite subcover. Thus finitely many fixed periodic cuts, each with its physical hotter majorant, exclude the entire compact window with a positive minimum margin over that cover. Their dimensions and periods may differ. This is stronger than choosing an unrelated cut at every charge, but gives no bound on the number of cuts or on their complexity as the window moves to infinity.

## Why a zero-cost periodic cut fails

The positive cost in (14) is essential for finite physical responses. Suppose a continuous nonnegative periodic subadditive function $\Pi$ satisfies

$$
\Pi(k(E,J))=0\quad\text{for every }(E,J)\in\Omega_g.
\tag{24}
$$

Then necessarily

$$
\Pi(b)=0.
\tag{25}
$$

To see this, regard $\Pi$ as a function on its torus. Its zero set is closed, contains zero, and is closed under addition. Every closed subsemigroup of a compact torus containing zero is a subgroup: for each element $z$, arbitrarily large positive multiples approach zero, so a subsequence of $(n-1)z$ approaches $-z$. Therefore the zero set contains the closed subgroup $H$ generated by all primary response vectors modulo the period lattice.

Every torus character annihilating $H$ gives a real linear combination $F_J(E)$ of the physical responses that takes integer values on the allowed energy interval in each spin row, after the period normalization. It is an entire exponential polynomial in $E$ and tends to zero as $E\to+\infty$. Continuity and analytic continuation make it identically zero on that entire row. In particular it vanishes at the four virtual vacuum energies in rows $0,\pm1$. Equation (2) then makes the same character trivial on $b$.

Characters determine a closed subgroup of a torus, so $b$ belongs to $H$. One direct justification uses Haar measure on $H$: its Fourier coefficient is one on annihilating characters and zero on all others. Translation by $b$ preserves all these coefficients, hence preserves the measure and its support $H$. Thus $b+H=H$. Equation (25) follows.

This does not contradict the nonperiodic distance to the additive semigroup of finite primary responses. When (20) holds, that distance is continuous and subadditive, vanishes on every generator, and is positive at $b$. Periodizing it without a cost can admit arbitrarily large wrapped configurations and lose the separation. The thermal cost prevents those configurations from entering the relevant bounded-cost set.

## Consequence for the research target

The periodic mechanism is existentially complete for fixed-charge infeasibility and for compact-window exclusion. Its principal unresolved issue is therefore quantitative realization: producing a cut with a controlled hotter budget, finite approximation cost, and a margin that survives every sufficiently large charge at a proposed slope.

The cost-distance envelope can be expensive precisely where the integer problem is hard. The theorem does not supply the missing asymptotic upper bound, make the positive-real and integer feasible sets equal, or construct a matching sequence. It does establish that restricting attention to Lipschitz periodic functions of finitely many physical observations need not lose an integer infeasibility certificate, provided a full thermal majorant is included.
