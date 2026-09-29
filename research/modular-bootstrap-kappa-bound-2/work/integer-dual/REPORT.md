# Finite disjunctive crossing certificate

## Result and scope

At fixed positive a,b, the integer modular problem has a complete finite certificate system combining a bounded integer prefix with finitely many ordinary linear tail functionals. Each functional may exclude only some prefixes; a finite collection excludes every possible prefix when no exact target exists. This differs from a single linear functional, which only sees the positive real relaxation. The tail remains continuous in energy and unbounded in spin; its support function has an explicit certified approximation.

The [finite grid criterion](../finite-grid.md) already establishes semidecidability of nonexistence. The result here provides a different certificate representation that keeps the tail convex and exploits integrality only in the finite prefix. It supplies no efficient search algorithm and no new exclusion for the actual Virasoro vacuum. A worked two-temperature example below demonstrates a strict integrality obstruction using the actual crossing kernels but an auxiliary fractional atomic source.

The proof uses the [one-cap local criterion](../uniform-crossing-control/local-criterion.md) and the [prefix reduction](../transport-lift/prefix-reduction.md). The complementary [fixed-prefix criterion](../prefix-duality/criterion.md) develops boundary membership and quantitative reserve stability. The [independent review](review.md) checks the complete finite-menu argument and reproduces the example's certificate. All exact-gap and full angular crossing conditions remain those of [the problem](../../input/problem.md).

## Compact prefix relaxation

Fix a,b>0 and 0<s<1. Choose a compact physical patch K whose interior contains an open set U, with both modular heights strictly above s. Let z₁,z₂,… be dense in U. Write

\[
X_b=\{(E,J): E\ge\max(b,|J|),\ J\in\mathbb Z\},\qquad
P_\mu(s)=\int e^{-2\pi sE}\,d\mu.
\]

Choose a finite cap M valid for every exact target at these parameters, for example a certified larger bound than the canonical cap in the local criterion. Alternatively, retain M as a prescribed cap and interpret every equivalence below as capped existence. If M is smaller than the weight of a unit gap atom, nonexistence is immediate.

For H>b, let \(\mathcal A_H\) be the positive measures on \(X_b\) satisfying:

* \(P_\mu(s)\le M\).
* Some allowed spin at E=b carries at least one unit atom.
* The restriction to E<H is an integer counting measure.

The real tail includes E=H. This closed boundary convention is deliberate. A strict real tail E>H can approach a fractional atom at H and need not give a closed finite-stage class.

**Compactness.** The classes \(\mathcal A_H\) are compact in the vague topology. The cap bounds mass on every compact energy interval. A diagonal extraction therefore gives a positive locally finite limit, and lower semicontinuity retains the cap. Integer counting measures with bounded local mass have integer limits on the open set E<H. The gap pin survives after choosing a constant spin subsequence from its finite set of possible spins and subtracting that atom before extraction. These facts also prove closure. The usual energy exhaustion metrizes this topology on the capped class.

Every sampled crossing functional is continuous on this compact class: if \(\sigma>s\) bounds the two heights from below, its tail above L is uniformly at most

\[
M(\sqrt y+\sqrt{y'})e^{-2\pi(\sigma-s)L}.
\tag{1}
\]

Thus vague convergence on a finite energy range suffices after controlling the displayed tail. No temperature observation with a modular height equal to s is covered by this continuity claim.

Choose Hₙ increasing to infinity. The sets

\[
\mathcal B_n=\{\mu\in\mathcal A_{H_n}:R_{a,\mu}(z_j)=0\quad(j\le n)\}
\tag{2}
\]

are nested compact subsets of \(\mathcal A_{H_1}\). If every \(\mathcal B_n\) is nonempty, their intersection contains a measure integer on every finite energy range, with the pin and cap retained. Its crossing vanishes on the dense patch. The local criterion supplies all-temperature convergence and full modularity, so it is an exact target. Conversely, an exact target belongs to every set.

Consequently, **if no exact target exists, some finite H and finite sample list already have no feasible integer prefix with a positive real tail**, even allowing fractional mass at E=H. This argument has exact sample equations; compactness supplies a positive separation margin at the infeasible stage.

## Compact prefix parameter

Fix such H and n, and use the 2n-dimensional real vector

\[
f(E,J)=\bigl(\operatorname{Re}k_{z_1},\operatorname{Im}k_{z_1},\ldots,
\operatorname{Re}k_{z_n},\operatorname{Im}k_{z_n}\bigr)(E,J),
\]

where \(k_z=g_z-g_{Sz}\) is the primary crossing kernel. Let v be the corresponding vacuum residual vector. A possible integer prefix has the form

\[
I=\delta_{(b,J_0)}+\sum_{\ell=1}^{N-1}\delta_{(E_\ell,J_\ell)},
\quad b\le E_\ell\le H,\quad |J_\ell|\le E_\ell,
\quad P_I(s)\le M.
\tag{3}
\]

Repeated unit atoms encode arbitrary integer multiplicities. The total N is bounded by \(\lfloor Me^{2\pi sH}\rfloor\), and only finitely many spins occur. For each N and spin tuple, the allowed energies form a closed subset of a compact box. The union \(\mathcal P_H\) of these finitely many parameter spaces is therefore compact. Permutation duplicates cause no problem.

Allowing prefix atoms at H and a real tail also at H gives nonunique representations, but precisely the same measure class \(\mathcal A_H\). Given a measure in that class, take its integer restriction to E<H as I. Conversely any representation (3) plus a positive tail at E≥H is integer below H.

Set

\[
r(I)=v+\int f\,dI,\qquad B(I)=M-P_I(s)\ge0.
\tag{4}
\]

Both are continuous in each prefix parameter space.

## Exact tail dual

On the tail domain \(Y_H=X_b\cap\{E\ge H\}\), define the weighted feature

\[
w(E,J)=e^{2\pi sE}f(E,J).
\]

Because all sample heights and their S images are strictly above s, w tends to zero uniformly in J as E tends to infinity. Extend w continuously by zero to the one-point compactification of \(Y_H\). Hence

\[
C_H=\operatorname{conv}(\{0\}\cup w(Y_H))
\tag{5}
\]

is a compact convex set in \(\mathbb R^{2n}\). Its points are actual finite convex combinations; finite-dimensional compactness and the usual affine-dependence reduction give this assertion.

The possible tail crossing vectors with cap at most B are exactly \(BC_H\). Indeed, weighting a tail measure by \(e^{-2\pi sE}\), and assigning unused cap to the zero point, makes a probability measure on the compactified domain. Conversely, a finite convex combination gives a positive finite real tail, with the zero coefficient interpreted as unused cap. The case B=0 gives only the zero tail. Infinity therefore produces no missing spectral atom in this cap-inequality formulation.

For \(\lambda\in\mathbb R^{2n}\), define

\[
h_H(\lambda)=\max\{0,\sup_{Y_H}\lambda\cdot w(E,J)\},
\qquad
\Phi_\lambda(I)=\lambda\cdot r(I)+B(I)h_H(\lambda).
\tag{6}
\]

A fixed prefix admits a tail cancelling all n samples if and only if

\[
\Phi_\lambda(I)\ge0\qquad\text{for every }\lambda.
\tag{7}
\]

Necessity is the support-function inequality for \(-r(I)\in B(I)C_H\). If membership fails, strict finite-dimensional separation gives a λ with \(\Phi_\lambda(I)<0\). This includes B=0.

## Finite functional menu

Suppose the finite stage is infeasible for every prefix. Each prefix then has a strict separator. For fixed λ, \(\Phi_\lambda\) is continuous in I, so its negativity persists on a neighborhood. Compactness of \(\mathcal P_H\) supplies finitely many functionals \(\lambda_1,\ldots,\lambda_L\) and a common margin δ>0 such that

\[
\boxed{\quad
\forall I\in\mathcal P_H,\qquad
\min_{1\le\ell\le L}\Phi_{\lambda_\ell}(I)\le-\delta.
\quad}
\tag{8}
\]

Conversely (8) excludes every positive real tail for every integer prefix, hence excludes an exact target. Together with (2), this proves completeness of finite disjunctive certificates for the integer problem under a universal cap.

A single λ need not work for all prefixes. Equation (8) preserves the alternatives in the integer prefix rather than convexifying them. The completeness proof needs no claim that the capped integer set and capped real set have the same convex hull; that equality can fail when a cap cuts between integer counts.

The λ vectors may be chosen rational. For any fixed prefix, separation is strict and \(h_H\) is continuous in λ because \(C_H\) is bounded. Rational approximation therefore retains a strict separator; choose these before extracting the finite cover. Afterward choose rational upper bounds \(q_\ell\ge h_H(\lambda_\ell)\) sufficiently close that

\[
\forall I\in\mathcal P_H,\qquad
\min_\ell\left[\lambda_\ell\cdot r(I)+B(I)q_\ell\right]<0.
\tag{9}
\]

The increase is at most \(M(q_\ell-h_H(\lambda_\ell))\), so a common finite margin makes this possible. The q values are conservative upper bounds, not sampled guesses for the continuum supremum.

## Certified continuum support

Write \(\gamma_j=\lambda_{j,\mathrm{Re}}-i\lambda_{j,\mathrm{Im}}\), \(z_j=x_j+iy_j\), and \(Sz_j=x'_j+iy'_j\). For E≥L, uniformly in allowed spin,

\[
|\lambda\cdot w(E,J)|\le
U_\lambda(L):=\sum_j|\gamma_j|
\left[\sqrt{y_j}e^{-2\pi(y_j-s)L}
+\sqrt{y'_j}e^{-2\pi(y'_j-s)L}\right].
\tag{10}
\]

On E≥H a derivative bound is

\[
D_\lambda(H)=2\pi\sum_j|\gamma_j|
\left[(y_j-s)\sqrt{y_j}e^{-2\pi(y_j-s)H}
+(y'_j-s)\sqrt{y'_j}e^{-2\pi(y'_j-s)H}\right].
\tag{11}
\]

On the remaining finite range H≤E≤L, only \(|J|\le\lfloor L\rfloor\) occurs. Cover each interval \([\max(H,|J|),L]\) by a mesh whose nearest node is at most η away. Certified point-value upper enclosures plus \(\eta D_\lambda(H)\), together with 0 and \(U_\lambda(L)\), give a valid upper bound for h. Lower enclosures at any finite set of nodes and 0 give a lower bound. Letting L grow, η shrink, and arithmetic precision increase approximates h to arbitrary accuracy. No finite spin cutoff is used without the uniform exterior estimate (10).

For rational a,b,s,H,M and sample coordinates, the finite menu can be checked in principle by interval subdivision of the finitely many prefix boxes. On a box, either certify \(P_I(s)>M\) everywhere and discard it, or certify negativity in (9) for some menu member. These strict open conditions cover the full compact boxes whenever (9) holds on \(P_I(s)\le M\), so sufficiently fine subdivision terminates. Rational universal cap bounds are available from the local criterion. This recovers a certificate-based semidecision procedure, without any efficiency assertion.

The strict height margin is essential. At the sample 2i and s=1/2, for example, the weighted thermal crossing feature tends to \(-1/\sqrt2\), not zero. Treating it as the unused-cap point would be incorrect. Such an anchor may instead be used to derive a cap, then omitted from the strictly local dual sample list or handled by a separate compactification analysis.

## Explicit integrality obstruction

This example uses two actual thermal crossing kernels and an auxiliary source. It is not an exclusion for the prescribed Virasoro vacuum.

For t>1, define

\[
u_t(E)=-k_{it}(E,J)
=t^{-1/2}e^{-2\pi E/t}-t^{1/2}e^{-2\pi tE}.
\tag{12}
\]

The expression is independent of spin. Take E≥1, H=21/20, and ε=1/10000. There is no positive measure μ, integer below H and real above or at H, satisfying both

\[
\left|\int u_t(E)\,d\mu-\frac32u_t(1)\right|\le\varepsilon,
\qquad t=2,4.
\tag{13}
\]

The displayed integrals must be finite. Purity and arbitrary allowed integer spins may be imposed without changing the proof. A fixed unit atom at (1,0) may also be required. By contrast, the positive real measure \(\tfrac32\delta_{(1,0)}\) satisfies (13) exactly. Therefore no ordinary linear separator valid on the positive real cone can exclude this source.

To prove the integer obstruction, first note

\[
u_2(E)=2^{-1/2}e^{-\pi E}(1-2e^{-3\pi E}),
\quad
u_4(E)=\tfrac12e^{-\pi E/2}(1-4e^{-15\pi E/2}).
\]

Here the symbols \(u_2,u_4\) denote the functions in (12). For E≥1, put z=exp(−3πE), w=exp(−15πE/2). Since z<1/16, these functions are positive, u₂ is strictly decreasing, and \(r(E)=u_4(E)/u_2(E)\) is strictly increasing. Explicitly,

\[
\frac{u_2'}{\pi u_2}=-1+\frac{6z}{1-2z}<0,
\qquad
\frac{r'}{\pi r}=\frac12+\frac{30w}{1-4w}-\frac{6z}{1-2z}>\frac1{14}>0.
\tag{14}
\]

Let N be the integer number of atoms in [1,H), counted with multiplicity. Write \(U=u_2(1)\), \(r_0=r(1)\), and \(d=r(H)-r_0>0\). There are two exhaustive cases.

* If N≥2, positivity and monotonicity give \(\int u_2\,d\mu\ge2u_2(H)\). The certified margin

    \[
    2u_2(H)-\frac32U-\varepsilon>0.0062968296
    \tag{15}
    \]

    contradicts the first equation in (13).

* If N≤1, the prefix contributes at most U to \(\int u_2\,d\mu\), so the tail contributes at least \(U/2-\varepsilon\). The nonnegative function \(\psi=u_4-r_0u_2\) obeys \(\psi\ge d u_2\) on E≥H. Hence

    \[
    \int\psi\,d\mu\ge d(U/2-\varepsilon).
    \]

    But (13) bounds the same integral above by \(\varepsilon(1+r_0)\). The certified margin

    \[
    d(U/2-\varepsilon)-\varepsilon(1+r_0)>0.0037748825
    \tag{16}
    \]

    is again a contradiction.

Thus even permitting a positive real tail cannot fix these data after the low-energy prefix is required to be integer. No thermal cap is needed for this example. The proof controls all energies, all spin sectors, and both infinite and finite tails; its only use of integrality is the alternative N≤1 or N≥2.

The [verifier](certify.py) checks the monotonicity parameter and both strict margins using 256-bit Arb arithmetic. The [certificate](certificate.json) records the exact rational parameters, source hash, and interval values. Replay from the repository root with:

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/integer-dual/certify.py
```

## Research use

A computational search may first choose an integer prefix, optimize its real tail, and extract a separating functional when completion fails. Such functionals can be reused on neighboring prefixes with certified margins. The global integer exclusion requires covering all allowed prefixes; failure of a selected prefix or energy grid is insufficient. The example shows that this can involve an essential integer count disjunction even with only thermal observations.

For the actual problem, no complete functional menu excluding a new (a,b) pair is supplied here. Nor is any all-stage prefix family constructed. The result identifies a complete alternative to a single linear bootstrap bound while retaining the exact quantifiers needed for κ.
