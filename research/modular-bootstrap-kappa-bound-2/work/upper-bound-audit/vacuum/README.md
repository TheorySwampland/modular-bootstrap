# Vacuum contour certificate

The joint vacuum contour inequality reported in [round 20, section 3](../source/round-20.md) and reused in [round 21, section 2](../source/round-21.md) is independently verified by an executed continuous Arb cover, including the infinite analytic tails. This is one ingredient of the reported gap theorem; it does not establish the remaining kernel, sign, or spectral-interchange argument.

For the six exact shape triples and independent strengths

\[
0.999n_l\leq u_l\leq1.001n_l,
\qquad 0.1355\leq r\leq0.137,
\qquad -1\leq v\leq1,
\]

the reconstructed certificate proves

\[
\boxed{\sum_{l=1}^6u_lG_l(r,v)<0.999716<1.}
\]

Here \(G_l\) and \(W_l\) have exactly the definitions in round 20. The endpoint \(v=1\) is interpreted by its removable divided-difference extension; a complex zero of \(W_l\) gives logarithm \(-\infty\) and satisfies the upper inequality. All strengths are positive.

## Evidence

* [certificate.py](certificate.py) constructs exact integer Fourier coefficients through degree 48, evaluates the divided-difference identity on common rectangles, and includes the entire omitted analytic tail using Cauchy radius \(R=1/20\).
* [result.json](result.json) records the successful 96-bit run: 8,229 evaluated rectangles, 4,115 accepted leaves, and no pending rectangle. Its largest accepted upper endpoint is approximately \(0.999715076974\).
* [result.cover.json](result.cover.json) preserves all accepted dyadic rectangles. These cover the whole radial interval and \(0\leq v\leq1\). The exact symmetry \(S(r,-v)=(1-v)S(r,v)/(1+v)\) supplies the other angular half, including \(S(r,-1)=0\).
* [replay-160.json](replay-160.json) records a successful 160-bit replay of the saved leaf set. Replay reconstructs the exact dyadic partition and rejects missing, overlapping, duplicate, or extraneous leaves. Every accepted rectangle is reevaluated with outward rounding; the largest upper endpoint remains below \(0.999716\).
* [coefficient_check.py](coefficient_check.py) independently reconstructs all 294 retained coefficients using exact integer convolutions, the \(E_4^3-E_6^2=1728D\) identity, and separate recurrence and Euler-product computations for \(D\). [Its output](coefficient_check.json) records agreement with the certificate.
* [verify_partition.py](verify_partition.py) independently checks the saved rectangles by exact integer strips. [Its output](partition-check.json) verifies that every radial strip is tiled without an angular gap or overlapping interior and that the ordered cover hash matches.
* [review.md](review.md) independently derives the enclosure, infinite-tail estimate, sign handling, Chebyshev derivative bound, and angular symmetry.

These are new independent rectangles, not a reproduction of the source's reported 77,629-rectangle decomposition. The recorded number is a count of proof rectangles, and the recorded maximum is a rigorous upper bound from that decomposition, not a numerical estimate of the true maximum.

## Reproduction

From the repository root, run:

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/certificate.py
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/certificate.py --precision 160 --verify research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/result.cover.json --output research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/replay-160.json
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/coefficient_check.py
uv run python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/verify_partition.py
```

All four recorded computations exited successfully. The result records preserve the executed source hash, the exact coefficient-list hash, the ordered cover hash, and the python-flint version. The earlier 10,000-evaluation pilot using a less effective logarithm enclosure did not finish and is not used as proof evidence.
