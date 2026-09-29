# Finite spin obstruction for a cumulative jet policy

## Status

Derived on 2026-09-29 and passed full proof review by the lead and an independent reviewer; see the [independent review](obstruction-review.md). Separate derivation checks also passed for the complexified crossing identity, the thermal bound, and the finite derivative ceiling.

The specified same-spin Laguerre policy has an actual source on which no positive, uniformly capped iteration can reach arbitrarily high full crossing depth. The obstruction persists if every inherited residual is included and if the coefficient projection is weighted. It follows from preservation of the initial finite spin set, with an explicit finite derivative ceiling.

This is a failure of a policy confined to its existing spin sectors. Introducing fresh spin sectors evades the argument. The initial source below is vacuum-feasible through order three at one fixed real \(a\); it is not an exactly modular spectrum. No conclusion about \(\kappa_*\) follows.

## Finite derivative ceiling

Use the shifted energy \(E=\widehat E\) of the [problem](../../input/problem.md), and fix
\[
a>0,\qquad \lambda=2\pi,\qquad s=\frac13.
\]
Let \(\mu\) be any positive real primary measure satisfying
\[
E\ge |J|,\qquad |J|\le J_*<\infty,\qquad
P_\mu(s)=\int e^{-2\pi sE}\,d\mu\le M<\infty.
\tag{1}
\]
Integrality, discreteness, and a density assumption are unnecessary. Include the prescribed unit vacuum, and suppose every full mixed crossing derivative at \(i\) through total order \(D\) vanishes.

Define
\[
\begin{aligned}
c_0&=1-e^{-2\pi},&
v_1&=c_0e^{\pi a},&
B&=e^{\pi J_*}M,\\
L&=v_1e^{\pi a}+B,&
N&=\max\left\{2,\
\left\lceil \frac{\log(2L/(c_0v_1))}{\pi a}\right\rceil\right\}.
\end{aligned}
\tag{2}
\]
In particular, \(N\) is a finite integer and
\[
c_0v_1e^{\pi aN}\ge2L.
\tag{3}
\]
Put
\[
K_N=
\frac{2\sqrt2}{L}
\left[2v_1e^{\pi a(2N+1)}+B\right],
\qquad
Q_N=\frac{\log K_N}{\log(N/(N-1))}.
\tag{4}
\]
Then necessarily
\[
\boxed{D+1\le Q_N
\le 2\pi aN^2+N\log(6\sqrt2).}
\tag{5}
\]
Thus one fixed \(a,J_*,M\) permits only a finite full crossing depth, irrespective of the energy cutoff, the number of atoms, and the reserve density.

## Proof

Set the nonnegative shifted left and right energies to
\[
X=\frac{E+J}{2},\qquad Y=\frac{E-J}{2},
\]
and define the reduced chiral transform
\[
F_\mu(t,u)=v_a(t)v_a(u)+P_\mu(t,u),\qquad
v_a(t)=e^{\pi at}(1-e^{-2\pi t}),
\]
\[
P_\mu(t,u)=\int e^{-2\pi(tX+uY)}\,d\mu.
\tag{6}
\]
The vacuum is separate from the positive primary measure. Its left and right shifted energies are polar; they must not be included in (1).

For every \(\operatorname{Re}t\ge0\), purity gives
\[
|P_\mu(t,1)|
\le \int e^{-2\pi Y}\,d\mu
=\int e^{-\pi E+\pi J}\,d\mu
\le e^{\pi J_*}P_\mu(1/2)
\le B.
\tag{7}
\]
Dominated convergence makes \(P_\mu(t,1)\) holomorphic on \(\operatorname{Re}t>0\). In fact the cap and bounded spins give normal convergence in a larger open half-plane around every compact subset of this domain. No all-temperature hypothesis is needed.

Use the Cayley variable
\[
t(z)=\frac{1+z}{1-z},\qquad |z|<1,
\]
and the holomorphic function
\[
G_\mu(z)=
(1-z)^{-1/2}F_\mu(t(z),1)
-(1+z)^{-1/2}F_\mu(t(z)^{-1},1).
\tag{8}
\]
Both square roots are their analytic branches equal to one at zero. This is the actual full crossing residual restricted to the complex curve
\[
x(z)=\frac{iz}{1-z},\qquad
y(z)=\frac1{1-z}.
\tag{9}
\]
Indeed \(y-ix=t(z)\), \(y+ix=1\), and \(x^2+y^2=t(z)\). The reduced physical crossing residual is
\[
R_\mu(x,y)=
\sqrt y\,F_\mu(y-ix,y+ix)
-\sqrt{\frac{y}{x^2+y^2}}\,
F_\mu((y-ix)^{-1},(y+ix)^{-1}),
\]
which becomes exactly (8) on (9). Local normal convergence follows directly from (1). Consequently vanishing of all its mixed derivatives through order \(D\) implies
\[
G_\mu(z)=O(z^{D+1})\qquad(z\to0).
\tag{10}
\]
Only the finite jet has been used; exact modular invariance is not assumed.

For \(0<R<1\) and \(|z|\le R\), both Cayley arguments in (8) have positive real part at most
\[
T_R=\frac{1+R}{1-R}.
\]
Since \(|v_a(t)|\le2e^{\pi a\operatorname{Re}t}\), (7) gives
\[
|G_\mu(z)|\le
A_R:=\frac{2}{\sqrt{1-R}}
\left[2v_1e^{\pi aT_R}+B\right].
\tag{11}
\]
On the other hand, take
\[
r=\frac{N-1}{N+1},\qquad t(-r)=\frac1N.
\]
Positivity in the dual channel and (7) in the original channel imply
\[
\begin{aligned}
-\sqrt{1-r}\,G_\mu(-r)
&=F_\mu(N,1)-N^{-1/2}F_\mu(1/N,1)\\
&\ge v_1v_a(N)
-N^{-1/2}\left[v_1v_a(1/N)+B\right]\\
&\ge2L-\frac{L}{\sqrt N}
\ge L.
\end{aligned}
\tag{12}
\]
Here \(v_a(N)\ge c_0e^{\pi aN}\), \(v_a(1/N)\le e^{\pi a}\), and (3) were used. In particular,
\[
|G_\mu(-r)|\ge\frac{L}{\sqrt{1-r}}.
\tag{13}
\]

Now set \(R=N/(N+1)\), so \(r/R=(N-1)/N\) and \(T_R=2N+1\). Apply the maximum modulus principle on \(|z|\le R\) to the analytic quotient \(G_\mu(z)/z^{D+1}\). Equations (10)–(11) give
\[
|G_\mu(-r)|\le
A_R\left(\frac rR\right)^{D+1}.
\]
Together with (13), this is
\[
\boxed{1\le K_N\left(1-\frac1N\right)^{D+1}.}
\tag{14}
\]
This proves the first inequality in (5). Finally, \(L\ge v_1e^{\pi a}\), \(L\ge B\), and \(\log(N/(N-1))\ge1/N\), so
\[
K_N\le2\sqrt2\left(2e^{2\pi aN}+1\right)
\le6\sqrt2e^{2\pi aN}.
\]
The second inequality in (5) follows.

The exact infinite-order bounded-spin obstruction is also an immediate consequence of the chiral limit in the [chiral spectral report](../chiral-spectrum/REPORT.md). The argument above supplies a finite derivative witness with constants and requires only one cap.

## Actual source at fixed \(a\)

The source premise is supplied by the proved [finite-jet theorem](../universal-obstruction/finite-jet-barrier.md), including the regular integer point checked in the [inherited-source review](../inherited-jet/review.md). Fix \(0<\kappa<1\), choose one sufficiently large real \(a\) for that theorem at order three, and thereafter hold \(a\) fixed.

There is a finite integer primary measure \(\mu_*\) with exact gap \(b=\kappa a\), its fixed unit scalar gap atom, strict bulk purity and gap margins, and all full vacuum-crossing derivatives through order three equal to zero. Its proof provides ten total-energy directions with invertible Jacobian for the ten raw primary moments of total degree at most three. The Jacobian remains invertible at the exact integer solution.

Fix \(0<\alpha<1\), and put
\[
\rho=\frac{80\alpha\lambda}{3}.
\tag{15}
\]
For a sufficiently large \(H_0\) beyond the finite bulk, add the scalar measure
\[
\alpha\delta_{(H_0,0)}
+\rho\,\mathbf1_{(H_0,\infty)}(E)\,dE.
\tag{16}
\]
Its raw primary moment vector through order three is
\[
O_{a,\kappa,\alpha}\bigl((1+H_0)^3e^{-\lambda H_0}\bigr).
\]
The ordinary local inverse function theorem moves those ten existing bulk energies by this order and cancels the added vector exactly, keeping their spins and integer multiplicities fixed. For sufficiently large \(H_0\), the strict margins and untouched gap atom remain. Thus
\[
\mu^{\rm pre}=\mu_{{\rm bulk},H_0}
+\alpha\delta_{(H_0,0)}
+\rho\,\mathbf1_{(H_0,\infty)}(E)\,dE
\tag{17}
\]
is a positive, pure, actual finite-jet vacuum-feasible source with exact gap \(b\), integer prefix below the shell, and thermal convergence at every positive temperature. Choose this one \(H_0\) and then hold the source fixed. Its spin set is finite and its cap
\[
M=P_{\mu^{\rm pre}}(1/3)
\tag{18}
\]
is finite. This construction invokes a proved regular point, not an assumed positive seed with arbitrary reserve.

The first order-three projected floor step is feasible. Its shell contains only the fractional atom in (16), which cumulative floor rounding removes. The [Laguerre frame](../observation-geometry/jet-frame.md) reproduces one endpoint atom at degree three with coefficient vector
\[
c=(1,1,1,1,2/3),\qquad \|c\|_2=\frac{\sqrt{40}}3.
\tag{19}
\]
For the Euclidean projection, and also the natural weighted projection \(I\le W_3\le2I\) of the [transition theorem](../inherited-jet/transition.md), the projected coefficient vector obeys \(\|c'\|_2\le\sqrt2\,\|c\|_2\). The uniform Laguerre-function bound gives
\[
\|\eta'\|_\infty
\le2\lambda\sqrt5\,\|c'\|_2
\le\frac{40\lambda}{3}.
\tag{20}
\]
Hence the post-step tail density \(\rho+\alpha\eta'\) is at least \(\rho/2>0\). The step retains all old full crossing jets through order three and the exact thermal value (18), and gives an integer prefix through \(H_0\). It does not merely exhibit an inadmissible first move.

## Policy consequence

Consider any continuation from this post-step source with the following rules.

* Every stage keeps its primary measure positive and pure and retains the one upper cap \(M\). Exact preservation of (18) is sufficient but unnecessary.
* The stage at cutoff \(H_n\) imposes zero full vacuum-crossing jet through depth \(D_n\), where \(D_n\to\infty\).
* Floor rounding and correction act in the source's existing spin sectors. They never introduce a new spin label.

The standard same-spin shell lift and its crossing-only projection satisfy the last rule. Selecting all initially present sectors, rather than only the sectors affected by the current shell, still satisfies it. Arbitrary inherited-output corrections, arbitrary energy motion at those spins, and arbitrary coefficient weights do not change this support fact.

Let \(J_*\) be the largest absolute spin in (17). Every putative stage obeys (1) with this same \(a,J_*,M\). Therefore every successful stage must obey the explicit ceiling (5). The iteration must fail positivity, the cap, the requested crossing equations, or the spin-confinement rule before its requested depth exceeds that ceiling.

In particular, for an eventually linear schedule, at every stage where \(D_n\ge\nu H_n\) holds with \(\nu>0\), no successful stage can have
\[
H_n>\frac{Q_N}{\nu}.
\tag{21}
\]
The concrete bounded-step schedule
\[
H_n=H_0+n,\qquad D_n=3+n
\tag{22}
\]
cannot have a successful stage with \(n+4>Q_N\). This is a finite horizon for one fixed source and one fixed real \(a\). It does not compare a family of separately retuned seeds at different cutoffs.

There is also a quantitative requirement for any attempt to evade confinement. At fixed \(a>0,M>0\), the choice (2) has
\[
N=\frac{J_*}{a}+O_{a,M}(1)\qquad(J_*\to\infty).
\]
Thus (5) yields the necessary resource inequality
\[
D+1\le\frac{2\pi}{a}J_*^2+O_{a,M}(J_*+1).
\tag{23}
\]
An unbounded-depth positive capped policy must introduce unbounded spins; a bounded initial set cannot suffice.

## Scope of the obstruction

The conclusion covers a cumulative policy that explicitly corrects inherited residuals. It is stronger than observing that fresh-shell-only lifts preserve a previously introduced nonzero derivative. It uses the actual vacuum and an actual positive source, without choosing an arbitrary analytic residual.

It does not prove that every policy allowing fresh spin sectors fails, nor that the cumulative coefficient norm must grow exponentially under such a policy. In particular, truncating an existing correction uses the contracting restriction map of the transition theorem; it is not valid to charge the growing relocation map at every step. New rounding can transfer old output into the frozen prefix. A lower bound for a fixed old residual cannot be applied unchanged to that varying target.

The remaining alternative is substantive: a successful unrestricted policy must create appropriate positive mass in ever larger spin sectors, control the inherited mixed jets there, and preserve its cap. The same-spin local lift by itself does not supply that resource.
