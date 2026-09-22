# Spin dependent shell cost review

Date: 2026-09-23. The completed [theorem](../output/spin-shell-cost.md), [checker](../output/verify-spin-shell-cost.py), and [certificate](../output/spin-shell-cost-certificate.json) received an independent full review by `/root/feasibility_audit`. Its final verdict was PASS with no mathematical correction requested. This record is compiled by the theorem owner from that review and preserves the distinction between analysis and finite arithmetic.

The independent review checked the actual-source entropy using the exact denominator-one factorization, the scalar remainder estimate below energy one via (V2), the refined shaped reserve action, the source-energy and spin-squared monotonicity arguments with endpoint continuity, the signed Legendre reproducing formula, the finite constant 660, and the all-row ordinary moment count. The scalar degree remains \(\lfloor7a/10\rfloor\); the scalar constant equation is an ordinary finite-mass equality. The theorem does not impose the square-root row or assert an inverse-energy or spatial-field bound. A missing TeX backslash in (14) was corrected before the final review.

The reviewer independently replayed all 47 exact `Fraction` comparisons to a temporary file, verified complete equality with the saved certificate, and verified its theorem and checker hashes. No source integral or numerical quadrature was evaluated. The original work-version hashes reviewed before promotion are:

* Theorem: `5b2ad66930a5a0fd4c91ea5ac8301eb33d25dade0096cc6bcfbb39364eb59d60`.
* Checker: `a3db7cec4fe37d18adada49ffdd9ee641bd690b183dd4f66f35b44cf5d2ec06f`.
* Certificate: `87fb2a6697180662cce875c388eef36579c67fe071fc05b14c88e975193d4237`.

The source identity, continuum monotonicity and polynomial reproduction remain analytic assertions established in the proof and independently checked; the arithmetic certificate only certifies their displayed finite constants. The final bound has constant \(660(127/100)^{10}/\epsilon_0\) and upper rate strictly below \(-391/10000\).

## Canonical promotion

The parent independently reviewed the full analysis and checker and replayed all 47 comparisons with identical output, then authorized promotion. The theorem, checker and certificate were moved to `output/`; no superseded work copy remains. The only theorem edits at promotion changed the Gram-note link and the reproduction command to their canonical paths. The checker is byte-identical to its reviewed version. Regenerating the canonical certificate passed all 47 comparisons and updated its theorem hash without changing any arithmetic result.

The final canonical hashes, distinct from the original review hashes above, are:

* Theorem: `d5fc80fd60269fe1156af5d96d2c45d949eef2e2f0d0e9d0874558afaa5ee751`.
* Checker: `a3db7cec4fe37d18adada49ffdd9ee641bd690b183dd4f66f35b44cf5d2ec06f`.
* Certificate: `aab9f11b654bce2e191aff2c4b3e11c7901f48a7083e580c348158b482dc2c0c`.

Restoring just the two pre-promotion path strings recovers the original reviewed theorem hash exactly. The canonical certificate's two recorded hashes agree with the promoted theorem and unchanged checker. Local links, control characters and trailing whitespace were checked after promotion. The result is frozen; no commit was made.
