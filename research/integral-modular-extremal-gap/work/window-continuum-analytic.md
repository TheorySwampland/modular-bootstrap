# A polynomial certificate for a continuum-window dual

Signed combinations of true Bessel windows can be verified with linearly many interpolation nodes, even when their target values involve severe cancellation. The analytic remainder bound depends on the energy-weighted coefficient norm, not on an assumed conditioning of the window basis.

Keep

$$
 \kappa=\frac3{20},\qquad
 \beta=\frac9{25},\qquad
 s=\frac{13}{50},\qquad z=\frac{27}{100},
 \qquad R_*=4\pi\sqrt\beta=7.5398223686\ldots.
 \tag{1}
$$

Let $\gamma_i\in[3/10,\beta]$ be any finite collection of real scales, and use the original fixed-order $\nu=32$ windows:

$$
 V_c(E)=\sum_i c_i v_{\gamma_i a}(E),\qquad
 T_a=\sum_i|c_i|e^{-4\pi\gamma_i a}.
 \tag{2}
$$

The coefficients, their number, and the scales may depend on $a$. Assume $T_a>0$. There are separate Chebyshev interpolants $P_S,P_T$, in the scaled energy $x=E/a$, with degrees

$$
 n_S=\left\lceil\frac{38}{25}a\right\rceil,
 \qquad
 n_T=\left\lceil\frac{16}{25}a\right\rceil,
 \tag{3}
$$

on $[0,\kappa]$ and $[s,z]$, respectively, such that the all-spin leading-source pairing and full target-box capacity satisfy

$$
 \begin{aligned}
 |I_a(V_c)-I_a(P_S)|&\le
 \operatorname{poly}(a)T_a e^{7.506a},\\
 |C_a(V_c)-C_a(P_T)|&\le
 \operatorname{poly}(a)T_a e^{7.485a}.
 \end{aligned}
 \tag{4}
$$

Here

$$
 I_a(F)=\sum_J\int_{0<E\le\kappa a}F(E/a)\,
                   d\mu^{(1)}_{a,J}(E),
 \tag{5}
$$

$$
 C_a(F)=\sum_J\int_{sa}^{za}
             \frac{H_{a,J}(E)}4\,|F(E/a)|\,d\omega_J(E),
 \tag{6}
$$

with every physical row included in (6). In (4), $I_a(V_c)$ and $C_a(V_c)$ mean the original energy function $E\mapsto V_c(E)$; equivalently, apply (5)–(6) to $x\mapsto V_c(ax)$. The leading source is the exact denominator-one MWK measure, not its exponential approximation.

All polynomial powers and constants in (4) are independent of the coefficient vector and its dimension. Since $R_*>7.539$, both errors are exponentially below the desired root-energy threshold. This gives a rigorous polynomial reduction for a candidate signed dual. It does not itself exhibit a combination whose source exceeds its full-box capacity.

## Uniform entire bound

On the real source and target intervals, every energy lies below every window scale. The interior formula for $v_{\gamma a}(ax)$ therefore agrees there with its entire continuation in $x$. The continuation is used only for approximation estimates; it is not substituted for the physical compact-seed formula at high real energy.

For fixed integer $r\ge0$, the integral representation of the entire quotient gives

$$
 \left|\frac{I_r(w)}{w^r}\right|
 \le\frac{e^{|\operatorname{Re}w|}}{2^r r!}.
 \tag{7}
$$

For example, expand the exponential in

$$
 \frac{I_r(w)}{w^r}
 =\frac1{2^r\sqrt\pi\,\Gamma(r+\tfrac12)}
   \int_{-1}^1 e^{wt}(1-t^2)^{r-1/2}\,dt
 $$

to recover the Bessel series; taking absolute values proves (7). The fixed orders in the window are $32,33,34$.

The normalizing differences obey uniformly for $\gamma\in[3/10,\beta]$

$$
 d_r(4\pi\gamma a)
 =\operatorname{poly}(a)^{-1}e^{4\pi\gamma a}
 \quad(r=32,33),
 \tag{8}
$$

with positive leading constants. Consequently, on each fixed compact complex set,

$$
 |v_{\gamma a}(ax)|
 \le C a^{36}
 \exp\left[
 4\pi a\,\operatorname{Re}\sqrt{\gamma(\gamma-x)}
 -4\pi\gamma a
 \right].
 \tag{9}
$$

The principal square root has nonnegative real part. Formula (7) removes every apparent singularity at $x=\gamma$. The power $36$ is a convenient common bound for the fixed-order quotient factors and the reciprocals in (8); its sharp value is irrelevant.

The right side of (9), after multiplication by $|c_i|$ and summation, is controlled by $T_a$ and the largest phase over $\gamma$. This largest phase is attained at $\gamma=\beta$, even for complex $x$. Indeed, for $x=u+iv$,

$$
 \left(\operatorname{Re}\sqrt{\gamma(\gamma-x)}\right)^2
 =\frac{\gamma}{2}
   \left(\sqrt{(\gamma-u)^2+v^2}+\gamma-u\right)
 \tag{10}
$$

is nondecreasing in $\gamma>0$. Both terms in its derivative are nonnegative. Thus

$$
 |V_c(ax)|
 \le C a^{36}T_a
 \exp\left[
 4\pi a\,\operatorname{Re}\sqrt{\beta(\beta-x)}
 \right].
 \tag{11}
$$

No bound on the cancellation ratio of the coefficients has entered (11).

## Exact ellipse maximum

Consider an interval $I=[l,r]$ with $r<\beta$, center $c=(l+r)/2$, and half-width $d=(r-l)/2$. Its Bernstein ellipse with logarithmic parameter $\rho>0$ is

$$
 x=c+d\cosh(\rho+i\theta).
 \tag{12}
$$

On this ellipse,

$$
 \max_\theta
 4\pi\,\operatorname{Re}\sqrt{\beta(\beta-x)}
 =:\Psi_I(\rho)
 =4\pi\sqrt{\beta\left(\beta-c+d\cosh\rho\right)}.
 \tag{13}
$$

The maximum occurs at the leftmost real point. For a direct proof, set $A=\beta-c>d$, $t=\cos\theta$, and $w=\beta-x$. Then

$$
 |w|^2
 =A^2+d^2\sinh^2\rho
   -2Ad\cosh\rho\,t+d^2t^2.
 $$

The derivative of $|w|+\operatorname{Re}w$ with respect to $t$ is

$$
 \frac{d^2t-Ad\cosh\rho}{|w|}-d\cosh\rho<0,
 \tag{14}
$$

where points with $w=0$ are handled by continuity. Since $(\operatorname{Re}\sqrt w)^2=(|w|+\operatorname{Re}w)/2$, this proves (13).

Equations (11)–(13) give the uniform ellipse bound

$$
 \max_{\mathcal E_{I,\rho}}|V_c(ax)|
 \le C_{I,\rho}a^{36}T_a e^{a\Psi_I(\rho)}.
 \tag{15}
$$

There is also an explicit finite-$a$ replacement for the prefactor in (15). Set $\lambda_i=4\pi\gamma_i a$ and

$$
 U_{I,\rho}=1+\frac{|c|+d\cosh\rho}{3/10},
 $$

$$
 K_{I,\rho}(a)=
 \max_i\sum_{r=32}^{33}
 \frac{e^{\lambda_i}}{d_r(\lambda_i)}
 \left[
  \frac{\lambda_i^r U_{I,\rho}^r}{2^r r!}
  +\frac{\lambda_i^{r+1}}{2^{r+1}(r+1)!}
 \right].
 \tag{15a}
$$

All denominators are positive for $\lambda_i>0$. Applying (7) separately to the compact seed's interior continuation and its Hankel transform gives

$$
 \max_{\mathcal E_{I,\rho}}|V_c(ax)|
 \le K_{I,\rho}(a)T_a e^{a\Psi_I(\rho)}.
 \tag{15b}
$$

Indeed, $|1-x/\gamma_i|\le U_{I,\rho}$ on the ellipse. The two terms in the brackets bound the factors multiplying $e^{|\operatorname{Re}(\lambda_i\sqrt{1-x/\gamma_i})|}$ in the two entire formulas. Thus (15b) holds for every positive $a$, with no asymptotic threshold. The finitely many Bessel differences in (15a) can be enclosed directly for a numerical certificate. Uniformly in the number and placement of scales, (8) gives $K_{I,\rho}(a)=O_{I,\rho}(a^{71/2})$, which is bounded by the $Ca^{36}$ used above for large $a$.

## Chebyshev certificate

Let $\mathcal I_{I,n}V_c$ be the degree-$n$ interpolant at the $n+1$ Chebyshev roots in $I$. The elementary analytic interpolation estimate and (15) give

$$
 \boxed{
 \|V_c(a\,\cdot)-\mathcal I_{I,n}V_c\|_{L^\infty(I)}
 \le
 \frac{4C_{I,\rho}a^{36}}{e^\rho-1}
 T_a\,e^{a\Psi_I(\rho)-n\rho}.
 }
 \tag{16}
$$

For a finite-$a$ certificate, replace $C_{I,\rho}a^{36}$ in (16) by the explicit $K_{I,\rho}(a)$ from (15a).

One proof expands in Chebyshev polynomials. The coefficient of order $k$ has absolute value at most twice the ellipse maximum times $e^{-k\rho}$. At the interpolation nodes, every higher Chebyshev mode aliases to a signed mode of degree at most $n$, or to zero; its interpolant has supremum at most one on $I$. Summing the tail therefore proves (16).

This is an estimate for the true signed Bessel combination, not for a fixed-order asymptotic replacement of its entries. It remains valid when the target values are exponentially smaller than the individual window values.

For the source interval $I_S=[0,\kappa]$, the exact leading MWK total mass has upper rate $4\pi\sqrt\kappa$. For the full target box, the all-spin entropy and cumulative reference-measure bounds give

$$
 \sum_J\int_{sa}^{za}\frac{H_{a,J}}4\,d\omega_J
 \le\operatorname{poly}(a)e^{4\pi\sqrt z\,a}.
 \tag{17}
$$

These estimates control the scalar origin and the integer spin edges through the established integrated bounds. Combining (16) with the positive weights in (5)–(6) yields

$$
 |I_a(V_c)-I_a(P_S)|
 \le\operatorname{poly}(a)T_a
 e^{a[4\pi\sqrt\kappa+\Psi_{I_S}(\rho_S)]
      -n_S\rho_S},
 \tag{18}
$$

$$
 |C_a(V_c)-C_a(P_T)|
 \le\operatorname{poly}(a)T_a
 e^{a[4\pi\sqrt z+\Psi_{I_T}(\rho_T)]
      -n_T\rho_T},
 \qquad I_T=[s,z].
 \tag{19}
$$

For (19), use $||F|-|P||\le|F-P|$; locating every zero of the true Bessel combination is unnecessary.

Take

$$
 \rho_S=2,\qquad \rho_T=3.
 \tag{20}
$$

The coarse strict inequalities

$$
 \begin{gathered}
 4\pi\sqrt\kappa<4.867,\qquad
 4\pi\sqrt z<6.530,\qquad
 \Psi_{I_S}(2)<5.679,\qquad
 \Psi_{I_T}(3)<2.875,\\
 R_*>7.539
 \end{gathered}
 \tag{21}
$$

follow from $3.14159<\pi<3.14160$, $\cosh2<3.763$, $\cosh3<10.068$, and rational squaring. With the degrees in (3), (18)–(19) have exponential rates strictly below

$$
 4.867+5.679-2(1.52)=7.506,
 \qquad
 6.530+2.875-3(0.64)=7.485,
 \tag{22}
$$

respectively. This proves (4). In particular, the sum of both analytic errors is at most $T_a e^{(R_*-0.03)a}$ for all sufficiently large $a$.

The degrees are sufficient verification degrees, not lower bounds on the number of windows required for a successful dual. Optimizing the ellipse gives descriptive thresholds about $1.49848a$ for the source and $0.61591a$ for the target; the rational choices (3) retain a strict margin.

## Certified node accuracy

If each interpolated node value is enclosed with absolute error at most $\varepsilon_I$, the induced polynomial error is at most $(2n+1)\varepsilon_I$. This crude bound follows directly from the discrete cosine coefficient formula: every nonconstant coefficient error is at most $2\varepsilon_I$.

Thus node errors can be incorporated into (18)–(19) after multiplication by the same source mass or target-box mass. For example, it is enough to ensure

$$
 (2n_S+1)\varepsilon_S\,
       \mu_L^{(1)}(\text{all rows})
 +(2n_T+1)\varepsilon_T
       \int_T H_a/4\,d\omega
 =o(T_a e^{R_*a}).
 \tag{23}
$$

After the normalization $T_a=1$, every individual term is bounded by a polynomial times a fixed exponential in $a$, by (9). The required extra precision for cancellation is therefore linear in $a$, apart from the precision needed to specify the coefficients themselves and an additional $\log N$ guard for summing $N$ terms. Exponentially fine real-energy sampling is not needed.

The remaining source integral of $P_S$ and the weighted absolute-polynomial integral of $P_T$ can be enclosed by ordinary certified quadrature or polynomial root subdivision. Such numerical enclosures are still required; interpolation alone does not evaluate them.

## Transfer to the actual dual

Let

$$
 G_c=\sum_i c_i\mathbf1_{\Omega_{\beta a}}V_{\gamma_i a},
 \qquad q_c=-RG_c.
 \tag{24}
$$

The uniform fixed-order exterior estimates give

$$
 \sqrt{Q(G_c)}\le\operatorname{poly}(a)T_a,\qquad
 |q_{c,J}(E)-V_c(E)|
 \le\operatorname{poly}(a)\sqrt E\,T_a
 \tag{25}
$$

on every relevant compact band. Therefore the target capacity error caused by replacing $q_c$ with $V_c$ has rate at most $4\pi\sqrt z<R_*$, and the corresponding leading-source pairing error has rate at most $4\pi\sqrt\kappa<R_*$. The accepted full-MWK remainder and prescribed atom also have inverse-energy rates below $R_*$.

Consequently, a sequence of coefficient vectors with a certified polynomial surplus

$$
 |I_a(P_S)|-C_a(P_T)
 \ge T_a e^{(R_*+\epsilon)a}
 \quad\text{for some fixed }\epsilon>0
 \tag{26}
$$

would give a whole-box actual inverse-energy obstruction, after the errors in (4), (23), and (25) are subtracted. No continuous Kloosterman-zeta evaluation is needed for this transfer. Equation (26) is a testable sufficient condition, not a result established in this note.

## Exact parameter filter

There is also an exact contour representation useful for designing signed coefficients. Suppose the parameters lie on a physical grid

$$
 B_i=B_*+ih,\qquad 0\le i\le N,
 \qquad B_i/a\in[3/10,\beta].
 \tag{27}
$$

Write $d_r(B)=I_r(4\pi B)-I_{r+1}(4\pi B)$ and define two exact polynomials

$$
 \mathcal P_r(Z)=\sum_{i=0}^N\frac{c_i}{d_r(B_i)}Z^i,
 \qquad r=\nu,\nu+1.
 \tag{28}
$$

For $E<\min_iB_i$, the generating function for $I_r$ gives

$$
 (Hf_{r,B})(E)
 =[\zeta^{r+1}]
   e^{2\pi B(\zeta+\zeta^{-1})-2\pi E\zeta^{-1}},
 $$

$$
 f_{r,B}(E)
 =[\zeta^{-r}]
   e^{2\pi B(\zeta+\zeta^{-1})-2\pi E\zeta^{-1}}.
 \tag{29}
$$

Set $Z(\zeta)=e^{2\pi h(\zeta+\zeta^{-1})}$. On any positively oriented circle $|\zeta|=R>0$, the true combination has the exact formula

$$
 \begin{aligned}
 V_c(E)=\frac1{2\pi i}\oint
 &e^{2\pi B_*(\zeta+\zeta^{-1})-2\pi E\zeta^{-1}}\\
 {}\times&
 \bigl[
  (\zeta^\nu-\zeta^{-\nu-1})\mathcal P_\nu(Z(\zeta))
  -(\zeta^{\nu+1}-\zeta^{-\nu-2})
       \mathcal P_{\nu+1}(Z(\zeta))
 \bigr]\frac{d\zeta}{\zeta}.
 \end{aligned}
 \tag{30}
$$

The representation is exact at every finite $N$, including $N$ proportional to $a$, and uses genuine windows throughout. It turns a parameter filter into two polynomial factors evaluated on an explicit complex curve.

The two polynomials in (28) generally do not share an exact common factor: the ratio $d_\nu(B_i)/d_{\nu+1}(B_i)$ depends on the parameter. Replacing that ratio by its fixed-order leading value inside an exponentially cancelling filter is not justified by a pointwise relative $O(a^{-1})$ error. Formula (30), or the direct exact-window interpolation certificate above, retains the required normalization.

The present result supplies an explicit scalable way to verify a macroscopic signed dual and an exact filter identity. It does not claim a successful separating coefficient vector or rule out a simultaneous continuum transport.
