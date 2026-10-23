# Exterior power integrality and its thermal resolution

The full exterior-power hierarchy is an exact nonlinear reformulation of integer multiplicity. For a locally finite discrete spectrum, positivity of every exterior-power coefficient at a single temperature and a generic spin tilt already detects every fractional multiplicity. However, modular vacuum growth makes this hierarchy automatically positive through exponentially large order at every fixed hot temperature. Thus the direct fixed-order hot replica test cannot distinguish the real and integral classes at large charge. A useful application must resolve colder data, localize the spectrum, approach the self-dual boundary, or control orders beyond the explicit barrier below.

The [entry](../ENTRY.md) and [problem](../input/59-integral-modular-extremal-gap.md) were read in full. This is a new nonlinear mechanism, separate from the existing [repair-based integrality transfer](integrality-transfer.md). The deductions below are complete for their stated hypotheses and await separate review; they do not change the current gap bracket. The auxiliary exterior algebra is a counting construction and assumes no OPE or physical replica theory.

## Definition

Let

$$
\mu=\sum_\alpha d_\alpha\delta_{(E_\alpha,J_\alpha)},
\qquad E_\alpha\ge\max(g,|J_\alpha|),
\qquad J_\alpha\in\mathbb Z,
\qquad g>0,
\tag{1}
$$

be a positive locally finite discrete measure with all-temperature thermal summability. Coincident weight pairs are merged, and initially the $d_\alpha$ may be arbitrary positive real numbers. For $y>0$ and $|u|<1$, set

$$
\varepsilon_\alpha(u)=E_\alpha+uJ_\alpha,
\qquad
P(y,u)=\sum_\alpha d_\alpha e^{-2\pi y\varepsilon_\alpha(u)}.
\tag{2}
$$

The tilted energy is at least $(1-|u|)E_\alpha$, so all sums below converge. Define the germ

$$
\Xi_{y,u}(z)
=\exp\left[\sum_{k\ge1}\frac{(-1)^{k-1}}k z^kP(ky,u)\right]
=\prod_\alpha\left(1+z e^{-2\pi y\varepsilon_\alpha(u)}\right)^{d_\alpha},
\qquad
e_n(y,u)=[z^n]\Xi_{y,u}(z).
\tag{3}
$$

The logarithmic series initially converges for $|z|<e^{2\pi y(1-|u|)g}$. Every $e_n$ is an explicit finite polynomial in $P(y,u),\ldots,P(ny,u)$. In particular,

$$
e_1=P_1,
\qquad
e_2=\frac{P_1^2-P_2}{2},
\qquad
e_3=\frac{P_1^3-3P_1P_2+2P_3}{6},
\tag{4}
$$

where $P_k=P(ky,u)$. No modular transformation law for $\Xi$ or for an individual $e_n$ is assumed.

## Exact detection

**Theorem 1.** Fix $y>0$ and $u\in(-1,1)$. Merge atoms having the same tilted energy, and denote their total masses by $D_\varepsilon$. The following are equivalent:

1. Every $D_\varepsilon$ is a positive integer.
2. Every $e_n(y,u)$ is nonnegative.
3. The germ $\Xi_{y,u}$ extends to an entire function.

**Proof.** If every mass is integral, the product in (3) is a product of linear factors with nonnegative coefficients. Since $\sum_\varepsilon D_\varepsilon e^{-2\pi y\varepsilon}<\infty$, it converges uniformly on compact subsets of the complex plane. This proves both the coefficient assertion and entire continuation.

Conversely, suppose that $\varepsilon_*$ is the smallest tilted energy having noninteger total mass $D_*$. Such a minimum exists by local finiteness and the positive lower bound on the tilted energy. Put $R=e^{2\pi y\varepsilon_*}$. The finitely many lower-energy factors are polynomials, and all higher-energy factors are holomorphic in a disk strictly larger than $|z|<R$. Near $z=-R$ their product is nonzero: the lower factors have their distinct zeros closer to the origin, and the higher factors have positive values at $-R$, with a convergent logarithmic sum. Consequently,

$$
\Xi_{y,u}(z)=H(z)(1+z/R)^{D_*},
\qquad H(-R)\ne0,
\tag{5}
$$

with $H$ holomorphic near the closed disk of radius $R$. Thus the Taylor radius is exactly $R$, and $-R$ is a nonremovable branch point. On the other hand, the product has a holomorphic continuation through every positive real $z$: on any compact neighborhood of such a point its logarithmic tail is bounded by a constant times $\sum D_\varepsilon e^{-2\pi y\varepsilon}$.

A power series with nonnegative coefficients and finite radius $R$ must be singular at the positive point $R$, by the Vivanti–Pringsheim theorem. This contradicts that continuation. The same branch point also excludes entire continuation. The theorem is the standard boundary-singularity statement, recorded for example as Theorem IV.3 in [Flajolet's analytic-combinatorics lecture](https://algo.inria.fr/flajolet/Teach/fascII.pdf); no coefficient asymptotic is needed here. $\square$

The collision set

$$
\left\{\frac{E_\beta-E_\alpha}{J_\alpha-J_\beta}:
J_\alpha\ne J_\beta\right\}\cap(-1,1)
\tag{6}
$$

is countable. Outside it, the projection to tilted energy is injective. Hence a single generic tilt and a single fixed temperature detect the full pairwise integrality. A spectrum-independent countable formulation is

$$
d_\alpha\in\mathbb Z_{>0}\ \text{for every }\alpha
\quad\Longleftrightarrow\quad
e_n(y,u)\ge0
\ \text{for every }n\ge0\text{ and }u\in\mathbb Q\cap(-1,1),
\tag{7}
$$

at any chosen fixed $y>0$. Indeed, each finite polynomial $e_n(y,u)$ is continuous in $u$, uniformly on compact subintervals of $(-1,1)$ by thermal summability. Positivity on rational tilts therefore extends to a generic tilt, where Theorem 1 applies.

The scalar test $u=0$ sees only the total multiplicity at each energy. For example, masses $1/2$ at two distinct spins $J=\pm1$ and a common $E\ge1$ pass every scalar exterior-power test. This is a limitation of the projection, not of (7).

## Explicit detection order

There is a complementary elementary proof when temperature is allowed to vary. At a tilt with distinct energies, let $\varepsilon_*$ be the first fractional mass, write $m=\lfloor D_*\rfloor$, and let

$$
M=\sum_{\varepsilon<\varepsilon_*}D_\varepsilon\in\mathbb Z_{\ge0},
\qquad n_*=M+m+2.
\tag{8}
$$

The occupation expansion is

$$
e_n(y,u)
=\sum_{\sum_\varepsilon r_\varepsilon=n}
\left(\prod_\varepsilon\binom{D_\varepsilon}{r_\varepsilon}\right)
e^{-2\pi y\sum_\varepsilon r_\varepsilon\varepsilon}.
\tag{9}
$$

At $n=n_*$, its unique lowest-energy nonzero occupation fills every lower integer level to capacity and takes $m+2$ copies at $\varepsilon_*$. Its coefficient is $\binom{D_*}{m+2}<0$. All other nonzero occupations have a strictly larger total energy. Fixed-order absolute convergence follows, for $1\le k\le n$, from

$$
\left|\binom Dk\right|\le C_n(D+D^k),
\tag{10}
$$

thermal summability of $\sum D e^{-2\pi ky\varepsilon}$, and summability of the $k$th powers of the summable positive sequence $D e^{-2\pi y\varepsilon}$. The occupation energies are locally finite. Therefore the lowest term dominates as $y\to\infty$, and $e_{n_*}(y,u)<0$ for all sufficiently large $y$.

This constructive witness may have very high order: it must fill all lower integer states before exposing the first fractional capacity. The fixed-temperature theorem removes the need to choose a cold limit, but provides no upper bound on the first negative order.

For a different exact limitation, fix an integer $N\ge1$. If every noninteger atomic mass is at least $N-1$, then every occupation coefficient through order $N$ in (9) is nonnegative, at every temperature and tilt. Indeed, the factors $D,D-1,\ldots,D-r+1$ are nonnegative for every $r\le N$. Finite-order exterior positivity consequently cannot detect an arbitrarily large fractional multiplicity without an independent upper bound or subtraction of known lower states. This statement concerns arbitrary spectral measures; it does not construct a fractional modular spectrum.

## Modular hot-temperature barrier

The following estimate applies equally to positive real and integral multiplicities and uses no discreteness beyond the preceding interpretation of the hierarchy.

**Theorem 2.** Let $P(y)=P(y,0)$ be the primary transform of any positive modular spectrum with shifted gap $g>0$. Set

$$
r_y=\frac{e^{-2\pi yg}}{P(y)}.
\tag{11}
$$

Then for every $n\ge1$,

$$
\left|\frac{n!e_n(y,0)}{P(y)^n}-1\right|
\le\prod_{j=0}^{n-1}(1+jr_y)-1
\le\exp\left[\frac{n(n-1)}2r_y\right]-1.
\tag{12}
$$

In particular, $n(n-1)r_y<2\log2$ implies $e_n(y,0)>0$.

**Proof.** The permutation form of the Newton identity gives

$$
n!e_n(y,0)
=\sum_{\sigma\in S_n}(-1)^{n-c(\sigma)}
\prod_{C\text{ cycle of }\sigma}P(|C|y).
\tag{13}
$$

The gap gives $P(ky)\le e^{-2\pi yg(k-1)}P(y)$ for every integer $k\ge1$. After dividing by $P(y)^n$, each nonidentity permutation is bounded in absolute value by $r_y^{n-c(\sigma)}$. The unsigned permutation sum is the elementary cycle-counting identity

$$
\sum_{\sigma\in S_n}r^{n-c(\sigma)}
=\prod_{j=0}^{n-1}(1+jr).
\tag{14}
$$

Removing the identity term and using $1+x\le e^x$ proves (12). $\square$

Now retain the exact vacuum null factor,

$$
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad a=(c-1)/12.
\tag{15}
$$

Modularity on the imaginary axis states

$$
P(y)=\frac{P(1/y)+V_a(1/y)}{y}-V_a(y).
\tag{16}
$$

At every fixed $0<y<1$, positivity therefore gives

$$
P(y)\ge A_a(y):=y^{-1}V_a(1/y)-V_a(y)
=\exp[2\pi a/y+O_y(1)]>0
\tag{17}
$$

for all sufficiently large $a$. For any family having $g\ge\kappa a$ with fixed $\kappa>0$,

$$
r_y\le\exp[-2\pi a(1/y+\kappa y)+O_y(1)].
\tag{18}
$$

Combining (12) and (18), if

$$
\limsup_{a\to\infty}\frac{\log n_a}{a}
<\pi(1/y+\kappa y),
\tag{19}
$$

then all exterior coefficients through order $n_a$ are strictly positive for every sufficiently large charge in the real class. Their normalized ratio in (12) tends to one uniformly through that order. In particular every fixed, polynomial, or subexponential order is automatically positive at a fixed hot temperature. This is a universal obstruction to this specific unfiltered integrality test; it makes no assertion that other nonlinear tests cannot improve a bound.

## Tilted modular budget

The same conclusion retains spin. Polarize the two chiral inverse temperatures as

$$
y_L=y(1+u),\qquad y_R=y(1-u),
\qquad
y'=\frac1{y(1-u^2)}.
\tag{20}
$$

Thermal summability makes the two-variable character sum holomorphic for positive real parts of both chiral inverse temperatures. The physical modular identity extends there by analytic uniqueness. With

$$
W_a(y,u)
=e^{2\pi ay}(1-e^{-2\pi y(1+u)})(1-e^{-2\pi y(1-u)}),
\tag{21}
$$

the exact polarized $S$ identity is

$$
P(y,u)
=\frac{P(y',-u)+W_a(y',-u)}{y\sqrt{1-u^2}}-W_a(y,u).
\tag{22}
$$

For a fixed pair $(y,u)$ with $y^2(1-u^2)<1$, the transformed vacuum has strictly larger exponential rate. Equations (11)–(19) consequently hold after replacing $g$ by $(1-|u|)g$ and $1/y$ by $y'$. The corresponding automatic-positivity range is

$$
\limsup_{a\to\infty}\frac{\log n_a}{a}
<\pi\left[\frac1{y(1-u^2)}+\kappa y(1-|u|)\right].
\tag{23}
$$

The estimate is for fixed temperatures and tilts strictly inside the indicated region. It does not cover the self-dual curve, a charge-dependent approach to it, or the light-cone endpoints $|u|=1$.

Every replica value has an exact modular substitution. In the scalar case,

$$
P(ky)=\frac{P(1/(ky))+V_a(1/(ky))}{ky}-V_a(ky),
\qquad 1\le k\le n.
\tag{24}
$$

Substituting these expressions into (13) is legitimate, but deleting any of the negative vacuum terms changes the condition. In particular, a cold test is obtained from high-temperature data only after subtracting the full large vacuum image separately in every cycle length. Vacuum dominance by itself does not control the sign after those cancellations. No positivity or modular invariance of a fictitious exterior-power torus partition function is available.

## Spectral plateau

There is a complementary quadratic identity that projects directly onto equal weight pairs. For fixed $y>0$, set

$$
Q_y(t,x)=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}
e^{itE_\alpha+2\pi ixJ_\alpha}.
\tag{25}
$$

Absolute convergence and dominated convergence give the exact long-time, spin-averaged plateau

$$
\lim_{T\to\infty}\frac1{2T}\int_{-T}^{T}\int_0^1
|Q_y(t,x)|^2\,dx\,dt
=\sum_\alpha d_\alpha^2e^{-4\pi yE_\alpha}.
\tag{26}
$$

Integral multiplicities therefore imply that this quantity is at least $P(2y,0)$. This retains individual spins even when energies coincide. It is weaker than the complete hierarchy: every real spectrum with all $d_\alpha\ge1$ also passes it. The plateau is an actual long-time limit, so a finite observation window requires a bound on unresolved near-degenerate pairs; local finiteness alone supplies no uniform charge-dependent resolution scale. Modular invariance of the original torus function does not supply a separate invariant transformation law for the two-point product in (26).

## Consequence for the research route

Equation (7) supplies a countable exact nonlinear replacement for the integrality condition in the original discrete class. It preserves the requested genus-one scope and does not impose sewing or operator-algebra constraints. A future nonlinear exclusion may combine this hierarchy with the original modular equations; a finite positive-real solution satisfying only low replica order is not yet an integral solution.

The [general-measure criterion](fermi-measure-hierarchy.md) extends this mechanism to positive Borel measures and gives a complete compact-window feasibility hierarchy. The [localized quadratic alternative](localized-counting-hierarchy.md) retains degree two by allowing energy filters and arbitrary integer count shifts. It escapes the specific replica-order barrier below only by paying the additional localization cost.

The explicit obstruction (19), and its spinning version (23), identify why unfiltered hot replicas lose the arithmetic information: the identity permutation carries exponentially many thermally occupied states, while each coincident cycle loses the factor $r_y$. Localizing a fractional spectral cluster can avoid that averaging, but then spectral resolution and the complete modular uncertainty of the localization filter must be paid. Alternatively, near-self-dual or cold estimates must retain the signed vacuum subtractions in (24). No such uniformly controlled exclusion or matching integral construction is obtained here, and neither $\gamma_{\mathbb Z}$ nor $\gamma_{\mathbb R}$ is determined.
