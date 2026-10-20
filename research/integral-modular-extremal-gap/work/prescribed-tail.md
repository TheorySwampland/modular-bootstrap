# Prescribed negative packet

The coupled integer construction can be extended to enforce the exact locations of a polynomially sized negative packet inside a newly constructed canonical tail. Prescribing those nodes leaves the complete moment-repair budget unchanged. This resolves the eventual atom-location matching problem, conditional on a quantitative packet bound.

It does not clear a whole low prefix by itself. A new lower bound shows that postponing every negative companion beyond the desired gap costs an additional exponential factor. For a canonical prefix, a correction whose variation has only the prefix's exponential scale must create negative companions arbitrarily close above the new gap. A finite interval of positive capacity therefore remains to be solved. Neither a larger admissible gap nor a change in the established slope bound is proved here.

The [coupled integer tail](coupled-integer-tail.md) is used as an accepted result. Its fixed-charge polynomial variation statement does not, by itself, give a charge-uniform bound on the polynomial coefficient.

## Forced-node design

Let \(I\) be one tail cell in the coordinate \(u=\sqrt{E-|J|}\). Let \(\Lambda\) be its current possibly signed moment functional through degree \(k\ge1\), with integer mass \(M\), and suppose

$$
\Lambda(p)\ge B\,\operatorname{Var}_I p
\quad\text{for all }p\in\Pi_k,\ p\ge0\text{ on }I.
\tag{1}
$$

Let \(\sigma\) be a prescribed positive integral atomic measure in the cell, of total mass \(m\). If

$$
B\ge m+1,\qquad M>m,
\tag{2}
$$

then a positive integral design for \(\Lambda\) can be chosen to contain \(\sigma\) at its exact locations.

Indeed, for \(c=\min_I p\), the variation hypothesis applied to \(p-c\) gives

$$
\Lambda(p)\ge B\operatorname{Var}_I p+Mc,
\qquad
\sigma(p)\le m\operatorname{Var}_I p+mc.
\tag{3}
$$

Consequently

$$
(\Lambda-\sigma)(p)
\ge(B-m)\operatorname{Var}_I p+(M-m)c
\ge\operatorname{Var}_I p .
\tag{4}
$$

Its mass \(M-m\) is a positive integer. The accepted signed-functional unit-weight theorem therefore gives \(M-m\) unit nodes for \(\Lambda-\sigma\). Add the prescribed \(\sigma\). All moments of \(\Lambda\), including its total mass, are preserved exactly. In fact \(M\ge B\): apply (1) to an affine polynomial ranging from zero to one, and use positivity on its complement. Thus the first inequality of (2) already implies the second.

There is a sharper location-dependent sufficient test. With \(M>m\), define

$$
\mathfrak b_{k,I}(\Lambda-\sigma)
=
\inf_{\substack{p\in\Pi_k,\ p\ge0,\ \min_Ip=0\\
                 \operatorname{Var}_I p=1}}
(\Lambda-\sigma)(p).
\tag{5}
$$

The condition \(\mathfrak b_{k,I}>1/2\) suffices. It uses the actual prescribed locations and the actual current moment functional. The count condition (2) is a convenient uniform certificate, not a necessary condition for a positive design. Any positive residual design necessarily satisfies \((\Lambda-\sigma)(p)\ge0\) for every nonnegative polynomial of the matched degree.

## Complete tail feedback

Apply the forced-node design during the accepted least-front recursion. Choose the movable endpoint from the original continuous cell mass, exactly as before, so \(M\) is integer. Then count the prescribed atoms in that actual cell and apply (2) or (5). An atom exactly at a nonzero spin opening can be assigned to the first closed cell in that row. Later boundary atoms are assigned to one of the adjacent cells once.

The resulting atomic cell measure still has mass \(M\), is positive, and matches every required moment. Thus its residual against the original cell has the same total-variation bound used by the accepted tail proof:

$$
\|\nu_{\rm cell}\|_{\rm TV}
\le M+\|\mu_{\rm cell}\|_{\rm TV}
\le2\|\mu_{\rm cell}\|_{\rm TV}.
\tag{6}
$$

Its moments through degree \(k\) vanish. The full local repair, including its inverse and direct threshold anchor, therefore has the same summable exterior estimate. No estimate is applied only to the raw kernel. The ordinary tail invariant survives with the original spare budget.

The common protecting cutoff preserves all previously fixed atoms, including the prescribed ones. Local finiteness follows because the prescribed measure is locally finite and each bounded band is visited only finitely often. The standard thermal convergence and modular limit argument then applies without an additional source term.

Accordingly, if a prescribed positive integral measure \(\sigma\) satisfies the cell-capacity condition at every stage where it is inserted, a canonical tail can be constructed to contain all of \(\sigma\). The already protected finite prefix is retained. This is a construction of the future tail, not a modification of the atom locations of an independently completed tail.

For a modular signed integral homogeneous measure \(\eta\), take \(\sigma=\eta_-\) on the unprocessed region. Whenever the finite protected region has also been made compatible, the resulting canonical measure \(\mu\) satisfies

$$
\mu+\eta\ge0
\tag{7}
$$

at every exact atom location. No continuous density is being used to absorb a negative atom.

## Quantitative capacity onset

For fixed tail degree multiplier \(A\), the accepted variation reserve has the uniform lower bound

$$
B_{a,J}(L)
\ge
\frac{c_A\,e^{2\pi\sqrt{2aL}}}
{(L+1)(a+L+2)^{14}},
\qquad L\ge\kappa_0a ,
\tag{8}
$$

at sufficiently large \(a\). This is equation (10) of [tail transfer](quantitative-lower.md), before dividing by the cell mass. The estimate includes spin-opening cells.

Suppose a family of prescribed packets obeys

$$
m_a(L,J)
\le \exp\!\bigl(sa+o(a)\bigr)(1+L)^P
\tag{9}
$$

uniformly over rows and cells, with fixed \(P\) and \(s\ge0\). Then every cell with \(L\ge\lambda a\) satisfies (2) for all sufficiently large \(a\), provided

$$
\boxed{\qquad
s<2\pi\sqrt{2\lambda},
\quad\text{equivalently}\quad
\lambda>\frac{s^2}{8\pi^2}.
\qquad}
\tag{10}
$$

The assertion is uniform throughout the infinite tail. The exponential advantage increases with \(L\), and eventually dominates the fixed polynomial losses. In particular, this is stronger than fixed-charge eventual domination.

The estimate can be improved on selected spin cones by retaining the actual row action. The uniform criterion (10) uses the weakest spin-opening rate. Failure of (10) is therefore not an impossibility theorem for the actual packet.

More explicitly, the same proof of (8) retains \(e^{A_{a,J}(L)}\) in place of its spin-uniform lower bound. At \(L=\lambda a\), \(J=\xi a\), a strict sufficient rate condition is

$$
2\pi\bigl(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}\bigr)>s.
\tag{10a}
$$

This is exactly the exterior of the shaped band with parameter
\(B_s=(s/(4\pi))^2a\). A fixed strict action margin makes the cell and polynomial losses harmless. Equality alone is insufficient; if the margin shrinks, those losses and the \(o(a)\) term in (9) must be retained.

In particular, at the removed-prefix scale \(s=4\pi\sqrt\kappa\), the region between \(\kappa a\) and \(2\kappa a\) has the explicit usable central-spin cone

$$
\kappa<\lambda<2\kappa,
\qquad
|\xi|<2\sqrt{\kappa(\lambda-\kappa)}.
\tag{10b}
$$

Thus an aggregate obstruction to postponing the negative companions does not prevent their placement just above the new gap in favorable spin rows. Constructing a homogeneous correction with that support and the stated coefficient exponent is an additional requirement; (10a) does not supply it.

The fixed-charge coupled theorem only proves a bound \(C_a(1+E)^P\). Using (10) requires a further estimate \(\log C_a\le sa+o(a)\). If that coefficient is uncontrolled, the onset is uncontrolled as well. Large polynomial variation at fixed charge is not automatically an inexpensive asymptotic deformation.

## Negative-companion delay

There is a complementary necessary estimate that concerns the **negative** part of a homogeneous surgery, rather than the total signed response of one repair operator.

Let \(\eta_a\) be a real signed, integer-spin homogeneous modular measure, with no vacuum or threshold, and suppose

$$
\operatorname{supp}\eta_a\subset\{E\ge\delta a\},
\qquad
|\eta_a|(\{E\le X\})
\le C_a(1+X)^P,
\qquad
\log C_a\le sa+o(a),
\tag{11}
$$

where \(\delta>0\) and \(P\) are fixed. All spins are included in the variation bound. Fix \(g=\kappa a>\delta a\). Suppose the complete low part is a deletion:

$$
\eta_a|_{E<g}=-\nu_a,\qquad \nu_a\ge0,
\qquad
D_a:=\int_{E<g}(g-E)\,d\nu_a
\ge \exp\!\bigl(\sigma a-o(a)\bigr).
\tag{12}
$$

Assume the additional negative atoms have been postponed:

$$
(\eta_a)_-\bigl(\{g<E<\lambda a\}\bigr)=0,
\qquad \lambda>\kappa.
\tag{13}
$$

A negative atom exactly at \(g\) has zero weight in the following test and does not change the conclusion. Then

$$
\boxed{\qquad
s-\sigma
\ge2\pi(\lambda-\kappa)\sqrt{\frac{\delta}{\lambda}}.
\qquad}
\tag{14}
$$

To prove this, let

$$
L_a(\beta)=\int e^{-\beta E}\,d\eta_a(E,J).
\tag{15}
$$

Modularity of the reduced function gives

$$
L_a(\beta)=\frac{2\pi}{\beta}
L_a\!\left(\frac{4\pi^2}{\beta}\right).
\tag{16}
$$

Every derivative and integral here is justified by polynomial variation. With \(t=4\pi^2/\beta\), put

$$
\begin{aligned}
T_a(\beta)
&=\int(E-g)e^{-\beta E}\,d\eta_a\\
&=-L'_a(\beta)-gL_a(\beta)\\
&=\frac{2\pi}{\beta^2}
\left[(1-g\beta)L_a(t)+tL'_a(t)\right].
\end{aligned}
\tag{17}
$$

For every fixed \(\beta>0\), (11) gives

$$
|T_a(\beta)|
\le\exp\!\left[\left(s-\frac{4\pi^2\delta}{\beta}\right)a+o(a)\right].
\tag{18}
$$

On \(E<g\), the integrand against \(-\nu_a\) is positive. Above \(g\), its sign is the sign of the measure. Thus (12)–(13) imply

$$
\int_{E\ge\lambda a}(E-g)e^{-\beta E}\,d(\eta_a)_-
\ge e^{-\beta g}D_a-|T_a(\beta)|.
\tag{19}
$$

The left side is at most \(\exp[(s-\beta\lambda)a+o(a)]\), by (11) and Stieltjes integration. Combining the three rates yields

$$
\sigma-\beta\kappa
\le
\max\!\left\{
s-\beta\lambda,\
s-\frac{4\pi^2\delta}{\beta}
\right\}.
\tag{20}
$$

Choose \(\beta=2\pi\sqrt{\delta/\lambda}\), which makes the two right-hand exponents equal. Equation (14) follows.

This proof does not assign separate signs to spin rows and does not depend on a particular inverse, anchor, or decomposition into individual surgeries. It applies to their aggregate whenever that aggregate satisfies (11).

## Actual low prefix

Consider a canonical spectrum produced by the accepted tail construction from a gap \(\delta a\), and attempt to raise its gap to \(\kappa a\), with fixed \(\kappa>\delta\). Removing the full unwanted prefix means taking \(\nu_a\) to be its actual primary measure below \(\kappa a\).

A scalar tail cell ending a fixed positive distance below \(\kappa a\) has mass

$$
\exp\!\bigl(4\pi\sqrt\kappa\,a+o(a)\bigr).
\tag{21}
$$

The current density in that cell is within the accepted envelope of the leading reference. The exact unit-node design preserves its mass, and all its nodes lie below \(\kappa a\). Taking the cell at a fixed distance below the endpoint keeps \(g-E\) bounded below without changing the exponential rate. Hence (12) holds with

$$
\sigma=4\pi\sqrt\kappa .
\tag{22}
$$

This is a statement about the actual constructed integer prefix, not a replacement of its multiplicities by a continuous density.

It follows immediately from (14) that a surgery with \(s=\sigma\) cannot place all new negative companions beyond \((\kappa+\varepsilon)a\), for any fixed \(\varepsilon>0\). Such companions must occur arbitrarily close above the desired new gap. A finite or countable subdivision into unit deletions does not avoid this conclusion when the aggregate retains the stated variation bound.

For comparison, the generic all-row sufficient onset (10) at \(s=\sigma\) is \(2\kappa a\). Thus a strategy that only embeds the negative nodes after that generic onset leaves a genuine interval of unresolved capacity. The estimate does not force the negative nodes into the least favorable spin rows, so a row-dependent construction can still succeed within that interval.

One can also quantify the price of postponing every companion until the generic onset. Put

$$
h=\sqrt{\delta/2},
\qquad
r=\frac{s}{2\pi\sqrt\kappa}.
\tag{23}
$$

For \(0<\delta<2\), combining (14) with \(\lambda>s^2/(8\pi^2)\) gives

$$
(1-h)r^2-2r+2h>0,
\qquad
r>
\frac{1+\sqrt{1-2h+2h^2}}{1-h}.
\tag{24}
$$

For the established \(\delta=0.142351\), this requires

$$
\frac{s}{\sigma}>1.2140006053\ldots,
\qquad
\frac{\lambda}{\kappa}>2.9475949395\ldots .
\tag{25}
$$

These are necessary costs for that particular delayed-embedding plan, not a universal lower bound on the negative support or a new spectral gap bound. Larger-cost corrections are not excluded.

## Affine packet budget

There is a finite-cell version of simultaneous surgery that makes the positivity cost explicit. Let \(\Lambda_0(1)=M\in\mathbb Z_{>0}\) and
\(\Lambda_0(p)/M\ge\alpha\operatorname{Var}p\). Let finitely many zero-mass changes \(\Delta_i\) satisfy

$$
|\Delta_i(p-\min p)|\le D_i\operatorname{Var}p.
\tag{26}
$$

Choose positive integers \(r_i\) with

$$
r_i\alpha\ge D_i+2,\qquad
\sum_i r_i\le M-\frac2\alpha .
\tag{27}
$$

Apply the unit-weight theorem to the common functional
\((1-\sum_i r_i/M)\Lambda_0\), and to each old and new pair
\[
(r_i/M)\Lambda_0,\qquad (r_i/M)\Lambda_0+\Delta_i.
\]
Use one fixed design for each. Every subset of the changes then has an exactly affine positive integral representation: switch that subset of the old packets to their corresponding new packets. The negative reserves are disjoint labeled packets of the same base measure.

The required reserve is additive in the directional costs. Separate feasibility of every single deletion does not imply simultaneous feasibility of the whole prefix. Infinitely many nontrivial packets cannot be active in a finite-mass cell by this construction; one must aggregate them or use a triangular schedule. The delay bound applies to that aggregate. This finite-cell lemma makes no assertion that one set of movable endpoints realizes an entire infinite affine family.

The constructive successor is therefore precise: obtain a row-dependent packet certificate, using (5) or another positive moment test, throughout the finite interval beginning at the desired gap; control the charge dependence of the homogeneous correction; and then use forced-node embedding for the remaining infinite tail. The current results settle that eventual embedding step but do not supply the missing finite interval.
