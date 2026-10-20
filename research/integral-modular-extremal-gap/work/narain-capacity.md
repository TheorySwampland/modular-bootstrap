# Positive capacity from a Narain witness

A compact average of one-boson Narain theta measures gives a positive witness that controls every row of a finite negative band. It proves a linear capacity inequality for every physical crossing test whose scalar row vanishes identically. Consequently all those angular equations admit a positive absolutely continuous density, with a fixed density reserve, at the original prescribed gap.

For the full physical test space, the same argument confines the remaining signed error to a bounded scalar measure below that gap, including a possible threshold atom. Every normalized nearly nonnegative obstruction has a uniformly negative pairing with one fixed positive measure on this low scalar band. Thus the scalar observation is stronger than the three-row observation in [critical charge contact](critical-charge-contact.md).

There is also a full positive canonical existence result after some strictly positive gap reduction, with a density floor on the reduced support. The reduced gap and density bound are uncontrolled. This does not preserve a proportional large-charge gap, does not prove an integrality transfer, and does not improve the known gap slope.

The [entry](../ENTRY.md) was reread in full. The target envelope, compact analytic bounds, and capacity duality are accepted from [the target envelope](charge-envelope-capacity.md), [one-sided sampling](one-sided-sampling.md), and [positive capacity](positive-capacity.md). The `physical_cell` helper supplied the scalar threshold estimate and the limit argument with a finite scalar filler. The radius-average observation and the linear inequality are derived below. No independent review was performed.

## The statement at the original gap

Fix the canonical signed representative and completed envelope
\[
\xi_A,\qquad
\omega_A=|\xi_A|+\sigma,\qquad
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},
\tag{1}
\]
with \(g>0\), from the preceding construction. In particular, \(\xi_A^-\) has compact support, \(\xi_A\) is eventually positive with its controlled edge density, and \(\omega_A\) has full support on \(\Omega_g\). Write
\[
\mathcal N_A(f)=\int|f|\,d|\xi_A|,
\qquad
b_A(f)=\int f\,d\xi_A=-\langle f,v_A\rangle.
\tag{2}
\]
Let \(V\) be the real space of finite physical angular crossing tests and
\[
V_0=\{f\in V:f(E,0)\equiv0\}.
\tag{3}
\]

The first conclusion is:

For every \(0<r<1\), there are a finite \(M_r\) and a positive absolutely continuous measure \(\eta_r\), supported on \(\Omega_g\), such that
\[
\boxed{
r\omega_A\le\eta_r\le(r+M_r)\omega_A,
\qquad
\int f\,d\eta_r=b_A(f)\quad(f\in V_0).
}
\tag{4}
\]
This solves every equation in \(V_0\), not the full modular crossing system.

A more informative full-space conclusion accompanies (4). There is a finite positive scalar measure \(\kappa_r\), supported on \([0,g)\times\{0\}\) and retaining a unit atom at \((0,0)\), and a signed scalar measure \(\rho_r\) such that
\[
\boxed{
|\rho_r|\le M_r\kappa_r,\qquad
\int f\,d(\eta_r+\rho_r)=b_A(f)\quad(f\in V).
}
\tag{5}
\]
Thus \(\eta_r+\rho_r\) is exactly canonical with the full four-atom vacuum \(v_A\). It is a signed solution. Its entire possible signed defect lies in a bounded scalar band below the desired gap; its threshold coefficient is not silently removed. The positive measure \(\eta_r\) by itself has only the restricted crossing property in (4).

The proof uses the actual input through the accepted representative (1). It needs no further assertion about the individual locations or multiplicities of that input.

## The homogeneous theta measure

For \(R>0\), define
\[
E_{n,w}(R)=\frac{n^2R^2+w^2/R^2}{2},
\qquad
J_{n,w}=nw,
\]
\[
\Theta_R=\sum_{n,w\in\mathbb Z}
\delta_{(E_{n,w}(R),\,nw)}.
\tag{6}
\]
Its reduced thermal function is
\[
\mathscr T_R(x+iy)
=\sqrt y\sum_{n,w\in\mathbb Z}
e^{-\pi y(n^2R^2+w^2/R^2)+2\pi ixnw}.
\tag{7}
\]
This is the one-boson Narain theta function. Our radius is the radius in equation (2.21) of [Afkhami-Jeddi–Cohn–Hartman–Tajdini, *Free partition functions and an averaged holographic duality*](https://arxiv.org/html/2006.04839#S2.SS3) divided by \(\sqrt2\). Only this standard positive theta family is imported; the capacity argument is a deduction here.

For clarity, modularity follows directly from two-dimensional Poisson summation. The quadratic matrix in (7) is
\[
\begin{pmatrix}
yR^2&-ix\\
-ix&y/R^2
\end{pmatrix},
\qquad
\det=|\tau|^2.
\]
Its inverse, after interchanging the two integer variables, is the matrix at \(-1/\tau\). Thus the sum without \(\sqrt y\) acquires the factor \(|\tau|\), which the transformation of \(\sqrt y\) cancels. The \(T\) identity follows from \(nw\in\mathbb Z\).

Every term in \(\Theta_R\) is positive and lies on the physical cone \(E\ge|J|\). The term \(n=w=0\) is exactly one scalar threshold atom. There is no canonical negative-energy vacuum:
\[
\int f\,d\Theta_R=0
\qquad(f\in V).
\tag{8}
\]
This positive homogeneous measure has a threshold atom. It is not a positive homogeneous spectrum with a strictly positive gap, so no positive-gap rigidity theorem is contradicted.

Choose a nonnegative smooth probability density \(\chi\), supported on a compact interval \([R_0,R_1]\), positive on its interior, with
\[
\frac{R_0^2}{2}>g.
\tag{9}
\]
Increase \(R_0\) further when needed to place an observation interval above the finite negative band. Define
\[
\Theta=\int\chi(R)\Theta_R\,dR.
\tag{10}
\]
Every nonzero-spin term has \(n\ne0\) and hence energy at least \(R_0^2/2>g\). We can therefore split
\[
\Theta=H+\kappa,\qquad
H=\Theta|_{\Omega_g},
\qquad
\kappa=\Theta|_{\{0\le E<g,\ J=0\}}.
\tag{11}
\]
The measure \(\kappa\) is finite and contains the unit threshold atom. Its other terms come from finitely many scalar lattice indices over a compact radius interval. In particular, its positive-energy support is bounded away from zero.

The measure \(H\) is absolutely continuous and obeys
\[
\boxed{H\le C_\Theta\omega_A.}
\tag{12}
\]
Here is the rowwise estimate, including the spin edge. For \(J\ne0\), a fixed pair \(nw=J\) contributes at the roots of \(E_{n,w}(R)=E\), and
\[
\left|\frac{dE_{n,w}}{dR}\right|
=\frac{2\sqrt{E^2-J^2}}R.
\]
Its numerator relative to
\(d\omega_J=dE/\sqrt{E^2-J^2}\) is therefore \(R\chi(R)/2\). There are at most two roots per pair and \(2d(|J|)\) integer pairs. The full numerator is bounded by \(C_\chi d(|J|)\). The edge singularity is the integrable \(d\omega_J\) singularity; no edge atom is created by radius averaging.

In the scalar row, the number of contributing nonzero lattice indices is \(O(1+\sqrt E)\), and the same change of variables bounds the numerator relative to \(dE/E\) by \(C_\chi(1+\sqrt E)\). These polynomial numerators are bounded by the positive exponential tail of \(\omega_A\), including its replaced edge. On the remaining finite band the filler in (1) supplies the required comparison. This proves (12).

## Observation of a finite band

Let \(K=\operatorname{supp}\xi_A^-\). Only finitely many rows meet \(K\). For every such row \(J\), including \(J=0\), the terms \(n=1,w=J\) in (10) give a positive density on a nonempty energy interval
\[
U_J\subset\Omega_g.
\tag{13}
\]
For example, choose \(R_0^2\) larger than every \(|J|\) occurring in \(K\), and use a closed subinterval of \((R_0,R_1)\). Then
\[
R\longmapsto \frac{R^2+J^2/R^2}{2}
\]
is strictly increasing, its image lies above \(g\), and the density is bounded below on a smaller interval \(U_J\).

The accepted reproducer bounds control the holomorphic extension of \(f(\cdot,J)\) on a fixed complex neighborhood of the compact path joining \(K\) to \(U_J\). They give a bound \(C\mathcal N_A(f)\) there. The scalar path may include zero; the threshold estimate below supplies that endpoint.

The Taylor-polynomial propagation estimate used in [one-sided sampling](one-sided-sampling.md), applied along finitely many overlapping disks, gives
\[
\sup_{\{E:(E,J)\in K\}}|f(E,J)|
\le C\mathcal N_A(f)^{1-\alpha}
\left(\int_{U_J}|f(E,J)|\,dE\right)^\alpha
\tag{14}
\]
with some \(0<\alpha<1\), after reducing the exponent uniformly over the finitely many rows. One can obtain the disk estimate by bounding a Taylor polynomial on an interior real interval, bounding its remainder on the next smaller disk, and optimizing its degree. A finite chain multiplies the positive exponents and changes the constant.

The lower density on \(U_J\) then yields the finite-band observation
\[
\boxed{
L(f):=\int f_+\,d\xi_A^-
\le C\,\mathcal N_A(f)^{1-\alpha}
\left(\int|f|\,dH\right)^\alpha.
}
\tag{15}
\]
This is a quantitative inequality with fixed finite constants. No claim is made that those constants have useful large-\(A\) asymptotics.

## The linear capacity inequality

Put
\[
\varepsilon(f)=\int f_-\,d\omega_A,
\qquad
T(f)=\int|f(E,0)|\,d\kappa(E),
\qquad
P(f)=\int f_+\,d\xi_A^+.
\tag{16}
\]
The exact theta identity gives
\[
\int f\,dH=-\int f(E,0)\,d\kappa(E).
\]
Using (12),
\[
\int|f|\,dH
=-\int f(E,0)\,d\kappa
+2\int f_-\,dH
\le T(f)+2C_\Theta\varepsilon(f).
\tag{17}
\]
In particular, (15) becomes
\[
L(f)\le C_0\mathcal N_A(f)^{1-\alpha}
\bigl(\varepsilon(f)+T(f)\bigr)^\alpha.
\tag{18}
\]

This Hölder inequality supplies a linear capacity bound because the relevant norm is itself bounded by the negative-band normalization whenever the budget is negative. Indeed,
\[
b_A(f)=P(f)-L(f)-D(f),
\qquad
D(f)=\int f_-\,d\xi_A,
\qquad |D(f)|\le\varepsilon(f).
\tag{19}
\]
If \(b_A(f)<0\), then
\[
P(f)<L(f)+\varepsilon(f),
\qquad
\mathcal N_A(f)\le2L(f)+2\varepsilon(f).
\tag{20}
\]
Set \(q=\varepsilon+T\). If \(q=0\), equations (18)–(20) preclude a negative budget. Otherwise \(x=L/q\) satisfies
\[
x\le C_0(2x+2)^{1-\alpha}.
\]
Consequently
\[
x\le C_*:=
\max\!\left\{1,\,
\bigl(C_0\,4^{1-\alpha}\bigr)^{1/\alpha}\right\}.
\]
Equations (19)–(20) prove
\[
\boxed{
b_A(f)\ge-M\left[
\int f_-\,d\omega_A+
\int|f(E,0)|\,d\kappa(E)
\right]\qquad(f\in V)
}
\tag{21}
\]
with \(M=C_*+1\). For nonnegative budgets the same inequality is immediate. Applying it to \(-f\) gives the opposite side.

On \(V_0\), the scalar term is exactly zero. Thus (21) is the full linear one-sided capacity inequality on that entire subspace. This is stronger than testing a finite scalar-blind family or proving finite feasibility.

For the full-space representation, consider pairs of densities
\[
0\le h\le M\quad\text{relative to }\omega_A,
\qquad
|s|\le M\quad\text{relative to }\kappa.
\]
Their minimum pairing with \(f\) is precisely the right side of (21). Separation in any finite set of physical coordinates, followed by the weak-* finite-intersection argument of the accepted capacity theorem, gives
\[
\eta=h\omega_A,\qquad
\rho=s\kappa,\qquad
\int f\,d(\eta+\rho)=b_A(f)\quad(f\in V).
\tag{22}
\]
This proves the bounded low-scalar defect assertion without assuming that an algebraically induced scalar functional is automatically a bounded measure.

## Retaining a positive density reserve

Fix \(0<r<1\) and use the signed representative
\[
\zeta_r=\xi_A-r\omega_A,
\qquad
\ell_r(f)=b_A(f)-r\int f\,d\omega_A.
\tag{23}
\]
Its negative part is compact. Beyond the filler and the original negative band,
\(\zeta_r=(1-r)\xi_A>0\). The exterior reproducer therefore makes
\[
\int|f|\,d|\zeta_r|
\quad\text{and}\quad
\mathcal N_A(f)
\tag{24}
\]
equivalent norms on \(V\). For the nontrivial direction, control every compact evaluation from a fixed exterior cutoff where \(|\zeta_r|=(1-r)\xi_A\); the compact portion of \(|\xi_A|\) is finite.

Repeat (13)–(21) with the compact negative band of \(\zeta_r\), choosing a sufficiently large radius interval. The estimate
\[
|\zeta_r|\le(1+r)\omega_A
\]
replaces the coefficient one in (19), and only changes the finite constants. It gives
\[
\ell_r(f)\ge-M_r\bigl(\varepsilon(f)+T_r(f)\bigr),
\qquad
T_r(f)=\int|f(E,0)|\,d\kappa_r.
\tag{25}
\]
The product capacity argument supplies
\[
0\le\lambda_r\le M_r\omega_A,\qquad
|\rho_r|\le M_r\kappa_r,\qquad
\ell_r(f)=\int f\,d(\lambda_r+\rho_r).
\]
Putting
\[
\eta_r=r\omega_A+\lambda_r
\]
proves (4)–(5). The scalar threshold atom remains part of \(\rho_r\)'s allowed support. No positivity or cancellation of its coefficient follows.

## A fixed negative scalar budget in every bad limit

The same witness quantitatively excludes scalar blindness from the full capacity obstruction. Consider finite tests with
\[
L(f)=1,\qquad P(f)\le2,\qquad
\varepsilon(f)\le\varepsilon_0.
\tag{26}
\]
For \(\varepsilon_0\le1\), their \(\mathcal N_A\)-norm is at most four. Equation (15) then forces
\[
\int|f|\,dH\ge c_0>0.
\]
After reducing \(\varepsilon_0\), (12) gives
\[
\int f\,dH
=\int|f|\,dH-2\int f_-\,dH
\ge\frac{c_0}{2}.
\]
Hence the exact theta identity proves the signed observation
\[
\boxed{
\int f(E,0)\,d\kappa(E)\le-\frac{c_0}{2}<0.
}
\tag{27}
\]

There is also an observation on any fixed nonempty compact scalar interval \(I\subset(0,\infty)\):
\[
\boxed{
\int_I|f(E,0)|\,dE\ge c_I>0
}
\tag{28}
\]
for the region (26) with sufficiently small \(\varepsilon_0\), unless that region is empty. To prove it, use scalar analytic propagation from \(I\) to the compact support of \(\kappa\), including zero, to bound
\[
\int|f(E,0)|\,d\kappa
\le C_I\mathcal N_A(f)^{1-\alpha_I}
\left(\int_I|f(E,0)|\,dE\right)^{\alpha_I}.
\]
Equation (27) supplies a fixed positive lower bound for the left side.

For a nonzero completed test \(F\ge0\) on \(\Omega_g\), the same argument gives
\[
\int F\,dH>0,\qquad
\int F(E,0)\,d\kappa(E)<0.
\tag{29}
\]
Indeed, a nonzero analytic row is positive on part of its observation interval, while all such intervals lie in \(\Omega_g\). Therefore scalar blindness is impossible even before using the sign of \(b_A(F)\).

This locates the surviving obstruction in the low scalar band. It does not show that its negative scalar values occur within an arbitrarily small permitted gap loss.

## Control of the threshold and of theta limits

The scalar threshold is essential in (27)–(29) and in the next result. It has a bounded evaluation and an explicit continuity estimate in \(\mathcal N_A\).

Use the uncorrected canonical scalar column \(Q_{\cdot,0}(\cdot,z)\) for \(z>0\). Its homogeneous completion has spectrum
\[
\delta_{(z,0)}
+Q_{\cdot,0}(\cdot,z)\,d\omega
-\delta_{(0,0)}.
\tag{30}
\]
For real \(z\ge0\), the cosine-product formula and
\(|1-\cos u\cos v|\le(u^2+v^2)/2\) give
\[
|Q_{J,0}(E,z)|\le C zE.
\tag{31}
\]
The continued arithmetic term vanishes for scalar input. Fix a cutoff \(C\) above the eventual positive onset, and subtract the complete repair of the induced density on \(0<E\le C\). Its total variation is \(O_C(z)\). The remaining exterior density \(K_z\) is polynomially bounded by
\[
|K_{z,J}(E)|\le C_Cz(1+E)^p.
\]
For \(z\) in a fixed interval near zero, the direct atom \(\delta_z\) is retained in (30); only the induced low density is repaired. Exact crossing now gives
\[
f(z,0)-f(0,0)=-\int_{E>C}fK_z\,d\omega.
\]
The fixed unit-threshold anchor separately bounds \(f(0,0)\). Thus
\[
\boxed{
|f(0,0)|\le C\mathcal N_A(f),\qquad
|f(z,0)-f(0,0)|\le Cz\mathcal N_A(f).
}
\tag{32}
\]
This argument uses \(Q\), so no scalar square-root correction in \(R\) enters. The holomorphic scalar extension through zero is also the one established in [critical charge contact](critical-charge-contact.md).

Suppose \(f_n\) is bounded in \(\mathcal N_A\) and converges locally in the analytic topology to \(F\). Equation (32) includes the threshold in that convergence. The accepted tail estimate is, for fixed \(\gamma<\Gamma_A\),
\[
|f_n(E,J)|\le C(1+E)^p e^{-\gamma S(E,J)}.
\tag{33}
\]
On a theta lattice,
\[
S(E_{n,w}(R),nw)
=\sqrt2\max(|n|R,|w|/R).
\tag{34}
\]
For \(R\in[R_0,R_1]\), (33)–(34) give a single summable majorant on \(\mathbb Z^2\), uniform in the sequence and the radius. Dominated convergence therefore proves
\[
\int f_n\,d\Theta_R\longrightarrow\int F\,d\Theta_R,
\qquad
\int F\,d\Theta=0.
\tag{35}
\]
This uses actual analytic convergence and a summable lattice tail. Vanishing weighted negative mass by itself is not being used to control singular theta samples. The radius-average proof of (21) instead uses the explicit absolute-continuity comparison (12).

An immediate consequence is
\[
\boxed{
F\ge0\text{ on the entire physical cone, including }(0,0),
\quad
F\text{ a local analytic limit of an }\mathcal N_A
\text{-bounded sequence in }V
\quad\Longrightarrow\quad F=0.
}
\tag{36}
\]
In fact, the positive terms in (35) must all vanish. The radius average has a positive interval in every row; analyticity then makes every row zero. Equivalently, varying \(R\) in the term \(n=1,w=J\) covers an interval in each row directly.

## Full canonical positivity after an uncontrolled gap decrease

The threshold exclusion in (36) gives a full positive canonical measure after some positive gap reduction. A finite filler is needed to keep the normalization uniform.

Fill the missing compact band down to zero by
\[
\bar\omega
=\omega_A+
\sum_{|J|<g}
\mathbf1_{\{|J|<E<g\}}\,dE
\quad\text{on row }J.
\tag{37}
\]
This is a finite added measure. In the scalar row it is ordinary \(dE\), not \(dE/E\). The compact evaluation bounds, including (32), give uniform norm equivalence between \(\bar\omega\) and \(\omega_A\) on \(V\).

Choose any \(g_n\downarrow0\) with \(g_n<g\), and let
\[
\omega_n=\bar\omega|_{\Omega_{g_n}}.
\tag{38}
\]
Fix \(0<r<1\). Suppose that every budget
\[
\ell_n(f)=b_A(f)-r\int f\,d\omega_n
\tag{39}
\]
fails bounded positive capacity relative to \(\omega_n\). Its signed representative is
\[
\zeta_n=\xi_A-r\omega_n.
\tag{40}
\]
All \(\zeta_n\) have the same positive exterior \((1-r)\xi_A\), and their negative parts lie in one fixed compact band. Also
\[
|\zeta_n|\le(1+r)\omega_n.
\]

Choose failed-capacity tests and normalize them so that
\[
L_n:=\int(f_n)_+\,d\zeta_n^-=1,\qquad
P_n:=\int(f_n)_+\,d\zeta_n^+\le1,
\qquad
\varepsilon_n:=\int(f_n)_-\,d\omega_n\longrightarrow0.
\tag{41}
\]
For instance, start with \(\ell_n(f_n)<-n\varepsilon_n\). The same decomposition as (19), with coefficient \(1+r\), gives this normalization for sufficiently large \(n\), and
\[
\int|f_n|\,d|\zeta_n|
\le2+(1+r)\varepsilon_n.
\tag{42}
\]
The common exterior reproducer controls \(\mathcal N_A(f_n)\) uniformly from (42). Thus a subsequence converges locally analytically, including the scalar threshold, to \(F\).

Vanishing negative mass and full support of \(\omega_n\) make
\[
F(E,J)\ge0\qquad(E>0,\ E\ge|J|).
\]
Equation (32) implies \(F(0,0)\ge0\). Meanwhile
\[
\zeta_n^-\longrightarrow
(\xi_A-r\bar\omega)^-
\]
in total variation on the fixed compact band. The omitted scalar filler has mass \(O(g_n)\), so there is no logarithmic divergence. Uniform compact convergence then preserves the normalization:
\[
\int F\,d(\xi_A-r\bar\omega)^-=1.
\tag{43}
\]
This contradicts (36).

Therefore some \(g_*=g_n>0\) and finite \(M_*\) admit a positive measure \(\lambda_*\) with
\[
0\le\lambda_*\le M_*\omega_n,\qquad
\int f\,d\lambda_*
=b_A(f)-r\int f\,d\omega_n
\quad(f\in V).
\]
Set \(\eta_*=r\omega_n+\lambda_*\). Then
\[
\boxed{
r\omega_n\le\eta_*\le(r+M_*)\omega_n,\qquad
\operatorname{supp}\eta_*\subset\Omega_{g_*},\qquad
\int f\,d\eta_*=b_A(f)\quad(f\in V).
}
\tag{44}
\]
This measure is absolutely continuous, has all-temperature convergence, has no threshold atom, and solves the complete angular modular crossing system with the prescribed canonical vacuum. It belongs to the continuous positive relaxation, not to either discrete class in the problem.

The argument supplies no useful lower bound for \(g_*\), no upper bound uniform in \(A\) for \(M_*\), and no control of the gap loss relative to \(a\). The construction may lose almost the entire useful gap. Its new content is the positive canonical density with a two-sided reserve, together with the original-gap result (4), rather than an improved gap range.

## The remaining scalar step

At the original gap, scalar-blind angular capacity is now proved with a reserve. The full canonical signed solution has a bounded scalar defect in \([0,g)\), and every normalized nearly nonnegative obstruction carries the fixed negative scalar budget (27). Removing that defect while keeping a gap close to \(g\) is the remaining positive initialization problem.

The compactness argument can remove it after an uncontrolled gap decrease. Neither the existence of that smaller gap nor the bounded scalar representation establishes a proportional-gap canonical initialization or an integer spectrum.
