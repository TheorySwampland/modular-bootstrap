# Capacity of the actual input centroid

Canonical positivity and modularity do not force an exponentially fine mesh of distinct unit-cell centroids. The accepted construction has canonical endpoints with only polynomially many distinct energies in each unit energy band. A genuinely nonintegral canonical mixture preserves this sparsity and has a nonzero actual centroid defect.

This excludes one proposed route to input capacity. It does not exclude a weighted derivative frame: large multiplicities can compensate for coarse spacing. A sufficient replacement criterion below uses actual finite polynomial moment matrices, together with an all-angular analytic estimate whose radius improves in the interior of the physical cone. The missing statement is a quantitative lower bound for these actual moment matrices in an arbitrary input.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the compact selector in [the construction](../input/paper/sections/04-construction.tex), its [unit-weight moment lemma](../input/paper/appendices/C-integer-moments.tex), the schedule and reserves in [quantitative lower bound](quantitative-lower.md), and the differentiated reproducer in [source frame](source-frame.md). The `polar_lift` helper supplied the sparse-selector argument and canonical nonintegral example. No old estimate is rechecked.

## A sparse unit-weight selector

Let \(M\) be a positive integer, \(0<h<1\), and \(k\ge1\). Suppose the sorted feasible set

$$
\mathcal X=
\left\{
h\le s_1\le\cdots\le s_M\le1:
\sum_{\ell=1}^M s_\ell^r=c_r,\quad 1\le r\le k
\right\}
\tag{1}
$$

is nonempty. It is compact, so its lexicographic minimum exists.

**Lemma.** The lexicographic minimum has at most \(k\) distinct values in \((h,1)\), and at most \(k+2\) distinct values altogether.

Suppose instead that it has distinct interior values
\(x_0<x_1<\cdots<x_k\). Select one copy of each. Prescribe
\(x_0\mapsto x_0-\varepsilon\), and vary the other selected copies to keep the \(k\) moments fixed. Their Jacobian is

$$
\left(r x_j^{\,r-1}\right)_{1\le r,j\le k},
\tag{2}
$$

whose determinant is a nonzero multiple of the Vandermonde determinant of \(x_1,\ldots,x_k\). The implicit function theorem supplies the compensating variations for all sufficiently small \(\varepsilon>0\).

All varied nodes remain interior and in disjoint neighborhoods of their original distinct values. After sorting, every coordinate below \(x_0\) is unchanged, and the first altered coordinate decreases. This contradicts lexicographic minimality. Repeated copies cause no difficulty: only one copy at each selected value is moved.

This concerns the number of distinct nodes, not total multiplicity. In fact, when the moment functional is strictly positive on nonzero nonnegative polynomials through degree \(k\), every representing measure has more than \(k/2\) distinct nodes. Otherwise the square of the polynomial vanishing at all its nodes has degree at most \(k\), giving a contradiction. Thus linear support size is compatible with a large moment reserve.

## An actual canonical example

Choose any successful canonical initialization from the accepted construction, at a sufficiently large charge \(a\), with gap \(g>5/(4\pi)\). Complete it using the compact lexicographic selector in every tail cell. Call the resulting positive integral canonical measure \(Q_1\).

The energy transformation from the selector coordinate is strictly increasing. Every cell therefore has at most \(k+2\) distinct energies, where

$$
V-L\in[1/2,1],
\qquad
k=\left\lceil A_{\rm tail}(a+L)\right\rceil.
\tag{3}
$$

For a fixed row, at most four such cells can contribute atoms to a unit energy band. Hence, above the finite initialization,

$$
\#\bigl(\operatorname{supp}Q_{1,J}\cap[L,L+1]\bigr)
\le C(1+a+L).
\tag{4}
$$

The construction constant \(C\) does not depend on the row or \(L\). The canonical vacuum, gap, local finiteness, and thermal convergence are exactly those of the accepted endpoint.

To obtain a nonintegral input with the same property, modify one sufficiently late cell. Write \(\Lambda\) for its moment functional on the actual compact allowed interval \(X\). Choose the cell late enough that its variation reserve satisfies

$$
\Lambda(p)\ge M\min_Xp+\beta_X\operatorname{Var}_Xp,
\qquad \beta_X>\frac32
\tag{5}
$$

for nonnegative polynomials of degree at most \(k\). Select an interior point \(x\) whose physical energy is absent from \(Q_1\) in this cell. There are only finitely many excluded points.

For the residual functional,

$$
(\Lambda-\operatorname{ev}_x)(p)
\ge
(M-1)\min_Xp+(\beta_X-1)\operatorname{Var}_Xp.
\tag{6}
$$

The unit-weight lemma therefore supplies \(M-1\) residual nodes. Select their compact lexicographic minimum, restore the prescribed copy of \(x\), and continue the canonical construction with lexicographic selectors thereafter. The resulting \(Q_2\) has the same vacuum and gap as \(Q_1\). The exceptional cell has at most \(k+3\) distinct energies; every later cell again satisfies the \(k+2\) bound. The accepted arbitrary-choice provision applies because the complete cell moments and support conditions are preserved.

For any irrational \(t\in(0,1)\), set

$$
\nu=(1-t)Q_1+tQ_2.
\tag{7}
$$

This is an actual positive discrete real canonical measure. At the planted physical point \(x\), its mass is \(tQ_2(\{x\})\), which is irrational because \(Q_1(\{x\})=0\). Thus \(\nu\) is genuinely nonintegral. Its distinct input support in every fixed-row unit band still satisfies (4), with a larger constant.

The actual ordered unit partition consequently has a non-Dirac cell. For the physical first thermal crossing test

$$
f_0(E)=(1-4\pi E)e^{-2\pi E},
\qquad
f_0''(E)=4\pi^2(5-4\pi E)e^{-2\pi E}<0
\quad(E\ge g),
\tag{8}
$$

strict Jensen inequality gives

$$
b_\nu(f_0):=(Q_c-\nu)(f_0)>0.
\tag{9}
$$

Thermal summability justifies summing the nonnegative cell defects. This example has a nonzero actual canonical collapse source; it is not merely an integral input whose source vanishes.

## Counting the actual centroid

Suppose a row contains \(D\) distinct input levels in a band \([L,L+1]\). A Dirac unit cell contributes one of those levels. Every non-Dirac cell whose hull lies inside the band crosses an input gap. Distinct ordered unit cells cannot cross the same open input gap, because their hull interiors are disjoint. There are at most \(D-1\) such internal gaps.

At most two additional non-Dirac cells cross a boundary of the band. Consequently

$$
\#\bigl(\operatorname{supp}Q_{c,J}\cap[L,L+1]\bigr)
\le 2D+2.
\tag{10}
$$

This also covers the empty-band case and coincident centroids. Applying (4) to (7), some open subinterval of every sufficiently high unit band has no centroid and length at least

$$
\frac{c}{1+a+L}.
\tag{11}
$$

For each fixed \(a\), this contradicts every proposed eventual upper bound \(C_a e^{-u\sqrt L}\), \(u>0\), on distinct-centroid holes. In particular, a universal exponential mesh cannot be deduced from the Cardy growth of total multiplicity.

The example does not supply a physical test invisible to the entire weighted observation operator. Equation (11) alone gives no failure of a global derivative frame and no obstruction to integrality transfer.

## What a hole contributes to the actual source

There is a useful exact distinction between the existence of a hole and its Peano cost. Let \((u,v)\) be an input spectral gap in one row, and put

$$
r=\{\nu_J((-\infty,u])\}\in[0,1).
\tag{12}
$$

If \(r=0\), no unit cell crosses that gap. If \(r>0\), exactly one cell crosses it. Its left and right masses are \(r\) and \(1-r\); write their conditional means as \(a_-\le u\) and \(a_+\ge v\). Its mean is \(m=ra_-+(1-r)a_+\). On \((u,v)\), its Peano density is

$$
P(x)=
\min\{r(x-a_-),(1-r)(a_+-x)\}
\ge
\min\{r(x-u),(1-r)(v-x)\}.
\tag{13}
$$

Integrating the triangular lower bound gives

$$
\int_u^vP(x)\,dx
\ge\frac12r(1-r)(v-u)^2.
\tag{14}
$$

Thus polynomial holes need not have polynomial source cost: the fractional cumulative mass may be very close to an integer. Neither (11) nor Cardy total multiplicity controls that fraction. Any argument exploiting the hole must retain the actual factor \(r(1-r)\).

## An interior analytic radius for every angular order

Retain the full physical trace norm from [source frame](source-frame.md):

$$
\mathcal B(f)=
\sum_J\int_{|J|}^\infty
W_J(E)|\partial_Ef(E,J)|^2\,dE,
\qquad
W_J(E)=(1+E)^s e^{2\pi\theta\sqrt a\,S_J(E)},
\quad s>6.
\tag{15}
$$

Write \(g_J=\partial_Ef(\cdot,J)\). The differentiated reproducer gives a holomorphic disk of radius \(R<\theta^2a/4\) about every physical point. There is a larger disk in the interior.

Let \(\rho=E'-|J'|>0\), and suppose \(R\le\rho/2\). For \(|\delta|\le R\),

$$
\left|\operatorname{Im}\sqrt{E'\pm J'+\delta}\right|
\le\frac{R}{\sqrt{2\rho}}.
\tag{16}
$$

Indeed, the real part of either square root is at least \(\sqrt{\rho/2}\), and twice its real part times its imaginary part equals \(\operatorname{Im}\delta\).

Substituting (16) into the same differentiated cosine kernel replaces its exponential factor \(e^{2\pi\sqrt R\,S_J(t)}\) by
\(e^{2\pi R S_J(t)/\sqrt{2\rho}}\). Cauchy--Schwarz against (15) is therefore valid whenever

$$
R\le\frac{\rho}{2},
\qquad
R<\theta\sqrt{\frac{a\rho}{2}}.
\tag{17}
$$

For a fixed \(0<\xi<1\), take

$$
R_{\rm int}
=\xi\min\left\{\frac{\rho}{2},
\theta\sqrt{\frac{a\rho}{2}}\right\}.
\tag{18}
$$

The remaining kernel weight has exponential margin at least
\((1-\xi)2\pi\theta\sqrt a\,S_J(t)\). The corresponding evaluation constant \(C_{\theta,\xi,s}\) is uniform in the center and bounded for \(a\ge1\). Thus, for every finite physical test, including all angular derivatives,

$$
\sup_{|\delta|\le R_{\rm int}}
|g_{J'}(E'+\delta)|
\le C_{\theta,\xi,s}\sqrt{\mathcal B(f)},
\qquad
|g_{J'}^{(n)}(E')|
\le n! C_{\theta,\xi,s}R_{\rm int}^{-n}
\sqrt{\mathcal B(f)}.
\tag{19}
$$

A slightly smaller closed disk can be used throughout. The global disk remains available near an edge. Far inside the cone, (18) has scale \(\sqrt{a(E'-|J'|)}\), rather than the global scale \(a\).

## A precise residual moment criterion

The following sufficient criterion uses actual centroid data and does not require an exponential mesh. Let \(\mathcal D\) be an observation region for which the accepted continuous estimate is

$$
\mathcal B(f)
\le K_{\rm tail}
\sum_J\int_{\mathcal D_J}W_J(E)|g_J(E)|^2\,dE.
\tag{20}
$$

Partition \(\mathcal D\) into bounded row intervals \(I\), assigning each centroid at a boundary to one interval. Let \(d_I\) be the interval length, \(z_I\) its center, and choose a valid global or interior holomorphic radius \(R_I>d_I/2\). Put \(q_I=d_I/(2R_I)<1\).

Suppose that for each interval there is an integer \(n_I\ge0\) such that the actual finite moment matrices satisfy

$$
\int_I W_J(E)|p(E)|^2\,dE
\le K_0\sum_{m_i\in I}s_i^2|p(m_i)|^2
\qquad(\deg p\le n_I),
\tag{21}
$$

with one finite \(K_0\). Here \(m_i\) and \(s_i\) are the actual unit-cell means and chosen safe movement scales. Repeated centroids are counted with their actual aggregate squared scale.

Let \(C_I\sqrt{\mathcal B(f)}\) bound \(g_J\) on the selected disk, and define

$$
e_I=\frac{C_Iq_I^{\,n_I+1}}{1-q_I},
\qquad
w_I=\int_IW_J(E)\,dE,
\qquad
S_I=\sum_{m_i\in I}s_i^2,
\tag{22}
$$

$$
\varepsilon=
\sum_I(4K_0S_I+2w_I)e_I^2.
\tag{23}
$$

If

$$
K_{\rm tail}\varepsilon<1,
\tag{24}
$$

then the actual full physical derivative frame obeys

$$
\boxed{\quad
\mathcal B(f)
\le
\frac{4K_{\rm tail}K_0}
{1-K_{\rm tail}\varepsilon}
\sum_i s_i^2|\partial_Ef(m_i,J_i)|^2.
\quad}
\tag{25}
$$

To prove this, truncate the Taylor series of \(g_J\) at \(z_I\) after degree \(n_I\), obtaining \(p_I\). Cauchy's estimate gives
\(\sup_I|g_J-p_I|\le e_I\sqrt{\mathcal B(f)}\). Apply \(|u+v|^2\le2|u|^2+2|v|^2\), then (21), then the same inequality at the actual centroids:

$$
\int_IW_J|g_J|^2
\le
4K_0\sum_{m_i\in I}s_i^2|g_J(m_i)|^2
+(4K_0S_I+2w_I)e_I^2\mathcal B(f).
\tag{26}
$$

Sum (26), use (20), and absorb the last term using (24). This proves every finite angular order simultaneously and then passes to the trace completion.

Condition (21) is a concrete finite matrix inequality in each interval. Condition (23) retains the actual scale mass and analytic error. A larger interior radius lowers the required local moment degree. Neither condition follows from a count of total multiplicity alone.

For a universal integrality argument, one must now prove (21)--(24), or the weaker actual-source cost conditions of [source-range collapse](source-range-collapse.md), for the input at hand with useful charge-dependent constants. A frame bound by itself still leaves the nonlinear correction budget and the actual Peano source to control. The sparse canonical example rules out deriving that missing input statement solely from exponentially fine distinct-centroid spacing.
