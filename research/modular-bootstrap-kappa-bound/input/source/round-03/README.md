# Kappa optimization — new inverse and anchor bounds

Main result: an explicit finite tuple with kappa = 8.5e-9; an open sufficient-range endpoint approximately 8.538029984432845e-9 after optimizing the new auxiliary inequalities. These improve a sufficient range, not an upper obstruction on the construction.

Read `analysis.md` for the derivations, source blob identities, exact scope, and limitations.

Run using Python 3.10 or later, with no third-party packages:

```sh
python verify_round3.py --verify
```

To regenerate the saved certificate:

```sh
python verify_round3.py
```

`rational_intervals.py` provides exact rational enclosures. `verification.json` records 102 passing checks. Numerical checks support the analytic proofs; they do not formally prove the canonical kernel, the foundational positive-compression theorem, or a full spectrum.

No network access, repository modification, spectrum calculation, or transfer of previously computed levels is performed by these files.
