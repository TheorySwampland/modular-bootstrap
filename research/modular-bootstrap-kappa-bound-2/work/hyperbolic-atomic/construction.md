# Obstruction to integral hyperbolic assembly

## Result and scope

No signed integer scalar-free homogeneous spectrum was constructed in this investigation. Two rigorous obstructions narrow the proposed hyperbolic mechanisms.

* Pure modular kernels with finite holomorphic rank and a finite coefficient denominator at each stage cannot converge to a nonzero scalar-free kernel while their energy phases remain in one fixed finite set. The denominators may vary or diverge. In particular, finite-congruence stages of this kind cannot produce the desired kernel by such an inverse limit.
* A scalar holomorphic kernel on a product of universal covers of compact curves cannot be both nonconstant and algebraic over the function field of the compact curve product. Thus an ordinary algebraic compact-curve correspondence cannot supply the required regular scalar kernel.

The first obstruction also has a phase-independent version for convergence in absolute thermal total variation. Neither result excludes an already infinite-rank arithmetic kernel on a hyperbolic bidisk, a procedure with drifting low scalar labels, or an approximation scheme that permits impure intermediate stages. The second result concerns scalar functions after their weight factors have been accounted for; it is not a vanishing theorem for holomorphic differential forms or Bergman bidifferentials.

A separate local estimate shows that moving from the entire plane to the disk does not make naive coefficient rounding converge automatically. It is recorded as a diagnostic, not as the main arithmetic obstruction.

## The low scalar witness

The independently reviewed [integer finite-rank theorem](../atomic-rigidity/finite-rank.md) states that a pure, integer, all-temperature homogeneous modular kernel of finite holomorphic separation rank is a finite circle-theta combination. Its [unary-theta proof](../cuspidal-discreteness/theta-note.md) and scalar sieve have the following consequence:

> Every nonzero such kernel has a nonzero scalar coefficient at some energy \(0\le E\le1/2\).

Here and below the energy is the shifted primary energy \(E=p+q\), with spin \(J=p-q\), not cylinder energy. The kernel is \(\Theta\), the invariant reduced function is \(\sqrt y\,\Theta\), and the associated partition expression is \(Z=\Theta/|\eta|^2\).

For completeness, write the finite circle combination with distinct radii \(R\ge1\), identifying \(R\) and \(1/R\). If its origin coefficient is nonzero, that gives the witness at zero. Otherwise a nonzero combination must have a largest radius \(R_*>1\): a single radius-one term could not cancel its own origin. At

\[
E_* =\frac1{2R_*^2}<\frac12,
\tag{1}
\]

the two momentum scalars of the largest-radius circle give a nonzero coefficient. Every smaller normalized radius has its first scalar at a strictly larger energy, and the winding branch of every normalized circle begins at energy at least \(1/2\). Thus this coefficient cannot cancel. Integrality of the full spectrum makes its absolute value at least one.

The same statement applies to a kernel whose coefficients lie in \(D^{-1}\mathbb Z\), for a positive integer \(D\): multiply by \(D\). Its low scalar witness then has magnitude at least \(1/D\). The signs of all coefficients are unrestricted.

## No limit through a fixed finite phase set

Let \(\Theta_n\) be homogeneous kernels with pure locally finite atomic support, integer spin, all-temperature absolute convergence, and full modular invariance. Assume:

* each \(\Theta_n\) has finite holomorphic separation rank;
* all its coefficients lie in \(D^{-1}\mathbb Z\), with the same finite \(D\) for every \(n\);
* for one finite set \(\Sigma\subset\mathbb R/\mathbb Z\), all its energies lie in \(\Sigma+\mathbb Z\);
* \(\Theta_n\) converges locally uniformly on \(\mathbb H^2\) to a pure all-temperature atomic kernel \(\Theta\) whose scalar sector is zero.

Then \(\Theta_n=0\) for all sufficiently large \(n\), and \(\Theta=0\). The limiting coefficients need not be integral, and no finite-rank hypothesis is made on the limit.

The point requiring care is continuity of coefficient extraction. Choose representatives \(\sigma\in[0,1)\) of \(\Sigma\), and define

\[
\Pi=\left\{\frac\sigma2,\frac{\sigma+1}2:\sigma\in\Sigma\right\}
\subset[0,1).
\tag{2}
\]

Integer spin implies \(p\equiv q\pmod1\), and the energy condition implies their common residue belongs to \(\Pi\). For each distinct \(\alpha\in\Pi\), the polynomial

\[
P_\alpha(t)=\prod_{\substack{\beta\in\Pi\\\beta\ne\alpha}}
\frac{t-e^{2\pi i\beta}}{e^{2\pi i\alpha}-e^{2\pi i\beta}}
\tag{3}
\]

is the spectral projector for the left translation \(T_Lf(\tau,w)=f(\tau+1,w)\). Its application uses only finitely many translations, so it is continuous under local uniform convergence. On the projected kernel, all frequencies have the form

\[
p=\alpha+j,\qquad q=\alpha+k,\qquad j,k\in\mathbb Z_{\ge0}.
\]

After removing the exponential prefactor \(e^{2\pi i\alpha(\tau+w)}\), this is an ordinary holomorphic bidisk series. At any fixed positive height, its coefficients are extracted by integration over the two real unit intervals. Consequently every fixed \((p,q)\) coefficient converges under the assumed local uniform convergence.

The same projector polynomial annihilators pass to the limit. Alternatively, absolute Fourier uniqueness for the assumed limiting atomic expansion shows that its chiral phases still belong to \(\Pi\); this is not an extra restriction imposed on the limit.

There are only finitely many possible low scalar labels:

\[
\mathcal S=(\Sigma+\mathbb Z)\cap[0,1/2].
\tag{4}
\]

Each of their coefficients tends to zero because the limit is scalar-free. These coefficients lie in the discrete set \(D^{-1}\mathbb Z\), so all of them are exactly zero for all sufficiently large \(n\). The low scalar witness then forces each late \(\Theta_n\) to vanish. This proves the assertion.

## Quantitative denominator cost

The preceding proof gives a compact-set lower bound. Fix height \(y_0>0\), and let \(K\subset\mathbb H^2\) contain the finitely many translated unit-square integration contours needed by (3). The norm of every low scalar coefficient functional is bounded by

\[
C_K=e^{\pi y_0}
\max_{\alpha\in\Pi}\sum_j|[t^j]P_\alpha(t)|.
\tag{5}
\]

The exponential factor comes from undoing \(e^{-2\pi y_0E}\), with \(E\le1/2\). If a nonzero finite-rank stage has denominator \(D_n\), and the target \(\Theta\) is scalar-free, its low scalar witness gives

\[
\|\Theta_n-\Theta\|_K\ge\frac1{C_KD_n}.
\tag{6}
\]

This bound explains why a common denominator forces eventual vanishing. Diverging denominators weaken the quantitative bound but do not provide a nonzero-limit escape on fixed phases: the stronger finite-radius argument below excludes that possibility too. Unnormalized finite traces that retain exact integrality remain subject to the eventual-zero conclusion, provided their stages are pure, modular, and finite rank.

The theorem does not apply to truncated Poincare sums before they are modular, to impure stages with uncancelled polar terms, or to a sequence whose energy phase set grows or drifts. Those are material changes of hypothesis, not constructions established by this note.

## Finite radius pool

The qualitative zero-limit conclusion requires no common denominator. More generally, consider arbitrary finite circle combinations whose positive scalar energies below or at \(1/2\) all belong to one fixed finite set \(S\subset(0,1/2]\). Every nonzero radius in every combination belongs to the finite pool

\[
\mathcal R_S=
\left\{\frac1{\sqrt{2m^2s}}:
s\in S,\ m\in\mathbb Z_{>0},\ m^2s\le\frac12\right\}.
\]

To prove this, list the nonzero normalized radii by increasing \(a_i=1/(2R_i^2)\). At energy \(a_i<1/2\), only momentum scalars contribute. If \(a_i\notin S\), the coefficient of the \(i\)-th radius must cancel against an earlier scalar with \(a_i=m^2a_j\), \(m\ge2\). Iterating through earlier radii terminates at an allowed label \(s\in S\), so \(a_i=m^2s\) for an integer \(m\). At \(a_i=1/2\), the radius-one coefficient has factor four instead of two, but the same predecessor argument applies if that label is forbidden. The pool is finite since \(S\) has positive minimum.

All these circle combinations therefore lie in one fixed finite-dimensional space, which is closed under local uniform convergence. Its scalar projection is injective, so every scalar-free limit in that space is zero. Applying the finite-rank theorem to each finite-denominator stage separately proves the stronger headline statement, even if its denominators tend to infinity. A viable scheme through such stages must let the actual low scalar labels escape every fixed finite set; growing denominators alone do not suffice.

## No approximation in thermal total variation

There is a version with no common phase restriction. For a signed spectral measure \(\mu\), define

\[
\|\mu\|_t=\sum_{E,J}|d(E,J)|e^{-2\pi tE},\qquad t>0.
\]

If \(\mu_n\) is any nonzero pure integer finite-rank modular spectrum and \(\mu\) has zero scalar sector, restriction to spin zero and the low witness give

\[
\|\mu_n-\mu\|_t\ge e^{-\pi t}.
\tag{7}
\]

For denominator \(D_n\), the lower bound is \(e^{-\pi t}/D_n\). Hence a nonzero scalar-free kernel cannot be approximated by pure integer finite-rank kernels in weighted total variation, even when their phases vary. The target's own integrality is unnecessary.

This does not follow from ordinary local uniform convergence when spectral positions move: opposite nearby atoms may cancel in a weak limit. The fixed-phase theorem above avoids this issue by using a finite set of exact low-energy labels and continuous coefficient projectors.

## Algebraic compact-curve kernel obstruction

Let \(C_1,C_2\) be compact connected Riemann surfaces with universal covers \(\pi_i:\widetilde C_i\to C_i\). In the hyperbolic case \(\widetilde C_i\simeq\mathbb D\). Let \(H\) be holomorphic on \(\widetilde C_1\times\widetilde C_2\), and suppose it is algebraic over the pulled-back function field \(\mathbb C(C_1\times C_2)\). Then \(H\) is constant.

Indeed, take a nonzero polynomial

\[
P(Z)\in\mathbb C(C_1\times C_2)[Z],
\qquad P(H)=0.
\tag{8}
\]

If the relation initially holds only as a germ, meromorphic continuation makes it global on the connected cover. Every translate of \(H\) by the product deck group \(\Gamma_1\times\Gamma_2\) is a root of the same polynomial, since all its coefficients are deck invariant. A nonzero degree-\(d\) polynomial has at most \(d\) roots in the field of meromorphic functions on the connected product cover. Thus the deck orbit of \(H\) is finite.

Its stabilizer \(L\) has finite index in \(\Gamma_1\times\Gamma_2\). Put

\[
L_1=\{\gamma\in\Gamma_1:(\gamma,1)\in L\},\qquad
L_2=\{\gamma\in\Gamma_2:(1,\gamma)\in L\}.
\]

Both have finite index and \(L_1\times L_2\subset L\). Therefore \(H\) descends as a holomorphic scalar function to the compact surface

\[
(L_1\backslash\widetilde C_1)\times
(L_2\backslash\widetilde C_2).
\]

Every holomorphic scalar function on a compact connected complex manifold is constant, proving the claim.

For a compact triangle orbifold, pass to a finite torsion-free cover before applying the statement. Algebraicity over the orbifold product field remains algebraicity over the finite covering-curve product field. The second curve may be the complex-conjugate curve, as required by the physical reflection convention.

This excludes a nonconstant globally regular algebraic scalar correspondence kernel, including any finite algebraic averaging that remains in this class. An algebraic bidifferential with a diagonal pole does not qualify as a holomorphic scalar kernel on the full covering bidisk; its polar divisor has lifts there. A holomorphic differential form has automorphy factors and is likewise not covered merely by calling its coefficient a scalar function. An infinite Poincare or Bergman construction can evade this obstruction by being transcendental over the compact product field, but its integer coefficients must then be established separately.

## Disk interpolation diagnostic

For a compact triangle group of type \((2,3,N)\), \(N\ge7\), normalize the cusp-filling lift in the variable \(Q=e^{2\pi i\tau/N}\) as

\[
u_N:\mathbb D\longrightarrow\mathbb D,
\qquad u_N(0)=0,\qquad u_N'(0)=A_N>0.
\]

It is not a disk automorphism: the punctured modular cover maps into the disk with the orbit of the filled cone point removed, and filling this one cusp adds only the chosen orbit point. Other points in that orbit remain omitted. Strict Schwarz therefore gives \(A_N<1\).

Consider a correction \(\Delta G_D\) holomorphic on the covering bidisk, whose pulled-back normalized spectral series first changes a coefficient of total degree \(D\) by \(\delta_D\). A nonvanishing prefactor normalized to constant term one does not alter the first-degree calculation. The corresponding disk-coordinate coefficient is \(\delta_DA_N^{-D}\). Cauchy's estimate gives

\[
\|\Delta G_D\|_r
\ge|\delta_D|\left(\frac r{A_N}\right)^D,
\qquad 0<r<1.
\tag{9}
\]

For a locally normally convergent triangular correction series this implies

\[
\limsup_D|\delta_D|^{1/D}\le A_N<1.
\tag{10}
\]

Thus errors bounded away from zero infinitely often cannot be repaired by a normally convergent sequence of increasingly high-degree corrections. The requirement is exponential arithmetic accuracy, in contrast to the superexponential requirement for the entire elliptic coordinate. It is necessary, not sufficient, and does not exclude a specially engineered integral limit.

## Remaining mechanism and review

The surviving possibility is a genuinely infinite-rank, transcendental kernel with full diagonal modular symmetry and a jointly integral coefficient array. Producing integer one-variable germs on a hyperbolic cover would not by itself supply that paired symmetry or preserve it under averaging. No averaging or interpolation estimate establishing those requirements was found here.

The subsequently proved [rational-phase rigidity theorem](phase.md) further requires any remaining integral candidate to escape every finite rational energy-phase set; a common rational grid is therefore excluded even at infinite rank.

The finite-phase subagent independently read the complete file and returned **PASS**, including the fixed-phase coefficient projectors, eventual-zero conclusion, common-denominator extension, quantitative compact-set estimate, stronger finite-radius-pool argument, thermal-total-variation bound, algebraic compact-curve argument, and disk correction estimate. This note makes no claim about the unrestricted existence problem or the value of \(\kappa_*\).
