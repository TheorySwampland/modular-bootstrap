# Signed angular repair and its remaining odd-spin condition

Date: 2026-09-29. Starting revision: `627d6ae`. This branch proves that signed endpoint measures can overcome the earlier vacuum-cost obstruction on every even spin and at spins \(\pm1\), at all sufficiently large real central charges. The other odd spins remain uncontrolled. It also proves two broad restrictions on nonperiodic T-null seeds and a uniform vacuum theorem for arbitrary growing filter degree. **No bound below the established \(\kappa_*\le0.402044\) is obtained.**

The unit's [entry](../../ENTRY.md) and [problem](../../input/problem.md) were reread. Write \(A=(c-1)/24\), \(a=2A\), \(E=\Delta-a\), and \(J=h-\bar h\in\mathbb Z\). The exact target gap is \(E_1=2\kappa A\), and pure support means \(E\ge|J|\). All statements retain these shifts and allow the selected functional to depend on the real charge.

## Signed separation beyond two endpoints

The [signed-measure theorem](signed-measure/REPORT.md) proves the following. For every real \(A\ge1\) and every finite \(g\ge2\), there are finitely many endpoint parameters \(r_i\in(0,1]\) and real coefficients \(a_i\) such that

\[
\sum_i a_i\mathcal A_{r_i}(E,J)\ge0
\quad\text{for all }E\ge\max(g,|J|),
\quad J\in2\mathbb Z\cup\{-1,1\},
\]

\[
\sum_i a_iK_{r_i}(A)<0.
\]

Here \(\sum_\alpha d_\alpha\mathcal A_r=K_r\) is the exact five-angle parity identity, with the complete vacuum-null factors. Every finite signed combination is absolutely swappable. The theorem is an existence result for coefficients, not an explicit formula.

The proof first excludes a positive measure representing all endpoint vacuum values on this restricted primary set. Analytic continuation to \(r\to\infty\) makes every source-null primary integral at most linear in \(r\), while

\[
K_r(A)\sim\frac{12\pi^2A^2}{r}e^{8\pi Ar}.
\]

A separate closed-cone argument, using a positive anchor, tightness, and uniformly integrable hotter moments, then yields a finite signed separator. Nonrepresentability alone is not used as a substitute for this closure proof.

The separator can be confined to any fixed interval \((0,R]\), with \(0<R\le1\), once the gap exceeds a threshold depending on \(R\). Thus for every fixed \(\kappa>0\), it exists with \(g=2\kappa A\) for all sufficiently large real \(A\), even when all parameters lie in an arbitrarily small fixed endpoint interval. Within the range of the previous two-filter theorem, at least three distinct nonzero atoms are required. The number and locations may depend on \(A\).

This establishes a real escape from the positive-mixture and two-member obstructions. A universal gap certificate still requires the same signed coefficients to be nonnegative at **every odd spin \(|J|\ge3\)**. The proof gives no such sign. Its review is [here](signed-measure/review.md); the [delegated-route review](child-review.md) independently checks the closure argument and fixed-interval corollary.

## A necessary row bound for T-null seeds

The [transverse Poisson theorem](transverse-poisson.md) applies without a periodic multiplier or finite angular support. Rotate real momenta to \(u=(p+q)/\sqrt2\), \(v=(p-q)/\sqrt2\), so \(J=uv\) and \(E=(u^2+v^2)/2\). Let a real centrally even Schwartz seed \(G\) vanish whenever \(uv\in\mathbb Z\), with

\[
|G(u,v)|\le C e^{-\pi(\alpha u^2+\beta v^2)},
\qquad \alpha,\beta>0.
\]

Writing \(F=\widehat G\), exact Poisson summation gives

\[
\left|\sum_{j\in\mathbb Z}F(j/y,y)\right|
\le\frac{2C|y|}{\sqrt\beta}
\frac{e^{-\pi\alpha y^2}}{1-e^{-3\pi\alpha y^2}}.
\]

The zero dual sample vanishes because the seed is T-null. If every primary coefficient above a finite gap is nonnegative, each term on a sufficiently high row is bounded by this sum. In particular the scalar Fourier coefficient must have Gaussian decay. A positive scalar coefficient exceeding the bound forces negative action elsewhere on that integer-spin row, with an explicit lower bound on the total negative action.

For a **nonzero nonnegative** seed, the additional condition \(\alpha\beta\ge1\) makes such primary positivity impossible above every finite gap. The scalar marginal vanishes at zero, while the row estimate and a polynomial Hardy uncertainty theorem force it to be a constant Gaussian or zero. Nonnegativity then contradicts the nonzero seed. The critical equality case is included. The exact published uncertainty statement and unchanged source PDF are recorded with a SHA-256 hash in [source/README.md](source/README.md). The [independent review](transverse-review.md) checked its normalization and both cases.

This restriction covers arbitrary coupled energy-spin dependence inside the stated envelope, including signed representations whose total seed is nonnegative. It does not exclude broader envelopes \(\alpha\beta<1\) or sign-changing seeds with a vanishing marginal. Complex-vacuum continuation and modular spectral swapping remain separate requirements for a proposed application.

## An angular-tail restriction at every temperature

The [nonperiodic-seed theorem](nonperiodic-seed/REPORT.md) treats

\[
g(p,q)=e^{-\pi t(p^2+q^2)}\psi(J),
\qquad \psi(J)=\int e^{2\pi i\nu J}\,d\mu(\nu),
\qquad \psi(n)=0\ (n\in\mathbb Z),
\]

where \(t>0\) and \(\mu\) is a finite even real signed measure with all moments, unbounded support, and one fixed sign outside a compact interval. Its scalar transform eventually has that sign and zero exponential decay rate. A negative sign directly fails primary positivity; a positive sign contradicts the Poisson row bound. Thus negative integer-spin coefficients occur above every finite gap, for every \(t>0\).

This excludes all nonzero nonnegative finite trigonometric filters multiplied by \(e^{-sJ^2}\), including arbitrary charge-dependent degrees and coefficients. The simple \(\sin^2(\pi J)e^{-sJ^2}\) seed already has an eventually negative scalar coefficient, with an explicit threshold. These seeds have favorable complete Fourier vacuum, and absolute modular swapping is proved in the nonempty range \(s<\pi t/(4A)\); their failure therefore persists for valid modular functionals. Angular measures that change sign arbitrarily far out and general coupled seeds remain outside this theorem. See [the independent review](nonperiodic-seed/review.md).

## Arbitrary growing cosine degree

The [growing-filter theorem](growing-filter/REPORT.md) proves strictly positive parity vacuum for

\[
p_n(J)=\left(\cos\frac{LJ}{2n}-\cos\frac L{2n}\right)^{2n}
\]

for every integer \(n\ge1\), real \(A\ge1\), \(0<t\le\pi/2\), and \(0<L<\pi\). This includes all endpoint-circle choices and arbitrarily fast degree growth. Its continuous-density proof avoids the center-atom approximation that loses uniformity at small angular spacing. Positive mixtures inherit the sign, while signed mixtures remain open. The lower bound contains a degree-dependent factor, so it does not establish a uniform repair-cost bound. The theorem passed [independent review](growing-filter/review.md).

## Replay and remaining task

All four print-only verifiers have recorded outputs and passed independent replays:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/verify_transverse.py
uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/signed-measure/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/nonperiodic-seed/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/growing-filter/verify.py
```

The analytic proofs establish the unrestricted parameter and energy statements; the numerical records check normalization and implementation. No archived source was edited, and this branch made no commit or canonical change.

The signed endpoint result leaves a specific constructive problem: obtain coefficients, or an equivalent dual argument, that also control all remaining odd-spin rows. The seed route must additionally escape the Poisson and uncertainty restrictions while proving complex-vacuum evaluation and spectral swapping. Neither open condition is supplied by a finite primary scan, and neither is resolved here.
