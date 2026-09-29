# Integer prefix extension

## Result

This batch provides a concrete sufficient extension mechanism and identifies why it is not yet an all-stage construction. A positive density reserve on specified integer-spin sectors can correct cumulative rounding of a nearby energy shell while preserving a finite set of full crossing observations and one thermal value exactly. Its conditioning bound follows explicitly from a discrete Fourier transform and a packet Vandermonde matrix.

There are also two obstructions with different scopes. Downward rounding can destroy positive-tail feasibility even for an actual two-sample vacuum-feasible source with the exact gap pin and canonical cap. Separately, a finite spectral family with identical old observations forces an exponentially increasing cost for correction above a delayed cutoff. The latter family's common old values need not be the vacuum targets, and its weights are real.

No exact integer modular spectrum or improvement of the established \(\kappa\) interval is obtained. The missing premise is a sequence of vacuum-feasible reserves with sufficiently small residuals whenever new observations are introduced.

## Reading

| File | Content |
| --- | --- |
| [frame.md](frame.md) | Explicit physical reservoir frame, cap-preserving correction theorem, shell-rounding bound, and observation-count scaling. |
| [obstruction.md](obstruction.md) | Actual vacuum-feasible bad-rounding source and exponential upper bounds on physical tail-cone interior radius. |
| [schedule.md](schedule.md) | New-observation budget, exact physical moment-null residual family, and necessary cutoff-versus-observation-count inequality. |
| [certify_frame.py](certify_frame.py) | Reproducible Arb certificate for one physical finite reservoir. |
| [frame-certificate.json](frame-certificate.json) | Certified interval output and verifier hash. |
| [review.md](review.md) | Independent combined mathematical review and certificate replay. |

The starting point is the [integer-prefix reduction](../transport-lift/prefix-reduction.md). This batch keeps its exact shifted energy, arbitrary integer-spin pure support, unit gap pin, and absolute full-crossing conventions. The vacuum cancels in correction differences; it is retained in the actual-vacuum counterexample.

## Concrete certificate

The verifier uses \(s=1/4\), cutoff \(H=100\), and shell \((99,100]\). Its reserve consists of a density of at least \(20{,}000{,}000\) in each of the five spin rows \(J=-2,-1,0,1,2\), over \(E\in(100,403/4)\). Three packets of width \(1/4\) are used in each row.

The observed points are \(z=-1/w\), where

\[
w=\frac j5+iv,\qquad
j=-2,-1,0,1,2,\qquad
v\in\left\{\frac12,\frac23\right\}.
\]

Reality relates the \(j\) and \(-j\) observations by conjugation; it does not require parity of the spectrum. These give ten independent real crossing constraints. Adding the thermal coordinate yields an \(11\times15\) real correction matrix.

At 1024-bit precision, interval arithmetic proves

\[
\sigma_{\min}>0.0042990939,\qquad
\|\text{shell residual}\|_Y<31424.84,
\qquad
\|\text{density correction}\|_2<7{,}309{,}643<10{,}000{,}000.
\]

The reserve therefore retains at least half its original density after correcting arbitrary cumulative downward rounding of that shell. This applies to any positive real candidate with an integer prefix through \(99\), a protected gap atom below \(99\), and the stated reserve. It preserves the candidate's original ten crossing values and its thermal value exactly; those crossing values are zero only when the input candidate was already feasible at these samples.

The stated reserve itself costs less than \(2.663\times10^{-61}\) in the \(s=1/4\) thermal transform. This small cost is an arithmetic fact about a high-energy reserve, not a proof that it can be inserted into a modularly feasible candidate.

For certification, the script forms \(G=AA^\mathsf T\), proves its determinant is positive, and bounds \(\|G^{-1}\|_2\) by the maximum absolute row sum. Since \(G\) is a Gram matrix, this gives a rigorous lower bound for \(\sigma_{\min}(A)\). The least-norm correction then bounds every packet's density change by its Euclidean norm. Shell estimates account for every allowed spin, not only the five reserve spins.

Replay from the repository root:

~~~sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-extension/certify_frame.py
~~~

## Scale and limitation

The general frame permits \(N=O(\sqrt H)\) radial observations and \(M_{\rm ang}=O(H)\) angular observations when a uniform reserve of density at least \(A_\rho e^{c_\rho\sqrt H}\) is available across those spin sectors. Its \(O(H^{3/2})\) total observation count is a finite-shell guarantee. It does not bound residuals at observations added later.

The schedule note gives the distinction quantitatively. There are positive real spectra with the same cap and \(n\) old physical observations whose difference at \(3i\) is at least \(c_b e^{-C_0n}\). Reproducing that difference above cutoff \(H\) costs at least

\[
\frac{c_b}{\sqrt3+1/\sqrt3}
e^{\pi H/6-C_0n}
\]

in weighted total variation. A uniformly capped tail therefore cannot cover this whole family when \(H/n\to\infty\). Special residual structure from vacuum feasibility could evade the obstruction; it has not been supplied here. One-cap reserves with faster density growth also remain possible, subject to the explicit budget inequalities in the schedule note.
