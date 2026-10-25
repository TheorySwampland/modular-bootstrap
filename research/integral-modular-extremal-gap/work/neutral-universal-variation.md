# Universal variation cost of neutral interior clearing

Every compact affine-neutral seed that clears the shaped interior has an exponential variation cost strictly larger than the direct interior mass cost. The result applies to the final seed itself, including all cancellations between a proposed donor and its correction. It needs neither annulus positivity nor an integer multiplicity assumption.

Fix $0<\kappa<\beta$, put $D=\kappa a$ and $C=\beta a$, and let $\chi_a$ be an ordinary finite signed measure supported in $\Omega_C$, with no atom at the scalar origin. Suppose its full source $v_a+\chi_a$ has zero mass in every spin row, its positive-energy scalar square-root moment is zero, and its completed positive-energy measure vanishes on the strict shaped interior $I=\{(E,J):E>0,\ E\ge|J|,\ \sqrt{E+J}+\sqrt{E-J}<2\sqrt D\}$. A protected atom on its shaped boundary is allowed. Then

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log\|\chi_a\|_{\rm TV}
\ge R(\kappa):=4\pi\sqrt{\kappa(1+\kappa)}.
}
\tag{NUV-1}
$$

The limit can be restricted to any unbounded charge set on which such seeds exist. In particular, the strict sufficient variation budget in [neutral exterior control](neutral-seed-tail.md) requires

$$
\boxed{\beta>\kappa(1+\kappa).}
\tag{NUV-2}
$$

This is a restriction on that compact-source construction criterion, not a universal upper bound on the spectral gap. At $\kappa=.15$, the necessary rate is $5.2192057\ldots$, still below the proposed exterior cap $4\pi\sqrt{.36}=7.5398223\ldots$. No growing-charge family or new gap bound is established.

The [entry](../ENTRY.md) was reread in full. The inputs are the exact neutral kernel and exterior estimate from [neutral exterior control](neutral-seed-tail.md), the ordinary-measure window identity from [threshold source reduction](threshold-source-reduction.md), and the canonical window saddle in [threshold Schur representation](threshold-schur-representer.md). The latter saddle is extended below to every fixed $\kappa>0$, with its full higher-denominator remainder. This new deduction has not received an independent review.

## A bounded affine reference

Use the complete vacuum quartet

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)}.
\tag{NUV-3}
$$

Write $H$ for the absolutely convergent cosine-minus-one kernel, including every arithmetic denominator. After the full affine conditions are imposed, the positive-energy measure is exactly $\chi_a+(Hv_a+H\chi_a)d\omega$, with no threshold atom or continued constant. The scalar rank term also vanishes.

For sufficiently large $a$, the following physical reference is supported in $\Omega_C$:

$$
\chi_a^\circ=-4\delta_{(C/4,0)}+2\delta_{(C,0)}
+\delta_{(C/2,1)}+\delta_{(C/2,-1)}.
\tag{NUV-4}
$$

Its row masses are $-2,1,1$, its scalar square-root moment is zero, and $\|\chi_a^\circ\|_{\rm TV}=8$. The spin-one atoms are physical once $C/2\ge1$ and are below their shaped outer endpoint $C+1/(4C)$. No positivity or interior clearing is asserted for this reference.

Consequently

$$
q_a=\chi_a-\chi_a^\circ
\tag{NUV-5}
$$

is a homogeneous neutral ordinary measure. It may contain atoms, including the protected atom; the ordinary completion identity does not require a density. Its variation is at most $\|\chi_a\|_{\rm TV}+8$. Extra affine constraints used in a particular implementation are irrelevant here: row masses and the scalar square-root moment suffice.

## The actual vacuum pairing

Let $U_D$ be the order-$32$ unit-origin odd Hankel window from threshold source reduction. On every spin row it depends only on the energy. For a compact homogeneous neutral measure, that note's full-kernel identity becomes

$$
\int U_D\,d\bigl[q_a+(Hq_a)d\omega\bigr]=0.
\tag{NUV-6}
$$

The identity is applied only to physical compact sources and their polynomially growing induced fields. In particular, it is never applied to the exponentially growing full vacuum density over the infinite exterior; that pairing would not have the absolute convergence used here.

The actual interior vacuum integral satisfies

$$
L_a:=-\int_I U_D(E)(Hv_a)(E,J)\,d\omega_J(E)>0
\quad\text{eventually},\qquad
\lim_{a\to\infty}\frac1a\log L_a
=4\pi\bigl[\sqrt{\kappa(1+\kappa)}-\kappa\bigr].
\tag{NUV-7}
$$

Here is the full exponential comparison. Put $x=E/a$, $j=J/a$, and $r=(x+\sqrt{x^2-j^2})/2$. On $I$, $r\le\kappa$ and $r\le x$. For $0<x<\kappa$, the window has action

$$
u_\kappa(x)=4\pi\sqrt{\kappa(\kappa-x)}-4\pi\kappa.
\tag{NUV-8}
$$

It is negative in sign on each fixed compact subinterval of $(0,\kappa)$ for all sufficiently large $a$. Its absolute size is bounded by a polynomial times the exponential of this action. The exact denominator-one vacuum numerator has action $4\pi\sqrt r$ and retains both positive null factors. Hence its largest weighted action is

$$
\max_{0\le x\le\kappa}
\{4\pi\sqrt x+u_\kappa(x)\}
=4\pi\bigl[\sqrt{\kappa(1+\kappa)}-\kappa\bigr],
\qquad x_*={\kappa\over1+\kappa},\quad j=0.
\tag{NUV-9}
$$

Both null factors have a strictly positive relative size at this fixed saddle. A fixed energy-length interval around $ax_*$ on the actual scalar row gives the matching exponential lower bound with negative window sign. The other $O(a)$ rows and their integrable opening weights cost only polynomial factors for the upper bound. The possible positive window part near zero has smaller action; this is the same sign argument as the canonical saddle in threshold Schur representation, and depends only on $x_*\in(0,\kappa)$. On the part of $I$ with $E\ge D$, the window tail gives action at most $4\pi\sqrt\kappa-4\pi\kappa$, strictly smaller than (NUV-9).

The complete vacuum remainder is also smaller for every fixed $\kappa$, without a restriction such as $\kappa<1$. The all-denominator estimate in neutral exterior control bounds it by a polynomial times $e^{A/2}$, where $A=4\pi a\sqrt r$. On $E<D$, its weighted action is at most

$$
\max_{0\le x\le\kappa}
\{2\pi\sqrt x+u_\kappa(x)\}
=4\pi\bigl[\sqrt{\kappa(\kappa+1/4)}-\kappa\bigr]
<4\pi\bigl[\sqrt{\kappa(1+\kappa)}-\kappa\bigr].
\tag{NUV-10}
$$

On $E\ge D$ its action is at most $2\pi\sqrt\kappa-4\pi\kappa$, also smaller. At scalar energy zero, the entire vacuum kernel vanishes to positive order in $E$, so its pairing with $dE/E$ is integrable. One may first separate $E\le a^{-1}$, where the integral is polynomially bounded, before applying the macroscopic estimates. These facts prove (NUV-7) for the full quartet and every arithmetic denominator.

## Exact cancellation and exterior cost

By the assumed empty interior and (NUV-5), there is an exact measure identity

$$
\bigl[q_a+(Hq_a)d\omega\bigr]|_I
=-(Hv_a)d\omega|_I
-\bigl[\chi_a^\circ+(H\chi_a^\circ)d\omega\bigr]|_I.
\tag{NUV-11}
$$

The last reference pairing with $U_D$ is polynomially bounded. Indeed, $\sup_I|U_D|$ is polynomial in $a$, its direct reference measure has variation eight, and the real-axis kernel bound gives $|H\chi_a^\circ(E,J)|\le\operatorname{poly}(a)\sqrt E$. The scalar integral of $\sqrt E\,dE/E$ is finite; after summing the other physical rows, the remaining reference volume is polynomial. Since the exponent in (NUV-7) is strictly positive,

$$
\int_I U_D\,d\bigl[q_a+(Hq_a)d\omega\bigr]
=L_a(1+o(1)).
\tag{NUV-12}
$$

Every point outside $I$ has $E\ge D$. The exact window tail and the all-spin shell measure estimate give

$$
\sup_{I^c}|U_D|+
\int_{I^c}|U_D(E)|\sqrt E\,d\omega
\le\operatorname{poly}_{\kappa}(a)e^{-4\pi\kappa a}.
\tag{NUV-13}
$$

The order $32$ ensures convergence even after the polynomial shell and energy factors. Since every input point of $q_a$ has $E'\le2C$, the complete physical kernel estimate gives

$$
|Hq_a(E,J)|\le36\pi\sqrt{2CE}\,\|q_a\|_{\rm TV}.
\tag{NUV-14}
$$

Combining (NUV-6), (NUV-12), (NUV-13), and (NUV-14) yields the actual source inequality

$$
L_a(1+o(1))
\le\operatorname{poly}_{\kappa,\beta}(a)e^{-4\pi\kappa a}
\bigl(\|\chi_a\|_{\rm TV}+8\bigr).
\tag{NUV-15}
$$

Taking logarithms and using (NUV-7) proves (NUV-1). This argument compares the final compact source to a bounded reference solely to access the homogeneous identity. It makes no separate estimate for a donor and a large correcting seed, so cancellation between them cannot evade the lower bound.

## Consequence

The necessary source rate previously obtained by integrating the cleared scalar equation was $4\pi\sqrt\kappa$. The window identity raises it to $R(\kappa)$ for every actual compact affine-neutral initializer. The [earlier donor-specific inverse obstruction](neutral-donor-inverse-cost.md) is recovered as a special application, but its hypothesis about a particular Chebyshev donor is no longer needed for the final-source statement.

If a candidate exact seed additionally lies in the weighted correction space used in [neutral propagation](neutral-seed-propagation.md), the embedding $\|\chi_a\|_{\rm TV}\le\sqrt{6C}\|\chi_a\|_{H_C}$ gives the same lower exponential rate for its norm when it is a density. Atoms are kept in the ordinary variation statement instead of being assigned a Hilbert norm.

At the proposed ratios, there remains a substantial interval between the universal necessary cost $5.2192057\ldots$ and the sufficient exterior cap $7.5398223\ldots$. The annulus sign constraint and an achievable total variation rate in that interval remain unproved. This result narrows the admissible source mechanism without changing either endpoint of the physical gap bracket.
