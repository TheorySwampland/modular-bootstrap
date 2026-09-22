# Review of the containing Markov moment space

Date: 2026-09-23. Two independent full reads of [ambient-moment-cost.md](../output/ambient-moment-cost.md), equations (1)–(22), passed. The same mixed cost bound holds on the complete constrained Markov tensor space, with the stated Hilbert interpretation and actual all-spin source. The only correction requested was the missing TeX delimiter command in equation (6), which was fixed before freezing.

## Dimension and Hilbert audit

The unrestricted polynomial-pair map has dimension \(3L+2\), since the Stieltjes function has infinitely many poles and is not rational. The L clearing-point jet conditions are independent by varying \(p=1,x,\ldots,x^{L-1}\), with q=0. The physical-origin constraint is independent because \(p=x^L,q=0\) gives the nonzero value \(F_0(1)\) while satisfying every clearing-point condition. Thus

\[
\dim\mathcal E_L=2L+2,
\qquad\dim\mathcal E_L^{(0)}=2L+1.
\]

The clearing-point zero makes the entire numerator \(pF_0+qF_1\) divisible by \(x^L\). This gives a regular interior analytic continuation through E=C. The zero extension is not asserted to be analytic across that cutoff. Its jump is harmless for the Hilbert norm.

At the physical scalar origin, only \(f_0\) remains and is \(O(E)\), which is square integrable against \(dE/E\). Every nonzero integer-spin row starts at \(E\ge1\), with an integrable square-root opening. The functions are bounded through the upper cutoff and only finitely many spin rows remain. Both reviewers confirmed membership in \(\mathcal H_C\).

Physical restriction preserves independence. The rows \(J=0,1,\ldots,K\) share the interval \(K<E<C\); zero Hilbert restriction implies analytic vanishing there. The Vandermonde matrix in \(0^2,1^2,\ldots,K^2\) sets every energy coefficient to zero. Therefore

\[
\dim\mathcal V_{\rm amb}=2L_s+1+K(2L_a+2)
\]

is exact. Under the stated floors and \(a\ge1024\), it expands to

\[
14m^2+132m+2T+67,
\qquad m=\lfloor a/256\rfloor.
\]

Its dimension divided by the previous union dimension tends to fourteen. This is an exact dimension comparison, not a numerical rank inference.

## Cost and source audit

The scalar positive-determinant interpolation theorem already applies to the whole constrained Markov space with its clearing-point and physical-origin zeros. The angular tensor estimate likewise applies to every energy coefficient in \(\mathcal E_{L_a}\), with spin degree at most \(2K\). Neither estimate requires nullness or membership in the smaller generator family.

The actual-source bound retains all physical spins and the full signed vacuum numerator. In particular, the scalar restriction is evaluated against the entire source rather than just the scalar source row. No leading-source or point-evaluation substitution occurs.

The denominator is the norm of the complete test f on the mixed reserve. The comparison

\[
\mathcal D_a(g)\le\mathcal D_p(f)+4K\mathcal D_s(f_0)
\]

uses both \(H_J\le H_0\) and the physical row-measure ratio less than two. Thus arbitrary cancellations in the full containing space are controlled, with the unchanged bound \(A_s+4KA_a\). K=0 is treated by its scalar term alone.

Both reviews checked the weighted Hahn–Banach step, the matching sign, support, endpoint convention and optional spin symmetrization. The same strict rate \(<-3/80\) follows because the constants and degree parameters are unchanged. The finite arithmetic certificates already retained for the preceding scalar and two-variable estimates remain the source of these constants; no new numerical approximation was used here.

## Original-row and rank audit

The exact differential module is polynomial in \(J^2\). Its degree and zero constraints hold coefficientwise, giving the precise inclusion

\[
\mathbf1_{E<C}\mathcal M_{\rm old}\subset\mathcal V_{\rm amb}.
\]

This is not an inclusion of the old global Hilbert rows. Their nonzero-spin tails can remain on parts of \(\Omega_C\) above E=C, where the ambient rows vanish. Zero extension therefore gives no global modular-null identity and no projector-order comparison with the original full mixed space.

The actual source and constructed outputs are supported below C. Hence pairing an original row with the numerator equals pairing its interior trace, which preserves every original moment exactly. Global rows can be retained alongside the ambient tests in a later Gram calculation, but their Hilbert tails cannot be silently discarded from that calculation.

The binomial rank lift preserves every ambient test on its support because the test is polynomial in spin of degree at most \(2K\). Its relative reserve estimate is used only in the already proved regime \(K=\lfloor a/256\rfloor\), \(a\ge200\). The scalar support condition on the input r permits its nonzero spinning rows, so the preceding ambient output is an admissible input to that correction. The added rank moment and unchanged cost exponent therefore follow.

## Verdict

The independent verdict is PASS for the complete containing-space moment fit, its exact dimension, preservation of original pairings and the optional rank constraint. It supplies no full inverse-energy estimate, dangerous-mode completeness result or true threshold cancellation. The Hilbert-space distinctions are explicit and necessary.
