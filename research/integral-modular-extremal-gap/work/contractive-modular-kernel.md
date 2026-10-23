# Contractive modular kernel

Date: 2026-10-23. Status: exact positive-measure representation and gap criterion, with the full vacuum and modular transformation retained. This is a nonlocal interface for the full spin problem, not a new bound on $\gamma_{\mathbb Z}$. It does not assume discreteness or integral multiplicity. Those require separate constraints.

The [entry](../ENTRY.md) was read in full. The goal is a mechanism outside the fixed HMR shape optimization. Generalized Hankel positivity is already part of the modular-bootstrap literature; see [Chiang–Huang–Huang–Li–Rodina–Weng, Sections 3–4](https://arxiv.org/html/2308.11692#S3). The result here makes the exact thermal-shift contraction, integer-spin representation, crossed vacuum matrix, and compact-temperature gap recovery explicit. The standard positive-semigroup representation framework is described in [Berg–Christensen–Ressel](https://doi.org/10.1007/978-1-4612-1128-0); the proof below supplies the needed construction.

## Spectral kernel

Write $a=(c-1)/12$, $E=h+\bar h-a$, and $J=h-\bar h$. For an admissible spectrum let

$$
P(x,y)=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}e^{2\pi ixJ_\alpha},
\qquad x\in\mathbb R/\mathbb Z,\quad y>0.
\tag{1}
$$

No parity symmetry is imposed: generally $P(x,y)$ is complex, with $P(-x,y)=\overline{P(x,y)}$.

For finitely many points $(x_i,s_i)$ with $s_i>0$, define

$$
K_t(i,j)=P(x_i-x_j,s_i+s_j+t),\qquad t\ge0.
\tag{2}
$$

Every $K_t$ is positive semidefinite. If $E_\alpha\ge g\ge0$, then

$$
\boxed{0\preceq K_t\preceq e^{-2\pi gt}K_0.}
\tag{3}
$$

Indeed, for a vector $u$, put

$$
A_u(E,J)=\sum_i\overline{u_i}e^{-2\pi s_iE}e^{2\pi ix_iJ}.
$$

Then

$$
u^*K_tu=\sum_\alpha d_\alpha e^{-2\pi tE_\alpha}|A_u(E_\alpha,J_\alpha)|^2,
\tag{4}
$$

and (3) follows pointwise in the spectral variables. The same argument works for positive Borel measures in each integer spin row.

The matrix in (2) is the legitimate positivity kernel. In contrast, entrywise nonnegative chiral couplings do not imply that the independently continued matrix $[Z(\tau_i,\overline{\tau_j})]$ is positive semidefinite. Even a parity-symmetric coupling block

$$
N=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

has one negative eigenvalue. With two linearly independent character-evaluation vectors, the corresponding evaluation matrix is a congruence of $N$ and remains indefinite. This elementary example is a statement about what spectral positivity alone implies; it is not presented as a modular-invariant counterexample. Assuming positivity of that cross-chiral matrix would add an unproved condition to the problem.

## Representation theorem

Let $P$ be continuous on $(\mathbb R/\mathbb Z)\times(0,\infty)$, with $P(-x,y)=\overline{P(x,y)}$. Fix $g\ge0$. Suppose (3) holds for every finite set of points and every $t>0$.

Then there are unique positive Borel measures $\mu_J$ on $[g,\infty)$, indexed by $J\in\mathbb Z$, such that

$$
\boxed{
P(x,y)=\sum_{J\in\mathbb Z}\int_g^\infty e^{-2\pi yE}e^{2\pi ixJ}\,d\mu_J(E),
\qquad
\sum_J\int_g^\infty e^{-2\pi yE}\,d\mu_J(E)=P(0,y)<\infty.
}
\tag{5}
$$

The sum is absolutely and uniformly convergent in $x$ at every fixed positive $y$. Conversely, every such family satisfies (3).

By continuity, it suffices to impose the matrix conditions at rational $x_i$, positive rational $s_i$, and positive rational $t$. Thus the exact representation is characterized by a countable hierarchy of finite matrix conditions. No finite truncation of that hierarchy is claimed sufficient.

### Hilbert-space construction

Introduce formal vectors $e_{x,s}$ and the sesquilinear form, linear in its first argument,

$$
\langle e_{x,s},e_{x',s'}\rangle=P(x-x',s+s').
\tag{6}
$$

Positivity of $K_0$ allows quotienting the nullspace and completing to a Hilbert space $\mathcal H$.

Translation of the thermal label defines

$$
T_r e_{x,s}=e_{x,s+r},\qquad r\ge0.
\tag{7}
$$

For every finite linear combination, (3), used with $t=2r$, gives

$$
\|T_rv\|^2\le e^{-4\pi gr}\|v\|^2.
\tag{8}
$$

Thus (7) is well defined on the quotient and extends to a bounded operator. The sum dependence in (6) makes $T_r$ selfadjoint. The identity $T_r=T_{r/2}^2$ makes it positive. Continuity of $P$ gives strong continuity on the dense generating span, and (8) extends this to all of $\mathcal H$.

The spectral theorem for a strongly continuous selfadjoint semigroup gives

$$
T_r=e^{-2\pi rH},\qquad H=H^*,\qquad H\ge gI.
\tag{9}
$$

Translation of $x$ gives a strongly continuous unitary circle representation

$$
U_\theta e_{x,s}=e_{x+\theta,s}.
\tag{10}
$$

It commutes with every $T_r$. Its Fourier projections split $\mathcal H$ into the integer sectors $\mathcal H_J$, on which $U_\theta=e^{2\pi iJ\theta}$. Each sector reduces $H$.

Fix $s>0$ and let $\nu_{J,s}$ be the spectral measure of the $J$-projection of $e_{0,s}$ for $H$. Then, for $r\ge0$,

$$
P(x,2s+r)=\sum_J e^{2\pi ixJ}\int_g^\infty e^{-2\pi rE}\,d\nu_{J,s}(E).
\tag{11}
$$

If $s'>s$, (7) gives

$$
d\nu_{J,s'}(E)=e^{-4\pi(s'-s)E}\,d\nu_{J,s}(E).
\tag{12}
$$

Consequently $d\mu_J(E)=e^{4\pi sE}d\nu_{J,s}(E)$ is independent of $s$; taking any decreasing sequence $s\downarrow0$ defines the same locally finite measure. For any $y>0$, choose $s<y/2$ in (11). This proves (5), including its thermal mass identity. Uniqueness follows first from Fourier uniqueness in $x$, then Laplace uniqueness in each row.

This proof uses neither a growth assumption at $y=0$ nor an atomic ansatz. Thermal finiteness at every positive $y$ is produced by the finite diagonal value $P(0,y)$.

## Exact uncensored support

Define the Fourier row

$$
p_J(y)=\int_0^1P(x,y)e^{-2\pi iJx}\,dx
=\int_g^\infty e^{-2\pi yE}\,d\mu_J(E).
\tag{13}
$$

The representation theorem makes every $p_J$ smooth. The physical support condition $E\ge|J|$ is equivalent to the scalar inequalities

$$
\boxed{-\frac1{2\pi}p'_J(y)-|J|p_J(y)\ge0
\quad\text{for every }J\in\mathbb Z,\ y>0.}
\tag{14}
$$

Necessity is immediate. For sufficiency, suppose $\mu_J$ gives positive mass to some interval $[g,b]$ with $b<|J|$. Choose $y_0>0$. Its contribution to the left side of (14) is at most

$$
-(|J|-b)e^{-2\pi(y-y_0)b}
\int_{[g,b]}e^{-2\pi y_0E}\,d\mu_J(E).
\tag{15}
$$

All remaining mass below $|J|$ also has nonpositive contribution. The positive contribution above $|J|$, for $y\ge2y_0$, is bounded by

$$
e^{-2\pi(y-y_0)|J|}
\int_{[|J|,\infty)}(E-|J|)e^{-2\pi y_0E}\,d\mu_J(E).
\tag{16}
$$

The integral is finite by thermal summability at a smaller positive temperature. Since $b<|J|$, (15) dominates (16) as $y\to\infty$, contradicting (14). Thus every row is supported on $[\max\{g,|J|\},\infty)$.

One may avoid derivatives by imposing the equivalent row contraction

$$
p_J(y+t)\le e^{-2\pi|J|t}p_J(y),\qquad y,t>0.
\tag{17}
$$

For a positive Laplace measure, the same low-support domination proves the converse. Equations (3) and (17) therefore give an exact continuous-kernel description of the positive measure relaxation with the correct integer-spin and uncensored support.

## Complete modular matrix

The reduced function without the square-root factor is

$$
H_a(x,y)=|\eta(x+iy)|^2Z(x+iy,x-iy)=V_a(x,y)+P(x,y),
\tag{18}
$$

where the complete vacuum is

$$
V_a(x,y)=e^{2\pi ay}|1-e^{-2\pi y+2\pi ix}|^2.
\tag{19}
$$

For $\tau=x+iy$, put $r=|\tau|$ and

$$
\tau^S=-\frac1\tau=-\frac{x}{r^2}+i\frac y{r^2}.
$$

The eta transformation and modular invariance give

$$
H_a(\tau)=r^{-1}H_a(\tau^S).
\tag{20}
$$

In particular, neither $r^{-1/2}$ nor $r^{-2}$ is the appropriate prefactor for this choice of $H_a$. Set

$$
R_a(\tau)=r^{-1}V_a(\tau^S)-V_a(\tau).
\tag{21}
$$

The exact $S$ equation for the positive part is

$$
P(\tau)=r^{-1}P(\tau^S)+R_a(\tau).
\tag{22}
$$

For the entries in (2), define

$$
\tau_{ij,t}=x_i-x_j+i(s_i+s_j+t),
\qquad r_{ij,t}=|\tau_{ij,t}|.
$$

Substituting (22) into (3) gives the explicit affine matrix inequality

$$
\boxed{
\left[
\frac{e^{-2\pi gt}}{r_{ij,0}}P(\tau_{ij,0}^S)
-\frac1{r_{ij,t}}P(\tau_{ij,t}^S)
+e^{-2\pi gt}R_a(\tau_{ij,0})-R_a(\tau_{ij,t})
\right]_{ij}\succeq0.
}
\tag{23}
$$

The two level-one vacuum nulls and their level-two product are present exactly through (19). The crossed arguments in (23) are not generally of the form $x'_i-x'_j+i(s'_i+s'_j)$ for a single new list. Thus one must not assume positivity of their unweighted matrix separately. The legitimate inequality is the complete expression (23).

If $x_i\in[0,1]$, $s_i\in[s_0,s_1]$ with $s_0>0$, and $t$ lies in a fixed compact interval, both the original and crossed arguments remain in compact subsets of the upper half-plane. In particular, the crossed imaginary parts are bounded below by a positive constant because

$$
\operatorname{Im}\tau_{ij,t}^S
=\frac{s_i+s_j+t}{(x_i-x_j)^2+(s_i+s_j+t)^2}.
\tag{24}
$$

This formulation has no cusp endpoint or unbounded spin truncation in the matrix entries. A finite numerical use would still need certified thermal bounds and a positive-cone certificate; sampled matrix feasibility alone is insufficient.

Together, (5), (14) or (17), and (22) are equivalent to an exactly modular, thermally summable positive Borel spectral measure on the stipulated uncensored cone. Periodicity supplies $T$. They do not guarantee a nonempty discrete integral spectrum.

## Gap recovery in a compact temperature window

Suppose $P$ is a nonzero positive spectral transform satisfying (5), and define its essential lower energy by

$$
g_*:=\inf\bigcup_{J\in\mathbb Z}\operatorname{supp}\mu_J.
$$

Fix any $t>0$ and any nonempty open interval $I=(s_0,s_1)\subset(0,\infty)$. Then

$$
\boxed{
\sup_{\substack{n<\infty,\ x_i\in\mathbb R/\mathbb Z,\ s_i\in I\\u^*K_0u>0}}
\frac{u^*K_tu}{u^*K_0u}
=e^{-2\pi g_*t}.
}
\tag{25}
$$

Thus the full hierarchy can detect the exact gap using only a fixed compact thermal window. There is no claim that a uniformly bounded matrix size suffices.

To prove (25), realize the kernel in $L^2(\mu)$ with generating functions

$$
f_{x,s}(E,J)=e^{-2\pi sE}e^{2\pi ixJ}.
$$

Their span for $x\in\mathbb R/\mathbb Z$ and $s\in I$ is dense. Indeed, a vector orthogonal to that span has, in each spin row, a vanishing Laplace transform on the interval $I$. Cauchy–Schwarz and thermal summability make this transform analytic on $\operatorname{Re}s>0$. Analytic continuation and uniqueness of the Laplace transform make the vector vanish in each row. Fourier projection in $x$ is justified by the same bound.

The quotient in (25) is the Rayleigh quotient of multiplication by $e^{-2\pi tE}$ on this dense span. Its supremum is the essential supremum of that multiplier, namely $e^{-2\pi g_*t}$. Approximate localization near the lower support proves the reverse inequality, completing the argument.

The finite-set Rayleigh quotient need not use a matrix inverse: null vectors of $K_0$ are also null for $K_t$ by (3). Equivalently one may take the largest generalized eigenvalue on the range of $K_0$.

Equation (25) identifies a concrete nonlocal alternative to increasing local derivative order: enlarge a family of exponential-polynomial spectral filters while keeping their thermal arguments bounded. The hard quantitative question is how many filters and how much coefficient conditioning are needed to resolve an energy deficit of order $a$ against a Cardy-size thermal mass. The theorem does not supply that estimate.

## Convexity boundary

Every constraint above is affine in $P$, apart from writing its positive-semidefinite order through determinants. Taking determinants does not add a nonlinear condition beyond the underlying positive cone.

For example, contracting the gap matrix with a fixed vector gives the positive spectral test

$$
\bigl(e^{-2\pi gt}-e^{-2\pi tE}\bigr)|A_u(E,J)|^2\ge0
\qquad(E\ge g).
\tag{26}
$$

After substituting crossing, this is a nonlocal linear modular test. Allowing positive-semidefinite combinations of vectors produces sums of such squares. This may give a useful computational or analytic family, but its strength is still within the full positive-measure bootstrap.

The class defined by (3), (17), and (22) is convex. Therefore these conditions alone cannot force multiplicities to be positive integers or force local finiteness of the support. An additional nonconvex condition on each reconstructed row measure is necessary to reach the stated integral class. The representation theorem supplies those row measures canonically, so a separate exact arithmetic hierarchy can be imposed without first postulating an atomic ansatz.

The existing [finite rational-cusp witness](rational-cusp-witness.md) also warns against a weaker interpretation: if a positive finite witness already solves a prescribed finite set of crossing equations, adding legitimate Gram inequalities evaluated on that same witness cannot exclude it. A useful matrix hierarchy must add genuinely new spectral filters or crossing information, and its all-order limit must retain the thermal compactness needed to prevent mass escape.

The [Fermi measure criterion](fermi-measure-hierarchy.md) now supplies an exact arithmetic condition on these reconstructed row measures without assuming discreteness, and the [localized counting hierarchy](localized-counting-hierarchy.md) gives a degree-two alternative. No bound constant, matching sequence, or equality of the integral and real slopes follows in this note. The retained result is an exact full-spin positive-measure and gap interface, suitable for a nonlocal upper-bound search or for coupling to those integrality conditions.
