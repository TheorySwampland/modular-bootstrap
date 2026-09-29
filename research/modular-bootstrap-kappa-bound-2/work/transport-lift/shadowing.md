# Nonlinear transport shadowing

## Result and scope

There is a nonlinear functional setting compatible with arbitrary real energies, integer multiplicities, and one thermal cap: represent each unit atom by \(q=e^{-2\pi sE}\), with \(0<s<1\). The [transport geometry](geometry.md) makes the cap an \(\ell^1\) norm and supplies a uniform \(C^{1,\alpha}\) estimate for full local crossing. The power-series lattice from the previous band construction is not required.

The theorem below gives an all-stage sufficient condition using finite, explicitly checkable corrections. Finite right-inverse norms may diverge. What must remain small is the actual predicted correction compared with its nonlinear stability threshold, and the sum of its thermal transport costs. These conditions are not yet proved for the saved finite candidates or for every rounding residual. Accordingly this is a conditional construction theorem, not a new existence range.

## State and local estimate

Fix \(a,b>0\). Choose a countable collection of labels with integer spins \(J_i\), and put

\[
Q_i=e^{-2\pi s\max(b,|J_i|)},\qquad
\mathcal Q=\{q\in\ell^1:0\le q_i\le Q_i\}.
\tag{1}
\]

A positive coordinate represents one primary at \(E_i=-\log(q_i)/(2\pi s)\); a zero coordinate is an empty slot. Repeated positive coordinates at the same spin combine into positive integer multiplicity. Fix one label \(i_0\) with \(|J_{i_0}|\le b\) and hold \(q_{i_0}=e^{-2\pi sb}\), so the exact gap is retained. Every finite energy interval contains only finitely many unit atoms, since their \(q_i\)'s have a positive lower bound and \(\sum_iq_i<\infty\).

Use a compact complex neighborhood \(K\) of a physical rectangle near \(i\), with holomorphic S coordinates

\[
(x',y')=\left(-{x\over x^2+y^2},{y\over x^2+y^2}\right).
\]

Assume the square-root branches are fixed and

\[
\sigma=\inf_K\min\{\operatorname{Re}y-|\operatorname{Im}x|,
\operatorname{Re}y'-|\operatorname{Im}x'|\}>s.
\]

Choose \(0<\alpha\le1\) with \((1+\alpha)s\le\sigma\), and set

\[
\begin{aligned}
H_K={e^{-2\pi[\sigma-(1+\alpha)s]b}\over\alpha}
\sup_K\Big[
|\sqrt y|\left|{y\over s}\left({y\over s}-1\right)\right|
{}+|\sqrt{y'}|\left|{y'\over s}\left({y'\over s}-1\right)\right|
\Big].
\end{aligned}
\tag{2}
\]

The complete crossing map \(\mathcal R(q)=R_{a,\mu(q)}|_K\), including the fixed vacuum, obeys on every feasible segment

\[
\begin{aligned}
\|D\mathcal R(q)-D\mathcal R(r)\|_{\ell^1\to C(K)}
&\le H_K\|q-r\|_1^\alpha,\\
\|\mathcal R(r)-\mathcal R(q)-D\mathcal R(q)(r-q)\|_{C(K)}
&\le{H_K\over1+\alpha}\|q-r\|_1^{1+\alpha}.
\end{aligned}
\tag{3}
\]

The derivative at an empty coordinate is zero. These estimates follow by differentiating \(q^{y/s}\), using purity to control the spin factor, and integrating the second derivative along a feasible positive segment. They remain valid at zero by continuity and have constants independent of the number of atoms and their multiplicities. The full proof and the equivalent weighted cumulative-discrepancy metric are in the geometry note.

Labels need not stay sorted during a correction. Sorting within each spin afterwards only relabels the same spectrum; optimal sorted matching realizes the intrinsic transport distance. Thus the convex coordinate box is suitable for the local argument even when the intrinsic state space is described using sorted atoms.

## One certified step

Let \(F:\mathcal Q\to\mathbb R^m\) record finitely many real or imaginary crossing evaluations inside the physical rectangle, with the output maximum norm. Its derivative inherits the constant \(H_K\) in (3).

At a finite-support state \(p\), choose a finite-rank linear map

\[
B:\mathbb R^m\longrightarrow\ell^1,\qquad
DF(p)B=I_{\mathbb R^m},
\tag{4}
\]

supported on finitely many adjustable labels and zero at the gap pin. Both the matrix identity and the norm \(M_B=\|B\|_{\ell^\infty\to\ell^1}\) are finite-dimensional quantities. Define the actual predictor and its length by

\[
v_0=-BF(p),\qquad r_0=\|v_0\|_1.
\tag{5}
\]

Assume the closed ball

\[
p+\{v\in\operatorname{range}B:\|v\|_1\le2r_0\}
\tag{6}
\]

lies in the physical box (1), retains the pin, and satisfies

\[
\boxed{M_BH_K(2r_0)^\alpha\le\tfrac12.}
\tag{7}
\]

Then there is an exact root \(q^+\) of these \(m\) equations in that ball, with

\[
\|q^+-p\|_1\le2r_0.
\tag{8}
\]

To prove this, on the displacement ball define

\[
T(v)=v-BF(p+v).
\]

Its range stays in \(\operatorname{range}B\). Since \(BDF(p)\) is the identity on that range, (3) and (7) give contraction constant at most \(1/2\). Also \(\|T(0)\|_1=r_0\), so the ball of radius \(2r_0\) maps into itself. Its fixed point has \(BF(p+v)=0\); equation (4) makes \(B\) injective, hence \(F(p+v)=0\). The case \(r_0=0\) already has \(F(p)=0\).

Feasibility of (6) is a finite check. A conservative sufficient check is \(2r_0\le\min_i\{p_i,Q_i-p_i\}\) over adjustable coordinates. A sharper check uses the coordinate maxima on the unit \(\ell^1\) ball of \(\operatorname{range}B\). The gap coordinate is frozen. Empty coordinates cannot belong to a symmetric feasible motion ball; a new reservoir must be prepared with positive coordinates before applying the lemma, and its preparation has a thermal cost.

The bound (7) permits a poorly conditioned matrix when the actual vector \(BF(p)\) is correspondingly small. Replacing \(r_0\) everywhere by the upper bound \(M_B\|F(p)\|_\infty\) can lose precisely the residual-specific cancellation being sought.

## All-stage theorem

Choose a fixed dense sequence of physical points in the rectangle, and increasing finite equation lists whose union enforces both real and imaginary crossing at every point of that sequence. Omit exact redundant equations if necessary when forming a right inverse.

Start from a finite integer state \(q^{(0)}\) with the exact gap pin. At stage \(n\), prepare a finite integer state \(p_n\) and a finite correction matrix \(B_n\) satisfying (4) for the stage's whole equation list. Let

\[
\beta_n=\|p_n-q^{(n-1)}\|_1,\qquad
r_n=\|B_nF_n(p_n)\|_1.
\]

Preparation may add new integer atoms in previously empty slots, split a multiplicity into independently movable unit atoms, or move old atoms. All such changes must be included in \(\beta_n\), with pure support and the same gap pin.

Suppose the feasible-ball condition (6) and nonlinear condition (7) hold at every stage, and

\[
\boxed{\sum_{n\ge1}(\beta_n+2r_n)<\infty.}
\tag{9}
\]

Then an exact target spectrum in \(\mathcal U_{12a+1}\) with shifted gap \(b\) exists.

Indeed, the one-step lemma supplies a finite integer root \(q^{(n)}\) of all stage-\(n\) equations and

\[
\|q^{(n)}-q^{(n-1)}\|_1\le\beta_n+2r_n.
\]

The sequence is Cauchy in the complete transport state space, has a uniform cap

\[
P_{\mu_n}(s)=\|q^{(n)}\|_1
\le\|q^{(0)}\|_1+\sum_n(\beta_n+2r_n),
\tag{10}
\]

and converges to an integer locally finite pure measure with the exact pin. The local crossing map is continuous in this metric, so every fixed sampled equation vanishes in the limit. Analyticity makes crossing vanish on the patch. The [one-cap local criterion](../uniform-crossing-control/local-criterion.md) then gives thermal convergence at every positive temperature and full modularity of the limit.

Neither the number of atoms nor the norms \(\|B_n\|\) need be bounded. There is no fixed lattice of energy values. The geometry permits arbitrarily large energy travel by sufficiently high-energy atoms, at a small cost in (9). This freedom is necessary if a prepared one-cap reservoir has divergent hotter thermal sums.

## What is still missing

Equations (4), (6), and (7) are concrete finite validation tasks; equation (9) is the genuine infinite construction premise. A finite successful Newton step proves none of the remaining stages. A useful implementation would need analytic bounds on the stage data that imply (7) and summability in (9), with the same \(a\), cap, and pin throughout.

Actual rounding errors have the cumulative-flux structure and central-moment bounds derived in the [rounding note](../analytic-integerization/rounding.md). They can be used to estimate \(BF(p)\) more accurately than an unrestricted inverse norm does. No current result shows that they meet (7) at every stage or that the required reservoir preparations have summable cost.

The theorem gives a stable nonlinear framework and a quantified bridge from validated finite corrections to an exact limit. It does not assume that positivity of a real seed supplies those corrections, does not replace the all-real-\(a\) quantifier, and does not improve the current κ interval.
