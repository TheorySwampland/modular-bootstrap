# Independent review

The finite-sample claims for `designed65`, `local21`, and `adaptivepc121` pass independent replay. The last candidate has markedly smaller vacuum-relative error on the fixed local holdout grid, while its absolute holdout error remains large. None of these candidates is an exact modular spectrum, and this computation gives no new bound on κ.

The review read [ENTRY.md](../../ENTRY.md), the [full problem](../../input/problem.md), `search.py`, `precondition.py`, `adapt.py`, `adapt_precondition.py`, and `verify.py`. It used separate direct evaluation code that imports none of those modules. A second read-only reviewer independently checked the normalization, the global candidate, and the thermal-cap calculation.

## Normalization

The reduced function being tested is

\[
F(x+iy)=\sqrt y\,|\eta(x+iy)|^2 Z(x+iy)
=V_a(x,y)+\sqrt y\sum_{E,J}d_{E,J}e^{-2\pi yE}e^{2\pi ixJ},
\]

where

\[
V_a(x,y)=\sqrt y\,e^{2\pi ay}|1-e^{-2\pi y+2\pi ix}|^2.
\]

The factor \(\sqrt y|\eta|^2\) is invariant under S and T, so testing \(R(z)=F(z)-F(-1/z)\) uses the correct reduced normalization. The scripts use the full complex image \((-x/(x^2+y^2),y/(x^2+y^2))\), including the transformed real coordinate. This is more than imaginary-axis crossing, but still only evaluates finitely many full-S equations.

A CSV row with positive absolute spin represents both signs with the displayed integer multiplicity at each sign. Its contribution is therefore \(2n\sqrt y e^{-2\pi yE}\cos(2\pi Jx)\). The LP column uses a single cosine and the rounding step divides by two for nonzero spin; the replay restores the factor of two. Scalar rows have no extra factor. This convention is consistent throughout.

At \(a=30\), \(c=361\). All checked rows have \(E\ge6\), \(E\ge |J|\), and positive integer multiplicity. Thus

\[
h=(30+E+J)/2\ge15,
\qquad
\bar h=(30+E-J)/2\ge15.
\]

Every checked candidate contains the distinct row \((E,J,n)=(6,0,1)\), with no other row at energy 6. Its finite primary measure has exact gap \(\widehat E_1=6\), equivalently \(\Delta_1=36\). Integer spin gives exact T invariance, and finite support gives local finiteness and convergence at every positive temperature. The vacuum is added once. Parity symmetry and a unit scalar at the gap are restrictions of this search, not requirements of the target spectrum class. The missing target condition is full S invariance.

## Certificate

The independent evaluator expands the two signs of every spin and uses complex exponentials, computes the vacuum as \((1-q)(1-\overline q)\), and obtains the transformed argument by complex division \(-1/z\). Exact rational coordinates and exact CSV integers are loaded directly. Sample evaluation used python-flint 0.9.0 at 8192 bits; the complete independent holdout grids used 512 bits. Every independently computed sample residual overlaps its recorded certificate interval. Every sample residual also excludes zero, so the rounded candidates fail exact crossing even at their fitted points.

| Candidate | CSV row count | Signed state count | Maximum E | Maximum \(|J|\) | Maximum multiplicity digit count | Sample count | Maximum sample \(|R|\), approximately |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `designed65` | 66 | 122 | 1472 | 123 | 1148 | 65 | \(3.624432\times10^{-15}\) |
| `local21` | 22 | 41 | 120 | 12 | 328 | 21 | \(2.387004\times10^{-45}\) |
| `adaptivepc121` | 122 | 236 | 120 | 21 | 328 | 121 | \(1.173474\times10^{-32}\) |

Direct ball comparisons prove the respective thresholds \(10^{-14}\), \(10^{-44}\), and \(10^{-30}\), without relying on rounded floating-point logarithms.

The final file hashes checked independently are:

| Candidate | SHA256 of integer CSV | SHA256 of sample manifest |
| --- | --- | --- |
| `designed65` | `3ebc30cae7c22bf7ccf1bff7f9c65318224cf293aad831b6cc826486ac5ffa49` | `131b27eb3f928fc0d75f2cfc3358b13be759fc86ec2582ef4f5a90bada4b7077` |
| `local21` | `da9b76681e50c4014abeb05d58a8988bfee57226d05b81bf0708e19de48b6144` | `9c745394582a657792363e168a6468307cfb54f69e47de71a499bc147cd0c5ee` |
| `adaptivepc121` | `27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f` | `7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b` |

## Holdout

The local adaptive-selection grid has x coordinates \((2i+1)/320\); the final verification grid has x coordinates \((2i+1)/512\). Equality would require an odd multiple of 5 to equal an even multiple of 8, so these x sets are disjoint. The actual manifests also have empty intersection with the 1600 point verification grid. The global search and verification grids are likewise disjoint. Here “independent holdout” means a separate fixed set of evaluation coordinates; it does not mean statistical independence or a separate implementation. The independent implementation in this review supplies the latter check.

With \(D(z)=\max(V_a(z),V_a(-1/z))\), the complete-grid replays give:

| Candidate | Grid size | Worst \(|R|/D\), approximately | Point attaining that grid maximum | Largest grid \(|R|\), approximately |
| --- | ---: | ---: | --- | ---: |
| `designed65` | 980 | \(9.62682334\times10^{15}\) | \((39/80,219/200)\) | \(9.88046938\times10^{483}\) |
| `local21` | 1600 | \(0.257516600\) | \((31/512,2031/2048)\) | \(3.93090413\times10^{90}\) |
| `adaptivepc121` | 1600 | \(2.79691475\times10^{-9}\) | \((63/512,1831/2048)\) | \(4.20729415\times10^{83}\) |

For example, the final local candidate has the certified positive residual

\[
R(63/512+i\,1831/2048)
=2.13171861703923703062766571501\ldots\times10^{81}.
\]

Thus the local progression improves the sampled vacuum-relative maximum by about eight orders of magnitude. It does not give uniformly small absolute crossing error, an estimate between grid points, or an infinite sequence with residuals tending to zero. Even though relative and absolute convergence on a fixed compact set would be equivalent after multiplying by its fixed bounded vacuum normalization, convergence of either kind remains unproved here.

The first review identified a formal issue: dividing the residual by an upper bound for D does not certify an upper bound for the true ratio. The final `arb_check` instead divides by the Arb enclosure `v1.max(v2)`, after checking that both vacuum balls are positive, and records the resulting interval. The selected certificates were regenerated. The independent evaluator separately bounds the ratio above using the lower bound of D and below using its upper bound. The absolute sample certificates were unaffected by this correction.

## Thermal cap

Write \(P(s)=\sum d e^{-2\pi sE}\). The exact identity at \(it\) is

\[
P(1/t)=\sqrt t\,[V_a(it)-V_a(i/t)]+tP(t)-\sqrt t\,R(it).
\]

The gap yields \(tP(t)\le q_b(t)P(1/t)\), where \(q_b(t)=t e^{-2\pi(t-1/t)b}\). Exact crossing therefore implies the cap

\[
M_{a,b,t}(0)=\frac{\sqrt t\,[V_a(it)-V_a(i/t)]}{1-q_b(t)}.
\]

For an approximate solution, this implication alone allows an additional \(\sqrt t|R(it)|/(1-q_b(t))\). The verifier instead directly sums the integer spectrum and establishes membership in the uninflated cap at \((a,b,t)=(30,6,2)\). Independent 8192-bit summation for `adaptivepc121` reproduces

\[
\begin{aligned}
P(1/2)&=1.062158741350979422112997258468072908992\ldots\times10^{164},\\
M_{30,6,2}(0)-P(1/2)&=5.867391321214891527273130030664624201997\ldots\times10^{139}>0.
\end{aligned}
\]

The recorded `eta=0` therefore describes actual cap membership, not zero crossing error: \(R(2i)=-1.1734738612440892822339333596499\ldots\times10^{-32}\). A common cap for a finite set of candidates is useful evidence for the compactness route, but supplies neither an unbounded feasible hierarchy nor the dense limiting crossing hypothesis.

## Search audit

The float LP discovers support only. `precondition.py` chooses a square column basis and solves against the entire augmented matrix using Arb; it removes no row. The final refinement then rebuilds the original full equations at high precision, certifies positivity, and rounds uniquely determined positive integer multiplicities. The independent CSV replay checks the resulting finite candidate without using LP residuals or the preconditioned matrix. A float LP success, or a failure to find a positive basis, has no converse interpretation as exact feasibility or infeasibility.

The adaptive points come from float diagnostics of the LP weights before final high-precision refinement. This is acceptable as a heuristic for selecting the next point, but that diagnostic is not a certificate for the final integers. Only the direct integer replay supports the final error claims.

## Independent reproduction

Run the following from this directory with `uv run --with python-flint==0.9.0 python`. It deliberately imports no search or verification module and uses explicit signed complex contributions. The complete independent replay used this formula for every sample and holdout point, not only the displayed worst point.

```python
from fractions import Fraction
from pathlib import Path
import csv
import json
from flint import arb, acb, ctx

def real(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator

def value(z, states):
    x, y = z.real, z.imag
    two_pi = 2 * arb.pi()
    q = acb(-two_pi * y, two_pi * x).exp()
    vacuum = y.sqrt() * (two_pi * 30 * y).exp() * (1-q) * (1-q.conjugate())
    total = vacuum
    for energy, spin, multiplicity in states:
        exponent = acb(-two_pi * y * real(energy), two_pi * x * spin)
        total += multiplicity * y.sqrt() * exponent.exp()
    assert vacuum.imag.contains(0) and vacuum.real > 0
    return total, vacuum.real

def crossing(point, states):
    z = acb(real(point[0]), real(point[1]))
    one, v1 = value(z, states)
    two, v2 = value(-1/z, states)
    residual = one-two
    assert residual.imag.contains(0)
    ratio_upper = residual.real.abs_upper() / max(v1.lower(), v2.lower())
    return residual.real, ratio_upper

for name in ('designed65', 'local21', 'adaptivepc121'):
    certificate = json.loads(Path(name+'-certificate.json').read_text())
    sample = json.loads(Path(name+'-sample.json').read_text())
    with Path(name+'-integer.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    states = []
    for row in rows:
        energy = Fraction(row['energy'])
        spin = int(row['abs_spin'])
        multiplicity = int(row['integer_multiplicity_each_sign'])
        assert multiplicity > 0 and energy >= 6 and energy >= spin >= 0
        states.extend((energy, sign*spin, multiplicity)
                      for sign in ((1, -1) if spin else (1,)))
    ctx.prec = 8192
    for point, recorded in zip(sample, certificate['sample'], strict=True):
        residual, _ = crossing(point, states)
        assert residual.abs_upper() < arb(certificate['threshold'])
        assert residual.overlaps(arb(recorded['residual_interval']))
        assert not residual.contains(0)
    if name == 'designed65':
        grid = [(Fraction(2*i+1,80), Fraction(219+20*k,200))
                for k in range(49) for i in range(20)]
    else:
        grid = [(Fraction(2*i+1,512), Fraction(1801+10*k,2048))
                for k in range(50) for i in range(32)]
    ctx.prec = 512
    result = [(crossing(point, states), point) for point in grid]
    worst, point = max(result, key=lambda item: item[0][1])
    print(name, point, worst[0], worst[1])
```

The final review establishes only the claims above at \(a=30\), \(\kappa=1/5\). It does not establish the all-large-real-a quantifier, an interval of κ, the value of \(\kappa_*\), or endpoint attainability.
