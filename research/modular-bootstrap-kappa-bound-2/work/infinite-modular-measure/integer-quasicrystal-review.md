# Independent review of integer mass and Fourier self-duality

Date: 2026-09-29. Reviewer: Lacia, independent review agent. This review checks the proposition and explicit example in [the proof note](integer-quasicrystal.md). It does not certify the separate analytic interpolation note or establish a result for the full target spectrum class.

## Scope

The first claim concerns a nonzero, locally finite, tempered measure with unit atoms on the full signed momentum plane, satisfying \(\mathscr F_B\mu=\mu\), where \(B=\operatorname{diag}(1,-1)\) and the ordinary Fourier kernel is \(e^{-2\pi i x\cdot\xi}\). The circle classification additionally assumes \(Q(\Lambda)\subset\mathbb Z\).

The second claim concerns the particular Kurasov–Sarnak polynomial in Section 3, positive parameters \(\ell_1,\ell_2\), irrational ratio, and the specific symmetrization \(\nu=\mu+\widehat\mu\). It does not exclude other correlated constructions.

## Rigidity check

The argument is valid. Fourier positivity gives positive definiteness of the atomic weight function by the localized convolution argument in the note. The bound \(|A(x)|\le A(0)\) forces \(A(0)=1\). Equality at each support point makes that point a period, so the support is a locally finite additive subgroup. If its real span were proper, its Fourier transform would have continuous translation invariance in a perpendicular direction, contradicting its nonzero locally finite atomic form. Poisson summation then gives covolume one and \(\Lambda^*=B\Lambda\).

The even integral Gram matrix has determinant \(-1\). The primitive null vector argument produces a hyperbolic basis and the displayed circle lattice. Its first positive energy is exactly \(\tfrac12\min(R^2,R^{-2})\). Removing the origin would destroy the Fourier identity.

The extension to positive integer atom masses with origin mass one is sound. Arbitrary larger origin mass is outside this classification. Integer degeneracies after folding momentum signs do not imply unit masses on the signed plane; the note correctly retains this distinction. The origin-atom conclusion for general positive pure-point eigenmeasures retains the tempered-distribution setting of the convention.

## Quasicrystal check

The primary source checked is [Kurasov–Sarnak, *Stable polynomials and crystalline measures*, arXiv:2004.05678v1](https://arxiv.org/html/2004.05678v1), especially equations (27), (39), (41), (42), and Theorem 2(i), (iii). The source supplies the trace formula, simple zero multiplicities, evenness, and finite intersection with every arithmetic progression.

The normalization in the note is correct. The source uses \(\widehat h(\gamma)=\int h(t)e^{i\gamma t}\,dt\). Setting \(\xi_j=2\pi\ell_j\) and \(h(t)=\phi(t/(2\pi))/(2\pi)\), then using evenness, gives the ordinary Fourier convention of the note. In that convention, for \(n\ge1\),

\[
-2n\ell_2\,[z_1^0z_2^{2n}]\log P
=-2n\ell_2\frac{(-1)^{n+1}}{n3^n}
=(-1)^n\frac{2\ell_2}{3^n}.
\]

Irrationality makes this frequency contribution unique. Finite intersection with the progression \(2\ell_2\mathbb Z\) leaves these masses unchanged in \(\nu\) for all sufficiently large \(n\). They alternate sign and tend to zero without vanishing. Thus \(\nu\) is Fourier invariant, fails positivity, and cannot acquire integer masses under any nonzero common scalar.

The source contains normalization or typographical slips in equations (2), (29), and (44); the review uses the mutually consistent trace formulas (27), (39), and (40) instead. Equation (6) of the proof note correctly specifies \(n\ge1\) and extracts \([z_1^0z_2^{2n}]\log P\), equivalently \([z_2^{2n}]\log P(0,z_2)\).

## Verdict

Both claims pass independent review with the precise hypotheses and coefficient convention above. No substantive mathematical gap was found. They close the stated restricted mechanisms and do not determine \(\kappa_*\), produce an admissible target spectrum, or settle endpoint attainability.
