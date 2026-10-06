# Integer rigidity with at most two real energy phases

The finite-rational-phase theorem extends to **at most two arbitrary real energy phases**. More generally, it extends whenever the left chiral spectrum has at most five phases modulo one. Rationality and finite holomorphic separation rank are conclusions.

The new input is the finite freeness of the quadratic through quintic Hecke algebras of the three-strand braid group. It makes each integer column have a finite-dimensional modular orbit. It does not presume that the entire section space is finite dimensional.

## Statement

Let

\[
\Theta(z,w)=\sum_{p,q\ge0}d(p,q)e^{2\pi i(pz+qw)},
\qquad d(p,q)\in\mathbb Z,\qquad p-q\in\mathbb Z,
\tag{1}
\]

have locally finite support in \(p+q\) and satisfy

\[
\sum_{p,q}|d(p,q)|e^{-2\pi t(p+q)}<\infty
\qquad(t>0).
\tag{2}
\]

Assume that \(F(\tau)=\sqrt{\operatorname{Im}\tau}\,\Theta(\tau,-\bar\tau)\) is invariant under the full modular group.

If

\[
\#\{p\bmod1:d(p,q)\ne0\text{ for some }q\}\le5,
\tag{3}
\]

then every \(p,q\) in the support is rational, \(\Theta\) has finite holomorphic separation rank, and \(F\) is a finite circle-theta combination. In particular, a scalar-free \(F\) vanishes.

The same conclusion holds if the energy \(E=p+q\) has at most two arbitrary real phases modulo one. Indeed, each energy phase \(\alpha\) allows only

\[
p\bmod1\in\left\{\frac{\alpha}{2},
\frac{\alpha+1}{2}\right\}\pmod1,
\tag{4}
\]

because \(2p=E+J\) and \(J=p-q\in\mathbb Z\). Thus this case has at most four chiral phases.

Coefficient signs are unrestricted. No positive gap, coefficient-growth estimate beyond (2), rank bound, rational phase, or finite modular image is assumed. A fixed common coefficient denominator can also be cleared.

## A closed section space

The zero kernel is immediate, so assume \(\Theta\ne0\). Normal absolute convergence on \(\mathbb H^2\) follows from (2): on a compact set use the smaller of the two positive imaginary parts. Put

\[
K(z,w)=\frac{\Theta(z,w)}{\eta(z)\eta(w)}.
\tag{5}
\]

The eta transformation formula and holomorphic uniqueness from the physical slice give

\[
K(z+1,w-1)=K(z,w),\qquad
K(-1/z,-1/w)=K(z,w).
\tag{6}
\]

Let \(V\) be the closure, in the topology of locally uniform convergence on \(\mathbb H\), of the complex linear span of the left sections \(K(\cdot,w)\). Precomposition by a modular transformation is continuous. Equation (6) therefore makes \(V\) invariant under the full weight-zero modular action.

Write \(\Lambda=\{\lambda_1,\ldots,\lambda_m\}\subset\mathbb R/\mathbb Z\) for the distinct phases of \(p-1/24\) present in (1), so \(m\le5\). For the translation operator

\[
\mathsf T f(z)=f(z+1)
\]

we have, first on sections and then on their closure,

\[
P(\mathsf T)=0,\qquad
P(X)=\prod_{j=1}^m(X-e^{2\pi i\lambda_j}).
\tag{7}
\]

Division by eta adds only nonnegative integers to the exponents after the shift by \(-1/24\). Hence every original section has left frequencies at least \(-1/24\).

This lower bound survives taking the closure; a uniform bound on the constants in the cusp estimates is not needed. To prove it, use the continuous spectral projections

\[
\Pi_j=\prod_{k\ne j}
\frac{\mathsf T-e^{2\pi i\lambda_k}}
{e^{2\pi i\lambda_j}-e^{2\pi i\lambda_k}}.
\tag{8}
\]

Choose a real representative of each \(\lambda_j\). For \(f\in V\), the function \(e^{-2\pi i\lambda_j z}\Pi_jf(z)\) is holomorphic and one-periodic, so it has a Laurent expansion in \(Q=e^{2\pi iz}\) on \(0<|Q|<1\). Each Laurent coefficient is a contour integral at one fixed positive height and is continuous for locally uniform convergence. The coefficients with exponent \(\lambda_j+n<-1/24\) vanish on all original sections and therefore on \(V\). There are only finitely many possible negative powers left. It follows that every \(f\in V\) satisfies

\[
f(x+iy)=O_f(e^{\pi y/12})
\qquad(y\longrightarrow\infty),
\tag{9}
\]

uniformly in real \(x\). In particular every modular translate of \(f\) has the same exponential rate, with a translate-dependent constant. On each remaining compact part of a vertical strip, ordinary holomorphy supplies boundedness.

## A finite algebra of modular operators

Let \(\mathsf S f(z)=f(-1/z)\), and define

\[
A=\mathsf T,\qquad B=\mathsf S\mathsf T\mathsf S.
\tag{10}
\]

Although precomposition reverses the order of group multiplication, the needed braid words are palindromes. Directly from \(S^2=(ST)^3=1\) in \(\operatorname{PSL}_2(\mathbb Z)\),

\[
ABA=BAB=\mathsf S,\qquad (AB)^3=1.
\tag{11}
\]

Thus \(A,B\) satisfy the three-strand braid relation and generate the full algebra of modular precomposition operators. Since \(B\) is conjugate to \(A\), both are annihilated by the same \(P\) in (7). Its constant coefficient is nonzero.

The source theorem used here is Chavli, [*Universal deformations of the finite quotients of the braid group on 3 strands*, Theorem 1.1 and the definition in Section 2, printed pp. 239–240](https://www.eirinichavli.com/files/article1.pdf). For \(2\le k\le5\), it concerns

\[
R_k=\mathbb Z[a_{k-1},\ldots,a_1,a_0,a_0^{-1}]
\]

and the quotient of \(R_k[B_3]\) by

\[
s_i^k=a_{k-1}s_i^{k-1}+\cdots+a_1s_i+a_0
\qquad(i=1,2).
\tag{12}
\]

This algebra is free over \(R_k\) of ranks \(6,24,96,600\), respectively. Base change to any complex coefficients with \(a_0\ne0\) therefore remains finite dimensional. This uses freeness, not only generic semisimplicity; no exceptional specialization is discarded.

For \(2\le m\le5\), specialize (12) to the polynomial \(P\). The operator algebra generated by \(A,B\) on \(V\) is a quotient of this finite-dimensional specialized algebra. If \(m=1\), multiply \(P\) by any additional monic linear factor with nonzero root and apply the quadratic case.

Consequently,

\[
\dim\operatorname{span}\{f\circ\gamma:\gamma\in
\operatorname{PSL}_2(\mathbb Z)\}<\infty
\qquad(f\in V).
\tag{13}
\]

For example the bound is at most \(96\) when the energy spectrum has at most two phases. Equation (13) is a statement about each cyclic orbit. No finite-dimensionality of \(V\) itself has been used or inferred at this step.

## Arithmetic column and rationality

For every right frequency \(q_0\) occurring in (1), define

\[
h_{q_0}(z)=\sum_p d(p,q_0)e^{2\pi ipz},
\qquad f_{q_0}(z)=\frac{h_{q_0}(z)}{\eta(z)}.
\tag{14}
\]

The column belongs to the closed section space. Fix \(t>0\); normal absolute convergence gives the locally uniform Bohr extraction

\[
h_{q_0}(z)=e^{2\pi tq_0}
\lim_{R\to\infty}\frac1{2R}
\int_{-R}^R e^{-2\pi iq_0u}\Theta(z,u+it)\,du.
\tag{15}
\]

After division by \(\eta(z)\), each finite integral is a locally uniform limit of linear combinations of \(K(\cdot,u+it)\), with the scalar factor \(\eta(u+it)\) absorbed into the coefficients. Thus \(f_{q_0}\in V\).

Integer spin makes all \(p\) in this nonzero column lie in one unit coset. Purity supplies a least such exponent \(p_0\ge0\). Since \(Q^{1/24}/\eta(z)\in\mathbb Z[[Q]]\), the column has the form

\[
f_{q_0}(z)=Q^\theta\sum_{n\ge0}c_nQ^n,
\qquad
\theta=p_0-\frac1{24}\ge-\frac1{24},
\qquad c_n\in\mathbb Z,\quad c_0\ne0.
\tag{16}
\]

Its modular orbit is finite dimensional by (13), and (9) supplies the required moderate growth.

The exponent-rationality argument in Rastelli–Rayhaun, [*Rationality in Four Dimensions*, Section III, equations (20)–(27)](https://arxiv.org/pdf/2308.06312), now applies to (16), with the precise hypotheses already recorded in the [arithmetic source audit](../atomic-rigidity/source.md#finite-orbit). It gives \(\theta\in\mathbb Q\). That argument uses the finite modular orbit and integer coefficients, without a coefficient-sign assumption.

Therefore every \(p\) in this column is rational; integer spin then makes \(q_0=p-J\) rational. Applying this to all nonzero columns proves rationality of the entire support.

There are only finitely many chiral phases by (3), and \(E=2p-J\). Hence the spectrum has finitely many rational energy phases. The established [finite-rational-phase theorem](../hyperbolic-atomic/phase.md) now gives finite holomorphic separation rank and the finite circle-theta classification. Its scalar sieve gives the asserted scalar-free vanishing. This last application requires no new rank premise.

## The six-eigenvalue boundary

Finite translation spectrum alone does not give (13) without a bound on its size. The left regular representation of

\[
\Delta(2,3,6)=
\operatorname{PSL}_2(\mathbb Z)/\langle\!\langle T^6\rangle\!\rangle
\tag{17}
\]

is cyclic and infinite dimensional, while \(T^6=1\). The quotient is the infinite Euclidean triangle group; it can also be realized by the affine maps \(z\mapsto1-z\) and \(z\mapsto e^{\pi i/3}z\), whose products contain a nonzero translation. Thus the polynomial \(X^6-1\) already permits an infinite operator algebra.

The obstruction occurs at the first possible chiral-spectrum size for three energy phases. It is an obstruction to this algebraic proof, not a counterexample to integer spectral rigidity. The reviewed [real-gap deformation](../real-gap-deformation/REPORT.md) separately supplies noninteger signed modular kernels with three energy phases and arbitrary real offsets, so dropping arithmetic would not resolve the general question.

For an arbitrary larger finite phase set, the Rastelli–Rayhaun proof still lacks its field-conjugation premise: finite translation spectrum of the original orbit does not establish quasi-automorphy of the coefficient-and-exponent conjugate. The finite Hecke algebra restores precisely that premise in (13). Neither this note nor the six-eigenvalue example settles signed integer kernels with three or more arbitrary real energy phases.
