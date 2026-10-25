# Second inverse in physical cutoff elimination

The second elimination coefficient is exactly the identity on the scalar row. The shifted coefficient in its definition is nonzero there, but it is multiplied on the right by a zero operator. At nonzero scaled spin, its principal frozen inverse has a genuine conjugate pair of growing poles. The combined first and second frozen inverses have the same pole rate, rather than the sum of their two rates.

The actual second inverse also has a local ordinary-measure realization: after its leading energy translation is removed, every remaining term is strictly retarded on a compact common physical region. This gives a finite-weight Volterra inverse. It does not prove the sharp frozen rate for the varying physical maps. Moreover, the forward elimination coefficients themselves contain one-sided inverse tails, so compact truncation has not been shown to produce a compact donor, let alone the required depletion of actual positive cold continuum.

The [entry](../ENTRY.md) was reread in full. The exact operator and first inverse are from [physical row elimination](approximate-cutoff-filter.md#physical-row-elimination); the actual small-spin first inverse now has the sharper [varying-map realization](varying-cutoff-inverse.md). The actual positive and negative response requirements are those of [signed annulus redistribution](actual-signed-annulus-repair.md) and [local redistribution necessity](local-redistribution-necessity.md). The calculations below retain the row shift and distinguish the physical operator from two explicitly defined frozen models. These deductions await separate review.

## Scalar row and exact coefficient algebra

Write the two cutoff operators as

$$
\mathscr P_c=S^2+B_cS+C_c,\qquad
C_c=T_{-J/c},\qquad
Sf(E,J)=f(E,J+1),
\tag{SCE-1}
$$

where $B_c$ is the energy operator of the cited physical construction. Coefficient multiplication means composition of energy operators on the same row, and $S A=\sigma(A)S$ shifts the row parameter in a coefficient. Choose the first inverse with zero causal boundary data, and put

$$
\begin{aligned}
d&=B_s-B_t,&e&=C_s-C_t,&u&=d^{-1}e,\\
v&=B_t-\sigma(u),&w&=C_t-vu.
\end{aligned}
\qquad
\mathscr P_t=(S+v)(S+u)+w.
\tag{SCE-2}
$$

At $J=0$, both translations $C_s,C_t$ are the identity. Therefore

$$
\boxed{e_0=0,\qquad u_0=0,\qquad w_0=1.}
\tag{SCE-3}
$$

This is an exact physical identity. Although $(\sigma u)_0=u_1$ generally does not vanish, the term $(B_{t,0}-u_1)u_0$ is zero. Energy composition does not change the row, so it cannot turn $u_0$ into $u_1$ inside that product. Adding a homogeneous solution to the first inverse would change the boundary convention; no such addition is used here.

## Frozen symbol with its convention stated

Use forward energy displacement $T$ for ordinary adjoint kernels, with Laplace transform $\int e^{-zT}\,d\mu(T)$. First freeze only the energy dependence at a physical point $E_0$, retaining the integer row and the finite-charge terms. If

$$
a_c(J)=\frac{2J+1}{4c},\qquad
R'_c=\sqrt{c^2-cE_0+(J+1)^2/4},
\tag{SCE-4}
$$

the exact convolution symbol of this specified freeze is

$$
\begin{aligned}
b_{c,J}^{\rm flat}(z)
&=-2e^{a_c(J)z}
\int\exp\!\left[\frac zc(2R'_cr+r^2)\right]
 d\mathcal C_{1/2}(r),\\
c_{c,J}(z)&=e^{Jz/c},\qquad
d_J=b_{s,J}^{\rm flat}-b_{t,J}^{\rm flat},\qquad
 e_J=c_{s,J}-c_{t,J},\\
(w_J^{\rm flat})^{-1}
&=\frac{d_Jd_{J+1}}
{c_{t,J}d_Jd_{J+1}-b_{t,J}^{\rm flat}e_Jd_{J+1}
+e_{J+1}e_J}.
\end{aligned}
\tag{SCE-5}
$$

The radial cosine measure $d\mathcal C_{1/2}$ is the exact signed measure in the preceding note. The last formula retains the row shift. It also gives $(w_0^{\rm flat})^{-1}=1$ after cancellation. Formula (SCE-5) defines a convolution model, not the varying physical operator; its global pole rate is not evaluated here.

For the principal macroscopic freeze, set $s=\sigma a$, $t=\tau a$, $E=ax$, $J=aj$, and assume

$$
\sigma>\tau>x>|j|,\qquad
\alpha_c=\frac{j}{2c},\qquad
\ell_c^2=1-\frac xc+\alpha_c^2,\qquad
\Lambda=2\pi.
\tag{SCE-6}
$$

Here $c$ in $\alpha_c,\ell_c$ means the scaled cutoff $\sigma$ or $\tau$. In this model the shift $j\mapsto j+1/a$ is also frozen. Put

$$
\begin{aligned}
\kappa_c(z)&=\sqrt{\ell_c^2z^2-\Lambda^2},\qquad
b_c(z)=-2e^{\alpha_cz}\cosh\kappa_c(z),\qquad
c_c(z)=e^{2\alpha_cz},\\
d&=b_s-b_t,\quad e=c_s-c_t,\quad
\mathscr D=c_t d^2-b_ted+e^2.
\end{aligned}
\tag{SCE-7}
$$

The cosh expression is entire and independent of the square-root sign. The principal frozen coefficients commute, so

$$
\boxed{
\frac1w=\frac{d^2}{\mathscr D},\qquad
\frac1{dw}=\frac d{\mathscr D},\qquad
\mathscr D=
\prod_{\epsilon,\eta=\pm1}
\left(e^{\alpha_sz+\epsilon\kappa_s}
-e^{\alpha_tz+\eta\kappa_t}\right).}
\tag{SCE-8}
$$

The product is the resultant of the two monic row quadratics. In particular, the first inverse's poles cancel in the combined expression $1/(dw)$ unless they are also zeros of the resultant. At $j=0$ one has $c_s=c_t=1$ and $\mathscr D=d^2$ identically, recovering (SCE-3), while $1/(dw)=1/d$ retains the first inverse.

## Growing poles of the principal freeze

Write $A=\alpha_s-\alpha_t$ and $\Delta=1/\tau-1/\sigma>0$. Physical interior geometry gives

$$
\ell_s-\ell_t>|A|,
\qquad
\bigl(\ell_s^2-\ell_t^2-A^2\bigr)^2
-4A^2\ell_t^2
=\Delta^2(x^2-j^2)>0.
\tag{SCE-9}
$$

The first assertion follows from the second and
$\ell_s^2+\ell_t^2-A^2>0$. It is also the strict nesting of the two frozen endpoint intervals.

Equality of a pair of roots in (SCE-8) is equivalent to
$Az+\epsilon\kappa_s-\eta\kappa_t=ik\Lambda$ for an integer $k$. For $k\ne0$, eliminating the square roots gives the quartic

$$
\boxed{
\left[
(\ell_s^2-\ell_t^2-A^2)z^2
+2ik\Lambda Az+k^2\Lambda^2
\right]^2
=4(-Az+ik\Lambda)^2(\ell_t^2z^2-\Lambda^2).}
\tag{SCE-10}
$$

All sign choices occur in the product, so the squaring introduces no extra nonzero roots. The leading coefficient after bringing the two sides together is $\Delta^2(x^2-j^2)>0$.

Here is a real-variable count of its roots. On the imaginary axis $z=iy$, put

$$
\omega_c(y)=\sqrt{\ell_c^2y^2+\Lambda^2},\qquad
F_+(y)=\omega_s(y)+\omega_t(y)+Ay,\quad
F_-(y)=\omega_s(y)-\omega_t(y)+Ay.
\tag{SCE-11}
$$

The sum $F_+$ is strictly convex, tends to infinity at both ends, and has minimum in $(\Lambda,2\Lambda]$. The lower bound follows from
$\omega_s+Ay\ge\Lambda\sqrt{1-A^2/\ell_s^2}>0$ and $\omega_t\ge\Lambda$; its value at zero is $2\Lambda$. Thus $F_+=k\Lambda$ has two real roots for every $k\ge2$, counting the double zero when $k=2,A=0$, and no real root when $k=1$.

For the difference, let $D(y)=\omega_s(y)-\omega_t(y)$. For $y>0$,

$$
\frac{D(y)}y
=\frac{(\ell_s^2-\ell_t^2)y}{\omega_s(y)+\omega_t(y)}
\quad\text{increases strictly from }0\text{ to }\ell_s-\ell_t.
\tag{SCE-12}
$$

Hence at any positive level $F_-(y)=k\Lambda$ with $y>0$, its derivative is strictly positive: $D'(y)+A>D(y)/y+A=k\Lambda/y$. The same argument with $-y$ gives exactly one solution on the negative half-line. Consequently $F_-=k\Lambda$ has exactly two real roots for every $k\ge1$. There are no missing solutions from the other sign choices: $\omega_s-\omega_t>(\ell_s-\ell_t)|y|-\Lambda$ gives $F_-(y)>-\Lambda$, so the reflected negative-level equations cannot occur for positive integer $k$.

For $k\ge2$ these four roots exhaust the quartic, so all roots are imaginary. For $k=1$ there are exactly two imaginary roots and one pair off the imaginary axis. The $k=-1$ equation supplies its conjugate. The $k=0$ equation has only imaginary roots, since it reduces to
$z^2[\Delta^2(x^2-j^2)z^2+4A^2\Lambda^2]=0$.
Thus the only right-half-plane zeros of the resultant are a conjugate pair

$$
z_\pm=p_w\pm iq_w,\qquad p_w>0,
\tag{SCE-13}
$$

with multiplicity understood at $j=0$. When $j\ne0$, these zeros cannot cancel the numerator in (SCE-8): $d=0$ and $\mathscr D=0$ would imply $e=0$, whereas $e^{2Az}=1$ is impossible at $\operatorname{Re}z>0$ for real $A\ne0$.

At $j=0$ the right-half-plane zeros cancel completely in $1/w$. Their limiting real part is nevertheless the first inverse's rate

$$
p_*^2=
\frac{3(4\pi)^2}
{v_s^2+v_t^2+
\sqrt{(v_s^2+v_t^2)^2+3(v_s^2-v_t^2)^2}},
\qquad v_c=2\sqrt{1-x/c}.
\tag{SCE-14}
$$

For small nonzero $j$, analytic perturbation of (SCE-10) gives
$p_w=p_*+O(j^2)$ and $q_w=O(j)$. More explicitly, let $d_0$ denote the scalar symbol, $a_1=1/(2\sigma)-1/(2\tau)$, and $\theta_t=\sqrt{\Lambda^2-(1-x/\tau)p_*^2}$. Expanding the resultant at $p_*$ gives the two first displacements
$z_\pm-p_*=\pm2i p_*a_1\sin\theta_t\,j/d_0'(p_*)+O(j^2)$.
At those roots $d=O(j)$, while the resultant derivative has a nonzero term of order $j$. The two residues of $1/w$ are therefore $O(j)$ and nonzero. Thus its growth rate is discontinuous at exactly $j=0$ even though its coefficients converge there. On every fixed compact $x$ interval below $\tau$, sufficiently small $|j|$ retains the strict inequality $p_w<\Lambda/\ell_s$ from the scalar first-inverse theorem. This local assertion is not extended to all allowed macroscopic spins.

## The pole rate is a measure rate

The principal frozen inverse is an ordinary locally finite signed measure, up to a fixed energy translation. One way to obtain it first is the retarded factorization in the next section, applied to constant maps. A large positive weight makes its measure Neumann series convergent.

For the sharp rate, replace $\kappa_c(z)$ by $\ell_cz$ in (SCE-7)--(SCE-8). Put $a_c^\pm=\alpha_c\pm\ell_c$. The strict nesting
$a_s^+>a_t^+>a_t^->a_s^-$ factors the massless resultant into an exponential times four factors $1-e^{-\delta_i z}$ with fixed $\delta_i>0$. The massless inverse $d_{\rm free}^2/\mathscr D_{\rm free}$ is therefore a finite signed sum of translates of a four-parameter nonnegative atom train. Its variation through time $T$ is polynomial in $T$; its earliest translation is $j/\tau$.

On each fixed positive vertical line, the massive inverse minus this massless inverse is $O(1/|z|)$ at large frequency, because
$\kappa_c(z)=\ell_cz-\Lambda^2/(2\ell_cz)+O(|z|^{-3})$
and the four massless factors are uniformly bounded away from zero. Translate the finite earliest support $T_0=j/\tau$ to zero before using the half-plane argument, and subtract the corresponding delayed pole kernels. The remainder is analytic in the right half-plane, with the stated decay on every positive vertical line and the shifted causal growth bound to its right. Fourier Plancherel gives a locally integrable remainder whose variation is at most $C_\epsilon e^{\epsilon T}$ for every $\epsilon>0$, as in the first frozen inverse proof. Uniqueness against the large-weight causal inverse identifies the resulting measure. This translation avoids asserting a bounded whole-half-plane symbol for a measure with a finite advance when $j<0$.

For fixed $j\ne0$ its growing part is
$2\operatorname{Re}(r_+e^{z_+T})\,dT$, with $r_+\ne0$. Integrating the absolute value over successive intervals of fixed length bounds its variation above and below by constant multiples of $e^{p_wT}$ for large $T$. Hence

$$
\lim_{T\to\infty}T^{-1}\log|G_w|([T_0,T])=p_w.
\tag{SCE-15}
$$

The same argument applies to the combined inverse $d/\mathscr D$: its right-half-plane poles are genuine and have the same rate. It does not pay $p_*+p_w$. At $j=0$, the second inverse is $\delta_0$ and the combined inverse is the first scalar inverse. These are statements about the specified principal frozen convolution models, not a norm-small perturbation argument for shifted physical atoms.

## Actual finite-measure realization

Assume the first physical causal inverse $d^*$ from the preceding construction, with a finite weighted measure bound on a compact common region separated from the physical edge and from $E=t$. The new varying-map theorem supplies this premise on its specified cold small-spin region; the coarse large-weight construction also applies on fixed compact regions where its uniform endpoint bounds hold. Its leading inverse map is the negative pushforward by $L_s^{-1}$. The energy maps obey the exact identities

$$
L_c^{-1}(E,J)=E+\frac{J}{2c}+\frac{R_c(E,J)}c,
\qquad
L_c^{-1}(E,J)-\frac Jc=U_c(E,J-1).
\tag{SCE-16}
$$

Thus the earliest possible map of $u_J^*=e_J^*(d_J^*)^{-1}$ is

$$
A_J(E)=L_s^{-1}(E,J)-\max(J/s,J/t).
\tag{SCE-17}
$$

At $J=0$ the two terms cancel and $u_0=0$; (SCE-17) is merely a support bound there. The adjoint second coefficient is

$$
w_J^*=C_{t,J}^*-u_J^*B_{t,J}^*+u_J^*u_{J+1}^*.
\tag{SCE-18}
$$

Its first term is a unit pushforward by $E\mapsto E-J/t$. Every point in the second term is strictly later. For $J\ge0$, use $L_s^{-1}(L_t(E,J),J)>E$. For $J\le0$, use (SCE-16) and $U_s>U_t$ on row $J-1$, together with
$U_t(L_t(E,J),J-1)=E-J/t$.
The compact physical separation makes these comparisons valid on all intermediate rows for large $a$.

The earliest third map is $A_J(A_{J+1}(E))$. Its strict ordering can be checked uniformly from the frozen endpoints: relative to the first map, the limiting delays of the second and third terms are respectively

$$
\ell_s-\ell_t-|\alpha_s-\alpha_t|>0,
\qquad 2(\ell_s-|\alpha_s-\alpha_t|)>0.
\tag{SCE-19}
$$

On a compact common region these have positive minima. The exact finite compositions of endpoint maps differ from their frozen values by $O(a^{-1})$, so their support delays retain a fixed positive lower bound for large charge. This is a statement about supports, not small total-variation distance between nearby shifted atoms.

Factor the leading translation from (SCE-18). The remainder is strictly retarded, with an ordinary locally finite measure kernel inherited from the first inverse. A sufficiently large exponential weight makes its Neumann series converge. Equivalently, on a fixed finite energy interval with zero incoming data, the positive delay makes only finitely many iterates contribute. This proves a local ordinary-measure inverse for the actual $w^*$ and a finite exponential growth bound. No sharp value for that bound, uniform endpoint continuation, or global ordinary inverse without causal boundary data is asserted.

## A finite-range auxiliary system

The nonlocal second coefficient can be represented before elimination by two auxiliary potentials. Set $r=uf$ and $q=(\sigma u)r$. With the same causal boundary convention, $wf=g$ is equivalent to

$$
dr-ef=0,\qquad
(\sigma d)q-(\sigma e)r=0,\qquad
C_tf-B_tr+q=g.
\tag{SCE-20}
$$

Every displayed coefficient is an original finite-range energy operator; neither inverse appears in this block system. Multiplication of all three potentials by the same cutoff $\chi(E)$ gives exactly the three residuals

$$
\begin{aligned}
d(\chi r)-e(\chi f)&=[d,\chi]r-[e,\chi]f,\\
(\sigma d)(\chi q)-(\sigma e)(\chi r)
&=[\sigma d,\chi]q-[\sigma e,\chi]r,\\
C_t(\chi f)-B_t(\chi r)+\chi q
&=\chi g+[C_t,\chi]f-[B_t,\chi]r.
\end{aligned}
\tag{SCE-21}
$$

On a fixed common physical region, the original shifts and radial cosine maps have bounded energy range independent of charge. Thus all three commutator defects are confined to a bounded-width neighborhood of the cutoff transition. The same support statement holds for the adjoint block system acting on ordinary measures.

This is a vector boundary identity. The first two boundary defects are generally nonzero. Eliminating them recreates the inverse tails, so they cannot be discarded while interpreting the third line as a scalar compact donor. A useful construction would need a physical response and channel identity for the entire auxiliary block, together with a reserve estimate for every component that contributes to the physical density. No such reduction or sign estimate is supplied here.

## Donor placement remains a separate problem

The strict delays point toward larger physical energy, so on a compact cold region they do not geometrically force immediate motion past every possible cold donor. This is only a support statement. The new frozen growing density oscillates for $j\ne0$, and neither it nor the variable coefficient inverse is positivity preserving.

More decisively, a bounded row order does not mean bounded energy propagation. The coefficients $u$ and $w^{-1}$ contain one-sided inverse tails. A common left multiple assembled from them consequently need not have the finite radial range of the original $K^{98}$. Multiplying its potential by a compact cutoff can leave responses along the whole later tail, rather than only in a fixed-width donor slab. No cancellation or exact truncation of those tails is proved here.

It follows that the present elimination does not yet place a compact donor inside a prescribed interval of actual positive cold continuum, does not establish its depletion sign or reserve, and does not price its complete modular inverse. The input to a successful block construction must also incorporate the signed cold depletion required by local redistribution necessity; prescribing only the positive deficit and relegating every subtraction to a warmer band does not meet those constraints. These requirements persist even in a region where the frozen pole rate is below the original Klein--Gordon rate. The established progress is the second coefficient's exact scalar degeneration, its full principal frozen pole and measure calculation, a physical local finite-measure realization, and the finite-range auxiliary boundary identity with its unresolved physical coupling retained.
