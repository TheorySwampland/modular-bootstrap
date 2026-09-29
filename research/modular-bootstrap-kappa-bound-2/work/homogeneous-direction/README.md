# Signed circle-theta gap

Thermally absolutely summable signed superpositions of circle Narain spectra cannot provide a homogeneous modular direction with a gap of \(1/2\) or larger. Cancellations do not improve their gap at all: after normalizing radii to \(R\ge1\), the bottom of the signed spectrum is exactly

\[
g(c)=\frac{1}{2R_*^2},\qquad R_*=\sup\operatorname{supp}|c|,
\tag{1}
\]

with \(g(c)=0\) when \(R_*=\infty\). This includes finite sums, countable sums, and signed continuous radius measures under the same necessary and sufficient condition for absolute thermal convergence of the radius superposition. A finite prime sieve proves the result with only a first radius moment; no logarithmic moment is needed.

The statement concerns a particular class of signed homogeneous directions. It does not classify every homogeneous modular spectrum, exclude conditionally defined radius superpositions, or give a new bound on the [target \(\kappa_*\)](../../input/problem.md). Its role is to test a possible way of revising the existing high-gap candidates. The [earlier theta obstruction](../new-construction/theta-obstruction.md) only excluded positive theta additions; the obstruction here allows arbitrary signs.

## Radius measure

For \(R\ge1\), let \(\mu_R\) be the counting measure of circle lattice states

\[
(E,J)=\left(\frac{m^2/R^2+n^2R^2}{2},mn\right),
\qquad (m,n)\in\mathbb Z^2.
\]

The origin has multiplicity one. The circle theta function is

\[
\Theta_R(\tau)=\int e^{-2\pi yE+2\pi ixJ}\,d\mu_R(E,J),
\qquad \tau=x+iy,
\]

and obeys \(\Theta_R(-1/\tau)=|\tau|\Theta_R(\tau)\). T duality gives \(\mu_R=\mu_{1/R}\), so restricting to \(R\ge1\) and combining coincident radii loses nothing.

Let \(c\) be a real signed or complex Borel measure on \([1,\infty)\) with

\[
\int_{[1,\infty)}R\,d|c|(R)<\infty.
\tag{2}
\]

Define the origin-removed signed spectrum and its transform by

\[
\nu_c=\int(\mu_R-\delta_{(0,0)})\,dc(R),
\qquad
K_c(\tau)=\int(\Theta_R(\tau)-1)\,dc(R).
\tag{3}
\]

These are integrals of measures and absolutely convergent theta functions, respectively. The resulting spectral measure has finite total variation on every bounded-energy region, and its total variation has finite Boltzmann integral at every positive temperature. These measure properties do not imply discreteness or integer multiplicity; continuous mixtures remain outside the target class unless those requirements are separately established.

Condition (2) is exactly absolute thermal summability at the level of the radius representation. Indeed, for each fixed \(t>0\),

\[
e^{-\pi t}R
\le \Theta_R(it)-1
\le (1+t^{-1/2})^2R,
\qquad R\ge1.
\tag{4}
\]

For the lower bound, use the \(2\lfloor R\rfloor\) states with \(n=0\) and \(1\le|m|\le R\). Each Boltzmann factor is at least \(e^{-\pi t}\), and \(2\lfloor R\rfloor\ge R\). For the upper bound, monotonicity of the Gaussian gives

\[
\sum_{m\in\mathbb Z}e^{-\pi s m^2}\le1+s^{-1/2},
\]

and the two circle factors have \(s=t/R^2\) and \(s=tR^2\). Thus absolute integrability of \(\Theta_R(it)-1\) against \(|c|\) at even one temperature is equivalent to (2), and gives absolute integrability at every temperature. For a countable mixture, the condition is precisely \(\sum_R R|c_R|<\infty\).

Thermal convergence of the final signed measure \(\nu_c\), after an unspecified nonabsolute cancellation procedure, is a different assumption. The theorem below does not claim that it implies (2).

## Finite prime sieve

**Lemma.** Let \(\lambda\) be a real signed or complex Borel measure on \((0,1]\) with \(\int u^{-1}\,d|\lambda|(u)<\infty\). Fix \(0<b\le1\), and define

\[
D_m\lambda=\left.(u\mapsto mu)_*\lambda\right|_{(0,b)},
\qquad
P_b\lambda=\sum_{m\ge1}D_m\lambda.
\]

Then \(P_b\lambda=0\) if and only if \(\lambda|_{(0,b)}=0\).

**Proof.** All terms with \(u\ge b\) disappear. On measures on \((0,b)\), the dilation operators are total-variation contractions and satisfy \(D_mD_n=D_{mn}\). Moreover,

\[
\sum_{m\ge1}\|D_m\lambda\|_{\mathrm{TV}}
\le\int\#\{m\ge1:mu<b\}\,d|\lambda|(u)
\le b\int u^{-1}\,d|\lambda|(u)<\infty.
\tag{5}
\]

For an integer \(N\ge2\), put

\[
M_N=\prod_{p\le N,\ p\ \mathrm{prime}}p,
\qquad
Q_N=\prod_{p\le N,\ p\ \mathrm{prime}}(I-D_p).
\]

This is a finite product of bounded operators. Absolute convergence in (5) permits expansion and regrouping of the finitely many series:

\[
Q_NP_b\lambda
=\sum_{n\ge1}\left(\sum_{d\mid\gcd(n,M_N)}\mu_{\mathrm{Mob}}(d)\right)D_n\lambda
=\sum_{\gcd(n,M_N)=1}D_n\lambda.
\tag{6}
\]

The last equality is finite inclusion-exclusion over the prime divisors of \(M_N\). If \(P_b\lambda=0\), then

\[
\lambda|_{(0,b)}
=-\sum_{\substack{n\ge2\\\gcd(n,M_N)=1}}D_n\lambda.
\]

Every integer on the right exceeds \(N\), since all of its prime factors exceed \(N\). Therefore

\[
\|\lambda|_{(0,b)}\|_{\mathrm{TV}}
\le\int\#\{n>N:nu<b\}\,d|\lambda|(u)
\le b\int_{(0,b/N)}u^{-1}\,d|\lambda|(u)
\longrightarrow0.
\tag{7}
\]

The limit follows from the integrable first inverse moment. This proves the forward implication. The reverse follows directly because multiplication by a positive integer cannot move an atom from \([b,1]\) into \((0,b)\). The same observation applies to a general measure. \(\square\)

The finite product matters: truncating the ordinary Möbius series and bounding all terms separately would introduce divisor-counting factors and can misleadingly suggest a stronger logarithmic moment assumption. Equation (6) has only coefficients zero and one.

## Exact gap

**Theorem.** Let \(c\ne0\) satisfy (2). Then \(\nu_c\ne0\), and (1) is the infimum of the energy support of \(|\nu_c|\). For every \(0<g\le1/2\),

\[
\nu_c\big|_{\{J=0,\ 0<E<g\}}=0
\quad\Longleftrightarrow\quad
c\big|_{(1/\sqrt{2g},\infty)}=0.
\tag{8}
\]

The conclusion concerns vanishing of the restricted signed measure, rather than just its signed total mass.

**Proof.** Put \(u=1/R\), and let \(\lambda\) be the pushforward of \(c\). Its first inverse moment is finite by (2). The zero-spin part of each origin-removed circle spectrum is

\[
2\sum_{m\ge1}\delta_{m^2/(2R^2)}
+2\sum_{n\ge1}\delta_{n^2R^2/2}.
\tag{9}
\]

Every winding term in the second sum has \(E\ge1/2\). Under the change of variable \(v=\sqrt{2E}\), the scalar spectrum below \(g\le1/2\) is consequently \(2P_b\lambda\), where \(b=\sqrt{2g}\le1\). The lemma gives (8).

Nonzero spin requires \(mn\ne0\), so \(E\ge|mn|\ge1\). All energy below \(1/2\) is therefore scalar. If \(R_*>1\), equivalence (8), for thresholds below and above \(1/(2R_*^2)\), proves (1) for the entire signed spectrum. The same equivalence gives infimum zero if \(R_*=\infty\).

If \(R_*=1\), the nonzero measure \(c\) is \(C\delta_1\). The resulting spectrum is \(C(\mu_1-\delta_{(0,0)})\), whose first state is a scalar at \(E=1/2\), with coefficient \(4C\ne0\). This proves both the remaining case of (1) and injectivity of the radius representation. \(\square\)

For a finite sum with largest nonzero radius \(R_*>1\), the first scalar has coefficient \(2c_{R_*}\ne0\). No smaller radius can contribute at \(E=1/(2R_*^2)\): a matching momentum state would need radius \(mR_*\ge R_*\), and winding starts at \(1/2\). The sieve theorem extends exactly this elementary largest-radius argument when a largest radius need not exist.

In particular, an unbounded countable radius support cannot hide behind exact cancellations to create a positive signed gap. Any positive signed gap forces the coefficient measure itself to have bounded radius support. This remains true for continuous signed mixtures.

## Homogeneous modular direction

Let \(C=c([1,\infty))\), which is finite by (2). Absolute convergence on compact subsets permits integrating circle modular covariance, and gives

\[
K_c(-1/\tau)
=|\tau|K_c(\tau)+(|\tau|-1)C.
\tag{10}
\]

Thus the origin-removed spectrum (3) is a homogeneous reduced modular spectrum if and only if \(C=0\). Equivalently, \(K_c/|\eta|^2\) is modular invariant if and only if \(C=0\); T invariance is automatic. The necessity follows by taking any \(\tau\) with \(|\tau|\ne1\).

For a nonzero \(c\) with \(C=0\), its support cannot be confined to \(R=1\), so \(R_*>1\). The theorem proves the strict bound

\[
\boxed{g(c)<\frac12.}
\tag{11}
\]

The strict bound is sharp as a supremum in this class. For \(R>1\), the finite integral direction \(\mu_R-\mu_1\) has zero origin coefficient, full modular covariance, integer signed multiplicities, and exact signed gap \(1/(2R^2)\uparrow1/2\) as \(R\downarrow1\). At \(R=1\) this direction vanishes, so the endpoint is not attained by a nonzero direction in the class.

In the target problem, the difference of two same-\(a\) spectra with all nonvacuum energies at least \(\kappa a\ge1/2\) would be a homogeneous signed spectrum supported at those energies. If that difference had a representation (3) satisfying (2), equation (11) would force it to vanish. Hence nontrivial gap-preserving surgery of those high-gap spectra cannot use an absolutely thermally summable superposition of circle theta differences. This does not restrict signed homogeneous directions outside this circle-theta span.

## Pair difference

Absolute thermal summability of pair differences also falls within the theorem, even if it is initially specified using the total variation after cancellation inside each pair. Define

\[
\|\sigma\|_t=\int e^{-2\pi tE}\,d|\sigma|(E,J).
\]

For distinct normalized radii \(R>S\ge1\),

\[
\frac14e^{-\pi t}R
\le\|\mu_R-\mu_S\|_t
\le(1+t^{-1/2})^2(R+S).
\tag{12}
\]

The upper bound follows from (4), since the origins cancel. For the lower bound, first suppose \(R<8\). The two fundamental momentum states of radius \(R\) give a scalar coefficient \(2\) at \(E=1/(2R^2)\). No state of radius \(S<R\) has this energy and spin. Thus the norm is at least \(2e^{-\pi t/R^2}\ge2e^{-\pi t}\ge Re^{-\pi t}/4\).

If \(R\ge8\), use the momentum states with \(1\le m\le M=\lfloor R/2\rfloor\). Their energies are at most \(1/8\), below every winding energy at either radius. A scalar momentum coincidence with radius \(S\) requires \(m/R=k/S\). There are no coincidences if \(R/S\) is irrational; if \(R/S=p/q>1\) is in lowest terms, a coincidence requires \(p\mid m\), with \(p\ge2\). At least \(M-\lfloor M/2\rfloor\ge R/8\) of the positive \(m\)'s remain unpaired. Each supplies a coefficient \(2\) at a distinct energy, with Boltzmann weight at least \(e^{-\pi t/4}\). This gives the claimed, slightly weaker, uniform lower bound in (12).

Consequently, if a countable series

\[
\sigma=\sum_k a_k(\mu_{R_k}-\mu_{S_k}),\qquad R_k,S_k\ge1,
\tag{13}
\]

is absolutely convergent in \(\|\cdot\|_t\) at one positive temperature, terms with \(R_k=S_k\) can be discarded, and (12) implies

\[
\sum_k|a_k|\max(R_k,S_k)<\infty.
\]

The radius measure

\[
c=\sum_k a_k(\delta_{R_k}-\delta_{S_k})
\]

then satisfies (2), has total mass zero, and represents the same \(\sigma=\nu_c\). Regrouping is justified in every thermal norm, not merely pointwise. Unless the resulting spectrum is zero, it has gap strictly below \(1/2\). Arbitrarily close but distinct radii do not weaken this conclusion: the thermal total-variation distance in (12) stays uniformly large, even though their theta functions can approach each other uniformly on compact subsets.

## Integral direction

**Corollary.** Suppose a nonzero \(\nu_c\) satisfying (2) is a discrete, locally finite signed spectrum with integer coefficients and positive gap. Then \(c\) has finite support, and every coefficient of \(c\) lies in \(\tfrac12\mathbb Z\).

**Proof.** The exact gap theorem makes \(R_*<\infty\). Put \(u_*=1/R_*>0\) and choose an integer \(N>R_*\). In (6) with \(b=1\), any surviving term with \(n\ge2\) has \(n>N>R_*\), so \(nu>1\) for every \(u\) in the support of \(\lambda\). Thus

\[
\lambda|_{(0,1)}=Q_NP_1\lambda.
\tag{14}
\]

The measure \(2P_1\lambda\) is the scalar spectrum below \(E=1/2\), expressed in the coordinate \(\sqrt{2E}\). It has finitely many atoms by the stipulated local finiteness. The finite operator \(Q_N\) preserves finite atomic support, so (14) shows that \(\lambda|_{(0,1)}\) is finite atomic. At most its atom at \(u=1\) remains. Hence \(c\) has finite support.

Order its radii decreasingly. If its largest radius \(R>1\) has coefficient \(c_R\), the unique first scalar has coefficient \(2c_R\), so \(2c_R\in\mathbb Z\). Every nonorigin atom of \(\mu_R\) has even multiplicity, since \((m,n)\mapsto(-m,-n)\) preserves energy and spin and has no nonorigin fixed point. Subtracting \(c_R(\mu_R-\delta_{(0,0)})\) therefore preserves integrality of the remaining spectrum. Descending induction proves \(2c_R\in\mathbb Z\) for all \(R>1\). If an atom at \(R=1\) remains, its states \((m,n)=(1,1),(-1,-1)\) supply coefficient \(2c_1\) at \((E,J)=(1,1)\), so \(2c_1\in\mathbb Z\) as well. For a homogeneous direction, the same conclusion also follows from \(C=0\). \(\square\)

Conversely, every finite half-integral radius combination gives integer nonorigin multiplicities, is locally finite, and has a positive signed gap when it is nonzero. It is homogeneous exactly when the sum of its radius coefficients is zero. This is an exact description of the integral positive-gap part of the radius class (2).

## Evidence

The finite-prime-sieve proof was developed and checked as an independent subtask, and a separate mathematical audit is recorded in [review.md](review.md). All substantive claims above are proved in this note; they use neither a numerical approximation nor a spectral truncation. The earlier [finite-variation rigidity](../convex-formulation/duality.md) gives a different obstruction: a nonzero positive-gap homogeneous direction must have infinitely much total positive and negative mass. It does not alone imply the circle-specific gap bound (11).
