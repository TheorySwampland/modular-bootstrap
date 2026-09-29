# Hecke and orbifold extension

The circle-span obstruction in [README.md](README.md) survives all fixed finite Hecke operations and the standard ordinary and exceptional \(c=1\) orbifolds discussed here. The identities below were checked independently of the circle-measure sieve. They identify these constructions with circle superpositions; they do not classify every possible homogeneous modular spectrum or every possible orbifold action.

## Normalization

Write

\[
F_R(z)=\sqrt y\,\Theta_R(z)
=\sqrt y\sum_{m,n\in\mathbb Z}
 e^{-\pi y(m^2/R^2+n^2R^2)+2\pi ixmn},
\qquad z=x+iy.
\tag{1}
\]

Thus \(F_R\) is modular invariant, \(F_R=F_{1/R}\), and the self-dual radius is \(R=1\). Its lattice energy is \(E=(m^2/R^2+n^2R^2)/2\). The common reduction from a full \(c=1\) partition function is multiplication by \(\sqrt y|\eta(z)|^2\). This is the normalization of equation (3.8) of [Benjamin, Collier, Fitzpatrick, Maloney, and Perlmutter, *Harmonic analysis of 2d CFT partition functions*](https://arxiv.org/html/2107.10744#S3.SS1.SSS1).

## Hecke identity

For \(N\ge1\), use the normalized weight-zero operator

\[
H_N f(z)=N^{-1/2}\sum_{ad=N}\sum_{b=0}^{d-1}
 f\!\left(\frac{az+b}{d}\right).
\tag{2}
\]

Then

\[
\boxed{H_NF_R=\sum_{d\mid N}F_{R\sqrt N/d}.}
\tag{3}
\]

For a prime \(p\), the second term of

\[
H_pF_R=p^{-1/2}\left[F_R(pz)+\sum_{b=0}^{p-1}F_R((z+b)/p)\right]
\]

equals

\[
\sqrt y\sum_{p\mid mn}
e^{-\pi y(m^2/R^2+n^2R^2)/p+2\pi ixmn/p}.
\]

The condition \(p\mid mn\) is the union of \(p\mid m\) and \(p\mid n\). These two sums are \(F_{R/\sqrt p}\) and \(F_{R\sqrt p}\). Their intersection, after \((m,n)=(pu,pv)\), is exactly \(p^{-1/2}F_R(pz)\). Inclusion-exclusion therefore proves (3) for primes, including the origin coefficient.

For completeness, the required Hecke algebra follows directly from (2). For a 1-periodic function,

\[
H_pH_{p^k}=H_{p^{k+1}}+H_{p^{k-1}},\quad k\ge1,
\qquad H_mH_n=H_{mn}\quad\text{if }(m,n)=1.
\tag{4}
\]

To check the first identity, insert the \(k+1\) divisor terms of \(H_{p^k}\). Evaluation at \(pz\) supplies the terms with denominator \(p^j\), \(0\le j\le k\), of \(H_{p^{k+1}}\). In the evaluations at \((z+c)/p\), the \(j=k\) term combines the residues \(c+pb\) into all residues modulo \(p^{k+1}\). For \(j<k\), remove a factor \(p\) from numerator and denominator; periodicity makes the sum over \(c\) equal to \(p\) copies of the corresponding \(H_{p^{k-1}}\) term. The normalizing factors give (4). The coprime identity follows by the bijection of the two residue sums modulo their coprime denominator factors.

The prime formula and this recurrence give

\[
H_{p^k}F_R=\sum_{j=0}^{k}F_{Rp^{k/2-j}}.
\]

Multiplying over the prime factors of \(N\) proves (3). In particular, no extra factor \(p^{-1/2}\), Euler factor, or multiplicity is missing from the right side.

## Ordinary orbifold

Let \(O_R\) be the reduced partition function for the reflection orbifold of the circle at radius \(R\). Equations (3.15)–(3.17) of the same [primary research source](https://arxiv.org/html/2107.10744#S3.SS1.SSS1) state that its radius-dependent part is \(F_R/2\), its remaining part is independent of \(R\), and \(O_1=F_2\). Consequently,

\[
\boxed{O_R=\frac12F_R+F_2-\frac12F_1.}
\tag{5}
\]

In particular, \(O_R-O_S=(F_R-F_S)/2\). The source's footnote 13 explicitly notes that this reduced orbifold need not have a positive inverse Laplace transform. The signed coefficients in (5) are therefore consistent with its meaning; these are identities of reduced functions, not assertions that every circle coefficient is a physical degeneracy.

## Exceptional orbifold

The standard exceptional theories are the quotients of the self-dual circle by the tetrahedral, octahedral, and icosahedral rotation groups, acting through the diagonal \(SO(3)\) symmetry. This construction and its cyclic subgroup action are described in §8.7 of [Ginsparg, *Applied Conformal Field Theory*](https://arxiv.org/pdf/hep-th/9108028). His self-dual radius is \(r=1/\sqrt2\), so the conversion to (1) is \(R=\sqrt2r\). The original research reference identified there is Ginsparg, *Curiosities at c = 1*, Nuclear Physics B 295 (1988), 153–170, [doi:10.1016/0550-3213(88)90249-0](https://doi.org/10.1016/0550-3213(88)90249-0). The formulas below are derived directly rather than inferred from the inaccessible text of that original article.

Use the ordinary orbifold sum, with no discrete-torsion phase,

\[
Z_G=\frac1{|G|}\sum_{gh=hg}Z_{g,h},
\qquad
Z_{g,h}=\operatorname{Tr}_{\mathcal H_g}
\left(hq^{L_0-1/24}\bar q^{\bar L_0-1/24}\right).
\tag{6}
\]

The reduction by \(\sqrt y|\eta|^2\) is common to every term and will be understood below. Three elementary observations evaluate this sum.

* A cyclic subgroup \(C_n\) of rotations about one axis acts, after conjugation, as a circle shift by \(1/n\) of a period. Its quotient has radius \(1/n\), which is T dual to radius \(n\). Thus its complete reduced commuting-pair sum is \(nF_n\). Equivalently, projection sets \(m\in n\mathbb Z\), the twisted sectors allow \(w\in\mathbb Z/n\), and the union is precisely the circle lattice at radius \(1/n\).
* Two nonidentity rotations in \(SO(3)\) with different axes commute only when both are half-turns about perpendicular axes. One can conjugate them to the half-period circle shift and circle reflection. In the shift-twisted sector the winding is \(w\in\mathbb Z+1/2\); reflection sends \((m,w)\) to \((-m,-w)\). There is no fixed winding label. Reflection therefore acts off-diagonally on the paired Fock spaces and has zero trace at every energy. Such a commuting pair contributes zero to (6).
* Every remaining pair other than \((1,1)\) belongs to exactly one maximal cyclic subgroup, namely the rotations about its axis. The contribution for an axis of order \(n\), after removing \((1,1)\), is \(nF_n-F_1\).

The axis counts are geometrical: a tetrahedron has four vertex-face axes and three opposite-edge axes; a cube has three opposite-face, four opposite-vertex, and six opposite-edge axes; an icosahedron has six opposite-vertex, ten opposite-face, and fifteen opposite-edge axes. Thus

| Group | Order | Maximal cyclic subgroup count |
| --- | ---: | --- |
| Tetrahedral \(T\) | 12 | \(4C_3,\ 3C_2\) |
| Octahedral \(O\) | 24 | \(3C_4,\ 4C_3,\ 6C_2\) |
| Icosahedral \(I\) | 60 | \(6C_5,\ 10C_3,\ 15C_2\) |

Substitution into

\[
F_G=\frac{1}{|G|}\left[F_1+
\sum_{\text{axis }A}\bigl(n_AF_{n_A}-F_1\bigr)\right]
\tag{7}
\]

gives the exact identities

\[
\boxed{
\begin{aligned}
F_T&=\tfrac12(2F_3+F_2-F_1),\\
F_O&=\tfrac12(F_4+F_3+F_2-F_1),\\
F_I&=\tfrac12(F_5+F_3+F_2-F_1).
\end{aligned}}
\tag{8}
\]

The same count for the order-\(2n\) dihedral rotation group has one \(C_n\) axis and \(n\) perpendicular \(C_2\) axes and recovers \(F_{D_n}=F_n/2+F_2-F_1/2=O_n\), for \(n\ge2\). This is a consistency check of the normalization and the vanishing-sector argument.

## Scope of the obstruction

Every finite linear combination of (3), (5), and (8), including finite iterations of these Hecke operators, is a finite circle superposition. Normalize all resulting radii to \(R\ge1\) and combine equal radii. If its origin cancels and the result is nonzero, some largest radius \(R_*>1\) survives. The scalar at \(E=1/(2R_*^2)\) has coefficient \(2c_{R_*}\ne0\), since every other normalized circle starts above this energy. Its signed gap is therefore strictly less than \(1/2\).

There is also a direct extension to the absolute radius-measure class in README.md. If \(\int R\,d|c|(R)<\infty\), the normalized image of a radius under any summand of \(H_N\) is

\[
\rho_{N,d}(R)=\max\{R\sqrt N/d,\ d/(R\sqrt N)\}\le\sqrt N R,
\quad d\mid N,\ R\ge1.
\]

Hence a fixed \(H_N\) sends \(c\) to a signed radius measure \(c_N\) satisfying

\[
\int R\,d|c_N|(R)\le\tau(N)\sqrt N\int R\,d|c|(R),
\]

where \(\tau(N)\) is the number of positive divisors. For an ordinary orbifold mixture, (5) sends \(c\) to

\[
\tfrac12c+C\delta_2-\tfrac12C\delta_1,
\qquad C=\int dc,
\]

which again has finite first radius moment. Adding finitely many exceptional terms preserves that condition. The full signed-measure theorem in README.md therefore applies after origin cancellation, even when the initial circle or ordinary-orbifold mixture is not finite.

This extension does not cover unbounded Hecke-index sums without a convergence estimate, products of partition functions with a different reduction, radius derivatives represented by distributions, conditionally defined radius sums, alternative group actions, or arbitrary modular functions. It supplies no new bound on \(\kappa_*\).

## Review record

The Hecke formula was checked from the lattice sum and the residue form of its operator algebra. The ordinary-orbifold formula and radius normalization were checked against the cited equations. A separate source-and-group-action subtask independently checked the exceptional axis counts, the cyclic radius conversion, and the zero-trace argument for perpendicular half-turns. No numerical truncation or fitting enters these results.
