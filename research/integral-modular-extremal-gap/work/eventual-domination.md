# Eventual spectral domination

A nonzero scalar energy pushforward of a homogeneous modular correction with a positive gap and absolute thermal convergence has both Jordan signs at arbitrarily high energies. Consequently, deleting a low prefix cannot be followed by an exterior correction that is everywhere nonnegative beyond some finite reservoir, regardless of the threshold anchor or exterior compensator. The total new spectrum can nevertheless remain positive.

The [entry](../ENTRY.md) was reread in full. The only analytic input is the ordinary thermal \(S\) identity used in the accepted construction. The application concerns the coherent initializer in [shared-anchor cancellation](shared-anchor-cancellation.md), with its complete inverse response and direct anchor retained. No polynomial bound on spectral variation, integrality, atom spacing, or quantitative inverse estimate is required.

## Scalar thermal identity

Let \(\eta\) be a real signed spectral measure on the physical domain \(E\ge |J|\), \(J\in\mathbb Z\). Assume its modular correction has zero vacuum and scalar threshold, and that

$$
\operatorname{supp}\eta\subset\{E\ge d\},
\qquad d>0,
\qquad
\sum_J\int e^{-\beta E}\,d|\eta_J|(E)<\infty
\quad(\beta>0).
\tag{1}
$$

Let \(\mu\) denote the pushforward under \((E,J)\mapsto E\), including cancellation between different spins at the same energy. Its Laplace transform is

$$
L(\beta)=\int_d^\infty e^{-\beta E}\,d\mu(E).
\tag{2}
$$

The variation of this pushforward is bounded by the pushforward of the full variation, so (1) implies absolute thermal convergence of (2). At \(x=0\), the reduced modular function is \(\sqrt y\,L(2\pi y)\). Its \(S\) identity is therefore

$$
L(\beta)=\frac{2\pi}{\beta}
L\!\left(\frac{4\pi^2}{\beta}\right).
\tag{3}
$$

The theorem below also applies directly to any real signed measure satisfying (1)–(3), without specifying a spin decomposition.

## Unbounded sign theorem

**Theorem.** If either Jordan part \(\mu^+\) or \(\mu^-\) is compactly supported, then \(\mu=0\). Equivalently, if \(\mu\ne0\), then for every finite \(R\),

$$
\mu^+((R,\infty))>0,
\qquad
\mu^-((R,\infty))>0.
\tag{4}
$$

Absolute thermal convergence justifies all derivatives at positive temperature:

$$
L^{(n)}(\beta)
=(-1)^n\int E^n e^{-\beta E}\,d\mu(E).
\tag{5}
$$

Fix \(t_0>0\). For each fixed integer \(r\ge0\), thermal convergence at \(t_0/2\) makes \(\int E^r e^{-t_0E}\,d|\mu|\) finite. Hence

$$
|L^{(r)}(t)|
\le
C_r e^{-d(t-t_0)}
\qquad(t\ge t_0).
\tag{6}
$$

Differentiating (3) \(n\) times expresses \(L^{(n)}(\beta)\) as a finite linear combination of

$$
\beta^{-n-r-1}
L^{(r)}\!\left(\frac{4\pi^2}{\beta}\right),
\qquad 0\le r\le n,
\tag{7}
$$

with constants depending only on \(n\). Equations (6)–(7) give, for each fixed \(n\),

$$
L^{(n)}(\beta)
=O_n\!\left(
\beta^{-2n-1}e^{-4\pi^2d/\beta}
\right)
\longrightarrow0
\qquad(\beta\downarrow0).
\tag{8}
$$

Suppose now that \(\mu^-\) is supported in \([d,R]\), and write \(M=\mu^-([d,R])<\infty\). By (5) and (8),

$$
\int E^n e^{-\beta E}\,d\mu^+
-
\int E^n e^{-\beta E}\,d\mu^-
\longrightarrow0.
\tag{9}
$$

The second integral converges to its finite compact moment. Monotone convergence in the first integral therefore proves that every positive-part moment is finite and

$$
\int E^n\,d\mu^+
=\int E^n\,d\mu^-
\le MR^n,
\qquad n=0,1,2,\ldots.
\tag{10}
$$

For every \(\epsilon>0\), this yields the explicit tail bound

$$
\mu^+([R+\epsilon,\infty))
\le
M\left(\frac R{R+\epsilon}\right)^n
\qquad(n\ge0).
\tag{11}
$$

Taking \(n\to\infty\) shows that \(\mu^+\) is also supported in \([d,R]\). Equation (10) says that the compact signed measure \(\mu\) annihilates every polynomial. Polynomial density in the continuous functions on \([d,R]\) gives \(\mu=0\). The case of compact \(\mu^+\) follows by replacing \(\mu\) by \(-\mu\).

The scalar qualification is essential. A nonzero full spectral correction can have zero scalar pushforward because different spins cancel at the same energy. The theorem then makes no claim about its full signed measure. A negative-only low-energy prefix rules out this exception.

## Coherent initializer

Take an old initialized function \(F_0\) with positive gap \(d\), and a proposed new initializer \(G\) with the same vacuum and scalar threshold. Suppose both have ordinary absolute thermal convergence and the new gap is \(g>d\). In particular, \(F_0\) here is an already initialized positive-gap function; it is not the uninitialized MWK continuum extending to the scalar origin.

The coherent construction has the form

$$
G=\mathcal Q_DF_0+\mathcal T_D\sigma
+\text{a homogeneous exterior adjustment},
\tag{12}
$$

where all terms are complete modular functions. The exterior adjustment vanishes on the prescribed band and has zero threshold. Changing the threshold anchor changes the exterior adjustment but preserves these properties.

If the old spectrum has a nonzero positive restriction \(\nu\) below \(g\), and the new one deletes that restriction, the scalar pushforward of
\(\mu_G-\mu_{F_0}\) then satisfies

$$
\mu|_{[d,g)}=-\nu,
\qquad \nu\ge0,\qquad \nu\ne0.
\tag{13}
$$

It is nonzero, has positive gap, and obeys (3). Thus (4) applies.

The accepted continuous initializer does not require pointwise positivity in every tiny spin-edge collar. That causes no difficulty here. Its protected old unit atom at \(E=d\) is removed when the gap rises to \(g>d\). The other old contribution near that energy is continuous, so the scalar difference has a nonzero negative atom there even without the stronger condition (13). This also proves that its scalar pushforward is nonzero.

Every such completed initializer therefore has spectral decreases relative to \(F_0\) at arbitrarily high energies, as well as spectral increases at arbitrarily high energies.

When the two initializers have only densities beyond their finite prescribed atomic part, the negative statement means that at arbitrarily high energies some row density of \(G\) is smaller than the corresponding old density. More precisely, the scalar density difference has negative mass beyond every finite energy, which forces a negative row difference there. For discrete spectra, it forces negative net atomic differences beyond every finite energy.

Consequently, no choice of anchor or compensator can make a nontrivial prefix deletion use only a finite negative reservoir and become an everywhere nonnegative correction afterward. This conclusion concerns the difference of the two spectra. It does not say that \(G\) itself becomes negative: an old positive reserve can absorb decreases at infinitely many energies. It also supplies no lower bound on the size of those distant decreases.

## Anchor comparison

Fix the initial function, band, prescribed band measure, and ordinary inverse seed \(w=\mathcal I_D(\sigma-r_DF_0)\). Two admissible unit-threshold anchors give

$$
G_i=F_0+\mathscr C[w]-t(w)\mathcal A_i,
\qquad
G_1-G_2=-t(w)(\mathcal A_1-\mathcal A_2).
\tag{13a}
$$

Their difference is homogeneous, has zero threshold, and vanishes on the positive-energy band. It therefore has a positive gap. If the scalar pushforwards of \(G_1\) and \(G_2\) differ, (4) applies to this difference as well.

Thus no anchor in this family can dominate another in scalar density at every energy above some finite cutoff unless their scalar profiles agree identically. The claim is automatic when \(t(w)=0\), because the candidate is then independent of the anchor. For nonzero coefficient, any genuine scalar improvement trades against decreases at arbitrarily high energies. This does not exclude a useful optimization against the original positive reserve, but it excludes an eventually pointwise dominating anchor choice.

## A finite crossing test for a boundary column

There is an explicit finite-temperature version of the local sign obstruction. Define

$$
\begin{aligned}
h_4(E)&=\tfrac12e^{-\pi E}-e^{-4\pi E},\\
h_6(E)&=\tfrac13e^{-2\pi E/3}-e^{-6\pi E},\\
d_0&=\frac{\log20}{3\pi}.
\end{aligned}
\tag{14}
$$

Applying (3) at \(\beta=4\pi\) and \(6\pi\) gives
\(\int h_4\,d\mu=\int h_6\,d\mu=0\).
Both functions are positive on \([d_0,\infty)\). Their ratio
\(\mathcal R(E)=h_6(E)/h_4(E)\) is strictly increasing there, because

$$
\frac{\mathcal R'(E)}{\mathcal R(E)}
=\frac\pi3
+\frac{16\pi e^{-16\pi E/3}}{1-3e^{-16\pi E/3}}
-\frac{6\pi e^{-3\pi E}}{1-2e^{-3\pi E}}
>0.
\tag{15}
$$

Indeed, \(e^{-3\pi E}\le1/20\) makes the last positive fraction at most \(\pi/3\), and the middle fraction is strictly positive.

For any \(s\ge d_0\), the finite crossing test

$$
p_s(E)=h_6(E)-\mathcal R(s)h_4(E)
\tag{16}
$$

is negative below \(s\), zero at \(s\), and positive above \(s\), within the domain \(E\ge d_0\). It integrates to zero against every correction covered by (3).

In particular, let a complete threshold-free boundary column have prescribed measure \(\delta_s\) at \(E=s\), no other measure at \(E\le s\), and exterior measure \(\rho\) on \(E>s\). The identity for \(h_4\) requires \(\rho\) to have a negative part. The identity for \(p_s\), which vanishes at the source and is strictly positive throughout the exterior, then requires a positive exterior part as well. Both statements refer to the actual complete column, including its inverse response and direct anchor.

This applies to a rectangular energy cutoff, and to a scalar unit source at the lowest energy boundary of a shaped cutoff. It rules out a deletion response that raises every exterior density. It does not prevent a sufficiently small signed boundary displacement from fitting inside an existing positive reserve. The unbounded sign theorem strengthens this local observation: for every nonzero scalar response with a positive gap, both signs recur beyond every finite reservoir.
