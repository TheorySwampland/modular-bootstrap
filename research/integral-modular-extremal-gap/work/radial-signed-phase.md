# Signed phase representation of the macroscopic radial source

The genuine radial residue sequence has an exact phase-difference form. After passing to the strictly increasing phase of the full Bessel window, the complete signed source becomes an absolutely convergent sum of paired oscillatory integrals. Each pair vanishes separately at \(\gamma=\beta\). This preserves the reproduction cancellation that is lost by the reference-root modulus bound.

The result below gives an explicit signed asymptotic phase problem for the remaining macroscopic interval. It does not prove a new source cap in that interval. The actual Padé denominator remains in every formula; no continuous approximation to its zero distribution is assumed.

The [entry](../ENTRY.md) was read in full. The inputs are the actual ratio and convergent projected residue expansion in [radial-ratio-residue.md](radial-ratio-residue.md), the positive determinant polynomial in [resolvent-orthogonality.md](resolvent-orthogonality.md), and the unchanged source interface in [radial-contour-source.md](radial-contour-source.md). The Bessel cross product and Hankel expansion used below are recorded in [DLMF §10.5](https://dlmf.nist.gov/10.5) and [DLMF §10.17](https://dlmf.nist.gov/10.17).

## The exact increasing window phase

For a scale \(H>0\) and \(E>H\), write

$$
 \begin{gathered}
 \lambda_H=4\pi H,\qquad
 t_H=E/H-1,\qquad z_H=\lambda_H\sqrt{t_H},\\
 d_{33}(\lambda)=I_{33}(\lambda)-I_{34}(\lambda),
 \qquad C(\lambda)=\lambda^{33}/d_{33}(\lambda),\\
 \alpha(\lambda)=
 \frac{I_{33}(\lambda)-I_{34}(\lambda)}
      {I_{32}(\lambda)-I_{33}(\lambda)},\\
 A_\lambda(t)=1-\alpha(\lambda)t^{33},\qquad
 N_\lambda(t)=\alpha(\lambda)-t^{33}
             -66\alpha(\lambda)\lambda^{-1}t^{32}.
 \end{gathered}
 \tag{1}
$$

Use the exact Hankel companion

$$
 \begin{aligned}
 \mathcal H_H^+(E)
 &=C(\lambda_H)
 \left[
 -N_{\lambda_H}(t_H)
       \frac{H_{33}^{(1)}(z_H)}{z_H^{33}}
 +\lambda_H A_{\lambda_H}(t_H)
       \frac{H_{34}^{(1)}(z_H)}{z_H^{34}}
 \right],\\
 \mathcal H_H^-(E)&=\overline{\mathcal H_H^+(E)}
 \qquad(E>H).
 \end{aligned}
 \tag{2}
$$

Its real part is precisely the entire interior formula \(\widetilde v_H(E)\), continued to \(E>H\). Let \(Y_H(E)\) be its imaginary part. Thus

$$
 \mathcal H_H^+(E)
 =\widetilde v_H(E)+iY_H(E)
 =M_H(E)e^{i\theta_H(E)} .
 \tag{3}
$$

The amplitude \(M_H\) is strictly positive. The phase can be chosen continuously so that it increases from \(-\pi/2\) to \(+\infty\) as \(E\) runs from \(H\) to \(+\infty\).

Here is the exact monotonicity calculation. With
\[
Z^J=(J_{33}(z)/z^{33},\,\lambda J_{34}(z)/z^{34})^{\mathsf T},
\qquad
Z^Y=(Y_{33}(z)/z^{33},\,\lambda Y_{34}(z)/z^{34})^{\mathsf T},
\]
the adjacent-order Bessel cross product gives

$$
 \det(Z^J,Z^Y)=-\frac{2\lambda}{\pi z^{68}} .
 \tag{4}
$$

The exact coefficient row \(U_0=(-N,A)\) and its energy derivative row \(V_E\) satisfy the already proved identity

$$
 \det(U_0,V_E)
 =-\frac{2\pi H_\lambda(t)}t,
 \qquad
 H_\lambda(t)\ge c(1+t)^{67}>0
 \quad(t\ge0)
 \tag{5}
$$

for all sufficiently large \(H\). Consequently

$$
 \boxed{
 \begin{aligned}
 \widetilde v_HY_H'-\widetilde v_H'Y_H
 &=\frac{4\lambda_H C(\lambda_H)^2
               H_{\lambda_H}(t_H)}
          {t_Hz_H^{68}}>0,\\
 \theta_H'(E)
 &=\frac{4\lambda_H C(\lambda_H)^2
               H_{\lambda_H}(t_H)}
          {t_Hz_H^{68}M_H(E)^2}>0 .
 \end{aligned}
 }
 \tag{6}
$$

This also proves that \(\mathcal H_H^+\) has no zero on the open real interval \(E>H\): otherwise its real and imaginary parts would vanish simultaneously, contrary to (6). Near \(E=H\), the leading \(Y_{34}\) term in (2) is negative and diverges, while \(\widetilde v_H(H)>0\) for large \(H\). The chosen phase therefore starts at \(-\pi/2\). Its divergence to \(+\infty\) follows from the large-argument Hankel expansion.

Fix

$$
 \begin{gathered}
 \beta=\frac9{25},\quad z=\frac7{25},\quad
 c=\frac{51}{200},\quad d=\frac1{40},\quad
 p_0=\frac{\beta-c}{d}=\frac{21}{5},\\
 B=\beta a,\qquad G=\gamma a,\qquad z<\gamma<\beta .
 \end{gathered}
 \tag{7}
$$

For \(p>p_0\), put

$$
 \vartheta_{\eta,a}(p)
 =\theta_{\eta a}(a(c+dp)),
 \qquad
 \mathcal M_{\eta,a}(p)
 =M_{\eta a}(a(c+dp)),
 \qquad \eta\in\{\gamma,\beta\}.
 \tag{8}
$$

If \(p_{j,a}\) are the complete positive zeros of \(\widetilde v_B\) in increasing order, the phase quantization is exact:

$$
 \boxed{
 \vartheta_{\beta,a}(p_{j,a})
 =\pi\left(j-\frac12\right),
 \qquad j=1,2,\ldots .
 }
 \tag{9}
$$

## The genuine residue is a phase difference

The residue in the ratio \(\mathcal R_{\gamma,a}(\xi)=\widetilde v_G(a(c+d\xi))/\widetilde v_B(a(c+d\xi))\) is

$$
 r_{\gamma,j,a}
 =\frac{\widetilde v_G(a(c+dp_{j,a}))}
        {ad\,\widetilde v_B'(a(c+dp_{j,a}))}.
 \tag{10}
$$

At a zero in (9), write \(\Delta\vartheta=\vartheta_{\gamma,a}-\vartheta_{\beta,a}\). Then
\[
\cos\vartheta_{\gamma,a}
=-\sin\vartheta_{\beta,a}\sin\Delta\vartheta,
\qquad
\partial_p\widetilde v_B
=-\mathcal M_{\beta,a}\sin\vartheta_{\beta,a}
                         \vartheta_{\beta,a}' .
\]
The signs cancel exactly. Hence

$$
 \boxed{
 r_{\gamma,j,a}
 =
 \frac{\mathcal M_{\gamma,a}(p_{j,a})}
      {\mathcal M_{\beta,a}(p_{j,a})}
 \frac{\sin\!\left(
       \vartheta_{\gamma,a}(p_{j,a})
       -\vartheta_{\beta,a}(p_{j,a})\right)}
      {\vartheta_{\beta,a}'(p_{j,a})}.
 }
 \tag{11}
$$

All factors outside the sine are positive. Equation (11) retains the genuine sign correlation over the entire positive spectrum. In particular, the sine is identically zero at \(\gamma=\beta\), before any summation or estimate.

It also matches the previously constructed positive resolvent to first order. Differentiating (11) at \(\gamma=\beta\), at a fixed \(\beta\)-node, gives

$$
 \left.\partial_\gamma r_{\gamma,j,a}\right|_{\gamma=\beta}
 =
 \frac{\left.\partial_\eta
        \vartheta_{\eta,a}(p_{j,a})\right|_{\eta=\beta}}
      {\vartheta_{\beta,a}'(p_{j,a})}
 =(p_{j,a}-q_a)h_{j,a}.
 \tag{12}
$$

The final equality is the exact zero-velocity residue theorem, with \(h_{j,a}>0\) and \(q_a=93/5+O(a^{-1})\). Thus the one-sign-change resolvent is the linearized phase mismatch, while finite macroscopic displacement retains its full sine.

## Complete signed source coefficient

Keep exactly the denominator and projection degree of the actual transport:

$$
 \begin{gathered}
 D_a(\xi)=L_a(\xi)\mathcal P_\Lambda(t(\xi))
                  t(\xi)^KQ_{m,a}(\xi),\\
 t(\xi)=\frac{c+d\xi}{\beta}-1,\qquad
 m=\lfloor .227a\rfloor,\qquad
 K=\lfloor10^{-4}a\rfloor,\\
 n=m+\deg L_a+2K+68,\qquad
 n-\deg D_a\ge K.
 \end{gathered}
 \tag{13}
$$

Let

$$
 \begin{gathered}
 \sigma_a=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
                  -\delta_{(\kappa a,0)},\qquad
 \kappa=\frac3{20},\qquad
 \epsilon_0=10^{-3},\\
 \sigma_{>,a}=\mathbf1_{E>\epsilon_0a}\sigma_a,\qquad
 \xi(E/a)=\frac{E/a-c}{d},\\
 \mathcal K_{n}(p,\xi)
 =\frac1{\xi-p}
   -\Pi_n\!\left(\frac1{\,\cdot-p}\right)(\xi).
 \end{gathered}
 \tag{14}
$$

Define a scalar coefficient using the full signed source:

$$
 \mathcal S_a(p)=
 \sum_J\int
 \frac{v_{\beta a}(E)}
      {D_a(\xi(E/a))}
 \mathcal K_n(p,\xi(E/a))
 \,d\sigma_{>,a,J}(E).
 \tag{15}
$$

Every physical row and the prescribed unit atom remain in (15). The exact projected residue expansion gives

$$
 \boxed{
 \mathcal B_{\gamma,a}
 :=
 \sum_J\int
 v_{\beta a}(E)\,
 \mathscr L_a\mathcal R_{\gamma,a}(\xi(E/a))
 \,d\sigma_{>,a,J}(E)
 =
 \sum_{j\ge1}
 r_{\gamma,j,a}D_a(p_{j,a})\mathcal S_a(p_{j,a}).
 }
 \tag{16}
$$

The series is absolutely convergent at every sufficiently large fixed \(a\). Finite exceptional principal parts and constants have already been removed exactly by the polynomial projection. There is no entire remainder in (16).

For later use, the coefficient in (15) is smooth on \((p_0,\infty)\), remains bounded at \(p_0\), and satisfies

$$
 \mathcal S_a(p)=O_a(p^{-n-2})
 \qquad(p\longrightarrow\infty).
 \tag{17}
$$

Indeed, expanding \(1/(\xi-p)\) at infinity, ordinary degree-\(n\) projection removes all terms through \(p^{-n-1}\). The retained source is compact, so the expansion and any fixed number of derivatives can be integrated term by term.

## Exact paired phase integral

Put

$$
 f_{\gamma,a}(p)=
 \frac{\mathcal M_{\gamma,a}(p)}
      {\mathcal M_{\beta,a}(p)}
 D_a(p)\mathcal S_a(p)
 \sin\!\left(\vartheta_{\gamma,a}(p)
             -\vartheta_{\beta,a}(p)\right).
 \tag{18}
$$

Equations (11) and (16) give
\[
\mathcal B_{\gamma,a}
=\sum_{j\ge1}
\frac{f_{\gamma,a}(p_{j,a})}
     {\vartheta_{\beta,a}'(p_{j,a})}.
\]
Change variables \(u=\vartheta_{\beta,a}(p)\), and extend
\[
\mathfrak f_{\gamma,a}(u)
=\frac{f_{\gamma,a}(p(u))}
       {\vartheta_{\beta,a}'(p(u))}
\]
by zero for \(u\le-\pi/2\). Once \(K\ge68\), this function belongs to \(W^{2,1}(\mathbb R)\).

To check the only endpoint issues, write \(t=t_B\). At \(p\downarrow p_0\), the exact integer-order Bessel expansions give

$$
 \mathcal M_{\beta,a}(p)\asymp_a t^{-34},
 \qquad
 \vartheta_{\beta,a}'(p)\asymp_a t^{33},
 \qquad
 \vartheta_{\beta,a}(p)+\frac\pi2\asymp_a t^{34}.
 \tag{19}
$$

For fixed \(\gamma<\beta\), the \(\gamma\)-companion is smooth and nonzero there, and \(D_a(p)=O_a(t^K)\). Thus \(\mathfrak f_{\gamma,a}\) has order at least \((u+\pi/2)^{(K+1)/34}\). The differentiated expansions give two integrable derivatives when \(K\ge68\); the higher-order logarithmic terms in the integer-order \(Y\)-expansion do not alter this conclusion.

At infinity, the amplitude ratio is bounded, \(\vartheta_{\beta,a}'(p)\asymp_a p^{-1/2}\), and (13), (17) give \(f_{\gamma,a}(p)=O_a(p^{-K-2})\). Since \(p\asymp_a u^2\), the transformed function and its first two derivatives are integrable there as well.

Poisson summation on the shifted lattice \(\pi(\mathbb Z+1/2)\) now gives the exact formula

$$
 \boxed{
 \mathcal B_{\gamma,a}
 =\frac1\pi\sum_{k\in\mathbb Z}(-1)^k
 \int_{p_0}^{\infty}
 f_{\gamma,a}(p)e^{2ik\vartheta_{\beta,a}(p)}\,dp .
 }
 \tag{20}
$$

The series of Fourier integrals converges absolutely for each fixed \(a\), because the Fourier coefficients of a \(W^{2,1}\) function are \(O_a((1+k^2)^{-1})\). This assertion is not a uniform-in-\(a\) bound on their absolute sum; estimating that sum by its separate moduli would discard part of the desired cancellation.

Normalize the amplitude and full source coefficient by

$$
 \mathcal A_{\gamma,a}(p)=
 e^{-4\pi(\beta-\gamma)a}
 \frac{\mathcal M_{\gamma,a}(p)}
      {\mathcal M_{\beta,a}(p)},
 \qquad
 \mathcal T_a(p)=e^{4\pi\beta a}D_a(p)\mathcal S_a(p).
 \tag{21}
$$

Then the complete normalized raw source is

$$
 \boxed{
 \begin{aligned}
 e^{4\pi\gamma a}\mathcal B_{\gamma,a}
 ={}&\frac1{2\pi i}
 \sum_{k\in\mathbb Z}(-1)^k
 \int_{p_0}^{\infty}
 \mathcal A_{\gamma,a}(p)\mathcal T_a(p)\\
 &\quad\times
 \left[
 e^{\,i[\vartheta_{\gamma,a}(p)
                  +(2k-1)\vartheta_{\beta,a}(p)]}
 -
 e^{\,i[-\vartheta_{\gamma,a}(p)
                  +(2k+1)\vartheta_{\beta,a}(p)]}
 \right]\,dp .
 \end{aligned}
 }
 \tag{22}
$$

The pairing of the two exponentials is essential. At \(\gamma=\beta\), their exponents agree for every \(p\) and every \(k\), so each bracket is zero. Equation (22) therefore displays exact reproduction before taking an absolute value.

There is also a useful analytic expression for the same bracket. On the positive real spectrum,

$$
 \begin{aligned}
 &\mathcal A_{\gamma,a}
 \left[
 e^{i[\vartheta_{\gamma,a}+(2k-1)\vartheta_{\beta,a}]}
 -
 e^{i[-\vartheta_{\gamma,a}+(2k+1)\vartheta_{\beta,a}]}
 \right]\\
 &\qquad=
 e^{-4\pi(\beta-\gamma)a}
 \left[
 \frac{\mathcal H_G^+}{\mathcal H_B^+}
 -
 \frac{\mathcal H_G^-}{\mathcal H_B^-}
 \right]
 \left(\frac{\mathcal H_B^+}{\mathcal H_B^-}\right)^k .
 \end{aligned}
 \tag{23}
$$

All Hankel functions in (23) are evaluated at \(E=a(c+dp)\). Thus the sine multiplier is an exact difference of two relative Hankel quotients. Their complex continuations, rather than an absolute bound for the original meromorphic ratio, provide a possible contour input for a cancellation-preserving estimate.

## The macroscopic phase problem

On a fixed compact spectral interval \(p_0<p_1\le p\le p_2<\infty\), write \(x=c+dp\) and

$$
 S_\eta(p)=4\pi\sqrt{\eta(x-\eta)},\qquad
 t_\eta(p)=x/\eta-1,\qquad
 \alpha_0=\frac{67}{65}.
 \tag{24}
$$

Let

$$
 A_0(t)=1-\alpha_0t^{33},\qquad
 N_0(t)=\alpha_0-t^{33},\qquad
 H_0(t)=A_0(t)^2+tN_0(t)^2 .
 \tag{25}
$$

The fixed-order Hankel expansion, uniformly on this compact spectral interval, gives the phase modulo \(2\pi\):

$$
 e^{i\vartheta_{\eta,a}(p)}
 =
 e^{i[aS_\eta(p)-67\pi/4]}
 \frac{-N_0(t_\eta)-iA_0(t_\eta)/\sqrt{t_\eta}}
      {\sqrt{N_0(t_\eta)^2+A_0(t_\eta)^2/t_\eta}}
 \left(1+O(a^{-1})\right).
 \tag{26}
$$

The normalized amplitude has the positive limit

$$
 \mathcal A_{\gamma,a}(p)
 =
 \frac{\gamma}{\beta}
 \left(\frac{t_\gamma}{t_\beta}\right)^{-69/4}
 \sqrt{\frac{H_0(t_\gamma)}{H_0(t_\beta)}}
 \left(1+O(a^{-1})\right).
 \tag{27}
$$

In particular, the macroscopic displacement enters (22) through the explicit phase actions

$$
 \boxed{
 \Psi_{\gamma,k}^{\pm}(p)
 =\pm S_\gamma(p)+(2k\mp1)S_\beta(p),
 \qquad k\in\mathbb Z .
 }
 \tag{28}
$$

Every one of these Bessel phase actions has nonzero derivative on the positive real spectrum. Indeed,

$$
 S_\eta'(p)=
 2\pi d\sqrt{\frac{\eta}{x-\eta}},
 \qquad
 0<S_\gamma'(p)<S_\beta'(p)
 \quad(x>\beta,\ \gamma<\beta).
 \tag{29}
$$

For example, the basic phase difference \(S_\gamma-S_\beta\) decreases strictly, crosses zero at \(x=\gamma+\beta\), and has the exact node-to-node leading increment

$$
 \Delta(\vartheta_{\gamma,a}-\vartheta_{\beta,a})
 =
 \pi\left[
 \sqrt{\frac{\gamma(x-\beta)}
            {\beta(x-\gamma)}}-1
 \right]+O(a^{-1})
 \tag{30}
$$

between neighboring \(\beta\)-zeros in a compact macroscopic spectral interval. This is a signed rotation law for the actual residues, not a freely chosen alternating sequence.

The actual polynomial \(Q_{m,a}\) inside \(\mathcal T_a\) supplies further sign changes, which cannot be replaced by a root-modulus envelope in (22). The source coefficient also remains explicit. Write \(u(E)=-\xi(E/a)>1\), and define
\[
\begin{aligned}
\mathcal C_{a,+}(p)
&=\sum_J\int
\frac{v_{\beta a}(E)P_{n+1}(u(E))}
     {D_a(\xi(E/a))(p+u(E))}
\,d\sigma_{>,a,J}(E),\\
\mathcal C_{a,0}(p)
&=\sum_J\int
\frac{v_{\beta a}(E)P_n(u(E))}
     {D_a(\xi(E/a))(p+u(E))}
\,d\sigma_{>,a,J}(E),\\
\mathfrak C_a(p)
&=\mathcal C_{a,+}(p)
 +\frac{Q_{n+1}^{\mathrm{Leg}}(p)}
        {Q_n^{\mathrm{Leg}}(p)}\mathcal C_{a,0}(p).
\end{aligned}
\]
The exact pole kernel gives
\[
\mathcal S_a(p)=(-1)^n(n+1)Q_n^{\mathrm{Leg}}(p)\mathfrak C_a(p).
\]
Here \(Q_n^{\mathrm{Leg}}\) is the Legendre function of the second kind, distinct from the Padé polynomial. The only \(p\)-dependence in the two source integrals is their Cauchy factor \((p+u(E))^{-1}\), but their full signed measures are retained.

To state the associated complex phase problem, define the actual logarithmic derivative

$$
 q_a'(\zeta)=
 \frac1a\frac{Q_{m,a}'(\zeta)}{Q_{m,a}(\zeta)}
 =\frac1a\sum_{\ell=1}^{m}
       \frac1{\zeta-\zeta_{\ell,a}},
 \tag{31}
$$

where \(\zeta_{\ell,a}>p_0\) are its actual roots. Away from the real cut, the turning factor contributes \((K/a)(\zeta-p_0)^{-1}\), while the large-degree Legendre expansion contributes \(-(n/a)(\zeta^2-1)^{-1/2}+O(a^{-1})\) to the normalized logarithmic derivative; see [DLMF §14.15(iii)](https://dlmf.nist.gov/14.15.iii) and its [complex continuation](https://dlmf.nist.gov/14.26). For each fixed alias \(k\), and retaining the source prefactor explicitly, the two corresponding leading stationary equations are

$$
 \boxed{
 q_a'(\zeta)
 +\frac{K/a}{\zeta-p_0}
 -\frac{n/a}{\sqrt{\zeta^2-1}}
 +\frac1a\frac{\mathfrak C_a'(\zeta)}{\mathfrak C_a(\zeta)}
 +i\left[
 \pm\frac{2\pi d\sqrt\gamma}{\sqrt{c+d\zeta-\gamma}}
 +(2k\mp1)
       \frac{2\pi d\sqrt\beta}{\sqrt{c+d\zeta-\beta}}
 \right]=0 .
 }
 \tag{32}
$$

The square-root branches are continued from \(p>p_0\). Bounded-degree factors and the normalized Hankel amplitude contribute only \(O(a^{-1})\) on compact sets avoiding their zeros. The source term in (32) is displayed explicitly; no smallness of its relative derivative is assumed near a possible zero. Thus (32) identifies the leading oscillatory competition without replacing the full source by a scalar atom.

Equation (32) makes the unresolved phase question concrete: the roots of the actual \(Q_{m,a}\), the turning factors, the Legendre decay, and the paired Bessel actions must be controlled together. The absence of a stationary point for the Bessel action alone does not justify integration by parts uniformly through the degree-\(m\) polynomial. A bound on the sum over aliases must also be uniform in \(a\); the fixed-\(a\) Fourier convergence after (20) does not supply its exponential rate.

The \(O(a^{-1})\) expansions (26)--(27) identify these actions but are insufficient by themselves for an exponentially small source estimate. The exact formula (22), or its analytic form (23), must be retained when estimating a cancellation of exponential accuracy. In particular, a continuous surrogate for \(Q_{m,a}\), or an algebraic relative approximation to the source coefficient, cannot be substituted without a corresponding error estimate at that accuracy.

## Return to the actual source

For every fixed compact \(\Gamma\Subset(z,\beta)\), the established physical energy normalization is \(Q_B(\mathbf1_{\Omega_B}V_{\gamma a})=e^{-8\pi\gamma a+O(\log a)}\), uniformly in \(\gamma\in\Gamma\). The unchanged actual-to-raw interface gives

$$
 \begin{aligned}
 \frac{|\langle \mathbf1_{\Omega_B}V_{\gamma a},
                    h_a^{\mathrm B}\rangle|}
      {\sqrt{Q_B(\mathbf1_{\Omega_B}V_{\gamma a})}}
 \le{}&
 \operatorname{poly}(a)
      e^{4\pi\gamma a}|\mathcal B_{\gamma,a}|\\
 &+e^{(6.869+o(1))a}+e^{(5+o(1))a}.
 \end{aligned}
 \tag{33}
$$

Thus a strict cap for the paired phase expression (22) would be a genuine actual-energy source bound, with the full MWK remainder, all physical spins, the atom, the two replacement errors, and the low block included. The representation introduces no extra inverse-energy estimate and no analytic continuation of a discarded physical tail.

The [modulus barrier](radial-modulus-barrier.md) explains why a contour change combined with the previous reference-root absolute bound cannot settle the neighborhood below \(\beta\). Equations (11), (22), and (32) instead preserve the exact sign and reproduction structure. They leave a specific oscillatory Padé phase problem for the remaining middle interval, rather than asserting a source obstruction or a new discrete integral gap.
