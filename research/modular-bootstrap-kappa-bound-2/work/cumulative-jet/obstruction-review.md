# Independent finite spin review

## Status

The [finite spin obstruction](obstruction.md) passes independent mathematical review. The review read the full assembled proof, [ENTRY.md](../../ENTRY.md), the regular integer construction in the [finite-jet theorem](../universal-obstruction/finite-jet-barrier.md), and the [inherited-source review](../inherited-jet/review.md). It verifies the finite derivative ceiling, the positive first step, and the consequent finite horizon for one fixed source. It does not certify an all-stage construction or a value of \(\kappa_*\).

## Crossing and cap

Purity gives \(X,Y\ge0\). The bounded-spin assumption then bounds the primary transform at independent chiral temperatures by \(|P_\mu(t,1)|\le e^{\pi J_*}P_\mu(1/2)\le e^{\pi J_*}M\) throughout \(\operatorname{Re}t\ge0\). This uses only the cap at \(s=1/3\); all-temperature convergence is unnecessary for the ceiling. The cap also gives local normal convergence sufficient to complexify the physical crossing derivatives.

The curve \(x=iz/(1-z)\), \(y=1/(1-z)\) satisfies \(y-ix=(1+z)/(1-z)\), \(y+ix=1\), and \(x^2+y^2=(1+z)/(1-z)\). Substitution into the actual reduced crossing residual gives exactly the two square-root factors in \(G_\mu\). Therefore the prescribed full mixed jet implies its order-\(D+1\) zero. This implication uses the full physical jet, rather than only thermal derivatives.

Both Cayley arguments have positive real part bounded by \((1+R)/(1-R)\) on the closed radius-\(R\) disc. The displayed bound \(A_R\) follows from the primary cap and \(|v_a(t)|\le2e^{\pi a\operatorname{Re}t}\). All square-root branches are analytic and normalized consistently at zero.

## Derivative ceiling

The integer \(N\) in the manuscript satisfies \(c_0v_1e^{\pi aN}\ge2L\). Positivity of the dual primary transform and the upper bound in the original channel give
\[
-\sqrt{1-r}\,G_\mu(-r)\ge2L-L/\sqrt N\ge L.
\]
Thus the stronger discrepancy \(\delta=L\), rather than a unit discrepancy, is justified. Applying the maximum modulus principle to the removable analytic quotient \(G_\mu(z)/z^{D+1}\) needs no geometric-series denominator. With \(R=N/(N+1)\), it gives exactly
\[
1\le K_N(1-1/N)^{D+1}.
\]
The estimates \(L\ge v_1e^{\pi a}\), \(L\ge B\), and \(\log(N/(N-1))\ge1/N\) prove the stated simpler ceiling \(Q_N\le2\pi aN^2+N\log(6\sqrt2)\). Every constant and direction of inequality is correct.

The asymptotic \(N=J_*/a+O_{a,M}(1)\) requires \(M>0\), as now stated; the actual source has positive cap because of its gap atom. It gives the claimed quadratic bound on derivative depth in terms of maximal spin. The cutoff corollary for an eventually linear schedule applies at stages where \(D_n\ge\nu H_n\) holds. It need not constrain earlier stages of that schedule.

## Positive source

The finite-jet construction supplies ten independent energy directions for the ten raw primary moments through total degree three. Its Jacobian remains invertible after the exponentially small energy correction following multiplicity rounding: the inverse and second-derivative bounds in that proof justify this persistence. At one fixed sufficiently large real \(a\), the added endpoint atom and constant tail have a primary-moment vector tending to zero as \(H_0\to\infty\). The local inverse theorem therefore applies at the actual integer solution. Its small energy shifts retain integer spins and multiplicities, strict bulk purity and gap margins, and the untouched exact gap atom.

The resulting source is fixed after selecting one \(H_0\). Its tail has finite thermal mass, its spin set is finite, and its full vacuum-crossing jet through order three vanishes. No full modularity premise is used or asserted.

At the first floor step, the cap-corrected endpoint vector is \((1,1,1,1,2/3)\), whose squared norm is \(40/9\). A projection with \(I\le W_3\le2I\) contracts the weighted norm, so its Euclidean output norm is at most \(\sqrt2\) times the input norm. Combining this with the five-mode Laguerre bound gives \(\|\eta'\|_\infty\le40\lambda/3\). The chosen reserve \(\rho=80\alpha\lambda/3\) leaves post-step density at least \(\rho/2\). Crossing and cap preservation follow from the defining projection rows. Thus the first move is admissible and yields the stated integer prefix.

## Policy scope

Any positive continuation obeying the same cap and confined to the initial spin labels remains subject to the same finite \(Q_N\), including a continuation that corrects every inherited residual. For the specified schedule \(H_n=H_0+n\), \(D_n=3+n\), the inequality \(n+4\le Q_N\) is a finite horizon for this single fixed source. No repeated relocation estimate or unsupported accumulation of conditioning losses is needed.

The obstruction already holds for positive real measures, so allowing atomic corrections, continuous corrections, arbitrary energy motion, or different coefficient weights does not evade it. Allowing new spin labels does evade this argument. The distinction between restriction and relocation, and the possibility that rounding transfers old output into the prefix, remain necessary qualifications for any stronger claim about unrestricted cumulative policies.
