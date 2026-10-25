# A fixed threshold-price profile cannot repair the cold collar

Keeping the interior inverse source fixed and transporting its threshold among later cutoffs cannot make the initial collar nonnegative. The obstruction includes an arbitrary signed coefficient at the original cutoff and arbitrary admitted signed mixtures at all cutoffs beyond any fixed macroscopic delay. No energy or coefficient-size restriction is needed.

Two nonnegative physical tests prove this. An untilted odd window bounds how negative the original-cutoff coefficient may be; a derivative window at a slightly larger cutoff requires an exponentially more negative coefficient. Their incompatible requirements rule out the entire fixed-price profile. Mixtures with new cutoffs accumulating at the original gap are not covered.

The [entry](../ENTRY.md) was read in full. The actual interior inverse, threshold coefficient, and compact anchors are those of [intrinsic initialization](intrinsic-initialization.md). The nonnegative untilted test and its full tail energy are in [positive-cone coercivity](positive-cone-coercivity.md); the sign-compatible derivative test is in [positive annulus variation](neutral-dual-bound.md). The source and tail estimates are the admitted full-kernel statements used in [intrinsic annulus sign](intrinsic-annulus-sign.md). This new exclusion concerns an actual candidate family and awaits independent review.

## Fixed inverse and transported anchor

Set $D=\kappa a$, $C=\beta a$, with $\kappa=.15$, $\beta=.36$, and keep the unit atom $\nu_a=\delta_{(D,0)}$ separate. Define

$$
q_{0,a}=-P_D^{-1}(\rho_a^{\rm MWK}+R\nu_a)|_{\Omega_D},
\qquad
\tau_a=6-t(\nu_a+q_{0,a}\,d\omega).
\tag{DTT-1}
$$

The density $q_{0,a}$ is extended by zero. Its complete continuum

$$
r_a^{\rm raw}=\rho_a^{\rm MWK}+R\nu_a+Pq_{0,a}
\tag{DTT-2}
$$

vanishes on $\Omega_D$, excluding the protected atom. The admitted bounds are

$$
\limsup a^{-1}\log\sqrt{Q(q_{0,a})}\le R_\kappa,
\qquad
\limsup a^{-1}\log(1+|\tau_a|)\le L(\kappa),
\qquad
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)},
\quad L(b)=4\pi[\sqrt{b(1+b)}-b].
\tag{DTT-3}
$$

Let $\theta_{B,C}$ denote the compact unit-threshold minimum anchor that has zero complete response on $\Omega_B$. On $\Omega_C\setminus\Omega_B$, its full response is $\zeta_B/(\mathfrak c_B-\mathfrak c_C)$, including its direct density.

Fix $\kappa<b_0<\beta$. Consider any admitted real signed family

$$
q_a=q_{0,a}+u_a\theta_{D,C}
+\int_{b_0a\le B<C}\theta_{B,C}\,d\lambda_a(B),
\qquad
u_a+\lambda_a([b_0a,C))=\tau_a.
\tag{DTT-4}
$$

The integral may be a finite sum. In the general case, admission means that it defines an ordinary density with the stated convergent completion and threshold identities. Its coefficients may depend on charge and may have either sign, with no uniform size bound. The last identity gives the exact source threshold $6$.

Every later anchor has zero complete response on $\Omega_{b_0a}$. Consequently the actual continuum on the initial collar is exactly

$$
r_a=r_a^{\rm raw}+u_a A_{D,C},
\qquad
A_{D,C}:=(P\theta_{D,C})|_X
=\frac{\zeta_D}{\mathfrak c_D-\mathfrak c_C},
\quad X=\Omega_C\setminus\Omega_D.
\tag{DTT-5}
$$

Thus every admissible later mixture leaves only one adjustable price profile on this collar.

## Two nonnegative windows

Choose two fixed scaled cutoffs

$$
\kappa<s<t<\min\!\left\{b_0,\frac\kappa{1-\kappa}\right\}.
\tag{DTT-6}
$$

They are chosen before the charge limit. Let $v_{a,s}$ be the compact clipping of $-U_{sa}$ used in the positive-cone note: it agrees with $-U_{sa}$ below $sa-1$, vanishes above $sa$, and is nonnegative at every physical point with $E\ge D$.

Let $w_{a,t}$ be the compact derivative-window test from the positive-annulus dual construction. Its full odd window is

$$
W_{a,t}=a\ell_t U_{ta}-\partial_tU_{ta},
\qquad
L'(t)<\ell_t<\partial_t\!\left(4\pi[\sqrt{t(t-\kappa)}-t]\right),
\qquad W_{a,t}(0)=a\ell_t>0.
\tag{DTT-7}
$$

The compact $w_{a,t}$ is nonnegative for $E\ge D$ and supported in $E\le ta$. Both tests are therefore nonnegative on the relevant annulus and supported inside $\Omega_{b_0a}$. Their removed tails have square-root form norms at most $e^{-4\pi sa+o(a)}$ and $e^{-4\pi ta+o(a)}$, respectively.

The actual raw continuum has the two opposite pairings

$$
\boxed{
\langle v_{a,s},r_a^{\rm raw}\rangle_X
=e^{L(s)a+o(a)}>0,
\qquad
\langle w_{a,t},r_a^{\rm raw}\rangle_X
=-e^{L(t)a+o(a)}<0.}
\tag{DTT-8}
$$

Here all pairings are ordinary convergent physical pairings. To verify the source terms, put $\chi_a^{\rm raw}=\nu_a+q_{0,a}\,d\omega$, whose threshold is $6-\tau_a$. The exact full-window identities are
$\int(-U_{sa})\,d[P\chi_a^{\rm raw}]=6-\tau_a$
and
$\int W_{a,t}\,d[P\chi_a^{\rm raw}]=-a\ell_t(6-\tau_a)$.
Their threshold contributions have upper rate $L(\kappa)$, strictly below both vacuum rates in (DTT-8), because $L$ is strictly increasing.

The tail paired with $q_{0,a}$ has upper rate $R_\kappa-4\pi s<L(s)$, and similarly at $t$. The protected atom has a separately polynomial column bound; its direct test value has a negative cold action and is subleading. The compact full-vacuum pairings have the signs and attained rates in (DTT-8). The denominator remainder and every spin row are retained. Subtracting the protected atom converts those complete-measure identities to the displayed continuum pairings.

## Exact coefficient signs of the price response

The unit-threshold anchor has $\sqrt{Q(\theta_{D,C})}=e^{4\pi\kappa a+o(a)}$. Its zero response on $\Omega_D$ and the same full-window identities give

$$
\boxed{
\begin{aligned}
\langle v_{a,s},A_{D,C}\rangle_X
&=1+O\!\left(e^{-4\pi(s-\kappa)a+o(a)}\right),\\
\langle w_{a,t},A_{D,C}\rangle_X
&=-a\ell_t+O\!\left(e^{-4\pi(t-\kappa)a+o(a)}\right).
\end{aligned}}
\tag{DTT-9}
$$

These are estimates of the actual unit-price coefficients before multiplication by $u_a$. Form Cauchy--Schwarz bounds each removed-tail pairing by its tail norm times the anchor norm. Thus the first coefficient is positive and the second is negative for every sufficiently large charge, regardless of how large or small $u_a$ is. No error bound independent of $u_a$ is asserted after multiplication; only these exact coefficient signs and ratios are used.

If the continuum (DTT-5) were nonnegative throughout $\Omega_{b_0a}\setminus\Omega_D$, its pairings with both nonnegative tests would be nonnegative. Equations (DTT-8)--(DTT-9) would force

$$
u_a\ge-e^{L(s)a+o(a)},
\qquad
u_a\le-\frac{e^{L(t)a+o(a)}}{a\ell_t(1+o(1))}.
\tag{DTT-10}
$$

Since $L(t)>L(s)$, the intervals in (DTT-10) are disjoint for all sufficiently large $a$. This proves

$$
\boxed{\text{No family of the form (DTT-4) has a nonnegative initial collar.}}
\tag{DTT-11}
$$

The conclusion holds for every real coefficient $u_a$ at each sufficiently large charge. In particular, exponential enhancement or a sign reversal of the original-cutoff anchor does not evade the obstruction: it helps one test while violating the other.

## Energy availability is not the missing condition

The simplest delayed candidate is $q_a=q_{0,a}+\tau_a\theta_{ba,C}$, with fixed $\kappa<b<\beta$. It satisfies the exact inner clearing and threshold identities and has the root-energy upper bound

$$
\limsup a^{-1}\log\sqrt{Q(q_a)}
\le R_\kappa+4\pi(b-\kappa).
\tag{DTT-12}
$$

This lies below $4\pi\sqrt\beta$ whenever
$b<\kappa+\sqrt\beta-\sqrt{\kappa(1+\kappa)}=.3346688068\ldots$.
Positive probability mixtures supported in a fixed interval $[b_0a,b_1a]$ have the same upper bound with $b_1$, by the form triangle inequality. Nevertheless all these candidates fail (DTT-11). The failure is their actual cold sign, not lack of an exterior energy budget.

The theorem concerns transport of the threshold anchor while the interior inverse $q_{0,a}$ is held fixed. It does not exclude changing that inverse source, using a new cutoff at a shrinking distance from $D$, or a dense cutoff family accumulating at $D$. Those mechanisms change the initial collar's functional profile instead of adjusting the single price in (DTT-5). No full nonnegative repair or improved gap follows from this exclusion.
