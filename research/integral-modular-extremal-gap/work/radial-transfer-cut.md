# Radial transfer through a finite cut

The exact scale-transfer coefficient admits a finite-cut decomposition whose projected kernel is expressed by the actual Padé error and a positive orthogonal-polynomial square. The decomposition also contains an entire wave term. That term has infinitely many genuine spectral residues after multiplication by the base logarithmic derivative, so ordinary polynomial projection cannot remove it.

This identifies an obstruction to replacing the complete signed radial response by a cut integral alone. It does not prove a lower bound for the complete source energy or a new admissible macroscopic scale interval. A second result below shows that separate approximation of the transfer coefficient in the unchanged rational module fails on the concrete interval \(.3006<\gamma\le.3598\).

The [entry](../ENTRY.md) was read in full. The source, denominator, and projection degree are exactly those of [window-block-transport.md](window-block-transport.md). The scale coefficient is the one used in [fixed-radial-window.md](fixed-radial-window.md); the actual positive resolvent and target orthogonality are those of [resolvent-orthogonality.md](resolvent-orthogonality.md) and [pade-error-rate.md](pade-error-rate.md). No scalar-multiplicity variant is used.

## Exact second solution

Keep

$$
\beta=\frac9{25},\quad
\kappa=\frac3{20},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},
\qquad \xi(x)=\frac{x-c}{d}.
\tag{1}
$$

Fix \(z<\gamma<\beta\), and put \(B=\beta a\), \(G=\gamma a\). For any scale \(H\) and real \(0<E<H\), define

$$
\begin{gathered}
\lambda_H=4\pi H,\qquad
t_H=E/H-1,\qquad
y_H=\lambda_H\sqrt{-t_H}=4\pi\sqrt{H(H-E)},\\
C_H=\lambda_H^{33}/d_{33}(\lambda_H),\qquad
d_r(\lambda)=I_r(\lambda)-I_{r+1}(\lambda),\\
\alpha_H=d_{33}(\lambda_H)/d_{32}(\lambda_H),\\
A_H=1-\alpha_Ht_H^{33},\qquad
N_H=\alpha_H-t_H^{33}-66\alpha_H\lambda_H^{-1}t_H^{32}.
\end{gathered}
\tag{2}
$$

Use the two columns

$$
Z_H^I=
\begin{pmatrix}
I_{33}(y_H)/y_H^{33}\\
\lambda_H I_{34}(y_H)/y_H^{34}
\end{pmatrix},
\qquad
Z_H^K=
\begin{pmatrix}
K_{33}(y_H)/y_H^{33}\\
-\lambda_H K_{34}(y_H)/y_H^{34}
\end{pmatrix},
\tag{3}
$$

and the scalar solutions

$$
V_H^I=C_H(-N_H,A_H)Z_H^I=\widetilde v_H,
\qquad
V_H^K=C_H(-N_H,A_H)Z_H^K .
\tag{4}
$$

The modified Bessel recurrences show that both columns solve the same fixed-\(E\) system

$$
\partial_{\lambda_H}Z_H^\bullet
=
\begin{pmatrix}
0&-(t_H-1)/2\\
(t_H-1)/(2t_H)&(34/t_H-33)/\lambda_H
\end{pmatrix}Z_H^\bullet .
\tag{5}
$$

The minus sign in the second component of \(Z_H^K\) is necessary. These are the standard derivative identities in [DLMF §10.29](https://dlmf.nist.gov/10.29).

At the base scale let \(\Lambda=4\pi B\), \(t=t_B\), and \(y=y_B\). The cross product
\(I_{33}K_{34}+I_{34}K_{33}=1/y\) gives

$$
\det(Z_B^I,Z_B^K)=-\frac{\Lambda}{y^{68}}.
\tag{6}
$$

Combining this with the established identity
\(\det(U_0,U_1)=-\mathcal P_\Lambda(t)/(2t)\) yields

$$
\boxed{
\mathscr W_\Lambda(E)
:=
V_B^I\partial_\Lambda V_B^K
-(\partial_\Lambda V_B^I)V_B^K
=
\frac{C_B^2\mathcal P_\Lambda(t)\Lambda}
{2t\,y^{68}}.
}
\tag{7}
$$

The cross product is [DLMF 10.28.2](https://dlmf.nist.gov/10.28.E2). In the physical interval \(0<E<B\), the right side is positive for all sufficiently large \(a\), away from the endpoint \(E=0\).

The exact coefficients in

$$
\mathcal R_{\gamma,a}(E)
:=\frac{\widetilde v_G(E)}{\widetilde v_B(E)}
=a_\gamma(E)+b_\gamma(E)r_1(E),
\qquad
r_1=\frac{\partial_\Lambda\widetilde v_B}{\widetilde v_B},
\tag{8}
$$

are therefore

$$
\boxed{
\begin{aligned}
b_\gamma(E)
&=
\frac{V_B^I(E)V_G^K(E)-V_B^K(E)V_G^I(E)}
{\mathscr W_\Lambda(E)},\\
a_\gamma(E)
&=
\frac{V_G^I(E)\partial_\Lambda V_B^K(E)
-V_G^K(E)\partial_\Lambda V_B^I(E)}
{\mathscr W_\Lambda(E)}.
\end{aligned}
}
\tag{9}
$$

These formulas use the same fundamental-matrix transfer as the analytic coefficients in the fixed-interval proof. They are not alternative, freely chosen coefficients in (8).

## Actual backward action

For \(x=E/a\) in a fixed compact subset of \((0,\gamma)\), define

$$
S_h(x)=4\pi\sqrt{h(h-x)},\qquad
D_\gamma(x)=S_\beta(x)-S_\gamma(x)>0.
\tag{10}
$$

The fixed-order asymptotic in [DLMF §10.40](https://dlmf.nist.gov/10.40) gives

$$
\begin{aligned}
V_{ha}^I(ax)
&=a\,c_h^I(x)e^{a[S_h(x)-4\pi h]}(1+O(a^{-1})),\\
V_{ha}^K(ax)
&=-a\,c_h^K(x)e^{a[-S_h(x)-4\pi h]}(1+O(a^{-1})),
\end{aligned}
\tag{11}
$$

where both amplitudes are positive and uniformly bounded above and below on such compact sets. For \(q=\sqrt{1-x/h}\), positivity of the first amplitude follows from

$$
1-\frac{67}{65}q+\frac{67}{65}q^{66}-q^{67}>0,
\qquad 0<q<1.
\tag{12}
$$

The second amplitude contains a sum of positive terms. The determinant in (7) has exponential rate \(-8\pi\beta\).

In the numerator of \(b_\gamma\), the term \(V_B^IV_G^K\) dominates the other term by the factor \(e^{2aD_\gamma(x)}\). Consequently

$$
\boxed{
\frac1a\log\left|
e^{-4\pi(\beta-\gamma)a}b_\gamma(ax)
\right|
\longrightarrow D_\gamma(x)
}
\tag{13}
$$

locally uniformly in \(0<x<\gamma\). In particular \(b_\gamma<0\) there for all sufficiently large \(a\). The growing action in (13) belongs to the actual transfer coefficient. It is canceled by the corresponding part of \(a_\gamma\) in the physical ratio (8).

## Finite cut and entire remainder

Let

$$
K=\lfloor10^{-4}a\rfloor,\qquad
T_a(\xi)=\mathcal P_\Lambda(t(\xi))t(\xi)^K,
\qquad
t(\xi)=\frac{c+d\xi}{\beta}-1,
\tag{14}
$$

and remove the fixed determinant denominator by setting

$$
\mathcal A_\gamma(\xi)=T_a(\xi)a_\gamma(a(c+d\xi)),
\qquad
\mathcal B_\gamma(\xi)=T_a(\xi)b_\gamma(a(c+d\xi)).
\tag{15}
$$

Put

$$
p_\gamma=\frac{\gamma-c}{d},\qquad p_0=\frac{\beta-c}{d}=\frac{21}{5}.
\tag{16}
$$

Both functions in (15) are single-valued and holomorphic off the finite segment \([p_\gamma,p_0]\), with endpoint singularities allowed. There is no remaining pole at a zero of \(\mathcal P_\Lambda\).

To see the finite cut directly, the integer-order expansion of \(K_n\) writes it as a finite principal part, a logarithm times \(I_n\), and an entire power series. In (3)–(4), the logarithmic coefficient is
\(\log(y_H/2)V_H^I\) for both orders. Thus the logarithms in (9) occur through
\(\frac12\log((G-E)/(B-E))\), together with rational derivative terms. Their common cut is \([G,B]\). The explicit formula (7) shows that multiplication by \(T_a\) cancels the possible base-scale principal parts. The remaining endpoint at \(G\) can have a principal part of order at most \(34\). The expansion used here is [DLMF 10.31.1](https://dlmf.nist.gov/10.31.E1).

For \(G<E<B\), define the jump as the lower boundary value minus the upper boundary value. Then

$$
\begin{aligned}
b_\gamma(E-i0)-b_\gamma(E+i0)
&=\pi i\,\frac{V_B^I(E)V_G^I(E)}{\mathscr W_\Lambda(E)},\\
a_\gamma(E-i0)-a_\gamma(E+i0)
&=-r_1(E)
\bigl[b_\gamma(E-i0)-b_\gamma(E+i0)\bigr].
\end{aligned}
\tag{17}
$$

The value \(V_G^I(E)\) in this formula is its entire continuation. It is oscillatory on this segment.

Choose a positively oriented closed contour \(\mathcal C_a\) around \([p_\gamma,p_0]\) which encloses no zero of \(\widetilde v_B\). Such a contour exists at every sufficiently large fixed \(a\), since the base window is nonzero on the closed real segment. It may depend on \(a\); no uniform separation is asserted. Define, for \(\xi\) outside this contour,

$$
\mathcal C_{\mathcal B}(\xi)
=\frac1{2\pi i}\oint_{\mathcal C_a}
\frac{\mathcal B_\gamma(q)}{\xi-q}\,dq,
\qquad
\mathcal C_{\mathcal A}(\xi)
=\frac1{2\pi i}\oint_{\mathcal C_a}
\frac{\mathcal A_\gamma(q)}{\xi-q}\,dq.
\tag{18}
$$

The differences

$$
\mathcal B_{\rm ent}=\mathcal B_\gamma-\mathcal C_{\mathcal B},
\qquad
\mathcal A_{\rm ent}=\mathcal A_\gamma-\mathcal C_{\mathcal A}
\tag{19}
$$

extend to entire functions. Endpoint principal parts are included in the contour integrals; replacing them by the interior jump density alone would be incomplete.

The combination
\(\mathcal A_\gamma(q)+\mathcal B_\gamma(q)r_1(q)
=T_a(q)\mathcal R_{\gamma,a}(q)\)
is holomorphic inside \(\mathcal C_a\). Cauchy's theorem therefore gives the exact paired formula

$$
\boxed{
\mathcal R_{\gamma,a}(\xi)
=\frac1{T_a(\xi)}
\left[
\mathcal A_{\rm ent}(\xi)+\mathcal B_{\rm ent}(\xi)r_1(\xi)
+\frac1{2\pi i}\oint_{\mathcal C_a}
\mathcal B_\gamma(q)
\frac{r_1(\xi)-r_1(q)}{\xi-q}\,dq
\right].
}
\tag{20}
$$

The cut contribution is a divided difference of the genuine logarithmic derivative. The entire pair is part of the exact identity.

## Projected divided difference

Suppress the indices on the actual Padé polynomials and set

$$
\begin{gathered}
m=\lfloor .227a\rfloor,\qquad
D_0=L_aQ_{m,a},\qquad D_a=T_aD_0,\\
n=m+\deg L_a+2K+68,\\
\mathscr L_{D_0}f=f-\frac{\Pi_n(D_0f)}{D_0},
\qquad
\mathscr L_{D_a}f=f-\frac{\Pi_n(D_af)}{D_a}.
\end{gathered}
\tag{21}
$$

Then

$$
\mathscr L_{D_a}\!\left(\frac f{T_a}\right)
=\frac1{T_a}\mathscr L_{D_0}f.
\tag{22}
$$

The rational Padé approximation \(r_1^{\mathrm P}\) and its error are

$$
\begin{aligned}
r_1^{\mathrm P}
&=\frac1{4\pi a}
\left[
C_a+\frac{J_a}{L_a}
+(q_a-\xi)\frac{A_{m,a}}{Q_{m,a}}
\right],\\
e_a(\xi)
&=r_1(\xi)-r_1^{\mathrm P}(\xi)
=\frac{q_a-\xi}{4\pi a}
\left(F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right).
\end{aligned}
\tag{23}
$$

The actual orthogonality gives
\(\Pi_n(D_0e_a)=0\), since \(n\le2m\) eventually. Also \(D_0r_1^{\mathrm P}\) is a polynomial of degree at most \(n\).

For \(q\) outside the target interval, write

$$
\begin{gathered}
H_q(\xi)=\frac{r_1(\xi)-r_1(q)}{\xi-q},\\
\mathcal K_n(q,\xi)
=\frac1{\xi-q}
-\Pi_n\!\left(\frac1{\,\cdot-q}\right)(\xi),\\
\mathcal I_a(q)
=\int_{-1}^1\frac{D_0(u)e_a(u)}{u-q}\,du,
\end{gathered}
\tag{24}
$$

and let \(K_n(\xi,q)\) be the Legendre projection kernel with Lebesgue measure on \([-1,1]\). Direct polynomial division and orthogonality give

$$
\boxed{
\begin{aligned}
\mathscr L_{D_0}H_q(\xi)
={}&\frac{e_a(\xi)}{\xi-q}
-e_a(q)\frac{D_0(q)}{D_0(\xi)}\mathcal K_n(q,\xi)\\
&-\frac{K_n(\xi,q)}{D_0(\xi)}\mathcal I_a(q).
\end{aligned}
}
\tag{25}
$$

For completeness, the divided difference of \(r_1^{\mathrm P}\), after multiplication by \(D_0\), is a polynomial of degree at most \(n\), so it is reproduced. For the error term, orthogonality gives

$$
\Pi_n\!\left(\frac{D_0e_a}{\,\cdot-q}\right)(\xi)
=K_n(\xi,q)\mathcal I_a(q).
\tag{26}
$$

Indeed, subtract the value at \(q\) from each degree-\(n\) basis polynomial and divide by \(u-q\); the resulting polynomial is annihilated by \(D_0e_a\). Dividing \(D_0(u)\) by \(u-q\) gives the second term of (25).

Every object in (25) is from the actual construction. The last term also has a positive-square representation. Let

$$
\begin{aligned}
W_a(u)&=\prod_{\ell=1}^{2m+1}(u-x_{\ell,a}),\\
I_a(u)&=\int
\frac{Q_{m,a}(p)^2}{(p-u)W_a(p)}\,d\mu_a(p),\\
\omega_a(u)&=
\frac{L_a(u)(q_a-u)I_a(u)}{|Q_{m,a}(u)|}>0 .
\end{aligned}
\tag{27}
$$

The polynomial \(W_a\) is the actual monic degree-\((2m+1)\) orthogonal polynomial for \(\omega_a(u)\,du\). Since \(Q_{m,a}\) is monic and all its roots lie to the right of \(p_0\),

$$
D_0(u)e_a(u)=\frac{(-1)^m}{4\pi a}W_a(u)\omega_a(u),
\qquad -1<u<1.
\tag{28}
$$

For \(1<q<p_0\), orthogonality of \(W_a\) consequently gives

$$
\boxed{
\mathcal I_a(q)=
\frac{(-1)^{m+1}}{4\pi a\,W_a(q)}
\int_{-1}^1\frac{W_a(u)^2\omega_a(u)}{q-u}\,du.
}
\tag{29}
$$

The integral is strictly positive. The other nontrivial quantity in (25), \(e_a(q)\), is the actual positive Padé square error for \(1<q<p_0\):

$$
e_a(q)=
\frac{q_a-q}{4\pi a}
\frac{W_a(q)}{Q_{m,a}(q)^2}
\int\frac{Q_{m,a}(p)^2}{(p-q)W_a(p)}\,d\mu_a(p)>0.
\tag{30}
$$

Thus the finite-cut kernel reduces exactly to two actual positive squares and the source-side Padé error, with the signs in (25) and (29) retained. The formula does not replace the signed cut density by a positive one.

## The entire wave survives projection

The entire term in (20) is nonpolynomial. This is a fixed-\(a\) statement and needs no hypothesis on the limiting Padé root distribution.

For real \(E\to+\infty\), use the real \(J,Y\) pair corresponding to (3). The leading fixed-order Hankel expansion gives

$$
\begin{aligned}
V_H^J(E)
&=\mathfrak c_H E^{65/4}
\left[\cos\!\left(z_H-\frac{67\pi}{4}\right)
+O_H(E^{-1/2})\right],\\
V_H^Y(E)
&=\mathfrak c_H E^{65/4}
\left[\sin\!\left(z_H-\frac{67\pi}{4}\right)
+O_H(E^{-1/2})\right],\\
z_H&=4\pi\sqrt{H(E-H)},
\qquad \mathfrak c_H\ne0.
\end{aligned}
\tag{31}
$$

This is [DLMF §10.17](https://dlmf.nist.gov/10.17), applied at fixed \(a,H\). The Wronskian parameter derivative contributes a further factor of order \(E^{1/2}\). Hence (9), equivalently evaluated in this real fundamental pair, gives

$$
b_\gamma(E)
=\mathfrak b_{a,\gamma}E^{-1/2}
\left[
\sin(z_G-z_B)+O_{a,\gamma}(E^{-1/2})
\right],
\qquad \mathfrak b_{a,\gamma}\ne0.
\tag{32}
$$

For all sufficiently large fixed \(a\), \(\mathcal P_\Lambda\) has degree \(68\) and nonzero leading coefficient. Therefore

$$
\mathcal B_\gamma(\xi)
=\mathfrak d_{a,\gamma}\xi^{K+67.5}
\left[
\sin\!\left(
4\pi a(\sqrt\gamma-\sqrt\beta)\sqrt{d\xi}
+O_{a,\gamma}(\xi^{-1/2})
\right)
+O_{a,\gamma}(\xi^{-1/2})
\right],
\tag{33}
$$

with \(\mathfrak d_{a,\gamma}\ne0\). The finite-contour Cauchy part in (18) is \(O_{a,\gamma}(\xi^{-1})\). Thus \(\mathcal B_{\rm ent}\) has the same oscillatory leading term. It is an entire function of order at most \(1/2\), and it is not a polynomial.

More importantly, \(\mathcal B_{\rm ent}\) is nonzero at infinitely many positive spectral zeros \(p_{j,a}\) of the base window. At those zeros,

$$
z_B=\pi j+\theta_a+O_a(j^{-1}),
\qquad
z_G-z_B=
\pi\left(\sqrt{\gamma/\beta}-1\right)j
+\theta_{a,\gamma}+O_{a,\gamma}(j^{-1}).
\tag{34}
$$

The frequency coefficient lies strictly between \(-1\) and \(0\). Its sine cannot tend to zero at every integer \(j\): this is immediate for a nontrivial rational rotation, and follows from density for an irrational rotation. There is an infinite subsequence on which its modulus is bounded below. Equation (33), together with the decaying Cauchy part, proves the claim.

The residue of the entire-pair contribution in (20) at such a zero is

$$
\frac{\mathcal B_{\rm ent}(p_{j,a})}{T_a(p_{j,a})}
\operatorname{Res}_{\xi=p_{j,a}}r_1(\xi).
\tag{35}
$$

The derivative residue is nonzero for all but at most the one zero-velocity location. These infinitely many residues survive \(\mathscr L_{D_a}\), since \(D_a\) is a polynomial and the subtracted projection has only finitely many possible poles. Consequently

$$
\mathscr L_{D_a}
\left(
\frac{\mathcal A_{\rm ent}+\mathcal B_{\rm ent}r_1}{T_a}
\right)\not\equiv0 .
\tag{36}
$$

This is the obstruction to an exact cut-only source formula. It does not show that the surviving term exceeds the desired exponential cap.

## Complete source identity

Retain the complete signed source

$$
\sigma_>=
\mathbf1_{E>\epsilon_0a}
\left(
\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)}
\right),
\qquad \epsilon_0=10^{-3}.
\tag{37}
$$

For any function \(F\) of the scaled energy, define

$$
\mathfrak S_a(F)=
\sum_J\int
\frac{v_{\beta a}(E)}{T_a(\xi(E/a))}
F(\xi(E/a))\,d\sigma_{>,J}(E).
\tag{38}
$$

Combining (20), (22), and (25) yields the exact full-source decomposition

$$
\boxed{
\begin{aligned}
\sum_J\int v_{\beta a}(E)
\mathscr L_{D_a}\mathcal R_{\gamma,a}(\xi(E/a))
\,d\sigma_{>,J}(E)
={}&
\mathfrak S_a\!\left(
\mathscr L_{D_0}(\mathcal A_{\rm ent}
+\mathcal B_{\rm ent}r_1)
\right)\\
&+\frac1{2\pi i}\oint_{\mathcal C_a}
\mathcal B_\gamma(q)\,
\mathfrak S_a\!\left(\mathscr L_{D_0}H_q\right)\,dq .
\end{aligned}
}
\tag{39}
$$

At each fixed \(a\), the contour is separated from the compact physical integration set, so this interchange is legitimate. Equation (25), with (29)–(30), can be substituted into the second term. No row, remainder, or atom has been removed from \(\mathfrak S_a\).

The inherited actual-to-raw interface in [radial-signed-phase.md](radial-signed-phase.md) then converts the left side into the actual individual-energy quotient, with errors of rates below \(6.869\) and \(5\). Establishing the required \(a\)-exponent still requires both terms of (39), or a proved cancellation between them. The fixed-\(a\) asymptotic (33) cannot supply that exponent.

## Separate coefficient approximation barrier

The unchanged denominator reproduces a larger exact module than the Taylor jets alone. If \(A,B\) are arbitrary polynomials of degree at most \(2K+67\), then

$$
F=\frac{A+B r_1}{\mathcal P_\Lambda t^K}
\quad\Longrightarrow\quad
\mathscr L_{D_a}F
=
\frac{B}{\mathcal P_\Lambda t^K}
\frac{\mathcal E_a}{4\pi a}.
\tag{40}
$$

The same degree count and actual Padé orthogonality prove this: \(D_aF=L_aQ(A+B r_1)\), and the only nonpolynomial term has the actual error multiplied by \(B\). The condition \(m\ge4K+\deg L_a+135\) is already satisfied.

Separate polynomial approximation of the two transfer coefficients might therefore appear to improve the Taylor argument. The \(b_\gamma\) coefficient itself prevents a uniform small-error approximation of this kind in a concrete macroscopic range.

Set

$$
\widehat{\mathcal B}_{\gamma,a}(x)
=e^{-4\pi(\beta-\gamma)a}
\mathcal P_\Lambda(t(x))t(x)^K b_\gamma(ax),
\qquad
I=[.001,.15].
\tag{41}
$$

Equation (13) gives its actual action

$$
\frac1a\log|\widehat{\mathcal B}_{\gamma,a}(x)|
\longrightarrow
F_\gamma(x):=
D_\gamma(x)+\rho\log(1-x/\beta),
\qquad \rho=10^{-4},
\tag{42}
$$

uniformly on \(I\cup\{z\}\).

For every complex polynomial \(P\) of degree at most \(M\), the exact Chebyshev extrapolation inequality is

$$
|P(z)|
\le T_M(409/149)\|P\|_I,
\qquad
\frac{2z-.15-.001}{.15-.001}=\frac{409}{149}.
\tag{43}
$$

For complex coefficients, rotate \(P(z)\) to be nonnegative real and apply the real polynomial extremal inequality to its real part. Taking \(M=2K+67\), the allowed growth rate is
\(2\rho\operatorname{arcosh}(409/149)\).

For every fixed \(.3006<\gamma\le.3598\), put \(\delta=\beta-\gamma\ge1/5000\). The function \(D_\gamma(x)\) is increasing in \(x\), and

$$
\begin{aligned}
D_\gamma(z)-D_\gamma(\kappa)
&\ge\delta\,2\pi
\left[\frac{11}{3\sqrt2}-\frac{19}{2\sqrt{21}}\right]
>3\delta,\\
\sup_I F_\gamma&\le D_\gamma(\kappa).
\end{aligned}
\tag{44}
$$

For the first inequality, differentiate \(S_h\) in its scale:
\(\partial_h^2S_h(x)=-\pi x^2/[h(h-x)]^{3/2}\).
The difference of the first derivatives at \(z\) and \(\kappa\) decreases with \(h\), so its value at \(h=\beta\) is a lower bound throughout \([\gamma,\beta]\).

Using \(\log(9/2)<8/5\) and
\(\operatorname{arcosh}(409/149)<\log6<9/5\), equations (42)–(44) give

$$
F_\gamma(z)-\sup_I F_\gamma
-2\rho\operatorname{arcosh}(409/149)
>
\frac3{5000}-\frac8{5\cdot10000}
-\frac{18}{5\cdot10000}
=8\times10^{-5}.
\tag{45}
$$

In particular, the obstruction has a strict uniform margin.

If

$$
\varepsilon_{M,a}
=\inf_{\deg P\le M}
\|\widehat{\mathcal B}_{\gamma,a}-P\|_{I\cup\{z\}},
\tag{46}
$$

then (43) gives the finite-\(a\) lower bound

$$
\varepsilon_{M,a}\ge
\frac{
|\widehat{\mathcal B}_{\gamma,a}(z)|
-T_M(409/149)\|\widehat{\mathcal B}_{\gamma,a}\|_I
}{1+T_M(409/149)}.
\tag{47}
$$

Thus its best approximation error grows exponentially:

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log\varepsilon_{2K+67,a}
\ge
F_\gamma(z)-2\rho\operatorname{arcosh}(409/149)>0.
}
\tag{48}
$$

The final strict positivity also follows directly from
\(D_\gamma(z)>4\pi\delta\): indeed
\(\partial_hS_h(z)>4\pi\), while the two subtracted logarithmic costs are less than \(0.00052\) and \(\delta\ge1/5000\).

This rules out separately approximating the actual normalized \(b_\gamma\) coefficient in the module (40) to the small absolute error required by the full-source estimate. It does not rule out a coupled approximation retaining cancellation between \(a_\gamma\) and \(b_\gamma r_1\), and it is not a lower bound for the true projected source (39).
