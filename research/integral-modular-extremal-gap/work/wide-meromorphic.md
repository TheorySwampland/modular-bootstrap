# Meromorphic obstruction for the wider transport

The actual wider weighted Legendre compensator fails the small-energy criterion for the proposed higher-gap initialization. Its overlap with the genuine first parameter derivative of the window has an exact exponential rate, after retaining the full MWK source and the prescribed unit atom. Consequently,

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\sqrt{\mathcal J_{\beta a}(w)}
\ge
4\pi\left[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}
\right]
=8.32211508423\ldots
>
4\pi\sqrt\beta
=7.53982236861\ldots .
}
\tag{1}
$$

Here \(\kappa=.15\), \(\beta=.36\), and \(w\) is precisely the actual-window weighted transport on \([.23a,.28a]\) with degree \(N=\lfloor .18a\rfloor\). The quadratic objective \(\mathcal J\) includes both the inverse energy and the fixed threshold anchor.

The earlier isolated-pole calculation did not establish (1), because its remaining meromorphic part could cancel. The missing step is now supplied by a local zero theorem: every zero of the entire window in \(|E-B|\le2B/3\) is real, simple, and moves to the right with \(B\). A target ellipse containing the source endpoint lies inside that disk. All logarithmic-derivative poles inside the ellipse therefore have the same residue sign, while their analytic remainder has a strictly smaller source rate.

This excludes the small-energy explanation for this particular compensator. It does not exclude a sharper physical exterior estimate, a different compensator, or another repair architecture. The transport's positive amplitude reserve and weighted moment identities remain valid.

The [entry](../ENTRY.md) was read in full. The proof uses the [wider transport](window-saddle.md), the exact [full-source overlap reduction](wide-window-overlap.md), and the new [local zero theorem](wide-zero.md). No numerical experiment, repeated certificate, or independent review was used.

## Exact problem

Keep

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad
z=\frac7{25},\qquad
\lambda_*=\frac9{50},\qquad
N=\lfloor\lambda_*a\rfloor .
\tag{2}
$$

The notation \(\lambda_*\) here denotes the polynomial degree coefficient; the Bessel argument \(4\pi B\) is denoted by \(\Lambda\) below. Let

$$
B=\beta a,\qquad
P=I+R_{\Omega_B},\qquad
\sigma=\mu_{0<E\le\kappa a}^{\mathrm{MWK}}
-\delta_{(\kappa a,0)},\qquad
\nu=-\sigma+w\,d\omega .
\tag{3}
$$

The compensator \(w\) is the exact formula in the wider transport, weighted by the actual row function
\(q_{\beta,J}=-(R\mathbf1_{\Omega_B}V_B)_J\).
Set

$$
h=\mathbf1_{\Omega_B}R\nu,\qquad
\mathcal E_a=\langle h,P^{-1}h\rangle .
\tag{4}
$$

With the fixed normalized anchor of the shaped initialization, its full objective is

$$
\mathcal J_{\beta a}(w)
=\mathcal E_a+Q(\theta)|6-z_\nu|^2
\ge\mathcal E_a .
\tag{5}
$$

The second term is nonnegative by the exact energy orthogonality of the band inverse and the anchor. No estimate on its size is needed for this lower bound.

The genuine test is

$$
\dot G_\beta
=
\left.
\partial_\gamma
\bigl[\mathbf1_{\Omega_B}V_{\gamma a}\bigr]
\right|_{\gamma=\beta}.
\tag{6}
$$

The compression is fixed before differentiation. The fixed-order window has sufficient endpoint regularity for this first derivative, and its accepted null identity and exterior estimate give

$$
\langle\dot G_\beta,P\dot G_\beta\rangle
\le\operatorname{poly}(a)e^{-8\pi\beta a}.
\tag{7}
$$

## Raw logarithmic derivative

Write

$$
c=\frac{s+z}{2}=\frac{51}{200},\qquad
d=\frac{z-s}{2}=\frac1{40},\qquad
t(x)=\frac{x-c}{d}.
\tag{8}
$$

Let \(\widetilde v_B\) be the entire continuation of the interior Bessel window, obtained by removing the compact-support indicator from its seed through the entire power series. It agrees with the physical \(v_B\) at every source and target energy in this proof. Its continuation beyond \(B\) is used only for complex approximation and zero location.

Define the meromorphic function

$$
\ell_a(t)=
\left.
\partial_\gamma
\log\widetilde v_{\gamma a}\bigl(a(c+dt)\bigr)
\right|_{\gamma=\beta}.
\tag{9}
$$

This derivative is independent of the logarithm branch. Only one parameter derivative is taken. Let \(\Pi_N\) be ordinary Legendre projection on \([-1,1]\), continued as a polynomial outside that interval. The raw source pairing is

$$
\mathcal T_a=
\sum_J\int
v_B(E)
\bigl[\ell_a-\Pi_N\ell_a\bigr](t(E/a))
\,d\sigma_J(E).
\tag{10}
$$

At any source zero of \(v_B\), the first product is interpreted as
\(\left.\partial_\gamma v_{\gamma a}\right|_{\beta}\).
The exact full-source reduction proves

$$
\boxed{
\langle\dot G_\beta,h\rangle
=\mathcal T_a
 +O\!\left(
\operatorname{poly}(a)e^{(L_w-4\pi\beta)a}
\right),
\qquad
L_w=6.57000595548\ldots .
}
\tag{11}
$$

Both the full MWK remainder and the unit atom remain in \(\mathcal T_a\). Their removal is not an assumption of (11).

Put

$$
\begin{aligned}
f_\beta(x)&=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\\
\Phi(x)&=4\pi\sqrt x+f_\beta(x),\\
g(x)&=\operatorname{arcosh}\frac{c-x}{d},\qquad 0\le x\le\kappa .
\end{aligned}
\tag{12}
$$

The wider transport proves that
\(\Phi(x)+\lambda_*g(x)\) is strictly increasing on \([0,\kappa]\).
The function \(\Phi\) itself is also strictly increasing there. The endpoint values satisfy

$$
t(\kappa)=-\frac{21}{5},\qquad
t(\beta)=\frac{21}{5},\qquad
g_\kappa:=g(\kappa)=\operatorname{arcosh}\frac{21}{5}.
\tag{13}
$$

The principal assertion below is

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|\mathcal T_a|
=\Phi(\kappa)
=3.79822166306\ldots ,
\qquad
\operatorname{sgn}\mathcal T_a=(-1)^{N+1}
\quad\text{for all sufficiently large }a.
}
\tag{14}
$$

## Local zero input

The companion zero theorem concerns the entire window at a fixed physical parameter \(B\). Write

$$
\Lambda=4\pi B,\qquad
\omega=16\pi^2B(E-B),\qquad
j_r(\omega)=\frac{J_r(\sqrt\omega)}{(\sqrt\omega)^r},
\qquad
\alpha_B=\frac{d_{33}(\Lambda)}{d_{32}(\Lambda)}.
\tag{15}
$$

The apparent powers at zero are defined by their entire series. An exact reduction gives

$$
\frac{d_{33}(\Lambda)}{\Lambda^{34}}\widetilde v_B(E)
=A_B(\omega)j_{34}(\omega)
+C_B(\omega)j_{33}(\omega),
\tag{16}
$$

where, with \(u=\omega/\Lambda^2\),

$$
\begin{aligned}
A_B(\omega)&=1-\alpha_Bu^{33},\\
C_B(\omega)&=
\Lambda^{-1}(u^{33}-\alpha_B)
+66\alpha_B\Lambda^{-2}u^{32}.
\end{aligned}
\tag{17}
$$

Thus every zero away from the zeros of \(j_{33}\) is an intersection of

$$
m(\omega)=\frac{j_{34}(\omega)}{j_{33}(\omega)}
=2\sum_{k\ge1}\frac1{j_{33,k}^2-\omega}
\quad\text{and}\quad
\mathcal R_B(\omega)=-\frac{C_B(\omega)}{A_B(\omega)}.
\tag{18}
$$

In \(|\omega|\le(2/3)\Lambda^2\), \(A_B\) has no zero. The positive partial fractions in (18) give a strict lower bound for
\(\operatorname{Im}m(\omega)/\operatorname{Im}\omega\).
The derivative of \(\mathcal R_B\) is smaller by a fixed factor. The resulting quantitative upper-half-plane sign excludes nonreal zeros, while real monotonicity gives simplicity. The modified-Bessel estimate on the negative real boundary excludes \(\omega\le0\).

The conclusion needed here is:

**Local zero theorem.** For sufficiently large \(B\), every zero of \(\widetilde v_B\) in \(|E-B|\le2B/3\) is simple and real, and has \(E>B\). There are \(O(B)\) such zeros. Their differentiable branches obey, uniformly in this disk,

$$
E_k'(B)
=1-\frac{E_k(B)-B}{B}+O(B^{-1}),
\tag{19}
$$

so their velocities are bounded above and below by positive absolute constants.

For each fixed \(k\), the sharper turning-point location is

$$
E_k(B)
=B+\frac{j_{34,k}^2}{16\pi^2B}+O(B^{-2}).
\tag{20}
$$

The companion note proves (19) directly from the Riccati identity

$$
\omega m'(\omega)
=\frac12-34m(\omega)+\frac{\omega}{2}m(\omega)^2.
\tag{21}
$$

At a zero, \(m=\mathcal R_B=O(\Lambda^{-1})\), so the denominator in implicit differentiation is bounded below by \(c\Lambda^{-2}\); the parameter derivative of \(\mathcal R_B\) is \(O(\Lambda^{-2})\). Consequently \(\partial_\Lambda\omega_k=O(1)\), giving (19).

The local theorem does not assert global real-rootedness. In fact, the same entire window has nonreal zeros on a larger macroscopic locus. Their existence is compatible with the local disk theorem and does not enter the contour below.

## Ellipse and pole subtraction

Let \(\mathscr E_\rho\) be the filled Bernstein ellipse of \([-1,1]\), with boundary
\(t=\cosh(\rho+i\theta)\). Its energy image is \(E=a(c+dt)\). For

$$
\frac{11}{5}\le\rho\le\frac{23}{10},
\tag{22}
$$

the elementary bound \(\cosh(23/10)<5.1\) gives

$$
\frac{|E-B|}{a}
\le|\beta-c|+d\cosh\rho
<.105+.1275=.2325
<\frac{2\beta}{3}=.24.
\tag{23}
$$

Every such ellipse therefore lies strictly inside the local zero disk. Also
\(\rho\ge2.2>g_\kappa\), so the source endpoint is strictly inside the ellipse.

For each sufficiently large \(a\), choose
\(\rho_a\in[2.2,2.3]\) with a polynomial separation between its real right intercept and the \(O(a)\) local window zeros and Bessel quotient poles. Such a choice exists: excluding intervals of radius \(a^{-2}\) in physical energy removes only \(O(a^{-1})\) length from an available interval of length comparable to \(a\).

The quantitative quotient bounds in the local zero theorem then give

$$
\sup_{\partial\mathscr E_{\rho_a}}|\ell_a|
\le C(1+a)^M
\tag{24}
$$

for fixed \(C,M\). This estimate is for the logarithmic derivative, and therefore avoids the exponentially large or small normalization of the window itself. The selected contour need not be the same at different charges.

Let \(p_{k,a}\) be every zero inside the selected ellipse, expressed in target coordinate. All are real and satisfy

$$
p_{k,a}>\frac{21}{5}.
\tag{25}
$$

The logarithmic derivative has residue

$$
r_{k,a}
=-\frac{E_k'(\beta a)}{d}.
\tag{26}
$$

Consequently, for fixed constants \(0<c_1<C_1<\infty\),

$$
-C_1\le r_{k,a}\le-c_1<0,
\qquad
\#\{k\}=O(a).
\tag{27}
$$

Subtract every one of these poles:

$$
S_a(t)=\sum_k\frac{r_{k,a}}{t-p_{k,a}},
\qquad
H_a(t)=\ell_a(t)-S_a(t).
\tag{28}
$$

The function \(H_a\) is holomorphic on a neighborhood of the filled selected ellipse. The polynomial contour separation, (24), and (27) imply

$$
\sup_{\mathscr E_{\rho_a}}|H_a|
\le C'(1+a)^{M'}.
\tag{29}
$$

The first turning-point pole belongs to the ellipse for all large \(a\), and (20) gives

$$
p_{1,a}=\frac{21}{5}+O(a^{-2}).
\tag{30}
$$

## Analytic remainder

The following elementary approximation estimate is useful because its constants do not depend on \(a\). If \(H\) is holomorphic on a filled ellipse of radius \(\rho\in[2.2,2.3]\), and \(|H|\le M_H\) there, its Legendre coefficients satisfy

$$
|b_n|\le C(n+1)M_H e^{-n\rho}.
\tag{31}
$$

To prove this, approximate \(H\) on \([-1,1]\) by its Chebyshev truncation of degree \(n-1\). Its uniform error is at most \(C M_He^{-n\rho}\). Orthogonality removes the polynomial from the \(n\)-th Legendre coefficient, and
\(\int_{-1}^1|P_n|\le2\) supplies (31).

For a real source point \(t(x)=-\cosh g(x)\), the bound
\(|P_n(t(x))|\le e^{ng(x)}\) then implies

$$
|\Pi_NH(t(x))|
\le C M_H(N+1)^2
\max\left\{1,e^{N(g(x)-\rho)}\right\}.
\tag{32}
$$

If \(g(x)\le\rho-\delta\), with fixed \(\delta>0\), the convergent Legendre series also gives

$$
|H(t(x))-\Pi_NH(t(x))|
\le C_\delta M_H(N+1)e^{-N(\rho-g(x))}.
\tag{33}
$$

Apply these estimates to \(H_a\). Choose a fixed \(x_0<\kappa\), sufficiently close to \(\kappa\) that \(g(x_0)<2.2\). On \(x_0\le x\le\kappa\), (29) and (33) make its weighted source integral exponentially smaller than \(e^{a\Phi(\kappa)}\), because

$$
\Phi(x)+\lambda_*g(x)-\lambda_*\rho_a
\le
\Phi(\kappa)-\lambda_*(2.2-g_\kappa)
<\Phi(\kappa).
\tag{34}
$$

The floor in \(N\) changes only a bounded factor, since \(g\) is bounded on the source interval.

For \(0\le x\le x_0\), first control the unprojected product directly:

$$
v_BH_a
=
\left.\partial_\gamma v_{\gamma a}\right|_\beta
-v_BS_a .
\tag{35}
$$

The fixed derivative recurrence bounds the first term by a polynomial times \(e^{af_\beta(x)}\). The source points stay a fixed distance from every pole in (25); (27) gives the same bound for the second term. This identity remains valid through any source zero of \(v_B\). After integration against the full source, its exponent is at most
\(\max_{x\le x_0}\Phi(x)<\Phi(\kappa)\).

For the projected product, (32) bounds its phase by

$$
\Phi(x)+\lambda_*\max\{g(x)-\rho_a,0\}.
\tag{36}
$$

When \(g(x)\le\rho_a\), this is at most \(\Phi(x_0)<\Phi(\kappa)\). Otherwise the monotonicity of \(\Phi+\lambda_*g\) bounds it by the strictly smaller right side of (34). Compactness gives one fixed positive gap in all cases. The scalar-origin and spin-edge integrations contribute only polynomial factors, as in the complete source estimate for the transport.

There is therefore \(\delta_H>0\) such that

$$
\boxed{
\left|
\sum_J\int v_B(E)
\bigl[H_a-\Pi_NH_a\bigr](t(E/a))
\,d\sigma_J(E)
\right|
\le\operatorname{poly}(a)
e^{(\Phi(\kappa)-\delta_H)a}.
}
\tag{37}
$$

This controls the entire analytic remainder, including the effect of every zero outside the contour. No assumption on the signs of those distant zeros is needed.

## Same-sign pole contribution

For \(p>1\), put \(F_p(t)=(t-p)^{-1}\). The exact projection formula is

$$
F_p(-u)-\Pi_NF_p(-u)
=(-1)^N\frac{N+1}{u+p}
\bigl[P_{N+1}(u)Q_N(p)+P_N(u)Q_{N+1}(p)\bigr],
\qquad u>1.
\tag{38}
$$

Every bracket is strictly positive. Thus (27) makes all pole residuals in
\(S_a-\Pi_NS_a\) have the same sign \((-1)^{N+1}\) over the entire source interval.

Uniformly for the poles in the selected ellipse, the elementary positive integral representations of \(P_n\) and \(Q_n\) give

$$
|F_p(-\cosh g)-\Pi_NF_p(-\cosh g)|
\le\operatorname{poly}(N)
e^{N(g-\operatorname{arcosh}p)}.
\tag{39}
$$

All their parameters remain in fixed positive compact intervals. Since
\(\operatorname{arcosh}p\ge g_\kappa\), the complete leading-density pole integral has upper rate at most

$$
\max_{0\le x\le\kappa}
\bigl[\Phi(x)+\lambda_*g(x)-\lambda_*g_\kappa\bigr]
=\Phi(\kappa).
\tag{40}
$$

The number of poles and their residues add only a polynomial factor.

For the first pole, (30) and the uniform fixed-parameter asymptotic sharpen (38) at the source endpoint to

$$
F_{p_{1,a}}(t(\kappa))
-\Pi_NF_{p_{1,a}}(t(\kappa))
=(-1)^N\left[
\frac1{2\sinh g_\kappa}+O(a^{-1})
\right].
\tag{41}
$$

The same lower bound, up to fixed constants, holds on a fixed physical-width interval immediately below \(\kappa a\). On that interval, \(v_B\) has a positive leading Bessel amplitude, and the denominator-one scalar MWK density is positive with rate \(4\pi\sqrt\kappa\). Its reference mass is only polynomially small. This single pole and scalar row give the lower rate \(\Phi(\kappa)\).

On every fixed macroscopic source interval bounded away from zero, \(v_B\) is eventually positive. Hence the other pole contributions of the denominator-one density have the same sign and cannot cancel this lower bound. The remaining region near zero has a strict phase deficit by the monotonicity used in (40).

The full MWK remainder and the atom also cannot cancel it. Their pole integrands obey the same bound (39), with \(4\pi\sqrt x\) replaced by \(2\pi\sqrt x\), or by zero for the atom. The resulting maxima are strictly smaller than \(\Phi(\kappa)\): at every \(x>0\) the remainder loses \(2\pi\sqrt x\), and at \(x=0\) the full leading phase is already strictly below its endpoint maximum. The finite number of source rows and the integrable spin edges introduce no exponential loss.

It follows that

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\left|
\sum_J\int v_B(E)
\bigl[S_a-\Pi_NS_a\bigr](t(E/a))
\,d\sigma_J(E)
\right|
=\Phi(\kappa),
}
\tag{42}
$$

with eventual sign \((-1)^{N+1}\). Combining (37) and (42) proves (14).

## Actual inverse and anchor

The replacement error in (11) is strictly smaller than (14), since

$$
L_w-4\pi\beta
=2.04611253431\ldots
<\Phi(\kappa).
\tag{43}
$$

Therefore the actual canonical-kernel pairing has the same exact rate:

$$
\lim_{a\to\infty}\frac1a
\log|\langle\dot G_\beta,h\rangle|
=\Phi(\kappa).
\tag{44}
$$

Energy Cauchy–Schwarz and (7) imply

$$
|\langle\dot G_\beta,h\rangle|
\le
\sqrt{\langle\dot G_\beta,P\dot G_\beta\rangle}
\sqrt{\mathcal E_a}.
\tag{45}
$$

Consequently,

$$
\liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal E_a}
\ge\Phi(\kappa)+4\pi\beta
=8.32211508423\ldots .
\tag{46}
$$

Equation (5) gives the same lower bound for the complete objective, proving (1). The excess over the target cap is

$$
\Phi(\kappa)+4\pi\beta-4\pi\sqrt\beta
=0.78229271562\ldots>0.
\tag{47}
$$

The conclusion concerns the actual finite-\(a\) transport and actual inverse quadratic form. It is not inferred from the limiting logarithmic derivative, from one selected pole, or from a generic inverse norm.

## Rational successor

The proof identifies a concrete alternative transport space. It is possible to cancel linearly many actual turning-point poles while retaining a positive amplitude margin. This construction does not yet control the remaining poles or the complete energy.

Take

$$
\mu=\frac{23}{100},\qquad
M=\lfloor\mu a\rfloor ,
\tag{48}
$$

and let \(p_{1,a},\ldots,p_{M,a}\) be the first \(M\) window zeros above \(B\), expressed in target coordinate. They lie in the local zero disk for all large \(a\). Define

$$
D_a(t)=\prod_{k=1}^{M}(p_{k,a}-t).
\tag{49}
$$

This polynomial is strictly positive throughout the source and target intervals. Replace the original weight and degree by

$$
\widehat q_J(E)=\frac{q_{\beta,J}(E)}{D_a(t(E/a))},
\qquad
\widehat N=M.
\tag{50}
$$

The same explicit Legendre transport then gives

$$
\boxed{
w^{\mathrm{rat}}_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_a(t(E/a))}{q_{\beta,J}(E)}
\int
K_M\bigl(t(E/a),t(y/a)\bigr)
\frac{q_{\beta,J}(y)}{D_a(t(y/a))}
\,d\sigma_J(y),
}
\tag{51}
$$

on the unchanged target interval and source spin rows. Put
\(\nu^{\mathrm{rat}}=-\sigma+w^{\mathrm{rat}}d\omega\).
The construction retains the full signed source. Polynomial reproduction gives exactly

$$
\int q_{\beta,J}(E)
\frac{p(t(E/a))}{D_a(t(E/a))}
\,d\nu^{\mathrm{rat}}_J(E)=0
\qquad(\deg p\le M).
\tag{52}
$$

Choosing \(p=D_a\), or \(p=D_a/(t-p_{k,a})\), proves

$$
\boxed{
\int q_{\beta,J}\,d\nu^{\mathrm{rat}}_J=0,\qquad
\int\frac{q_{\beta,J}(E)}
{t(E/a)-p_{k,a}}\,d\nu^{\mathrm{rat}}_J(E)=0
\quad(1\le k\le M).
}
\tag{53}
$$

Thus the original genuine \(\beta\)-window remains exactly cancelled, together with the identified rational pole directions. The previous degree-\(.18a\) polynomial block is not retained. Keeping that additional block would require a higher degree and a separate amplitude estimate.

### Amplitude estimate

The local interlacing theorem places the \(k\)-th window zero between consecutive \(J_{33}\) zeros. Their fixed-order large-zero expansion implies, uniformly for \(1\le k\le M\),

$$
p_{k,a}
=p_0+C_0(k/a)^2+O(a^{-1}),
\qquad
p_0=\frac{21}{5},\qquad
C_0=\frac1{16\beta d}=\frac{125}{18}.
\tag{54}
$$

Consequently, uniformly on the source and target intervals and with fixed derivatives there,

$$
\frac1a\log D_a(t)\longrightarrow
V_\mu(t):=\int_0^\mu\log(p_0+C_0u^2-t)\,du.
\tag{55}
$$

The unscaled logarithmic error is bounded by a constant; Riemann-sum and zero-location errors therefore affect only fixed prefactors. All denominator arguments are at least \(p_0-1>0\).

Define

$$
\Psi_\mu(x)=\Phi(x)-V_\mu(t(x)).
\tag{56}
$$

Repeating the original all-spin transport estimate, now using (55), gives the amplitude exponent

$$
\frac{|w^{\mathrm{rat}}_J(ax)|}{H_{a,J}(ax)}
\le\operatorname{poly}(a)
\exp\left\{
a\left[
\max_{0\le y\le\kappa}
\bigl(\Psi_\mu(y)+\mu g(y)\bigr)-\Psi_\mu(x)
\right]\right\}.
\tag{57}
$$

The entropy comparison between spin \(J\) and spin zero is unchanged, because the denominator \(D_a\) is independent of the row.

The source phase is strictly increasing. Indeed,
\(-\partial_xV_\mu(t(x))>0\), while
\(\Phi'(x)>7\pi/3\) and
\(\mu|g'(x)|<2.3\) on the source interval.
The target function \(\Psi_\mu\) is strictly concave. For example,

$$
-\Phi''(x)>
43,\qquad
-\frac{d^2}{dx^2}V_\mu(t(x))
\le
\frac{\mu}{d^2(p_0-1)^2}
<36
\qquad(s\le x\le z).
\tag{58}
$$

Thus its target minimum is an endpoint. Moreover
\(\Psi_\mu(z)-\Psi_\mu(s)>0\): the already established
\(\Phi(z)>\Phi(s)\) is strengthened by
\(V_\mu(1)<V_\mu(-1)\).
The resulting exact asymptotic margin is

$$
\begin{aligned}
\eta_{\mathrm{rat}}
={}&\Phi(s)-\Phi(\kappa)-\mu g_\kappa\\
&+\int_0^\mu
\log\frac{2p_0+C_0u^2}{p_0+1+C_0u^2}\,du .
\end{aligned}
\tag{59}
$$

This margin is strictly positive without a new numerical search. The earlier certified margin gives
\(\Phi(s)-\Phi(\kappa)-.18g_\kappa>.0425\), and \(g_\kappa<2.114\). The ratio in the integral decreases with \(u\), and at \(u=\mu\) it equals

$$
\frac{2p_0+C_0\mu^2}{p_0+1+C_0\mu^2}
=\frac{12625}{8017}>\frac{157}{100}>e^{9/20}.
\tag{60}
$$

The final elementary inequality follows, for example, by summing the exponential series through degree four and bounding the remaining positive tail geometrically. Hence

$$
\eta_{\mathrm{rat}}
>.0425-.05(2.114)+.23(.45)
=.0403.
\tag{61}
$$

In particular,

$$
\boxed{
|w^{\mathrm{rat}}_J(E)|
\le\operatorname{poly}(a)e^{-.0403a}H_{a,J}(E),
}
\tag{62}
$$

after an immaterial weakening of the strict constant if needed to absorb asymptotic errors. This proves eventual containment in the desired box. The coefficients of the compensator can have either sign, as allowed by that box; this is not a claim that the compensator itself is a positive measure.

### Exact remaining-pole response

The rational extension also retains an exact source formula. For a pole \(p\) outside the captured set,

$$
\frac{D_a(t)}{t-p}
=Q_{M-1}(t)+\frac{D_a(p)}{t-p},
\tag{63}
$$

where \(Q_{M-1}\) is a polynomial of degree at most \(M-1\). Projection therefore gives

$$
\boxed{
\frac1{D_a(t)}
\left[
\frac{D_a(t)}{t-p}
-\Pi_M\!\left(\frac{D_a}{\,\cdot-p\,}\right)(t)
\right]
=
\frac{D_a(p)}{D_a(t)}
\bigl[F_p(t)-\Pi_MF_p(t)\bigr].
}
\tag{64}
$$

For a captured pole the right side vanishes exactly. For a remaining real pole \(p>p_{M,a}\), the factor \(D_a(p)/D_a(t)\) preserves the relative sign of all remaining pole responses after the common projection parity is included. Its magnitude can be exponentially smaller than one.

For a fixed scaled pole location
\(p>p_0+C_0\mu^2\), the additional potential is explicitly

$$
\frac1a\log\left|\frac{D_a(p)}{D_a(t)}\right|
\longrightarrow
W_\mu(p)-V_\mu(t),\qquad
W_\mu(p)=\int_0^\mu\log(p-p_0-C_0u^2)\,du.
\tag{65}
$$

Thus the endpoint rate for that remaining pole, before its residue and energy normalization, is obtained from

$$
\Phi(x)+\mu\bigl[g(x)-\operatorname{arcosh}p\bigr]
+W_\mu(p)-V_\mu(t(x)).
\tag{66}
$$

This is a source-dependent criterion for the new rational family. A nearby unremoved pole, all more distant poles, and the analytic remainder must be controlled together. Cancellation of only the first \(M\) poles is not a proof that the supremum of the complete response falls below the energy cap.

The exact cancellations in (53) use \(q_\beta\). Replacing their numerator by \(v_B\) costs only the known exterior correction times the total variation of \(\nu^{\mathrm{rat}}\). Equation (62) bounds that variation by a polynomial times \(e^{4\pi\sqrt z\,a}\). After derivative-window energy normalization, the resulting error rate is at most
\(4\pi\sqrt z=6.64949830565\ldots<R_*\).
Thus the captured raw pole directions are also removed up to a subcap error in the actual canonical problem. This does not estimate the unremoved directions or the anchor energy.

## Constructive consequence

The wider interval increased the feasible weighted polynomial degree from \(.10a\) to \(.18a\) and retained a positive box margin. That improvement does not remove the derivative-window obstruction. At the reflected geometry, increasing the degree by another fixed multiple of \(a\) would still leave the first turning-point pole without exponential attenuation; the same local meromorphic argument applies whenever the corresponding source phase remains endpoint-dominated.

The explicit rational successor has a proved amplitude margin and cancels \(\lfloor .23a\rfloor\) actual turning-pole directions. Its complete inverse energy and anchor remain open. The remaining-pole factor (64), rather than the number of matched conditions, is the concrete new quantity to estimate. The existing genuine-window constructions and continuum-window formulation remain separate possibilities with their own previously recorded limitations.

This result resolves the full-cancellation gap left by [wide-energy.md](wide-energy.md) for the stated wider compensator. It does not determine the optimal spectral slope, change the established bracket, or exclude every compensated initialization.
