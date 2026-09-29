# Independent exact-root review

The finite existence claim passes independent mathematical and arithmetic review. There is a unique real vector of 121 bulk energies in the stated cube of radius \(10^{-141}\) that satisfies the 121 specified full-\(S\) equations exactly. The fixed integer multiplicities, integer spins, unit scalar at energy 6, purity, and thermal cap are preserved. A separate full-\(S\) residual remains strictly positive throughout that cube, so the exact finite solution is not a modular spectrum.

The review read the unit's [entry](../../ENTRY.md), [problem](../../input/problem.md), immutable adaptive input, [implementation](certify.py), and [certificate](certificate.json). It did not change the input or certificate. A second reviewer independently checked the contraction and strict thermal-cap arguments.

## Analytic check

For sample \(z_i=x_i+iy_i\), write \(Sz_i=u_i+iv_i\), \(b_i=2\pi y_i\), and \(d_i=2\pi v_i\). If the CSV multiplicity is \(n_j\), the cosine coefficient is \(m_j=n_j\) for spin zero and \(m_j=2n_j\) for positive absolute spin. The two opposite spins share one movable energy. Define

\[
A_{ij}(E)=\sqrt{y_i}e^{-b_iE}\cos(2\pi x_iJ_j),
\qquad
B_{ij}(E)=\sqrt{v_i}e^{-d_iE}\cos(2\pi u_iJ_j).
\]

The unscaled residual is the vacuum and fixed-pin residual plus \(\sum_jm_j(A_{ij}-B_{ij})\). Its Jacobian and nonzero Hessian entries are

\[
J_{ij}=m_j(-b_iA_{ij}+d_iB_{ij}),
\qquad
H_{ij}=m_j(b_i^2A_{ij}-d_i^2B_{ij}).
\]

Mixed energy derivatives vanish. The implementation's positive row scaling multiplies the residual, Jacobian, and Hessian consistently. It depends on the sample and fixed \(a=30\), not on a movable energy. Consequently it preserves the equations and the exact Newton map.

For \(|E_j-E_{0j}|\le r\), the majorant

\[
|H_{ij}(E_j)|\le m_j\left[
b_i^2\sqrt{y_i}e^{-b_i(E_{0j}-r)}
+d_i^2\sqrt{v_i}e^{-d_i(E_{0j}-r)}
\right]
\]

is valid; omitting cosine factors only enlarges it. Include the positive row scaling when using the scaled system.

Let \(C\) be the exact inverse of the exact center Jacobian, enclosed by Arb, rather than the midpoint of an inverse enclosure. Let \(\eta\) bound \(\|Cf(E_0)\|_\infty\), and let

\[
L=\max_i\sum_k |C_{ik}|\sum_j H^{\mathrm{majorant}}_{kj},
\qquad q=rL.
\]

For \(T(E)=E-Cf(E)\), the identity \(CJ(E_0)=I\) and the mean-value theorem give \(\|DT(E)\|_\infty\le q\) throughout the cube. Thus \(q<1\) and \(\eta+qr<r\) make \(T\) a contraction from the closed cube into itself. Its unique fixed point is a zero of every equation because \(C\) is invertible. Uniqueness is restricted to this cube.

The use of an exact inverse matters: an approximate fixed inverse would require an additional \(\|I-CJ(E_0)\|_\infty\) term. The source uses Arb inverse and solve enclosures for the exact center matrix, so this omitted term is exactly zero in the mathematical argument.

## Arithmetic check

The two immutable input SHA-256 values match the certificate:

* Integer CSV: `27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f`.
* Sample manifest: `7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b`.

The final verifier additionally requires every parsed absolute spin to be nonnegative and every energy to obey both \(E\ge6\) and \(E\ge|J|\). These explicit checks match the stated purity claim even independently of the immutable input hash. The certificate records `script_sha256`, identifying the verifier source used for its generation.

The strengthened verifier was rerun at 8,192 bits. Its recorded source digest matches the current script, and every previously reviewed certificate field except elapsed time is unchanged; the source digest is the only new field.

A separate 4,096-bit calculation rebuilt the unscaled equations and Jacobian directly from those files, without importing either the adaptive or nonlinear implementation. It represented phase factors as real parts of complex exponentials and the vacuum as

\[
\sqrt y\,e^{60\pi y}(1-e^{2\pi iz})(1-\overline{e^{2\pi iz}}).
\]

All inverse entries were finite. The independently obtained bounds were

\[
\eta<1.916\times10^{-143},\qquad
L<9.942\times10^{17}.
\]

The independent Hessian bound used the larger cube \(r=10^{-60}\); it already gives \(q<9.942\times10^{-43}\) and a strict self-map. The value of \(\eta\) agreed with the canonical calculation to the displayed 25 significant digits. This checks the equation scaling, derivative signs, parity factors, and inverse norm through a separate assembly.

The complete canonical 8,192-bit calculation was also replayed with its output intercepted in memory. Every JSON field except `elapsed_seconds` matched the saved certificate exactly. In particular, its tighter cube gives

\[
r=10^{-141},\qquad q<9.942\times10^{-124},
\qquad \frac{\eta+qr}{r}<0.019153.
\]

The replay can be repeated without rewriting the certificate from the repository root:

```sh
uv run --with python-flint==0.9.0 python - <<'PY'
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

path = Path('research/modular-bootstrap-kappa-bound-2/work/nonlinear-crossing')
spec = importlib.util.spec_from_file_location('review_replay', path / 'certify.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
saved = json.loads((path / 'certificate.json').read_text())

class Sink:
    def __truediv__(self, name):
        return self
    def write_text(self, data):
        self.data = json.loads(data)

module.OUT = Sink()
result = module.main(SimpleNamespace(precision=8192))
result.pop('elapsed_seconds')
saved.pop('elapsed_seconds')
assert result == saved
print('All deterministic certificate fields agree; no file was written.')
PY
```

## Spectral check

The smallest initial bulk margin \(E_{0j}-\max\{6,|J_j|\}\) is exactly \(65/4\), attained at \(E=109/4\), \(|J|=11\). It exceeds the certified radius. Every movable state therefore stays strictly above energy 6 and inside the pure region, while the scalar of multiplicity one at energy 6 stays fixed. With \(a=30\), the central charge is \(c=361\), and \(h=(a+E+J)/2\), \(\bar h=(a+E-J)/2\) satisfy the required lower bound 15. The exact gap remains 6. Integer spins give exact \(T\) invariance, and a finite positive spectrum satisfies the local-finiteness and thermal-convergence requirements.

Exact crossing at \(2i\) also proves the thermal cap analytically. Writing \(P(s)=\sum_\alpha d_\alpha e^{-2\pi sE_\alpha}\), the anchor equation is

\[
P(1/2)-2P(2)=D,
\qquad D=\sqrt2[V_{30}(2i)-V_{30}(i/2)].
\]

For \(q_g=2e^{-18\pi}<1\),

\[
M_{30,6,2}(0)-P(1/2)
=\frac{q_gP(1/2)-2P(2)}{1-q_g}>0.
\]

Each energy contributes a nonnegative term to the numerator; every bulk energy contributes a strictly positive term. Gap at least 6 alone would only give a non-strict inequality. The code separately checks the strict cap throughout the full energy cube.

At the unfitted point \(63/512+(1831/2048)i\), the interval evaluation throughout that cube has strictly positive residual approximately \(2.1317186170\times10^{81}\). Using the same interval displacement for different energy variables remains a valid enclosure: ordinary interval operations contain every allowed choice, without imposing equality of the choices. Thus the nonzero holdout applies to the exact root as well as to the rational center.

## Scope

This result removes integer rounding as an obstruction to these 121 exact equations by allowing real energies. It gives neither rational exact energies, a full modular spectrum, an all-stage sequence, an all-real-\(a\) family, nor a new \(\kappa\) bound. A finite spectrum at positive \(a\) also fails global \(S\) crossing by cusp asymptotics: its reduced function grows exponentially at \(iy\) as \(y\to\infty\), whereas at \(i/y\) the finite primary sum is \(O(y^{-1/2})\).

The proposed split-direction remark also passes symbolic review. If a multiplicity \(n=n_1+n_2\) is split between energies \(E+(n_2/n)s\) and \(E-(n_1/n)s\), its first variation vanishes and its quadratic contribution is \([n_1n_2/(2n^2)]H_j s^2\), where \(H_j\) includes the original multiplicity. The implicit function theorem can adjust the 121 common base energies to retain the old equations. For an extra residual, its quadratic coefficient is

\[
\frac{n_1n_2}{2n^2}
\left[H_{\mathrm{extra},j}-J_{\mathrm{extra}}J_*^{-1}H_{\mathrm{sample},:,j}\right].
\]

Every derivative here must be evaluated at the exact root; substituting the rational center requires an error enclosure. A negative coefficient supplies an initial decrease of a positive extra residual, without establishing that it reaches zero. No additional nonlinear solve or split-direction numerical claim was made in this review.
