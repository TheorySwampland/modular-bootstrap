# Actual-input variance transport

Every positive discrete real canonical input at fixed \(a\ge4\) and positive shifted gap admits an integral preprocessing with arbitrarily small gap loss that exactly preserves the first two energy moments in each chosen row block. It uses the input's actual ordered unit cells and their lost variance; it needs no derivative frame, fine mesh, local moment interior, or added reference spectrum. Purity, local finiteness, and every thermal sum are preserved.

The remaining crossing source has an exact third-order Peano representation. This is genuine finite moment capacity, but not exact modular integerization. In fact, as the allowed downward movement tends to zero, this construction converges on every finite physical test to ordinary centroid rounding. Restoring a block's variance at very high energy does not cancel its low-energy modular defect.

There is also an actual canonical obstruction to universal exact matching through degree three. A block with an integer total mass and a fractional outlier has more skewness than any equal-weight sample of that size, even if replacement energies may lie anywhere on the real line. The defect has an explicit sharp lower bound independent of a support-enlargement prescription.

The [entry](../ENTRY.md) was reread in full. The inputs are the actual unit cells and Peano identity in [weighted collapse](weighted-cell-collapse.md), the arbitrary-input fixed-row Cardy estimate in [physical innovation, equations (43)--(45)](physical-innovation.md), and the prescribed first-level multiplicities in [the accepted setup](../input/paper/sections/02-setup.tex). The `polar_lift` helper developed the skewness obstruction and checked the block transport formulas. No previous proof or numerical check is repeated.

## A block needs only its actual variance

Fix one spin row and \(N\ge2\) consecutive ordered unit cells \(\mu_1,\ldots,\mu_N\). Let their means be \(m_1\le\cdots\le m_N\), their combined hull be \([L,H]\), and set

$$
D=H-L,\qquad
\bar m=\frac1N\sum_{i=1}^Nm_i,\qquad
V=\sum_{i=1}^N\int(E-m_i)^2\,d\mu_i(E),\qquad
A=m_N-\bar m\ge0.
\tag{1}
$$

Define

$$
h=
\frac{\sqrt{A^2+(N-1)V/N}-A}{N-1},
\qquad
y_i=m_i-h\quad(i<N),
\qquad
y_N=m_N+(N-1)h.
\tag{2}
$$

When \(V=0\), take \(h=0\). The \(y_i\) remain ordered. Their unit-weight measure \(Q_B=\sum_i\delta_{y_i}\) satisfies

$$
\int E^r\,dQ_B(E)
=\sum_i\int E^r\,d\mu_i(E),
\qquad r=0,1,2.
\tag{3}
$$

Mass and first moment are immediate. For the second moment,

$$
\sum_i(y_i^2-m_i^2)
=2NAh+N(N-1)h^2=V.
\tag{4}
$$

Thus the correction restores exactly the variance removed by centroid rounding. Its squared displacement and its downward movement obey

$$
\sum_i(y_i-m_i)^2
=N(N-1)h^2\le V,
\qquad
h\le\sqrt{\frac{V}{N(N-1)}}.
\tag{5}
$$

If \([\ell_i,r_i]\) are the individual cell hulls, their interiors are disjoint. Shared atomic endpoints do not change

$$
\sum_i(r_i-\ell_i)\le D,
\qquad
V\le\frac14\sum_i(r_i-\ell_i)^2\le\frac{D^2}{4}.
\tag{6}
$$

The first variance inequality is the elementary variance bound for a probability measure on an interval. Consequently

$$
\boxed{\quad
h\le\frac{D}{2\sqrt{N(N-1)}},
\qquad
(N-1)h\le\sqrt V\le\frac D2.
\quad}
\tag{7}
$$

Only one node moves upward by a possibly substantial distance. Every other node moves downward by the same small amount. This asymmetry will preserve the thermal count bound.

## Preprocessing the entire canonical input

**Theorem.** Let \(\nu\) be a positive discrete real canonical input at fixed \(a\ge4\), with integer spins, shifted gap \(g>0\), purity, and every positive-temperature sum finite. For every \(0<\varepsilon<g/2\), there is a positive integral measure \(Q^{(2)}_\varepsilon\) such that:

* Its spins remain integers and its support satisfies \(E\ge|J|\) and \(E\ge g-\varepsilon\).
* Its spectrum is locally finite and all positive-temperature sums converge.
* It is obtained by the explicit rule (2) on consecutive finite row blocks, with moments \(0,1,2\) preserved in each block; any frozen threshold cells are already unit atoms.
* Every output node is at least its original centroid minus \(\varepsilon\). In particular, for every row,

$$
Q^{(2)}_{\varepsilon,J}(( -\infty,E])
\le Q_{c,J}(( -\infty,E+\varepsilon])
\le \nu_J(( -\infty,E+\varepsilon])+1.
\tag{8}
$$

The theorem does not assert modular invariance of \(Q^{(2)}_\varepsilon\).

To construct the blocks, use the accepted fixed-row Cardy consequence

$$
\frac{\nu_J([L_0,H])}{H}\longrightarrow\infty
\qquad(H\longrightarrow\infty)
\tag{9}
$$

for every fixed row \(J\), input, and finite \(L_0\). Its thresholds need not be uniform in spin or charge. Equation (9) follows, for example, from the proportional-window count asymptotic in physical-innovation equation (45).

First freeze all whole unit cells at the spin threshold \(E=|J|\). There are only finitely many. Every remaining first centroid \(m_1\) is strictly above that threshold, even if its cell contains a fractional residual mass at the threshold.

Extend the next block until \(N\ge2\) and

$$
\frac{D}{2\sqrt{N(N-1)}}
\le\min\left\{\varepsilon,\frac{m_1-|J|}{2}\right\}.
\tag{10}
$$

Such an endpoint exists. If \(H_N\) is the last support energy of \(N\) consecutive cells, then \(H_N\to\infty\); the preceding cells already include the input below \(H_N/2\), apart from a fixed prefix. Equation (9) therefore gives \(N/H_N\to\infty\), including when an endpoint atom is split between blocks. Apply (2), and repeat on the remaining cells. Each selected block is finite, and the consecutive blocks exhaust the row.

For \(i<N\), (10) gives \(y_i\ge m_1-h>|J|\), while the last node moves upward. The gap loss is at most \(\varepsilon\). Keeping the original node labels proves the first inequality in (8), regardless of how different blocks interlace after movement. The second is the accepted centroid count bound.

Summing (8) over the finitely many rows that can lie below an energy cutoff proves local finiteness. Integrating against a Boltzmann factor proves all-temperature convergence. Equivalently, every label satisfies \(y_i\ge m_i-\varepsilon\), so

$$
Q^{(2)}_\varepsilon(e^{-\beta E})
\le e^{\beta\varepsilon}Q_c(e^{-\beta E})<\infty
\qquad(\beta>0).
\tag{11}
$$

Thus this preprocessing is available for an actual arbitrary input, rather than only for a constructed reference. Taking \(\varepsilon=o(a)\) gives an \(o(a)\) gap loss, but supplies no uniform control on the resulting block widths or the modular remainder.

## The actual third-order source

On one block, let \(P_B\ge0\) be the sum of its original unit-cell Peano densities. Then

$$
(\nu_B-Q_{c,B})(f)=\int P_B(x)f''(x)\,dx,
\qquad
\int P_B(x)\,dx=\frac V2.
\tag{12}
$$

The movement (2) increases every convex sum. Indeed, along the path with displacement parameter \(u\ge0\), the derivative of a convex sum is

$$
(N-1)f'(m_N+(N-1)u)
-\sum_{i<N}f'(m_i-u)\ge0.
\tag{13}
$$

Therefore its call-option kernel

$$
R_B(x)=\sum_i\bigl[(y_i-x)_+-(m_i-x)_+\bigr]
\tag{14}
$$

is nonnegative, and

$$
(Q_B-Q_{c,B})(f)=\int R_B(x)f''(x)\,dx,
\qquad
\int R_B(x)\,dx=\frac V2.
\tag{15}
$$

The full block discrepancy is consequently

$$
(Q_B-\nu_B)(f)
=\int(R_B-P_B)f''
=-\int H_B(x)f'''(x)\,dx,
\qquad
H_B(x)=\int_{-\infty}^x(R_B-P_B)(t)\,dt.
\tag{16}
$$

The last primitive is compactly supported because the two positive kernels have equal mass. Its \(L^1\) norm is exactly their one-dimensional transport cost:

$$
\int|H_B(x)|\,dx
=W_1(P_B(x)\,dx,R_B(x)\,dx)
\le\frac V2(D+Nh).
\tag{17}
$$

Both kernels are supported in \([L-h,H+(N-1)h]\). Hence

$$
|(Q_B-\nu_B)(f)|
\le\frac V2(D+Nh)
\sup_{[L-h,H+(N-1)h]}|f'''|,
\qquad
D+Nh\le(1+1/\sqrt2)D.
\tag{18}
$$

This estimate retains the actual lost variance \(V\). Its width factor cannot be omitted merely because the downward movement is small.

The global third-order representation is well-defined on the full physical crossing span, including every finite angular derivative. For every \(\beta>0\), positivity, Tonelli, and (12), (15) give

$$
\begin{aligned}
\sum_B\int e^{-\beta x}|H_B(x)|\,dx
&\le\frac1\beta\sum_B\int e^{-\beta x}(P_B+R_B)(x)\,dx\\
&=\frac1{\beta^3}
\bigl[Q^{(2)}_\varepsilon+\nu-2Q_c\bigr](e^{-\beta E})
<\infty.
\end{aligned}
\tag{19}
$$

Every finite physical test and its energy derivatives are a polynomial in \(E,J\) times \(e^{-2\pi E}\). Purity bounds that polynomial by a polynomial in \(E\), so (19), with \(\beta<2\pi\), proves absolute convergence of the sum in (16). This is an actual all-angular source identity, not a claim of an all-angular correction operator.

## Small downward movement does not remove the centroid defect

The construction has a precise limitation. Write \(Q_\varepsilon=Q^{(2)}_\varepsilon\). Convexity of the Boltzmann test and (11) imply

$$
0\le
(Q_\varepsilon-Q_c)(e^{-\beta E})
\le(e^{\beta\varepsilon}-1)Q_c(e^{-\beta E}).
\tag{20}
$$

More strongly, pair every output atom with its original centroid. In a block, let \(D_B^-\) be the increase in the Boltzmann sum from the \(N-1\) downward moves and \(D_B^+\) its decrease from the one upward move. Convexity gives \(D_B^-\ge D_B^+\ge0\). Therefore

$$
\sum_i|e^{-\beta y_i}-e^{-\beta m_i}|
\le2(e^{\beta\varepsilon}-1)Q_c(e^{-\beta E}),
\tag{21}
$$

where the sum now includes all rows and blocks.

For any finite physical test \(f\) and \(0<\beta<2\pi\), the constant

$$
L_\beta(f)=
\sup_{E\ge g/2,\ |J|\le E}
\frac{|\partial_E f(E,J)|}{\beta e^{-\beta E}}
\tag{22}
$$

is finite. Integrating its derivative along each label movement yields

$$
|(Q_\varepsilon-Q_c)(f)|
\le2L_\beta(f)(e^{\beta\varepsilon}-1)
Q_c(e^{-\beta E})
\longrightarrow0
\qquad(\varepsilon\downarrow0).
\tag{23}
$$

Thus the modular defect of \(Q_\varepsilon\) converges to the actual centroid defect \(b=(Q_c-\nu)|_V\). If \(g>5/(4\pi)\) and an actual unit cell is non-Dirac, the strict-concavity test in [input centroid capacity](input-centroid-capacity.md) gives \(b(f_0)>0\). In that case the defect stays nonzero for all sufficiently small \(\varepsilon\).

The preserved second moment is an unweighted block identity. Its restored variance can move to arbitrarily high energy as the blocks grow, while every fixed physical test approaches centroid rounding. Equation (23) is a fixed-input, fixed-charge statement; it is not an asymptotic impossibility theorem for a different correction scheme.

## A canonical obstruction at the third moment

For \(N\) equal-weight real nodes with nonzero variance, their standardized third central moment satisfies

$$
|\gamma_1|\le\frac{N-2}{\sqrt{N-1}}.
\tag{24}
$$

For a direct proof, normalize their centered coordinates by \(\sum z_i=0\) and \(\sum z_i^2=N\). The feasible sphere is compact. At a cubic extremum, the Lagrange multiplier equation \(3z_i^2=\lambda+2\mu z_i\) leaves at most two distinct values. If the upper value has \(k\) copies, the skewness equals

$$
\frac{N-2k}{\sqrt{k(N-k)}}.
\tag{25}
$$

Its maximum occurs at \(k=1\), proving (24), with the negative extreme obtained by reflection.

Now consider the actual block

$$
\mu_B=(N-r)\delta_g+r\delta_{g+D},
\qquad N\ge2,\quad 0<r<1,\quad D>0.
\tag{26}
$$

Its upper-level probability is \(r/N<1/N\), so its skewness exceeds (24). Consequently no \(N\) unit nodes anywhere on \(\mathbb R\) can match its moments through degree three. Arbitrarily large support enlargement does not cure this obstruction.

There is an exact defect bound. Its centered second and third moments, with total mass \(N\), are

$$
S_2=\frac{r(N-r)}N D^2,
\qquad
S_3=\frac{r(N-r)(N-2r)}{N^2}D^3.
\tag{27}
$$

For every \(N\)-node unit measure \(Q\) matching moments \(0,1,2\),

$$
\begin{aligned}
\mu_B(E^3)-Q(E^3)
&\ge\Delta_3(N,r,D)\\
&:=S_3-\frac{N-2}{\sqrt{N(N-1)}}S_2^{3/2}>0.
\end{aligned}
\tag{28}
$$

The bound is sharp: \(N-1\) equal lower nodes and one upper node attain the maximal permitted skewness. The rule (2) produces exactly this extremizer for (26). The original unit-cell variance is \(V=r(1-r)D^2\), and, with \(r,D\) held fixed,

$$
\Delta_3(N,r,D)\longrightarrow r(1-\sqrt r)D^3>0
\qquad(N\longrightarrow\infty).
\tag{29}
$$

Thus a large bulk multiplicity alone does not make the third-moment defect small.

The block (26) occurs in actual canonical inputs. Fix \(N\ge2\) and a sufficiently small accepted proportional gap \(g=\kappa a\). The source construction permits scalar first-level multiplicities \(N-1\) and \(N\), with a common vacuum, gap, and sufficiently large charge. Let the corresponding integral canonical spectra be \(Q_-\) and \(Q_+\), and choose irrational \(t\in(1/2,1)\). Their mixture

$$
\nu=(1-t)Q_-+tQ_+
\tag{30}
$$

has scalar first mass \(N-r\), where \(r=1-t\in(0,1/2)\). Let \(g+D\) be its next scalar energy. Local finiteness makes \(D>0\), and the next atom has mass at least \(\min(t,1-t)=r\). Therefore its first \(N\) ordered scalar unit cells are exactly (26), with a possible split of the atom at \(g+D\). All canonical assumptions hold before the block operation.

This realization uses fixed \(N\) before taking \(a\) large. No uniform lower bound on \(D\) is asserted. Equation (29) is a local moment statement with fixed \(r,D\), not a large-charge obstruction to integral slopes.

## Remaining implication

The actual input always supplies enough mass for the second-moment transport above, with arbitrarily small gap loss and a convergent all-angular third-order remainder. A universal block replacement cannot simply demand the next exact moment: the canonical fractional-outlier block forbids it. Moreover, extending the block until its downward movement is tiny does not itself improve the physical crossing source, by (23).

An integral-versus-real slope argument still needs a mechanism that cancels this actual remainder across blocks or exploits modular correlations beyond local polynomial matching. Neither local moment preservation nor a disappearing downward displacement establishes exact modularity.
