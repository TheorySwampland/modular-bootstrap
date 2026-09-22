# Effective scheduling and complete modular-output tails

Status (13 September 2026): the scheduling, stabilization, and majorant lemmas
below are proved. Their application to a spectral instance is **conditional**
on a certified endpoint/node selector, the current-density invariant, and the
full quantitative completion estimate. This note supplies none of the missing
kernel, inverse, anchor, or parameter constants. It is not a counterexample
certificate. The imported review manuscript remains unchanged.

The dependencies are the review's equations `exact-local`, `full-exterior`,
`leading-bounds`, `current-invariant`, `budget`, and `direct-summability`.
All additional bounds here are proved directly; no new external theorem is
invoked. In particular, no exact comparison of arbitrary computable reals and
no test for equality of a node with a query boundary is assumed.

## 1. Rational upper-front schedule

Assume the finite initial stage has ended. In row $j\in\mathbb Z$, write
$L_j\ge |j|$ for its current computable front. The old initial endpoints are
at most $U+1$, where $U$ is a known rational parameter. An unopened row has
front $|j|$. Every tail step advances its row by a computable width in
$[1/2,1]$. Set the exact rational tolerance $h=1/8$.

A front oracle returns a rational $u_j$ with

$$L_j\le u_j\le L_j+h.$$

For determinism, use a fixed Cauchy name and the first enclosure meeting the
width requirement, with its upper endpoint. Cache this result until that row
advances. This takes finite time for every computable front. The oracle can
also return $\ell_j=u_j-h\le L_j$; its error is at most $h$.

At a step, obtain $u_0$, set $N=\lceil u_0\rceil$, and compare the finitely
many rational upper fronts for $|j|\le N$. Choose the least triple
$(u_j,|j|,j)$ in lexicographic order. New rows need only be represented lazily
by their known integer opening fronts. Every omitted row has
$L_j\ge |j|>N\ge u_0$, so it cannot beat the selected candidate. All
comparisons, including ties, are rational or integer comparisons.

**Approximate minimum lemma.** If the chosen front is $L$, then

$$L\le\min_jL_j+h.$$

Indeed, a row attaining the true minimum exists because $L_j\ge |j|$.
For a minimizing row in the candidate set, its upper certificate is at most
$\min_jL_j+h$. If a minimizer were omitted, the candidate in row zero would
already have smaller front, a contradiction. The least rational upper front
therefore has the stated property.

**Protection lemma.** Every earlier chosen tail front $L'$ satisfies
$L'\le L+h$. At the earlier time, the current row's front was no larger
than its present front $L$. Apply the approximate minimum lemma at that
earlier time. In particular, every earlier tail endpoint is at most
$L+1+h$.

Choose the rational completion cutoff

$$B=2+\max(U+2,u_j).$$

It exceeds the current endpoint $V\le L+1$, every earlier tail endpoint
$L+1+h$, and every initial endpoint $U+1$. Also

$$2+\max(U+2,L)\le B\le2+\max(U+2,L)+h.$$

Thus the review's exact low-output identity preserves all earlier atoms and
cleared regions. The same proof that $B=O(a+L)$ applies with the extra
explicit additive $h$. When numerical completion constants are finally
chosen, they must cover this enlarged rational cutoff; the old unspecified
constant is not itself a numerical certificate. No comparison with earlier
completion cutoffs is required.

If $U$ is supplied only as a computable real, fix one rational upper bound
$U^+\in[U,U+h]$ and use it in this formula. The upper inequality then gains
at most another $h$. The rational-parameter family uses exact rational $U$.

## 2. Explicit cell counts and a fixed error budget

For an integer $n\ge0$, at most $2n+1$ rows can have a front in
$[n,n+1)$. A single row has at most two such fronts, since it advances by
at least $1/2$. Therefore

$$\#\{\text{tail cells}:L\in[n,n+1)\}\le4n+2.$$

This count uses no ordering assumption. In particular,

$$\begin{aligned}
\sum_{\rm cells}(2+L)^{-4}
&\le\sum_{n=0}^\infty\frac{4n+2}{(n+2)^4}
 \le4\sum_{m=2}^\infty m^{-3}\\
&\le4\left(\frac18+\int_2^\infty x^{-3}\,dx\right)=1.
\end{aligned}$$

The explicit choice $c_{\rm bud}=1/64$ thus uses at most $1/64$ of
the allowed $1/8$ tail error budget. This is a certified budget coefficient;
it does **not** certify that an unknown $K_*$ achieves that budget.

If all future cell fronts satisfy $L\ge W\ge0$, set $n_0=\lfloor W\rfloor$.
The remaining sum of budget coefficients is at most

$$\boxed{\beta(W)=c_{\rm bud}\left[
\frac4{(n_0+2)^3}+\frac2{(n_0+2)^2}\right].}$$

This follows by extending the shell sum from $n_0$ and using
$\sum_{m=M}^\infty m^{-3}\le M^{-3}+1/(2M^2)$.

## 3. Finite-prefix stabilization with a stopping rule

Let the requested energy cutoff $R\ge0$ be rational. It is sufficient to
obtain

$$\ell_j>R\quad\text{for every integer }|j|\le\lfloor R\rfloor.$$

All other rows have $L_j\ge |j|>R$. This finite set of strict rational
inequalities is decidable. If it fails, at least one front has
$L_j\le R+h$, so the next selected front satisfies $L\le R+2h$.
Each unsuccessful iteration processes another cell in this bounded range.

For any rational $X\ge0$, the total number of tail cells with front
$L\le X$ is bounded by

$$\begin{aligned}
N(X)&=\sum_{j=-\lfloor X\rfloor}^{\lfloor X\rfloor}
       \big(\lfloor2(X-|j|)\rfloor+1\big)\\
&=(2m+1)(\lfloor2X\rfloor+1)-2m(m+1),\qquad m=\lfloor X\rfloor.
\end{aligned}$$

The $r$th front in a row is at least $|j|+(r-1)/2$. Hence the stopping
certificate is obtained after at most $N(R+1/4)$ tail steps counted from
the end of the initial stage (or that many additional steps from any later
state). This bounds the number of cells, **not** the runtime of the
conditionally available endpoint, inverse, or node algorithms.

Once the certificate holds, all future direct cell changes lie above $R$.
Every future completion cutoff exceeds its cell, so the exact low-output
identity makes each future *complete* correction zero on $E\le R$.
The window is therefore permanently stable. There are finitely many cells,
finitely many integer nodes in each, and finitely many retained theta atoms
in that window. Repeated nodes, including coincidences between adjacent
closed cells, are simply added with their integer multiplicities. Continuous
cell restrictions can use either endpoint convention: they have no endpoint
atoms. The retained theta measure is never part of those restrictions.

### Cutoffs intersecting node enclosures

Stabilization identifies finitely many exact atom definitions; it does not
make equality to an arbitrary real cutoff decidable. For a precision request
$\delta>0$, stabilize through $R+\delta$ and refine all relevant node energy
enclosures to width at most $\delta$. Return three lists:

* certified included: upper endpoint at most $R$;
* certified excluded: lower endpoint greater than $R$;
* boundary unresolved: lower endpoint at most $R$ and upper endpoint greater
  than $R$, with the exact defining equation and enclosure retained.

Every unresolved atom lies within $[R-\delta,R+\delta]$. An atom exactly at
$R$ is allowed to remain in this third list forever. No claim of a complete
closed-window membership list is made in its presence. The independent exact
theta summand can be classified by its own exact arithmetic when applicable.

Alternatively, find a certified separating rational cutoff
$R'\in(R,R+\delta)$. After stabilizing this larger interval, dovetail a
fixed enumeration of its rational points and successively finer enclosures
of the finite atom list. Accept the first rational point certified outside
every enclosure. A finite set cannot cover an open interval, and at a point
different from all atoms each strict separation is eventually certified.
Thus this search terminates. It produces a complete membership list at $R'$,
without silently replacing a requested cutoff $R$ by $R'$.

## 4. An explicit spin-edge thermal integral

Write

$$d\omega_0(E)=dE/E,\qquad
d\omega_j(E)=dE/\sqrt{E^2-j^2}\quad(j\ne0).$$

For $W>0$, $s>0$, define

$$\Psi(W,s)=\frac{e^{-sW}}{sW}
 +\frac{2\sqrt{\pi/s}\,e^{-sW/2}}{e^{s/2}-1}.$$

**Integral lemma.** The sum over all integer spins of the integral of
$e^{-sE}d\omega_j(E)$ on $E\ge\max(W,|j|)$ is at most $\Psi(W,s)$.

For the scalar row, $1/E\le1/W$ gives the first term. For $m=|j|\ge1$,
use $e^{-sE}\le e^{-sW/2}e^{-sE/2}$ on the domain and
$\sqrt{E^2-m^2}\ge\sqrt{2m(E-m)}$. Extending the remaining integral to
$E\ge m$ gives

$$e^{-sW/2}\int_m^\infty
\frac{e^{-sE/2}\,dE}{\sqrt{2m(E-m)}}
= e^{-sW/2-sm/2}\sqrt{\frac\pi{ms}}.$$

Sum over both signs, bound $m^{-1/2}\le1$, and sum the geometric series.
This treats the actual spin-edge singularity and scalar measure separately.

For $a,t,p>0$, let

$$\Phi_p(W;a,t)=\exp\left(\frac{p^2a}{2t}\right)\Psi(W,t/2).$$

Young's inequality $p\sqrt{aE}\le tE/2+p^2a/(2t)$ proves

$$\sum_j\int_{\max(W,|j|)}^\infty
 e^{-tE+p\sqrt{aE}}d\omega_j(E)\le\Phi_p(W;a,t).$$

In particular, $\Phi_p$ is explicit, finite for every $t>0$, and tends
effectively to zero as $W\to\infty$. The bound is deliberately loose.

## 5. Tail of the complete modular corrections

Assume $a\ge100$ and the certified quantitative hypotheses

$$0\le q^{(1)}_{a,j}(E)\le2e^{4\pi\sqrt{aE}},\qquad
|q_{\rm current,j}-q^{(1)}_{a,j}|\le H_a(E)=e^{7\sqrt{aE}}$$

at every unprocessed point. Also assume every completed tail correction
$\mathscr D_B(\nu)$ has exactly $\nu$ as its whole positive-energy output
below $B$, and full exterior numerator bounded by

$$c_{\rm bud}(2+L)^{-4}H_a(E),\qquad E>B.$$

Here **full exterior** includes both $R\sigma_\nu$ and the direct remote
scalar density $t\mathbf1_{[2B,3B]}\zeta_B/I_B$ in the review's
`full-exterior`. A bound on only $R\sigma_\nu$ does not meet this hypothesis.

Suppose the finite-prefix certificate proves every remaining front exceeds
$W\ge1$. For a future cell $I=[L,V]$ of width at most one,
$M=Q(I)=\mu(I)\le|\mu|(I)$. Exact nonnegative integer quadrature yields

$$\|\nu\|_t\le(1+e^t)\int_I e^{-tE}
(q^{(1)}+H_a)\,d\omega_j(E).$$

The cells are disjoint in each row except for ordinary-measure-null
endpoints. Consequently, the sum of their direct thermal norms is at most
$(1+e^t)[2\Phi_{4\pi}(W;a,t)+\Phi_7(W;a,t)]$.
Every future rational completion cutoff is at least $L+2>W+2$.
Combining the full exterior bound with the remaining budget gives the
following bound on *all future complete positive-energy outputs*:

$$\boxed{\mathcal E(W;a,t)=
(1+e^t)\big[2\Phi_{4\pi}(W;a,t)+\Phi_7(W;a,t)\big]
 +\beta(W)\Phi_7(W+2;a,t).}$$

The unprocessed continuum is included: its removal occurs in the direct
$-\mu|_I$ part of every future correction. The remote anchor is included in
the complete exterior term. Thresholds and vacuum changes are exactly zero
by hypothesis. Auxiliary reduced constants are never separately summed.
The retained higher theta atoms are an unchanged exact integer summand of
every finite stage and hence contribute zero to this difference tail.

For the finite-stage reduced function $F_N$, its positive-energy output is
$\sqrt y\sum_j\int e^{-2\pi yE+2\pi ijx}\,d\mu_j(E)$. On a compact set
with $0<y_{\min}\le y\le y_{\max}$, the function remainder is therefore at
most $\sqrt{y_{\max}}\mathcal E(W;a,2\pi y_{\min})$. One may use any
certified rational $0<t\le2\pi y_{\min}$ in its place. For the ordinary
partition function, multiply the measure remainder by a certified compact
upper bound for $|\eta(\tau)|^{-2}$. This last factor, and evaluation of the
finite-stage completed functions themselves, are separate evaluation tasks.

The effective tail proves uniform convergence on compact sets. As each
finite stage is exactly modular, its identities pass to the limit on a
compact set and its $S$- and $T$-images. Sample residuals play no role in this
argument. The conclusion remains conditional until the finite-stage
construction and its quantitative bounds are certified.

## 6. Executable rational certificates and limits

`src/schedule_bounds.py` implements the explicit cell counts and a completely
rational dyadic upper bound for $\mathcal E$. It uses $\pi<4$ (from
$\pi/4=\int_0^1(1+x^2)^{-1}dx<1$), $e^{t/4}-1\ge t/4$, and
$2<e<4$. Thus $4\pi$ is conservatively replaced by $16$, and

$$\Phi_p(W;a,t)\le
\frac2{tW}e^{p^2a/(2t)-tW/2}
 +\left(\frac8t\right)^{3/2}e^{p^2a/(2t)-tW/4}.$$

Each positive rational coefficient and exponential is bounded by a dyadic
power using exact integer arithmetic; large exponentials are never
allocated. The script searches for an integer cutoff proving a requested
$2^{-b}$ tail. Its dyadic envelope is nonincreasing in $W$, so doubling
followed by integer bisection terminates. No floating-point arithmetic or
transcendental library is trusted.

An independent arithmetic route in the verifier evaluates the same majorant
using $e^{-x}\le(1+x/256)^{-256}$ for $x\ge0$, an integer-square-root upper
bound, and $e^t<3^{\lceil t\rceil}$. It constructs an exact rational upper
bound and directly compares it to the requested tolerance. This is a second
arithmetic check, not a second certification of the conditional analytical
hypotheses. Inputs outside this optional check's stated range are explicitly
reported as unchecked by that route.

Run from the repository root:

```text
python3 notes/research/conjecture-d/construction/src/schedule_bounds.py --write notes/research/conjecture-d/construction/certificates/schedule-tail-example.json
python3 notes/research/conjecture-d/construction/src/schedule_bounds.py --verify notes/research/conjecture-d/construction/certificates/schedule-tail-example.json
```

The default arithmetic example takes $a=10000/31$ (the requested sequence's
$K=100$), $t=1$, and $80$ bits. It certifies a majorant calculation at these
inputs; it does **not** assert that $K=100$ satisfies the unproved construction
conditions. The embedded schedule test uses synthetic rational widths and is
labeled as such. It checks implementation combinatorics only.

The step bound is quadratic in the cutoff. Per-step row enumeration is at
most $2\lceil u_0\rceil+1$ rational upper-front requests. Caching avoids
recomputing unchanged enclosures; a heap with lazy row activation can reduce
comparison overhead, but is unnecessary for computability. Exact node
multiplicities may still be enormous. This implementation allocates neither
one variable per node nor any spectrum. Its certificate explicitly retains
all missing spectral hypotheses.
