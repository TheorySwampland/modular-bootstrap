# Round 17 research package

Read `analysis.md` for the conditional analytic result, its exact scope and source ledger.

**No new feasible kappa is certified.** The main result identifies the Schur residual as an even-cuspidal Gram form plus scalar-range leakage. A prime-indexed family of explicit spinning vectors has exactly zero scalar output. One four-spin member is evaluated with a full infinite-tail bound.

## Run the new certificate

Python standard library only:

```
python -B verify_cusp_packet.py
python -B verify_cusp_packet.py --bits 1024 --output packet_certificate_1024.json
```

The saved outputs pass 12 numerical/algebraic comparisons at each precision. The interval concerns a specified vector, not an operator lower bound. It uses 256 finite Kloosterman denominators and total cosine expansion order 80, plus explicit bounds for both infinite remainders. No analytically continued nonzero-spin central values are needed, because every row has exactly zero mass.

`exploratory/` is separate: its optional diagnostics use NumPy/SciPy or mpmath and are **not** inputs to the standard-library certificate. Arithmetic checks and numerical agreement do not replace independent review of the spectral pairing theorem.

`inputs/kappa_round16/` preserves the preceding package byte-for-byte. Only its round-16 verifier was replayed this round, returning 44 passed comparisons; this does not claim all historical scripts were rerun. See the saved replay and preservation manifests.
