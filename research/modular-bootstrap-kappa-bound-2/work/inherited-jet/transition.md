# Exact transition of a Laguerre correction

## Status

The finite Laguerre correction admits an explicit transition when its reserve cutoff moves. At fixed derivative depth the transition is a semigroup, and its projection onto the actual crossing and cap constraints is an exact cocycle. Repeated fixed-depth transitions therefore do not require multiplying independent conditioning estimates. In a natural weighted coefficient norm, their growth is exactly the integral of a boundary-density trace, minus a nonnegative contribution from the cap mode.

Increasing derivative depth does not commute with this transport. The raw degree commutator is an explicit nonnegative matrix with a bound exp(O(sqrt(D))) for a fixed cutoff increment and new depth D. A single earlier shell error, including one produced with the crossing-only projection, can be repaired at this cost class. Its bound depends on the distance from the original shell. It cannot be reset to the width of the latest shell after arbitrarily many moves.

These are finite transition theorems. They neither construct a positive modular reserve nor bound the total energy injected by an unbounded sequence of new crossing constraints. In particular, no all-stage spectrum or new κ bound follows.

The notation and the explicit shell lift come from [the Laguerre frame](../observation-geometry/jet-frame.md). Prior source files are unchanged.

Independent complete reviews on 2026-09-29 checked the translation, cap remainder, semigroup, projected cocycle, weighted energy law, nonzero physical example, and inherited-shell bounds. The equal-degree boundary case and fixed-output scope of the energy law are explicit below. A 65-digit numerical diagnostic at d = 3, D = 6, s = 1/4, and shifts 0.11 and 0.17 compared the closed matrix with exp(hG), checked composition and commutator positivity, and checked the weighted energy identity; discrepancies were below 10^(−60). This supplements the exact proofs and is not an interval certificate.

## Coefficient coordinate

Fix λ = 2π, 0 < s < 1, σ = λs, and

\[
r={\lambda-\sigma\over\lambda+\sigma}\in(0,1),\qquad q_s=-r.
\]

Use a fixed finite set of integer spins and a cutoff H at least their absolute values. In each spin, a degree-d correction is represented by d+2 real coefficients:

\[
\eta_{H,c}(H+u)=2\lambda e^{-\lambda u}
\sum_{k=0}^{d+1}c_kL_k(2\lambda u),\qquad u\ge0.
\tag{1}
\]

Its first d+1 centered primary moments and its thermal value are

\[
\int_H^\infty e^{-\lambda(E-H)}L_k(2\lambda(E-H))\eta_{H,c}(E)\,dE=c_k
\quad(0\le k\le d),
\]

\[
P_{\eta_{H,c}}(s)=e^{-\sigma H}(1-q_s)
\sum_{k=0}^{d+1}c_kq_s^k.
\tag{2}
\]

The first statement is Laguerre orthogonality. Since q_s is nonzero, these d+2 outputs determine c uniquely. Corrections may be signed; positivity of a final spectrum requires a density reserve dominating their negative parts.

Define the translation coefficient

\[
a_0(x)=1,\qquad a_n(x)=L_n(x)-L_{n-1}(x)\quad(n\ge1).
\]

The generating function gives

\[
L_n(x+y)=\sum_{k=0}^n a_{n-k}(y)L_k(x),\qquad
\sum_{n\ge0}a_n(-x)q^n
=A_x(q):=\exp\left({xq\over1-q}\right).
\tag{3}
\]

For x ≥ 0, all a_n(−x) are nonnegative, and their partial sum through n equals L_n(−x).

## Restriction is not relocation

First restrict an existing density (1) to E ≥ H+h, where h ≥ 0, without preserving what was removed below the new cutoff. Set x = 2λh. Its exact coefficients in the new coordinate are

\[
(S_d(h)c)_j=e^{-\lambda h}
\sum_{k=j}^{d+1}a_{k-j}(x)c_k.
\tag{4}
\]

This map is a Euclidean contraction:

\[
\boxed{\|S_d(h)c\|_2\le\|c\|_2.}
\tag{5}
\]

Indeed, orthogonality gives the squared physical density norm 2λ||c||_2². Restriction removes the nonnegative integral over [H,H+h), proving (5). More explicitly,

\[
S_d(h)^*S_d(h)=I-G_x,\qquad
(G_x)_{ij}=\int_0^x e^{-u}L_i(u)L_j(u)\,du.
\tag{6}
\]

Preserving the old observables after moving all correction support above H+h is a different operation. It must also account for the removed interval. The next matrix does so.

## Exact relocation with the cap

For n ≥ 0 set

\[
h_n(x)={A_x(q_s)-\sum_{k=0}^n a_k(-x)q_s^k\over q_s^{n+1}}.
\tag{7}
\]

These coefficients obey

\[
\boxed{0\le h_n(x)\le a_{n+1}(-x).}
\tag{8}
\]

For a direct proof, the generating function satisfies, for m ≥ 1,

\[
A_x^{(m)}(q)=m!(1-q)^{-m}A_x(q)
a_m\left(-{x\over1-q}\right).
\]

Taylor's integral remainder at q_s = −r gives

\[
h_n(x)=(n+1)\int_0^1
{(1-t)^n\over(1+rt)^{n+1}}
\exp\left(-{xrt\over1+rt}\right)
a_{n+1}\left(-{x\over1+rt}\right)dt.
\tag{9}
\]

Every polynomial on the right has nonnegative coefficients in x. Pointwise comparison with a_(n+1)(−x), and the integral of (n+1)(1−t)^n, prove (8).

Define a (D+2)-dimensional matrix T_D(h) by

\[
\begin{aligned}
(T_D(h)c)_k
&=e^{\lambda h}\sum_{j=0}^k a_{k-j}(-x)c_j,
&&0\le k\le D,\\
(T_D(h)c)_{D+1}
&=e^{\lambda h}\sum_{j=0}^D h_{D-j}(x)c_j
+e^{\sigma h}c_{D+1},
&&x=2\lambda h.
\end{aligned}
\tag{10}
\]

The density with these coefficients at H+h has exactly the same primary moments e^(−λE)p(E), deg(p) ≤ D, and the same thermal value at s as the original density at H. Formula (3) gives the first D+1 coordinates; (7) gives the last, cap-restoring coordinate. This statement holds separately in every spin sector and therefore preserves all mixed primary derivatives, and full crossing derivatives, through total order D.

The matrix is nonnegative and has the explicit bound

\[
\boxed{\|T_D(h)\|_1\le
U_D(h):=e^{\lambda h}L_{D+1}(-2\lambda h)
\le e^{\lambda h+2\sqrt{2\lambda(D+1)h}}.}
\tag{11}
\]

For column j ≤ D its sum is at most exp(λh)L_(D−j+1)(−x), by (8); the last column sums to exp(σh). The second inequality follows from the positive Laguerre coefficient formula and the exponential-series bound. In particular,

\[
\|T_D(h)\|_2\le\sqrt{D+2}\,U_D(h).
\tag{12}
\]

No inverse-conditioning assumption appears here.

Uniqueness of the outputs (2) proves the exact semigroup law

\[
\boxed{T_D(h_2)T_D(h_1)=T_D(h_1+h_2).}
\tag{13}
\]

It has the constant generator T_D(h) = exp(hG_D), where

\[
(G_Dc)_k=\lambda c_k+2\lambda\sum_{j<k}c_j
\quad(0\le k\le D),\qquad
(G_Dc)_{D+1}=(\lambda+\sigma)\sum_{j=0}^Dc_j+\sigma c_{D+1}.
\tag{14}
\]

This also follows by differentiating (10) at h = 0. The restriction matrix (4) must not be substituted for T_D in (13) when observables of the removed slice are to be retained. For example, the degree-D representative of that slice is exactly T_D(h)c − S_D(h)c in the new coordinate.

## Projection onto actual crossing

Let B_(H,D) be the real linear map from the coefficient vectors in the selected spin sectors to the real and imaginary parts of all desired mixed crossing derivatives at i through total order D, together with the thermal value at s. Its entries are explicit polynomial moment integrals and the geometric factors in (2). Dependent rows are allowed.

For a positive definite coefficient weight W, let Π_(H,D)^W be the W-orthogonal projection onto the W-orthogonal complement of ker(B_(H,D)). Thus it preserves B outputs and selects their unique minimum-W-norm coefficient representative. The Euclidean choice is W = I. Then

\[
B_{H+h,D}T_D(h)=B_{H,D}.
\tag{15}
\]

The matrices act independently on each selected spin before the crossing map combines them. In particular the rank of B is independent of H, since T_D is invertible.

On the minimum-norm representative space define

\[
\mathcal L^D_{H+h,H}c=\Pi^W_{H+h,D}T_D(h)c.
\]

These are exact crossing-only transitions. At fixed D and fixed W they satisfy

\[
\boxed{\mathcal L^D_{H_2,H_1}\mathcal L^D_{H_1,H_0}
=\mathcal L^D_{H_2,H_0}\qquad(H_2\ge H_1\ge H_0).}
\tag{16}
\]

To prove it, the intermediate projection discards an element of ker(B_(H1,D)). Equation (15) maps this element into ker(B_(H2,D)), where the final projection kills it. Apply (13) to what remains. This avoids multiplying a separate upper bound (12) at every intermediate cutoff.

## Exact energy law

There is a natural weight for the cap mode. Put

\[
\alpha={2\lambda\over\lambda+\sigma}=1+r,\qquad
W_D=\operatorname{diag}(1,\ldots,1,\alpha),
\tag{17}
\]

and use its direct sum over the selected spins. This is an allowed alternative to the frame's Euclidean projection; the energy identity below is asserted for this weighted choice, whereas the cocycle (16) also holds for the Euclidean choice. The weighted and Euclidean squared norms differ by at most the factor α < 2, so changing these norm conventions costs at most sqrt(2) in a single norm comparison. Direct expansion of (14) gives

\[
\boxed{2\operatorname{Re}\langle c,G_Dc\rangle_{W_D}
=2\lambda\sum_J\left(
\left|\sum_{k=0}^{D+1}c_{Jk}\right|^2
-r|c_{J,D+1}|^2\right).}
\tag{18}
\]

The first D+1 coordinates contribute λ times the squared sum of those coordinates. The cap row supplies the cross term because α(λ+σ) = 2λ; its remaining diagonal term is −λr after completing the square.

The same identity governs the projected path, without a projection-derivative error. Let c(H) be the minimum-W_D-norm representative of one fixed set of crossing and cap outputs. Differentiating (15) gives B'_H = −B_HG_D. Thus

\[
B_H(c'(H)-G_Dc(H))=0.
\]

The difference in parentheses is W_D-orthogonal to c(H), by its minimum-norm property. The constant rank noted after (15) makes this projected path smooth. Therefore

\[
\boxed{\begin{aligned}
{d\over dH}\|c(H)\|_{W_D}^2
&={1\over2\lambda}\sum_J|\eta_{H,c(H),J}(H)|^2
-2\lambda r\sum_J|c_{J,D+1}(H)|^2,\\
\eta_{H,c,J}(H)&=2\lambda\sum_{k=0}^{D+1}c_{Jk}.
\end{aligned}}
\tag{19}
\]

Consequently fixed-depth growth is controlled by the actual boundary trace:

\[
\|c(H_1)\|_{W_D}^2
\le\|c(H_0)\|_{W_D}^2
+{1\over2\lambda}\int_{H_0}^{H_1}
\sum_J|\eta_{H,c(H),J}(H)|^2\,dH.
\tag{20}
\]

This is an identity and a resulting estimate for the specific projected correction, not an assumed inverse bound. Its output vector is fixed: changing an integer prefix changes the required tail outputs and introduces additional shell forcing, which must be accounted for separately. Controlling the boundary trace also remains a separate task; positivity of an unspecified seed does not automatically provide that control.

## Degree commutator

For D ≥ d let I_(d,D) append zero coefficients to embed the old degree-d coefficient space in the new degree-D space, with I_(d,d) equal to the identity. For D ≥ d+1 define

\[
C_{D,d}(h)=T_D(h)I_{d,D}-I_{d,D}T_d(h).
\tag{21}
\]

Its rows 0,...,d vanish. In row d+1, its entries are

\[
\begin{cases}
e^{\lambda h}\left[a_{d+1-j}(-x)-h_{d-j}(x)\right],&0\le j\le d,\\
e^{\lambda h}-e^{\sigma h},&j=d+1.
\end{cases}
\tag{22}
\]

For d+2 ≤ k ≤ D, the kth row is e^(λh)a_(k−j)(−x). The final row D+1 is e^(λh)h_(D−j)(x), for 0 ≤ j ≤ d+1. Equations (8) and (22) show

\[
\boxed{C_{D,d}(h)\ge0\text{ entrywise},\qquad
\|C_{D,d}(h)\|_1\le U_D(h).}
\tag{23}
\]

Indeed C is entrywise bounded by T_DI, so no factor two is needed in this norm estimate. Its physical density has zero primary moments through degree d and zero thermal value, but can have nonzero higher crossing derivatives. This explicitly identifies information lost by relocating at the old degree and only afterwards raising the degree.

For crossing-only Euclidean projections, compare promotion before relocation with relocation and old-degree projection before promotion. On a coefficient vector c at the old cutoff their difference is

\[
\boxed{\Pi_{H+h,D}\left[
C_{D,d}(h)c+
I_{d,D}(I-\Pi_{H+h,d})T_d(h)c
\right].}
\tag{24}
\]

The first term is the explicit degree commutator; the second is the old crossing-null component removed by projection. Both have zero old crossing and cap outputs. Equations (12), (23), and projection contraction bound its Euclidean norm by

\[
2\sqrt{D+2}\,U_D(h)\|c\|_2.
\tag{25}
\]

Weighted projections as in (17) satisfy the same bound up to fixed factors from I ≤ W ≤ 2I. Thus increasing degree does create an inherited residual, but one bounded cutoff increment does not introduce an exponential-in-D inverse cost.

## Nonzero inherited thermal derivative

Noncommutation occurs for actual crossing coordinates. For a concrete scalar example take s = 1/2, H = 1, h = 1, and d = 0. The only nontrivial old row is the cap, since the crossing value at i vanishes identically. Its Euclidean row direction is

\[
c=(1,-1/3).
\]

This vector gives a positive density:

\[
\eta_{H,c}(H+u)
=2\lambda e^{-\lambda u}\left({2\over3}+{2\lambda u\over3}\right)>0.
\]

The minimum-norm old-depth transition is exp(σh)c. The centered degree-one global Laguerre moment is the row (−2λH,1). If promotion to D = 1 is performed first, its value after relocation, before the common physical factor exp(−λ(H+h)), is exp(λh)(−2λH−1/3). If old-depth relocation is performed first, it is exp(σh)(−2λ(H+h)−1/3). Their difference is

\[
e^\pi\left[4\pi-(e^\pi-1)(4\pi+1/3)\right]<0.
\tag{26}
\]

This is nonzero in an actual first thermal crossing derivative, by the odd-Laguerre identity in the frame. Both paths retain the same old cap and automatic zeroth crossing equation. The example is a finite positive correction density, not a complete vacuum-feasible modular spectrum.

## One earlier projected shell lift

Use Euclidean projections in this paragraph. Let ξ be a cumulative shell discrepancy supported in (H_0−ℓ_0,H_0], with discrepancy at most q_0 in each of S selected spin sectors. Let v_d(ξ) denote its raw cap-corrected Laguerre lift coefficients at H_0 from the frame, and suppose the earlier correction used

\[
c_{\mathrm{old}}=\Pi_{H_0,d}v_d(\xi).
\]

The actual earlier residual is ξ minus the density of this projected lift. At a new cutoff H_1 = H_0+h and depth D ≥ d, an explicit correction for all its new crossing derivatives and its cap is

\[
\boxed{c_{\mathrm{new}}=
\Pi_{H_1,D}\left[
v_D^{H_1}(\xi)-T_D(h)I_{d,D}c_{\mathrm{old}}
\right].}
\tag{27}
\]

Here v_D^(H1)(ξ) is the raw shell lift of the same original discrepancy, now measured relative to H1. The bracket reproduces the earlier residual's primary moments through degree D and its thermal value exactly, by (10). Projection retains its crossing and cap outputs. Subtracting the density represented by c_new cancels this inherited residual. Its outputs vanish through the old crossing depth d, so the subtraction corrects only the newly introduced discrepancy without spoiling the old equations.

Write

\[
\mathcal S_D(v)=e^{\lambda v}L_{D+1}^{(1)}(-2\lambda v).
\]

The shell coefficient bound and (12) give the completely explicit estimate

\[
\boxed{\|c_{\mathrm{new}}\|_2\le
q_0\sqrt S\left[
\mathcal S_D(\ell_0+h)
+\sqrt{D+2}\,U_D(h)\mathcal S_d(\ell_0)
\right].}
\tag{28}
\]

The resulting density in any selected spin is at most 2λsqrt(D+2) times this norm. For fixed h and ℓ_0, and d ≤ D, this is a polynomial factor times

\[
\exp\left(2\sqrt{2\lambda D}\,[\sqrt h+\sqrt{\ell_0}]\right)
\tag{29}
\]

up to fixed constants and the harmless replacement of D by D+1. In particular, one inherited projected lift remains in the exp(O(sqrt(D))) cost class. A reserve must still dominate the actual resulting signed density for positivity.

For an unprojected earlier lift, the raw inherited correction before any new crossing-only projection admits the sharper fresh-shell bound with total width ℓ_0+h, without the second term. If D = d, the inherited residual has zero required primary moments and cap, so the correction is identically zero. For D ≥ d+1 and a positive unit atom at H_0−v, the coefficient difference v_D − I v_d has zero low rows, nonnegative row d+1 equal to exp(λv)[L_(d+1)(−2λv)−b_d(2λv)], and nonnegative remaining rows. The cap coefficient bound and its derivative majorant in the frame show these coefficients and their v derivatives are nonnegative. Since T_D is nonnegative and

\[
T_D(h)v_D^{H_0}(\delta_e)=v_D^{H_1}(\delta_e),
\]

the inherited difference and its v derivative are bounded coefficientwise by the fresh lift. Integrating by parts against a cumulative discrepancy, including its endpoint mass, proves the sharper per-spin density bound

\[
2\lambda q_0\mathcal S_D(\ell_0+h).
\tag{30}
\]

Bound (30) applies to the raw inherited density. Its coefficient norm is at most q_0 sqrt(S) S_D(ℓ_0+h), so after a new Euclidean crossing-only projection a safe per-spin density bound is 2λq_0 sqrt(S(D+2)) S_D(ℓ_0+h). Projection can increase the coefficient ℓ1 norm despite contracting its ℓ2 norm. The sharper coefficientwise comparison also does not automatically survive an earlier crossing-only projection, whose coefficient signs can change.

## What iteration must control

At fixed depth the exact cocycle and boundary law replace a product of local norm estimates. At a degree increase the new conditions inject an additional component in the old constraint kernel. In the enlarged coefficient space, project an embedded old representative onto the old rows using the new weight; this preserves its old outputs and cannot increase the new weighted norm. The minimum-norm representative with additional prescribed outputs differs from it by a vector in the old kernel, orthogonal to it in that weight. Its squared norm is therefore the old minimum squared norm plus the squared norm of this injected component.

Neither the thermal cap nor finite feasibility bounds that injected energy. Formula (27) bounds it for one specifically tracked earlier shell lift. A series of lifts has multiple source cutoffs and ages. Replacing every original distance by the latest shell width is invalid: the total displacement appears explicitly in (11), (20), (28), and (30).

An all-stage construction still needs a summable or otherwise controlled sequence of these injections, a boundary-trace estimate along each fixed-depth transport, and a compatible positive reserve. The exact transition laws identify those obligations without asserting they have been met.
