# Warm mass of the actual contact source

For an admitted minimizer of the full annulus obstacle problem, the contact source has an exponentially small fraction of its ordinary mass in every fixed warm region above the initial correction's canonical crossover. The estimate includes the physical spin edges, where the canonical density vanishes. It uses the actual source and the full nonlocal kernel, rather than a uniform positive-cone coercivity constant.

The total contact mass has a lower exponent $2R_{\rm pos}-R_\kappa=6.2324046784\ldots$, but no upper bound is obtained. The warm fraction estimate therefore does not prove compact contact support or an affordable total repair energy. It also does not bound the variation of the final signed seed, whose threshold-price component can cancel the contact source.

The [entry](../ENTRY.md) was reread in full. Use the actual compact minimum initializer and capacity in [intrinsic initialization](intrinsic-initialization.md), the contact equation in [positive-cone coercivity](positive-cone-coercivity.md), the admitted energy lower bound in [intrinsic annulus sign](intrinsic-annulus-sign.md), and the full exterior evaluation and price bounds in [shaped inversion](shaped-inverse.md) and [minimum energy anchor](minimum-energy-anchor.md). The new deductions await independent review.

## Full nonlocal kernel on the annulus

Fix $D=\kappa a$, $C=\beta a$, $\kappa=.15$, $\beta=.36$, and $X=\Omega_C\setminus\Omega_D$. Write

$$
T=1+A,\qquad
A(x,z)=K_D(x,z)-\frac{\zeta_D(x)\zeta_D(z)}{\Gamma},
\qquad \Gamma=\mathfrak c_D-\mathfrak c_C.
\tag{WCM-1}
$$

The identity operator is excluded from the ordinary kernel $A$. Uniformly over all physical points of $X\times X$,

$$
\boxed{\sup_{x,z\in X}|A(x,z)|\le e^{o(a)}.}
\tag{WCM-2}
$$

To prove this, put $v_z=P_D^{-1}R_{\Omega_D,z}$ and $F_z=\sqrt{Q(v_z)}$. Symmetry gives $F_z^2=(Rv_z)(z)$. Since $z$ is exterior to $\Omega_D$, the accepted exterior estimate implies $F_z^2\le e^{o(a)}F_z$, with polynomial factors uniform for $E_z\le2C$. Thus $F_z\le e^{o(a)}$. The screened term satisfies
$K_D(x,z)=R(x,z)-Q(v_x,v_z)$, so the full physical kernel bound and form Cauchy--Schwarz give the same subexponential bound for $K_D$.

The actual exterior price satisfies $|\zeta_D(x)|\le e^{o(a)}\sqrt{\mathfrak c_D}$, while $\Gamma/\mathfrak c_D\to1$ exponentially at fixed $C/D>1$. This bounds the rank-one term in (WCM-1). Every arithmetic term and the scalar rank correction remain present. The exterior evaluation estimates are uniform in every spin and at continuous numerator limits on physical edges; no sparse charge sequence is used.

## Contact mass and the actual canonical penalty

Let $r_a$ be the actual compact minimum initializer continuum, fix $0\le\varepsilon<1$, and write

$$
f_a=r_a-\varepsilon\rho_a^{(1)}
=(1-\varepsilon)\rho_a^{(1)}+e_a,
\qquad
\|e_a\|_{L^\infty(X)}\le B_a,
\qquad B_a=e^{R_\kappa a+o(a)}.
\tag{WCM-3}
$$

Here $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}$. The bound includes the full vacuum remainder and protected column. For the compact minimum family it follows from the intrinsic initializer's uniform exterior bound and the exact compact-profile difference, estimated with the same exterior price bound. All output energies in $X$ are $O(a)$, so its polynomial factors are absorbed into $o(a)$.

Assume an admitted full obstacle minimizer $w_a\ge0$ exists along the charge family under consideration. Let $\eta_a$ be its compact threshold-free seed and put

$$
F_a^2=Q(\eta_a)=\langle w_a,Tw_a\rangle,
\qquad M_a=\int_Xw_a\,d\omega.
\tag{WCM-4}
$$

The contact equations are $f_a+Tw_a\ge0$ and $\langle w_a,f_a+Tw_a\rangle=0$. Consequently

$$
\boxed{
F_a^2+(1-\varepsilon)\int_X\rho_a^{(1)}w_a\,d\omega
\le B_aM_a.}
\tag{WCM-5}
$$

This is an actual source-dependent penalty for placing nonnegative contact mass where the canonical continuum is large. The canonical-moment part also holds for any $w\ge0$ with $\langle f_a,w\rangle\le0$, without assuming minimization.

The full floor makes the final annulus nonnegative. The positive-annulus energy lower bound, and the compact minimum's exact orthogonality to threshold-free inner-band-preserving corrections, give $\liminf a^{-1}\log F_a\ge R_{\rm pos}$, where $R_{\rm pos}=4\pi\sqrt\kappa/(1-\kappa)$. Equation (WCM-5) therefore implies

$$
\boxed{
\liminf_{a\to\infty}a^{-1}\log M_a
\ge2R_{\rm pos}-R_\kappa
=6.2324046784\ldots>R_\kappa.}
\tag{WCM-6}
$$

No prescribed atom enters a Hilbert norm. This lower bound concerns the nonnegative obstacle source $w_a$, not the final signed density or its variation.

The pointwise contact equation is $w_a=(-f_a-Aw_a)_+$. Using (WCM-2)--(WCM-3),
$\|w_a\|_\infty\le B_a+e^{o(a)}M_a$.
The strict exponent gap in (WCM-6) absorbs $B_a$, giving

$$
\boxed{\|w_a\|_{L^\infty(X)}\le e^{o(a)}M_a.}
\tag{WCM-7}
$$

This is a full nonlocal estimate for the actual contact source; it requires no pointwise positivity of $f_a$ at a canonical zero.

## Warm fraction including every spin edge

Fix $\kappa(1+\kappa)<b<\beta$, and set

$$
W_{a,b}=X\setminus\Omega_{ba},\qquad
\delta_b=4\pi\sqrt b-R_\kappa>0.
\tag{WCM-8}
$$

The claimed bounds are

$$
\boxed{
\begin{aligned}
\frac{\int_{W_{a,b}}w_a\,d\omega}{M_a}
&\le e^{-\delta_b a/3+o(a)},\\
\frac{\|w_a\|_{L^2(W_{a,b},d\omega)}}{M_a}
&\le e^{-\delta_b a/6+o(a)}.
\end{aligned}}
\tag{WCM-9}
$$

To retain all canonical zeros, split the warm region at the physical edge distance $E-|J|=e^{-da}$, with a fixed $d>0$. The total physical reference volume of the thinner part satisfies

$$
\omega\{(E,J)\in X:E-|J|<e^{-da}\}
\le e^{-da/2+o(a)}.
\tag{WCM-10}
$$

There are $O(a)$ rows, their edge measure is $du/\sqrt{2|J|u+u^2}$, and every contributing row has $|J|$ of order $a$ because $X$ is separated from scalar energy zero. Thus (WCM-10) is uniform even when a new row opens arbitrarily close to a moving shaped boundary. By (WCM-7), this edge part carries at most $M_a e^{-da/2+o(a)}$ contact mass.

On the complement, the exact vacuum null factors give

$$
\rho_a^{(1)}(E,J)
\ge\operatorname{poly}(a)^{-1}
\min\{E-|J|,1\}\,
e^{\,2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
\ge e^{(4\pi\sqrt b-d)a-o(a)}.
\tag{WCM-11}
$$

For the first inequality, write each cosine difference as a product of two hyperbolic sines. Uniformly for $0<s=O(a)$, this gives $D_a(s)\ge c\,a^{-1/2}\min\{s,1\}e^{2\pi\sqrt{as}}$. Since $E\ge D$, one chiral argument is of order $a$; only the smaller argument can contribute a vanishing factor. The second inequality uses the warm shaped radius and the chosen edge distance. It is not a lower bound at the excluded edge itself.

The canonical moment inequality (WCM-5) now bounds the remaining warm contact mass by $M_a e^{(-\delta_b+d)a+o(a)}$. Taking $d=2\delta_b/3$ balances this with the edge contribution and proves the first line of (WCM-9). The second follows from
$\int_{W_{a,b}}w_a^2\,d\omega\le\|w_a\|_\infty\int_{W_{a,b}}w_a\,d\omega$.
The factor $1/3$ reflects the linear canonical zero and square-root physical edge volume; no pointwise warm positivity at that zero was imposed.

## Remaining limitation

The contact source is exponentially concentrated toward the cold region in the relative senses (WCM-9). It may still have nonzero contact intervals in the warm region, and an exponentially small fraction of an uncontrolled $M_a$ may remain large in absolute size. Equations (WCM-5)--(WCM-9) supply no upper bound for $M_a$ or $F_a$. They therefore do not justify discarding the warm component in a Schur complement, identifying the full minimizer with a restricted-contact minimizer, or invoking the energy-only integral transfer.

The new estimate isolates a quantitative task: control the total nonnegative contact mass, or retain the correlations that make its small warm fraction inexpensive. The actual full-kernel bound (WCM-2) and canonical penalty (WCM-5) are available for that task, but neither is by itself a barrier proving the required root-energy cap.
