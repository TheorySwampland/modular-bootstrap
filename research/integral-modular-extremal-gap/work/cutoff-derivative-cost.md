# Boundary measure and cost of dense cutoff mixtures

A collapsing signed cutoff pair has a legitimate ordinary-measure limit: the cutoff derivative creates atoms on the moving shaped boundary, together with a regular inverse and threshold correction. Its density energy diverges as the pair collapses, while its ordinary variation can stay bounded. This is an actual change of the initialized response, unlike a spike placed in a remote positive collar.

That distinction does not provide a cheap positivity repair. The derivative's boundary variation and the square-root energy of its regular part both have rate at most $R(b)=4\pi\sqrt{b(1+b)}$. The mixed measure–energy obstruction therefore excludes subexponential-strength derivative repairs at every $b<\kappa/(1-\kappa)$. More generally, it imposes a new necessary weighted $L^1$ cost on dense cutoff mixtures. This excludes exponentially large coefficients caused solely by near-coalescing cutoffs, even when their density energy is arbitrarily large.

The [entry](../ENTRY.md) was reread in full. The compact minimum initializer and fixed-separated-cutoff obstruction are in [nested cutoff mixture](nested-cutoff-mixture.md); the intrinsic differential identities are in [constrained cutoff flow](constrained-cutoff-flow.md). The mixed measure–energy test is in [response concentration](response-concentration.md), and the boundary-column estimates are in [minimum energy anchor](minimum-energy-anchor.md). All operators and sources below retain the full completed kernel, every spin and the complete vacuum. These new deductions await independent review. No numerical certificate or charge scan was rerun.

## Fixed compact family

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\qquad C=\beta a,\qquad
\nu=\delta_{(D,0)}.
\tag{CDC-1}
$$

The atom $\nu$ is the same at every clearing cutoff. For $D\le B<C$, write $I_B=\Omega_B$, $P_B=1+R_{I_B}$ and

$$
\begin{aligned}
q_B^0&=-P_B^{-1}(\rho_a^{\rm MWK}+R\nu)|_{I_B},\\
\tau_B&=6-t(\nu+q_B^0d\omega),\\
\Gamma_{B,C}&=\mathfrak c_B-\mathfrak c_C,\\
\theta_{B,C}&=(\eta_C-\eta_B)/\Gamma_{B,C},\\
p_B&=q_B^0+\tau_B\theta_{B,C},\\
r_B&=\rho_a^{\rm MWK}+Pp_B+R\nu.
\end{aligned}
\tag{CDC-2}
$$

Thus $p_B$ is supported in $I_C$, $t(\nu+p_Bd\omega)=6$, and $r_B=0$ on $I_B$. Put $J_C(B)=Q(p_B)$. Minimum-energy orthogonality gives

$$
Q(p_B,p_{B+h}-p_B)=0,
\qquad
Q(p_{B+h}-p_B)=J_C(B+h)-J_C(B).
\tag{CDC-3}
$$

The compact family is used so that every difference and mixture is an actual source in the prescribed outer band. Its threshold denominator is $\Gamma_{B,C}$, rather than the intrinsic denominator $\mathfrak c_B$.

## Boundary derivative as an ordinary measure

At a cutoff away from a spin birth, $2B\notin\mathbb Z$, define

$$
z_j(B)=(\tau_j(B),j),
\qquad
\tau_j(B)=B+\frac{j^2}{4B},
\qquad |j|<2B.
\tag{CDC-4}
$$

Use the exterior trace of $r_B$ at these points. The physical measure has the exact boundary derivative

$$
\frac{d}{dB}\int_{I_B}F\,d\omega
=\frac1B\sum_{|j|<2B}F(z_j(B))
\tag{CDC-5}
$$

for continuous row functions. For $j\ne0$, this follows from

$$
\frac{\tau_j'(B)}{\sqrt{\tau_j(B)^2-j^2}}=\frac1B;
$$

the scalar row has the same ratio $\tau_0'(B)/\tau_0(B)=1/B$.

For a boundary point $z$, retain the actual inverse column and define the threshold-zero ordinary column

$$
f_{B,z}=P_B^{-1}R_{I_B,z},
\qquad
\mathsf k_{B,C,z}
=\delta_z-f_{B,z}d\omega
-\zeta_B(z)\theta_{B,C}d\omega.
\tag{CDC-6}
$$

Its support is in $I_C$, its threshold is zero, and its complete response vanishes in the strict interior of $I_B$. Its direct boundary atom is retained. The weak ordinary-measure derivative is

$$
\boxed{
\dot\chi_B
:=\mathop{\mathrm{w^*\!-\!lim}}_{h\downarrow0}
\frac{(p_{B+h}-p_B)d\omega}{h}
=-\frac1B\sum_{|j|<2B}r_B(z_j(B))\,
\mathsf k_{B,C,z_j(B)}.}
\tag{CDC-7}
$$

The notation $\dot\chi_B=\partial_B(p_Bd\omega)$ denotes a measure derivative, not an ordinary density derivative. Write its atomic and regular parts as

$$
\dot\chi_B=\alpha_B+v_Bd\omega,
\qquad
\alpha_B=-\frac1B\sum_jr_B(z_j(B))\delta_{z_j(B)},
\qquad
A_B=\|\alpha_B\|_{\rm TV}
=\frac1B\sum_j|r_B(z_j(B))|.
\tag{CDC-8}
$$

Here and below the dot does not move the protected atom $\nu$.

One can prove (CDC-7) directly from the finite-shell Schur formula, without differentiating a singular Hilbert vector. For $X=I_{B+h}\setminus I_B$, that formula uses

$$
T_X=1+K_B|_X-\frac{\zeta_B|_X\otimes\zeta_B|_X}{\Gamma_{B,C}},
\qquad u_X=T_X^{-1}r_B|_X,
$$

$$
(p_{B+h}-p_B)d\omega
=-u_X\mathbf1_Xd\omega
+\int_Xu_X(z)f_{B,z}d\omega(z)\,d\omega
+\theta_{B,C}d\omega\int_X\zeta_B(z)u_X(z)d\omega(z).
\tag{CDC-9}
$$

At fixed $a,B$ away from births, the kernel on this thin shell is bounded and continuous. Its integral-operator norm on bounded row functions is $O_{a,B}(h)$, so $u_X=r_B+O_{a,B}(h)$ there. Equation (CDC-5) and continuity of the ordinary inverse columns prove (CDC-7). They also bound the weighted total variations of the difference quotients uniformly for sufficiently small $h$; the allowed weights include $1+\sqrt E\log(2+E)+|c_j|$.

If any coefficient in $\alpha_B$ is nonzero, convergence in (CDC-7) cannot hold in total-variation distance: every difference quotient is a density, whereas the limit has an atom. Weak convergence with controlled variation is the appropriate assertion.

At a spin birth, the one-sided derivative has an additional contribution from each newly opened row at $E=|j|$. For example, at $B_0=|j|/2$, its row mass over the new interval is $h/B_0+o(h)$ as $B=B_0+h$. The construction can simply avoid births; their discrete set is immaterial to cutoff integrals. To retain the protected unit exactly for a single derivative source, also take $B>D$: at $B=D$, the scalar boundary atom in (CDC-8) would be at the protected location itself.

## Quadratic energy and regular cost

The same shell calculation gives the compact-path derivative identity

$$
J_C'(B)=\frac1B\sum_jr_B(z_j(B))^2.
\tag{CDC-10}
$$

Consequently, if $J_C'(B)>0$,

$$
Q\!\left(\frac{p_{B+h}-p_B}{h}\right)
=\frac{J_C(B+h)-J_C(B)}{h^2}
=\frac{J_C'(B)}h+o(h^{-1}).
\tag{CDC-11}
$$

The measure in (CDC-7) has no assigned Hilbert energy. The divergence in (CDC-11) is the direct energy of a concentrating shell density.

Its regular part has a different bound. Put $g_{B,z}=-f_{B,z}-\zeta_B(z)\theta_{B,C}$. Since $f_{B,z}$ is supported in $I_B$ and the anchor has zero complete response there,

$$
Q(g_{B,z})=Q(f_{B,z})+
\frac{\zeta_B(z)^2}{\Gamma_{B,C}}.
\tag{CDC-12}
$$

Fix a macroscopic cutoff interval $\kappa a\le B\le b_1a$ with $b_1<\beta$. The actual endpoint-column estimate gives $\sqrt{Q(f_{B,z_j})}\le e^{o(a)}$ uniformly there. Normalized price propagation at the boundary gives $|\zeta_B(z_j)|\le e^{o(a)}\sqrt{\mathfrak c_B}$. Finally

$$
\inf_{B\le b_1a}\frac{\Gamma_{B,C}}{\mathfrak c_B}
\longrightarrow1.
$$

Thus there is a single $L_a=e^{o(a)}$ such that

$$
\sqrt{Q(g_{B,z_j})}\le L_a,
\qquad
\boxed{\sqrt{Q(v_B)}\le L_a A_B.}
\tag{CDC-13}
$$

These bounds remain uniform at one-sided boundary limits of the spin rows. The uniformity follows from the actual column estimates and the monotone intrinsic capacity; it is not an extrapolation of a fixed finite cutoff list.

For comparison, the ordinary inverse-column and compact-anchor estimates give the sufficient variation bound

$$
\|\dot\chi_B\|_{\rm TV}
\le e^{4\pi B+o(a)}A_B.
\tag{CDC-14}
$$

The full same-atom source estimate is uniform on the stated macroscopic interval and gives

$$
A_B\le e^{aR(B/a)+o(a)},
\qquad R(b)=4\pi\sqrt{b(1+b)}.
\tag{CDC-15}
$$

For clarity, the boundary estimate is obtained by evaluating the complete intrinsic source formula at $z_j(B)$, where the input propagation factor for a boundary column has zero exponent. The canonical source saddle gives $R(b)$; the atom fixed at $D$ has the smaller rate $4\pi\sqrt{b(b-\kappa)}$, and all remaining vacuum denominators have smaller rates on this cutoff interval. The compact-intrinsic boundary difference has the additional factor $e^{-8\pi(C-B)+o(a)}$. The fixed estimating parameter $q>4\pi$ may first be chosen uniformly on $b\in[\kappa,b_1]$, and then decreased to $4\pi$ after the charge limit. This proves (CDC-15) without a shrinking-collar asymptotic.

Combining (CDC-14)–(CDC-15) yields the upper variation rate $R(b)+4\pi b$ for a derivative at $B=ba+o(a)$. At the proposed outer cutoff, this sufficient bound lies below $4\pi\sqrt\beta$ when

$$
b<\frac{\beta}{1+2\sqrt\beta}=\frac9{55}.
\tag{CDC-16}
$$

This is an admissibility estimate, not a positivity assertion. Unlike the diverging quantity (CDC-11), the sum of boundary-atom variation and regular root energy has only rate $R(b)$.

## Dense cutoff mixture

Let $\mu_a$ be any finite signed measure on a cutoff interval $[B_0,B_1]\subset[D,b_1a]$ with total mass one. Its variation and number of atoms may depend arbitrarily on $a$. Define the cumulative tail

$$
H_a(s)=\mu_a([s,B_1]),\qquad B_0<s<B_1,
\qquad
p_{\mu_a}=\int p_B\,d\mu_a(B).
\tag{CDC-17}
$$

Integration by parts in the weak ordinary-measure sense gives

$$
p_{\mu_a}d\omega
=p_{B_0}d\omega+
\int_{B_0}^{B_1}H_a(s)
\bigl(\alpha_s+v_sd\omega\bigr)\,ds.
\tag{CDC-18}
$$

The atomic integral is interpreted weakly by its explicit boundary measures, not as a Bochner integral of $\delta_{z_j(s)}$ in total-variation norm. It is an ordinary finite measure whenever the variation integral below is finite. For an ordinary finite cutoff measure on this compact interval, all terms are defined at the fixed charge. Birth cutoffs form a null set in the $s$ integral.

Define the boundary variation transported by the cutoff control,

$$
\mathcal A_a(H_a)=
\int_{B_0}^{B_1}|H_a(s)|A_s\,ds.
\tag{CDC-19}
$$

Equation (CDC-18) supplies an actual decomposition of the completed source,

$$
\nu+p_{\mu_a}d\omega=\widetilde\alpha_a+\widetilde v_a d\omega,
$$

$$
\|\widetilde\alpha_a\|_{\rm TV}
\le1+\mathcal A_a(H_a),
\qquad
\sqrt{Q(\widetilde v_a)}
\le\sqrt{J_C(B_0)}+L_a\mathcal A_a(H_a).
\tag{CDC-20}
$$

Here $\widetilde\alpha_a$ contains the protected atom and the integrated moving-boundary measures; it may have a density component. The mixed measure–energy theorem allows that. Its support is contained in $I_C$, and every pairing remains ordinary and convergent. Correlations in the final source do not invalidate this particular decomposition.

The exact squared-energy formula uses $\int H_a^2\,dJ_C$ instead. Thus (CDC-19) is a different cost: a very narrow large value of $H_a$ can make the squared-energy cost enormous without increasing this boundary-variation cost.

## Necessary cost for annulus positivity

The mixed measure–energy theorem states that a source $\alpha+v\,d\omega$ with the exact interior and threshold constraints and a nonnegative annulus must obey

$$
\liminf_{a\to\infty}\frac1a
\log\bigl(1+\|\alpha\|_{\rm TV}+\sqrt{Q(v)}\bigr)
\ge R_{\rm pos},
\qquad
R_{\rm pos}=\frac{4\pi\sqrt\kappa}{1-\kappa}.
\tag{CDC-21}
$$

It never assigns an atom a Hilbert norm. Apply it to (CDC-20). If $B_0/a$ stays below $\kappa/(1-\kappa)$ by a fixed amount, the baseline root-energy rate is strictly smaller than $R_{\rm pos}$. Positivity therefore requires

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\bigl(1+\mathcal A_a(H_a)\bigr)
\ge R_{\rm pos}.}
\tag{CDC-22}
$$

In particular, if all cutoffs satisfy $B\le b_1a$ for a fixed

$$
b_1<\frac{\kappa}{1-\kappa}=\frac3{17},
$$

then (CDC-15) yields the necessary cumulative-strength bound

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\left(1+\int_{B_0}^{B_1}|H_a(s)|\,ds\right)
\ge R_{\rm pos}-R(b_1)>0.}
\tag{CDC-23}
$$

This rules out every dense family whose cumulative cutoff strength has subexponential $L^1$ size in this range. It allows arbitrarily small spacings, arbitrarily many cutoffs, and arbitrarily large individual coefficients. Thus it is not the fixed-separated-cutoff theorem and is not a consequence of an upper bound on the mixture's density energy.

For example, take

$$
p_h=p_B+\frac{t_a}{h_a}(p_{B+h_a}-p_B),
\qquad h_a>0.
\tag{CDC-24}
$$

Its two cutoff coefficients sum to one and may grow faster than exponentially when $h_a$ is extremely small. On this interval, $H_a=t_a/h_a$, so $\int|H_a|=|t_a|$. If $B/a\to b<3/17$, $h_a=o(a)$ and $t_a=e^{o(a)}$, (CDC-23) excludes a nonnegative annulus for all sufficiently large charges, irrespective of the smallness of $h_a$. Meanwhile (CDC-3) and (CDC-11) show that its density energy can diverge without bound as $h_a\downarrow0$ at fixed charge.

The weak derivative source $\nu+p_Bd\omega+t_a\dot\chi_B$ has the same obstruction directly from (CDC-8), (CDC-13), and (CDC-21), provided $B>D$ so that the protected unit is unchanged. To evade this test at $B/a\to\kappa$, the derivative strength needs exponential rate at least

$$
R_{\rm pos}-R(\kappa)=0.5065994888\ldots.
\tag{CDC-25}
$$

For strength rate $\lambda$, the triangle estimate (CDC-14) certifies the exterior cap only when $\lambda+R(\kappa)+4\pi\kappa<4\pi\sqrt\beta$. This is incompatible with the necessary $\lambda\ge R_{\rm pos}-R(\kappa)$, because $R_{\rm pos}+4\pi\kappa=7.6107607817\ldots$ exceeds the cap $7.5398223686\ldots$. This comparison concerns that sufficient upper-bound method; it is not a lower bound on the actual correlated source variation. A successful exponentially amplified cutoff control would have to improve that variation accounting or use a genuinely different cutoff range or mechanism.

## Remaining sign question

The boundary derivative provides a concrete candidate, but its complete positivity has two separate requirements. For a single limiting source $\nu+p_Bd\omega+t\dot\chi_B$, every new boundary atom has mass $-t\,r_B(z_j)/B$. These masses must all be nonnegative. Mixed signs in the boundary vector immediately exclude either nonzero sign of $t$.

Away from the boundary, define the complete anchored column

$$
\mathcal K_{B,C}(x,z)
=R(x,z)-R_{xI_B}f_{B,z}
-\zeta_B(z)(P\theta_{B,C})(x).
\tag{CDC-26}
$$

The new continuum is exactly

$$
r_B(x)-\frac tB\sum_jr_B(z_j(B))
\mathcal K_{B,C}(x,z_j(B)),
\qquad x\notin I_B.
\tag{CDC-27}
$$

Its sign is not determined by the positive quadratic form or by the sign of the boundary atoms. The complete direct annulus part of $P\theta_{B,C}$ is included. No sign for the actual boundary vector, no positive derivative candidate, and no strict final variation bound for exponentially amplified controls is proved here.

For the intrinsic noncompact family, the same weak derivative holds with $\theta_B^*$ and denominator $\mathfrak c_B$. Fixing a common unit-origin window $U$ makes its tail explicit: $q_B^*=\mathbf1_{I_B}(q_B^0-\lambda_B\zeta_B)-\lambda_BU$, where $\lambda_B=\tau_B/\mathfrak c_B$. A mixture supported below $C$ has a compact seed only if $\int\lambda_B\,d\mu(B)=0$. The compact family (CDC-2) builds this ordinary support requirement into each member; a noncompact intrinsic mixture must retain it separately.

The new limitation isolates the useful remaining dense regime. Large coefficients or large quadratic energy alone do not suffice: the actual cumulative boundary transport must have the positive-annulus exponential scale, and its regular inverse contributions must still fit the ordinary variation budget after their correlations are accounted for.
