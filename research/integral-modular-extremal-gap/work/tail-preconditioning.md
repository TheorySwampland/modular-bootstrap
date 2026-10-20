# Tail preconditioning and full crossing rigidity

The natural Cardy ratio has the correct leading decay for restoring the original charge after a positive boost, but its leading asymptotic does not determine an exact modular preconditioner. Full crossing imposes two additional restrictions. An energy-only multiplier can reach a canonical target only at the boost's extreme polar charge. Moreover, two canonical modular spectra cannot differ by a finite-total-variation primary measure. Thus an exact canonical reference ratio that makes the entire remaining correction integrable cannot solve the problem unless it reproduces that reference globally.

These statements leave spin-dependent preconditioning open. They also leave positive reweighting at the matched extreme charge open, provided weights may increase. The latter charge increase is \(o(a)\) when the boost width tends to zero. No positive high-gap initialization or bound on \(\gamma_{\mathbb Z}\) is established here.

The [entry](../ENTRY.md) was reread in full. The density input is the actual-input polynomial residual theorem in [cusp localization, equation (31)](cusp-localization.md), with the uniform onset estimates recorded in [onset comparison](onset-comparison.md). The independent-temperature continuation used below is also derived in [input reserve, equation (9)](input-reserve.md). The finite-total-variation rigidity and its consequence for exact reference ratios are new deductions. The `physical_cell` helper supplied the angular counting argument, endpoint coefficient obstruction, and full-crossing capacity criterion.

## Finite-total-variation rigidity

Let \(\sigma\) be a signed measure on
\[
\mathcal C=\{(E,J):E\ge|J|,\ J\in\mathbb Z\}.
\tag{1}
\]
It may have a scalar threshold atom. Suppose
\[
\|\sigma\|_{\rm TV}<\infty
\tag{2}
\]
and
\[
F_\sigma(\tau)
=\sqrt y\int_{\mathcal C}
e^{-2\pi yE+2\pi ixJ}\,d\sigma(E,J),
\qquad \tau=x+iy,
\tag{3}
\]
is modular invariant with no polar contribution. Then
\[
\boxed{\sigma=0.}
\tag{4}
\]

The conclusion uses full \(S\) and \(T\) invariance. Radial crossing at \(x=0\) alone would not justify the argument.

### Fourier lift

Lift \(\sigma\) to a measure \(\mu\) on \(\mathbb R^2\) by sending each point to the four sign choices of
\[
(u,v)=\left(\sqrt{E+J},\sqrt{E-J}\right)
\tag{5}
\]
with equal weights. Repeated sign choices on an axis cause no problem. The lift is even in each coordinate, has finite total variation, and is supported on
\[
\mathcal H=\{(u,v):u^2-v^2\in2\mathbb Z\}.
\tag{6}
\]
This is a countable union of curves and has two-dimensional Lebesgue measure zero.

For \(\Re p,\Re q>0\), define
\[
\mathcal P_\sigma(p,q)
=\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\sigma
=\langle\mu,G_{p,q}\rangle,
\qquad
G_{p,q}(u,v)=e^{-\pi pu^2-\pi qv^2}.
\tag{7}
\]
The finite measure gives holomorphy on this product of right half-planes. On the physical slice \(p=y-ix,\ q=y+ix\), \(S\) invariance says
\[
\mathcal P_\sigma(p,q)
=(pq)^{-1/2}\mathcal P_\sigma(1/p,1/q).
\tag{8}
\]
The square root is positive for positive real \(p,q\). The physical slice is an open totally real surface in the two complex variables, so holomorphic uniqueness continues (8) to the full connected product domain. One can see the local uniqueness directly by expanding in the complexified variables \(x,y\): vanishing on an open real rectangle makes every Taylor coefficient vanish.

Use the Fourier convention
\[
\widehat f(\xi)=\int_{\mathbb R^2}
e^{-2\pi iz\cdot\xi}f(z)\,dz.
\tag{9}
\]
For positive real \(p,q\),
\[
\widehat G_{p,q}
=(pq)^{-1/2}G_{1/p,1/q}.
\tag{10}
\]
Equations (8)–(10) therefore imply
\[
\langle\mu-\widehat\mu,G_{p,q}\rangle=0
\qquad(p,q>0).
\tag{11}
\]
Both distributions in (11) are tempered and even in each coordinate. Differentiating in \(p,q\) at \(p=q=1\) gives zero pairing against every
\[
u^{2m}v^{2n}e^{-\pi(u^2+v^2)}.
\tag{12}
\]
Finite linear combinations of these functions contain the even Hermite products, whose expansions are dense in the even part of Schwartz space. Thus Gaussian totality proves
\[
\mu=\widehat\mu
\quad\hbox{as tempered distributions}.
\tag{13}
\]

Since \(\mu\) is a finite measure, its Fourier transform is a bounded continuous function, interpreted as a density against Lebesgue measure. Equation (13) makes \(\mu\) absolutely continuous. But (6) supports it on a null set, so \(\mu=0\), and pushing forward by
\[
(u,v)\longmapsto
\left(\frac{u^2+v^2}{2},\frac{u^2-v^2}{2}\right)
\]
proves (4).

### Consequence for a canonical reference

Let \(P_A\) be any exactly modular signed primary measure with canonical vacuum \(v_A\), and let \(\eta_A\) be another exactly modular primary measure with the same vacuum. If
\[
\|\eta_A-P_A\|_{\rm TV}<\infty,
\tag{14}
\]
then
\[
\eta_A=P_A.
\tag{15}
\]
The reference need not be positive. The difference must be a measure on the entire physical cone, including its finite low-energy band and any scalar threshold atom.

For example, the canonical MWK primary measure \(R_A\) has threshold coefficient \(-6\). A positive canonical primary spectrum with no threshold atom therefore cannot differ from \(R_A\) by finite total variation. Every exact positive correction of that reference necessarily has a nonintegrable total-variation tail. This does not prevent it from being exponentially small relative to the Cardy density.

## What an exact reference ratio would remove

Suppose a proposed positive tail construction has, above a finite cutoff, densities
\[
\beta_J(E)=b_J(E)+q_J(E),
\qquad
\eta_J(E)=h_J(E)\beta_J(E),
\qquad
h_J(E)=\frac{p_{A,J}(E)}{b_J(E)},
\tag{16}
\]
where \(p_A\,d\omega\) is the tail of an exactly modular canonical reference \(P_A\). Then
\[
\eta-P_A=hq\,d\omega
\quad\hbox{on that tail}.
\tag{17}
\]
Here the reference is required to be canonical and modular; a denominator-one Cardy term by itself is not such a reference.

If, uniformly in the integer spin,
\[
|q_J(E)|\le C(1+E)^M,
\qquad
|h_J(E)|\le C'(1+E)^{M'}e^{-c\sqrt E},
\qquad c>0,
\tag{18}
\]
then (17) has finite total variation. Indeed,
\[
\sum_J\int_{\substack{E\ge R\\E\ge|J|}}
(1+E)^{M+M'}e^{-c\sqrt E}\,d\omega_J(E)<\infty.
\tag{19}
\]
For \(J\ne0\), the substitution \(E=|J|\cosh u\) proves this by a polynomial bound times \(e^{-c'\sqrt{|J|}}\); the scalar row is immediate. If the low-band modification also has finite variation, (14) holds globally.

Consequently, if this \(\eta\) were exactly canonical and modular, it would have to equal \(P_A\) everywhere. A negative part or an unwanted low-energy state of \(P_A\) cannot be removed by such a ratio followed only by an integrable correction.

This is a restriction on an exact tail prescription, not a prohibition of the leading Cardy ratio. In particular:

* A ratio based only on the leading Cardy term may leave a nonintegrable subleading discrepancy. It is not covered by (17)–(18) with a modular reference.
* A spin-dependent correction of polynomial absolute size can be negligible relative to Cardy growth while still having infinite total variation. Such a correction is not excluded.
* The required bounds must cover all spin rows, including their edges. A bulk density estimate alone does not establish (19) for the actual discrepancy.
* If a charge increase makes the ratio grow instead of decay, (18) need not hold.

Thus exact restoration must retain the necessary nonintegrable modular correction rather than erase the entire residual of an exact canonical reference.

## Angular entropy after a boost

Let \(\nu\) be an admissible positive input at charge parameter \(a\ge100\), with positive shifted gap. Let \(w\) be an even nonnegative compact boost probability measure, and put
\[
T_*=\operatorname*{ess\,sup}_{w}|t|>0,\qquad
B=ae^{2T_*},\qquad
\beta=\mathcal L_w\nu.
\tag{20}
\]
The density arguments in this section assume a smooth Gevrey boost satisfying the accepted inverse-measure theorem. In particular,
\[
\beta=\mathcal L_wR_a+q\,d\omega,
\qquad
|q_J(E)|\le C(1+E)^M,
\tag{21}
\]
with constants at the fixed charge and boost.

Define
\[
\Phi(r)=\sqrt{1+r}+\sqrt{1-r}.
\tag{22}
\]
On every fixed bulk region \(|J|\le r_{\max}E\), where \(r_{\max}<1\), the ordinary boosted density satisfies
\[
\log\rho_{\beta,J}(E)
=2\pi\sqrt B\,\Phi(J/E)\sqrt E+o(\sqrt E),
\tag{23}
\]
uniformly as \(E\to\infty\).

For the proof, write \(p=\sqrt{E+J}\), \(q=\sqrt{E-J}\). The outward rapidity shift multiplies \(p+q\) by \(e^{|t|}\). The denominator-one canonical density therefore has upper exponential rate
\[
2\pi e^{T_*}\sqrt a\,(p+q).
\]
For the matching lower rate, integrate any fixed positive \(w\)-mass with \(|t|\ge T_*-\varepsilon\), then let \(\varepsilon\downarrow0\). Both chiral square roots stay proportional to \(\sqrt E\) on the bulk, so the exact cosh differences have their leading exponential asymptotic uniformly. The boosted MWK remainder is bounded by
\[
\operatorname{poly}(E)e^{2\pi\sqrt B\sqrt E},
\tag{24}
\]
and (21) is polynomial. Since \(\Phi(r)\ge\sqrt2>1\), these errors are exponentially smaller than the leading term. Converting from \(d\omega_J\) to \(dE\) costs only \(O(\log E)\) in the logarithm.

### Canonical counting on angular regions

For any positive canonical primary measure \(\eta\) at parameter \(A>0\), with a positive gap, independent-temperature modularity gives
\[
\lim_{R\to\infty}
\frac{\log\mathcal P_\eta(P/\sqrt R,Q/\sqrt R)}{\sqrt R}
=\pi A(P^{-1}+Q^{-1}),
\qquad P,Q>0,
\tag{25}
\]
where
\[
\mathcal P_\eta(p,q)
=\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\eta.
\tag{26}
\]
The vacuum dominates the cold transformed partition function; the positive-gap primary contribution is exponentially smaller.

Put \(X=(E+J)/R\), \(Z=(E-J)/R\). Equation (25) implies the corner-box entropy
\[
\lim_{R\to\infty}\frac1{\sqrt R}
\log\eta\{\lambda RX\le E+J\le RX,
\lambda RZ\le E-J\le RZ\}
=2\pi\sqrt A(\sqrt X+\sqrt Z)
\tag{27}
\]
for fixed \(X,Z>0\) and \(0<\lambda<1\).

A direct positive-measure argument suffices. Chernoff's bound gives the upper estimate by optimizing at
\[
P=\sqrt{A/X},\qquad Q=\sqrt{A/Z}.
\tag{28}
\]
For the lower estimate, exponentially tilt the measure by these temperatures. Ratios of the transforms in (25), with \(P\) or \(Q\) varied slightly, show that the tilted mass outside any fixed relative neighborhood of \((X,Z)\) is exponentially small. Place that neighborhood slightly inside the desired box and let the displacement tend to zero. This gives the lower estimate without a density assumption. Finite box covers and interior boxes give the corresponding supremum-entropy formula on the compact wedges used below.

The boosted measure has the same counting law with \(A\) replaced by \(B\). One may use (23), or apply the same transform argument to its boosted polar source. The extreme scalar polar branch dominates both chiral directions. In fact, for the largest null-image magnitude
\[
r_*=(a-1)\cosh2T_*+\sqrt{a(a-2)}\sinh2T_*,
\]
one has
\[
B-r_*=\cosh2T_*+
\bigl(a-\sqrt{a(a-2)}\bigr)\sinh2T_*>1.
\tag{29}
\]
Thus the null images have both chiral polar magnitudes strictly below \(B\).

It follows in particular that any positive representation \(\eta=h(E,J)\beta\) at target charge \(A\) has the forced averaged retention law
\[
\begin{aligned}
\lim_{R\to\infty}\frac1{\sqrt R}
\log\frac{\displaystyle\int_{\mathcal B_R}h\,d\beta}
          {\beta(\mathcal B_R)}
=2\pi(\sqrt A-\sqrt B)(\sqrt X+\sqrt Z),
\end{aligned}
\tag{30}
\]
where \(\mathcal B_R\) is the box in (27). This is an averaged law in angular bulk regions. It does not assert pointwise regularity of \(h\).

## Energy-only rigidity

Under the density assumption (21), suppose
\[
\eta=h(E)\beta,\qquad h\ge0
\tag{31}
\]
is a positive canonical modular primary measure at parameter \(A\), with a positive gap and all-temperature summability. No regularity, boundedness, or upper bound \(h\le1\) is assumed. Then necessarily
\[
\boxed{A=B=ae^{2T_*}.}
\tag{32}
\]

Choose \(0<\delta<r\) with \(r+\delta<1\), and put
\[
\begin{aligned}
q_0(E)&=\sum_{|J|\le\delta E}\rho_{\beta,J}(E),\\
q_r(E)&=\sum_{(r-\delta)E\le J\le(r+\delta)E}
\rho_{\beta,J}(E),\\
d&=2\pi[2-\Phi(r-\delta)]>0.
\end{aligned}
\tag{33}
\]
The uniform density estimate (23), the \(O(E)\) number of rows, and a row nearest each maximizing spin give
\[
\log\frac{q_r(E)}{q_0(E)}
=-\sqrt B\,d\sqrt E+o(\sqrt E).
\tag{34}
\]

Consider the two wedge masses of \(\eta\) on \(R\le E\le(1+u)R\), for fixed \(u>0\). Their ratio is
\[
\frac{\eta_r(R,u)}{\eta_0(R,u)}
=
\frac{\int_R^{(1+u)R}h(E)q_0(E)[q_r(E)/q_0(E)]\,dE}
     {\int_R^{(1+u)R}h(E)q_0(E)\,dE}.
\tag{35}
\]
The canonical counting law makes the denominator nonzero for large \(R\). This is a positive weighted average, so (34) implies
\[
\begin{aligned}
\liminf_{R\to\infty}\frac1{\sqrt R}
\log\frac{\eta_r(R,u)}{\eta_0(R,u)}
&\ge-\sqrt B\,d\sqrt{1+u},\\
\limsup_{R\to\infty}\frac1{\sqrt R}
\log\frac{\eta_r(R,u)}{\eta_0(R,u)}
&\le-\sqrt B\,d.
\end{aligned}
\tag{36}
\]

For a canonical target, (27) and the wedge extension of its proof give the exact limit
\[
\lim_{R\to\infty}\frac1{\sqrt R}
\log\frac{\eta_r(R,u)}{\eta_0(R,u)}
=-\sqrt A\,d\sqrt{1+u}.
\tag{37}
\]
Each entropy is maximized at the upper energy endpoint and at the smallest absolute spin fraction allowed by its wedge. Equations (36) and (37) force
\[
\frac{B}{1+u}\le A\le B.
\tag{38}
\]
Letting \(u\downarrow0\) proves (32).

In particular, energy-only reweighting cannot restore the original charge \(a\), nor reach a buffered charge \(A>B\). The matched charge \(A=B\) is an explicit exception to this obstruction. Since \(B-a=o(a)\) for \(T_*\to0\), that exception remains relevant to asymptotic transfer.

## Endpoint coefficient and genuine thinning

Even at the matched charge, a genuine thinning cannot work. This assertion does not require the Gevrey residual theorem.

Let \(q_*=w\{|t|=T_*\}\). The boosted polar measure has extreme energy \(-B\), and
\[
(\mathcal L_wv_a)\{(-B,0)\}=\frac{q_*}{2}\le\frac12.
\tag{39}
\]
Only the outward branch of the original scalar vacuum reaches this point. The null images lie above it by (29), and the final scalar image has magnitude \((a-2)e^{2T_*}<B\).

For its thermal transform \(V_w(s)\), dominated convergence on the compact signed polar measure gives
\[
e^{-2\pi Bs}V_w(s)\longrightarrow\frac{q_*}{2}.
\tag{40}
\]
Exact modularity and the positive primary gap imply
\[
\lim_{y\downarrow0}y e^{-2\pi B/y}P_\beta(y)
=\frac{q_*}{2},
\qquad
\lim_{y\downarrow0}y e^{-2\pi B/y}P_{\eta_B}(y)=1
\tag{41}
\]
for any canonical target at \(A=B\).

Therefore \(\eta\le\beta\) is impossible at \(A=B\). It is also impossible at \(A>B\), where the target has the larger exponential thermal rate. Consequently:

* Spin-dependent genuine thinning can only be considered at \(A<B\); this is necessary, not sufficient.
* Combining (32) and (41), energy-only genuine thinning cannot give a canonical target at any charge.
* Positive reweighting at \(A=B\) remains open if weights may increase. For an absolutely continuous boost, \(q_*=0\), so the target-to-input thermal ratio diverges; compensating the endpoint loss may require an unbounded multiplier.

More generally, if \(h(E,J)\) is bounded on finite bands and tends to zero uniformly in spin as \(E\to\infty\), splitting the thermal integral at a fixed cutoff proves \(P_{h\beta}(y)/P_\beta(y)\to0\). Such retention also cannot reach \(A\ge B\).

## Exact capacity criterion for full crossing

There is an exact criterion for the remaining positive preconditioning problem. It incorporates all angular crossing equations and can impose a prescribed decaying envelope, but its inequalities still need to be proved for the actual input.

For \(\tau=x+iy\), define
\[
C_\tau(E,J)
=e^{2\pi ixJ-2\pi yE}
-|\tau|^{-1}
e^{-2\pi ixJ/|\tau|^2-2\pi yE/|\tau|^2}.
\tag{42}
\]
A canonical target at \(A\) must satisfy
\[
\int C_\tau\,d\eta=b_\tau,
\qquad
b_\tau=-\langle C_\tau,v_A\rangle.
\tag{43}
\]
Let \(f\) range over finite real linear combinations of the real and imaginary parts of these kernels, and let \(b_f\) be the same combination of the budgets.

Fix a measurable envelope \(H\ge0\) such that \(H\beta\) is locally finite and thermally summable at every positive temperature. Then a measure
\[
\eta=h\beta,\qquad 0\le h\le H,
\tag{44}
\]
satisfying every equation (43) exists if and only if
\[
\boxed{\quad
-\int Hf_-\,d\beta
\le b_f
\le\int Hf_+\,d\beta
\quad\hbox{for every such }f.
\quad}
\tag{45}
\]
Here \(f_+=\max(f,0)\) and \(f_-=\max(-f,0)\). For genuine thinning, take \(H\le1\). Allowing a larger thermally admissible envelope also covers positive reweighting with added mass.

Necessity is immediate. For sufficiency, write \(\eta=k(H\beta)\), with \(0\le k\le1\). This order interval is weak-* compact in \(L^\infty(H\beta)\). Every finite set of crossing constraints has a compact convex range; its support function is \(\int Hf_+\,d\beta\). Finite-dimensional separation and (45) therefore make that finite set feasible. The finite-intersection property of the weak-* compact interval supplies a \(k\) satisfying every constraint. All crossing tests belong to \(L^1(H\beta)\), so their constraint sets are weak-* closed.

The resulting measure inherits the input support, integer spins, gap, local finiteness, and thermal summability. Equation (43) supplies \(S\) invariance; integer spin supplies \(T\) invariance. Thus this is a criterion for full modularity, not merely for a finite derivative block.

No estimate in this note verifies (45) for a proposed Cardy-ratio envelope. The finite annular calibration in [annular preconditioning](annular-preconditioning.md) verifies selected radial equations, while (45) also tests their arbitrary angular combinations and positive parts. Establishing that full source-to-capacity comparison, or constructing a correction that retains the necessary nonintegrable modular tail, remains the missing bridge.
