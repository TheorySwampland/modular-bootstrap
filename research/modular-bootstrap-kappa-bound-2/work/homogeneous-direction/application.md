# Exact integer transport and the band lift

Circle theta differences provide an explicit nonlinear family of integer spectral motions. The family is closed under finite radius changes, has exact modular invariance and thermal convergence, and can tune a first level when a specified negative reservoir is already present. Its available first levels are at most 1/2 in shifted energy. The [signed-circle gap theorem](README.md) shows that absolutely thermally summable combinations cannot remove this limitation by cancellation.

This note tests a proposed solution of the missing crossing-only lift in [the band construction](../analytic-integerization/band-lift.md). It does not assume or construct an admissible vacuum seed, and gives no new κ interval.

## Exact direction

Use the radius normalization

\[
E_R(m,n)=\frac{m^2/R^2+n^2R^2}{2},\qquad J(m,n)=mn,
\qquad m,n\in\mathbb Z,\quad R\ge1.
\tag{1}
\]

Then \(E_R\ge|J|\), and \(J\in\mathbb Z\). In the target theory at any \(a>0\), these shifted coordinates mean

\[
h=\frac{a+E_R+J}{2},\qquad
\bar h=\frac{a+E_R-J}{2};
\]

thus every point is uncensored in the precise target convention. No radius-dependent change of a is involved.

Let \(\mu_R\) count all lattice vectors, including the origin, and put

\[
\sigma_R=\frac12(\mu_R-\delta_{(0,0)}).
\tag{2}
\]

This is a positive integer counting measure: every nonzero lattice vector belongs to a pair \((m,n),(-m,-n)\) at exactly the same \((E,J)\), so every nonorigin multiplicity of \(\mu_R\) is even. Coincidences between more pairs only add integer weights. The first shifted energy is

\[
g_R=\frac1{2R^2}.
\]

For R>1, its scalar multiplicity in \(\sigma_R\) is one; at R=1 it is two, because momentum and winding first levels coincide.

The complete primary transform is

\[
\Theta_R(z)=\sum_{m,n\in\mathbb Z}
 e^{-2\pi yE_R(m,n)+2\pi ixmn}.
\]

Poisson summation gives \(\Theta_R(-1/z)=|z|\Theta_R(z)\), so \(F_R(z)=\sqrt y\Theta_R(z)\) is fully modular invariant. The origin-removed \(\sqrt y\Theta_{\sigma_R}=\tfrac12(F_R-\sqrt y)\) is not invariant by itself. Its crossing defect is, however, independent of R. Consequently

\[
\nu_{R_1,R_0}=\sigma_{R_1}-\sigma_{R_0}
=\tfrac12(\mu_{R_1}-\mu_{R_0})
\tag{3}
\]

is an exact signed integer homogeneous direction. Its origin cancels, both signs have pure support, and each Jordan part is thermally convergent. It is a change involving infinitely many additions and removals, consistently with [finite-variation rigidity](../convex-formulation/duality.md).

For \(R>1\), \(\nu_{R,1}\) has a positive unit scalar at \(g_R\), and its negative Jordan part is supported on E≥1/2. Thus it is a concrete low-energy insertion with an exactly specified infinite deletion reservoir. It is not a positive addition.

## Conditional replacement

Suppose \(V_a+\sqrt y\Theta_\mu\) is an actual target reduced partition function and the integer measure \(\mu\) contains \(\sigma_{R_0}\) as a submeasure. Define

\[
\rho=\mu-\sigma_{R_0}\ge0,
\qquad
\mu_{R_1}^{\rm new}=\rho+\sigma_{R_1}.
\tag{4}
\]

Then \(\mu_{R_1}^{\rm new}\) is positive integer, locally finite, pure, and thermally convergent at every temperature. Its reduced partition function differs from the original one by the invariant direction (3), so full S and T invariance and the unique vacuum remain intact. Its exact gap is

\[
\widehat E_1(\mu_{R_1}^{\rm new})
=\min\left\{\inf\operatorname{supp}_E\rho,\frac1{2R_1^2}\right\},
\tag{5}
\]

with the first infimum interpreted as infinity if the remainder is empty. Every \(b\in(0,1/2]\) can therefore be selected by \(R_1=(2b)^{-1/2}\), provided the remainder has no states below b. The inserted radius sector actually attains b.

For a specified pair, the weaker and exact positivity condition is simply \(\mu\ge\nu_{R_1,R_0}^-\), where the superscript denotes the negative Jordan part. The full-reservoir premise in (4) is an easily stated sufficient condition. Neither condition is known for an admissible seed in the present research problem. A smooth atomless positive relaxed spectrum cannot dominate the nonzero atomic negative part, so this replacement cannot be applied directly to such a seed.

The reservoir changes the crossing source if inserted from scratch. Specifically,

\[
V_a+\sqrt y\Theta_\rho+\sqrt y\Theta_{\sigma_R}
=\left(V_a-\tfrac12\sqrt y\right)
+\sqrt y\Theta_\rho+\tfrac12F_R.
\]

Solving for a positive remainder with the modified source is an additional existence problem, not a consequence of knowing \(F_R\). Thus the modular family is not a free reservoir for a previously fitted candidate.

## Continuous reservoir selection

There is a concrete special case in which the same family converts continuous spectral data to integer data. Fix \(1\le R_0<R_1\), let \(L=\log(R_1/R_0)\), and average with logarithmic radius measure:

\[
\bar\sigma=\frac1L\int_{R_0}^{R_1}\sigma_R\frac{dR}{R}.
\]

This is a positive continuous measure with explicit inverse Laplace data. In the scalar row its density is

\[
\frac{d\bar\sigma_0}{dE}
=\frac1{2LE}\left[
\sum_{m\ge1}\mathbf1_{[m^2/(2R_1^2),\,m^2/(2R_0^2)]}(E)
+\sum_{n\ge1}\mathbf1_{[n^2R_0^2/2,\,n^2R_1^2/2]}(E)
\right].
\]

For \(J\ne0\), let m range over the positive divisors of \(|J|\), put \(n=J/m\), and define

\[
R_\pm(E;m,J)^2=\frac{E\pm\sqrt{E^2-J^2}}{n^2}.
\]

The spin-J density for E>|J| is

\[
\frac{d\bar\sigma_J}{dE}
=\frac1{2L\sqrt{E^2-J^2}}
\sum_{\substack{m>0\\m\mid |J|}}
\sum_{\epsilon\in\{+,-\}}
\mathbf1_{[R_0,R_1]}(R_\epsilon(E;m,J)).
\]

There is no atom at E=|J|: the two roots meet at a single radius, a set of zero averaging measure, and the square-root singularity is locally integrable. Indicator endpoint conventions do not affect these densities. The scalar formula follows from \(|d\log R/dE|=1/(2E)\) on both axes. For nonzero spin, each positive divisor labels exactly one antipodal vector pair, and \(|dE/dR|=2\sqrt{E^2-J^2}/R\), proving the displayed factor.

Every \(\sigma_R\) has the same crossing defect, so \(\sigma_R-\bar\sigma\) is homogeneous. Therefore, suppose a positive relaxed seed has the target's unique vacuum, pure support, integer spins, full modular invariance, and thermal convergence at every positive temperature, together with a decomposition

\[
\mu_{\rm real}=\rho+\bar\sigma
\]

with \(\rho\) a positive integer counting measure. Replacing \(\bar\sigma\) by any \(\sigma_R\) then produces a positive integer, fully modular spectrum. This is exact selection of a continuous sector, with no perturbative iteration. Its negative continuous part is dominated by the averaged reservoir already present in the seed. The first shifted level is again the minimum in (5), and the selected circle sector always has a level at or below 1/2.

Thermal convergence is explicit:

\[
P_{\bar\sigma}(t)
\le\frac12(1+t^{-1/2})^2\frac{R_1-R_0}{L}.
\]

The seed decomposition and integer remainder are additional, presently unverified construction requirements. This conditional selection does not assert that an arbitrary continuous relaxed seed has the required form. It also does not supply proportional gaps as a tends to infinity.

## Thermal cost and nonlinear motion

For every t>0,

\[
P_{\sigma_R}(t)=\frac{\Theta_R(it)-1}{2}
\le\frac12(1+t^{-1/2})^2R.
\tag{6}
\]

This gives a cap for (4) by adding the displayed bound to \(P_\rho(t)\). On compact radius intervals the cap is uniform. No finite-temperature convergence or local-finiteness problem arises from a finite radius change.

Each lattice state moves continuously at fixed integer spin, with

\[
\partial_R E_R=-\frac{m^2}{R^3}+n^2R,
\qquad |\partial_RE_R|\le\frac{2E_R}{R}.
\]

The thermally weighted absolute transport rate satisfies

\[
\frac12\sum_{(m,n)\ne(0,0)}
 |\partial_RE_R(m,n)|e^{-2\pi tE_R(m,n)}
\le-\frac1{\pi R}\frac{d}{dt}P_{\sigma_R}(t)<\infty.
\tag{7}
\]

One can sum over antipodal vector pairs before combining coincidences, so crossing levels cause no ambiguity. The full finite-radius replacement is exact; it does not rely on a linearized inverse or a Newton approximation. The derivative of the primary measure is the locally finite distribution

\[
\partial_R\sigma_R
=-\frac12\sum_{(m,n)\ne(0,0)}
 (\partial_RE_R)\,\delta'_{E_R}\otimes\delta_{mn}.
\]

It is a homogeneous modular tangent and has first-derivative rather than ordinary-measure spectral data. The tangent vanishes at R=1 by T duality; for R>1 its first momentum level has nonzero velocity. This illustrates why an invariant lift for energy motion may naturally have distributional inverse data.

## Integerization limitation

If a positive real seed has noninteger atoms, adding an integer signed measure leaves their fractional coefficients unchanged. A diffuse component likewise cannot be removed by adding a countable atomic signed measure. Thus the integral directions (3) rearrange integer spectra; they do not convert a generic relaxed real spectrum into an integer one.

Real coefficients in theta superpositions can change fractional weights, but positivity then requires their negative atomic or continuous part to be dominated by the starting seed. Moreover, if both the initial and final spectra are supported on E≥b≥1/2, their homogeneous difference is also supported there. The signed-circle gap theorem forces any absolutely thermally summable circle representation of that difference to vanish. This rules out a nontrivial high-gap replacement even when real coefficients and continuous radius mixtures are permitted.

Adding a homogeneous direction directly to a nonmodular rounded candidate also leaves its crossing residual unchanged. Such a direction is relevant only as freedom in a lift, or as a motion between already modular spectra; it cannot by itself repair a nonzero crossing defect.

## Crossing-only band lift

The linear construction in [band-lift.md](../analytic-integerization/band-lift.md) uses points

\[
(E_{mn},J_{mn})=(E_0+m+n,J_0+m-n)
\]

and seeks a lift \(\dot{\mathcal G}=-\delta\mathcal G+\mathcal I\) with S-invariant \(\mathcal I\). Its allowed summable coefficient series produces an energy-motion distribution supported entirely at E≥E₀. The finite nonzero weight-rounding source is also supported at those same energies.

Suppose E₀>1/2 and choose \(\mathcal I\) from an absolutely thermally summable circle superposition, expressed in the same symmetric gauge:

\[
\mathcal I_c(p,q)=(pq)^{1/4}\int\Theta_R(p,q)\,dc(R),
\qquad \int R\,d|c|(R)<\infty.
\]

If the lift equation holds on an open patch, analytic continuation makes it an identity of Laplace transforms on their common convergence domain. The inverse spectral distribution of \(\mathcal I=\dot{\mathcal G}+\delta\mathcal G\) is therefore supported at E≥E₀, and its origin coefficient vanishes. The signed-circle gap theorem then forces \(\mathcal I=0\). The lift reduces to the raw-transform correction, whose quotient has the logarithmic singularity already proved in the band note. Hence a nonzero finite rounding source has no such summable circle-theta lift on a band above 1/2.

The support statement uses injectivity of the transform, including the energy-derivative distributions generated by motion. Here it can be justified spin by spin. Fix a strictly larger convergence temperature and exponentially tilt both sides. The signed theta measure becomes finite in total variation, while the moving-band side is a sum of deltas and first derivatives with summable coefficients. Continuing the Laplace variable vertically gives equality of their Fourier transforms as tempered distributions; Fourier uniqueness gives equality of the distributions and therefore equality of their supports. The nonvanishing gauge factor \((pq)^{1/4}\) cancels before applying this argument. Restricting to a fixed spin leaves a discrete energy lattice with spacing two, but no special spacing is needed for the support argument.

Independent review proves a stronger restriction for this particular linearized source: at any allowed E₀, a nonzero finite weight-rounding error on the fixed band has no summable energy-motion lift whose ungauged invariant inverse is an ordinary pure, integer-spin, thermally convergent signed measure. Purity gives the holomorphic angular continuation used in transform uniqueness. That uniqueness would identify the ordinary measure with the finite rounding measure plus

\[
-\sum_{m,n}D_{mn}u_{mn}\,
\delta'_{E_{mn}}\otimes\delta_{J_{mn}}.
\]

The band points are distinct and locally finite. An ordinary locally finite measure cannot contain a nonzero delta derivative at an isolated point, so every \(D_{mn}u_{mn}\) must vanish. One elementary check uses smooth test functions supported near that point whose sup norm tends to zero while their derivative at the point stays one. An ordinary measure gives a vanishing limit, whereas a nonzero delta derivative does not. The remaining finite rounding measure would itself be homogeneous, contradicting finite-variation rigidity unless the rounding source is zero.

This is an order mismatch in the inverse spectral data, not a statement about arbitrary residual balls. Radius derivatives such as (7) supply invariant distributions rather than ordinary measures and are outside this stronger restriction. Likewise an exact finite energy change is a difference of ordinary endpoint measures, so the nonlinear replacement and continuous-sector selection above are not excluded. The stronger result only addresses the fixed-band first-order correction of a finite weight change.

This excludes ordinary theta superpositions as the proposed high-band lift. It does not exclude an invariant distribution with different spectral data, a construction that revises low levels at intermediate stages, or a nonlinear transport scheme outside the fixed band. The exact radius motion above supplies an example of nonlinear invariant transport, but its low states below 1/2 prevent it from solving the proportional-gap problem at large a.

## Review

The circle gap and summability premises are proved and independently reviewed in [the main note](README.md). The exact replacement and the high-band application are separately reviewed in [application-review.md](application-review.md). The ordinary orbifold and Hecke reductions are recorded in [hecke-orbifold-review.md](hecke-orbifold-review.md).
