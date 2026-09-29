# Kappa research through round 19

Imported 19 September 2026 from the
[new shared snapshot](https://chatgpt.com/share/6aae9cf8-7d4c-83ee-b3eb-a2ee8428a10f).
This is a comparison of source-reported research, not an independent
mathematical audit. The new material consists of round 18, the separate
no-Theta/half-open comparison, and round 19.

## Current bound and its meaning

The best conditional explicit feasible value reported in this research series
is unchanged:
\[
\boxed{\kappa=0.090169943749,\qquad a_0=10^{16}.}
\]
The sufficient asymptotic range remains
\[
\boxed{0<\kappa<\kappa_{\rm golden}
=\frac{5\sqrt5-11}{2}
=0.090169943749474241\ldots.}
\]
Thus the attainable supremum is at least \(\kappa_{\rm golden}\).
This is not an impossibility bound, and the endpoint itself is not certified
as attained. The distinction already appears in the
[round-13 record](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-upper-bound-2026-09-18/rounds/round-13.md);
all three new reports preserve it.

## Round 18: the full inverse retains a linear exponential cost

The [round-18 analysis](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-upper-bound-2026-09-19/packages/kappa_round18/analysis.md) constructs the
even, all-spin thermal null vector
\[
V_J(E)=p(2\pi E)e^{-2\pi E},\qquad
p(x)=2x^3-9x^2+6x,\qquad E\ge|J|.
\]
Under the inherited canonical modularity, Gram positivity and weighted
energy estimates, its truncated tail gives a lower inverse bound. Combined
with the earlier shaped-domain estimates, the source obtains
\[
4\pi\le
\liminf_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}
\le
\limsup_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}
\le8\pi.
\]
Here \(X_B\) is the full operator on the constant-action region
\[
\Omega_B=\{(E,J):\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\},
\]
its even restriction, or the corresponding spinning Schur complement.
In particular, the source rules out a uniform \(e^{o(B)}\) inverse norm on
these full-spin problems. This does not contradict the scalar inverse's
\(\log\|A_B^{-1}\|=\Theta(\sqrt B)\) result from rounds 14–16.

The explicit estimates include
\[
\|(\mathscr S_B^{\rm even})^{-1}\|
\ge\frac{e^{4\pi B}}{2^{61}B^{10}}\quad(B\ge2),
\qquad
\|P_B^{-1}\|\le10^{162}B^{14}e^{25.134B}\quad(B\ge10^6).
\]
The thermal functional also forces \(q\ge2\pi\) in the proposed class of
uniform weighted repair estimates with polynomial prefactors. It does not
prove that \(q=2\pi\) is attainable or that \(q\ge4\pi\) is necessary.
The source tests the actual gap source and finds a nonzero leading overlap,
but its necessary error bound neither proves nor excludes \(\kappa=0.1\).
The coefficients \(4\pi\) and \(8\pi\) are not claimed to be sharp.

## Comparison: no-Theta initialization and half-open cells

The [comparison note](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-upper-bound-2026-09-19/packages/no_theta_half_open_kappa/comparison.md)
examines repository commit
[67b6f5bd](https://github.com/chimingchang/modular-bootstrap/commit/67b6f5bd1149bdbed1b7e11facae7907c9073142).
It distinguishes the repository's original prescription, which supplies a
symbolic sufficiently small \(\kappa_0\), from transplanting the modifications
into the optimized delayed-gap, constant-action construction.

For the latter variant, the source uses
\[
F_0=F_{\rm MWK}+6\mathcal A_{\Omega_B}
+\mathcal D_{\Omega_B}
\left[-\mathbf1_{0<E\le b}q^{\rm vac}d\omega+\delta_{(b,0)}\right],
\qquad b=\kappa a<B.
\]
The six completed threshold anchors replace the \(6\Theta\) lattice
contribution. A comparison lemma controls their full exterior output by the
existing weighted repair envelope, including the boundary scalar unit.
It preserves the full gap-error estimate, not just its leading exponent.
Removing \(6\Theta\) does not remove the kernel's rank correction.

For half-open cells, the compact selector chooses nodes in
\([\eta,1]\), where
\[
\eta=\frac1{64M_{\rm cell}(k+1)^3}.
\]
It matches the original entire cell's moments, loses only \(1/16\) of the
variation reserve, and adds no \(\eta^{-1}\) factor to the exterior estimate.
This uses the existing
[anchor-only initialization](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-zero-2026-09-16/anchor-only-initialization.md)
and [half-open-cell analysis](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-zero-2026-09-16/half-open-cells.md).

The source therefore reports that the optimized, no-lattice, half-open
variant retains every fixed \(\kappa<\kappa_{\rm golden}\), as well as the
finite tuple above and \(\mathcal E_{\rm gap}<e^{-21000}\), under the stated
analytic premises. It has a unique first scalar:
\[
\widehat E_1=b,\qquad d_{b,0}=1,\qquad\Delta_1=a+b,
\qquad \widehat E>b\text{ for all other nonvacuum primaries}.
\]
This does not identify the true sharp bounds of the two constructions,
transfer the finite parameters automatically to the original long-cell
prescription, or imply that the new selector produces the same spectrum.
The fixed-\(B\) family alone also does not justify a fixed positive kappa
when the cutoff grows with \(a\).

## Round 19: square-root growth of the short-cell degree

The [round-19 analysis](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-upper-bound-2026-09-19/packages/kappa_round19/analysis.md) keeps the shaped
domain for the initial gap opening and uses a rectangular band for each
subsequent short cell:
\[
(L,V],\quad\tfrac12\le V-L\le1,\qquad
\mathcal B_B=\{0<E\le B,\ |J|\le E\},\quad B=L+2.
\]
Its complex-input estimate applies near the cutoff, \(|Z-B|\le4\).
Approximating the complete repair column, including inverse and anchor
terms, preserves the factor \(2^{-k}\) from moment cancellation.
This avoids applying the full worst-case inverse norm after cancellation.

For \(a,L\ge10^6\), the reported sufficient degree and complete per-row budget
are
\[
\boxed{k(L)=\left\lceil6\sqrt{a(L+2)}\right\rceil,}
\qquad
\mathcal E_{\rm cell}
<e^{-0.43\sqrt{a(L+2)}}<\frac1{64}(L+2)^{-4}.
\]
The positivity reserve remains sufficient for integer quadrature and the
half-open selector. At fixed \(a\), the degree grows as \(O(\sqrt L)\) instead
of \(O(L)\). For the inherited finite tuple, the comparison is:

| Quantity | Previous tail | Round-19 tail |
|---|---:|---:|
| Degree rule | \(\lceil64(a+L)\rceil\) | \(\lceil6\sqrt{a(L+2)}\rceil\) |
| First-cell degree | 697,708,763,999,360,000 | 18,016,986,359,999,298 |
| Old/new ratio | — | \(38.72505368\ldots\) |

The source reports \(\log\mathcal E_{\rm first}<-1.43618\times10^{15}\)
for its analytic error upper bound. The ratio is a reduction in a sufficient
degree, not a measured or proved runtime speedup. No actual nodes, mass
ceilings, or complete spectrum were computed.

The repair domains and degree change the construction history. They may
change later masses, endpoints, nodes and the limiting spectrum. These
formulas are not a drop-in parameter change to the adopted numerical instance
or the existing paper.

## Remaining obstacle and verification status

The new local estimate does not apply to the initial gap source. At the
finite tuple, its distance to the protecting boundary is
\[
B_g-b=0.145898033751\,a,
\]
which grows with \(a\), whereas round 19 controls a neighborhood of width four.
The old sufficient gap rate therefore remains
\[
4\pi\sqrt\kappa
+q\sqrt{\beta(\beta-\kappa)}
-4\pi\sqrt\beta,\qquad B_g=\beta a.
\]
A stronger completed-repair upper bound for the macroscopic low-energy
vacuum source is still needed to improve the reported kappa range.

The saved source records report the following checks:

| Package | New arithmetic checks | Selected earlier checks replayed by the source |
|---|---|---|
| Round 18 | 44 at both 128 and 256 bits | Round 16: 44 |
| Comparison | 15 exact rational/interval comparisons | Round 13: 124 |
| Round 19 | 60 at both 128 and 256 bits | Round 10: 110; round 13: 124 |

This import verifies original ZIPs, extracted bytes, upstream hashes,
dependency preservation, message coverage, math spans and local reading
links. It does not repeat those arithmetic runs or independently establish
the canonical kernel, Gram, inverse, complete repair or quadrature premises.
The supplied self-reviews remain source documents, not independent reviews.
