# Quadratic signed packet and exact ratio matching

Date: 12 September 2026. This note tests the first signed even-iteration packet left open in [the signed rapidity analysis](signed-rapidity-route.md):

$$
P(\mathscr L)K_{n,u},
\qquad
P(z)=z^2-\alpha z+\beta.
\tag{1}
$$

The coefficients $\alpha,\beta$ are arbitrary real numbers and may depend arbitrarily on the central charge. In particular, the negative linear term is allowed. The target remains an exact positive vacuum action and nonnegative action on every physical integer-spin primary above $(1/12+\varepsilon)c$.

For a fixed odd seed degree, uniformly over bounded rapidity, this entire quadratic family fails at every fixed margin $0<\varepsilon<1/12$ once $c$ is sufficiently large. The proof matches the exact first-iterate ratio at a scalar primary to the vacuum ratio, then separates the second-iterate ratios. Exact matching removes every dependence on the size or tuning of $\alpha,\beta$.

The first theorem permits a bounded set of seed degrees and rapidity depending on $c$ within a fixed compact interval. A root-based extension below covers $n=o(c)$ and a sufficiently small linear range, without a leading-monomial approximation to the Laguerre polynomial. Larger linear seed degree, unbounded rapidity, mixtures of several rapidity packets, and higher-degree polynomials in $\mathscr L$ remain open. This is an obstruction to the stated family, not a proof of Conjecture C or an optimized gap bound for every quadratic packet.

## Kernel and statement

Set

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\tag{2}
$$

For odd $n$ and real $u$, write $q=e^{-u}$ and

$$
F_{n,u}(x,y)=-e^{-t_u}L_n(2t_u),
\qquad t_u=\pi(qx^2+q^{-1}y^2),\qquad
K_{n,u}=\frac{F_{n,u}+F_{n,-u}}2.
\tag{3}
$$

The Fourier convention is $e^{-2\pi i(x\xi+y\eta)}$. Reciprocal pairing makes $K_{n,u}$ Fourier-odd; no parity symmetry of the spectrum is assumed. Use the exact operator

$$
\mathscr L=
\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac a{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{4}
$$

It commutes with Fourier transform and equals $\Pi_-[(\Delta^2-J^2)\cdot]$ on the Fourier-odd space. Hence (1) gives exact finite modular functionals. Their full spectral actions converge by a polynomial times a positive-temperature exponential majorant on every compact rapidity interval.

For any even entire primary kernel $H$, write its complete vacuum action as

$$
\mathcal V(H)=
H(-a,0)-H(1-a,1)-H(1-a,-1)+H(2-a,0).
\tag{5}
$$

The arguments in (5) are $(E,J)$. All four null rows are retained.

**Theorem.** Fix $U<\infty$, a finite nonempty set $\mathcal N$ of positive odd integers, and $\delta>0$. There is $a_0$ such that, for every $a\geq a_0$, $|u|\leq U$, $n\in\mathcal N$, and every real $\alpha,\beta$, the kernel (1) cannot have both

$$
\mathcal V\!\left(P(\mathscr L)K_{n,u}\right)>0
\tag{6}
$$

and

$$
\left(P(\mathscr L)K_{n,u}\right)(E,J)\geq0
\quad\text{for every }\
J\in\mathbb Z,\quad E+a>|J|,\quad E+a\geq g,
\qquad g\leq(2-\delta)a.
\tag{7}
$$

The conclusion follows from one allowed scalar primary label,

$$
J_*=0,\qquad
E_*=a\cosh(2u)+O(1),
\qquad \Delta_*=a+E_*,
\tag{8}
$$

with the error uniform over the stated seed and rapidity sets. Thus it is an obstruction on the complete integer-spin domain. It does not replace that domain by a continuum of spins or assume a sign in the mixed region $E<|J|<E+a$.

Since $(1/12+\varepsilon)c/a\longrightarrow1+12\varepsilon$, the theorem applies to the proposed gap at every fixed $0<\varepsilon<1/12$. The tested primary has $\Delta_*/a\geq2+O(a^{-1})$, uniformly in rapidity.

## Leading operator and variance

Introduce scaled squared momenta

$$
p=\frac{x^2}{a},\qquad r=\frac{y^2}{a}.
$$

Conjugate (4) by the squeezed Gaussian $e^{-\pi a(qp+q^{-1}r)}$. On fixed smooth amplitude functions, the resulting operator has the expansion

$$
\widetilde{\mathscr L}
=a^2\ell_q+a(D_q+b_q)+O(1),
\tag{9}
$$

where the $O(1)$ term is a differential operator with uniformly bounded coefficients and finite order on the compact sets used below, and

$$
\begin{aligned}
\ell_q(p,r)
&=pr+\frac{1-q^2}{2}p+\frac{1-q^{-2}}2r+1,\\
D_q
&=\frac1\pi\left[
p(q-q^{-1}r)\partial_p
+r(q^{-1}-qp)\partial_r
\right],\\
b_q
&=\frac{q(1-p)+q^{-1}(1-r)}{4\pi}.
\end{aligned}
\tag{10}
$$

For example, the Gaussian-conjugated $\partial_x^2/(4\pi^2)$ is

$$
aq^2p-\frac q{2\pi}
-\frac{2q}{\pi}p\partial_p
+\frac1{2\pi^2a}\partial_p
+\frac p{\pi^2a}\partial_p^2.
\tag{11}
$$

Substituting (11) and its reciprocal counterpart into (4) proves (9)–(10).

For fixed $n$, after removal of a nonzero constant factor $a^n$, the Laguerre amplitude in (3) and all of its finitely many derivatives have uniform expansions in $a^{-1}$. Its leading term is a nonzero multiple of $(qp+q^{-1}r)^n$. On neighborhoods of the vacuum point and the scalar point used below, this linear form stays bounded away from zero, uniformly over $|u|\leq U$ and $n\in\mathcal N$.

At points where the branch is nonzero, define

$$
R_q=\frac{\mathscr LF_{n,u}}{F_{n,u}},
\qquad
S_q=\frac{\mathscr L^2F_{n,u}}{F_{n,u}}-R_q^2.
\tag{12}
$$

Then

$$
R_q=a^2\ell_q+O(a),\qquad
S_q=a^3D_q\ell_q+O(a^2).
\tag{13}
$$

The second formula is independent of the leading Laguerre amplitude. To verify it, let $\phi$ denote that amplitude and write $R=(\widetilde{\mathscr L}\phi)/\phi$. The identity

$$
S=\frac{[\widetilde{\mathscr L},R]\phi}{\phi}
\tag{14}
$$

is exact. Multiplication by $a^2\ell_q$ commutes with $R$. The first-order term contributes $aD_qR=a^3D_q\ell_q+O(a^2)$, while the remaining differential commutator is $O(a^2)$. This proves (13) without making a moment-positivity assumption.

All these estimates, including the derivatives needed below, are uniform on the fixed compact parameter sets. The proof uses bounded $n$; it does not infer the same hierarchy when $n$ grows with $a$.

## Complete vacuum ratio

Put

$$
V_k=\mathcal V(\mathscr L^kK_{n,u}),\qquad
R_{\rm v}=\frac{V_1}{V_0},\qquad
S_{\rm v}=\frac{V_2}{V_0}-R_{\rm v}^2.
\tag{15}
$$

For sufficiently large $a$, $V_0<0$ uniformly in the stated parameters. Directly, the leading vacuum factor is the negative Laguerre amplitude at $(p,r)=(-1,-1)$ times

$$
e^{\pi a(q+q^{-1})}
(1-e^{-2\pi q})(1-e^{-2\pi q^{-1}}),
\tag{16}
$$

with relative error $O(a^{-1})$. The two factors in parentheses stay bounded away from zero for bounded rapidity. The leading Laguerre amplitude is strictly positive after the seed's overall minus sign is removed.

Write

$$
C=\cosh(2u),\qquad H=\cosh u,\qquad \lambda=1+C.
$$

At the common limiting vacuum point,

$$
\ell_q(-1,-1)=\lambda,\qquad
(D_q\ell_q)(-1,-1)=\frac{4H^3}{\pi}>0.
\tag{17}
$$

It follows that

$$
R_{\rm v}=a^2\lambda+O(a),\qquad
S_{\rm v}=\frac{4H^3}{\pi}\,a^3+O(a^2).
\tag{18}
$$

To check that the null subtraction does not alter the coefficient in the second formula, the four scaled vacuum locations are

$$
(-1,-1),\quad(-1+2/a,-1),\quad
(-1,-1+2/a),\quad(-1+2/a,-1+2/a).
$$

Normalize their signed kernel contributions by $V_0$. Their weights have sum one and uniformly bounded total variation. Each row has first ratio $a^2\lambda+O(a)$ and variance $a^3(4H^3/\pi)+O(a^2)$ by (13). The signed variation of the first ratios contributes only $O(a^2)$ to their combined variance. This proves (18) with all four rows, without interpreting the signed weights as a positive measure. Reciprocal symmetrization has the same coefficients.

## Exact scalar matching

At $J=0$ the two squeezed branches agree, as do all their $\mathscr L$ iterates by coordinate exchange. Thus the ratios of the symmetrized kernel coincide exactly with the single-branch ratios.

Set $E=ae$, so $p=r=e$. Equations (10) give

$$
\ell_q(e,e)=e^2+(1-C)e+1.
\tag{19}
$$

At $e=C$,

$$
\ell_q(C,C)=\lambda,\qquad
\frac{d}{de}\ell_q(e,e)\bigg|_{e=C}=C+1,
\qquad
(D_q\ell_q)(C,C)
=-\frac{2CH\sinh^2(2u)}{\pi}\leq0.
\tag{20}
$$

For large $a$, $K_{n,u}(E,0)>0$ uniformly in a fixed-width neighborhood of $E=aC$: the positive argument of the fixed odd Laguerre polynomial is beyond its last zero, and its sign is negative before the minus sign in (3).

Let

$$
R_{\rm p}(E)=\frac{(\mathscr LK_{n,u})(E,0)}{K_{n,u}(E,0)}.
$$

Uniformly on that neighborhood,

$$
R_{\rm p}(aC)=a^2\lambda+O(a),\qquad
\partial_E R_{\rm p}(E)=a(C+1)+O(1)>0.
\tag{21}
$$

Choose a sufficiently large fixed neighborhood width, using the uniform error in (18) and (21). The endpoint values straddle $R_{\rm v}$, so the intermediate value theorem gives a unique point in that neighborhood with

$$
E_*=aC+O(1),\qquad R_{\rm p}(E_*)=R_{\rm v}
\tag{22}
$$

exactly. Neither $E_*$ nor this matching condition depends on $\alpha,\beta$.

Its second-iterate variance satisfies

$$
S_{\rm p}(E_*)
=-\frac{2CH\sinh^2(2u)}{\pi}\,a^3+O(a^2).
\tag{23}
$$

Consequently,

$$
S_{\rm v}-S_{\rm p}(E_*)
=\frac{4H^3+2CH\sinh^2(2u)}{\pi}\,a^3+O(a^2)>0
\tag{24}
$$

uniformly, including $u=0$. The positive leading coefficient is at least $4/\pi$.

## Incompatibility for every quadratic tuning

Let $R=R_{\rm v}=R_{\rm p}(E_*)$. At the primary witness the normalized quadratic action is

$$
\frac{(P(\mathscr L)K)(E_*,0)}{K(E_*,0)}
=R^2-\alpha R+\beta+S_{\rm p}(E_*).
\tag{25}
$$

At the vacuum it is

$$
\frac{\mathcal V(P(\mathscr L)K)}{V_0}
=R^2-\alpha R+\beta+S_{\rm v}.
\tag{26}
$$

The denominator in (25) is positive, while $V_0<0$. If primary positivity holds, (25) is nonnegative. By (24), expression (26) is then strictly positive, which makes the vacuum action strictly negative. Equivalently, a positive vacuum action forces a strictly negative action at the allowed scalar primary label in (8).

This proves the theorem. No bound, limit, or nondegeneracy assumption on $\alpha,\beta$ is used. In particular, tuning a double root at the limiting vacuum symbol, or allowing coefficients to grow faster than any power of $a$, does not evade the exact matching argument.

For a quadratic polynomial with positive leading coefficient, division by that coefficient reduces it to (1). A negative leading coefficient already violates positivity at sufficiently large scalar energy, since the seed and the leading $\mathscr L^2$ multiplier are positive there.

## Growing seed degree

The fixed-degree proof used a leading amplitude expansion. That expansion is unnecessary if the degree grows more slowly than $a$. Logarithmic derivatives give a uniform replacement and a small linear extension.

**Theorem 2.** Fix $U<\infty$ and $\delta>0$. There are constants $\eta>0$ and $a_0$ such that the incompatibility of (6) and (7) holds for every $a\geq a_0$, $|u|\leq U$, and every positive odd degree satisfying

$$
N:=n+1\leq\eta a.
\tag{27}
$$

The coefficients $\alpha,\beta$ are still arbitrary real functions of all parameters. The scalar matching label now satisfies

$$
J_*=0,\qquad E_*=a\cosh(2u)+O(N),
\tag{28}
$$

with a uniform error constant. No numerical value or optimal value of $\eta$ is claimed. In particular, every sequence $n=o(a)$ is excluded within this quadratic packet and the stated compact rapidity regime.

### Root bound and amplitude derivatives

The three-term Laguerre recurrence identifies $(-1)^n n!L_n(z)$ with the characteristic polynomial of the $n$ by $n$ Jacobi matrix

$$
(J_n)_{kk}=2k+1,\qquad
(J_n)_{k,k+1}=(J_n)_{k+1,k}=k+1,
\qquad 0\leq k\leq n-1.
\tag{29}
$$

The off-diagonal entries are included only where both indices exist. This follows, for example, by comparing determinant recursion with

$$
p_{n+1}(z)=(z-2n-1)p_n(z)-n^2p_{n-1}(z),
\qquad p_n(z)=(-1)^n n!L_n(z).
$$

The matrix is $BB^{\mathsf T}$, with $B_{kk}=\sqrt{k+1}$ and $B_{k,k-1}=\sqrt k$, so its eigenvalues are strictly positive. Its absolute row sums are less than $4n$. Therefore every Laguerre zero satisfies

$$
0<\rho_j<4n.
\tag{30}
$$

Choose fixed real neighborhoods of the vacuum point $(-1,-1)$ and the scalar points $(C,C)$, for $|u|\leq U$, sufficiently small that $|qp+q^{-1}r|$ has a positive lower bound. If $n/a$ is sufficiently small, (30) places

$$
z=2\pi a(qp+q^{-1}r)
$$

a fixed positive multiple of $a$ away from every root, on both neighborhoods. The scalar argument is beyond the largest positive root, while the vacuum argument is negative.

For $\phi=L_n(z)$, the product over roots gives, for every fixed positive derivative order,

$$
\partial_p^{k_1}\partial_r^{k_2}\log|\phi|
=O_{k_1,k_2,U}(n),
\qquad k_1+k_2\geq1.
\tag{31}
$$

Indeed each derivative of the linear argument supplies a factor proportional to $a$, canceled by the corresponding root-distance denominator. Every fixed derivative of $(\partial^\gamma\phi)/\phi$ is consequently $O(N^{|\gamma|})$: its logarithmic-derivative formula has at most $|\gamma|$ factors, and further differentiation changes the orders of those factors without increasing their number. These estimates do not require the ratio of $L_n(z)$ to its leading monomial to tend to one.

### Uniform commutator estimate

The exact conjugated operator has the refinement

$$
\widetilde{\mathscr L}
=a^2\ell_q+a(D_q+b_q)
+B_2+a^{-1}B_3+a^{-2}B_4,
\tag{32}
$$

where $B_j$ has differential order at most $j$ and coefficients, together with all required finitely many derivatives, uniformly bounded on the chosen neighborhoods. This follows by multiplying the two exact second-order operators in (11); it does not depend on $n$.

Equations (31)–(32) give

$$
R_q=a^2\ell_q+O(aN),\qquad
\partial^\gamma(R_q-a^2\ell_q)=O_\gamma(aN)
\tag{33}
$$

whenever $N/a$ is below a fixed sufficiently small constant. Before simplification, the remainder is bounded by a constant times $aN+N^2+N^3/a+N^4/a^2$.

In the exact commutator identity (14), the first-order term gives $a^3D_q\ell_q+O(a^2N)$. A term of order $j\geq2$ contributes at most

$$
a^{4-j}N^{j-1}
=a^3\left(\frac Na\right)^{j-1}
\leq a^2N.
\tag{34}
$$

At least one derivative in the commutator hits $R_q$, leaving at most $j-1$ logarithmic-amplitude factors. Thus

$$
S_q=a^3D_q\ell_q+O(a^2N)
\tag{35}
$$

uniformly.

### Vacuum weights and exact matching

Across a null-row displacement, the scaled coordinates change by $O(a^{-1})$. Equation (31) makes the corresponding Laguerre amplitude ratio $\exp(O(n/a))$. The leading null factor in (16) has a strictly positive compact minimum. By first choosing a fixed small upper bound on $n/a$, the normalized signed vacuum weights therefore have uniformly bounded total variation, and $V_0<0$ persists.

Equation (33) also shows that the first ratios differ between null rows by $O(a+N)=O(a)$. The two reciprocal branches have exactly the same first ratio at the diagonal base point by coordinate exchange; their complete vacuum actions also agree after swapping the two null rows. Thus every row and branch is within $O(a)$ of one common first ratio, and their extra signed variance is only $O(a^2)$. Hence the complete-vacuum estimates become

$$
R_{\rm v}=a^2\lambda+O(aN),\qquad
S_{\rm v}=\frac{4H^3}{\pi}a^3+O(a^2N).
\tag{36}
$$

At the scalar point,

$$
R_{\rm p}(aC)=a^2\lambda+O(aN),\qquad
\partial_E R_{\rm p}=a(C+1)+O(N)
\tag{37}
$$

through an $O(N)$ interval. For $N/a$ sufficiently small this derivative is positive, and a fixed multiple of $N$ supplies an interval whose endpoint values straddle $R_{\rm v}$. This proves the exact matching in (28).

The displacement in scaled coordinates is $O(N/a)$. Using (35) at the matched point gives

$$
S_{\rm v}-S_{\rm p}(E_*)
=\frac{4H^3+2CH\sinh^2(2u)}{\pi}a^3
+O(a^2N).
\tag{38}
$$

All constants in these estimates can be fixed on the chosen parameter neighborhoods before choosing $\eta$ smaller. Choose $\eta$ so that the error in (38) is smaller than half the leading lower bound $4a^3/\pi$, the matching derivative stays positive, and the interval $|E_*-aC|\leq BN$ stays within those neighborhoods. Also impose $B\eta<\delta$. Then

$$
\Delta_*=a+E_*\geq2a-BN>(2-\delta)a
$$

and the exact ratio comparison (25)–(26) proves Theorem 2.

This establishes a positive necessary linear scale for the seed degree if this single quadratic packet is ever to succeed below a fixed gap slope less than $1/6$. It does not establish feasibility once that scale is reached.

## Remaining scope

This closes the fixed-seed and sublinear-seed bounded-rapidity quadratic packet at the near-C scale, including its previously untested negative lower coefficients. It also excludes a sufficiently small linear degree range depending on the rapidity bound and gap margin. The matching energy is $a\cosh(2u)+O(n+1)$; the theorem does not assert an optimal attainable gap for this family above that energy.

Larger seed degree proportional to $c$ can change the variance hierarchy, and unbounded rapidity can destroy the compact uniform estimates. A signed mixture of several rapidities has several independent first ratios; the one-point matching argument does not establish simultaneous matching. Those regimes, as well as higher-degree signed polynomials, remain open. No general vacuum Hankel-positivity theorem is assumed or proved here.

## Verification

The squeezed operator symbol and first-order differential term, scalar matching point, variance coefficients and the preservation of the vacuum coefficient through all four null rows were independently derived. The exact cancellation of both free coefficients in the final comparison was independently checked, including arbitrary coefficient growth. Two independent complete-artifact reviews accepted both the bounded-seed proof and the expanded growing-seed artifact on 12 September 2026. The expanded review checked the root bound, Bell derivative factor count, commutator powers, reciprocal-branch symmetry, null-row spread, exact matching and the order of choosing the uniform constants before reducing $\eta$. The lead also independently checked those steps.
