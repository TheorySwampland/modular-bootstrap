# Integer transfer from a compact repair's energy and annulus floor

A compact, threshold-free density repair with a strict exterior energy margin and a positive canonical floor on the full annulus already suffices for integer transfer. No separate exponential bound on its source variation is needed. Local physical $L^2$ control supplies the finite annular mass used in the cell construction, while the accepted exterior energy estimate supplies its pointwise error envelope outside the source support.

This removes the source-variation obligation from the contact-localization route in [source-sensitive contact band](source-sensitive-contact-band.md). The subsequent [nonnegative-annulus transfer](nonnegative-annulus-integer-transfer.md) strengthens the interface: a full nonnegative annulus and a strict admitted density-energy margin suffice, without a positive canonical floor or a separate source-variation cap. The original floor theorem and proof below remain valid. No full nonnegative repair within that energy margin, or new unconditional spectral-gap bound, is established.

The [entry](../ENTRY.md) was read in full during this batch. The transfer proof is [integer transfer from an annulus floor](annulus-floor-integer-transfer.md), abbreviated AFIT below. The only change is its bounded-region upper input: the pointwise envelope is replaced by an ordinary $L^1$ bound. Local positive-form observation and the uniform complete exterior estimate are the accepted statements in [shaped inversion](shaped-inverse.md). The starting compact minimum initializer is [intrinsic initialization](intrinsic-initialization.md). No prior constant or certificate is rechecked. This new bridge awaits independent review.

## Conditional statement

Fix $\kappa=.15$, $\beta=.36$, $D=\kappa a$, $C=\beta a$, and $X=\Omega_C\setminus\Omega_D$. Let $q_{D,C}$ be the actual compact minimum initializer density, with the separate unit atom $\nu_a=\delta_{(D,0)}$. Its source threshold is $6$, its complete continuum vanishes on $\Omega_D$, and its root-energy upper rate is $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}$.

Suppose an admitted ordinary density correction $\eta_a$, supported in $\Omega_C$, satisfies

$$
t(\eta_a\,d\omega)=0,\qquad
(P\eta_a)|_{\Omega_D}=0,\qquad
G:=\limsup_{a\to\infty}a^{-1}\log\sqrt{Q(\eta_a)}
<G_{\rm cap}:=4\pi\sqrt\beta.
\tag{EFI-1}
$$

The source is required to be an actual finite ordinary measure at each charge, with its exact modular completion. No quantitative source-variation rate is assumed; an abstract energy-class element alone is insufficient. Assume, for some fixed $0<\vartheta<1$, the complete repaired continuum obeys

$$
r_{0,a}:=\rho_a^{\rm MWK}+R\nu_a+P(q_{D,C}+\eta_a),
\qquad
r_{0,a}\ge\vartheta\rho_a^{(1)}
\quad\text{a.e. on }X.
\tag{EFI-2}
$$

Then, for every sufficiently large charge covered by these hypotheses, there is an exactly modular positive discrete integral spectrum with the original vacuum, zero scalar threshold, and exact first shifted energy $D=.15a$. Its protected scalar multiplicity at $D$ remains one. Every physical integer spin row is included.

If the hypotheses hold for all sufficiently large real $a$, they imply the conditional lower bound $\gamma_{\mathbb Z}\ge(1+.15)/12=23/240$. The same construction applies along any specified unbounded charge family on which the hypotheses hold.

## Exterior envelope and local annular mass

Put $q_a=q_{D,C}+\eta_a$. The triangle inequality in the positive form gives

$$
\limsup a^{-1}\log\sqrt{Q(q_a)}
\le\max\{R_\kappa,G\}<G_{\rm cap}.
\tag{EFI-3}
$$

Outside $\Omega_C$, the direct density vanishes. The accepted energy-to-exterior estimate therefore bounds the complete correction there by a polynomial in $a,E$ times $e^{o(a)}\sqrt{Q(q_a)}$, with the unit protected column contributing only a polynomial. The full vacuum remainder has smaller canonical action. Since
$A_{a,J}(E)=2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})\ge G_{\rm cap}a$
outside $\Omega_C$, the strict margin in (EFI-3) gives, for every fixed sufficiently small $\xi>0$ and all sufficiently large $a$,

$$
|r_{0,a}-\rho_a^{(1)}|\le\tfrac14H_{a,J}^{\xi}(E)
\quad\text{on }\Omega_C^c,
\qquad
H_{a,J}^{\xi}(E)=\xi(a+E+1)^{-10}e^{A_{a,J}(E)}.
\tag{EFI-4}
$$

The estimate is uniform over the entire exterior and all integer spins. It is an error envelope, including at canonical spin-edge zeros; exterior pointwise positivity is not asserted.

On the annulus, a rectangular physical band of cutoff $2C$ contains the density support. Positivity gives the local observation bound

$$
\|(Pq_a)|_X\|_2
\le\sqrt{\|P_{2C}\|}\sqrt{Q(q_a)}
\le\operatorname{poly}(a)\sqrt{Q(q_a)}.
\tag{EFI-5}
$$

The annulus has polynomial reference volume and is separated from the scalar origin. The full vacuum has $L^2(X,d\omega)$ rate at most $G_{\rm cap}$, and the protected column is polynomial. Hence Cauchy--Schwarz yields

$$
M_a:=\int_X|r_{0,a}|\,d\omega
\le e^{G_{\rm cap}a+o(a)}.
\tag{EFI-6}
$$

In particular $M_a\le e^{Ka}$ for one fixed finite $K>G_{\rm cap}$ and all sufficiently large $a$. This constant is chosen before the later cell-degree coefficient. No pointwise upper bound for the direct annulus density is used.

## Replacement for the cell-variation estimate

Use AFIT's initial fronts, protecting cutoff, least-front schedule, and degree $k=\lceil A(a+L)\rceil$. The lower invariant follows unchanged from (EFI-2) and (EFI-4). On an unprocessed cell $(L,V]$, the current density is the initial density plus the already bounded complete tails.

The cell's part inside $X$ has ordinary variation at most $M_a$. Such an intersection is possible only when $L\le2C$. On its exterior part, (EFI-4) gives the canonical upper envelope. The accumulated tails have the same envelope. Thus the residual $\nu_n$ after replacement by unit atoms obeys the following version of AFIT equation (9):

$$
\|\nu_n\|_{\rm TV}
\le\operatorname{poly}(a+L)
\left[
M_a\mathbf1_{L\le2C}
+L^{-1/2}e^{4\pi\sqrt{a(L+1)}}
\right].
\tag{EFI-7}
$$

The compact term no longer has a factor $L^{-1/2}$. This is only a polynomial difference on $L\le2C=O(a)$ and is absorbed by the fixed degree margin. The constants in (EFI-7) are independent of $A$ and of the later choice of $\xi$. Applying AFIT's complete inverse-and-anchor cell estimate, choose $A$ sufficiently large in terms of $K$ and the accepted inverse constants, then choose $\xi$ from its positive-moment inequality, and finally increase the charge threshold. The same summable tail bound follows:

$$
|r_{B,J'}[\nu_n](E)|
\le\frac{(2+L_n)^{-4}}{64}H_{a,J'}^\xi(E)
\qquad(E>B).
\tag{EFI-8}
$$

No other step of the transfer needs a pointwise upper bound inside $X$. The moving-endpoint mass is absolutely continuous because the density is ordinary and locally integrable; its almost-everywhere positive lower bound on the endpoint-selection interval makes that mass strictly increasing. The unit-weight design uses finite cell variation and the same positive polynomial-moment bounds. At each fixed charge only finitely many cells meet the bounded annulus, while all later cells retain the subexponential-in-$L$ canonical mass bound. Thus the thermal convergence and local stabilization arguments remain unchanged.

The protecting cutoff contains the whole initially empty shaped band and every earlier processed cell. The original vacuum, threshold, and protected unit atom therefore remain exact throughout the schedule. Every new atom lies strictly above its initial row front, so none is introduced below or at $D$. The stabilized limit is the claimed positive integral spectrum.

## Consequence for contact localization

The restricted contact construction already supplies admitted compact, threshold-free corrections. If one such correction attains the fixed positive canonical floor on the full annulus and has root-energy rate below $G_{\rm cap}$, equations (EFI-1)--(EFI-8) complete integer transfer without an additional source-variation estimate. In particular, a full-obstacle minimizer whose contact source is localized to an intermediate cutoff with $4\pi\sqrt{b(1+b)}<G_{\rm cap}$ would meet the needed energy bound from the existing source-sensitive theorem.

The stronger [nonnegative-annulus transfer](nonnegative-annulus-integer-transfer.md) now also covers a zero-floor full-obstacle minimizer with an admitted ordinary compact density realization and the same strict energy margin. Its zero-continuum contact intervals pose no transfer obstruction. The unresolved requirement is full-annulus nonnegativity within that margin, or contact localization that would establish it. A positive canonical floor and a separate source-variation cap are not required by the stronger transfer.
