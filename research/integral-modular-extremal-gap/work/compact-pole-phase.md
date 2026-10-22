# Complete phase control for a compact inverse shape

Date: 2026-10-22. Status: the strict capacity variation with the specific inverse shape \(A=744+i\) extends to every required primary radius, including reflected angles and finite positive-width numerator approximations. A uniform global upper bound on the positive real contribution is also proved. These phase statements retain the meromorphic residue ledger and do not by themselves establish a physical exclusion.

The [entry](../ENTRY.md) was read in full. No previous certificate, parameter scan, or numerical producer is executed here. The starting contact response and signed mass convention are those of [meromorphic-capacity-variation.md](meromorphic-capacity-variation.md). The complete radial comparison is from [complete-theta-radius.md](complete-theta-radius.md).

## Fixed compact factor

Fix a mass-calibrated complete contact solution with reference root nome \(t\), arc parameter \(m\), price \(c\), cap \(M\), and

\[
\frac{67}{10000}<\sqrt t<\frac{69}{10000},
\quad \frac{61}{200}<m<\frac{63}{200},
\quad \kappa-M-48c=0.
\tag{1}
\]

The physical central charge is denoted by \(C\). Put

\[
A=744+i,
\qquad H_A(q)=q[j(q)-A]=1-iq+U(q),
\qquad \log H_A(q)=\sum_{k\ge1}\ell_kq^k.
\tag{2}
\]

At \(R=1/128\), the complete coefficient bound gives

\[
|H_A(q)-1|
\le |q|+\frac{100(100|q|)^2}{1-100|q|}<1
\qquad(|q|\le4t).
\tag{3}
\]

In particular the logarithm is analytic on a disk strictly larger than \(R^2\). The paired shape increment at any required primary radius is exactly

\[
V_A(q,\phi)
=\log\frac{|j(qe^{i\phi})-A|\,|j(qe^{i\phi})-\bar A|}
{|j(q)-A|^2}
=-2\operatorname{Re}\sum_{k\ge1}\ell_kq^kD_k(\phi),
\quad D_k=1-\cos k\phi.
\tag{4}
\]

For sufficiently small \(\varepsilon>0\), use the exact contact response from the preceding note:

\[
\nu_\varepsilon^+=Q_\varepsilon\nu_0+\varepsilon\sigma_A>0,
\qquad
\nu_\varepsilon=\nu_\varepsilon^+-\varepsilon\delta_A,
\]
\[
N_\varepsilon=\nu_\varepsilon(1),
\qquad Q_\varepsilon=2+48N_\varepsilon,
\qquad S_\varepsilon=2c+\varepsilon s(A),
\quad s(A)>\frac{161}{125}+M.
\tag{5}
\]

All measures on the root circle use positive-half mass. The complete angular increment \(\mathcal A_\nu(q,\phi)\) is linear in this measure, with each atom representing a conjugate shape pair.

## Every primary radius

Let \(a_k^+\) be the complete root-map feedback coefficients of \(\nu_\varepsilon^+\). They depend linearly on the density:

\[
a_k^+=Q_\varepsilon a_k^0+\varepsilon a_k^A.
\tag{6}
\]

The effective contact field is

\[
Q_\varepsilon\mathcal B_{\sqrt t}(\phi)
+\varepsilon V_A(t,\phi)
-\sum_{k\ge1}a_k^+t^kD_k(\phi).
\tag{7}
\]

The preceding note proves that its positive equilibrium measure has an even deficit, zero on the contact arc and increasing outside it. The Poisson deficit comparison therefore applies without a sign condition on \(\sigma_A\).

First suppose \(q=r^2\le t\). The background comparison gives \(\mathcal B_r\), and every root-map harmonic cancels as in the complete positive-radius theorem. The new external field is harmonic in the entire disk, so its Poisson continuation is exactly

\[
P_{q/t}V_A(t,\phi)-P_{q/t}V_A(t,0)=V_A(q,\phi).
\tag{8}
\]

Subtracting the inverse atom cancels (8). Thus

\[
\mathcal A_{\nu_\varepsilon}(q,\phi)
\le Q_\varepsilon\mathcal B_r(\phi)
\qquad(q\le t).
\tag{9}
\]

Now suppose \(t\le q=r^2\le R^2\), and put \(y=t/r\). The outer Poisson continuation gives \(Q_\varepsilon\mathcal B_y\). After the inverse atom is subtracted, the entire extra term is

\[
\sum_{k\ge1}
\bigl(a_k^++2\varepsilon\operatorname{Re}\ell_k\bigr)
(r^{2k}-y^{2k})D_k(\phi).
\tag{10}
\]

Define the finite constant

\[
C_A=\frac8R\sum_{k\ge1}k^3
|a_k^A+2\operatorname{Re}\ell_k|R^{2k}<\infty.
\tag{11}
\]

Finiteness follows from (3), the complete root-map convergence, and the analytic contact response. The established positive-feedback bound and the same elementary radial estimate give

\[
|(10)|
\le\left(\frac{Q_\varepsilon}{60}
+\varepsilon C_A\right)
(r-y)(1-\cos(\phi/2)).
\tag{12}
\]

The complete theta background satisfies

\[
\mathcal B_r-\mathcal B_y
\ge\frac{1-R}{(1+R)^3}
(r-y)(1-\cos(\phi/2)),
\qquad \frac{1-R}{(1+R)^3}>\frac9{10}.
\tag{13}
\]

Choose \(\varepsilon\) small enough that

\[
\varepsilon C_A<\frac45Q_\varepsilon.
\tag{14}
\]

Equations (12)–(14) absorb the entire outer correction. Together with (9), they prove the full-radius statement

\[
\boxed{
\mathcal A_{\nu_\varepsilon}(r^2,\phi)
\le Q_\varepsilon\mathcal B_r(\phi),
\qquad0<r\le1/128,\quad |\phi|\le\pi.
}
\tag{15}
\]

Because \(Q_\varepsilon=2+48N_\varepsilon\), this is the complete primary phase inequality at every required radius. After scaling the whole signed measure by \(0<a<1\),

\[
\boxed{
\mathcal E_{a\nu_\varepsilon}(r,\phi)
\le-2(1-a)\mathcal B_r(\phi).
}
\tag{16}
\]

This has a strict divided-angular margin with the correct cusp order. The root contribution and the inverse factor depend on the standard nome \(q=r^2\). The established positive comparison between the two square-root branches of the complete odd product therefore extends (15)–(16) to reflected contour angles as well. No separate folding of a higher theta factor is used.

## Positive width and finite numerator

The full-radius statement is stable under the physical regularization, provided the contact equation is solved at the displaced root radius. Fix the stationary reference \(t\), put \(p=\rho t<t\), and solve the same positive contact problem at \(p\), including the forcing \(V_A(p,\phi)\). Equations (3)–(16) hold with \(p\) as the contact radius. The integrated stationary reward at \(t\) converges to (5) as \(\rho\uparrow1\), retaining the central Poisson contribution. Thus a fixed strict stationary target between \(2c\) and \(S_\varepsilon\) remains attainable for \(\rho\) sufficiently close to one.

The positive circular density remains decreasing on its positive support for sufficiently small \(\varepsilon\). Indeed the complete positive density has a strict derivative margin in [the displacement theorem](complete-theta-displacement.md); the new analytic density factor and its derivative are a bounded perturbation. The square-root edge factor preserves the sign at the edge as well. The central-cut lemma therefore applies to \(\nu_\varepsilon^+\): removing a symmetric central interval helps its cusp logarithmic contribution, while the complete root-map and mass-rebate cost is at most \(52d\mathcal B_r\), where \(d\) is the removed positive-half mass. The inverse atom is unchanged. Choose the cut small enough that

\[
52d<1-a.
\tag{17}
\]

For example its angular width may be chosen as \(o((1-\rho)^2)\), which also makes its stationary cost vanish. This leaves a positive-width compact numerator with a strict full-radius margin. The upper-semicontinuous logarithmic-potential approximation, including the divided-angular normalization near the real axis, gives a finite positive rational numerator preserving (16) and the stationary target. Compact independent strength intervals then absorb the integer ceiling errors. These operations do not remove or modify the compact inverse pole.

Thus the signed-capacity increase is compatible with the complete primary angular requirements and finite numerator data. Its remaining sign problem is not an omitted primary radius.

## Whole positive real envelope

The primary endpoint comparison needed by a residue argument must bound the positive real term as well. The following bound applies to every finite positive numerator in the physical support box

\[
|A_l|\le23300,\qquad N_+\le\frac1{700},
\tag{18}
\]

with one compact inverse shape of strength \(\varepsilon\). These inequalities have strict slack at the complete contact construction and survive sufficiently small perturbations and the preceding approximations.

Use \(s=z(1-z)\), and distinguish the real polynomial factor from the nome function in (2):

\[
\mathscr H_B(s)=
\left|(1-s)^3-\frac{Bs^2}{256}\right|^2,
\qquad
L_A=\sup_{0<z<1}
\frac{[-\log\mathscr H_A(z(1-z))]_+}{-\log(1-z)}=6.
\tag{19}
\]

For this particular compact shape the last constant is exact. Put \(u=1-z\). Since \(\operatorname{Re}A/256=93/32\),

\[
\operatorname{Re}\left[(1-s)^3-\frac{As^2}{256}\right]
=(u+z^2)^3-\frac{93}{32}z^2u^2
=u^3+\frac3{32}z^2u^2+3uz^4+z^6\ge u^3.
\]

Thus \(\mathscr H_A\ge(1-z)^6\); the limit of the ratio at zero is six, proving (19).

For every numerator shape in (18),

\[
\begin{aligned}
\log\mathscr H_{A_l}(s)
&\le2\log\left(1+\frac{|A_l|s^2}{256}\right)
\le\frac{|A_l|s^2}{128}\\
&\le\frac{23300}{864}[-\log(1-z)].
\end{aligned}
\tag{20}
\]

The last inequality uses \(-\log(1-z)\ge z\) and \(z(1-z)^2\le4/27\).

At the actual cusp threshold \(r_*=1/8+3(N_+-\varepsilon)\), define

\[
g(z)=\log(16/z)-\pi K(1-z)/K(z),
\qquad0\le g(z)\le-\frac12\log(1-z).
\tag{21}
\]

The exact real-phase identity is

\[
\Phi^+_{r_*}(z)-C_*
=\left(\frac1{12}+6(N_+-\varepsilon)\right)g(z)
+\frac16\log(1-z)
+\int\log\mathscr H_B(s)\,d\nu^+(B)
-\varepsilon\log\mathscr H_A(s),
\tag{22}
\]

where \(C_*\) is its cusp constant; any normalization of the multiplier is included in this constant. For sufficiently small \(\varepsilon\), the coefficient of \(g\) is positive. Equations (18)–(22) yield

\[
\Phi^+_{r_*}(z)-C_*
\le\left[
\frac18-\left(3+\frac{23300}{864}\right)N_+
+\varepsilon(3-L_A)
\right]\log(1-z).
\tag{23}
\]

In particular, imposing the explicit additional smallness condition

\[
0<\varepsilon\le\frac1{1000}
\tag{24}
\]

proves

\[
\boxed{
\Phi^+_{r_*}(z)
\le C_*+\frac1{16}\log(1-z)<C_*
\qquad(0<z<1).
}
\tag{25}
\]

Indeed the coefficient in (23) is at least \(1/8-(3+23300/864)/700-3/1000>79/1000>1/16\). This is a uniform global cusp cap for the actual positive numerator plus compact denominator. It does not use whole-real \(P\)-positivity or presume that the positive real integral has its largest rate at an endpoint. With the retained open-endpoint kernel estimates, it bounds the complete positive real contribution by its cusp exponential rate, up to subexponential factors, in a bounded primary-dimension window about \(Cr_*\).

## Vacuum interface and residue comparison

The complete vacuum and negative-real margins of the unperturbed contact construction are strict, as recorded in [complete-theta-limit-transfer.md](complete-theta-limit-transfer.md). The compact inverse factor changes their contour phases continuously provided its poles remain separated from the actual vacuum contour. Near the saddle the paired increment is even and vanishes quadratically, so the relevant divided-angular perturbation is bounded. Away from the saddle the compact contour gives an ordinary uniform bound. The analytic numerator response has the same density and root-map bounds used in the complete vacuum estimate. These bounds remain uniform as \(\rho\uparrow1\): its contact potential is analytic on a central arc, its integrated radial Poisson derivative retains the finite central density contribution, and the complementary arc is separated from the saddle. One must integrate this derivative before taking the boundary limit. On the real interval the logarithmic singularity is uniformly integrable against the bounded density factors, while the canceled cusp powers leave a continuous endpoint value. The endpoint powers on the defining real paths retain their physical covariance.

For the existing narrow parameter interval \(89718/100000\le v\le89720/100000\), the directed pole enclosure in [compact-pole-residue.md](compact-pole-residue.md) gives

\[
0.6290895504<y(v)<0.6291154329,
\qquad
\min_{p\in\mathbb H}\operatorname{Im}\tau(p)>0.6326715135.
\tag{26}
\]

Thus the final vacuum contour is separated from every pole by more than \(0.00355\) in thermal height. A sufficiently small fixed \(\varepsilon\) preserves all the contour-phase and negative-real margins above. The old broad height box \([0.629,0.64]\) would contain the lowest poles and cannot be used for this assertion.

This openness statement retains the residues of every pole crossed when deforming the original functional to the vacuum contour. In fact the exact winding is zero on each of the three left poles and minus one on each of the three right poles; separation from the final contour is not permission to omit a crossed pole.

The actual compact pole orbit and its high-order residues are analyzed separately in [compact-pole-residue.md](compact-pole-residue.md). Equation (25) supplies the full positive-real cap needed for an endpoint comparison there. The established universal spectral bound is unchanged unless the complete meromorphic action, including these residues and any legal crossing-evaluation correction, has the required signs.

That companion proves a concrete obstruction for the uncorrected family: for every sufficiently large \(C\), some \(\Delta\in[Cr_*+2,Cr_*+8]\) has negative complete complementary action, with \(r_*\) evaluated using the actual integer powers. The [residue orbit constraint](residue-orbit-constraint.md) additionally rules out every choice which relocates each whole complementary principal part to one of its crossing mirrors. It retains the exact common numerator term in the orbit comparison. Arbitrary splitting among high-order crossing jets and combinations of several meromorphic families remain outside those claims.
