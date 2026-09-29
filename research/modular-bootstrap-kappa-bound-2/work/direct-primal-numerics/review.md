# Independent numerical review

A separate review agent read the unit entry, target problem, and final scripts in this directory. The reviewer replayed [certify.py](certify.py) with file writes intercepted and confirmed that it regenerated both saved certificate objects exactly, including the fixed rational 18-point manifest and the independently certified failure at \(\tau=1/2+6i/5\).

## Verified claim

* Both candidate CSV files contain 19 rows representing 36 distinct signed-spin primary points, with no duplicated points.
* The first scalar has multiplicity one at the exact gap \(6\) or \(241/40\). Every multiplicity is a positive integer and every point obeys \(E\ge|J|\).
* The bulk energy maxima are 820 and 824, maximum absolute spins are 97 and 98, and largest per-sign multiplicities have 865 and 869 decimal digits.
* The reduced vacuum normalization, parity-pair factor, rational \(S\)-image coordinates, and high-precision inclusion of the gap pin are correct.
* The Arb fitted absolute residual bounds are below \(7.006\times10^{-19}\) and \(6.695\times10^{-19}\), respectively.
* The verifier also proves an absolute crossing failure greater than \(10^{115}\) at the specified unfitted point for both candidates.

The reviewer additionally noted that even the tiny fitted residual intervals exclude zero. Thus these explicit finite candidates are demonstrably nonmodular; no existence claim for \(\mathcal U_c\) follows.

## Correction and limitation

The reviewer corrected one explanatory wording issue in the report: the **multiplicity variable** is divided by the Cardy reference weight; the associated kernel column is multiplied by that weight. The implementation already used the correct operation.

The review emphasized that row-scaled errors alone can conceal off-axis crossing defects, the unit pin is invisible at ordinary floating-point precision, and parity is an extra ansatz rather than a target requirement. The final certificate avoids these problems by evaluating the exact integer CSV at exact rational parameters with interval arithmetic and by reporting absolute residuals and explicit failure evidence.

The parent research agent independently replayed the strengthened certificate successfully. No claim about increasing the fitted sample set indefinitely, exact full modularity, or improvement of \(\kappa_*\) was approved by this review.
