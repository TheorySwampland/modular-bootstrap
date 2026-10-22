# Full energy of the causal scalar repair

For the exact integer-row causal repair, the complete inverse-energy question reduces to one positive moment of the **actual** scalar deficit. Define

$$
\mathcal M_a=
\int_g^{.18a}
\exp\!\left(4\pi\sqrt{C(C-E)}\right)
\left(\varepsilon\rho^{(1)}_{a,0}(E)-r_{{\rm init},0}(E)\right)_+
\frac{dE}{E},
\qquad C=.36a,
\tag{1}
$$

and let \(\mathcal E_a=\|P_C^{-1/2}y_a\|\) be the inverse root energy of its prescribed band response. For every \(\epsilon>0\),

$$
\boxed{
e^{-\epsilon a}\mathcal M_a
\le\mathcal E_a
\le e^{(D_0+\eta+\epsilon)a}+e^{\epsilon a}\mathcal M_a
}
\tag{2}
$$

for all sufficiently large \(a\), where

$$
D_0=6.255759902696\ldots,
\qquad 0<\eta<.010242952037\ldots
\tag{3}
$$

is the fixed loss in the original initializer. Consequently

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal E_a
<4\pi\sqrt{.36}
\quad\Longleftrightarrow\quad
\limsup_{a\to\infty}\frac1a\log\mathcal M_a
<4\pi\sqrt{.36}.
}
\tag{4}
$$

This is specific to the causal source and donor correlation. The upper bound uses that correlation inside the complete inverse-column integral; the lower bound uses genuine lower-scale windows with their actual physical energy. It is not a replacement of the full operator by a selected frame.

The same statement holds for each fixed finite radial-jet order. No estimate uniform in a jet order growing with \(a\) is asserted. The moment in (1) is not bounded below the cap here. It can vanish, and the known deficit envelope is not treated as an attained rate.

The [entry](../ENTRY.md) was read in full. The response is the [exact integer-row repair](integer-window-repair.md), its fixed-jet extension is [finite radial window jets](finite-radial-window-jet.md), and the needed sourcewise Green comparison is proved in [causal window comparison](causal-window-comparison.md). The actual deficit comes from [scalar annulus redistribution](scalar-annulus-redistribution.md). The inverse-column and remote-anchor inputs are [shaped inversion](shaped-inverse.md).

## Actual source and measure convention

Keep

$$
\begin{gathered}
\kappa=.15,\quad \beta=.36,\quad g=\kappa a,
\quad C=\beta a,\quad \lambda=4\pi,\\
R(E,J)=\sqrt{C^2-CE+J^2/4},\qquad
r_* =\sqrt{\beta(\beta-\kappa)},\qquad
R_d=.7r_*a.
\end{gathered}
\tag{5}
$$

The nonnegative scalar measure is

$$
d\mu_a(E,J)=
\left(\varepsilon\rho^{(1)}_{a,0}(E)-r_{{\rm init},0}(E)\right)_+
\frac{dE}{E}\,\delta_{J,0},
\qquad g<E<.18a.
\tag{6}
$$

It is the already specified remote-anchor initializer's deficit, not a positive envelope substituted for it. In the ordinary radial coordinate it has a bounded density \(f_a(R)\,dR\) on the scalar row. Put

$$
r_- =\sqrt{\beta(\beta-.18)},
\qquad r_-a\le R\le r_*a
\quad\text{on }\operatorname{supp}\mu_a.
\tag{7}
$$

The exact causal construction gives a signed measure

$$
dy_a=d\mu_a-d\nu_a,
\qquad
y_a=M K^N(\chi W_a),
\quad W_a=G_N*(M^{-1}\mu_a),
\tag{8}
$$

with \(M:R^m\), \(m=65\), \(N=98\). For fixed jet order \(\ell\), replace these by \(m=65+2\ell\), \(N=98+3\ell\). All are fixed while \(a\to\infty\).

When \(y_a\) is placed in the Hilbert inverse, the same symbol denotes its density relative to \(d\omega\). The construction's ordinary radial density is converted using

$$
d\omega_J=
\frac{2R}{C\sqrt{E^2-J^2}}\,dR.
\tag{9}
$$

All source and donor supports stay a macroscopic distance from the physical spin edge and from \(R=0\). These conversions and their inverses cost only powers of \(a\).

## Sourcewise critical weight

The donor lies in a slab \(R=R_d+O_\ell(1)\), with the causal cone relating each donor point to its source point. The sourcewise Green and commutator estimates give

$$
\boxed{
\int e^{\lambda R}\,d|\nu_a|
\le\operatorname{poly}_\ell(a)
\int e^{\lambda R_0}\,d\mu_a(R_0)
=\operatorname{poly}_\ell(a)\mathcal M_a.
}
\tag{10}
$$

The propagation factor \(e^{\lambda(R_0-R)}\) and the critical observation factor \(e^{\lambda R}\) multiply to the source weight \(e^{\lambda R_0}\). This is where the source and donor correlation is used. Replacing the source first by its largest density would lose (10).

The Green kernel contains translated atoms. Equation (10) is a measure inequality after integrating the donor variable and applying positive Fubini; it does not assert an \(L^1\)-to-pointwise bound on arbitrary bounded deficits.

In fact the signed critical moment is preserved exactly:

$$
\int e^{\lambda R}\,d\nu_a=\mathcal M_a.
\tag{11}
$$

The adjoint annihilator kills \(R^m e^{\lambda R}\), because \(N>m\). Compact support therefore gives \(\int e^{\lambda R}\,dy_a=0\). Thus the critical donor weighted variation is between \(\mathcal M_a\) and a polynomial multiple of it; an exponential gain at this endpoint is unavailable from absolute variation.

For every fixed \(q>\lambda\), the same estimates, or (10) and the slab support, imply

$$
\int e^{qR}\,d|y_a|
\le\operatorname{poly}_{q,\ell}(a)
e^{(q-\lambda)r_*a}\mathcal M_a.
\tag{12}
$$

Here the source term uses \(R_0\le r_*a\); the donor term has the smaller factor \(e^{(q-\lambda)R_d+O_{q,\ell}(1)}\).

## Upper bound for the complete inverse

The accepted full inverse-column estimate, by energy duality, is

$$
\left\|P_C^{-1/2}R_{\Omega_C,x}\right\|
\le\operatorname{poly}_q(a)e^{qR(x)},
\qquad q>4\pi,
\tag{13}
$$

uniformly over the source and donor supports. Their rows satisfy \(|J|<C\). The full arithmetic and scalar rank terms are present in (13).

Since \(y_a\) is a Hilbert density, the inverse identity gives

$$
P_C^{-1/2}y_a
=P_C^{1/2}y_a-P_C^{-1/2}R_Cy_a.
\tag{14}
$$

Minkowski's inequality, (12)–(14), and the polynomial bound on \(\|P_C\|\) imply

$$
\mathcal E_a
\le\operatorname{poly}(a)\|y_a\|_{\mathcal H_C}
+\operatorname{poly}_{q,\ell}(a)
e^{(q-4\pi)r_*a}\mathcal M_a.
\tag{15}
$$

No Hilbert norm is assigned to an atomic Green kernel; the columns are integrated against finite measures before this inequality is used.

The established source and donor density estimates give

$$
\limsup_{a\to\infty}\frac1a\log\|y_a\|_{\mathcal H_C}
\le R_0+\eta+.3\lambda r_*
=D_0+\eta,
\qquad R_0=5.219205700775\ldots .
\tag{16}
$$

There are \(O(a)\) donor rows, a fixed radial slab width for each fixed \(\ell\), and an \(O(a)\) scalar source interval. Equation (9) adds only polynomial factors. In particular, the direct Hilbert term in (15) is already strictly below the required cap.

Choose \(q>4\pi\) so close to it that \((q-4\pi)r_*<\epsilon/2\), and absorb the remaining polynomial factors into \(e^{\epsilon a/2}\). This proves the upper inequality in (2). The parameter \(q\) is only a propagation estimate for the already fixed response. Changing it does not change the original initializer or the actual deficit.

## Lower bound from genuine smaller windows

Fix \(.276<\gamma<\beta\). Let \(V_{\gamma a}\) be the corrected zero-origin radial window and

$$
F_{\gamma,a}=\mathbf1_{\Omega_C}V_{\gamma a}.
\tag{17}
$$

These are actual Hilbert vectors. The [macroscopic window energy theorem](macroscopic-window-energy.md) gives

$$
Q_C(F_{\gamma,a})\le\operatorname{poly}_\gamma(a)e^{-8\pi\gamma a}.
\tag{18}
$$

The zero-origin correction is important: a unit-origin window itself is not a scalar Hilbert vector. The unit-origin identity will instead be used only for the threshold coefficient below.

All source and donor energies lie strictly below \(\gamma a\) for large \(a\). On these supports \(V_{\gamma a}>0\) and

$$
V_{\gamma a}(ax,J)
=\exp\left[
4\pi a\sqrt{\gamma(\gamma-x)}-4\pi\gamma a+O_\gamma(\log a)
\right].
\tag{19}
$$

The sourcewise comparison in the companion note proves

$$
\int |V_{\gamma a}|\,d|\nu_a|
\le\operatorname{poly}_{\gamma,\ell}(a)e^{-\Delta_\gamma a}
\int V_{\gamma a}\,d\mu_a,
\tag{20}
$$

where \(\Delta_\gamma>\tfrac23(\beta-\gamma)>0\). This bound is uniform for the actual nonnegative measure, including arbitrarily small or irregular bounded deficits. It keeps every donor row.

The underlying phase comparison is elementary. At scalar source and donor radii write

$$
D_\gamma(r)=
\sqrt{\gamma(\gamma-\beta)+(\gamma/\beta)r^2}.
\tag{21}
$$

On the entire radial interval in use, \(D_\gamma'(r)>1\). A deeper donor therefore loses more window action than the causal kernel gains from \(e^{4\pi(R_0-R)}\). Nonzero spin only decreases the donor's radial-window action. This strict inequality disappears at \(\gamma=\beta\), consistently with the exact endpoint cancellations.

For nonzero \(\mu_a\), (20) yields

$$
\int V_{\gamma a}\,dy_a
=\left[1+O\!\left(\operatorname{poly}(a)e^{-\Delta_\gamma a}\right)\right]
\int V_{\gamma a}\,d\mu_a>0.
\tag{22}
$$

Energy duality with (17)–(18) consequently gives

$$
\mathcal E_a
\ge\operatorname{poly}_{\gamma,\ell}(a)^{-1}
\int
e^{4\pi a\sqrt{\gamma(\gamma-E/a)}}\,d\mu_a(E).
\tag{23}
$$

On \(E/a\in[\kappa,.18]\), the exponent in (23) converges uniformly to \(4\pi\sqrt{\beta(\beta-E/a)}\) as \(\gamma\uparrow\beta\). For any \(\epsilon>0\), first choose one fixed \(\gamma<\beta\) sufficiently close to it, then take \(a\) large. This proves the lower inequality in (2). When \(\mu_a=0\), both the constructed response and its energy are zero, so the inequality is automatic.

Writing \(L_{\mathcal M}=\limsup a^{-1}\log\mathcal M_a\), (2) proves

$$
L_{\mathcal M}
\le\limsup a^{-1}\log\mathcal E_a
\le\max\{D_0+\eta,L_{\mathcal M}\}.
\tag{24}
$$

Since \(D_0+\eta<4\pi\sqrt\beta\), equation (4) follows. This retains the actual positive moment rather than replacing it by \(e^{R_0a}\).

## Complete threshold correction

Let \(\lambda_a=P_C^{-1}y_a\), and put \(z_a=t(\lambda_a\,d\omega)\). The original causal repair annihilates the unit-origin window at \(C\), so the accepted identity gives

$$
|z_a|\le\operatorname{poly}(a)e^{-4\pi C}\mathcal E_a.
\tag{25}
$$

Choose a complete remote unit-threshold anchor \(\theta_C\) whose positive-energy band response on \(\Omega_C\) is zero. Its full quadratic energy satisfies \(\sqrt{Q(\theta_C)}\le\operatorname{poly}(a)e^{q_CC}\), for any allowed fixed \(q_C>4\pi\). Define
\(\eta_a=\lambda_a-z_a\theta_C\).

There is exact energy orthogonality, not only a triangle estimate:

$$
\langle\lambda_a,P\theta_C\rangle=0,
\qquad
\boxed{Q(\eta_a)=\mathcal E_a^2+z_a^2Q(\theta_C).}
\tag{26}
$$

The first equality follows because \(\lambda_a\) is supported in \(\Omega_C\), where the complete anchor response vanishes. Use any common larger band containing both seeds to interpret the quadratic form. Hence the anchor cannot cancel the inverse energy of the prescribed response. Equations (25)–(26) also give

$$
\mathcal E_a\le\sqrt{Q(\eta_a)}
\le\operatorname{poly}(a)e^{(q_C-4\pi)C}\mathcal E_a.
\tag{27}
$$

If (1) has a strict margin below the cap, choose \(q_C\) sufficiently close to \(4\pi\), then fix that anchor before the charge limit. The complete threshold-free repair retains the margin. Its direct anchor density is included in these statements.

## Combining with the original initializer

The original gap atom must be kept separate from Hilbert energy. Let \(D=\kappa a\), write \(\rho_D\) for the full MWK density restricted to \(\Omega_D\), and put

$$
\begin{aligned}
\sigma_D&=M_a\delta_{(g,0)}-\rho_D\,d\omega,&
f_D&=P_D^{-1}(R\sigma_D)|_{\Omega_D},\\
\zeta_D&=t(\sigma_D)-t(f_D\,d\omega),&
h_{{\rm init},a}&=-\rho_D-f_D+(6-\zeta_D)\theta_D.
\end{aligned}
\tag{28}
$$

The full seed added to MWK is exactly
\(M_a\delta_{(g,0)}+h_{{\rm init},a}\,d\omega\). The continuous part is a Hilbert vector on a fixed-multiplier band containing the remote anchor.

The established complete-column estimate implies

$$
\limsup_{a\to\infty}\frac1a\log\sqrt{Q(h_{{\rm init},a})}
\le R_\kappa(q_D)<R_0+\eta<4\pi\sqrt\beta.
\tag{29}
$$

To verify the energy interface, \(\rho_D\) has Hilbert norm of rate at most \(4\pi\sqrt\kappa\); its scalar-origin factor and nonzero-spin edge measure are integrable. The energy of \(f_D\), and \(|\zeta_D|\sqrt{Q(\theta_D)}\), are bounded by integrating the same complete input columns against \(|\sigma_D|\). Their source-specific maximum is \(R_\kappa(q_D)\). The six-anchor term has the smaller rate \(q_D\kappa\). This uses the actual fixed anchor chosen for the initializer, not a different minimum-energy anchor.

For the combined continuous seed, the quadratic-form triangle and reverse triangle give

$$
\left|
\sqrt{Q(h_{{\rm init},a}+\eta_a)}-\sqrt{Q(\eta_a)}
\right|
\le\sqrt{Q(h_{{\rm init},a})}.
\tag{30}
$$

Thus the initial continuous correction cannot cancel a contribution whose exponential rate reaches or exceeds the larger cap. A strict cap for the combined continuous seed is equivalent to one for the added complete repair. The raw gap atom has no Hilbert norm assigned to it; its complete exterior column is retained separately and has rate at most \(4\pi\sqrt\kappa\), below the cap.

Consequently the moment criterion (4), with a margin-preserving choice of the new anchor, also governs this combined **energy-based** exterior budget. It is not a universal impossibility statement about final positivity: that positivity problem still includes the untouched nonzero-spin deficits and the complete exterior density.

## The remaining scalar estimate

The exact missing inequality is

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\int_g^{.18a} e^{4\pi\sqrt{C(C-E)}}
\left(\varepsilon\rho^{(1)}_{a,0}-r_{{\rm init},0}\right)_+
\frac{dE}{E}
<4\pi\sqrt\beta.
}
\tag{31}
$$

The [local deficit-rate criterion](scalar-deficit-rate.md) states this equivalently in terms of the actual deficit masses on small macroscopic intervals. At the inner edge their allowed rate is \(4.084641695545\ldots\), requiring more than \(.782292715623\ldots\) suppression relative to canonical scalar order. These are requirements, not established lower or upper rates for the actual deficit.

The current pointwise envelope only gives \(\mathcal M_a\le e^{(R_0+\eta+4\pi r_*+o(1))a}\), of rate \(8.67438637384\ldots+\eta\), which does not settle (31). Exact signed window identities constrain positive part minus negative part. The already proved positive canonical reservoir has normalized untilted-window action \(4\pi\sqrt{\beta(1+\beta)}=8.792868305415\ldots\), itself above the desired cap. Keeping that positive exterior in the balance therefore does not turn the signed identity into the needed upper bound on (31).

A further result must control the sign-resolved scalar response of the specific initializer, or directly estimate its weighted positive deficit. The new theorem shows that fixed-order causal window cancellation does not hide an additional operator loss once that scalar estimate is available, and also that it cannot replace that estimate.
