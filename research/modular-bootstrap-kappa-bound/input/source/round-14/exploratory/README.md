# Exploratory only

None of these results is used to claim a larger kappa or an all-spin estimate.

- `make_witness.py` and `make_inverse_witness.py` select rational trial data using mpmath. The recorded data are subsequently checked by separate standard-library rational verifiers, including all function-space remainders.
- `mellin_cross_checks.py` numerically checks the analytic identities. Its samples are not their proof.
- `scalar_highprecision.py` is a scalar Nyström probe. It has no discretization-error certificate. The old 70-digit run in `scalar80_insufficient_precision_at_B12.txt` contains spurious negative values from cancellation at B=12; `scalar96_precise.txt` is the corrected 180-digit diagnostic. Neither is a certified operator calculation. The rational full-space calculation in the root directory is separate.
- `moment_cost.py` explores an optimistic scalar moment-relocation rate. Its degree bound and complex continuation surrogate are not established for the full construction; no optimizer output is a feasibility/nonexistence certificate. Its unused fourth parameter is retained as harmless exploratory bookkeeping and does not affect the rate.
