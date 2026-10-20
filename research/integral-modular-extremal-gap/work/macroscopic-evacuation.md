# Macroscopic evacuation

Pooling the unresolved finite action band into a large cell does not automatically turn its outer mass into usable reserve near the desired gap. There are two exact positive-moment obstructions. First, moving an entire canonical scalar block above a larger gap imposes an explicit upper bound on the number of preserved moments. Second, a sufficiently high-degree positive polynomial confines the forced-node capacity of an inner boundary collar to the original boundary action, even when the cell extends across the whole finite band.

For the proposed gap change from \(\delta=0.142351\) to \(\kappa=0.15\), there is also a quantitative incompatibility with the absolute Bernstein estimate for the complete modular column at a fixed outer block endpoint. Even reducing the residual variation to its mandatory deleted-prefix size cannot make this certificate compatible with the positive evacuation ceiling. The comparison uses the explicit propagation coefficient approaching \(4\pi\), without an unspecified inverse constant.

The [entry](../ENTRY.md) was read in full. The canonical cell estimates and exact moment designs are accepted from [tail transfer](quantitative-lower.md). The complete complex column, including the inverse response and direct threshold anchor, is accepted from [shaped inverse](shaped-inverse.md), with the scalar branch scope specified in [shaped propagation](shaped-propagation.md). The existing [central packet](central-packet.md) construction explains the finite band of interest. None of the conclusions below assumes that its actual negative packets saturate an absolute column estimate.

## Canonical scalar block

Fix \(0<\delta<\kappa<H\). Let \(\mu_a\) be the restriction of an actual accepted canonical integer spectrum to the scalar row and the energy block

$$
\delta a\le E\le Ha.
\tag{1}
$$

Only its canonical cell mass property is needed. At every fixed interior point \(E=v^2a\), with \(\sqrt\delta<v<\sqrt H\), a bounded-length energy cell has mass

$$
\exp\!\left(4\pi va+o(a)\right).
\tag{2}
$$

The corresponding upper bound is uniform over the block, which contains only polynomially many such cells. These statements concern the actual atoms: their unit designs preserve the cell masses of the evolving reference-close functionals. They do not assume that an atom lies at a selected real energy.

In particular, the block mass satisfies

$$
M_a=\mu_a(1)
=\exp\!\left(4\pi\sqrt H\,a+o(a)\right).
\tag{3}
$$

The lower rate in (3) follows by using interior cells arbitrarily close to \(Ha\). Possible truncation of the final cell does not change it.

## Evacuation degree ceiling

Suppose a positive measure \(\widetilde\mu_a\), supported on \(E\ge\kappa a\), reproduces the moments of \(\mu_a\) in the accepted scalar coordinate \(u=\sqrt E\):

$$
\int u^r\,d\widetilde\mu_a
=\int u^r\,d\mu_a,
\qquad 0\le r\le k_a.
\tag{4}
$$

The replacement may have arbitrary positive real weights. It may even have support above \(Ha\), provided the displayed moments exist. Thus the following obstruction also applies to positive integral replacement confined to the original block.

**Proposition.** Any such family, feasible for all sufficiently large \(a\), must satisfy

$$
\boxed{
\limsup_{a\to\infty}\frac{k_a}{a}
\le 4\pi\left(\sqrt H-\sqrt\kappa\right).
}
\tag{5}
$$

This is a necessary degree ceiling, not a sufficiency statement below it.

To prove it, suppose along a sequence of charges that \(k_a/a\) exceeds the right side of (5) by a fixed positive amount. Choose a fixed \(r\) with

$$
2\pi(\sqrt H-\sqrt\kappa)<r,
\qquad 2r<\liminf\frac{k_a}{a}
\tag{6}
$$

on that sequence, and put \(n_a=\lfloor ra\rfloor\). Consider the polynomial

$$
P_a(u)=
\left(\frac u{\sqrt a}-\sqrt\kappa\right)
\left(\sqrt H-\frac u{\sqrt a}\right)^{2n_a}.
\tag{7}
$$

Its degree is \(2n_a+1\le k_a\) for large \(a\). It is nonnegative on the entire proposed support \(u\ge\sqrt{\kappa a}\), because the second factor has even degree. Consequently

$$
\widetilde\mu_a(P_a)\ge0.
\tag{8}
$$

On the old block, write \(v=u/\sqrt a\). Away from the zeros of the polynomial, the weighted cell exponent is

$$
\Phi(v)=4\pi v+2r\log(\sqrt H-v),
\qquad \sqrt\delta\le v<\sqrt H.
\tag{9}
$$

It is strictly concave, and

$$
\Phi'(\sqrt\kappa)
=4\pi-\frac{2r}{\sqrt H-\sqrt\kappa}<0.
\tag{10}
$$

Therefore the maximum of \(\Phi\) on the positive part \(v\ge\sqrt\kappa\) is \(\Phi(\sqrt\kappa)\). There is an interior point \(\sqrt\delta<v_0<\sqrt\kappa\), chosen sufficiently close to \(\sqrt\kappa\), for which \(\Phi(v_0)>\Phi(\sqrt\kappa)\).

The uniform canonical upper bound and the polynomial number of cells bound the entire positive contribution to \(\mu_a(P_a)\) by \(\exp[a\Phi(\sqrt\kappa)+o(a)]\). A single interior cell near \(v_0\), where \(P_a<0\), has negative contribution of magnitude \(\exp[a\Phi(v_0)+o(a)]\). It dominates the positive part. Hence

$$
\mu_a(P_a)<0
\tag{11}
$$

for all sufficiently large charges in the chosen sequence. Equations (4), (8), and (11) contradict one another.

This argument includes the complete old canonical block, rather than just its first atom. It is an exact obstruction before modular repair: no choice of positive replacement nodes can satisfy the specified finite moment conditions. A subsequent repair that vanishes on the protected block cannot change this moment-cone contradiction.

At the proposed finite-band endpoint

$$
\delta=0.142351,\qquad
\kappa=0.15,\qquad
H=\kappa(1+\kappa)=0.1725,
\tag{12}
$$

the ceiling is

$$
4\pi(\sqrt H-\sqrt\kappa)
=0.3522712896\ldots<0.3523.
\tag{13}
$$

Thus a one-block positive evacuation preserving the usual sufficiently large linear moment degree is already infeasible. Smaller degrees require a separate construction and repair estimate.

## Pooled annulus capacity

There is a related obstruction to using the outer mass of a large cell as a reservoir for a packet close to its inner boundary.

Fix \(b>\kappa\). In a row with \(j=|J|/a\le2\kappa\), pool the entire interval between the boundaries of \(\Omega_{\kappa a}\) and \(\Omega_{ba}\). In the scaled coordinate \(v=\sqrt{(E-|J|)/a}\), its endpoints are

$$
\begin{aligned}
v_-&=\sqrt\kappa-\frac{j}{2\sqrt\kappa},\\
v_+&=\sqrt b-\frac{j}{2\sqrt b},\\
D_j&=v_+-v_-
\le\frac{b-\kappa}{\sqrt b}=:D_{\max}.
\end{aligned}
\tag{14}
$$

Also \(D_j\ge\sqrt b-\sqrt\kappa>0\), uniformly in these rows.

Let \(\Lambda_{a,J}\) be the old cell functional, with the canonical absolute upper bound on bounded-length subcells. The original positive atomic cell itself is one possible such functional. Its action as a function of \(v\) is

$$
S_j(v)=2\pi\left(\sqrt{v^2+2j}+v\right),
\qquad
S_j(v_-)=4\pi\sqrt\kappa,
\qquad
S_j'(v)\le4\pi.
\tag{15}
$$

At \(j=v=0\), the last assertion is interpreted by the right derivative. It causes no loss.

Choose a fixed \(K>4\pi D_{\max}\), and an even integer \(n_a\) with \(n_a/a\to K\). The positive polynomial

$$
Q_a(u)=
\left(
\frac{v_+-u/\sqrt a}{D_j}
\right)^{n_a}
\tag{16}
$$

has \(Q_a(\sqrt a\,v_-)=1\). On the pooled interval, the exponential rate of its product with the old canonical mass is

$$
S_j(v)+\frac{n_a}{a}
\log\left(\frac{v_+-v}{D_j}\right).
\tag{17}
$$

Its derivative is at most \(4\pi-(n_a/a)/D_j<0\) for large \(a\). Its maximum is therefore at \(v_-\), and the canonical subcell estimate gives

$$
\Lambda_{a,J}(Q_a)
\le
\exp\!\left(4\pi\sqrt\kappa\,a+o(a)\right),
\tag{18}
$$

uniformly in \(|J|\le2\kappa a\).

Suppose an original positive cell design reproduces the moments of \(\Lambda_{a,J}\) through degree \(n_a\) and contains a prescribed positive packet \(\sigma_{a,J}\). Suppose every node of that packet is in an inner collar

$$
0\le E-\tau_J(\kappa a)\le h_a,
\qquad h_a=o(a).
\tag{19}
$$

The elementary square-root inequality gives

$$
0\le v-v_-\le\sqrt{h_a/a}=o(1).
\tag{20}
$$

Since \(D_j\) is uniformly bounded below and \(n_a=O(a)\), equation (16) implies \(Q_a\ge\exp[-o(a)]\) on every node of the packet. Positivity and exact moment matching therefore give

$$
\boxed{
\sigma_{a,J}(1)
\le
\exp\!\left(4\pi\sqrt\kappa\,a+o(a)\right).
}
\tag{21}
$$

This includes positive inset nodes strictly outside the shaped boundary, including at a spin opening. It is not restricted to atoms exactly on that boundary.

Consequently, an available moment degree greater than

$$
\left[
\frac{4\pi(b-\kappa)}{\sqrt b}+\epsilon
\right]a
\tag{22}
$$

for any fixed \(\epsilon>0\) prevents pooling from increasing the leading forced-packet capacity of this inner collar. At \(b=0.1725\), \(\kappa=0.15\), the coefficient in (22) before \(\epsilon\) is \(0.6807659609\ldots<0.681\).

The total mass of the pooled cell can have the larger outer rate \(4\pi\sqrt b\). The positive polynomial separates that mass from the usable capacity near the inner boundary. This is a necessary inequality for actual positive designs and prescribed atomic packets; it does not treat continuous mass as cancellation of an atom.

The result does not assert that a particular completed correction needs more than (21). It rules out a uniform reservoir argument that tries to embed a larger-rate packet in this collar merely by enlarging the original cell.

## Complete-column Bernstein certificate

The scalar evacuation ceiling can be compared with the complete-column absolute Bernstein certificate at the fixed endpoint \(H\) in (12).

Let \(\Delta\mu_a=\widetilde\mu_a-\mu_a\), where the positive replacement is supported in \([\kappa a,Ha]\) and satisfies (4). It can be correlated with the old block in any way. Since it deletes the entire old prefix below \(\kappa a\),

$$
\begin{aligned}
\|\Delta\mu_a\|_{\rm TV}
&\ge \mu_a([\delta a,\kappa a)),\\
\liminf_{a\to\infty}
\frac1a\log\|\Delta\mu_a\|_{\rm TV}
&\ge \sigma:=4\pi\sqrt\kappa.
\end{aligned}
\tag{23}
$$

The second line follows from the actual canonical mass of any interior cell just below \(\kappa a\), followed by taking that cell's normalized energy to \(\kappa\). Thus even an optimal correlation cannot make the residual variation have a smaller leading rate than \(\sigma\).

Use the complete shaped repair at \(B=Ha\), with the exact inverse response and direct threshold anchor. For scalar input \(E=az^2\) on the accepted branch, the complex bound has the form

$$
\left|\mathcal N_{Ha;j0}(e,az^2)\right|
\le
\operatorname{poly}(a,e)
\exp\!\left[
qa\sqrt H\,\operatorname{Re}\sqrt{H-z^2}+o(a)
\right],
\qquad q>4\pi.
\tag{24}
$$

Equation (24) is the complete nonraw column, including the direct anchor term. Omitting the raw term in the following comparison only makes the absolute certificate more favorable. The scalar input is analytic in \(u=\sqrt E\), but the accepted bound uses the principal input branch. This distinction restricts the ellipses to which (24) may presently be applied.

Let

$$
l=\sqrt\delta,\qquad r=\sqrt H,\qquad
c=\frac{l+r}{2},\qquad d=\frac{r-l}{2}.
\tag{25}
$$

The Bernstein ellipse of logarithmic parameter \(\theta>0\) for the normalized \(u\)-interval \([l,r]\) is

$$
\mathcal E_\theta=
\left\{
c+d\cosh\theta\cos t
+i\,d\sinh\theta\sin t:
0\le t\le2\pi
\right\}.
\tag{26}
$$

Every point of the ellipse is in \(\operatorname{Re}z>0\) precisely when \(0<\theta<\theta_0:=\operatorname{arcosh}(c/d)\). On such an ellipse, the principal input square root of \(az^2\) is \(\sqrt a\,z\), so (24) applies. Its normalized complex domain is bounded for each fixed \(\theta\).

Define the optimistic envelope and its available counterpart by

$$
G(\theta):=
4\pi\sqrt H
\sup_{z\in\mathcal E_\theta}
\operatorname{Re}\sqrt{H-z^2},
\qquad
G_q(\theta):=\frac q{4\pi}G(\theta),
\quad q>4\pi.
\tag{27}
$$

The usual uniform Bernstein approximation and the vanished moments give a complete nonraw residual bound with factor

$$
\|\Delta\mu_a\|_{\rm TV}\,
\exp\!\left[
aG_q(\theta)-k_a\theta+o(a)
\right].
\tag{28}
$$

Fixed ellipse prefactors and fixed polynomial losses are contained in \(o(a)\). Normalize (28) by the original boundary reserve at \(\Omega_{Ha}\), whose rate is \(S_H:=4\pi\sqrt H\). Put \(C_{\rm cap}:=S_H-\sigma=4\pi(\sqrt H-\sqrt\kappa)\). Equations (5) and (23) imply that the lower limiting exponent of this normalized certificate is at least

$$
G_q(\theta)-C_{\rm cap}(1+\theta)
\ge G(\theta)-C_{\rm cap}(1+\theta).
\tag{29}
$$

This is a lower bound on the size of the expression used as an upper certificate. It is not a lower bound on the actual signed modular response.

For the parameters (12), every admissible fixed \(\theta\) satisfies

$$
\boxed{
\frac{G(\theta)}{1+\theta}>0.360
>0.353>C_{\rm cap}.
}
\tag{30}
$$

Here is an elementary proof with exact expressions and conservative decimal comparisons. Write

$$
L(t):=
4\pi\sqrt H
\sqrt{H-(c-d\cosh t)^2},
\qquad
V(t):=4\pi\sqrt H\,d\sinh t.
\tag{31}
$$

For \(0\le t<\theta_0\), the leftmost real point \(c-d\cosh t\) is positive and decreases with \(t\). Thus \(L(t)\) is increasing and \(G(t)\ge L(t)\). Also, the ellipse contains \(z=c+i\,d\sinh t\), and

$$
\operatorname{Re}\sqrt{H-(c+iy)^2}\ge y
\qquad (y\ge0).
\tag{32}
$$

To check (32), the real-part formula gives \((\operatorname{Re}\sqrt{H-(c+iy)^2})^2=(|H-(c+iy)^2|+H-c^2+y^2)/2\). If \(c^2+y^2-H>0\), squaring the required modulus inequality leaves \(4Hy^2\ge0\); if that expression is nonpositive, the inequality is immediate. Consequently \(G(t)\ge V(t)\), and \(\sinh t/(1+t)\) is increasing for \(t>0\).

These facts give the following five bounds.

| Range of \(\theta\) | Exact lower bound for \(G(\theta)/(1+\theta)\) | Conservative comparison |
| --- | --- | --- |
| \(0<\theta\le3/2\) | \(L(0)/(5/2)\) | \(>0.362\) |
| \(3/2\le\theta\le11/5\) | \(L(3/2)/(16/5)\) | \(>0.360\) |
| \(11/5\le\theta\le3\) | \(L(11/5)/4\) | \(>0.361\) |
| \(3\le\theta\le18/5\) | \(L(3)/(23/5)\) | \(>0.409\) |
| \(18/5\le\theta<\theta_0\) | \(V(18/5)/(23/5)\) | \(>0.394\) |

For example, the displayed conservative comparisons follow from the elementary enclosures

$$
\begin{gathered}
0.37729<\sqrt\delta<0.37730,\qquad
0.415331193<\sqrt H<0.415331194,\\
0.387298334<\sqrt\kappa<0.387298335,\qquad
3.1415926535<\pi<3.1415926536,\\
\cosh(3/2)>2.3524,\qquad
\cosh(11/5)>4.5679,\qquad
\cosh3>10.0676,\\
\cosh(18/5)<18.313,\qquad
\sinh(18/5)>18.285.
\end{gathered}
\tag{33}
$$

They also give \(c-d\cosh(18/5)>0.047\), so all four real-point ranges lie below \(\theta_0\). The fifth range completes the admissible domain. Equivalently, the exact lower-bound expressions in the table have a minimum strictly greater than \(0.360\). No rounded decimal is being substituted for an unknown operator estimate.

It follows that (29) is strictly positive for every admissible fixed ellipse. Thus the absolute complete-column Bernstein certificate cannot become exponentially smaller than the original boundary reserve, even if the residual variation is reduced to the mandatory source scale in (23). Any fixed available \(q>4\pi\) worsens the inequality. The failure already occurs in the complete nonraw estimate, before adding the raw contribution.

The same geometric lower bounds would persist for larger ellipses if the envelope (24) were granted there: the fifth range uses only the vertical point. However, the accepted theorem does not supply (24) on the other scalar sheet over positive energies. The rigorous comparison above is restricted to its actual branch domain \(0<\theta<\theta_0\), where \(\theta_0=3.7293\ldots\). A different estimate on larger ellipses remains outside this result.

## Scope of the obstruction

The scalar degree ceiling excludes a concrete positive moment-matching evacuation of the entire old block when too many moments are retained. The pooled-annulus test excludes obtaining larger leading atomic capacity in an \(o(a)\) inner collar by borrowing only the cell's outer mass. Both statements concern actual positive measures and exact finite moment equalities.

The Bernstein comparison is narrower. At the fixed endpoint (12), it excludes a block evacuation assessed through the uniform absolute complete-column bound and an admissible fixed normalized Bernstein ellipse, even with optimal residual variation down to the mandatory deleted-prefix rate. A successor could use signed cancellation in the completed column, a different approximation estimate, a separately established bound on larger scalar-sheet domains, or a different block plan. The comparison supplies no lower bound on the actual signed response.

The complete modular correction must still be retained in any successor construction. Neither the inverse response nor the direct anchor can be dropped to avoid the comparison. Conversely, none of these results proves that the actual completed prefix correction has negative packets saturating its available envelope. Original-charge positivity in the finite band remains open, and no gap bound changes.
