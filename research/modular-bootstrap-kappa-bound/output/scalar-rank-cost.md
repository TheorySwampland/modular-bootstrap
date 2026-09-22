# Finite scalar-rank reserve certificate

Date: 2026-09-23. At \(a=200\), the exact scalar-rank correction can be added to each of the two previously certified actual-source scalar Riesz profiles within the following strict relative-reserve budgets:

| Preserved thermal condition | Corrected relative norm is less than | Requested budget |
| --- | ---: | ---: |
| Thirteen adjacent windows \(v_{32},\ldots,v_{44}\) | \(0.000989682\) | \(0.001\) |
| Those thirteen windows and the common condition \(\langle w_{32},n+r\rangle=-6\) | \(0.089334\) | \(0.09\) |

In both cases the corrected numerator additionally satisfies \(\langle g_C,n+r+q\rangle=0\). These are finite reserve bounds for analytically defined exact profiles. No coefficient of the new correction is numerically enumerated, and no full-energy or feasible-spectrum certificate is claimed.

## Bound

Use the [scalar-rank correction theorem](scalar-rank-correction.md), with
\[
a=200,\qquad \kappa=\frac1{10},\qquad
B=40,\quad C=50,\quad U=42,\quad
\epsilon_0=(2^{20}66^6)^{-1}.
\]
If the old scalar profile has actual-source relative norm at most \(W\), that theorem gives
\[
\|(r+q)/H_a\|_\infty
\le 3W+C_Ra^{12}e^{-\delta a},
\qquad
\delta=4\pi\left(\sqrt{\frac{21}{100}}-\sqrt{\frac1{10}}\right),
\]
\[
C_R=
\frac{550(1/10)\sqrt{21/100}\,3^{10}e^{2\pi\sqrt5}}
{\pi\epsilon_0}.
\tag{1}
\]
The present verifier uses the saved actual-source explicit-profile bound expressions from [the thirteen-moment certificate](physical-cost-12-certificate.json) and [the common-moment certificate](common-moment-certificate.json). Their vacuum-source remainder bounds are already included; the denominator-one approximations alone are not used as actual profiles.

Outward Arb arithmetic gives
\[
\delta=1.7847991487985228197\ldots>\frac32,
\qquad
0<C_Ra^{12}e^{-\delta a}<3\cdot10^{-99}.
\tag{2}
\]
The saved bounds and the resulting arithmetic expressions have the following approximate values; the strict inequalities in the table above use their outward endpoints.

| Case | Saved actual-source profile bound | Expression in (1) | Margin below requested budget |
| --- | ---: | ---: | ---: |
| Thirteen adjacent moments | \(0.00032989394952522128\ldots\) | \(0.00098968184857566385\ldots\) | \(0.00001031815142433615\ldots\) |
| Fourteen common moments | \(0.0297779776160217827\ldots\) | \(0.0893339328480653481\ldots\) | \(0.0006660671519346519\ldots\) |

A saved ball encloses a bound expression, rather than the unknown exact profile norm. The finite inequalities follow because the entire resulting balls lie below the stated rational budgets.

## Exact correction and scope

At this scale \(K=\lfloor200/256\rfloor=0\), \(m=1\). Put
\[
e_a=\langle g_C,n_a+r\rangle,\qquad
A_a=\int_{41}^{42}\frac{H_{a,0}(E)}{\sqrt E}\,dE,\qquad
t_a(E)=-\frac{e_a}{A_a}H_{a,0}(E)\mathbf1_{(41,42)}(E).
\tag{3}
\]
The exact correction is
\[
q_0=t_a,\qquad
q_{\pm1}=-\frac{\sqrt{E^2-1}}{2E}t_a,\qquad
q_j=0\quad(|j|>1).
\tag{4}
\]
It uses the actual residual \(e_a\), which is not evaluated by this certificate. The theorem proves the bounds uniformly for that actual residual, so no new integral or numerical coefficient for \(e_a/A_a\) is needed to establish (1).

The ordinary energy pushforward of (4) vanishes identically. Hence every energy-only overlap of the old output is preserved, including all thirteen adjacent conditions and, in the second case, the additional common condition. At \(K=0\), the binomial identities preserve polynomial spin degree at most one. They do not imply preservation of the separate angular functional \(\Psi_a\) from [spinning-moment-correction.md](spinning-moment-correction.md). The present inputs are the scalar Riesz profiles before such an angular correction.

The correction lies on the physical rows \(J=0,\pm1\), with \(41<E<42\), strictly inside \(\Omega_C\setminus\Omega_B\). Endpoint values may be zero; there are no endpoint atoms. Rank cancellation imposes neither the true threshold equation nor the full inverse-energy bound. Any continuation restricted to a fixed set of spin rows is subject to the asymptotic [finite-spin energy obstruction](finite-spin-energy.md); that theorem supplies no finite-\(a\) energy bound here. These reserve inequalities do not establish a feasible \(\kappa\).

## Reproduction

The [verifier](verify-scalar-rank-cost.py) and [certificate](scalar-rank-cost-certificate.json) use Python-FLINT 0.9.0, FLINT 3.6.0, 896-bit Arb precision, and one thread. The script checks fixed SHA-256 hashes and finite-model parameters for both certificates, both original numerical implementations, the refined Gram matrix, the saved common-window residual, and the scalar-rank theorem.

Before calculating (1), it replays the original \(13\times13\) Gram arithmetic and the common-moment Schur update from the saved input balls, including their analytic actual-source remainder bounds. It checks consistency with the saved explicit-profile bound balls. The integration entry point is replaced by a hard failure, and the new integral count is zero. The previously validated input integrals and analytical theorem premises remain inherited inputs.

Run from the repository root:

```sh
uv run --no-project --with python-flint==0.9.0 python -B \
  research/modular-bootstrap-kappa-bound/output/verify-scalar-rank-cost.py
```

An independent higher-precision replay can use:

```sh
uv run --no-project --with python-flint==0.9.0 python -B \
  research/modular-bootstrap-kappa-bound/output/verify-scalar-rank-cost.py \
  --bits 1024 \
  --replay research/modular-bootstrap-kappa-bound/output/scalar-rank-cost-certificate.json \
  --output /tmp/scalar-rank-cost-replay.json
```

The certificate records the verifier and dependency hashes, backend and precision, outward bound balls, strict comparisons, and the absent numerical-coefficient/full-energy claims. The [independent review](../work/scalar-rank-cost-review.md) passed, including separate 768-bit scalar arithmetic and a complete 1024-bit replay with zero new quadrature.
