# Independent movable interpolation review

## Verdict

The latest [movable interpolation note](movable-interpolation.md) passes independent review against the complete [target definition](../../input/problem.md). This review covers the strengthened hypothesis of factorwise absolute summability at one temperature s₀∈(0,1), both matched chiral S-eigenvalue sectors, arbitrary countable moving-node families including dense unions, and the squared-radius shell consequence.

The conclusion is an obstruction to the stated absolutely summable affine tensor construction. It is not an obstruction to every countable tensor representation, every signed modular measure, or the target spectrum itself. It supplies no κ bound or existence family.

The only requested correction concerned the cited perturbation hypothesis: the entire-basis result needs a sufficiently small amplitude and a sufficiently large exponential decay rate. The author made that qualification explicit. The author also clarified that the atomic aggregate is concentrated on a countable set even when its topological support is larger. Both corrections were verified in the final source.

## Absolute sum and coefficient separation

Condition (4) controls the scalar weight sum, both one-factor sums, and the two-factor product sum after the same positive exponential tilt. Thus the expansion of the tensor expression is legitimate as a sum of finite complex measures after tilting, including every rearrangement over i, j, and the two signs. Monotonicity gives convergence at every pair of colder temperatures s,t>s₀.

In particular, the left aggregate Aσ is a Laplace transform of a measure with finite tilted total variation at s₀. Its atoms lie in the countable union of the input atoms. Total-variation convergence is decisive here: cancellation can delete or change these atoms, but cannot create a nonzero measure outside their countable union. A dense countable union still has Lebesgue measure zero. Weak limits of unrelated atomic approximations can be diffuse; that different mode of convergence is not the one assumed in this proof.

The restriction a>2 makes both exponents of the chiral vacuum negative. The vacuum-vacuum, left-pure/right-vacuum, left-vacuum/right-pure, and pure-pure terms consequently occupy disjoint chiral quadrants. Two-variable Laplace uniqueness after tilting separates them. Thus vacuum coefficient one and purity really do require b₊+b₋=1 and A₊+A₋=0. This argument concerns the full two-variable spectrum, not a thermal diagonal on which different chiral exponents could merge.

Only one of the mixed cancellation conditions is used for the contradiction. The other mixed term cannot compensate it because their chiral supports are disjoint. Complex coefficient phases and signed real-real coefficients introduce no exception.

## One-temperature continuation

For s₀<s<1/s₀, both s and its reciprocal lie in the absolute convergence region. Summing the individual eigenrelations there is justified and gives exactly

\[
RA_\sigma=\sigma A_\sigma+b_\sigma(Ru-\sigma u).
\]

Using A₋=−A₊ and b₊+b₋=1 yields

\[
A_+=\frac{b_+-b_-}{2}u-\frac12Ru.
\]

Every term in this identity is holomorphic on Re(s)>s₀. In particular, s⁻¹ᐟ²u(1/s) uses the holomorphic square-root branch in the right half-plane. The identity theorem therefore extends the equality from the nonempty reciprocal interval to the entire cold half-plane. The proof does not apply a large-s limit to an identity known only on a bounded interval.

The atomic aggregate is bounded on the positive real ray s≥s₀ by its tilted total variation. In contrast, u(s) grows as exp(πas), while Ru(s) decays as 2πs⁻³ᐟ². This forces b₊=b₋=1/2 and A₊=−Ru/2. No assumption that the coefficients or either aggregate are positive is used.

The strict inequality s₀<1 is a genuine premise: it provides an open reciprocal overlap. The theorem does not silently extend its one-temperature version to s₀≥1. It also correctly claims simultaneous S invariance only where both sides of the defining series converge.

## Continuous inverse contradiction

The displayed inverse density has the correct normalization. The Gaussian integral for each cosh term gives s⁻¹ᐟ²exp(πa/s) and s⁻¹ᐟ²exp(π(a−2)/s), respectively. Their difference is Ru. For a>2 the density is strictly positive for x>0, locally integrable at zero, and integrable against every positive exponential weight.

Tilting at any s₁>s₀ gives finite complex measures. Their transforms agree on a right half-plane and hence on the vertical line s₁+iℝ. Fourier uniqueness identifies the tilted atomic aggregate with the negative continuous density. This is impossible: the density is nonzero and gives zero mass to the countable union carrying the atomic aggregate.

Both + and − eigenvalue sectors are actually used in the algebra. The argument does not merely exclude two separate one-sign ansatzes. Equation (5) pairs equal eigenvalues so each tensor has simultaneous S eigenvalue +1. If opposite-sign products were also added under the same absolute bound, their aggregate would have simultaneous eigenvalue −1; invariance of the full sum would force that aggregate to vanish on the reciprocal overlap and then throughout the cold domain. They therefore cannot provide an additional invariant contribution within this absolutely rearrangeable setting.

## Shell and target scope

For real momenta with pL²+pR²=n+ε and integer spin, the chiral exponent is exactly n/4+J/2+ε/4. Uniform decay of ε along nodes of increasing total energy therefore puts every high-energy chiral projection arbitrarily close to the quarter lattice. A compact interval between quarter-lattice points is eventually empty. Local finiteness leaves only finitely many earlier states there, contradicting the previously proved positive target chiral-density theorem.

Uniformity over the whole high-energy node set matters. Convergence along each of infinitely many separate sequences without a common tail bound would not imply this shell conclusion. The source states the required uniform version. Arbitrary angular selections from such shells do not repair the missing chiral intervals.

The tensor theorem does not assume the target's positivity, integrality, or integer-spin condition to obtain its contradiction, but it does assume the particular atomic affine factors and the factorwise absolute norm. Absolute thermal convergence of a final correlated two-variable spectrum does not automatically imply that norm for a proposed factorization. The source leaves this distinction explicit and does not classify the non-absolutely rearrangeable case.

## Perturbation source check

The stated moving-node inputs were checked directly in [Ramos–Sousa, Theorem 1.4](https://arxiv.org/html/2005.10337), [Cassese–Ramos, Theorems 1.2 and 1.4](https://arxiv.org/html/2503.15733v1), and [Ramos–Stoller, Theorem 2 and Remark 1.1](https://arxiv.org/html/2103.12015). They support the described perturbative interpolation or uniqueness results. They do not prescribe integer atomic masses, positivity, or imaginary-source series convergence merely from entire continuation of individual basis functions. No broader literature claim was needed for this audit.

No numerical replay, canonical edit, or commit was performed.
