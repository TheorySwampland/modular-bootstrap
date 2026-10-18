# Conjecture D, round 9: delay the gap repair itself and use short cells from the beginning

Date: 17 September 2026.

## 0. Results and scope

Keep the conventions

\[
a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]

Conditional on the analytic premises identified in Section 1, the construction
variant below works at the explicit finite value

\[
\boxed{\kappa=1503/100000=0.01503,\quad a_0=10^{10},\quad K_0=3100000000.}
\tag{0.1}
\]

The conditions persist at every integer K >= K0 with the same fixed parameters.
The completed **gap-opening** repair has total relative error less than
`exp(-580000)`. There is no separate long-cell initialization error: that stage
has been removed, not omitted from a bound. All continuum discretization uses
short cells, including the first cell.

For the simple rational constants used in the finite example, the sufficient
open endpoint is

\[
\kappa_{9,\mathrm{fixed}}
=\left(\frac{h^2}{16\pi C}\right)^2
=0.015031134411738959222359639666\ldots,
\quad h=\frac{1777}{200},\quad C=\frac{1281}{100}.
\tag{0.2}
\]

Retaining a polynomial prefactor from round 8 instead of absorbing it in an
exponent gives the stronger open-family statement

\[
\boxed{\text{Every fixed }0<\kappa<\kappa_{9,\mathrm{sup}}
\text{ is covered for sufficiently large }K,}
\]
\[
\boxed{\kappa_{9,\mathrm{sup}}
=\frac{\pi^2}{4\lambda^2},\qquad
\lambda=64000\log\frac{10001}{9999},}
\tag{0.3}
\]

with exact numerical enclosure

\[
0.0150598210682556089463929298
<\kappa_{9,\mathrm{sup}}
<0.0150598210682556089463929300.
\tag{0.4}
\]

Different kappas approaching (0.3) may require different fixed comparison
constants and larger starting K. No single K0 uniform in kappa is asserted.
Neither endpoint is asserted to be attained. Neither is an upper impossibility
bound for the actual construction. These are sufficient families and hence
lower bounds on an attainable supremum.

A useful new gap squeeze is

\[
\boxed{a+b\le\Delta_1\le a+b+1.}
\tag{0.5}
\]

It follows from the first scalar short cell, not from numerical knowledge of a
node position. The limiting slope is still `(1+kappa)/12`; at (0.1) this is
`101503/1200000 = 0.0845858333333...`.

### Construction changes and nonchanges

* Retain exactly the all-input-spin anchor of round 8 and the same canonical
  kernel and closed-band inverse. No further change of anchor strips is needed.
* Replace the old gap opening `D_b[-mu_base,<=b]` by
  `D_Bgap[-mu_base,<=b]`, with **Bgap > b**. On `(b,Bgap]` the added output is
  exactly zero. Only the induced output above Bgap changes the remaining baseline.
* Remove both the long initial cells and the one-repeated-node initialization.
  Start the short-cell schedule at `L_j=max(b,|j|)` in every spin row.
* A sufficient short-cell degree is now `ceil(64(a+L))`. The one-node first-stage
  formula of round 8 is not preserved, and no old spectrum is being reidentified.

This simplifies the analytic initialization, not the actual node computation.
The first short-cell degree at the finite example is 649619200000. There are
300600001 spin rows with initial front b. No mass, ceiling, moment vector,
quadrature node, numerical inverse, or complete spectrum has been evaluated.
No repository write or adopted-instance change is made.

## 1. Analytic inputs and source provenance

The substantive inherited premises are the canonical continued kernel and its
all-spin bound, full positive compression/Gram identity, round-7 quantitative
inverse and scalar normalization, round-8 all-spin normalized-functional and
pointwise repair estimates, and prescribed-count signed quadrature. The exact
local repair and modular-limit framework remain premises as in prior rounds.
This note does not formally verify or independently reprove those results.

The full round-8 package is retained unchanged in `inputs/kappa_round8/`. The
analysis was read in full, and its numerical certificate and the embedded
round-4 through round-7 certificates were replayed. Successful replay checks
arithmetic and preservation, not the truth of the underlying operator theorems.

The following repository files were reread in this round:

| File | Used equations | Git blob SHA |
|---|---|---|
| `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex` | Exact local output, vacuum/threshold preservation, baseline and vacuum factorization | `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d` |
| `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md` | V5--V8, especially the full low-band source bound | `9e9a032f643b18b2c855ce2e6b0264484a99ee10` |

In particular, V8 is proved for `a>=100, b>=2`; it does **not** require
`b<a/100`. The latter condition occurs in the old reference comparison and
ordered auxiliary-scale argument, which is replaced here. The new finite
example intentionally has b/a=0.01503>0.01. No result is inferred by silently
passing an old parameter gate that this example fails.

The primitive objects are

\[
\mathcal R=Q+12g\otimes g,\quad P_B=I+\mathcal R_B,\quad T_B=(P_B^{\mathcal M})^{-1},
\]

with `d omega_0=de/e` and `d omega_j=de/sqrt(e^2-j^2)` in other rows. The scalar
zero atom is excluded from the ordinary positive-energy measure space and is
tracked separately. Closed-band input and spin-edge atoms are retained.

The baseline `F_base=F_MWK+6 Theta` has a unique vacuum and zero scalar threshold.
Its full positive-energy measure is the retained lattice atomic measure plus
`q_vac d omega`. We use

\[
\|\nu_b\|_{\mathrm{TV}}\le3301ab^2e^{4\pi\sqrt{ab}},
\quad \nu_b=-(\mu^{\mathrm{base}})_{0<E\le b},
\tag{1.1}
\]

including the negative of every unwanted low theta atom, and

\[
|q^{\mathrm{vac}}_{a,j}(e)-q^{(1)}_{a,j}(e)|
\le512ae\,e^{2\pi\sqrt{ae}},\qquad e\ge\max(1,|j|).
\tag{1.2}
\]

The baseline scalar numerator retains its vanishing at e=0 in the proof of
(1.1); no finite weight is substituted for `de/e`.

Elementary external cross-checks were NIST DLMF 4.28.1 (hyperbolic exponential
definition) and 18.5.1 (Chebyshev representation):
`https://dlmf.nist.gov/4.28`, `https://dlmf.nist.gov/18.5`.
No new special-function or approximation theorem is imported.

## 2. Restore round 8's polynomial prefactors

Let

\[
A_*={10001\over9999},\quad \lambda=64000\log A_*,\quad B_*=10^6.
\]

Round 8, equation (3.6), bounds the normalized low-band threshold row by

\[
10^7 n^7 A_*^N
+10^9 n^7 e^{-gB},\quad
N=\lceil64000B\rceil,\quad n=N+1\le64001B,
\]
\[
g=64000\log\frac{21/20}{A_*}-3094-12.75>3.
\tag{2.1}
\]

The second term is at most one for B>=B_*, by the recorded numerical bound and
its derivative extension. Since `A_*^N <= A_* exp(lambda B)` and
`10^7*64001^7*A_*+1 < 10^42`, the same threshold functional satisfies

\[
|\mathfrak a(T_B\nu)| (I_B^{\mathrm{all}})^{-1/2}
\le10^{42}B^7e^{\lambda B}\|\nu\|_{\mathrm{TV}}.
\tag{2.2}
\]

This does not improve the normalization or inverse separately. It merely
retains the polynomial rather than increasing the exponential rate to 12.85.

The unchanged round-8 pointwise and direct-numerator estimates are

\[
|(\mathcal R\theta_B)_j(e)|
\le10^{37}B^4(e+2)^2(I_B^{\mathrm{all}})^{-1/2},
\]
\[
|\psi_B^{\mathrm{num}}|\le10^7B(I_B^{\mathrm{all}})^{-1/2},
\]
\[
|(\mathcal R T_B\nu)_j(e)|
\le10^{18}B^4(e+2)^2e^{12.65B}\|\nu\|_{\mathrm{TV}}.
\tag{2.3}
\]

They include the full high-spin anchor and atomic inputs. Since lambda>12.65,
combining all three terms of the complete repair gives

\[
\boxed{|r_B[\nu]_j(e)|
\le10^{80}B^{11}(e+2)^2e^{\lambda B}\|\nu\|_{\mathrm{TV}},
\qquad e>B,\quad |j|\le e.}
\tag{2.4}
\]

The numerical coefficient safely dominates
`10^18+10^79+10^49` for B>=1. No anchor term is dropped.

For a simple finite-parameter version, set

\[
\boxed{C=1281/100=12.81.}
\]

The exact checks

\[
(C-\lambda)B_* >80\log10+11\log B_*,\qquad
(C-\lambda)B_*>11
\]

imply `10^80 B^11 <= exp((C-lambda)B)` at every B>=B_*. Hence

\[
\boxed{|r_B[\nu]_j(e)|\le(e+2)^2e^{CB}\|\nu\|_{\mathrm{TV}}.}
\tag{2.5}
\]

Equations (2.4)--(2.5) are for arbitrary finite signed low-band changes,
including atoms, and require no vanishing moments. The exact repair identities
are unchanged from round 8. The earlier `exp(13B)` bound is also still valid and
will suffice for the short-cell tail-error estimate.

## 3. Delay the gap opening itself: no long initialization is needed

Choose a common **gap-repair cutoff** B>b, B>=B_*. Define

\[
\boxed{F_0=F_{\mathrm{base}}+\mathcal D_B[\nu_b].}
\tag{3.1}
\]

The target nu_b is supported below b, hence is a legitimate member of the
closed measure band at cutoff B. Exact low-band output gives

\[
q_{0,j}(e)=
\begin{cases}
0,&0<e\le b,\\
q^{\mathrm{vac}}_{a,j}(e),&b<e\le B,\\
q^{\mathrm{vac}}_{a,j}(e)+r_B[\nu_b]_j(e),&e>B.
\end{cases}
\tag{3.2}
\]

These are a.e. statements about the continuous numerator; a convention at a
single endpoint has no effect on the measure. Exactly the low theta atoms are
cancelled, and all theta atoms above b are retained. The unique vacuum and zero
scalar threshold remain unchanged.

This is not obtained by plugging R=1 into the old long-cell lemma. That lemma
is no longer used. The interval `(b,B]` is left equal to the baseline exactly;
the new gap-repair error only appears above B.

Let `H_a(e)=exp(h sqrt(ae))` with 2pi<h<2sqrt(2)pi. Equations (1.1) and (2.5)
give the **entire** gap-repair relative error

\[
\boxed{\mathcal E_{\mathrm{gap}}
:=\sup_{e>B,\,|j|\le e}\frac{|r_B[\nu_b]_j(e)|}{H_a(e)}
\le3301ab^2(B+2)^2
 e^{4\pi\sqrt{ab}+CB-h\sqrt{aB}}.}
\tag{3.3}
\]

The exterior maximum is at B when `h sqrt(aB)>4`: the derivative of
`log[(e+2)^2 exp(-h sqrt(ae))]` is negative in that range.
The polynomial version (2.4) adds exactly the factor `10^80 B^11` and uses
lambda instead of C.

If (3.3) is less than 1/4 and

\[
(h-2\pi)\sqrt{ab}>\log(2048ab),
\tag{3.4}
\]

then the vacuum remainder is at most H/4 at every e>=b. Its ratio decreases
there once `(h-2pi)sqrt(ab)>2`. Thus

\[
\boxed{|q_{0,j}(e)-q^{(1)}_{a,j}(e)|\le\tfrac12H_a(e)
\quad\text{for all physical unprocessed }e>b.}
\tag{3.5}
\]

Unlike the old reference invariant that began only at a larger T=R0*b, this
invariant is ready at b itself. That is what permits short cells from the start.

There are no old long cells, no scale U, no affine barycenter initialization,
and no corresponding source cost `exp(4pi sqrt(aU))`. The only non-moment-matched
initial change is the finite signed source nu_b in (3.1).

## 4. A stronger positive background for the explicit example

For r>=0, with sigma=99999/100000,

\[
\sinh r\ge\frac{r}{10^6}e^{\sigma r}.
\tag{4.1}
\]

For r<=1 this follows from sinh(r)>=r and exp(sigma)<3<10^6. For r>=1 use
sinh(r)>=exp(r)/3 and `max r exp(-(1-sigma)r)=1/[e(1-sigma)]`; it suffices that
`10^6(1-sigma)>=3/e`, which has ample margin.

Use the exact vacuum factorization

\[
D_a(v)=2\sinh(A\sqrt v)\sinh(A'\sqrt v),\quad
A=\pi(\sqrt a+\sqrt{a-2}),\quad AA'=2\pi^2.
\]

Applying (4.1) to the first sinh and the elementary lower bound to the second,

\[
D_a(v)\ge\frac{4\pi^2}{10^6}v e^{\sigma A\sqrt v}.
\]

Since `sqrt(e+j)+sqrt(e-j)>=sqrt(2e)`, for a>=10^6 one obtains

\[
\boxed{q^{(1)}_{a,j}(e)\ge c_0(e^2-j^2)e^{\ell\sqrt{ae}},}
\]
\[
c_0=\frac{81}{31250000000},\qquad
\ell=\frac{17771}{2000}=8.8855.
\tag{4.2}
\]

The exact coefficient check is

\[
\sigma\pi(1+\sqrt{1-2/10^6})\sqrt2>8.8855.
\]

The spin-edge factor is retained, including its zero at e=|j|. Choose

\[
\boxed{h=\frac{1777}{200}=8.885<\ell.}
\tag{4.3}
\]

More generally, for **any fixed** h<2sqrt(2)pi, select sigma<1 close enough to
one, then a finite denominator in (4.1) and sufficiently large a. This proves
a uniform lower bound with some positive c0 and exponent ell satisfying
h<ell<2sqrt(2)pi. Constants may depend on the fixed choice of h. This observation
will be used only in the open-family supremum statement, not to pretend that
h=2sqrt(2)pi itself satisfies the finite tail lemma.

## 5. Short-cell positivity and integer quadrature from the very first row

Suppose the current numerator has the invariant `|q-q1|<=H` on all unprocessed
physical energies. For a cell `[L,V]`, `|j|=m<=L`, and `1/2<=V-L<=1`, write
xi=sqrt(E-m), let its xi-length be d, and let n=k+1. The inherited elementary
polynomial inequalities, uniform in location, are

\[
\int\xi^2p\,d\xi\ge\frac{3d^2}{4096n^6}\int p\,d\xi,
\quad \operatorname{Var}(p)\le\frac{8n^4}{d}\int p\,d\xi,
\quad d\ge\frac1{4\sqrt{L+1}}.
\tag{5.1}
\]

For the constants (4.2)--(4.3), the ordinary xi-density obeys

\[
\frac{d\mu^\xi}{d\xi}
\ge\frac{\sqrt L\,\xi^2}{200000000}e^{\ell\sqrt{aL}}
 -2L^{-1/2}e^{h\sqrt{a(L+1)}}.
\tag{5.2}
\]

Indeed its positive coefficient 2c0 exceeds 1/200000000. Integrating (5.2)
against a nonnegative degree-k polynomial and using (5.1),

\[
\mathcal L(p)\ge\frac1{\sqrt{L+1}}
\left[\frac{e^{\ell\sqrt{aL}}}{10^{13}n^6}
 -3e^{h\sqrt{a(L+1)}}\right]\int p\,d\xi.
\tag{5.3}
\]

The prefactor comparison is `3/(200000000*131072)>10^-13`.
For L>=20000, square-root concavity gives

\[
\ell\sqrt{aL}-h\sqrt{a(L+1)}
\ge(\ell-h-h/(2L))\sqrt{aL}
\ge\frac1{4000}\sqrt{aL}.
\tag{5.4}
\]

Consequently, if

\[
\frac1{4000}\sqrt{aL}>\log(6\cdot10^{13})+6\log n,
\tag{5.5}
\]

the degree-k moment functional is strictly positive and has variation reserve

\[
\boxed{\beta_{a,L}\ge
\frac{e^{\ell\sqrt{aL}}}{640000000000000(L+1)n^{10}}.}
\tag{5.6}
\]

These statements include L=|j|, where the numerator can have a signed spin-edge
region. Pointwise positivity of the full cell is not assumed.

### 5.1 A sufficient smaller degree coefficient

Choose

\[
\boxed{k(L)=\lceil64(a+L)\rceil,\qquad n\le66(a+L).}
\tag{5.7}
\]

The ceiling is a mathematical definition; no algorithm deciding an exact real
ceiling is asserted here. For each fixed finite cell the degree is finite.
A previously justified buffered degree can also be used after retaining its
corresponding linear upper bound, but this note fixes (5.7).

It is enough to test

\[
\frac1{4000}\sqrt{ab}>\log(6\cdot10^{13})+6\log[66(a+b)],
\tag{5.8}
\]
\[
\ell\sqrt{ab}>
\log(640000000000000)+\log(b+1)+11\log[66(a+b)].
\tag{5.9}
\]

The first difference increases for every L>=b when a>24000, since
`(a+L)/sqrt(L)>=2sqrt(a)`. The second has derivative at least
`[(ell/2)sqrt(aL)-12]/L>0` in the domain. Thus these tests imply (5.5) and
`beta>k+1/2` for **every later energy**, not a finite grid.

On `[L+1/2,L+1]`, `E^2-j^2>=L`. The sufficient comparisons

\[
\log(c_0L)+(\ell-h)\sqrt{aL}>\log2,
\quad
\log(c_0/4)+\tfrac12\log L+\ell\sqrt{aL}>0
\tag{5.10}
\]

ensure q>=q1/2 there and its half-interval mass exceeds one. Both left sides
increase in L. The cell mass is continuous and strictly increasing on this
movable endpoint interval even if the density has direct-anchor jumps.

Choose the original integer-mass endpoint using the ceiling at L+1/2. Its
unique endpoint lies in `[L+1/2,L+1]`. The prescribed-count quadrature premise
and (5.5)--(5.9) produce positive unit-weight nodes matching all xi moments
through k. Repeated nodes combine into positive integer multiplicities.

## 6. Schedule, complete tail errors and modular limit

Initialize all fronts by

\[
\boxed{L_j=\max(b,|j|).}
\]

At every step select a least front, breaking ties by (|j|,j), and use one short
cell as above. Set its protecting cutoff to

\[
\boxed{B_{\mathrm{cell}}=L+2.}
\tag{6.1}
\]

It exceeds the present endpoint. Every prior endpoint is at most L'+1<=L+1,
since previously selected fronts were no greater than the present least front.
Thus it protects every inserted atom and processed cell. It also protects the
empty band below b. A first or later B_cell may be much smaller than B_gap;
there is no requirement to protect the support of an earlier continuous anchor.
The exact low-band repair identity protects endpoints, not old repair cutoffs.

For a short-cell residual nu with vanishing xi moments, put
`mu=[(Rcal nu)d omega]_{<=B}`. The round-8 identity

\[
r_B[\nu]=\mathcal R\nu-r_B[\mu]\quad(e>B)
\tag{6.2}
\]

includes the complete direct anchor. The raw moment-cancellation bound,
combined with the still-valid `exp(13B)` arbitrary-repair estimate and h>=8.8,
yields exactly the same conservative estimate as round 8,

\[
\frac{|r_B[\nu]|}{H_a}\le\|\nu\|_{\mathrm{TV}}B e^{14B}2^{-k}.
\]

Here q1+H<=3exp(4pi sqrt(aE)), since h<4pi, so the short-cell source still obeys
`||nu||TV<=exp(14(a+L))`. Also B=L+2<=2(a+L) and B<=exp(a+L). Therefore

\[
\boxed{\text{relative cell error}\le e^{43(a+L)}2^{-k}.}
\tag{6.3}
\]

It is unnecessary to keep the old coefficient 1500000 in k. Since log2>69/100,
(5.7) gives

\[
e^{43(a+L)}2^{-k}\le e^{-29(a+L)/25}
<\frac1{64}(L+2)^{-4}.
\tag{6.4}
\]

For the last inequality use `4log(L+2)<L` at L>=10^6 and `log64<a`. Both
conditions hold at the domain endpoint and persist. The old shell count remains
valid: at most 3 cells per row have fronts in `[m,m+1)`, and at most 2m+3 rows
occur there. Summing the budget over all cells gives at most 9/128<1/8.

The reference invariant starts at 1/2 by (3.5). It closes for all unprocessed
energies with `1/2+9/128<1`. There is **no missing initial-cell budget**: there
are no initial long cells. This induction supplies the positivity premise for
each next short cell.

Every bounded energy region meets finitely many spins and finitely many cells,
since each selected front advances by at least 1/2. Its continuous density is
eventually cleared and its finitely many inserted integer atoms are protected.
Hence local stabilization, discreteness and local finiteness hold as before.

For fixed a, cell source variations are bounded by an exponential in sqrt(L)
with polynomial shell count. Their direct spectral changes are summable against
any positive thermal weight. Exterior changes have the summable relative
budget (6.4), and H has only square-root exponential growth. The full corrections,
including their direct anchor densities, converge in thermal total variation
and uniformly on compact subsets of the upper half-plane. Modularity passes
to the limit using the complete modular repairs, not separately summed bare
Poincare terms. The finite gap-opening correction already has the required
thermal behavior by the same polynomial exterior estimate.

All final nonvacuum energies are >=b. The very first selected row is scalar,
and its first cell contains a positive integer number of nodes in `[b,b+1]`.
Those nodes survive. Therefore

\[
a+b\le\Delta_1\le a+b+1.
\]

This sharper squeeze establishes the limiting slope without relying on a nearby
theta lattice atom. It does not determine the exact first energy or multiplicity.

## 7. The cost function and its open endpoints

For B_gap=u^2a+4, (3.3) has leading logarithmic rate

\[
\boxed{\Phi(\kappa,u;h,C)=4\pi\sqrt\kappa+Cu^2-hu.}
\tag{7.1}
\]

The old term `4pi sqrt(R*kappa)` has been replaced by `4pi sqrt(kappa)` because
the single gap source is supported below b, rather than filling long cells up
to U=Rb. This is a consequence of the new exact reference construction, not a
formal substitution into the old signed-long-cell positivity proof.

At fixed h,C the quadratic minimum is at u=h/(2C), with value
`4pi sqrt(kappa)-h^2/(4C)`. Thus the sufficient open endpoint is

\[
\boxed{\kappa_{\mathrm{gap}}(h,C)
=\left(\frac{h^2}{16\pi C}\right)^2.}
\tag{7.2}
\]

The protecting condition is automatic below that endpoint when h<2sqrt(2)pi:
its ratio to `u^2` is `h^2/(64pi^2)<1/8`. Hence B_gap>b, with ample margin.

Even keeping h=8.8 and C=13 unchanged gives

\[
\kappa_{9,\mathrm{basic}}=(121/(325\pi))^2
=0.014044435026816258572400844694\ldots.
\tag{7.3}
\]

That is exactly 49/20 times round 8's endpoint. This quantifies the structural
improvement separately from the small refinements in Sections 2 and 4.

For h=1777/200 and C=1281/100, equation (7.2) gives (0.2). These fixed constants
and their explicit finite checks cover (0.1) and all larger K.

### 7.1 The stronger open-family statement has different quantifiers

Retain the polynomial repair estimate (2.4). Every fixed C>lambda is admissible
for sufficiently large B, since its polynomial factor is then dominated by
exp((C-lambda)B). Independently, every fixed h<2sqrt(2)pi is admissible for
sufficiently large a by Section 4, with a positive-background exponent ell>h.

It follows that every fixed

\[
0<\kappa<\frac{\pi^2}{4\lambda^2}
\]

can be handled by choosing **fixed** rational C>lambda and h<2sqrt(2)pi close
enough to their limits to make (7.2) larger than kappa. One may keep C<=13 and
h>=8.8, so the tail-error estimate (6.3) and degree coefficient 64 remain valid.
The positive spectral margin ell-h may become small, but remains a fixed
positive number. The same short-cell polynomial argument then applies from
sufficiently large b=kap*a, uniformly in every later L.

After C,h,ell are fixed, choose a sufficiently large starting K. Nothing takes
h equal to 2sqrt(2)pi, nothing discards a vanishing margin at equality, and no
claim of one uniform starting K is made. This proves (0.3)--(0.4) as an open
family. It does not certify the boundary point or claim optimality of lambda.

## 8. Full finite example and persistence

For (0.1), choose the rational constants in (0.2). Then

\[
u=\frac{h}{2C}=\frac{1777}{5124},\qquad b=150300000,
\]
\[
\boxed{B_{\mathrm{gap}}=\frac{1973580631563844}{1640961}.}
\]

The first scalar cell uses B_cell=b+2=150300002 and degree 649619200000.
All gap and short-cell bands exceed 10^6. The old sufficient requirements b<a/100
and U<a/64 are not invoked; U no longer exists. V8's hypotheses and the exact
local-repair hypotheses are checked directly.

With

\[
P=\log[3301ab^2(B+2)^2],
\]

square-root monotonicity gives the uniform finite bound

\[
\boxed{\log\mathcal E_{\mathrm{gap}}
\le a\left[4\pi\sqrt\kappa-\frac{h^2}{4C}\right]+4C+P.}
\tag{8.1}
\]

There is no U+1 source shift and no moment-degree floor loss in this one
arbitrary-input gap repair. The exact B=u^2a+4 shift costs 4C; the negative
square-root term is bounded in the safe direction.

The certified upper endpoint of (8.1) is approximately

`-581221.919151218003...`.

The direct finite formula (3.3) gives approximately `-581273.1591511754...`.
Both are below -580000. Thus E_gap<exp(-580000), in particular <1/4.

The verifier also checks (3.4), (5.8)--(5.10), all domain conditions, polynomial
absorptions, tail budgets and root brackets. Under a->r*a for r>=1, b and the
positive square-root coefficients scale by r. The gap logarithmic prefactor P
grows by at most 5log(r), and the negative rate at a0 exceeds this growth
coefficient. The vacuum remainder logarithm grows by at most 2log(r); the two
tail logarithms by at most 6log(r) and 12log(r). Their positive linear
coefficients are separately checked. Endpoint density and mass-increment
bounds increase. This proves persistence for all K>=K0, not a finite set of K.

The continuum positivity argument covers every L>=b by derivatives, independently
of the all-K scaling argument. No finite spin or energy grid replaces either
quantifier.

## 9. Reproduction and boundaries

Using only the Python standard library:

```sh
python -B verify_round9.py --verify --replay-prior
python -B verify_round9.py --precision 256 --output verification_256.json --verify
```

The program uses exact Fraction intervals. Dyadic integer-square-root bounds,
reduced atanh logarithm series with a positive tail, and Machin's identity with
alternating remainders decide comparisons. Floating-point fields only display
results. Both explicit and limiting endpoint brackets use exact signs.

The 73 checks are numerical inequality checks in the new argument, not 73
independent analytic theorems. Previous operators and quadrature results remain
explicit premises. In particular, a successful arithmetic replay does not
independently prove the round-8 normalized-functional estimate.

The main new analytic step is the reference (3.1)--(3.5), which moves the error
of opening the gap to higher energies while preserving the baseline exactly
between b and B. This is why every unprocessed row can start with a short cell
and why all old long-cell restrictions can be removed. The proof must not be
misread as merely discarding an old initialization while retaining its damaged
reference measure.

The additional stronger-background and smaller-degree estimates are proved
above, not asserted by substituting new constants into old hypotheses. The
sharp inverse rate, actual node computation, mass ceilings, level collisions,
OPE consistency and higher-genus completion remain outside this result.

No adopted instance has been changed. The new final spectrum generally differs
from the previous one, even at the same kappa and K. The bound is a stronger
conditional sufficient construction, not a sharp upper obstruction.
