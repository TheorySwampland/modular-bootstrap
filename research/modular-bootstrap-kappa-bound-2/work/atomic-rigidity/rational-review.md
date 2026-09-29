# Independent review of rational atomic sharpness

## Verdict

**PASS.** The full [rational.md](rational.md) has been read independently. Its construction yields a nonzero signed rational atomic homogeneous modular kernel, with all-temperature absolute convergence, strict purity margin \(1/12\), zero scalar sector, exact gap \(13/12\), infinite holomorphic separation rank, and a Gaussian bound in the entire elliptic variables. The stated fixed-\(a\) Cardy cap follows. The same argument realizes every discrete exact gap \(13/12+M/3\), \(M\ge0\).

No substantive correction is needed. The denominators are necessarily unbounded; the result supplies neither integer multiplicities nor a positive target partition. This review checks the convergence construction and uses the separately reviewed finite-jet surjectivity and elliptic arithmetic theorem in their established scope.

## Complete Gaussian norm

For fixed \(C>0\), use

\[
\|G\|_C=\sup_{z,v\in\mathbb C}|G(z,v)|e^{-C(|z|^2+|v|^2)}.
\]

Every finite Fourier orbit sum has finite norm. Indeed,

\[
\left\|e^{\alpha z+\beta v}\right\|_C
=\exp\!\left(\frac{|\alpha|^2+|\beta|^2}{4C}\right).
\]

Thus arbitrarily large finite frequencies remain available for the same fixed \(C\). A norm-Cauchy sequence \(G_n\) converges uniformly on compact sets to an entire \(G\), and

\[
\|G-G_n\|_C\le\liminf_{m\to\infty}\|G_m-G_n\|_C.
\]

This proves norm convergence and completeness. Reality and all required symmetries pass through compact convergence, so they define a closed real subspace. The proof correctly avoids assuming boundedness of the translation operators on this fixed Gaussian norm.

For any \(R>0\), Cauchy's estimate gives

\[
|[z^rv^s]G|\le\|G\|_Ce^{2CR^2}R^{-(r+s)}.
\]

Every fixed spectral coefficient is a finite linear combination of these Taylor coefficients, because the elliptic coordinate has zero constant term and the normalized eta products have constant term one. The spectral coefficient functionals are therefore continuous.

## Rational layer interpolation

At total degree \(D\), a rational basis of the admissible layer is

\[
Q^rW^s-Q^sW^r,
\qquad r>s,\quad r+s=D,\quad r-s\in6\mathbb Z.
\]

Rational coordinates in this basis mean rational spectral coefficients. An arbitrary unrelated real basis would not give that interpretation.

Full finite-jet surjectivity supplies a preimage of each basis element with every lower spectral coefficient zero. Selecting finitely many preimages gives a real linear right inverse \(R_D\) into finite orbit sums and a finite bound

\[
\|R_D\delta\|_C\le M_D|\delta|.
\]

Surjectivity of only the isolated top layer would not suffice: the full jet map is used to impose all lower zeros simultaneously.

Choose a rational target within \(2^{-D}/(1+M_D)\) of the current layer. The correction has norm at most \(2^{-D}\), makes the current layer exactly rational, and leaves every earlier coefficient exactly unchanged. No uniform bound on \(M_D\) is required.

The correction series converges in the complete norm. Each coefficient is rational because it **eventually stabilizes exactly** at the selected rational value and coefficient extraction is continuous. Rationality does not follow merely from taking a limit of rational numbers. The same stabilization retains the leading pair \(Q^6-W^6\) and all lower zeros.

## Protected frequency

Finite-jet surjectivity survives deletion of any finite set of full rotation-reflection frequency orbits. A linear functional annihilating every remaining orbit jet produces a polynomial in the two integer frequency coordinates that vanishes outside a finite lattice set. On each integer vertical line it has infinitely many zeros, so it vanishes identically in one variable; its coefficient polynomials then vanish at every integer in the other. The polynomial is zero, and the original annihilator proof still applies.

At each stage the used and protected frequency sets are finite. The rationalizing correction may avoid every protected orbit. A fresh ray orbit \(\ell(1,3)\) can then be chosen outside the current support. The same surjectivity supplies a finite sum \(A_D\), avoiding both the fresh and protected orbits, with the same spectral jet through degree \(D\) as \(G_{\ell(1,3)}\). Hence

\[
V_D=G_{\ell(1,3)}-A_D
\]

has zero spectral jet through that degree and a nonzero Fourier coefficient on the fresh orbit. A nonzero real multiple \(\epsilon_DV_D\) can have arbitrarily small Gaussian norm; choose it at most \(2^{-D}\). Protecting this orbit prevents any later change to that coefficient.

The combined rationalization and protection costs are bounded by \(2\sum_D2^{-D}\). Thus protection does not compromise one fixed Gaussian bound. Fourier extraction on the compact physical torus is continuous for compact convergence, so the protected modes persist as actual nonzero coefficients of the entire limit.

## Infinite separation rank

If \(G\) had a finite-dimensional left section span, paired period one would give

\[
G(z+1,v)=G(z,v-1),
\]

making left translation preserve that span. Its characteristic polynomial would supply \(P\ne0\) with \(P(L_1)G=0\).

At the ray frequency \(\ell(1,3)\), the \(z\)-exponent of the character is \(\ell\alpha\), where

\[
\alpha=\pi\left(\frac5{\sqrt3}+i\right).
\]

Thus left translation multiplies its Fourier coefficient by \(e^{\ell\alpha}\). This can be justified first on the finite partial sums, where it is exact, and then passed to the limit: compact convergence permits each of the finitely many translations in \(P(L_1)\) and the compact torus coefficient integral. No uncontrolled infinite Fourier interchange is needed.

At every protected frequency, Fourier uniqueness now gives \(P(e^{\ell\alpha})=0\). The numbers \(|e^{\ell\alpha}|=e^{5\pi\ell/\sqrt3}\) are distinct for distinct positive \(\ell\), contradicting \(P\ne0\). The entire kernel has infinite separation rank. Nonvanishing eta factors and the local invertibility of \(z(\tau)\) preserve the conclusion after modular pullback.

## Spectral and thermal conclusion

For the rational spectral coefficients \(h_{r,s}\), the spectral coordinates are

\[
E=\frac1{12}+\frac{r+s}{6},
\qquad J=\frac{r-s}{6}.
\]

The conditions \(r,s\ge0\), \(r-s\in6\mathbb Z\), and \(h_{r,s}=-h_{s,r}\) give integer spin, \(E\in1/12+(1/3)\mathbb Z\), zero scalar sector, and

\[
E-|J|=\frac1{12}+\frac{\min(r,s)}3\ge\frac1{12}.
\]

The map from \((r,s)\) to \((E,J)\) is injective, and only finitely many pairs lie below any fixed energy. The leading pair \(Q^6-W^6\) gives exact gap \(13/12\), with coefficients \(1,-1\) at spins \(1,-1\). The inherited entire symmetries give full modular invariance exactly as in the previously reviewed construction.

The pullback is holomorphic on the open \(Q,W\) bidisk. A larger interior bidisk and Cauchy's estimate give absolute coefficient convergence at any pair of smaller radii, hence all-temperature absolute thermal convergence.

The norm bound gives \(|G(z,v)|\le\|G\|_Ce^{C(|z|^2+|v|^2)}\). Combining it with the established logarithmic bound for \(z(x+iy)\), the eta estimate, and two-radius Cauchy gives

\[
P_{\rm abs}(t)\le C_1t^{-5/2}
\exp\!\bigl(C_2\log^2(1/t)\bigr),\qquad 0<t\le1.
\]

The positive gap gives exponential decay for \(t\ge1\). Since \(\log^2(1/t)=o(1/t)\), every fixed \(a>0\) admits \(D_a<\infty\) with

\[
P_{\rm abs}(t)\le D_at^{-1}e^{2\pi a/t},\qquad t>0.
\]

A sufficiently small nonzero rational rescaling fits any prescribed positive prefactor at that fixed \(a\). It retains rationality, though generally not the leading normalization one.

## Exact gap extension

For any integer \(M\ge0\), prescribe the first nonzero spectral layer to be

\[
Q^{M+6}W^M-Q^MW^{M+6},
\]

with every lower coefficient zero. This is an admissible rational jet and has a finite orbit-sum preimage. Beginning both interpolation and protection above degree \(6+2M\) retains that first pair and yields

\[
E_{\rm gap}
=\frac1{12}+\frac{6+2M}{6}
=\frac{13}{12}+\frac M3,
\]

attained at spins \(1,-1\). The same Gaussian, infinite-rank, rationality, and thermal arguments apply separately to each \(M\). This is a discrete family, not an arbitrary-real-gap assertion.

## Denominator and scope

A common denominator \(D\) would make \(DG\) a nonzero scalar-free entire kernel with integer pullback, contrary to the independently reviewed [elliptic theorem](elliptic.md). This direct argument requires no additional descent hypothesis. The reduced positive denominators must be unbounded: if they were bounded, their finite set would have a common multiple.

With leading coefficient one, any real scalar making every coefficient integral must itself be a nonzero integer, and would give a common denominator. More generally, the elliptic theorem directly excludes every nonzero integral rescaling of a nonconstant entire kernel.

The result demonstrates the substantive role of a common denominator in arithmetic rigidity. It asserts neither positivity, integer multiplicity, realization as a difference of positive partitions, nor a new bound on \(\kappa_*\).
