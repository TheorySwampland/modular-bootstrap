# Review of the scalar rank correction

Date: 2026-09-23. Two independent full reads of [scalar-rank-correction.md](../output/scalar-rank-correction.md), equations (1)–(25), passed. The construction cancels the actual scalar square-root overlap exactly, preserves every retained mixed moment, and retains the negative relative-cost rate. The review does not establish the complete inverse-energy or threshold estimates.

## Binomial and reserve audit

The first reviewer independently derived the exact generating identity and checked the entire growing spin range. With \(m=K+1\), the binomial lift satisfies

\[
q_j\,d\omega_j=b_jt(E)\frac{dE}{E},\qquad
\sum_jb_jj^\ell=0\quad(0\le\ell\le2K+1).
\]

Therefore the full correction, including its nonzero scalar trace, preserves every \(\mathsf D^k v\) test through k=K and every energy-only moment. The scalar profile alone would not preserve general mixed tests; the exact sum over all spin rows is essential.

The coefficient estimate is uniform for every \(|j|\le m\), including the outer rows. The elementary product gives \(|b_j|\le e^{-50j^2/a}\), whereas the reserve loss is less than \(e^{20j^2/a}\). The geometric density factor is at most one. Thus

\[
\|q/H_a\|_\infty=\|t/H_{a,0}\|_\infty
\]

has no spin-count or polynomial loss. The growing order m is controlled at every finite a; no local central-binomial or fixed-spin asymptotic is used. The shell remains strictly physical and lies between the shaped cutoffs for all \(a\ge200\), including the endpoint scale because the lower energy endpoint is omitted.

## Capacity and actual-source audit

The second reviewer independently checked the exact capacity profile and residual estimate, then read the complete lift to verify that the scalar adjustment does not spoil the moment equations.

The logarithmic derivative of \(\rho_a=H_{a,0}/\sqrt E\) exceeds 12 on the whole scalar shell. Consequently the final unit interval has

\[
I_a/A_a\le1+(e^{12}-1)^{-1}<2.
\]

The lower bound

\[
A_a\ge\frac{\epsilon_0}{3^{10}\sqrt u}
 e^{-2\pi\sqrt5}a^{-21/2}e^{4\pi\sqrt u\,a}
\]

and the actual scalar vacuum estimate

\[
|\langle g_C,n_a\rangle|
\le\frac{550\kappa}{\pi}a^{3/2}e^{4\pi\sqrt\kappa\,a}
\]

give precisely the stated constant \(C_R\) and power \(a^{12}\). The residual is bounded from the actual source and the reserve norm of the given r; it is not assumed to be small. The profile coefficient is its exact residual divided by the exact positive capacity, so the sign and identity \(\langle g_C,q\rangle=-e_a\) hold without an asymptotic replacement.

The resulting bound \(\|q/H_a\|_\infty\le2W+C_Ra^{12}e^{-\delta a}\) and total bound \(3W+C_Ra^{12}e^{-\delta a}\) were checked independently. Since \(\delta>3/2\), a mixed-union rate strictly below \(-3/80\) is preserved.

## Energy scope audit

Both reviewers checked that \(g_C\) is a legitimate Hilbert row, with squared norm C, and is independent from the old finite mixed span because its scalar trace is \(\sqrt E\), whereas those traces are analytic and vanish at least linearly at zero. The canonical operator \(12|g_C\rangle\langle g_C|\) therefore annihilates the corrected numerator.

One antecedent clarification was incorporated before freezing: exact orthogonality to the augmented mixed space is asserted when r already matches the mixed moments. For arbitrary r, the correction preserves their existing overlaps. This qualification does not change a formula or cost estimate.

Appending this row removes the particular missing-direction argument based on \(g_C\). It supplies no estimate for the remaining inverse-weighted cross-Gram spectrum, full energy or actual threshold functional. The independent verdict is PASS within this scope.

## Finite arithmetic record

The following standard-library replay checks the nine new rational comparisons used for the reserve loss, derivative estimate, source exponent gap and endpoint geometry:

```sh
uv run --no-project python - <<'PY'
from fractions import Fraction as F
assert F(19,100) > F(3,16)
assert F(12,7)**2 < 3
assert F(32)*F(22,7)/(3*F(12,7)) < 20
assert F(23,50)**2 > F(21,100)
assert F(300,23)-F(65,600) > 12
assert F(9,20)**2 < F(21,100)
assert F(8,25)**2 > F(1,10)
assert 12*(F(9,20)-F(8,25)) == F(39,25) > F(3,2)
assert F(21,100)-F(1,200) == F(41,200)
print('Nine finite comparisons pass.')
PY
```

All nine comparisons passed, as did text control-byte and diff checks. These calculations use the stated elementary bounds \(3<\pi<22/7\) as analytic inputs. They do not prove the all-order binomial identity, actual vacuum estimate, exact capacity normalization or the full analytical inequalities; those were checked separately above.
