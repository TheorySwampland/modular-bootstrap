# Lorentz averaging fixes the complete vacuum

Every finite signed common Lorentz-boost average that takes a canonical Virasoro vacuum with \(a>2\), together with a pure real-momentum remainder, to another such spectrum with \(a'>2\), acts as the identity on the entire original spectrum. In particular \(a'=a\). The statement permits arbitrary correlated, nonarithmetic and infinite primary support; it does not assume positivity or integrality of that remainder.

This is an obstruction to one exact construction operation, not to the [target existence problem](../../input/problem.md). It extends beyond the earlier [finite lattice-coset boost classification](../modular-measure/finite-weil-obstruction.md): the present proof uses only the two scalar terms of the actual vacuum and no lattice hypothesis. A common boost is attractive because it preserves spin and the real pure cone, and its linear action commutes with the Lorentz Fourier transform wherever that transform is defined. The proof below does not need to assume that a proposed complex-vacuum Fourier realization exists.

## Spectral operation

Use chiral momentum coordinates

\[
E=\frac{p_L^2+p_R^2}{2},\qquad
J=\frac{p_L^2-p_R^2}{2}.
\tag{1}
\]

Here \(E=\widehat E\), not cylinder energy. A primary with \(E\ge |J|\) has real momenta. The canonical lift of a spectral atom of coefficient \(d\) is the separately even measure

\[
\frac d4\sum_{\epsilon_L,\epsilon_R=\pm1}
\delta_{(\epsilon_L\sqrt{E+J},\epsilon_R\sqrt{E-J})},
\tag{2}
\]

with coincident sign choices counted. For negative real square arguments take the positive imaginary root before including both signs. The signs do not affect the original Gaussian spectral transform.

The vacuum numerator is exactly

\[
V_a(x,y)=e^{2\pi ay}
\left(1-e^{-2\pi y+2\pi ix}\right)
\left(1-e^{-2\pi y-2\pi ix}\right).
\tag{3}
\]

Its signed spectral atoms are

\[
(-a,0):+1,\qquad
(1-a,1):-1,\qquad
(1-a,-1):-1,\qquad
(2-a,0):+1.
\tag{4}
\]

All four have purely imaginary momenta when \(a>2\). For \(t\in\mathbb R\), let

\[
B_t=
\begin{pmatrix}
\cosh t&\sinh t\\
\sinh t&\cosh t
\end{pmatrix}.
\tag{5}
\]

It preserves \(J\), sends real momenta to real momenta, and sends imaginary momenta to imaginary momenta. Thus a pure real-momentum remainder cannot create negative-energy scalar atoms under any real boost. The two spin-one vacuum atoms stay at spin \(\pm1\) and cannot affect the scalar sector.

Lift by (2), apply \(B_t\), and push back by (1); denote the resulting operation on physical spectral measures by \(L_t\). Separate sign symmetry gives

\[
L_t=L_{-t}.
\tag{6}
\]

For a finite complex Borel measure \(\sigma\) on \(\mathbb R\), define the common mixture \(L_\sigma=\int L_t\,d\sigma(t)\) whenever the resulting spectral measure and transforms are defined. Equation (6) shows that only

\[
\sigma_{\mathrm{ev}}=\tfrac12(\sigma+\iota_*\sigma),
\qquad \iota(t)=-t,
\tag{7}
\]

matters. The same \(\sigma\) acts on every vacuum and nonvacuum atom. Atom-dependent operations are outside this definition.

## Vacuum rigidity

**Theorem.** Let \(a,a'>2\). Start with (4) and any spectral remainder supported on real momenta. Suppose \(\sigma\) is a finite complex Borel measure and the ordinary spectral measure produced by \(L_\sigma\) has precisely the vacuum (4) with parameter \(a'\), plus a remainder supported on real momenta. Then

\[
a'=a,\qquad \sigma_{\mathrm{ev}}=\delta_0.
\tag{8}
\]

Consequently \(L_\sigma\) is the identity on every spectral measure for which the common mixture is defined. It cannot change the exact gap of the original spectrum.

**Proof.** A negative-energy scalar atom \((-u,0)\), \(u>0\), lifts to the four points \((\pm i\sqrt u,\pm i\sqrt u)\). The two null directions are eigenvectors of \(B_t\), with eigenvalues \(e^t\) and \(e^{-t}\). Its projected image is therefore

\[
L_t\delta_{(-u,0)}
=\tfrac12\delta_{(-u e^{2t},0)}
+\tfrac12\delta_{(-u e^{-2t},0)}.
\tag{9}
\]

Let \(\rho=(t\mapsto2t)_*\sigma_{\mathrm{ev}}\), an even finite complex measure on the logarithmic energy line. The negative scalar part of the assumed output comes exclusively from the two scalar atoms in (4). After the injective change of variable \(s=\log(-E)\), its equality with the desired vacuum is

\[
\left(\delta_{\log a}+\delta_{\log(a-2)}\right)*\rho
=\delta_{\log a'}+\delta_{\log(a'-2)}.
\tag{10}
\]

For Fourier convention \(\widehat\rho(\xi)=\int e^{i\xi s}\,d\rho(s)\), put

\[
m=\tfrac12\log\bigl(a(a-2)\bigr),\qquad
d=\tfrac12\log\frac a{a-2},
\tag{11}
\]

and similarly \(m',d'\). Equation (10) gives

\[
e^{i m\xi}\cos(d\xi)\widehat\rho(\xi)
=e^{i m'\xi}\cos(d'\xi).
\tag{12}
\]

Near zero the cosine denominator is nonzero, so

\[
\widehat\rho(\xi)
=e^{i(m'-m)\xi}\frac{\cos(d'\xi)}{\cos(d\xi)}.
\tag{13}
\]

The left side is even because \(\rho\) is even. The cosine quotient is even and nonzero on some interval about zero. Hence \(\sin((m'-m)\xi)=0\) throughout that interval, forcing \(m'=m\). The function \(u\mapsto u(u-2)\) is strictly increasing for \(u>2\), so \(a'=a\).

Equation (12) now gives \(\widehat\rho(\xi)=1\) away from the discrete zero set of \(\cos(d\xi)\). The Fourier transform of a finite measure is continuous, so equality holds on that zero set as well. Uniqueness of the Fourier transform of finite complex Borel measures yields \(\rho=\delta_0\), and hence \(\sigma_{\mathrm{ev}}=\delta_0\). Equations (6)–(7) prove the assertion about the whole spectral operation. \(\square\)

No logarithmic moment of \(\rho\) was assumed or differentiated. The evenness argument uses the explicit quotient only in a neighborhood of zero, so arbitrary finite signed or complex boost measures are covered.

## Convergence and scope

A boost mixture integrated absolutely before spectral cancellation automatically has finite total variation in its boost parameter if the scalar vacuum is included. Indeed, at any \(y>0\) its ground-scalar contribution has absolute majorant

\[
\frac12\int\left(
e^{2\pi y a e^{2t}}+e^{2\pi y a e^{-2t}}
\right)d|\sigma|(t)
\ge\int d|\sigma|(t).
\tag{14}
\]

This observation supplies a sufficient implication from factorwise absolute thermal convergence to the theorem's finite-measure assumption. Convergence only after an unspecified conditional cancellation does not supply it.

The theorem is stated as an identity of ordinary spectral measures. If the construction is given instead as an equality of absolutely convergent Fourier–Laplace transforms, spin Fourier uniqueness and Laplace uniqueness after a thermal tilt give that identity. One must verify the required absolute convergence for the proposed mixture; formal modular covariance does not replace it.

For real measures in a Fourier-transform class, \(B_t\) preserves the bilinear form \(p_Lq_L-p_Rq_R\) and has determinant one. A change of variables therefore makes it commute with the corresponding Lorentz Fourier transform. It also preserves the integer-spin chirp \(e^{2\pi iJ}\). Those exact symmetries motivate this operation even for a correlated support far outside the finite theta class. Extending such a Fourier representation to the imaginary vacuum is an additional issue, and the theorem above rules out the desired charge or gap change even if that issue is resolved.

The canonical separate sign lift is essential. Adding invisible odd-in-each-variable data before boosting changes the operation, and assigning different boost measures to different spectral atoms is also outside the theorem. A new polar source, a conditionally defined distributional average, or a boost followed by an unrelated modular correction is not excluded. The result supplies no target spectrum, no improved interval for \(\kappa_*\), and no conclusion about endpoint attainability.

## Review

The [independent review](boost-review.md) passed. It checks the canonical lift, the even finite-measure argument, and transform uniqueness even when intermediate energy support is unbounded below.
