# Arithmetic replay

On 2026-09-22, uv 0.11.24 and Python 3.14.6 replayed three preserved certificates without modifying the inputs. All commands exited zero. Run from the repository root:

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/input/source/round-19/inputs/round13/verify_round13.py --verify
uv run --no-project python -B research/modular-bootstrap-kappa-bound/input/source/round-18/verify_round18.py --verify
uv run --no-project python -B research/modular-bootstrap-kappa-bound/input/source/round-19/verify_round19.py --verify
```

The corresponding stdout logs are [round-13.txt](round-13.txt), [round-18.txt](round-18.txt), and [round-19.txt](round-19.txt). There were respectively 124, 44, and 60 passing comparisons, for 228 total. The scripts recomputed and compared the preserved JSON certificates. No earlier recursive replay or all-history audit is claimed.

The first verifies the reported κ = 0.090169943749 tuple at a₀ = 10¹⁶, with a logarithmic gap-error upper estimate −21080.34584574257. The second checks constants for the inherited thermal inverse argument. The third checks the later short-cell degree improvement; that improvement does not cover the initial macroscopic gap source. Display decimals are approximate; pass/fail uses the original rational interval routines.

These results prove only the numerical and algebraic comparisons implemented in those programs. They do not verify canonical modularity, Gram positivity, quantitative operator estimates, quadrature existence, or a constructed spectrum. The input provenance and fixed upstream commit remain in [the input manifest](../../input/manifest.json).
