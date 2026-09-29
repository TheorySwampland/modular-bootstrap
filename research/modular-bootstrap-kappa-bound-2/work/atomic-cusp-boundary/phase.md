# Unit energy phase rigidity

A homogeneous pure modular spectrum whose total energies lie in one unit-period coset is determined completely: it is a multiple of the eta direction. In particular, its scalar sector cannot vanish unless the entire spectrum vanishes. The proof assumes neither finite holomorphic separation rank nor a theta or tensor ansatz; finite rank is a conclusion of the exact energy-phase hypothesis.

The phase hypothesis is additional. Arbitrary real energies in the target problem need not satisfy it. This result therefore does not settle the unrestricted atomic cuspidal question or change a bound on \(\kappa_*\).

## Statement

Let

\[
\Theta(\tau)=\sum_{(E,J)}d(E,J)e^{-2\pi yE+2\pi ixJ},
\qquad \mathcal F(\tau)=\sqrt y\,\Theta(\tau),
\qquad \tau=x+iy,
\tag{1}
\]

where the signed or complex spectrum is locally finite, \(J\in\mathbb Z\), \(E\ge|J|\), and

\[
\sum_{E,J}|d(E,J)|e^{-2\pi tE}<\infty
\qquad(t>0).
\tag{2}
\]

Assume full modular invariance of \(\mathcal F\). If, for one arbitrary real \(\beta\),

\[
E\in\beta+\mathbb Z
\quad\text{at every nonzero spectral coefficient},
\tag{3}
\]

then

\[
\boxed{\Theta(\tau)=C|\eta(\tau)|^2,\qquad
\mathcal F(\tau)=C\sqrt y\,|\eta(\tau)|^2.}
\tag{4}
\]

The corresponding character-normalized homogeneous partition is \(Z=\Theta/|\eta|^2=C\). If \(C\ne0\), its first primary spectral coefficient is the scalar \((E,J)=(1/12,0)\), with coefficient \(C\), and necessarily \(\beta=1/12\pmod1\). If the coefficients in (1) are integers, then \(C\in\mathbb Z\). If the entire scalar sector vanishes, then \(C=0\).

No positivity or integrality assumption is used to prove (4). A positive gap is also unnecessary for the classification; a nonzero member has exact signed gap \(1/12\).

## Holomorphic section

Put \(p=(E+J)/2\) and \(\bar p=(E-J)/2\), both nonnegative. Thermal absolute convergence gives a holomorphic kernel on \(\mathbb H\times\mathbb H\),

\[
\Theta(z,w)=\sum_{E,J}d(E,J)e^{2\pi i(zp+w\bar p)},
\qquad
K(z,w)=\frac{\Theta(z,w)}{\eta(z)\eta(w)}.
\tag{5}
\]

The physical slice is \((z,w)=(\tau,-\bar\tau)\). The eta function has no zero in \(\mathbb H\). The modular transformation of \(\mathcal F\), together with the [eta transformation formula](https://dlmf.nist.gov/23.18), gives

\[
K(z+1,w-1)=K(z,w),\qquad
K(-1/z,-1/w)=K(z,w).
\tag{6}
\]

These identities first hold on the physical slice and then throughout the product domain by holomorphic uniqueness. Explicitly, the holomorphic coordinates \(u=(z-w)/2\), \(v=(z+w)/(2i)\) make that slice the open real set \((u,v)=(x,y)\); apply the one-variable identity theorem successively in \(u\) and \(v\).

Let \(V\) be the complex linear span of the functions \(K(\cdot,w)\), with \(w\in\mathbb H\). No finite-dimensionality is assumed. Equation (6) makes \(V\) stable under precomposition by

\[
(Sf)(z)=f(-1/z),\qquad (Tf)(z)=f(z+1).
\]

These operators satisfy \(S^2=(ST)^3=I\). Purity and (2) also imply, for every fixed \(f\in V\),

\[
f(x+iy)=O_f(e^{\pi y/12})=O_f(|q|^{-1/24})
\quad(y\to\infty),\qquad q=e^{2\pi iz},
\tag{7}
\]

uniformly in real \(x\). Indeed each primary kernel section is bounded as \(y\to\infty\), since \(p\ge0\), while \(\eta(z)^{-1}=O(e^{\pi y/12})\). The same estimate holds for \(f\circ\gamma\) for every \(\gamma\in\mathrm{PSL}_2(\mathbb Z)\), because it is another member of \(V\).

## Scalar action on the congruence subgroup

Condition (3) and integer spin give

\[
e^{4\pi ip}=e^{2\pi i(E+J)}=e^{2\pi i\beta}.
\]

Since \(\eta(z+2)=e^{\pi i/6}\eta(z)\), the section operators obey

\[
T^2=\mu I,
\qquad \mu=e^{2\pi i(\beta-1/12)}.
\tag{8}
\]

Suppose \(V\ne0\). Set \(B=ST\). Then \(B^3=I\), and (8) is

\[
SBSB=\mu I,\qquad SBS=\mu B^{-1}.
\]

Cubing the second identity gives \(I=\mu^3I\), hence

\[
\mu^3=1.
\tag{9}
\]

The normal closure of \(T^2\) in \(\mathrm{PSL}_2(\mathbb Z)\) is \(\Gamma(2)\), with the central sign suppressed. To check this, the quotient obtained by imposing \(T^2=1\) on the presentation \(S^2=(ST)^3=1\) is \(S_3\). Reduction modulo 2 also has image \(\mathrm{PSL}_2(\mathbb F_2)\cong S_3\), with kernel \(\Gamma(2)\), so the two kernels agree.

Every conjugate of \(T^2\) acts on \(V\) by the scalar \(\mu\). Equations (8)–(9) therefore show that, for each \(f\in V\), the holomorphic function \(f^3\) is invariant under \(\Gamma(2)\).

## Fractional growth and removable cusp

The three cusps of \(\Gamma(2)\) have width 2. At any cusp, choose \(\gamma\in\mathrm{PSL}_2(\mathbb Z)\) carrying infinity to that cusp. Because \(f\circ\gamma\in V\), (7) gives

\[
(f\circ\gamma)^3=O(|q|^{-1/8})
=O(|q_2|^{-1/4}),\qquad q_2=e^{\pi iz}.
\tag{10}
\]

The invariant function \(f^3\) is single-valued in the punctured cusp coordinate \(q_2\), so its Laurent exponents are integers. The growth exponent \(1/4<1\) permits no negative Laurent coefficient: by Cauchy's formula, the coefficient of \(q_2^{-m}\), \(m\ge1\), is bounded by \(O(r^{m-1/4})\) on the circle \(|q_2|=r\) and hence vanishes as \(r\to0\). Thus every cusp singularity is removable. This argument does not round a fractional leading exponent to an assumed integral energy.

Consequently \(f^3\) is holomorphic on the compact modular curve \(X(2)\), and is constant. It follows that \(f\) itself is constant. Every left section of \(K\) is therefore constant. The same proof applies to the right sections, because (3), integer spin, and purity are symmetric in \(p,\bar p\). Hence \(K(z,w)=C\), proving (4).

Fourier uniqueness in integer spin followed by Laplace uniqueness in energy identifies the original signed spectral measure with the expansion of \(C|\eta|^2\). Its leading term is \(C e^{-\pi y/6}\), which proves the remaining assertions.

## Half-unit energy phase

The following strengthening is separate from the preceding short \(\Gamma(2)\) proof; both have passed the [independent phase review](phase-review.md). Under the same modular, pure-support, and absolute-convergence assumptions, replace (3) by

\[
E\in\beta+\tfrac12\mathbb Z,
\qquad 0\le\beta<\tfrac12.
\tag{11}
\]

Then every nonzero solution is one of

\[
\begin{array}{c|c}
\beta & \Theta(\tau)\\ \hline
0 & C\Theta_{R=1}(\tau)\\
1/12 & C|\eta(\tau)|^2.
\end{array}
\tag{12}
\]

Every other phase gives zero. The radius-one circle theta has an origin coefficient \(C\), so a positive gap excludes its nonzero multiples. Both listed functions have nonzero scalar sectors. Consequently the scalar-free conclusion remains valid under the weaker half-unit energy hypothesis.

Here is a complete derivation. The section space \(V\) defined above now obeys

\[
T^4=\mu I,\qquad
\mu=e^{4\pi i(\beta-1/12)}.
\tag{13}
\]

Projective \(\Gamma(4)\) is the normal closure of \(T^4\): the quotient presentation \(S^2=(ST)^3=T^4=1\) is the spherical triangle group of order 24, and reduction modulo 4 has the same index. The group is torsion-free, has six cusps, all of width four, and has genus zero. One can check the cusps using primitive vectors modulo 4 up to sign; representatives are

\[
\infty,\quad 0,\quad1,\quad2,\quad3,\quad\tfrac12.
\]

The genus formula gives \(g=1+24/12-6/2=0\). The cusp generators are conjugates of \(T^4\), and, as the fundamental group of a six-punctured sphere, their oriented product is the identity. They act on \(V\) by \(\mu\), so \(\mu^6=1\) whenever \(V\ne0\). Thus \(f^6\) is \(\Gamma(4)\)-invariant for every \(f\in V\).

Purity and (11) imply \(p,\bar p\in\beta/2+\tfrac14\mathbb Z\), with \(p,\bar p\ge\beta/2\). The improved section bound at infinity, and hence after every modular precomposition, is

\[
f=O(|q|^{\beta/2-1/24}),
\qquad
f^6=O(|q_4|^{12\beta-1}),
\qquad q_4=e^{2\pi iz/4}.
\tag{14}
\]

For \(\beta>0\), the last exponent is strictly greater than \(-1\). The integer-Laurent argument used in (10) again excludes every cusp pole. Compactness of \(X(4)\) makes \(f\) constant. Repeating in the right variable gives \(\Theta=C\eta(z)\eta(w)\), whose first energy fixes \(\beta=1/12\).

For \(\beta=0\), the possible simple cusp pole requires one additional calculation. Define

\[
\theta_0(z)=\sum_{m\in\mathbb Z}q^{m^2},\qquad
\theta_1(z)=\sum_{m\in\mathbb Z}q^{(m+1/2)^2},
\qquad h_j=\theta_j/\eta.
\]

Direct translation and Poisson summation give the following genuine weight-zero representation on \((h_0,h_1)^\mathsf T\):

\[
S=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
T=e^{-\pi i/12}\begin{pmatrix}1&0\\0&i\end{pmatrix}.
\tag{15}
\]

These are the elementary theta transformations, also recorded in [DLMF, Section 20.7(viii)](https://dlmf.nist.gov/20.7.viii). In particular \(T^4=e^{-\pi i/3}I\), the same scalar as (13) at \(\beta=0\). Since \(\Gamma(4)\) is normally generated by \(T^4\), every \(f\in V\) and \(h_0,h_1\) transform by the same character on \(\Gamma(4)\). Therefore \(f/h_0\) is a meromorphic function on \(X(4)\).

The [Jacobi product](https://dlmf.nist.gov/20.5) shows that \(\theta_0\) has no zero in \(\mathbb H\). Its cusp behavior is explicit. At infinity \(\theta_0=1+O(q)\). At the four cusps \(m=0,1,2,3\), use \(T^mS\); after removing the weight factor, the transformed \(\theta_0\) is a nonzero constant multiple of \(\theta_0+\theta_1\), so has nonzero constant term. At the cusp \(1/2\), use \(ST^{-2}S\). Its matrix in (15), up to a scalar, exchanges the two components. Hence the transformed \(\theta_0\) is a nonzero constant multiple of

\[
\theta_1=2q^{1/4}(1+O(q^2))=2q_4(1+O(q_4^8)).
\]

Thus \(f/h_0\) is holomorphic away from the cusp \(1/2\), where (7) permits at most a simple pole. On the genus-zero compact curve \(X(4)\), the space of meromorphic functions with at most one prescribed simple pole is two-dimensional. It is spanned by \(1\) and \(h_1/h_0\), because the latter has precisely that simple pole. Consequently \(V\subset\operatorname{span}\{h_0,h_1\}\).

The same argument in the right variable now gives a constant matrix \(M\) such that

\[
\Theta(z,w)=\sum_{i,j=0}^1M_{ij}\theta_i(z)\theta_j(w).
\tag{16}
\]

Full \(T\) invariance in (6) kills the off-diagonal entries of \(M\). Full \(S\) invariance and (15) equate its two diagonal entries. Therefore

\[
\Theta(z,w)=C[\theta_0(z)\theta_0(w)+\theta_1(z)\theta_1(w)].
\]

On the physical slice this is the radius-one circle theta: set \(p_L=(m+n)/\sqrt2\), \(p_R=(m-n)/\sqrt2\), so the two integer numerators have the same parity. This proves (12). Again finite holomorphic rank was derived, not imposed.

## Chiral phase and scope

If all left chiral energies \(p=(E+J)/2\) lie in one arbitrary residue class \(\alpha+\mathbb Z\), then integer spin puts \(\bar p\) in the same class and \(E\in2\alpha+\mathbb Z\). The theorem applies, and a nonzero spectrum requires \(\alpha=1/24\pmod1\). Thus the one-chiral-phase statement follows without a rationality assumption on the initially specified phase.

This is compatible with the [single-tensor eta rigidity](../modular-measure/tensor-rigidity.md): the additional conclusion here is that the exact energy-phase hypothesis itself forces rank one. It is also distinct from the [finite unary-theta obstruction](../cuspidal-discreteness/theta-note.md), which assumes a finite theta expansion.

For arbitrary real energies, the fixed-spin inverse Bessel boundary is only a distribution or hyperfunction before additional estimates are proved. Atomic support would occur at \(u=\operatorname{arcosh}(E/|J|)\). A Cardy bound in \(E\) allows growth of order \(\exp(Ce^{u/2})\), so a tempered Fourier-quasicrystal theorem cannot simply be applied in the \(u\) variable. Neither integer coefficients nor absolute convergence after every positive thermal tilt supplies a lattice of energies or a finite residue set. No such assumption has been imported into the unrestricted problem.

The proofs above were derived by the phase subagent and passed a separate [independent review](phase-review.md). The four matrix identities underlying (15), including the component swap at the cusp \(1/2\), were also checked by exact symbolic arithmetic. No extension to an arbitrary finite phase set is asserted. In particular, the normal closure of \(T^N\) has infinite index for \(N\ge6\), so the cofinite-subgroup argument used here does not continue automatically to finer energy lattices.
