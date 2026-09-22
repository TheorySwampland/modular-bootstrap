# An ordered numerical parameter certificate

Date: 13 September 2026, round two.

**Result.** The explicit constants and finite inequalities in the linked
analytical estimates admit the single rational choice

$$\boxed{\kappa=\frac1{10^{10}2^{64}}
=\frac1{184467440737095516160000000000},\qquad a_0=2^{100}.}\tag{OP1}$$

They hold for **every real a at least a0**, including every member of the
requested sequence beginning at

$$\boxed{K_0=\left\lceil\frac{31\,2^{100}}{100}\right\rceil
=392971686070751114463977993667.}\tag{OP2}$$

This is a certificate of the numerical parameter inequalities for the
analytical construction. It depends on the canonical continuation,
positive-compression identity, and new global bound proofs listed below.
It supplies **neither a computed spectrum nor a completed computable
counterexample**: the all-spin central-value oracle, actual inverse and
cell computations, and a stabilized atom window must still be supplied.
The explicit degree and storage lower bounds in Section 7 explain a severe
practical obstruction for this conservative parameter instance.

`src/ordered_parameter_certificate.py` checks the finite rational/integer
inequalities and writes `certificates/ordered-parameters.json`. It never
evaluates astronomical exponentials or allocates a list of unit nodes.
The repository's main `parameters.json` is not modified by this subtask.

## 1. Dependencies and order of choices

The analytical inputs, each with its separate proof and arithmetic
certificate, are:

* `central-route-b.md`: `C_Z=172947960` for the continued central term;
* `global-inverse-constants.md`: full-space `C_H=51000`, ordinary-measure
  `C_M=51100`, including closed-band endpoint atoms;
* `global-anchor-constants.md`: normalization, half-moment and full remote
  anchor bounds, including the direct scalar density;
* `vacuum-global-constants.md`: `C_vac=512`, full vacuum constant `1100`,
  reference and negative-mass bounds, and every polynomial reserve constant;
* `completion-global-constants.md`: prefactor-one complete initial and tail
  estimates with exponent `C_comp=373000`, tail square-root exponent `5`;
* `scheduling-and-tails.md`: rational upper-front scheduling with tolerance
  `h=1/8`, full-output tails, and the sum of the cell budgets;
* `integer-selector.md`: exact compressed selection when `beta>k+1/2`,
  conditional on computable actual moments and exact integer mass.

After fixing the kernel, inverse, and anchor constants, choose

$$\eta=1/8,\quad\tau_0=1/64,\quad\gamma=\pi/4,
\quad R_0=36000000,\quad R=10^{10},\quad C_N=78013.\tag{OP3}$$

Thus `tau0=eta^2<1/10`, `2gamma<7`, `R>=16R0`, and `R>=C_N^2`.
The finite reference condition uses the exact margin
`7sqrt(R0)-13-372000/10=4787`. Fix, still before kappa,

$$c_{\rm bud}=1/64,\quad K_*=1500000,\quad
A=2K_*+2=3000002.\tag{OP4}$$

The tail degree is the exactly computable integer
`ceil(K_*(a+u_front))`, where `u_front` is a rational upper enclosure with
`0<=u_front-L<=1/8`. In particular `k+1<=A(a+L)`.
Only now choose (OP1), and abbreviate

$$\tau=R\kappa=2^{-64},\quad U=\tau a,\quad b=U/R,
\quad T=(R_0/R)U=(9/2500)U,\quad x=\sqrt{aU}=a/2^{32}.\tag{OP5}$$

The initial degree is `floor(x)`. All these quantities and degree choices
are computable by exact rational arithmetic on `a_K=100K/31`.
The old-row set `abs(j)<=T` and all comparisons of theta energies with b
are also rational/integer comparisons. No floor of an arbitrary computable
transcendental real is used here.

## 2. The decisive inequality and its complete finite remainder

Let `W=U+1`, `B0=2U+4`, `k=floor(x)`, and

$$\rho_*=\eta\sqrt{a/W},\qquad
\lambda=\log(\eta/\sqrt\tau)=29\log2.\tag{OP6}$$

The sum of the initial signed source variations, before completing any
cell, is bounded by twice the full reference variation through W. The
initial cells occupy different spin rows, and each previous initial
completion has zero output on every other initial cell. Therefore the
summed estimate already includes the number of initial rows; no factor
counting spins has been omitted. Equations (CG29)--(CG30) give

$$\mathcal E_{\rm init}\le6608aW^2\sqrt{aB_0}
 e^{373000B_0+4\pi\sqrt{aW}+372000b}\rho_*^{-k}.\tag{OP7}$$

This is a bound for the **full** relative exterior output, including the
direct remote anchor density. It is not a bound for the induced part alone.

The square-root concavity and log inequalities retain all finite losses:

$$4\pi\sqrt{aW}\le13x+\frac{13}{2\sqrt\tau},\qquad
\log\rho_*\ge\lambda-\frac1{2U},$$

$$-k\log\rho_*\le-x\lambda+\lambda+\frac1{2\sqrt\tau}.\tag{OP8}$$

For the last step, `k>=x-1`, `k<=x`, and `lambda>0`; the term lambda
is the entire degree-floor loss. Using `R>=372000` yields

$$\begin{aligned}
\log\mathcal E_{\rm init}
\le{}&x[13+746001\sqrt\tau-\lambda]+\mathcal R(a),\\
\mathcal R(a)={}&1492000+\frac7{\sqrt\tau}+\lambda
 +\log\big(6608a(\tau a+1)^2\sqrt{a(2\tau a+4)}\big).
\end{aligned}\tag{OP9}$$

Thus the requested numerical coefficients are

$$\boxed{C_0=13,\qquad C_1=746001.}\tag{OP10}$$

Here `1492000=4*373000` retains the additive four in B0, and the
`7/sqrt(tau)` term retains the `U+1` and degree-floor effects. There is
no `O(log a)` or unlisted fixed-parameter remainder.

The elementary integral for log gives `1/2<log2<1`. Since

$$746001/2^{32}<1/2,\qquad 29/2=13+1/2+1,$$

the strict first inequality gives, more precisely,

$$\lambda-[13+746001\sqrt\tau]
>\frac{29}{2}-13-\frac{746001}{2^{32}}>1.\tag{OP11}$$

In particular the exact requested decisive inequality holds strictly,
with a certified margin greater than one. The strict elementary
restrictions also hold:

$$\kappa<1/100,\quad\kappa<\tau_0/R,\quad
\kappa<\eta^2/(4R).\tag{OP12}$$

## 3. Exact endpoint data at a0 and finite-error certification

At `a0=2^100`, the useful quantities are

$$\begin{gathered}
U_0=2^{36}=68719476736,\quad b_0=67108864/9765625>2,\\
T_0=154618822656/625>10,\qquad
x_0=2^{68}=295147905179352825856,\\
\sqrt{a_0b_0}=x_0/100000,\qquad
\sqrt{a_0T_0}=3x_0/50.
\end{gathered}\tag{OP13}$$

The initial geometry checks `a0>=100`, `b0<a0/100`, `T0<=U0/16`,
`U0+1<=tau0 a0`, `B0<=a0`, and `rho_*>=2` are all exact rational
comparisons; the latter is squared before comparison. All persist when a
increases with fixed kappa. In particular this certifies every hypothesis
of (CG30), not only its asymptotic regime.

For positive rational z, let `L2(z)` be the least integer q with `z<=2^q`.
For the log arguments below z>1, so `log z<=q log2<q`. Computing q uses
integer bit lengths and a single exact comparison.
Since `sqrt(a0 B0)<=a0+B0`,

$$\log\big(6608a_0W_0^2\sqrt{a_0B_0}\big)<285.$$

Combining `lambda<29` with (OP9) gives the integer remainder bound

$$\mathcal R(a_0)<1492000+7\cdot2^{32}+29+285
=30066263386.\tag{OP14}$$

The verifier proves

$$x_0-30066263386-3=295147905149286562467>0.\tag{OP15}$$

Equations (OP9), (OP11), and `log8<3` therefore imply
`E_init<1/8`. This is a finite-a calculation.

To extend it to every `a=r a0`, `r>=1`, each of W and B0 is at most r
times its value at a0. The logarithmic prefactor in (OP9) therefore grows
by at most `4log r`. Its negative term is at most `-x0 r`. The function
`-x0 r+4log r` decreases for `r>=1`, since `x0>4`. The same initial
error bound consequently holds for **every a>=a0**, including nonintegral a.

## 4. All finite reserve and reference conditions

The following table gives the exact log argument whose log is bounded by
the integer in the middle column. The last column is a proved sufficient
left-hand side at a0. In every row it exceeds the middle column by an
enormous exact rational margin, recorded in the executable certificate.

| Condition | Upper bound for its logarithmic right side | Sufficient left side |
|---|---:|---:|
| Reference vacuum, `log(2048 a0 T0)` | `139` | `(3/70)x0` |
| Reference repair, `log(4 a0 sqrt(T0))` | `116` | `(4787/100000)x0` |
| Initial selector, `log(12288 (x0+1)^5)` | `354` | `2x0` |
| Initial negative-mass dominance, `log(12288*3304*a0*(T0+1)^2*(x0+1)^3)` | `386` | `x0` |
| Tail moment positivity, `log(600000 [A(a0+T0)]^6)` | `749` | `(3/100)x0` |
| Tail selector, `log(6400000 (T0+1)[A(a0+T0)]^11)` | `1388` | `(12/25)x0` |

The reference rows are exactly (V13). The square root of T0 is rational
(`3*2^18/50`), so its log argument also needs no floating-point arithmetic.
For the initial selector condition (I6), `k log6<2x`, since `log6<2`;
thus `2x>log(12288(x+1)^5)` suffices. For the initial negative term (I7),

$$4x-k\log6-78013\sqrt{ab}
>\left(2-\frac{78013}{100000}\right)x>x.$$

Replacing `n=k+1` by `x+1` on the right therefore proves the claimed
sufficient condition. These inequalities prove positivity of every
nonzero nonnegative moment polynomial **and** the stronger reserve
`beta>k+1/2` required by the computable selector.

### Uniformity in a, with floor and ceiling choices retained

For `a=r a0`, each of x, T, and `a+T` scales exactly by r. The quantities
`T+1` and `x+1` are at most r times their initial values. The right sides
in the six rows thus increase by at most, respectively,

$$2\log r,\quad(3/2)\log r,\quad5\log r,\quad6\log r,
\quad6\log r,\quad12\log r.$$

Each left side scales by r. In each case its coefficient at a0 exceeds
the listed log-growth coefficient, so their difference increases for
`r>=1`. This proves all six rows for every a>=a0. In particular there is
no unjustified continuity argument across jumps of the chosen degree:
the bounds `k<=x`, `k+1<=x+1`, and `k_tail+1<=A(a+L)` already cover them.

### Uniformity to arbitrarily high energy and spin

For a fixed `a>=a0`, the tail conditions are (T5)--(T6) at `L=T`.
The derivatives of

$$\frac12\sqrt{aL}-6\log(a+L),\qquad
8\sqrt{aL}-\log(L+1)-11\log(a+L)$$

are positive for `L>=T>=10,a>=100`, as proved explicitly in the vacuum
note. Therefore the two tail rows imply (T3) and the selector reserve for
**every** future L, with either sign of spin and at a new-spin opening.
The final half-cell mass derivative is bounded below by (T7), so it exceeds
the one-unit endpoint mass requirement. The analogous initial endpoint
bound from Section 6 of that note also applies uniformly.

## 5. Closing the error invariant and the schedule conditions

The reference errors use at most `H/2` by Section 4. The sum of the full
initial errors is less than `H/8` by Section 3. At every later step,
`a>=100`, `L>=T>=10`, and `U<=a`. The rational-front completion cutoff

$$B=2+\max(U+2,u_{\rm front})$$

obeys `B<=2(a+L)`, and exceeds every earlier cell endpoint by the proved
schedule lemma. The `1/8` front uncertainty is included both here and in
the integer degree `ceil(K_*(a+u_front))`.
Equations (CG24)--(CG27) yield a full exterior relative error less than
`(1/64)(2+L)^(-4)`. The shell-count theorem bounds the entire sum by
`1/64`. Consequently the total error at every unprocessed point is at most

$$\frac12+\frac18+\frac1{64}=\frac{41}{64}<1$$

times H. This closes the invariant used by the tail moment lemma; it is
not an assumption about pointwise positivity at spin openings. Processed
continuous regions vanish by the exact completion identity. Retained
theta atoms remain a separate integer summand, and scalar zero-energy
atoms and reduced constants are not merged into ordinary densities.

For the requested sequence, (OP2) ensures `a_K>=a0` for every `K>=K0`.
The fixed value `epsilon=kappa/24` gives the requested asymptotic violation
inequality. Its finite strict threshold is also certified: `b>=b0>2`
implies `12kappa a>2+kappa`, hence

$$a>\frac{2+\kappa}{12\kappa}.$$

If the exact cell constructions and limiting spectrum are realized as
specified, all these members consequently have the fixed positive gap
`E>=max(kappa a_K,abs(J))` and the stated violation. The numerical
certificate does not itself realize those cells or produce their atoms.

## 6. Computation contract and reproducibility

The parameter certificate uses exact integers and rational arithmetic.
Square roots at a0 are either exact rationals from (OP13), or replaced by
a rational upper bound or a squared inequality. Logarithms are enclosed by
`1/2<log2<1` and bit-length comparisons. The verifier works with numbers
of a few thousand bits, rather than values such as `exp(4x0)`.
It records source hashes so a changed upstream bound cannot silently be
treated as the one reviewed here.

For any input integer `K>=K0`, the exact parameters a, b, T, U and initial
degree use ordinary integer arithmetic with finite bit length `O(log K)`.
Tail degrees use the specified rational front oracle. A power-of-two or
factored representation can describe larger family inputs without writing
all decimal digits, but every such representation must come with algorithms
for integer arithmetic and certified comparisons before being passed to
the construction. Compact notation is not permission to compare arbitrary
symbolic real expressions as though their sign were decidable.

Reproduce from the repository root:

```text
python3 notes/research/conjecture-d/construction/src/ordered_parameter_certificate.py
python3 notes/research/conjecture-d/construction/src/ordered_parameter_certificate.py --verify
```

The second command recomputes and compares the entire stored certificate,
including source hashes. A changed dependency or failed finite comparison
fails closed. The certificate records `numerical_parameters_certified=true`
and `counterexample_certified=false` as different claims.

## 7. Rigorous cost warning for this numerical instance

For the first sequence member `K0`,

$$a_0\le a_{K_0}<a_0+100/31,\qquad
k_{\rm init}=\lfloor a_{K_0}/2^{32}\rfloor=2^{68}.\tag{OP16}$$

This degree is approximately `2.95*10^20`; it is not a tractable matrix
dimension. More strongly, **every** positive quadrature for these strictly
positive degree-k moment functionals has at least `floor(k/2)+1` distinct
locations. Otherwise the product of the squared factors vanishing at all
locations would be a nonzero nonnegative polynomial of degree at most k
whose moment is zero, contradicting strict positivity. Thus each complete
initial cell requires at least `2^67+1` distinct exact locations, independent
of the particular compressed selector used.

The certified half-positive bound (I3)--(I4) applied to `p=1` also gives

$$M\ge\frac{e^{4x}}{4096(k+1)^3},\qquad
\log M>4x_0-219.\tag{OP17}$$

Here `log4096<12` and `log(k+1)<69` were retained. Since `log2<1`, a
direct binary representation of this one cell's exact integer mass alone
requires more than `4x0-219` bits, hence more than `10^20` bytes. Binary
multiplicities remove the exponential unit-node list, but at these
parameters even the binary integers and minimum number of distinct
locations are far beyond current resources.

A lazy description might avoid materializing these objects, but would need
a new representation and certified access algorithm for actual moments,
integer mass, and selected locations. Neither a small floating moment fit
nor writing `M=ceil(an integral)` supplies that algorithm or computes a
complete low-energy window. These estimates identify a practical obstacle;
they do not contradict the finiteness of the abstract selector algorithm.
