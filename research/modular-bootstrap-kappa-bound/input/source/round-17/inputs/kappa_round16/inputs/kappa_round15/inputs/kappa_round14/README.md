# Round 14: exact scalar structure; no new kappa claimed

Read `analysis.md` for the analytic proofs, exact scope and unresolved all-spin step.

New results:

- The explicit scalar canonical kernel is a unitary self-adjoint Mellin reflection with multiplier `m(s)=2^(-2s)*zeta(-2s)/zeta(2s)`.
- Smooth compact nonzero-spin inputs produce scalar profiles in its positive eigenspace.
- At scalar cutoff B=2, a full-space certificate (including the infinite-dimensional complement) encloses the smallest scalar eigenvalue between `1.68353181739e-11` and `1.68353181744e-11`.

No larger kappa, all-spin inverse bound, new spectrum or repository change is claimed.

## Verify (standard library only)

```sh
python -B verify_round14.py --verify
python -B verify_round14.py --precision 256 --output verification_256.json --verify
python -B scalar_operator_certificate.py --verify
python -B scalar_operator_certificate.py --bits 512 --output scalar_operator_verification_512.json --verify
```

`scalar_witness.json` and `inverse_witness.json` are exact rational witnesses. Their numerical selection is not trusted by the verifiers.

`inputs/kappa_round13/` preserves the preceding archive. `prior_replay.txt` records its executed replay. `exploratory/` is explicitly noncertified and is not needed for verification.
