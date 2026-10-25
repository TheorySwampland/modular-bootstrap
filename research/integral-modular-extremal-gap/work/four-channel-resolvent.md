# Four-channel resolvent on the integer rows

There is an actual ordinary-measure map for the four full Bessel channels at two cutoffs: a signed sum of four radial Green operators. Its propagation bound retains the original Klein–Gordon rate, and its principal growing coefficient combines the two source channel moments with explicit target-dependent powers. The construction needs neither a growing radial-jet order nor differentiated spin atoms.

The map is unconditional on the compact radial region specified below. Its interpretation as the inverse of a common scalar response generator is conditional on the stated inverse domains. A compact donor still requires a concrete compact-range condition. The signed four-Green map and the formal common generator must therefore be distinguished.

The [entry](../ENTRY.md) was reread in full. The two exact Bessel channels are from [integer window transform](integer-window-transform.md); the free integer-row Green measure is from [integer window repair](integer-window-repair.md). The common free-wave coefficient construction and its original-channel pole issue are recorded in [combined cutoff inverse](combined-cutoff-inverse.md). The target is the criterion in [nonnegative annulus integer transfer](nonnegative-annulus-integer-transfer.md). The deductions here await independent review.

## Direct full-channel operator

Fix \(n=32\), \(\lambda=4\pi\), \(h=1/2\), and an outer cutoff \(C=ca\). Work in
\[
R=R_C(E,J)=\sqrt{C^2-CE+J^2/4},\qquad J\in\mathbb Z,
\]
on a fixed macroscopic radial interval \(r_-a<R<r_+a\), with \(r_->0\). Ordinary measure means \(dR\) with counting measure in \(J\). Write

$$
\begin{aligned}
q_+&=n+\tfrac32,&q_-&=2-q_+=\tfrac12-n,\\
\gamma_+&=n+1,&\gamma_-&=-n,\\
W_\pm&=R^{\gamma_\pm},&
\Delta_q&=\partial_R^2+\frac{2q-1}{R}\partial_R.
\end{aligned}
\tag{FCR-1}
$$

Let \(S\) shift \(J\) by one at fixed \(R\), and define the test operators

$$
K_\pm=S+S^{-1}
-2\cos\!\left(h\sqrt{\lambda^2-\Delta_{q_\pm}}\right).
\tag{FCR-2}
$$

The two actual Fourier-channel tests are
\[
\Phi_\xi=e^{ihJ\xi}G_{q_+}(R^2(\lambda^2-\xi^2)/4),
\qquad R^{2n+1}\Phi_\xi.
\]
They satisfy

$$
K_+\Phi_\xi=0,
\qquad K_-(R^{2n+1}\Phi_\xi)=0.
\tag{FCR-3}
$$

Indeed, the first radial factor has \(\Delta_{q_+}\)-eigenvalue \(\lambda^2-\xi^2\). The identity
\[
\Delta_{2-q}(R^{2q-2}f)=R^{2q-2}\Delta_qf
\]
gives the second channel, and the row shift contributes \(2\cos(h\xi)\). All finite propagators are evaluated away from \(R=0\), so their local action on these smooth eigenfunctions is well-defined.

Both channels have the same conjugated radial operator:

$$
H=\partial_R^2-\frac{n(n+1)}{R^2},
\qquad W_\pm\Delta_{q_\pm}W_\pm^{-1}=H,
\qquad K_\pm=W_\pm^{-1}K_HW_\pm,
\tag{FCR-4}
$$

where
\[
K_H=S+S^{-1}-2\cos\!\left(h\sqrt{\lambda^2-H}\right).
\]
This uses the actual two Bessel channels, rather than their free exponential parts.

The response generators are the ordinary-measure adjoints

$$
A_\pm=K_\pm^*=W_\pm K_HW_\pm^{-1}.
\tag{FCR-5}
$$

Thus \(A_\pm v\) pairs to zero against its corresponding test whenever \(v\) is compactly supported in the admitted physical interior. The distinction between (FCR-4) and (FCR-5) matters: source propagation uses the target/source gauge ratio, not its reciprocal.

## Actual radial Green measure

The free operator \(K_0\), obtained by setting the potential in \(H\) to zero, has the causal inverse from integer window repair. In decreasing \(R\) time \(T\), its row kernels are

$$
G_{0,J}=-\sum_{\ell\ge0}H_{(|J|+2\ell+1)h},
\qquad
dH_b(T)=\delta_b(dT)
+\mathbf1_{T>b}
\frac{\lambda b I_1(\lambda\sqrt{T^2-b^2})}
{\sqrt{T^2-b^2}}\,dT.
\tag{FCR-6}
$$

They are ordinary locally finite measures, supported in \(T\ge h(|J|+1)\). For every fixed \(p>\lambda\), their exponentially weighted total variation is finite, summed over all integer rows.

Extend \(V(R)=n(n+1)/R^2\) smoothly outside a slightly larger macroscopic interval, preserving \(\|V\|_\infty=O(a^{-2})\). The extension only supplies a global construction; restriction to causal paths in the original interval is independent of it. The radial cosine for \(H=\partial_R^2-V\) has the same two endpoint atoms as the free cosine. Its difference from the free cosine is a continuous finite-range kernel. Duhamel's formula, with the free sine propagator and the multiplication operator \(V\), gives

$$
K_H=K_0+E_V,
\qquad
\operatorname{range}_R E_V\le h,
\qquad
\|E_V\|_{\mathcal M\to\mathcal M}
+\|E_V\|_{L^\infty\to L^\infty}
\le C\|V\|_\infty=O(a^{-2}).
\tag{FCR-7}
$$

The bounds hold after conjugation by \(e^{pR}\) as well; the radial range is fixed. The Duhamel estimate follows by one bounded free sine kernel, a bounded cosine propagator on the fixed time interval \([0,h]\), and the potential. Iteration gives a convergent ordinary-kernel series. It takes no derivative of the input measure.

The operator \(G_0E_V\) is causal: its possible radial advance \(h\) is canceled by the first inverse delay \(h\). Its row/radial support lies in the forward cone. For large \(a\), define

$$
G_H=(I+G_0E_V)^{-1}G_0
=\sum_{k\ge0}(-G_0E_V)^kG_0.
\tag{FCR-8}
$$

The series converges in weighted measure and density norms. It is a two-sided inverse with the fixed zero-past convention, on the corresponding causal domain. In particular, for every fixed \(\epsilon>0\),

$$
\int e^{(\lambda+\epsilon)R}\,d|G_H\mu|
\le C_\epsilon
\int e^{(\lambda+\epsilon)R}\,d|\mu|.
\tag{FCR-9}
$$

The integrals sum all rows. The same construction acts on ordinary bounded row densities and on \(L^1\), hence on the intermediate density spaces. Its support retains
\[
R_{\rm source}-R\ge h(|J-J_{\rm source}|+1).
\]
No sign for the perturbed Green kernel is needed here.

Consequently the actual physical response inverses are

$$
G_\pm=A_\pm^{-1}=W_\pm G_HW_\pm^{-1}.
\tag{FCR-10}
$$

On the chosen macroscopic interval, each source/target gauge ratio is uniformly bounded by a constant depending on \(n,r_-,r_+\), not exponentially on \(a\). Thus (FCR-9) applies to \(G_\pm\) and their signed difference. In kernel notation that difference is exactly

$$
(G_+-G_-)(R,J;R',J')
=\left[
\left(\frac R{R'}\right)^{n+1}
-\left(\frac R{R'}\right)^{-n}
\right]G_H(R,J;R',J').
\tag{FCR-11}
$$

Physical \((E,J)\) measures are transported into and out of these coordinates by the ordinary rowwise change of variable. This makes every \(G_{C,\pm}\) an operator on the same physical measure space. The Jacobian for ordinary densities is \(|dE|=2R\,dR/C\), uniformly bounded above and below on the stated interval.

## Exact algebra and its domain

For any two invertible operators \(A,B\) in one common operator algebra, suppose also that \(d=B-A\) is invertible there. Then

$$
Q=A d^{-1}B=B d^{-1}A,
\qquad
Q^{-1}=A^{-1}-B^{-1}.
\tag{FCR-12}
$$

No commutation is assumed. The first equality follows by writing \(B=A+d\); the second follows from \(B^{-1}dA^{-1}=A^{-1}-B^{-1}\).

At one cutoff, take \(A=A_{C,+}\), \(B=A_{C,-}\), and \(d_C=A_{C,-}-A_{C,+}\). If the inverse domain admits \(d_C^{-1}\), set

$$
Q_C=A_{C,+}d_C^{-1}A_{C,-}
=A_{C,-}d_C^{-1}A_{C,+},
\qquad
Q_C^{-1}=G_{C,+}-G_{C,-}.
\tag{FCR-13}
$$

The right side is already the actual map (FCR-11), whether or not this common generator has been admitted on the desired domain. The range interpretation of \(Q_C\) requires its intermediate potentials to be in the domain. Compactness of those potentials is a further condition.

Now take two fixed cutoffs \(C_s=sa\), \(C_t=ta\), transporting both pairs to physical coordinates. If all the preceding inverses and \(D=Q_{C_t}-Q_{C_s}\) are invertible on one invariant causal domain, then

$$
\begin{aligned}
Q_{st}
&=Q_{C_s}D^{-1}Q_{C_t}
=Q_{C_t}D^{-1}Q_{C_s},\\
Q_{st}^{-1}
&=G_{C_s,+}-G_{C_s,-}-G_{C_t,+}+G_{C_t,-}.
\end{aligned}
\tag{FCR-14}
$$

This is a formal common generator for all four full channels on that domain. Its displayed inverse is the following unconditional signed ordinary-measure map:

$$
\boxed{\mathcal H_{st}
=G_{C_s,+}-G_{C_s,-}-G_{C_t,+}+G_{C_t,-}.}
\tag{FCR-15}
$$

No inverse of \(D\) is used to construct or bound \(\mathcal H_{st}\). Conversely, writing down \(\mathcal H_{st}\) does not establish injectivity, surjectivity, or the compact-range properties needed for \(Q_{st}\). Applying a formal adjoint identity to an untruncated growing window also requires the relevant pairings and incoming boundary terms to belong to the chosen domain.

## Original channel propagation bound

For a source supported on a physical set \(U\), and a target set \(V\) in the common macroscopic region, define
\[
\mathfrak T_c(U,V)
=\sup\{R_{C_c}(u,k)-R_{C_c}(E,J):(u,k)\in U,(E,J)\in V\}.
\]
Only pairs reached by the causal kernel need be retained in this supremum. Equations (FCR-9)–(FCR-11) imply

$$
|\mathcal H_{st}\mu|(V)
\le C_\epsilon
\sum_{c\in\{s,t\}}
e^{(\lambda+\epsilon)\mathfrak T_c(U,V)}|\mu|(U).
\tag{FCR-16}
$$

There is an analogous bounded-density estimate for bounded source densities. In particular the exponent is the larger original channel action; the four terms do not add four actions. Equation (FCR-16) is an absolute upper bound, while (FCR-11) retains the source-specific signed combination.

For the actual signed cold source \(\mu=-r_a\mathbf1_{X\cap\{E<da\}}d\omega\), take a sufficiently small fixed \(d>\kappa=.15\) for which its ordinary variation has rate at most \(R_\kappa\). All its integer rows can be retained. Outside \(\Omega_D\), where \(D=\kappa a\),
\[
J^2\le4D(E-D),\qquad E\ge D,
\]
so, for either physical cutoff \(C_c=ca>D\),
\[
R_{C_c}(E,J)^2
\le C_c^2-C_cE+D(E-D)
\le C_c(C_c-D).
\]
On every output row with \(E\le va\), \(R_{C_c}(E,J)\ge a\sqrt{c(c-v)}\). Thus for \((s,t)=(.36,.35)\) the actions, uniformly over all reached output rows, are bounded by

$$
\mathcal A_c(v)=4\pi\left[\sqrt{c(c-.15)}-\sqrt{c(c-v)}\right].
\tag{FCR-17}
$$

At \(v=.36/1.36\), their maximum is \(1.153531173458\ldots\). At \(v=.28\), it is \(1.357801028135\ldots\), attained by the colder cutoff \(c=.35\). Adding the actual cold source variation rate \(R_\kappa=4\pi\sqrt{.15(1.15)}=5.219205700775\ldots\) gives respectively \(6.372736874233\ldots\) and \(6.577006728910\ldots\), below \(4\pi\sqrt{.36}=7.539822368615\ldots\). These are limiting Green-output bounds; sufficiently small fixed \(\epsilon\) retains the strict margin. No additional scaled-spin restriction is required for this estimate. The finite-wave cones preserve the physical edge; the separate protected-inner-band check is given in (FCR-31).

These numbers do not estimate the modular band inverse or the energy of a completed repair. They price the actual signed four-Green map, before compact scalarization.

## Exact principal-mode coefficient

The source-specific combination can be identified more sharply. Fourier transform the integer row with \(\theta=h\xi\), and restrict first to \(|\xi|<2\pi\). Put
\[
\alpha^2=\lambda^2-\xi^2,\qquad
\nu=n+\tfrac12,\qquad
u_+(R)=\sqrt R I_\nu(\alpha R),\qquad
u_-(R)=\sqrt R K_\nu(\alpha R).
\]
These solve \((H-\alpha^2)u=0\), and their Wronskian is \(-1\). The row-mode inverse has a simple pole contribution at \(H=\alpha^2\), with coefficient

$$
c_\xi=-\frac{\xi}{h\sin(h\xi)},
\qquad c_0=-h^{-2}.
\tag{FCR-18}
$$

This is the residue of \([2\cos(h\xi)-2\cos(h\sqrt{\lambda^2-z})]^{-1}\) at \(z=\alpha^2\). The associated causal second-order kernel is
\[
\mathbf1_{R<R'}\bigl[u_-(R)u_+(R')-u_+(R)u_-(R')\bigr].
\]
The other lattice branches are not discarded in (FCR-15) or (FCR-16); (FCR-18) isolates this particular original channel contribution.

Let
\[
\mathcal T_c\mu(\xi)=\int\Phi_\xi^{(c)}\,d\mu,
\qquad M_c=R_{C_c}^{2n+1}.
\]
For definiteness take the row-transform convention in which the source phase is \(e^{ihJ\xi}\); the opposite convention replaces \(\xi\) by \(-\xi\). Since
\[
\frac{u_+(R')}{W_+(R')}=k_\alpha G_{q_+}(\alpha^2R'^2/4),
\qquad
\frac{u_+(R')}{W_-(R')}=k_\alpha R'^{2n+1}G_{q_+}(\alpha^2R'^2/4),
\qquad
k_\alpha=\frac{(\alpha/2)^\nu}{\Gamma(q_+)},
\]
the growing-toward-future part of this mode in \((G_{C,+}-G_{C,-})\mu\), beyond the source, is exactly

$$
\boxed{
c_\xi k_\alpha u_-(R)
\left[
R^{n+1}\mathcal T_c\mu(\xi)
-R^{-n}\mathcal T_c(M_c\mu)(\xi)
\right].}
\tag{FCR-19}
$$

The remaining term from this same second-order kernel is proportional to \(u_+(R)\) and uses the source integrals with \(u_-(R')\). Formula (FCR-19) concerns the extracted principal mode, not a uniform asymptotic expansion at merging lattice branches.

Both moments in (FCR-19) are exactly the full window's Fourier-channel moments. Their target-dependent combination is therefore the correct object for a coupled window identity or signed source estimate. Replacing it by two independent absolute norms can lose the cancellation being sought. The identity does not by itself prove that this combination is small for the initialized signed source.

For a proposed principal-mode output budget \(B\), the concrete coefficient condition at a target \(R=ra\) is, up to fixed powers of \(a\),

$$
\left|
(ra)^{2n+1}\mathcal T_c\mu(\xi)
-\mathcal T_c(M_c\mu)(\xi)
\right|
\le\operatorname{poly}(a)
e^{(B+\alpha r-\eta)a}
\quad\text{for some fixed }\eta>0.
\tag{FCR-20}
$$

For fixed \(\xi\) in the open principal branch, this supplies the strict output rate \(B-\eta\) for the contribution (FCR-19), because \(u_-(ra)=\operatorname{poly}(a)e^{-\alpha ra}\). A bound uniform over a compact frequency subinterval has the same implication there. Endpoint branch merging, the other branches, and the complete reconstruction still require their own control.

The signed identity in [window-family redistribution](window-family-redistribution.md), and its cold truncation in [compact boundary control](compact-boundary-control.md), concern the coupled physical window. They do not currently imply (FCR-20). Fourier separation involves the tilt-dependent normalization of the entire and compact terms; the available coupled physical-window estimate is not an estimate for each Fourier channel or for this target-dependent frequency combination. No frequency-separation estimate filling that gap is supplied here.

## Compact-range condition

The remaining compactness issue has an exact form already at one cutoff. Take \(v_\pm=G_{C,\pm}\mu\), and a common compact physical cutoff \(\chi\) equal to one on the prescribed cold source. Put

$$
y_\pm=A_{C,\pm}(\chi v_\pm)
=\chi\mu+[A_{C,\pm},\chi]v_\pm,
\qquad h_C=y_+-y_-.
\tag{FCR-21}
$$

The two \(y_\pm\) are compact ordinary responses. Their difference is an explicit finite-range donor-boundary mismatch. On an admitted inverse domain, direct algebra gives

$$
Q_C\bigl[\chi(v_+-v_-)\bigr]
=y_++A_{C,+}d_C^{-1}h_C.
\tag{FCR-22}
$$

Thus a common cutoff does not remove the difference-inverse term. More precisely, the compact potential difference \(\chi(v_+-v_-)\) has two compact lifts with one common response if and only if there is a compact ordinary potential \(r\) satisfying

$$
d_Cr=h_C.
\tag{FCR-23}
$$

The lifts are \(\chi v_++r\) and \(\chi v_-+r\); their images under \(A_{C,+}\) and \(A_{C,-}\) agree. If the zero-past inverse is the stipulated lift, (FCR-23) requires its actual tail to be compact. Compactness of \(h_C\) alone does not prove that requirement.

For all four channels, one may state the condition without using either formal difference inverse. Index the actual finite-range response generators by \(i\in\{s+,s-,t+,t-\}\), set \(v_i=G_i\mu\), and form the compact responses \(y_i=A_i(\chi v_i)\). A compact scalar response with these prescribed cold data follows from compact donor potentials \(r_i\) satisfying

$$
A_i r_i-A_{s+}r_{s+}=y_{s+}-y_i
\qquad(i\ne s+).
\tag{FCR-24}
$$

Then \(y=y_i+A_i r_i\) is independent of \(i\) and pairs to zero against every full channel, provided all potentials have admitted physical support. Its sign and energy still have to be established. Equations (FCR-15), (FCR-19), and (FCR-24) separate the available ordinary signed propagation, its exact coupled source coefficient, and the concrete compact donor problem.

The condition (FCR-23) concerns this shared resolvent-factor route. At one cutoff, the known finite-range operator \(K^{98}M\) already compactifies both full Bessel channels, as proved in integer window repair. There is no new one-cutoff impossibility claim here. The unresolved construction is a compact common response for the two distinct cutoffs, followed by the required full modular inverse-energy bound. Finite-window annihilation alone does not supply that energy bound.

## Proper-time spin spread

The actual Green operator admits a sharper kernel comparison which retains the spin displacement. This follows from an exact retarded boundary-wave representation, rather than from an assumption about sampling a continuous kernel.

Use \(t=-R\) as time. For \(b\ge0\), let \(\mathcal E_b\) map Dirichlet data at the spatial boundary \(b=0\) to the zero-past solution of

$$
\partial_t^2u-\partial_b^2u
=[\lambda^2+V(-t)]u,
\qquad u(t,0)=f(t),
\qquad V(R)=\frac{n(n+1)}{R^2}.
\tag{FCR-25}
$$

Use a nonnegative bounded extension of \(V\) outside the larger radial interval. The massless half-line Dirichlet retarded kernel is
\[
\frac12\left[
\mathbf1_{|b-b'|\le t-t'}
-\mathbf1_{b+b'\le t-t'}
\right]\quad(t\ge t',\ b,b'\ge0).
\]
It is nonnegative because the second cone is contained in the first. The free boundary solution is \(f(t-b)\). Iterating Duhamel's formula therefore constructs \(\mathcal E_b\) as an ordinary positive measure kernel, supported in \(t-t'\ge b\), with a unit atom on the first arrival and an ordinary continuous remainder. The Volterra series converges on bounded time intervals. Termwise comparison gives
\[
0\le\mathcal E_b^{V}(t,dt')
\le H_b^{m_a}(t-t'),
\qquad m_a=\sqrt{\lambda^2+\|V\|_\infty}
=\lambda+O(a^{-2}),
\]
where \(H_b^{m_a}\) is (FCR-6) with mass \(m_a\).

The same equation, considered as a Cauchy equation in \(b\), has cosine propagator \(\mathcal C_h=\cos(h\sqrt{\lambda^2-H})\). For \(b\ge h\), its symmetric Cauchy identity is
\[
2\mathcal C_h\mathcal E_b
=\mathcal E_{b+h}+\mathcal E_{b-h},
\qquad \mathcal E_0=I.
\]
Consequently an exact integer-row inverse is

$$
\boxed{
G_{H,J}=-\sum_{\ell\ge0}
\mathcal E_{(|J|+2\ell+1)h}.}
\tag{FCR-26}
$$

The sum is locally finite by the arrival delay. Substitution in \((S+S^{-1}-2\mathcal C_h)G_H\) telescopes to zero on nonzero rows and to \(\mathcal E_0=I\) on row zero. The comparison above places this inverse in the weighted domain of (FCR-8), whose zero-past inverse is unique. Thus (FCR-26) is the same actual \(G_H\) constructed there.

For a source row \(J_0\), write \(T=R_{\rm source}-R\) and \(z=(J-J_0)/2\). Each image has arrival distance at least \(|z|\). The constant-mass Bessel formula and \(I_1(x)/x\le e^x/2\) give the uniform leading kernel action

$$
\boxed{\lambda\sqrt{T^2-z^2},
\qquad T\ge|z|.}
\tag{FCR-27}
$$

More explicitly, on \(T=O(a)\), the continuous density and each front-atom coefficient are bounded by a fixed power of \(a\) times \(\exp[\lambda\sqrt{T^2-z^2}+o(a)]\); the front atoms retain their ordinary measure meaning. There are only polynomially many images and rows. The gauge ratios in (FCR-10) are bounded, so this estimate applies to every term of the actual four-Green map. The small potential changes the leading action by zero in the charge limit.

Now take a source approaching the cold point \((E/a,J/a)=(\kappa,0)\), with \(\kappa=.15\), and a target \((b,j)=(.28,J/a)\). For each \(c\in\{.35,.36\}\), put

$$
\begin{aligned}
r_0&=\sqrt{c(c-\kappa)},&
r_b&=\sqrt{c(c-b)},&
r&=\sqrt{r_b^2+j^2/4},\\
\tau_c(j)&=\sqrt{(r_0-r)^2-j^2/4},&
|j|&\le j_{\max,c}=\frac{c(b-\kappa)}{r_0}.
\end{aligned}
\tag{FCR-28}
$$

The Green potential rate is at most \(R_\kappa+4\pi\tau_c(j)\). The canonical continuum action at the target is \(S(b,j)=4\pi\sqrt u\), where \(u=(b+\sqrt{b^2-j^2})/2\).

The smallest reserve margin occurs at scalar spin. To see this, put \(x=j^2\), \(\Delta=\sqrt{b^2-x}\), and \(\tau=\tau_c(j)\). On the open cone,

$$
\frac{d}{dx}(\sqrt u-\tau)
=\frac18\left[
\frac{r_0}{r\tau}
-\frac1{\sqrt u\,\Delta}
\right],
\qquad
\frac{d}{dx}(r^2\tau^2)
=\frac{\tau^2-r r_0}{4}.
\tag{FCR-29}
$$

For the two fixed cutoffs, elementary squaring gives
\[
.264<r_0<.275,\qquad .156<r_b<.170,
\qquad 0<\tau(0)<.109,
\qquad j_{\max,c}<.172.
\]
Thus \(\tau^2\le .109^2<.156\cdot.264\le rr_0\), so \(r\tau\le r_b\tau(0)<.170\cdot.109=.01853\). Also \(\Delta>.22\), \(\sqrt u>.5\), and
\[
r_0\sqrt u\,\Delta>.264\cdot.5\cdot.22=.02904.
\]
The derivative in (FCR-29) is therefore strictly positive. Continuity supplies the cone endpoints. It follows that throughout both cones

$$
\begin{aligned}
S(b,j)-R_\kappa-4\pi\tau_c(j)
&\ge 4\pi\bigl[\sqrt{.28}-r_0+r_b\bigr]-R_\kappa\\
&\ge .072491576742\ldots>0.
\end{aligned}
\tag{FCR-30}
$$

The smaller value is at \(c=.35\); the other is \(.107695742123\ldots\). The full reached cone satisfies \(|j|<.172<.28\), so it stays a fixed distance from the target physical edge. Uniform continuity retains a strict margin for the actual source in a sufficiently small fixed cold collar and for a fixed-width target slab around \(E=.28a\).

The protected inner shaped band also remains untouched by these Green potentials through that target slab, after the source collar is chosen sufficiently small. For a source \((E_0,J_0)\notin\Omega_D\), set \(F_D(E,J)=E-D-J^2/(4D)\), \(R_s=R_C(E_0,J_0)\), \(T=R_s-R\), and \(z=(J-J_0)/2\). The exact change is

$$
\begin{aligned}
F_D(E,J)
&=F_D(E_0,J_0)+\frac{2R_sT-T^2}{C}
-\left(\frac1D-\frac1C\right)(J_0z+z^2)\\
&\ge F_D(E_0,J_0)
+T\left[
\frac{2R_s}{C}
-|J_0|\left(\frac1D-\frac1C\right)
-\frac TD
\right].
\end{aligned}
\tag{FCR-31}
$$

Here \(|z|\le T\) is the actual causal cone. If \(E_0\le da\), then \(R_s\ge a\sqrt{c(c-d)}\), \(|J_0|\le2a\sqrt{\kappa(d-\kappa)}\), and through \(E\le.28a\), \(T\le a(r_0-r_b)\). As \(d\downarrow\kappa\), the square bracket in (FCR-31) has lower limit
\[
\frac{2r_0}{c}-\frac{r_0-r_b}{\kappa}>.79
\]
for both cutoffs. It stays positive for a sufficiently small fixed collar. Hence \(F_D(E,J)\ge0\). Independently, the cone gives \(R+|J|/2\le R_s+|J_0|/2<C\), preserving the physical edge.

These conclusions price the actual Green potentials, including their spin spread. For an actual source with ordinary local \(L^2\) rate \(R_\kappa\), the ordinary front pushforwards and continuous kernel bound yield an exponentially small canonical-weighted \(L^2\) norm of the potential on the target slab, using (FCR-30) and polynomial row/image counts. They do not turn an unbounded source density into a pointwise donor bound. Subsequent local filters or derivative operations, compact scalar coupling, the sign of the final response, and its full modular inverse energy require separate estimates.
