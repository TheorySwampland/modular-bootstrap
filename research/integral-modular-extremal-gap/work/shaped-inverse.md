# Shaped inverse with a movable remote anchor

The accepted paper's unspecified finite coercivity constants suffice for a directional initialization estimate with every prescribed coefficient $q>4\pi$. The key is to choose a sufficiently distant, but fixed, observation interval and to normalize the threshold anchor on the same full observation set. Its complete exterior density is controlled by a positive quadratic form, including its direct seed density. No explicit upper bound on the coercivity constant is needed.

Together with the upstream finite initialization certificate at $\kappa=0.142351$ and the [tail-transfer theorem](quantitative-lower.md), this yields

$$
 \forall\kappa\in(0,0.142351]\quad
 \exists a_0(\kappa)<\infty\quad
 \forall a\ge a_0(\kappa)\quad
 \exists Z\in\mathcal U_{12a+1}:
 \widehat E_1(Z)=\kappa a.
 \tag{1}
$$

The conclusion accepts the v2 paper as authorized by [the input hierarchy](../input/README.md); the new analytic bridge below has not received an independent review. The numerical lower slope is consequently

$$
 \gamma_{\mathbb Z}\ge\frac{1.142351}{12}
 =0.095195916666\ldots.
 \tag{2}
$$

This remains a one-sided bound, far from determining the sharp constant. The construction uses a new fixed remote-anchor cutoff $M$, rather than asserting new estimates for the upstream anchor at $M=10^{16}$.

## Accepted input

The [entry](../ENTRY.md) was read in full. Use the accepted paper's kernel $R$, positive operator $P_W=I+R_W$, reference measure $d\omega_j=de/\sqrt{e^2-j^2}$, threshold functional $t$, and exact finite-seed completion. The needed results are in [Section 3](../input/paper/sections/03-local-repair.tex) and [Appendix B](../input/paper/appendices/B-inversion-repair.tex):

$$
 P_W\ge0,\qquad
 \|P_W\|\le C W^3,\qquad
 P_W\ge e^{-C W}I\quad(W\ge2).
 \tag{3}
$$

The kernel is symmetric, is entire in each energy apart from its explicit scalar rank term, obeys the all-spin physical bound polynomial in the cutoff and output energy, and maps finite measures to the integrable densities used by the accepted inverse. The continued arithmetic term is independent of energy and contributes only polynomial factors. All constants $C$ below are finite. Their numerical values are never required.

The separate [propagation proof](shaped-propagation.md) gives the analytic lemma used below, including its scalar square-root term. The operator and normalization arguments in this note supply that lemma's hypotheses.

## Shaped operator

For $B\ge2$, define

$$
 \Omega_B=\{(e,j):e>0,\ e\ge|j|,
 \ \sqrt{e+j}+\sqrt{e-j}\le2\sqrt B\}.
$$

Its nonempty rows have $|j|\le2B$ and upper endpoint

$$
 \tau_j=B+\frac{j^2}{4B},\qquad B\le\tau_j\le2B.
 \tag{4}
$$

The equality rows at $|j|=2B$ have zero Hilbert interval; their boundary atoms are still permitted as finite-measure inputs. Let $\mathcal H_\Omega=L^2(\Omega_B,d\omega)$, and let $P_\Omega=I+R_\Omega$. Extension by zero into the rectangular band of cutoff $2B$ gives

$$
 P_\Omega=E_\Omega^*P_{2B}E_\Omega,
 \qquad
 P_\Omega\ge e^{-C B}I,
 \qquad
 \|P_\Omega^{-1}\|\le e^{CB}.
 \tag{5}
$$

This is an estimate for the actual shaped operator, not a compression of the rectangular inverse. Every finite-measure mapping estimate in the paper remains valid after restricting its estimating integrals to $\Omega_B\subset\mathcal B_{2B}$. Thus

$$
 \mathcal I_\Omega\nu
 =\nu-P_\Omega^{-1}(R\nu)_\Omega\,d\omega
 \tag{6}
$$

is the unique ordinary-measure inverse of $I+\mathscr R_\Omega$. Its total-variation bound is $e^{CB}$, it preserves every input atom, and it subtracts an integrable density, including in the scalar row. This proves the exact shaped band identities required below.

Write

$$
 Q(f)=\langle f,P_\Omega f\rangle.
$$

Then $\|f\|\le e^{CB}\sqrt{Q(f)}$. For any larger rectangular cutoff $W$ containing the support of $f$, positivity gives

$$
 \|P_W f\|^2\le\|P_W\|Q(f)
 \le CW^3Q(f).
 \tag{7}
$$

In particular, on every physical exterior observation interval, $P_Wf=Rf$.

## Directional propagation

Fix a bounded normalized target domain with

$$
 |\tau_J-E|\le D\tau_J,
 \qquad \operatorname{Re}\sqrt{\tau_J-E}\ge0.
 \tag{8}
$$

The upper and lower banks of the scalar energy cut are treated with their consistent square-root branch. The upstream compact target domain is a special case; the real interval $0\le E\le\tau_J$ is also included.

For each $q>4\pi$, one can choose fixed numbers $t>0$ and $M>3$, independently of $B$, so that

$$
 |(Rf)_J(E)|
 \le P(B)e^{q\sqrt B\operatorname{Re}\sqrt{\tau_J-E}}
 \sqrt{Q(f)},
 \qquad |J|\le2B.
 \tag{9}
$$

Here and below $P$ is a fixed polynomial whose coefficients may depend on $q,D,t,M$. In particular, it may be very large. This has no effect on the eventual real-$a$ assertion.

To see why the unknown constant in (5) is harmless, observe on

$$
 I_J=[\tau_J,M\tau_J].
$$

Equation (7), with $W=2MB$, bounds the observation norm by a polynomial times $\sqrt{Q(f)}$. On the Bernstein ellipse of parameter $e^t$ for $I_J$, the cosine kernel and shaped support give the exact exponential growth bound

$$
 P(B,M)e^{CB+4\pi\sqrt{B(M-1)\tau_J}\sinh(t/2)}\sqrt{Q(f)}.
 \tag{10}
$$

Indeed, the sum of the input square roots is at most $2\sqrt B$, while each output imaginary square root is at most $\sqrt{(M-1)\tau_J}\sinh(t/2)$. The scalar rank term is retained separately.

The propagation calculation gives the coefficient

$$
 q_{t,M,D}
 =\left(1-\frac{D}{M-1}\right)^{-1/2}
 \left[
 4\pi\frac{\sinh(t/2)}{t/2}
 +\frac{2C}{t\sqrt{M-1}}
 \right].
 \tag{11}
$$

Choose $t$ small first, then $M$ large, so $q_{t,M,D}<q$. The constant $C$ in (10) is independent of $M$: it comes from the shaped inverse at cutoff $2B$. Every $M$-dependence outside the displayed ellipse growth is a fixed prefactor or a polynomial in $B$.

For completeness, the scalar argument does not double the exponent in (11). Approximate only the entire part by $p_N(E)$ and keep $q_N(E)=p_N(E)+c\sqrt E$. The function $q_N(\tau_Js^2)$ is a polynomial of degree $2N$ on the real observation interval. Ordinary polynomial norm and derivative inequalities therefore control

$$
 B_N(E)=(2E\partial_E-1)q_N(E)
       =(2E\partial_E-1)p_N(E)
$$

on that interval with a polynomial loss in $N$. Crucially, $B_N$ is a degree-$N$ polynomial in $E$, so its propagation costs $e^{Ng_I(E)}$. The exact reconstruction is

$$
 q_N(E)=\sqrt{E/\tau_J}\,q_N(\tau_J)
 +\frac{\sqrt E}{2}\int_{\tau_J}^E B_N(w)w^{-3/2}\,dw.
 \tag{12}
$$

An integration by parts changes the integral to one involving $B_N'(w)w^{-1/2}$, whose endpoint singularity is integrable. Thus the same coefficient works uniformly down to $E=0$. The full approximation and branch argument is recorded in [the propagation lemma](shaped-propagation.md).

## Normalized threshold anchor

For a positive-energy input column, let

$$
 f_{E,J}=P_\Omega^{-1}R_{\Omega,J}(\cdot,E),\qquad
 \zeta_J(E)=c_J-t(f_{E,J}d\omega).
 \tag{13}
$$

The functional in (13) is well defined on these integrable inverse columns. No claim that $t$ is bounded on all of $\mathcal H_\Omega$ is needed. For scalar input, the kernel column tends to zero in finite-measure norm as $E\downarrow0$, so

$$
 \zeta_0(0)=-1.
 \tag{14}
$$

Use **all** old spin rows in the remote anchor. Define

$$
\begin{aligned}
 I_B&=\sum_{|J|\le2B}
       \int_{\tau_J}^{M\tau_J}\zeta_J(E)^2\,d\omega_J(E),\\
 \psi_J(E)&=I_B^{-1}\mathbf1_{[\tau_J,M\tau_J]}(E)\zeta_J(E),\\
 v&=P_\Omega^{-1}(R\psi)_\Omega,\qquad
 \theta=\psi-v.
\end{aligned}
\tag{15}
$$

Here $\psi,\theta$ denote densities when used in Hilbert expressions and the corresponding measures when used in spectral expressions. The seed support is contained in the rectangular band of cutoff $2MB$ and is uncensored. The cutoff $M$ stays fixed as $B\to\infty$.

The scalar interval $[2B,3B]$ lies inside the observation set. Applying the accepted scalar analytic-propagation argument to the shaped inverse, using (5) and (14), gives

$$
 I_B\ge e^{-CB}>0.
 \tag{16}
$$

Its constant can be chosen independently of $M\ge3$, since this estimate uses only $[2B,3B]$. The exact inverse identity and symmetry give

$$
 (P\theta)_\Omega=0,
 \qquad
 t(\theta)=\sum_J\int\zeta_J(E)\psi_J(E)d\omega_J(E)=1.
 \tag{17}
$$

Thus $\mathcal A_\Omega=\mathscr C[\theta d\omega]$ is an exact unit threshold anchor with zero positive-energy band measure. It has only densities above the band, including the direct density $\psi$.

Apply the same propagation lemma to $\zeta_J(E)/\sqrt{I_B}$. Its observation norm is at most one by definition. Its rough complex bound has the form (10), by (5), the finite-measure maps and (16). Consequently, after increasing the fixed $M$ if necessary,

$$
 \frac{|\zeta_J(E)|}{\sqrt{I_B}}
 \le P(B)e^{q\sqrt B\operatorname{Re}\sqrt{\tau_J-E}}.
 \tag{18}
$$

Equation (14) now supplies a sharper normalization estimate directly:

$$
 I_B^{-1/2}\le P(B)e^{qB}.
 \tag{19}
$$

The preliminary bound (16) only permitted the propagation argument. It is not multiplied into the final bound (18) or the complete repair column.

## Complete exterior estimate

The complete anchor numerator outside $\Omega_B$ is

$$
 \mathcal A^{\rm num}_J(e)=\psi_J(e)+(R\theta)_J(e).
 \tag{20}
$$

Two estimates avoid applying the worst inverse norm after propagation:

$$
\begin{aligned}
 |(Rf)_J(e)|&\le P(B,e)e^{o(B)}\sqrt{Q(f)},\\
 |\mathcal A^{\rm num}_J(e)|&\le P(B,e)e^{o(B)}I_B^{-1/2},
 \qquad (e,J)\notin\Omega_B,\quad e>|J|.
\end{aligned}
\tag{21}
$$

Both statements are uniform in the whole exterior half-line and in all output spins. The $o(B)$ may be taken as $C_M B/\log(2+B)$; its constant is fixed after $M$ is chosen.

For the anchor, positivity gives the exact Schur-complement identity

$$
\begin{aligned}
 Q(\theta)
 &=\langle\psi,P_{2MB}\psi\rangle
   -\langle(R\psi)_\Omega,
       P_\Omega^{-1}(R\psi)_\Omega\rangle\\
 &\le\|P_{2MB}\|\,\|\psi\|^2
 \le P(B)I_B^{-1}.
\end{aligned}
\tag{22}
$$

In this formula $Q(\theta)$ means the global quadratic form on any rectangular band containing its support. Also

$$
 \|\theta\|\le P(B)e^{CB}I_B^{-1/2}.
 \tag{23}
$$

For an arbitrary fixed exterior point $(e,J)$, choose a unit energy observation interval at distance at most two on the same side of any direct-anchor endpoint as that point. Such an interval exists for all large $B$: the anchor intervals have length at least $(M-1)B$, and the exterior begins above the shaped row endpoint. For rows not used by the anchor, only the induced response is present. The observation interval is physical even at a spin opening, by choosing it to the right.

On that interval, the complete function in (20) is the row of $P_W\theta$, for a larger cutoff $W\le C_M(B+e+1)$. Equations (3) and (22) give its ordinary energy $L^2$ norm at most

$$
 P(B,e)I_B^{-1/2}.
 \tag{24}
$$

Similarly, (7) gives the corresponding norm $P(B,e)\sqrt{Q(f)}$ for $Rf$ on an exterior interval.

To pass from (24) to a pointwise bound, continue the relevant analytic branch on a disk of radius $r=B^{1/2}$ about the output point. In each direct-anchor phase it is either $R\theta$ or $R\theta+\zeta_J/I_B$. For scalar output, $e\ge B$, so this disk is separated from zero for large $B$. The kernel's imaginary-square-root bound on the disk is $O(\sqrt r)$, uniformly even at a spin threshold. Since all seed energies are at most $2MB$, the cosine growth there is $e^{C_M B^{3/4}}$. Equations (5), (16), and (23) then give the rough bound

$$
 P(B,e)e^{C_MB}I_B^{-1/2}
 \tag{25}
$$

for the appropriate analytic branch. The same argument gives (25) with $\sqrt{Q(f)}$ for $Rf$. The fixed polynomial factor in $(B,e)$ absorbs all arithmetic and large-output factors before the approximation is made.

A degree $N=\lceil C'_M B/\log B\rceil$ polynomial approximates this branch on the unit observation interval and the target point with exponentially small relative error, because its available Bernstein parameter is a fixed multiple of $B^{1/2}$. Choose $C'_M$ large enough that the approximation remainder, after division by the normalization in (24), is $e^{-B}$. Propagating this polynomial from the unit interval to a point at bounded distance costs at most a fixed constant to the power $N$, times a polynomial in $N$, by the Legendre expansion. This is $e^{O_M(B/\log B)}$. Combining with (24) proves (21). The proof works separately on both sides of an anchor endpoint; values at those finitely many energy endpoints do not affect the density identity.

This argument controls the **sum** in (20) by positivity. Bounding its two terms separately with the worst inverse norm would lose the conclusion.

## Complete input column

Energy duality applied to (9) yields

$$
 \sqrt{Q(f_{E,J})}
 \le P(B)e^{q\sqrt B\operatorname{Re}\sqrt{\tau_J-E}}.
 \tag{26}
$$

For complex energies, use the complexified Hilbert space and the conjugate evaluation functional; reality and symmetry of $P_\Omega$ give the same norm. A complex energy here labels an analytic column, not a Borel atom.

For physical positive-energy input, the exact complete repair seed is

$$
 \delta_{(E,J)}-f_{E,J}d\omega-\zeta_J(E)\theta d\omega.
$$

It preserves that input atom, has precisely its prescribed shaped-band measure, and has zero scalar threshold. Its exterior density is

$$
 R_{jJ}(e,E)+\mathcal N_{B;jJ}(e,E),
$$

where

$$
 \mathcal N_{B;jJ}(e,E)
 =-(Rf_{E,J})_j(e)
  -\zeta_J(E)\mathcal A^{\rm num}_j(e).
 \tag{27}
$$

Equations (18), (21), and (26) prove

$$
 |\mathcal N_{B;jJ}(e,E)|
 \le P(B,e)e^{q\sqrt B\operatorname{Re}\sqrt{\tau_J-E}+o(B)}.
 \tag{28}
$$

The normalization factors $\sqrt{I_B}$ and $I_B^{-1/2}$ cancel exactly in the second term. The direct anchor density is already present in (27). Formula (28) holds uniformly over the entire physical exterior and the fixed compact complex input domain. The same real-input bound extends to $E\downarrow0$ in the scalar row; at zero only its limiting anchor statement is used.

## Finite initialization transfer

Retain every finite parameter, multiplier coefficient, compensation interval, and numerical inclusion certificate in the [upstream report](../../modular-bootstrap-kappa-bound-2/input/upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md). In particular, retain

$$
 \beta=0.3561546,\quad K=0.142351,\quad
 q_1=12.56656,\quad q_0=12.567.
$$

Choose any fixed $q$ with $4\pi<q<q_1$, then choose $t,M$ by (11) for the report's fixed input domain. This replaces only the shaped inverse/anchor realization. Its exact shaped band, finite-measure identities, support and vacuum normalization are those already required by the initialization. The remote anchor support has changed to the fixed set (15); its complete exterior estimate is (28).

Set $B=\beta a$. For the report's weight

$$
 W_{0,J}(E)=e^{-q_1\sqrt B\sqrt{\tau_J-E}},
$$

equation (28) gives

$$
 |W_{0,J}(E)\mathcal N_{B;jJ}(e,E)|
 \le P(a,e)e^{o(a)}.
 \tag{29}
$$

At every exterior point,

$$
 \sqrt{e+j}+\sqrt{e-j}>2\sqrt B.
$$

Dividing (29) by the report's spin-dependent reference envelope and taking the full exterior supremum yields

$$
 \sup_{\rm exterior,\,|\xi|\le\rho}
 \frac{|W_{0,J}(E(\xi))\mathcal N_{B;jJ}(e,E(\xi))|}
 {H_{a,j}(e)}
 \le P(a)e^{-4\pi a\sqrt\beta+o(a)}.
 \tag{30}
$$

Polynomial output factors are uniformly absorbed by the same positive square-root action; no output spin or energy truncation is made. The report's Cauchy pairing and compensation calculation therefore have unchanged leading rates. The complete nonraw rate is at most

$$
 -2.3994162609451199900\ldots\times10^{-9}+o(1).
 \tag{31}
$$

The raw term still uses the accepted physical kernel bound and the already certified compensation total variation. Deep inputs use the real version of (28). Since $q<q_0$, their leading rate is bounded by the report's $q_0$ rate. Equation (19) and the complete anchor estimate (21) similarly give the $q_0$ extra-anchor rate, with the six threshold anchors included. The scalar origin is controlled by its accepted integrable MWK bound and the limiting estimate above.

Every report rate has a strict margin below $-10^{-10}$. The new $o(a)$ losses can therefore be absorbed after increasing the lower threshold on $a$. The report's exact initialization then gives

$$
 \sup_{e>b,e>|j|}
 \frac{|\rho_{0,j}(e)-\rho^{\rm MWK}_{a,j}(e)|}
 {H_{a,j}(e)}\le e^{-a/10^{10}},
 \qquad b=\kappa a,\quad0<\kappa\le K,
 \tag{32}
$$

for all sufficiently large real $a$. All finite inclusion certificates remain unchanged; no numerical inverse estimate, new numerical fit, or new arithmetic certificate is introduced.

The [tail-transfer theorem](quantitative-lower.md) applies to (32), using the accepted MWK remainder to replace $\rho^{\rm MWK}$ by $\rho^{(1)}$. It constructs the full integral spectrum and proves (1). The choice order is: fix the finite initialization parameters; choose $q,t,M$ and the analytic constants; choose the tail degree multiplier and its envelope coefficient; fix $\kappa>0$; then take every sufficiently large real $a$. All operators and all anchor supports are fixed before that final limit.
