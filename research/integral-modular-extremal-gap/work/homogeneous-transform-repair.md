# Scalar compensation in a homogeneous modular repair

Date: 2026-10-25. Status: a new quantitative restriction on an actual full modular repair, conditional on the analytic boundary-maximum inequality in the recent preprint cited below. It does not construct a higher-gap positive source. It shows that a charge-uniform polynomial bound on signed scalar counting forces the first compensating negative scalar level to approach the leading positive level. A fixed proportional empty negative band instead costs at least an exponential in the square root of the gap.

The [entry](../ENTRY.md) was read in full. The preceding [transform ceiling](integer-all-level-limit.md) requires a nonzero homogeneous thermal term. Here the input is stronger than a formal thermal term: the [coupled integer tail](coupled-integer-tail.md) produces differences of two positive integral spectra with the same complete vacuum, exact $S,T$ invariance, and polynomial total variation at each fixed charge. The estimate below quantifies an additional cost that a useful charge-uniform version of that coupling would have to pay.

## External analytic input

[Perlmutter, arXiv:2610.31413v1](https://arxiv.org/html/2610.31413v1), equation (3.18), bounds the first nonzero scalar frequency of a difference of modular spectra by a boundary maximum of its normalized Dirichlet series. We use this inequality as an external premise, without an independent audit. Its application requires the common light spectrum to cancel and the series to converge in the chosen right half-plane. The paper's separate asymptotic theorem additionally assumes a polynomial signed counting bound and a non-cancellation condition, equations (4.5)–(4.7). Its exceptional value is a pairwise scalar-gap qualification, equations (2.16)–(2.18). Appendix A, footnote 9, explicitly identifies large degeneracies in treated Chang–Liu–Ma examples as violating its logarithmic counting condition. No unconditional $1/12$ bound is imported here.

Precisely, let the normalized scalar series be $A(s)$, its leading frequency be $g>0$, and let $s_*=h+it_*$ maximize $|A(s)|/|s+1|$ on $\operatorname{Re}s\ge h>1$. The external inequality is

$$
g\le\exp\!\left(\operatorname{Re}F(s_*)+
\operatorname{Re}\frac1{s_*+1}\right),
\qquad
F(s)=2\psi(2s-1)-\log(8\pi^2)
+2\frac{\zeta'(2s)}{\zeta(2s)}+\frac1s+\frac1{s-1}.
\tag{HTR-1}
$$

Everything after this input is the deduction below. In particular, we use a line $h$ that may depend on the actual counting constant, rather than assume the paper's separate non-cancellation condition on a fixed line.

## Actual homogeneous input

Let $\mu^+,\mu^-$ be admissible integral spectra at the same charge, with identical vacuum modules and no nonvacuum primary of shifted energy $E\le0$. Their difference has no polar or threshold term. Its reduced modular function is

$$
\mathcal Z(x+iy)=\sqrt y
\sum_{J\in\mathbb Z}\int e^{-2\pi yE+2\pi iJx}
\,d(\mu^+-\mu^-)_J(E).
\tag{HTR-2}
$$

It is exactly invariant under $S$ and $T$, with no appeal to an approximate thermal completion. Absolute thermal convergence gives smoothness. On the fundamental domain it is square integrable: the compact part is bounded, and at the cusp the common vacuum has canceled and a positive shifted gap gives exponential decay.

Let its nonzero scalar difference be

$$
\nu=\sum_{E\ge g}a_E\delta_E,
\qquad a_g=m\ge1,
\qquad
A(s)=\sum_{E\ge g}a_E(E/g)^{1/2-s}.
\tag{HTR-3}
$$

Reverse the sign of the pair if necessary to make its leading coefficient positive. The coupled-tail examples with protected scalar multiplicities two and one have $m=1$ and $g=\kappa a$, for every fixed $0<\kappa\le0.142351$ and sufficiently large $a$.

Suppose the scalar coefficients are nonnegative below a threshold $B>g$. The first negative scalar level is an admissible choice of $B$; any smaller threshold above $g$ is also allowed. Set

$$
r=\frac Bg>1,
\qquad
S_B(X)=\nu([B,X]),
\qquad
|S_B(X)|\le K(1+X)^P\quad(X\ge B),
\tag{HTR-4}
$$

where $K\ge1$, $P\ge0$, and assume $g\ge1$. The exponent and constant are the actual ones for this pair. They need not be uniform in charge. The coupled-tail total-variation bound implies (HTR-4), but signed counting can have a smaller constant than total variation.

The fixed-charge polynomial variation of that construction also supplies absolute convergence of (HTR-3) in some right half-plane. Under the weaker counting assumption alone, the Abel representation below defines the convergent series for $\operatorname{Re}s>P+1/2$ in the external analytic setup. No polynomial bound follows merely from the two separate Cardy envelopes.

## Choosing a line from the counting constant

Split $A=A_{\mathrm e}+A_{\mathrm b}$ at $B$. The finite edge has nonnegative coefficients and contains the leading atom, hence

$$
A_{\mathrm e}(h)\ge1,
\qquad
|A_{\mathrm e}(h+it)|\le A_{\mathrm e}(h).
\tag{HTR-5}
$$

Put $M=2^PKg^P$. Since $g\ge1$, (HTR-4) implies $|S_B(gt)|\le Mt^P$ for $t\ge r$. Abel summation gives

$$
A_{\mathrm b}(s)
=(s-\tfrac12)\int_r^\infty S_B(gt)t^{-s-1/2}\,dt,
\tag{HTR-6}
$$

including the possible atom at $B$. The boundary term at infinity vanishes in $\operatorname{Re}s>P+1/2$. For $h>\max(1,P+1/2)$, the inequality $|s-1/2|\le|s+1|$ in that half-plane yields

$$
\sup_{\operatorname{Re}s\ge h}
\frac{|A_{\mathrm b}(s)|}{|s+1|}
\le\varepsilon_h,
\qquad
\varepsilon_h=
\frac{M r^{P+1/2-h}}{h-P-1/2}.
\tag{HTR-7}
$$

Choose the explicit charge-dependent line

$$
\boxed{
h=P+2+
\frac{\log[16(P+3)M]}{\log r}.}
\tag{HTR-8}
$$

Since $M\ge1$ and $(h+1)/(h-P-1/2)\le P+3$ for $h\ge P+2$, this gives

$$
(h+1)\varepsilon_h\le\frac1{16}.
\tag{HTR-9}
$$

The maximum of $|A(s)|/|s+1|$ is attained at some $s_*=h+it_*$. For the coupled examples this follows directly from absolute convergence on a sufficiently right line; more generally, (HTR-6) and the Riemann–Lebesgue lemma give decay as $|t|\to\infty$, uniformly on compact ranges of $\operatorname{Re}s\ge h$. For large real part, the normalized series tends to its finite leading coefficient while the denominator grows. The maximum principle then places the maximum on the boundary. If needed, take a line arbitrarily to the right of (HTR-8) and pass back by continuity; all estimates retain the displayed bounds in the limit.

Write $E_h=A_{\mathrm e}(h)\ge1$. Comparing the real point with the maximizing point gives

$$
\frac{E_h}{h+1}-\varepsilon_h
\le\frac{|A(h+it_*)|}{|h+1+it_*|}
\le\frac{E_h}{\sqrt{(h+1)^2+t_*^2}}+\varepsilon_h.
\tag{HTR-10}
$$

Using (HTR-9),

$$
\boxed{
\sqrt{(h+1)^2+t_*^2}
\le\frac87(h+1).}
\tag{HTR-11}
$$

Thus the required non-cancellation is obtained on a moving line, at a cost measured by $\log M/\log r$. It is not assumed on a fixed line, nor inferred from the integer value of the first coefficient alone.

## Counting cost of a positive scalar band

There is an absolute finite constant $C_\Gamma>0$ such that

$$
\exp\!\left(\operatorname{Re}F(h+it)
+\operatorname{Re}\frac1{h+1+it}\right)
\le C_\Gamma(h+1)^2
\tag{HTR-12}
$$

whenever $h\ge2$ and $\sqrt{(h+1)^2+t^2}\le(8/7)(h+1)$. Finiteness follows from the elementary digamma estimate $\operatorname{Re}\psi(z)\le\log|z|+O(1)$ on $\operatorname{Re}z\ge3$, the absolutely convergent logarithmic derivative of $\zeta(2s)$ there, and boundedness of the three rational terms. One may define $C_\Gamma$ as the supremum of the left side divided by $(h+1)^2$ on this region; no numerical optimization is needed.

Combining (HTR-1), (HTR-8), and (HTR-11) yields the main bound

$$
\boxed{
g\le C_\Gamma
\left[
P+3+
\frac{\log[16(P+3)2^PKg^P]}{\log(B/g)}
\right]^2.}
\tag{HTR-13}
$$

This is an estimate for the exact signed scalar count of a full homogeneous modular difference. It retains every spin through modularity and uses no scalar-only partition function. The complete vacuum has canceled between two vacuum-one spectra, rather than been replaced by its leading polar term.

If $\sqrt{g/C_\Gamma}>P+3$, (HTR-13) is equivalently

$$
\boxed{
K\ge
\frac1{16(P+3)2^Pg^P}
\left(\frac Bg\right)^{\sqrt{g/C_\Gamma}-P-3}.}
\tag{HTR-14}
$$

For a fixed exponent $P$ and fixed ratio $B/g>1$, the necessary counting constant grows at least as $g^{-P}\exp(c\sqrt g)$, with $c>0$. The same lower bound applies to any total-variation constant that implies (HTR-4). This is a restriction on a proposed uniform coupling estimate, not a stronger bound on the positive spectrum's primary gap.

At the other extreme, suppose a sequence of pairs has

$$
g=\kappa a,
\quad\kappa>0\text{ fixed},
\qquad P\text{ fixed},
\qquad K\le C a^b
\tag{HTR-15}
$$

for fixed $C,b$. Taking $B$ to be the first negative scalar level, (HTR-13) implies

$$
\log(B/g)=O\!\left(\frac{\log a}{\sqrt a}\right),
\qquad
\boxed{B-g=O(\sqrt a\log a).}
\tag{HTR-16}
$$

If there is no negative scalar coefficient at all, take the entire series as the positive edge. Its boundary maximum occurs at $t=0$, so (HTR-1) at any fixed convergence line gives a bounded $g$. In a family satisfying (HTR-15), choose the fixed line $h=P+2$; the positive series converges there because its own cumulative count is polynomial. Thus a negative scalar level must occur eventually when $g\to\infty$.

The caveat about the positive series in that last statement is essential: a polynomial bound only on an empty bulk would say nothing about the positive total count. The coupled-tail total-variation estimate supplies the required polynomial bound. For general pairs, (HTR-13) applies whenever a finite $B$ and (HTR-4) are available, without this additional conclusion about an absent negative part.

## Application to the coupled construction

The actual paired construction preserves scalar first-level multiplicities one and two at $g=\kappa a$. Its homogeneous difference therefore has a leading unit coefficient at $g$ and polynomial total variation in energy at each fixed charge. It supplies precisely the full modular object (HTR-2), including positive integral endpoints and a common complete vacuum.

It does not currently supply a charge-uniform exponent $P$, a charge-polynomial constant $K$, or a fixed proportional interval without negative scalar coefficients. Accordingly, neither the growth of $K$ alone nor a particular first negative energy is inferred for that existing pair. The new alternatives are concrete:

* A construction preserving a nonnegative scalar difference through $B=(1+\delta)\kappa a$, with fixed $\delta>0$ and fixed energy exponent, must pay the lower bound (HTR-14).
* A construction with fixed energy exponent and charge-polynomial signed count must create a negative scalar level within the window (HTR-16).
* Allowing the polynomial exponent to grow is another cost, and its effect remains explicit in (HTR-13).

In particular, first-level integrality does not by itself bound the Mellin non-cancellation ratio: opposite atoms can lie very close to the leading one. The present estimate permits that behavior. It quantifies why a macroscopic positive buffer and inexpensive homogeneous repair cannot be demanded simultaneously under the stated analytic premise.

## Relation to rigidity and thermal repair

The bound concerns the cumulative **difference** of two scalar spectra. It is not a statement that every single higher-gap spectrum violates a specified one-spectrum variance law, and it does not remove the exceptional-value qualification of the external paper's asymptotic theorem.

There is a simple independent check for a proposed continuous reference density. If a scalar level has multiplicity $d$, then on whichever cell of a covering contains it, the supremum of the cumulative counting discrepancy is at least $d/2$. The count jumps by $d$ while the reference integral is continuous; at a left boundary the one-sided supremum is at least $d$. Therefore large exact degeneracies cannot be hidden by moving cell boundaries. This explains directly why a bound proportional to the logarithm of a cell's reference mass can fail for a prepared integer reserve with exponentially large multiplicities. It is not necessary for the proof of (HTR-13).

For a full positive spectrum write its thermal nonvacuum transform as $P=W_a+H$, with $H(y)=y^{-1}H(1/y)$. Differences of two such $H$ are the thermal restrictions of (HTR-2). The new result constrains the scalar compensation in their exact $T$-compatible completion. It supplies an obstruction to an inexpensive repair with a long positive prefix, rather than a formal thermal solution whose angular completion has been omitted.

No higher-gap source is constructed in this note. The most concrete next target is an actual coupled repair in which the required nearby negative scalar levels are coordinated with an available positive base spectrum, while the remaining signed count and variation stay within a usable budget. The current fixed-charge coupling establishes the location-compatible support domination, but not the needed charge-uniform cost. The physical bracket is unchanged.
