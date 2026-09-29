# Vacuum contour review

This independent review checks the mathematical enclosure used in [certificate.py](certificate.py) against [round 20](../source/round-20.md), equation (5). The enclosure identities and remainder bounds below, together with the completed continuous cover and replay, establish the six-shape vacuum-contour inequality on the stated strength box. This review does not establish the remaining ingredients of the full gap theorem.

## Completed certificate

The recorded [96-bit run](result.json) covers \(0.1355\leq r\leq0.137\), \(0\leq v\leq1\), and all independent strengths \(0.999n_l\leq\nu_l\leq1.001n_l\). It accepts all 4,115 leaves, with no pending cell after 8,229 node evaluations. Its maximum upper bound is below \(0.999716<1\).

The [160-bit replay](replay-160.json) reconstructs the exact partition from [the saved leaf list](result.cover.json), reevaluates every saved leaf, and also completes with 4,115 accepted leaves and no pending cell. Its maximum upper bound is enclosed by

\[
0.99971507702933793699076260973813122339334174760
\mathbin{\pm}2.93\times10^{-48}<0.999716.
\]

The replay enforces the deterministic binary subdivision tree. A missing leaf forces further subdivision until the saved maximum depth is exceeded; an extra or overlapping leaf remains unconsumed and causes failure. Independently, [a separate partition checker](verify_partition.py) converted all leaf endpoints to the common exact grid with 256 radial strips and 8,192 angular subdivisions, and verified that the angular intervals in every radial strip have consecutive endpoints from 0 to 8,192 without overlap or omission; [its recorded output](partition-check.json) confirms the exact cover and matching leaf hash. The source bounds are thus applied over a complete continuous rectangle, not merely at samples.

Both recorded runs use `python-flint` 0.9.0 and the reviewed source SHA-256 `a98c023a8722071359ba22fcb80065136bc043c54879aa8414a415a003fb7c0a`. The saved ordered-leaf SHA-256 is `a1cc1b888613cad1bd5f3e8f24777dcc3d0606f5a1a56be675c4f5c5c09e2b97`. The angular symmetry proved below extends the certificate to \(-1\leq v\leq1\), with the same positive upper bound.

## Exact coefficient

An additional independent reviewer checked all 294 retained coefficients, through degree 48 in each of the six shapes, using [a preserved independent checker](coefficient_check.py) with [recorded output](coefficient_check.json). An independent integer divisor sieve formed \(E_4\) and \(E_6\). The identity \((E_4^3-E_6^2)/1728=D\) matched both the logarithmic-derivative recurrence for \(D\) and repeated multiplication by the linear factors of its Euler product. Independently forming \((E_4^3-JD)^2+B^2D^2\) then matched every coefficient returned by `exact_coefficient()`.

The coefficient-list SHA-256, with the runner's JSON serialization, is `fa4dce0a6ade2d499765a52cda132fab60a6c3b4ed9cd17bedd66770a02b00c5`.

From this directory, the coefficient check and saved-cover replay can be reproduced with:

```sh
uv run --with python-flint==0.9.0 python coefficient_check.py
uv run python verify_partition.py
uv run --with python-flint==0.9.0 python certificate.py --precision 160 --verify result.cover.json --output replay-160.json
```

## Identity

Write \(x=r^2\), \(v=\cos\theta\), and \(P(q)=\sum_{i=0}^Nw_iq^i\), with real coefficients. Since

\[
\cos(2d\theta)-1=-2(1-v^2)U_{d-1}(v)^2,
\]

pairing the terms with indices \(i<j\) gives exactly

\[
\frac{|P(xe^{2i\theta})|^2-P(x)^2}{1-v}
=-4(1+v)\sum_{d=1}^N x^d
\left(\sum_{j=0}^{N-d}w_jw_{j+d}x^{2j}\right)U_{d-1}(v)^2.
\]

In particular, the negative sign and factor \(4\) in the source are correct. The quotient has the indicated continuous extension at \(v=1\), and vanishes at \(v=-1\).

## Analytic tail

The coefficient inequality \(\sigma_3(n)\leq\zeta(3)n^3<2n^3\) proves

\[
|E_4(q)|\leq E_R=1+480R\frac{1+4R+R^2}{(1-R)^4}
\quad (|q|=R).
\]

Also,

\[
|D(q)|\leq R\prod_{n\geq1}(1+R^n)^{24}
\leq R\exp\left(\frac{24R}{1-R}\right)<4R=D_R
\]

at \(R=1/20\). Therefore the stated

\[
M_R=E_R^6+2JE_R^3D_R+(J^2+B^2)D_R^2
\]

is a Cauchy majorant for the full analytic function \(W\), not merely for its truncated polynomial. With \(\zeta=x/R<1\), it implies the source bounds

\[
\sum_{i>N}|w_i|x^i i^k\leq T_k\qquad(k=0,1,2).
\]

The displayed formulas for \(T_1,T_2\) are conservative: after writing \(i=N+1+h\), one can use \(i\leq(N+1)(h+1)\) and sum the corresponding geometric moment. No asymptotic approximation is involved.

For any two indices,

\[
\left|\frac{\cos(2(i-j)\theta)-1}{1-v}\right|
\leq 4(i-j)^2.
\]

Consequently the source remainder

\[
8(P_0T_2+P_2T_0+2P_1T_1+T_0T_2)
\]

is valid. A sharper valid replacement is

\[
\boxed{8(P_0+T_0)T_2.}
\]

Indeed, in a polynomial-tail pair, \(0\leq i\leq N<j\) implies \((j-i)^2\leq j^2\), giving the cross contribution \(8P_0T_2\). For two omitted indices, summing over both orders gives at most \(8T_0T_2\). This also controls the removable angular endpoint at \(v=1\).

The real denominator must be enclosed using the full function:

\[
W(x)\in P(x)+[-T_0,T_0].
\]

The required positivity follows analytically from

\[
W(x)=(E_4(x)^3-JD(x))^2+B^2D(x)^2>0
\]

for \(0<x<1\) and \(B>0\). A numerical denominator enclosure must still certify a positive lower bound before division; theoretical positivity alone does not justify division by an interval containing zero. Squaring and multiplication must use interval arithmetic.

## Logarithm

Let

\[
a=\frac{|W(xe^{2i\theta})|^2-W(x)^2}{(1-v)W(x)^2},
\qquad y=1-v.
\]

The desired contribution is

\[
G(r,v)=\frac{(1+r)^2}{2r}f(a,y),
\qquad f(a,y)=\frac{\log(1+ay)}y,
\qquad f(a,0)=a.
\]

For \(y\geq0\) and \(1+ay>0\), \(f\) increases in \(a\) and decreases in \(y\). The latter follows from

\[
\partial_y f=\frac{ay/(1+ay)-\log(1+ay)}{y^2}\leq0.
\]

Thus, if an interval computation has established \(a\leq a_+\) and \(y\geq y_-\), a safe upper bound is \(f(a_+,y_-)\), taking the exact extension \(a_+\) when \(y_-=0\). For small nonzero arguments, an outward-rounded `log1p` evaluation avoids cancellation. This upper-only formula needs no lower bound on the complex modulus. A complex zero gives \(G=-\infty\), which cannot violate the desired upper inequality.

An alternative safe full interval enclosure writes \(f(a,y)=aH(ay)\), where \(H(t)=\log(1+t)/t\), \(H(0)=1\), and \(H\) is positive and decreasing on \((-1,\infty)\). Enclosing both endpoints of \(H\), then multiplying intervals, handles either sign of \(a\). It can require unnecessary subdivision when the argument interval extends below \(-1\); that is an enclosure limitation, not evidence against the contour inequality.

For strength intervals, an upper bound \(g_+\) contributes \(1.001n_lg_+\) if \(g_+\geq0\), and \(0.999n_lg_+\) if \(g_+<0\). Ordinary interval multiplication gives the same safe rule. Likewise, the positive prefactor \((1+r)^2/(2r)\) decreases over the vacuum radial range: its upper endpoint is used for a positive summed upper bound, and its lower endpoint for a negative one.

## Chebyshev range

The rigorous global derivative bound

\[
\max_{-1\leq v\leq1}|U_{d-1}'(v)|\leq\frac{d^3-d}{3}
\]

follows by expanding \(U_{d-1}\) as a sum of \(T_k\) with nonnegative coefficients and using \(|T_k'|\leq k^2\). Equality holds at \(v=1\). Evaluating \(U_{d-1}\) at a ball center and adding this bound times the interval radius therefore gives a valid enclosure. A subsequent square must include zero whenever the original interval crosses zero. Direct interval multiplication is safe, even if it produces a negative lower endpoint; clamping that lower endpoint to zero improves the enclosure.

The center recurrence is valid when every operation is outward rounded. Polynomial evaluation on the entire interval by a long recurrence remains safe but may overestimate substantially. All six shapes must share the same angular and radial cell, so their favorable and unfavorable bounds can be combined before comparing with \(1\).

## Coverage obligation

For each fixed strength vector, write \(S(r,v)=\sum_l\nu_lG_l(r,v)\). Real coefficients give the exact symmetry

\[
S(r,-v)=\frac{1-v}{1+v}S(r,v)\qquad(0\leq v<1).
\]

The multiplier belongs to \([0,1]\), so \(S(r,v)\leq1\) for \(0\leq v\leq1\) implies the claimed bound throughout \([-1,1]\). At \(v=-1\), the logarithm vanishes exactly and \(S(r,-1)=0\). The endpoint \(v=1\) is covered by the divided-difference extension above. If recording a maximum bound on the full angular interval, use at least the maximum of zero and the recorded bound for the positive half.

Exact rational initial endpoints followed by dyadic bisection preserve a complete cover of the specified radial slab and \([0,1]\). A successful run must have no pending cell and must accept every leaf solely through a proved outward-rounded bound below \(1\). Radial and angular cache entries are keyed by their respective dyadic interval coordinates, so reuse changes neither interval. To combine runs over several radial slabs, their recorded indices must cover every slab index exactly once with one common positive slab count. A partial run, a sample, or a maximum over only accepted leaves does not certify the full rectangle.
