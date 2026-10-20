# Quantitative thermal excursion

The coherent gap change has a forced negative exterior response whose size can be compared directly with the canonical reserve. A physical self-dual crossing weight gives the exact signed exterior budget. Its asymptotic ratio to the available reserve is \(\exp[-2\pi(1-\sqrt\kappa)^2a+o(a)]\). If the final density is nonnegative, this forced budget must already occur in an explicit bounded region of energy and spin. The same weight converts a lower bound on the actual complete-field squared norm into a pointwise negativity certificate.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the canonical density and initializer bound in [tail transfer](quantitative-lower.md), together with the exact coherent expression in [shared-anchor cancellation](shared-anchor-cancellation.md). All responses below include the inverse and direct threshold anchor. The results concern the actual density difference, rather than a sum of absolute seed columns.

## Coherent density difference

Fix \(0<\delta<\kappa<1\), and let \(d=\delta a\), \(g=\kappa a\). The old initializer \(F_0\) has its protected unit atom at \(d\), zero positive-energy measure below \(d\), and no other atom. Its continuum satisfies the accepted bound

$$
|\rho_{0,j}(E)-\rho^{(1)}_{a,j}(E)|
\le \tfrac12H_{a,j}(E),
\qquad E>d,\quad E>|j|,
\qquad
H_{a,j}(E)=\epsilon(a+E+1)^{-10}e^{A_{a,j}(E)},
\tag{1}
$$

where

$$
A_{a,j}(E)=2\pi\sqrt a\,
\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr).
\tag{2}
$$

Let \(G\) be any complete modular initializer with the same vacuum and threshold, a finite positive integral atomic part \(\sigma\) supported on \(E\ge g\), zero continuum below \(g\), and ordinary absolute thermal convergence. The choice \(\sigma=\delta_{(g,0)}\) is the basic case. This includes a candidate \(G=\mathcal Q_DF_0+\mathcal T_D\sigma\) with an additional admissible exterior adjustment. Write

$$
\Delta\rho_j=\rho_{G,j}-\rho_{0,j},
\qquad
R_{a,j}=\rho^{(1)}_{a,j}+\tfrac12H_{a,j}>0.
\tag{3}
$$

The function \(R\) is a pointwise upper envelope for the old density, including at spin edges where pointwise positivity of \(\rho_0\) is not assumed. Thus positivity of the new density would imply

$$
\Delta\rho_j\ge-\rho_{0,j}\ge-R_{a,j}.
\tag{4}
$$

All density integrals use \(d\omega_j=dE/\sqrt{E^2-j^2}\). The old and new atoms are treated separately.

## Physical crossing weight

Put \(x=2\pi E\). For the logarithmic derivative \(D=y\partial_y\),

$$
\left.D^r\bigl(\sqrt y\,e^{-2\pi yE}\bigr)\right|_{y=1}
=p_r(x)e^{-x},
\qquad
p_1(x)=\tfrac12-x,
\qquad
p_3(x)=\tfrac18-\tfrac{13}4x+\tfrac92x^2-x^3.
\tag{5}
$$

The homogeneous difference \(G-F_0\) is invariant under \(y\mapsto1/y\). Its odd \(D\)-derivatives at \(y=1\) vanish. Absolute thermal convergence justifies taking these derivatives inside its spectral integral, so both weights in (5) annihilate the complete difference.

Define

$$
q(x)=\frac{p_3(x)}{p_1(x)}
=x^2-4x+\frac54+\frac1{2x-1}.
\tag{6}
$$

On \(x\ge3\), \(q'(x)=2x-4-2/(2x-1)^2>0\). With \(X=2\pi g\), use the physical weight

$$
\begin{aligned}
w_g(E)
&=\bigl[q(X)p_1(2\pi E)-p_3(2\pi E)\bigr]e^{-2\pi E}\\
&=(2\pi E-\tfrac12)
\bigl[q(2\pi E)-q(X)\bigr]e^{-2\pi E}.
\end{aligned}
\tag{7}
$$

The first line is a polynomial times a Gaussian thermal factor; the rational expression in the second line is only a factorization. For all sufficiently large \(a\), \(2\pi d\ge3\), and

$$
w_g(E)<0\quad(d\le E<g),
\qquad
w_g(g)=0,
\qquad
w_g(E)>0\quad(E>g).
\tag{8}
$$

This exact self-dual weight attains the endpoint thermal exponent without a limiting choice of temperatures.

## Exact negative budget

Let \(\mu_0\) denote the old positive-energy measure, including its protected atom. Define

$$
D_a=-\int_{d\le E<g}w_g(E)\,d\mu_0(E),
\qquad
C_a=\sum_j\int_{E>g}w_g(E)R_{a,j}(E)\,d\omega_j(E).
\tag{9}
$$

The inserted atomic part contributes \(A_{\sigma,a}:=\int w_g\,d\sigma\ge0\). It vanishes when all inserted atoms lie at \(E=g\). Put \(B_a:=D_a+A_{\sigma,a}\). Applying the exact crossing relation to \(G-F_0\) therefore gives

$$
\boxed{
\sum_j\int_{E>g}w_g(E)\Delta\rho_j(E)\,d\omega_j(E)
=-B_a.
}
\tag{10}
$$

Let

$$
N_a=\sum_j\int_{E>g}w_g(E)(-\Delta\rho_j(E))_+\,d\omega_j(E).
\tag{11}
$$

Once \(D_a>0\), equation (10) implies \(N_a\ge B_a\ge D_a\), with no sign assumption on the final density. Consequently the actual normalized negative excursion obeys

$$
\epsilon_a:=
\operatorname*{ess\,sup}_{E>g,\ |j|<E}
\frac{(-\Delta\rho_j(E))_+}{R_{a,j}(E)}
\ge\frac{B_a}{C_a}\ge\frac{D_a}{C_a}.
\tag{12}
$$

Equation (10) is unchanged by the choice of threshold anchor or exterior compensator. Their complete responses occur in \(\Delta\rho\); none has been omitted.

## Canonical rate

For the accepted old initializer,

$$
\begin{aligned}
D_a&=\exp\!\left[
\bigl(4\pi\sqrt\kappa-2\pi\kappa\bigr)a+o(a)
\right]>0,\\
C_a&=\exp\!\left[2\pi a+o(a)\right].
\end{aligned}
\tag{13}
$$

Here is a direct derivation that also accommodates the small signed error in (1). On \(E\le\kappa a\), the scalar action after multiplying by the thermal exponential is \(4\pi\sqrt{aE}-2\pi E\). Its derivative is at least \(2\pi(\kappa^{-1/2}-1)>0\), so its maximum is at \(E=g\). The polynomial factor in \(w_g\) changes no exponential rate. On the scalar unit interval \(g-2\le E\le g-1\), the canonical density is bounded below by a fixed positive multiple of \(e^{4\pi\sqrt\kappa\,a}\), and \(-w_g(E)\ge c a^2e^{-2\pi\kappa a}\). The scalar reference measure of that interval is of order \(a^{-1}\). Thus its positive contribution to \(D_a\) is at least \(c a e^{(4\pi\sqrt\kappa-2\pi\kappa)a}\).

The total reference measure of all physical row portions in any unit energy interval at height \(E\ge1\) is at most \(C\sqrt{E+1}\): there are \(O(E+1)\) rows, and each portion has measure at most \(C(E+1)^{-1/2}\). Combining this bound with (1), the polynomial weight, and the strictly increasing action bounds the entire initializer-error contribution to \(D_a\) by \(C a^{-13/2}e^{(4\pi\sqrt\kappa-2\pi\kappa)a}\). It cannot cancel the scalar lower bound. The old atom contributes positively and has a strictly smaller exponential rate. These estimates also give the matching upper exponential bound for \(D_a\).

For \(C_a\), use the global action upper bound \(A_{a,j}(E)\le4\pi\sqrt{aE}\) and the same polynomial row-measure estimate. The maximum of

$$
4\pi\sqrt{aE}-2\pi E
=2\pi a-2\pi(\sqrt E-\sqrt a)^2
\tag{14}
$$

is attained at \(E=a\). Since \(\kappa<1\), a scalar unit interval near \(E=a\) lies in the exterior, where the polynomial factor of \(w_g\) is positive and of order \(a^3\). It gives the matching lower bound. This proves (13).

Combining (12)–(13),

$$
\boxed{
\epsilon_a\ge
\exp\!\left[-I_\kappa a+o(a)\right],
\qquad
I_\kappa=2\pi(1-\sqrt\kappa)^2.
}
\tag{15}
$$

At \(\kappa=0.15\), \(I_\kappa\) is approximately \(2.3587286921\). This is a quantitative lower bound on an actual negative excursion. It is exponentially smaller than the upper reserve \(R\), and therefore does not by itself contradict final positivity.

## Location under putative positivity

Assume for this section that the new density is nonnegative. Then (4) bounds its negative change by \(R\). For \(L>1\), the reserve beyond \(La\) has rate

$$
\sum_j\int_{E>La}w_g(E)R_{a,j}(E)\,d\omega_j(E)
=\exp\!\left[
\bigl(4\pi\sqrt L-2\pi L\bigr)a+o(a)
\right].
\tag{16}
$$

This rate is strictly below that of \(D_a\) precisely when

$$
L>(2-\sqrt\kappa)^2.
\tag{17}
$$

Hence, for each such fixed \(L\),

$$
\sum_j\int_{g<E\le La}
w_g(E)(-\Delta\rho_j(E))_+\,d\omega_j(E)
\ge(1-o(1))D_a.
\tag{18}
$$

The same lower excursion bound (15) holds with its essential supremum restricted to this finite macroscopic annulus. At \(\kappa=0.15\), the limiting upper energy ratio in (17) is approximately \(2.600807\).

There is a sharper spin-dependent location. Set

$$
u=\sqrt{\frac{E+j}{a}},
\qquad
v=\sqrt{\frac{E-j}{a}}.
\tag{19}
$$

The canonical reserve times the self-dual weight has exponential action

$$
2\pi\left(u+v-\frac{u^2+v^2}{2}\right)
=2\pi-\pi\bigl[(u-1)^2+(v-1)^2\bigr].
\tag{20}
$$

For every fixed \(\xi>0\), the available weighted reserve outside

$$
\mathcal K_{\kappa,\xi}
=\left\{
E>g:\ (u-1)^2+(v-1)^2
\le2(1-\sqrt\kappa)^2+\xi
\right\}
\tag{21}
$$

is at most \(\exp[(4\pi\sqrt\kappa-2\pi\kappa-\pi\xi)a+o(a)]\). Under (4), it can supply only \(o(D_a)\) of the required negative budget. Thus at least \((1-o(1))D_a\) occurs inside (21). This is a localization of the forced minimum budget; it does not assert that all negative change is confined there. The largest energy in the disk with \(\xi=0\) is exactly \((2-\sqrt\kappa)^2a\), recovering (17).

## Complete-field squared norm

The negative budget can be combined with a quantitative observation of the actual field. Define

$$
f_j=\frac{\Delta\rho_j}{R_{a,j}},
\qquad
Q_a=\sum_j\int_{E>g}w_gR_{a,j}f_j^2\,d\omega_j.
\tag{22}
$$

Let \(U_a\ge1\) be any valid one-sided upper bound \(f_j\le U_a\). If \(\epsilon_a<\infty\), the pointwise inequality \((f_j+\epsilon_a)(U_a-f_j)\ge0\) and (10) imply

$$
Q_a\le -U_aB_a+\epsilon_a(U_aC_a+B_a).
\tag{23}
$$

Thus

$$
\boxed{
\epsilon_a\ge
\frac{Q_a+U_aB_a}{U_aC_a+B_a}.
}
\tag{24}
$$

In particular, final positivity requires

$$
Q_a\le U_aC_a-(U_a-1)B_a.
\tag{25}
$$

This uses the one-sided size of the actual positive response, not an upper bound on the total variation of the clearing source.

A local version avoids a global positive-side bound. On any measurable exterior observation set \(K_a\), define \(Q_{K,a}\) and \(C_{K,a}\) by restricting (22) and (9), and suppose \(f_j\le U_{K,a}\) there, with \(U_{K,a}\ge0\). Under putative final positivity, the global positive weighted mass of \(f\) is at most \(C_a-B_a\), while its local negative squared mass is at most \(C_{K,a}\). Therefore

$$
\boxed{
Q_{K,a}\le
U_{K,a}(C_a-B_a)+C_{K,a}.
}
\tag{26}
$$

For example, consider an observation window on which \(E/a\to\lambda>\kappa\) and \(j/a\to\jmath\) uniformly, and put \(S(\lambda,\jmath)=2\pi(\sqrt{\lambda+\jmath}+\sqrt{\lambda-\jmath})\). If an actual complete-field estimate gives

$$
\sum_j\int_{K_a}|\Delta\rho_j|^2\,d\omega_j
\ge e^{2ra-o(a)},
\qquad
U_{K,a}\le e^{ua+o(a)},\quad u\ge0,
\tag{27}
$$

then \(Q_{K,a}\ge e^{[2r-S(\lambda,\jmath)-2\pi\lambda]a-o(a)}\). Equations (13) and (26) consequently rule out final positivity whenever

$$
\boxed{
2r>S(\lambda,\jmath)+2\pi(\lambda+1)+u.
}
\tag{28}
$$

The unresolved input in (25) or (28) is a lower bound on the **actual exterior field** after combining the inverse response and direct anchor. A lower bound on the correcting seed's quadratic energy alone does not establish it. These formulas identify the physical norm and the one-sided observation bound that would make such an energy result relevant to pointwise positivity.

The separate [complete-density cap](complete-density-cap.md) supplies a general exponent \(T(\lambda,\jmath)\) under putative final positivity and its stated analytic hypotheses. Since \(R\ge H/2\), its denominator remains controlled even near a spin edge, and that cap gives \(u=T-S\). Substituting this into (28) yields \(2r>T+2\pi(\lambda+1)\). Because \(T\le2\pi(\lambda+1)\), this condition is no stronger than the cap's direct consequence \(r\le T\). It is not an additional gain from the squared-norm argument.

The norm bridge is useful when an estimate on the actual completed response gives a smaller one-sided positive bound than the general cap, while its signed squared norm remains large. Without such an improvement, the concrete new information is the exact negative budget, the lower excursion rate (15), and the forced location (21). None of them yet proves reserve exhaustion or a higher-gap positive initializer.
