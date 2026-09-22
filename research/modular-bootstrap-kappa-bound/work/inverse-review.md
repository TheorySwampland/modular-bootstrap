# Independent inverse review

Date: 2026-09-22. Reviewed document: [thermal inverse audit](inverse-audit.md), including its source-specific consequence. The review is independent of the proposed proof's derivation and reads the [round-18 premise](../input/source/round-18/analysis.md) and [full spectrum statement](../input/statement.md). It does not independently reprove canonical continuation, the Gram identity, or the inherited shaped inverse upper estimate.

## Verdict

The argument establishes the following conditional conclusions on the specified domains:

* The full and even full-spin inverse and their spinning Schur inverses have lower logarithmic rate at least \(8\pi\). Combined with the inherited round-18 upper estimate, each rate is exactly \(8\pi\).
* A uniform complete-repair estimate in the polynomial exterior norm \(\sup |r_J(E)|/(E+2)^2\), with weighted low input cost \(e^{q\sqrt{B^2-BE+J^2/4}}\) and a subexponential prefactor, requires \(q\ge4\pi\).
* The actual original vacuum gap source has the positive leading pairing asserted in the note, and hence the lower bound \(4\pi M(\kappa,\beta)\) for its polynomial exterior norm.

The review found no unresolved gap affecting those three statements after restricting the functional-closure claim to its specified growth class. It does not establish an estimate at \(q=4\pi\), a smaller or larger feasible κ, or a construction upper bound at the golden value. The distinction between an unweighted exterior norm and the spatially varying positivity budget is essential.

## Normalization

With

\[
(Hf)(e)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})f(E)\,dE,
\]

the exponential transform is

\[
H(e^{-aE})(e)=\frac{2\pi}{a}e^{-4\pi^2e/a}.
\]

It verifies both the involution normalization and the Laguerre eigenvalues \((-1)^n\), using \(\phi_n(E)=e^{-2\pi E}L_n(4\pi E)\). The squared norm is \(1/(4\pi)\). Thus this auxiliary Hankel transform acts on ordinary \(dE\), while the resulting all-spin vector is subsequently interpreted in the physical direct sum with weights \(d\omega_J\). These are not silently identified.

The modified-Bessel window transform has the correct factor. At \(E=0\), direct integration gives

\[
2\pi\int_0^B f_{\nu,B}(E)\,dE=I_{\nu+1}(4\pi B),
\]

so its difference at zero is exactly \(d_\nu=I_\nu-I_{\nu+1}\). For general output energy, expanding the two entire Bessel series and integrating the beta factor gives the displayed \(c^{\nu+1}J_{\nu+1}(s)/s^{\nu+1}\), where \(c=4\pi B\). The analytic continuation to \(E<B\) gives the claimed power of \(1-E/B\); there is no missing factor of \(B\), \(2\), or \(\pi\).

For fixed order, subtraction of the first modified-Bessel corrections yields

\[
I_\nu(c)-I_{\nu+1}(c)
=\frac{(\nu+1/2)e^c}{\sqrt{2\pi}\,c^{3/2}}(1+O(c^{-1})).
\]

The fixed-order expansion used here is [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1), inspected on 2026-09-22. Its use requires only sufficiently large \(B\), consistent with the asymptotic theorem.

## Functional domain

At finite Laguerre order, the coefficient identity follows from the [Laguerre generating function](https://dlmf.nist.gov/18.12.E13). With \(y=(1+z)/(1-z)\), modular inversion makes \(F(iy)/\sqrt{1-z^2}\) even. The threshold contribution has every coefficient equal to one, so the coefficient-sum correction kills it. The constant reduced modular term is separately even and is also killed. This accounts correctly for the rank correction without treating it as another threshold atom.

The differential expression

\[
\mathcal L=-(E\partial_E^2+\partial_E)+4\pi^2E
\]

has eigenvalue \(2\pi(2n+1)\) on \(\phi_n\). The order-32 compact window vanishes to order 32 at \(B\). Therefore the upper boundary terms from twelve integrations by parts vanish, including those involving derivatives through order 23. At zero, the factor \(E\) kills the boundary form because the window and its iterates are smooth there. The twelfth iterate is in ordinary \(L^2(dE)\), so the coefficient decay \(a_n=O_B(n^{-12})\) is justified. The constants may depend on \(B\); closure is carried out at fixed \(B\).

The [uniform Laguerre inequality](https://dlmf.nist.gov/18.14.E8), inspected on 2026-09-22, gives \(|\phi_n|\le1\). The three-term recurrence yields weighted sup norm growth \(O(n^m)\). Differentiation through \(L_n'=-\sum_{j<n}L_j\) yields weighted derivative growth \(O(n^{m+1})\). For \(m=8\), the product with the coefficient bound is \(O(n^{-3})\), which is summable. Thus the weighted \(C^1\) convergence used in the proof is valid.

The correction by \(\phi_1\) has coefficient tending to zero, since the uniformly convergent full expansion evaluates to \(v_B(0)=0\). Consequently every approximant vanishes at zero and the error is \(o(1)E\) on a fixed interval at the scalar origin. This suffices for all pairings against \(dE/E\), the scalar column's \(O(\sqrt E)\) vanishing, and the finite prescribed low measures.

At infinity, \(N(R)\le3R^2\) implies \(\mu([R,2R])=O(R)\). Weighted sup convergence with weight \((1+E)^8\) therefore dominates every degree-two exterior numerator uniformly across all spin rows, as well as the fixed-column canonical kernel. No pointwise estimate of the summed spin-edge density is needed.

One scope correction was requested: the phrase “polynomial exterior growth” cannot mean arbitrary polynomial degree with this fixed closure norm. The theorem needs only \(|r_J(E)|\le C(E+2)^2\), which is covered. General higher growth degrees would require choosing a sufficiently stronger graph norm and window order. This correction changes no stated degree-two consequence.

## Interior and exterior

Enforcing \(v_B(0)=0\) cancels more than a single endpoint value in a fixed-energy asymptotic expansion. In particular, estimating the interior norm solely from the size of an individual window would be invalid. The current proof avoids that issue by evaluating at \(E=tB\), with \(t\in(0,1)\) fixed before \(B\to\infty\).

At that scale the leading coefficient is the stated \(G_\nu(1-t)\). Writing \(z=-\tfrac12\log(1-t)>0\), its positivity reduces to strict increase of \(\sinh(sz)/s\) for \(s>0\). This is valid because the derivative numerator \(sz\cosh(sz)-\sinh(sz)\) is positive. Hence no leading cancellation remains at a fixed fraction of the cutoff. Uniform asymptotics on a compact interval of t values also justify the fixed-width energy interval used for the norm lower bound.

Rows \(J=\pm1\) in that interval lie in \(\Omega_B\) for large \(B\), since their energy is below \(B\), and their reference mass is bounded below by a constant times \(B^{-1}\). This yields the required spinning norm lower rate and makes the Schur statement substantive.

Outside the scalar cutoff, the compact windows vanish exactly. The Bessel quotient bounds give a polynomial in \(B\) times \(e^{-4\pi B}\) on \([B,2B]\), and algebraic energy decay thereafter. Combining the dyadic all-spin mass bound with \(\nu=32\) gives finite absolute moments for the needed powers 1 and 2. Squaring gives the \(e^{-8\pi B}\) Hilbert tail. Using ordinary Lebesgue measure alone would have missed the all-spin requirement; the note explicitly avoids that mistake.

## Form identity

The full null vector has \(v_B(E)=O(E)\) at zero and a sufficiently decaying algebraic tail. Its pairings with the canonical kernel are therefore absolute. For \(U_B=\mathbf1_{\Omega_B}V_B\) and \(W_B=V_B-U_B\), expansion of the exact null identity yields

\[
\langle U_B,P_BU_B\rangle
=\langle W_B,(I+\mathcal R)W_B\rangle.
\]

The exterior has \(E>B\), so the polynomial bound \(|\mathcal R_{jJ}(e,E)|\le D_0eE\) applies there for large \(B\). The squared first absolute tail moment and the Hilbert tail prove the upper form rate \(-8\pi\). Positivity follows either from the left side or from truncating the right side and applying the inherited Gram positivity.

The Schur quadratic form minimizes over the scalar component, so inserting the scalar component of \(U_B\) gives an upper Rayleigh bound on the Schur form and therefore a lower bound on the inverse norm. The direction is correct. For every fixed \(t>0\), the resulting inverse lower rate is \(8\pi\sqrt{1-t}\); taking the supremum over fixed t proves \(8\pi\). There is no interchange with an uncontrolled approximation parameter. The even/unrestricted comparison uses the inherited spin-reflection symmetry of the canonical compression.

## Source cancellation

For \(0<\kappa<\beta<1\), the macroscopic region \(E/a\in[\delta,\kappa]\) has eventually positive \(v_{\beta a}(E)\), uniformly on that region. The denominator-one vacuum numerator is nonnegative in every row. Thus it has no internal sign cancellation there. The scalar row near a maximizer of

\[
\sqrt x+\sqrt{\beta(\beta-x)}
\]

supplies the claimed leading rate, including an endpoint maximizer by approaching it from below. Its exact vacuum prefactor has a positive limit at each fixed \(x>0\).

The upper bound over all spins uses \(\mathcal S(E,J)\le2\sqrt E\) and the cumulative measure bound. Near zero, \(v_B=O(E)\) and the scalar vacuum numerator is \(O(aE)\) times its controlled exponential, so the apparent infinite scalar reference mass does not cause a divergence. Uniformly on \([0,B]\), each window divided by \(d_\nu\) has at most polynomial growth in \(B\): both the compact window and the positive series for its transform are maximized at zero. This makes the small-energy region exponentially negligible after choosing \(\delta\) sufficiently small.

For the vacuum remainder, its rate function is strictly below the leading rate function at every \(x>0\), while both vanish at zero and the leading maximum is positive. Compactness therefore yields a strict gap between their maxima; comparing only the same-point maxima would not alone have been enough without this argument. The removed theta atoms contribute at most polynomial growth because their number is polynomial and \(v_B\) is polynomially bounded. Hence they cannot cancel the positive leading pairing. This verifies the source-specific conclusion in its stated original-source setting.

## Source energy

The additional low-solve consequence proposed during review also passes. Write \(\nu=\nu_{\kappa a}\), \(B=\beta a\), \(h=\mathbf1_{\Omega_B}\mathcal R\nu\), and

\[
Q_h=\langle h,P_B^{-1}h\rangle.
\]

The canonical fixed-input kernel bound is the square-root bound, including at the scalar origin:

\[
|\mathcal R_{jJ}(e,E)|
\le D_0(1+\log\max(2,b))\sqrt{eE},\qquad E\le b.
\]

It follows that

\[
|\langle W_B,\mathcal R\nu\rangle|
\le D_0(1+\log\max(2,b))
\left(\int_{\Omega_B^c}\sqrt e\,|v_B(e)|\,d\mu(e)\right)
\left(\int\sqrt E\,d|\nu|(E,J)\right).
\]

The first factor has rate at most \(-4\pi\beta\); the second has rate at most \(4\pi\sqrt\kappa\) by the full vacuum bound and cumulative reference-weight estimate. Near zero, its scalar integral converges because the vacuum numerator is \(O(aE)\); theta atoms add at most a polynomial factor. Thus this tail term has rate at most \(4\pi(\sqrt\kappa-\beta)\), strictly below the full source pairing rate because \(M(\kappa,\beta)>\sqrt\kappa\).

Symmetry and the exact null identity give

\[
\langle U_B,h\rangle
=-\langle V_B,\nu\rangle-\langle W_B,\mathcal R\nu\rangle.
\]

The leading source overlap therefore survives. Positive-form Cauchy–Schwarz gives

\[
|\langle U_B,h\rangle|
\le\langle U_B,P_BU_B\rangle^{1/2}Q_h^{1/2},
\]

so

\[
\liminf_{a\to\infty}a^{-1}\log Q_h^{1/2}
\ge4\pi M(\kappa,\beta).
\]

There is also a useful exact source maximization which removes the need for a fixed-energy spin derivative test. For \(E\le b<B\), define

\[
p=\frac{E+\sqrt{E^2-J^2}}2,\qquad
t=\frac{E-\sqrt{E^2-J^2}}2.
\]

Then \(0\le t\le p\le E\le b\), \(\mathcal S(E,J)=2\sqrt p\), and

\[
B^2-BE+J^2/4=(B-p)(B-t)\le B(B-p).
\]

Hence the combined vacuum-plus-repair source action at every spin is bounded by the scalar action at the lower energy p. Its global supremum is exactly the scalar supremum over \([0,b]\), since the scalar row is present. At \(q=4\pi\), this is \(4\pi aM(\kappa,\beta)\). For every fixed \(q>4\pi\), the inherited energy-evaluation estimate bounds \(Q_h^{1/2}\) by a polynomial times that q-dependent weighted source mass. Taking the large-a limit first and then \(q\downarrow4\pi\), continuity of the maximum on the compact source interval gives the matching upper rate. Thus, under that extra inherited upper-estimate family,

\[
\boxed{\lim_{a\to\infty}a^{-1}\log Q_h^{1/2}
=4\pi M(\kappa,\beta).}
\]

This is a statement about the actual original gap source's low-solve energy norm, not just a worst-case inverse direction. It still does not locate the large response in the exterior energy/spin plane or compare it to the spatially varying positivity budget.

## Limit

The repaired bound controls the complete correction, including its anchor, in a polynomial exterior norm. The witness has algebraic tails. Its absolute pairing with the exponentially growing vacuum comparison function is not generally finite. Therefore the inverse sharpness and the source-specific unweighted lower bound do not imply failure of the spatially weighted positivity estimate at any fixed κ. That remaining gap is correctly stated in the reviewed note and must remain visible in the final research result.
