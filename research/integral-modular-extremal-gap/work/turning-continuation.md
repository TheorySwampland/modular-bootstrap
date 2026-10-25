# Turning-point trace of the full integer-row Green potential

The retarded full-channel Green kernel has an exact finite Riemann formula up to the turning point. Its generic singular branch is not removed by retarded propagation. For the minus response channel, that branch becomes a nonintegrable ordinary energy density. The coefficient is an explicit finite sampled trace, equivalently a folded sum of all lattice-frequency channel moments; a single principal-mode moment does not determine it.

For sufficiently smooth source data, ordinary local integrability and local Hilbert admissibility require respectively 32 and 33 sampled singular jets to vanish on each reached row. The leading trace remains an ordinary kernel pairing without that additional smoothness. No vanishing of these traces is established for the actual initialized signed cold source.

The [entry](../ENTRY.md) was reread in full. The actual response gauges, retarded image sum, and distinction between a Green potential and a common response are from [four-channel resolvent](four-channel-resolvent.md). The channel transforms are from [integer window transform](integer-window-transform.md). The local reference measure and full modular quadratic form are those in [shaped inverse](shaped-inverse.md). The deductions below await independent review.

## Exact Riemann kernel before the turning point

Fix
\[
n=32,\quad h=\tfrac12,\quad\lambda=4\pi,\quad
H_n=\partial_R^2-\frac{n(n+1)}{R^2}.
\]
The source is supported on finitely many integer rows and in a compact interval \(0<R_-\le R'\le R_+\). In the application \(R_\pm\asymp a\), but this section concerns fixed finite charge and the limit \(R\downarrow0\).

Let \(b\) denote the continuous auxiliary spatial displacement of the retarded wave, and set

$$
\begin{aligned}
T&=R'-R,&D&=T^2-b^2,\\
f_k(D)&=\lambda^{-k}D^{k/2}I_k(\lambda\sqrt D),&
a_k&=\frac{(n+k)!}{2^k k!(n-k)!}\quad(0\le k\le n).
\end{aligned}
\tag{TCT-1}
$$

Each \(f_k\) is entire in \(D\); the square-root notation does not introduce a branch. The exact full-line retarded fundamental kernel for
\[
\partial_R^2-\partial_b^2-\lambda^2-\frac{n(n+1)}{R^2}
\]
is

$$
\boxed{
F_n(R,R';b)
=\frac12\mathbf1_{R<R',\ |b|<R'-R}
\sum_{k=0}^n a_k(RR')^{-k}f_k(D).}
\tag{TCT-2}
$$

This is a finite sum. A direct verification uses
\[
f_k'=\tfrac12f_{k-1}\quad(k\ge1),\qquad
D f_k''+(1-k)f_k'-\tfrac{\lambda^2}4f_k=0,
\]
and
\[
2(k+1)a_{k+1}=[n(n+1)-k(k+1)]a_k.
\]
Indeed, applying the differential operator to \((RR')^{-k}f_k(D)\) produces a term proportional to \(f_{k-1}\) and a term proportional to \(f_k\); the displayed recurrence cancels consecutive terms. The first cone value is \(1/2\), because \(f_0(0)=1\) and \(f_k(0)=0\) for \(k>0\). The characteristic jump therefore has the required unit normalization. Retarded uniqueness on each interval \(R\ge\epsilon>0\) identifies the kernel.

For \(b>0\), the Dirichlet boundary propagator used in the integer image sum is \(\mathcal E_b=-2\partial_bF_n\). Explicitly, it has one unit first-arrival atom and the ordinary positive tail

$$
\begin{aligned}
\mathcal E_b(R,R')
={}&\delta_{R'=R+b}\\
&+\mathbf1_{R'>R+b}
\left[
\frac{\lambda b I_1(\lambda\sqrt D)}{\sqrt D}
+b\sum_{k=1}^n a_k(RR')^{-k}f_{k-1}(D)
\right]dR'.
\end{aligned}
\tag{TCT-3}
$$

The endpoint expression is interpreted by its removable limit. Formula (TCT-3) is an ordinary kernel for every \(R>0\). It also proves directly the positivity used in the proper-time comparison.

For \(J,J'\in\mathbb Z\), put \(b_{J,J',\ell}=(|J-J'|+2\ell+1)h\). The actual retarded continuation of the previously constructed Green kernel is

$$
\boxed{
(G_Hf)_J(R)
=-\sum_{J'}\sum_{\ell\ge0}
\int\mathcal E_{b_{J,J',\ell}}(R,R')f_{J'}(R')\,dR'.}
\tag{TCT-4}
$$

At fixed charge, the arrival condition makes this a finite sum near \(R=0\). It agrees with the earlier actual Green kernel wherever that kernel was constructed away from zero. For \(R<h\), the radial cosine can meet the singular endpoint; its global operator identity then requires a boundary realization. Formula (TCT-4) specifies the retarded kernel itself and does not silently choose the Friedrichs boundary condition for that cosine.

## Actual leading sampled trace

Define the compact Bessel kernel and its normalization by

$$
\begin{aligned}
\mathcal K_{n,R'}(b)
&=\mathbf1_{|b|<R'}(R'^2-b^2)^{n/2}
I_n(\lambda\sqrt{R'^2-b^2}),\\
C_n&=\frac{\Gamma(n+1/2)}{2\sqrt\pi(\lambda/2)^n}.
\end{aligned}
\tag{TCT-5}
$$

The last term of the finite sum (TCT-2) gives
\[
\lim_{R\downarrow0}R^nF_n(R,R';b)
=C_nR'^{-n}\mathcal K_{n,R'}(b).
\]
Consequently the leading ordinary boundary kernel is

$$
\boxed{
L_b(R')=-2C_nR'^{-n}\partial_b\mathcal K_{n,R'}(b)
=\mathbf1_{b<R'}a_n bR'^{-n}f_{n-1}(R'^2-b^2).}
\tag{TCT-6}
$$

It is continuous, nonnegative, and strictly positive for \(0<b<R'\). Its support and endpoint regularity make the following finite-source pairings ordinary.

Let \(d\mu\) be the physical signed source transported to ordinary \(dR'\) on the integer rows. The two actual response inverses use
\[
W_+=R^{n+1},\qquad W_-=R^{-n},\qquad
G_\pm=W_\pm G_HW_\pm^{-1}.
\]
Their leading traces are

$$
\boxed{
A_{\sigma,J}
=-\sum_{J'}\sum_{\ell\ge0}
\int L_{b_{J,J',\ell}}(R')
W_\sigma(R')^{-1}\,d\mu_{J'}(R'),
\qquad\sigma\in\{+,-\}.}
\tag{TCT-7}
$$

For bounded ordinary source densities, (TCT-3) gives
\[
R^n[G_H(W_\sigma^{-1}\mu)]_J(R)\longrightarrow A_{\sigma,J}.
\]
For an ordinary \(L^2\) source, the same trace is valid in the local averaged sense. More explicitly, the finite formula separates the continuous part as
\[
[G_H(W_\sigma^{-1}\mu)]_J(R)
=R^{-n}[A_{\sigma,J}+O(R)]+F_{\sigma,J}(R),
\qquad F_{\sigma,J}\in L^2_{\rm loc}([0,\epsilon)).
\]
The continuous-kernel error is uniform on the compact source interval; the final term is the finite sum of first-arrival translates of the source density. This decomposition suffices for the local integrability and quadratic-form obstruction below. It does not assert a pointwise limit for an arbitrary unbounded \(L^2\) source.

An atom exactly at an arrival radius can additionally produce a distribution supported on the turning front. The ordinary-density conclusions use ordinary density sources; the leading kernel pairing alone does not dispose of such a boundary atom.

A nonzero positive source cannot make all its reached minus traces vanish: whenever \(R'>h\), the same-row first image in (TCT-7) has strictly positive kernel. Signed source data can cancel these pairings. No sign or vanishing of the pairings for the actual signed cold source is inferred here.

## Folded frequency identity

Use the exact transform
\[
\mathcal T_c\mu(\xi)
=\int e^{ihJ\xi}
G_{n+3/2}(R'^2(\lambda^2-\xi^2)/4)\,d\mu,
\qquad M_c=R'^{2n+1}.
\]
For \(-\pi<\theta<\pi\), set \(\xi_m=(\theta+2\pi m)/h\) and \(\widehat A_\sigma(\theta)=\sum_J e^{i\theta J}A_{\sigma,J}\). The exact sampled traces are

$$
\boxed{
\begin{aligned}
\widehat A_+(\theta)
&=-\frac1{(2n+1)h\sin\theta}
\sum_{m\in\mathbb Z}\xi_m\mathcal T_c\mu(\xi_m),\\
\widehat A_-(\theta)
&=-\frac1{(2n+1)h\sin\theta}
\sum_{m\in\mathbb Z}\xi_m\mathcal T_c(M_c\mu)(\xi_m).
\end{aligned}}
\tag{TCT-8}
$$

The apparent singularity at \(\theta=0\) is removable; endpoint values are supplied by the finite row sum. For the stated compact source away from \(R'=0\), the alias sums converge absolutely at \(n=32\).

To derive (TCT-8), group the image distances as \(b=kh\). The row multiplicity at that distance is
\[
\sum_{j=-(k-1),\,\mathrm{step}\,2}^{k-1}e^{i\theta j}
=\frac{\sin(k\theta)}{\sin\theta}.
\]
Poisson summation applied to the odd derivative \(\partial_b\mathcal K_{n,R'}\), together with
\[
\widehat{\mathcal K}_{n,R'}(\xi)
=\frac{\sqrt\pi(\lambda/2)^n}{\Gamma(n+3/2)}
R'^{2n+1}G_{n+3/2}(R'^2(\lambda^2-\xi^2)/4),
\]
gives the coefficient in (TCT-8). The source row phases agree on every alias because \(e^{ihJ\xi_m}=e^{iJ\theta}\).

Thus a nonzero principal compact-channel moment does not by itself prove a nonzero actual turning trace. Different aliases can cancel. Conversely, cancellation of one principal mode is not sufficient to remove the trace. At fixed charge, only finitely many rows reach the turning point, so (TCT-7) is the direct finite family of leading conditions.

## Branch conversion and higher trace

For one auxiliary Fourier frequency \(\xi\), write \(\alpha^2=\lambda^2-\xi^2\), \(\nu=n+1/2\), and

$$
u_{\rm reg}(R)=R^{n+1}G_{n+3/2}(\alpha^2R^2/4),
\qquad
u_{\rm sing}(R)=R^{-n}G_{1/2-n}(\alpha^2R^2/4).
\tag{TCT-9}
$$

These are the exact Frobenius solutions of \((H_n-\alpha^2)u=0\), with Wronskian \(-(2n+1)\). Their exponents differ by the odd integer \(2n+1\); the recurrence advances by two, so there is no logarithmic branch. The retarded second-order kernel is
\[
\mathbf1_{R<R'}\frac{
u_{\rm sing}(R)u_{\rm reg}(R')
-u_{\rm reg}(R)u_{\rm sing}(R')}{2n+1}.
\]
It generically contains the singular solution.

On physical row \(J\), the turning energy and coordinate are
\[
\tau_{C,J}=C+\frac{J^2}{4C},\qquad
p=R^2=C(\tau_{C,J}-E),\qquad
g_\sigma(E)=\frac{C}{2R}v^R_\sigma(R).
\]
Here \(g\) is ordinary \(dE\) density, while \(v^R\) is ordinary \(dR\) density. This Jacobian is essential. The two physical mode branches, up to nonzero constants, are

$$
\begin{array}{c|cc}
&\text{singular Schrödinger branch}&\text{regular Schrödinger branch}\\ \hline
G_+&G_{1/2-n}(\alpha^2p/4)&p^{n+1/2}G_{n+3/2}(\alpha^2p/4)\\
G_-&p^{-n-1/2}G_{1/2-n}(\alpha^2p/4)&G_{n+3/2}(\alpha^2p/4)
\end{array}
\tag{TCT-10}
$$

In particular, a nonzero actual minus trace gives

$$
g_-(E)\sim\frac C2 A_{-,J}\,p^{-n-1/2},
\qquad
g_+(E)\longrightarrow\frac C2 A_{+,J},
\tag{TCT-11}
$$

for bounded smooth source data. The averaged version following (TCT-7) gives the same leading truncated-norm conclusion for \(L^2\) data. A finite ordinary \(dR\) density cannot be inferred from a bounded ordinary \(dE\) density, or conversely, without this conversion.

For sufficiently smooth source data, the sampled singular series has coefficients \(A_{\sigma,k,J}\) with \(A_{\sigma,0,J}=A_{\sigma,J}\). Their folded form is

$$
\widehat A_{\sigma,k}(\theta)
=-\frac1{(2n+1)h\sin\theta}
\frac1{4^k k!(1/2-n)_k}
\sum_m\xi_m(\lambda^2-\xi_m^2)^k\mathcal T_c(\mu_\sigma)(\xi_m),
\quad
\mu_+=\mu,\quad\mu_-=M_c\mu.
\tag{TCT-12}
$$

In physical density, the minus singular series is proportional to
\[
\sum_{k\ge0} A_{-,k,J}p^{k-n-1/2};
\]
the regular series is analytic in \(p\). Consequently the local conditions are

$$
\begin{array}{ll}
g_-\in L^1_{\rm loc}(dE):&A_{-,k,J}=0\quad(0\le k\le n-1),\\
g_-\in L^2_{\rm loc}(dE):&A_{-,k,J}=0\quad(0\le k\le n).
\end{array}
\tag{TCT-13}
$$

The first surviving \(k=n\) term is \(p^{-1/2}\): it is integrable but has a logarithmically divergent square norm. These statements assume an ordinary finite-order Frobenius expansion with the corresponding remainder, as holds for sufficiently smooth compact source data. The physical reference measure is smoothly equivalent to \(dE\) at every interior turning row, so the same local Hilbert criterion applies there.

That regularity qualification cannot be dropped. The compact kernel \(\mathcal K_{n,R'}\) vanishes to order \(n=32\) at its front. In real space, (TCT-12) applies \((\lambda^2+\partial_b^2)^k\) to the leading trace kernel. Derivative order \(2k+1\) is an ordinary continuous kernel only through \(k=15\); higher orders involve front distributions and source derivatives at the arrival radii. A general ordinary \(L^2\) source need not have those pointwise jets. The leading pairing (TCT-7) is unaffected by this limitation.

The finite sampled conditions in (TCT-13) are not equivalent to \(\mathcal T_c(M_c\mu)\equiv0\). They combine aliases and concern only the finitely many reached rows at fixed charge. No solution of these conditions for the prescribed source is constructed here.

## Boundary flux and continuation choice

The retarded Schrödinger field \(R^{-n}\) is outside the Friedrichs form domain of \(-H_n\), since
\[
\int_0^\epsilon\left(|u'|^2+\frac{n(n+1)}{R^2}|u|^2\right)dR=\infty.
\]
The regular mode \(R^{n+1}\) is admitted. Thus even the locally ordinary plus physical density in (TCT-11) does not make its conjugated Schrödinger field a Friedrichs input. A radial cosine whose propagation reaches zero requires its boundary realization to be specified.

There is also an explicit ordinary-density boundary flux. In \(p\) coordinates the test radial operator is \(L_q=p\partial_p^2+q\partial_p\), and its ordinary adjoint is \(L_{2-q}\). For smooth functions on \(p>0\),

$$
\int gL_q\phi\,dp-\int\phi L_{2-q}g\,dp
=\left[p(g\phi'-g'\phi)+(q-1)g\phi\right]_{0}^{\infty}.
\tag{TCT-14}
$$

In particular, zero-extending a density with nonzero trace \(g(0)\) gives
\[
L_{2-q}(\mathbf1_{p>0}g)
=\mathbf1_{p>0}L_{2-q}g+(1-q)g(0)\delta_0.
\]
This elementary flux must be retained before using the entire cosine functional calculus. It does not supply a completed boundary realization of that functional calculus. Extending a density through the turning point and cutting it off at the turning point are different operations.

For \(R=iY\), the physical energy is \(E=\tau_{C,J}+Y^2/C\). The entire factors in (TCT-10) continue unambiguously in \(p\), while the half-integer powers acquire phases. For a fixed mode with real \(\alpha>0\),

$$
G_{1/2-n}(-\alpha^2Y^2/4)=O(Y^n)\ \text{oscillatory},
\qquad
G_{n+3/2}(-\alpha^2Y^2/4)=O(Y^{-n-1})\ \text{oscillatory}.
\tag{TCT-15}
$$

Thus the generic entire plus branch is not a decaying exterior source profile. A nonzero isolated such mode fails ordinary and weighted Hilbert source admissibility at infinity if used directly as a source. The regular minus branch has a favorable modewise power, but this is not a bound for the complete sampled continuation or for a modular lift.

High aliases \(|\xi_m|>\lambda\) have \(\alpha_m=i\beta_m\). Termwise continuation then introduces \(I\)-type factors of size \(e^{\beta_mY}\). Compact ordinary or merely smooth source data do not automatically supply the matching exponential decay of alias coefficients. Therefore termwise continuation of the alias series is unsupported in general.

This does not prove that the exact continuation fails to exist. The finite Riemann/image formula can resum such a series. For a point source whose radius is not an arrival radius \(b_{J,J',\ell}\), the active image set is locally constant near \(R=0\), and its tails are finite Laurent-entire expressions in \(R\). A meromorphic continuation then exists locally even when the continued alias series is not normally convergent. For ordinary source data, moving fronts produce source translates \(f(R+b)\) and moving-endpoint integrals; their continuation depends on the actual source regularity and matching. A real exterior extension or a decaying elliptic/outgoing branch is additional boundary data, not a consequence of the retarded construction.

The turning locations of two distinct cutoffs differ on the common reached physical rows:
\[
\tau_{C_s,J}-\tau_{C_t,J}
=(C_s-C_t)\left(1-\frac{J^2}{4C_sC_t}\right)>0
\quad(C_s>C_t,\ |J|<2C_t).
\]
A contribution regular at one such turning point cannot cancel its nonzero singular trace. This observation does not rule out an additional singular matching construction; none has been supplied.

## Conditional local modular-energy obstruction

A Green potential is not automatically the modular seed. The following statement applies if its ordinary density is used as that seed, or passed through a nonsingular zeroth-order map retaining its nonzero leading trace.

Fix an interior row with \(\tau_{C,J}>|J|\) and \(A_{-,J}\ne0\). Let \(g(E)\sim c p^{-n-1/2}\), \(p=C(\tau_{C,J}-E)\), and truncate to \(\epsilon<p<p_0\). The source numerator is \(q=g\sqrt{E^2-J^2}\), and the reference measure is \(d\omega=dE/\sqrt{E^2-J^2}\). On this fixed compact interior neighborhood, the complete modular kernel is bounded. Hence

$$
\begin{aligned}
\int q^2d\omega&\asymp\epsilon^{-2n},\\
\left|\iint q(E)R(E,E')q(E')\,d\omega(E)d\omega(E')\right|
&\le K\left(\int|q|d\omega\right)^2
=O(\epsilon^{1-2n}).
\end{aligned}
\tag{TCT-16}
$$

The identity part dominates the complete kernel term by one power of the cutoff. Pairing with any fixed regular exterior piece has the still smaller order \(O(\epsilon^{1/2-n})\). Therefore \(Q\to\infty\), with root scale \(\epsilon^{-n}\). The decomposition after (TCT-7) gives the same leading truncated-norm conclusion for an ordinary \(L^2\) source: its continuous error and translated front term are lower order than the nonzero trace. This is a local fixed-charge obstruction; no asymptotic charge estimate is needed.

Thus generic retarded continuation with a nonzero sampled minus trace cannot itself be an ordinary finite-energy modular source. Proving the actual source traces vanish, selecting a compatible continuation after those cancellations, and relating the continued potential to the complete modular source remain necessary steps. The finite-range response generators \(A_\pm\) and their formal common factors are not the modular operator \(P=I+R\); an unknown cancellation in a separately constructed lift is not excluded by (TCT-16).

## Two-trace moment bound

The folded trace condition has a useful converse estimate which does not require all individual frequency moments to vanish. Suppose the source is supported in \(r_-a\le R'\le r_+a\), \(|J|\le j_+a\), with fixed \(r_->0\). Fix either channel and abbreviate
\[
T(\xi)=\mathcal T_c(\mu_\sigma)(\xi),
\qquad \mu_+=\mu,\quad\mu_-=M_c\mu.
\]
Assume its first two sampled traces vanish on every reached row:

$$
A_{\sigma,0,J}=A_{\sigma,1,J}=0
\qquad\text{for every }J.
\tag{TCT-17}
$$

These two traces are ordinary compact-kernel pairings even for finite ordinary source measures; the higher-jet qualification after (TCT-13) is not needed here.

For \(0\le\xi\le L=\lambda/2\), only the aliases \(\xi\) and \(\xi-\lambda\) can lie in the growing band \(|\xi_m|<\lambda\). Put \(\zeta_0=\xi\), \(\zeta_1=\xi-\lambda\), and \(\alpha_i^2=\lambda^2-\zeta_i^2\). Equations (TCT-8), (TCT-12), and (TCT-17) give

$$
\begin{aligned}
\zeta_0T(\zeta_0)+\zeta_1T(\zeta_1)&=R_0(\xi),\\
\zeta_0\alpha_0^2T(\zeta_0)+\zeta_1\alpha_1^2T(\zeta_1)&=R_1(\xi),
\end{aligned}
\tag{TCT-18}
$$

where \(R_0,R_1\) are minus the sums of all the other aliases. Those aliases have \(|\xi_m|\ge\lambda\), so their Bessel factors are oscillatory. The half-integer formulas give, for the distant aliases and each derivative order \(0\le r\le2\), a bound by \(\operatorname{poly}(a)|m|^{-n-1}\|\mu\|_{\rm TV}\). The factors \(\xi_m\) and \(\xi_m(\lambda^2-\xi_m^2)\) leave summable powers at \(n=32\). The finitely many aliases meeting \(|\xi_m|=\lambda\) are bounded by the entire Bessel series and its first two derivatives, again with only powers of \(a\). The multiplication by \(M_c\), when present, also costs only a fixed power. Therefore \(\|R_0\|_{C^2}+\|R_1\|_{C^2}\le\operatorname{poly}(a)\|\mu\|_{\rm TV}\).

Eliminate the second retained alias and write
\[
N_0=R_1-\alpha_1^2R_0
=2\lambda\xi(L-\xi)T(\xi).
\]
Since \(T\) is entire, \(N_0(0)=N_0(L)=0\). The linear-interpolation error bound gives
\[
|N_0(\xi)|\le\tfrac12\|N_0''\|_\infty\xi(L-\xi),
\qquad
|T(\xi)|\le\frac{\|N_0''\|_\infty}{4\lambda},
\]
including the endpoint limits. For the second alias,
\[
N_1=R_1-\alpha_0^2R_0
=2\lambda(\xi-\lambda)(\xi-L)T(\xi-\lambda).
\]
Here \(N_1(L)=0\) and \(|\xi-\lambda|\ge\lambda/2\), so \(|T(\xi-\lambda)|\le\|N_1'\|_\infty/\lambda^2\). The negative half interval is identical. No parity hypothesis or small-denominator exclusion is used.

Consequently the exact finite sampled condition (TCT-17) implies

$$
\boxed{
\sup_{|\xi|\le\lambda}|\mathcal T_c(\mu_\sigma)(\xi)|
\le\operatorname{poly}(a)\|\mu\|_{\rm TV}.}
\tag{TCT-19}
$$

This removes the additional growing-band exponential from that channel's source moments, conditional on the two exact trace cancellations. It does not force the moments to be zero. Enforcing these cancellations for the prescribed signed source, controlling all remaining admissibility traces and exterior branches, and constructing the full modular lift remain open.

There is a finite physical realization of these two conditions alone. Place donor forcing on radii \(R'\in(h,2h)\). At the turning point only the same-row first image \(b=h\) contributes, so the two trace equations decouple by integer row. Their kernels are \(L_h(R')W_\sigma(R')^{-1}\) and its \((\lambda^2+\partial_b^2)\) counterpart, up to the fixed nonzero Frobenius normalization. With \(D=R'^2-h^2\downarrow0\), their ratio before that normalization has leading term
\[
\frac{(\lambda^2+\partial_b^2)L_b(R')|_{b=h}}{L_h(R')}
\sim4h^2(n-1)(n-2)D^{-2}.
\]
It is nonconstant. Two fixed smooth radial bumps can therefore be chosen in \((h,2h)\) with an invertible two-moment matrix. The inverse constants are independent of charge. In the cold-source geometry the reached rows stay a fixed macroscopic distance from \(|J|=2C\), so these bumps are physical. On those finitely many rows, this supplies ordinary two-jet donor controls at polynomial cost times the prescribed trace amplitudes; the rowwise physical-coordinate Jacobian costs only a power of \(a\).

This does not give an affordable control for the present source from the available absolute estimate. The cold-source envelope prices those trace amplitudes at
\[
H(c)=R_\kappa+4\pi\sqrt{c(c-\kappa)},
\qquad H(.36)=8.6743863738\ldots,
\]
whereas the canonical action at the turning boundary is \(4\pi\sqrt{.36}=7.5398223686\ldots\). The failed upper budget is not a lower bound on the actual signed trace or on all possible controls. This observation realizes only two traces in one selected channel; it supplies neither the 33-jet admissibility condition nor a full modular inverse-energy estimate.
