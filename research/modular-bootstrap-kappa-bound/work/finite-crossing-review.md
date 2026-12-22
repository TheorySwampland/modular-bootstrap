# Independent finite-crossing review

Date: 2026-09-22. Reviewed the stable [finite-crossing theorem](../output/finite-crossing-limit.md) against the [exact relative duality](../output/relative-duality.md), its [independent review](relative-review.md), and the fixed-anchor source definition in [relative-repair.md](relative-repair.md). The [anchor-only input](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/anchor-only-initialization.md) identifies the positive-energy MWK measure as its vacuum continuum, without an omitted theta-lattice summand. A second independent audit checked the modular-orbit and denominator arguments.

The theorem passes review. For each fixed finite evaluation set, fixed \(0<\kappa<\beta<1\), and fixed p, its estimate is uniform over every choice of coefficients depending on a. The polynomial power \(p+4\) and the exponential coefficient \(2\pi(1-\sqrt\kappa)^2\) follow from the stated proof. No numerical computation or asymptotic conditioning assumption is required.

The conclusion concerns the minimum over measurable exterior outputs satisfying a fixed finite collection of crossing evaluations. It is not an upper bound for the full modular minimax problem or a construction of a discrete spectrum.

## Node convention and orbit

Including reflection \(Cz=-\bar z\) correctly represents the real and imaginary parts of every crossing difference by complex phase nodes. The identities \(CS=SC\) and \(CT=T^{-1}C\) ensure that each reflected difference also has endpoints in one modular orbit. Reflection need not preserve an individual orbit; the coefficient balance is applied separately to whichever orbit contains the reflected endpoints.

After identifying nodes differing by an integer translation, the retained functions are

\[
g_z(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}.
\]

Their finite linear representation is unique, as follows from the norm argument below. Each crossing edge contributes opposite coefficients to its two endpoints, so the sum of the coefficients within each modular orbit is zero. Keeping \(\sqrt y\) inside \(g_z\) is essential: absorbing it into the coefficients would replace this by a weighted balance.

A modular orbit has at most one distinct node modulo T above height one. If \(z_h\) has \(y_h>1\), then a transformation outside the translation subgroup has nonzero lower-left integer entry c and gives

\[
\operatorname{Im}(\gamma z_h)
=\frac{y_h}{|cz_h+d|^2}
\le\frac1{c^2y_h}<1.
\]

Hence each high-node coefficient is bounded by the sum of the low-node coefficients in that orbit, exactly as in equation (6). Nodes at height one belong to the low set and cause no exceptional case. A nonzero crossing combination must have a nonzero low-node coefficient.

## Cancellation and full exterior

For the m distinct nodes, define the finite-dimensional functional

\[
\mathcal N(b)=\sum_{J=0}^{m-1}\int_0^1
\left|\sum_{j=1}^m b_j\sqrt{y_j}
e^{-2\pi y_jt+2\pi ix_jJ}\right|dt.
\]

This is a norm on \(\mathbb C^m\). If it vanishes, continuity makes each row sum identically zero. Distinct real exponential rates separate the height groups. Within each height group, the distinct phases \(e^{2\pi ix_j}\) give an invertible Vandermonde submatrix using the first as many rows as that group has nodes. Thus every coefficient vanishes. Compactness of the coefficient unit sphere gives \(\mathcal N(b)\ge c\max_j|b_j|\), uniformly over arbitrary complex coefficients.

This finite-dimensional norm equivalence remains valid when the coefficient vector varies exponentially or more rapidly with a. Its constant depends on the fixed nodes; the proof does not assume a numerical conditioning bound uniform over changing node sets.

For each low node l, take \(E_l=a/y_l^2\) and \(E\in[E_l,E_l+1]\) on the fixed rows \(J=0,\ldots,m-1\). These rows are physical and lie outside the shaped domain for sufficiently large a. In particular,

\[
\frac{E+\sqrt{E^2-J^2}}2
\ge E-\frac{J^2}{2E}>\beta a,
\]

which is the requisite shaped-boundary condition, rather than merely the insufficient assertion \(E>\beta a\) at arbitrary spin.

On these windows, the fixed spin changes the vacuum action only by a bounded amount, the denominator contributes \(a^{-p}\), and \(d\omega_J\ge dE/E\) contributes \(a^{-1}\). Thus

\[
H_{a,p,J}(E)d\omega_J(E)
\ge c_l a^{-p-1}e^{4\pi a/y_l}\,dt.
\]

Apply the norm equivalence to \(b_j=c_j e^{-2\pi y_jE_l}\). It gives the entire exterior denominator the simultaneous lower bounds

\[
\mathfrak D_a(v)\ge
c a^{-p-1}|c_l|e^{2\pi a/y_l}
\qquad(y_l\le1).
\tag{1}
\]

Using only these finitely many windows is legitimate because the full denominator is a nonnegative integral. No energy grid, spin truncation, or altered primal feasible set has been introduced.

## Source and exponent

The source estimate preserves the factor E in the vacuum numerator. With the cumulative all-spin moment bound, it gives

\[
\left|\int g_{z_j}\,d\nu_a\right|
\le C_j a^3e^{aM_\kappa(y_j)},
\qquad
M_\kappa(y)=\max_{0\le x\le\kappa}
(4\pi\sqrt x-2\pi yx).
\tag{2}
\]

In particular, it never estimates the divergent scalar reference mass by itself. The fixed anchor has a complete positive-energy signed measure independent of a and absolutely integrable against each fixed positive temperature. Its truncated absolute pairing is consequently bounded by an a-independent constant. This proves (2) for both sources in the theorem. The negative-energy vacuum character is not among these sources; including it would invalidate this argument.

For a low node, \(y\le1\) and \(\kappa<1\) imply that the source maximum is at κ. The exact difference is

\[
M_\kappa(y)-\frac{2\pi}{y}
=-2\pi\left(\frac1y+\kappa y-2\sqrt\kappa\right)
\le-2\pi(1-\sqrt\kappa)^2.
\tag{3}
\]

Compare each coefficient's contribution in (2) with its own lower bound (1). A high node obeys \(M_\kappa(y_h)\le M_\kappa(1)\); the orbit balance replaces its coefficient by a sum of low-node coefficients, and every such low node has \(2\pi/y_l\ge2\pi\). The same exponent therefore controls all high-node contributions. Finite summation yields

\[
\left|\int v\,d\nu_a\right|
\le C a^{p+4}e^{-2\pi(1-\sqrt\kappa)^2a}
\mathfrak D_a(v).
\]

This termwise comparison is necessary to retain the claimed exponent. Merely selecting one nonzero low coefficient and bounding the numerator crudely by the largest source action would lose the needed relation between its temperature and its exterior saddle. The reviewed proof uses the correct termwise argument.

Fixed-parameter finite-constraint duality now gives the claimed upper bound for the primal minimax value. The zero-dimensional crossing space has minimax zero and is correctly separated as a trivial case.

## Limit and scope

For any fixed enumeration of a dense crossing set, each fixed prefix has a minimum tending to zero by the theorem. At each fixed a, the exact weak-star compactness argument gives \(D_N(a)\uparrow D_\infty(a)\). For the limit comparison, the canonical proof explicitly fixes the inherited normalization \(\epsilon=\epsilon_0=(2^{20}66^6)^{-1}\). Under the fixed-anchor completion premises and HMR, the full value is then eventually greater than \(1/4\) for \(K_{\rm HMR}<\kappa<\beta<1\). With any other fixed \(\epsilon>0\), minimax values scale by \(\epsilon_0/\epsilon\), so the corresponding threshold is \(\epsilon_0/(4\epsilon)\); the unconditional finite-set theorem is unchanged. Therefore the two displayed orders of limits in equation (12) are correct with the stated normalization, and with the lower-limit statement taken along the scales where those completion premises apply.

If a prefix length N(a) kept producing a fixed positive lower bound along an unbounded sequence of scales, N(a) must tend to infinity along that sequence. Otherwise some bounded subsequence would be dominated by one fixed prefix, whose minimum tends to zero. This gives no quantitative lower bound on the growth of N(a): both the norm-equivalence constant and the scale at which its saddle windows are available depend on the fixed node set.

The theorem does not cover evaluation points that move with a, even if their number stays fixed. Nor does it treat a growing derivative family as a fixed evaluation set. Its unconditional finite-crossing estimate uses only modular-orbit algebra and the source bounds; HMR and the inherited completion theorem enter solely in the comparison with the full problem. These restrictions are stated correctly in the reviewed note.
