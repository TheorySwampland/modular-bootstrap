# Finite count rigidity and the residue lattice

Date: 2026-10-23. Status: an exact obstruction to pointwise count-valued relations from finite physical evaluations or jets is proved. Correct spin-residue lattice bookkeeping also prevents a Fourier normalization or sharp subtraction of the complete vacuum from manufacturing a fractional affine defect. A concrete cusp normalization produces an apparent halfinteger source, but its transition uncertainty already exceeds the strongest quadratic arithmetic demand. These results do not exclude approximate localized certificates or relations specific to an unknown spectrum.

The [entry](../ENTRY.md) was read in full. The target remains the sharp asymptotic gap. This note addresses the noninteger affine-offset opening in [charge tuning of count predictions](charge-tuning-count.md), using the uncertainty criterion in [localized quadratic counting](localized-counting-hierarchy.md). It does not improve the physical bracket. New deductions await separate review.

## Exact response rigidity

Use the full primary column

\[
\Phi_{E,J}(\tau)=\sqrt y\,e^{-2\pi Ey+2\pi iJx},
\qquad K_{E,J}(\tau)=\Phi_{E,J}(\tau)-\Phi_{E,J}(-1/\tau).
\tag{1}
\]

Let \(A\) be a real linear functional formed from finitely many physical evaluations and finite real derivatives at points in the upper half-plane. For each fixed integer \(J\), its response

\[
F_J(E)=A[K_{E,J}]
\tag{2}
\]

is the restriction of an entire exponential polynomial in \(E\). More explicitly, it is a finite sum of polynomials in \(E\) times \(e^{-\beta E}\), with \(\beta>0\); the fixed spin and angular phases enter the coefficients. Differentiating the composed \(S\)-term changes the polynomial coefficients but leaves positive imaginary parts in every exponential. Consequently,

\[
\lim_{E\to+\infty}F_J(E)=0.
\tag{3}
\]

**Proposition.** Suppose that, on a nonempty open energy interval in one fixed spin row, \(F_J(E)\) belongs to a discrete subset of \(\mathbb R\). Then \(F_J\equiv0\).

**Proof.** The continuous image of the interval is connected and lies in a discrete set, so \(F_J\) is constant there. Analytic continuation makes it constant for every real \(E\), and (3) makes that constant zero. \(\square\)

In particular, a finite response cannot be a nonzero exact indicator, an exact residue count, or any other pointwise integer-valued observable on the allowed continuous energy domain. The same proposition applies to any real linear combination of finitely many such responses. It is pointwise in charge: allowing the coefficients, evaluation points, or finite derivative order to depend on charge does not evade this exact statement.

The full canonical vacuum is an algebraic signed quartet of the same columns:

\[
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{4}
\]

This follows by expanding the complete factor \(|1-e^{2\pi i\tau}|^2\). The four terms in (4) are virtual vacuum terms, not additional physical primary states.

Suppose \(A=\sum_j k_jA_j\), and its combined response is discrete-valued on a nonempty allowed energy interval in each of the rows \(J=0,1,-1\). The proposition makes those three row responses identically zero, including at the virtual energies in (4). Therefore

\[
\boxed{A[C_a]=0.}
\tag{5}
\]

Thus an exact pointwise count-valued relation generated this way cannot have a nonzero affine vacuum source. Requiring the relation on every spin row is stronger than needed for (5). Omitting either null term would break the justification of this source identity.

## Correct residue coordinate

Let \(B\) be a sharp energy set containing finitely many primaries, and let

\[
n_r=\mu\{(E,J):E\in B,\ J\equiv r\pmod q\},
\qquad r=0,\ldots,q-1.
\tag{6}
\]

For an integral spectrum, \(n\in\mathbb Z_{\ge0}^q\). Its complete angular Fourier coordinates are

\[
D_\ell=\sum_{r=0}^{q-1}\zeta^{\ell r}n_r,
\qquad \zeta=e^{2\pi i/q},
\qquad
n_r=\frac1q\sum_{\ell=0}^{q-1}\zeta^{-\ell r}D_\ell.
\tag{7}
\]

The arithmetic lattice of \(D\) is \(\mathcal L_q=\mathcal F_q\mathbb Z^q\), where \(\mathcal F_q=(\zeta^{\ell r})\). This is a lattice in the real \(q\)-dimensional conjugate-symmetric Fourier space. It is not a coordinatewise integer condition on the complex numbers \(D_\ell\). Replacing \(D\) by \(D/q\) replaces the lattice by \(\mathcal L_q/q\). The inverse factor \(1/q\) in (7) creates no fractional count obstruction.

More invariantly, if a real linear functional \(\lambda\) takes integer values on \(\mathcal L_q\), it takes integer values on the Fourier transform of every integer residue vector. An invertible change of coordinate must transform both the vector and this arithmetic lattice. Retaining only some Fourier coordinates retains only the projected lattice; that projection need not be discrete. A single rational-cusp cosine moment must not be assigned an integer lattice without this calculation.

For parity, (7) reduces to

\[
D=n_{\rm even}+n_{\rm odd},\qquad
A=n_{\rm even}-n_{\rm odd},\qquad
(D,A)\in\{(u,v)\in\mathbb Z^2:u\equiv v\pmod2\}.
\tag{8}
\]

The inverse formulas \(n_{\rm even}=(D+A)/2\) and \(n_{\rm odd}=(D-A)/2\) produce integers precisely because the parity relation in (8) is part of the lattice.

The vacuum quartet corresponds algebraically to

\[
\nu_a=\delta_{(-a,0)}-\delta_{(1-a,1)}-\delta_{(1-a,-1)}+\delta_{(2-a,0)}.
\tag{9}
\]

Its sharp projection onto any energy set and any spin-residue class is an integer, possibly negative. Its Fourier projection consequently belongs to \(\mathcal L_q\). For parity, a set containing all four terms has residue vector \((2,-2)\) and Fourier vector \((D,A)=(0,4)\). A halfinteger defect inferred by applying the inverse Fourier formula while dropping its lattice relation is spurious.

The same simple fact applies to honestly known unit primary atoms: subtracting their exact zero-or-one contributions from a vector of sharp counts shifts that vector by an integer vector. It cannot create a noninteger affine offset. Soft subtraction has different values and must keep those exact values and the corresponding filter error; no impossibility statement for that case is asserted here.

## An apparent halfinteger cusp source

One concrete normalization illustrates why a fractional source is not enough. Put \(z=(1+i)/2\). Since \(Sz=-1+i\), full \(S,T\)-invariance gives

\[
\sum_{E,J}d_{E,J}\left[
2^{-1/2}(-1)^Je^{-\pi E}-e^{-2\pi E}\right]
=D_0e^{2\pi a}-C_0e^{\pi a},
\tag{10}
\]

where both null factors are exact:

\[
D_0=(1-e^{-2\pi})^2,
\qquad C_0=2^{-1/2}(1+e^{-\pi})^2.
\tag{11}
\]

Divide by \(2D_0e^{2\pi a}\). The source becomes

\[
b(a)=\frac12-\frac{C_0}{2D_0}e^{-\pi a}.
\tag{12}
\]

For a lower reduced-energy bound \(g>\log(\sqrt2)/\pi\), write the left side as \(S_+-S_-\), using the disjoint-support positive filters

\[
f_+(E,J)=\boldsymbol1_{J\ {m even}}
\frac{2^{-1/2}e^{-\pi E}-e^{-2\pi E}}{2D_0e^{2\pi a}},
\]

\[
f_-(E,J)=\boldsymbol1_{J\ {m odd}}
\frac{2^{-1/2}e^{-\pi E}+e^{-2\pi E}}{2D_0e^{2\pi a}}.
\tag{13}
\]

Both obey

\[
0\le f_\pm\le\eta(a,g):=
\frac{2^{-1/2}e^{-\pi g}+e^{-2\pi g}}{2D_0e^{2\pi a}}.
\tag{14}
\]

For a proportional positive gap, \(\eta\) tends to zero exponentially. The normalization that produced (12) has made both observables tiny thermal weights.

To keep the arithmetic information exactly, independently Bernoulli-select unit copies with probabilities \(f_+\) or \(f_-\), and subtract the selected odd count from the selected even count. The resulting variable is integer-valued, has mean \(b=S_+-S_-\), and has variance

\[
U=\int[f_+(1-f_+)+f_-(1-f_-)]\,d\mu.
\tag{15}
\]

For every \(k\in\mathbb Z\), taking the expectation of \((N-k)(N-k-1)\ge0\) gives \(U+(b-k)(b-k-1)\ge0\). This family is equivalent to \(U\ge\{b\}(1-\{b\})\). Yet (14) and the exact source relation imply, even for a positive real measure,

\[
U\ge(1-\eta)(S_++S_-)
\ge(1-\eta)|b(a)|\longrightarrow\frac12.
\tag{16}
\]

The arithmetic demand never exceeds \(1/4\). Therefore this signed quadratic test is automatically satisfied at sufficiently large charge. The source is indeed asymptotically halfintegral, but the actual filter uncertainty is already too large for it to exclude a positive real candidate. This conclusion concerns this relation and this test, not every nonlinear consequence of modularity.

## Remaining opening

The rigidity proposition requires a discrete-valued response on an energy interval. It does not apply when a filter is only close to zero or one, or when a relation is imposed only at the actual unknown discrete primary locations. Finite responses can interpolate specified finite spectral data; proving that every admissible spectrum has those data is a separate problem.

The residue calculation concerns honest sharp counts. Thermal residue moments carry noninteger energy weights, and their complete modular images must be retained before interpreting any fractional source. Exact soft subtraction, a charge-dependent filter, an infinite or boundary-supported functional, and a genuinely spectral-specific relation can lie outside the stated obstruction. Each possible escape still needs a uniform bound on transition uncertainty and thermal tails to use the [localized counting certificate](localized-counting-hierarchy.md#a-finite-modular-exclusion-certificate).

These statements isolate the missing mechanism: neither a finite exact pointwise count relation nor a change of residue coordinate supplies the required noninteger affine congruence. An effective approximate or spectrum-specific relation remains possible, but its fractional offset must exceed its complete localization error.
