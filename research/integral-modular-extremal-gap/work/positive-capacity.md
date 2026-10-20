# Positive capacity from an actual boosted spectrum

The actual boosted input admits a bounded signed multiplier representing every canonical crossing budget at any fixed target charge below its extreme boosted charge. The multiplier equals one on a chosen finite prefix, is eventually positive, and decays uniformly at infinity. Its negative part is confined to a compact annulus. Consequently the missing positive construction is a one-sided estimate on that compact negative part, rather than the existence of a bounded signed representative.

For each fixed finite angular family, a separate construction gives an exact positive calibration with relative cost \(O(m_2)\) when the boost is sufficiently narrow. Its constants and width threshold depend on the family. These finite calibrations do not prove a common positive envelope for all crossing equations. They may converge back to the original singular positive spectrum.

The [entry](../ENTRY.md) was reread in full. The signed construction uses [exact gap-preserving smoothing](gap-preserving-smoothing.md), [cusp localization](cusp-localization.md), and the all-row boosted leading estimate underlying [tail preconditioning](tail-preconditioning.md). The `physical_cell` helper supplied the finite angular calibration and finite feasibility argument. The bounded edge realization and compact-negative-part criterion below are additional deductions. No new bound on \(\gamma_{\mathbb Z}\), positive all-order initialization, or independent review is claimed.

## Setup

Let \(\nu\) be an admissible positive discrete real primary measure at parameter \(a\ge100\), with shifted gap \(g>0\), canonical vacuum \(v_a\), and all-temperature convergence. Choose an even nonnegative smooth compact boost density \(w\), positive near zero, satisfying the accepted actual-input inverse-measure theorem. Write
\[
T_*=\operatorname*{ess\,sup}_w|t|>0,\qquad
B=ae^{2T_*},\qquad
\beta=\mathcal L_w\nu.
\tag{1}
\]
The boost preserves integer spin and the physical cone, and \(\beta\) has gap at least \(e^{-2T_*}g\). It is absolutely continuous on the open spin rows, with the usual integrable edge behavior. Positivity of the kernel near zero gives the topological inclusion
\[
\operatorname{supp}\nu\subseteq\operatorname{supp}\beta.
\tag{2}
\]
This is a support inclusion, not measure domination.

For \(\tau=x+iy\), put
\[
C_\tau(E,J)=
e^{2\pi ixJ-2\pi yE}
-|\tau|^{-1}e^{-2\pi ixJ/|\tau|^2-2\pi yE/|\tau|^2}.
\tag{3}
\]
Let \(\mathcal V\) be the real vector space of finite combinations of the real and imaginary parts of these kernels, modulo combinations identically zero on the physical integer-spin cone. Define
\[
b_A(f)=-\langle f,v_A\rangle.
\tag{4}
\]
The budget is well-defined on this quotient: the exactly modular canonical reference \(R_A\) gives \(b_A(f)=\int f\,dR_A\). In particular,
\[
b_a(f)=\int f\,d\nu.
\tag{5}
\]
Every \(f\in\mathcal V\) and every finite product of its components are integrable against the positive thermal measures used below.

## A bounded signed representative with a decaying tail

Fix
\[
100\le A<B.
\tag{6}
\]
There is a measurable real function \(q_A\) such that
\[
\xi_A=q_A\beta,\qquad
\int f\,d\xi_A=b_A(f)\quad(f\in\mathcal V),
\tag{7}
\]
and the following properties hold:

* \(q_A=1\) on any prescribed finite prefix after enlarging its endpoint beyond a finite onset for the density of \(\beta\).
* \(q_A\) is bounded, is positive at every sufficiently high energy, and has negative part supported in a finite annulus.

There are constants \(C,M,c>0\), depending on the fixed input and choices, such that
\[
|q_A(E,J)|\le C(1+E)^M e^{-c\sqrt E}
\quad\hbox{for all sufficiently large }E,
\tag{8}
\]
uniformly in the integer spin.

Thus \(\xi_A\) is a fully canonical signed measure with the boosted gap. The statement does not assert \(\xi_A\ge0\).

### Construction and the upper bound on edge replacements

The inverse-measure theorem gives
\[
\beta-\mathcal L_wR_a=r\,d\omega,\qquad
|r_J(E)|\le C(1+E)^M.
\tag{9}
\]
Therefore
\[
\zeta_A=R_A+\mathcal L_w(\nu-R_a)
=R_A+r\,d\omega
\tag{10}
\]
is exactly modular with canonical vacuum \(v_A\). Its scalar threshold cancels, just as in the same-charge construction.

Apply the exact infinite edge completion of [gap-preserving smoothing, equations (12)–(19)](gap-preserving-smoothing.md), replacing its canonical parameter \(a\) by \(A\). This use is valid because (10) has the same canonical reference plus a polynomial residual. Put
\[
\Gamma=2\pi\sqrt A,\qquad
\frac{\Gamma}{\sqrt2}<\vartheta<\frac{5\Gamma}{7},
\qquad
\Delta=\Gamma-\vartheta.
\tag{11}
\]
The edge band in a row \(j=|J|\) has length
\[
h_j=H e^{-\Delta\sqrt{2j}}.
\tag{12}
\]
The replacement matches mass and first energy moment, and its completed induced numerator is polynomially bounded. The earlier theorem allows a smooth positive replacement but states only a lower density bound. A bounded ratio in (7) also needs an upper bound, so choose the realization as follows.

Write \(\xi=\sqrt{E-j}=\sqrt{h_j}s\), \(0\le s\le1\), and normalize the old signed \(d\xi\)-density by \(j^{-1/2}e^{\vartheta\sqrt{2j}}\). The two-sided edge estimate in [canonical background, equation (6)](canonical-background.md) bounds the normalized density in absolute value by a fixed constant. Its rescaled degree-two moment functional has a fixed strict positive reserve:
\[
L_j(P)\ge c\int_0^1P(s)\,ds
\quad
\left(P\ge0\text{ on }[0,1],\ \deg P\le2\right).
\tag{13}
\]
This follows from the same choice of the fixed \(H\) that produces the retained lower density in the edge theorem. The normalized moment vectors consequently lie in a compact subset of the interior of the degree-two positive moment cone.

Each such vector has a positive smooth-density realization with a positive density floor: subtract a small constant density, realize the remaining interior moment vector by smooth bumps, and adjust a finite set of reserved bump weights. The reserved moment matrix is invertible, so the same realization works for every sufficiently nearby moment vector, with uniformly bounded coefficients. A finite cover of the compact set gives a common upper bound, as well as a common lower bound. Rescaling yields a replacement satisfying
\[
0<c\,j^{-1/2}e^{\vartheta\sqrt{2j}}
\le
\frac{d\widetilde\zeta_{A,J}}{d\xi}
\le
C\,j^{-1/2}e^{\vartheta\sqrt{2j}}
\tag{14}
\]
on its edge band. The constants are uniform in sufficiently large \(j\). Since
\[
\frac{d\xi}{d\omega_J}
=\frac{\sqrt{2j+\xi^2}}2,
\tag{15}
\]
the replacement numerator is at most \(C e^{\vartheta\sqrt{2j}}\). This additional upper bound leaves all of the accepted mass, first-moment, and exact-completion estimates intact.

Start the direct edge replacements above a finite cutoff \(C_0\). Prescribe the low-band target to be \(\beta|_{E\le C_0}\), and apply the accepted complete finite repair, including its direct threshold anchor. The same cancellation as in [gap-preserving smoothing, equation (31b)](gap-preserving-smoothing.md) reads
\[
\bigl[\beta-\widehat\zeta_A\bigr]_{\le C_0}
=\bigl[\mathcal L_wR_a-R_A-r_{\rm edge}\,d\omega\bigr]_{\le C_0}.
\tag{16}
\]
The actual input has canceled. At \(A=a\), this source is \(O(m_2(w))\) plus the edge-tail error on each fixed band. For \(A\ne a\), its finiteness is sufficient here; no uniform smallness is claimed.

The resulting \(\xi_A\) is exactly canonical, equals \(\beta\) on \(E\le C_0\), and has an eventually positive all-row tail. Its possible negative part lies in \(C_0<E<E_1\) for a finite \(E_1\). Equations (14)–(15), the canonical upper bound, and the polynomial bounds on both complete responses give
\[
|r_{\xi_A,J}(E)|
\le C(1+E)^M
\exp\!\left[\Gamma\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr)\right]
\tag{17}
\]
above \(C_0\), where \(r_{\xi_A,J}\) is the numerator relative to \(d\omega_J\).

### Dividing by the actual positive boost

Choose \(0<t_0<T_*\) so close to \(T_*\) that
\[
ae^{2t_0}>A,
\qquad
\sqrt2e^{t_0}>e^{T_*}.
\tag{18}
\]
There is positive boost mass at \(|t|\ge t_0\). For the outward rapidity branch, if \(p=\sqrt{E+j}\), \(q=\sqrt{E-j}\), then
\[
p'+q'=e^{|t|}(p+q),
\qquad
\min(p',q')\ge c_{t_0}\sqrt E.
\tag{19}
\]
The second bound holds uniformly even at \(E=j\). The exact cosh differences in the canonical leading term thus have a uniform leading-exponential lower bound on this branch at sufficiently high energy. The boosted canonical remainder has magnitude at most a polynomial times \(e^{2\pi\sqrt a\,e^{T_*}\sqrt E}\), and (9) is polynomial. The second inequality in (18) makes both errors smaller than the leading term, uniformly in spin. Consequently
\[
r_{\beta,J}(E)
\ge c\exp\!\left[
2\pi\sqrt a\,e^{t_0}
\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr)
\right]
\tag{20}
\]
at all sufficiently high energies, including the edges in the numerator convention.

Take \(C_0\) beyond that onset. On \(E\le C_0\), define \(q_A=1\) wherever \(\beta\) has mass. On the exterior, divide the densities. Equations (17), (18), and (20) prove boundedness and (8), while eventual positivity of \(\xi_A\) gives eventual positivity of \(q_A\). This proves (7).

In particular, for some finite \(M_A\),
\[
|b_A(f)|\le M_A\int|f|\,d\beta
\qquad(f\in\mathcal V).
\tag{21}
\]
The all-source signed continuity problem therefore has a solution at fixed parameters. None of the constants in this construction is uniform as \(T_*\downarrow0\), \(A\uparrow B\), or the finite prefix increases.

## A finite angular calibration with small relative cost

Fix a finite-dimensional subspace \(\mathcal V_0\subset\mathcal V\), and choose a basis \(F=(F_1,\ldots,F_d)^{\mathsf T}\). In this section the input \(a,\nu\) and this family are fixed, while \(w_T\) is any even nonnegative boost probability measure supported on \([-T,T]\). Put \(\beta_T=\mathcal L_{w_T}\nu\).

Every row \(\nu_J\) has unbounded support. Indeed, apply the accepted Gevrey smoothing theorem once to \(\nu\). On each fixed row the boosted canonical leading term eventually dominates its polynomial residual, so that smoothed row has positive density arbitrarily far out. A compact boost of bounded row support would still have bounded row support, which is impossible.

For fixed \(J\), a finite real combination of the kernels (3) is a real exponential sum in \(E\). After combining repeated exponents, a nonzero such sum has finitely many zeros; this follows by induction on the number of exponentials using Rolle's theorem after division by the slowest exponential. Hence
\[
f=0\quad\nu\text{-almost everywhere}
\quad\Longrightarrow\quad
f_J\equiv0\text{ for every }J.
\tag{22}
\]
The dependency quotient makes
\[
\int FF^{\mathsf T}\,d\nu
\tag{23}
\]
positive definite. Thermal convergence makes its entries finite. Increasing compact continuous cutoffs therefore gives some \(0\le\chi\le1\), supported in a finite band, for which
\[
G_0=\int\chi FF^{\mathsf T}\,d\nu>0.
\tag{24}
\]
Compact-test convergence under a boost gives
\[
G_T=\int\chi FF^{\mathsf T}\,d\beta_T\longrightarrow G_0
\tag{25}
\]
as \(T\downarrow0\), uniformly over the averaging measures with that support bound.

The full finite crossing residual is independent of the nonvacuum input:
\[
\begin{aligned}
r_T
&=b_a(F)-\int F\,d\beta_T\\
&=\langle F,\mathcal L_{w_T}v_a-v_a\rangle.
\end{aligned}
\tag{26}
\]
This follows because \(\mathcal L_{w_T}(v_a+\nu)\) is exactly modular. The polar measure is finite, and the symmetrized boost depends smoothly on its parameter. Taylor expansion and evenness therefore give
\[
|r_T|\le C_{F,a,T_0}m_2(w_T).
\tag{27}
\]
For all sufficiently small \(T\), define
\[
u_T(E,J)=\chi(E,J)F(E,J)^{\mathsf T}G_T^{-1}r_T,
\qquad
\eta_T=(1+u_T)\beta_T.
\tag{28}
\]
Then
\[
\int F\,d\eta_T=b_a(F),
\qquad
\|u_T\|_\infty
\le C_{F,a,\nu}m_2(w_T).
\tag{29}
\]
This is an exact solution for the whole selected angular family, with a compactly supported relative correction. It preserves the boosted support and gap. When \(w_T\) is an admissible smooth kernel, \(\eta_T\) is absolutely continuous.

Choose \(T\) small enough that the last bound is at most \(1/2\). Then
\[
\frac12\beta_T\le\eta_T\le\frac32\beta_T.
\tag{30}
\]
For every \(f\in\mathcal V_0\), this supplies strict two-sided capacity margins with cap \(2\):
\[
\begin{aligned}
2\int f_+\,d\beta_T-b_a(f)
&\ge\frac12\int|f|\,d\beta_T,\\
b_a(f)+2\int f_-\,d\beta_T
&\ge\frac12\int|f|\,d\beta_T.
\end{aligned}
\tag{31}
\]
For example, the first follows by writing its left side as \(\int(2-h_T)f_+\,d\beta_T+\int h_Tf_-\,d\beta_T\), where \(h_T=1+u_T\).

Nearby target charges also work for this fixed family. Replacing \(r_T\) by \(b_A(F)-\int F\,d\beta_T\) changes the last estimate in (29) to
\[
\|u_T\|_\infty
\le C_{F,a,\nu}\bigl(m_2(w_T)+|A-a|\bigr)
\tag{32}
\]
for \(A\) in a fixed neighborhood of \(a\). This local statement does not cover an arbitrary asymptotic charge change \(o(a)\).

The cutoff, inverse Gram norm, constants, and admissible width threshold all depend on the chosen family, \(a\), and the actual input. There is no bound uniform in the dimension or complexity of the physical family.

Moreover, a fixed nontrivial width cannot admit (30) for every finite family simultaneously. Otherwise weak-* compactness of \(1/2\le h\le3/2\) in \(L^\infty(\beta_T)\) and the finite-intersection property would produce an all-crossing canonical measure retaining \(\beta_T/2\). This contradicts the [global-retention obstruction](annular-preconditioning.md) for a sufficiently narrow nontrivial boost. Equivalently, at fixed width the boosted hot exponential rate exceeds the original canonical rate. Thus the near-identity width threshold must deteriorate along a sufficiently rich exhaustion. This argument does not rule out a common upper envelope with no positive lower bound.

## Finite feasibility at fixed width

At a fixed admissible width satisfying the support assumption (2), every finite angular family also has a positive calibration of the form
\[
\eta=h\beta,\qquad
0\le h<\infty,
\tag{33}
\]
with bounded compactly supported \(h\). This statement has no small-relative-cost estimate.

For a basis \(F\), let \(\mathcal C_F\subset\mathbb R^d\) be the convex cone of moment vectors \(\int Fh\,d\beta\) from bounded nonnegative compactly supported \(h\). Its dual consists of the \(f=c\cdot F\) that are nonnegative \(\beta\)-almost everywhere. Continuity and (2) make such \(f\) nonnegative on the support of \(\nu\). If \(c\ne0\), then
\[
b_a(f)=\int f\,d\nu>0.
\tag{34}
\]
Equality would imply (22), contrary to the chosen dependency quotient.

The cone has full linear span, by the same exponential-sum argument on the unbounded row supports of \(\beta\). Strict positivity on every nonzero dual vector places \(b_a(F)\) in the interior of its closure. A convex cone and its closure have the same interior when the span is full, so \(b_a(F)\in\mathcal C_F\), proving (33). Finite-dimensional smooth-bump adjustment can also make \(h\) continuous and smooth on the interiors of its finitely many row intervals.

Equation (34) is qualitative positivity only. It provides no common bound on \(\|h\|_\infty\), its support, or its thermal mass as the family grows.

## The compact negative part carries the remaining inequality

Fix \(A\) and the signed representative \(q=q_A\) of (7). Let \(H>0\) be a measurable envelope with \(H\beta\) locally finite and thermally summable, and suppose
\[
Q=\left\|\frac qH\right\|_{L^\infty(\beta)}<\infty.
\tag{35}
\]
Such an envelope exists. One may use \(H=1\), or an envelope bounded below on finite bands and decaying like the right side of (8) on the tail, with adjusted constants. The latter preserves the decaying-tail question.

There exists some finite \(M\) and an all-crossing positive measure
\[
\eta=h\beta,\qquad 0\le h\le MH
\tag{36}
\]
if and only if the one-sided constant
\[
\mathfrak m_H
=
\sup_{\substack{f\in\mathcal V\\ b_A(f)<0}}
\frac{-b_A(f)}{\int Hf_-\,d\beta}
\tag{37}
\]
is finite. A positive numerator with zero denominator is interpreted as infinity. If no numerator is positive, take the supremum to be zero. Indeed, (37) is precisely the lower capacity inequality for cap \(MH\); applying it to \(-f\) gives the upper inequality. The weak-* finite-intersection argument in [tail preconditioning, equation (45)](tail-preconditioning.md) then proves existence. The infimum of admissible caps is \(\mathfrak m_H\).

The signed construction localizes this condition. Let \(K\) be the compact annulus supporting \(q_-\). Then (36) holds for some finite \(M\) if and only if there is a finite \(D\ge0\) such that
\[
\boxed{
\int_K q_-f_+\,d\beta
\le
\int q_+f_+\,d\beta
+D\int Hf_-\,d\beta
\quad(f\in\mathcal V).
}
\tag{38}
\]
This compares positive test mass on the compact negative part with positive test mass on the positive part of the exact signed representative, allowing an error proportional to the test's negative part.

To prove sufficiency, write
\[
\begin{aligned}
-b_A(f)
&=
\int_K q_-f_+\,d\beta
-\int q_+f_+\,d\beta
+\int qf_-\,d\beta\\
&\le(D+Q)\int Hf_-\,d\beta.
\end{aligned}
\tag{39}
\]
Thus cap \(M=D+Q\) works. Conversely, if (36) holds, then \(-b_A(f)\le M\int Hf_-\,d\beta\), and the first line of (39) gives (38) with \(D=M+Q\). Hence finiteness of the compact-negative-part comparison is exactly equivalent to a positive common envelope, up to this explicit additive constant.

For a prescribed cap \(M\ge Q\), the exact version is
\[
\int_Kq_-f_+\,d\beta
\le
\int q_+f_+\,d\beta
+\int(MH-q)f_-\,d\beta.
\tag{40}
\]
There is no sign ambiguity in its last coefficient, because \(MH-q\ge0\).

At the original target \(A=a\), (2) and (5) already prove \(b_a(f)\ge0\) for every \(f\in\mathcal V\) that is nonnegative \(\beta\)-almost everywhere. Consequently (38) holds with zero error on exactly nonnegative tests. The missing estimate concerns tests that are nearly nonnegative in the weighted \(L^1(H\beta)\) sense. If (38) fails for every finite \(D\), there are physical tests, after positive rescaling, for which
\[
\int_Kq_-f_{n,+}\,d\beta
-\int q_+f_{n,+}\,d\beta=1,
\qquad
\int Hf_{n,-}\,d\beta\longrightarrow0.
\tag{41}
\]
Ruling out this specific imbalance would close the positive-envelope construction. The two-sided signed bound (21) does not rule it out.

## Why finite calibration does not give the common envelope

The original \(\nu\) is already a positive, generally atomic representative of \(b_a\), and its support lies inside the topological support of \(\beta\). Smooth finite calibrations can therefore concentrate toward \(\nu\). Weak convergence by itself does not preserve absolute continuity or a density cap. In particular, a sequence of shrinking-width constructions (28) converges back to \(\nu\) when their relative corrections tend to zero; this is compatible with every fixed finite family eventually being solved.

The same logical distinction appears at fixed reference measure. For example, a probability measure with positive weights proportional to \(e^{-n^2}\) at the nonnegative integers has a finite exponential moment and is determined by all of its polynomial moments. Smooth it by a compact density positive near zero. Every nonzero polynomial nonnegative on the smoothed support has strictly positive integral against the atomic measure, so each finite moment vector has a positive smooth compact-density realization by the preceding cone argument. A positive measure matching all moments must nevertheless be the original atomic measure. It cannot have a density with respect to the smoothing. This example is a moment-space warning, not a modular counterexample.

For the modular problem the remaining task is therefore concrete: prove (38), or its exact form (40), for the actual signed representative and a thermally admissible common envelope. The proved finite angular calibration supplies strict capacity on each fixed family at a family-dependent width. It supplies neither the required uniformity over families nor the compact-negative-part estimate for all physical tests.
