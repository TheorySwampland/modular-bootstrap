# Finite Fourier completion and the signed gap

Status: derived on 2026-09-29 and independently reviewed by the review-finite-weil subagent, with no mathematical defect found. This note tests a direct construction from Fourier eigenmeasures, including arbitrary signed correlations between left and right momenta. The overlapping finite rational theta classification has its canonical proof in the [unary-theta note](../cuspidal-discreteness/theta-note.md); this note applies that mechanism to Fourier eigenmeasures and extends the metabolic-lattice formulation to arbitrary real Lorentz boosts.

The construction has a precise obstruction. Every fully modular theta function in the finite lattice-coset class below is a finite complex linear combination of circle Narain theta functions. If its origin is absent and it is nonzero, its signed shifted-energy gap is strictly less than \(1/2\). This conclusion allows cancellations, does not assume coefficient positivity, and remains true after a real Lorentz boost. Thus the arbitrarily large central holes available for ordinary Fourier eigenmeasures do not survive full modular completion within this class.

## Fourier proposal

[Baake–Spindeler–Strungaru](https://arxiv.org/abs/2104.06812), Corollary 7.4, construct, for sufficiently large n, periodic Fourier eigenmeasures

\[
\mu_n=\sum_{m\in\mathbb Z}c_{m\bmod n}\,\delta_{m/\sqrt n},
\qquad \widehat\mu_n=\lambda\mu_n,
\qquad \lambda\in\{1,-1,i,-i\},
\tag{1}
\]

whose coefficients vanish for \(|m|\le\lfloor n/4\rfloor-3\). Their central hole therefore has radius of order \(\sqrt n/4\). This is a genuine source of large-gap signed discrete measures; positivity is not part of that result.

The Fourier eigencondition gives a Gaussian S relation. A target spectrum additionally requires the chirp condition

\[
e^{2\pi iJ}=1,
\qquad J=\frac{p_L^2-p_R^2}{2}.
\tag{2}
\]

Tensoring two measures in (1), projecting onto (2), and restoring S invariance is consequently a finite Weil-invariant completion problem. The theorem below applies to every coefficient matrix on the indicated two-dimensional periodic grid, including correlated matrices. It is stronger than an obstruction to a single product \(\mu_n\otimes\overline{\mu_n}\).

## Lattice class

Work in \(\mathbb R^{1,1}\) with

\[
Q(p)=\frac{p_L^2-p_R^2}{2},
\qquad
E(p)=\frac{p_L^2+p_R^2}{2}.
\]

Let L be an even integral lattice of signature \((1,1)\), let \(D=L^*/L\), and assume its finite quadratic form has a self-dual isotropic subgroup. Here an isotropic subgroup H obeys \(Q|_H=0\bmod1\), and self-dual means \(H=H^\perp\) for the associated discriminant pairing B.

For each \(\gamma\in D\), define

\[
\Theta_\gamma(z)=\sum_{p\in L+\gamma}
e^{-2\pi yE(p)+2\pi ixQ(p)},
\qquad z=x+iy.
\tag{3}
\]

Consider any finite coset combination \(F_c=\sum_{\gamma\in D}c_\gamma\Theta_\gamma\), with arbitrary complex coefficients. Assume only that the resulting function obeys

\[
F_c(z+1)=F_c(z),\qquad
F_c(-1/z)=|z|F_c(z).
\tag{4}
\]

Then \(\sqrt yF_c\) is invariant under the full modular group. The corresponding signed primary spectrum uses the shifted energy E and spin J=Q, so it automatically lies in the pure cone \(E\ge|J|\). It has no prescribed Virasoro vacuum.

## Finite averaging and lattice reduction

Poisson summation gives the standard Weil matrices

\[
\rho(T)_{\gamma\delta}
=e^{2\pi iQ(\gamma)}\delta_{\gamma\delta},
\qquad
\rho(S)_{\gamma\delta}
=|D|^{-1/2}e^{-2\pi iB(\gamma,\delta)}.
\tag{5}
\]

There is no signature phase because the signature difference is zero. The representation has finite image: it factors through the congruence group of the level of D. These facts, and the following spanning theorem, are stated in [Bieker, §2.1 and Theorem 3.1](https://arxiv.org/html/2108.08107v2#S3.Thm1): if D has a self-dual isotropic subgroup, its invariant vectors are spanned over \(\mathbb C\) by the characteristic vectors \(1_H\) of such subgroups. No positivity hypothesis is present.

The [canonical proof's finite averaging step](../cuspidal-discreteness/theta-note.md) handles dependencies such as \(\Theta_\gamma=\Theta_{-\gamma}\): an invariant function admits invariant coefficients after averaging over the finite dual Weil image, without changing the function. This step depends on the representation and the theta transformation law, not on a product decomposition of L. The resulting coefficients are \(\bar c=\sum_H\alpha_H1_H\). The preimage

\[
\Lambda_H=\{p\in L^*:p\bmod L\in H\}
\tag{6}
\]

is an even unimodular lattice of signature \((1,1)\), by the overlattice argument in that proof. Therefore

\[
\boxed{F_c=\sum_H\alpha_H\Theta_{\Lambda_H}.}
\tag{7}
\]

The [canonical proof's null-basis argument](../cuspidal-discreteness/theta-note.md) identifies each such lattice with a circle radius \(R>0\). In the fixed positive/negative decomposition its momenta are

\[
p_L=\frac{m/R+nR}{\sqrt2},\qquad
p_R=\frac{m/R-nR}{\sqrt2},\qquad m,n\in\mathbb Z,
\]

up to signs that do not change its theta function. Its spectrum is exactly

\[
E_R(m,n)=\frac{m^2/R^2+n^2R^2}{2},
\qquad J_R(m,n)=mn.
\tag{8}
\]

Consequently (7) is a finite circle-theta combination. A real Lorentz boost preserves L's evenness, discriminant form, and the proof; it changes the circle radii in the final expression.

## Exact signed gap

Use \(\Theta_R=\Theta_{1/R}\), combine coincident radii, and normalize the remaining radii to \(R\ge1\):

\[
F_c=\sum_{R\in\mathcal R}a_R\Theta_R,
\qquad |\mathcal R|<\infty,
\qquad a_R\ne0.
\tag{9}
\]

If the origin coefficient vanishes, \(\sum_Ra_R=0\). A nonzero combination then has largest radius \(R_*>1\). Its scalar at

\[
E_* = \frac1{2R_*^2}
\]

has coefficient \(2a_{R_*}\ne0\). No smaller radius contributes there: its first momentum energy is larger, every winding energy is at least \(1/2\), and every nonzero spin has E≥1. No term has a smaller positive energy. Hence

\[
\boxed{g(F_c)=\frac1{2R_*^2}<\frac12.}
\tag{10}
\]

This is the finite-radius case of the unit's independently proved [signed-circle theorem](../homogeneous-direction/README.md); the short argument here makes the new reduction self-contained after the finite Weil spanning theorem. It works for complex coefficients as well as real signed integer spectra. Integerization of the finite coefficient vector cannot improve the bound.

## Explicit periodic grid

The hypothesis on D is automatic for the grids used in (1). For example, set

\[
L=\sqrt{2N}\mathbb Z\oplus\sqrt{2N}\mathbb Z
\quad\text{in the }(p_L,p_R)\text{ coordinates}.
\]

Then

\[
D=(\mathbb Z/2N\mathbb Z)^2,
\qquad Q(r,s)=\frac{r^2-s^2}{4N}\bmod1.
\]

The diagonal subgroup \(H=\{(r,r)\}\) is isotropic and has order \(2N=\sqrt{|D|}\), hence is self-dual. For an arbitrary BSS level n, including odd n, choose \(N=2n\), so \(L=2\sqrt n\mathbb Z^2\). Its dual contains \((1/\sqrt n)\mathbb Z^2\), and every coefficient array periodic under \(\sqrt n\mathbb Z^2\) belongs to its finite coset span. Every nonzero modular completion in that span with zero origin coefficient therefore satisfies (10).

There is an even more explicit formula for a separate lattice choice in lightcone coordinates

\[
p_L=(x+y)/\sqrt2,\qquad p_R=(x-y)/\sqrt2,
\qquad Q=xy.
\]

Choose \(L=\sqrt n\mathbb Z^2\) in these coordinates; this is the hyperbolic lattice \(U(n)\), not the coordinate image of the preceding rectangular BSS lattice. Then \(D=(\mathbb Z/n\mathbb Z)^2\) and \(Q(r,s)=rs/n\). The invariant basis is given by

\[
H_d=\{(r,s):d\mid r,\ (n/d)\mid s\},\qquad d\mid n,
\tag{11}
\]

as in Bieker, Corollary 4.3. The preimage lattice has \(x=dk/\sqrt n\), \(y=\sqrt n\ell/d\). Thus every fully modular function in this coset span has the concrete form

\[
F_c=\sum_{d\mid n}a_d\Theta_{\sqrt n/d}.
\tag{12}
\]

No positivity or product factorization is assumed in this formula.

## Scope

The obstruction closes finite periodic Fourier constructions and finite-dimensional full modular projections in the stated metabolic lattice class. It does not classify all locally finite Fourier eigenmeasures, nonperiodic correlated supports, finite discriminant forms without a self-dual isotropic subgroup, or infinite sums defined only after nonabsolute cancellation. An infinite sum belongs to the earlier circle obstruction if its resulting radius measure satisfies \(\int R\,d|c|(R)<\infty\); the finite theorem does not supply that bound for an arbitrary infinite-level limiting procedure.

In particular, any nonzero gap-preserving difference of two target spectra with \(\kappa a\ge1/2\) lies outside this finite Weil class. This is a restriction on a homogeneous construction mechanism, not a universal upper bound on \(\kappa_*\), and it supplies neither the target vacuum nor an all-real-a existence family.
