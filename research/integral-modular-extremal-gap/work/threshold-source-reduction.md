# Reduction of the threshold source

For the current rational compensator, a strict bound for the inverse-only source energy is sufficient to control the complete threshold anchor as well. The remote anchor can be chosen after the strict energy margin is known, with a fixed support multiplier before the large-charge limit. This removes a separate source estimate from the sufficient initialization criterion. It does not prove the remaining inverse-only bound or improve the established spectral gap.

The argument uses an actual Hankel-odd Bessel window whose value at the origin is one. It is deliberately not a vector of the scalar Hilbert space: its pairing with ordinary completion measures is nevertheless absolutely convergent. Positivity on successive exterior bands controls its pairing with the inverse response, without an additional inverse-norm loss.

The [entry](../ENTRY.md) was read in full. The inputs are the accepted finite-seed completion, positive band operator and polynomial norm bound, the [normalized remote anchor](shaped-inverse.md), and the [exact rational module transport](angular-module-transport.md). The Bessel transform and approximation argument are those of the [thermal window construction](../../modular-bootstrap-kappa-bound/output/inverse-rate.md). The new deduction has not received an independent review.

## Statement

Use the unchanged parameters and full signed source of [window-block-transport.md](window-block-transport.md):

$$
\begin{gathered}
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad z=\frac7{25},\\
B=\beta a,\qquad \Lambda=4\pi B,\qquad
P=I+R_{\Omega_B},\\
\nu_a=-\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
       +\delta_{(\kappa a,0)}
       +w^{\mathrm B}\,d\omega,\\
v_a=P^{-1}(R\nu_a)_{\Omega_B},\qquad
F_a=\sqrt{\langle v_a,Pv_a\rangle},\qquad
z_a=t(\nu_a)-t(v_a\,d\omega).
\end{gathered}
\tag{1}
$$

The threshold coefficient \(z_a\) and inverse-only energy \(F_a\) do not depend on the choice of remote anchor. For any fixed \(q>4\pi\), choose the anchor \(\theta_{a,q}\) supplied by the shaped inverse theorem, with its fixed remote multiplier \(M=M(q)\). Its energy obeys

$$
\sqrt{Q(\theta_{a,q})}\le \operatorname{poly}_q(a)e^{q\beta a}.
\tag{2}
$$

Define the full initialization energy

$$
\mathcal J_{a,q}
=F_a^2+|6-z_a|^2Q(\theta_{a,q}).
\tag{3}
$$

Let

$$
\begin{aligned}
R_{\mathrm P}
&=4\pi\left[\sqrt\kappa+
       \sqrt{\beta(\beta-\kappa)}\right]
-2(.227)(1.724443763551885\ldots)\\
&=7.53921761558\ldots,\\
C_{\mathrm{cap}}&=4\pi\sqrt\beta
=7.53982236861\ldots .
\end{aligned}
\tag{4}
$$

The conclusion is

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{a,q}}
\le
\max\left\{
\limsup_{a\to\infty}\frac1a\log F_a,\ R_{\mathrm P}
\right\}
+(q-4\pi)\beta .
}
\tag{5}
$$

In particular, if the unknown inverse-only rate is strictly below \(C_{\mathrm{cap}}\), then one can choose \(q>4\pi\) sufficiently close to \(4\pi\), and then a fixed anchor, so that the full energy rate is also strictly below \(C_{\mathrm{cap}}\). The reverse implication follows directly from \(F_a^2\le\mathcal J_{a,q}\). Thus, for this compensator and within this fixed-remote-anchor family, existence of a strict complete energy margin is equivalent to existence of a strict inverse-only margin.

Equation (5) is not an assertion at \(q=4\pi\) for one preselected anchor. Its choice order is essential.

## Window with unit value at the origin

For fixed integer \(n=32\), put

$$
\begin{aligned}
f_{n,B}(E)
&=\mathbf1_{[0,B]}(E)(1-E/B)^{n/2}
 I_n\!\left(\Lambda\sqrt{1-E/B}\right),\\
d_n(\Lambda)&=I_n(\Lambda)-I_{n+1}(\Lambda),\\
U_B(E)&=\frac{f_{n,B}(E)-(Hf_{n,B})(E)}{d_n(\Lambda)},\\
(Hf)(E)&=2\pi\int_0^\infty
 J_0(4\pi\sqrt{EE'})f(E')\,dE'.
\end{aligned}
\tag{6}
$$

The exact transform is

$$
(Hf_{n,B})(E)
=\Lambda^{n+1}
\frac{J_{n+1}(\Lambda\sqrt{E/B-1})}
     {(\Lambda\sqrt{E/B-1})^{n+1}},
\tag{7}
$$

with the entire quotient at the turning point. In particular,

$$
HU_B=-U_B,\qquad U_B(0)=1,\qquad
d_n(\Lambda)
=\frac{(n+\tfrac12)e^\Lambda}
       {\sqrt{2\pi}\Lambda^{3/2}}
(1+O(B^{-1})).
\tag{8}
$$

Set \((U_B)_J(E)=U_B(E)\) on every integer-spin row.

Every compact finite-seed completion \(\mathscr C[\lambda]\), including its threshold atom, satisfies

$$
\int_{\mathrm{positive}} U_B\,d\mathscr C[\lambda]
+t(\lambda)=0.
\tag{9}
$$

Here the first integral excludes the threshold atom. To justify the nonpolynomial test, use the weighted Laguerre approximation in the thermal window construction, with the coefficient sum adjusted to one rather than zero. The odd Laguerre sums then have value one at the origin and annihilate the full modular completion including its threshold. They converge in the same weighted \(C^1\) norm. The scalar induced numerator is \(O(\sqrt E)\) at zero, the direct seed is a finite measure, and the induced tail has polynomial growth, so dominated convergence proves (9). The Bessel order \(32\) supplies more than the required regularity and decay.

Equivalently, for a positive-energy column,

$$
(I+R)U_B=-c,\qquad
c_0=-1,\qquad c_J=2d(|J|)\quad(J\ne0).
\tag{10}
$$

Equation (10) is an identity of convergent column pairings. It is not an application of \(P\) to a Hilbert vector: \(U_B(0)=1\) prevents square integrability against \(dE/E\).

## Exterior pairing

Let \(W_B=\mathbf1_{\Omega_B^c}U_B\). For a Hilbert vector \(f\) supported in \(\Omega_B\), the polynomial band norm and positivity imply

$$
\|Rf\|_{L^2(\{L<E\le2L\},d\omega)}
\le C(1+L)^{3/2}\sqrt{Q(f)}
\qquad(L\ge B).
\tag{11}
$$

Indeed, compress to a rectangular band of cutoff \(2L\), extend \(f\) by zero, and use
\(\|P_{2L}f\|^2\le\|P_{2L}\|Q(f)\).
On the exterior, \(P_{2L}f=Rf\). The same bound applies to any subset of that energy shell.

The all-spin measure estimate is

$$
\int_0^R E\,d\mu(E)\le3R^2,\qquad
d\mu=\sum_Jd\omega_J,
\tag{12}
$$

so a shell has reference mass \(O(L)\). On \(B<E\le2B\), the entire Bessel quotient gives

$$
|U_B(E)|\le\operatorname{poly}(B)e^{-\Lambda}.
\tag{13}
$$

For \(E\ge2B\), the fixed-order oscillatory bound gives

$$
|U_B(E)|
\le\operatorname{poly}(B)e^{-\Lambda}
 (E/B)^{-n/2-3/4}.
\tag{14}
$$

Thus

$$
\|W_B\|_{L^2(\{L<E\le2L\},d\omega)}
\le
\operatorname{poly}(B)e^{-\Lambda}
\begin{cases}
1,&L=B,\\
(L/B)^{-n/2-1/4},&L\ge2B.
\end{cases}
\tag{15}
$$

Cauchy–Schwarz on the shells \(L=2^kB\), followed by summation, proves

$$
\boxed{
\left|\int_{\Omega_B^c}U_B\,Rf\,d\omega\right|
\le\operatorname{poly}(B)e^{-\Lambda}\sqrt{Q(f)}.
}
\tag{16}
$$

The shell series converges because its ratio has power
\(3/2-n/2-1/4=5/4-n/2<0\).
All spin-edge singularities are included in (12). No pointwise bound for their reference density is used, and no exterior analytic-propagation loss is needed.

For a finite measure \(\nu\) supported in \(\Omega_B\), the accepted polynomial physical kernel bound similarly gives

$$
\left|\int_{\Omega_B^c}U_B\,R\nu\,d\omega\right|
\le\operatorname{poly}(B)e^{-\Lambda}\|\nu\|_{\mathrm{TV}}.
\tag{17}
$$

Any fixed polynomial input weight can be included on the right; bounded support absorbs it into the polynomial in \(B\). Near scalar input zero, the column has its stated vanishing factor, so (17) remains valid for the actual integrable MWK measure.

## Exact threshold identity

For a compact finite measure \(\nu\), write

$$
v=P^{-1}(R\nu)_{\Omega_B},\qquad
\lambda=\nu-v\,d\omega,\qquad
z_\nu=t(\lambda).
\tag{18}
$$

The ordinary-measure inverse ensures that \(v\,d\omega\) is a finite measure, including in the scalar row. Inside \(\Omega_B\),

$$
\lambda+(R\lambda)\,d\omega=\nu.
\tag{19}
$$

Applying (9) to this exact completion gives

$$
\boxed{
z_\nu
=-\int_{\Omega_B}U_B\,d\nu
-\int_{\Omega_B^c}U_B\,R(\nu-v\,d\omega)\,d\omega .
}
\tag{20}
$$

Every term is an ordinary convergent measure pairing. In particular, there is no pairing of \(U_B\) with the identity part of an arbitrary scalar Hilbert vector.

Equations (16) and (17) yield

$$
|z_\nu|
\le\left|\int U_B\,d\nu\right|
+\operatorname{poly}(B)e^{-\Lambda}
 \left(\|\nu\|_{\mathrm{TV}}+\sqrt{Q(v)}\right).
\tag{21}
$$

The inverse-only term in (21) is known once the inverse-only source energy is bounded. It is not the full augmented energy, so there is no feedback term that must be absorbed with a coefficient smaller than one.

## Actual source pairing

The algebraic transport controls \(U_B\) even though it has a nonzero threshold value. In the notation of [angular-module-transport.md](angular-module-transport.md), its interior coefficient row is exactly

$$
U_B(E)
=C\,\mathsf U(t,\Lambda)Z,\qquad
\mathsf U=
\left(
\frac{66\alpha t^{32}}{\Lambda}-\alpha,\,
-\alpha t^{33}
\right).
\tag{22}
$$

It has \(r=0\) and degree \(33\), so it satisfies that note's module criterion. Its coefficients and the Cramer decomposition
\(\mathsf U=a_UU_0+b_UU_1\)
are polynomially bounded on the retained source and target intervals. For
\(\mathcal R_U=U_B/\widetilde v_B\), the exact rowwise projection identity is

$$
\mathcal R_U-
\frac{\Pi_n(D_a\mathcal R_U)}{D_a}
=\frac{b_U}{4\pi a}(q_a-\xi)\mathscr E_a(\xi).
\tag{23}
$$

Only this interior identity is needed; \(U_B\) is not treated as a Hilbert null vector. Substitution of the actual compensator formula shows that the retained source pairing is the Padé remainder in (23), plus the replacement of \(q_{\beta,J}\) by \(\widetilde v_B\). The latter costs at most
\(\operatorname{poly}(a)e^{-\Lambda}
(\|\sigma_>\|_{\mathrm{TV}}+\|w^{\mathrm B}d\omega\|_{\mathrm{TV}})\),
because \(\mathcal R_U\) is polynomially bounded there.

The unchanged whole-source Padé estimate therefore gives

$$
\limsup_{a\to\infty}\frac1a
\log\left|e^\Lambda\int U_B\,d\nu_a\right|
\le R_{\mathrm P}.
\tag{24}
$$

For clarity, the low block \(E\le\epsilon_0a\), \(\epsilon_0=10^{-3}\), is retained directly. On \(0\le E\le\epsilon_0a\), the exact Bessel formula bounds \(|U_B(E)|\) by a polynomial in \(a\). The complete MWK total variation on that block has rate at most \(4\pi\sqrt{\epsilon_0}\). After multiplying by \(e^\Lambda\), its rate is at most

$$
4\pi\beta+4\pi\sqrt{\epsilon_0}<5<R_{\mathrm P}.
\tag{25}
$$

This also avoids extending \(\mathcal R_U\) through the origin or through small zeros of the original window. The full MWK remainder, every source spin row, and the unit atom are included in the retained-source estimate. Finally, the established target box gives

$$
\limsup_{a\to\infty}\frac1a\log\|\nu_a\|_{\mathrm{TV}}
\le4\pi\sqrt z<6.65<R_{\mathrm P}.
\tag{26}
$$

Combining (21), (24), and (26) gives

$$
|6-z_a|
\le
6+\exp[(R_{\mathrm P}-4\pi\beta+o(1))a]
+\operatorname{poly}(a)e^{-4\pi\beta a}F_a .
\tag{27}
$$

Multiplication by (2), and \(4\pi\beta<R_{\mathrm P}\), proves (5).

## Cost of a unit threshold anchor

The same argument gives a lower energy bound for the normalized anchor itself. Fix a remote multiplier \(M\), and let \(\theta\) have support below \(2MB\), satisfy

$$
(P\theta)_{\Omega_B}=0,\qquad t(\theta)=1,
\tag{28}
$$

and have the ordinary-measure regularity of the shaped anchor. Its completed exterior numerator is
\(\mathcal A=\theta+R\theta\), including the direct seed. Equation (9) gives

$$
\int_{\Omega_B^c}U_B\,\mathcal A\,d\omega=-1.
\tag{29}
$$

Apply positivity on a rectangular band containing both \(\theta\) and each exterior shell. The cutoff is \(O(MB)\) for the first finitely many shells and \(O(L)\) thereafter. The same shell summation as in (16) yields

$$
1\le\operatorname{poly}_M(B)e^{-4\pi B}\sqrt{Q(\theta)}.
\tag{30}
$$

Consequently every such fixed-\(M\) anchor obeys

$$
\liminf_{B\to\infty}\frac1B\log Q(\theta)\ge8\pi.
\tag{31}
$$

Together with the normalized anchor family (2), the infimum of its achievable leading upper rates over fixed remote multipliers is \(8\pi\). This statement does not assert that one fixed multiplier attains that endpoint rate.

The expensive unit-anchor normalization is therefore real. In the current source, its cost is compensated by the small physical pairing in (24) and by the exterior factor in (21). The remaining initialization problem is to bound \(F_a\), the actual full inverse-only source energy, with a strict margin below (4).
