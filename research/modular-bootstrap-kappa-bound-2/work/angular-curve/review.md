# Independent review of the angular-curve obstruction

This review checks [mandatory low bulk](low-bulk.md) and the [Fourier seam obstruction](fourier-seam.md) against the [target problem](../../input/problem.md). Both pass in their stated scope. The first is an actual-vacuum necessary condition for a positive spectrum satisfying one complete local angular crossing curve. The second obstructs a particular infinite Fourier perturbation argument. Neither establishes full modularity, constructs a target spectrum, or determines \(\kappa_*\).

The low-bulk and Fourier sections below were written by the independent agent `prefix_cone_review`, which also authored the [signed counterexample](curve-rigidity.md). The final section records a separate audit of that counterexample by the coordinating agent, which did not author it.

## Low-bulk proof

The hypotheses suffice as written. Purity and one cap \(P(s)<\infty\), with \(s<1/2\), give a positive exponential margin for all derivatives in a complex neighborhood of each relevant point. On the closed segment \(x+i/2\), \(|x|\le1/2\), the warm height is \(1/2\) and the transformed height lies between \(1\) and \(2\). Thus crossing on any open subinterval extends to neighborhoods of both endpoints along the line. No convergence at arbitrarily small height, or continuation to the entire real horizontal line, is used.

The cocycle identity

\[
R(TSz)=R(T^{-1}z)-R(z)
\]

follows directly from T invariance and \(STS=T^{-1}ST^{-1}\). Near \(1/2+i/2\), both residuals on its right side vanish. This gives the first circle through \(i\); \(R(Sz)=-R(z)\) gives the second. Both circles are regular, have distinct germs, and meet only at \(i\) locally. Real-analytic division is therefore legitimate even though they are tangent: after dividing by the first defining function, the quotient vanishes on the second circle away from \(i\), and continuity includes \(i\). The factorization is valid for a complex-valued residual.

On the thermal axis the product of the two circle equations is \((y-1)^4\). Oddness under \(t\mapsto-t\), with \(y=e^t\), raises the residual order to at least five. Consequently the first and third thermal derivatives vanish. This uses neither parity nor reality away from the thermal axis.

The positive moment argument has the correct signs. In particular,

\[
D^r(\sqrt y\,e^{-xy})\big|_{y=1}=-q_r(x)e^{-x},
\qquad
\frac{q_3(x)}{q_1(x)}
=x^2-4x+\frac54+\frac1{2(x-1/2)}.
\]

This ratio increases for \(x\ge3\). Under the contradictory hypothesis that the remainder is supported above \(H\ge1\), its first-moment kernel is strictly positive, and the ratio of remainder moments is a positive weighted average. The proof separately establishes \(B_1>0\), excluding an empty remainder.

The explicit constants also pass. The bounds on \(m_1,m_2,m_3\) give the displayed upper bound for \(V_3\), and

\[
\frac{V_3}{V_1}<L=\alpha^2+5\alpha+3,
\qquad
V_1>L+7,\qquad \alpha=2\pi a>6.
\]

The removed unit contributes less than \(1\) to the first kernel and less than \(6\) in absolute value to the third. Hence \(B_3/B_1<L+1\). In contrast, a remainder above \(a+1\) would give

\[
\frac{B_3}{B_1}
\ge\Phi(2\pi(a+1))
>\alpha^2+8\alpha+13,
\]

which is incompatible with that upper bound. All inequalities hold for every real \(a\ge1\).

The asymptotic threshold is also correct:

\[
C_0=\frac2\pi+\frac{2e^{-2\pi}}{1-e^{-2\pi}}.
\]

For any fixed \(C>C_0\), the remainder must have mass below \(a+C\) for all sufficiently large real \(a\), uniformly over the removed energy \(b>0\). The displayed absolute bounds on both removed-unit kernels make this uniformity explicit. The resulting change in \(V_3/V_1\) after unit removal is \(O(\alpha e^{-\alpha})\), uniformly in \(b\). The initially one-sided first-kernel bound was sufficient for the fixed-\(a\) proof and has been strengthened in the final manuscript to display this uniform control directly.

An arbitrary integer spin on the removed unit causes no change to these thermal formulas. Only one copy is removed, so a second copy at the same energy belongs to the remainder. The conclusion is about remaining multiplicity, not the second distinct energy. Positive real measures with a removable unit also satisfy the argument; integer multiplicity is not required.

The saddle discussion is correctly limited to the displayed Cardy-exponent model. Convexity gives \(E/a\ge v^{-2}\), so at \(v=1/2\) a unit pin plus only such \(E\ge4a\) atoms violates the proved low-bulk condition. This does not identify the exact fixed-\(a\) Fourier-density saddle or exclude constructions that introduce the required lower bulk.

## Fourier seam proof

The endpoint integration-by-parts coefficient is correct:

\[
\widehat f(n)
=\frac{f'(1/2)(-1)^n}{2\pi^2n^2}+O_f(n^{-4})
\]

for even \(C^4\) functions. The actual cold vacuum has a negative endpoint derivative for sufficiently large fixed \(a\). Its warm-vacuum and scalar-pin corrections do not remove that sign: the former has zero endpoint derivative, and the latter is exponentially smaller relative to the cold vacuum. The claim correctly fixes such an \(a\) before sending spin to infinity.

The positive continuous-density asymptotic has the stated normalization:

\[
p_{a,v}(n)\sim
\frac{e^{-3\pi a/(2v)}}{2\sqrt v}(1-e^{-\pi/v})
\,|n|^{-1/2}
e^{-2\pi v|n|+2\pi\sqrt{2a|n|}}.
\]

It follows from the supplied exact density and dominated convergence at fixed \(a>2\). In particular, its exponential tail is eventually smaller than the interval endpoint contribution, despite the latter's exponentially small size as a function of \(a\). Thus the relative periodization-error bound fails in the claimed infinite coefficient space.

The normalized scalar cold column has the stated endpoint derivative and alternating \(n^{-2}\) tail. A general spin column can already have a value mismatch and an \(n^{-1}\) tail. The stronger argument covering exceptional columns is also valid: matching every derivative would analytically identify the column with its translate, making it globally periodic, whereas the column is nonzero and tends to zero at both infinities. Some finite-order mismatch must remain. Hence no individual cold column belongs to a coefficient space with an exponentially decaying reference weight after applying the raw operator.

Finally, the cold primary asymptotic is \(e^{2\pi vE}/|x|+O(|x|^{-2})\). Its eventually positive real part makes direct integer periodization diverge logarithmically. The vacuum instead decays as \(|x|^{-3}\) because of its null-state factor, so its convergent periodization does not supply a periodization scheme for the primary operator.

These are obstructions to treating the raw source and cold operator as uniformly small relative perturbations. They do not rule out cancellation of all endpoint mismatches in the complete positive crossing equation. The manuscript preserves that distinction throughout.


## Independent counterexample review

The coordinating agent independently read the complete signed-counterexample derivation, including the final fifth-derivative calculation. It passes in the stated ordinary signed-measure class.

The chiral transform is holomorphic on the product of two upper half-planes because purity bounds its absolute integrand by the thermal kernel at the smaller imaginary height. The square-root factor has the stated right-half-plane branch. Composing both arguments with S preserves the strip used for the one-variable identity theorem. This justifies interval-to-entire-line continuation under absolute convergence at every positive temperature; it does not assert a two-variable identity.

The Bessel inverse normalization was checked directly from equation (7): with \(L=2\pi\), \(c=1/(2v)\), and \(E=-u/(2\pi)\), the density coefficient is exactly \(-\pi/(2v)\), its exponential is \(e^{\pi E/v}\), and the two endpoint atom coefficients are those displayed. The density has finite endpoint limits and is nonzero on a neighborhood of an endpoint. The energy translation creates pure support and a nonzero lowest atom at energy \(b\); the translated copy with lower endpoint \(b+d\) cannot cancel it. Thus the example is an ordinary finite signed measure with a genuine continuous component, rather than a distributional construction.

The two independent zero factors make the reduced transform vanish both on the warm horizontal line and on its S-image circle. The small-height thermal expansion has a nonzero polynomial term, while the S-transformed side decays exponentially by the positive gap. This proves failure of full S invariance. At height \(1/2\), expanding the circle factor to fourth order and substituting \(y=e^t\) gives the displayed fifth-order residual coefficient \(-\pi^2[P'(1)+2P(1)]\). The bound \(2\pi d/(e^{\pi d}-1)<2\), together with \(A>1\), proves that this coefficient is nonzero.

The example supplies neither positive multiplicities nor discreteness nor the prescribed vacuum. Its role is limited to disproving propagation from the bare analytic and modular-group assumptions in this relaxation. The positive discrete integer question remains open in both the manuscript and the README. The actual-vacuum low-bulk theorem and the signed propagation counterexample therefore have distinct, correctly stated hypotheses.

The coordinating agent also checked the Fourier density normalization independently using the exact Laplace transform of \(\rho_a\). Final Markdown link and mathematical-delimiter checks passed for all five files. No numerical check is being used in place of the analytic proofs above.
