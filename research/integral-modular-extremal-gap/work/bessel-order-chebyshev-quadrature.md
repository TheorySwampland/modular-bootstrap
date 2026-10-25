# Positive quadrature for the full Bessel window

Consecutive Bessel orders, including negative orders, form an extended complete Chebyshev system on every compact interval strictly below the cutoff. Adding the constant function preserves this property. Consequently the positive canonical measure on any such physical row interval has a positive generalized Gaussian rule that matches row mass and an arbitrarily long finite family of actual compact-minus-Hankel windows exactly. The number of matched orders may grow linearly with charge.

This supplies an exact positive moment design beyond polynomial or singly tilted Gaussian rules. It does not locate its nodes above the desired gap or bound its full inverse correction. The theorem places the nodes in the original row interval; the separate necessary and sufficient condition for moving them into the allowed interval is stated below.

The [entry](../ENTRY.md) was reread in full. The exact coefficient functions and their cutoff calculus come from [joint Bessel and cutoff order](joint-window-order.md). The normalizer and ordinary tail requirement are those of [growing Bessel order](annulus-window-separation.md). The generalized Gaussian theorem used below is Theorem 2.1 in Ma, Rokhlin and Wandzura, [Generalized Gaussian Quadrature Rules for Systems of Arbitrary Functions](https://www.cs.yale.edu/publications/techreports/tr990.pdf), the primary research report corresponding to [SIAM Journal on Numerical Analysis 33 (1996), 971–996](https://epubs.siam.org/doi/10.1137/0733048). The total-positivity proof is given here. These deductions await independent review.

## Exact coefficient and total positivity

Fix $B>0$ and a compact interval $I=[E_-,E_+]$ with $0\le E_-<E_+<B$. For every integer $m$, put

$$
H_m(B,E)=[z^m]\exp(Az+b/z),\qquad
A=2\pi B>0,\qquad b=2\pi(B-E)>0.
\tag{BCQ-1}
$$

The coefficient series converges absolutely, is entire in $E$, and gives

$$
H_m(B,E)=\left(\frac B{B-E}\right)^{m/2}
I_m\!\left(4\pi\sqrt{B(B-E)}\right),\qquad
\partial_E^r H_m=(-2\pi)^rH_{m+r}.
\tag{BCQ-2}
$$

For fixed $E<B$, the bi-infinite Toeplitz matrix $T_{ij}=H_{i-j}(B,E)$, indexed by integers, is strictly totally positive: every minor with increasing row and column indices is positive. To prove it, factor

$$
T=L_AU_b,\qquad
L_A(i,k)=\frac{A^{i-k}}{(i-k)!}\mathbf1_{i\ge k},\qquad
U_b(k,j)=\frac{b^{j-k}}{(j-k)!}\mathbf1_{j\ge k}.
\tag{BCQ-3}
$$

Each factor is totally nonnegative. Indeed, on any finite index interval, $L_A$ is the entrywise limit of $(I+(A/N)S)^N$, where $S$ is the lower shift; the lower bidiagonal matrix $I+cS$ is totally nonnegative, and products preserve that property by Cauchy–Binet. Transposition gives the assertion for $U_b$.

For increasing row indices $i_1<\cdots<i_r$, take consecutive intermediate indices $K=(k_0,\ldots,k_0+r-1)$ strictly far enough to the left that $k_0+r-1\le i_1$. Their factor minor is explicitly

$$
\det L_A[\{i_p\},K]
=A^{\sum_p i_p-\sum_{k\in K}k}
\frac{\prod_{p<q}(i_q-i_p)}{\prod_p(i_p-k_0)!}>0.
\tag{BCQ-4}
$$

After extracting the displayed powers and factorials, this is the Vandermonde determinant of the monic falling factorials $(i_p-k_0)_{q-1}$. Choose the same $K$ below the column indices $j_1<\cdots<j_r$; the transposed $U_b$ minor has the same positive formula with $b,j_p$. Truncate the intermediate indices in (BCQ-3) from below and apply finite Cauchy–Binet. All summands are nonnegative, and the chosen one is strictly positive. Factorial convergence permits the truncation to tend to minus infinity. This proves the strict assertion for every minor, including minors whose index difference is negative.

## Chebyshev system

Let $W(g_0,\ldots,g_{N-1})=\det[g_s^{(r)}]_{r,s=0}^{N-1}$. Reversing the columns after using (BCQ-2) cancels the derivative signs and gives

$$
W(H_m,H_{m+1},\ldots,H_{m+N-1})
=(2\pi)^{N(N-1)/2}
\det[H_{m+N-1+r-s}]_{r,s=0}^{N-1}>0.
\tag{BCQ-5}
$$

The determinant is an ordered Toeplitz minor. The same calculation after expanding along the constant first column gives

$$
W(1,H_m,H_{m+1},\ldots,H_{m+N-1})
=(-1)^N(2\pi)^{N(N+1)/2}
\det[H_{m+N+r-s}]_{r,s=0}^{N-1}\ne0.
\tag{BCQ-6}
$$

Every initial Wronskian is nonzero throughout $I$. The Wronskian criterion, equivalently repeated Rolle's theorem after successive positive integrating factors, therefore shows that both ordered families are extended complete Chebyshev systems. In particular every nonzero combination of their first $k$ functions has at most $k-1$ zeros on $I$, counted with multiplicity. Negative starting order $m$ causes no exception.

For an integer $M\ge0$, the space needed for the actual window is

$$
V_M(B)=\operatorname{span}\{1,H_{-M}(B,\cdot),H_{-M+1}(B,\cdot),\ldots,H_M(B,\cdot)\},
\qquad \dim V_M=2M+2.
\tag{BCQ-7}
$$

For every finite positive measure $\mu$ with positive density on the interior of $I$, the generalized Gaussian theorem now gives a unique rule with $M+1$ distinct interior nodes and positive weights:

$$
Q_{M,B,\mu}=\sum_{i=1}^{M+1}q_i\delta_{E_i},\qquad
E_-<E_1<\cdots<E_{M+1}<E_+,\qquad q_i>0,
\qquad
\int g\,dQ_{M,B,\mu}=\int g\,d\mu\quad(g\in V_M(B)).
\tag{BCQ-8}
$$

The constant function makes the equality include ordinary mass. Positivity of the density on the open interval makes the moment vector interior, so no endpoint or zero-weight degeneracy occurs. The canonical leading measure on every nonempty physical row interval satisfies this premise; its possible density zero at the physical opening is harmless. The theorem is exact for each finite $B,M$, with no requirement that $M$ remain fixed as charge grows.

## Full window and cutoff derivative

On the strict cold interval $I$, the actual compact seed and its Hankel transform are

$$
f_{n,B}(E)=H_{-n}(B,E),\qquad
(Hf_{n,B})(E)=H_{n+1}(B,E),\qquad
U_{n,B}(E)=\frac{H_{-n}(B,E)-H_{n+1}(B,E)}{d_n(4\pi B)},
\quad d_n(z)=I_n(z)-I_{n+1}(z)>0.
\tag{BCQ-9}
$$

Thus (BCQ-8) matches the full $U_{n,B}$ moment for every $0\le n\le M-1$. The compact term is essential: $H_{-n}=((B-E)/B)^nH_n$ still has an infinite Bessel series and is not a polynomial. Including the negative orders is what makes the full moment equality exact.

The generating function also gives

$$
\partial_B^rH_m(B,E)
=(2\pi)^r\sum_{k=0}^r\binom rk H_{m+r-2k}(B,E).
\tag{BCQ-10}
$$

Derivatives of the scalar normalizer only add lower cutoff derivatives. Therefore, with the functions differentiated first and evaluated at the chosen cutoff,

$$
n+r+1\le M
\quad\Longrightarrow\quad
\partial_B^rU_{n,B}|_I\in V_M(B),\qquad
\int\partial_B^rU_{n,B}\,d(Q_{M,B,\mu}-\mu)=0.
\tag{BCQ-11}
$$

This is a moment identity for one fixed quadrature rule. It does not differentiate the nodes or the measure. Because $I$ stays strictly below $B$, (BCQ-11) is a local analytic identity even when $r>n$; it makes no assertion about endpoint distributions or global tail integrability in that case.

For the already admitted ordinary modular pairing, impose the sufficient margin from the joint-order note:

$$
n-r\ge32,\qquad n+r+1\le M.
\tag{BCQ-12}
$$

Then every globally differentiated window is a finite combination of admitted seed orders. In particular choosing $n=r+32$ allows $r\le\lfloor(M-33)/2\rfloor$. Taking $M\asymp a$ therefore permits an extensive family of exact actual cutoff-derivative moments while retaining the accepted ordinary pairing domain. No bound on the size of their coefficients or on their inverse correction follows from this algebra.

## Gap and inverse requirement

Apply (BCQ-8) separately to positive canonical row measures $\mu_J$ on intervals $I_J\subset[|J|,B)$, with finitely many changed integer rows at each charge. The assembled positive measure $Q=\sum_JQ_J$ preserves every row mass. For the signed source $\sigma=Q-\sum_J\mu_J$,

$$
\sigma(V_M(B))=0\ \text{on every changed row},\qquad
\|\sigma\|_{\mathrm{TV}}=2\sum_J\mu_J(I_J).
\tag{BCQ-13}
$$

The variation equality uses the fact that the original measures have densities and the new rules are atomic. All-spin exact matching follows by summing the row identities. A protected scalar atom can be retained separately; the construction here concerns the continuum being replaced.

The positive Gaussian theorem only confines $E_i$ to $I_J$. Suppose the desired allowed part is the nonempty compact interval $K_J=[E_{\mathrm{gap},J},E_{+,J}]\subset I_J$. A positive measure supported on $K_J$ with all the moments (BCQ-8) exists if and only if

$$
\boxed{
\int g\,d\mu_J\ge0
\quad\text{for every }g\in V_M(B)
\text{ satisfying }g(E)\ge0\text{ on }K_J.}
\tag{BCQ-14}
$$

Indeed, the cone generated by the evaluation vectors $(g_k(E))_k$ for $E\in K_J$ is closed: its constant coordinate controls total mass, and $K_J$ is compact. Finite-dimensional separation gives the equivalence. Carathéodory's theorem gives a finite atomic representative whenever the condition holds. Interior moment vectors have the corresponding generalized Gaussian representative on $K_J$ itself. This is the exact gap feasibility condition; it is not a consequence of total positivity on $I_J$.

Even if (BCQ-14) holds with a useful extensive $M$, a separate estimate is required for the actual complete inverse and threshold correction of $\sigma$. Finite moment cancellation alone does not control that norm, as the [two-window positive replacement](positive-window-moment-replacement.md) and [cold-tilted inverse obstruction](cold-tilted-inverse-obstruction.md) illustrate for different designs. The present result supplies the full-window Chebyshev mechanism and the precise missing gap condition. It proves neither an affordable positive initializer nor a new primary-gap bound.
