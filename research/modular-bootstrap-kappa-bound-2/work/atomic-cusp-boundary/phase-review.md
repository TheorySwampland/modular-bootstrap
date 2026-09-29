# Independent phase review

The parent cusp agent read [phase.md](phase.md) in full after the phase subagent completed it. Both the unit-energy-coset theorem and the separate half-unit strengthening pass this independent check. They use an additional exact phase hypothesis and do not classify arbitrary atomic cusp spectra.

## Unit coset

The infinite section space is preserved by left \(S,T\) directly from the two-variable identities; finite dimension is never assumed. With \(B=ST\), the relation \(T^2=\mu I\) gives \(SBS=\mu B^{-1}\), and cubing indeed forces \(\mu^3=1\). The normal closure of \(T^2\) is projective \(\Gamma(2)\), as both quotient presentations have order six. Thus \(f^3\) is invariant there.

Purity bounds every transformed section by \(O(q^{-1/24})\). At any width-two cusp, \(f^3=O(q_2^{-1/4})\). Integer Laurent powers then exclude every negative term, so compactness forces \(f^3\), hence \(f\), to be constant. Applying the same proof in the right variable gives the eta product. Its lowest energy is \(1/12\) with scalar coefficient \(C\), fixing both the energy phase and the coefficient when integer multiplicities are imposed.

## Half-unit coset

For \(0\le\beta<1/2\), the congruence \(p\in\beta/2+\frac14\mathbb Z\), together with \(p\ge0\), really gives \(p\ge\beta/2\). The normal closure of \(T^4\) has index 24 and is projective \(\Gamma(4)\). Its six width-four cusps and lack of elliptic fixed points give genus zero. Each positively oriented cusp generator acts by the same scalar \(\mu\); their sphere relation yields \(\mu^6=1\).

The exponent \(f^6=O(q_4^{12\beta-1})\) is correct. For every \(\beta>0\) it excludes all cusp poles and therefore again gives the eta product, whose phase is \(\beta=1/12\).

At \(\beta=0\), the displayed two-dimensional theta representation has \(S^2=(ST)^3=I\) and \(T^4=e^{-\pi i/3}I\). Its scalar character on \(\Gamma(4)\) agrees with that of every section. The theta product has no interior zero. The four cusp representatives \(T^mS\), \(m=0,1,2,3\), have a first transformed component with nonzero constant term. The representative \(ST^{-2}S\) sends infinity to \(1/2\) and exchanges the two components up to scalar, so \(\theta_0\) has a single simple zero there in the coordinate \(q_4\).

It follows that \(f/h_0\) is meromorphic on \(X(4)\), holomorphic except for at most one simple pole at \(1/2\). The genus-zero space of such functions has dimension two and is spanned by \(1,h_1/h_0\), the latter having exactly that pole. This proves the finite section span as a conclusion. In the resulting constant coefficient matrix, paired \(T\) invariance eliminates the off-diagonal entries and \(S\) invariance equates the diagonal entries. The resulting parity-correlated theta sum is the radius-one circle theta. Its origin excludes it under a positive-gap assumption, and its nonzero scalar component excludes it in the scalar-free class.

The proof does not extend automatically to an arbitrary finite set of energy phases or to finer period denominators. In particular, the triangle quotient for \(T^N=1\) is infinite when \(N\ge6\), so the compact modular-curve step used here is unavailable without a new argument.
