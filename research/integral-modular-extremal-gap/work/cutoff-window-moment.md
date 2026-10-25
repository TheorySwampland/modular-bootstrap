# Moment rank of simultaneous cutoff cancellation

Exact cancellation of every tilted Bessel window at several cutoffs, including prescribed cutoff derivatives, imposes separate energy and spin moments. For a compact parity-even response on integer-spin rows, $N$ cutoff conditions counted with derivative multiplicity force

$$
\int E^pJ^{2q}\,d\mu=0\qquad(p,q\ge0,\ p+q\le N-1).
\tag{CWM-1}
$$

If the response uses at most $N$ distinct absolute-spin values, the same constraints bootstrap to every polynomial moment, and the response is zero. Thus a nonzero exact design requires more than $N$ distinct absolute-spin rows. This includes $N$ distinct cutoff values, derivatives of orders $0,\ldots,N-1$ at one cutoff, or a mixture of these data. Independently of spin quantization, cancellation of the entire channel on any open cutoff interval forces the response to vanish. With parity-even windows, the conclusion concerns its parity-even part.

These are restrictions on exact compact band-response designs. They do not exclude exponentially accurate nonzero pairings, finite families with enough spin rows, or complete modular repairs whose exterior supplies the window pairing. No useful inverse-energy upper bound or positive initializer is obtained.

The [entry](../ENTRY.md) was reread in full. The exact window and Fourier formulas used below are established in [angular window moments](angular-window-moment.md) and [the integer-row transform](integer-window-transform.md). The construction in [integer-row repair](integer-window-repair.md) cancels one cutoff and is consistent with the result. Its [finite radial jet extension](finite-radial-window-jet.md) supplies a different response for each prescribed finite order; the all-order consequence below does not contradict that statement. The new deductions have not received independent review.

## Response and exact channel

Fix the accepted order $n=32$ and put

$$
\lambda=4\pi,\qquad \nu=n+1,\qquad q=n+\frac32.
\tag{CWM-2}
$$

Let $\mu$ be a finite real signed measure with compact support in the physical cone and separated from its spin edge:

$$
E\ge |J|+\epsilon\qquad\text{on }\operatorname{supp}\mu,
\qquad \epsilon>0.
\tag{CWM-3}
$$

The separation and all compactness assumptions are at fixed charge; their constants need not be uniform in a charge family. For the finite-cutoff moment theorem, assume integer spin and parity evenness. For arbitrary $\mu$ paired only with parity-even windows, replace it throughout by its even part
\[
\mu^{\mathrm{ev}}=\tfrac12(\mu+\mathcal R_*\mu),\qquad \mathcal R(E,J)=(E,-J).
\]
This replacement is exact for all such tests. In particular, a nonzero parity-odd response is not excluded by an even-window argument.

For $C>0$ and $-1<u<1$, set

$$
B=C\sqrt{1-u^2},\qquad
E_u=\frac{E+uJ}{\sqrt{1-u^2}},\qquad
v_{C,u}=C^2(1-u^2)-C(E+uJ),
\qquad p_C=C^2-CE+\frac{J^2}{4}.
\tag{CWM-4}
$$

The full tilted window is the accepted normalized difference of its compact term and its entire term. The latter, apart from its nonzero parameter factor $B^\nu$, is

$$
F_\nu(v)=v^{-\nu/2}I_\nu(\lambda\sqrt v)
=\sum_{k\ge0}\frac{(\lambda/2)^{\nu+2k}v^k}{k!\,\Gamma(\nu+k+1)}.
\tag{CWM-5}
$$

Assume the full tilted pairing vanishes for every finite real tilt at a cutoff $C$. By parity, this is equivalent to using the unsymmetrized window on the even measure. Near $u=1$, the compact term vanishes on the whole response support: indeed $E+uJ\ge E-|J|\ge\epsilon$, so $v_{C,u}<0$ whenever $C(1-u^2)<\epsilon$. The exact normalized identity therefore gives

$$
\mathcal D_C(u):=\int F_\nu(v_{C,u})\,d\mu=0
\tag{CWM-6}
$$

on a real open interval. The function $\mathcal D_C$ is entire in $u$, by compact support and (CWM-5), and hence vanishes identically. This step uses the actual full window, without analytically continuing its compact term.

The Fourier identity from the cited angular-moment note then gives

$$
H_C(\xi):=\int e^{i\xi J/2}
{}_0F_1\!\left(;q;\frac{p_C(\lambda^2-\xi^2)}4\right)d\mu=0
\qquad(\xi\in\mathbb C).
\tag{CWM-7}
$$

The derivation first gives zero on $-\lambda<\xi<\lambda$; compact support makes $H_C$ entire and supplies the continuation. The Fourier formula extends to negative $p_C$ by its entire dependence on that parameter. Thus these deductions do not require the response support to lie inside every tested cutoff. Alternatively, one may assume that common interior support and use the original Fourier formula directly.

The edge separation is used only to extract the entire channel from the full window. If the entire-channel cancellation (CWM-6) or (CWM-7) is imposed directly, the remaining moment and uniqueness arguments also apply to compact measures touching the physical spin edge.

## Triangular endpoint relation

Integer spin gives $e^{i\lambda J/2}=e^{2\pi iJ}=1$. Write $z=J^2$ and expand (CWM-7) at $\xi=\lambda+s$. Parity replaces the exponential by $\cos(sJ/2)$. The exact series is

$$
H_C(\lambda+s)
=\int\cos(sJ/2)
\sum_{k\ge0}
\frac{p_C^k(-\lambda s/2-s^2/4)^k}{k!(q)_k}\,d\mu.
\tag{CWM-8}
$$

Give $E$ and $z$ degree one. Since $p_C=C^2-CE+z/4$, a term containing $p_C^kJ^{2\ell}$ has degree at most $k+\ell$. In the coefficient of $s^r$, the only term of degree $r$ has $k=r$, $\ell=0$, and uses only the linear term in $-\lambda s/2-s^2/4$. Every other term has degree at most $r-1$: if it uses $j$ quadratic factors, then
\[
r=k+j+2\ell,
\qquad k+\ell=r-j-\ell<r
\]
unless $j=\ell=0$ and $k=r$.

Consequently, if all moments $\int E^p z^q\,d\mu$ of degree below $r$ vanish, the endpoint relation $H_C^{(r)}(\lambda)=0$ reduces to

$$
0=\frac{(-\lambda/2)^r}{(q)_r}\int p_C^r\,d\mu,
\qquad
\int(-CE+z/4)^r\,d\mu=0.
\tag{CWM-9}
$$

The second equality removes the constant $C^2$ using the same lower-degree induction. At degree zero, $H_C(\lambda)=0$ gives $\int d\mu=0$, starting that induction.

## Cutoff value and derivative

Let $C_1,\ldots,C_s$ be distinct positive cutoffs with positive integer multiplicities $m_1,\ldots,m_s$, and put

$$
N=\sum_{i=1}^{s}m_i.
\tag{CWM-17}
$$

Assume the same response annihilates every tilted full window and its cutoff derivatives of orders $0,\ldots,m_i-1$ at $C_i$. The derivatives hold the physical point $(E,J)$ and tilt parameter $u$ fixed. They may be ordinary pairings or the weak tilt-distribution jets used in the cited finite radial-jet construction.

This hypothesis implies the corresponding entire-channel jets

$$
\left.\partial_C^k\mathcal D_C(u)\right|_{C=C_i}=0,
\qquad
\left.\partial_C^kH_C(\xi)\right|_{C=C_i}=0,
\qquad 0\le k<m_i.
\tag{CWM-18}
$$

To justify the implication, choose a neighborhood of each $C_i$ and an interval of $u$ near one where the compact window term vanishes uniformly on the response support. Its cutoff derivatives vanish there as well, including weak turning distributions. The remaining parameter factor and normalization multiplying $\mathcal D_C$ are analytic and nonzero. Induction on the derivative order therefore extracts the jets of $\mathcal D_C$ on that interval. Each such jet is entire in $u$, so it vanishes for every $u$.

The Fourier representation of $\mathcal D_C(u)$ has phase $e^{iCu\xi}$ and a fixed nonzero weight on $-\lambda<\xi<\lambda$, multiplying $H_C(\xi)$. Differentiating in $C$, all phase-derivative terms contain lower cutoff derivatives of $H_C$. Induction and Fourier uniqueness therefore give the second assertion in (CWM-18), first on that real frequency interval and then everywhere by analyticity. This also accounts for the cutoff dependence of the Fourier coordinate; it is not held fixed silently.

Suppose lower-degree moments have vanished in the induction leading to (CWM-9). Those moments are numbers independent of $C$, so their contribution and every cutoff derivative are identically zero. Consequently (CWM-18) makes the polynomial

$$
\sum_{j=0}^{r}\binom rj(-C)^{r-j}4^{-j}
\int E^{r-j}z^j\,d\mu=0.
\tag{CWM-10}
$$

vanish at each $C_i$ to multiplicity at least $m_i$. For $r\le N-1$, its degree is at most $r<N$, so these $N$ zeros counted with multiplicity force every coefficient to vanish. Induction on $r$ proves (CWM-1). No asymptotic estimate or separation lower bound between the distinct nodes enters this fixed-charge conclusion. The case $m_i=1$ recovers the distinct-cutoff theorem.

For example, two distinct cutoff values, or the value and first cutoff derivative at one node, force

$$
\int d\mu=\int E\,d\mu=\int J^2\,d\mu=0,
\tag{CWM-11}
$$

and any mixed data of total multiplicity three force in addition

$$
\int E^2\,d\mu=\int EJ^2\,d\mu=\int J^4\,d\mu=0.
\tag{CWM-12}
$$

These are signed moments. By themselves they do not say that the positive and negative parts vanish. They require a proposed donor to balance energy and spin separately, beyond the single-cutoff parabolic-depth moment.

## Finite spin support forces uniqueness

Assume the even response uses $M$ distinct values $z_1,\ldots,z_M$ of $J^2$, and that the total cutoff multiplicity $N$ in (CWM-17) satisfies $N\ge M$. Compact support on integer rows guarantees $M<\infty$. On the support,

$$
\prod_{j=1}^{M}(z-z_j)=0.
\tag{CWM-13}
$$

This relation reduces every power $z^k$ with $k\ge M$ to a polynomial of degree at most $M-1$.

Suppose inductively that all moments of degree below $r$ vanish. In a moment $\int E^{r-j}z^j\,d\mu$ with $j\ge M$, relation (CWM-13) reduces every term to degree at most $r-1$, so that moment is already zero. The only potentially nonzero terms in (CWM-10) have $0\le j\le\min(r,M-1)$. Dividing by $(-C)^r$ gives a polynomial in $1/C$ of degree at most $M-1$. Multiplication by this nonzero factor and the analytic change of variable $C\mapsto1/C$ preserve the zero multiplicities at the positive nodes. The polynomial therefore has at least $N\ge M$ zeros counted with multiplicity, so every coefficient is zero. The induction now continues for every $r$, not just $r<N$.

Thus all polynomial moments in $E,z$ vanish. On a compact support, polynomials in $(E,z)$ are dense in continuous functions of those variables. They determine an even measure on $(E,J)$, because $(E,J^2)$ identifies precisely the two points interchanged by parity. Hence

$$
\boxed{N\ge M\quad\Longrightarrow\quad\mu=0.}
\tag{CWM-14}
$$

Equivalently, a nonzero even response satisfying cutoff data of total multiplicity $N$ requires at least $N+1$ distinct absolute-spin values. In particular, a scalar-only response cannot cancel even one complete tilted family. A response canceling cutoff derivatives through order $\ell$ at one cutoff has $N=\ell+1$ and therefore requires

$$
M\ge\ell+2.
\tag{CWM-19}
$$

This applies directly to each nonzero response in the finite radial-jet construction, including its weak higher-order interpretation. The construction uses growing spin support and is consistent with this necessary bound. The theorem supplies a necessary size of the physical spin support; it does not construct a response when that size is exceeded.

## An interval of cutoff and all radial jet

There is a separate uniqueness argument that does not require integer spin. Retain compact support and define the entire function

$$
\mathcal F(C,u)=
\int{}_0F_1\!\left(;n+2;
4\pi^2[C^2(1-u^2)-C(E+uJ)]\right)d\mu.
\tag{CWM-15}
$$

It differs from (CWM-6) only by a nonzero constant. If the entire channel vanishes for every tilt and every cutoff in a real open interval, the identity theorem first in $u$ and then in $C$ gives $\mathcal F\equiv0$. The same conclusion holds for a cutoff set with a finite accumulation point, provided the entire-channel cancellation is known there.

The coefficient of $C^r$ in (CWM-15) is

$$
\frac{(-4\pi^2)^r}{r!(n+2)_r}
\int(E+uJ)^r\,d\mu
+\text{terms involving moments of total degree below }r.
\tag{CWM-16}
$$

To see the triangular form, in the $k$th hypergeometric term choose $r-k$ factors of $C^2(1-u^2)$ and $2k-r$ factors of $-C(E+uJ)$. Unless $k=r$, the degree $2k-r$ is strictly below $r$. Induction on $r$, followed by comparison of powers of $u$, proves that all ordinary moments in $(E,J)$ vanish. Compact support implies $\mu=0$. For parity-even tests, the same argument gives all even-$J$ moments and concludes $\mu^{\mathrm{ev}}=0$.

Likewise, a single response whose entire channel and every cutoff derivative vanish at one fixed positive cutoff, for every tilt, must be zero by analyticity in $C$. For full-window derivatives, the edge separation in (CWM-3) removes the compact term uniformly for $u$ sufficiently near one and $C$ near the reference cutoff. The nonzero parameter normalization is analytic there. Vanishing of all full-window jets therefore gives vanishing of all entire-channel jets and the same uniqueness conclusion.

## Consequence for repair design

The exact integer-row operator at one cutoff succeeds by using many spin rows. A common operator for finitely many cutoff values and derivatives remains possible in principle, but its nonzero even response must satisfy (CWM-1) and the support lower bound (CWM-14), with total derivative multiplicity counted as in (CWM-17). A sequence of finite designs may let both its total cutoff multiplicity and spin support grow; the theorem does not exclude that regime.

The limiting objective of one nonzero compact even response annihilating every cutoff in an interval, or every radial jet at one cutoff, is impossible. Thus finite common annihilators cannot simply be extended to exact cancellation of the complete cutoff continuum while retaining a nonzero prescribed deficit.

An actual modular repair instead has its full window identity coupled to its threshold and exterior response, as retained in the cited angular-moment note. The present argument neither deletes those terms nor makes analytic continuation quantitatively stable. Exponentially small but nonzero pairings may still be useful for the inverse-energy problem. Establishing that quantitative alternative, together with positivity and the source variation budget, remains necessary for a constructive advance.
