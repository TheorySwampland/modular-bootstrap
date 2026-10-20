# Sharpness of the shaped energy estimate

The coefficient $4\pi$ is sharp for the **energy norm of the complete nonraw correcting seed**, when one coefficient is required to work on every bounded normalized input domain. This is an obstruction in the actual accepted operator, beyond the raw ellipse estimate. It does not prove that the physical exterior response requires $q\ge4\pi$ on the particular compact chart used by the initialization. Source-dependent cancellation before taking an energy norm remains a concrete way to go beyond the harmonic-envelope bound.

Notation and accepted analytic input are those of [the shaped-inverse theorem](shaped-inverse.md). No claim here reopens or strengthens its completed numerical lower theorem.

## Actual inverse-column lower bound

Let $P=P_{\Omega_B}$ and $r_E=R_{\Omega,0}(\cdot,E)$, with $f_E=P^{-1}r_E$. Fix $D>0$ and take the scalar complex input on the negative-ray boundary,

$$
 E=-DB.
$$

The rank term $12\sqrt{uE}$ in $R_{0,0}(u,E)$ is purely imaginary on either boundary branch. Its real part is therefore exactly that of the continued $Q$ kernel. Since $S(0,0;m)=\varphi(m)>0$, every term in that real scalar sum is nonnegative. The $m=1$ term alone gives

$$
 \operatorname{Re}R_{0,0}(u,-DB)
 \ge2\bigl[\cosh^2(2\pi\sqrt{DBu})-1\bigr]
 =\cosh(4\pi\sqrt{DBu})-1.
 \tag{1}
$$

For $u\in[B-1,B]$, $\sqrt{B(B-1)}\ge B-1$. Hence, for all sufficiently large $B$,

$$
 \|r_E\|_{\mathcal H_\Omega}
 \ge c_D B^{-1/2}e^{4\pi\sqrt D\,B}.
 \tag{2}
$$

This uses only the scalar row's measure $du/u$ on that unit interval; the other rows can only increase the Hilbert norm. The operator norm is polynomial, $\|P\|\le CB^3$, so positivity gives

$$
 \begin{aligned}
 Q(f_E)&=\langle r_E,P^{-1}r_E\rangle
       \ge\frac{\|r_E\|^2}{\|P\|},\\
 \sqrt{Q(f_E)}&\ge c_D B^{-2}e^{4\pi\sqrt D\,B}.
 \end{aligned}
 \tag{3}
$$

Consequently, any bound of the form

$$
 \sqrt{Q(f_E)}\le C_D(1+B)^{p_D}
    e^{q\sqrt B\operatorname{Re}\sqrt{B-E}}
 \tag{4}
$$

at this input requires

$$
 q\ge4\pi\sqrt{\frac D{1+D}}.
 \tag{5}
$$

Every $q<4\pi$ fails for some fixed finite $D$. Together with the proven upper estimate for every $q>4\pi$, this determines the infimum of the common directional coefficient for this family of energy estimates: it is $4\pi$.

The order of quantifiers matters. Constants and polynomial powers in (4) may depend on $D$. The coefficient $q$ is the quantity required to work for all bounded normalized domains. This does not rule out a smaller coefficient on one selected compact domain. In particular, the upstream $\xi$ disk does not literally contain the negative real ray used in (1).

## An anchor cannot reduce this energy

Let $\theta$ be any finite Hilbert seed whose completed positive-energy band density is zero:

$$
 (P_W\theta)|_{\Omega_B}=0,
$$

where $W$ contains its support. Every $f$ supported in $\Omega_B$ is then orthogonal to $\theta$ in the positive quadratic form:

$$
 \langle f,P_W\theta\rangle=0.
 \tag{6}
$$

For the complete nonraw seed associated with one analytic input,

$$
 \eta_E=-f_E-\zeta(E)\theta,
$$

we therefore have the exact identity

$$
 Q_W(\eta_E)=Q(f_E)+|\zeta(E)|^2Q_W(\theta).
 \tag{7}
$$

The normalized anchor in the shaped-inverse theorem also gives the matching upper directional rate: $Q_W(\theta)\le P(B)/I_B$ and $|\zeta(E)|/\sqrt{I_B}$ has the same directional bound as $\sqrt{Q(f_E)}$. Thus the complete nonraw seed's energy has the same sharp infimum $4\pi$ under the quantifiers above. The threshold adjustment cannot cancel its inverse-column energy, even though its exterior density is a sum of terms of different signs.

Equation (7) is not a lower bound for

$$
 \mathcal N_{B;j0}(e,E)=(P_W\eta_E)_j(e),
 \qquad(e,j)\notin\Omega_B.
$$

The proved exterior estimate bounds this density above by a polynomial times $e^{o(B)}\sqrt{Q_W(\eta_E)}$. That inequality has not been reversed. Therefore (3) and (7) do **not** establish $q\ge4\pi$ for the physical exterior column itself. They rule out obtaining a universal smaller coefficient merely by a better cancellation argument within this energy norm.

## Source-dependent quadratic criterion

For an actual signed finite band measure $\nu$, retain the superposition before taking a norm. Put

$$
 h_\nu=(R\nu)_\Omega,\qquad
 v_\nu=P^{-1}h_\nu,\qquad
 z_\nu=t(\nu)-t(v_\nu d\omega).
$$

Its nonraw seed is $-v_\nu-z_\nu\theta$. Equation (6) gives

$$
 Q_W(-v_\nu-z_\nu\theta)
 =\langle h_\nu,P^{-1}h_\nu\rangle
  +|z_\nu|^2Q_W(\theta).
 \tag{8}
$$

The nonraw exterior response is accordingly bounded by

$$
 P(B,e)e^{o(B)}
 \left[
 \sqrt{\langle h_\nu,P^{-1}h_\nu\rangle}
 +\frac{|z_\nu|}{\sqrt{I_B}}
 \right].
 \tag{9}
$$

Unlike integrating a pointwise column bound against $d|\nu|$, (8)–(9) retain all cancellations between different source energies and different spin rows. The sharpness result for individual complex columns does not obstruct a smaller value for this particular signed vacuum-clearing source.

There is an exact convex formulation of this possibility. In the usual initialization write

$$
 \nu_w=-[\mu^{\rm MWK}_a]_{0<e\le b}
       +w\,d\omega+\delta_{(b,0)},
$$

where $w$ is supported on the chosen physical compensation interval inside $\Omega_B$. Because initialization includes six unit threshold anchors, its full nonraw seed is

$$
 -v_{\nu_w}+(6-z_{\nu_w})\theta.
$$

Its exact energy is the positive quadratic functional

$$
 \mathcal J_B(w)
 =\langle h_{\nu_w},P^{-1}h_{\nu_w}\rangle
  +|6-z_{\nu_w}|^2Q_W(\theta).
 \tag{10}
$$

A pointwise constraint $|w|\le H_a/4$ preserves the target continuum reserve used by the tail theorem. The objective (10) is convex in the real compensator $w$, and the constraint is convex. If the target lies below $za<B=\beta a$, its raw total-variation response already has a strictly negative exterior rate. Thus a sufficient new initialization estimate is

$$
 \limsup_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{\beta a}(w_a)}
 <4\pi\sqrt\beta,
 \tag{11}
$$

with the stated target constraint and a strict margin. Equation (11) uses the actual operator and includes the threshold adjustment. It does not require replacing $4\pi$ by a smaller universal column coefficient.

For this last criterion, apply the local analytic exterior argument directly to the combined seed. Its support lies below $2MB$, with fixed $M$, and the accepted coercivity bound gives $\|\eta\|\le e^{C_M B}\sqrt{Q_W(\eta)}$. The direct part is a fixed multiple of the same analytic anchor density. The observation estimate and local polynomial approximation therefore bound its complete nonraw exterior density by $P(B,e)e^{O_M(B/\log B)}\sqrt{Q_W(\eta)}$. This justifies using the actual quadratic energy (10) in (11), rather than replacing its anchor term by the potentially larger upper bound $|6-z_{\nu_w}|^2P(B)/I_B$. The separate raw term $R\nu_w$ is retained and controlled by the strictly smaller source and target cutoffs.

No compensator satisfying (11) beyond the established interval has been constructed here. The useful distinction is now exact: rank-one anchor cancellation cannot improve the correcting seed's energy, but correlations within the signed clearing-plus-compensation source can. Establishing those correlations, or a genuinely smaller physical exterior norm, is required to get beyond the present harmonic-envelope ceiling.
