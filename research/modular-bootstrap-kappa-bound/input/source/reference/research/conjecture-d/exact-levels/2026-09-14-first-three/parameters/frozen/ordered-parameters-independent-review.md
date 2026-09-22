# Independent review of the ordered numerical parameter inequalities

Date: 13 September 2026.

**Verdict: the sufficient numerical inequalities are verified**, for

\[
\kappa=\frac1{10^{10}2^{64}},\qquad a_0=2^{100},\qquad
K_0=392971686070751114463977993667.
\]

They hold for every real `a>=a0`, hence for every sequence member
`a_K=100K/31` with `K>=K0`. This is acceptance of sufficient numerical
choices and their inequalities, **not certification of the effective
counterexample family**. The canonical central point oracle and actual
inverse, anchor, moment, exact-node and stabilized-spectrum computations
remain separate prerequisites. These choices should be recorded under
inequality-verified candidate metadata until the effective-family work is
complete.

This review read the finalized `ordered-parameter-certificate.md`, its
checker and certificate, and used the independent reviews of the vacuum
and completion bounds. The author corrected one harmless displayed
strict/equality typo before OP11 during review; the exact margin and code
were already correct. The final displayed argument has no remaining
substantive defect.

## 1. Dependency order, arithmetic identities, and sequence threshold

The parameter order respects the required dependencies: kernel, inverse
and anchor constants first; then `eta=1/8`, `tau0=1/64`; then
`R0=36000000`, `R=10^10`, `C_N=78013`; then the fixed budget and
`K_star=1500000`; then the single rational `kappa`; finally `a0` and
the integer sequence threshold. The completion constant and tail degree
estimate were independently accepted before this parameter check.

All elementary scale requirements hold:
`tau0=eta^2<1/10`, `4pi eta<7`, `R>=16R0`, `R>=C_N^2`, and
`R>=372000`. With `tau=R kappa=2^-64`, the identities

\[
U=\tau a,\quad b=U/R,\quad T=(9/2500)U,
\quad x=\sqrt{aU}=a/2^{32}
\]

are exact. At `a0`, all radicals needed for the finite tests are rational:
`sqrt(a0 b0)=x0/100000`, `sqrt(a0 T0)=3x0/50`, and
`sqrt(T0)=3*2^18/50`. Direct squaring verifies them.

The threshold integer is exactly `ceil(31a0/100)`. The independent
check verifies both `100(K0-1)/31<a0` and `100K0/31>=a0`.
In particular it is the least sequence index meeting this sufficient
threshold. All actual sequence parameters, initial floors and rational
upper-front ceilings can be computed by integer arithmetic; the uniform
statements over real `a` do not pretend that arbitrary real inputs are
given by decidable exact comparisons.

At the endpoint, `a0>=100`, `b0>2`, `T0>10`, `T0<=U0/16`,
`U0+1<=tau0 a0`, and `2<=B0=2U0+4<=a0`. Squaring the requested
ellipse comparison gives `eta^2 a0/(U0+1)>=4`, hence `rho_*>=2`.
All persist for larger `a` at fixed `kappa`: the quantities without
additive constants scale linearly, and each positive additive constant
can only improve the relevant ratio. The three strict elementary upper
bounds on `kappa` are also satisfied.

## 2. The decisive initial-error inequality and every finite loss

The exact logarithmic parameter is `lambda=29log2`. The elementary
integral bounds `1/2<log2<1` give

\[
\lambda-13-746001\sqrt\tau
>\frac{29}{2}-13-\frac{746001}{2^{32}}
=\frac{6441704943}{4294967296}>1.
\]

Thus the requested decisive inequality is strict, with a numerical margin
greater than one. The corrected intermediate display uses
`29/2=13+1/2+1`; strictness comes from
`746001/2^32<1/2` and `log2>1/2`.

The complete initial error bound is the one in CG30, with the globally
summed initial source. Its lack of an extra spin-count factor is valid:
the initial cell restrictions are disjoint in their rows, and their summed
source variation is bounded by the already spin-summed reference variation
through `W=U+1`. Previous initial completions have exactly zero low
output on the other initial cells. Doubling the source variation for each
signed residual therefore costs a single global factor two. Applying a
uniform per-row bound and then multiplying by the number of rows would
give a looser alternative, not a missing factor in the actual calculation.

The finite remainder retains the concavity correction, both bounds on
the degree floor, the additive four in `B0`, and the full prefactor:

\[
1492000+7/\sqrt\tau+\lambda+
\log\big(6608a(\tau a+1)^2\sqrt{a(2\tau a+4)}\big).
\]

At `a0`, replacing the square root by `a0+B0` gives an exact rational
upper prefactor whose natural logarithm is less than 285. The independent
checker obtains this upper integer by repeated doubling, rather than the
author's bit-length formula. It follows that the finite remainder is
strictly less than `30066263386`. Since

\[
x_0-30066263386-3=295147905149286562467>0,
\]

the logarithm of the full initial error is less than `-3<-log8`.
This verifies the actual finite `1/8` budget at `a0`, not just the
asymptotic sign.

For `a=r a0`, `r>=1`, both `W(a)<=rW(a0)` and `B0(a)<=rB0(a0)`.
Thus the original prefactor grows by at most `r^4`, while its negative
term is bounded above by `-x0r`. The derivative of
`-x0r+4log r` is negative on this domain. The same finite error budget
therefore holds for every real `a>=a0`, including across every jump of
`floor(x)` because CG31 already covered those jumps.

## 3. Six finite reference and reserve tests

For each rational argument `z>1`, the independent checker finds the least
integer `q` with `z<=2^q` by successive exact doubling. Then
`log(z)<=q log2<q`. All six logarithmic upper integers printed in the
author's table were independently reproduced:

| Condition | Independent log upper integer | Sufficient left side at `a0` |
|---|---:|---:|
| Reference vacuum | 139 | `3x0/70` |
| Reference repair | 116 | `4787x0/100000` |
| Initial selector reserve | 354 | `2x0` |
| Initial negative-mass dominance | 386 | `x0` |
| Tail moment positivity | 749 | `3x0/100` |
| Tail selector reserve | 1388 | `12x0/25` |

Each finite margin is strictly positive. The first two are exactly V13
after substituting the rational radicals. For I6, `k<=x` and
`log6<2` let `2x` suffice after moving `k log6` to the left. For I7,

\[
4x-k\log6-C_N\sqrt{ab}
>\left(2-\frac{78013}{100000}\right)x>x.
\]

The right-side degree factor is bounded by `x+1`, so this proves the
initial negative-mass condition without making an exact-real degree
comparison. The last two rows are T5 and T6 with the actual conservative
degree bound `A(a+L)`.

Under `a=r a0`, the six log arguments grow by at most the respective
powers `r^2`, `r^(3/2)`, `r^5`, `r^6`, `r^6`, and `r^12`.
Their sufficient left sides scale by `r`. Each left coefficient at `a0`
exceeds its log-growth coefficient as well as its initial logarithmic
upper bound. Therefore the derivatives of all six differences are positive
for `r>=1`. This proves every reference and reserve condition for all
`a>=a0` and includes the initial degree-floor jumps.

## 4. All later energies, fronts, and the error invariant

The two tail conditions checked at `L=T` extend to every `L>=T` by
the explicitly positive derivatives in the vacuum proof. Here
`a>=100` and `T>=10` throughout. Thus the moment positivity and stronger
`beta>k+1/2` reserve hold at arbitrarily high energy and either sign of
spin. The degree's rational upper-front slack is covered by
`k+1<=A(a+L)`, so no exact ceiling of a general computable real is
needed. The independently reviewed endpoint density bounds prove that
the movable mass interval has length exceeding one in both initial and
tail cases, conditional on the actual mass oracle being available.

The rational schedule cutoff `B=2+max(U+2,u_front)` includes the
`1/8` front slack and is at most `2(a+L)`. Its protection lemma exceeds
all preceding endpoints. The selected degree gives each full tail exterior
error less than `(1/64)(2+L)^-4`; the shell count sums these weights to
at most one. Combining reference, initial and all tail errors gives

\[
1/2+1/8+1/64=41/64<1.
\]

This closes the current-density invariant inductively. At an unprocessed
point below a previous completion cutoff, the exact low-output identity
makes that correction zero unless it belongs to its processed cell; at
a point above the cutoff, the full exterior estimate applies. Thus the
budget is not assuming that the invariant persists without accounting for
the backward measures. It includes the direct remote anchor contribution.
Positive retained theta atoms remain a separate summand.

Finally `b>=b0>2` and `kappa<1/100` give `12kappa a>2+kappa`.
The stated finite comparison for `epsilon=kappa/24` is therefore strict
for every sequence index beyond the candidate threshold. This verifies
the gap inequality if the exact spectral construction is realized; it
does not realize that spectrum by itself.

## 5. Cost lower bounds are genuine for this choice

The first sequence member obeys `a0<=a_K0<a0+100/31`. Its initial
degree is therefore exactly `2^68`, since the increment after division
by `2^32` is less than one.

Strict positivity of the degree-`k` moment functional forces every positive
quadrature to have at least `floor(k/2)+1` distinct locations: otherwise
the product of the squared factors vanishing at all its locations is a
nonzero nonnegative polynomial of degree at most `k` with zero quadrature
moment. This contradicts strict moment positivity. Endpoints or repeated
locations do not evade this argument. The lower bound is consequently
`2^67+1` distinct locations in each initial cell for the first member.

Applying the half-positive initial functional bound to the constant
polynomial gives `M>=exp(4x)/(4096(k+1)^3)`. At the first member,
`log4096<12` and `log(k+1)<69`, so `log M>4x0-219`.
Since `log2<1`, a direct binary expansion of the exact mass has more
than `4x0-219` bits. The certificate's slightly weaker integer lower
bound still exceeds `10^20` bytes. The distinct-node and mass-storage
obstacles are therefore valid lower bounds for this conservative degree
choice, not merely costs of a poor implementation.

A factored or lazy representation could change materialization costs, but
would need its own exact comparison, moment, mass and location access
algorithms. These results do not prove that no better parameter or degree
choice exists, and they do not constitute an impossibility theorem for an
effective counterexample.

## 6. Independent certificate and status

Run:

```text
python3 notes/research/conjecture-d/construction/src/ordered-parameters-independent.py
```

The independent script imports no author code, reproduces the finite
logarithmic bounds by a different integer procedure, checks the sequence
and storage arithmetic, and verifies all seven author dependency hashes.
All **56 exact checks passed**. Its output
`certificates/ordered-parameters-independent.json` records the final
reviewed versions and explicitly distinguishes verified numerical
inequalities from an uncertified effective family.

The main remaining obligations are an all-spin canonical central-value
oracle, actual inverse and moment computations, exact quadrature
certificates, and a stabilized atom window. No spectrum or astronomical
node/mass array was allocated by either parameter checker.
