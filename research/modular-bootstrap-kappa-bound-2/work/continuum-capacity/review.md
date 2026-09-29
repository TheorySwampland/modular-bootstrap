# Independent primal review

The frozen partial certificate passes independent analytic reconstruction. It gives a strictly positive real tail on 442 parity columns above energy 28, preserves the 28 integer prefix rows and all 150 inherited full-S equations, and satisfies the common thermal cap. Its certified correction fraction at the added observation is

\[
\theta=0.60068978903787667953667527783267855785201855\ldots.
\]

This is a lower witness for conditional capacity. The new equation remains unsatisfied, so neither a 151-equation continuation nor an exclusion is established.

## Source and convention

The review read [ENTRY.md](../../ENTRY.md), the [full problem](../../input/problem.md), `search.py`, `precise.py`, `certify.py`, and their `prefix-sequence/sequence.py` and `prefix-numerics/primal.py` dependencies. A second read-only reviewer checked the variable mapping, source retention, parity convention, and baseline conversion independently.

`sequence.state(3)` validates the inherited source bindings. The fixed prefix has 28 distinct integer rows, energies from 6 through \(111/4\), and the unique unit pin \((E,J,n)=(6,0,1)\). The old manifest has exactly 150 distinct points, including one copy of \(2i\). The 151-point manifest retains them in order and appends \(z_*=5/64+i\). The final `--partial` certificate deliberately solves only the first 150 rows.

The normalization is \(F(z)=\sqrt{\operatorname{Im}z}|\eta(z)|^2Z(z)\), and \(R(z)=F(z)-F(-1/z)\). Each row uses the full complex S image, including its real coordinate. A positive-spin tail column carries a **total parity weight** \(w\), hence weight \(w/2\) at each sign and one cosine contribution \(w\sqrt y e^{-2\pi yE}\cos(2\pi Jx)\). A prefix CSV row instead carries an integer multiplicity at each sign and therefore receives the factor two. These conventions are consistent in the matrix, analytic reconstruction, physical replay, and thermal sum.

All 442 tail columns are distinct, have exact rational energy \(E>28\), and integer \(0\le J\le E\). Their final energy range is \([1793/64,120]\). At \(a=30\), this implies \(h,\bar h\ge15\). The unchanged prefix preserves exact gap \(\widehat E_1=6\), equivalently \(\Delta_1=36\). The real tail has not been made integral.

## Discovery mapping

Let \(u^0\) denote the certified generation-3 baseline in scaled coordinates. Select 150 dependent old columns and write \(Q=A_D\operatorname{diag}(u_D^0)\). Free old variables are relative changes \(f_j=u_j/u_j^0-1\), bounded below by \(-1\). New variables are nonnegative weights with positive column scales. Elimination gives

\[
u_D/u_D^0=\mathbf1-Df.
\]

Splitting an old free change as \(f=p-m\), with \(p\ge0\) and \(0\le m\le1\), produces the implemented matrix \([I,D,-D_{\mathrm{old}}]\), right-hand side \(\mathbf1\), and nonnegative dependent variables. The Schur-complement objective is the new-row correction divided by the baseline's remaining new-row deficit. Thus the variable mapping and objective are mathematically consistent.

The discovery baseline is the generation-3 partial tail, whose correction fraction relative to stage 3 is \(\theta_b=0.469436631476579774062325803147\ldots\). If discovery reports incremental fraction \(t\) and uses mixing fraction \(f\), its correction fraction relative to the original stage-3 tail is

\[
\theta_b+(1-\theta_b)ft.
\]

`certify.py` evaluates the physical residual ratio against the original stage-3 tail directly, avoiding confusion between these two baselines. The final independent ratio agrees with the certificate. The midpoint matrix, pricing decisions, and bounded pivot history do not certify an LP optimum or an upper bound on capacity. The final proof does not rely on their feasibility tolerances.

## Analytic reconstruction

The certificate fixes each nonbasis scaled coefficient to its exact rational value in `precise-active.csv`, and defines the basis coefficients by

\[
u_B=A_B^{-1}(\beta-A_Fu_F),
\qquad
w_j=C_ju_j,
\quad
C_j=e^{2\pi\sqrt{30}(\sqrt{E_j+J_j}+\sqrt{E_j-J_j})}.
\]

Arb invertibility and strict positivity establish an exact positive solution of these 150 equations. The fact that reported residual intervals contain zero is a consistency check; that fact alone would not prove exact crossing. The displayed tail intervals enclose the analytically defined weights and are not exact decimal weights.

The independent reconstruction used python-flint 0.9.0 at 3072 bits, imported no repository module, and used complex exponentials for the physical kernels and vacuum. It computed S by complex inversion and replaced the original positive row normalization by \(1/(V(z)+V(-1/z))\). This gives a different interval calculation of the same analytic solution. It verified all certificate-bound hashes, all 442 support coordinates, strict positivity of every weight, and containment of every rebuilt weight in its saved CSV enclosure. All 150 physical residual enclosures contain zero.

Independent numerical enclosures give:

| Quantity | Value, approximately |
| --- | ---: |
| New-point residual before continuation | \(-5.47756209384335962787\times10^{70}\) |
| New-point residual after continuation | \(-2.18724647525072186988\times10^{70}\) |
| Correction fraction against stage 3 | \(0.60068978903787667954\) |
| Thermal-cap slack | \(5.86739132121489152727\times10^{139}\) |
| Thermal total variation divided by cap | \(1.99980000000000000792\) |

The new residual excludes zero. The thermal variation is close to twice the cap, so this witness does not establish a small perturbation of the old tail in thermal total variation.

The cap is the full-prefix-plus-tail bound

\[
M=\frac{\sqrt2(V(2i)-V(i/2))}{1-2e^{-18\pi}},
\qquad
P(1/2)=\sum d e^{-\pi E}<M.
\]

The denominator follows from the exact gap 6 at the retained \(2i\) equation. The verifier and the independent reconstruction both check the inequality directly. The positive reserve reported by the certificate concerns the old 150 normalized coordinates together with the normalized thermal-cap coordinate; it does not certify correction of the extra observation.

The frozen source binding includes:

| File | SHA256 |
| --- | --- |
| `certify.py` | `ce4f01bddecf320f0eddc4709bd807b1cd5da67522e7a892b19a343232533036` |
| `precise-active.csv` | `6e070cd2d4478d1713c9e4a58b3289ea39e201e119ac69441ddb93719c3f70ce` |
| `partial-tail.csv` | `fa2a6015cdcbb862d40b155ce6d73ce1e170312113dc6c566fd9b4df2f5ff5f7` |
| `../prefix-sequence/stage03-prefix.csv` | `735a45eb3b63632dfc694d64877c066027825b846e1079705df1a786d1a58fec` |
| `../prefix-sequence/stage04-sample.json` | `93fad5488ee45e72cfe2e48cdd9d66dc833ba6830720b75ed692507c84104e77` |

The complete hash map, including the old tail and mathematical source dependencies, is in [partial-certificate.json](partial-certificate.json); every entry was checked against the current files.

## Independent replay

The following standalone reconstruction can be run from this directory using `uv run --with python-flint==0.9.0 python`. It uses the saved basis indices to define the same exact solution while recomputing the kernels and row normalization independently.

```python
from pathlib import Path
from fractions import Fraction
import csv, hashlib, json
from flint import arb, acb, arb_mat, ctx

ctx.prec = 3072
cert = json.loads(Path('partial-certificate.json').read_text())
for name, expected in cert['hash'].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == expected
def read(name):
    with Path(name).open() as stream:
        return list(csv.DictReader(stream))
def real(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator
rows = read('precise-active.csv')
energy = [Fraction(r['energy']) for r in rows]
spin = [int(r['abs_spin']) for r in rows]
guess = [Fraction(r['scaled_weight_guess']) for r in rows]
prefix = [(Fraction(r['energy']), int(r['abs_spin']),
           int(r['integer_multiplicity_each_sign']))
          for r in read('../prefix-sequence/stage03-prefix.csv')]
points = json.loads(Path('../prefix-sequence/stage04-sample.json').read_text())
assert len(points) == 151 and points[-1] == ['5/64', '1']
assert points[:-1] == json.loads(Path('../prefix-sequence/stage03-sample.json').read_text())
assert cert['sample_count'] == 150
assert len(set(zip(energy, spin))) == len(energy)
assert all(e > 28 and 0 <= j <= e and u > 0
           for e, j, u in zip(energy, spin, guess))
two_pi = 2 * arb.pi()
def vacuum(z):
    q = (acb(0, two_pi) * z).exp()
    return (z.imag.sqrt() * (30*two_pi*z.imag).exp()
            * (1-q) * (1-q.conjugate())).real
def kernel(z, e, j):
    return (z.imag.sqrt()
            * acb(-two_pi*z.imag*real(e), two_pi*z.real*j).exp()).real
def fixed(z):
    return vacuum(z) + sum(n*(2 if j else 1)*kernel(z,e,j)
                           for e,j,n in prefix)
reference = [(two_pi*arb(30).sqrt()*((real(e)+j).sqrt()
             +(real(e)-j).sqrt())).exp() for e,j in zip(energy,spin)]
basis = cert['basis_indices']
free = [j for j in range(len(energy)) if j not in basis]
matrix, target = [], []
for x, y in points[:-1]:
    z = acb(real(x), real(y))
    sz = -1/z
    scale = 1/(vacuum(z)+vacuum(sz))
    row = [scale*c*(kernel(z,e,j)-kernel(sz,e,j))
           for e,j,c in zip(energy,spin,reference)]
    matrix.append([row[j] for j in basis])
    target.append([scale*(fixed(sz)-fixed(z))
                   - sum(row[j]*real(guess[j]) for j in free)])
solved = arb_mat(matrix).solve(arb_mat(target), algorithm='precond')
u = [real(v) for v in guess]
for index, column in enumerate(basis):
    u[column] = solved[index,0]
assert all(v > 0 for v in u)
weight = [v*c for v,c in zip(u,reference)]
for w,row in zip(weight,read('partial-tail.csv'),strict=True):
    assert arb(row['exact_total_weight_enclosure']).contains(w)
def residual(point, tail):
    z = acb(real(point[0]), real(point[1]))
    sz = -1/z
    return fixed(z)-fixed(sz)+sum(w*(kernel(z,e,j)-kernel(sz,e,j))
                                for e,j,w in tail)
tail = list(zip(energy,spin,weight))
assert all(residual(p,tail).contains(0) for p in points[:-1])
pi = arb.pi()
mass = sum(n*(2 if j else 1)*(-pi*real(e)).exp() for e,j,n in prefix)
mass += sum(w*(-pi*real(e)).exp() for e,j,w in tail)
cap = arb(2).sqrt()*(vacuum(acb(0,2))-vacuum(acb(0,real('1/2'))))
cap /= 1-2*(-18*pi).exp()
assert cap-mass > 0
old = [(Fraction(r['energy']),int(r['abs_spin']),
        arb(r['exact_total_weight_enclosure']))
       for r in read('../prefix-sequence/stage03-tail.csv')]
after = residual(points[-1],tail)
theta = 1-after/residual(points[-1],old)
assert not after.contains(0)
assert arb(cert['certified_correction_capacity']).contains(theta)
print(theta.str(60), after.str(60), (cap-mass).str(60))
```

## Scope

The independently reviewed [functional diagnostic](bound-review.md) supplies a complementary negative result: the tested rational separating functional fails on an allowed pure tail atom. That atom need not satisfy the other old equations, so its large functional value does not prove conditional capacity above one. Neither a partially optimized functional nor a finite mesh search gives a continuum upper bound.

The verified result remains a finite positive-real extension of a fixed integer prefix at one value \(a=30\), with 150 exact equations and a partially repaired additional equation. The tail is not integer, the added equation is not solved, and no all-stage continuation or full modular completion follows. The value of \(\kappa_*\), the all-large-real-a requirement, and endpoint attainability remain unresolved.
