# Independent review

Date: 2026-09-29. Reviewer: `mixture_review`, independently assigned the proposed theorem before the final report was written. Verdict: **passed** for the scope stated in [REPORT.md](REPORT.md).

The review read the unit entry and full problem, checked the original complete kernel in the [parity report](../../angular-obstruction/parity/REPORT.md), independently derived the radial expansion and both leading coefficients, and inspected the integrated report, [verification script](verify.py), and [saved result](verification.json).

* The physical coefficient vanishes exactly at spins zero and one. The cusp sign is positive at spin zero and negative at spin one, with normalization (r_i/2); the zero-cusp coefficient has normalization (-r_i).
* At the smallest cusp rate (m>0), an asymmetric minimizer supplies a positive quadratic coefficient in (H_\rho\). Choosing spin one makes its contribution strictly negative. Symmetric minimizers tied at the same rate have lower polynomial degree and cannot cancel it.
* If every minimizer is symmetric, the exact scalar expression is (H_\rho(T,T;z,z)=-4\rho T/z^3+z^{-2}-1\). Choosing spin zero gives the strictly negative linear coefficient in the report.
* Every zero-cusp rate is at least (4m). Finiteness ensures all other cusp rates are strictly separated from (m), so the omitted terms are exponentially negligible. Positive weights prevent cancellation of the leading coefficient in either case.
* Both rays satisfy integer spin and strict purity for (T>0), and exceed any fixed finite gap. No temperature-product restriction is needed. Parameter-dependent weights and temperatures are covered pointwise after fixing those parameters; no uniform tail threshold is asserted.

The verification command in the report was independently replayed and exited zero. Its output agrees with the saved result. The exact derivative check verifies the radial polynomial, and the five numerical cases exercise both branches and a mixed symmetry rate tie. That tied example is positive at (T=10) and negative at (T=100,1000), consistently with eventual, rather than immediate, negativity. Numerical sampling is correctly described as an implementation check; the analytic argument supplies the full quantifiers.

No mathematical defect or integration mismatch was found. The limitation is preserved: this obstructs coefficientwise nonnegative certificates built from finite positive combinations of this fixed second-order kernel. It neither excludes modular spectra nor changes a bound on κ, and establishes nothing about signed or infinite mixtures or general polynomial filters.
