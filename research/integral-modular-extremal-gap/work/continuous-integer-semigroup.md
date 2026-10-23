# Integer saturation of a finite physical response

Date: 2026-10-23. Status: every actual positive-real modular input is a uniqueness set for finite physical evaluation and jet responses. Its finite normalized response lies in the full relative interior of the positive-real cost body. A finite packet of movable integer atoms then gives a bounded additive integer cost loss along every sufficiently large multiple of that source. All finite physical evaluation points, including irrational angular points, are allowed. The source multiplication changes the vacuum multiplicity, rather than the central charge; the theorem does not produce a vacuum-one modular spectrum or change the gap bracket. An explicit sufficient criterion for a vacuum-one finite witness is given, but its large-charge estimates are not proved.

The [entry](../ENTRY.md) was read in full. The starting cost geometry is [integer cost proximity](integer-cost-proximity.md); the physical cost and exact vacuum conventions are those of [periodic cut completeness](periodic-cut-completeness.md). This note upgrades finite response approximation to exact integer realization under a quantified movable reserve. It does not invoke or establish an all-level modular correction. New deductions await separate review.

## Physical response and cost

Fix a charge $a>0$, a shifted gap $g>0$, and the physical domain

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
\tag{1}
$$

Let $k:\Omega_g\to\mathbb R^m$ be any finite real vector of physical crossing evaluations and finite jets. Write $L=\operatorname{span}k(\Omega_g)$ and $r=\dim L$. Redundant coordinates will be discarded when taking inverses. The primary crossing column and complete vacuum are

$$
K_{E,J}(\tau)=\sqrt y\,e^{-2\pi Ey+2\pi iJx}
-\sqrt{\operatorname{Im}(-1/\tau)}\,
e^{-2\pi E\operatorname{Im}(-1/\tau)+2\pi iJ\operatorname{Re}(-1/\tau)},
\tag{2}
$$

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0},
\qquad b=-A[C_a].
\tag{3}
$$

Here $A$ is the vector of functionals defining $k=A[K]$. Choose $Y>1$ sufficiently large that

$$
h(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}>0\quad(E\ge g),
\qquad \frac{k(E,J)}{h(E)}\longrightarrow0
\tag{4}
$$

uniformly on the physical cone. Such a choice exists for every finite evaluation and jet family. Its exact vacuum budget is

$$
B=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2.
\tag{5}
$$

Suppose an actual positive-real modular spectrum $\mu$ at this charge and gap exists. Then $\int k\,d\mu=b$, $\int h\,d\mu=B>0$, and all vacuum terms in (3)–(5) are retained.

The compact normalized body and real optimum are

$$
\mathcal C=\operatorname{conv}\bigl(\{k(x)/h(x):x\in\Omega_g\}\cup\{0\}\bigr),
\qquad H_{\mathbb R}(z)=\inf\{H\ge0:z\in H\mathcal C\}.
\tag{6}
$$

An infeasible target has $H_{\mathbb R}=+\infty$. For every feasible target, the infimum is attained by a finite positive-real measure using at most $r$ atoms, except that zero uses the empty measure. This is the finite-design result in the linked proximity note. These finite designs are required to match only $k$, with an optimized $h$ cost.

## Actual support as a uniqueness set

The external input is the fixed-charge large-spin theorem of [Pal, Qiao and van Rees, Theorem 4.4 and Corollaries 4.6–4.7](https://arxiv.org/html/2505.02897#S4). Its setup permits positive spectral measures and assumes $c>1$, one vacuum, integer spins, a strictly positive twist gap, convergence at positive independent chiral temperatures, and modular invariance. It needs neither integrality nor parity. Its consequence used here is that every fixed open half-twist interval above $A=(c-1)/24$ contains support at every sufficiently large integer spin. The onset is not uniform in charge or input.

Our constraints imply those hypotheses: $A=a/2$, the strict twist parameter can be $T_{\rm gap}=a/4$, and two-temperature convergence and analytic continuation follow as in [input reserve](input-reserve.md). For positive $J=h_L-h_R$, put $u=h_R$, so $E=J+2u-a$. Choosing any $D$ disjoint intervals inside $(A+1,A+2)$ therefore gives at least $D$ distinct actual energies in $(J+2,J+4)$ for every sufficiently large $J$. They lie strictly inside (1).

Every scalar response in a finite physical evaluation and jet span, including its finite energy derivatives, has the form

$$
F(E,J)=\sum_{s=1}^S P_s(E,J)e^{-\beta_sE}e^{i\theta_sJ},
\qquad \beta_s>0,
\tag{7}
$$

where the $P_s$ are polynomials and the $\theta_s$ are real. This follows by differentiating (2); all direct and transformed heights remain positive. In particular, irrational angles cause no change to (7).

Group equal decay rates. If $d_\beta$ bounds the degree in $E$ of the polynomial at rate $\beta$, put

$$
D_E=\sum_\beta(d_\beta+1).
\tag{8}
$$

For each fixed integer $J$, a real row function $F(\,\cdot\,,J)$ is either identically zero or has at most $D_E-1$ distinct real zeros. To prove this bound, multiply by the exponential of one rate, differentiate enough times to remove its polynomial, and apply Rolle's theorem and induction to the remaining real rates. Their polynomial degrees stay unchanged because their rate differences are nonzero. The base case is an ordinary polynomial.

Suppose $F$ vanishes on the actual primary support. Apply the large-spin consequence with $D=D_E$. Every sufficiently large spin row then has enough zeros to make that row identically zero as a function of $E$.

For any fixed real $E$, its remaining spin dependence is an exponential-polynomial sequence

$$
F(E,J)=\sum_z Q_z(J;E)z^J,\qquad |z|=1.
\tag{9}
$$

It obeys the constant-coefficient recurrence with characteristic polynomial $\prod_z(T-z)^{1+d_z}$, where $d_z\ge\deg_JQ_z$. Its constant coefficient is nonzero. Vanishing at all sufficiently large integers consequently propagates backwards to every integer $J$. The row identities permit this argument at arbitrary real $E$, even where that particular pair $(E,J)$ is outside the physical cone. Restricting back to (1) proves the following uniqueness statement:

$$
\boxed{F|_{\operatorname{supp}\mu}=0\quad\Longrightarrow\quad
F|_{\Omega_g}=0.}
\tag{10}
$$

The same proof works if vanishing is known only at the sufficiently large-spin interior support points. No lower bound for their masses, spacings, or evaluation matrix is inferred.

## Full interior and a derivative basis

The normalized source is an interior point in every direction of the response space:

$$
\boxed{b/B\in\operatorname{ri}_L\mathcal C.}
\tag{11}
$$

Indeed, a proper supporting hyperplane at a boundary point would give a nonconstant linear functional $\ell$ on $L$ and a number $c$ such that $\ell(k/h)\ge c$ everywhere and $\ell(b/B)=c$. The finite physical response

$$
F=\ell(k)-ch\ge0,\qquad \int F\,d\mu=0
\tag{12}
$$

vanishes on the actual support by positivity. Equation (10) makes it vanish everywhere. Taking $E\to\infty$ in $\ell(k/h)=c$ gives $c=0$, after which $\ell$ annihilates $L$. This contradicts properness and proves (11).

Consequently every nonzero finite physical crossing response that is nonnegative on the whole allowed domain has strictly positive actual vacuum budget. The qualifier “finite” includes arbitrary finite jet order and finite collections of charge-dependent evaluation points; it excludes an infinite-order functional. The conclusion is pointwise at each fixed charge where a real modular input exists.

Likewise,

$$
\operatorname{span}\{\partial_Ek(x):x\in\operatorname{supp}\mu,
\ E>\max(g,|J|)\}=L.
\tag{13}
$$

If a linear functional annihilates these derivatives, its derivative response vanishes at the large-spin interior points used above. The uniqueness proof makes the derivative vanish on every row. The undifferentiated response is rowwise constant and tends to zero at infinite energy, so it is zero. Thus its annihilator is precisely $L^\perp$.

For $r>0$, choose finitely many strictly interior nodes $x_i=(E_i,J_i)$, $1\le i\le r$, whose derivative columns form a basis. They may be chosen on the actual input support. In coordinates on $L$, let

$$
D=[\partial_E k(x_1)\ \cdots\ \partial_E k(x_r)],
\qquad q=D^{-1}k,
\qquad \partial_Eq(x_i)=e_i.
\tag{14}
$$

The normalized coordinates $q$ remove arbitrary invertible rescaling of the original response vector. The matrix $D$ may nevertheless be very poorly conditioned. Equations (11) and (13) give no quantitative lower bound on its singular value or on the interior radius.

## A fixed movable integer packet

All norms below are infinity norms. Choose $d>0$ so that each closed interval $[E_i-d,E_i+d]$ lies strictly inside its allowed spin row. Define

$$
K_q=\sup_{x\in\Omega_g}\|q(x)\|_\infty,
\quad R=rK_q,
\quad L_2=\sum_{i=1}^r\sup_{|u|\le d}
\|\partial_E^2q(E_i+u,J_i)\|_\infty,
\tag{15}
$$

$$
M_h=\sum_{i=1}^r\sup_{|u|\le d}|h'(E_i+u)|.
\tag{16}
$$

These constants are finite. Fix an integer

$$
n\ge\max\{1,\ 2R/d,\ 4RL_2\}.
\tag{17}
$$

Place $n$ unit copies at each node $x_i$. Their energies may move together within each group, while their multiplicities stay integer. Let $P$ be any additional prescribed finite integer packet; it may be empty, or contain a protected unit scalar at $(g,0)$. Set

$$
w=n\sum_{i=1}^r k(x_i)+\int k\,dP,
\qquad
C_P=n\sum_{i=1}^r h(E_i)+\int h\,dP+2RM_h.
\tag{18}
$$

**Reserve theorem.** For every target $z$ such that $H_{\mathbb R}(z-w)<\infty$, there is a finite positive integer measure $\nu$ on $\Omega_g$, containing $P$, with

$$
\boxed{\int k\,d\nu=z,
\qquad \int h\,d\nu\le H_{\mathbb R}(z-w)+C_P.}
\tag{19}
$$

The measure uses at most $2r+\#\operatorname{supp}P$ distinct pairs before coincidences are merged. No condition is imposed on the fractional parts of the real design weights.

To prove (19), choose an optimal real design for $z-w$ using at most $r$ atoms and floor all its weights. In the $q$ coordinates its response deficit is some $e$ with $\|e\|_\infty\le R$. Its cost has only decreased. The remaining task is to move the integer reserve groups so their response change is $e$.

Write the common energy displacement of group $i$ as $u_i=v_i/n$. The normalized response change is

$$
\sum_{i=1}^r n[q(E_i+v_i/n,J_i)-q(x_i)]
=v+N(v).
\tag{20}
$$

On $\|v\|_\infty\le2R$, condition (17) keeps every displacement within its allowed interval. Taylor's theorem gives

$$
\|N(v)\|_\infty\le\frac{L_2}{2n}\|v\|_\infty^2,
\qquad
\|DN(v)\|_{\infty\to\infty}
\le\frac{L_2}{n}\|v\|_\infty\le\frac12.
\tag{21}
$$

The map $v\mapsto e-N(v)$ is a contraction of this closed ball into itself: its norm is at most $R+2L_2R^2/n\le3R/2$. Its fixed point makes (20) equal $e$ exactly. The physical movement obeys $|u_i|\le2R/n$, and the entire cost change is at most

$$
\sum_i n\sup_{|u|\le d}|h'(E_i+u)|\,|u_i|
\le2RM_h.
\tag{22}
$$

Combining the floored design, moved integer reserve and protected packet proves (19). The reserve groups may share an original location with a design atom; one simply moves the designated $n$ copies and leaves the other integer copies in place. All multiplicities remain nonnegative integers.

This argument uses actual energy motion, not an assumption that thermal rounding errors vanish. It also retains the cost of the entire moving packet. The tail of an unknown input is never discarded in forming its exact source and budget; the constructed witness itself is finite and therefore thermally summable.

## Bounded additive loss along a source ray

Let $H_{\mathbb Z}^{\rm fin}(z)$ denote the infimum of $\int h\,d\nu$ over finite positive integer measures with response $z$, allowing the empty measure at zero. By (11), choose $\rho>0$ such that

$$
\{v\in\mathbb R^r:\|v-D^{-1}b\|_\infty\le\rho\}
\subseteq B D^{-1}\mathcal C.
\tag{23}
$$

Put

$$
H_*=H_{\mathbb R}(b),\qquad
\Delta=B-H_*>0,\qquad
s=\|D^{-1}w\|_\infty/\rho.
\tag{24}
$$

Strict positivity of $\Delta$ follows from (11) by extending the ray through $b/B$, or from the earlier cost-slack theorem. When $b=0$, $H_*=0$ and $B>0$ give the same conclusion.

If $s>0$, equation (23) implies $H_{\mathbb R}(b-w/s)\le B$. For every real $t\ge s$, the identity

$$
tb-w=(t-s)b+s(b-w/s)
\tag{25}
$$

therefore gives $H_{\mathbb R}(tb-w)\le tH_*+s\Delta$. If $s=0$, then $w=0$ in the response space and the same inequality is immediate. Combining (19) and (25) yields

$$
\boxed{tH_*\le H_{\mathbb Z}^{\rm fin}(tb)
\le tH_*+s\Delta+C_P\qquad(t\ge s).}
\tag{26}
$$

The upper construction can retain the prescribed packet $P$; the lower inequality needs only positivity. In particular,

$$
H_{\mathbb Z}^{\rm fin}(tb)=tH_{\mathbb R}(b)+O(1),
\qquad
\lim_{t\to\infty}\frac{H_{\mathbb Z}^{\rm fin}(tb)}t
=H_{\mathbb R}(b).
\tag{27}
$$

The same limiting equality holds if infinite locally finite integer measures with finite $h$ cost are allowed, since their infimum lies between the real optimum and the finite integer optimum.

For every

$$
t\ge s+C_P/\Delta,
\tag{28}
$$

the constructed finite integer witness satisfies $\int k\,d\nu=tb$ and $\int h\,d\nu\le tB$. Taking $P=\delta_{(g,0)}$ gives an exact gap at $g$. This works for all sufficiently large real $t$, and hence also for all sufficiently large integer $t$.

If $r=0$, every selected response vanishes identically. The empty measure proves (27) directly; any prescribed finite $P$ fits the scaled budget for sufficiently large $t$. No derivative inverse is then needed.

## Vacuum-one criterion

Equation (19) applies without scaling. A sufficient condition for an exact finite integer witness to the original source and budget is

$$
H_{\mathbb R}(b-w)+C_P\le B.
\tag{29}
$$

Using only the interior radius and the real slack, a more explicit sufficient condition is

$$
\boxed{s<1,\qquad C_P\le(1-s)\Delta,}
\tag{30}
$$

with (15)–(18) and (23)–(24) retained. The proof is (25) at $t=1$. This criterion includes every rounding residual, the inverse derivative frame through $q$, all second-derivative errors, the physical movement margins, the cost of the reserve, and the complete vacuum budget.

For a growing large-charge family, all of $r,K_q,d,L_2,M_h,\rho,\Delta$ may depend on $a$. If (30) holds along that family, each selected finite system has an exact positive integer witness, including any protected packet already included in $w$ and $C_P$. There is no assumption that rational angles, distinct fixed temperatures or fixed jet order are required. Conversely, neither qualitative interior nor a large vacuum budget alone proves (30). Large-spin sampling may give a very small $\rho$ and a very ill-conditioned derivative basis, so the reserve can cost more than the available slack.

## Arithmetic consequence and limit

Any subadditive function $\Pi$ with $\Pi(0)=0$ and $\Pi(k(x))\le h(x)$ obeys

$$
\Pi(tb)\le tH_*+s\Delta+C_P\qquad(t\ge s)
\tag{31}
$$

by applying subadditivity to the finite witness. No Lipschitz or periodic assumption is needed for this implication. Thus every arithmetic cut of this type passes the scaled budget once (28) holds, even if its shape and coefficients are allowed to depend on $t$. When (30) holds, the same conclusion applies at the actual vacuum-one source.

The scaling in (26)–(28) multiplies the entire quartet (3) and the thermal budget (5). It is a vacuum-multiplicity scaling at fixed charge. It does not equal changing $a$, and a witness for $tb$ at $t>1$ is not a member of the required vacuum-one class. Nor does exact matching of finitely many observations establish full modular invariance. The number of observations cannot be sent to infinity here without new bounds on the reserve and interior constants.

The result supplies a finite-dimensional mechanism beyond the earlier rational-cusp witness families: continuous physical energy motion makes the integer semigroup asymptotically fill each actual source ray, with bounded additive thermal cost. The remaining task for the asymptotic gap is quantitative control at $t=1$ for growing observation families, or an all-level construction in a fixed bounded charge window. Neither is proved by this saturation theorem.
