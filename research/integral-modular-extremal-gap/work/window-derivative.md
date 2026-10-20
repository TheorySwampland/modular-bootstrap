# Actual derivatives of the thermal window

The exact Bessel window supplies a finite family of genuine all-spin near-null directions, and an explicit bounded transport can cancel that whole family. Fix the seed order $\nu=32$ and the parameters

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 s=\frac{13}{50},\qquad z=\frac{27}{100},\qquad B_0=\beta a.
 \tag{1}
$$

For every fixed $0\le M\le8$, differentiate the window with respect to its parameter $B$, then compress all derivatives to the same band $\Omega_{B_0}$. The resulting vectors $G_0,\ldots,G_M$ satisfy

$$
 0\le\langle G_m,P_{B_0}G_m\rangle
 \le\operatorname{poly}(a)e^{-8\pi\beta a}.
 \tag{2}
$$

There is an explicit all-spin compensator for the full MWK low source and the prescribed unit atom such that

$$
 \langle G_m,R_\Omega\nu_w\rangle=0
 \quad(0\le m\le M),
 \qquad
 |w|/H_a\le\operatorname{poly}(a)e^{-\eta_0a},
 \tag{3}
$$

where

$$
 \eta_0
 =0.469509337589\ldots>0.468.
 \tag{4}
$$

The transport matches these actual dual functions separately in every source row. It uses a fixed $(M+1)$-dimensional Gram matrix rather than the degree-$\lfloor a/10\rfloor$ polynomial kernel of [window-transport.md](window-transport.md). Thus (3) is an alternative compensator; it does not assert that the earlier polynomial compensator already cancels the derivatives.

The fixed seed order imposes a real obstruction to taking $M$ proportional to $a$: the $33$rd parameter derivative contains a nonzero Dirac mass at $E=B$. In particular, those higher derivatives are not Hilbert vectors. The choice $M\le8$ is a sufficient range for the already established Laguerre-domain closure, rather than a claim that the intermediate orders $9,\ldots,32$ are all unusable.

The [augmented growing-window construction](window-energy.md) adds ordinary moments to this fixed derivative family without exponential loss. It also obtains an explicit growing family by using shifted windows $B_0+m$, $m\le\lfloor\log(a)/100\rfloor$, on the same compression domain, so the endpoint derivative obstruction does not apply to that family.

The later [lower-window obstruction](window-family-obstruction.md) rejects the actual energy of these fixed derivative transports and the growing shifted transport. Their cancellation identities and box slack remain valid; their shared pointwise envelope leaves a slightly smaller macroscopic window uncancelled.

## Exact parameter derivative

Use the notation of the [explicit-window proof](../../modular-bootstrap-kappa-bound/output/inverse-rate.md):

$$
 f_{r,B}(E)=\mathbf1_{[0,B]}(E)
 (1-E/B)^{r/2}I_r\!\left(4\pi\sqrt{B(B-E)}\right),
 \qquad h_{r,B}=Hf_{r,B},
 \tag{5}
$$

$$
 d_r(B)=I_r(4\pi B)-I_{r+1}(4\pi B),
 \qquad
 v_B=\frac{f_{\nu,B}-h_{\nu,B}}{d_\nu(B)}
      -\frac{f_{\nu+1,B}-h_{\nu+1,B}}{d_{\nu+1}(B)}.
 \tag{6}
$$

Here $H$ is independent of $B$. For $r\ge1$, direct differentiation and $I_r'=I_{r-1}-rI_r/t$ give the exact identity

$$
 \partial_B f_{r,B}(E)
 =2\pi(2-E/B)f_{r-1,B}(E)-\frac rBf_{r,B}(E).
 \tag{7}
$$

There is no endpoint delta in this first derivative because $f_{r,B}$ vanishes at its moving endpoint. Equation (7) holds as an equality of ordinary functions almost everywhere, and distributionally.

The entire continuation of the Hankel formula gives

$$
 h_{r,B}(E)
 =(1-E/B)^{-(r+1)/2}
 I_{r+1}\!\left(4\pi\sqrt{B(B-E)}\right)
 \quad(E<B).
 \tag{8}
$$

Using $I_{r+1}'=I_{r+2}+(r+1)I_{r+1}/t$ yields a complementary exact recurrence:

$$
 \partial_B h_{r,B}(E)
 =2\pi(2-E/B)h_{r+1,B}(E)+\frac{r+1}{B}h_{r,B}(E).
 \tag{9}
$$

It holds on the full physical line by the entire quotient continuation. The recurrences show explicitly that a fixed number of parameter derivatives only changes finitely many Bessel orders and polynomial prefactors. The compact seed orders decrease, while the Hankel orders increase.

For $0\le m\le8$, put

$$
 \psi_m(E)=\left.\partial_B^m v_B(E)\right|_{B=B_0},
 \qquad (V_m)_J(E)=\psi_m(E),
 \qquad G_m=\mathbf1_{\Omega_{B_0}}V_m.
 \tag{10}
$$

Differentiation is performed before applying the fixed compression in (10). These vectors are not derivatives of the moving-band vector $\mathbf1_{\Omega_B}V_B$, which would produce additional band-boundary terms.

## Thermal closure and energy

Every differentiated compact seed in (10) vanishes to order at least $\nu-m\ge24$ at $E=B_0$. Its derivatives through order $23$ therefore vanish there. It is smooth at the scalar origin. The same twelve integrations by parts against the Laguerre operator used in the original window proof apply, and its twelfth Laguerre differential iterate is square integrable.

For these fixed derivatives, $H$ commutes with $\partial_B$ in $L^2(dE)$. Equations (6) and (10) consequently give

$$
 H\psi_m=-\psi_m,\qquad \psi_m(0)=0.
 \tag{11}
$$

The zero at the origin also follows by differentiating the exact identity $v_B(0)=0$. The established weighted Laguerre approximation then gives the genuine all-spin modular null relation

$$
 (I+R)V_m=0.
 \tag{12}
$$

This uses the same compact-column modular identity and complete spectral expansion as the original window. No statement about arbitrary polynomial multiples of $v_B$ is substituted for (12).

The differentiated exterior bounds retain the original exponential rate:

$$
 \sum_J\int_{\Omega_{B_0}^c}(1+E)|\psi_m(E)|\,d\omega_J
 \le\operatorname{poly}(a)e^{-4\pi\beta a},
 \qquad
 \sum_J\int_{\Omega_{B_0}^c}|\psi_m(E)|^2\,d\omega_J
 \le\operatorname{poly}(a)e^{-8\pi\beta a}.
 \tag{13}
$$

One direct verification uses (9). On $B_0\le E\le2B_0$, the entire Bessel quotient bounds give polynomial prefactors. On $E\ge2B_0$, each differentiation costs at most a factor of order $\sqrt E$, so the slowest remaining power is

$$
 |\psi_m(E)|
 \le\operatorname{poly}(B_0)e^{-4\pi B_0}
 E^{-(\nu+1-m)/2}.
 \tag{14}
$$

For $m\le8$ that power is at most $-25/2$. The original all-spin cumulative measure estimate therefore proves (13), including the integer spin-edge singularities. Derivatives of the normalizing reciprocals $d_r(B)^{-1}$ change only fixed polynomial factors and preserve $e^{-4\pi B}$.

With $W_m=\mathbf1_{\Omega_{B_0}^c}V_m$, the exact null identity and kernel symmetry give

$$
 \langle G_m,P_{B_0}G_m\rangle
 =\langle W_m,(I+R)W_m\rangle.
 \tag{15}
$$

The accepted polynomial kernel estimate and (13) prove (2). Every fixed linear combination of these vectors is again a genuine null window before compression and obeys the corresponding energy bound.

## Quantitative dual ratio

Define the actual dual functions

$$
 q_{m,J}(E)=-(RG_m)_J(E)
           =\psi_m(E)+(RW_m)_J(E).
 \tag{16}
$$

The compact-column bound and (13) imply, uniformly for physical $0<E\le za$,

$$
 |(RW_m)_J(E)|
 \le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\beta a}.
 \tag{17}
$$

Write

$$
 f_\beta(x)=4\pi\left(\sqrt{\beta(\beta-x)}-\beta\right),
 \qquad
 p_\beta(x)=\partial_\beta f_\beta(x)
 =2\pi\left(\frac{2\beta-x}{\sqrt{\beta(\beta-x)}}-2\right).
 \tag{18}
$$

For fixed $m$, the finite recurrences (7), (9) and fixed-order Bessel asymptotics give uniformly on $s\le x\le z$

$$
 \psi_m(ax)
 =v_{B_0}(ax)\left(p_\beta(x)^m+O(a^{-1})\right).
 \tag{19}
$$

Equivalently, in the leading form $v_{\beta a}(ax)=a\,c_\beta(x)e^{af_\beta(x)}(1+O(a^{-1}))$, each $\partial_B=a^{-1}\partial_\beta$ differentiating the exponential contributes $p_\beta(x)$; differentiation of fixed amplitudes contributes the stated lower order. The recurrences justify differentiating the fixed-order asymptotic rather than presuming that an arbitrary asymptotic remainder can be differentiated.

The base weight $q_{0,J}$ is uniformly positive on the target. Equations (17)–(19) prove

$$
 r_{m,a,J}(x):=\frac{q_{m,J}(ax)}{q_{0,J}(ax)}
 =p_\beta(x)^m+O(a^{-1}),
 \qquad s\le x\le z,\quad |J|\le\kappa a.
 \tag{20}
$$

The error is uniform in all used integer spin rows. At $m=0$, the identity $r_{0,a,J}=1$ is exact. The source estimate needed below is

$$
 |q_{m,J}(ax)|\le\operatorname{poly}(a)e^{af_\beta(x)}
 \quad(0<x\le\kappa,\ |J|\le ax),
 \tag{21}
$$

which follows from the same finite recurrences on an interval separated from $x=\beta$, together with (17). No division by $q_0$ is used on the source.

The limiting ratio has

$$
 p_\beta'(x)=\frac{\pi x}{\sqrt\beta(\beta-x)^{3/2}}>0
 \quad(0<x<\beta),
 \tag{22}
$$

and, at the target endpoints,

$$
 p_\beta(s)=2.6666647265\ldots,\qquad p_\beta(z)=\pi.
 \tag{23}
$$

Thus the limiting functions $1,p_\beta,\ldots,p_\beta^M$ are linearly independent on the target.

## Exact family transport

Let

$$
 \sigma=\mu_L^{\rm MWK}-\delta_{(b,0)},\qquad b=\kappa a,
 \qquad
 \mathbf r_J(x)=
 \bigl(r_{0,a,J}(x),\ldots,r_{M,a,J}(x)\bigr)^T.
 \tag{24}
$$

The scalar threshold is excluded from this continuous positive-energy source and remains separately prescribed. Define a real Gram matrix and source vector in each used row:

$$
 \mathsf G_{a,J}=\int_s^z\mathbf r_J(x)\mathbf r_J(x)^T\,dx,
 \qquad
 (\mathbf b_J)_m=\int_{|J|}^{b}q_{m,J}(y)\,d\sigma_J(y).
 \tag{25}
$$

For fixed $M$, (20) gives uniformly in the rows

$$
 \mathsf G_{a,J}=\mathsf G_\infty+O(a^{-1}),
 \qquad
 (\mathsf G_\infty)_{m\ell}
 =\int_s^zp_\beta(x)^{m+\ell}\,dx.
 \tag{26}
$$

Strict monotonicity in (22) makes $\mathsf G_\infty$ positive definite: a nonzero polynomial cannot vanish on the interval $p_\beta([s,z])$. Hence, for sufficiently large $a$,

$$
 \sup_{|J|\le b}\|\mathsf G_{a,J}^{-1}\|\le C_M<\infty.
 \tag{27}
$$

The constant may depend on the fixed family and target interval; it does not grow with $a$ or with the row.

For $sa<E<za$ and $|J|\le b$, set

$$
 \boxed{
 w_J(E)=\frac{\sqrt{E^2-J^2}}{a\,q_{0,J}(E)}
 \mathbf r_J(E/a)^T\mathsf G_{a,J}^{-1}\mathbf b_J.
 }
 \tag{28}
$$

Set $w=0$ elsewhere. The formula is real and well-defined by positivity of $q_0$ on the target. It uses the full signed source and its endpoint atom through the integrals in (25).

For $0\le\ell\le M$,

$$
 \begin{aligned}
 \int_{sa}^{za}q_{\ell,J}(E)w_J(E)\,d\omega_J(E)
 &=\int_s^z r_{\ell,a,J}(x)
        \mathbf r_J(x)^T\mathsf G_{a,J}^{-1}\mathbf b_J\,dx\\
 &=(\mathbf b_J)_\ell.
 \end{aligned}
 \tag{29}
$$

Therefore $\nu_w=-\sigma+w\,d\omega$ obeys

$$
 \int q_{\ell,J}\,d(\nu_w)_J=0
 \quad(0\le\ell\le M,\ |J|\le b).
 \tag{30}
$$

Summing and using (16) proves every exact cancellation in (3). The scalar-origin and spin-edge integrability checks are the same as in the full-source estimate of the weighted transport note: the scalar numerator is bounded by $CaE e^{4\pi\sqrt{aE}}$, and nonzero rows have integrable reference mass at their edge.

## Exponential box estimate

Put

$$
 A_j(x)=2\pi\left(\sqrt{x+j}+\sqrt{x-j}\right),\qquad
 \Phi(x)=A_0(x)+f_\beta(x).
 \tag{31}
$$

The full source estimates and (21) imply

$$
 \|\mathbf b_J\|
 \le\operatorname{poly}(a)
 \exp\left[a\sup_{|j|\le x\le\kappa}
                 \{A_j(x)+f_\beta(x)\}\right].
 \tag{32}
$$

The full MWK remainder has rate at most $2\pi\sqrt x\le A_j(x)$, and the scalar unit atom also lies below this bound. All target ratios and Gram inverses in (28) are uniformly bounded, while $q_0(at)$ is a positive polynomial-order multiple of $e^{af_\beta(t)}$. Thus

$$
 \frac{|w_J(at)|}{H_{a,J}(at)}
 \le\operatorname{poly}(a)
 \exp\left[
 a\sup_{|j|\le x\le\kappa}
 \{A_j(x)-A_j(t)+f_\beta(x)-f_\beta(t)\}\right].
 \tag{33}
$$

For $t>x\ge|j|$, the established entropy comparison

$$
 A_j(t)-A_j(x)\ge A_0(t)-A_0(x)
 \tag{34}
$$

reduces the exponent to $\sup_{x\le\kappa}\Phi(x)-\Phi(t)$. The function $\Phi$ is increasing on $[0,\kappa]$ and concave on $(0,\beta)$. Consequently the uniform margin is

$$
 \eta_0
 =\min\{\Phi(s),\Phi(z)\}-\Phi(\kappa)
 =4.267731000658\ldots-3.798221663069\ldots
 =0.469509337589\ldots.
 \tag{35}
$$

The already certified inequalities $\Phi(s),\Phi(z)>4.267$ and $\Phi(\kappa)<3.799$ imply $\eta_0>0.468$ without reliance on the displayed decimal approximations. In particular, (28) lies inside $|w|\le H_a/4$ eventually.

## Limitation of increasing the derivative order

The compact seed has the exact local expansion

$$
 f_{\nu,B}(E)
 =\frac{(2\pi)^\nu}{\nu!}(B-E)_+^\nu
   +O\bigl((B-E)_+^{\nu+1}\bigr).
 \tag{36}
$$

Its coefficient follows directly from the first term of the $I_\nu$ series; in particular, it is nonzero and independent of $B$. The next compact seed in (6) starts at order $\nu+1$. Hence the $(\nu+1)$st parameter derivative of $v_B$ contains

$$
 \frac{(2\pi)^\nu}{d_\nu(B)}
 \bigl(\delta_B-H\delta_B\bigr),
 \tag{37}
$$

in addition to ordinary terms. Derivatives falling on $d_\nu^{-1}$ involve fewer derivatives of the compact seed and cannot remove its delta. The $f_{\nu+1,B}$ term has only a step at this derivative order, so it cannot cancel it either.

For $\nu=32$, (37) appears at derivative $33$. The Hankel transform of the delta is an ordinary Bessel function and does not cancel the input delta. In every fixed nonzero spin row with $|J|<B_0$, $E=B_0$ lies inside $\Omega_{B_0}$, so compression does not remove this singularity. Thus these derivatives are not elements of $L^2(d\omega)$, and a family with $m$ growing linearly in $a$ cannot be obtained from this fixed-order seed. Changing the seed order with $a$ would require a separate large-order analysis and is not covered by the fixed-order estimates here.

## Relation to the polynomial transport

For the earlier degree-$N$ weighted transport, the exact derivative overlap is a projection error. In a fixed row, with $\Pi_N$ denoting Legendre projection on $[s,z]$,

$$
 \int q_{m,J}\,d(\nu_w)_J
 =\int q_{0,J}(y)
 \left[
   (\Pi_N r_{m,a,J})(y/a)-r_{m,a,J}(y/a)
 \right]d\sigma_J(y),
 \tag{38}
$$

where products at any source zero of $q_0$ are interpreted through the original non-divided identity. Only the target values of the ratio are needed to define the projected polynomial; the second term is simply $q_m(y)$.

For the limiting first ratio $p_\beta$, its right-hand square-root singularity lies at $x=\beta$. In the target coordinate $\xi=(2x-s-z)/(z-s)$, that point is $\xi_\beta=19$, while the source endpoint is $\xi_\kappa=-23$. Thus

$$
 g_\beta=\operatorname{arcosh}19=3.636892918464\ldots
 <g_\kappa=\operatorname{arcosh}23=3.828168471333\ldots.
 \tag{39}
$$

At $N=\lfloor a/10\rfloor$, the difference in these analytic-continuation exponents is

$$
 \frac{N}{a}(g_\kappa-g_\beta)
 \longrightarrow0.019127555286\ldots.
 \tag{40}
$$

Equations (39)–(40) explain why a target-only polynomial approximation of the limiting ratio does not immediately give a decaying source extrapolation error. They are not a lower bound on the actual finite-$a$ overlap (38): such a conclusion would require uniform coefficient control for the exact Bessel ratios and their moving zeros. No such transfer is asserted here. The exact Gram construction (28) avoids this unresolved extrapolation estimate and proves simultaneous cancellation of the genuine fixed derivative family directly.

It still does not bound the inverse energy on the complement of this family. Nor does (30) alone restore ordinary row masses, the scalar square-root moment, or the threshold anchor. Those constraints require additional functions in the transport space.
