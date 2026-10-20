# Scalar branch cancellation by an integer multiplicity

The explicit scalar cut in [scalar branch interpolation](scalar-branch-interpolation.md) can be cancelled, up to a small integer-rounding error, by changing the allowed multiplicity at the gap. A fixed-degree augmentation of the transport denominator makes its exact scalar residual strictly positive throughout the retained source interval. The required multiplicity has precisely the endpoint Cardy rate \(4\pi\sqrt\kappa\); it does not increase the source envelope used in the box or actual-to-raw estimates.

For the current parameters, the residual at the gap has upper exponential rate \(-1.15064465195\ldots\). Its rounded scalar contribution to the complete augmented energy norm has rate at most \(3.37324912922\ldots\), below the required cap \(4\pi\sqrt\beta=7.53982236861\ldots\). This settles the scalar-cut coordinate for this modified transport. The signed infinite sample term remains an independent, unresolved full-energy obligation.

The [entry](../ENTRY.md) was read in full. The inputs are the positive-zero factorization and cut measure in [scalar branch interpolation](scalar-branch-interpolation.md), the exact denominator and transport in [window block transport](window-block-transport.md), and the complete augmented response bounds in [generic response projection](generic-response-projection.md). Only the finite augmentation, sign argument, multiplicity estimate, and scalar rounding bound are new here.

## Finite denominator augmentation

Keep the current constants

$$
\begin{gathered}
\beta=.36,\qquad \kappa=.15,\qquad
s=.23,\qquad z=.28,\qquad c=.255,\qquad d=.025,\\
\epsilon_0=.001,\qquad B=\beta a,\qquad g=\kappa a,\\
\xi(E)=\frac{E/a-c}{d},\qquad
m=\lfloor .227a\rfloor,\qquad K=\lfloor .0001a\rfloor .
\end{gathered}
\tag{1}
$$

Write the positive-zero factorization as

$$
v_B(E)=C_BEH_B(E)\Pi_B(E).
\tag{2}
$$

The exceptional polynomial \(L_a\) in the existing denominator is \(H_B\), up to a nonzero scalar and the affine coordinate change. Let

$$
\begin{aligned}
D_{\rm old}
&=L_a\mathcal P_\Lambda\,t^KQ_{m,a},
&t&=E/B-1,\\
D_{\rm new}
&=E\,\mathcal P_\Lambda D_{\rm old},
&n_{\rm new}&=n_{\rm old}+140.
\end{aligned}
\tag{3}
$$

Every occurrence of \(\mathcal P_\Lambda\), \(L_a\), and \(Q_{m,a}\) uses its original affine argument. Overall nonzero constants in the denominator have no effect on transport. Thus

$$
D_{\rm new}(E)=C_BEH_B(E)P_a(E),
\qquad
P_a(E)=F_a(E)W_a(E),
\tag{4}
$$

after rescaling, where \(F_a=\mathcal P_\Lambda^2\), and \(W_a\) is a product of \(m+K\) factors \(r-E\) with real roots \(r\ge B\). The Padé roots are strictly above \(B\), and the turning roots equal \(B\). Consequently

$$
P_a(E)>0\quad(\epsilon_0a\le E\le za),
\qquad
P_a(-u)\ge0\quad(u\ge0).
\tag{5}
$$

The second inequality can vanish only at finitely many \(u\). The accepted determinant limit makes \(F_a\) uniformly separated from zero on the retained source and target after fixed polynomial normalization; its growth on the negative axis is bounded by a fixed polynomial in \(a,u\).

The augmentation has fixed degree at most \(69\). Since \(\deg \mathcal P_\Lambda\le68\), the choice in (3) ensures, for all large \(a\),

$$
n_{\rm new}\ge\deg P_a+69.
\tag{6}
$$

Hence raw transport exactly reproduces all 70 coordinates \(\Pi_B(E)(E-E_*)^j\), \(0\le j<70\). The previous derivative-window algebra is also preserved: multiply both its polynomial and Padé-error numerators by \(E\mathcal P_\Lambda\), and increase the projection degree as in (3). Its orthogonality requirement changes only by a fixed additive constant, while \(m-4K\to\infty\) linearly.

From now on let \(n=n_{\rm new}\), so \(n/a\to\nu=.2272\), and let \(\mathsf P_n\) be ordinary Legendre projection on the target coordinate \([-1,1]\). The raw reproduction operator is

$$
\mathcal T_a F(E)
=\frac{v_B(E)}{D_{\rm new}(E)}
 \mathsf P_n\!\left(\frac{D_{\rm new}F}{v_B}\right)(\xi(E)).
\tag{7}
$$

## Exact positive residual

Use the positive measure from the scalar-cut formula:

$$
d\mu_B(u)=\frac{\sqrt u}{\pi\Pi_B(-u)}\,du,
\qquad
G_B(E)=\int_0^\infty\frac{d\mu_B(u)}{E+u},
\qquad
S_B(E)=\Pi_B(E)G_B(E).
\tag{8}
$$

Define the actual raw scalar residual

$$
r_a(E)=S_B(E)-\mathcal T_a S_B(E).
\tag{9}
$$

Because \(n\ge\deg P_a-1\), polynomial division by \(E+u\) and exact polynomial reproduction give

$$
\boxed{
r_a(E)=\frac{\Pi_B(E)}{P_a(E)}
\int_0^\infty P_a(-u)\,\ell_n(E,u)\,d\mu_B(u),
}
\tag{10}
$$

where

$$
\ell_n(E,u)=
\frac1{E+u}-\mathsf P_n\!\left(\frac1{E+u}\right)(\xi(E)).
\tag{11}
$$

For each fixed \(a\), all terms are integrable: the cut measure has every fixed moment, and here \(P_a\) is a finite-degree polynomial. The uniform estimate below separately controls the growing degree; no moment bound uniform in that degree is assumed.

To determine the sign, put

$$
v=\frac{c-E/a}{d}>1,\qquad
q=\frac{c+u/a}{d}>v.
\tag{12}
$$

Let \(P_k\) and \(Q_k\) denote the Legendre functions of the first and second kind, with \(Q_k(q)>0\) for \(q>1\). The finite Christoffel–Darboux identity gives exactly

$$
\ell_n(E,u)=
\frac{n+1}{ad(q-v)}
\left[P_{n+1}(v)Q_n(q)-P_n(v)Q_{n+1}(q)\right].
\tag{13}
$$

For example, this follows by expanding \(1/(x-p)\) with \(x=-v\), \(p=-q\), and using the real parity identities \(P_k(-v)=(-1)^kP_k(v)\), \(Q_k(-q)=(-1)^{k+1}Q_k(q)\). The pole lies strictly to the left of the evaluation point, which lies to the left of the target interval.

For \(v,q>1\),

$$
P_{n+1}(v)>P_n(v)>0,\qquad
0<Q_{n+1}(q)<Q_n(q).
\tag{14}
$$

The first assertion follows from the standard positive integral for \(P_n\), or its three-term recurrence. The second follows directly from

$$
Q_n(q)=
\int_0^\infty
\left(q+\sqrt{q^2-1}\cosh t\right)^{-n-1}\,dt.
\tag{15}
$$

Thus (13) is strictly positive. Equations (5), (8), and (10) prove

$$
\boxed{r_a(E)>0\qquad(\epsilon_0a\le E\le g).}
\tag{16}
$$

This sign is for the exact cut residual of the growing raw transport. It is not inferred from a sign of the seed, a leading Bessel term, or a generic approximation bound.

## Choice of integer multiplicity

Replace the unit gap atom in the clearing source by \(M\) copies:

$$
\sigma(M)=
\mu^{\rm MWK}_{0<E\le g}-M\delta_{(g,0)},
\qquad M\in\mathbb Z_{>0}.
\tag{17}
$$

Apply the raw transport only to the retained part \(E>\epsilon_0a\), exactly as before, and let \(\nu_>(M)\) be its signed source after transport. By duality with (7),

$$
s_B(\nu_>(M))
 =
-\int_{\epsilon_0a<E\le g}r_a(E)\,d\mu^{\rm MWK}_0(E)
+M r_a(g).
\tag{18}
$$

The 70 polynomial coordinates vanish for every \(M\), by (6). The scalar MWK measure is positive on this fixed macroscopic interval for large \(a\), by its accepted leading density and lower-order remainder estimate. Therefore

$$
M_*(a)=
\frac{\displaystyle\int_{\epsilon_0a<E\le g}
r_a(E)\,d\mu^{\rm MWK}_0(E)}
{r_a(g)}
>0.
\tag{19}
$$

Choose the nearest positive integer \(M(a)\). We now show

$$
\boxed{
M_*(a)=\exp[(4\pi\sqrt\kappa+o(1))a],
\qquad
|s_B(\nu_>(M(a)))|\le\tfrac12r_a(g).
}
\tag{20}
$$

In particular \(M_*(a)>1\) eventually, so the nearest-integer rule causes no positivity exception.

Set

$$
f_\beta(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),
\qquad
h(x)=\operatorname{arcosh}\frac{c-x}{d}.
\tag{21}
$$

The positive integral in (10) allows a pointwise comparison before integration. The usual real Legendre bounds, uniformly for the fixed compact range of \(v\), imply

$$
\frac{\ell_n(ax,u)}{\ell_n(g,u)}
\le\operatorname{poly}(a)
\exp\!\left[n(h(x)-h(\kappa))\right],
\qquad
\epsilon_0\le x\le\kappa,\quad u\ge0.
\tag{22}
$$

For clarity, write the numerator in (13) as
\(P_n(v)Q_n(q)[P_{n+1}(v)/P_n(v)-Q_{n+1}(q)/Q_n(q)]\).
The expression in brackets is uniformly bounded above and below by positive constants for these \(v\), because \(v\ge4.2\) and the second ratio lies in \((0,1)\). The remaining denominator ratio is
\((g+u)/(ax+u)\le\kappa/\epsilon_0\). This proves uniformity in the entire negative-axis parameter.

Since \(W_a(g)/W_a(ax)\le1\), the finite factor and the accepted product action give

$$
\frac{r_a(ax)}{r_a(g)}
\le\operatorname{poly}(a)
\exp\!\left\{
a[f_\beta(x)-f_\beta(\kappa)]
+n[h(x)-h(\kappa)]
\right\}.
\tag{23}
$$

The phase after inserting the scalar MWK envelope is increasing on the full retained interval. Indeed,

$$
\frac{d}{dx}\bigl(4\pi\sqrt x+f_\beta(x)+\nu h(x)\bigr)
=\frac{2\pi}{\sqrt x}
-\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
-\frac{\nu}{\sqrt{(c-x)^2-d^2}}
>5.76.
\tag{24}
$$

Each term on the right is decreasing in \(x\), so its value at \(x=\kappa\) is a lower bound on the whole interval. Equations (23)–(24) prove the upper rate in (20).

For the lower rate, restrict the MWK integral to \(g-1<E<g\). On this interval, the ratios of \(\Pi_B\), the finite factor, and the Legendre factors have only polynomial cost. Moreover,

$$
0\le\log\frac{W_a(E)}{W_a(g)}
\le\frac{m+K}{B-g-1}=O(1).
\tag{25}
$$

The same positive-integral comparison as above therefore bounds \(r_a(E)/r_a(g)\) below by an inverse polynomial. The accepted scalar MWK mass of this interval is \(\exp[(4\pi\sqrt\kappa+o(1))a]\). This proves the lower rate and then the rounding assertion.

## Uniform endpoint residual bound

The growing-degree integral in (10) admits an explicit upper bound. Put \(q_0=c/d\), and write \(\alpha(q)=\operatorname{arcosh}q\). From (15),

$$
Q_n(q)
\le e^{-(n+1)(\alpha(q)-\alpha(q_0))}Q_n(q_0)
\le\operatorname{poly}(n)e^{-(n+1)\alpha(q)}.
\tag{26}
$$

For the first inequality, the logarithmic derivative in \(\alpha\) of
\(\cosh\alpha+\sinh\alpha\cosh t\) is at least one. The second inequality follows by bounding its integral near \(t=0\) with a Gaussian; \(q_0>1\) is fixed.

For every root of \(W_a\), \(r\ge B\), so

$$
\frac{W_a(-u)}{W_a(g)}
\le
\left(\frac{\beta}{\beta-\kappa}\right)^{m+K}
\left(1+\frac uB\right)^{m+K}.
\tag{27}
$$

The decay in (26) absorbs the second factor uniformly over \(u\ge0\). In fact,

$$
\begin{aligned}
\alpha\!\left(\frac{c+u/a}{d}\right)-\alpha(q_0)
&=
\int_0^{u/a}\frac{dv}{\sqrt{(c+v)^2-d^2}}\\
&\ge\int_0^{u/a}\frac{dv}{\beta+v}
=\log(1+u/B),
\end{aligned}
\tag{28}
$$

because \(c<\beta\), and \(n+1\ge m+K\). The finite factor contributes only a fixed polynomial in \(u,a\), which the uniform fixed-moment bounds for \(\mu_B\) absorb. The denominator \(g+u\) in (13) costs at most a polynomial.

Combining (10), (13), and (26)–(28) gives

$$
r_a(g)\le
\operatorname{poly}(a)\Pi_B(g)
\left(\frac{\beta}{\beta-\kappa}\right)^{m+K}
\exp[n(h(\kappa)-h(0))].
\tag{29}
$$

Thus, with \(\mu=.2271=\lim(m+K)/a\),

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}\frac1a\log r_a(g)
&\le R_{\rm cut},\\
R_{\rm cut}
&=f_\beta(\kappa)
+\mu\log\frac{\beta}{\beta-\kappa}
+\nu[h(\kappa)-h(0)]\\
&=-1.150644651957\ldots .
\end{aligned}
}
\tag{30}
$$

No estimate of a moment whose order grows with \(a\) entered this bound.

## Complete augmented scalar cost

Let

$$
\mathcal N(f,s_0)^2
=Q_B(f)+\frac{|s_0|^2}{Q(\theta)},
\qquad
\phi_J(E)=(Rf)_J(E)-s_0\zeta_J(E).
\tag{31}
$$

The complete response bounds already include the fixed normalized threshold anchor and its direct density. The scalar branch has the form

$$
\phi_0(E)=A_\phi(E)+b_\phi\sqrt E,
\tag{32}
$$

where \(A_\phi\) is entire. For \(s_0=0\), \(b_\phi=12M(f)\) in the notation of the scalar interpolation formula; this \(M(f)\) is a linear moment functional, distinct from the integer \(M(a)\).

The two limiting values at \(E=-1\) recover the coefficient without separately estimating the inverse:

$$
b_\phi=\frac{\phi_0(-1+i0)-\phi_0(-1-i0)}{2i}.
\tag{33}
$$

The accepted directional estimate, with the fixed \(q_*=4\pi+10^{-6}\) used for the anchor, gives

$$
|b_\phi|
\le\operatorname{poly}(a)e^{q_*B}\mathcal N(f,s_0).
\tag{34}
$$

Here \(\sqrt B\sqrt{B+1}=B+O(1)\), so both banks have the indicated exponent. The same entire-plus-square-root decomposition and interpolation algebra apply to \(\zeta\), by its expression as the threshold functional of the inverse kernel column.

After the finite coordinates vanish, the scalar-cut term is exactly
\(-b_\phi s_B(\nu_>(M(a)))\). Equations (20), (30), and (34) imply

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\mathcal N(f,s_0)=1}
\left|b_\phi s_B(\nu_>(M(a)))\right|
\le q_*\beta+R_{\rm cut}
=3.373249129213\ldots
<4\pi\sqrt\beta.
}
\tag{35}
$$

This is a bound on the actual augmented unit sphere. It uses neither a coefficient norm nor an estimate of the anchor separated from its normalization.

## Relation to the complete source

The variation in (3) and (17) preserves the established exponential estimates that used absolute source envelopes. Its finite factors are nonsingular on source and target, the projection degree changes by a constant, and the new atom has mass at most \(\operatorname{poly}(a)e^{4\pi\sqrt\kappa a}\). Every absolute source integral is still controlled by the same endpoint phase as the MWK prefix. In particular, the target box margin remains strictly positive, and the complete actual-to-raw error retains upper rate \(6.86875254902\ldots\). The derivative-window identity retains its previous exponential estimates after the fixed degree adjustment described above.

The low block \(E\le\epsilon_0a\) is left in the source and retains its complete augmented rate below \(5\). The fixed six-anchor term retains rate below \(4.524\). Neither is silently included in the cancellation (18).

For the raw retained source, the complete interpolation formula now has vanishing finite polynomial coordinates and a scalar-cut term bounded by (35). Its remaining contribution is the signed infinite sum of physical positive-zero sample values with the actual source coefficients. The multiplicity is part of that leading source, not a small unit-atom remainder, and it must be retained in any future bound for that sum. No full inverse-energy bound or improved positive initializer is claimed here.
