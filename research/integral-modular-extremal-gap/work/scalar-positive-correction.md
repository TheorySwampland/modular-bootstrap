# Positive scalar correction with an exact threshold

The scalar sign condition in [scalar radius lift](scalar-radius-lift.md) can be closed by an explicit homogeneous correction when its angular cost fits the available reserve. The construction solves a scalar integral equation on a small interval, uses one positive seed just above that interval, and tunes the seed's coefficient to make the threshold exactly zero. Its scalar row is positive everywhere above the new scalar gap. Its signed nonzero-spin response has a quantitative \(O(\delta^{3/2})\) bound.

At a sufficiently small original gap this gives a direct, checkable sufficient condition for positivity without any gap loss. At a general original gap it gives a quantitative scalar gap decrease while preserving every nonzero-spin gap. The new gap depends explicitly on the low-defect coefficient and the exterior reserve. It does not provide a proportional large-charge gap.

There is also an actual modular counterexample to inferring the scalar sign from the constant and Narain identities alone: a complete local repair can create a narrow negative scalar interval while retaining a positive reserve in every nonzero-spin row. Thus choosing the capacity representation remains substantive.

The [entry](../ENTRY.md) was read in full. Accepted inputs are the canonical completion and complete finite repair, the positive envelope, and the constant-direction capacity reduction. The `physical_cell` helper developed the threshold tuning, the angular clearance at the original gap, the counterexample, and the fixed-gap cost obstruction. The construction below uses the uncorrected canonical kernel so its threshold is read directly from the seed mass. No earlier result was rechecked.

## The actual remaining inequality

Fix a canonical signed solution supplied by [scalar radius lift](scalar-radius-lift.md):
\[
\eta+c\kappa_g\ \text{is canonical},\qquad
r\omega_A\le\eta\le M\omega_A,\qquad
\kappa_g=\mathbf1_{\{J=0,\ 0<E<g\}}E^{-1/2}\,dE.
\tag{1}
\]
Here \(r>0\), \(M<\infty\), and the scalar coefficient \(c\) is finite. The measure
\[
C=\mathbf1_{\{J=0,\ E>0\}}E^{-1/2}\,dE
\tag{2}
\]
is homogeneous modular: its reduced thermal transform is the constant \(1/\sqrt2\). Write \(H_g=C|_{E\ge g}\). Then
\[
\nu=\eta-cH_g
\tag{3}
\]
is exactly canonical at gap \(g\), has no threshold atom, and every nonzero-spin row is positive. Only its scalar row can be negative. If \(c\le0\), positivity is already proved, so assume \(c>0\).

The goal below is to add a homogeneous measure with a positive scalar row and an affordable signed angular response. This changes the canonical candidate (3); it is not the invariant shift \((\eta,c)\mapsto(\eta+tH_g,c+t)\).

## Two elementary scalar-input kernel bounds

Use the uncorrected canonical kernel \(Q\). A finite signed scalar seed \(\mu\), with bounded positive-energy support and no atom at zero, has homogeneous completion
\[
\mathcal P[\mu]
=\mu+(Q\mu)\,d\omega-\mu((0,\infty))\delta_{(0,0)},
\qquad
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}},
\quad d\omega_0=\frac{dE}{E}.
\tag{4}
\]
This is the accepted exact spectral formula, including its threshold coefficient.

For scalar input \(t>0\), the continued arithmetic term is absent. The cosine formula is
\[
Q_{J,0}(E,t)=
2\sum_{m\ge1}\frac{S(J,0;m)}m
\left[
\cos\!\left(\frac{2\pi\sqrt{t(E+J)}}m\right)
\cos\!\left(\frac{2\pi\sqrt{t(E-J)}}m\right)-1
\right].
\tag{5}
\]
Since \(|S(J,0;m)|\le m\), and
\[
|\cos u\cos v-1|
\le \min\!\left(2,\frac{u^2+v^2}{2}\right),
\]
equation (5) gives two uniform bounds on the physical cone:
\[
\boxed{
|Q_{J,0}(E,t)|\le K\sqrt{Et},
\qquad
|Q_{J,0}(E,t)|\le B Et,
}
\tag{6}
\]
where one may take
\[
K=8\sqrt2\,\pi,\qquad
B=8\pi^2\zeta(2)=\frac43\pi^4.
\tag{7}
\]
For the first bound, use
\[
2\sum_{m\ge1}\min(2,4\pi^2Et/m^2)
\le2\int_0^\infty\min(2,4\pi^2Et/u^2)\,du
=8\sqrt2\,\pi\sqrt{Et}.
\]
The second bound sums \(8\pi^2Et/m^2\) directly. These estimates do not use a continued Kloosterman term or a scalar threshold limit.

## A scalar equation and a zero-mass seed

Fix
\[
0<\delta\le10^{-3}.
\tag{8}
\]
Choose any smooth nonnegative probability density \(p_\delta(t)\,dt\) supported in \((\delta,2\delta)\). On the Banach space
\[
X_\delta=
\left\{x:(0,\delta)\to\mathbb R:
\|x\|_{X_\delta}:=
\operatorname*{ess\,sup}_{0<E<\delta}
\frac{|x(E)|}{\sqrt E}<\infty\right\},
\]
define the scalar low-band operator
\[
(T_\delta x)(E)
=\int_0^\delta Q_{0,0}(E,t)x(t)\,\frac{dt}{t}.
\tag{9}
\]
The second bound in (6) gives
\[
\|T_\delta\|_{X_\delta\to X_\delta}
\le d_\delta:=\frac{2B}{3}\delta^2<10^{-4}.
\tag{10}
\]
Indeed, the numerator is at most
\(BE\|x\|_{X_\delta}\int_0^\delta\sqrt t\,dt\).
Thus \(I+T_\delta\) is invertible by its convergent Neumann series.

Put
\[
u=-(I+T_\delta)^{-1}\sqrt E,
\qquad
v=-(I+T_\delta)^{-1}(Qp_\delta)_0.
\tag{11}
\]
These are densities relative to \(dE/E\) on the low interval. For a scalar \(\lambda\), let
\[
x_\lambda=u+\lambda v,
\qquad
d\mu_\lambda(t)=
x_\lambda(t)\mathbf1_{(0,\delta)}\,\frac{dt}{t}
+\lambda p_\delta(t)\,dt.
\tag{12}
\]
The defining equation is
\[
\sqrt E+x_\lambda(E)+(Q\mu_\lambda)_0(E)=0
\quad(0<E<\delta).
\tag{13}
\]
Consequently \(C+\mathcal P[\mu_\lambda]\) has exactly zero positive-energy scalar density below \(\delta\), for every \(\lambda\). The threshold still has to be fixed.

Define the finite integrals
\[
a=\int_0^\delta u(t)\,\frac{dt}{t},
\qquad
b=\int_0^\delta v(t)\,\frac{dt}{t}.
\]
The following elementary estimates suffice:
\[
\begin{aligned}
\|u\|_{X_\delta}&\le(1-d_\delta)^{-1},\\
\|u+\sqrt E\|_{X_\delta}
&\le d_\delta(1-d_\delta)^{-1},\\
\|v\|_{X_\delta}
&\le\frac{2B\delta^{3/2}}{1-d_\delta},\\
|b|&\le\frac{4B\delta^2}{1-d_\delta}<10^{-3}.
\end{aligned}
\tag{14}
\]
In particular \(a<0\). Set
\[
\boxed{\lambda=-\frac{a}{1+b}>0.}
\tag{15}
\]
Then the total seed mass is exactly
\[
\mu_\lambda((0,\infty))=a+\lambda b+\lambda=0.
\tag{16}
\]
Its completion therefore has no threshold atom, by (4). This is a direct algebraic cancellation, not an inference from positive-energy scattering data.

For the range (8), the bounds above imply
\[
\lambda\le3\sqrt\delta,
\qquad
\|x_\lambda\|_{X_\delta}\le2.
\tag{17}
\]
Writing \(\mu=\mu_\lambda\), three useful consequences are
\[
\boxed{
\|\mu\|_{\rm TV}\le7\sqrt\delta,\qquad
\int\sqrt t\,d|\mu|(t)\le7\delta,\qquad
\int t\,d|\mu|(t)\le8\delta^{3/2}.
}
\tag{18}
\]
For example, the low source contributes at most \(2\delta\) to the middle integral and \(4\delta^{3/2}/3\) to the last; the positive seed contributes at most \(3\sqrt2\,\delta\) and \(6\delta^{3/2}\), respectively.

## A positive scalar homogeneous correction

Define
\[
\boxed{S_\delta=C+\mathcal P[\mu].}
\tag{19}
\]
It is homogeneous modular, its threshold is exactly zero, and its scalar row vanishes on \((0,\delta)\). At \(E\ge\delta\), the direct remaining seed is nonnegative, so (6) and (18) give
\[
\begin{aligned}
\frac{dS_{\delta,0}}{dE}(E)
&=E^{-1/2}+\lambda p_\delta(E)
+\frac{(Q\mu)_0(E)}E\\
&\ge (1-7K\delta)E^{-1/2}+\lambda p_\delta(E)\\
&\ge\frac34 E^{-1/2}.
\end{aligned}
\tag{20}
\]
The numerical last inequality follows from
\(7K\,10^{-3}=56\sqrt2\,\pi\,10^{-3}<1/4\).

Every nonzero-spin row comes only from \(Q\mu\), with
\[
\boxed{
\left|\frac{dS_{\delta,J}}{d\omega_J}(E)\right|
\le8B\delta^{3/2}E
\qquad(J\ne0).
}
\tag{21}
\]
Since \(\delta<1\), those rows start at \(E\ge|J|\ge1>\delta\). Thus \(S_\delta\) has a genuine positive gap \(\delta\), a positive scalar row, and signed angular rows. It is not a positive homogeneous spectrum, so the positive-gap homogeneous obstruction is respected.

All measures in (19) are absolutely thermally convergent. The seed has finite variation and bounded support; (6) gives a polynomial numerator on each output row, uniformly in spin, and summation over the physical cone costs only a polynomial. The measure is absolutely continuous and has no atom at any physical edge.

## An original-gap positivity criterion

Write the envelope as
\[
d\omega_{A,J}=A_J(E)\,d\omega_J.
\]
For a fixed original gap \(g\), define the finite angular comparison constant
\[
D_{A,g}^{\rm ang}
=\operatorname*{ess\,sup}_{\substack{J\ne0\\E\ge\max(g,|J|)}}
\frac{E}{A_J(E)}<\infty.
\tag{22}
\]
Its finiteness follows from the compact filler and the uniform positive exponential tail, including the controlled spin edge.

If the original gap itself satisfies \(g\le10^{-3}\), take \(\delta=g\). The measure
\[
\nu+\frac{4c}{3}S_g
\tag{23}
\]
is canonical at the same gap and has no threshold. Its scalar row is at least \(\eta_0\), by (3) and (20). Its angular rows satisfy
\[
\left(\nu+\frac{4c}{3}S_g\right)_{\!J}
\ge
\left(r-\frac{32Bc}{3}D_{A,g}^{\rm ang}g^{3/2}\right)
\omega_{A,J}
\quad(J\ne0).
\tag{24}
\]
Therefore
\[
\boxed{
\frac{32Bc}{3}D_{A,g}^{\rm ang}g^{3/2}<r
}
\tag{25}
\]
is a concrete sufficient condition closing the actual scalar sign problem at the original gap. It uses the exact canonical candidate and a constructed homogeneous correction, not a restatement of full-space separation.

For fixed envelope, the angular cost can also be evaluated from the actual density in (19), improving the sufficient bound (21). No sign or smallness of the capacity-selected \(c\) is assumed.

## Preserving the original angular gap

For a general \(g\), choose
\[
0<\delta<\min(10^{-3},g/2).
\tag{26}
\]
The angular part of \(S_\delta\) below \(g\) is the finite measure
\[
F_{\delta,g}
=\sum_{0<|J|<g}
\mathbf1_{\{|J|<E<g\}}S_{\delta,J}.
\tag{27}
\]
Equation (21) gives
\[
\begin{aligned}
\|F_{\delta,g}\|_{\rm TV}
&\le
8B\delta^{3/2}
\sum_{0<|J|<g}
\int_{|J|}^{g}\frac{E\,dE}{\sqrt{E^2-J^2}}\\
&=
8B\delta^{3/2}
\sum_{0<|J|<g}\sqrt{g^2-J^2}\\
&\le16B g^2\delta^{3/2}.
\end{aligned}
\tag{28}
\]
When \(g\le1\), this measure is zero.

Fix one cutoff \(L>g\), and use the complete local repair with prescribed prefix \(F_{\delta,g}\) and zero threshold. Denote it by \(\mathcal R_L[F_{\delta,g}]\). Define
\[
\widetilde S_{\delta,g}
=S_\delta-\mathcal R_L[F_{\delta,g}].
\tag{29}
\]
This correction is homogeneous and threshold-free. Its nonzero-spin rows have no mass below the original \(g\). The repair changes no scalar density below \(L\), because the prescribed source (27) has no scalar component.

Above \(L\), the repair has a polynomial response bounded by a fixed constant times the source variation. Dividing by the positive envelope, and combining with (21), gives a finite constant \(K_{A,g,L}\), independent of \(\delta\), such that
\[
\boxed{
\widetilde S_{\delta,g}|_{\Omega_g}
\ge\frac34H_g-K_{A,g,L}\delta^{3/2}\omega_A.
}
\tag{30}
\]
One can take \(K_{A,g,L}\) to be the angular comparison in (21) plus \(16Bg^2\) times the accepted complete-repair response norm relative to \(\omega_A\). These are fixed finite-band and exterior constants. No asymptotic uniformity in \(A\) or \(g\) is claimed.

On the newly allowed low scalar interval,
\[
\widetilde S_{\delta,g}|_{\{J=0,\ \delta\le E<g\}}
\ge\frac34E^{-1/2}\,dE,
\tag{31}
\]
and there is no other spectrum below the original gap.

Now set
\[
\boxed{
\nu_\delta=\nu+\frac{4c}{3}\widetilde S_{\delta,g}.
}
\tag{32}
\]
This measure is exactly canonical and has no threshold. Equations (3), (30), and (31) prove
\[
\begin{aligned}
\nu_\delta|_{\Omega_g}
&\ge
\left(r-\frac{4c}{3}K_{A,g,L}\delta^{3/2}\right)\omega_A,\\
\nu_\delta|_{\{J=0,\ \delta\le E<g\}}
&\ge cE^{-1/2}\,dE.
\end{aligned}
\tag{33}
\]
Thus a sufficient explicit choice is
\[
\boxed{
0<\delta<
\min\!\left\{
10^{-3},\frac g2,
\left(\frac{3r}{8cK_{A,g,L}}\right)^{2/3}
\right\}.
}
\tag{34}
\]
It leaves at least \(r\omega_A/2\) on the original support. All nonzero-spin rows retain the original gap \(g\). Only the scalar gap decreases to \(\delta\).

This proves a quantitative constructive gap decrease from the actual capacity output. It does not repeat the earlier compactness existence proof: the correction, its exact threshold, and its cost are all specified, and the exponent \(2/3\) in (34) comes from the scalar seed's first energy moment.

The new measure is positive, absolutely continuous, and absolutely thermally convergent. It has a positive reserve on the original support and on the new low scalar interval. It is not asserted to have a floor on newly allowed low angular intervals, which are empty by construction.

If a full reserve on \(\Omega_\delta\) is preferred to retaining the original angular gap, add a small positive finite filler on the finitely many nonzero-spin intervals \(|J|\le E<g\), using \(d\omega_J\) there. Its complete local repair has exactly that positive prefix and zero threshold; its exterior norm is proportional to the filler amplitude. Choose this amplitude so the exterior cost is smaller than \(r\omega_A/4\). The scalar prefix is unchanged. The resulting measure has two-sided positive density bounds relative to the envelope obtained by adjoining this angular filler and \(E^{-1/2}\,dE\) on the scalar interval \([\delta,g)\). This option is compatible with subsequent reserve-based atomization, but uses the smaller gap in angular rows as well.

## Why a sign cannot be inferred automatically

There is an actual modular example showing that the hypotheses in (1) do not force \(\eta_0\ge cE^{-1/2}\). Start at any gap where a positive canonical density \(\tau\) with a two-sided envelope bound is available:
\[
R\omega_A\le\tau\le M_\tau\omega_A.
\tag{35}
\]
For example, the previously proved positive canonical measure after a gap decrease supplies such a starting point. This is a counterexample to an inference about a representation, not to positive existence at that gap.

Fix a repair cutoff \(L>g\), a regular scalar interval \(I\Subset(g,L)\), and \(d>0\). Prescribe the finite scalar source
\[
h=-(1+d)\tau_0|_I.
\tag{36}
\]
Its complete local repair has zero threshold and equals \(h\) throughout the prefix. Its exterior response has envelope norm at most
\[
C_{A,L}\|h\|_{\rm TV}
=C_{A,L}(1+d)\tau_0(I).
\]
Shrink \(I\), keeping it within a fixed regular compact interval, until this is less than \(R/2\). Then
\[
\nu^\sharp=\tau+\mathcal R_L[h]
\tag{37}
\]
is exactly canonical at the same gap, and every nonzero-spin row has a positive floor. Its scalar row is
\[
\nu^\sharp_0=-d\tau_0<0
\quad\text{on }I,
\tag{38}
\]
while outside \(I\) it retains a positive floor.

Choose \(0<r<R/4\). On the fixed compact interval the densities are bounded, so a finite \(c^\sharp>0\) can be chosen such that
\[
\eta^\sharp=\nu^\sharp+c^\sharp H_g
\ge r\omega_A.
\tag{39}
\]
It also has a finite upper envelope bound. Since \(C=H_g+\kappa_g\) is homogeneous,
\[
\eta^\sharp+c^\sharp\kappa_g
=\nu^\sharp+c^\sharp C
\tag{40}
\]
is exactly canonical, scalar-threshold-free, and satisfies all the structural properties of the constant-direction capacity output. Nevertheless,
\[
\eta^\sharp-c^\sharp H_g=\nu^\sharp
\]
fails scalar positivity on \(I\).

Thus the exact modular identities and the existence of an exterior reserve do not determine the sign of an arbitrary capacity representation. The example does not exclude a better representation with \(c\le0\); indeed the original positive \(\tau\) has that property with \(c=0\).

## A fixed-gap lower bound on correction cost

The angular cost of a scalar-positive correction cannot be made arbitrarily small at a fixed gap and fixed envelope. This can be seen using one actual radial physical crossing test.

For \(0<y<1\), set
\[
f_y(E,J)=e^{-2\pi yE}-y^{-1}e^{-2\pi E/y}.
\tag{41}
\]
It is independent of \(J\), and it is strictly positive for
\[
E>e_y:=\frac{\log(1/y)}{2\pi(1/y-y)}.
\]
For any \(g>0\), choose \(y\) small enough that \(e_y<g\).

Suppose a homogeneous measure \(S\), supported on \(\Omega_g\), has scalar row \(S_0\ge H_g\), and its negative angular part satisfies
\[
S_{\rm ang}^-\le\varepsilon\omega_{A,\rm ang}.
\tag{42}
\]
Exact crossing and positivity of \(f_y\) on the support give
\[
0=S(f_y)
\ge H_g(f_y)-\varepsilon\omega_{A,\rm ang}(f_y).
\]
Consequently
\[
\boxed{
\varepsilon\ge
\frac{H_g(f_y)}{\omega_{A,\rm ang}(f_y)}>0,
\qquad
H_g(f_y)=
\frac{
\operatorname{erfc}\sqrt{2\pi gy}
-
\operatorname{erfc}\sqrt{2\pi g/y}
}{\sqrt{2y}}.
}
\tag{43}
\]
Both numerator and denominator are finite, and the numerator is strictly positive. Replacing \(H_g\) by any fixed nonzero positive scalar source on \([g,\infty)\) gives the same kind of lower bound.

This rules out a universal fixed-gap correction whose angular cost tends to zero while its prescribed positive scalar gain remains fixed. The construction (32) avoids this obstruction by allowing scalar mass below the old gap; it does not silently make a fixed-gap correction arbitrarily cheap.

## Status of the scalar inequality

Equations (19)–(25) give an actual sufficient mechanism for closing the original scalar inequality when the explicit angular cost is affordable. Equations (29)–(34) always turn the finite coefficient \(c>0\) and reserve \(r>0\) into a positive canonical measure after a quantified scalar-only gap decrease. They preserve the full threshold data and every nonzero-spin gap.

The counterexample (37)–(40) shows why the identities alone do not select a favorable representation, while (43) supplies a nonzero fixed-gap cost floor. What remains missing for the asymptotic target is a construction or estimate at a scalar gap proportional to \(A\), or a selection argument that makes \(c\le0\) or keeps the required correction within the actual reserve there. No such estimate, integrality transfer, or improved asymptotic slope is claimed.
