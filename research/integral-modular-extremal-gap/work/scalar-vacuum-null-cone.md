# Scalar vacuum-null projection cone

Date: 2026-10-21. Status: exact enlargement and finite-dimensional formulation of the Fourier projection construction. The complete vacuum requires one scalar equality, rather than three prescribed polynomial zeros. The construction includes every polynomial generator nonpositive on the primary half-line, subject to that scalar equality. Simultaneous positive vacuum and whole-primary positivity at an improved asymptotic gap remain unresolved.

The [entry](../ENTRY.md) was read in full. This note makes no numerical feasibility claim and reruns no earlier certificate. It develops the projection in [vacuum-null-projection.md](vacuum-null-projection.md); the unrestricted physical odd-polynomial problem remains the reference formulation in [growing-jet-variational.md](growing-jet-variational.md).

## Exact generator

Use

\[
A=2\pi(c-1)/12>2\delta,\qquad \delta=2\pi,\qquad q=e^{-\delta},
\qquad u=2\pi E.
\tag{1}
\]

The Gaussian polynomial Hankel involution satisfies

\[
\mathcal H[e^{-u}Q(u)](v)=e^{-v}(TQ)(v),
\quad
T[u^k]=k!L_k(u),
\quad
T[L_k(2u)]=(-1)^kL_k(2u).
\tag{2}
\]

Its complete vacuum action is

\[
\mathcal V_A[Q]
=e^A\bigl[Q(-A)-2qQ(\delta-A)+q^2Q(2\delta-A)\bigr].
\tag{3}
\]

Fix \(b>0\). For any real polynomial \(Q\), define

\[
P=TQ-Q.
\tag{4}
\]

Then \(TP=-P\) exactly. The conditions to be investigated are

\[
Q(u)\le0\quad(u\ge b),\qquad
\mathcal V_A[Q]=0,\qquad
P(u)\ge0\quad(u\ge b),\qquad
\mathcal V_A[P]>0.
\tag{5}
\]

The first condition is a choice of generator cone; it is not needed for Fourier oddness. Within that choice, \(TQ\ge0\) on the same half-line is sufficient for the third condition, but is stronger than necessary. The physical threshold is \(\Delta\ge(c-1)/12+b/(2\pi)\). Thus \(b/A\to\kappa\) would yield a gap ratio \((1+\kappa)/12\), provided all the conditions in (5) are proved along the charge-dependent family.

Imaginary Hankel evaluation gives, at every finite degree,

\[
\mathcal V_A[TQ]
=\int_0^\infty Q(u)e^{-u}W_A(u)\,du,
\tag{6}
\]

\[
W_A(u)
=I_0(2\sqrt{Au})
-2I_0(2\sqrt{(A-\delta)u})
+I_0(2\sqrt{(A-2\delta)u}).
\tag{7}
\]

The power series for \(I_0\) proves \(W_A(u)>0\) for \(u>0\), since (7) is the second finite difference of that series in its positive parameter. Consequently the single scalar equality in (5) gives the exact identity

\[
\boxed{\mathcal V_A[P]=\int_0^\infty Q(u)e^{-u}W_A(u)\,du.}
\tag{8}
\]

No individual value of \(Q\) at a vacuum argument has to vanish. In particular, (8) does not require the factor \(\prod_{j=0}^2(u+A-j\delta)^2\) imposed in the earlier construction.

## Complete half-line cone

Let \(v_N(u)=(1,u,\ldots,u^N)^{\mathsf T}\). Every real polynomial of degree at most \(2N+1\) that is nonpositive for \(u\ge b\) admits the representation

\[
Q(u)=-v_N(u)^{\mathsf T}R_0v_N(u)
+(b-u)v_N(u)^{\mathsf T}R_1v_N(u),
\qquad R_0,R_1\succeq0.
\tag{9}
\]

This is the univariate half-line sum-of-squares theorem applied to \(-Q\). Conversely, (9) is manifestly nonpositive on that half-line. Thus the use of two Gram blocks imposes no additional restriction on the stated generator cone. The number \(N\) may grow arbitrarily with charge.

Write \(z_j=v_N(j\delta-A)\), and introduce the explicit evaluation matrices

\[
\begin{aligned}
F_0&=e^A(z_0z_0^{\mathsf T}-2qz_1z_1^{\mathsf T}
+q^2z_2z_2^{\mathsf T}),\\
F_1&=e^A\bigl[(b+A)z_0z_0^{\mathsf T}
-2q(b+A-\delta)z_1z_1^{\mathsf T}
+q^2(b+A-2\delta)z_2z_2^{\mathsf T}\bigr].
\end{aligned}
\tag{10}
\]

The complete vacuum-null condition is exactly

\[
-\operatorname{tr}(F_0R_0)+\operatorname{tr}(F_1R_1)=0.
\tag{11}
\]

Only these rank-at-most-three matrices involve negative-axis evaluations. For \(N\ge2\), evaluation at the three distinct arguments has rank three. Sylvester inertia then gives two positive and one negative eigenvalues for each \(F_i\), and \(N-2\) zero eigenvalues.

For the positive measure \(d\nu_A=e^{-u}W_A(u)\,du\), put

\[
(H_k)_{ij}=\int_0^\infty u^{i+j+k}\,d\nu_A(u),
\qquad k=0,1,\quad 0\le i,j\le N.
\tag{12}
\]

Both matrices are positive definite. Their entries are explicit:

\[
\begin{aligned}
m_\ell
&=\int_0^\infty u^\ell\,d\nu_A(u)\\
&=\ell!\bigl[e^AL_\ell(-A)
-2e^{A-\delta}L_\ell(\delta-A)
+e^{A-2\delta}L_\ell(2\delta-A)\bigr],
\qquad (H_k)_{ij}=m_{i+j+k}.
\end{aligned}
\tag{13}
\]

Combining (8) and (9) yields

\[
\boxed{\mathcal V_A[P]
=-\operatorname{tr}(H_0R_0)
+\operatorname{tr}\bigl[(bH_0-H_1)R_1\bigr].}
\tag{14}
\]

The negative contribution of \(R_0\) in (14) is explicit. Its possible benefit is a different transformed primary profile and additional freedom to satisfy (11); dropping it because of its direct vacuum cost would return to a smaller cone.

## Exact primary condition

The degree of \(P=TQ-Q\) is at most \(2N+1\). Its nonnegativity for every \(u\ge b\) is equivalent to

\[
TQ-Q=v_N^{\mathsf T}Y_0v_N
+(u-b)v_N^{\mathsf T}Y_1v_N,
\qquad Y_0,Y_1\succeq0.
\tag{15}
\]

Equations (9), (11), (14), and (15) give a four-block semidefinite system:

\[
\begin{cases}
R_0,R_1,Y_0,Y_1\succeq0,\\
-\operatorname{tr}(F_0R_0)+\operatorname{tr}(F_1R_1)=0,\\
TQ-Q=v_N^{\mathsf T}Y_0v_N+(u-b)v_N^{\mathsf T}Y_1v_N,\\
-\operatorname{tr}(H_0R_0)+\operatorname{tr}[(bH_0-H_1)R_1]=1.
\end{cases}
\tag{16}
\]

The last equality loses no positive-vacuum solution by homogeneity. The polynomial equality is imposed coefficientwise, through degree \(2N+1\); it contains the entire primary half-line and its asymptotic tail without sampling. Replacing its left side by \(TQ\) would implement the stronger sufficient condition described after (5).

There are at most \(2N+4\) scalar affine equalities in (16). If the system is feasible, it has a feasible point whose block ranks obey

\[
\sum_{B\in\{R_0,R_1,Y_0,Y_1\}}
\frac{\operatorname{rank}(B)(\operatorname{rank}(B)+1)}2
\le 2N+4.
\tag{17}
\]

For completeness, minimize the sum of the four traces over the feasible set. A nonempty trace sublevel set is compact, so the minimum is attained, and its optimal face has an extreme point. If the left side of (17) exceeded the number of affine constraints, a nonzero symmetric perturbation supported on the four block ranges would preserve every constraint; sufficiently small positive and negative perturbations would preserve positive semidefiniteness, contradicting extremality. This is an existence statement about exact feasible points, not a method for finding them.

System (16) is still a structured subcone of the unrestricted physical odd-polynomial problem. Completeness of the representation (9) does not establish that every physical odd polynomial can be written as (4) with both of the first two conditions in (5). No such claim is made here.

## Isotropic decomposition

The scalar constraint has a useful exact geometry. In the one-block subcone \(R_0=0\), let \(R_1=XX^{\mathsf T}\). The constraint reads \(\operatorname{tr}(X^{\mathsf T}F_1X)=0\). Every real symmetric trace-zero matrix has an orthonormal basis in which every diagonal entry is zero: choose an isotropic unit vector between a negative and a positive eigenvector, restrict to its orthogonal complement, and continue inductively. Rotating the columns of \(X\) therefore gives

\[
R_1=\sum_j r_jr_j^{\mathsf T},
\qquad
r_j^{\mathsf T}F_1r_j=0
\quad\text{for every }j.
\tag{18}
\]

Each square can consequently satisfy the complete vacuum equality by cancellation among its three evaluations. With \(B=b+A\), its evaluation vector lies on

\[
B\,r(-A)^2+q^2(B-2\delta)\,r(2\delta-A)^2
=2q(B-\delta)\,r(\delta-A)^2.
\tag{19}
\]

For degree at least two, arbitrary values on this quadratic cone can be realized by the unique degree-two interpolation polynomial, plus an arbitrary multiple of
\(C_A(u)=\prod_{j=0}^2(u+A-j\delta)\). The earlier three-zero construction uses just the zero evaluation vector.

The inclusion is strict even with a linear polynomial. Put \(r(u)=u+A-h\). The left side minus the right side of (19) is

\[
f(h)=Bh^2-2q(B-\delta)(\delta-h)^2
+q^2(B-2\delta)(2\delta-h)^2.
\tag{20}
\]

Its quadratic coefficient is \(B(1-q)^2+2\delta q(1-q)>0\), whereas
\[
f(0)=-2q\delta^2\bigl[(B-\delta)-2q(B-2\delta)\bigr]<0.
\]
Here \(B>2\delta\) and \(q<1/2\). It follows that (20) has two distinct real roots of opposite signs. Either produces a nonzero scalar-null generator \((b-u)r(u)^2\) without three prescribed vacuum zeros.

There is also a two-block version. Define \(M_0=-F_0\) and \(M_1=F_1\). The cone

\[
R_0,R_1\succeq0,\qquad
\operatorname{tr}(M_0R_0)+\operatorname{tr}(M_1R_1)=0
\tag{21}
\]

is generated by pairs consisting either of a single isotropic rank-one block, or of one rank-one matrix in each block with opposite nonzero scalar values, balanced to sum to zero. To see this, factor each block and rotate its columns so that all column quadratic values equal that block's trace divided by its rank. This equal-diagonal statement follows by applying the preceding trace-zero argument after subtracting the scalar mean. If both block traces vanish, (18) applies separately. Otherwise the traces have opposite signs. Write the positive atom values as \(\alpha_i>0\), the absolute negative values as \(\beta_j>0\), and their common total as \(C\). Pair atom \(i\) and atom \(j\) with multipliers \(\beta_j/C\) and \(\alpha_i/C\); each pair is null and their sum recovers both original blocks.

This decomposition concerns the generator constraint alone. The primary inequalities may require a sum of many such pairs, so it does not justify restricting a feasible search to one rank-one pair.

## Elementary seed and limitation

A quadratic seed exhibits the extra two-block freedom explicitly. Normalize the vacuum action by \(e^A(1-q)^2\), and put

\[
a_0=A+\frac{2\delta q}{1-q},\qquad
\sigma_0^2=\frac{2\delta^2q}{(1-q)^2}.
\tag{22}
\]

The normalized actions on \(1,u,u^2\) are respectively \(1,-a_0,a_0^2-\sigma_0^2\). Hence

\[
\gamma=a_0-\frac{\sigma_0^2}{b+a_0},
\qquad Q(u)=(b-u)(u+\gamma)
\tag{23}
\]

satisfies \(\mathcal V_A[Q]=0\) exactly. Under (1), \(\gamma>0\), and

\[
Q(u)=-(u-b)^2+(b-u)(b+\gamma)
\tag{24}
\]

is a representation of the form (9). The direct transform is

\[
TQ-Q=(b-\gamma-2)(1-2u).
\tag{25}
\]

For \(b/A\) tending to a fixed number in \((0,1)\), the coefficient in (25) is eventually negative. Its primary tail is then positive once \(u>1/2\), but its complete vacuum is negative, because the normalized vacuum of \(1-2u\) is \(1+2a_0>0\). Thus this seed proves that the broader scalar-null cone is nonempty; it supplies no improved physical certificate.

The unresolved step is a charge-dependent positive semidefinite family solving all of (16), or an analytic substitute proving its entire primary sign. The companion [smooth-null-root-family.md](smooth-null-root-family.md) constructs a charge-dependent family in the \(R_0=0\) subcone with exact scalar cancellation and positive complete vacuum, while leaving its entire primary sign unresolved. The scalar cancellation, positive moment formula, and rank decomposition remove unnecessary restrictions and isolate that step without settling it.
