# A paired Padé error contour for the actual turning cut

The complete \(Q/A\) combination in the actual turning cut has an exact representative involving only the actual Padé error. The replacement is valid on the physical diagonal and has a precise inverse-transform identity when the row parameter is frozen independently.

For this complete error multiplied by the exact Legendre kernel, moving the evaluation point from \(p_0\) to \(p_0-3/8\) gives a uniform exponential gain greater than \(0.029\). This point is exactly the virtual point of the Gaussian deformation at the leading endpoint spin parameter. The same gain persists throughout its central Gaussian region.

The actual numerator also has a positive quadrature formula. Its zeros interlace to the right of the denominator zeros, so the denominator's Gaussian transform bound extends to the numerator with the same exponential rate and only a polynomial normalization loss. The retained growing turning power adds less than \(0.011\) to the real-Laplace exponential bound.

These are whole-multiplier identities and bounds. They do not estimate the complementary contour region or complete the leading-MWK cut inversion. The actual source, growing degrees, and turning power are unchanged.

The [entry](../ENTRY.md) was read in full. The exact cut distribution, coefficient functions, and frozen-real-parameter transform are those of [turning-cut-distribution.md](turning-cut-distribution.md). The uniform real-parameter denominator potential, including the edge, is established in [turning-cut-spin-transform.md](turning-cut-spin-transform.md). No previously completed note is changed here.

## Whole error on the physical diagonal

Keep
\[
p_0=21/5,\quad d=1/40,\quad
\beta=9/25,\quad \kappa=3/20,\quad
m=\lfloor .227a\rfloor,\quad K=\lfloor .0001a\rfloor,
\quad N=m+k_a+2K+208.
\tag{1}
\]
Write \(\lambda=.227\), \(\nu=.2272\), and \(b=p_0+r\). For the actual translated positive measure,
\[
F_r(q)=F_a(q-r),\qquad
E_r(q)=Q_{r,a}(q)F_r(q)-A_{r,a}(q).
\tag{2}
\]
The notation \(E_r\) in this note denotes the Padé remainder, not the physical energy.

For the two exact functions in the cut-distribution note, the base logarithmic derivative identity gives
\[
\boxed{
F_Q(t)=-F_A(t)\,
F_a\!\left(p_0-\frac{t}{ad}\right).
}
\tag{3}
\]
Define
\[
G_a(t)=-t^K F_A(t).
\tag{4}
\]
The factor \(t^K\), with its actual growing degree, remains in this definition.

For \(t,u\ge0\), \(t+u=\Delta\), and \(q=p_0+u/(ad)\),
\[
\begin{aligned}
t^K\left[F_Q(t)Q_{r,a}(q)+F_A(t)A_{r,a}(q)\right]
&=
G_a(t)\left[
Q_{r,a}(q)F_{\Delta/(ad)}(q)-A_{r,a}(q)
\right].
\end{aligned}
\tag{5}
\]
On the actual diagonal \(\Delta=ad r=\delta\), this becomes exactly
\[
\boxed{
t^K\left[F_Q(t)Q_{r,a}(q)+F_A(t)A_{r,a}(q)\right]
=G_a(t)E_r(q).
}
\tag{6}
\]
Thus the complete row cut can be written
\[
\boxed{
\begin{aligned}
\mathscr C_{B,\delta}(E)
={}&-\frac{\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\Bigg\langle\mathcal M_B(u),
\mathbf1_{[0,\delta]}(u)\,
G_a(\delta-u)\\
&\qquad\qquad\times
E_{\delta/(ad)}\!\left(p_0+\frac{u}{ad}\right)
\mathcal K_N\!\left(p_0+\frac{u}{ad},\xi(E)\right)
\Bigg\rangle .
\end{aligned}
}
\tag{7}
\]
The causal distribution \(\mathcal M_B\) includes all target-endpoint delta derivatives. Equation (7) is not a bulk-only \(J\)-integral.

At each positive spectral pole of \(E_r\), the diagonal coefficient has the corresponding zero of the base window. Indeed, a pole at \(q=p_k+r\) corresponds to
\[
u=ad r+ad(p_k-p_0),\qquad
t=-ad(p_k-p_0),\qquad B-t=E_k(B).
\tag{8}
\]
The factor \(G_a(t)\) contains \(V_B^I(B-t)\). These poles lie beyond the physical integration endpoint \(u=ad r\); the original algebraic coefficient in (5) also supplies their analytic continuation and cancellation. The fixed determinant denominator remains part of that coefficient. This diagonal cancellation is not an assertion about a separately frozen off-diagonal product.

## Exact frozen-parameter identity

Freezing \(r\) does not make (6) an identity for all \(\Delta\). Its discrepancy is explicit. For \(s=\Delta/(ad)\),
\[
F_s(q)-F_r(q)
=(r-s)\int
\frac{d\mu_a(p)}
{(p+s-q)(p+r-q)}.
\tag{9}
\]
In the convolution coordinates,
\[
p+s-q=p-p_0+\frac{t}{ad},\qquad
p+r-q=p-p_0+r-\frac{u}{ad}.
\tag{10}
\]

Here is a finite-support convention under which the transform identity is exact. Multiply the \(t\)-functions by one common smooth cutoff, equal to one through \(a/64\) and supported before \(B/2\). For each real \(r\), multiply the \(u\)-functions by a smooth cutoff \(\chi_{r,a}\) equal to one through \(ad r\), and supported strictly before
\[
ad r+\frac12ad(p_{1,a}-p_0).
\tag{11}
\]
It can be taken identically one near zero, including at \(r=0\). The actual first-node gap is at least \(c a^{-2}\), so the transition interval in (11) has positive physical length at least \(c'/a\). No complex-\(r\) continuation is used.

Let \(H_{r,a}(\Delta)\) denote the old frozen-\(r\) convolution with these common cutoffs, and let \(\widetilde H_{r,a}(\Delta)\) be the same convolution with the coefficient replaced by \(G_a(t)E_r(q)\). Define \(R_{r,a}\) by the same distributional convolution, replacing its coefficient by
\[
G_a(t)Q_{r,a}(q)
\int\frac{d\mu_a(p)}
{(p-p_0+t/(ad))(p-p_0+r-u/(ad))}.
\tag{12}
\]
The same Legendre kernel, causal \(\mathcal M_B\), and cutoffs are included in all three functions.

Equations (5), (9), and (10) give the exact identity
\[
\boxed{
H_{r,a}(\Delta)-\widetilde H_{r,a}(\Delta)
=\left(r-\frac{\Delta}{ad}\right)R_{r,a}(\Delta).
}
\tag{13}
\]
All coefficients in (12) are regular on the chosen real supports; the underlying resolvent integral is positive there. The distribution itself need not be positive.

With Laplace variable \(s\), (13) becomes
\[
\boxed{
\widehat H_{r,a}(s)-\widehat{\widetilde H}_{r,a}(s)
=
\left(r+\frac1{ad}\partial_s\right)
\widehat R_{r,a}(s).
}
\tag{14}
\]
The transforms are entire finite-support transforms. Their inverse values agree exactly at \(\Delta=ad r\). Hence a uniform real-\(r\) inversion may work with the complete-error representative \(\widetilde H\). It need not bound the separate growing-degree \(Q\) and \(A\) operators independently.

The cutoffs in this argument are retained. A contour deformation of a coefficient's analytic continuation must still account for the finite endpoints and for the complementary part of the inversion contour.

## Exact whole-multiplier bound

Let \(W_r\) be the monic degree-\(L\) polynomial of actual target interpolation zeros, with \(L=2m+1\). The complete square error is
\[
E_r(z)=\frac{W_r(z)}{Q_{r,a}(z)}I_r(z),\qquad
I_r(z)=\int
\frac{Q_{r,a}(p)^2}{(p-z)W_r(p)}\,d\mu_{a,r}(p).
\tag{15}
\]
For a real \(x<b\), every spectral denominator is positive. Therefore
\[
|I_r(x+iy)|\le I_r(x),\qquad
|Q_{r,a}(x+iy)|\ge |Q_{r,a}(x)|.
\tag{16}
\]
If \(x>1\), the target zeros lie at distance at least \(x-1\), giving
\[
\boxed{
|E_r(x+iy)|
\le |E_r(x)|
\exp\!\left[\frac{L y^2}{2(x-1)^2}\right].
}
\tag{17}
\]
This bound retains \(Q\) and \(A\) through their exact error identity.

For a retained source point \(\xi=-v\le-p_0\), the exact positive Laplace representation of the Legendre kernel gives
\[
|\mathcal K_N(x+iy,\xi)|
\le|\mathcal K_N(x,\xi)|,\qquad x>1.
\tag{18}
\]
Define the positive real multiplier
\[
\mathcal F_{r,a}(x;\xi)
=|E_r(x)\mathcal K_N(x,\xi)| .
\tag{19}
\]
On \(1<x<b\),
\[
\partial_x\log|E_r(x)|
=\sum_{\ell=1}^{L}\frac1{x-x_{\ell,r}}
-\frac{Q_{r,a}'(x)}{Q_{r,a}(x)}
+\frac{I_r'(x)}{I_r(x)}
\ge\frac{L}{x+1}.
\tag{20}
\]

For the Legendre factor, Rodrigues' formula gives the positive representation
\[
Q_n^{\mathrm{Leg}}(x)
=\frac1{2^{n+1}}
\int_{-1}^{1}\frac{(1-y^2)^n}{(x-y)^{n+1}}\,dy,
\]
and hence
\[
-\partial_x\log|\mathcal K_N(x,-v)|
\le\frac{N+2}{x-1}+\frac1{x+v}.
\tag{21}
\]
Combining (20)–(21),
\[
\boxed{
\partial_x\log\mathcal F_{r,a}(x;\xi)
\ge
\frac{2m+1}{x+1}
-\frac{N+2}{x-1}
-\frac1{x-\xi}.
}
\tag{22}
\]
Uniformly for all real \(0\le r\le5/8\), \(\xi\le-p_0\), and \(7/2\le x\le p_0\), this is at least \(0.009a\) for sufficiently large \(a\). Consequently (17)–(18) give the explicit tube bound
\[
\boxed{
|E_r(x+iy)\mathcal K_N(x+iy,\xi)|
\le
\mathcal F_{r,a}(p_0;\xi)
\exp[-.009a(p_0-x)+.037a y^2].
}
\tag{23}
\]
No limiting denominator law is needed for this first bound.

## Gain at the physical virtual point

The actual denominator potential strengthens (23) substantially. Set
\[
h=\frac38,\qquad x_*=p_0-h=\frac{153}{40}.
\tag{24}
\]
The exact real inequalities give
\[
\begin{aligned}
\frac{\mathcal F_{r,a}(x_*;\xi)}
{\mathcal F_{r,a}(p_0;\xi)}
\le{}&
\left(\frac{x_*+1}{p_0+1}\right)^{2m+1}
\left(\frac{p_0-1}{x_*-1}\right)^{N+2}
\frac{p_0-\xi}{x_*-\xi}
\left|\frac{Q_{r,a}(p_0)}{Q_{r,a}(x_*)}\right|.
\end{aligned}
\tag{25}
\]
Here \(I_r(x_*)/I_r(p_0)\le1\), each target factor is bounded separately, and the Legendre ratio follows by integrating (21).

The uniform actual denominator potential, including \(r=0\) at its edge, gives
\[
\frac1a\log
\left|\frac{Q_{r,a}(p_0)}{Q_{r,a}(x_*)}\right|
=
-2\lambda\int_{-1}^{1}
\log\frac{\sqrt{r+h}+\sqrt{p_0+r-y}}
{\sqrt r+\sqrt{p_0+r-y}}\,d\tau_{p_0+r}(y)
+o(1).
\tag{26}
\]
Its uniformity follows from the same off-support analytic formula and uniform edge logarithmic tightness used in the spin-transform note; adding the fixed point \(x_*<p_0\) introduces no new endpoint.

The difference \(\sqrt{r+h}-\sqrt r\) decreases in \(r\), while
\(\sqrt r+\sqrt{p_0+r+1}\) increases. Thus the integral in (26) is at least
\[
\log\frac{1+\sqrt{233/40}}
{\sqrt{5/8}+\sqrt{233/40}}
>\frac5{83}.
\tag{27}
\]
For the last inequality, use
\(\sqrt{5/8}<4/5\), \(\sqrt{233/40}<121/50\), and
\(\log(1+y)\ge2y/(2+y)\).

Since
\[
\frac{x_*+1}{p_0+1}=\frac{193}{208},
\qquad
\frac{p_0-1}{x_*-1}=\frac{128}{113},
\]
the elementary inequalities
\(\log(1-y)\le-y\) and \(\log(1+y)\le y\) give
\[
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\frac{\mathcal F_{r,a}(x_*;\xi)}
{\mathcal F_{r,a}(p_0;\xi)}
&\le
-\frac{227}{500}\frac{15}{208}
+\frac{142}{625}\frac{15}{113}
-\frac{227}{500}\frac5{83}\\
&<-.029 .
\end{aligned}
\tag{28}
\]
The bound is uniform in the complete real-\(r\) interval and retained source range. In particular,
\[
\boxed{
|E_r(x_*+iy)\mathcal K_N(x_*+iy,\xi)|
\le
\mathcal F_{r,a}(p_0;\xi)
\exp[-.029a+.037a y^2+o(a)].
}
\tag{29}
\]

This is exactly the physical Gaussian virtual point. With
\[
\chi=4\pi^2\beta a,\qquad
s_\kappa=\frac{2\pi\beta}{\kappa^{3/2}},
\]
one has the exact identity
\[
\boxed{
\frac{\chi}{ad\,s_\kappa^2}
=\frac{\kappa^3}{\beta d}
=\frac38.
}
\tag{30}
\]
No approximate match of two unrelated constants is being used.

## Central Gaussian region

The actual off-edge potential can also be differentiated uniformly on compact subsets of \(x<b\):
\[
-\frac1a\frac{Q_{r,a}'(x)}{Q_{r,a}(x)}
=
\frac{\lambda}{\sqrt{b-x}}
\int_{-1}^{1}
\frac{d\tau_b(y)}
{\sqrt{b-x}+\sqrt{b-y}}
+o(1).
\tag{31}
\]
Consequently, uniformly for
\[
x_*\le x\le p_0-\frac18,\qquad 0\le r\le\frac58,
\]
the sum of the target-zero and denominator contributions in (20) is at most
\[
\left[
\frac{2\lambda}{x_*-1}
+\frac{\lambda}
{\sqrt{1/8}\,[\sqrt{1/8}+\sqrt{p_0-1}]}
+o(1)
\right]a<.462a.
\tag{32}
\]
The remaining \(I_r'/I_r\le(b-x)^{-1}\) is bounded independently of \(a\). The Legendre logarithmic derivative is negative, so the same upper bound applies to \(\partial_x\log\mathcal F_{r,a}\) for all sufficiently large \(a\).

For \(y=(y_1,y_2)\in\mathbb R^2\), put
\[
z(y)=p_0+
\frac{(y_1+i\sqrt\chi/s_\kappa)^2+y_2^2}{ad}.
\tag{33}
\]
Then
\[
\Re z=x_*+\frac{|y|^2}{ad},
\qquad
a(\Im z)^2=60y_1^2.
\tag{34}
\]
On the central region \(|y|^2\le a/160\), the real part lies in the interval of (32). Combining (17), (28), (32), and (34) gives
\[
\begin{aligned}
|E_r(z(y))\mathcal K_N(z(y),\xi)|
\le
\mathcal F_{r,a}(p_0;\xi)
\exp[-.029a+o(a)]
\exp[18.48|y|^2+2.22y_1^2].
\end{aligned}
\tag{35}
\]
Since \(s_\kappa>38.935\),
\[
\boxed{
e^{-s_\kappa|y|^2}
|E_r(z(y))\mathcal K_N(z(y),\xi)|
\le
\mathcal F_{r,a}(p_0;\xi)
e^{-.029a+o(a)}e^{-18.23|y|^2},
\qquad |y|^2\le a/160.
}
\tag{36}
\]
Its integral over this region is bounded by the same right-side exponential times a fixed constant. Fixed-order polynomial factors from the endpoint distribution can be absorbed with a polynomial cost.

Equation (36) bounds the complete paired multiplier on the central shifted-Gaussian contour. It is not, by itself, a representation of the entire actual inverse transform. The complementary contour, the finite endpoints or cutoffs used for the frozen family, the base \(I\)-factor and \(t^K\), and the final exact integer-spin sum still have to be handled together. The exact diagonal replacement (13)–(14) and whole-error bounds above provide inputs for that remaining argument.

## Positive numerator and the Gaussian bound

There is an additional exact structure for the whole \(Q/A\) transform. The actual numerator itself has a positive quadrature representation and a real zero set to the right of the spectral edge.

Freeze a real \(r\), and put
\[
d\varpi_r(p)=\frac{d\mu_{a,r}(p)}{W_r(p)}.
\tag{37}
\]
This is positive on its support. The actual \(Q=Q_{r,a}\) is its monic degree-\(m\) orthogonal polynomial. Its moments through degree \(2m\) are finite. Let \(\zeta_1<\cdots<\zeta_m\) be its zeros, and let \(\omega_i>0\) be the associated \(m\)-node Gaussian quadrature weights. Define
\[
h_m=\int Q(p)^2\,d\varpi_r(p)>0,
\qquad w_i=\omega_iW_r(\zeta_i)>0.
\tag{38}
\]

The exact numerator identity is
\[
\boxed{
\frac{A_{r,a}(z)}{Q_{r,a}(z)}
=h_m+\sum_{i=1}^{m}\frac{w_i}{\zeta_i-z}.
}
\tag{39}
\]
Here the positive constant term is required; this is the actual type-\([m/m]\) numerator.

To prove (39), let
\[
R_z(p)=\frac{W_r(p)-W_r(z)}{p-z}.
\]
It is monic of degree \(2m\). The Gaussian quadrature error of \(R_z\) is \(h_m\), because \(R_z-Q^2\) has degree at most \(2m-1\). Also the polynomial
\((Q(p)^2-Q(z)^2)/(p-z)\) has degree at most \(2m-1\). Its exact quadrature identity yields
\[
\int\frac{d\varpi_r(p)}{p-z}
-\sum_i\frac{\omega_i}{\zeta_i-z}
=\frac1{Q(z)^2}
\int\frac{Q(p)^2}{p-z}\,d\varpi_r(p).
\tag{40}
\]
Combining polynomial division with (40) gives
\[
F_r(z)-h_m-\sum_i\frac{w_i}{\zeta_i-z}
=\frac{W_r(z)}{Q(z)^2}I_r(z).
\]
The right side is the exact actual Padé error. This proves (39), first off the real support and then as a meromorphic identity.

In particular \(A=A_{r,a}\) has degree exactly \(m\), with leading coefficient \(h_m\). Its zeros \(\eta_i\) satisfy
\[
\boxed{
\zeta_i<\eta_i<\zeta_{i+1}\quad(1\le i<m),
\qquad
\zeta_m<\eta_m.
}
\tag{41}
\]
Indeed, the right side of (39) is strictly increasing between consecutive poles. It rises from \(-\infty\) to \(+\infty\) on each bounded pole interval and from \(-\infty\) to \(h_m>0\) on the last interval. These are its \(m\) simple zeros. Thus every numerator zero is also strictly above \(b\), and \(\eta_i>\zeta_i\) root by root.

Let \(S\ge s_\kappa\), and set
\[
A_0=\frac{\chi}{ad\,S^2},\qquad
z_*=p_0-A_0,\qquad
\Gamma_Q=\frac1{ad}\sum_i\frac1{\zeta_i-z_*},
\qquad
\Gamma_A=\frac1{ad}\sum_i\frac1{\eta_i-z_*}.
\tag{42}
\]
Then \(z_*\in[153/40,p_0)\), and
\[
\Gamma_A\le\Gamma_Q.
\tag{43}
\]
For a real Gaussian vector \(y\), in any even dimension used for a fixed Laurent order, write
\[
z(y)=p_0+
\frac{|y|^2-\chi/S^2+2i\sqrt\chi\,y_1/S}{ad}.
\]
For every root \(\zeta>p_0\),
\[
|\zeta-z(y)|
\le \zeta-z_*+\frac{|y|^2}{ad}.
\tag{44}
\]
Squaring proves this directly: the imaginary-square contribution is at most \(4A_0|y|^2/(ad)\), and \(\zeta-z_*\ge A_0\). Hence
\[
\begin{aligned}
|Q_{r,a}(z(y))|
&\le |Q_{r,a}(z_*)|e^{\Gamma_Q|y|^2},\\
|A_{r,a}(z(y))|
&\le |A_{r,a}(z_*)|e^{\Gamma_A|y|^2}
\le |A_{r,a}(z_*)|e^{\Gamma_Q|y|^2}.
\end{aligned}
\tag{45}
\]
The numerator therefore obeys the same Gaussian integrability condition as the denominator.

Its virtual value has the needed normalization. Since \(1<z_*\le p_0\le b\), the positive square error has positive sign there, and (39) gives
\[
0<\frac{A_{r,a}(z_*)}{Q_{r,a}(z_*)}
=F_r(z_*)-\frac{W_r(z_*)I_r(z_*)}{Q_{r,a}(z_*)^2}
\le F_r(z_*)\le F_a(p_0).
\tag{46}
\]
The last quantity has a polynomial bound in \(a\). This follows, for example, by evaluating the exact Bessel logarithmic-derivative identity at the turning point: the common \(e^{-\Lambda}\) normalization cancels, the normalized \(I\)-seeds have their finite power-series values, and \(q_a-p_0\) stays bounded away from zero. Thus
\[
\boxed{
|A_{r,a}(z(y))|
\le\operatorname{poly}(a)
|Q_{r,a}(z_*)|e^{\Gamma_Q|y|^2},
\qquad S\ge s_\kappa,
}
\tag{47}
\]
uniformly for all real \(r\in[0,5/8]\).

The same polynomial normalization is available for the large-\(S\) tail at a source point \(\xi< -1\). The sign of the Padé error there is reversed, so one must not assert \(A(\xi)/Q(\xi)\le F_r(\xi)\). Instead, monotonicity of the positive rational function in (39) gives
\[
\boxed{
0<\frac{A_{r,a}(\xi)}{Q_{r,a}(\xi)}
\le\frac{A_{r,a}(p_0)}{Q_{r,a}(p_0)}
\le F_r(p_0)\le F_a(p_0)
\le\operatorname{poly}(a).
}
\tag{48}
\]

Equivalently, at the differential-operator level,
\[
(-1)^mA_{r,a}\!\left(p_0-\frac{\partial_S}{ad}\right)
=h_m\prod_i\left(\zeta_i-p_0+\frac{\partial_S}{ad}\right)
+\sum_iw_i\prod_{j\ne i}
\left(\zeta_j-p_0+\frac{\partial_S}{ad}\right).
\tag{49}
\]
Every coefficient in this decomposition is positive. Removing a root only decreases the Gaussian trace \(\Gamma_Q\).

Therefore any fixed-Laurent-order Gaussian estimate for the actual denominator operator that uses its virtual value and the condition \(\Gamma_Q<S\) extends to the actual numerator with the same exponential bound and only a polynomial normalization loss. The exact Legendre averaging may then be applied to both blocks. This supplies a whole numerator-and-denominator upper mechanism for the frozen-real-\(r\) causal transform. The growing \(t^K\) factor is bounded on the real axis below; the finite-support inversion and complete actual spin sum remain separate obligations.

## Cost of the retained turning power on the real Laplace axis

The actual \(K=\lfloor .0001a\rfloor\) can also be retained in a real-axis bound for the base \(I\)-factor. This is a bound for the frozen transform block, before inverse transformation.

On the common cutoff support \(0\le t<B/2\), the determinant denominator is uniformly separated from zero. The fixed coefficient functions in (31) of the cut-distribution note therefore give an absolute envelope by a fixed sum of
\[
\operatorname{poly}(a)e^\Lambda
t^{\mu/2+K+\ell}I_\mu(2\sqrt{\chi t}),
\qquad \mu\in\{33,34,35\},\qquad \ell=O(1).
\tag{50}
\]
The cutoff may be chosen between zero and one. Extending this positive envelope to the full half-line is an upper bound; the actual finite-support transform is not replaced by an equality.

For a nonnegative integer \(L=K+\ell\),
\[
\int_0^\infty e^{-qt}t^{\mu/2+L}
I_\mu(2\sqrt{\chi t})\,dt
=
\chi^{\mu/2}L!q^{-\mu-L-1}
e^{\chi/q}L_L^{(\mu)}(-\chi/q).
\tag{51}
\]
The Laguerre coefficients are positive at the displayed negative argument. For fixed \(\mu\ge0\),
\[
\begin{aligned}
L_L^{(\mu)}(-x)
&\le {L+\mu\choose\mu}
\sum_{j=0}^{L}{L\choose j}\frac{x^j}{j!}\\
&\le\operatorname{poly}(a)
\sum_{j=0}^\infty\frac{(Lx)^j}{(j!)^2}
\le\operatorname{poly}(a)e^{2\sqrt{Lx}}.
\end{aligned}
\tag{52}
\]
Thus the fixed change \(L-K\) has only polynomial cost, and Stirling's bound controls the remaining growing order exactly.

The source turning denominator obeys
\[
(B+\delta-E)^K\ge[(\beta-\kappa)a]^K
\]
on every retained physical row. After division by this factor, the extra exponential cost beyond the base \(e^{\chi/q}\) is at most
\[
\boxed{
\Psi_K(q)
=\rho\left[\log\frac{\rho}{(\beta-\kappa)q}-1\right]
+2\sqrt{\frac{\rho\,4\pi^2\beta}{q}},
\qquad \rho=.0001.
}
\tag{53}
\]
This is a limsup bound as \(a\to\infty\), uniform on the real range \(q\ge s_\kappa\). Both terms decrease with \(q\), and the fixed constants give
\[
\boxed{\sup_{q\ge s_\kappa}\Psi_K(q)<.011.}
\tag{54}
\]
For example, the square-root term is less than \(0.0122\), while
\(\log[\rho/((\beta-\kappa)s_\kappa)]<-11\), so the first term is less than \(-0.0012\).

The factors \(e^\Lambda\) in (50) and \(e^{-\Lambda}\) in the target \(K\)-branch distribution cancel. Therefore (54) is an additional cost of the actual growing turning power in the real-Laplace numerator-and-denominator block. It can be combined with a proved real-axis Gaussian and Legendre bound without treating \(K\) as fixed. It does not furnish a bound for the complementary Bromwich contour or for the complete integer-spin inversion.
