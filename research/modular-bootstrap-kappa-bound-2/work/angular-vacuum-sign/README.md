# Angular vacuum sign with moving parameters

Date: 2026-09-29. Starting revision: `83aa47b`. The unit's [entry](../../ENTRY.md) and [problem](../../input/problem.md) were reread. This branch constructs an absolutely swappable angular functional with the favorable complete-vacuum sign at all sufficiently large real central charges. Its spin-one coefficient is negative at the proposed gap, and a uniform estimate proves that arbitrary positive mixtures of the moving five-angle family cannot repair it within the available vacuum budget. A separate infinite heat construction has favorable vacuum and justified swapping but fails at a moving spin. **No improvement of the established \(\kappa_*\le0.402044\) is proved.**

Write \(A=(c-1)/24\), \(a=2A\), \(E=\Delta-a\), and \(J=h-\bar h\in\mathbb Z\). Pure primary labels satisfy \(E\ge|J|\). In the parity convention, an exclusion needs \(\sum_\alpha d_\alpha\mathcal A(E_\alpha,J_\alpha)=K<0\) with every allowed \(\mathcal A\ge0\). The Fourier convention used in the continuum branch is vacuum plus primary sum equal to zero, so its favorable vacuum sign is positive.

## Admissible negative vacuum

The multiplier \(p_s(J)=(J^2-1)^2e^{-sJ^2}\) is nonnegative on the entire real spin axis and annihilates the two original vacuum-null frequencies. Its real-line angular implementation uses

\[
w_s(\theta)=(\partial_\theta^2+1)^2
\left[(4\pi s)^{-1/2}e^{-\theta^2/(4s)}\right].
\]

For fixed \(T>0\) and \(0<s<T/32\), choose the moving temperature \(t=AT\). The sharp absolute spectral-swapping condition is satisfied at every charge. The complete vacuum and its spin-one primary coefficient obey

\[
\lim_{A\to\infty}A K_G(A)=-\frac{2\pi}{T}e^{2\pi^2/T}<0,
\]

\[
\lim_{A\to\infty}A\mathcal G_A(2\kappa A,1)
=-\frac\pi T\left(e^{-8\pi^2\kappa/T}+\frac12e^{-2\pi^2\kappa/T}\right)<0
\qquad(\kappa>0).
\]

Both are limits over all positive real \(A\), with the full null-state factors retained. This resolves the vacuum-sign and swapping requirements together; the remaining defect is a negative primary coefficient at an explicitly allowed gap label.

For the entire moving endpoint family \(L\in[\pi/2,\pi)\), \(t_L=\sqrt{\pi L-L^2}\), the complete vacuum has the uniform lower bound

\[
K_L(A)>\frac\pi{4t_L}e^{8\pi^2A/t_L}\qquad(A\ge1).
\]

Any positive measure over this family, including infinitely many charge-dependent locations, with finite vacuum cost \(V_\mu=\int K_L\,d\mu\), satisfies

\[
\left|\int\mathcal A_L(E,1)\,d\mu(L)\right|
\le18V_\mu e^{-4\pi\sqrt{2AE}}.
\]

Preserving negative vacuum in \(\lambda_A\mathcal G_A+\int\mathcal A_Ld\mu_A\) forces \(V_{\mu_A}<\lambda_A|K_G|\). At \(E=2\kappa A\), the permitted repair is thus exponentially smaller than the negative Gaussian coefficient. For every fixed positive \(\kappa\), all sufficiently large real \(A\), and arbitrary positive \(\lambda_A\) and \(\mu_A\), this proposed repair fails. The proof does not assume a fixed observation set. See [the complete derivation](repair-cost.md), [independent review](repair-review.md), and [recorded verification](repair-verification.json).

## Complementary construction

The [moving Gaussian report](moving-filter/REPORT.md) and [density derivation](moving-filter/density.md) prove three additional facts. First, its conditional continuous vacuum density has the negative singularity \(2\log|J|+O(1)\), yielding negative vacuum at large filter width for every fixed positive temperature. Second, the natural angular implementation permits absolute spectral swapping exactly when \(s<t/(32A)\); equality diverges. Third, at every fixed parameter choice its complete coefficient has an unavoidable negative spin-one tail. The large-width vacuum limit alone is therefore insufficient. On the bounded range \(A\ge4\), \(0<t\le\pi/2\), the vacuum is strictly positive throughout the parameter range \(0<s\le t/(32A)\), including the endpoint where absolute swapping fails. These statements passed [independent review](review.md).

The [two-endpoint theorem](moving-filter/endpoint.md) rules out a signed combination of two members of the five-angle family when both endpoint parameters \(r=t/L\) tend to zero, equivalently when both outer angles \(L\) tend to \(\pi\). Its uniform differentiated estimates include arbitrarily close parameters and arbitrarily charge-dependent coefficients. The theorem is specific to two members; growing numbers of signed atoms remain outside it.

The [continuum report](continuum-vacuum/REPORT.md) gives an automatic favorable Fourier vacuum: take \(f=\widehat g-g\), where \(g\) belongs to the report's regular Gaussian seed class, is nonzero, separately even in each momentum, nonnegative on real momenta, and vanishes at every integer spin and all four vacuum labels. The class includes the absolute convergence needed for complex-vacuum Fourier evaluation. Then

\[
\mathcal V_A[f]=\int_{\mathbb R^2}W_A(p)W_A(q)g(p,q)\,dp\,dq>0.
\]

For \(A\ge1\), the density factor is \(W_A(p)=\cosh(2\pi\sqrt{2A}\,p)-\cosh(2\pi\sqrt{2(A-1)}\,p)\). Every finite positive mixture of periodic trigonometric seeds fails a fixed-spin tail, even with charge-dependent degree and temperature. Infinite Poisson seeds repair every fixed-spin tail but fail at \(J\asymp E^{1/3}\), and their absolute spectral swapping remains unproved.

The [periodic heat seed](continuum-vacuum/heat-seed.md) closes that convergence issue in a concrete infinite family:

\[
g=e^{-\pi t(p^2+q^2)}(1-\cos(2\pi J))^2
\sum_{n\in\mathbb Z}e^{-\sigma n^2}e^{2\pi inJ}.
\]

It has strictly positive vacuum and absolute modular swapping whenever \(\sigma t>4\pi A\). Nevertheless its transformed coefficient is negative when \(J\) is the nearest integer to \(\tfrac12(2\pi tE/\sigma)^{1/4}\) at large \(E\), although every fixed-spin tail is positive. Joint control of energy and spin is essential. The continuum proof and heat supplement have a separate [review](continuum-vacuum/review.md).

## Certified design benchmark

The [Gaussian-measure branch](gaussian-measure/REPORT.md) supplies a fully certified finite-charge radial Fourier polynomial at \(A=10\), degree 19. Exact rational root counting proves positivity on the entire primary half-line above gap ratio \(0.9000000000061\ldots\), and Arb proves the favorable four-term vacuum sign. An explicit linear correction removes a narrow negative interval missed by a sampled design. This is a test of the certification procedure, not an improved bound or a family valid at all large charges. Its [independent review](gaussian-measure/review.md) checks the stored certificate without rerunning optimization.

The broader remaining possibility requires signed cancellation beyond the proved endpoint cone, or a different nonlocal seed that controls the joint energy-spin support. A polynomial construction would also need a certified degree-versus-charge family. The earlier [fixed-observation theorem](../finite-sample-asymptotic/REPORT.md) applies to fixed finite evaluation locations; none of the new moving-parameter results here assumes that restriction. Neither that theorem nor the restricted failures in this branch settle arbitrary charge-dependent signed Gaussian measures.

## Replay

Run these read-only verifiers from the repository root:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/verify_repair.py
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/moving-filter/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/continuum-vacuum/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/gaussian-measure/verify_record.py
```

The first three have saved numerical records next to their source; the fourth reads the exact [coefficient record](gaussian-measure/certificate.json). Analytic proofs establish the infinite-support and all-large-real-charge statements. No archived source bytes or canonical result were changed by this branch.
