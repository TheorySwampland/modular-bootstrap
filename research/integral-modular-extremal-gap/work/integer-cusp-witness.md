# Integer witness for a fixed cusp family

Date: 2026-10-23. Status: the existing positive witnesses for fixed rational-cusp evaluations and fixed thermal/parity jets are upgraded to exact positive integer witnesses. The corrections move energy nodes by exponentially small amounts. Consequently no periodic count cut, joint lattice cut, or other valid integrality constraint can exclude the tested gap using only either fixed crossing family. The witness is finite and is not a modular spectrum.

The [entry](../ENTRY.md) was read in full. The input is the exact positive construction in [rational-cusp witness](rational-cusp-witness.md) and [Gaussian parity envelope](gaussian-parity-envelope.md). The new step is integer realization, including a bounded nonlinear correction at the actual physical nodes. This differs from the [linear self-dual jet witness](linear-jet.md): it treats nonlocal fixed temperatures and coupled rational-cusp characters, with arbitrary charge-dependent coefficients on the fixed response space. New deductions await separate review.

## Statement

Fix a finite family of rational-cusp evaluation rows

$$
K_{q,r,t}(E,J)=\sqrt t\,\chi_{q,r}(J)e^{-\nu_qtE}
-t^{-1/2}\chi_{q,s}(J)e^{-\nu_qE/t},
\quad \nu_q=\frac{2\pi}{q},\quad rs\equiv-1\pmod q,
\tag{1}
$$

where $\chi_{q,r}(J)=\cos(2\pi rJ/q)$ and $r$ is a primitive residue. The thermal row has $q=1$, $r=s=0$. Use the reciprocal relation to orient temperatures with $0<t\le1$, merge repeated rows, and at $t=1$ retain one row from each nonzero two-character orbit. The complete vacuum value is

$$
V_{q,r,t}=\sqrt t\,e^{\nu_qta}H_{q,r}(t)
-t^{-1/2}e^{\nu_qa/t}H_{q,s}(1/t),
$$

$$
H_{q,r}(u)=1-2e^{-\nu_qu}\cos(2\pi r/q)+e^{-2\nu_qu}.
\tag{2}
$$

Thus both level-one nulls and the level-two term are retained.

**Theorem 1.** For every fixed $0<\kappa\le1$ and every sufficiently large real $a$, there is a finite positive integer counting measure $\mu_a$ with a protected unit scalar at $E=\kappa a$, every other atom at $E>a$, and bounded integer spins, such that

$$
\int K_{q,r,t}\,d\mu_a=-V_{q,r,t}
\tag{3}
$$

for every row of the fixed family. The measure is spin symmetric, so the sine parts of these same cusp equations also hold exactly. Its number of distinct weight pairs is bounded by a constant depending on the family, while its integer multiplicities may grow exponentially with $a$.

**Theorem 2.** Fix finitely many thermal response jets $\partial_t^kB_t(E)$ and parity response jets $(-1)^J\partial_s^kB_s(E/2)$, where

$$
B_t(E)=\sqrt t\,e^{-2\pi tE}-t^{-1/2}e^{-2\pi E/t}.
\tag{4}
$$

For every fixed $0<\kappa<1$ and all sufficiently large real $a$, there is a finite positive integer witness for their complete vacuum crossing values, with a protected unit scalar at $E=\kappa a$ and all other energies above that gap. Only spins zero and one are needed.

The two theorems have different hypotheses. Theorem 1 does not assert arbitrary derivative orders at general rational cusps. Theorem 2 does not impose every row in an additional rational-cusp network. The locations, family size and derivative orders are fixed in both statements; the conclusions are exact at each sufficiently large charge.

## A finite nonlinear correction

We use the following elementary quantitative form of the inverse function argument. Suppose a finite-dimensional residual map $R_a(u)$, $u\in\mathbb R^m$, satisfies on a fixed ball

$$
\|R_a(0)\|\le\varepsilon_a\to0,\qquad
\|D R_a(0)^{-1}\|\le C,\qquad
\sup\|D^2R_a\|\le M,
\tag{5}
$$

with $C,M$ independent of $a$. Then, for large $a$, $R_a(u_a)=0$ for some $\|u_a\|\le2C\varepsilon_a$.

Indeed, the map $u\mapsto u-D R_a(0)^{-1}R_a(u)$ is a contraction of the ball of radius $2C\varepsilon_a$ into itself once $2C^2M\varepsilon_a$ is sufficiently small. This controls the full nonlinear residual; an invertible first derivative alone would not suffice.

## Periodic residue packet

Let $L$ be the least common multiple of the fixed denominators. Index the distinct denominator-temperature blocks by $j=(q_j,t_j)$. Modify the positive real witness by placing its baseline nodes at

$$
E_j=\frac{a}{t_j^2}+1,
\qquad D_j=t_j^{-1}e^{2\nu_{q_j}a/t_j+\nu_{q_j}t_j}.
\tag{6}
$$

The offset one leaves room for the later small negative movements. Its compensating factor in $D_j$ keeps the direct normalized diagonal exactly unchanged.

The finite real weight solve in the rational-cusp note still applies: shifting every node by one multiplies off-diagonal entries by fixed constants, while all their strict exponential gaps remain. It gives exact positive residue vectors $v_j(\rho)$, $0\le\rho<q_j$, with constants

$$
0<c_0\le v_j(\rho)\le C_0<\infty
\tag{7}
$$

independent of sufficiently large $a$. The corresponding real measure has weight $D_jq_jv_j(\rho)/(2L)$ at each of the two spins $\ell,-\ell$ for every $0\le\ell<L$ with $\ell\equiv\rho\pmod{q_j}$. At spin zero the two copies are combined. Its moments are exactly the right sides of (3).

Round these individual packet multiplicities by

$$
n_{j,\rho}=\operatorname{round}\!\left(\frac{D_jq_j}{2L}v_j(\rho)\right).
\tag{8}
$$

They are positive for large $a$. Every occurrence of a residue $\rho$ uses the same integer $n_{j,\rho}$, and its positive/negative spin pair shares one energy. This correlated rounding preserves residue periodicity and spin symmetry exactly.

Normalize a target row $i=(q_i,r_i,t_i)$ by

$$
A_i=t_i^{-1/2}e^{\nu_{q_i}a/t_i}.
\tag{9}
$$

The rounding error has size $O(e^{-c a})$ in every normalized row for some $c>0$. There are only finitely many copies, each rounding error is at most one half, and its normalized response is bounded by

$$
C e^{-\nu_{q_i}(t_i+1/t_i)a}.
\tag{10}
$$

The protected atom at $(\kappa a,0)$ adds a normalized error at most $C e^{-\nu_{q_i}(\kappa t_i+1/t_i)a}$. This also decays exponentially. The complete vacuum is unchanged.

## Energy movement and denominator hierarchy

For primitive cosine residues, use the dual vectors from the positive witness,

$$
e_{q,r}(\rho)=\frac{\chi_{q,r}(\rho)}{\sum_{\ell=0}^{q-1}\chi_{q,r}(\ell)^2}.
\tag{11}
$$

They have zero mean in nonthermal sectors and pair to the corresponding distinct cosine character with value one. At $t_j<1$, introduce one variable $u_{j,r}$ per selected character and set the common movement on residue $\rho$ to

$$
\Delta_j(\rho;u)
=-\frac{1}{\nu_{q_j}t_jv_j(\rho)}
\sum_r u_{j,r}e_{q_j,r}(\rho).
\tag{12}
$$

For a thermal block, use $e_{1,0}=1$. At a self-dual nonzero character orbit, replace the direction $e_{q,r}$ in (12) by $(e_{q,r}-e_{q,s})/2$ and put $t_j=1$. These movements are bounded linear functions of $u$, uniformly in $a$, by (7).

The denominator structure is essential for controlling curvature. For every $u$, the counts and shifted energies of block $j$ remain periodic in $\ell$ modulo $q_j$. Orthogonality on the common residue ring therefore gives

$$
\text{block }j\text{ contributes to a primitive }q_i\text{ row only if }q_i\mid q_j.
\tag{13}
$$

This holds for the nonlinear exponential response and all its $u$-derivatives, not only for the first derivative. It prevents a large low-denominator packet from generating a higher-denominator error after movement.

For a proper divisor $q_i\mid q_j$, $q_i<q_j$, the leading normalized exponent of a direct row term is

$$
a\left[\frac{2\nu_{q_j}}{t_j}
-\nu_{q_i}\left(\frac{t_i}{t_j^2}+\frac1{t_i}\right)\right]
\le -\frac{2a(\nu_{q_i}-\nu_{q_j})}{t_j}<0.
\tag{14}
$$

Here $t_i/t_j^2+1/t_i\ge2/t_j$. The reflected term has an exponent no larger, since $t_i\le1$. Bounded energy movements multiply these estimates only by fixed constants.

At equal denominators and distinct fixed temperatures, the same strict Gaussian separation used in the real witness applies. For the direct term its exponent is

$$
-\frac{\nu_q a(t_i-t_j)^2}{t_it_j^2}<0.
\tag{15}
$$

The reflected exponent is also strictly negative unless both temperatures are one. At the same nonself-dual block, differentiating the direct exponential in (12) cancels its factor $-\nu_qt_jv_j(\rho)$, leaving the dual character direction. At a self-dual orbit the difference character and its half-difference direction give the same unit diagonal. The resulting exact normalized Jacobian satisfies

$$
D R_a(0)=I+o(1).
\tag{16}
$$

Integer rounding changes this Jacobian only by exponentially small terms: replace $D_jq_jv_j/(2L)$ by $n_{j,\rho}$, use their bounded absolute difference, and apply the normalized one-copy estimate (10). The possible loss of character orthogonality inside a denominator is therefore harmless. Periodicity between denominators remains exact.

The same estimates prove a uniform Hessian bound on a fixed $u$-ball. Terms forbidden by (13) are identically zero. Proper-divisor terms satisfy (14); distinct-temperature terms satisfy (15) and the corresponding reflected inequality. A same-block second derivative has bounded normalized size because it introduces only fixed temperature factors and bounded coefficients from (12). The number of terms is fixed.

Together, (10), (16) and the Hessian estimate establish all hypotheses of (5) with $\varepsilon_a=O(e^{-ca})$. Hence the exact zero has $u_a=O(e^{-ca})$, and every energy displacement is $O(e^{-ca})$. The nonprotected nodes remain above $a+1/2$, while the protected unit scalar remains fixed. All multiplicities stay positive integers. This proves Theorem 1, including every retained null factor and every sine equation of the chosen network.

## Fixed thermal and parity jet

For Theorem 2, use the exact Gaussian quadratures in the parity-envelope note. Orient the distinct temperatures with $0<t_i\le1$. In either sector put $\nu=2\pi$ thermally and $\nu=\pi$ for parity. After an invertible triangular change of jet coordinates, each block has normalized rows whose direct part is

$$
\phi_{i,k}(E)=\left(\frac{E-a/t_i^2}{\sqrt a}\right)^k e^{-\nu t_iE},
\tag{17}
$$

plus exponentially smaller crossed terms for $t_i<1$. The self-dual block is enlarged to the corresponding finite polynomial space. The exact positive witness has nodes and weights

$$
E_{i,\ell}=a/t_i^2+\sqrt a\,z_{i,\ell},\qquad
w_{i,\ell}=A_i e^{\nu t_iE_{i,\ell}}c_{i,\ell},
\tag{18}
$$

where $c_{i,\ell}$ tend to strictly positive Gaussian quadrature weights and the fixed $z_{i,\ell}$ give invertible Vandermonde blocks. Its complete targets retain the thermal null combination with signs $(1,-2,1)$ and the parity combination $(1,2,1)$.

Round every parity weight to its nearest positive integer. Each thermal weight is shared equally between spins zero and one; round each half to a common positive integer and move the two equal-count atoms together. Their parity contributions then cancel exactly at every stage.

The normalized rounding residual, including the protected unit atom, is exponentially small. Every atom lies above $\kappa a$ for large $a$, every derivative order is fixed, and each row is divided by its exponentially large $A_i$. Polynomial factors in $a$ can be absorbed into a smaller positive exponential rate.

Move one common energy variable per thermal pair and one per parity node. Its normalized derivative column in its own block tends to

$$
-\nu t_i c_{i,\ell}(z_{i,\ell}^k)_k.
\tag{19}
$$

The derivative of the centered polynomial in (17) costs $O(a^{-1/2})$ and disappears in this limit. Thus each diagonal block is an invertible Vandermonde matrix times nonzero diagonal factors. Distinct-temperature couplings decay by the saddle separation in the parity-envelope note. The thermal response induced by parity atoms is exponentially smaller than the thermal target, and the reverse coupling is exactly zero because thermal pairs move together. The full derivative matrix consequently has a bounded inverse.

The same normalized formulas with one additional energy derivative bound the Hessian uniformly on a fixed movement ball. Applying (5) gives exact correction by exponentially small movements. The margin $(1-\kappa)a-O(\sqrt a)$ keeps all nonprotected atoms above the gap. This proves Theorem 2.

## Consequence for arithmetic exclusion

Let $\mathcal F$ be either fixed response space covered above. At every sufficiently large charge, its exact vacuum moment vector is attained by the corresponding finite integer witness, independently of the coefficients chosen in $\mathcal F$.

In particular, suppose $q,w\in\mathcal F$ have complete vacuum values $b,B$ and satisfy the full-domain [periodic-cut majorization](periodic-modular-count-cut.md)

$$
w(E,J)\ge\pi_{\{b\}}(q(E,J)).
$$

Evaluating on the integer witness gives

$$
B=\int w\,d\mu_a\ge\int\pi_{\{b\}}(q)\,d\mu_a\ge1.
\tag{20}
$$

Thus the required strict budget $B<1$ is impossible in that fixed space. The same reasoning applies to a [joint lattice cut](joint-lattice-count.md) whose response components and majorant belong to $\mathcal F$, or to any other valid integer-count inequality used with only these exact crossing constraints. The coefficients, periodic profile and lattice metric may depend arbitrarily on charge. The witness is chosen before those coefficients.

This conclusion is stronger than the old positive-real witness: a nonlinear integrality inequality cannot distinguish the newly constructed finite integer spectrum. It also differs from a small-response argument, since $q$ may have arbitrarily large excursions through many integer levels.

Every witness has finite support and thermal summability, and its associated character sum is exactly $T$-invariant. It obeys only the prescribed finite collection of modular equations. Theorem 1 at $\kappa=1$ has gap slope tending to $1/6$, above the full modular upper bound, so it cannot be fully modular. No limiting spectrum or new lower bound follows.

The result leaves moving or coalescing temperatures, increasing family size, growing cusp denominators, increasing derivative order, and non-evaluation functionals open. The finite matrix and Hessian estimates are not uniform under those changes. A successful periodic certificate must change the response space with charge or use information outside these fixed families; arbitrary coefficient cancellation and arithmetic postprocessing inside them do not suffice.
