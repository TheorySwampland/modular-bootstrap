# Raising the Bessel order loses the polynomial separator

The ordinary polynomial separator from [weighted box capacity](weighted-box-capacity.md) cannot be carried over unchanged by raising the Bessel order to repair its multiplication domain. In the natural range

$$
0<\lambda\le\frac14,\qquad 2\lambda\le\rho\le\frac12,
\tag{1}
$$

the actual window with order \(\nu/a\to\rho\) has a different exponential profile. The entire degree-\(\lfloor\lambda a\rfloor\) polynomial module weighted by its **complete dual column** is realizable inside the full compensation box, with an exponential reserve greater than \(.023a\). Thus no polynomial in that module separates the source from the box.

This is an obstruction to this particular domain repair. The genuine Fourier-odd projection of a multiplied window also contains a differential term. That additional response is not a member of the ordinary polynomial module by definition, and its physical inverse energy remains uncontrolled here. No exclusion of all Fourier-odd conversions or of all new sources is asserted.

The [entry](../ENTRY.md) was read in full. The proof uses the actual corrected Bessel window and null-domain argument in the accepted [inverse-rate note](../../modular-bootstrap-kappa-bound/output/inverse-rate.md), and the disk extrapolation argument in [weighted box capacity](weighted-box-capacity.md). No numerical scan or certificate is run for this note.

## The multiplier and its domain

For the radial Hankel involution

$$
(\mathcal Hf)(e)=2\pi\int_0^\infty
J_0(4\pi\sqrt{eE})f(E)\,dE,
$$

multiplication by energy is conjugated to

$$
\mathcal H E\mathcal H=\mathsf D,
\qquad
\mathsf D=-\frac1{4\pi^2}(E\partial_E^2+\partial_E).
\tag{2}
$$

Consequently, for a Hankel-odd window \(v\), its odd projection after multiplication is

$$
\Pi_-[p(E/a)v]
=\frac12\left[p(E/a)+p(\mathsf D/a)\right]v.
\tag{3}
$$

This identity is distributional before domain conditions are imposed. The fixed-order exterior Bessel tail is of size \(E^{-\nu/2-3/4}\), with a nonzero leading oscillatory coefficient. A degree-\(N\) multiplier therefore requires \(\nu\ge2N\) even for radial square integrability. The same leading tail is present in the adjacent-order corrected window below; the next order has an additional factor \(E^{-1/2}\). A sufficient choice retaining the previously used weighted domain after multiplication and the \(2N\) derivatives in (3) is

$$
N=\lfloor\lambda a\rfloor,\qquad
\nu=\lfloor\rho a\rfloor+32\ge2N+32.
\tag{4}
$$

There is also an exact algebraic obstruction at fixed order. If a nonconstant polynomial preserved oddness of the original \(v_B\), (2) would give \([p(\mathsf D)-p(E)]v_B=0\). The highest differential coefficient is nonzero at \(E=B>0\), so this ordinary differential equation with analytic coefficients forces \(v_B\) to be analytic there. Its compact Bessel seed has a nonzero finite-order derivative jump at \(B\), whereas its Hankel transform is entire. This is a contradiction. Formula (3), rather than literal multiplication, is therefore necessary.

## The actual zero-origin window

Keep \(\beta=.36\), \(B=\beta a\), \(\Lambda=4\pi B\), and the exact definitions

$$
\begin{aligned}
f_{\nu,B}(E)
&=\mathbf1_{[0,B]}(E)(1-E/B)^{\nu/2}
 I_\nu(\Lambda\sqrt{1-E/B}),\\
T_{\nu,B}(E)&=\mathcal Hf_{\nu,B}(E)
=\Lambda^{\nu+1}\frac{J_{\nu+1}(\Lambda\sqrt{E/B-1})}
{(\Lambda\sqrt{E/B-1})^{\nu+1}},\\
d_\nu&=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\\
v_{\nu,B}
&=\frac{f_{\nu,B}-T_{\nu,B}}{d_\nu}
-\frac{f_{\nu+1,B}-T_{\nu+1,B}}{d_{\nu+1}}.
\end{aligned}
\tag{5}
$$

The quotient defining \(T\) is interpreted by its entire power series. The denominators in (5) are kept exactly, with their order depending on \(a\). In particular,

$$
\mathcal Hv_{\nu,B}=-v_{\nu,B},\qquad v_{\nu,B}(0)=1-1=0.
\tag{6}
$$

For each fixed \(a\), (4) supplies the compact-seed smoothness and weighted closure required by the accepted null-domain proof. Thus the all-spin vector \(V_{\rho,J}(E)=v_{\nu,B}(E)\) satisfies the actual corrected identity

$$
(I+R)V_\rho=0.
\tag{7}
$$

Set \(F_\rho=\mathbf1_{\Omega_B}V_\rho\), \(W_\rho=V_\rho-F_\rho\), and

$$
q_{\rho,J}(E)=-(RF_\rho)_J(E)
=v_{\nu,B}(E)+(RW_\rho)_J(E).
\tag{8}
$$

All arithmetic terms and the scalar rank correction remain in (8).

## The growing-order phase and its tail

For \(\rho>0\), define

$$
L=4\pi\beta,\qquad
\ell_x=4\pi\sqrt{\beta(\beta-x)},\qquad
S_\rho(t)=\sqrt{t^2+\rho^2}-\rho\operatorname{arsinh}(\rho/t),
\tag{9}
$$

and

$$
f_\rho(x)=S_\rho(\ell_x)-S_\rho(L)
-\frac\rho2\log(1-x/\beta).
\tag{10}
$$

Its continuous limit at \(\rho=0\) is the original fixed-order phase
\(f_0(x)=4\pi[\sqrt{\beta(\beta-x)}-\beta]\).

The required large-order asymptotic follows directly by Laplace's method from the positive integral

$$
I_\nu(at)=
\frac{(at/2)^\nu}{\sqrt\pi\,\Gamma(\nu+1/2)}
\int_{-1}^1e^{atu}(1-u^2)^{\nu-1/2}\,du.
\tag{11}
$$

For \(\nu=\rho a+O(1)\), its interior maximizer is
\(u=t/(\sqrt{t^2+\rho^2}+\rho)\), and Stirling's formula gives exponential rate \(S_\rho(t)\), with polynomial upper and lower factors. The same calculation for adjacent orders gives
\(I_{\nu+1}(at)/I_\nu(at)\to e^{-\operatorname{arsinh}(\rho/t)}\). These estimates are uniform when \(t\) ranges over the positive compact intervals used here.

For fixed \(0<x<\beta\), the compact term in (5) is exponentially smaller than \(T_{\nu,B}\), by the factor \((1-x/\beta)^{\rho a+O(1)}\). Moreover,

$$
\frac{T_{\nu+1,B}(ax)/d_{\nu+1}}
{T_{\nu,B}(ax)/d_\nu}
\longrightarrow e^{\partial_\rho f_\rho(x)}>1,
\tag{12}
$$

because

$$
\partial_\rho f_\rho(x)
=\log(L/\ell_x)
+\operatorname{arsinh}(\rho/L)
-\operatorname{arsinh}(\rho/\ell_x)>0.
\tag{13}
$$

To see the strict inequality, integrate
\(u/\sqrt{1+u^2}<1\) with respect to \(\log u\). Thus the leading coefficient of the adjacent-order difference in (5) is the strictly positive factor \(e^{\partial_\rho f_\rho(x)}-1\). It changes the prefactor, not the rate, and no leading cancellation is being discarded. Uniformly on each positive compact interior interval,

$$
v_{\nu,B}(ax)>0,\qquad
\log v_{\nu,B}(ax)=a f_\rho(x)+O(\log a).
\tag{14}
$$

The full exterior tail has rate at most

$$
\tau_\rho=
\rho\left[1+\log\frac{L}{2\rho}\right]-S_\rho(L).
\tag{15}
$$

Indeed, for integer order,

$$
|T_{\nu,B}(E)|\le
\min\left\{
\frac{\Lambda^{\nu+1}}{2^{\nu+1}\Gamma(\nu+2)},
(E/B-1)^{-(\nu+1)/2}\right\}
\quad(E\ge B).
\tag{16}
$$

The first bound controls \([B,2B]\), and the second controls the remaining tail with any fixed polynomial energy weight. The cumulative integer-spin reference measure is polynomially bounded, so the same argument controls the complete spin sum. Since \(\rho\le1/2\), the exponent \(\rho[1+\log(L/(2\rho))]\) is positive, and the second part has no larger rate. Division by the exact denominators, and addition of the adjacent order, give

$$
\sum_J\int_{\Omega_B^c}(1+E)^m|V_{\rho,J}(E)|\,d\omega_J(E)
\le\operatorname{poly}(a)e^{a\tau_\rho}
\tag{17}
$$

for every fixed \(m\). The physical compact-column bound therefore gives the same rate for the correction in (8).

This rate is strictly below the interior one throughout the source and target. In fact,

$$
f_\rho(x)-\tau_\rho
=S_\rho(\ell_x)-\rho\left[1+\log\frac{\ell_x}{2\rho}\right]>0.
\tag{18}
$$

Writing \(y=\sqrt{1+(\ell_x/\rho)^2}>1\), the last expression is
\(\rho[y-1-\log((1+y)/2)]>0\). Consequently the **actual** columns are positive on the target and have the same rate (14), uniformly in all used physical spins. The upper source envelope also has that rate; the exact scalar-origin zero supplies integrability at zero.

## Capacity after the order repair

Let \(\kappa=.15\), \(I=[s,z]=[.23,.28]\), and retain the complete source

$$
\sigma_M=\mu^{\rm MWK}_{0<E\le\kappa a}
-M(a)\delta_{(\kappa a,0)},\qquad
M(a)\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a}.
\tag{19}
$$

The target box remains the original
\(H_{a,J}(ax)=\epsilon(a+ax+1)^{-10}e^{aA_{J/a}(x)}\), where
\(A_j(x)=2\pi(\sqrt{x+j}+\sqrt{x-j})\).
Set

$$
\Phi_{\rho,j}=A_j+f_\rho,\qquad \Phi_\rho=\Phi_{\rho,0},
\qquad
\delta_{\rho,\lambda}=
\widehat\Phi_\rho(\kappa)-\Phi_\rho(\kappa)-\lambda g(\kappa).
\tag{20}
$$

The hat and \(g(x)=\operatorname{arcosh}((.255-x)/.025)\) are exactly the Poisson continuation and exterior Green function in the capacity note.

For a target energy \(t\in I\),

$$
\partial_\rho[f_\rho(t)-f_\rho(\kappa)]
=\log(\ell_\kappa/\ell_t)
-\operatorname{arsinh}(\rho/\ell_t)
+\operatorname{arsinh}(\rho/\ell_\kappa).
\tag{21}
$$

This increases with \(t\) and decreases with \(\rho\). Using the derivative bound \((\operatorname{arsinh})'\le1\), throughout \(0\le\rho\le1/2\) it is at least

$$
\frac12\log\frac{21}{13}
-\frac12\left(\frac1{\ell_s}-\frac1{\ell_\kappa}\right)
>.2.
\tag{22}
$$

The strict bound is elementary: \(\log(21/13)>.4795\) follows from the first three positive terms of the series for \(2\operatorname{artanh}(4/17)\). The rational square comparisons
\(1/\sqrt{.13}<2.7736\), \(1/\sqrt{.21}>2.1821\), and \(\pi>3.1415\) bound the subtracted term by \(.03925\). Thus the displayed lower bound exceeds \(.23975-.03925=.2005\).

Average (21) with the positive Poisson kernel and integrate in order from \(0\) to \(\rho\). Equations (1) and (22) imply

$$
\begin{aligned}
\delta_{\rho,\lambda}
&\ge \lambda_*g(\kappa)+.2\rho-\lambda g(\kappa)\\
&\ge\lambda_*g(\kappa)-\lambda[g(\kappa)-.4]\\
&\ge .1-(.25-\lambda_*)g(\kappa)\\
&>.0232618>.023.
\end{aligned}
\tag{23}
$$

The last line uses only the already established \(\lambda_*>.2137\) and \(g(\kappa)<2.114\).

The endpoint in (20) controls the entire source. Differentiation of (10) gives

$$
f_0'(x)\le f_\rho'(x)<0.
\tag{24}
$$

Hence \(\Phi_\rho'(x)\ge\Phi_0'(\kappa)>7.9\) on \(0<x\le\kappa\). On \(I\), the elementary bounds \(-2<\Phi_0'<3\) and \(A_0'<14\) imply \(\operatorname{osc}_I\Phi_\rho<.7\). The same Poisson derivative estimate as in the capacity note gives \(|\widehat\Phi_\rho'|<2.3\) on the source. Since \(|g'|<10\) and \(\lambda\le1/4\),

$$
\frac d{dx}[\Phi_\rho(x)-\widehat\Phi_\rho(x)+\lambda g(x)]
>7.9-2.3-2.5>3.
\tag{25}
$$

The spin entropy comparison is unchanged by adding the same \(f_\rho\) to every row. Thus all physical rows are bounded by the scalar endpoint margin (23).

The disk outer-function estimate, local Markov inequality, and real Hahn–Banach construction from the capacity note now apply to the actual column (8), using (14), (17), and (18). They give a real compensator supported on the original target, with

$$
\boxed{\displaystyle
|w_J(E)|\le e^{-.023a}H_{a,J}(E),\qquad
\int q_{\rho,J}(E)p(E/a)w_J(E)\,d\omega_J(E)
=\int q_{\rho,J}(E)p(E/a)\,d\sigma_{M,J}(E)
}
\tag{26}
$$

for every \(p\in\Pi_N\), every integer \(|J|\le\kappa a\), and sufficiently large \(a\). Polynomial prefactors are absorbed by the strict margin in (23). The full MWK remainder, scalar origin, and large atom are handled by the same source-envelope argument; none has been removed.

The original sharp separator therefore loses its box separation when one raises the order as in (1)–(4) and retains the ordinary multiplier module. A successful use of the genuine projection (3) would have to exploit its extra differential response and prove its actual exterior-energy bound. The present theorem supplies neither that bound nor an estimate of the complete dangerous-block Gram quantity.
