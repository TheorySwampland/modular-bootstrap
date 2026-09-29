# Local thermal filter rigidity

This note excludes a concrete proposed source-selection mechanism: a universal positive linear energy filter cannot both commute with thermal modular inversion and preserve every primary atom in an open energy interval, provided its influence from arbitrarily high input energies into a bounded output band decays exponentially in the square root of the input energy. The conclusion is that the filter is the identity. Bounded energy motion, bounded multiplicative motion, smooth bounded energy multipliers, and reflecting energy diffusion satisfy the relevant localization condition.

The result concerns the operator before a particular modular source is chosen. It does not assume that a positive real modular seed exists, does not exclude a selection defined only on one modular fiber, and does not bound \(\kappa_*\). In particular, nonlinear integer quadrature whose choices depend on the whole seed remains outside the theorem. Energy-only thermal intertwining is also stronger than preserving the prescribed equations on one source; arbitrary spin-dependent modular operators are outside its scope.

## Thermal transform

Write \(E=\widehat E\ge0\). The reduced imaginary-axis contribution of a finite scalar primary measure is

\[
 F_\mu(y)=\sqrt y\int_0^\infty e^{-2\pi yE}\,d\mu(E).
 \tag{1}
\]

Introduce the real symmetric kernel

\[
 K(e,E)=2\pi J_0(4\pi\sqrt{eE}),
 \qquad e,E\ge0,
 \tag{2}
\]

where the branch-free power series is

\[
 J_0(4\pi\sqrt{zE})
 =\sum_{n\ge0}\frac{(-4\pi^2zE)^n}{(n!)^2}.
 \tag{3}
\]

For every \(e\ge0\) and \(y>0\), termwise integration gives

\[
 \int_0^\infty e^{-2\pi yE}K(e,E)\,dE
 =\frac1y e^{-2\pi e/y}.
 \tag{4}
\]

Indeed, the integral of the absolute value of each power-series term sums to \(y^{-1}e^{2\pi e/y}<\infty\). Therefore the signed ordinary density \(K(e,E)dE\) realizes the thermal S image of \(\delta_e\): multiplying (4) by \(\sqrt y\) gives \(F_{\delta_e}(1/y)\). This density has finite exponentially tilted total variation for every positive tilt, since \(|J_0(x)|\le1\) on the real axis. The angular representation \(J_0(z)=(2\pi)^{-1}\int_0^{2\pi}e^{iz\cos\theta}\,d\theta\), which also follows from the power series, gives the more general bound \(|J_0(z)|\le e^{|\operatorname{Im}z|}\).

For a finite signed measure \(\nu\), use the notation

\[
 (\mathsf H\nu)(E)=\int K(e,E)\,d\nu(e).
 \tag{5}
\]

This is a bounded continuous function. For an integrable function \(f\), \(\mathsf H f\) means the transform of \(f(E)dE\).

**Lemma 1 (finite-measure injectivity).** If \(\mathsf H\nu=0\), either pointwise or as a distribution against compact continuous tests, then \(\nu=0\).

**Proof.** Distributional vanishing implies pointwise vanishing by continuity. By (4) and absolute Fubini,

\[
 0=\int_0^\infty e^{-2\pi yE}(\mathsf H\nu)(E)\,dE
 =\frac1y\int_0^\infty e^{-2\pi e/y}\,d\nu(e).
 \tag{6}
\]

Thus every positive Laplace transform of the finite signed measure vanishes. Its total mass also vanishes by dominated convergence as the tilt tends to zero. Pushing forward by \(x=e^{-e}\) gives a finite signed measure on \([0,1]\) with every nonnegative integer moment zero, hence zero by uniform polynomial approximation. Pulling back proves the claim. \(\square\)

## Operator theorem

Let \(P(e,du)\) be a positive Borel kernel on \([0,\infty)\), with uniformly bounded row mass

\[
 \sup_{e\ge0}P(e,[0,\infty))<\infty.
 \tag{7}
\]

The Markov case has row mass one. Allowing bounded row mass also includes bounded nonnegative multipliers. Its adjoint acts on compact continuous tests by

\[
 P^*\phi(E)=\int\phi(u)\,P(E,du).
 \tag{8}
\]

Impose the following three conditions.

* **Localization.** For every \(L<\infty\), some \(c_L>0\) satisfies

    \[
    \int_0^\infty e^{c_L\sqrt E}P(E,[0,L])\,dE<\infty.
    \tag{9}
    \]

* **Universal thermal intertwining.** For every \(e\ge0\) and \(\phi\in C_c([0,\infty))\),

    \[
    \int_0^\infty K(e,E)P^*\phi(E)\,dE
    =\int P(e,du)\int_0^\infty K(u,E)\phi(E)\,dE.
    \tag{10}
    \]

    This is the weak meaning of \(P\mathsf H\delta_e=\mathsf H P\delta_e\). Both sides are absolutely defined by (7), (9), and \(|K|\le2\pi\).

* **Protected interval.** Some nonempty open interval \(I\subset(0,\infty)\) satisfies

    \[
    P(e,du)=\delta_e(du)\qquad(e\in I).
    \tag{11}
    \]

The interval can lie above the prescribed physical gap \(b=\kappa a\). For example, a universal operation that leaves every possible frozen prefix through \(H>b\) unchanged must satisfy (11) for \(I=(b,H)\). Fixing just the finitely many atoms of one selected prefix does not imply (11).

**Theorem 2 (local filter rigidity).** Conditions (7)–(11) force

\[
 P(e,du)=\delta_e(du)\qquad\text{for every }e\ge0.
 \tag{12}
\]

**Proof.** Fix \(\phi\in C_c([0,\infty))\) and set \(f=P^*\phi-\phi\). By (9), \(f\) is integrable against \(e^{c\sqrt E}\) for some \(c>0\). In the square-root input variable its Hankel transform

\[
 G(w)=2\pi\int_0^\infty J_0(4\pi w\sqrt E)f(E)\,dE
 \qquad\left(|\operatorname{Im}w|<\frac c{4\pi}\right)
 \tag{13}
\]

is holomorphic on the indicated connected strip. Indeed, the angular bound gives \(|J_0(4\pi w\sqrt E)|\le e^{4\pi|\operatorname{Im}w|\sqrt E}\); on every compact subset of the strip this is dominated by the integrable weight in (9). For \(e\in I\), (10) and (11) give

\[
 G(\sqrt e)=(\mathsf Hf)(e)
 =\int P(e,du)(\mathsf H\phi)(u)-(\mathsf H\phi)(e)
 =0.
 \tag{14}
\]

The identity theorem gives \(G=0\) throughout the strip, hence \(\mathsf Hf=0\) on the entire nonnegative real axis. Lemma 1 applied to \(f(E)dE\) yields \(P^*\phi=\phi\) almost everywhere in the input energy.

This almost-everywhere statement does not yet identify exceptional kernel rows. To recover them, fix any \(e\ge0\), use (10) once more, and obtain, for every compact continuous \(\phi\),

\[
 \int P(e,du)(\mathsf H\phi)(u)
 =(\mathsf H\phi)(e).
 \tag{15}
\]

By symmetry of \(K\) and finite-measure Fubini, (15) says that \(\mathsf H(P(e,\cdot)-\delta_e)\) vanishes against every compact test. Lemma 1 proves (12) for this particular \(e\), including any exceptional row. \(\square\)

No Feller continuity of \(P\) is required. Positivity enters the convenient localization and mass assumptions, rather than the analytic uniqueness step; a suitably dominated signed kernel would satisfy the same rigidity argument. The stronger localization assumption with \(e^{c_LE}\) in (9) makes the transform entire in the input energy itself, but that strength is unnecessary.

## Concrete filter

Condition (9) follows from either of the following common forms of energy locality.

* For every bounded output band \([0,L]\), input energies that can enter the band have a finite upper bound. This covers a uniform displacement bound \(|u-E|\le w\) and a bounded multiplicative range \(E/r\le u\le rE\).
* The incoming probability obeys \(P(E,[0,L])\le C_Le^{-a_L\sqrt E}\) for all sufficiently large \(E\), with \(a_L>0\). Choose \(c_L<a_L\) in (9). Exponential decay in \(E\) and Gaussian decay are more than sufficient.

A bounded nonnegative multiplier \(P(e,du)=m(e)\delta_e(du)\) satisfies (9) automatically. Consequently a smooth energy partition with \(m=1\) on a protected interval cannot commute with \(\mathsf H\) unless \(m\equiv1\). More directly, its commutator on a point source is

\[
 (P\mathsf H-\mathsf HP)\delta_e(dE)
 =[m(E)-m(e)]K(e,E)\,dE.
 \tag{16}
\]

For any fixed \(e>0\), the real analytic function \(E\mapsto K(e,E)\) has only isolated zeros. Thus any multiplier changed on a positive-measure band produces a nonzero signed S defect on every protected point source. This is an actual ordinary spectral residual. It is not an arbitrary analytic function chosen independently of a filter.

A diffusion can avoid leaking below the frozen prefix and still fail intertwining. Fix \(H>0\) and \(t>0\); when applying it to a source with an attained scalar gap \(b\), take \(H>b\). Leave \(e<H\) fixed, and for \(e\ge H\) use reflecting Gaussian diffusion,

\[
 \begin{split}
 P_t(e,du)
 =\frac{\mathbf1_{u\ge H}}{\sqrt{4\pi t}}
 \left[
 e^{-(u-e)^2/(4t)}
 +e^{-(u+e-2H)^2/(4t)}
 \right]du.
 \end{split}
 \tag{17}
\]

The two reflected Gaussian integrals add to one. The kernel is positive, fixes every atom below \(H\), and cannot move any atom from \([H,\infty)\) below \(H\). For a bounded output band, the incoming probability has Gaussian decay as \(e\to\infty\), so (9) holds. It is nontrivial for every \(t>0\); Theorem 2 therefore proves that it fails (10).

This example does preserve all positive-temperature convergence. For \(e\ge H\), \(u\ge H\), the reflected Gaussian in (17) is bounded by the direct Gaussian, and therefore

\[
 \int e^{-\beta u}P_t(e,du)
 \le 2e^{\beta^2t}e^{-\beta e}
 \qquad(\beta>0).
 \tag{18}
\]

Together with the identity action below \(H\), this bounds the output Laplace transform by a constant times the input transform at the same temperature. The failure occurs in the thermal S equation, even though positivity, the frozen energy interval, any scalar gap attained below \(H\), and convergence all survive. Formula (17) is an energy diffusion, not the automorphic Laplacian heat operator; no claim about the latter's inverse spectral measure follows from this calculation.

## Hypothesis check

Positivity, localization, and thermal intertwining alone do allow nontrivial filters. For \(r>1\), define

\[
 P_r(e,du)
 =\frac r{r+1}\delta_{re}(du)
 +\frac1{r+1}\delta_{e/r}(du).
 \tag{19}
\]

This is a positive Markov kernel with bounded multiplicative motion. Directly,

\[
 \begin{aligned}
 (P_r\mathsf H\delta_e)(E)
 &=\frac1{r+1}K(e,E/r)
   +\frac r{r+1}K(e,rE),\\
 (\mathsf HP_r\delta_e)(E)
 &=\frac r{r+1}K(re,E)
   +\frac1{r+1}K(e/r,E),
 \end{aligned}
 \tag{20}
\]

and these are equal since \(K\) depends only on the product of its arguments. It fixes the single atom at energy zero, but fixes no positive-energy atom. Applied to a positive measure whose attained gap is \(b>0\), it changes that gap to \(b/r\). Thus one fixed atom does not suffice for Theorem 2, and positivity-preserving thermal commutation by itself does not protect an exact positive gap. The atom at zero in this example is not the Virasoro vacuum; no normalized-vacuum modular construction is claimed.

## Consequence for source selection

Suppose a proposed construction first obtains an exactly extendable source, then applies the same linear energy filter to every possible source while fixing the whole protected energy interval. If exact continuation is to follow from universal thermal-S commutation, a filter with the localization property (9) has no freedom to improve the source: it is the identity. Keeping a separate vacuum block unchanged cannot cure failure of this linear commutation condition on differences of primary sources.

This removes one possible explanation for uniformly controlled inherited rows: ordinary local smoothing or positive spectral transport cannot supply the control merely by commuting with S and preserving every possible frozen prefix. A viable construction must establish a different property, such as a correlated selection valid on the actual source fiber, a source-dependent nonlinear operation, or a nonlocal operator with an explicitly analyzed inverse spectrum. The theorem does not assert that any such alternative succeeds, and it imposes no lower bound on the inherited residual of a carefully chosen exactly extendable seed.

In particular, the theorem's operator domain includes the signed thermal S images of arbitrary primary atoms on the nonnegative energy half-line. An operation defined only on positive gapped modular solutions need not extend to that domain, so its failure to satisfy the theorem's hypotheses is a substantive remaining possibility. Likewise, a general operator that mixes spin sectors need not induce the energy-only kernel (10).

## Verification

The argument is exact: the transform normalization is derived in (3)–(4), injectivity is proved in Lemma 1, the analytic continuation and exceptional-row step are explicit in Theorem 2, and both examples are checked at the kernel level. A separate agent completed a full independent review of the square-root-energy version, including every integral interchange, pointwise kernel recovery, and both example normalizations; the review passed after clarifying that the diffusion preserves a scalar gap attained below its reflecting barrier. This note changes no existing source-realizability premise and establishes no new existence interval for the spectrum class in [the problem](../../input/problem.md).
