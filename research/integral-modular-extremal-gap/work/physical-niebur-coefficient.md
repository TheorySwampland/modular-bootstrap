# Physical Niebur coefficient

The [producer](physical-niebur-coefficient.py) has certified all 153 coefficients $a_k^+(n)$ needed for the nonzero-spin physical kernel and polar vacuum columns at

$$
a=17/5,\qquad B=51/100,\qquad C=153/125,
\qquad n\in\{1,2,4\},\quad 0\le k\le50.
$$

The complete record is [physical-niebur-coefficient.json](physical-niebur-coefficient.json), with status `certified`. Every coefficient uses the even Neumann problem, including odd Bessel orders. The alternating even/odd construction for the bare constant $b_n$ is not used. The older arithmetic producer and certificate remain unchanged.

## Kernel convention

The normalization is [KN-1 through KN-3](full-kernel-niebur-expansion.md):

$$
Q_{j,J}(E,E')+Q_{j,-J}(E,E')
=2\sum_{d\mid\gcd(j,J)}a_0^+(jJ/d^2)
+4\sum_{k\ge1}(-1)^k T_k(E/j)T_k(E'/J)
\sum_{d\mid\gcd(j,J)}a_k^+(jJ/d^2).
$$

This uses one common density on the signed input rows $+J$ and $-J$. The active positive spins on $\Omega_C$ are $1,2$, while only spin $1$ occurs on $\Omega_B$. Hence the index set $\{1,2,4\}$ supplies the complete nonzero-spin block. The same coefficient record evaluates the polar pair at $J=1$, $E'=1-a=-12/5$. Its tail parameter is

$$
B_{\rm polar}=\frac{12+\sqrt{119}}{10}.
$$

Scalar rows, scalar columns, the separate threshold atom, and $12g\otimes g$ remain the separately specified parts of the actual completion. This record supplies the full nonzero-spin kernel, including its continued constant and all cosine denominators, with controlled truncation.

## Stable Bessel enclosure

The earlier 48-mode attempt failed because direct calls to the integer-order $K_0$ evaluator returned scale balls containing zero at intermediate arguments. Testing exact endpoints alone did not cure the loss: the point evaluator also suffered cancellation. Raising its working precision restored accuracy but was too slow at some arguments.

The new producer uses the exact relation

$$
K_\nu(z)=\sqrt\pi(2z)^\nu e^{-z}
U(\nu+1/2,2\nu+1,2z),\qquad \nu\in\{0,1\},\quad z>0,
$$

from [DLMF 10.39.6](https://dlmf.nist.gov/10.39.E6). Arb evaluates the right side at exact lower and upper endpoints of the input ball. Positivity and monotonic decrease of $K_\nu$ on the positive real axis then enclose its value throughout that ball. Only 32 guard bits are initially used; the enclosure is checked for positivity and adequate relative accuracy. Higher integer orders use the positive recurrence $K_{\nu+1}=K_{\nu-1}+2\nu K_\nu/z$.

The targeted scale probe covers indices 25 through 36. At 140 decimal digits, the new enclosures retained 457–458 accurate bits and were strictly positive at every tested index. Direct $K_0$ calls contained zero at indices 30 through 36. These probe results are retained in the JSON. The full table calculation consequently never divides by an indeterminate scale. Candidate normalization uses exact positive midpoints; the certificate uses the full enclosures.

## Certificate

The run used 64 trial Fourier modes, 192 Chebyshev samples on the half arc, Bessel orders through 50, and 140 decimal digits. The candidate is an oversampled least-squares solution formed from an exact-midpoint normal system. Its solve is not trusted as a certificate.

For each $(n,k)$, the exact midpoint candidate has the form

$$
H_N=2\sqrt y\sum_{j=1}^{64}\widehat a_{k,j;n}K_k(2\pi jy)\cos(2\pi jx).
$$

The explicit Niebur seed and scalar term give the Neumann residual. Its supremum is enclosed by an Arb discrete cosine transform plus the Bernstein-ellipse remainder from [the recovery derivation](niebur-arithmetic-recovery.md). The energy and arc-trace argument bounds the first Fourier coefficient error. At $k=0$ its coercivity factor is $(2\sqrt3-1)/3$; at every $k\ge1$ the quadratic form $E+(k^2-1/4)N$ is bounded below by $E$.

The producer accounts for decimal serialization when it constructs each delivered coefficient ball. It then propagates those errors through KN-9 with the full Chebyshev growth, including $|T_k(-12/5)|$ for the polar source. KN-8 supplies the remaining Bessel-order tail. The largest polar Bessel argument is approximately $42.08535$, and its order-50 tail is below $5.312\times10^{-25}$.

## Certified error

The following are outward-rounded uniform bounds for the complete combined nonzero-spin kernel after all retained coefficient errors and the omitted order tail are included.

| Output region | Input region or column | Covered positive-spin pair | Absolute error bound |
| --- | --- | --- | --- |
| $\Omega_C$ | $\Omega_C$ | all $(j,J)\in\{1,2\}^2$ | $2.082\times10^{-34}$ |
| $\Omega_C$ | $\Omega_B$ | $(1,1),(2,1)$ | $3.595\times10^{-43}$ |
| $\Omega_C$ | $E'=-12/5$, $J=1$ | $(1,1),(2,1)$ | $5.312\times10^{-25}$ |
| $\Omega_B$ | $E'=-12/5$, $J=1$ | $(1,1)$ | $2.800\times10^{-45}$ |

The JSON also separates the propagated coefficient error from the factorial tail for each individual spin pair. For the outer physical block, the $(2,2)$ coefficient error is largest. For the outer polar columns, the omitted order tail dominates.

## Data interface

Each entry of `coefficient` contains:

* `input_index`: $n$;
* `bessel_order`: $k$;
* `parity`: always `even`;
* `output_harmonic`: always $1$;
* `coefficient_center`: a decimal center with 110-digit serialization;
* `certified_error`: an Arb-parseable absolute-error enclosure;
* `coefficient_enclosure`: an Arb-parseable ball enclosing $a_k^+(n)$;
* `residual_sup_bound`, `sampled_polynomial_bound`, and `interpolation_bound`: the residual certificate components.

Use `coefficient_enclosure` directly when constructing an interval kernel. The `kernel_error` object gives `physical_outer`, `physical_inner`, `polar_source_outer`, and `polar_source_inner` bounds. The stored normalization and exact physical parameter strings prevent a factor-of-two or parity substitution when these data are consumed by an inverse calculation.

The successful run used `python-flint 0.9.0`, one thread, and approximately 37.83 seconds. Reproduce it from the repository root with

```sh
uv run --with python-flint==0.9.0 research/integral-modular-extremal-gap/work/physical-niebur-coefficient.py
```

This completes the required coefficient and nonzero-kernel access. It does not by itself certify a physical inverse, the threshold anchor, or the sign of the initialized boundary density.
