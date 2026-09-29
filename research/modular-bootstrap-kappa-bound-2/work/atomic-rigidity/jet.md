# Integral jet interpolation and convergence cost

## Status

This note isolates what is and is not supplied by the infinite-dimensional freedom in [construction.md](construction.md). Every finite admissible spectral jet can be made integral by a finite real linear combination of torus orbit kernels. That finite-dimensional fact does not give an integer spectrum: a correction that changes a new coefficient by order one cannot become small on every fixed compact subset of the entire torus-coordinate space merely by moving it to higher Taylor degree. A precise Cauchy lower bound explains the obstruction.

The elementary arguments below neither construct nor exclude an integer infinite-rank kernel. They use only linear algebra and complex analysis, not an arithmetic algebraicity theorem. They also do not assume that every possible three-phase modular kernel admits the entire torus-coordinate representation used below.

The uniform-extension question posed in this note has since been resolved for this entire elliptic family by the separately reviewed [elliptic integrality theorem](elliptic.md): an entire kernel with integral pullback is constant. In the antisymmetric space used here it is zero. Thus increasingly integral finite jets with a fixed nonzero scalar-free leading coefficient necessarily lose local uniform boundedness. The elementary dimension and correction estimates remain valid; the arithmetic conclusion is additional input. The [descent theorem](descent.md) separately removes the entire-kernel ansatz restriction on the specified third-unit energy grid.

## Jet dimension

Use the entire kernel variables \(z,v\) of the construction. Let \(\mathcal J_D\) be the real space of Taylor polynomials of degree at most \(D\) satisfying

\[
P(\zeta z,\zeta^{-1}v)=P(z,v),\qquad
P(v,z)=-P(z,v),\qquad \zeta=e^{\pi i/3}.
\]

Only even homogeneous degrees occur. At degree \(2n\), a basis is

\[
z^{n+3m}v^{n-3m}-z^{n-3m}v^{n+3m},
\qquad 1\le m\le\lfloor n/3\rfloor.
\tag{1}
\]

Therefore

\[
\dim\mathcal J_D=\sum_{n=0}^{\lfloor D/2\rfloor}\lfloor n/3\rfloor
=\frac{D^2}{24}+O(D).
\tag{2}
\]

For \(N=\lfloor D/2\rfloor=3q+r\), \(0\le r\le2\), the exact dimension is \(3q(q-1)/2+q(r+1)\).

This already distinguishes two kinds of freedom. The scaled family \(G_{\ell k}(z,v)=G_k(\ell z,\ell v)\) with one fixed frequency direction changes its degree-\(2n\) component only by the single moment

\[
\sum_\ell a_\ell\ell^{2n}.
\tag{3}
\]

Its homogeneous direction at that degree remains fixed. Starting at degree twelve, (1) has at least two independent components. Thus changing only the scalar weights in the one-direction Gaussian series is not a general method for independently quantizing all coefficients. Frequencies in genuinely different lattice directions are needed for unrestricted finite-jet interpolation.

## Finite jet surjectivity

Allow \(G_k\) for every \(k=(m,n)\in\mathbb Z^2\), using the orbit-minus-reflection formula from the construction. Then

\[
\operatorname{span}_{\mathbb R}\{j_DG_k:k\in\mathbb Z^2\}=\mathcal J_D,
\tag{4}
\]

where \(j_D\) is truncation through total degree \(D\).

Here is a finite-dimensional proof. A linear functional on \(\mathcal J_D\) that annihilates every \(j_DG_k\) yields, on evaluating those jets, a polynomial in the two real frequency coordinates \((m,n)\). It vanishes on \(\mathbb Z^2\), hence vanishes identically. Before rotation and antisymmetry projection, the exponential jets

\[
j_D\exp\bigl(\alpha(m,n)z+\beta(m,n)v\bigr)
\]

span all complex polynomial jets: the map \((m,n)\mapsto(\alpha,\beta)\) is an invertible complex-linear map after complexification, and an annihilating functional would give the zero polynomial in \(\alpha,\beta\). Projecting onto rotation-invariant antisymmetric jets gives (4); the factor \(-i\) in the construction supplies its real form. Therefore the original functional is zero.

There is no hidden restriction coming from the eta product or the local coordinate. Write

\[
z(Q)=AQ+O(Q^7),\qquad A=\frac3{2\pi I}>0,
\qquad E(Q^6)=\prod_{n\ge1}(1-Q^{6n}).
\]

The map on formal jets

\[
G\longmapsto H_0(Q,W)
=E(Q^6)E(W^6)G(z(Q),z(W))
\tag{5}
\]

is an invertible real linear map at every finite degree. It preserves both symmetries, because \(z(\zeta Q)=\zeta z(Q)\), \(E((\zeta Q)^6)=E(Q^6)\), and the same coordinate and eta factor occur on both sides. Its leading diagonal action at total degree \(d\) is multiplication by \(A^d\).

Consequently any finite assignment of real coefficients satisfying integer-spin support and antisymmetry can be realized exactly by a finite torus Fourier sum. In particular, arbitrary integer assignments through any fixed degree are possible, including a fixed nonzero leading coefficient. There is no finite-jet linear obstruction to integrality in this entire-kernel family.

## Necessary cost of a triangular correction

Let \(\Delta G_j\) be entire corrections, and let \(\Delta H_j\) be their images under (5). Suppose every coefficient of \(\Delta H_j\) below total degree \(d_j\) vanishes, where \(d_j\to\infty\). Suppose some coefficient at that first degree is

\[
[Q^{r_j}W^{s_j}]\Delta H_j=\delta_j,
\qquad r_j+s_j=d_j.
\]

The triangular invertibility of (5) implies that the lower jets of \(\Delta G_j\) also vanish and

\[
[z^{r_j}v^{s_j}]\Delta G_j=A^{-d_j}\delta_j.
\]

For the closed polydisk norm \(\|G\|_R=\sup_{|z|,|v|\le R}|G(z,v)|\), Cauchy's estimate gives the universal lower bound

\[
\|\Delta G_j\|_R
\ge |\delta_j|\left(\frac R A\right)^{d_j}.
\tag{6}
\]

This does not depend on the number or size of Fourier frequencies used for the correction. Cancellations among those frequencies cannot evade it.

If \(\sum_j\Delta G_j\) converges locally uniformly on all of \(\mathbb C^2\), its terms tend to zero in every norm \(\|\cdot\|_R\). Equation (6), with arbitrarily large fixed \(R\), then forces

\[
\limsup_{j\to\infty}|\delta_j|^{1/d_j}=0.
\tag{7}
\]

Thus the first new coefficient changes must decay faster than every fixed exponential in their degree. Uniformly bounded rounding errors are not enough. In particular, any triangular scheme with \(|\delta_j|\ge\epsilon>0\) at infinitely many stages fails normal convergence on every polydisk with radius \(R>A\).

Moving a correction to very large frequency does not automatically make it cheap. At a fixed degree, its prescribed leading coefficient still imposes (6), while a high-frequency exponential can grow rapidly on the larger complex polydisks. Increasing the vanishing order helps on a small disk with \(R<A\), but it reverses the inequality on disks with \(R>A\).

Condition (7) is necessary for this triangular correction scheme, not sufficient. Higher jets and the global norm of each correction must still be controlled. Conversely, (7) is not a proof of nonexistence of an integer kernel: an eventual integer kernel need not arise from a particular rounding algorithm, and a successful construction could arrange exceptionally small future errors before each correction stage.

## Discreteness of fully integral kernels

Let \(\mathcal I\) be the additive group of entire kernels with the specified symmetries whose full pullback (5) has integer coefficients. For two distinct kernels in \(\mathcal I\), their pullbacks first differ at some finite degree \(d\), with a nonzero integer coefficient there. Applying (6) to their difference gives, for any fixed \(R>A\),

\[
\|G_1-G_2\|_R\ge(R/A)^d\ge1.
\tag{8}
\]

Thus \(\mathcal I\) is discrete in the entire compact-open topology. More strongly, its intersection with any ball \(\|G\|_R\le B\), with \(R>A\), is finite. Indeed, two kernels in that ball cannot first differ beyond degree \(\log(2B)/\log(R/A)\). Their finitely many earlier pullback coefficients are bounded linear functionals of \(G\) on this ball: choose a small \(Q,W\) polydisk whose image under \(z\) lies inside the radius-\(R\) polydisk and apply Cauchy there. Bounded integer jets admit only finitely many values, and those jets separate all kernels in the ball. In particular, \(\mathcal I\) is at most countable.

This statement concerns fully integral kernels. A sequence whose members have only progressively longer integral jets can still converge to an isolated fully integral kernel; discreteness does not prohibit that.

## A compactness criterion

There is a precise sufficient reformulation. Suppose for every integer \(D\ge6\) one can find a finite orbit sum \(G_D\) such that its pullback (5) has integer coefficients through degree \(D\), its coefficient at \((6,0)\) is one, and

\[
\sup_D\|G_D\|_R<\infty
\qquad\text{for every fixed }R>0.
\tag{9}
\]

Montel's theorem and a diagonal subsequence give an entire limit \(G\). Its paired lattice invariance, rotation invariance, antisymmetry, and real Taylor coefficients pass to the limit. Every fixed pullback coefficient is the limit of integers once \(D\) is sufficiently large, hence is an integer. The fixed leading coefficient makes the limit nonzero. Its pullback would then be a scalar-free, pure, integer atomic modular kernel with all-temperature total variation.

The fixed-\(a\) Cardy cap requires a corresponding uniform growth estimate in (9), for example \(\|G_D\|_R\le C\exp(CR^2)\) with constants independent of \(D\). Mere local boundedness supplies all-temperature convergence, but not that quantitative cap.

Finite-jet surjectivity establishes existence of each \(G_D\) separately. It supplies no bound of the form (9). It leaves a quantitative arithmetic question: can the integer target jets be chosen so that these minimal extension norms remain locally bounded, or must some compact norm diverge as the jet order grows? Neither conclusion follows from dimension counting. The subsequent arithmetic result recorded below rules out those bounds for the fixed nonzero antisymmetric normalization.

## Consequence for the next step

The one-direction Gaussian family should not be advertised as freely adjustable at each spectral point: its moment restriction (3) prevents that. The full frequency lattice has enough freedom for every finite set of coefficient equations, but naive successive rounding has the concrete obstruction (6)–(7). Before invoking the arithmetic result, an integral construction would require uniform extension bounds as in (9), or an arithmetic mechanism making the required corrections exceptionally small. The arithmetic theorem recorded below rules out the desired nonzero entire limit. Its proof is separate from the elementary arguments in this note.

The finite-phase subagent independently read and passed the dimension formula, surjectivity proof, triangular coordinate argument, Cauchy obstruction, discreteness consequence, and compactness criterion. This is a review of the analytic statements above, not an arithmetic existence or vanishing verdict.

## Subsequent arithmetic resolution

By the independently reviewed [elliptic integrality theorem](elliptic.md), the fully integral antisymmetric kernel group \(\mathcal I\) in this note is in fact \(\{0\}\). Suppose finite-jet interpolants \(G_D\) have integer pullback coefficients through degrees tending to infinity and retain the nonzero scalar-free normalization \([Q^6W^0]H_D=1\). If they satisfied (9) on every compact polydisk, the Montel argument would produce a nonzero entire antisymmetric kernel with integral pullback, contradicting that theorem. Hence some fixed compact polydisk has unbounded interpolation norms. Dimension counting supplies each finite solution, but no choice of these solutions can meet all the local bounds simultaneously. This implication does not assert a universal numerical escape rate or unboundedness on every preassigned small polydisk.
