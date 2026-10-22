# Crossing orbit constraint for a meromorphic residue

Date: 2026-10-22. Status: an exact finite-jet quotient classifies which raw residue distributions can be removed by legal crossing evaluations. For the compact inverse shape \(A=744+i\), every relocation of a whole complementary principal part to its crossed partner still has a negative primary action near the moving cusp threshold. Arbitrary charge-dependent splitting of the jets remains outside this conclusion.

The [entry](../ENTRY.md) was read in full. The contour and winding conventions are those of [meromorphic kernel residue](meromorphic-kernel-residue.md). The complete compact-shape phase control is [compact pole phase](compact-pole-phase.md), and the one prescribed pole calculation and large-order residue argument are in [compact pole residue](compact-pole-residue.md), with its [directed enclosure](compact-pole-residue.json). No numerical producer is run here.

## Finite crossing jet

Let \(S z=1-z\), \(F=f-f\circ S\), and

\[
J_{p,k}(f)=\frac{f^{(k)}(p)}{k!}.
\tag{1}
\]

For a finite set of points and derivative orders, close its support under \(S\). A raw distribution is

\[
D(f)=\sum_{p,k}a_{p,k}J_{p,k}(f).
\tag{2}
\]

At a two-point orbit \(\{p,Sp\}\), its invariant coefficient is

\[
c_{p,k}=a_{p,k}+(-1)^k a_{Sp,k}.
\tag{3}
\]

Adding any legal evaluation \(E(F)\), with finite jet support, leaves every coefficient (3) unchanged. Conversely, a finite distribution is of the form \(E(F)\) if and only if all (3) vanish and every even-order coefficient at the fixed point \(p=1/2\) vanishes. The odd-order jets at that fixed point are legal crossing evaluations because \(J_{1/2,k}(F)=2J_{1/2,k}(f)\) for odd \(k\).

Indeed,

\[
J_{p,k}(F)=J_{p,k}(f)-(-1)^kJ_{Sp,k}(f),
\tag{4}
\]

which proves the forward statement and explicitly constructs \(E\) when the stated coefficients vanish. There are no hidden relations among distinct orbits: the invariant polynomials \(P(z(1-z))\) separate their finite invariant jets. Away from \(1/2\), the local change of variable has nonzero derivative and gives an invertible triangular jet map. Hermite interpolation then prescribes these jets independently at distinct values of \(p(1-p)\). At \(1/2\), the identity \(z(1-z)=1/4-(z-1/2)^2\) supplies exactly the even jets. Thus an unremovable invariant coefficient is detected by an invariant holomorphic test function.

Equivalently, the canonical invariant representative of a raw distribution is

\[
D_{\rm inv}(f)=\frac12[D(f)+D(f\circ S)].
\tag{5}
\]

The difference \(D-D_{\rm inv}\) is a legal crossing evaluation. Equation (5) is also the representative of least Euclidean coefficient norm when the two jets in each orbit have equal norm. For unequal positive weights \(w_p,w_{Sp}\), the least absolute coefficient envelope for a fixed single invariant \(c\) is

\[
\inf_{u+(-1)^kv=c}
\{w_p|u|+w_{Sp}|v|\}
=|c|\min(w_p,w_{Sp}).
\tag{6}
\]

The triangle inequality proves the lower bound, and placing the entire coefficient at the cheaper point attains it. This algebraic envelope alone does not establish a physical sign bound.

## Real upper-half-plane ledger

The exact HMR kernel satisfies \(R(z)=R(1-z)\), together with Schwarz reflection. The first identity is property 1 in the archived [HMR kernel source](../../modular-bootstrap-kappa-bound-2/input/arxiv/1905.01319v2/source/Sections/ReviewFunctionals.tex); the alpha kernel has the same property. Multiplication by the real symmetric balanced factors preserves both identities. They therefore hold for each actual channel and their complementary sum.

For an upper-half-plane pole \(p\), put \(Bp=1-\bar p\). Write the principal part of the combined kernel as

\[
R(z)=\sum_{k=0}^{m_p-1}\frac{r_{p,k}}{(z-p)^{k+1}}+O(1).
\tag{7}
\]

The coefficients at its upper mirror satisfy

\[
r_{Bp,k}=(-1)^{k+1}\overline{r_{p,k}}.
\tag{8}
\]

For a character with Schwarz reflection, define its real residue contribution by

\[
d_p(f)=\operatorname{Re}\left(2\pi i
\sum_k r_{p,k}J_{p,k}(f)\right).
\tag{9}
\]

Conjugation of \(2\pi i\) is essential. Equations (1) and (8) give

\[
d_p(f\circ S)=d_{Bp}(f),
\qquad d_p(F)=d_p(f)-d_{Bp}(f).
\tag{10}
\]

Consequently the two-pole ledger

\[
n_p d_p(f)+n_{Bp}d_{Bp}(f)
\tag{11}
\]

has invariant winding **sum** \(n_p+n_{Bp}\). Adding \(t d_p(F)\) changes its coefficients to \((n_p+t,n_{Bp}-t)\). In particular, \(-d_p(F)\) moves a whole principal part from \(p\) to \(Bp\); it does not erase the orbit. A zero winding difference would not be the relevant cancellation criterion.

For the fixed compact shape, the high-primary contour has left/right windings \((1,0)\) on every mirror pair, while the actual vacuum contour has \((0,-1)\). Their invariant sums are therefore \(+1\) and \(-1\), respectively. Neither ledger can be erased by finite crossing evaluations. This statement uses the actual narrow vacuum-height enclosure; the older coarse height interval crosses poles and is insufficient to determine the vacuum winding.

The sixfold algebraic \(j\)-orbit is not one crossing orbit of the individual character. Only \(S\) was used above. A \(T\)-transformation of an individual character introduces a dimension-dependent phase, so its other algebraic preimages cannot be identified by assuming character \(T\)-invariance.

## Whole principal-part relocation

Consider the complementary functional with the compact denominator \(A=744+i\), a positive finite numerator satisfying

\[
0\le N_+\le1/700,
\qquad \operatorname{Re}A_l>8124,
\qquad |A_l|<23300,
\tag{12}
\]

and inverse multiplicity \(m=\lfloor\varepsilon C\rfloor\), where \(C\) is the physical central charge. The numerator strengths are fixed before taking \(C\to\infty\); their integer approximations are those of the compact phase construction. Set

\[
r_C=\frac18+3\frac{M_+-m}{C}.
\tag{13}
\]

For each of the three upper mirror pairs, allow either the original left principal part of the complementary sum or its entire transfer to the right via (10). The choice may depend on \(C\). This gives eight possible relocation patterns. No jet of a chosen principal part is discarded or retuned independently.

**Claim.** For each admissible fixed numerator and sufficiently small fixed \(\varepsilon>0\), every such pattern has, for every sufficiently large \(C\), a dimension

\[
\Delta_C\in[Cr_C+2,Cr_C+8]
\tag{14}
\]

at which its corrected complementary primary functional is negative.

Here is a direct comparison using all six entries of the existing directed record. Write \(D_i(N)\) for the affine lower estimate in equation (11) of the compact residue note. The exact phase gap is \(D_i(N)+\Xi(\nu)\), where \(\Xi(\nu)=\int\log|(A-B)(A-\bar B)|\,d\nu(B)-2N\log7380\ge0\) is independent of the orbit index. Thus differences of these lower estimates are the exact orbit action differences. At zero inverse strength, the two nearly vertical partners, indexed 2 and 3 there, have \(D_i(N)\), and hence true endpoint action above the real cusp, greater than

\[
0.06990811956.
\tag{15}
\]

Every other pole has \(D_i(N)<0.03342771678\). This is an upper bound on its affine lower estimate, not on its true cusp gap. The common term \(\Xi(\nu)\) cancels exactly in the orbit comparison. Therefore either chosen representative of the nearly vertical pair has a gap exceeding

\[
0.03648040278
\tag{16}
\]

over every possible representative of either other pair. This comparison is uniform over the numerator conditions (12). It requires neither a new pole search nor a replacement by the original three left representatives.

At both nearly vertical representatives, the same record gives the nonvanishing bounds

\[
|\Psi'_0(p_2)|>0.19041158233,
\qquad |\Psi'_0(p_3)|>0.19055165708,
\tag{17}
\]

and, for the retained mixing parameter \(0<\gamma\le1/85\),

\[
\left|1-\frac{4\gamma(s+2)}s\right|>0.66350541129,
\qquad
\left|1+\frac1{256s}\right|>0.98798728500.
\tag{18}
\]

The remaining Barnes prefactor and the eta product are nonzero at both points as well. Thus the two complementary channels do not cancel after either whole transfer.

The large-order residue argument applies at either representative. After removing the pole, write its analytic phase as \(S_\varepsilon(z)\); the local Cauchy saddle solves

\[
h_\varepsilon S'_\varepsilon(p+h_\varepsilon)=\varepsilon,
\qquad
h_\varepsilon=\frac{\varepsilon}{\Psi'_0(p)}+O(\varepsilon^2).
\tag{19}
\]

Its action equals

\[
\mathcal A_{p,\varepsilon}
=\Psi_0(p)-\varepsilon\log\varepsilon+O(\varepsilon).
\tag{20}
\]

The strict comparisons (15)–(16), the nonzero amplitude, and the unique maximum on the residue circle persist for sufficiently small fixed \(\varepsilon\). The finite numerator support is separated from these poles, so its analytic logarithms and derivatives stay bounded on those fixed neighborhoods. The other two selected representatives can be bounded on small circles; their rates approach their respective endpoint values as \(\varepsilon\to0\). Consequently the selected nearly vertical pole remains exponentially dominant for all eight patterns.

The whole positive-real contribution is bounded by its cusp rate using the compact phase theorem

\[
\Phi^+_{r_C}(z)\le C_*+\frac1{16}\log(1-z).
\tag{21}
\]

A sufficiently small fixed primary arc and the accepted open-endpoint estimates bound every non-residue term by \(\exp[C(C_*+\eta)+o(C)]\), with \(\eta\) less than the persistent gap in (15). Legal additions in (10) change only the finite evaluation ledger, so this bound on the contour part is unchanged.

Finally the thermal real parts of the two nearly vertical poles are, respectively, in small intervals about \(0.23113207810\) and \(0.23105288609\). They and the displaced saddles lie in \((1/8,3/8)\). The dominant residue has the nonzero form

\[
B_C e^{C\mathcal A_{p,\varepsilon_C}}
e^{2\pi i\tau(p+h_{\varepsilon_C})\xi}(1+o(1)),
\qquad 2\le\xi\le8,
\tag{22}
\]

with the large-order asymptotic uniform on this interval. Its argument traverses more than \(3\pi/2\), so a choice of \(\xi\) makes its real part negative by a fixed fraction of its modulus. All other terms are exponentially smaller. The finite set of patterns makes the conclusion uniform over charge-dependent binary choices, proving (14).

## Remaining evaluation freedom

Equations (3) and (10) constrain every finite legal jet correction, not merely a whole transfer. They do not forbid distributing the invariant principal-part coefficients between the two partners in a charge-dependent way, using additional derivative orders, or combining several different meromorphic families. Such operations need their actual primary and vacuum actions analyzed together. In particular, a minimum absolute coefficient envelope such as (6) cannot rule out cancellation among high-order character derivatives.

The negative-window theorem excludes the concrete attempt to repair the compact inverse family by moving each complete complementary residue to one crossed partner. The exact quotient explains why deleting the entire orbit is illegal. A general obstruction to all legal evaluation corrections has not been proved, and the established universal spectral bound is unchanged.
