# Absolute vacuum-orbit induction is impossible

Every nonzero coefficient kernel that is covariant under the modular action on the full orbit of the actual Virasoro vacuum has a divergent absolute pairing at every point of the upper half-plane. The kernel may be complex, indefinite, unbounded, and supported on infinitely many simultaneous pair orbits. Thus allowing infinitely many negative directions does not make an absolutely summed vacuum-orbit induction possible. Conditional summation, a specified regularization, and alternative representations remain outside this result.

The separate representation-theoretic statement is also exact: an invariant kernel whose identity row vanishes at infinity is a scalar diagonal kernel. In particular the canonical induced Hilbert representation has scalar bounded commutant; an equivariant self-adjoint metric operator on this Hilbert space is scalar as well. The absolute-divergence theorem is stronger in a different direction because it imposes no row condition.

These are obstructions to a defined construction mechanism. They neither produce a spectrum in the [target class](../../input/problem.md) nor bound \(\kappa_*\).

## Exact vacuum and orbit

Fix any real \(a\), including every positive parameter in the target problem. Set

\[
v_a(\tau)=\frac{e^{-\pi i a\tau}(1-e^{2\pi i\tau})}{\eta(\tau)},
\qquad \tau\in\mathbb H.
\tag{1}
\]

This is the full chiral vacuum character, with its level-one null factor. Ordinary composition with a modular transformation is used throughout; there is no slash weight or omitted eta factor. Let

\[
\Gamma=\operatorname{PSL}_2(\mathbb Z),\qquad
H=\langle T\rangle,\qquad
X=H\backslash\Gamma,\qquad o=H.
\tag{2}
\]

Since \(\eta(\tau+n)=e^{\pi i n/12}\eta(\tau)\),

\[
v_a(T^n\tau)=\chi_a(T)^n v_a(\tau),\qquad
\chi_a(T)=e^{-\pi i a-\pi i/12}=e^{-2\pi i(12a+1)/24}.
\tag{3}
\]

Thus \(\chi_a\) is a unitary character of the infinite cyclic subgroup \(H\) for every real \(a\). No rationality or root-of-unity assumption is needed.

Choose representatives \(r_x\in\Gamma\), with \(r_o=1\), and set

\[
f_x(\tau)=v_a(r_x\tau).
\tag{4}
\]

For \(g\in\Gamma\) there is a unique integer \(n(x,g)\) such that

\[
r_xg=T^{n(x,g)}r_{xg}.
\]

Consequently

\[
f_x(g\tau)=\omega_x(g)f_{xg}(\tau),\qquad
\omega_x(g)=\chi_a(T)^{n(x,g)},\qquad |\omega_x(g)|=1.
\tag{5}
\]

The cocycle identity makes

\[
(U_g\xi)_x=\omega_x(g)\xi_{xg}
\tag{6}
\]

a unitary representation on \(\ell^2(X)\), with \(U_gU_h=U_{gh}\). The vector of functions \(f(\tau)\) need not belong to this Hilbert space; the theorem below shows that it never does.

For a matrix of finite complex entries \(M=(M_{xy})_{x,y\in X}\), consider the formal pairing

\[
Z_M(\tau)=\sum_{x,y\in X}M_{xy}f_x(\tau)\overline{f_y(\tau)}.
\tag{7}
\]

The coefficient-level covariance condition is

\[
M_{xg,yg}=M_{xy}\omega_x(g)\overline{\omega_y(g)}
\quad(x,y\in X,\ g\in\Gamma).
\tag{8}
\]

Equation (8), followed by reindexing, is sufficient for modular invariance whenever the sum has a reindexing-invariant meaning. In particular

\[
|M_{xg,yg}|=|M_{xy}|.
\tag{9}
\]

Changing a representative multiplies its function and the compensating matrix entries by unit phases and changes none of the absolute statements below.

The ordinary diagonal Poincare sum is \(M_{xy}=\delta_{xy}\). Modular-image sums and their need for regularization are described in Keller and Maloney, [*Poincare Series, 3D Gravity and CFT Spectroscopy*, Section 1.2 and Section 3](https://arxiv.org/html/1407.6008). The theorem here treats every covariant double-orbit kernel, not only that diagonal sum; its proof is given in full.

## Absolute-divergence theorem

**Theorem.** Suppose \(M\ne0\) satisfies (8). Then, for every \(\tau\in\mathbb H\),

\[
\sum_{x,y\in X}|M_{xy}|\,|f_x(\tau)|\,|f_y(\tau)|=\infty.
\tag{10}
\]

There is no positivity, Hermiticity, boundedness, finite-rank, finite-signature, or row-summability hypothesis.

**Proof.** Choose \(M_{xy}\ne0\). We first choose a rational cusp \(p\in\mathbb Q\) such that both \(r_xp\) and \(r_yp\) are finite and are not integers. An explicit simultaneous choice is \(p=2/N\) for a sufficiently large odd positive integer \(N\). If the lower row of either representative is \((c,d)\), the denominator of its image of \(2/N\), before reduction, is \(2c+Nd\). For \(d\ne0\) its absolute value is eventually at least two. For \(d=0\), unimodularity forces \(c=\pm1\), so its absolute value is already two. Moreover, the numerator and denominator are coprime, since \((2,N)\) is primitive and the representative is unimodular. Thus one large odd \(N\) works for both representatives.

\[
k=\begin{pmatrix}2&1\\N&(N+1)/2\end{pmatrix}\in\Gamma,
\qquad k\infty=p.
\]

Write

\[
A=r_xk=\begin{pmatrix}\alpha&\beta\\ \gamma&\delta\end{pmatrix},
\qquad
B=r_yk=\begin{pmatrix}\alpha'&\beta'\\ \gamma'&\delta'\end{pmatrix}.
\tag{11}
\]

By construction, \(\gamma,\gamma'\ne0\), and \(\alpha/\gamma,\alpha'/\gamma'\notin\mathbb Z\).

Fix \(\tau=u+iy\), \(y>0\). The elementary fractional-linear identity and the eta modular law give

\[
\begin{aligned}
A(\tau+n)
&=\frac\alpha\gamma-\frac{1}{\gamma\bigl(\gamma(\tau+n)+\delta\bigr)},\\
\operatorname{Im}A(\tau+n)
&=\frac{y}{|\gamma(\tau+n)+\delta|^2},\\
|\eta(A(\tau+n))|^2
&=|\gamma(\tau+n)+\delta|\,|\eta(\tau)|^2.
\end{aligned}
\tag{12}
\]

For the last identity, only the unit modulus of the eta multiplier is used; see [DLMF 23.18.5–6](https://dlmf.nist.gov/23.18#E5). The translation phase in \(\eta(\tau+n)\) has unit modulus. Inserting (12) into the actual vacuum (1) yields the exact expression

\[
|v_a(A(\tau+n))|^2
=\frac{
 e^{2\pi a y/|\gamma(\tau+n)+\delta|^2}
 |1-e^{2\pi iA(\tau+n)}|^2
}{
 |\gamma(\tau+n)+\delta|\,|\eta(\tau)|^2
}.
\tag{13}
\]

Therefore, as positive integers \(n\to\infty\),

\[
n|v_a(A(\tau+n))|^2
\longrightarrow
C_A(\tau):=
\frac{|1-e^{2\pi i\alpha/\gamma}|^2}
{|\gamma|\,|\eta(\tau)|^2}>0.
\tag{14}
\]

The identical formula gives \(C_B(\tau)>0\). Keeping the null factor was essential: an integer limiting cusp would instead make this particular leading coefficient vanish, which is why the simultaneous cusp choice was made first.

Now consider the matrix entries indexed by

\[
(x_n,y_n)=(xkT^n,ykT^n).
\tag{15}
\]

The indices \(x_n\) are all distinct. One direct proof is that the lower row of \(AT^n\) is \((\gamma,\gamma n+\delta)\). Left multiplication by \(H\) preserves that row, while passage to \(\operatorname{PSL}_2\) permits only simultaneous change of both signs. Since \(\gamma\ne0\), two such rows agree up to sign only when their indices \(n\) agree. Hence the ordered pairs in (15) are distinct as well.

The representative relation and (3) imply

\[
|f_{x_n}(\tau)|=|v_a(A(\tau+n))|,
\qquad
|f_{y_n}(\tau)|=|v_a(B(\tau+n))|.
\tag{16}
\]

By (9), \(|M_{x_ny_n}|=|M_{xy}|\). Equations (14) and (16) show that the absolute terms along this sequence satisfy

\[
|M_{x_ny_n}|\,|f_{x_n}(\tau)|\,|f_{y_n}(\tau)|
\sim \frac{|M_{xy}|\sqrt{C_A(\tau)C_B(\tau)}}{n}.
\tag{17}
\]

The coefficient on the right is strictly positive. This subseries diverges harmonically and proves (10). \(\square\)

The leading coefficient in (14) is independent of the vacuum parameter \(a\). The obstruction consequently applies at every real \(a\), including special central charges with finite translation phase.

For a concrete normalization check, take

\[
A=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]

Then \(A(\tau+n)\to1/2\), the null factor tends in modulus to \(2\), and

\[
n|v_a(A(\tau+n))|^2\longrightarrow\frac{2}{|\eta(\tau)|^2}.
\tag{18}
\]

Thus even a single right-translation suborbit already proves divergence of the positive diagonal Poincare norm. Equations (11)–(17) show why no nonzero off-diagonal covariant kernel can avoid the same absolute divergence.

## Metric rigidity in the canonical Hilbert space

**Proposition.** Let \(M\) satisfy (8). If its identity row \((M_{ox})_{x\in X}\) belongs to \(c_0(X)\), then

\[
M_{xy}=\lambda\delta_{xy}
\tag{19}
\]

for some \(\lambda\in\mathbb C\). In particular this holds when that row belongs to \(\ell^p(X)\) for any \(1\le p<\infty\).

**Proof.** For \(x\ne o\), a representative \(r_x\) has nonzero lower-left entry. The lower-row argument above shows that \(xT^n\), \(n\in\mathbb Z\), are distinct. Because \(oT^n=o\), (9) gives

\[
|M_{o,xT^n}|=|M_{ox}|.
\tag{20}
\]

A \(c_0\) row cannot have a nonzero constant modulus along infinitely many distinct entries, so \(M_{ox}=0\) for \(x\ne o\). Given any \(x\ne y\), choose \(g\) with \(xg=o\). Then \(yg\ne o\), and (8) gives \(M_{xy}=0\). Applying (8) on the diagonal shows all diagonal entries equal \(M_{oo}\). \(\square\)

This also identifies the bounded commutant of (6). For a bounded operator \(Q\) on \(\ell^2(X)\), the quadratic pairing \(\xi^*Q\xi\) corresponds to (7) with \(M=Q^{\mathsf T}\). The condition \(U_g^*QU_g=Q\) is precisely (8) in this convention. Its identity row is a column of a bounded operator and lies in \(\ell^2\), so \(Q=\lambda I\). This proof does not import an irreducibility criterion for induced representations.

There is a useful extension with an explicit operator hypothesis. Suppose \(Q\) is densely defined and self-adjoint on the canonical \(\ell^2(X)\), every \(U_g\) preserves its domain, and \(QU_g=U_gQ\) there. Its bounded resolvent \((Q-iI)^{-1}\) commutes with every \(U_g\), so it is scalar. A resolvent is injective, hence that scalar is nonzero; solving the resolvent identity gives \(Q=\lambda I\), \(\lambda\in\mathbb R\). Thus a self-adjoint unbounded metric cannot furnish the missing indefinite coupling on this Hilbert realization. This extension does not cover nonclosable algebraic forms or a different topological completion.

## Scope and remaining route

The absolute-divergence theorem is not an application of the earlier [finite-negative-index obstruction](../chiral-signature/REPORT.md). It uses the common coefficient covariance of a specific induced vacuum orbit and permits infinitely many positive and negative directions. The theorem also applies before imposing integer coefficients, positive final multiplicities, a discrete primary inverse transform, or a prescribed gap.

Its boundary must be retained:

* Coefficient covariance (8) is an ansatz. Functional modular invariance of (7), after possible identities among the orbit functions, does not by itself imply (8). No averaging argument over the infinite group is assumed.
* Absolute convergence here is convergence of the vacuum-orbit double series. The target problem instead requires absolute convergence of the final primary expansion. A conditionally or regularly summed orbit expression might conceivably produce such a final expansion; this theorem does not exclude that possibility.
* The proof does not forbid cancellation between different ordered matrix entries under a prescribed grouping, analytic continuation, or subtraction. It proves that no such prescription can be justified by absolute orbit summability.
* Enlarging the seed module, using a quotient with nontrivial functional identities, changing the Hilbert topology, or constructing an invariant function by a different method is outside the stated orbit ansatz.

The remaining induction route therefore requires a concrete conditional or regularized invariant pairing together with an independent proof that its final Fourier–Laplace inverse is a locally finite, integer, positive, pure spectrum with exactly the actual vacuum. No such pairing is constructed here. There is no new conclusion for \(\kappa_*\) or its endpoint.

## Review

Independent [review](induction-review.md) by `/root/direct_primal_route` passes the eta normalization, group-action convention, simultaneous cusp choice, harmonic divergence, and both metric-rigidity statements. The proof and its scope are frozen after review.
