# Explicit vacuum, negative-mass, and polynomial-reserve constants

Date: 13 September 2026, round two. The vacuum and polynomial estimates
below are proved from the imported canonical formulas and the accepted
global arithmetic bound `C_Z=172947960` in `central-route-b.md`.
The reference/gap estimates additionally use `global-anchor-constants.md`
(GA19) and its direct remote numerator estimate, hence inherit the status
of the global inverse/anchor proof. No point evaluator for spinning central
coefficients, numerical spectrum, or complete parameter instance is supplied.
The imported manuscript and audit are unchanged.

The main constants are

| Quantity | Certified value or formula | Scope |
|---|---:|---|
| Full ordinary vacuum numerator | `1100` | `a>=100`, every physical output, including scalar `e` approaching zero |
| Vacuum remainder after denominator one | `512` | `a>=100`, `e>=max(1,abs(j))` |
| Entire low-band source, TV | `3301` | multiply by `a b^2 exp(4 pi sqrt(ab))`, `b>=2` |
| Entire low-band source, c norm | `13400` | multiply by `a b^(5/2) exp(4 pi sqrt(ab))` |
| Full reference repair numerator | `V=a exp(4 pi sqrt(ab)+372000 b)` | numerator bounded by `sqrt(e) V`; global anchor dependency |
| Reference measure through `W` | `W^2[3301 a exp(4 pi sqrt(aW))+3V]` | `W>=b>=2`, including retained theta atoms |
| Polynomial sup/integral | `8(k+1)^3/d` | nonnegative polynomial, interval length `d` |
| Polynomial variation/integral | `8(k+1)^4/d` | same |
| Edge moment constant | `3/4096` | multiply by `d^2/(k+1)^6`, interval in nonnegative x |
| Initial reserve denominator | `12288` | explicit finite dominance condition in Section 6 |
| Tail reserve denominator | `6400000` | explicit finite dominance condition in Section 7 |
| Tail signed-residual logarithmic cost | `7(a+L)` | `a>=100,L>=1`, current invariant |

## 1. Vacuum brackets and the continued central terms

The four vacuum seeds are `(-a,0)`, `(1-a,1)`, `(1-a,-1)`,
`(2-a,0)` with signs `+,-,-,+`. For `a>=100`, both chiral seed factors
are nonpositive and have absolute value at most `a`. Let `alpha,beta>=0`
be the two hyperbolic arguments at denominator `s`. Then

$$\alpha+\beta\le\frac{4\pi\sqrt{ae}}s.$$

The intact bracket is bounded using

$$2(\cosh\alpha\cosh\beta-1)
\le2(\cosh(\alpha+\beta)-1)
\le(\alpha+\beta)^2e^{\alpha+\beta}.$$

Here `cosh(t)-1<=t^2 exp(t)/2` follows by integrating `cosh(t)<=exp(t)`
twice. Since `|S(j,J;s)|/s<=1`, the four higher kernels together satisfy

$$\left|\sum_{\rm four}\pm Q^{\ge1}_{jJ}(e,E)\right|
\le64\pi^2ae\,\zeta(2)e^{4\pi\sqrt{ae}}
<\frac{3200}{3}ae\,e^{4\pi\sqrt{ae}}.\tag{V1}$$

We used `pi^2<10` and `zeta(2)=pi^2/6<5/3`. After removing the exact
denominator-one contribution `q1`, the same argument gives

$$|q^{\ge2}_j(e)|
<\frac{1280}{3}ae\,e^{2\pi\sqrt{ae}},\tag{V2}$$

since `sum_(s>=2) s^-2<2/3`. This is a normal-series estimate only.

The separate continued central terms vanish for scalar output. For
nonzero output spin, the two input spins are `J=+1,-1`, so their combined
absolute value is at most

$$4C_Z\sqrt{|j|},\qquad C_Z=172947960.\tag{V3}$$

This uses the continued bound, with `sigma_-1(gcd(abs(j),1))=1`.
There is no ordinary denominator truncation of this term. If `e>=|j|>=1`,
then `sqrt(abs(j))<=e` and `sqrt(ae)>=10`. The exact integer comparison
`4 C_Z<100*2^60`, together with `pi>3` and `exp(1)>2`, gives

$$4C_Z\sqrt{|j|}\le ae\,e^{2\pi\sqrt{ae}}.\tag{V4}$$

Combining (V1)--(V4), using `1280/3+1<512` and `3200/3+1<1100`, proves

$$\boxed{|q_{B_a,j}(e)|\le1100ae\,e^{4\pi\sqrt{ae}}}
\quad(e>|j|),\tag{V5}$$

$$\boxed{|q_{B_a,j}(e)-q^{(1)}_{a,j}(e)|
\le512ae\,e^{2\pi\sqrt{ae}}}
\quad(e\ge\max(1,|j|)).\tag{V6}$$

At nonzero-spin edges these are numerator bounds by continuity. In the
scalar row (V1) is valid for every `e>0` and preserves the factor `e`.
Thus (V5) does not replace the scalar `de/e` singularity by a finite weight.
The extra `6 Theta` has no ordinary continuous numerator. Its positive
atoms, its origin, and the vacuum threshold cancellation remain separate.

## 2. The entire low-gap source, including theta atoms

For `b>=2`, the exact weight identity gives

$$\sum_j\int_{|j|}^b e\,d\omega_j(e)\le3b^2.\tag{V7}$$

The scalar contribution is `b`; each nonzero-spin contribution is
`sqrt(b^2-j^2)<=b`, and there are at most `2b` nonzero rows. Equation (V5)
therefore bounds the continuous total variation on the low band by
`3300 a b^2 exp(4 pi sqrt(ab))`.

Every low theta lattice pair obeys `m^2+n^2<=2b`. Their number is at most
`(2 sqrt(2b)+1)^2<=18b`, so the multiplicity in `6 Theta` is at most
`108b`. This count may include the origin as harmless overcounting; the
source itself excludes the canceled scalar zero-energy atom. Since
`a>=100,b>=2`, we have `108b<=a b^2`. Therefore the entire source
`nu_b=-mu_(B_a,0<e<=b)`, including its low theta atoms, satisfies

$$\|\nu_b\|_{\rm TV}\le3301ab^2e^{4\pi\sqrt{ab}}.\tag{V8}$$

The review's weighted norm has weights `max(1,abs(c_j))`.
The divisor pairing estimate `d(n)<=2 sqrt(n)` gives weights at most
`4 sqrt(b)` on this band. Consequently

$$\boxed{\|\nu_b\|_c\le13400ab^{5/2}e^{4\pi\sqrt{ab}}.}\tag{V9}$$

No endpoint atom is discarded, and no scalar threshold or reduced modular
constant is included in this ordinary positive-energy measure.

## 3. Reference cost and a finite negative-mass remainder

This section uses the full global anchor estimates. Write
`D=345895983`. The half-moment of the actual low-gap repair seed is at
most `exp(230214b)||nu_b||c`, and its direct remote numerator is at most
`exp(371110b)||nu_b||c` by (GA19) and the paragraph following it.
For the induced part, support below `3b` yields

$$|R\sigma|\le D(1+\log(3b))\sqrt e
       \int\sqrt E\,d|\sigma|.$$

For `b>=2`, `D(1+log(3b))<=3Db<=exp(16b)`: use
`3D<2^30<exp(30)`, `30<=15b`, and `log b<=b/2`.
Both induced and direct parts, including the anchor's entire direct
scalar remote density, are thus bounded by
`sqrt(e) exp(371111b)||nu_b||c`. The factor of two is absorbed by
`2<=exp(b)`, and on the direct support `sqrt(e)>=1`.

Finally `13400 b^(5/2)<=exp(9b)` for `b>=2`: indeed
`13400<2^14<exp(14)` and
`14+(5/2)log b<=7b+(5/4)b<9b`. Combining with (V9) proves the useful
form

$$\boxed{|q^{\rm ref}_j(e)-q_{B_a,j}(e)|\le\sqrt e\,V_{a,b},
\qquad V_{a,b}=a\,e^{4\pi\sqrt{ab}+372000b}.}\tag{V10}$$

The extra exponent margin includes the source prefactor; it does not apply
the loose `372000` source-to-output exponent a second time. In particular,
(V10) relies on the finer intermediate (GA19) estimates explicitly cited
above.

For any `W>=b`, integrating (V5), (V10), and the remaining theta atoms gives

$$\boxed{\sum_j\|\mu^{\rm ref}_j\|_{\rm TV}
 ([\max(b,|j|),W])
\le W^2\left[3301a\,e^{4\pi\sqrt{aW}}+3V_{a,b}\right].}\tag{V11}$$

For the repair integral we used the already proved
`sum_j int_(abs(j))^W sqrt(e)domega_j<=3W^2`; its scalar contribution is
`2sqrt(W)`, not an integral of `de/e` alone.

### A usable R0 choice and finite reference checks

One absolute candidate, after the global anchor estimates are accepted, is

$$R_0=36000000=6000^2,\qquad T=R_0b.\tag{V12}$$

Assume `b<=a/100`. Since `2pi<44/7`, the vacuum remainder divided by
`H_a(e)` is at most `512ae exp[-(5/7)sqrt(ae)]`.
The reference-repair ratio is at most
`a sqrt(e) exp[(13+37200)sqrt(ab)-7sqrt(ae)]`, using `4pi<13`.
Both functions decrease in `e>=T` once `a>=100,b>=2`. Therefore the
following two **finite** inequalities suffice for the full reference
invariant `|q_ref-q1|<=H/2` at every `e>=T`:

$$\log(2048aT)\le\frac57\sqrt{aT},\qquad
\log(4a\sqrt T)\le4787\sqrt{ab}.\tag{V13}$$

The margin is the exact integer `7*6000-13-37200=4787`.
Each inequality allocates `H/4`. For a fixed `b=kappa a`, once they hold
they persist at larger `a` in the stated domain: the first log derivative
is dominated when `(5/7)sqrt(aT)>2`, and the second when
`4787sqrt(ab)>3/2`; both follow already from `a>=100,b>=2`.
These checks have not been asserted for an unchosen kappa or a0.

### Explicit negative-mass constant and logarithmic remainder

Assuming the reference invariant, the old rows `|j|<=T` are positive for
`e>=T+1`. Indeed `e^2-j^2>=e`, so
`q1/H>=(162/625)e exp(sqrt(ae))>1/2` for `a>=100,e>=1`.
Their total negative variation `N_-` is therefore bounded by (V11) at
`W=T+1`. For the candidate (V12), `W<6001^2 b`, hence

$$4\pi\sqrt{aW}<78013\sqrt{ab},\qquad
4\pi\sqrt{ab}+372000b\le37213\sqrt{ab}.
$$

Thus the explicit negative-mass estimates are

$$\boxed{N_-\le3304a(T+1)^2e^{78013\sqrt{ab}},}\tag{V14}$$

$$\boxed{\log(2+N_-)\le78013\sqrt{ab}
 +\log\big(3306a(T+1)^2\big).}\tag{V15}$$

This replaces the original `C_N sqrt(ab)+O_kappa(log a)` by `C_N=78013`
and a complete finite remainder. It is a statement about old rows only.
For another `R0`, (V11) remains valid and one may use any explicit
`C_N>=max(13 sqrt(R0+1/2),37213)` in (V14)--(V15).
For orientation, `R_init=10^10` satisfies both `R_init>=16R0` and
`C_N/sqrt(R_init)<=1`. This is a dependency-compatible scale example,
not a choice of kappa or a certified parameter instance.

## 4. Polynomial inequalities with all constants retained

Let `p>=0` have degree at most `k` on an interval of length `d>0`, set
`n=k+1`, and `S=max p`. An affine Chebyshev expansion has nonconstant
coefficients at most `2S`. Since `||T_r'||=r^2`,

$$\|p'\|_\infty\le\frac{4S}{d}\sum_{r=1}^k r^2
\le\frac{2n^3S}{d}.\tag{P1}$$

From a maximum, at least one side of the interval has length `d/2`.
On a segment of length `d/(4n^3)` on that side, (P1) gives `p>=S/2`.
Therefore

$$S\le\frac{8n^3}{d}\int p.\tag{P2}$$

A degree-k polynomial has at most k monotonicity intervals for k>=1,
and each contributes at most S to its variation. The k=0 case has zero
variation. Thus

$$\operatorname{Var}(p)\le kS\le\frac{8n^4}{d}\int p.\tag{P3}$$

If the interval lies in `x>=0`, remove its first `delta=d/(32n^3)`
segment. Equation (P2) shows that at most a quarter of the integral is
removed. On the rest `x>=delta`, even if the interval begins at zero, so

$$\boxed{\int x^2p(x)dx\ge
\frac{3d^2}{4096n^6}\int p(x)dx.}\tag{P4}$$

These inequalities depend only on degree and length, not on a cell's
position or the sign of its original spectral density.

## 5. Upper-half extrapolation without a hidden constant

Let `S_+` be the maximum on the upper half. That half maps to `[-1,1]`
and the full interval to `[-3,1]`. Expand p in Chebyshev polynomials using
its upper-half coefficients. The constant coefficient has modulus at most
`S_+`, and the others at most `2S_+`. On `[-3,1]`,
`|T_r|<=6^r`. Summing the geometric series gives

$$\sup_I|p|\le3\,6^k S_+,\qquad
\operatorname{Var}_I(p)\le3n6^k S_+.\tag{P5}$$

This uses only the elementary identity
`T_r(3)=((3+sqrt(8))^r+(3-sqrt(8))^r)/2` and does not invoke an
unquantified extrapolation constant. Apply (P2) on the half interval to get

$$\int_{\rm upper\ half}p(x)dx\ge\frac{d}{16n^3}S_+.\tag{P6}$$

## 6. Initial signed cells: explicit positivity and selector reserve

Take `R>=16R0`, `U=Rb`, `m=|j|<=T`, and the cell
`[max(b,m),V]` with `V in [U,U+1]`. Assume the reference invariant,
`a>=100,b>=2`, and the scales above. In x coordinates the full length d
is at least `sqrt(V)/2`: the left endpoint is at most `sqrt(V)/4`, and
the right endpoint at least `3sqrt(V)/4`.
On its upper half,

$$E\ge V/4,\qquad x^2\ge15V/64,\qquad E+m\ge V/4.\tag{I1}$$

These points lie above T. Moreover
`q1/H>=(162/625)(15V^2/256)exp(sqrt(aV)/2)>1` already for
`a>=100,V>=2` (use `sqrt(aV)/2>=7` and `exp(1)>2`).
Consequently `q_ref>=q1/2` there. The ordinary x density obeys

$$\frac{d\mu^x}{dx}=\frac{2q_{\rm ref}(E)}{\sqrt{E+m}}
\ge\frac1{64}V^{3/2}e^{4\sqrt{aV}}
\ge\frac1{64}V^{-1/2}e^{4\sqrt{aV}}.\tag{I2}$$

The coefficient comparison is `15*(162/625)/128>1/64`.
Combining (P5), (P6), (I2), and the full negative variation N_- gives

$$\mathcal L(p)\ge S_+\left[
\frac{e^{4\sqrt{aU}}}{2048n^3}-3N_-6^k\right].\tag{I3}$$

If the **finite** condition

$$e^{4\sqrt{aU}}\ge12288N_-n^3 6^k\tag{I4}$$

holds, this is strictly positive for every nonzero nonnegative polynomial,
and division by (P5) yields

$$\boxed{\beta_{\rm init}\ge
\frac{e^{4\sqrt{aU}}}{12288n^4 6^k}.}\tag{I5}$$

The constructive compressed selector's stronger requirement
`beta>k+1/2` follows, for example, from

$$4\sqrt{aU}>\log(12288)+5\log n+k\log6.\tag{I6}$$

Using (V14), a fully finite sufficient version of (I4) is

$$4\sqrt{aU}-k\log6-78013\sqrt{ab}
\ge\log(12288\cdot3304)+\log a+2\log(T+1)+3\log n.\tag{I7}$$

Here `k=floor(sqrt(aU))` is computable exactly for rational a and U by
integer square-root comparisons. The order `R>=C_N^2` retains the intended
positive asymptotic margin, but (I6)--(I7), rather than that margin alone,
are the finite-a certificate obligations.

For the movable endpoint interval `[U,U+1]`, one also has
`q1/H>1` and `m<=U/16`. Hence the ordinary energy density is at least
`U exp(8sqrt(aU))/16`. The coefficient follows from
`q_ref/w >=(c_*/2) w exp(8sqrt(aU))` and `w>=U/2`.
Its integral over a unit interval exceeds one. This gives a uniform positive
derivative bound for the endpoint mass oracle; the actual integer-bracket
search remains the selector's task.

## 7. Tail signed cells: a reserve uniform to infinite energy

Suppose the current invariant `|q-q1|<=H` holds. Let `L>=1`, `m<=L`,
`V-L in [1/2,1]`, and `n=k+1`. The exact x-density formula and
`c_*>=162/625` give

$$\frac{d\mu^x}{dx}\ge
\frac12\sqrt L\,x^2e^{8\sqrt{aL}}
 -2L^{-1/2}e^{7\sqrt{a(L+1)}}.\tag{T1}$$

The full x-interval length satisfies `d>=1/(4sqrt(L+1))`. Apply (P4),
then use `sqrt(L)/(L+1)>=1/(2sqrt(L+1))` and
`2/sqrt(L)<=3/sqrt(L+1)` to obtain

$$\boxed{\mathcal L(p)\ge\frac1{\sqrt{L+1}}
\left[\frac{e^{8\sqrt{aL}}}{100000n^6}
 -3e^{7\sqrt{a(L+1)}}\right]\int p.}\tag{T2}$$

The rounded positive coefficient is justified by `3/262144>1/100000`.
For `L>=10`, `8sqrt(L)-7sqrt(L+1)>=sqrt(L)/2`. Consequently the condition

$$\frac12\sqrt{aL}\ge\log(600000)+6\log n\tag{T3}$$

makes the negative term at most half the positive term. Equations (P3)
and the lower length bound then give strict positivity and

$$\boxed{\beta_{\rm tail}\ge
\frac{e^{8\sqrt{aL}}}{6400000(L+1)n^{10}}.}\tag{T4}$$

To reduce all infinite-energy checks to a finite lower-endpoint test, let
`A>0` be a certified constant such that the actual selected degrees satisfy
`k+1<=A(a+L)`. This permits a computable degree chosen from rational upper
enclosures rather than the potentially undecidable exact ceiling. For
example, the scheduling upper front `u in [L,L+1/8]` and
`k=ceil(K_*(a+u))` allow `A=2K_*+2` when `a+L>=1`.

For `a>=100` and `T>=10`, it suffices to check just

$$\frac12\sqrt{aT}\ge\log(600000)+6\log(A(a+T)),\tag{T5}$$

$$8\sqrt{aT}>\log(6400000)+\log(T+1)+11\log(A(a+T)).\tag{T6}$$

The derivative of `sqrt(aL)/2-6log(a+L)` is positive for `a>12`, by
`(a+L)/sqrt(L)>=2sqrt(a)`. The derivative of
`8sqrt(aL)-log(L+1)-11log(a+L)` is at least
`(4sqrt(aL)-12)/L>0` in this domain. Thus (T5) implies (T3) for every
later cell, and (T6) implies `beta_tail>k+1/2` for every such cell.
No finite grid in L or j substitutes for these derivative arguments.

On the movable final half interval `[L+1/2,L+1]`, (T3) also implies
`q1>=2H`. Since `E^2-m^2>=(L/2)`, the ordinary energy density obeys

$$\frac{d\mu}{dE}\ge\frac1{16}\sqrt L\,e^{8\sqrt{aL}}.\tag{T7}$$

Its integral over the half interval is greater than one for `a>=100,L>=1`.
This is a computable strict endpoint-derivative reserve, including new-spin
rows. It makes no false claim of positivity exactly at a spin opening.

## 8. Certificate and remaining application work

### Explicit residual mass and storage bounds

For an initial cell, put `W=U+1`. Its signed residual obeys
`||nu_j||TV<=2||mu_j||TV`, since its exact positive integer mass is at
most the variation of the signed source. Equation (V11), even though it
also counts retained theta atoms that are not processed, then implies

$$\|\nu_j\|_{\rm TV}\le6608aW^2
 e^{4\pi\sqrt{aW}+372000b},\tag{C1}$$

$$\log(2+\|\nu_j\|_{\rm TV})\le
 \log(6610aW^2)+4\pi\sqrt{aW}+372000b.\tag{C2}$$

This explicitly retains the `U+1` and finite logarithmic remainder. The
number of old rows is at most `2T+1`; that count must also be retained when
summing initial completion errors.

For a tail cell of width at most one, its omega mass is at most one in the
scalar row (`L>=1`), and at most two in every nonzero-spin row. Indeed for
`m>=1`, shifting to the earliest allowed interval and using the edge weight
gives

$$\int_L^{L+1}\frac{dE}{\sqrt{E^2-m^2}}
\le\int_m^{m+1}\frac{dE}{\sqrt{2m(E-m)}}
=\sqrt{2/m}<2.$$

Since `q1+H<=3exp(4pi sqrt(aE))`, the invariant implies

$$M\le\|\mu\|_{\rm TV}(I)\le6e^{4\pi\sqrt{a(L+1)}},\qquad
\|\nu\|_{\rm TV}\le12e^{4\pi\sqrt{a(L+1)}}.\tag{C3}$$

Using `log14<3`, `4pi<13`, `2sqrt(a(L+1))<=a+L+1`, and `a+L>=101`
gives the completely explicit review `cell-source-cost` constant

$$\boxed{\log(2+\|\nu\|_{\rm TV})\le7(a+L).}\tag{C4}$$

The number of unit nodes can be exponentially large even when its binary
integer representation needs only order `a+L` bits. Specifically (C3) and
`log2>1/2` give a mass bit-length upper bound
`1+ceil(4+13(a+L+1))`. These bounds justify estimating costs before
allocating variables. They do not make an exponentially long unit-node list
practical. The proved compressed selector uses at most `2k+2` locations;
its exact rational initializer and moment-oracle precision have additional
costs not estimated by (C3)--(C4).

`src/vacuum_global_certificate.py` checks the exact rational/integer margins
in this note and writes `certificates/vacuum-global.json`, including hashes
of its upstream research dependencies. The check is arithmetic accompanying
the proofs; it does not claim to prove the canonical identities or replace
an independent review of the global inverse/anchor argument.

Run it from the repository root with Python 3. The reference checks (V13),
initial checks (I6)--(I7), and tail checks (T5)--(T6) must still be certified
for the final chosen kappa, degree constant, and a0. The pointwise kernel
evaluator and actual cell moment oracles remain independent obligations.
