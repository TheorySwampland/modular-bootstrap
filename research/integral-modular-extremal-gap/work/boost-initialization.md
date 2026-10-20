# Finite initialization for boost transfer

The raw boost correction can supply the required moment reserve starting at the desired proportional gap, with only a logarithmic extra charge. Its eventual threshold need not be far above that gap. The unresolved issue is the complete response of the finite initialization. This note gives its exact normalized error budget and a shaped-to-short-cell transition that does not freeze a distant continuous anchor. It also moves the universal actual-input row reserve from the earlier band ending at $9a$ to one ending arbitrarily close to $4a/3$.

The [entry](../ENTRY.md) was reread in full. These results refine [boost tail reserve](boost-tail-reserve.md) using the weighted polynomial estimate in [quantitative lower bound](quantitative-lower.md), and the thermal comparison underlying [input reserve](input-reserve.md). They do not prove asymptotic integrality transfer.

## A logarithmic charge margin

Fix $\kappa,K>0$ and a finite $T_0$. Let $a\to\infty$, $0\le T\le T_0$, and let $\sigma$ be an even nonnegative boost probability density supported in $[-T,T]$. Put

$$
A=ae^{2T}+D\log a,
\qquad
b=\kappa a,
\qquad
Q_A(E)=A+E+1,
$$

$$
S_j(E)=\sqrt{E+j}+\sqrt{E-j},
\qquad
w_{A,j}(E)=e^{2\pi\sqrt A S_j(E)}.
$$

Here $D$ is a sufficiently large fixed constant depending on $\kappa,T_0$; the eventual threshold on $a$ may additionally depend on $K$. When $T=o(1)$, the total charge change $A-a$ is $o(a)$.

Let $\mathcal R=M_A-L_\sigma M_a$ be the explicitly modular polar correction from the preceding note, and let $R_J$ denote its continuous density relative to $d\omega_J=dE/\sqrt{E^2-J^2}$. Define

$$
H_{A,J}(E)=Q_A(E)^{-10}w_{A,|J|}(E).
\tag{1}
$$

**Theorem 1.** For sufficiently large $a$, there is a fixed $\epsilon_K>0$ such that the following is true on every cell $[L,V]$ with $L\ge b$, $|J|\le L$, $V-L\in[1/2,1]$. Add any positive measure to $\mathcal R$ and any signed continuous error $r_Jd\omega_J$ satisfying

$$
|r_J(E)|\le\epsilon_K H_{A,J}(E),\qquad E\ge b.
\tag{2}
$$

Every nonnegative polynomial of degree $k\le K(a+L)$ in $\xi=\sqrt{E-|J|}$ then has a positive moment, with variation reserve tending uniformly to infinity. The right half of each cell has positive continuous density with mass tending uniformly to infinity, so a positive integer-mass endpoint can be selected whenever the added positive measure is absolutely continuous.

**Proof.** The exact cosh-difference lower bound in the linked quantitative note gives, with absolute constants,

$$
2W_A(\sqrt{E+j})W_A(\sqrt{E-j})
\ge c(E^2-j^2)Q_A(E)^{-4}w_{A,j}(E).
\tag{3}
$$

The boosted old leading term is at most $2e^{2\pi e^T\sqrt a S_j(E)}$. Set

$$
\delta=2\pi(\sqrt A-e^T\sqrt a)
=\frac{2\pi D\log a}{\sqrt A+e^T\sqrt a}
\ge\frac{\pi D\log a}{\sqrt A}.
\tag{4}
$$

The accepted vacuum remainder estimate and preservation of the rapidity reference measure under the boost show that the two remainders together are at most

$$
C Q_A(E)^2e^{-c\sqrt{AE}}w_{A,j}(E).
\tag{5}
$$

Indeed their unnormalized bound is $C_{T_0}AEe^{2\pi\sqrt{AE}}$, whereas $S_j(E)\ge\sqrt{2E}$. All constants in this step are uniform in the stated parameter range.

Write $X=[\sqrt{L-j},\sqrt{V-j}]$, $d=|X|$, and $Q=A+L+2$. One has $d\ge1/[4\sqrt{L+1}]$. In the ordinary $\xi$ coordinate, (3)–(5) imply

$$
\frac{d\mathcal R_J^\xi}{d\xi}
\ge c\sqrt L\,Q^{-4}\xi^2 w(\xi)
-CL^{-1/2}\left[e^{-\delta\sqrt{2L}}
+Q^2e^{-c\sqrt{AL}}\right]w(\xi),
\tag{6}
$$

where $w(\xi)=w_{A,j}(j+\xi^2)$ is increasing. If $P\ge0$ on $X$ and $\deg P\le k$, weighted covariance and the source's polynomial estimate give

$$
\int_X\xi^2wP\,d\xi
\ge\frac{cd^2}{(k+1)^6}\int_XwP\,d\xi.
\tag{7}
$$

Thus the positive coefficient after integration is at least

$$
c_K L^{-1/2}Q^{-10}\int_XwP\,d\xi,
\qquad c_K>0.
\tag{8}
$$

The remainder term in (6) is exponentially smaller, uniformly over $L\ge\kappa a$. The boosted leading term is smaller than any prescribed fraction of (8) provided

$$
\delta\sqrt{2L}\ge10\log(A+L+2)+C_K.
\tag{9}
$$

For $D\log a\ge10/(\sqrt2\pi)$, the difference between the left side and $10\log(A+L+2)$ is increasing in $L$: use $(A+L+2)/\sqrt L\ge2\sqrt A$ and (4). At $L=\kappa a$, (9) follows by choosing $D$ sufficiently large, since $A/a$ remains bounded and the left side is a fixed positive multiple of $D\log a$. The fixed error (2) fits into another fraction of (8) after choosing $\epsilon_K$ sufficiently small.

The variation inequality $\operatorname{Var}_X P\le C(k+1)^4d^{-1}\int_XP$ and $w\ge e^{2\pi\sqrt{2AL}}$ yield

$$
\int_XP\,d\mu_J^\xi
\ge
\frac{c_K e^{2\pi\sqrt{2AL}}}
{(L+1)(A+L+2)^{14}}\operatorname{Var}_X P.
\tag{10}
$$

Its coefficient tends uniformly to infinity. Equation (8) proves strict positivity also for constant nonzero polynomials. On $E\in[L+1/2,L+1]$, the extra factor $\xi^2\ge1/2$ makes (6) positive pointwise with diverging integrated mass. This proves the endpoint statement. $\square$

Keeping the full increasing weight inside (7) is essential for this logarithmic charge result. Freezing it at the left endpoint and using $S_j(V)-S_j(L)\le2$ would introduce a factor $e^{O(\sqrt a)}$ and would not prove (9) with a logarithmic margin.

## Exact finite-response budget

The relevant norm for an initialized exterior error is

$$
\|r\|_{A,b}
=\sup_{E\ge b,\,E>|J|}
Q_A(E)^{10}e^{-2\pi\sqrt A S_{|J|}(E)}|r_J(E)|.
\tag{11}
$$

Theorem 1 gives a fixed allowed budget $\|r\|_{A,b}\le\epsilon_K$. If a fixed repair is only known to satisfy $|r_J(E)|\le D_0\sqrt E$, a sufficient budget is

$$
D_0\le
\epsilon_K(A+b+1)^{-10}b^{-1/2}e^{2\pi\sqrt{2Ab}}.
\tag{12}
$$

For large $a$, the function $(A+E+1)^{10}\sqrt E e^{-2\pi\sqrt{2AE}}$ decreases on $E\ge b$, which proves (12). This displays the actual permitted coefficient: exponentially large in $a$, with an explicit exponent. A logarithmic charge advantage does not turn every finite repair into a polynomial-cost perturbation.

The generic complete rectangular estimate gives $D_0\le C_B\|\nu\|_{\rm TV}$, with $C_B\le e^{CB}$. On its own this does not close initialization at a proportional cutoff. A larger finite repair can still enlarge its exterior coefficient faster than the available reserve. The improved shaped response discussed next changes that comparison, but does not remove the need to use cancellation in the chosen residual.

## Shaped initialization does not freeze a distant anchor

Consider the shaped band

$$
\Omega_B=\{(E,J):S_{|J|}(E)\le2\sqrt B\},
\qquad
\tau_J=B+\frac{J^2}{4B},\quad |J|\le2B.
\tag{13}
$$

Suppose an exact finite initialization replaces the spectrum inside $\Omega_B$ by a finite positive integral measure $Q$, supported in $E\ge b$, where $B\ge b$. Suppose also that its complete exterior response obeys (11) with a sufficiently small fixed budget. The unprocessed exterior still contains the positive boosted input, the reference $\mathcal R$, and this controlled signed error.

Start row fronts at $\tau_J$ for $|J|\le2B$ and at $|J|$ for the remaining rows. All fronts are at least $B$, and all prescribed integer atoms have energy at most $2B$. In the least-front recursion, if the current least front is $L$, take a protecting rectangular cutoff

$$
C_L=\max\{2B,L+2\}\le2L+2.
\tag{14}
$$

This protects every prescribed initial atom and every subsequently processed cell. The accepted complete short-cell estimate still costs only $\exp[O(a+L)]$, so choosing the degree coefficient $K$ sufficiently large supplies the usual summable tail repair budget. Theorem 1 supplies all moment and endpoint conditions from the first tail cell. The actual boosted input has fixed-charge cell masses at most $\operatorname{poly}(L)e^{O_a(\sqrt L)}$, by the canonical thermal cap, so the source's thermal convergence argument applies.

In particular, a continuous normalization anchor supported as far as $2MB$, with fixed $M$, does **not** require a protecting cutoff of size $MB$. Its direct density belongs to the controlled unprocessed exterior; only the prescribed integer atoms are frozen. This distinction avoids a spurious large-cutoff cycle. The complete exterior estimate must include that direct anchor density.

This is a conditional startup criterion: the missing statement is the existence of $Q$ with the complete normalized response budget, not a separate obstruction in the short-cell tail.

## What a directional column bound pays for

The [directional propagation argument](shaped-propagation.md) gives the exponential action $q\sqrt B\,\operatorname{Re}\sqrt{\tau_J-E}$ for every fixed $q>4\pi$. Suppose a complete shaped repair column, including its normalized direct anchor, satisfies the corresponding exterior bound

$$
|K^{\rm nr}_{B,J}(E;E',J')|
\le\operatorname{poly}(B,E)
\exp\!\left[q\sqrt B\sqrt{\tau_{J'}-E'}+o(B)\right].
\tag{15}
$$

On the exterior of $\Omega_B$, the reference action is at least $4\pi\sqrt{AB}$. Consequently a sufficient absolute-value initialization budget has the form

$$
\sum_{J'}\int_{\Omega_{B,J'}}
e^{q\sqrt B\sqrt{\tau_{J'}-E'}}\,d|\nu_{J'}|(E')
\le\operatorname{poly}(a,B)^{-1}
e^{4\pi\sqrt{AB}-o(B)}.
\tag{16}
$$

For $B$ proportional to $a$, output polynomial factors in (15) can be absorbed by the displayed polynomial and a sublinear loss in the action. Equation (16) states a sufficient test. The [complete shaped-column theorem](shaped-inverse.md) now supplies (15), including its direct anchor; (16) still does not follow merely from finite support.

Even (15) does not make naive absolute-value clearing of a vacuum reference small. Already in the scalar row, the leading input action plus the directional cost has maximum

$$
\max_{0\le E'\le B}
\left[4\pi\sqrt{AE'}+q\sqrt B\sqrt{B-E'}\right]
=4\pi\sqrt{AB+\left(\frac q{4\pi}\right)^2B^2},
\tag{17}
$$

strictly larger than $4\pi\sqrt{AB}$. At $B\asymp a$, their difference is linear in $a$; a logarithmic charge margin does not absorb it. The maximizing energy is $AB/[A+(q/4\pi)^2B]$, inside the scalar band. This diagnoses a limitation of the absolute-value test. It does not exclude cancellations in the complete response, or inverse-aware quadrature of an actual input.

## A narrower actual-input row reserve

The actual input does provide a universal finite block closer to the self-dual scale than the earlier $[a,9a]$ construction. Fix $0<\eta\le1/10$ and set

$$
e_0=\frac43+\frac\eta2,
\qquad y=e_0^{-1/2},
\qquad H=2\pi\sqrt{e_0},
\qquad \rho=\frac\eta{64},
\qquad N=\lfloor10^{-8}\eta^2a\rfloor.
$$

Let the input have shifted gap at least $\kappa a$ for fixed $\kappa>0$. For each integer $|J|\le\eta a/64$, form the actual row functional

$$
L_J(P)=\int_{a(e_0-\eta/4)\le E\le a(e_0+\eta/4)}
e^{-2\pi yE}P\!\left(\frac{E/a-e_0}{\rho}\right)d\mu_J(E).
\tag{18}
$$

**Proposition 2.** For sufficiently large $a$, every centered moment perturbation $m$ satisfying

$$
|m(s^p)|\le e^{(H-\eta^2/100)a},\qquad 0\le p\le N,
\tag{19}
$$

leaves $L_J+m$ representable by a positive measure on the same band. The representation can retain Gaussian anchors in $|E/a-e_0|\le\rho$ with thermal weights at least

$$
c\eta w_i e^{(H-\eta^2/1000)a},
\tag{20}
$$

where $w_i$ are the $(N+1)$-point Gauss–Legendre weights and $c>0$ is absolute. The upper cutoff is $(4/3+3\eta/4)a$.

**Proof outline with the rate estimates.** The full angular projection needed to extract one spin row has $|x|\le1/2$. At real temperature $y$, the crossed height is $y/(x^2+y^2)$. The canonical cap from the input-reserve note therefore bounds the nonvacuum comparison error by the exponential rate

$$
2\pi f(y),\qquad f(y)=y+\frac1{4y}.
$$

The leading reference saddle rate is $2\pi/y=H$. Their difference is

$$
H-2\pi f(y)=\frac{3\pi\eta}{4\sqrt{e_0}}>\eta.
\tag{21}
$$

On $|z-y|\le r=\eta/10^5$, the inverse of the minimum crossed real temperature is at most $f(y)+10r$. The nonzero periodization translates have real inverse temperature at most $1+4r<f(y)+10r$. After multiplication by the centering factor $e^{2\pi ae_0(z-y)}$, the full-row comparison is consequently at most $C_\kappa e^{(H-\eta)a}$. The rate added to $2\pi f(y)$ is at most $2\pi(10+e_0)r$, which fits strictly within (21).

For the two truncation endpoints $u=e_0\pm\eta/4$, the canonical cap evaluated at $u^{-1/2}<1$ gives the Chernoff deficit

$$
H-2\pi(2\sqrt u-yu)
=2\pi y(\sqrt u-\sqrt{e_0})^2\ge\frac{\eta^2}{25}.
\tag{22}
$$

Complex centering changes this by at most $2\pi r\eta/4$. The truncated comparison therefore has magnitude at most $C_\kappa e^{(H-\eta^2/30)a}$ on that complex circle. Cauchy's estimate for the centered moments adds

$$
\frac{p!}{(2\pi a\rho r)^p}\le1,
\qquad p\le N,
\tag{23}
$$

because $N/(2\pi a\rho r)<1/90$. These estimates hold for the reference as well as the actual input.

On the core $|e-e_0|,|J|/a\le\rho$, the reference thermal density is at least

$$
\frac c a e^{(H-\eta^2/1000)a}.
\tag{24}
$$

The exponent follows by Taylor expansion of $2\pi(\sqrt{e+j}+\sqrt{e-j}-ye)$ at $(e_0,0)$; its gradient vanishes and the Hessian norm is less than $3$ on the stated core. The elementary cosh-difference prefactor supplies $c/a$. Carve a fixed fraction of (24), replace it by Gaussian quadrature, and correct the centered moments using the Legendre inverse. Its cost is at most $3^N(N+1)^2$, negligible compared with both gaps $\eta^2(1/30-1/1000)a$ and $\eta^2(1/100-1/1000)a$. This proves (19)–(20). $\square$

As in the earlier reserve theorem, positive Gaussian anchors imply an ordinary polynomial variation reserve on any longer row interval containing this core: Chebyshev extrapolation costs $(C/\eta)^N$, while the available physical mass is exponentially large in $a$. The result supplies no minimum pointwise input density or level separation.

**Narrow-boost corollary.** Proposition 2 also holds for $L_\sigma\mu$, with the same band and rates, after reducing the absolute anchor constant, whenever $T\le e^{-a}$ and $a$ is sufficiently large. This gives a positive absolutely continuous input with the same usable finite moment block and guaranteed shifted gap at least $e^{-2T}\kappa a=\kappa a-o(1)$.

To see this, first compare the unrestricted centered generating functions on the same circle. Since $|E_t-E|\le3TE$ and $E_t\ge e^{-2T}E$,

$$
|e^{-2\pi zE_t}-e^{-2\pi zE}|
\le CTE\,e^{-2\pi(\operatorname{Re}z)e^{-2T}E}.
$$

The canonical cap, with a temperature loss $1/a$ to absorb $E$, bounds the total integral and the centering factor by $C_\kappa aT e^{(H+1/10)a}$. Thus the boost changes the centered generating function by at most $C_\kappa a e^{(H-9/10)a}$. This is negligible compared with the margin in (22). For truncation, use

$$
P_{L_\sigma\mu}(it)\le P_\mu(ite^{-2T})
\le C_\kappa'\exp\!\left(\frac{2\pi ae^{2T}}t\right)
$$

at the fixed optimizing temperatures in (22). The change of its exponent is $O(aT)$, so the same finite-band deficit, Cauchy estimate, and anchor correction remain valid. This argument controls the band endpoints without assuming that the original measure has no atom there.

The factor $4/3$ has a specific origin in this argument. The full-angular comparison has positive rate separation exactly when $y<\sqrt3/2$, and its scalar thermal saddle is at $E=a/y^2$. Joint energy-spin moments can use a smaller local angular neighborhood and approach the scale $a$, but that does not supply the individual-row constraints needed to cancel the repair kernel's discrete spin dependence. Proposition 2 also controls only $O(\eta a)$ central spin rows and a degree $O(\eta^2a)$; it is not a complete finite initialization.

## Remaining step

There are now two concrete startup inputs: a polar moment reserve on every short cell above the desired gap at logarithmic charge cost, and actual-input moment interiors on a finite block ending near $4a/3$. The shaped transition (13)–(14) prevents the distant continuous anchor from enlarging the protecting cutoff. What is still missing is a choice of positive integral finite replacement whose **complete** modular response fits (11), using the actual input's moment freedom and cancellation instead of the insufficient absolute-value estimate (17). The high-gap integrality transfer is not established.
