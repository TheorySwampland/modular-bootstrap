# Positive dimension descent

This note gives an exact transfer from a polynomial Fourier eigenfunction in dimension \(2n+2\) to a polynomial Fourier eigenfunction in dimension \(2\). The transfer preserves positivity on the entire exterior interval. Its canonical Virasoro vacuum action is a specific Gamma expectation whose sign still has to be established.

## Proposition

Use the Fourier convention
\[
\widehat f(\xi)=\int_{\mathbb R^d}f(x)e^{-2\pi i x\cdot\xi}\,dx.
\]
Let \(n\ge1\) be an integer and let
\[
Q(x)=\sum_{\substack{m\ge0\\m\text{ odd}}}b_m L_m^{(n)}(x)
\tag{1}
\]
be a finite real sum. Define
\[
P(x)=\frac1{\Gamma(n)}
\int_0^\infty e^{-t}t^{n-1}Q(x+t)\,dt.
\tag{2}
\]
Then
\[
P(x)=\sum_{\substack{m\ge0\\m\text{ odd}}}b_mL_m^{(0)}(x)
=(1-\partial_x)^{-n}Q(x).
\tag{3}
\]
In particular, the radial functions
\[
F_{2n+2}(r)=e^{-\pi r^2}Q(2\pi r^2),
\qquad
F_2(r)=e^{-\pi r^2}P(2\pi r^2)
\tag{4}
\]
are Fourier eigenfunctions with eigenvalue \(-1\) in their respective dimensions.

For every real \(B\),
\[
Q(x)\ge0\quad(x\ge B)
\quad\Longrightarrow\quad
P(x)\ge0\quad(x\ge B).
\tag{5}
\]
If \(Q\ne0\) and the hypothesis of (5) holds, then \(P(x)>0\) for every \(x\ge B\).

For \(n=0\), the same statements hold with \(P=Q\) and with the probability measure in (2) replaced by a unit atom at zero.

### Proof

The Laguerre generating function is
\[
\sum_{m\ge0}L_m^{(n)}(x)z^m
=(1-z)^{-n-1}\exp\!\left(-\frac{xz}{1-z}\right).
\]
Integrating its shifted argument against the Gamma density in (2), for \(z\) in a neighborhood of zero, multiplies the right side by
\[
\frac1{\Gamma(n)}
\int_0^\infty t^{n-1}
\exp\!\left(-\frac{t}{1-z}\right)\,dt
=(1-z)^n.
\]
The result is the generating function of \(L_m^{(0)}(x)\), proving the first identity in (3).

On polynomials, the inverse differential operator in (3) is the finite sum
\[
(1-\partial_x)^{-n}
=\sum_{k\ge0}\frac{(n)_k}{k!}\partial_x^k.
\tag{6}
\]
Taylor expansion inside (2), together with the Gamma moment \(\mathbb E[T^k]=(n)_k\), proves the second identity. In particular, this map preserves degree and is invertible on each finite polynomial space.

For completeness, the Fourier eigenvalue follows directly from the Gaussian transform. For \(\alpha=d/2-1\),
\[
\sum_{m\ge0}z^m e^{-\pi r^2}L_m^{(\alpha)}(2\pi r^2)
=(1-z)^{-d/2}
\exp\!\left(-\pi r^2\frac{1+z}{1-z}\right).
\]
Its Fourier transform is the same expression with \(z\) replaced by \(-z\). Thus its coefficient of \(z^m\) has Fourier eigenvalue \((-1)^m\). Equations (1) and (3) give (4).

Finally, if \(x\ge B\), then \(x+t\ge B\) throughout the integral in (2), proving (5). A nonzero polynomial cannot vanish throughout a halfline. The strictly positive Gamma density therefore gives strict positivity of the integral.

## Canonical vacuum

Write
\[
a=\frac{c-1}{12},\qquad q=e^{-2\pi},
\qquad f(E)=e^{-2\pi E}P(4\pi E).
\]
The complete canonical vacuum action is
\[
\mathcal V_a(f)
=e^{2\pi a}
\left[
P(-4\pi a)-2qP(-4\pi a+4\pi)
+q^2P(-4\pi a+8\pi)
\right].
\tag{7}
\]
Consequently (2) gives the exact identity
\[
\boxed{
e^{-2\pi a}\mathcal V_a(f)
=\mathbb E\!\left[
Q(T-4\pi a)
-2qQ(T-4\pi a+4\pi)
+q^2Q(T-4\pi a+8\pi)
\right],
\quad T\sim\operatorname{Gamma}(n,1).
}
\tag{8}
\]
Thus a polynomial \(Q\) satisfying (1), \(Q(x)\ge0\) for every \(x\ge B\), and a strictly positive expectation in (8) gives an actual radial modular exclusion functional at energy threshold \(B/(4\pi)\). Both the full exterior sign and the complete vacuum are included; no finite energy mesh or vacuum truncation is used.

The condition \(Q(0)=0\) alone does not determine the sign in (8). Nor, when the degree grows with \(a\), can the expectation be replaced by evaluation at the mean \(T=n\) without a separate estimate.

## Relation to the high dimensional construction

[OpenAI, Chapter 1, Theorem 1.2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf) proves \(A_\pm(d)/\sqrt d\to1/\pi\). Its Theorem 4.1 constructs radial Schwartz functions through a Mellin multiplier. Those functions are not polynomial Gaussians, and their origin expansion does not provide the analytic continuation required by (8). The direct transfer obstruction is recorded in [Mellin transfer obstruction](mellin-transfer-obstruction.md).

Equation (8) is therefore an exact route available for a polynomial family with an established vacuum sign. The high dimensional sign uncertainty theorem by itself supplies neither that polynomial family nor the sign of the Gamma expectation. No improved primary gap bound is claimed here.
