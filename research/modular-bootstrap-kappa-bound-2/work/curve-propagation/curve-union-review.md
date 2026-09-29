# Independent review of finite curve obstruction

The construction in [curve-union.md](curve-union.md) passes independent review. Lacia checked the full argument against the original [circle inverse](../angular-curve/curve-rigidity.md), including its Bessel-integral derivation. The result is a signed ordinary-measure counterexample, with a nonzero continuous component. It is not an actual-vacuum positive integer-spectrum counterexample.

The scalar endpoint coefficients and the continuous density in the circle measure agree with the original inverse. Near the lower endpoint the density is strictly negative, since \(J_1(r)/r\to1/2\). Its purity defect is one, including the two nonzero-spin atoms.

The convolution construction multiplies the stated transforms. Repeating the line and circle factors gives exactly the requested finite normal vanishing order for both \(F\) and \(F\circ S\). Analytic divisibility by the normal coordinate is valid locally along each smooth curve. Tangential differentiation preserves those zero identities. The energy shift by \(b+N\) gives \(E\ge|J|+b\), and the lowest-energy scalar atom arises uniquely from all lower scalar endpoints and all unshifted line atoms; its displayed coefficient is correct and nonzero.

The continuous component cannot cancel: at spin \(N-1\), precisely one circle factor has spin zero and the others have spin one. Near its lowest continuous energy, all scalar densities have the same negative sign and all common atomic factors have the same nonzero sign. Positive shifts from a line factor are excluded by taking a sufficiently small interval. This also covers \(N=1\). A nonzero measure of either one sign could not have zero thermal trace, so the constructed measure necessarily has both signs.

The hot-axis leading term is \(C y^{N+1/2}\) with the stated nonzero \(C\). The inverted-temperature trace is bounded by the positive-gap exponential. Their mismatch proves failure of full S invariance without numerical evidence.

For a rational-cusp circle, the factor

\[
D_{q,h}(x,y)=B_{1/(qh)}(qx,qy)
\]

has exactly the claimed zero set, because \(q(p/q)=p\) is integral. Scaling both spectral coordinates by \(q\) gives purity defect \(q\), and modular images of horizontal lines have the displayed rational tangency point and circle diameter parameter. Taking the finite family together with its S images ensures both sides of crossing vanish on every selected curve. At least one circle factor is present for a nonempty family; otherwise the S image of a horizontal member would be missing. Its thermal linear term has the correct coefficient \(-2\pi^2q^2h\). Thus the same nonmodularity proof applies to finite modular-image families and their prescribed finite normal orders.

The proof retains exact T periodicity and the group cocycle because it uses an actual globally defined function. Its scope is correctly limited: it rules out propagation based on those analytic and group properties alone in the signed continuous class. It does not rule out positivity or atomic rigidity, does not apply to every possible analytic curve family, and does not conflict with the [atomic circle theorem](atomic-curve.md) or the [nonanalytic sequence criterion](uniqueness-sequence.md).
