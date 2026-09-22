# Review of mixed thermal moment matching

Date: 2026-09-23. Two independent full audits of [mixed-thermal-union.md](../output/mixed-thermal-union.md), equations (1)–(23), passed. The union preserves the old thermal family with \(T=\lfloor a/16\rfloor\) and adds the growing angular family with \(N=K=\lfloor a/256\rfloor\). One jointly selected output matches its actual all-spin source moments with relative-cost rate strictly below \(-3/80\).

## Scalar module audit

The full scalar restriction includes the \(\mathsf D_0^k v_n\) terms. Its common clearing power is

\[
L_s=\max\{T+33,N+65+6K\}.
\]

Both the upper module bound and exact minimality were checked. With \(P_m=U_mF_0+xV_mF_1\), the recurrence gives

\[
V_m(0)=(-1)^{m-1}(m-1)!c^{-(m-1)}\ne0.
\]

The last Q term in \(v_n\) therefore has an exact rational coefficient pole of order \(n+1\). The scalar update satisfies

\[
q_{\rm new}(0)=-(\ell+1)(\ell+2)q(0),
\]

independently of p. Explicitly, at clearing exponent \(\ell=n+1+2k\),

\[
q_{n,k}(0)=
\frac{(-1)^{n+k+1}(n+2k+1)!}
{c^{n+1}d_{n+1}}\ne0.
\]

The infinitely many Stieltjes poles make the representation with rational coefficient pairs unique. Thus the pole cannot be removed by changing representation. Individual linear combinations can cancel their leading coefficients, but the endpoint generators attain the common maximum.

Padding the smaller module to \(L_s\) preserves the balanced polynomial degree bounds. Every scalar term vanishes at E=0, including the derivative terms, since \((\mathsf D_0^kv_n)(0)=4^{-k}v_n(0)\). The constrained Markov space therefore retains its zero at x=1 and has interpolation degree \(2L_s\). The scalar \(82^{2L_s}\) bound applies to this complete constrained space; it does not require that the scalar restriction remain in the old thermal span or be Hankel odd.

Both reviews requested one wording correction, incorporated before freezing: the interior analytic continuations are entire in x; the physical global windows retain their cutoff. This does not change a module formula or cost estimate.

## Mixed norm audit

The intrinsic decomposition \(f=f_0+g\), with \(f_0=f(\cdot,0)\) and \(g=f-f_0\), cancels the old thermal family from g. Its angular module therefore needs only \(L_a=N+65+6K\), irrespective of the length of the old thermal interval. Neither auxiliary component is asserted to be a modular null row. The whole union is a union of genuine null rows, while the cost proofs for its components use only their algebraic properties.

The physical denominator is measured against f itself on the wide scalar patch and the nonzero narrow spinning patches. The comparison

\[
H_J\le H_0,\qquad
\frac{d\omega_J}{d\omega_0}
\le\frac{41}{\sqrt{1665}}<2
\]

was checked on the stated narrow patch. Summing over its \(2K\) nonzero spin nodes gives

\[
\mathcal D_a(g)\le\mathcal D_p(f)+4K\mathcal D_s(f_0).
\]

This is a valid comparison of both density and measure. It does not incorrectly replace the spinning row measure by the scalar one. Consequently the bound \(A_s+4K A_a\) controls arbitrary cancellation in the original union, without extracting or bounding its coefficients. The case K=0 is separate: g and the spinning denominator vanish.

The source splitting is exact over all physical spins. In particular, the scalar restriction is evaluated against the entire actual source, not just its scalar row. The actual-source functional has the correct sign for \(\langle f,n_a+r\rangle=0\). Weighted Hahn–Banach produces one simultaneous output on the mixed reserve. The pointwise representative, endpoint convention, shell geometry and optional even-spin symmetrization are consistent.

## Dimension and rate audit

For \(m=\lfloor a/256\rfloor\), the inequality \(T\ge16m\) is exact. For \(a\ge1024\), \(m\ge4\), which implies

\[
65+7m\le33+16m\le T+33,
\qquad
64+5m\le32+16m\le32+T.
\]

Thus \(L_s=T+33\), and the angular k=0 orders are already contained in the old thermal interval. The independent constraint count is \(T+1+K(N+1)\), not the sum of the two unadjusted family sizes. The highest-spin-coefficient argument establishes independence of the added k-positive generators.

The two upper rates are

\[
\frac{\log82}{8}-w_s<-\frac3{80},
\qquad
\frac{14\log166+2\log(12e)}{256}-w_a<-\frac9{64}.
\]

The additional factor \(4K\) is polynomial and leaves these rates unchanged. The maximum is therefore strictly below \(-3/80\). No wider spinning patch or smaller angular slope is needed for this result.

The following standard-library check replays the new finite rational comparisons:

```sh
uv run --no-project python - <<'PY'
from fractions import Fraction as F
assert F(41)**2 < 4*F(1665)
assert 65+7*4 <= 33+16*4
assert 64+5*4 <= 32+16*4
assert F(9,2)/8-F(3,5) == -F(3,80)
assert F(14*6+2*4,256)-F(1,2) == -F(9,64) < -F(3,80)
print('Five finite comparisons pass.')
PY
```

These checks passed, as did text control-byte and diff checks. The comparisons at m=4 combine with the displayed positive linear slopes to cover every m greater than four. They do not establish modular closure, the Markov determinant theorem, the actual vacuum bound or dual existence; those are analytic inputs and arguments checked separately.

## Scope

The independent verdict is PASS for exact mixed moment matching with the actual all-spin source and decaying relative reserve cost. This retains the earlier thermal constraints and adds a quadratically growing angular family. It does not prove full Schur-energy control, threshold cancellation, completeness of the small-eigenvalue span or the final positive integer spectrum.
