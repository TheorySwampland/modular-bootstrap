# Periodic cost of a signed thermal polynomial

Date: 2026-10-23. Status: every two-slope periodic integer cut in a specified growing class of signed thermal polynomials is automatically satisfied by every actual positive-real modular spectrum. The class permits both signs and multiple integer response levels. Its resolution restriction depends on the polynomial degree times its amplitude range. Arbitrarily small amplitudes are included. This is an actual-spectrum obstruction, not a lower bound on a chosen majorant; it does not cover every physical crossing response.

The [entry](../ENTRY.md) was read in full. The proof uses the established [thermal filter-variance theorem](thermal-filter-variance.md), including its amplitude-preserving actual-input estimate. The arithmetic target is the [periodic modular count cut](periodic-modular-count-cut.md). New deductions await separate review. No gap bound changes.

## Statement

Fix $0<\kappa\le1$ and $\theta>0$, and put

$$
D_\theta=1+\theta+|\log\theta|.
\tag{1}
$$

Let $\nu$ be any actual positive-real modular primary measure at charge $c=12a+1$ with support

$$
E\ge\max(\kappa a,|J|),\qquad J\in\mathbb Z.
$$

Choose a real polynomial $p$ and a normalization shift $\beta$ satisfying

$$
p(0)=0,\qquad n=\deg p\ge1,\qquad 0\le\beta\le\kappa.
$$

Define its amplitude and integer range by

$$
A=\max_{0\le x\le1}|p(x)|>0,
\qquad M=\left\lceil\max(1,A)\right\rceil.
\tag{2}
$$

Let $\mathcal J\subseteq\mathbb Z$ contain at least one spin $J_0$ with $|J_0|\le a/2$. The set may consist of one row, a residue class, finitely many rows, or all rows. Set

$$
q(E,J)=\boldsymbol1_{J\in\mathcal J}
p\!\left(e^{-\theta(E/a-\beta)}\right),
\qquad d=\int q\,d\nu.
\tag{3}
$$

The zero constant term makes $q$ thermally integrable. The gap puts the polynomial argument in $[0,1]$, so $|q|\le A$. No restriction is imposed on the signs of the coefficients or on where $p$ changes sign.

Assume

$$
\boxed{(4M+2)n\le\frac{a}{1000D_\theta}.}
\tag{4}
$$

**Theorem.** For all sufficiently large $a$, with threshold depending only on $\kappa,\theta$, if $r=\{d\}\in(0,1)$ then

$$
\boxed{\int\pi_r(q)\,d\nu\ge1,}
\qquad
\pi_r(t)=\min\left(\frac{\{t\}}r,
\frac{1-\{t\}}{1-r}\right).
\tag{5}
$$

The conclusion is uniform over the actual real input, all polynomial coefficients, the shift $\beta$, the selected spin set, the source fraction $r$, and arbitrarily small $A$. If $A\ge1/2$, the stronger estimate

$$
\int\pi_r(q)\,d\nu\ge\frac14e^{14a}
\tag{6}
$$

holds for every $r\in(0,1)$, independently of whether it is the fractional part of $d$.

Condition (4) permits an amplitude growing with charge, as long as its integer range times the degree remains within the displayed linear budget. The coefficient is intentionally conservative and is inherited from the existing reserve. The result is a restriction on this new periodic mechanism, not an attempt to optimize an old gap constant.

## Actual reserve used in the proof

The thermal filter-variance theorem states that, for every real polynomial $F$ with

$$
F(0)=0,\qquad 0\le F\le1\text{ on }[0,1],\qquad
\deg F\le\frac{a}{1000D_\theta},
$$

one has on each actual row $|J|\le a/2$

$$
\int f(E)(1-f(E))\,d\nu_J(E)
\ge\left(\max_{[0,1]}F\right)e^{15a},
\qquad
f(E)=F\!\left(e^{-\theta(E/a-\beta)}\right).
\tag{7}
$$

The original proof retains the complete canonical vacuum and derives a positive moment reserve for the actual spectrum. It does not replace that spectrum by a continuous density. Its uniform amplitude factor is essential below.

## Integer zero polynomial

For an integer $M\ge1$, define

$$
H_M(t)=\frac{\displaystyle\prod_{k=-M}^{M}(t-k)^2}
{(2M+1)^{4M}}.
\tag{8}
$$

For $|t|\le M$, choose a nearest integer $k_0\in[-M,M]$. Every other factor has magnitude at most $2M+1$, so

$$
0\le H_M(t)\le\operatorname{dist}(t,\mathbb Z)^2
\le\frac14.
\tag{9}
$$

For every $r\in(0,1)$, both denominators in the definition of $\pi_r$ are at most one. Consequently

$$
\pi_r(t)\ge\operatorname{dist}(t,\mathbb Z)
\ge H_M(t),\qquad |t|\le M.
\tag{10}
$$

The halfinteger value is quantitatively nonzero:

$$
\begin{aligned}
H_M(1/2)
&=\frac{\frac14\prod_{k=1}^M(k^2-1/4)^2}
{(2M+1)^{4M}}\\
&\ge\frac14\frac{(3/4)^{2M}(M!)^4}{(3M)^{4M}}
\ge\frac14e^{-10M}.
\end{aligned}
\tag{11}
$$

Here $M!\ge(M/e)^M$. The logarithmic loss in the preceding line is $4+4\log3+2\log(4/3)<10$. The polynomial $H_M$ is even, so the same estimate holds at $-1/2$.

Suppose now that $A\ge1/2$. Continuity and $p(0)=0$ imply that $p$ takes the value $1/2$ or $-1/2$ on $[0,1]$. The composite polynomial

$$
F=H_M\circ p
$$

therefore obeys

$$
F(0)=0,\quad0\le F\le1/4,\quad
\deg F=(4M+2)n,\quad
\max F\ge\frac14e^{-10M}.
\tag{12}
$$

Apply (7) to $F$ on the selected central row $J_0$. All other selected rows add nonnegative periodic cost. Equations (10)–(12) give

$$
\int\pi_r(q)\,d\nu
\ge\int F\!\left(e^{-\theta(E/a-\beta)}\right)d\nu_{J_0}
\ge\frac14e^{15a-10M}.
\tag{13}
$$

Since $n\ge1$ and $D_\theta\ge1$, (4) implies $M<a/4000$. Thus $15a-10M>14a$, proving (6). This argument is uniform in the source fraction, including fractions exponentially close to zero or one. It also allows all crossings between the finitely many integer levels in the amplitude range.

## Small signed amplitude

When $A\le1/2$, the square of the normalized polynomial gives the required actual mass estimate. Put

$$
F=(p/A)^2.
$$

Its maximum is one, its constant term is zero, and its degree is $2n$, within the budget in (7). Since $|p|\ge p^2/A$ on $[0,1]$, the selected central row yields

$$
\int|q|\,d\nu
\ge A\int F\!\left(e^{-\theta(E/a-\beta)}\right)d\nu_{J_0}
\ge A e^{15a}.
\tag{14}
$$

The following signed-mass lemma converts (14) into a source-dependent periodic cut without losing an arbitrarily small amplitude.

**Lemma.** Let $\mu$ be any positive measure and let $q$ be real and integrable, with $|q|\le A\le1/2$ and

$$
\int|q|\,d\mu\ge4A.
\tag{15}
$$

If $d=\int q\,d\mu$ is nonintegral and $r=\{d\}$, then $\int\pi_r(q)\,d\mu\ge1$.

**Proof.** For $|q|\le1/2$, $\pi_r(q)\ge|q|$. Thus $|d|\ge1$ immediately gives a cost at least one. It remains to treat $0<|d|<1$.

First suppose $0<d<1$, so $r=d$, and put

$$
P=\int q_+\,d\mu,\qquad N=\int q_-\,d\mu,
\qquad P-N=d.
$$

If $d\ge A$, every positive response lies in the first branch, $\pi_d(q)=q/d$ on $q\ge0$. Hence the total cost is at least $P/d\ge1$.

If $0<d<A$, then for $0\le t\le A$,

$$
\pi_d(t)\ge\frac{t}{2A}.
\tag{16}
$$

For $t\le d$, this follows from $t/d\ge t/A$. For $t>d$, its other branch satisfies $(1-t)/(1-d)\ge1-A\ge1/2\ge t/(2A)$. Since $P\ge(P+N)/2$, equations (15)–(16) give cost at least $P/(2A)\ge1$.

Finally, if $-1<d<0$, set $c=-d$. The identity $\pi_{1-c}(t)=\pi_c(-t)$ reduces the assertion to the preceding positive-mean argument. This proves the lemma. $\square$

For sufficiently large $a$, (14) implies (15), proving (5) for every small amplitude. In particular, shrinking $A$ at an arbitrary charge-dependent rate cannot activate the periodic arithmetic test in this class. Cancellation between the positive and negative parts of $q$ was retained: the lemma uses the complete signed mean rather than assuming $q\ge0$.

## Consequence for a modular majorant

If an observable of the form (3) also has an exact swappable modular response representation, its source is $d=-A_1[C_a]$. Any full-domain modular majorant $w\ge\pi_r(q)$ then has complete vacuum budget

$$
-A_0[C_a]=\int w\,d\nu\ge1
$$

whenever a positive-real modular candidate with the proposed gap exists. It cannot give the strict budget below one required by the periodic integer certificate. The same conclusion applies to any valid upper estimate on the actual periodic cost.

Generic thermal polynomials are observables, not automatically crossing responses. In particular, the modular images of their sample temperatures must not be discarded to force a polynomial representation. The theorem does not assert that every finite physical evaluation or jet family belongs to (3)–(4). It gives a sufficient resolution obstruction for this explicitly defined observable class.

To escape it, a periodic scheme can use higher polynomial degree, a larger integer amplitude range, another thermal scale, a selected spin set with no covered central row, or a response outside the thermal-polynomial class. The theorem neither proves that those escapes succeed nor changes the sharp-gap bracket. It establishes that allowing signs and several integer contact levels alone does not remove the actual Cardy-core cost at the stated degree budget.
