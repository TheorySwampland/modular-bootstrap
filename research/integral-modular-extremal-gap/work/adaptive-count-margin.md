# Adaptive count margin and algebraic separation

Date: 2026-10-23. Status: a conditional arithmetic mechanism survives sparse real-charge tuning. An integer polynomial with no nonzero integer zero converts sufficiently accurate modular count predictions into a uniform exclusion. For two predictions in the ratio $\sqrt2$, the required absolute scale is the inverse count, and Pell approximants show that this scale is sharp. The corresponding contact and vacuum data can be interpolated by finite physical modular functionals at each charge, but a favorable complete exposing budget is not established. Exact response-adjustment geometry also shows why choosing a halfinteger vacuum prediction is not a free source of arithmetic margin.

The [entry](../ENTRY.md) was read in full. The target remains the sharp asymptotic gap, with the physical bracket unchanged. This note develops the charge-dependent opening left by [charge tuning](charge-tuning-count.md), using the actual pointwise comparison framework of [modular contact stability](modular-contact-count-stability.md). The new deductions await separate review.

## From transition uncertainty to an integer box

Let $0\le f_j\le1$ be finitely many thermally integrable filters on the complete primary domain

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
$$

For an integral spectrum put

$$
S_j=\int f_j\,d\mu,\qquad
U_j=\int f_j(1-f_j)\,d\mu.
$$

Suppose actual modular functionals give complete, absolute bounds

$$
|S_j-d_j|\le\epsilon_j,\qquad U_j\le u_j<\frac14.
\tag{1}
$$

All vacuum terms, spin rows, and thermal tails are included in (1). The localized quadratic counting criterion gives

$$
\operatorname{dist}(S_j,\mathbb Z)
\le h(u_j),\qquad
h(u)=\frac{1-\sqrt{1-4u}}2\le2u.
\tag{2}
$$

Indeed, if $\delta=\operatorname{dist}(S_j,\mathbb Z)\in[0,1/2]$, then $\delta(1-\delta)\le U_j$. Inverting the increasing function on that interval proves (2).

Consequently there is a vector $n\in\mathbb Z_{\ge0}^m$ such that

$$
|n_j-d_j|\le r_j,
\qquad r_j=\epsilon_j+h(u_j).
\tag{3}
$$

The nearest integer to $S_j\ge0$ can be chosen nonnegative. Thus the arithmetic consequence of several count certificates is that the explicit box

$$
\mathcal B(d,r)=\prod_j[d_j-r_j,d_j+r_j]
\tag{4}
$$

must meet the nonnegative integer lattice. This is a necessary condition, not a claim that an integer vector in the box determines an admissible spectrum.

## Integer polynomial certificate

Let $P\in\mathbb Z[X_1,\ldots,X_m]$. Assume that no nonnegative integer vector in $\mathcal B(d,r)$ is a zero of $P$. Let $L_j$ be a bound for $|\partial_jP|$ throughout that box. Then every integral candidate obeys

$$
\boxed{1\le |P(d)|+\sum_jL_jr_j.}
\tag{5}
$$

To prove this, choose the integer vector in (3). Its polynomial value is a nonzero integer, hence has absolute value at least one. The line segment from $d$ to $n$ lies in the box, so the mean value bound gives

$$
1\le|P(n)|\le|P(d)|+\sum_jL_j|n_j-d_j|.
$$

This proves (5). In particular, an exact nonlinear relation $P(d)=0$ can supply an arithmetic exclusion even when there is no nonzero integer affine relation among the $d_j$. An approximate relation also suffices if its complete residual $|P(d)|$ is retained in (5).

The integer-zero hypothesis is essential. For example, $P(X,Y)=Y-X^2$ vanishes at infinitely many positive integer points, so the identity $d_2=d_1^2$ alone cannot yield this conclusion. The statement is useful when the relevant part of the algebraic locus avoids the integer lattice.

### A uniform inverse-count margin

Take

$$
d_1=T,\qquad d_2=\sqrt2\,T,\qquad T\ge1,
\tag{6}
$$

and $P(X,Y)=Y^2-2X^2$. This polynomial has no integer zero except $(0,0)$. If both radii in (3) satisfy

$$
\boxed{r_j\le\frac1{8T},\qquad j=1,2,}
\tag{7}
$$

then the box excludes the origin and every integral candidate is impossible. In fact, writing $r=1/(8T)$,

$$
\begin{aligned}
|n_2^2-2n_1^2|
&\le2\sqrt2\,T r+r^2+4Tr+2r^2\\
&\le\frac{4+2\sqrt2}{8}+\frac3{64T^2}
<\frac{59}{64}<1.
\end{aligned}
\tag{8}
$$

But $n_1\ge1$, so the left side is a nonzero integer. This is a contradiction. A convenient sufficient version of (7) is

$$
\boxed{\epsilon_j+2u_j\le\frac1{8T}.}
\tag{9}
$$

For the contact certificate with a common nonnegative response $W$, complete vacuum budget $B$, and comparisons

$$
|q_j-f_j|\le C_{0j}W,
\qquad f_j(1-f_j)\le C_{1j}W,
$$

one has $\epsilon_j=C_{0j}B$ and $u_j=C_{1j}B$. Thus (9) is the explicit sufficient modular target

$$
\boxed{(C_{0j}+2C_{1j})B\le\frac1{8T},\qquad j=1,2,}
\tag{10}
$$

together with the exact full-vacuum source relation (6). Equation (10) already implies $u_j<1/4$. Different exposing responses can also be used, with their own products in (1).

If $1\le T(a)\le M e^{\sigma a}$, then a uniform estimate

$$
\epsilon_j(a)+2u_j(a)=O(e^{-(\sigma+\delta)a}),\qquad\delta>0,
\tag{11}
$$

implies exclusion at every sufficiently large real charge. It does not need a fixed positive distance of the predictions from the integers. It requires the full absolute error and transition cost to beat the inverse-count scale.

### Sharpness of the scale

Define positive integers $m_k,n_k$ by

$$
m_k+n_k\sqrt2=(1+\sqrt2)^{2k+1}.
$$

Taking the conjugate gives $m_k^2-2n_k^2=-1$, and therefore

$$
\sqrt2\,n_k-m_k
=\frac1{\sqrt2\,n_k+m_k}
\asymp\frac1{n_k}.
\tag{12}
$$

At $T=n_k$, the first prediction in (6) is exactly integral and the second is within a constant times $1/T$ of an integer. Conversely, (8) proves that the two predictions cannot both be within $1/(8T)$ of integers. Thus the simultaneous lattice-distance scale is of order $1/T$ along a sparse sequence.

For $T=e^{\sigma a}$, these are allowed real charges $a_k=\sigma^{-1}\log n_k$. They explain precisely why the qualitative recurrence theorem is consistent with (10): the trajectory approaches the integer lattice but cannot approach faster than its algebraic separation scale. An uncertainty decaying more slowly than $e^{-\sigma a}$ can still conceal the Pell subsequence. This sharpness statement concerns the predicted vector and does not assert that a modular spectrum exists at any $a_k$.

### Higher algebraic degree

Let $\alpha$ be a real irrational algebraic number of degree $D\ge2$, with primitive irreducible integer polynomial $p$. Its homogenization

$$
P(X,Y)=X^D p(Y/X)
\tag{13}
$$

is an integer polynomial whose only integer zero is $(0,0)$. For $X\ne0$, a zero would make $Y/X$ a rational root of $p$; for $X=0$, the leading coefficient of $p$ forces $Y=0$.

At $d=(T,\alpha T)$, $T\ge1$, one has $P(d)=0$. On a box of bounded relative width around this ray, its gradient is bounded by $C_{p,\alpha}T^{D-1}$. Hence (5) gives an explicit positive constant $c_{p,\alpha}$ such that

$$
\max_j\operatorname{dist}(d_j,\mathbb Z)
\ge c_{p,\alpha}T^{1-D}.
\tag{14}
$$

For example, write $p(z)=\sum_{\ell=0}^Da_\ell z^\ell$ and set $R=\max(3/2,|\alpha|+1/2)$. On the normalized box around the nearest integer vector, $|\partial_XP|+|\partial_YP|\le D R^{D-1}\sum_\ell|a_\ell|$. Thus one may take $c_{p,\alpha}=[D R^{D-1}\sum_\ell|a_\ell|]^{-1}$ in (14). The same scale gives a sufficient modular error target through (1)–(5). No optimal approximation exponent is asserted for $D>2$.

## Vacuum-augmented contact interpolation

The algebraic relation is compatible with finite physical interpolation at a fixed charge. This does not imply compatibility with a small exposing budget.

Fix $a>0$, $g>0$, and finitely many distinct positive-energy contacts $(E_i,J_i)\in\Omega_g$. Let $K_{E,J}$ and $C_a$ be the complete crossing columns and vacuum from the contact-stability note. For any finite set of prescribed contact energy derivatives and any real number $d$, there exists a finite real physical-evaluation functional $A$ such that

$$
A[\partial_E^kK_{E_i,J_i}]=v_{ik},\qquad
-A[C_a]=d.
\tag{15}
$$

All evaluation points may be chosen in any prescribed nonempty open subset of the upper half-plane. At most one more real evaluation coordinate than the number of contact conditions is needed.

To prove this, add $C_a$ to the independent finite family of positive-energy crossing columns and derivatives. Suppose a linear combination of this enlarged family vanishes. Before taking its crossing difference, the associated function has the form

$$
F(\tau)=\sqrt y\left[c_0V_a(\tau)
+\sum_{i,k}c_{ik}(-2\pi y)^k e^{-2\pi E_i y+2\pi iJ_i x}\right]
\tag{16}
$$

and is $S$-invariant. If $c_0\ne0$, then on $\tau=iy$ the numerator of $F$ is analytic at $y=0$, whereas $F(i/y)$ has the uncancelled leading term

$$
c_0y^{-1/2}e^{2\pi a/y}(1-e^{-2\pi/y})^2.
$$

All positive-energy terms in $F(i/y)$ decay exponentially. This contradicts $F(iy)=F(i/y)$ as $y\downarrow0$. Thus $c_0=0$. The finite-column independence already proved in the contact note then gives all $c_{ik}=0$. Real analyticity and finite-dimensional evaluation duality establish (15).

For the pair (6), one can therefore prescribe the zero-or-one values and zero first derivatives of two contact filters while imposing their respective full-vacuum predictions $T$ and $\sqrt2T$. The interpolation matrix now includes the complete column $C_a$; its inverse norm and all resulting response constants must be included in (10). With points inside the same thermal lens, the full-spin response tail bounds from the contact note continue to apply.

This also permits a prescribed source of $1/2$ at a fixed charge. Neither possibility is a free arithmetic contradiction: the interpolation coefficients, global comparison errors, and exposing budget can be arbitrarily expensive. Source interpolation alone says nothing about those products.

A particularly unhelpful implementation would set $q_2=\sqrt2q_1$ identically. Exact contact matching would require two values in $\{0,1\}$ to be in this ratio, so both values would be zero at every contact. A useful ratio must instead come from two genuinely different responses. Their difference

$$
r=q_2-\sqrt2q_1
$$

has zero full-vacuum source but nonzero prescribed contact values, such as $1$ on contacts selected only by the second filter and $-\sqrt2$ on those selected only by the first. The desired mechanism is an approximately forced ratio between two localized masses. It is not an exact discrete-valued response on an energy interval and is therefore outside the earlier finite-response rigidity theorem.

## Exact cost of adjusting a response

There is a useful way to retain the complete count budget while changing the nominal source. Suppose a common nonnegative response $W$ has $B=\int W\,d\mu>0$, and a response $q$ satisfies $\int q\,d\mu=d$. Assume

$$
z=\frac{f-q}{W},\qquad t=\frac{f(1-f)}W
\tag{17}
$$

are bounded on $W>0$, with $f=q$ and $f(1-f)=0$ on $W=0$. The original pointwise contact comparisons imply these conditions. Put $\alpha=\inf z$ and $\beta=\sup z$. Then the sharp enclosure from these range data alone is

$$
S\in[d+B\alpha,d+B\beta].
\tag{18}
$$

Under the adjustment $q\mapsto q+\lambda W$, the exact source changes to $d+\lambda B$ and $z$ changes to $z-\lambda$. Both endpoints in (18) are unchanged. Choosing $\lambda=(\alpha+\beta)/2$ merely centers the smallest symmetric enclosure of this same interval. Choosing a halfinteger nominal source cannot improve its distance from the integer lattice.

For additional actual responses $h_j=W\psi_j$ with bounded $\psi_j$ and complete sources $d_j=\int h_j\,d\mu$, define

$$
v_j=d_j/B,\qquad d\nu=W\,d\mu/B.
$$

Then $\nu$ is a probability measure, $\mathbb E_\nu\psi=v$, and

$$
S=d+B\mathbb E_\nu z,\qquad U=B\mathbb E_\nu t.
\tag{19}
$$

Let $K$ be the compact convex hull of the closure of the bounded range

$$
\{(\psi(E,J),z(E,J),t(E,J)):W(E,J)>0\}.
\tag{20}
$$

Every candidate pair $(S,U)$ belongs to the affine image of the slice of $K$ at $\psi=v$. An empty slice already excludes the positive-real class. This is exact for the bounded normalized moment relaxation represented by $K$; not every point of that relaxation is asserted to arise from a full modular spectrum.

If only the count interval is retained, its endpoints have the exact dual formulas

$$
\begin{aligned}
\alpha(v)&=\sup_\lambda\left[\lambda\cdot v+
\inf_{W>0}(z-\lambda\cdot\psi)\right],\\
\beta(v)&=\inf_\lambda\left[\lambda\cdot v+
\sup_{W>0}(z-\lambda\cdot\psi)\right].
\end{aligned}
\tag{21}
$$

They follow by separation of the compact convex set from points directly below or above its slice. The extremizing coefficients need not exist. The optimal interval is $d+B[\alpha(v),\beta(v)]$. Thus adapting coefficients within an unchanged response span does not add information; a smaller interval requires genuinely additional bounded moments or a stronger pointwise range estimate.

Retaining $t$ jointly can be better than replacing the slice by independent upper bounds. For example, with no auxiliary $\psi$, if for one integer $k$ and some $\eta>0$

$$
Bt(E,J)+[d+Bz(E,J)-k][d+Bz(E,J)-k-1]
\le-\eta
\tag{22}
$$

holds on the full domain $W>0$, convexity and Jensen give

$$
U+(S-k)(S-k-1)\le-\eta,
$$

contradicting the integral counting inequality. No contribution on $W=0$ was discarded: the assumptions in (17) make its contributions to $S-d$ and $U$ zero.

An abstract illustration is $B=1$, $d=0$ and a normalized range contained in the line segment joining $(z,t)=(1/10,2/25)$ and $(1/2,6/25)$. The quadratic in (22), with $k=0$, equals $-1/100$ at both endpoints and is convex, so it is negative throughout the segment. The separate rectangle $S\in[1/10,1/2]$, $U\le6/25$ does not exclude. These are geometric data only, not a claimed physical modular certificate. This refinement optimizes the existing counting criterion and connects to its three-functional chord bound.

## Remaining physical target

The algebraic certificate (5), and concretely (10), provides a way to survive every sparse real-charge sequence without a noninteger constant affine source. The Pell calculation fixes its necessary accuracy scale. Vacuum-augmented interpolation shows that finite response algebra is not itself the obstruction, while (18)–(21) rule out a free margin from merely moving the nominal source inside a fixed error interval.

The unresolved task is to force the required approximate contact-mass relation with the complete modular comparisons. For the quadratic example with counts of size $e^{\sigma a}$, the exposing budget times curvature, interpolation, and full-spin tail constants must be smaller than order $e^{-\sigma a}$. No such family has been constructed. The accepted finite integral crossing witnesses continue to obstruct certificates confined to their solved jet block, regardless of how their sources are interpolated. A new large-charge count certificate or admissible improved-gap sequence is still needed to change the physical bracket.
