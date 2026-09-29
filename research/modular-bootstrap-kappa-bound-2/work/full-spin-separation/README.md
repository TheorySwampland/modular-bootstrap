# Full-spin separation attempt

Date: 2026-09-29. Starting revision: `e3758ec`. The [entry](../../ENTRY.md) and [problem](../../input/problem.md) fix the full modular spectrum class and all-large-real-charge quantifier. Put \(A=(c-1)/24\), \(E=\Delta-2A\), and \(J\in\mathbb Z\); the physical region is \(E\ge|J|\). This batch seeks a genuine full-spin extension of the previously proved finite signed endpoint separator. It establishes stronger separation and obstruction statements, but no improved universal gap bound. The audited \(\kappa_*\le0.402044\) is unchanged.

## Constructive advance

The [growing odd-spin window](odd-null/REPORT.md) admits a finite signed endpoint functional with negative complete vacuum and nonnegative primary action on every even spin and every odd spin \(|J|\le2m-1\), for every fixed \(A\ge1\), gap \(g\ge2\), and finite degree \(m\). There is no degree-dependent gap penalty. Consequently the window can cover any prescribed finite energy interval and can grow arbitrarily fast with the real charge. This conclusion uses closed-cone separation with a separate strictly positive anchor, not a finite spin scan.

The construction still needs control of its signed coefficients. Its normalized product filter converges locally to \(\cos^2(\pi J/2)\), but its angular total variation grows exponentially at an exact calculated rate. The limiting angular mass reaches \(\pm\pi\), outside every fixed positive-temperature endpoint support. Absolute dominated passage to an infinite-spin certificate therefore fails along these normalized measures.

The [thermal tail-completion lemma](tail-repair.md) gives a different completion mechanism. At each charge where the audited HMR functional has its proved signs, its strictly positive primary tail has a lower bound \(C_{A,\beta}e^{-\beta E}\) for every \(\beta>0\). It can therefore dominate the exponentially decaying negative tail of any finite angular combination. A precise comparison \(L(F,H)<U(F,H)\) would preserve positivity in the narrow band below the current thermal gap and yield a full-support contradiction. The report supplies global tail bounds that reduce such a comparison to finitely many bounded spin curves, once the coefficients are known. The nonconstructive window theorem does not establish the required comparison.

## Full-cone constraint

The [full endpoint cone](full-cone/REPORT.md) has an exact alternative: either a finite signed endpoint combination separates the complete physical domain, or a positive Radon measure on that domain represents every endpoint observation. This auxiliary measure has all positive-temperature moments; it is not claimed to be an admissible modular spectrum.

Any such representation forces an odd-spin fourth moment of Cardy size. At fixed \(A\), with \(P(s)=\int e^{-sE}d\nu\),

\[
\limsup_{s\downarrow0}s e^{-8\pi^2A/s}P(s)\le2\pi,
\qquad
\liminf_{s\downarrow0}s^7e^{-8\pi^2A/s}
\int_{J\text{ odd}}(J^2-1)^2e^{-sE}d\nu
\ge768\pi^5A^2.
\]

Thus its odd support cannot eventually obey \(|J|\le C E^\alpha\) for any \(\alpha<3/4\). An explicit discrete positive integer spectrum with any prescribed finite gap attains both leading endpoint asymptotics with \(J\asymp E^{3/4}\). That model does not solve the exact intermediate-parameter identities. It demonstrates that the endpoint growth requirement alone is compatible with purity, integrality, and local finiteness.

## Larger seed obstruction

The [angular support theorem](oscillatory-seed/REPORT.md) closes the entire class

\[
g(p,q)=e^{-\pi t(p^2+q^2)}\psi((p^2-q^2)/2),\qquad t>0,
\]

where \(\psi\ge0\) is nonzero, vanishes at every integer, and is the Fourier transform of a finite angular measure with all absolute moments. Arbitrarily many sign changes and unbounded support of that measure do not help: full integer-spin positivity of \(\widehat g\) forces its scalar Laplace transform to decay fast enough that the measure has bandwidth strictly below one. The double integer zeros then force the measure to vanish. Every nonzero seed in this class has negative primary action above every finite gap, even when its parameters depend on charge.

A separately tested coupled seed prescribes a positive Gaussian scalar marginal and can satisfy the necessary scalar decay bound. Its normalization introduces nonreal poles, whose residues force negative action at every fixed nonzero integer spin along an unbounded energy sequence. This excludes that concrete coupled construction while leaving general coupled seeds and mixtures of distinct radial temperatures open.

## Bounded design

The [finite product-filter experiment](odd-null/design-report.md) uses \(A=100\), \(g=80.38\), corresponding to \(\kappa=0.4019\), and exact endpoint nodes. The mixed dictionary with degrees \(1,2,3,5\) and seven locations \(r=0.970,0.975,\ldots,1\) has a rigorous positive dual witness on 28 physical points. A 512-bit Arb solve encloses all exact dual weights strictly above zero. Therefore **no signed coefficient vector on these 28 exact filters** can have negative complete vacuum and nonnegative action on the full physical domain. The result is independent of a coefficient bound, but specific to the stated finite dictionary and charge.

Broad endpoint grids produced fitted candidates whose negative tail was missed by the training cutoff; Arb rejects them at explicit larger-energy physical points. The [baseline experiment](design/REPORT.md) also exposed floating-point underflow after vacuum normalization. It supplies an analytic two-node combination with vacuum minus one that is strictly positive on **every** physical spin throughout \(g\le E\le100A\), for every real \(A\ge100\), followed by a negative scalar tail. Its [independent review](design/review.md) passes both that continuous-band proof and a separate seven-node Arb obstruction.

The [finite-charge HMR comparison](hmr-design/REPORT.md) tests whether a thermal addition repairs this actual band-positive combination. At \(A=100\), one low-energy scalar point gives the numerical requirement \(\log\lambda\le-22044.88977\), while a distant odd-spin point gives \(\log\lambda\ge407.87828\). This is a strongly unfavorable diagnostic for this candidate. The complete hypergeometric kernels and two quadrature orders were used, but the quadrature and omitted-tail errors are not certified. Moreover the all-dimension sign theorem has not been certified at this charge, and the sampler returns a negative HMR action at \(E=100\). The experiment is not an implementation of that theorem's unknown sufficient charge threshold, and its failure is not asserted for other angular combinations or growing-charge choices.

## Review and replay

The [window review](odd-null/window-review.md), [limit review](odd-null/limit-review.md), [full-cone review](full-cone/review.md), [angular/coupled review](oscillatory-seed/coupled-review.md), and [thermal completion review](tail-repair-review.md) pass their stated analytic claims. A [second completion review](odd-null/tail-review.md) checks the ratio criterion, and the [kernel review](hmr-design/kernel-review.md) checks the exact finite-charge normalization, branch, and high-energy tail constant. The primary HMR kernel premise used for thermal completion remains exactly the one declared in the existing thermal audit; no new external theorem or source snapshot is introduced here.

From the repository root, replay the print-only normalization checks with:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/full-cone/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/oscillatory-seed/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/design/certify-near-one.py
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-dual.py research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-near.json research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-mixed.json research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-broad.json
```

The three analytic component directories retain the executed stdout in `verification.json`; the design reports link their separate interval certificates and numerical records. These checks verify exact constants, Fourier normalization, endpoint asymptotics, residue signs, and the stated finite-dictionary exclusions. The unbounded-domain claims rest on the linked analytic proofs and independent reviews. The HMR comparison report provides its slower numerical replay commands separately.

The remaining constructive requirement is quantitative: produce one full-spin functional, or certify the thermal completion comparison at every sufficiently large real charge for a gap coefficient below \(0.402044\). A finite-charge numerical candidate, an arbitrarily large finite spin window, and matching endpoint asymptotics do not supply that conclusion separately.
