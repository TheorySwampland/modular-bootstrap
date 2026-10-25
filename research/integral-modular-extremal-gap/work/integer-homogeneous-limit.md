# Local crossing and an integral modular limit

Date: 2026-10-25. Status: an exact local-to-global completion theorem. Within one compact charge window, finite positive integer spectra that solve increasingly many genuine crossing observations near $i$ have an admissible integral modular limit. One suitable off-self-dual thermal observation supplies the only required compactness bound. Positivity and local thermal reciprocity then force all-temperature convergence of the limit. No sequence of extra observations approaching the cusp is needed.

The [entry](../ENTRY.md) was read in full. The [existing compact-window theorem](integrality-transfer.md) uses observations throughout the upper half-plane and obtains a separate uniform cap at every temperature. The new point here is that one cap and crossing on a fixed local patch suffice. The limiting homogeneous term is allowed to be nonzero: no matching to the transformed vacuum alone is imposed. All-level feasibility at a higher gap remains unproved, so this theorem does not change the physical bracket.

## One thermal bound

Let $K=[a_-,a_+]\subset(0,\infty)$ be compact, let $g:K\to(0,\infty)$ be continuous, and put $g_0=\min_Kg$. Fix $Y>1$ such that

$$
t_0=Y^{-1}<1,
\qquad
d_Y=1-Y e^{-2\pi g_0(Y-Y^{-1})}>0.
\tag{IHL-1}
$$

For each positive integer $N$, let $a_N\in K$ and let $\mu_N$ be a finite positive integer counting measure on

$$
\Omega_{g(a_N)}=
\{(E,J):E\ge\max(g(a_N),|J|),\ J\in\mathbb Z\}.
\tag{IHL-2}
$$

Coincident atoms are merged with their positive integer multiplicity. Define the full reduced function

$$
F_N(x,y)=\sqrt y\,[V_{a_N}(x,y)+P_N(x,y)],
\qquad
P_N(x,y)=\int e^{-2\pi yE+2\pi ixJ}\,d\mu_N,
$$

$$
V_a(x,y)=e^{2\pi ay}
(1-e^{-2\pi y+2\pi ix})(1-e^{-2\pi y-2\pi ix}),
\qquad
\mathcal D_N(\tau)=F_N(\tau)-F_N(-1/\tau).
\tag{IHL-3}
$$

The two vacuum null terms and their product are retained. If $|\mathcal D_N(iY)|\le\epsilon_N$, then

$$
P_N(0,t_0)-Y P_N(0,Y)
\le YV_{a_N}(0,Y)-V_{a_N}(0,t_0)
+\sqrt Y\,\epsilon_N.
\tag{IHL-4}
$$

The gap gives $P_N(0,Y)\le e^{-2\pi g_0(Y-t_0)}P_N(0,t_0)$. Consequently

$$
\boxed{
P_N(0,t_0)\le
\frac{\displaystyle\sup_{a\in K}
|YV_a(0,Y)-V_a(0,t_0)|+\sqrt Y\,\epsilon_N}{d_Y}.}
\tag{IHL-5}
$$

In particular a bounded sequence of residuals at this one point gives a uniform thermal bound. The residual need not already vanish there for this compactness step.

At the proportional gaps relevant to the asymptotic problem, this cap can be obtained inside an arbitrarily small fixed neighborhood of $i$. Indeed,

$$
g_0>\frac1{4\pi}
\quad\Longrightarrow\quad d_Y>0\quad\text{for every }Y>1.
\tag{IHL-6}
$$

To check this, $Y-Y^{-1}>2\log Y$ for $Y>1$, since the difference vanishes at one and has derivative $(Y-1)^2/Y^2>0$. For a smaller gap, one may instead choose a sufficiently large fixed $Y$ and retain that single extra observation outside the local patch.

## Positivity forces thermal convergence

The following elementary lemma is the analytic mechanism that replaces all the hotter caps.

**Lemma.** Let $\mu$ be a positive measure on $[g,\infty)$ with $g>0$, and suppose $P(y)=\int e^{-2\pi yE}\,d\mu(E)$ is finite at one $t_0<1$. Fix $a>0$. If

$$
V_a(0,y)+P(y)
=y^{-1}[V_a(0,1/y)+P(1/y)]
\tag{IHL-7}
$$

holds on a real open interval containing one, then $P(y)<\infty$ for every $y>0$, and (IHL-7) holds for every $y>0$.

**Proof.** Let $\sigma$ be the convergence abscissa of the positive Laplace transform. Since $P(t_0)<\infty$, one has $\sigma\le t_0<1$. Suppose $\sigma>0$. The transform is holomorphic on $\operatorname{Re}z>\sigma$, so analytic uniqueness extends (IHL-7) along the positive interval

$$
\sigma<y<\sigma^{-1}.
\tag{IHL-8}
$$

More formally, use the connected component containing one of the domain where both $\operatorname{Re}z>\sigma$ and $\operatorname{Re}(1/z)>\sigma$; it contains the whole real interval (IHL-8). The right side of (IHL-7), minus $V_a(0,y)$, is holomorphic in a neighborhood of $y=\sigma$, because $\sigma^{-1}>\sigma$. It therefore continues $P$ through its real convergence boundary.

A positive Laplace transform cannot have that continuation. To see this directly, choose $b>\sigma$ sufficiently close to $\sigma$ that the continuation makes $P(b-z)$ holomorphic on $|z|<R$ with $R>b-\sigma$. Its Taylor coefficients are

$$
[z^k]P(b-z)=
\frac{(2\pi)^k}{k!}
\int E^k e^{-2\pi bE}\,d\mu(E)\ge0.
\tag{IHL-9}
$$

For $b-\sigma<r<R$, convergence of the Taylor series and Tonelli's theorem give

$$
\sum_{k\ge0}[z^k]P(b-z)r^k
=\int e^{-2\pi(b-r)E}\,d\mu(E)<\infty,
\tag{IHL-10}
$$

contradicting the definition of $\sigma$. Thus $\sigma\le0$, proving convergence at all positive temperatures. Analytic uniqueness now extends (IHL-7) to the whole positive axis. This argument proves the needed positive-abscissa singularity directly; no asymptotic density theorem or moment determinacy assumption is used. $\square$

The lemma is about the limit measure. It does not assert that the approximating sequence has uniform thermal bounds at every $y<t_0$.

## Local integral completion theorem

Choose a small real open rectangle $U$ about $(x,y)=(0,1)$ such that

$$
\inf_{(x,y)\in U}
\min\left(y,\frac{y}{x^2+y^2}\right)>t_0.
\tag{IHL-11}
$$

Such a rectangle exists since $t_0<1$. Enumerate a countable dense subset $\{\tau_j\}_{j\ge1}$ of $U$.

**Theorem.** The following statements are equivalent.

1. At some $a_*\in K$, an admissible integral modular spectrum has shifted gap at least $g(a_*)$.
2. For every $N$, a finite positive integer spectrum $\mu_N$ at some $a_N\in K$ satisfies (IHL-2) and

    $$
    |\mathcal D_N(iY)|\le N^{-1},
    \qquad
    |\mathcal D_N(\tau_j)|\le N^{-1}
    \quad(1\le j\le N).
    \tag{IHL-12}
    $$

The same sufficiency holds if the first residual in (IHL-12) is only uniformly bounded. The theorem preserves the full multiplicity-one vacuum, integer spins, uncensored support, discreteness, positive integer multiplicities, nonemptiness, and all-temperature summability.

Taking $K=\{a\}$ gives the fixed-charge equivalence. Exact feasibility of every finite local constraint set is a sufficient special case of statement 2. The equivalence is stated with arbitrarily accurate finite fits because an exact infinite spectrum can always be truncated to that accuracy, whereas exact finite interpolation is a separate assertion and is not assumed in the converse.

**Proof of sufficiency.** Equation (IHL-5) gives a common finite bound $M$ for $P_N(0,t_0)$. Hence, for every $R<\infty$,

$$
\mu_N\{E\le R\}\le M e^{2\pi t_0R}.
\tag{IHL-13}
$$

Only finitely many integer spin rows meet this band, by $|J|\le E$. Pass to a subsequence with $a_N\to a_*\in K$, and use diagonal compactness of the finitely many unit atoms in each bounded band. The vague limit $\mu_*$ is again a locally finite integer counting measure. Atoms can merge, adding their integer multiplicities, and can escape to infinity; neither operation creates fractional or continuous mass on a compact set. Continuity of $g$ preserves the support condition $E\ge\max(g(a_*),|J|)$.

For every $t>t_0$, the uniform tail estimate

$$
\int_{E>R}e^{-2\pi tE}\,d\mu_N
\le M e^{-2\pi(t-t_0)R}
\tag{IHL-14}
$$

promotes vague convergence to convergence of the thermal transforms and Fourier transforms at those temperatures. Fatou's lemma also gives $P_*(0,t_0)\le M$.

There is uniform holomorphic convergence on every compact subset of the two-variable tube

$$
\operatorname{Re}y-|\operatorname{Im}x|>t_0.
\tag{IHL-15}
$$

Indeed, $|J|\le E$ bounds the modulus of a primary term by $e^{-2\pi(\operatorname{Re}y-|\operatorname{Im}x|)E}$. A fixed positive margin in (IHL-15) gives (IHL-14), including every fixed derivative by absorbing its polynomial energy factor into a smaller margin. Vacuum terms converge as $a_N\to a_*$. Condition (IHL-11) puts both original and reflected physical arguments inside this tube, with a uniform margin on smaller compact subsets of $U$.

Thus the limiting crossing defect vanishes on the dense set and, by continuity, throughout $U$. In particular the thermal identity (IHL-7) holds near $y=1$ for the energy marginal of $\mu_*$. The lemma proves all-temperature thermal convergence of this measure.

Now $P_*(x,y)$ is real analytic on the whole physical upper half-plane, with the corresponding local holomorphic two-variable extension. Its full $S$ defect is real analytic there as well, and is zero on the nonempty open set $U$. Real-analytic uniqueness on the connected upper half-plane gives exact $S$ invariance everywhere. Integer spin gives exact $T$ invariance. The canonical vacuum remains fixed with multiplicity one.

The limit cannot be empty. If it were, (IHL-7) would make the vacuum alone invariant: its left side grows exponentially as $y\to\infty$, while $y^{-1}V_{a_*}(0,1/y)\sim4\pi^2y^{-3}$. This is impossible for $a_*>0$. Local finiteness and nonemptiness give an attained first primary energy. All requested properties follow.

**Proof of necessity.** Truncate an exact integral spectrum at increasing energy. For any fixed finite set of observations, the original and reflected heights are bounded below by a positive number. Absolute thermal convergence makes the omitted tails arbitrarily small there. The truncated measure remains finite and integral, with the same support constraint. Taking $a_N=a_*$ and a sufficiently large cutoff for each $N$ gives (IHL-12). $\square$

## A genuine local jet hierarchy

The dense-patch observations can be replaced by all mixed crossing jets at $i$. Retain the one thermal observation at $iY$. At level $N$, require that each derivative

$$
\left.\partial_x^p\partial_y^q\mathcal D_N(x,y)
\right|_{(0,1)}
\quad(p,q\ge0,\ p+q\le N)
\tag{IHL-16}
$$

has modulus at most $N^{-1}$. Exact zero conditions are a special case. The holomorphic convergence from (IHL-15) passes every fixed derivative to the limit. Every Taylor coefficient of the limiting defect vanishes, so the defect is zero on a neighborhood of $i$. The preceding proof applies unchanged. Conversely, truncating a thermally summable exact spectrum controls every finite collection of these jets, since their energy and spin factors have only finite polynomial degree.

These are the actual crossing jets of the complete vacuum-plus-primary sum. They do not impose $P=W_a$, so they do not inherit the stronger target's [finite derivative ceiling](integer-all-level-limit.md). Their limit generally has

$$
P_*(0,y)=W_{a_*}(y)+H(y),
\qquad H(y)=y^{-1}H(1/y),
\tag{IHL-17}
$$

with $H\ne0$ when the shifted gap is positive. The theorem leaves that homogeneous freedom intact while proving that its integral spectral realization, if the hierarchy is feasible, is globally modular.

## Consequence for the finite-grid route

For large compact charge windows with $g_0>1/(4\pi)$, choose $Y>1$ arbitrarily close to one and a still smaller rectangle $U$. All observations in (IHL-12), or all jets in (IHL-16) together with $iY$, then lie in one prescribed neighborhood of $i$. The local-to-global theorem needs no observations whose temperatures tend to zero or infinity.

This sharpens the completion target for the [fixed physical grid witnesses](self-dual-grid-frame.md). To construct an exact spectrum in one fixed bounded charge window, it suffices to continue genuine local crossing and the one cap to every order in that window. The theorem does not provide that continuation. Existing witnesses only allow a fixed small linear observation order relative to $a$, so increasing their order without bound still forces their known charge threshold to escape the window.

The failure of the escaping-charge substitution is quantitative. At $g(a_N)=\kappa a_N$ and fixed $Y>1$, bounded crossing residual gives the actual thermal mass

$$
P_N(0,t_0)=\exp[2\pi Y a_N+O_Y(1)]
\quad(a_N\to\infty),
\tag{IHL-18}
$$

The upper bound is (IHL-5); the matching lower bound follows from the exact equation behind (IHL-4), since $Y P_N(0,Y)\ge0$ and the larger vacuum term is $YV_{a_N}(0,Y)$. Thus there is no uniform thermal compactness bound. Moreover, the entire support lies above $\kappa a_N$, so these unrescaled counting measures converge vaguely to zero on every fixed bounded energy band. The vacuum parameter has no finite limit. Normalizing the thermal mass can produce a nonzero scaled limit, but it rescales each unit atom by a charge-dependent real factor and therefore does not preserve the integer counting-measure argument. In the existing linear-order construction, solving order $N$ by taking $a_N\ge N/\eta$ exhibits exactly this mismatch; no choice of a denser local grid removes it.

There is also a finite exclusion consequence. If no admissible spectrum exists in a chosen compact charge window with the required gap, then some finite level of (IHL-12), and separately some finite level of the jet version, is infeasible. Otherwise the theorem would construct one. Thus even an obstruction that was originally proved using distant thermal data has a finite witness inside this local hierarchy, although this argument gives neither its order nor its conditioning. Known upper bounds provide examples, such as a sufficiently large compact window with shifted gap $a/2$, for which this local finite failure must occur.

For the limsup objective, one may take compact windows $K_m$ whose lower endpoints tend to infinity, and a desired slope $s$ with $g_m(a)=s(12a+1)-a>0$. Feasibility of every local level inside each fixed $K_m$ gives a sequence of exact integral spectra with slope at least $s$. The two limits remain ordered: first all local levels within a bounded window, then the windows move to infinity. The [relative-error patch examples](relative-crossing.md) still do not meet this condition, since their charges escape and their absolute defects need not vanish.

The gain is a genuine compactness and convergence mechanism: positivity forbids a hidden positive thermal convergence boundary after local reciprocity is established. It closes the global analytic and integral limit step from local data. The unresolved task is constructing all-level feasible data with the required gap while charge remains in its assigned compact window, or finding the finite local obstruction that prevents that construction.
