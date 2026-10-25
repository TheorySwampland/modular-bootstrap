# Large density energy at bounded source variation

The necessary positive-annulus energy rate does not impose an upper limit on what is possible under the compact-source variation budget. An arbitrarily small redistribution of response within an already positive scalar collar can make the density energy arbitrarily large while adding at most one to the final source variation. The operation preserves the exact empty interior, protected atom and threshold. Its exterior change has a polynomial envelope independent of the concentration width.

Applied to the actual [compact signed initializer](threshold-dual-control.md), this gives compact sources with the same variation rate below $7.539822\ldots$ and density energy exceeding any prescribed charge-dependent target. Their original negative inner collar remains unchanged. Thus this is a separation between two costs, not a construction of a positive annulus. It prevents large density energy supplied by narrow response spikes from being mistaken for the coherent change needed to repair that collar.

The [entry](../ENTRY.md) was read in full. The ordinary inverse and one-threshold price are those of [compact-source variation](threshold-source-variation.md); the positive quadratic form is the accepted full operator. The actual negative collar and its necessary positive-annulus energy are from [intrinsic annulus sign](intrinsic-annulus-sign.md). No numerical certificate is required, and the deduction has not received an independent review.

## A local redistribution with zero threshold

Fix a charge, an outer band $K=\Omega_C$ with its ordinary row convention, and a source

$$
\chi_0=\nu+q_0\,d\omega,\qquad
\nu=\delta_{(D,0)},\qquad q_0\in\mathcal H_K,
\qquad t(\chi_0)=6.
\tag{RC-1}
$$

Suppose its continuum is zero on the strict interior $\Omega_D$ and is continuous and strictly positive on some scalar interval $L\Subset(D,C)$. No positivity outside that interval is assumed. Write

$$
P_K=1+R_K,\qquad \mathcal I_K=P_K^{-1},\qquad
\zeta_C(x)=t(\mathcal I_K\delta_x).
\tag{RC-2}
$$

The last expression is the ordinary measure inverse, not the Hilbert inverse of the scalar constant. The scalar price is analytic away from zero and is not identically zero on any scalar interval, by its continuation to the origin value $-1$. Consequently there are two disjoint closed subintervals of $L$ on which $\zeta_C$ has the same nonzero sign. Use one for a spike and the other for a donor.

In the scalar coordinate $u=\log E$, the physical measure is $du$. Choose a nonnegative smooth function $\phi$ supported in $(-1,1)$ with $\int\phi=1$, a point $u_*$ in the spike interval, and a nonnegative smooth donor $\psi$ of unit physical mass supported in the donor interval. For all sufficiently small $\epsilon>0$, put

$$
b_\epsilon(E)=\epsilon^{-1}
\phi\left(\frac{\log E-u_*}{\epsilon}\right),
\qquad
c_\epsilon=
\frac{\int\zeta_C b_\epsilon\,d\omega_0}
{\int\zeta_C\psi\,d\omega_0}>0.
\tag{RC-3}
$$

Continuity and the sign choice bound $c_\epsilon$ above and below by positive constants independent of $\epsilon$. Define the signed response and its exact source by

$$
y_\epsilon=m(b_\epsilon-c_\epsilon\psi),
\qquad
\delta q_\epsilon=\mathcal I_Ky_\epsilon,
\qquad \delta\chi_\epsilon=\delta q_\epsilon d\omega.
\tag{RC-4}
$$

Every term is an ordinary density; no new atom is introduced. The exact identities are

$$
P_K\delta q_\epsilon=y_\epsilon,
\qquad
t(\delta\chi_\epsilon)
=\int\zeta_Cy_\epsilon\,d\omega=0.
\tag{RC-5}
$$

Thus the continuum on $K$ changes only by $y_\epsilon$. The interior, protected atom and threshold stay fixed. Choose $m>0$ small enough that $mc_\epsilon\psi$ is at most half of the original positive continuum on the donor interval, uniformly in $\epsilon$. The donor retains a positive floor; the spike only adds positive response. Every other band response is unchanged.

## Variation is independent of the width

The accepted ordinary inverse is bounded on finite signed measures at fixed $C$. There is therefore a finite $A_C$ such that

$$
\|\delta\chi_\epsilon\|_{\rm TV}
\le A_C\|y_\epsilon d\omega\|_{\rm TV}
\le A_Cm(1+\sup_\epsilon c_\epsilon).
\tag{RC-6}
$$

Reduce the fixed positive $m$ further so that the last quantity is at most one. Its size may depend on the charge, source, inverse and chosen collar; no uniform lower bound for $m$ is needed. It is fixed before the width tends to zero.

The exterior is not unchanged exactly. Outside $K$, its change is $R\delta\chi_\epsilon$, and the actual full physical kernel gives the uniform bound

$$
|R\delta\chi_\epsilon(E,J)|
\le K_0\log(2+2C)\sqrt{2CE},
\qquad (E,J)\notin K.
\tag{RC-7}
$$

It contains all continued arithmetic and rank terms and is independent of the spike width. Therefore any strict asymptotic canonical exterior envelope and any strict source-variation cap survive this operation. This assertion is about that envelope; it does not infer pointwise positivity at a spinning canonical zero.

## The exact energy divergence

On the compact spike and donor region, the integral kernel of $1-\mathcal I_K=P_K^{-1}R_K$ is bounded and continuous. One way to see this is to write

$$
P_K^{-1}R_K=R_K-R_KP_K^{-1}R_K.
\tag{RC-8}
$$

The physical columns are continuous Hilbert vectors there, the inverse is bounded at fixed cutoff, and the region is separated from the scalar origin. Consequently the contribution of (RC-8) to a quadratic pairing of $y_\epsilon$ is $O_C(m^2)$, uniformly in its width. Since the spike and donor supports are disjoint,

$$
\begin{aligned}
Q(\delta q_\epsilon)
&=\langle y_\epsilon,\mathcal I_K y_\epsilon\rangle\\
&=\|y_\epsilon\|_2^2+O_C(m^2)\\
&=\frac{m^2\|\phi\|_{L^2(du)}^2}{\epsilon}+O_C(m^2).
\end{aligned}
\tag{RC-9}
$$

The constants here may also depend on the fixed local choices. The baseline cross term is lower order:

$$
Q(q_0,\delta q_\epsilon)
=\langle q_0,y_\epsilon\rangle
=O_{q_0,C}(m\epsilon^{-1/2}).
\tag{RC-10}
$$

Thus

$$
\boxed{
Q(q_0+\delta q_\epsilon)
=\frac{m^2\|\phi\|_2^2}{\epsilon}
+O_{q_0,C,m}(\epsilon^{-1/2}+1)
\longrightarrow\infty.}
\tag{RC-11}
$$

The protected atom is excluded from this Hilbert energy throughout. The divergence is the ordinary direct-density energy of an increasingly narrow positive response; it is not a growing physical field in the exterior.

## Application to the actual signed family

For the sparse charge family in [compact signed initialization](threshold-dual-control.md), choose a closed scalar collar inside $(.28a,.30a)$. Its shaped radius is greater than $.1725a$ and less than $.36a$. The established complete error estimate and the strictly positive scalar canonical density make the actual continuum positive there for every sufficiently large charge. Therefore the preceding construction applies at each such charge.

Denote that starting family by $\chi_a^{\rm base}=\nu_a+q_a^{\rm base}d\omega$, with continuum $r_a^{\rm base}$. After choosing $m_a$ to satisfy the donor and variation requirements, choose $\epsilon_a$ so small that (RC-11) exceeds any specified finite target $H_a^2$. The resulting exact modular signed sources obey

$$
\begin{aligned}
\|\chi_a\|_{\rm TV}&\le\|\chi_a^{\rm base}\|_{\rm TV}+1,\\
\sqrt{Q(q_a)}&\ge H_a,\\
r_a|_{\Omega_{.36a}}&=r_a^{\rm base}+y_{\epsilon_a},
\qquad t(\chi_a)=6.
\end{aligned}
\tag{RC-12}
$$

In particular, their source-variation upper rate remains $7.1153264606\ldots<7.5398223686\ldots$, while one may take $H_a=e^{La}$ for any fixed $L$, or even $H_a=e^{a^2}$. Every selected width is positive at its fixed charge, so the resulting source remains an ordinary smooth response on that collar with finite energy. No charge-uniform resolution bound is being asserted.

The negative inner collar proved for the original family is untouched, because $y_{\epsilon_a}$ is supported in the outer collar. More generally, if the starting band response were nonnegative everywhere, this same operation would preserve that property. The lemma therefore rules out any general upper bound on density energy derived only from bounded source variation, exact interior clearing, threshold cancellation and local positivity. Repairing the negative collar requires controlling the spatial response of the added source, not merely raising its energy above the necessary positive-annulus rate.

## A necessary bound that permits separate measures

The annulus obstruction has a formulation that does not mistake concentration for a useful change. Fix $0<\kappa<1$, $\beta>\kappa$, and suppose an admitted source has a decomposition

$$
\chi_a=\alpha_a+f_a\,d\omega,
\qquad \operatorname{supp}\alpha_a\subset\Omega_{\beta a},
\qquad t(\chi_a)=6.
\tag{RC-13}
$$

Here $\alpha_a$ is any ordinary finite signed physical measure, including atoms or sharply concentrated densities; $f_a$ is in the admitted domain of the full positive form. It may have a noncompact tail provided its ordinary threshold, window and form pairings converge as in intrinsic annulus sign. The compact support bound on $\alpha_a$ is explicit: it keeps its physical source energies polynomial in $a$ in the column estimate. Assume the complete positive-energy measure, after adding the full canonical vacuum, has the prescribed nonnegative unit atom at $D=\kappa a$, no other measure in the strict interior, and is nonnegative throughout the annulus $\Omega_{\beta a}\setminus\Omega_{\kappa a}$.

For every fixed $\kappa<b<\min\{\beta,\kappa/(1-\kappa)\}$, the sign-compatible window is $W_a=w_a+\delta_a$, with $w_a\ge0$ on the annulus, $w_a=0$ above energy $ba$, and

$$
-\int w_a\rho_a^{\rm MWK}\,d\omega
=e^{aL(b)+o(a)}>0,
\qquad
L(b)=4\pi[\sqrt{b(1+b)}-b].
\tag{RC-14}
$$

Its removed tail has both the ordinary weighted bound and the form bound used in the preceding variation and energy arguments. Applying them to the two parts of (RC-13) gives

$$
\begin{aligned}
\left|\int\delta_a\,d[P\alpha_a]\right|
&\le e^{-4\pi ba+o(a)}\|\alpha_a\|_{\rm TV},\\
\left|\int\delta_a(Pf_a)\,d\omega\right|
&=|Q(\delta_a,f_a)|
\le e^{-4\pi ba+o(a)}\sqrt{Q(f_a)}.
\end{aligned}
\tag{RC-15}
$$

The first line includes the direct measure, including atoms, and its full induced kernel field. The second is Cauchy--Schwarz in the positive form. All estimates are uniform over the particular decomposition. The exact full-window pairing is the polynomial threshold term, while the compact test is nonnegative on the allowed final measure. Consequently

$$
e^{aL(b)+o(a)}
\le\operatorname{poly}(a)
+e^{-4\pi ba+o(a)}
\left(\|\alpha_a\|_{\rm TV}+\sqrt{Q(f_a)}\right).
\tag{RC-16}
$$

Taking $b$ to the endpoint after the charge limit proves

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\left(1+\|\alpha_a\|_{\rm TV}+\sqrt{Q(f_a)}\right)
\ge4\pi\sqrt{b_*(1+b_*)},
\quad
b_*:=\min\left\{\beta,\frac\kappa{1-\kappa}\right\}.}
\tag{RC-17}
$$

For the proposed ratios this is $4\pi\sqrt\kappa/(1-\kappa)=5.7258051896\ldots$. The statement holds for every admitted decomposition, and hence for the infimum of the displayed cost over those decompositions. Taking $\alpha_a=\chi_a$ recovers the source-variation lower bound; retaining only the protected atom in $\alpha_a$ recovers the density-energy lower bound. It also applies when additional boundary atoms make the energy of the entire source undefined.

The concentration construction illustrates the distinction exactly. Its source increment can instead be written

$$
\delta\chi_\epsilon
=y_\epsilon d\omega
-\bigl(P_K^{-1}R_Ky_\epsilon\bigr)d\omega.
\tag{RC-18}
$$

The first term has variation $O(m)$, independently of width. The second has bounded form energy at the fixed charge:

$$
Q(P_K^{-1}R_Ky_\epsilon)
=\langle R_Ky_\epsilon,P_K^{-1}R_Ky_\epsilon\rangle
\le B_Cm^2,
\tag{RC-19}
$$

because the inverse columns are bounded continuous Hilbert vectors on the fixed spike and donor region. By reducing $m_a$ once more, their combined cost in (RC-17) can increase by at most one at each charge, even as (RC-11) diverges. Thus the stronger necessary bound still detects that these sources have not repaired the annulus. A candidate involving ordinary boundary measures can likewise be tested through its measure variation and the form energy of its regular remainder, without assigning a Hilbert norm to its atoms.
