# Integer witness for a growing cusp family

Date: 2026-10-23. Status: exact positive integer witnesses persist for a growing and moving rational-cusp evaluation family under an explicit observation-scale condition. The denominators, number of characters and temperature count may all grow. Residue orthogonality controls the nonlinear energy correction without a dimension-dependent Hessian loss. This rules out every arithmetic exclusion using only these families, including arbitrary charge-dependent coefficients and periodic profiles. The witness matches a finite observation system at each charge and is not a modular spectrum.

The [entry](../ENTRY.md) was read in full. This note develops the nonfixed-family opening left by the [integer cusp witness](integer-cusp-witness.md), using the explicit residue construction of the [positive rational-cusp witness](rational-cusp-witness.md). It gives a growing observation-complexity obstruction, not a refinement of an existing physical gap constant. New deductions await separate review.

## Growing observation system

Fix $0<\tau<1$ and $0<\kappa\le1$. At each real charge parameter $a$, take a finite nonempty family of rows

$$
K_{q,r,t}(E,J)=\sqrt t\,\chi_{q,r}(J)e^{-\nu_qtE}
-t^{-1/2}\chi_{q,s}(J)e^{-\nu_qE/t},
\quad \nu_q=\frac{2\pi}{q},\quad rs\equiv-1\pmod q,
\tag{1}
$$

with $\chi_{q,r}(J)=\cos(2\pi rJ/q)$ and $\tau\le t\le1$. Include thermal rows by $q=1$, $r=s=0$. Identify equal cosine characters, merge repeated rows, and at $t=1$ retain one representative of each nonzero two-character orbit. Reciprocal orientation allows rows originally above $t=1$ to be written in this form.

The complete vacuum target is

$$
V_{q,r,t}=\sqrt t\,e^{\nu_qta}H_{q,r}(t)
-t^{-1/2}e^{\nu_qa/t}H_{q,s}(1/t),
\quad
H_{q,r}(u)=1-2e^{-\nu_qu}\cos\frac{2\pi r}{q}+e^{-2\nu_qu}.
\tag{2}
$$

Every null term is retained. The imaginary parts of the same cusp equations have zero vacuum target and will be matched by spin symmetry.

Let $N=N(a)$ be the number of retained real rows, $Q=Q(a)$ the largest denominator and $L=L(a)$ the least common multiple of the denominators. Thus the number of distinct denominator-temperature blocks is at most $N$. Suppose there is $0<\delta=\delta(a)\le1$ such that

* Distinct temperatures at the same denominator are separated by at least $\delta$.
* Every temperature strictly below one satisfies $1-t\ge\delta$.

No separation between temperatures belonging to different denominators is required. If one of these conditions has no instances, it imposes no restriction on $\delta$.

Assume

$$
L\le a/2,
\qquad
\boxed{
\frac{a\delta^2}{Q\log(2NLQ)}\longrightarrow\infty.
}
\tag{3}
$$

The family may change discontinuously with charge; only these pointwise parameters and their asymptotic condition matter.

**Theorem.** For every sufficiently large $a$, there is a finite positive integer primary measure $\mu_a$ with one protected unit scalar at $E=\kappa a$, all other energies above $a$, and spins $|J|\le L-1$, such that

$$
\boxed{\int K_{q,r,t}\,d\mu_a=-V_{q,r,t}}
\tag{4}
$$

for every retained row. It has at most $2NL+1$ distinct weight pairs and is spin symmetric. The corresponding sine equations hold exactly. The full physical support $E\ge\max(\kappa a,|J|)$ is preserved.

The proof gives physical energy movements of size at most $C_\tau Q\varepsilon_a$, where

$$
\varepsilon_a=C_\tau\left[
NL e^{-4\pi a/Q}+e^{-2\pi(1+\kappa)a/Q}
\right],
\tag{5}
$$

and $Q\varepsilon_a\to0$ under (3). Constants denoted by $C_\tau,c_\tau$ below depend only on the fixed lower temperature bound, and may change between estimates.

## Uniform positive residue solve

For each denominator-temperature block $j=(q_j,t_j)$, use

$$
E_j=\frac{a}{t_j^2}+1,
\qquad
D_j=t_j^{-1}\exp\left(\frac{2\nu_{q_j}a}{t_j}+\nu_{q_j}t_j\right).
\tag{6}
$$

The offset one provides room for the final movement. Its compensating factor in $D_j$ leaves the direct normalized diagonal unchanged.

For the nonthermal cosine characters put

$$
e_{q,r}(\rho)=\frac{\chi_{q,r}(\rho)}{N_{q,r}},
\qquad N_{q,r}=\sum_{\rho=0}^{q-1}\chi_{q,r}(\rho)^2.
\tag{7}
$$

Here $N_{q,r}=q/2$ for $q\ge3$, while $N_{2,1}=2$. Distinct cosine representatives are orthogonal, and

$$
\sum_r|e_{q,r}(\rho)|\le1.
\tag{8}
$$

The positive baseline residue vectors are exactly those of the prior construction: at $t<1$, use $5+\sum_rH_{q,s(r)}(1/t)e_{q,r}$; at $t=1$, use $5-\sum_rH_{q,r}(1)e_{q,r}$ over both members of the selected orbits. Since $0<H_{q,r}<4$, they lie between one and nine. At a thermal block use $H_{1,0}(1/t)$, which is bounded below by $(1-e^{-2\pi})^2$ for every $t\le1$.

Normalize row $i$ by

$$
A_i=t_i^{-1/2}e^{\nu_{q_i}a/t_i}.
\tag{9}
$$

Introduce one residue-weight correction per row, using $e_{q,r}$ below one and $(e_{q,r}-e_{q,s})/2$ for a self-dual orbit. The resulting weight matrix $M_a$ is exactly block diagonal between distinct denominators: every correction is a pure primitive character of its own denominator. Let

$$
s_a=\frac{a\delta^2}{Q}.
$$

At equal denominators, the direct off-diagonal saddle exponent is

$$
-\frac{2\pi a}{q}\frac{(t_i-t_j)^2}{t_i t_j^2}
\le-2\pi s_a.
\tag{10}
$$

The reflected exponent is

$$
-\frac{2\pi a}{q}
\frac{(t_i-t_j)^2+(1-t_i^2)}{t_i t_j^2}.
\tag{11}
$$

It obeys the same bound unless both temperatures are one, where the chosen orbit directions give the exact diagonal and zero coupling between distinct orbits. The offset factors and all temperature prefactors are uniformly bounded because $t_i,t_j\in[\tau,1]$. Consequently

$$
\|M_a-I\|_{\infty\to\infty}
\le C_\tau N e^{-2\pi s_a}.
\tag{12}
$$

The baseline vacuum error has the uniform bound

$$
\|b_a^{\rm base}\|_\infty
\le C_\tau NQ e^{-2\pi s_a}.
\tag{13}
$$

For nonthermal rows this follows from (10)–(11) and the discarded small vacuum term in (2), which is retained as an error to be corrected. Constant parts of nonthermal residue vectors contribute only to thermal rows. Their total residue mass costs at most $Cq_j$, and their normalized saddle exponent is at most $-2\pi a$, uniformly in both temperatures. Summing at most $N$ such blocks gives the additional factor $NQ$ in (13).

Condition (3) makes both right sides tend to zero. The exact linear solve therefore produces residue vectors $v_j$ satisfying

$$
c_\tau\le v_j(\rho)\le10
\tag{14}
$$

and matching every complete vacuum row exactly before the protected atom is added.

Lift the residue vector uniformly to the common modulus $L$. At each pair of spins $\ell,-\ell$, $0\le\ell<L$, the individual real multiplicity is

$$
w_{j,\rho}=\frac{D_jq_j}{2L}v_j(\rho),
\qquad \rho=\ell\bmod q_j.
\tag{15}
$$

At zero the two copies are combined. The lower bound in (14) gives $w_{j,\rho}\ge c_\tau e^{4\pi a/Q}/(2L)$. Condition (3) makes this tend to infinity, so nearest-integer rounding leaves all multiplicities positive.

## Integer rounding and residual

Round each number in (15) to one integer $n_{j,\rho}$ and use that same value at every occurrence of the residue and at both paired spins. This keeps residue periodicity and spin symmetry exact. The number of individual paired copies is at most $2NL$.

For any target row, the normalized response of one unit primary at $E\ge a$ is at most

$$
2e^{-\nu_{q_i}(t_i+t_i^{-1})a}
\le2e^{-4\pi a/Q}.
\tag{16}
$$

Thus the rounding contribution to the residual is at most $C_\tau NL e^{-4\pi a/Q}$. Add the protected unit scalar at $(\kappa a,0)$. Its normalized contribution is bounded by

$$
2e^{-\nu_{q_i}(\kappa t_i+t_i^{-1})a}
\le2e^{-2\pi(1+\kappa)a/Q},
\tag{17}
$$

because $\kappa t+t^{-1}\ge1+\kappa$ for $0<t\le1$ and $\kappa\le1$. Equations (16)–(17) give (5). This residual includes the protected atom and every rounded packet; the vacuum target has not been changed.

## Dimension-free character estimate

Let $u$ be a vector of movement parameters, with one parameter per retained row. In block $j$, write

$$
P_{j,u}(\rho)=\sum_r u_{j,r}e_{q_j,r}(\rho)
$$

below one, using the half-difference orbit directions at one. The orthogonality in (7) and the number of distinct characters give

$$
\|P_{j,u}\|_\infty\le\|u\|_\infty,
\qquad
\sum_{\rho=0}^{q_j-1}|P_{j,u}(\rho)|^2\le\|u\|_\infty^2.
\tag{18}
$$

The same bounds hold for the thermal block, where $P=u$. At a self-dual block, disjoint half-difference orbit directions only reduce the squared norm. In particular,

$$
\sum_\rho\frac{|P_{j,u}(\rho)P_{j,v}(\rho)|}{v_j(\rho)}
\le c_\tau^{-1}\|u\|_\infty\|v\|_\infty.
\tag{19}
$$

This is the key growing-family estimate. Bounding every residue separately would introduce an unnecessary factor of $q_j$ in the nonlinear curvature.

Move each packet energy by

$$
\Delta_j(\rho;u)
=-\frac{P_{j,u}(\rho)}{\nu_{q_j}t_jv_j(\rho)}.
\tag{20}
$$

Then $\|\Delta(u)\|_\infty\le C_\tau Q\|u\|_\infty$. Work on a parameter ball $\|u\|_\infty\le c_\tau/Q$ small enough that every energy movement has absolute value at most $1/4$.

## Uniform nonlinear correction

For all parameters in this ball, counts and shifted energies remain periodic modulo the packet denominator $q_j$. Hence a primitive target denominator $q_i$ receives a contribution only if

$$
q_i\mid q_j.
\tag{21}
$$

This holds for the nonlinear response and all its parameter derivatives. It removes every potentially large forbidden denominator coupling exactly.

For a proper divisor, the normalized direct saddle exponent is at most

$$
-\frac{2a(\nu_{q_i}-\nu_{q_j})}{t_j}
\le-\frac{4\pi a}{Q},
\tag{22}
$$

since $q_j\ge2q_i$ and therefore $\nu_{q_i}-\nu_{q_j}\ge2\pi/Q$. The reflected term has no larger exponent. Bounded physical energy movements multiply these bounds only by $\tau$-dependent constants.

At zero movement, the unrounded energy derivative cancels the factor $\nu_{q_j}t_jv_j$ in (20). The remaining primitive-character orthogonality makes different denominators vanish, and (10)–(11) control the equal-denominator off-diagonal terms. Integer rounding perturbs this derivative by at most $C_\tau NLQ e^{-4\pi a/Q}$. Thus the exact rounded residual map $R_a$ satisfies

$$
\|D R_a(0)-I\|_{\infty\to\infty}
\le C_\tau\left[N e^{-2\pi s_a}
+NLQ e^{-4\pi a/Q}\right].
\tag{23}
$$

For its second derivative, (19) bounds the contribution of one real packet by its normalized saddle factor times $C_\tau(\nu_{q_i}/\nu_{q_j})^2$. The own block costs only $C_\tau$. Distinct same-denominator blocks cost $C_\tau e^{-2\pi s_a}$; proper divisors cost $C_\tau Q^2e^{-4\pi a/Q}$ by (22). Rounding errors cost at most $C_\tau NLQ^2e^{-4\pi a/Q}$, by differentiating the normalized unit-copy estimate twice. Therefore, in the bilinear maximum norm,

$$
\sup_{\|u\|_\infty\le c_\tau/Q}\|D^2R_a(u)\|
\le C_\tau\left[
1+N e^{-2\pi s_a}+NLQ^2e^{-4\pi a/Q}
\right].
\tag{24}
$$

Condition (3) makes the off-diagonal quantities vanish, makes the inverse in (23) bounded by two, and makes $Q\varepsilon_a\to0$. The contraction map $u\mapsto u-D R_a(0)^{-1}R_a(u)$ is consequently a contraction on the ball of radius $4\varepsilon_a$ for sufficiently large $a$. Equation (24) supplies its full nonlinear estimate. It has a zero $u_a$ with

$$
\|u_a\|_\infty\le4\varepsilon_a,
\qquad
\|\Delta(u_a)\|_\infty\le C_\tau Q\varepsilon_a\longrightarrow0.
\tag{25}
$$

All nonprotected energies remain above $a+1/2$, their spins obey $|J|\le L-1\le a/2$, and no integer multiplicity changes during the correction. This proves the theorem.

## Polynomial growth regime

A useful concrete consequence allows both angular and thermal information to grow. Fix exponents $\rho,\eta\ge0$ with

$$
\boxed{\rho+2\eta<1.}
\tag{26}
$$

Suppose all denominators divide one integer $L(a)\le a^\rho$. At each denominator, allow at most $C a^\eta$ temperatures in $[\tau,1]$, with same-denominator separation and nonself-dual distance from one at least $c a^{-\eta}$. Include any or all primitive cosine characters at each temperature.

There are at most $L$ divisors, each with at most $L$ characters, so $N\le C a^\eta L^2$. Hence $\log(2NLQ)=O(\log a)$ and

$$
\frac{a\delta^2}{Q}\ge c^2a^{1-2\eta-\rho}.
$$

Condition (3) follows, and the exact integer witness exists. This includes a growing denominator itself, all selected coupled residue sectors, and moving temperature grids. No number-theoretic estimate for the least common multiple of consecutive integers is needed.

For fixed denominators, a regular grid with $N$ comparable to the number of temperatures is covered whenever $N^2\log(2N)=o(a)$. For instance, spacing $(\log a)/\sqrt a$ allows order $\sqrt a/\log a$ temperature blocks. For a bounded number of separated temperatures and one growing denominator, the sufficient condition reduces to $Q\log(2Q)=o(a)$, with its divisor sectors also allowed.

These are sufficient observation regimes, not sharp transition claims. The Gaussian scale $a\delta^2/Q$ identifies where the present diagonal dominance ceases to be automatic, but failure of (3) does not produce an exclusion certificate.

## Consequence for periodic exclusion

At each sufficiently large charge, the constructed integer measure matches every equation in the growing family. Therefore every valid arithmetic inequality whose response components and modular majorant lie in that family's span must pass the witness. This includes the [periodic cut](periodic-modular-count-cut.md), the [joint lattice criterion](joint-lattice-count.md), and arbitrary charge-dependent coefficient choices. If a hotter thermal majorant is used, its row must be included in the same observation family before invoking the theorem.

The conclusion is stronger than fixed-family saturation: growing denominator, growing row count and moving temperatures can all remain insufficient under (3). To escape this theorem, a candidate may use denser temperature clusters, larger or differently coupled denominators, growing derivative orders, endpoint temperatures, irrational angular observations, or another functional representation. None of those possibilities is asserted to succeed.

The witness is finite at every charge and obeys only the specified observations. Its protected gap can have slope tending to $1/6$, so the known full modular upper bound already prevents it from being a full modular spectrum. No limiting construction, improved physical lower bound, or equality of the integral and real slopes follows. The physical bracket is unchanged.
