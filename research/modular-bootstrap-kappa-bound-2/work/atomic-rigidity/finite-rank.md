# Integer finite-rank rigidity

A homogeneous pure modular spectrum with integer coefficients and finite holomorphic separation rank is a finite linear combination of circle theta directions. In particular, its scalar sector determines it: a scalar-free such direction vanishes. Rational energy phases, finite modular image, and a theta ansatz are conclusions or intermediate consequences, not input assumptions.

This arithmetic result contrasts with the real-coefficient examples in [construction.md](construction.md). Those examples show that finite rank and finitely many energy phases alone do not force scalar determination. The theorem below uses integrality through the vector-valued unbounded-denominators theorem.

## Statement

Let

\[
\Theta(z,w)=\sum_{p,q\ge0}d(p,q)e^{2\pi i(pz+qw)},
\qquad p-q\in\mathbb Z,\quad d(p,q)\in\mathbb Z,
\tag{1}
\]

where the support is locally finite in \(p+q\) and

\[
\sum_{p,q}|d(p,q)|e^{-2\pi t(p+q)}<\infty
\qquad(t>0).
\tag{2}
\]

Assume that \(F(\tau)=\sqrt{\Im\tau}\,\Theta(\tau,-\bar\tau)\) is fully modular invariant and that \(\Theta\) has finite holomorphic separation rank on \(\mathbb H^2\). Then \(F\) lies in a finite circle-theta span. If its spin-zero Fourier coefficient is identically zero, then \(F=0\).

The coefficient signs are unrestricted. A positive gap is not needed for this classification. The pure inequalities \(p,q\ge0\), integer spin, integrality, and the finite-rank hypothesis are essential inputs to the proof.

## Integer columns belong to the finite section space

Let \(V_\Theta\) be the finite-dimensional span of the left sections \(\Theta(\cdot,w)\), and put

\[
K(z,w)=\frac{\Theta(z,w)}{\eta(z)\eta(w)},\qquad
V=\eta^{-1}V_\Theta.
\]

The full modular identities give

\[
K(z+1,w-1)=K(z,w),\qquad
K(-1/z,-1/w)=K(z,w).
\tag{3}
\]

Thus \(V\) is invariant under weight-zero precomposition by \(\mathrm{PSL}_2(\mathbb Z)\).

For each right frequency \(q_0\) present in the spectrum, define the column

\[
h_{q_0}(z)=\sum_p d(p,q_0)e^{2\pi ipz}.
\tag{4}
\]

This is an element of \(V_\Theta\), even if the projection of the full spectrum onto the \(q\)-axis is dense. To see this, fix \(t>0\) and take the Bohr mean

\[
e^{2\pi tq_0}\lim_{R\to\infty}\frac1{2R}
\int_{-R}^R e^{-2\pi iq_0u}\Theta(z,u+it)\,du.
\tag{5}
\]

Normal absolute convergence permits termwise averaging and gives (4), locally uniformly in \(z\). Each finite integral is a limit of linear combinations of left sections, and a finite-dimensional subspace of holomorphic functions is closed for local uniform convergence. Hence the limit lies in \(V_\Theta\).

The columns span \(V_\Theta\): their normally convergent expansion reconstructs every section, and their finite-dimensional span is closed. Choose a basis of nonzero integer columns \(h_1,\ldots,h_d\).

Integer spin makes each column supported in a single unit coset. Its normalized function

\[
f_j(z)=\frac{h_j(z)}{\eta(z)}
=q_z^{\theta_j}\sum_{n\ge0}a_{j,n}q_z^n,
\qquad a_{j,n}\in\mathbb Z,\quad q_z=e^{2\pi iz},
\tag{6}
\]

has a real initial exponent \(\theta_j\ge-1/24\). The first coefficient is nonzero. Division by eta preserves integer coefficients because \(q_z^{1/24}/\eta(z)\in\mathbb Z[[q_z]]\). The \(f_j\) form a basis of \(V\) consisting of \(T\)-eigenvectors; in particular its modular representation has semisimple \(T\).

Purity also gives, for every \(f\in V\),

\[
f(x+iy)=O_f(e^{\pi y/12})
\qquad(y\to\infty),
\tag{7}
\]

uniformly in real \(x\). Every modular transform is another member of \(V\), so the same bound applies to each transformed function.

## Arithmetic modularity

Two arithmetic results apply to (6).

First, the finite-orbit exponent argument in Rastelli–Rayhaun, [*Rationality in Four Dimensions*, Section III, equations (20)–(27)](https://arxiv.org/abs/2308.06312), proves \(\theta_j\in\mathbb Q\). The relevant hypotheses are finite-dimensional modular orbit, moderate vertical-strip growth, and a series with integer coefficients and one real initial exponent. Their field-automorphism argument uses invariance of integer coefficients, not their positivity. It uses no vacuum, fusion rule, or unitary representation assumption in this step.

Second, Calegari–Dimitrov–Tang, [*The unbounded denominators conjecture*, Definition 7.3.1 and Theorem 7.3.3](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf), prove that an arithmetic component of a finite-dimensional vector-valued modular form is a classical congruence modular form. The theorem permits an initially infinite-image representation; it does not assume the desired congruence conclusion. Their rational-Puiseux extension in Section 7.4.6 covers (6). If necessary, multiply by a power of the discriminant \(\Delta\) to remove the finite cusp pole before applying the theorem, and divide afterward. The resulting \(f_j\) is a weight-zero weakly holomorphic modular function on a congruence subgroup.

The [source audit](source.md) records these exact hypotheses. Finite rank alone would not justify this step: the real-coefficient examples have finite-dimensional modular orbits with infinite monodromy.

Taking a common level, choose \(M\) so that every \(f_j\) is fixed by \(\Gamma(M)\). Then \(h_j=\eta f_j\) has weight \(1/2\) with eta multiplier on that subgroup. It is holomorphic at every cusp. Indeed, for any \(\gamma\in\mathrm{SL}_2(\mathbb Z)\), its weight-\(1/2\) transform is a constant eta multiplier times

\[
\eta(z)\,(f_j\circ\gamma)(z).
\]

Equation (7) bounds this product as \(y\to\infty\). Its rational cusp expansion therefore has no negative powers.

## Reduction to unary theta

Here is one way to apply Serre–Stark while keeping track of the half-integral multiplier. Set

\[
H_j(z)=h_j(24Mz)=\eta(24Mz)f_j(24Mz).
\tag{8}
\]

On \(\Gamma_1(576M^2)\), the factor \(f_j(24Mz)\) is invariant: conjugating a matrix in this subgroup by \(\operatorname{diag}(24M,1)\) gives a matrix in \(\Gamma(M)\). The identity

\[
\eta(24Mz)=\frac12\sum_{n\in\mathbb Z}
\chi_{12}(n)e^{2\pi iMn^2z}
\tag{9}
\]

makes its multiplier the standard theta multiplier with a Dirichlet character trivial on that sufficiently deep \(\Gamma_1\). Thus \(H_j\) belongs to the holomorphic weight-\(1/2\) space on \(\Gamma_1(576M^2)\).

[Serre–Stark's weight-\(1/2\) basis theorem, Theorem A and Corollary 1](https://people.mpim-bonn.mpg.de/zagier/files-restricted/doi/10.1007/BFb0065293/fulltext.pdf), writes \(H_j\) as a finite unary-theta combination. Undoing the dilation in (8) gives a finite combination with rational scales. Splitting periodic coefficient sequences into residue classes and clearing denominators rewrites each as a finite combination of the standard unary theta components

\[
\theta_{N,r}(z)=
\sum_{m\in\mathbb Z}q_z^{(r+2Nm)^2/(4N)}.
\tag{10}
\]

The same reasoning applies to the right section space. Consequently \(\Theta\) is a finite sum of products of rational unary theta components.

The previously proved [finite unary-theta classification](../cuspidal-discreteness/theta-note.md) now applies. Full modular invariance places \(F=\sqrt y\,\Theta\) in a finite span of circle Narain theta functions. The [circle scalar sieve](../homogeneous-direction/README.md) is injective on that span, so zero scalar data forces \(F=0\).

## Consequence and limitation

Every nonzero signed-integer atomic scalar-free homogeneous direction, if one exists, has infinite holomorphic separation rank. No initial rationality of its energy spectrum is assumed. The argument also explains why a finite-rank real-coefficient example cannot be made integral by one nonzero overall rescaling.

The theorem does not prove finite rank from finitely many energy phases. The separately constructed infinite-rank real examples satisfy such a phase restriction, so a general finite-phase argument would have to use arithmetic information. The present proof does not classify integer directions of infinite rank and does not settle existence in the positive target class.
