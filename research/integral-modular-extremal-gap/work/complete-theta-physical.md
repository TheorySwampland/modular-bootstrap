# Physical exclusion from the complete theta equilibrium

Date: 2026-10-22. Status: one fixed directed instance passes the full physical exclusion interface. Retaining the accepted HMR positive-kernel and fixed-charge swapping premises used by the preceding construction,
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(897187/10^6)<0.11631457.}
\tag{1}
\]
The exact coefficient enclosed by the [new producer](complete-theta-physical-scalar.py) and its [executed record](complete-theta-physical-scalar.json) is
\[
\mu(897187/10^6)
=0.1163145691808935121308413912936868101019\ldots.
\tag{2}
\]
This improves the preceding bound \(0.11631552\). The change is the complete odd theta background, together with a physical inward displacement and positive central cut. No parameter scan, angular grid, shape quadrature, or execution of an older producer was used. The new producer was executed once, with all parameters fixed beforehand.

## Fixed measure

Set
\[
v=\frac{897187}{10^6},\qquad
m=\frac{7789}{25000},\qquad
\rho=1-10^{-8},\qquad \varepsilon=10^{-24}.
\tag{3}
\]
The exact scalar map is
\[
y=\frac{K(1-v)}{K(v)},\quad t=e^{-2\pi/y},\quad p=\rho t,
\quad a=\sqrt p,\quad A=\frac a{(1+a)^2},
\]
\[
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},\qquad
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},
\qquad \mu(v)=\frac{1+y^2}{12}.
\tag{4}
\]
Elliptic integrals use the parameter convention.

Solve the [complete contact equation](complete-theta-contact.md) at the actual root radius \(p\):
\[
(I+\mathcal T_{p,m})f=\mathcal E_m\mathcal B_a,
\qquad
\mathcal B_a(\phi)=\sum_{j\ {\rm odd}}
\log\frac{1+a^j}{|1+a^je^{ij\phi/2}|}.
\tag{5}
\]
Every odd factor has its actual angle \(j\phi/2\). The unit positive-half measure has line density
\[
\eta_f(x)=\frac{\sqrt{m-x^2}}\pi f(x^2),
\qquad 0\le x\le\sqrt m,
\]
and mass \(n\). Push it to \(w=pe^{i\theta}\), \(x=\sin(\theta/2)\), and then to the nonreal shape \(j(w)\). Delete the fixed interval \(0\le\theta<\varepsilon\).

The contact theorem gives strict positivity and
\(\|f/A-f_C\|_{1/2}<3/40\). The [displacement theorem](complete-theta-displacement.md) proves that its circular density decreases away from zero and that solving at \(p\) introduces no primary displacement penalty. The complete [whole-radius comparison](complete-theta-radius.md) applies at this new parameter without changing its proof.

The scalar enclosure strengthens the normalized density bound to
\[
D_{\rm uncut}<1.089214098660,
\qquad
D_{\rm retained}<1.089214098660<\frac65.
\tag{6}
\]
The second bound includes division by the retained mass fraction. Thus the removed fraction is at most
\(\delta=(6/5)10^{-24}\), and the same \(6/5\) bound is available for the retained chord estimate.

## Infinite-dimensional enclosure

The finite calculation encloses the infinite solution of (5). It does not replace that equation by a finite model. The Banach radius is \(U=1/2\); use \(V=3/4\) for its Taylor tail.

The producer generates the exact first seven modular coefficients by integer series division of \(E_4^3\) by \(\Delta/q\). It then generates all coefficients \(b_{kl}\) of \(-\log F(q,w)\) with \(k+l\le8\). Every omitted coefficient is bounded by the same complete positive-series majorant used in the earlier proof,
\[
c_n\le100\,100^{n+1}.
\tag{7}
\]
The resulting operator and operator-tail norm bounds are
\[
\alpha<0.000975652<\frac1{850},\qquad
\beta<7.398392\times10^{-12}.
\tag{8}
\]
Their exact rational values are retained in the record.

The new background calculation retains the odd indices \(1,3,5,7,9\) and their line Taylor coefficients through degree 80. Write
\[
\cos(j\arcsin\sqrt u)=\sqrt{1-u}\,P_j(u),
\]
\[
P_1=1,\quad P_3=1-4u,\quad
P_j=2(1-2u)P_{j-2}-P_{j-4}.
\tag{9}
\]
If \(C_j=1-\sqrt{1-u}P_j=\sum c_{j,n}u^n\), the coefficients of
\(B_j=-\tfrac12\log(1-2A_jC_j)\), \(A_j=a^j/(1+a^j)^2\), satisfy the exact recurrence
\[
d_{j,n}=A_jc_{j,n}
+\frac{2A_j}{n}\sum_{i=1}^{n-1}(n-i)c_{j,i}d_{j,n-i}.
\tag{10}
\]
These coefficients may have either sign. The tail estimate uses absolute coefficient norms.

For the retained factors let \(M_V\) be the sum of their \(V\)-norm upper bounds. The first factor has positive Taylor coefficients and is evaluated at \(V\). For every other retained odd factor, use
\[
\|C_j\|_V\le\frac52(9/4)^j,
\qquad
\|B_j\|_V\le
\frac{A_j(5/2)(9/4)^j}{1-2A_j(5/2)(9/4)^j}.
\]
The line Taylor tail after applying \(\mathcal E_m\) is at most
\[
E_u=\frac{2\cdot81}{U(1-m/U)}(U/V)^{81}M_V
<1.577254\times10^{-14}.
\tag{11}
\]
For all omitted odd indices \(j\ge11\), put \(z=9a/4\). The full geometric tail is
\[
E_{\rm odd}
\le\frac{20}{1-m/U}
\frac{z^{11}}{(1-z^2)(1-5z^{11})}
<5.529074\times10^{-19}.
\tag{12}
\]
Both bounds follow from the absolute-norm estimates in the contact theorem; no positivity of a higher odd factor's Taylor coefficients is assumed.

Let \(f_{\mathcal B,80,9}\) denote this finite background, and let \(\mathcal T_0\) retain \(k+l\le8\). The computed polynomial is
\[
f_{\rm app}=\sum_{j=0}^{8}(-\mathcal T_0)^j f_{\mathcal B,80,9}.
\]
The complete background has norm at most \(W=(121/30)A\). Resolvent comparison gives
\[
\boxed{
\|f-f_{\rm app}\|_{1/2}
\le E_f:=\frac{E_u+E_{\rm odd}+W\alpha^9+W\beta/(1-\alpha)}{1-\alpha}
<2.157871\times10^{-13}.
}
\tag{13}
\]
The proof separates the background approximation, the finite Neumann sum, and the omitted operator coefficients. Every infinite tail is included.

## Exact stationary strength

The [uniform Poisson recurrence](complete-theta-displacement.md) evaluates the positive-half stationary integral of \(f_{\rm app}\) exactly. Its density error is at most \(\sqrt m E_f/2\), uniformly in \(\rho\); it is not multiplied by \((1-\rho)^{-1}\). The root-map contribution is the full signed average
\[
\mathcal H_{t,p}(f)
=2\sum_{k,l\ge1}k b_{kl}t^kp^lM_l(f).
\tag{14}
\]
Its finite coefficient calculation and complete positive tail give an error below \(3.158134\times10^{-17}\).

Let \(D_{\rm exact}\) be the exact retained unit stationary reward. The cut removes at most \(P_{\max}\delta n\), with \(P_{\max}=199999999\). The record proves
\[
\begin{aligned}
n_-&>0.0005984015530010577,\\
n_+&<0.0005984015530346731,\\
D_{\rm exact}&>D_*>0.0009471587283464209.
\end{aligned}
\tag{15}
\]
Choose the exact physical strength
\[
Q=\frac{\kappa b}{D_{\rm exact}},\qquad
Q\le\overline Q<2.058671142503,
\qquad
N\le N_0=Qn\le\overline N<0.001231912008861.
\tag{16}
\]
This imposes vacuum stationarity at the prescribed \(v\). The central Poisson reward is integrated at the fixed \(\rho<1\) before any finite approximation or large-charge limit.

## Primary and vacuum sign

The displaced full equilibrium and the positive cut give the sufficient complete primary budget
\[
\mathcal P=
\overline Q[1-48n_-+52\delta n_+]
<1.999539366081<2.
\tag{17}
\]
This controls every \(0<r\le1/128\), both folded and reflected angles, and the cusp in its divided-angular normalization. The higher-odd and analytic root-map terms are included in the complete phase. The record also directly checks the field-convexity ratio \(<0.001924961\), the exterior-radius feedback ratio \(<0.000806678\), and the decreasing-density margin \(>0.34206833\).

For the vacuum field, use
\[
\Lambda(a)=\sum_{j\ {\rm odd}}\frac{j^2a^j}{(1-a^j)^2}
\le\frac a{(1-a)^2}\frac{1+6a^2+a^4}{(1-a^2)^3}
<0.006876001590.
\tag{18}
\]
The [complete vacuum theorem](complete-theta-vacuum.md) retains the whole odd product, including its favorable total seam jump, as well as the discriminant, analytic root map, signed equilibrium feedback, and central cut. Evaluating its six terms with the new strength and mass bounds gives
\[
G_{\rm vacuum}<1.660083547983<2.
\tag{19}
\]
The certified point lies inside the uniform parameter box of that theorem. The estimate first holds at the exact vacuum root. Since the cut is fixed and the shape support has positive width, its strict margin extends to a sufficiently narrow closed vacuum neighborhood preserving \(p<t_y\).

The retained support satisfies
\[
\operatorname{Re}\mathcal A>8932.1252,
\quad |\mathcal A|<22506.242<22800,
\quad |\operatorname{Im}\mathcal A|>2.17415\times10^{-20}.
\tag{20}
\]
The distance from the real vacuum root exceeds \(0.0002174151\). The normalized chord average is greater than \(-1.884955602>-2\), using the retained density bound in (6). The sharper support rectangle gives the endpoint envelope \(H_{\mathcal A}<32\), so the complete real-phase argument yields
\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
>0.01792710397079
\qquad(0\le z\le v).
\tag{21}
\]
The scalar negative-primary and mixing conditions are
\[
\mu(v)-\left(\frac18+3\overline N\right)
\left(1-\frac{4vK(1-v)^2}{\pi^2}\right)
>0.10947455128514,
\]
\[
\frac{v(1-v)}{4[v(1-v)+2]}
<0.011021965<\frac1{85}.
\tag{22}
\]
These use the accepted [real-phase replacement theorem](real-phase-relaxation.md). No whole-real-interval polynomial-sign condition is substituted for them.

## Finite physical transfer

The exact density, displacement, cut, and strength are fixed first. All primary, vacuum, real-phase, and mixing inequalities above have strict margins, and the support is a compact set of shapes with strictly positive width. The [positive measure approximation interface](upper-measure.md), applied to the complete direct phase as in [theta-background-field.md](theta-background-field.md), gives finite positive rational atomic measures preserving fixed fractions of these margins. It need not preserve the equilibrium equation or its harmonic cancellations term by term. The logarithmic kernel is jointly upper semicontinuous, with value \(-\infty\) at a complex zero, which is the relevant approximation direction.

After choosing such a finite family, a small independent relative strength box remains available. Its simple vacuum saddle persists nearby. Three sufficiently close strength scales and integer ceiling powers then implement the accepted endpoint construction: the cycle gain has leading term \(12N\eta\log2>0\), so the bounded ceiling errors are harmless at sufficiently large charge. All scale choices precede the large-charge limit.

The new record verifies \(\sqrt t<1/128\). The low-primary saddle and endpoint-layer contours stay inside the angular domain covered by (17), after taking the finite approximation and strength box sufficiently small. The unbounded high-primary region uses the exact complementary real-channel expression, with two nonnegative coefficients summing to two, as in the [preceding physical transfer](half-angle-compensation.md#primary-half-line). It does not invoke an angular estimate beyond \(1/128\). Thus the construction controls the entire primary half-line.

The complete vacuum remains \(F_0-2F_1+F_2\), including its eta dressing and \((1-q)^2\) null factor. Its positive saddle, full angular estimate (19), entire negative-vacuum gap (21), and the nonnegative first real contribution give the required vacuum sign. The accepted fixed-charge swapping theorem applies to this fixed finite two-channel HMR family.

For every positive target excess, the finite approximation can be chosen so that its reflected threshold is below \(\mu(v)\) plus that excess. Taking the excess to zero proves (1). This is an asymptotic bound; it does not assert that a finite atomic family attains the exact limiting coefficient. Integrality is unnecessary for the upper bound.

## Directed record

| Interface | Certified bound |
| --- | --- |
| Reflected coefficient | \(<0.116314569180894<0.11631457\) |
| Complete primary budget | \(<1.999539366081\) |
| Complete vacuum raw angular cost | \(<1.660083547983\) |
| Entire negative-vacuum gap | \(>0.01792710397079\) |
| Scalar negative-primary margin | \(>0.10947455128514\) |
| Mixing parameter | \(<0.011021965<1/85\) |
| Infinite density error | \(<2.157871\times10^{-13}\) |

The self-contained producer uses 256-bit Arb arithmetic and exact rational infinite-series majorants. Its sole execution has status `PASS`, with all 15 recorded conditions true, and took approximately \(0.0586\) seconds internally. Its source SHA-256 is `7cbeb1e27bffb0aec4cdb0bacdcede8204081fd6e0ad32ba148f65ec74d2079f`.

The new construction is physically admissible under the retained HMR premises. It does not establish sharpness of the spectral constant, optimality among all multipliers, or equality between the physical optimum and a calibrated boundary model. The [mass calibration](full-modular-calibration.md) supplies a separate variational description; exact calibration was not required to certify this fixed feasible instance.
