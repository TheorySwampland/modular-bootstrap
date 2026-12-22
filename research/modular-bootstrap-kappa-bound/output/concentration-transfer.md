# Concentration theory and the canonical shell

Date: 2026-09-22. This note compares finite-Hankel concentration theory with the actual canonical compression and shell Schur operator. The comparison uses the [sharp inverse theorem](inverse-rate.md), [round 16](../input/source/round-16/analysis.md), and the original [canonical kernel](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/common/gapped-continuous-reference.md) and [Gram representation](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/common/low-band-kernel.md). Primary literature was inspected on this date, including an independent literature check.

There is no established identification that transfers prolate eigenvalue counts or inverse costs to the full shell Schur operator. Two genuine Hankel transforms occur in the existing work, but neither is that operator. The arithmetic scalar reduction already has a rigorous transfer with Sobolev losses; its scale is insufficient to explain the full-spin inverse.

A useful bound nevertheless follows directly from the inherited canonical kernel: for every \(C\ge1\), \(0<B<C\), and \(0<\varepsilon<1\),

\[
\boxed{
N_\varepsilon(S_{B,C})
\le\frac{144D_0^2C^4(1+\log(2C))^2}{(1-\varepsilon)^2},
\qquad D_0=345895983.}
\tag{1}
\]

Here \(N_\varepsilon\) counts eigenvalues below ε with multiplicity, and \(S_{B,C}\) is the shell Schur operator. The estimate includes every spin and every spectral direction, even if ε decreases exponentially with C. The independently proved [operator compression theorem](operator-compression.md), equation (4), improves this to \(N_\varepsilon(S_{B,C})=O(C^2)\), uniformly for \(0<\varepsilon\le1/2\); the precise rank bound is given below. Both estimates bound how many dangerous modes require control, but neither shows that the pointwise shell reserve permits their cancellation.

## Literature theorem and normalization

For fixed \(\alpha>-1/2\), define the unitary Hankel transform on \(L^2(0,\infty;dx)\) by kernel \(\sqrt{xy}J_\alpha(xy)\). With spatial projections \(P_I,P_S\), the concentration operator is

\[
\mathcal C_{I,S}=P_I\mathcal H_\alpha P_S\mathcal H_\alpha P_I,
\qquad0\le\mathcal C_{I,S}\le I.
\]

For fixed S a finite union of bounded intervals in the nonnegative axis, \(|S|=s\), and \(I=[b,b+r]\) with \(b\ge0\) and \(r\ge1\), Abreu–Bandeira prove

\[
\operatorname{tr}\mathcal C_{I,S}=rs/\pi+O(1),\qquad
\operatorname{tr}\mathcal C_{I,S}^2\ge rs/\pi-K\log r-L.
\tag{2}
\]

The constants depend on the fixed order and spectral set; they are uniform in the spatial shift. These are Lemma 1 and Proposition 1, equations (21) and (26), of [arXiv:1111.6963v1](https://arxiv.org/pdf/1111.6963v1), submitted 29 November 2011. No growing-order uniformity is inferred.

The finite-transform convention matters. If \(H_c^\alpha\) on \(L^2(0,1)\) has kernel \(\sqrt{cxy}J_\alpha(cxy)\), then

\[
\mathcal C_{[0,1],[0,c]}=c(H_c^\alpha)^2.
\tag{3}
\]

Boulsane–Karoui use precisely this convention. Their Theorem 5 proves eigenvalue monotonicity in α, and Corollary 1 gives a superexponential upper tail uniform for \(\alpha\ge1/2\): for each \(0<b<8/e\), some \(M_b\) satisfies \(\lambda_{n,\alpha}(c)\le e^{-4n\log(bn/c)}\) when \(n\ge cM_b\). It supplies neither inverse control nor a sharp transition when α grows with c. See [arXiv:1701.04622v1](https://arxiv.org/pdf/1701.04622v1), equations (50), (55)–(56), submitted 17 January 2017.

The following counting implications are elementary and specify which end of the spectrum matters. For a positive trace-class contraction T, put \(d_T=\operatorname{tr}(T-T^2)\). For fixed \(0<t<1\),

\[
\operatorname{tr}T-\frac{d_T}{1-t}
\le\#\{\lambda(T)>t\}
\le\operatorname{tr}T+\frac{d_T}{t},
\tag{4}
\]

and

\[
\#\{\varepsilon<\lambda(T)<1-\varepsilon\}
\le\frac{d_T}{\varepsilon(1-\varepsilon)}.
\]

Each inequality follows by summing its scalar version over eigenvalues. Equation (2) therefore gives a fixed-threshold count \(rs/\pi+O(\log r)\) and a logarithmic transition count. It does not give a logarithmic count at an exponentially moving threshold: the constants in (4) then deteriorate.

The concentration operator itself has infinitely many eigenvalues approaching zero. Its narrow transition is not a finite-dimensional near-null theorem for that operator. Small eigenvalues of \(I-T\) instead correspond to eigenvalues of T near one. For a signed finite-Hankel compression \(A=\sqrt cH_c^\alpha\), small eigenvalues of \(I+A\) require the negative branch of A; (3) loses that sign. One still has the upper bound

\[
N_\varepsilon(I+A)
\le\#\{\lambda(\mathcal C_c)>(1-\varepsilon)^2\},
\quad0<\varepsilon<1,
\]

but a concentration count alone supplies no lower bound on the corresponding small eigenvalues or a source's inverse energy.

## Actual canonical object

The physical Hilbert space on the shaped cutoff is

\[
\mathcal H_C=\bigoplus_{|J|<2C}
L^2((|J|,C+J^2/(4C)),d\omega_J),
\]

with \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\). Its positive operator is \(P_C=I+\mathcal R_C\), where

\[
\begin{aligned}
\mathcal R_{jJ}(e,E)
={}&2\mathbf1_{jJ\ne0}Z_{j,J}(1/2)
+12\mathbf1_{j=J=0}\sqrt{eE}\\
&+2\sum_{s\ge1}\frac{S(j,J;s)}s
\left[
\cos\left(\frac{2\pi\sqrt{(E+J)(e+j)}}s\right)
\cos\left(\frac{2\pi\sqrt{(E-J)(e-j)}}s\right)-1
\right].
\end{aligned}
\tag{5}
\]

The continued Kloosterman coefficient is included. The rank correction is part of the continuum kernel; it is not a threshold atom. The sum couples different spins and all arithmetic denominators. It is not one radial Bessel kernel under a change of energy measure.

There are two distinct genuine Hankel objects in the existing arguments:

| Object | Hilbert measure and reduction | Cutoff scale | Established role |
| --- | --- | --- | --- |
| Auxiliary thermal transform | \(2\pi J_0(4\pi\sqrt{Ee})\) on \(L^2(dE)\); set \(E=r^2\) | Order zero, parameter \(4\pi B\) | Produces thermal null witnesses repeated across spin rows |
| Actual scalar rank-corrected block | Scalar \(L^2(dE/E)\), arithmetic Mellin intertwiner, then \(E=r^4\) | Order three, parameter \(4\pi\sqrt{2B}\) | Gives the inherited scalar inverse estimate |
| Full canonical compression or shell Schur operator | Spin direct sum with the weights above | No identified fixed-order Hankel parameter | Requires the coupled canonical analysis |

The first row does not identify the canonical scalar kernel. The identity \((I+\mathcal R)V=0\) for admissible thermal vectors \(V_J(E)=v(E)\) gives a family of null tests. It does not identify a unitary map onto the whole canonical space, establish completeness of these directions, or compare all shell eigenvalues.

## Existing scalar transfer and its obstruction

The actual global scalar involution \(\mathsf K\) has Mellin-reflection multiplier

\[
m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)}
=\frac{d(s)}{d(-s)}h_3(s),
\quad
d(s)=\frac{2s}{1+2s}\zeta(1+2s).
\]

The order-three transform has symbol \(h_3\). The arithmetic multiplier \(\mathcal D\) is generally unbounded on the unweighted Mellin Hilbert space. Its inverse preserves upper support on the regularity class proved in round 16, and one has the domain-correct relation

\[
g+\mathsf H_3g=\mathcal D^{-1}(f+\mathsf Kf),
\qquad g=\mathcal D^{-1}f.
\]

This is not a unitary equivalence of truncated operators. In particular, \(\mathcal D^{-1}\) need not commute with the cutoff. Round 16 combines this relation with fractional Sobolev estimates for actual low eigenvectors and proves

\[
\log\|(I+\chi_B\mathsf K\chi_B)^{-1}\|=\Theta(\sqrt B),
\qquad
\|(I+\chi_B\mathsf K\chi_B)^{-1}\|\le e^{300\sqrt B}.
\]

The explicit upper bound holds for \(B\ge1000\); the Θ statement is asymptotic as \(B\to\infty\).

By contrast, the complete shaped inverse has logarithmic rate \(8\pi B\). The scalar elimination result assigns that linear-B difficulty to the coupled spinning residual. Consequently a sharper fixed-order scalar prolate count does not by itself control the dangerous full-spin directions.

There is an additional structural obstruction to treating the full \(\mathcal R\) as a Hankel involution. Its scalar block is already a unitary involution on the complete scalar axis, and the inherited mixed scalar/spinning map is nonzero. A self-adjoint contraction with a unitary diagonal block must have zero off-diagonal block: applying it to a scalar vector gives squared norm \(\|\mathsf Kf\|^2+\|C^*f\|^2\le\|f\|^2\). Thus no full self-adjoint contraction agreeing with these blocks can be the proposed transform. This does not rule out a different comparison theorem, but it rules out the most direct involution identification.

The automorphic Gram representation is also not a time-band projection. It involves cusp and Eisenstein feature pairings weighted by \(\pi/[r\sinh(\pi r)]\), after the constant-mode correction. Positivity of that form does not make its analysis map isometric or its cutoff image an orthogonal Hankel band. In the existing scalar-elimination formula, the range projection is the projection onto \(\operatorname{ran}(\sqrt2\Pi_+\chi_B)\), an arithmetic range, not a spectral interval cutoff. A further nonnegative Gram residual remains. These facts identify the missing operator comparison precisely.

## Canonical small-mode count

Here is a bound that does not require any prolate identification. Suppose C≥1 and the inherited kernel and positivity premises hold. From the actual full-spin bound,

\[
|\mathcal R_{jJ}(e,E)|
\le D_0(1+\log(2C))\sqrt{eE}
\qquad ((e,j),(E,J)\in\Omega_C),
\]

and \(\int_{\Omega_C}E\,d\omega\le N(2C)\le12C^2\), one obtains

\[
\|\mathcal R_C\|_{\mathrm{HS}}^2
\le144D_0^2C^4(1+\log(2C))^2.
\tag{6}
\]

The scalar reference mass is infinite at zero, but the retained factor eE makes this double integral finite. Spin-edge singularities are handled by the cumulative moment bound. Therefore \(P_C=I+\mathcal R_C\) is identity plus compact self-adjoint. Every eigenvalue below ε<1 corresponds to an eigenvalue of \(\mathcal R_C\) with modulus greater than 1−ε, giving

\[
N_\varepsilon(P_C)
\le\frac{\|\mathcal R_C\|_{\mathrm{HS}}^2}{(1-\varepsilon)^2}.
\tag{7}
\]

For the decomposition \(\mathcal H_C=\mathcal H_B\oplus\mathcal H_A\), write

\[
P_C=\begin{pmatrix}P_B&K\\K^*&D\end{pmatrix},
\qquad S_{B,C}=D-K^*P_B^{-1}K.
\]

The shell operator is also identity plus compact, positive and invertible at fixed cutoffs. Its compensated lift

\[
T\eta=(-P_B^{-1}K\eta,\eta)
\]

is injective and satisfies

\[
\langle T\eta,P_CT\eta\rangle
=\langle\eta,S_{B,C}\eta\rangle,
\qquad\|T\eta\|\ge\|\eta\|.
\]

Hence any shell subspace with Rayleigh quotient below ε lifts to an equally dimensional full subspace with Rayleigh quotient below ε. Min–max gives \(N_\varepsilon(S_{B,C})\le N_\varepsilon(P_C)\), proving (1). This direction is important: no exponentially large factor from \(P_B^{-1}\) enters the count.

For every moving threshold \(0<\varepsilon_C\le1/2\), (1) gives the uniform simpler bound

\[
N_{\varepsilon_C}(S_{B,C})
\le576D_0^2C^4(1+\log(2C))^2.
\tag{8}
\]

At C=γa it is O(a⁴ log²a), with fixed γ. The constants are coarse, and this does not establish a sharp asymptotic number or locate the eigenspace. The proof was independently checked, including the Schur min–max direction.

## Finite-rank refinement

The count has a sharper alternative whenever an analytic finite-rank approximation is available. Suppose \(F_C\) has rank r and

\[
\|\mathcal R_C-F_C\|\le\delta<1.
\]

On \(\ker F_C\), which has codimension at most r, \(P_C\ge(1-\delta)I\) in quadratic form. Consequently

\[
\boxed{N_\varepsilon(S_{B,C})\le r
\qquad(0<\varepsilon<1-\delta).}
\tag{8a}
\]

This counting argument does not require F to be self-adjoint; it uses only its kernel and the norm error. Symmetrization remains useful for subsequent spectral calculations. For counting all eigenvalues below a threshold at most 1/2, a constant error δ<1/2 already suffices. Exponential approximation accuracy is needed for an inverse approximation, not for this count.

The full operator-norm estimate is supplied by the independently proved [operator compression theorem](operator-compression.md), equation (4). With \(D=2C\), its row Taylor approximation \(F_N\) satisfies

\[
\|\mathcal R_C-F_N\|\le\tau_N
=\frac{\sqrt{1+2D\log(2D)}}{999}e^{12700D}1000^{-N},
\qquad
\operatorname{rank}F_N\le(2D+1)(N+1).
\]

Choose N so that \(\tau_N\le1/4\). Then \(N=O(C)\), and (8a) proves

\[
\boxed{N_\varepsilon(S_{B,C})\le(4C+1)(N+1)=O(C^2)
\qquad(0<\varepsilon\le1/2).}
\tag{8b}
\]

The raw approximation rank suffices; symmetrization does not double this bound. More generally, operator error at most δ requires degree \(O(C+\log(1/\delta))\) and rank \(O(C[C+\log(1/\delta)])\). The rank is \(O(C^2)\) when \(\log(1/\delta)=O(C)\), including fixed positive δ or \(\delta=e^{-qC}\) for fixed \(q>0\). This improves the Hilbert–Schmidt fallback (8) without importing a prolate theorem. The analytic norm estimate is supplied separately by the cited theorem; the min–max argument (8a) alone neither proves that estimate nor identifies the shell's bad eigenvectors.

## Energy after spectral matching

Let \(\Pi_\varepsilon=\mathbf1_{(0,\varepsilon)}(S_{B,C})\) and let \(\underline m_C>0\) be any proved lower bound for \(P_C\). The same lift identity gives \(S_{B,C}\ge\underline m_CI\). Spectral calculus consequently proves, for every shell numerator h,

\[
\boxed{
\langle h,S_{B,C}^{-1}h\rangle
\le\underline m_C^{-1}\|\Pi_\varepsilon h\|^2
+\varepsilon^{-1}\|(I-\Pi_\varepsilon)h\|^2.}
\tag{9}
\]

For the spatial problem, \(h=r-g\). Exact matching of all bad-mode moments, counted by (1) or more sharply by (8b) when \(\varepsilon\le1/2\), gives the energy bound \(\varepsilon^{-1}\|r-g\|^2\). Approximate matching to error δ in Hilbert norm costs at most \(\delta^2/\underline m_C\) in addition. One may use the inherited \(\underline m_C=e^{-50.6C}\) for sufficiently large C, or the sharp inverse-rate family giving \(e^{-(8\pi+o(1))C}\) on the exponential scale.

This is an exact spectral reduction, not a feasibility argument for those moments under \(|r|\le\varepsilon_0H\) and the threshold equation. Counts alone cannot bound the inverse energy: even one small eigenvalue \(e^{-LC}\) produces energy \(e^{LC}\) for a unit source along its eigenvector, and no such cost for a source orthogonal to it. The relevant source projections and their compatibility with the pointwise reserve must still be estimated.

## Precise transfer gap

A prolate route would need an intertwiner or two-sided form comparison for the actual shell operator, including the full spin sum and shaped cutoffs. It must identify whether the model is a concentration operator, its complement, or a signed transform; the spectral end and the factor c in (3) cannot be left implicit. It must then control source projections and the physical weighted norm, not just eigenvalue counts.

The existing ingredients fall short in specific ways:

* The thermal order-zero map produces useful test vectors but has no proved completeness or uniform norm comparison onto the shell's bad spectral space. Standard concentration is unweighted L² leakage; the canonical closure and exterior estimates also require endpoint vanishing and weighted tail control. These are separate hypotheses.
* The scalar arithmetic intertwiner is unbounded, preserves only upper support, and already requires regularity estimates to transfer even coercivity. Eigenvalue counts do not transfer through it without corresponding uniform subspace estimates.
* The full continued Kloosterman constant is not one fixed rank correction: on expanding cutoffs its spin-matrix rank can grow with the number of rows. Mixed-spin terms and the infinite denominator sum remain. The explicit scalar rank-one correction alone can change a finite-threshold spectral count by at most one.
* A polynomial approximation error is insufficient to transfer exponentially small eigenvalues by a norm perturbation argument. One needs error on the relevant exponential scale or a suitable one-sided form inequality. Passing through a Schur complement also exposes the large low inverse and can amplify approximation errors.

The current usable conclusion is therefore (8b) and (9), with (1) as an independent fallback: there are at most \(O(C^2)\) canonical modes below any threshold \(0<\varepsilon\le1/2\), and their complete spectral matching would control the inverse energy. No theorem presently identifies those modes with a prolate basis or proves that the required matching fits the positivity reserve. That is the transfer problem to solve before importing a concentration count into a κ construction.
