# A finite ceiling for vacuum-transform matching

Date: 2026-10-25. Status: exact obstruction to continuing the sufficient transform-matching system used in the [self-dual grid theorem](self-dual-critical-grid.md) and the [reflected physical frame](self-dual-grid-frame.md). This is not an exclusion for the corresponding crossing equations. It identifies a structural obstruction before integrality enters: at a fixed positive proportional gap, the vacuum-transform target already fails a positive moment inequality at derivative order proportional to the charge. The result neither changes the physical gap bracket nor excludes another choice of positive source.

The [entry](../ENTRY.md) was read in full. The construction in the linked notes matches the nonvacuum Laplace transform to the exact transformed vacuum at the original and reflected observations. Matching this stronger system implies the requested finite crossing equations. Its continuation to all orders, however, is intrinsically infeasible; adding a compactness estimate to the unchanged target cannot complete the modular spectrum.

## Exact target measure

For $a>2$, write the complete thermal vacuum and its transform as

$$
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad
W_a(y)=y^{-1}V_a(1/y).
\tag{IAL-1}
$$

Here $E$ is shifted primary energy, so a positive spectral measure $\nu$ has transform $P(y)=\int e^{-2\pi yE}\,d\nu(E)$. Spin and multiplicity are unrestricted in this section. Every positive integral character sum is a special case.

The target has the exact inverse Laplace density

$$
\begin{aligned}
g_a(E)=2\pi\bigl[&I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})\\
&+I_0(4\pi\sqrt{(a-2)E})\bigr],
\qquad
W_a(y)=\int_0^\infty e^{-2\pi yE}g_a(E)\,dE.
\end{aligned}
\tag{IAL-2}
$$

Both identities follow by expanding $I_0(z)=\sum_{k\ge0}(z^2/4)^k/(k!)^2$ and integrating each monomial. The second difference of $u^k$ at $a,a-1,a-2$ is nonnegative for every $k$, and is strictly positive for $k\ge2$. The $k=2$ term alone gives the useful global bounds

$$
16\pi^5E^2\le g_a(E)
\le2\pi I_0(4\pi\sqrt{aE})
\le2\pi e^{4\pi\sqrt{aE}}
\quad(E\ge0).
\tag{IAL-3}
$$

For the upper bound, monotonicity of $I_0$ makes the last two terms in the square bracket of (IAL-2) nonpositive. In particular, the target measure has positive density on every open interval above zero. Neither vacuum null factor has been omitted.

This already excludes all-order matching at fixed $a$ and any gap $D>0$: equality of the analytic transforms near $y=1$ would extend to every $y>0$, whereas

$$
P(y)\le e^{-2\pi D(y-1)}P(1)\quad(y\ge1),
\qquad
W_a(y)\sim4\pi^2y^{-3}\quad(y\to\infty).
\tag{IAL-4}
$$

The following polynomial gives a finite and charge-uniform version of that obstruction.

## Positive moment separator

Fix $0<\kappa<1$. Choose the explicit constants

$$
L=\kappa+\frac8\kappa,
\qquad
\lambda=\pi\sqrt{\frac L\kappa},
\qquad
n=\lceil\lambda a\rceil,
\qquad
\alpha_0=\operatorname{arcosh}\frac{L+\kappa}{L-\kappa}
=2\operatorname{artanh}\sqrt{\frac\kappa L}.
\tag{IAL-5}
$$

Let $T_n$ be the first-kind Chebyshev polynomial, and set

$$
Q_n(x)=
\frac{T_n((L+\kappa-2x)/(L-\kappa))}
{T_n((L+\kappa)/(L-\kappa))},
\qquad
R_{a,n}(E)=(E-\kappa a)Q_n(E/a)^2.
\tag{IAL-6}
$$

The polynomial $R_{a,n}$ has degree $2n+1$ and is nonnegative on the entire allowed half-line $E\ge\kappa a$. Nevertheless, for all sufficiently large $a$,

$$
\boxed{
\int_0^\infty R_{a,n}(E)e^{-2\pi E}g_a(E)\,dE<0.}
\tag{IAL-7}
$$

Here is a direct estimate, including the unbounded target tail. On $\kappa\le x\le L$,

$$
|Q_n(x)|\le2e^{-n\alpha_0},
\qquad
2\lambda\alpha_0\ge4\pi.
\tag{IAL-8}
$$

The positive contribution from $\kappa a\le E\le La$, after $E=ax$, therefore has upper exponential rate

$$
\max_{x\in[\kappa,L]}(4\pi\sqrt x-2\pi x)
-2\lambda\alpha_0
\le2\pi-4\pi=-2\pi.
\tag{IAL-9}
$$

The factors from the measure and $E-\kappa a$ are polynomial in $a$. For $x=L+u\ge L$, the bound $\operatorname{arcosh}(1+2v)\le2\sqrt v$ gives

$$
|Q_n(L+u)|
\le2\exp\left(2n\sqrt{\frac u{L-\kappa}}-n\alpha_0\right).
\tag{IAL-10}
$$

Using $4\pi\sqrt x\le\pi x+4\pi$, the tail rate is at most

$$
\begin{aligned}
4\pi-\pi L-2\lambda\alpha_0
+
\sup_{u\ge0}\left[-\pi u+
4\lambda\sqrt{\frac u{L-\kappa}}\right]
&=4\pi-\pi L-2\lambda\alpha_0
+\frac{4\lambda^2}{\pi(L-\kappa)}\\
&\le-\frac{\pi L}{2}<0.
\end{aligned}
\tag{IAL-11}
$$

This also bounds the integral, not only its integrand. Indeed, the substitution $u=t^2$ turns the remaining integral into a polynomial factor times a Gaussian after completing the square in $-\pi t^2+4(n/a)t/\sqrt{L-\kappa}$. The center stays bounded, $n/a\to\lambda$, and the prefactor is subexponential. Thus the whole positive part of (IAL-7) decays exponentially in $a$.

Its negative part does not. For $0\le x\le\kappa/2$, put

$$
\alpha(x)=\operatorname{arcosh}\frac{L+\kappa-2x}{L-\kappa},
\qquad
K=\frac1{\sqrt{(\kappa/2)(L-\kappa/2)}}.
\tag{IAL-12}
$$

Since $|\alpha'(x)|=1/\sqrt{(\kappa-x)(L-x)}\le K$, one has, for $E\in[1,2]$ and $a\ge\max(1,4/\kappa)$,

$$
Q_n(E/a)
\ge\frac12e^{-n[\alpha_0-\alpha(E/a)]}
\ge\frac12e^{-2(\lambda+1)K}.
\tag{IAL-13}
$$

Combining this with (IAL-3) and $\kappa a-E\ge\kappa a/2$ shows that the absolute negative contribution from this one interval is at least

$$
c_\kappa a,
\qquad
c_\kappa=2\kappa\pi^5
\exp[-4\pi-4(\lambda+1)K]>0.
\tag{IAL-14}
$$

All other contributions from $E<\kappa a$ have the same negative sign. Equations (IAL-9), (IAL-11), and (IAL-14) prove (IAL-7), with the stronger bound that its left side is at most $-c_\kappa a/2$ for all sufficiently large $a$.

## Finite derivative ceiling

Suppose a positive measure supported on $E\ge\kappa a$ has finite thermal moments through degree $2n+1$ and matches

$$
P^{(j)}(1)=W_a^{(j)}(1),
\qquad 0\le j\le2n+1.
\tag{IAL-15}
$$

Each derivative is its corresponding signed moment, so (IAL-15) makes the integral of $R_{a,n}$ against its thermal measure equal the negative number in (IAL-7). This contradicts $R_{a,n}\ge0$ on its support. Consequently (IAL-15) is impossible, regardless of whether the measure is atomic, whether its masses are integral, or whether its support has an upper cutoff.

For the colliding thermal grid in the self-dual construction, $p$ original copies at $y=1$ are concatenated with their $p$ reciprocals. The sufficient system then matches transform derivatives through order $2p-1$. It therefore cannot persist for

$$
p\ge\lceil\lambda a\rceil+1.
\tag{IAL-16}
$$

The existing existence theorem has $p\le\eta a$ for a small positive $\eta$. Both its constructive regime and the obstruction (IAL-16) are linear in $a$. The generous constants in (IAL-5) are only to make the mechanism explicit; no optimal transition is claimed. There is no contradiction with the existing theorem, nor with an integer witness satisfying genuine crossing but not this stronger transform system.

## Analytic defect floor

The separator also prevents a superexponentially accurate approximation to the same target on a fixed complex neighborhood. Let $0<r<1$ and assume $P$ is a positive Laplace transform supported on $E\ge\kappa a$, holomorphic on a neighborhood of $|y-1|\le r$. This holds for the finite witnesses and for every thermally summable positive spectrum. Define

$$
H_a(y)=P(y)-W_a(y),
\qquad
\widehat H_a(y)=e^{-2\pi a}e^{2\pi a(y-1)}H_a(y).
\tag{IAL-17}
$$

Write $r_n(x)=(x-\kappa)Q_n(x)^2=\sum_{j=0}^{2n+1}r_jx^j$, and define the exact finite differential functional

$$
\mathfrak L_a f=
\sum_{j=0}^{2n+1}r_j
\frac{(-1)^j f^{(j)}(1)}{(2\pi a)^j}.
\tag{IAL-18}
$$

Positivity gives $\mathfrak L_aP\ge0$, while the estimate following (IAL-14) gives $\mathfrak L_aW_a\le-c_\kappa/2$. Hence $\mathfrak L_aH_a\ge c_\kappa/2$.

For an explicit norm estimate, put

$$
B=\frac{L+\kappa+2}{L-\kappa},
\qquad A=2B+1,
$$

$$
C_{\kappa,r}=(2\lambda+2)\log A
+(2\lambda+3)\log\max\left(1,
\frac{2\lambda+3}{2\pi r}\right).
\tag{IAL-19}
$$

The Chebyshev recurrence bounds the coefficient sum of $Q_n$ by $A^n$: its denominator is at least one and the coefficient sum of its affine argument is $B$. Thus the coefficient sum of $r_n$ is at most $(1+\kappa)A^{2n}$. Cauchy's estimate, $j!\le(2n+1)^j$, $n\le(\lambda+1)a$, and $2n+1\le(2\lambda+3)a$ give

$$
|\mathfrak L_af|
\le(1+\kappa)e^{C_{\kappa,r}a}
\|f\|_{|y-1|\le r}\qquad(a\ge1).
\tag{IAL-20}
$$

It follows that, for all sufficiently large $a$,

$$
\boxed{
\|\widehat H_a\|_{|y-1|\le r}
\ge\frac{c_\kappa}{2(1+\kappa)}
\exp\left[-\bigl(C_{\kappa,r}+2\pi(1+r)\bigr)a\right].}
\tag{IAL-21}
$$

This is the same analytic normalization used in the finite-grid proofs. Their exponentially small error is compatible with (IAL-21). An attempt to drive this stronger error below every fixed exponential rate while retaining the gap is not compatible with it. The statement concerns $P-W_a$, not the modular crossing defect.

## Consequence for continuation

For this target, loss of tightness is not the fundamental all-level problem. At fixed $a$, exact zeroth and first derivative matching gives the thermal measures $d\mu_m=e^{-2\pi E}d\nu_m$ a common finite mass and a common first moment. They are tight. If arbitrarily high transform moments could be matched, the next matched moment would also make each fixed lower moment uniformly integrable. A weak subsequential limit would retain every target moment and remain supported on $[\kappa a,\infty)$.

These target moments determine their measure. For example, the density bound (IAL-3) gives a finite exponential moment for every exponent less than $2\pi$; the moment series therefore determines the Laplace transform in a neighborhood of zero, and uniqueness determines the measure. The limit would have to equal $e^{-2\pi E}g_a(E)\,dE$, which has positive mass below $\kappa a$. More directly, (IAL-7) already rules out the finite stage (IAL-15), so no limit argument is needed.

A complete crossing construction must therefore change the target, not merely strengthen the inverse estimates for this exact transform-matching system. On the thermal axis an actual modular solution can be written $P=W_a+H$, where

$$
H(y)=y^{-1}H(1/y).
\tag{IAL-22}
$$

This homogeneous term is allowed by crossing. For a positive gap it must cancel the polynomial cold tail of $W_a$; its local analytic norm has the necessary floor (IAL-21). The finite-grid construction suppresses selected jets of that term and successfully does so through a small linear order. The present theorem explains why its unchanged target cannot be continued through every order. It does not bound the cost of a different homogeneous term, construct that term with positive integral spectrum, or settle $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$.
