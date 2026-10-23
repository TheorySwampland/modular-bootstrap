# Finite coefficient surgery with an integer tail

Date: 2026-10-23. Status: an actual canonical spectrum with a literal full integer control frame admits exact replacement of a sufficiently small finite primary-block source. The replacement may change coefficients, locations, and total block mass. In particular, the established framed construction gives exact canonical spectra with exactly one fractional multiplicity, including an irrational multiplicity. A separate thermal theorem places a finite upper limit on how far away the entire compensating tail may start. Neither result supplies the missing frame and radius estimate for an arbitrary higher-gap real input.

The [entry](../ENTRY.md) was read in full. The sufficient mechanism uses the accepted [physical source frame](source-frame.md) and the literal packet construction in [canonical source family](canonical-source-family.md). The distinction from the earlier [finite fractional defect](canonical-finite-fractional-defect.md) is that coefficients themselves vary, with an integer tail throughout; no convex mixture or common denominator is used. The helper `divisible_frame` developed the intrinsic thermal capacity bound and its onset consequence. The new deductions await separate review.

## Actual input and control

Fix a charge parameter $a>0$ and a positive shifted gap $g$. Let an actual positive-real canonical spectrum have the decomposition

$$
\nu=P+F+\sum_c m_c\delta_{(x_c,J_c)},
\qquad m_c\in\mathbb Z_{>0},
\tag{1}
$$

where $P$ is a finite positive primary measure, $F$ is a positive integer counting measure, and the selected control packets are literal submeasures of $\nu$. The decomposition may use labels at coincident locations. All atoms have integer spin, $E\ge\max(g,|J|)$, and the complete spectrum is locally finite and thermally summable at every positive temperature.

The finite block $P$ need not have rational coefficients or integer total mass. The assumption that $F$ and the control packets are integral is explicit: the theorem below converts this entire input to an integer spectrum when its replacement block is integral.

Use the accepted physical Hilbert space $\mathcal H_W$, with

$$
\begin{aligned}
W_J(E)&=(1+E)^s
\exp\!\left[2\pi\theta\sqrt a\,
\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right],\\
\|f\|_{\mathcal H_W}^2
&=\sum_J\int_{|J|}^{\infty}W_J(E)|\partial_Ef(E,J)|^2\,dE,
\qquad s>6,\quad 0<\theta<1.
\end{aligned}
\tag{2}
$$

Here the finite tests are all physical crossing derivatives, modulo their exact integer-spin trace null space. Fix movement scales $s_c>0$ and allowed radii $d_c>0$, with

$$
d_c\le\frac18\min\{1,x_c-g,x_c-|J_c|\}.
\tag{3}
$$

Assume the literal packet derivative operator

$$
Au(f)=\sum_c m_cs_cu_c f'(x_c,J_c)
\tag{4}
$$

has lower and upper frame bounds

$$
\|f\|_{\mathcal H_W}^2
\le K\sum_c(m_cs_c)^2|f'(x_c,J_c)|^2,
\qquad
\sum_c(m_cs_c)^2|f'(x_c,J_c)|^2
\le U\|f\|_{\mathcal H_W}^2.
\tag{5}
$$

Choose a fixed right inverse $R$ of $A$ with $\|R\|\le\sqrt K$. The accepted curvature estimate gives

$$
\sup_{c,\,|v|\le d_c}
\|f\mapsto f''(x_c+v,J_c)\|_{\mathcal H_W^*}
\le L_2<\infty.
\tag{6}
$$

The two actual physical parameters needed below are

$$
q_*:=\sup_c m_cs_c^2<\infty,
\qquad
r_*:=\inf_c\frac{d_c}{s_c}>0,
\qquad C_2:=L_2q_*.
\tag{7}
$$

In the grouped packet construction, $s_c=\sqrt{w_c}/m_c$. Then the derivative weight is exactly $w_c$, while $q_*=\sup_c w_c/m_c$. Keeping this multiplicity in $q_*$ is necessary; packet replication does not remove the physical second-order source.

## Exact finite-block replacement

Let $P'$ be any finite positive primary measure with the required gap and integer spins. Set

$$
\sigma=P'-P,\qquad b(f)=\sigma(f),\qquad
\beta=\|Rb\|_2.
\tag{8}
$$

Suppose

$$
\boxed{
\rho:=2\beta\le r_*,
\qquad
\sqrt K C_2\rho<\frac12.
}
\tag{9}
$$

Then there are real movements $u\in\ell^2$ such that

$$
\|u\|_2\le2\beta,
\qquad
\nu'=P'+F+\sum_c m_c
\delta_{(x_c+s_cu_c,J_c)}
\tag{10}
$$

is exactly canonical with the same full unit vacuum. In particular, if $P'$ is integral, $\nu'$ is a positive integer spectrum with gap at least $g$. A protected atom at $g$ gives exact attainment when it is retained in $F$ or $P'$.

There is no condition $P'(1)=P(1)$. The theorem permits a fractional block to lose or gain total mass. Its infinite tail supplies the homogeneous correction through motion of already-integral packets; it does not add a positive vacuum-free reserve.

For the proof, the complete change in physical crossing is

$$
\mathcal F(u)=b+Au+N(u).
\tag{11}
$$

Taylor's formula and (6) give, throughout the radius-$\rho$ ball,

$$
\begin{aligned}
\|N(u)\|_{\mathcal H_W^*}
&\le\frac{L_2}{2}\sum_c m_cs_c^2u_c^2
\le\frac{C_2}{2}\|u\|_2^2,\\
\|N(u)-N(v)\|_{\mathcal H_W^*}
&\le C_2\rho\|u-v\|_2.
\end{aligned}
\tag{12}
$$

Thus $u\mapsto-Rb-RN(u)$ maps this ball into itself and contracts it, by (9). Its fixed point solves (11) in the complete physical dual space, hence solves all physical crossing equations simultaneously.

The actual source series is well defined. The upper frame bound controls its linear part by Cauchy--Schwarz; (12) controls its nonlinear remainder absolutely in the dual norm. Each displacement is bounded by $d_c\le1/8$. The original thermal sum therefore dominates every moved sum up to a fixed temperature-dependent factor. The same bounded displacement preserves local finiteness. Equation (3) preserves positivity of the shifted energy and the gap. Every packet multiplicity remains the integer $m_c$.

This is a theorem about an actual input (1), not about an invented comparison measure. It is conditional on its actual frame and the explicit radius inequality. The conditions are sufficient; their failure is not a proof that the desired integer endpoint does not exist.

## A directly estimated source

The finite coefficient source in (8) is always a continuous functional on $\mathcal H_W$. For a finite physical test, $f(E,J)\to0$ as $E\to\infty$, so

$$
\begin{aligned}
|f(x,J)|
&=\left|\int_x^\infty f'(E,J)\,dE\right|\\
&\le e_0(x,J)\|f\|_{\mathcal H_W},
\qquad
 e_0(x,J):=
\left(\int_x^\infty W_J(E)^{-1}\,dE\right)^{1/2}.
\end{aligned}
\tag{13}
$$

This estimate extends to the Hilbert completion. If $\sigma=\sum_{j=1}^n a_j\delta_{(y_j,I_j)}$, including the atoms of both blocks with their signs, define

$$
D(\sigma):=\sum_{j=1}^n|a_j|e_0(y_j,I_j).
\tag{14}
$$

Then

$$
\|b\|_{\mathcal H_W^*}\le D(\sigma),
\qquad \beta\le\sqrt K D(\sigma).
\tag{15}
$$

A concrete sufficient replacement criterion is consequently

$$
\boxed{
2\sqrt K D(\sigma)\le r_*,
\qquad
4K C_2D(\sigma)<1.
}
\tag{16}
$$

It applies to arbitrary signed coefficient changes of the finite block as long as the new block is positive. In particular, if $P=\sum_j d_j\delta_{(y_j,I_j)}$ and a chosen integer block is $P'=\sum_j n_j\delta_{(y_j,I_j)}$, $n_j\in\mathbb Z_{\ge0}$, its directly testable source bound is $\sum_j|n_j-d_j|e_0(y_j,I_j)$. Thus sufficiently near-integer finite coefficients can be corrected exactly, allowing the already-integral tail support to change.

There is also a uniform energy envelope:

$$
e_0(x,J)
\le\frac{(1+x)^{(1-s)/2}}{\sqrt{s-1}}
 e^{-\pi\theta\sqrt{2ax}},
\qquad x\ge|J|.
\tag{17}
$$

Indeed $\sqrt{E+J}+\sqrt{E-J}\ge\sqrt{2E}$, and one may bound the exponential in the integral by its value at $x$ before integrating $(1+E)^{-s}$. For a control frame held fixed, a finite block of bounded total variation sufficiently high in energy therefore has small source. This does not say that moving the frame itself to higher energy keeps $K$, $r_*$ or $C_2$ fixed.

## One fractional multiplicity

Take a framed integer spectrum $Q_0$ from the established canonical initialization. Select its isolated planted scalar pilot at $x>g$, with integer multiplicity $n\ge1$. Keep every other pilot copy and the protected gap atom fixed, and put the whole moving frame above this pilot neighborhood, as in the accepted construction.

Replace the pilot coefficient by $n+t$, leaving its location fixed. The prescribed source is simply

$$
b_t(f)=t f(x,0),\qquad
\|b_t\|_{\mathcal H_W^*}\le |t|e_0(x,0).
\tag{18}
$$

Choose $t_0>0$ small enough that $t_0<\min\{n,1\}$ and (16) holds whenever $|t|<t_0$. The theorem gives an exact canonical family

$$
\nu_t=(n+t)\delta_{(x,0)}+F
+\sum_c m_c\delta_{(x_c+s_cu_c(t),J_c)},
\qquad |t|<t_0,
\tag{19}
$$

with the same gap and full unit vacuum. Its only nonintegral multiplicity, for $t\ne0$, is $n+t$. It may be rational or irrational. Every other multiplicity is integral, including after coincidences of moved packets.

The tail is positive because it is a sum of integer packets, and the pilot remains positive by the choice of $t_0$. The fixed point tends to zero as $t\to0$, so the thermal transforms converge locally uniformly to that of $Q_0$. This is thermal convergence; the primary measures need not converge in total variation.

This proves more than the two-branch rational mixture: neither a common denominator nor an integer sum of fractional block weights is necessary for an actual canonical spectrum with an integer tail. There is no finite-block mass congruence supplied by exact modularity alone in this constructed neighborhood.

More generally, for finitely many isolated planted pilots, every sufficiently small real vector of coefficient changes is attainable with an integer tail. Their projection onto the pilot coefficients contains an open neighborhood of the original integer vector. The pilot locations and all other finite prefix levels can be fixed during this construction.

Any floor-or-ceiling operation on (19) changes only the one pilot. Its nonzero finite signed difference cannot be homogeneous modular by [finite-variation rigidity](integrality-transfer.md#finite-repair-obstruction). The known integer endpoint $Q_0$ is nevertheless available once the integral tail may move. The stronger finite-Jordan-part theorem forces the difference $Q_0-\nu_t$ to have infinite positive and negative mass. In particular, a successful tail correction is genuinely global even though the prescribed coefficient defect is a single number.

This example still uses the known initialization regime. It does not construct a higher-gap real input or an integer endpoint at a new gap.

## Intrinsic thermal limit on the repair onset

The preceding frame mechanism cannot be globalized by placing its entire reserve arbitrarily far out and relying on large packet multiplicities. The elementary normalized-tail estimate already used in [periodic cut completeness](periodic-cut-completeness.md) gives the following surgery consequence. It allows arbitrary positive tail changes, without imposing a displacement bound, fixed support, integrality or a selected frame. Its role is to delimit the finite-coefficient theorem, rather than to supply another arithmetic obstruction.

For $Z>1$, define the complete positive-temperature crossing cost and its vacuum budget by

$$
\begin{aligned}
h_Z(E)&=e^{-2\pi E/Z}-Z e^{-2\pi ZE},\\
B_Z(a)&=Z e^{2\pi aZ}(1-e^{-2\pi Z})^2
-e^{2\pi a/Z}(1-e^{-2\pi/Z})^2,\\
s_Z&=\frac{\log Z}{2\pi(Z-1/Z)}.
\end{aligned}
\tag{20}
$$

Every same-charge canonical spectrum satisfies $\int h_Z\,d\nu=B_Z(a)$, with both vacuum null factors retained. The cost is positive on $E>s_Z$. Choose $1<X<Y$ with $s_X<g$; this is possible for every $g>0$ since $s_X\to0$.

Suppose two positive canonical spectra can be written

$$
\nu=\omega+P+T,
\qquad
\nu'=\omega+P'+T',
\qquad
\operatorname{supp}T,\operatorname{supp}T'\subset\{E\ge R\},
\tag{21}
$$

where $\omega$ is their common positive part and $R\ge g$. Put

$$
\sigma=P'-P,
\qquad H=T(h_Y),\qquad H'=T'(h_Y).
\tag{22}
$$

The exact remaining budgets are

$$
H=B_Y(a)-\omega(h_Y)-P(h_Y),
\qquad H'=H-\sigma(h_Y).
\tag{23}
$$

In particular $0\le H,H'\le B_Y(a)$. A negative proposed value of $H'$ already rules out the replacement.

Set $c_{X,Y}=2\pi(1/X-1/Y)>0$. For every $E\ge g$,

$$
\boxed{0<h_X(E)\le e^{-c_{X,Y}E}h_Y(E).}
\tag{24}
$$

To verify (24), write $\delta_Z=2\pi(Z-1/Z)$. The function $s_Z=\log Z/\delta_Z$ decreases: with $u=\log Z$ it is $u/(4\pi\sinh u)$. At $E=s_X$, $X e^{-\delta_XE}=1\ge Y e^{-\delta_YE}$; their ratio continues to decrease in the same direction as $E$ increases. Hence $1-Xe^{-\delta_XE}\le1-Ye^{-\delta_YE}$, which proves (24) after factoring the two leading exponentials.

Subtract the exact $h_X$ crossing identities. Positivity of both tails gives

$$
\boxed{
-H'e^{-c_{X,Y}R}
\le\sigma(h_X)
\le H e^{-c_{X,Y}R}.
}
\tag{25}
$$

The sharper coefficient in either direction is $M_R=\sup_{E\ge R}h_X(E)/h_Y(E)$, if that scalar supremum is evaluated. No total mass of either tail is used. Both may have infinite ordinary mass and the signed difference may have infinitely many positive and negative atoms.

Whenever $\sigma(h_X)\ne0$, (25) gives the explicit onset bound

$$
\boxed{
R\le\frac1{c_{X,Y}}
\log\frac{B_Y(a)}{|\sigma(h_X)|}.
}
\tag{26}
$$

One may replace $B_Y(a)$ by $H$ when the source is positive, or by $H'$ when it is negative. Thus a fixed nonzero low-block response cannot be repaired solely above arbitrarily large energy, even with unrestricted integer tail multiplicity changes and new tail locations.

For the single coefficient change at $x$ in (18), the necessary bound is

$$
|t|\le\frac{B_Y(a)}{h_X(x)}e^{-c_{X,Y}R}.
\tag{27}
$$

The attainable coefficient radius must shrink at least exponentially with the onset of an otherwise arbitrary compensating positive tail. Large raw multiplicities cannot remove this loss while the canonical thermal budget remains fixed.

## Full-spin source and a charge-scaled consequence

A purely spinning finite-block difference can have $\sigma(h_X)=0$ for every radial test. The remote-tail obstruction still applies. For a physical modular crossing evaluation at $\tau=x+iy$, let

$$
y_S=\frac{y}{|\tau|^2},\qquad
k_\tau(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y_S}\,e^{-2\pi y_SE+2\pi i\operatorname{Re}(-1/\tau)J}.
\tag{28}
$$

Its absolute value is bounded by $C_\tau e^{-2\pi t_\tau E}$, where $C_\tau=\sqrt y+\sqrt{y_S}$ and $t_\tau=\min(y,y_S)>0$. Choose $Y>1/t_\tau$ with $s_Y<g$. For $R$ large enough that $Y e^{-2\pi(Y-1/Y)R}\le1/2$,

$$
\boxed{
|\sigma(k_\tau)|
\le2C_\tau(H+H')
 e^{-2\pi(t_\tau-1/Y)R}
\le4C_\tau B_Y(a)
 e^{-2\pi(t_\tau-1/Y)R}.
}
\tag{29}
$$

This follows directly by bounding $|k_\tau|/h_Y$ and integrating against $T+T'$. Any nonzero finite $\sigma$ has a nonzero crossing evaluation: otherwise it would be a finite-variation homogeneous modular measure, which rigidity excludes. Thus some estimate (29) bounds the onset for every nonzero finite primary-block surgery, including a change only in spin assignments.

For a charge-scaled example, assume the common gap is at least $\kappa a$ for some fixed $\kappa>0$. Suppose a one-pilot coefficient change has $x_a/a\to p>0$ and $|t_a|=e^{o(a)}$, and both positive compensating tails start at $R_a$. Every fixed $1<X<Y$ then has positive costs throughout the support for sufficiently large $a$, and gives

$$
\log B_Y(a)=2\pi Ya+o(a),
\qquad
\log\bigl(|t_a|h_X(x_a)\bigr)
=-\frac{2\pi p}{X}a+o(a).
\tag{30}
$$

Equation (26) implies

$$
\limsup_{a\to\infty}\frac{R_a}{a}
\le\frac{XY^2+pY}{Y-X}.
\tag{31}
$$

For fixed $X$, the right side is minimized at $Y=X+\sqrt{X^2+p}$ and its value is $(X+\sqrt{X^2+p})^2$. Taking $X\downarrow1$ yields

$$
\boxed{
\limsup_{a\to\infty}\frac{R_a}{a}
\le\bigl(1+\sqrt{1+p}\bigr)^2.
}
\tag{32}
$$

This is an upper limit on the start of the compensating tail for the stated block change. It is not an upper bound on the primary gap. Exponentially small coefficients or exponentially small leading block responses change the bound and are not silently covered by (30).

## Remaining transfer interface

The positive theorem gives exact finite-block integerization when the actual input already has an integer tail frame and the weighted finite source satisfies (9), or the directly estimated condition (16). It requires neither rational coefficients nor preservation of the block's total mass. The single-fraction family verifies that this mechanism occurs for actual canonical spectra, rather than merely for formal source vectors.

For an arbitrary higher-gap real spectrum, three facts remain unproved together: an actual integral control submeasure with the full physical frame, a positive integer replacement of its finite low block within that frame's physical radius, and control of the remaining fractional tail. The universal finite-order moment reserve does not establish the first all-order premise. The known framed reference can establish it only in its own initialization regime.

Equations (26) and (29) rule out postponing a fixed unresolved finite-block source indefinitely while searching for larger integer packets. Equation (32) makes that restriction macroscopic for a coefficient defect of ordinary exponential scale. Any global transfer must supply sufficient actual capacity before this source-dependent onset limit, or reduce the finite source at the same time. No equality of the real and integral asymptotic slopes or improved gap sequence follows here.

A possible next question is whether allowing a gap loss of $\varepsilon a$ permits an actual integer control reserve to be installed within that finite energy range while repairing the complete source of an arbitrary real input. The extra interval is only a proposed location for control; neither the local theorem nor the thermal bound proves that it has the required positive capacity with the vacuum held fixed.
