# Obstruction to a canonical-penalty cone bound

Normalizing the contact source to a probability density and imposing its proved canonical-moment bound does not remove the inexpensive positive window modes. A fixed window at $b=.3$ satisfies that constraint with a strict exponential margin, but its obstacle energy is small enough that the resulting best capacity estimate still costs exponent $7.8849354636\ldots$, above the reserve $7.5398223686\ldots$.

This is an obstruction to a proposed upper-bound mechanism, not a lower bound for the actual repair. The same positive window has a strictly positive pairing with the actual signed source, so it is excluded from the true negative-objective cone. A successful estimate must preserve more of that signed pairing than its scalar canonical penalty and uniform error bound.

The [entry](../ENTRY.md) was reread in full. Use the actual source, canonical penalty and contact normalization from [warm contact mass](actual-warm-contact-mass.md), the nonnegative soft window estimate from [positive-cone coercivity](positive-cone-coercivity.md), and the evaluated signed window moment from [window-family redistribution](window-family-redistribution.md). No new kernel approximation, inverse truncation or numerical certificate is introduced. These deductions await independent review.

## Actual probability constraint

Keep $\kappa=.15$, $\beta=.36$, $X=\Omega_{\beta a}\setminus\Omega_{\kappa a}$, the full obstacle operator $T$, and the actual compact minimum initializer $r_a$. For fixed $0\le\varepsilon<1$, write

$$
f_a=r_a-\varepsilon\rho_a^{(1)}
=(1-\varepsilon)\rho_a^{(1)}+e_a,
\qquad
B_a=\|e_a\|_{L^\infty(X)},\qquad
\lim a^{-1}\log B_a=R_\kappa.
\tag{CPC-1}
$$

Here $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}$. The established pointwise correction estimate gives the upper rate of $B_a$. The actual negative mass of rate $R_\kappa$ in a collar of polynomial reference volume gives its matching lower rate, because $|e_a|\ge(r_a)_-$ there.

For an admitted nonzero full obstacle minimizer $w_a\ge0$, put $M_a=\int_Xw_a\,d\omega$ and $\pi_a=w_a/M_a$. Its contact identity gives

$$
\pi_a\ge0,\qquad \int_X\pi_a\,d\omega=1,
\qquad
(1-\varepsilon)\int_X\rho_a^{(1)}\pi_a\,d\omega\le B_a.
\tag{CPC-2}
$$

Let $\mathcal P_a$ be the set of all probability densities satisfying (CPC-2), and define its actual constrained capacity

$$
c_a=\inf_{\pi\in\mathcal P_a}\langle\pi,T\pi\rangle\ge0.
\tag{CPC-3}
$$

The following explicit competitor shows why this constrained capacity is still insufficient.

## One fixed positive window

Set $b=.3$ and use the nonnegative cold weight

$$
K_{a,b}(E,J)=-e^{4\pi ba}U_{ba}(E)\mathbf1_{\{E<ba\}}
\quad\text{on }X,
\qquad
Z_{a,b}=\int_XK_{a,b}\,d\omega,
\qquad
\pi_{a,b}=K_{a,b}/Z_{a,b}.
\tag{CPC-4}
$$

The admitted order-$32$ window is negative on $\kappa a\le E\le ba$ for all large $a$, so $\pi_{a,b}$ is a probability density. Define

$$
h_b(x)=4\pi\sqrt{b(b-x)},\qquad
R_b=4\pi\sqrt{b(1+b)}.
\tag{CPC-5}
$$

Its ordinary mass has exact rate $h_b(\kappa)$: the upper bound uses the decreasing cold action and polynomial physical volume, while a fixed-length scalar interval just above $\kappa a$ gives the lower bound. The removed-tail identity for the full threshold-free operator gives $\langle K_{a,b},TK_{a,b}\rangle\le e^{o(a)}$. Therefore

$$
\lim a^{-1}\log Z_{a,b}=h_b(\kappa),\qquad
\boxed{\langle\pi_{a,b},T\pi_{a,b}\rangle
\le e^{-2h_b(\kappa)a+o(a)}.}
\tag{CPC-6}
$$

These are quadratic forms of the actual full operator, with every spin and threshold term retained.

The canonical pairing is positive and has exact rate $R_b$ before normalization. Its scalar saddle $x_b=b/(1+b)=3/13$ lies strictly between $\kappa$ and $b$. The full all-spin upper action is $4\pi\sqrt x+h_b(x)$, maximized at that same scalar saddle. Consequently

$$
\lim a^{-1}\log\int_X\rho_a^{(1)}\pi_{a,b}\,d\omega
=R_b-h_b(\kappa)
=5.1819661704\ldots
<R_\kappa=5.2192057007\ldots.
\tag{CPC-7}
$$

The fixed coefficient $1-\varepsilon$ does not change this strict rate comparison. Hence $\pi_{a,b}\in\mathcal P_a$ for all sufficiently large charges. In particular,

$$
c_a\le e^{-2h_b(\kappa)a+o(a)},\qquad
2h_b(\kappa)=5.3314595257\ldots.
\tag{CPC-8}
$$

This example also obeys the existing normalized warm concentration estimates. Its supremum is subexponential; above any fixed energy $sa$ with $\kappa<s<b$, both its ordinary mass and its physical $L^2$ norm have upper rate $-[h_b(\kappa)-h_b(s)]$. A warm shaped region is contained in that energy region. For $s>\kappa(1+\kappa)$, this decay is stronger than the previously proved $[4\pi\sqrt s-R_\kappa]/3$ mass loss and $[4\pi\sqrt s-R_\kappa]/6$ norm loss. Thus appending those relative warm bounds does not exclude the same competitor.

## Consequence for the proposed bootstrap

Let $F_a^2=\langle w_a,Tw_a\rangle=M_a^2\langle\pi_a,T\pi_a\rangle$. The canonical-penalty inequality implies $F_a^2\le B_aM_a$. If $c_a>0$, using only that inequality and (CPC-3) gives

$$
M_a\le\frac{B_a}{c_a},\qquad
F_a\le\frac{B_a}{\sqrt{c_a}}.
\tag{CPC-9}
$$

Even with the exact best constrained capacity, the right-hand side has the necessary lower rate

$$
\boxed{
\liminf a^{-1}\log\frac{B_a}{\sqrt{c_a}}
\ge R_\kappa+h_b(\kappa)
=7.8849354636\ldots
>4\pi\sqrt\beta=7.5398223686\ldots.}
\tag{CPC-10}
$$

If $c_a=0$, the bound is unavailable instead. Keeping the canonical penalty in the numerator does not improve this conclusion for the explicit competitor: by (CPC-7),
$B_a-(1-\varepsilon)\int\rho_a^{(1)}\pi_{a,b}\,d\omega=B_a(1+o(1))$.
Thus the direction-dependent quotient using that retained numerator still has lower rate at least the one in (CPC-10).

The actual signed source excludes this competitor for a different reason. The evaluated full window identity gives

$$
\boxed{
\langle f_a,\pi_{a,b}\rangle>0\quad\text{eventually},\qquad
\lim a^{-1}\log\langle f_a,\pi_{a,b}\rangle
=R_b-h_b(\kappa).}
\tag{CPC-11}
$$

Every nontrivial obstacle minimizer instead has $\langle f_a,w_a\rangle=-F_a^2<0$. The failure arises when that signed condition is weakened to (CPC-2), even though (CPC-2) is source-dependent and gives genuine warm-mass suppression. Neither (CPC-8) nor (CPC-10) is an actual repair-energy lower bound. The remaining task is to control the probability cone retaining the full inequality $\langle f_a,\pi\rangle<0$, or to build a barrier that retains the same signed correlation.
