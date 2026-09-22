# Vacuum source evaluator

This note fixes the normalization, stable evaluation, and endpoint regularization of the denominator-one ordinary vacuum source used in [physical-cost-gram.md](physical-cost-gram.md). It also records an exact finite-dimensional remainder bound and a narrow experiment specification. It contains no evaluated Gram certificate or parameter search.

## Exact normalization

For \(a\ge2\), integer \(J\), and \(E\ge|J|\), the denominator-one numerator is

\[
\boxed{q^{(1)}_{a,J}(E)=2D_a(E+J)D_a(E-J),}
\tag{1}
\]

\[
D_a(v)=\cosh(2\pi\sqrt{av})-\cosh(2\pi\sqrt{(a-2)v})
=2\sinh(A_a\sqrt v)\sinh(A_a'\sqrt v),
\]

\[
A_a=\pi(\sqrt a+\sqrt{a-2}),\qquad
\boxed{A_a'=\frac{2\pi^2}{A_a}
=\frac{2\pi}{\sqrt a+\sqrt{a-2}}.}
\tag{2}
\]

The reciprocal formula for \(A_a'\) avoids subtracting nearby square roots. It gives \(A_aA_a'=2\pi^2\) and \(A_a+A_a'=2\pi\sqrt a\) exactly.

Equation (1) is the explicit numerator formula in [round 13, equation (2.1)](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/analysis.md), and its hyperbolic-product version appears in [round 11, §6](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md). The four vacuum seeds \((-a,0),(1-a,1),(1-a,-1),(2-a,0)\) have signs \(+,-,-,+\). Their denominator-one chiral products factor into the two differences in (1); the common kernel coefficient is two. The mixed terms are the two separate null subtractions, not an extra degeneracy.

This q is a numerator with respect to the reference measure:

\[
d\mu^{(1)}_{a,J}(E)=q^{(1)}_{a,J}(E)\,d\omega_J(E),
\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}\quad(E>|J|).
\tag{3}
\]

Formula (3) includes \(J=0\), where \(d\omega_0=dE/E\). Thus the ordinary density with respect to dE is \(q^{(1)}_{a,J}/\sqrt{E^2-J^2}\). There is no additional Jacobian or factor of two in an individual signed-spin row. Since \(q^{(1)}_{a,J}=q^{(1)}_{a,-J}\), grouping the two rows contributes a separate factor of two for \(J>0\) only.

For deletion, \(\nu_a^{(1)}=-\mathbf1_{0<E\le b}\mu_a^{(1)}\). The positive target functional used in the Gram note is therefore

\[
\mathcal L_a^{(1)}(f)=-\langle f,\nu_a^{(1)}\rangle
=\sum_{|J|\le b}\int_{|J|}^b f(E)q^{(1)}_{a,J}(E)\,d\omega_J(E).
\tag{4}
\]

The argument f in this note is a function of E; replace it by \(f(1-4E/a)\) when using the Gram note's x-coordinate convention. This distinction avoids evaluating a physical window at the wrong variable.

## Positive endpoint formula

Define \(\operatorname{sinhc}z=\sinh z/z\), with \(\operatorname{sinhc}0=1\), and

\[
C_a(v)=\operatorname{sinhc}(A_a\sqrt v)
\operatorname{sinhc}(A_a'\sqrt v).
\]

Each factor is an entire function of v, expressed by its positive series on \(v\ge0\). Equations (1)–(2) give

\[
D_a(v)=4\pi^2vC_a(v),
\]

\[
\boxed{q^{(1)}_{a,J}(E)
=32\pi^4(E^2-J^2)C_a(E+J)C_a(E-J),}
\tag{5}
\]

\[
\boxed{\frac{d\mu^{(1)}_{a,J}}{dE}
=32\pi^4\sqrt{E^2-J^2}\,C_a(E+J)C_a(E-J).}
\tag{6}
\]

This proves continuous zero boundary values for the ordinary density. It avoids the spurious \(0/0\) obtained by separately evaluating (1) and dividing by the reference denominator at an endpoint.

At fixed a,

\[
D_a(v)=4\pi^2v+\frac83\pi^4(a-1)v^2+O(v^3).
\tag{7}
\]

Consequently the scalar row has

\[
q^{(1)}_{a,0}(E)=32\pi^4E^2
\left[1+\frac43\pi^2(a-1)E+O(E^2)\right],
\qquad
\frac{d\mu^{(1)}_{a,0}}{dE}=32\pi^4E+O(E^2).
\tag{8}
\]

For \(j=|J|>0\), \(\delta=E-j\downarrow0\),

\[
q^{(1)}_{a,J}(E)=8\pi^2D_a(2j)\delta+O(\delta^2),
\]

\[
\frac{d\mu^{(1)}_{a,J}}{dE}
=\frac{8\pi^2D_a(2j)}{\sqrt{2j}}\sqrt\delta
+O(\delta^{3/2}).
\tag{9}
\]

These endpoint statements concern denominator one. Higher denominators and continued terms do not inherit its extra spin-edge zero, and no scalar threshold atom is represented by (5).

For validated local evaluation, use

\[
\operatorname{sinhc}(\alpha\sqrt v)
=\sum_{k\ge0}\frac{(\alpha^2v)^k}{(2k+1)!}.
\tag{10}
\]

The ratio of successive terms is \(\alpha^2v/[(2k+2)(2k+3)]\), decreasing in k. Once an upper bound for that ratio is below one, the omitted tail is bounded by the first omitted term divided by one minus that ratio bound. This gives direct positive enclosures near v = 0, without cancellation or an undefined square-root derivative.

## Regularized spin integral

For \(j>0\), put

\[
E_j(t)=\sqrt{j^2+t^2},\qquad
0\le t\le\sqrt{b^2-j^2}.
\]

Then \(d\omega_j=dt/E_j(t)\). Evaluate the small chiral coordinate by

\[
E_j(t)-j=\frac{t^2}{E_j(t)+j},
\tag{11}
\]

which avoids subtracting nearly equal numbers. Equation (4) becomes the finite sum

\[
\begin{aligned}
\mathcal L_a^{(1)}(f)
={}&32\pi^4\int_0^b f(E)\,E\,C_a(E)^2\,dE\\
&+64\pi^4\sum_{\substack{j\in\mathbb Z\\1\le j<b}}
\int_0^{\sqrt{b^2-j^2}}
f(E_j(t))\frac{t^2}{E_j(t)}
C_a(E_j(t)+j)
C_a\!\left(\frac{t^2}{E_j(t)+j}\right)\,dt.
\end{aligned}
\tag{12}
\]

The factor 64 in the second line includes the separate \(+j,-j\) multiplicity. If b is an integer, the row \(j=b\) has zero integration length and no denominator-one atom; it may be omitted. Every integrand in (12) extends regularly to its lower endpoint. The nonzero-spin density in t has expansion

\[
\frac{q^{(1)}_{a,j}(E_j(t))}{E_j(t)}
=\frac{32\pi^4}{j}C_a(2j)t^2+O(t^4).
\tag{13}
\]

For thermal windows, \(f(0)=0\), so the scalar integrand has an additional zero. There is no need to numerically integrate a singular reference weight. Summing all allowed spin rows remains necessary; retaining only \(J=0\), or replacing the source by its endpoint, changes the finite functional.

## Large-argument scaling

Write \(m(z)=-\operatorname{expm1}(-z)=1-e^{-z}\) for \(z\ge0\). The stable positive exponential form is

\[
D_a(v)=\frac12e^{2\pi\sqrt{av}}\,
m(2A_a\sqrt v)\,m(2A_a'\sqrt v).
\tag{14}
\]

Use the entire expression (5) at an endpoint; use (14) away from it to avoid overflow in unscaled hyperbolic functions and cancellation between coshes. On the source band \(E\le b\), set \(L_{\rm vac}=4\pi\sqrt{ab}\). Then

\[
\boxed{e^{-L_{\rm vac}}q^{(1)}_{a,J}(E)
=\frac12e^{2\pi\sqrt a\,\mathcal S(E,J)-L_{\rm vac}}
\prod_{\sigma=\pm1}
m(2A_a\sqrt{E+\sigma J})m(2A_a'\sqrt{E+\sigma J}).}
\tag{15}
\]

The exponent is nonpositive and every product factor lies in \([0,1]\). For the pilot \(a=200,b=20\), \(L_{\rm vac}=80\pi\sqrt{10}\), already larger than an ordinary double-precision exponential range. A fixed scaling should therefore be applied before quadrature; arbitrary precision alone does not cure subtraction of nearby coshes.

For a signed thermal combination, combine its scaling with (15) before recovering a large exponential. Do not replace a signed source integral by the integral of its absolute value. For a validated witness, integrating the combined function directly avoids cancellation between separately enclosed, much larger source components.

## Dyadic basis normalization

Use the Gram note's coordinate \(x=1-4E/a\), shell \(I=[4/25,1/5]\), and

\[
f_i(x)=v_{32+i,a/4}(a(1-x)/4),\qquad
k_i(x)=\frac{H_{a,0}(a(1-x)/4)}{1-x}f_i(x).
\]

Here \(\lambda=\pi a\), \(Q_m(x)=x^{-m/2}I_m(\lambda\sqrt x)\), and \(d_m=I_m(\lambda)-I_{m+1}(\lambda)>0\) are the exact physical-window quantities. The vacuum factor \(D_a\) in (1) is a different function.

The scalar reserve retains its full normalization:

\[
H_{a,0}(E)=\frac{\epsilon_0e^{4\pi\sqrt{aE}}}{(a+E+1)^{10}},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]

At \(x_*=1/5\), define the exact positive scale

\[
\mathcal A_i=
\frac{H_{a,0}(a/5)}{1-x_*}\,
\frac{Q_{n+2}(x_*)}{d_{n+1}},
\qquad n=32+i.
\tag{16}
\]

The proved physical window bound in [physical-window-moment.md](../output/physical-window-moment.md) gives

\[
\mathcal A_i/5\le k_i(x_*)<\mathcal A_i
\]

for \(a\ge200\), \(32\le n\le32+(23/100)a\). Choose an exact power of two \(s_i\) whose certified inequalities satisfy \(s_i\le\mathcal A_i<2s_i\). Then

\[
\widetilde f_i=f_i/s_i,\qquad
\frac15\le\widetilde k_i(x_*)<2.
\tag{17}
\]

The basis amplitudes are now comparable at a fixed shell point. This does not remove linear dependence at finite precision; it removes avoidable scale disparity. Track

\[
\widetilde b_i=b_i/s_i,\qquad
\widetilde G_{ij}=G_{ij}/(s_is_j).
\]

A rational vector z in the scaled basis represents the exact original coefficients \(c_i=z_i/s_i\), still rational. Normalize a candidate z homogeneously, round it to explicit dyadic rationals, and certify that resulting fixed vector. A floating-point floor of a logarithm is not a certificate for the scale inequalities. If the interval for \(\mathcal A_i\) straddles a power of two, refine it or use a slightly wider certified scale bracket.

## Finite remainder control

For \(a\ge100\), \(b\ge2\), the inherited [vacuum bounds](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md) imply

\[
|q^{\rm vac}_{a,J}(E)-q^{(1)}_{a,J}(E)|
\le512aE\,e^{2\pi\sqrt{aE}}.
\tag{18}
\]

For nonzero spin, \(E\ge|J|\ge1\) is within the stated remainder bound. For scalar output, the normal-series bound holds for all \(E>0\), and its continued central contribution vanishes. Thus (18) retains its E factor at zero.

This is an absolute remainder estimate, not a pointwise relative approximation: near the scalar origin, its \(O(E)\) numerator bound can exceed the \(O(E^2)\) denominator-one term. The transfer must therefore be checked for the actual functional or coefficient vector.

The cumulative all-spin estimate consequently gives the total variation bound

\[
\boxed{T=1536ab^2e^{2\pi\sqrt{ab}}.}
\tag{19}
\]

An explicit source-range window envelope is

\[
\boxed{K_i=\frac{I_n(\lambda)}{d_n}
+\frac{I_{n+1}(\lambda)}{d_{n+1}},
\qquad n=32+i.}
\tag{20}
\]

Indeed \(P_n(x)=x^{n/2}I_n(\lambda\sqrt x)\) satisfies \(0\le P_n(x)\le I_n(\lambda)\), and \(0\le Q_{n+1}(x)\le I_{n+1}(\lambda)<I_n(\lambda)\) for \(0\le x\le1\). Thus \(|P_n-Q_{n+1}|\le I_n(\lambda)\), and the component error satisfies \(|b_i-b_i^{(1)}|\le TK_i\).

For an exactly specified nonzero rational witness c, this gives the direct certificate

\[
W_{N,a}\ge
\frac{\bigl(|c^{\mathsf T}b^{(1)}|-T\sum_i|c_i|K_i\bigr)_+}
{\sqrt{\ell\,c^{\mathsf T}Gc}},
\qquad \ell=1/25.
\tag{21}
\]

No inverse is needed in (21). Evaluate the denominator as the single positive integral of \(k_c^2\), as prescribed in the Gram note.

If an inverse is validated, define

\[
\Delta_B=T\sum_iK_i\sqrt{(G^{-1})_{ii}},\qquad
B^{(1)}=\sqrt{(b^{(1)})^{\mathsf T}G^{-1}b^{(1)}}.
\]

The triangle inequality for \(\|G^{-1/2}(b-b^{(1)})\|_2\) proves an error bound in the quadratic dual norm. The correct transfer to the \(L^1\) dual is

\[
\boxed{\frac{(B^{(1)}-\Delta_B)_+}{\sqrt\ell}
\le W_{N,a}\le
2\sqrt{M_{N,a}}\,(B^{(1)}+\Delta_B),}
\tag{22}
\]

with \(M_{N,a}\) defined in the Gram note. In particular, \(\Delta_B\) must not be subtracted as though it were already an \(L^1\)-dual error. Under (17), replace \(K_i\) by \(K_i/s_i\); the quadratic error bound is exactly invariant under the basis scaling.

A sharper component enclosure is available if needed by integrating the positive bound

\[
R_i=512a\sum_{|J|\le b}\int_{|J|}^b
E\,|v_{n,a/4}(E)|e^{2\pi\sqrt{aE}}\,d\omega_J(E)
\le TK_i.
\tag{23}
\]

In the regularized nonzero-spin coordinate, \(E\,d\omega_J=dt\), so this bound also has no singular weight. Replace \(TK_i\) by \(R_i\) in (21)–(22) when validated enclosures are available. These bounds concern the continuous vacuum only; any theta atoms or marker must be included separately by their exact moments.

## Narrow experiment

The current first pilot is the single pair \(a=200,N=4\), with five exact orders \(32,\ldots,36\). It has \(b=20\), \(B=40\), \(C=50\), and scalar shell \(40\le E\le42\). The source consists of the scalar integral and the 19 paired positive-spin integrals \(j=1,\ldots,19\) in (12). The \(j=\pm20\) intervals have zero length.

If that pilot's validated quadrature and precision requirements are manageable, the single next comparison is \(a=200,N=12=\lfloor a/16\rfloor\), with 13 orders \(32,\ldots,44\) and the same source and shell. Both pairs lie safely within the positivity domain used by (16)–(17). The dynamic finite-dimensional remainder bound (21) or (22) should be checked for the actual witness or Gram enclosure; an asymptotic source-replacement estimate with large fixed prefactors need not be useful at these finite scales.

No result of either Gram computation is asserted here. The source formulas and error bounds specify what is to be integrated and certified.

## Exponent comparison

The denominator-one source alone has maximum phase \(4\pi\sqrt\kappa\) on \(E\le\kappa a\), attained at the scalar endpoint on the exponential scale. For a compact window with \(n/a\to\theta>0\), the proved phase from [growing-compact-window.md](../output/growing-compact-window.md) is

\[
\psi_\theta(z)=\sqrt{\theta^2+z^2}
-\theta\operatorname{arsinh}(\theta/z),
\]

\[
h_\theta(x)=-\frac{\theta}{2}\log x
+\psi_\theta(\pi\sqrt x)-\psi_\theta(\pi).
\]

Its denominator-one source moment has phase

\[
S(\theta)=\frac{4\pi}{\sqrt{10}}+h_\theta(3/5),
\tag{24}
\]

and a single weighted shell basis function has maximum phase

\[
T(\theta)=\max_{1/5\le y\le21/100}
\left[4\pi\sqrt y+h_\theta(1-4y)\right].
\tag{25}
\]

The maximizer on this shell is obtained by clipping the following value to the interval endpoints:

\[
y_\theta=\frac{\left(\theta/\pi+\sqrt{(\theta/\pi)^2+5}\right)^2}{25};
\]

When this value lies inside the shell it is the stationary point; otherwise the derivative has one sign on the shell. As \(\theta\downarrow0\), \(T(\theta)-S(\theta)\) tends to the familiar \(w_{\max}=0.617512219\ldots\). The fixed factors \(\epsilon_0\) and \((a+E+1)^{-10}\) remain essential at finite a even though they do not change this limiting phase.

Use these expressions only to choose scales and precision. At \(a=200\), the offset 32 is substantial: the pilot orders \(32,\ldots,36\) correspond to \(n/a=0.16,\ldots,0.18\), not to \(N/a=0.02\). Exact Bessel functions remain required. Individual source-versus-shell exponents do not bound the norm of a cancelling combination; small Gram eigenvalues can dominate \(b^{\mathsf T}G^{-1}b\).

## Audit

An independent normalization audit checked the coefficient two against the original four-quadrant kernel Jacobian and the four vacuum seeds, verified the numerator convention and signed-spin sum, and reproduced (7)–(9). The same audit checked the finite remainder constant, the improved envelope (20), every Gram-to-\(L^1\) propagation factor, and the dyadic basis transformation. No source point or spin row was discarded in these derivations.
