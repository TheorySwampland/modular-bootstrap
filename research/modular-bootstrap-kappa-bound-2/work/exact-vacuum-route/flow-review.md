# Independent review of square-root spectral flow

**Verdict: pass.** Independently reviewed [flow.md](flow.md), including the source normalization, all real coupling cases, descendant counting, and the precise thermal threshold. No correction is required.

Reviewer: `/root/direct_primal_route/eigenmeasure_gap`. The flow source was not edited. This is an analytic and primary-source audit; no numerical experiment is needed for the finite counting bound.

## Source and normalization

Directly checked Aharony–Datta–Giveon–Jiang–Kutasov, [*Modular invariance and uniqueness of \(T\bar T\) deformed CFT*, equations (1.1), (2.19), and Section 4](https://arxiv.org/html/1808.02492). At \(R=1\), substituting \(\ell=\pi\lambda\) in equation (2.19) gives exactly the flow formula in the note. Equation (1.1) transforms the coupling by \(|C\tau+D|^{-2}\); it is not fixed-coupling modular invariance. Section 4 already states the positive-coupling Hagedorn behavior and complex high-energy behavior at negative coupling. The note attributes this known obstruction correctly.

## Elementary thermal argument

The required chiral vacuum has generating function

\[
v_a(\tau)=q^{-c/24}\prod_{n\ge2}(1-q^n)^{-1},
\qquad c=12a+1.
\]

Thus \(d(n)\), the number of partitions into parts at least two, is the exact descendant multiplicity in the stated target class. Balanced left/right levels supply \(d(n)^2\) scalar states with cylinder energy \(2n-c/12\). They are a positive subfamily, so no assumption on the nonvacuum primary spectrum is required.

The \(2^m\) subsets of \(\{2,\ldots,m+1\}\) are distinct partitions even when their total levels coincide. All have level at most \(N_m=m(m+3)/2\), giving \(\sum_{n\le N_m}d(n)\ge2^m\). Cauchy–Schwarz over the \(N_m+1\) levels gives the claimed \(4^m/(N_m+1)\) lower bound for the sum of squares.

For positive \(\ell\), the scalar flow is monotone in the original energy on its real domain. Its value at the top of this finite family is

\[
f_\ell(2N_m-c/12,0)
=\sqrt{2/\ell}\,m+O_{c,\ell}(1).
\]

The logarithm of the partial thermal lower bound therefore equals at least

\[
\bigl(2\log2-\beta\sqrt{2/\ell}\bigr)m
-\log(N_m+1)-O_{c,\ell,\beta}(1).
\]

It tends to positive infinity precisely throughout the sufficient interval asserted in the proposition, \(0<\beta<\sqrt{2\ell}\log2\). This is not presented as the optimal Hagedorn threshold. The equality endpoint is not needed and is not claimed.

The vacuum radicand is \(1-\ell c/6\), so \(\ell>6/c\) fails reality already at the vacuum. For \(0<\ell\le6/c\), every balanced vacuum level is real and the preceding lower bound applies, including the endpoint \(\ell=6/c\). For \(\ell<0\), its scalar radicand tends to negative infinity with level. These cases exhaust nonzero real couplings.

A target partition function has finite full state thermal sum at every positive inverse temperature, because its primary sum is finite and its universal descendant factor is finite there. A finite constant energy shift multiplies the thermal sum by a finite factor and does not cure divergence. Consequently the obstruction is sufficient even without an additional analysis of how the flowed states could reorganize into new Virasoro modules.

The result is scoped to the fixed-coupling state flow in the note. Removing states, altering multiplicities, using a different branch or ultraviolet completion, or making the coupling depend on the torus modulus changes the operation and is not ruled out by this proof. It supplies no universal upper bound on \(\kappa_*\).
