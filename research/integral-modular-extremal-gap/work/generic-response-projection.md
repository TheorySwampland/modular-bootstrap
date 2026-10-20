# Generic energy response and the direct ellipse limitation

The actual energy normalization can be retained in a generic rowwise analytic estimate for the fixed transport \(w^{\mathrm B}\). Replacing its actual weight \(q_\beta\) by the raw Bessel weight costs a uniform source error with rate below \(6.869\), including all spin rows and the augmented threshold coordinate. The direct zero-free Bernstein-ellipse estimate for the remaining rational residual nevertheless stops at

$$
 R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
 =8.32211508423\ldots,
 \tag{1}
$$

above the cap \(4\pi\sqrt\beta=7.53982236861\ldots\). This is a quantitative limitation of that generic analytic majorant. It is not a lower bound for the actual source energy.

The [entry](../ENTRY.md) was read in full. All parameters, the low cutoff, denominator, projection degree, and anchor are those of [window-block-transport.md](window-block-transport.md):

$$
 \begin{gathered}
 \kappa=.15,\quad\beta=.36,\quad s=.23,\quad z=.28,\quad
 c=.255,\quad d=.025,\quad \epsilon_0=.001,\\
 \xi(x)=(x-c)/d,\quad p_0=4.2,\quad
 m/a\to\lambda=.227,\quad K/a\to\rho_0=.0001,\\
 D_a=L_a\mathcal P_\Lambda t^KQ_{m,a},\qquad
 n/a\to\lambda+2\rho_0=.2272,\qquad
 t=(x-\beta)/\beta .
 \end{gathered}
 \tag{2}
$$

No angular-family estimate, numerical scan, or independent review is used here.

## Actual energy dependence

For \(B=\beta a\), let

$$
 \mathcal N(f,s_0)^2
 =Q_B(f)+\frac{|s_0|^2}{Q(\theta)},\qquad
 \phi_J(E)=(Rf)_J(E)-s_0\zeta_J(E).
 \tag{3}
$$

The unaugmented response is obtained by setting \(s_0=0\). The [directional propagation theorem](shaped-propagation.md) gives, in every fixed bounded scaled complex region,

$$
 |(Rf)_J(ax)|
 \le\operatorname{poly}(a)
 \exp\!\left[
 aq\,\operatorname{Re}
 \sqrt{\beta^2-\beta x+j^2/4}
 \right]\sqrt{Q_B(f)},
 \qquad j=J/a .
 \tag{4}
$$

For \(Rf\), every fixed \(q>4\pi\) is available for the same operator. For the augmented response, retain the single value
\(q_*=4\pi+10^{-6}\) used to choose the fixed anchor. The normalized anchor estimates in [shaped-inverse.md](shaped-inverse.md) give

$$
 \frac{|\zeta_J(ax)|}{\sqrt{I_B}}
 \le\operatorname{poly}(a)e^{aq_*\operatorname{Re}
 \sqrt{\beta^2-\beta x+j^2/4}},
 \qquad Q(\theta)\le\operatorname{poly}(a)I_B^{-1}.
 \tag{5}
$$

Since \(|s_0|\le\sqrt{Q(\theta)}\mathcal N(f,s_0)\), equations (4)–(5) imply

$$
 \boxed{
 |\phi_J(ax)|
 \le\operatorname{poly}(a)
 e^{aq_*\operatorname{Re}\sqrt{\beta^2-\beta x+j^2/4}}
 \mathcal N(f,s_0).
 }
 \tag{6}
$$

This retains the exact Hilbert energy dependence. There is no coefficient norm in (6). Nonzero rows are entire in \(E\); the scalar row has the already controlled entire-plus-square-root form. The retained source and the complex ellipses below are separated from its cut at zero.

## Uniform replacement of the actual weight

Normalize \(\mathcal N(f,s_0)=1\). Write

$$
 v(E)=v_{\beta a}(E),\qquad
 q_{\beta,J}(E)=v(E)+\delta_J(E),\qquad
 |\delta_J(E)|\le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\beta a}.
 \tag{7}
$$

On the target, \(q_{\beta,J}\) and \(v\) are uniformly positive and comparable. Define the retained-source residuals

$$
 \begin{aligned}
 \mathcal A_J(y)
 &=\phi_J(y)-
 \frac{q_{\beta,J}(y)}{D_a(\xi(y/a))}
 \Pi_n\!\left(D_a\frac{\phi_J}{q_{\beta,J}}\right)(\xi(y/a)),\\
 \mathcal A_J^{\rm raw}(y)
 &=\phi_J(y)-
 \frac{v(y)}{D_a(\xi(y/a))}
 \Pi_n\!\left(D_a\frac{\phi_J}{v}\right)(\xi(y/a)).
 \end{aligned}
 \tag{8}
$$

All divisions in the projected functions are on the target. On the retained source \(\epsilon_0a<y\le\kappa a\), the denominator is also nonzero. The actual transport identity expresses the complete augmented functional through the first residual, the retained low-block term, and \(6s_0\).

Put

$$
 f_\beta(x)=4\pi[\sqrt{\beta(\beta-x)}-\beta],\qquad
 \Phi_\beta(x)=4\pi\sqrt x+f_\beta(x),\qquad
 g(x)=\operatorname{arcosh}\frac{c-x}{d}.
 \tag{9}
$$

Every growing root of \(D_a\) is at or to the right of \(p_0\). Its finite-degree factor is uniformly nonsingular on the real source and target. Hence

$$
 \sup_{u\in[-1,1]}
 \left|\frac{D_a(u)}{D_a(\xi(x))}\right|
 \le\operatorname{poly}(a),
 \qquad \epsilon_0\le x\le\kappa.
 \tag{10}
$$

The Legendre kernel has the bound
\(\operatorname{poly}(a)e^{ng(x)}\).
On the real target, (6) and the raw window asymptotic give

$$
 \left|\frac{\phi_J(ax)}{v(ax)}\right|
 \le\operatorname{poly}(a)
 e^{a(4\pi\beta+\chi_*)},
 \tag{11}
$$

uniformly for \(|j|\le\kappa\), where

$$
 \chi_*=
 q_*\sqrt{\beta(\beta-z)+\kappa^2/4}
 -4\pi\sqrt{\beta(\beta-z)}
 =.19897767703\ldots .
 \tag{12}
$$

The difference in (8) consists of the source factor \(\delta_J(y)\), and the target reciprocal difference
\(q_{\beta,J}^{-1}-v^{-1}=-\delta_J/(q_{\beta,J}v)\).
Using (7), (10), and (11), their full-source rates are bounded respectively by

$$
 \begin{aligned}
 L_1&=4\pi\sqrt\kappa+(\lambda+2\rho_0)g(\kappa)+\chi_*
 =5.54615568627\ldots,\\
 L_2&=\Phi_\beta(\kappa)+(\lambda+2\rho_0)g(\kappa)
       -f_\beta(z)+\chi_*
 =6.86875254902\ldots .
 \end{aligned}
 \tag{13}
$$

The source phases are maximized at \(\kappa\): the derivative of
\(\Phi_\beta+(\lambda+2\rho_0)g\) is positive on the retained interval, as in the transport proof, and the same is true with \(\Phi_\beta\) replaced by \(4\pi\sqrt x\).
The all-spin MWK bounds give the scalar entropy upper envelope used here. Their scalar \(CaE\) factor and the integrable spin-edge measures retain all prefactors with polynomial cost. The full MWK remainder and unit atom obey the same bounds.

Thus the following is a bound for the actual augmented unit sphere:

$$
 \boxed{
 \sup_{\mathcal N(f,s_0)=1}
 \left|
 \sum_J\int_{\epsilon_0a<y\le\kappa a}
 (\mathcal A_J-\mathcal A_J^{\rm raw})(y)\,d\sigma_J(y)
 \right|
 \le e^{(6.869+o(1))a}.
 }
 \tag{14}
$$

Only real-axis tail estimates were used. Equation (14) does not analytically continue the generally nonabsolutely convergent tail integral \(RW\) to complex energies.

## Scalar action cancellation on a zero-free ellipse

The limitation is already visible in the scalar row, so suppress \(J=0\). Let

$$
 \xi=\cosh(\varrho+i\vartheta),\qquad
 0<\varrho<g_\kappa:=g(\kappa)=\operatorname{arcosh}p_0
 =2.11374823092\ldots .
 \tag{15}
$$

The scaled ellipse has left endpoint \(c-d\cosh\varrho>\kappa\) and right endpoint \(c+d\cosh\varrho<\beta\). The local zero theorem in [wide-zero.md](wide-zero.md) puts it inside a zero-free region for the raw window. Its fixed-order complex asymptotic therefore gives, uniformly on this fixed ellipse,

$$
 v(ax)=aC_\beta(x)
 e^{4\pi a[\sqrt{\beta(\beta-x)}-\beta]}(1+O(a^{-1})),
 \qquad \inf|C_\beta(x)|>0.
 \tag{16}
$$

The nonzero amplitude also follows from the zero theorem and the locally uniform normalized asymptotic. For the scalar response, (4) consequently implies

$$
 \left|\frac{\phi_0(ax)}{v(ax)}\right|
 \le\operatorname{poly}(a)
 \exp\!\left[
 4\pi\beta a+(q-4\pi)a
 \operatorname{Re}\sqrt{\beta(\beta-x)}
 \right].
 \tag{17}
$$

Thus the two main complex actions cancel exactly at coefficient \(4\pi\). The residual scale is \(e^{4\pi\beta a}\), before rational approximation.

For a real root \(\zeta\ge p_0\), its distance to the ellipse in (15) is maximized at the left endpoint. Indeed, with \(u=\cosh\varrho\) and \(r=\cos\vartheta\),

$$
 |\zeta-\xi|^2=\zeta^2+u^2-1+r^2-2\zeta u r,
 \tag{18}
$$

whose maximum on \([-1,1]\) is \((\zeta+u)^2\).
The same applies to the turning factors. Up to a fixed polynomial prefactor, the maximum modulus of \(D_a\) on the ellipse is therefore \(|D_a(-\cosh\varrho)|\).

Legendre coefficient decay on (15), followed by source extrapolation, gives the scalar coefficient-majorant rate

$$
 R_{\rm ell}(\varrho)
 =
 R_0+
 \frac na(g_\kappa-\varrho)
 +\frac1a\log\left|
 \frac{D_a(-\cosh\varrho)}{D_a(-p_0)}
 \right|
 +(q-4\pi)H(\varrho)+o(1),
 \tag{19}
$$

where

$$
 H(\varrho)=\sqrt{\beta(\beta-c+d\cosh\varrho)}.
 \tag{20}
$$

For completeness, analyticity bounds the degree-\(\ell\) Legendre coefficient by
\(\operatorname{poly}(\ell)e^{-\ell\varrho}\) times the ellipse maximum. At a source point, \(|P_\ell(\xi(x))|\le e^{\ell g(x)}\). Summing through \(n\) gives the extrapolation term in (19). The full-source maximum occurs at \(\kappa\), because \(\Phi_\beta+ng/a\) is increasing and the growing denominator factors decrease as \(x\) increases. The finite factor changes only a polynomial prefactor. The direct source term in (8) has rate at most \(R_0+(q-4\pi)H(g_\kappa)\).

## The actual denominator does not close this majorant

Define the denominator contribution in (19) by

$$
 B_a(\varrho)=
 \frac na(g_\kappa-\varrho)
 +\frac1a\log\left|
 \frac{D_a(-\cosh\varrho)}{D_a(-p_0)}
 \right|.
 \tag{21}
$$

It vanishes exactly at \(\varrho=g_\kappa\). If \(\zeta_{i,a}>p_0\) are the actual Padé roots, then

$$
 B_a'(\varrho)=
 -\frac na+
 \frac{\sinh\varrho}{a}
 \left[
 \sum_{i=1}^m\frac1{\zeta_{i,a}+\cosh\varrho}
 +\frac K{p_0+\cosh\varrho}
 \right]+O(a^{-1}).
 \tag{22}
$$

The finite factor is uniformly nonsingular over the relevant real left endpoints, so its logarithmic derivative contributes only \(O(a^{-1})\). Since

$$
 \frac{\sinh\varrho}{p_0+\cosh\varrho}
 \le\frac{\sqrt{p_0^2-1}}{2p_0},
 \tag{23}
$$

equation (22) gives

$$
 B_a'(\varrho)
 \le
 -\left[
 .2272-.2271\frac{\sqrt{4.2^2-1}}{8.4}
 \right]+o(1)
 =-.11691549223\ldots+o(1).
 \tag{24}
$$

In particular,

$$
 B_a(\varrho)\ge(.1169+o(1))(g_\kappa-\varrho).
 \tag{25}
$$

For the unaugmented response, first take a fixed \(q>4\pi\), then let \(q\downarrow4\pi\). Equations (19)–(25) show that the infimum of this direct ellipse majorant is exactly \(R_0\), approached as \(\varrho\uparrow g_\kappa\). The fixed augmented value \(q_*\) adds a small positive term; it cannot improve the result.

The first raw zero beyond the turning point is at \(\xi=p_0+O(a^{-2})\), hence at \(t_1=O(a^{-2})>0\). The Padé roots are strictly to its right, while the turning factor vanishes at \(p_0\), not at that actual zero. The exceptional factor \(L_a\) contains only the two small origin-region zeros and the nonreal zeros, so it does not vanish at this real zero above the turning point. For the determinant factor, the coefficientwise limit already displayed in [window-block-transport.md, equation (16)](window-block-transport.md) is \(\mathcal P_0(t)=(t-1)H_0(t)\), with \(H_0(0)=1\). Therefore \(\mathcal P_\Lambda(t_1)\to-1\), which proves nonvanishing here without extending the separate argument on \(-1<t<0\). Thus the generic quotient still has this nearest pole unless its numerator has an additional zero there. Extending a zero-free ellipse by \(O(a^{-2})\) cannot create a positive exponential attenuation. The small residue produced by \(t^K\) is not used by the direct ellipse estimate.

## Scope

The low block retained in the actual source has augmented rate below \(5\), and the separate fixed six-anchor term has rate below \(4.524\). These remain smaller than both the cap and the error in (14). The unresolved part is the raw retained-source residual in (8).

Equations (6) and (14) give a uniform interface on the actual augmented energy sphere. Equations (19)–(25) show why the direct zero-free ellipse argument, even with the actual rational denominator, does not prove the needed contraction: its best displayed rate exceeds the cap by \(0.78229271562\ldots\).

This failure does not exclude a proof that retains pole residues, cancellations in the source integral, or stronger correlations imposed by the full kernel. No arbitrary Stieltjes representation for \(\phi\), no coefficient-\(\ell^1\) normalization, and no actual-energy lower obstruction is asserted.
