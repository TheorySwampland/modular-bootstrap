# Independent review of the clustered crossing criterion

The [rational uniqueness sequence](uniqueness-sequence.md) and its fixed-parameter integer-spectrum equivalence pass independent review. The proof provides an exact limiting criterion at each fixed \(a,b>0\). It does not construct the finite witnesses or allow the lower central-charge threshold to grow with approximation depth.

## Uniqueness sequence

For rational \(\epsilon>0\), the coordinates

\[
x_n=\epsilon/n,\qquad u_n=\epsilon2^{-n^2}
\]

are rational and satisfy \(u_n=o(x_n^m)\) for every fixed nonnegative integer \(m\). For any nonzero complex-valued real-analytic germ, grouping its Taylor series by powers of \(u\) gives a least nonzero coefficient function \(f_j(x)\). Its first nonzero Taylor term is \(cx^m\), with \(c\ne0\), and the remaining function after division by \(u^j\) is

\[
cx^m+O(x^{m+1})+uG(x,u),
\]

where \(G\) is bounded near the origin. The flatness estimate makes the last term smaller than \(x_n^m\). Hence the germ is nonzero at every sufficiently late node. Any infinite zero subsequence therefore determines the zero germ.

This argument works directly for complex coefficients; no reality or parity hypothesis is needed. The displayed smooth graph passes through all nodes, is regular, and is flat but nonanalytic at its accumulation point. Thus there is no conflict with the signed obstruction for finitely many ordinary analytic crossing curves.

## Cap and coordinate

For every \(b>0\), a sufficiently large \(t>1\) makes

\[
q_b(t)=t e^{-2\pi(t-t^{-1})b}<1.
\]

The vacuum function \(V_a(iy)\) is strictly increasing for \(a>0\), so the canonical cap

\[
M=\frac{\sqrt t\,[V_a(it)-V_a(i/t)]}{1-q_b(t)}
\]

is finite and positive. Its normalization is correct: exact thermal crossing gives

\[
P(1/t)=tP(t)+\sqrt t\,[V_a(it)-V_a(i/t)],
\qquad
tP(t)\le q_b(t)P(1/t).
\]

Therefore every exact target spectrum satisfies the cap.

Writing \(s=1/t<1\), one can choose rational \(\epsilon>0\) with \((1+\epsilon+\epsilon^2)^{-1}>s\). At every node,

\[
\operatorname{Im}(-1/z_n)
=\frac1{1+u_n+x_n^2/(1+u_n)}
\ge\frac1{1+\epsilon+\epsilon^2}>s.
\]

Both heights are therefore strictly above the cap temperature. This supplies a common positive convergence margin for all samples and a complex neighborhood of their accumulation point.

## Integer limit and propagation

Necessity follows by truncating an exact spectrum at a sufficiently large finite energy for each finite stage. The cap decreases under truncation, the exact first level survives, and all finitely many residual errors can be made smaller than \(1/N\). No prescribed truncation rate is needed.

For sufficiency, the cap bounds the number of unit atoms in every bounded energy interval. Only finitely many spins occur there. Diagonal vague compactness therefore preserves a locally finite integer counting measure: collisions add integer multiplicities and bounded local counts exclude a diffuse limit.

The exact gap requires a separate step, which the manuscript includes. There are only finitely many possible spins at energy \(b\). Pass to a constant-spin subsequence and remove one unit atom at that fixed point before extracting the remainder. Reattaching it preserves an atom at \(b\), while the closed support condition \(E\ge b\) excludes lower energies. The first level need not be scalar or have total multiplicity one.

The uniform estimate

\[
\int_{E>L}e^{-2\pi uE}\,d\mu_N
\le M e^{-2\pi(u-s)L},\qquad u>s,
\]

justifies convergence of all relevant transforms and residuals. Purity controls the independent chiral parameters \(y\pm ix\): on a sufficiently small complex neighborhood their real parts and those of their inverses remain above \(s\). This gives local holomorphic convergence and hence real analyticity of the limiting residual.

Every fixed node has zero limiting residual, so the flat-sequence lemma gives a zero residual near \(i\). The lens is the intersection of an open half-plane and an open disk; it is convex, connected, and contains \(i\). Real-analytic continuation therefore gives the thermal S identity throughout \(s<u<1/s\).

At this stage the limiting spectrum is known to converge only above \(s\). The separate positive Laplace continuation argument is necessary and valid. If its convergence abscissa were \(\sigma>0\), the thermal S identity would extend the transform analytically through \(\sigma\). Taylor expansion from \(u_0>\sigma\), with nonnegative alternating derivatives, and monotone convergence would then prove convergence of the defining positive Laplace integral below \(\sigma\). This contradiction gives convergence at every positive temperature. The argument relies on positivity and must not be applied to a merely analytically continued signed transform.

The residual is then real analytic on all of the upper half-plane and vanishes on an open set, so it vanishes globally. Integer spin gives T invariance. The pure support, exact gap, integer multiplicities, local finiteness, and fixed vacuum have already survived extraction. This yields the actual target spectrum, including all-temperature convergence.

## Scope and precision

The theorem's order of quantifiers is correct:

\[
\text{fix }a,b,s,M,\epsilon
\quad\text{first, and then solve every finite stage }N.
\]

For \(b=\kappa a\), finite constructions whose threshold \(a_0(N,\kappa)\) grows with \(N\) do not meet this condition. Neither one successful finite stage nor an arbitrarily large but finite collection of samples proves existence. The same fixed finite cap is essential.

Arbitrary strictly positive stage tolerances tending to zero at each fixed node preserve the equivalence: truncation proves necessity, and pointwise decay proves sufficiency. Allowing zero tolerances retains the sufficient implication, but necessity no longer follows from truncation alone.

The conditioning example is appropriately a statement about general analytic germs, not physical residuals. The final manuscript takes \(r>\epsilon\), so every sampled node lies inside its bounded bidisk. High transverse powers still have extremely small sampled values. The uniqueness proof does not supply a numerical stopping rule or a uniform reconstruction modulus.
