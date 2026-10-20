# Rational-cover preconditioner rigidity

A finite, constant-coefficient sum of rational Möbius pullbacks that preserves every smooth modular invariant function is necessarily a finite Hecke combination. For its canonical upper-triangular spectral extension, positivity on every physical atom forces nonnegative Hecke coefficients, and preservation of total atom mass forces the identity. Independently of positivity or mass preservation, the exact four-term vacuum obstructs changing the charge or improving a single seed by such an operator.

This extends the existing [Hecke vacuum normal form](construction-route.md) from an assumed Hecke polynomial to all finite rational-cover operators with universal modular preservation. It does not classify arbitrary arithmetic kernels on physical spin rows. The separate [normalization note](hecke-markov-normalization.md) excludes universal modular preservation for every fixed spin-dependent Markov choice between the two prime Hecke branches. No new admissible spectrum or gap bound follows.

The unit's [entry](../ENTRY.md), [exact problem](../input/59-integral-modular-extremal-gap.md), and [Hecke construction note](construction-route.md) were read on 2026-10-20. The statements below are proved within their explicit operator domains.

## Operator domain

Let \(\Gamma=\operatorname{PSL}_2(\mathbb Z)\) and let \(G^+(\mathbb Q)=\operatorname{PGL}_2^+(\mathbb Q)\) denote the positive-determinant rational Möbius group. Consider

\[
(\mathsf AF)(\tau)=\sum_{g\in S}w_gF(g\tau),
\qquad |S|<\infty,\quad w_g\in\mathbb C.
\tag{1}
\]

The coefficients are independent of \(\tau\), the input function, and its Fourier coefficients. Assume

\[
F\in C^\infty(\Gamma\backslash\mathbb H)
\quad\Longrightarrow\quad
\mathsf AF\in C^\infty(\Gamma\backslash\mathbb H).
\tag{2}
\]

Thus (2) tests universal modular preservation, including compactly supported smooth functions on the modular quotient. Testing only one chosen physical partition function is a weaker property and is not the hypothesis of this note.

On \(\Gamma\)-invariant functions, terms from the same left coset \(\Gamma g\) coincide. Group their coefficients and write

\[
\mathsf AF=\sum_{[g]\in\Gamma\backslash G^+(\mathbb Q)}
c([g])F(g\tau),
\tag{3}
\]

where \(c\) has finite support.

## Double-coset classification

**Proposition 1.** Under (2), the coefficient function \(c\) is invariant under the right action of \(\Gamma\):

\[
c([g]\gamma)=c([g]),\qquad \gamma\in\Gamma.
\tag{4}
\]

Consequently \(\mathsf A\), on modular invariant functions, is a finite linear combination of complete rational double-coset operators.

**Proof.** Fix \(\gamma\in\Gamma\). Condition (2) gives

\[
\sum_{[g]}c([g])F(g\gamma\tau)
=\sum_{[g]}c([g])F(g\tau)
\tag{5}
\]

for every smooth modular invariant \(F\). For any two distinct left cosets represented among the finitely many terms in (5), their evaluation points in \(\Gamma\backslash\mathbb H\) coincide only when \(g_1\tau=\delta g_2\tau\) for some \(\delta\in\Gamma\). Each such equation fixes at most one point of \(\mathbb H\), since \(g_2^{-1}\delta^{-1}g_1\) is not the identity Möbius transformation. The exceptional set is therefore countable.

Choose \(\tau\) outside all these exceptional sets and outside the elliptic orbits. The distinct left cosets in (5) now give distinct smooth points of the modular quotient. Smooth bump functions separate this finite set. Comparing their coefficients proves that right multiplication by \(\gamma\) preserves the finitely supported coefficient measure, which is (4). The right orbits of left cosets are exactly the double cosets. \(\square\)

Every rational projective matrix has a primitive integral representative, unique up to sign. Its positive determinant \(N\) is invariant under left and right multiplication by \(\Gamma\). Smith normal form identifies its double coset with that of \(\operatorname{diag}(1,N)\). The complete primitive double-coset operator is

\[
\mathsf C_NF(\tau)
=\sum_{\substack{rd=N,\;0\le b<d\\\gcd(r,b,d)=1}}
F\left(\frac{r\tau+b}{d}\right).
\tag{6}
\]

Here \(r,d>0\). Upper-triangular representatives are obtained by Hermite normal form. The standard representative argument is also recorded in [Stein's treatment of Hecke operators](https://wstein.org/books/modform/modform/level_one.html#hecke-operators); only this elementary coset fact is used.

Define the reduced normalization

\[
\mathsf H_nF(\tau)
=\frac1{\sqrt n}\sum_{\substack{rd=n\\0\le b<d}}
F\left(\frac{r\tau+b}{d}\right).
\tag{7}
\]

Partitioning the representatives by their content \(k=\gcd(r,b,d)\) gives

\[
\sqrt n\,\mathsf H_n
=\sum_{k^2\mid n}\mathsf C_{n/k^2},
\qquad
\mathsf C_N
=\sum_{k^2\mid N}\mu(k)\sqrt{N/k^2}\,
\mathsf H_{N/k^2}.
\tag{8}
\]

The division of a matrix by its content does not change its Möbius action. The second equality is ordinary Möbius inversion over square divisors. Thus Proposition 1 gives

\[
\boxed{\mathsf A=\sum_n\lambda_n\mathsf H_n}
\tag{9}
\]

on modular invariant functions, with only finitely many nonzero coefficients.

This normal form is unique. The primitive double-coset operators have disjoint supports in the left-coset set, and smooth quotient tests distinguish every finite combination of those supports. Equation (8) is triangular and invertible.

## Positive spectral extension

For the physical spectrum, put

\[
\Phi_{E,J}(\tau)=\sqrt y\,e^{-2\pi yE+2\pi ixJ},
\qquad J\in\mathbb Z,\qquad E\ge |J|.
\tag{10}
\]

The canonical spectral extension of (9) uses the upper-triangular representatives in (7), including on periodic functions that are not modular invariant. The residue sum gives exactly

\[
\mathsf H_n\Phi_{E,J}
=\sum_{\substack{d\mid n\\d\mid J}}
\Phi_{nE/d^2,\;nJ/d^2}.
\tag{11}
\]

Every output spin is integral and each branch preserves the cone \(E\ge|J|\). Equation (11) contains no scalar normalization factor. This is the reason for the prefactor \(1/\sqrt n\) in (7).

The extension matters: equality of operators on modular invariant functions does not assert equality of arbitrary choices of rational representatives on a single nonmodular atom. The positivity statements below concern (11), not every possible extension of (1) away from the modular subspace.

**Proposition 2.** The finite extension \(\sum_n\lambda_n\mathsf H_n\) sends every positive physical atom to a positive measure if and only if

\[
\lambda_n\in[0,\infty)\quad\text{for every }n.
\tag{12}
\]

**Proof.** Sufficiency follows from (11). For necessity, use any \(E\ge1\) and \(J=1\). Only \(d=1\) survives, so

\[
\sum_n\lambda_n\mathsf H_n\delta_{(E,1)}
=\sum_n\lambda_n\delta_{(nE,n)}.
\tag{13}
\]

The output atoms have distinct spins. Each coefficient must therefore be nonnegative and real. \(\square\)

Pointwise positivity of a geometric correspondence is a different condition. For a prime \(p\), (8) gives

\[
\mathsf C_{p^2}=p\,\mathsf H_{p^2}-\mathsf H_1.
\tag{14}
\]

The left side is a sum with positive geometric coefficients, but its action on a unit-spin physical atom is

\[
p\,\delta_{(p^2E,p^2)}-\delta_{(E,1)}.
\tag{15}
\]

Thus a positive sum of rational evaluations can have a negative spectral coefficient. Fourier cancellation within the primitive residue sums produces that coefficient.

**Corollary 3.** A positive extension in Proposition 2 that preserves the total mass of every physical atom is the identity.

**Proof.** The unit-spin row gives

\[
\sum_n\lambda_n=1.
\tag{16}
\]

Since every \(d\mid n\) also divides \(J=0\), the scalar row gives

\[
\sum_n\lambda_n\tau(n)=1,
\tag{17}
\]

where \(\tau(n)\) counts positive divisors. Subtracting (16) from (17), using nonnegativity and \(\tau(n)>1\) for \(n>1\), gives \(\lambda_n=0\) for \(n>1\) and \(\lambda_1=1\). \(\square\)

Even without mass preservation, a positive nonidentity extension cannot preserve a proportional scalar gap with only \(o(a)\) loss uniformly over physical input measures. If \(\lambda_n>0\) for some \(n>1\), then the scalar input \(\delta_{(B,0)}\) produces the atom \(\delta_{(B/n,0)}\) through \(d=n\). For \(B\asymp a\), this loses at least \(B/2\) in shifted energy. Making \(\lambda_n\) very small does not remove that atom from the support. This is a statement about a universal support guarantee; it does not assume every admissible spectrum has a scalar primary at its gap.

## Exact vacuum action

The canonical reduced vacuum at \(a=(c-1)/12>0\) is the signed measure

\[
v_a
=\delta_{(-a,0)}
-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}
+\delta_{(2-a,0)}.
\tag{18}
\]

All four terms are retained. Formula (11) gives

\[
\mathsf H_nv_a
=\sum_{d\mid n}
\left[
\delta_{(-na/d^2,0)}
+\delta_{(n(2-a)/d^2,0)}
\right]
-\delta_{(n(1-a),n)}
-\delta_{(n(1-a),-n)}.
\tag{19}
\]

The last two atoms lie strictly below the physical cone because \(n(1-a)<n\). A measure supported in \(E\ge|J|\) cannot cancel them.

Let \(F_a\) be one admissible reduced function with canonical vacuum \(v_a\), and let \(\mathsf A\) satisfy (1)–(2). Suppose

\[
\mathsf AF_a+R
\tag{20}
\]

is an admissible one-vacuum function at parameter \(A>0\), where \(R\) is modular and has a thermally absolutely convergent signed reduced measure supported in the physical cone. By (9), the only censored positive-spin atom at spin \(n\) from \(\mathsf AF_a\) is

\[
-\lambda_n\delta_{n(1-a)}.
\tag{21}
\]

The target has its sole censored positive-spin atom at spin \(1\), with energy \(1-A\) and coefficient \(-1\). Uniqueness of the spinwise Laplace measure forces

\[
\lambda_1=1,\qquad A=a,\qquad \lambda_n=0\quad(n>1).
\tag{22}
\]

This is the existing Hecke vacuum argument applied after the new rational-cover classification. It requires neither positive \(\lambda_n\) nor mass preservation. With \(R=0\), the output is exactly \(F_a\). With \(R\ne0\), any change is supplied entirely by the separately given homogeneous correction \(R\).

In particular, this operator class cannot produce a new canonical charge \(A=a+o(a)\): it cannot produce any \(A\ne a\). The obstruction is the exact spin-one null contribution and its arithmetic images, not an asymptotic estimate involving only the leading vacuum atom.

## Remaining arithmetic scope

Universal modular preservation forced complete double cosets only because (1) used finitely many rational maps with constant coefficients. A discontinuous kernel whose weights depend on the physical spin, an energy-dependent correspondence, a regularized infinite sum, or an operation tailored nonlinearly to one seed need not satisfy that hypothesis.

The natural attempt to normalize the prime Hecke branches into a Markov kernel does not supply an exception with universal modular preservation. As proved in [the normalization note](hecke-markov-normalization.md), no fixed spin-dependent probability on those two branches preserves both nonholomorphic Eisenstein functions \(\mathcal E_2\) and \(\mathcal E_3\). Those diagnostic functions are not admissible one-vacuum spectra, so the conclusion is restricted to universal modular operators. Additional branches, energy-dependent weights, and seed-dependent nonlinear operations remain outside both results.
