# A canonical family with a quadratic source cost

There are actual discrete, nonintegral canonical spectra for which the source quantities in [source-range collapse](source-range-collapse.md) can be estimated, rather than merely assumed finite. At each sufficiently large fixed charge in the established construction regime, one can construct such a family \(\nu_\varepsilon\) with the same gap lower bound and with

$$
\boxed{\qquad
\beta_\varepsilon\asymp_A\varepsilon^2,\qquad
B_{2,\varepsilon}T_{2,\varepsilon}(r_\varepsilon)
\asymp_A\varepsilon^4,\qquad
T_{3,\varepsilon}(r_\varepsilon)=O_A(\varepsilon^4).
\qquad}
\tag{1}
$$

The permitted radius satisfies \(r_\varepsilon=O_A(\varepsilon^2)\), and the remaining curvature factor is bounded as \(\varepsilon\downarrow0\). The actual source-range homotopy therefore integerizes these inputs. Its bound for every actual finite angular correction cost is \(O_A(\varepsilon^4)\).

The input is the equal mixture of two exact canonical integer deformations of one framed integer spectrum. Their common origin supplies a finite quadratic coupling cost. Sorting that coupling gives an estimate for the input's actual ordered unit cells, without assuming that the original labels remain ordered. A physical concavity test proves that the centroid discrepancy is nonzero and that the quadratic order in (1) is sharp.

The framed reference is also constructed. A prescribed integer packet can be planted in the accepted tail moment design while leaving its matched moments unchanged. A sub-Cardy packet supplies a full physical derivative frame in the sufficiently high tail. This uses an existing successful canonical initialization; it is not a new initialization at an arbitrary larger gap.

All constants in this note are finite at fixed charge. No estimate here transfers an arbitrary near-optimal real spectrum, and no new lower bound on the sharp gap slope follows. The new conclusion is a verified canonical family with quantitative actual \(\beta\), \(B_2T_2\), and \(T_3\), including a genuinely nonzero rounding source.

The [entry](../ENTRY.md) was reread in full. The accepted interfaces used below are the [integer tail and its polynomial reserve](coupled-integer-tail.md), the [discrete source-frame theorem](source-frame.md), the curvature envelope in [weighted collapse](weighted-cell-collapse.md), and the actual observed norms and Peano quantities in [source-range collapse](source-range-collapse.md). The `polar_lift` helper developed the quantitative deformation, sorting, and nonzero-source argument.

## Planting a reference frame

### A prescribed packet in one design cell

Let \(\Lambda\) be a real functional on the polynomials used in one accepted tail design cell \(I\). Its mass is an integer \(M>0\), and its reserve satisfies

$$
\Lambda(p)\ge \mathfrak b\,\operatorname{Var}_I p
\quad\text{for every polynomial }p\ge0\text{ on }I.
\tag{2}
$$

Here the polynomial coordinate can be the construction's \(u=\sqrt{E-|J|}\). Let

$$
P=\sum_{\ell=1}^{m}\delta_{z_\ell},
\qquad z_\ell\in\operatorname{int}I,
\tag{3}
$$

be any prescribed integer packet, repetitions allowed. Suppose

$$
0\le m<M,\qquad \mathfrak b-m>\frac12.
\tag{4}
$$

Then \(\Lambda-P\) still satisfies the accepted unit-weight design criterion and has integer mass \(M-m\).

Indeed, for \(p\ge0\), write \(a_p=\min_I p\). Applying (2) to \(p-a_p\) gives

$$
\begin{aligned}
(\Lambda-P)(p)
&\ge (M-m)a_p
  +(\mathfrak b-m)\operatorname{Var}_I p\\
&\ge(\mathfrak b-m)\operatorname{Var}_I p.
\end{aligned}
\tag{5}
$$

The residual design therefore consists of \(M-m\) unit nodes. Adding (3) gives a representation of the original functional by exactly \(M\) unit nodes, with every prescribed node present.

This changes neither the matched moments nor the total number of unit atoms in the cell. The accepted tail error estimates use those moments, the same support cell, and the same mass bound. Consequently the packet can be planted during the existing canonical integer-tail construction. The prescribed points have positive inset, and the residual design has the accepted positive inset as well.

### Paying for a full frame

Fix the charge \(A\), a weight parameter \(0<\theta<1\), and the anisotropic physical Hilbert space with weight

$$
W_J(E)=(1+E)^s
\exp\!\left[
2\pi\theta\sqrt A
\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)
\right].
\tag{6}
$$

Write \(S_J(E)=\sqrt{E+J}+\sqrt{E-J}\). The accepted tail reserve, at fixed charge and uniformly in the row, has the form

$$
\mathfrak b_I\ge
c_A(1+L)^{-d}
\exp\!\left[2\pi\sqrt A\,\inf_{E\in I}S_J(E)\right]
\tag{7}
$$

for all sufficiently high design cells of bounded energy length, with \(L\) their left energy scale. The constant and the polynomial loss may depend on the fixed charge and initialization. Equation (7) is the raw reserve corresponding to the accepted Cardy cell mass and polynomial normalized reserve.

Choose

$$
0<u<\pi\sqrt2(1-\theta).
\tag{8}
$$

Beyond a sufficiently large shaped cutoff, partition the exterior rows into microcells of length comparable to

$$
h=e^{-u\sqrt{AL}}.
\tag{9}
$$

They may be fitted to the design-cell boundaries. Changing the lengths by fixed factors and placing the cluster points in the upper half retains the hypotheses of the accepted discrete observation theorem. Fix the finite number \(n\) of separated clusters required there.

In every cluster of a microcell \(I'\), plant

$$
m_{I',k}
=\left\lceil\frac{W_{I'}}{n c_n^2h^2}\right\rceil,
\qquad
W_{I'}=\int_{I'}W_J(E)\,dE,
\tag{10}
$$

unit copies at an interior point of that cluster. Here \(c_n>0\) is chosen sufficiently small that \(c_nh\) is at most one eighth of the point's distance to the gap and spin boundaries, and at most \(1/8\). Give the copies equal movement scales satisfying

$$
\sum_{\text{copies in cluster}}s_i^2
=\frac{W_{I'}}n.
\tag{11}
$$

By (10), each \(s_i\le c_nh\). All unused unit atoms receive scale zero.

The planted mass in one original design cell is bounded, up to fixed-charge polynomial factors, by

$$
\exp\!\left[
2\pi\theta\sqrt A\,\sup_{E\in I}S_J(E)
+2u\sqrt{AL}
\right]
+\exp[u\sqrt{AL}].
\tag{12}
$$

The second term counts the ceiling losses. Since \(S_J(E)\ge\sqrt{2E}\), (8) makes the ratio of (12) to (7) tend to zero as \(L\to\infty\), uniformly in \(|J|\le L+O(1)\). The bounded-cell oscillation of \(S_J\) contributes only a fixed-charge factor. Thus, beyond one finite cutoff, the packet mass is less than \(\mathfrak b_I/2\) in every cell, and (4) holds.

Apply the packet lemma in each such cell. The accepted discrete source-frame theorem applied to the literal planted nodes and the weights (11) gives an actual canonical integer endpoint \(Q_0\) whose selected movement operator has

$$
\|f\|_{\mathcal H}^2
\le K\sum_i s_i^2|f'(x_i,J_i)|^2,
\qquad
\sum_i s_i^2|f'(x_i,J_i)|^2
\le U\|f\|_{\mathcal H}^2
\tag{13}
$$

for finite \(K,U\). Here and below, every multiplicity is expanded into unit copies. The scales can be chosen to satisfy

$$
0\le s_i\le\frac18
\min\{1,x_i-g,x_i-|J_i|\}.
\tag{14}
$$

One can reserve an additional pilot unit at a scalar energy \(x>g\), and put the entire frame beyond a larger cutoff. Planting that extra unit costs only one unit of (4). Its level is isolated because \(Q_0\) is locally finite. Any other copies at that level remain fixed. The gap atom, if prescribed by the canonical initialization, is fixed as well.

This proves existence of a suitable reference at every sufficiently large charge where the accepted initialization succeeds. The cutoff needed to pay for the packet can depend on the charge. In particular, (13) is a finite-constant statement and does not assert a new uniform exponent for \(K\).

## An exact canonical deformation

Let

$$
A_0u(f)=\sum_i s_i u_i f'(x_i,J_i)
\tag{15}
$$

be the selected reserve operator. Equation (13) gives a right inverse \(R_0\) with \(\|R_0\|\le\sqrt K\). The pilot is excluded from this reserve.

Fix a small interval \(|t|\le\varepsilon_0\) around the pilot. It is disjoint from every other distinct level below the reserve cutoff and stays strictly above the gap and spin boundaries. Let

$$
D=\sup_{|t|\le\varepsilon_0}\|e_1(x+t,J_0)\|_{\mathcal H},
\qquad
s_*=\sup_i s_i.
\tag{16}
$$

Choose finite constants \(L_2,L_3\) bounding the second and third derivative evaluation norms on all permitted cell and node motions. The accepted decaying envelopes supply such constants above \(g\).

Move the pilot from \(x\) to \(x+t\), and move the reserve unit atoms from \(x_i\) to \(x_i+s_i u_i\). Relative to \(Q_0\), the complete physical crossing source is

$$
F(t,u)=b_t+A_0u+N(u),
\qquad
b_t=\delta_{(x+t,J_0)}-\delta_{(x,J_0)}.
\tag{17}
$$

The actual thermal sums defining this source converge. The Hilbert bounds are

$$
\|b_t\|_{\mathcal H^*}\le D|t|,
\qquad
\|N(u)\|_{\mathcal H^*}
\le\frac{L_2s_*^2}{2}\|u\|_2^2,
\tag{18}
$$

and, on the radius-\(r_0\) ball,

$$
\|N(u)-N(v)\|_{\mathcal H^*}
\le L_2s_*^2r_0\|u-v\|_2.
\tag{19}
$$

For \(0<\varepsilon\le\varepsilon_0\), put

$$
r_0=2\varepsilon\sqrt K D.
\tag{20}
$$

Suppose

$$
r_0\le1,
\qquad
\eta_0:=2\varepsilon K L_2s_*^2D<\frac12.
\tag{21}
$$

Then

$$
u\longmapsto-R_0b_t-R_0N(u)
\tag{22}
$$

is a contraction of that ball into itself for every \(|t|\le\varepsilon\). Its fixed point defines an exact canonical integer spectrum \(Q(t)\), with

$$
\|u(t)\|_2\le r_0.
\tag{23}
$$

One may also use the radius \(2|t|\sqrt K D\) for the individual value of \(t\).

All movement scales satisfy (14), and take

$$
\varepsilon_0\le
\frac18\min\{1,x-g,x-|J_0|\}.
\tag{24}
$$

The spectra remain positive, uncensored, locally finite, and thermally convergent at every positive temperature. The entire physical crossing source vanishes by (22), so the vacuum remains the original unit canonical vacuum. The fixed gap atom preserves exact attainment of \(g\) whenever the reference has that atom.

## An actual nonintegral canonical input

Define

$$
\nu_\varepsilon
=\frac12Q(\varepsilon)+\frac12Q(-\varepsilon).
\tag{25}
$$

This is a positive, discrete, exactly canonical measure with the same gap lower bound. Its two pilot levels \(x-\varepsilon\) and \(x+\varepsilon\) have multiplicity \(1/2\), since the reserve starts higher and the other nearby levels are frozen. Thus the input is genuinely nonintegral.

The common unit labels of \(Q_0\), \(Q(\varepsilon)\), and \(Q(-\varepsilon)\) give a quadratic coupling bound

$$
\frac12\sum_i
\left(
|x_i^+-x_i|^2+|x_i^--x_i|^2
\right)
\le M_\varepsilon,
\qquad
M_\varepsilon
:=
\varepsilon^2+s_*^2r_0^2
=C_A\varepsilon^2,
\tag{26}
$$

where

$$
C_A=1+4Ks_*^2D^2.
\tag{27}
$$

The index in (26) includes the pilot and all frozen atoms. Every term is an actual squared displacement, and the infinite sum is finite.

### Sorting gives the actual unit-cell estimate

In each spin row, sort the unit atoms of \(2\nu_\varepsilon=Q(\varepsilon)+Q(-\varepsilon)\), counting repetitions. Consecutive pairs form the actual ordered unit cells of \(\nu_\varepsilon\). Sort the reference unit atoms as \(x_1\le x_2\le\cdots\); those of \(2Q_0\) are the consecutive pairs \((x_i,x_i)\).

Uncrossing two label pairings decreases their total squared cost. Applying this to finite prefixes and then taking increasing limits gives

$$
\frac12\sum_k|z_k-y_k|^2
\le
\frac12\sum_i
\left(
|x_i^+-x_i|^2+|x_i^--x_i|^2
\right).
\tag{28}
$$

Here \(z_k,y_k\) are the two sorted sequences. The same argument applies on a row of infinite mass: every fixed finite prefix can be uncrossed first, the supplied coupling has finite total cost, and the prefix costs increase to the left side. Summing the nonnegative row costs is then legitimate.

Let the actual \(i\)-th unit cell have mean \(m_i\), variance \(V_i\), and hull \([\ell_i,r_i]\). The contribution of its sorted pair to (28) is exactly

$$
\int(E-x_i)^2\,d\mu_i(E)
=V_i+(m_i-x_i)^2.
\tag{29}
$$

Consequently,

$$
\boxed{\qquad
V:=\sum_iV_i,
\qquad
d^2:=\sum_i(m_i-x_i)^2,
\qquad
V+d^2\le M_\varepsilon.
\qquad}
\tag{30}
$$

This estimate refers to the actual ordered unit cells, not to the original branch labels. Crossings, coincident multiplicities, and different orderings in the two branches do not change it.

### The inherited scales remain safe

For a fixed row let \(b_J=\max\{g,|J|\}\) and

$$
\sigma_J(E)=\frac18\min\{1,E-b_J\}.
\tag{31}
$$

Each labeled point in either branch lies between \(x_i-\sigma_J(x_i)\) and \(x_i+\sigma_J(x_i)\), by (14), (21), and (24). Both endpoint maps are increasing. Sorting either branch and then taking their equal mixture therefore preserves the same quantile bounds. In particular, the whole actual unit-cell hull satisfies

$$
[\ell_i,r_i]\subset
[x_i-\sigma_{J_i}(x_i),\,x_i+\sigma_{J_i}(x_i)].
\tag{32}
$$

This statement also holds when reference copies coincide. Assign the reference scale \(s_i\) to the corresponding ordered centroid index. Since the left margin in (32) is at least \(7/8\) of the reference boundary margin,

$$
s_i\le\frac14
\min\{1,\ell_i-g,\ell_i-|J_i|\}.
\tag{33}
$$

Thus these are permitted scales for the actual input's collapse. No atom-matching hypothesis or scale reduction is hidden in the assignment.

## Quantitative actual source cost

The centroid operator \(A_c\) of the actual input differs from the reference operator by

$$
\|A_c-A_0\|
\le
L_2\left(\sum_i s_i^2(m_i-x_i)^2\right)^{1/2}
\le L_2s_*\sqrt{M_\varepsilon}.
\tag{34}
$$

Put

$$
\zeta_\varepsilon
=\sqrt K\,L_2s_*\sqrt{M_\varepsilon}.
\tag{35}
$$

If \(\zeta_\varepsilon<1\), the actual centroid frame constant obeys

$$
K_c\le\frac K{(1-\zeta_\varepsilon)^2}.
\tag{36}
$$

The upper observation operator remains bounded as well. Taylor's formula on the actual cells gives

$$
\|Q_c-\nu_\varepsilon\|_{\mathcal H^*}
\le\frac{L_2}{2}V.
\tag{37}
$$

Combining (30), (36), and (37), the actual observed-dual cost is

$$
\boxed{\qquad
\beta_\varepsilon
\le\frac{\sqrt{K_c}L_2}{2}V
\le
\frac{\sqrt K L_2C_A}{2(1-\zeta_\varepsilon)}
\varepsilon^2.
\qquad}
\tag{38}
$$

This is the cost for the actual centroid Gram in every finite physical family. It is not an inverse of an expected Gram matrix.

Use the translation-covering envelopes and actual Peano densities from source-range collapse. Since \(\int P_i=V_i/2\), the corresponding quantities satisfy

$$
B_2\le\frac{L_2}{2}V,\qquad
B_{3,i}\le\frac{L_3}{2}V_i.
\tag{39}
$$

The actual frame comparison gives

$$
\begin{aligned}
B_2T_2(r)
&\le K_cB_2^2
\le\frac{K_cL_2^2C_A^2}{4}\varepsilon^4,\\
\sqrt{T_3(r)}
&\le \sqrt{K_c}
\left(\sum_i s_i^2B_{3,i}^2\right)^{1/2}
\le\frac{\sqrt{K_c}s_*L_3C_A}{2}\varepsilon^2,\\
\kappa(r)&\le\sqrt{K_c}s_*^2L_2.
\end{aligned}
\tag{40}
$$

These bounds hold uniformly for every permitted \(r\le1\). They control the actual shifted curvature evaluations; the global constants \(L_k\) include those shifts.

For \(\zeta_\varepsilon\le1/2\), choose

$$
r_\varepsilon=2\sqrt K L_2M_\varepsilon.
\tag{41}
$$

Then \(2\sqrt{B_2T_2(r_\varepsilon)}\le r_\varepsilon\), and

$$
\sqrt{T_3(r_\varepsilon)}
+\kappa(r_\varepsilon)r_\varepsilon
\le
M_\varepsilon
\left(
\sqrt K\,s_*L_3+4Ks_*^2L_2^2
\right).
\tag{42}
$$

For all sufficiently small positive \(\varepsilon\), (21), \(\zeta_\varepsilon\le1/2\), \(r_\varepsilon\le1\), and the strict bound \(1/2\) in (42) hold simultaneously. They are explicit inequalities in the fixed reference constants.

The source-range theorem now gives an absolutely continuous exact canonical collapse of the actual cells to an integer endpoint. Its movement norm is \(O_A(\varepsilon^2)\), and its time-parametrized actual finite correction cost obeys

$$
16B_2T_2(r_\varepsilon)
\le4K_cL_2^2C_A^2\varepsilon^4.
\tag{43}
$$

Equation (43) holds for every finite radial and angular feature family, including the actual Schur innovation cost after eliminating any previous finite block.

## A nonzero source and the sharp perturbation order

Take the fixed charge large enough that \(g>5/(4\pi)\). The physical first radial test

$$
f_0(E)=(1-4\pi E)e^{-2\pi E}
\tag{44}
$$

has

$$
f_0''(E)=4\pi^2(5-4\pi E)e^{-2\pi E}<0
\quad(E\ge g).
\tag{45}
$$

Every actual cell therefore contributes nonnegatively to \(b_\varepsilon(f_0)=(Q_c-\nu_\varepsilon)(f_0)\).

Let \(m\ge1\) be the reference multiplicity at the isolated pilot level \(x\). Below the reserve, the input replaces one of its unit copies by

$$
\frac12\delta_{x-\varepsilon}
+\frac12\delta_{x+\varepsilon}.
\tag{46}
$$

All preceding multiplicities are integral. If \(m=1\), these two half atoms form one unit cell of variance \(\varepsilon^2\). If \(m\ge2\), they form the two nontrivial boundary cells around the \(m-1\) remaining copies at \(x\); their total variance is \(\varepsilon^2/2\). Hence, in either case,

$$
b_\varepsilon(f_0)
\ge
\frac{\varepsilon^2}{4}
\inf_{|t|\le\varepsilon}|f_0''(x+t)|
>0.
\tag{47}
$$

The observation norm of this fixed test is uniformly bounded as \(\varepsilon\downarrow0\), by (34) and the bounded upper operator at the reference. The dual definition thus gives

$$
c_A'\varepsilon^2
\le\beta_\varepsilon
\le C_A'\varepsilon^2
\tag{48}
$$

for positive fixed-charge constants and all sufficiently small \(\varepsilon\).

The positive envelope \(\ell_2\) is bounded below on the compact pilot interval. The same pilot cells, together with (39), imply \(B_2\asymp_A\varepsilon^2\). Finally,

$$
\beta_\varepsilon^2
\le B_2T_2(0)
\le B_2T_2(r_\varepsilon)
\tag{49}
$$

and (40) show

$$
T_2(r_\varepsilon)\asymp_A\varepsilon^2,
\qquad
B_2T_2(r_\varepsilon)\asymp_A\varepsilon^4.
\tag{50}
$$

This proves (1), with an upper bound \(T_3(r_\varepsilon)=O_A(\varepsilon^4)\); no lower bound for \(T_3\) is required.

## Scope of the canonical correlation

Exact canonicality has a concrete role here. Both branches solve the same full canonical equations before the mixture is formed. Their common integer reference gives the finite actual transport cost (26), which forces the global ordered-cell variance estimate (30). The source is nonzero, but it lies in a quantitatively controlled neighborhood of an actual framed integer spectrum.

For an arbitrary real canonical input, no nearby integer reference with a small quadratic coupling has been established. The reference tail packet also relies on an already successful initialization and cannot be inserted into a preselected discrete input by merely adding mass. Thus this construction does not supply the missing near-optimal input estimate.

The result separates two questions. The actual source-range conditions are achievable by genuinely nonintegral canonical spectra, and their predicted perturbation orders are correct. Extending that control from this constructed neighborhood to arbitrary real spectra with a near-optimal proportional gap remains necessary for a full integral slope transfer.
