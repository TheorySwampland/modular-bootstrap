# A continuous-spin repair for both window components

The two components of the actual tilted window admit a common fourth-order hyperbolic equation. Its causal adjoint Green function gives an exact simultaneous repair by a signed ordinary donor density on a thin parabolic-depth band. A conservative absolute bound on that density fits strictly below the canonical reserve at the working parameters. Thus the mismatch between the two Bessel components can be removed without paying an additional exponential rate.

This construction has continuous spin. Restricting its smooth density to integer rows preserves the reserve bound but does not preserve the exact window identities. It therefore supplies neither an integer-spectrum completion nor a threshold-free modular repair. Integer realization and its alias error remain separate requirements.

The [entry](../ENTRY.md) was reread in full. The actual windows are those in [annulus-monotone-cost.md](annulus-monotone-cost.md), and the specified initializer and its complete anchor estimate are those in [annulus-reservoir-geometry.md](annulus-reservoir-geometry.md). The [common angular reservoir](common-angular-reservoir.md) supplies the preceding leading-action comparison. The present construction addresses the full two-component window, rather than only its leading action or its microscopic expansion.

## Common differential equation

Fix \(C>0\), \(n=32\), and write

$$
\lambda=4\pi,\qquad q=n+\frac32,\qquad
p=C^2-CE+\frac{J^2}{4},\qquad R=\sqrt p,\qquad z=\frac J2.
\tag{1}
$$

We work at \(R>0\). For a real parameter \(s\), define the compact and entire kernels

$$
\begin{aligned}
K_-(R,z;s)
&=\mathbf1_{R^2>(s+z)^2}
\bigl(R^2-(s+z)^2\bigr)^{n/2}
I_n\!\left(\lambda\sqrt{R^2-(s+z)^2}\right),\\
K_+(R,z;s)
&=F_{n+1}\!\left(R^2-(s+z)^2\right),\\
F_\nu(v)&=v^{-\nu/2}I_\nu(\lambda\sqrt v),
\end{aligned}
\tag{2}
$$

where \(F_\nu\) is continued by its entire power series. The compact kernel is assigned its continuous value at the boundary.

For \(u=\tanh\theta\), \(B=C\sqrt{1-u^2}\), and \(s=Cu\), the actual unnormalized window is exactly

$$
B^{-n}K_-(R,z;Cu)-B^{n+1}K_+(R,z;Cu).
\tag{3}
$$

Division by \(I_n(4\pi B)-I_{n+1}(4\pi B)\) gives \(U_B(E_\theta)\). Both factors in (3) depend on the tilt but not on the donor point. Matching the kernels separately therefore matches every actual tilted window, including its normalization.

Define

$$
\begin{aligned}
L_b&=4p\partial_p^2+4b\partial_p-\partial_z^2-\lambda^2,\\
Q_b&=\partial_R^2+\frac{2b-1}{R}\partial_R-\partial_z^2-\lambda^2.
\end{aligned}
\tag{4}
$$

These are the same operator in the two depth coordinates. The Bessel equation gives

$$
L_qK_+=0,\qquad L_{2-q}K_-=0.
\tag{5}
$$

The second equality holds distributionally across the compact boundary: the kernel vanishes there to order \(n=32\), so the second-order equation acquires no boundary source.

There is an exact operator identity

$$
\boxed{
P:=L_{3-q}L_q=L_{q+1}L_{2-q}.
}
\tag{6}
$$

For a direct check, put \(D=\partial_p\) and \(A=4pD^2-\partial_z^2-\lambda^2\). Then \(L_b=A+4bD\) and \([A,D]=-4D^2\); expansion of the two products proves (6). Also \(D L_b=L_{b+1}D\), which explains the index shift. It follows that

$$
P K_-=P K_+=0
\tag{7}
$$

for every real \(s\). In the remaining construction, \(P=Q_{3-q}Q_q\), and the formal adjoint is taken with respect to ordinary measure \(dR\,dz\).

## Exact causal transfer

Let the scalar demand in depth coordinates be

$$
d\mu=f(R)\,dR\,\delta_0(dz),\qquad
f\in C_c^\infty((R_s^-,R_s^+)),\qquad f\ge0.
\tag{8}
$$

Choose a donor interval

$$
0<R_d^-<R_d^+<R_s^-.
\tag{9}
$$

Use decreasing \(R\) as the future time direction. Let \(W\) be the causal solution of

$$
P^*W=\mu,
\tag{10}
$$

obtained by applying the two retarded factor inverses. It vanishes for \(R>R_s^+\), and finite propagation gives

$$
\operatorname{supp}W\subset
\{0<R\le R_s^+,\ |z|\le R_s^+-R\}.
\tag{11}
$$

Take a smooth cutoff \(\chi(R)\) which is zero at and below \(R_d^-\) and one at and above \(R_d^+\). Define the signed donor

$$
\boxed{
\nu=\mu-P^*(\chi W)=-[P^*,\chi]W.
}
\tag{12}
$$

The last equality uses \(\chi=1\) on the demand support. The donor is supported on the single transition slab

$$
R_d^-\le R\le R_d^+,
\qquad |z|\le R_s^+-R.
\tag{13}
$$

The source is smooth in its scalar energy coordinate. Consequently \(W\) is smooth below the whole source interval, including across the outgoing characteristic fronts, and (12) is a smooth ordinary signed density on (13). This regularity is material: a point source at one depth would produce differentiated characteristic measures in (12).

The regularity can be seen directly from the retarded factor kernels described below. Their characteristic singularities are integrated against the smooth function \(f(R_0)\). Derivatives of a characteristic step give values and derivatives of \(f\) at \(R_0=R+|z|\). All such terms are smooth, since \(f\) extends smoothly by zero at its endpoints. Near \(z=0\), this moving lower endpoint lies strictly below the source interval, so the absolute value introduces no singularity. The same argument applies after the second causal convolution.

For either kernel in (2), compact support of \(\chi W\) and (7) give

$$
\int K_\pm\,d\mu-\int K_\pm\,d\nu
=\langle P^*(\chi W),K_\pm\rangle
=\langle\chi W,P K_\pm\rangle=0.
\tag{14}
$$

The compact kernel has more than the four derivatives needed for this integration by parts. Thus the signed ordinary donor reproduces both components exactly, for every real \(s\). By (3),

$$
\boxed{
\int V_\theta\,d(\mu-\nu)=0
\quad\text{for every finite real }\theta.
}
\tag{15}
$$

The construction is even in \(z\), so the parity-even average in \(V_\theta\) makes no change. If the intended positive correction is \(y=\mu-\nu\), its removal part is \(\nu_+\), while \(\mu+\nu_-\) is added positive mass. The construction permits those positive additions throughout the same donor slab.

## Ordinary density bound

The factor kernels have a useful positive comparison. Set \(a_b=2b-1\). The ordinary adjoint satisfies

$$
Q_b^*\bigl(R^{a_b/2}v\bigr)
=R^{a_b/2}
\left[
\partial_R^2-\partial_z^2-\lambda^2
-\frac{a_b(a_b-2)}{4R^2}
\right]v.
\tag{16}
$$

For the two factors \(b=q,3-q\), respectively, the inverse-square coefficients are

$$
\frac{a_b(a_b-2)}4=1056,\qquad 992.
\tag{17}
$$

Both are positive. On a fixed scaled depth interval \(R\asymp a\), the conjugated retarded kernels are therefore positive by the Duhamel expansion from the massless wave kernel. They are bounded above by the constant-mass kernel

$$
G_m(t,z)=\frac12\mathbf1_{|z|\le t}
I_0\!\left(m\sqrt{t^2-z^2}\right),
\qquad
m=\sqrt{\lambda^2+\frac{1056}{(R_d^-)^2}}
=\lambda+O(a^{-2}).
\tag{18}
$$

The conjugating powers of \(R\) cost a constant depending on the fixed ratio of the largest and smallest depths, and hence no charge exponential. The convolution of two constant-mass kernels is

$$
(G_m*G_m)(t,z)
=\mathbf1_{|z|\le t}
\frac{\sqrt{t^2-z^2}}{4m}
I_1\!\left(m\sqrt{t^2-z^2}\right).
\tag{19}
$$

One may obtain (19) by differentiating the retarded resolvent with respect to \(m^2\), or by inserting the power series into the causal convolution. Positivity and (18) bound \(W\) by a fixed multiple of this kernel integrated against \(f\).

Fixed derivatives obey the same exponential bound with polynomial losses. To see this, differentiate the Duhamel series a fixed number of times. Derivatives of the inverse-square coefficient are bounded by fixed powers of \(a^{-1}\); derivatives on the characteristic fronts transfer to the smooth source profile as in the preceding section. The remaining interior Bessel derivatives are bounded by fixed polynomial factors times \(\exp[m(R_s^+-R)]\). The commutator in (12) has order at most three. It follows that for some fixed integers \(N,K\),

$$
\|\nu\|_{L^\infty(dR\,dz)}
\le
\operatorname{poly}(a)
\left(\sum_{j=0}^{N}\|f^{(j)}\|_{L^1}\right)
\exp\!\left[\lambda(R_s^+-R_d^-)+o(a)\right],
\tag{20}
$$

when the source and cutoff profiles have fixed or polynomially controlled widths and derivatives. The same conclusion holds for every prescribed fixed number of derivatives of \(\nu\), after increasing \(N,K\). Only the exponential rate in (20) is used below. No high-order derivative estimate uniform in the derivative order is asserted.

The physical coordinate change is

$$
E=C+\frac{z^2-R^2}{C},\qquad J=2z,
\qquad dR\,dz=\frac{C}{4R}\,dE\,dJ.
\tag{21}
$$

On the donor slab \(R\asymp a\), this Jacobian has upper and lower constant bounds. Thus (20) is also a pointwise ordinary density estimate in \((E,J)\). Conversion to the usual numerator on a compact physical-interior set costs only polynomial factors.

## A slab inside the available reserve

Use the working parameters

$$
\kappa=.15,\qquad \beta=.36,\qquad C=\beta a,
\qquad R_*:=\sqrt{\beta(\beta-\kappa)}.
\tag{22}
$$

The actual scalar negative part of the specified remote-anchor initializer is supported in \((.15a,.18a)\), after choosing the fixed anchor loss sufficiently small. On that interval its ordinary density is bounded by a polynomial times

$$
e^{(R_0+\eta)a},\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots,
\tag{23}
$$

for any sufficiently small fixed \(\eta>0\), with the corresponding fixed anchor choice. The canonical main term is positive, and the MWK remainder has smaller rate on this interval.

Choose a positive scalar envelope of height \(\operatorname{poly}(a)e^{(R_0+\eta)a}\), equal to that height on \([.15a,.18a]\), and smoothly supported in

$$
[.15a-1,.18a+1].
\tag{24}
$$

It dominates the actual deficit. All its fixed derivative norms have the same exponential rate. Its pushforward is a source of the form (8), with
\[
R_s^+=R_*a+O(1).
\]
The one-unit lower padding adds positive density only above \(.15a-1\). It therefore retains the asymptotic gap coefficient \(.15\), while making the scalar source smooth. The new response is not required to preserve the stronger finite-charge cutoff \(.15a\) exactly.

Center the donor slab at

$$
R_d=\frac7{10}R_*a.
\tag{25}
$$

At zero slab width, finite propagation gives
\[
|z|/a\le L:=\frac3{10}R_*.
\]
The corresponding physical support obeys

$$
.2571\le E/a\le .276,
\qquad |J|/a\le .164972725018\ldots,
\qquad E/a-|J|/a\ge .111027274981\ldots.
\tag{26}
$$

In particular it stays strictly inside the physical region. The canonical action there is

$$
\mathcal S(E/a,J/a)
=\frac{2\pi}{\sqrt\beta}
\left[
\sqrt{(\beta+z/a)^2-(R_d/a)^2}
+\sqrt{(\beta-z/a)^2-(R_d/a)^2}
\right].
\tag{27}
$$

For fixed depth it decreases with \(|z|\): the function \(t/\sqrt{t^2-(R_d/a)^2}\) decreases with positive \(t\). Thus its minimum occurs at \(|z|/a=L\), and equals

$$
S_{\min}
=2\pi\left[
\sqrt{.276+.164972725018\ldots}
+\sqrt{.276-.164972725018\ldots}
\right]
=6.266002854734\ldots.
\tag{28}
$$

The absolute donor-density bound (20), before the small anchor loss, has rate at most

$$
R_0+4\pi L
=6.255759902696\ldots.
\tag{29}
$$

The strict difference is

$$
\boxed{S_{\min}-(R_0+4\pi L)=.010242952037\ldots>0.}
\tag{30}
$$

Choose a sufficiently small fixed slab half-width \(\varepsilon a\), and then choose \(\eta>0\) sufficiently small. By continuity, the canonical action on the slightly enlarged causal support still exceeds the bound in (20) by a fixed positive amount. The cutoff derivatives cost only powers of \(a^{-1}\). Consequently the positive part \(\nu_+\), which is the removed mass, is uniformly exponentially smaller than the canonical density on its support. A fixed canonical floor can be retained.

The least shaped radius on this donor support is strictly above \(.1725\), since its canonical action exceeds \(6.26\), whereas \(4\pi\sqrt{.1725}=R_0\). The support also stays uniformly away from the physical spin edge. Therefore the actual known-anchor initializer has the canonical reserve there at every integer row. In particular, the restriction of the smooth donor density to integer rows respects the actual available reserve, even after a fixed floor is subtracted. The continuous-spin bound uses the same canonical density as its reference envelope.

## Scope of the construction

The continuous-spin signed response \(y=\mu-\nu\) fills a smooth envelope of the actual scalar deficit, adds any required further positive density on the donor slab, and removes only an exponentially small fraction of the canonical reserve. It cancels every actual tilted window exactly by (15). Both the compact first Bessel term and the entire Hankel term are included; no asymptotic replacement is used in the matching identity.

The construction does not solve the integer-spin matching problem. Sampling the donor at \(J\in\mathbb Z\) changes its transforms, and the reserve margin alone does not control those changes at the accuracy required by the exterior energy cap. Nor does exact cancellation of this window family itself construct a modular seed or bound its inverse energy. Those steps must still be supplied before this continuous repair can yield an integral modular spectrum with the higher gap.

The exact integer-spin moment obstruction remains consistent with this result: the present proof integrates over real spin, and its signed positive and negative donor parts occupy the same depth slab. It neither imposes integer endpoint phases nor uses the strictly separated positive and negative depth regions excluded in [angular-window-moment.md](angular-window-moment.md).
