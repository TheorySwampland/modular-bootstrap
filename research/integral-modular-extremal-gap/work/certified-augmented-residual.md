# Finite certificate for the augmented canonical residual

The actual canonical initializer admits a finite, verifiable residual certificate without substituting a compressed inverse for its full inverse. A cosine truncation supplies an explicit Hilbert–Schmidt error. A finite matrix then certifies coercivity and evaluates a source-specific dual residual. Combined with the [augmented canonical residual](augmented-canonical-residual.md), this bounds the whole positive moment, with no unspecified inverse constant in the certificate.

This is a certificate construction, not an executed certificate. No actual coefficient sign, residual bound, or strict moment cap is established here. In particular, rigorous intervals for the continued arithmetic coefficients are required; an unchecked partial sum of their defining series is not a valid substitute.

The [entry](../ENTRY.md) was reread in full. The full kernel and positivity are those of [shaped inversion](shaped-inverse.md). The exact finite source is [canonical deficit polynomial](canonical-deficit-polynomial.md), and the window formula is [threshold source reduction](threshold-source-reduction.md). No old computation is replayed.

## Exact augmented operator

Use \(D=.15a\), \(I=\Omega_D\), \(X=\Omega_{.36a}\setminus I\), \(g=(D,0)\), and the prescribed \(M=M_a\). Let \(U=U_D\) be the order-\(32\) unit-origin window, \(W=\mathbf1_{I^c}U\), and

$$
s=e^{4\pi D},\qquad
\bar W=sW,\qquad
b=R_{I,I^c}\bar W,\qquad
q=Q(\bar W),\qquad P=I+R_I.
\tag{1}
$$

On \(\mathcal H_I\oplus\mathbb R\), define

$$
\mathcal A=
\begin{pmatrix}P&b\\b^*&q\end{pmatrix}.
\tag{2}
$$

Its Schur complement is \(\bar{\mathfrak c}=s^2\mathfrak c_D>0\). Thus \(\mathcal A\) is bounded and strictly coercive for every fixed \(D\). Its quadratic form is exactly the global energy of the seed \(y+d\bar W\), with \(y\) supported on \(I\).

For \(N=\lceil5a\rceil\), the exact right side is

$$
F=\left(\Pi_N+MR_{Ig},\ \ell\right),\qquad
\ell=-s\int_I U\Pi_N\,d\omega+M\bar G(g),
\qquad
\bar G(x)=sU(x)+R_{x,I^c}\bar W .
\tag{3}
$$

The value at \(g\) is the exterior limit. If \(\mathcal A(y,d)=F\), then the same source-truncated canonical response used in the finite-profile theorem is

$$
r_N(x)=\rho_a^{(1)}(x)+MR(x,g)-R_{xI}y-d\bar G(x),
\qquad x\in X.
\tag{4}
$$

All equalities use the full arithmetic kernel and the same minimum-energy anchor. The companion proves the reduction and the residual-to-moment estimate.

## Compact formula for the auxiliary data

The unit-origin identity \(U+RU=-c\) gives

$$
\boxed{
b=s(-c-U|_I-R_IU|_I),\qquad
\bar G(x)=-s\bigl(c_{J_x}+R_{xI}U|_I\bigr).
}
\tag{5}
$$

These are compact-input expressions. The function \(U|_I\) is not a scalar Hilbert vector, but its kernel pairing is absolutely convergent. In the scalar component of the first expression, combine \(-c_0-U(E)=1-U(E)\) before evaluation; it vanishes at zero, while the remaining kernel term is \(O(\sqrt E)\). Consequently \(b\in\mathcal H_I\).

The remaining scalar \(q\) also has a formula requiring no exterior arithmetic coefficients:

$$
\boxed{
q=s^2\left[-t(W)-\int_I U(R_{I,I^c}W)\,d\omega\right]
 =-s^2t(W)-s\int_I Ub\,d\omega .
}
\tag{6}
$$

Indeed, on \(I^c\), \(PW=-c-R_{\cdot I}U|_I\). Pair this with \(W\) and use symmetry. Every integral converges. Formula (6) can involve severe cancellation; certified arithmetic must retain it. The augmented scaling removes a separate division by the tiny capacity, not all cancellation in the evaluation of its known data.

Only \(t(W)\) in (6) requires an infinite tail. It has an elementary certified truncation. Put

$$
k_D=\frac{2^{33/2}}
 {|I_{32}(4\pi D)-I_{33}(4\pi D)|}.
\tag{7}
$$

The exact Bessel quotient and \(|J_{33}(x)|\le1\) imply
\[
|U(E)|\le k_D(E/D)^{-33/2},\qquad E\ge2D.
\]
For \(L\ge\max(2D,1)\), dyadic shells give

$$
\begin{aligned}
|t(\mathbf1_{E>L}W)|
\le k_D\bigg[
&\frac{\log2}{1-2^{-33/2}}(L/D)^{-33/2}\\
&+\frac{16\sqrt2(1+\log2)}{1-2^{-15}}\,
D^{3/2}(L/D)^{-15}
\bigg].
\end{aligned}
\tag{8}
$$

For the shell \([L,2L]\), its scalar threshold variation is \(\log2\). On the other rows use \(c_j=2d(|j|)\le4\sqrt{|j|}\) and
\[
\sum_{j=1}^{\lfloor2L\rfloor}
\int_{\max(j,L)}^{2L}\frac{dE}{\sqrt{E^2-j^2}}
\le2L(1+\log2).
\]
The two signs of \(j\) supply the factor in (8). Summing the resulting geometric series proves the bound. At fixed \(D\), (8) tends to zero with an explicit rate, even after the factor \(s^2\) in (6). There is no claim that the required cutoff is economical as \(a\) grows.

Thus \(b\), \(q\), \(\bar G\), and \(\ell\) reduce to compact integrals, a finite row sum, Bessel functions, and the explicit tail (8). One must use their actual interval enclosures, rather than replace a polynomial prefactor or a cancellation by an asymptotic symbol.

## Interior kernel truncation

Let \(R_K\) retain the exact continued constant
\(2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2)\), the exact scalar rank
\(12\mathbf1_{J=J'=0}\sqrt{EE'}\), and the total cosine orders
\(1\le n\le K\). For \(K\ge1\), set

$$
T_K(z)=\sum_{n>K}\frac{z^{2n}}{(2n)!},\qquad
A_2(D)=\sum_J\int_{I_J}E^2\,d\omega_J(E).
\tag{9}
$$

For \(x,z\in I\), the cosine phases obey both
\[
A+B\le8\pi D,\qquad A+B\le4\pi\sqrt{E_xE_z}.
\]
Consequently, for \(n\ge1\),
\[
(A+B)^{2n}\le
(8\pi D)^{2n}\frac{E_xE_z}{4D^2}.
\]
Using \(|S(J,J';m)|\le m\) and \(\zeta(2)<2\), the Taylor tail satisfies

$$
\boxed{
|(R-R_K)(x,z)|
\le\frac{E_xE_z}{D^2}T_K(8\pi D),\qquad
\|R_I-R_K\|_{\rm HS}
\le\delta_K:=\frac{A_2(D)}{D^2}T_K(8\pi D).
}
\tag{10}
$$

This bound includes both scalar origins and every spin edge. In particular, a uniform constant kernel bound on the scalar row has not been integrated against its infinite reference volume.

The number \(A_2(D)\) is a finite elementary integral; its scalar contribution is \(D^2/2\), and the nonzero rows use \(E=|J|\cosh u\). If
\[
r_K=\frac{(8\pi D)^2}{(2K+3)(2K+4)}<1,
\]
then a directly usable enclosure is

$$
T_K(8\pi D)\le
\frac{(8\pi D)^{2K+2}}{(2K+2)!(1-r_K)}.
\tag{11}
$$

Arithmetic interval errors in the retained coefficients must be added to (10) in Hilbert–Schmidt norm. For \(n\ge1\), the absolutely convergent coefficient has the explicit raw-sum tail
\[
\left|\mathcal Z_{j,j'}(n+\tfrac12)
-\sum_{m\le H}\frac{S(j,j';m)}{m^{2n+1}}\right|
\le\frac{H^{1-2n}}{2n-1}.
\]
This formula does not apply at \(n=0\). Certified continuation values at \(1/2\) are a separate arithmetic input and are not supplied in this note.

## Finite matrix with a full-operator guarantee

Define the comparison operator

$$
\mathcal A_K=
\begin{pmatrix}I+R_K&b\\b^*&q\end{pmatrix}.
\tag{12}
$$

Here \(b\) and \(q\) are the exact data (5)–(6), not new inverse solves. Its difference from \(\mathcal A\) is just \(\operatorname{diag}(R_K-R_I,0)\), so its operator error is at most \(\delta_K\).

Let \(V_K\) contain the range of \(R_K\) and the one additional known function \(b\). The kernel range is spanned by the row monomials of degree at most \(K\), with constants omitted on the scalar row, and by its scalar \(\sqrt E\) function. There are \(O(DK)\) such functions. Their Gram integrals are elementary; the additional pairings with \(b\) are computable from (5), compact kernel truncation, and certified integration. The scalar constant is never placed in this Hilbert basis.

On \(V_K\oplus\mathbb R\), choose an orthonormal basis and let \(B_K\) be the matrix of \(\mathcal A_K\). On its orthogonal complement, \(\mathcal A_K\) is the identity. Suppose interval arithmetic certifies

$$
m_K:=\min\{1,\lambda_{\min}(B_K)\}>0,
\qquad \theta_K:=\delta_K/m_K<1.
\tag{13}
$$

An interval \(LDL^*\) test of \(B_K-mI>0\) suffices; an uncertified floating-point eigenvalue does not. With input intervals, use the certified lower bound for \(m_K\) and upper bound for \(\delta_K\). Alternatively, approximate \(b,q\) themselves and include their certified operator errors before testing (13).

The full operator then satisfies

$$
(1-\theta_K)\mathcal A_K\le\mathcal A
\le(1+\theta_K)\mathcal A_K.
\tag{14}
$$

This is the step that turns a finite matrix into a statement about the actual infinite-dimensional inverse. Merely solving its finite system would not supply (14).

For every fixed \(D\), a successful test exists. Indeed, the exact \(\mathcal A\) is strictly coercive, while \(\delta_K\to0\); hence \(\mathcal A_K\to\mathcal A\) in operator norm and (13) eventually holds. Sufficiently accurate arithmetic intervals preserve a strict test. This is a fixed-\(D\) termination assertion conditional on access to convergent arithmetic enclosures, not a uniform complexity estimate or an evaluated asymptotic certificate.

## Source-specific dual residual

For an actual approximate solution \(\widehat Y=(\widehat y,\widehat d)\), retain its full residual
\[
z=F-\mathcal A\widehat Y.
\]
If \(p(z)\) is the coordinate vector of its orthogonal projection onto \(V_K\oplus\mathbb R\), put

$$
D_K(z)=\|z\|^2+
p(z)^*(B_K^{-1}-I)p(z)
=\langle z,\mathcal A_K^{-1}z\rangle.
\tag{15}
$$

Although \(B_K^{-1}-I\) need not be positive, the whole expression is positive. Its cancellation must be enclosed, not discarded. Equations (14)–(15) imply

$$
\boxed{
\rho:=\|z\|_{\mathcal A^{-1}}
\le\sqrt{\frac{D_K(z)}{1-\theta_K}}.
}
\tag{16}
$$

Thus the residual is weighted by the computed finite inverse in the directions it actually occupies. This can be much sharper than \(\|z\|/\sqrt{\lambda_{\min}(\mathcal A)}\).

If only a finite approximation \(z_0\) and a certified error \(\|z-z_0\|\le e_0\) are available, the fully finite version is

$$
\boxed{
\rho\le
\frac{\sqrt{D_K(z_0)}+e_0/\sqrt{m_K}}
 {\sqrt{1-\theta_K}}.
}
\tag{17}
$$

The quantities in (17) are matrix operations, finite Gram integrals, and explicit tails.

For example, take \(K\ge N\), solve the finite comparison system with right side \(F_K=(\Pi_N+MR_{K,Ig},\ell)\), and suppose first that its solution is exact. The actual residual has scalar component zero and Hilbert component

$$
z_I=M(R_I-R_K)_g-(R_I-R_K)\widehat y.
\tag{18}
$$

For any \(K'>K\), use \(R_{K'}-R_K\) to form \(z_0\). Its remaining error obeys

$$
e_0\le\sqrt{A_2(D)}\,T_{K'}(8\pi D)
\left[\frac{M}{D}
+\frac1{D^2}\int_I E|\widehat y|\,d\omega\right].
\tag{19}
$$

Actual matrix-solve, right-side, and integration errors are added to this residual; they are not assumed zero in an implementation. The last integral is finite, and Cauchy–Schwarz gives the fallback bound \(\sqrt{A_2(D)}\|\widehat y\|\). Increasing \(K'\) computes a sharper residual without changing the candidate initializer or the matrix that defines its approximate solution.

## Moment decision and remaining calculation

The companion gives a finite constant

$$
B_X=
\|e^{4\pi R_C}\|_{L^2(X,d\omega)}
\sqrt{1+\|R_X\|_{\rm HS}}
\tag{20}
$$

such that the moment of (4) and the moment of the approximate response satisfy
\[
|\mathcal M_N-\widehat{\mathcal M}_N|\le B_X\rho.
\]
The output response itself uses the compact expression (5), so its polynomial approximation and integration can also be enclosed without an inverse oracle. If that calculation returns \(\widehat{\mathcal M}_N\in[L_a,U_a]\), then

$$
\boxed{
\max(0,L_a-B_X\rho)\le\mathcal M_N
\le U_a+B_X\rho.
}
\tag{21}
$$

A lower witness can be cheaper than full positive-part integration: for any chosen \(0\le\phi\le1\) on \(X\), integrate \(e^{4\pi R_C}\phi(\varepsilon\rho_a^{(1)}-\widehat r_N)\), then subtract \(B_X\rho\). This is a valid lower bound even where the chosen region includes negative signed deficit.

At the prescribed parameters,
\[
\limsup a^{-1}\log B_X
\le3.455180673070\ldots .
\]
Therefore a family of certificates with

$$
\limsup a^{-1}\log\rho
<4.084641695545\ldots
=7.539822368615\ldots-3.455180673070\ldots
\tag{22}
$$

has residual error strictly below the required cap. Relative to the established source scale \(e^{R_0a}\), \(R_0=5.219205700775\ldots\), this requires a certified gain greater than \(1.134564005230\ldots\).

Together with the existing comparison error \(6.533300265459\ldots\), an upper bound from (21) with strict rate below \(7.539822368615\ldots\) would establish the actual moment cap. A lower bound attaining that rate along an unbounded sequence would disprove the strict cap for this initializer. Certificates at finitely many charges prove neither asymptotic statement.

No such sequence or uniform family has been produced. The remaining work is concrete: enclose the continued arithmetic data, certify (13), solve the finite source system with its actual residual, and enclose a positive-part moment or a lower witness. The new result makes those finite data sufficient for an actual full-inverse conclusion; it does not replace them by a conjectured sign or an uncomputed norm.
