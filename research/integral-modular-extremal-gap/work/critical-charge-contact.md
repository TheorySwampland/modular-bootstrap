# Contact at the critical canonical charge

The attained zero-budget alternative in [the target envelope](charge-envelope-capacity.md) obeys two additional constraints. Its charge curve has a one-sided derivative in \(\mathbb R\cup\{+\infty\}\), and an infinite first critical tail moment forces negative budgets immediately below the target charge. Also, the limiting test cannot vanish on all three physical spin rows \(J=0,\pm1\): the smaller boosted actual input gives a quantitative observation on those rows.

Neither constraint excludes the remaining alternative. In particular, the exact four-atom vacuum admits double contact with a nonnegative charge curve to the left. An explicit finite physical test below demonstrates this at a large gap, without claiming compatibility with the actual input gap.

The [entry](../ENTRY.md) was reread in full. The accepted setup, analytic decay, smaller-boost witness, and common-prefix family are those of [the target envelope](charge-envelope-capacity.md). The `physical_cell` helper supplied the charge-curve decomposition, critical moment criterion, and finite double-contact example. The individual subcritical polar continuation and the three-row consequence are derived here. No independent review was performed.

## The attained alternative

Retain the notation
\[
a<A<B,\qquad
\Gamma_A=2\pi\sqrt A,\qquad
S(E,J)=\sqrt{E+J}+\sqrt{E-J},
\]
\[
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},
\qquad
\omega_A=|\xi_A|+\sigma.
\tag{1}
\]
The signed canonical representative \(\xi_A\) has a compact negative part, a positive tail, and the controlled thin-edge replacement of the preceding note. The finite filler \(\sigma\) gives full support on \(\Omega_g\).

Consider the attained case of the failed-capacity sequence:
\[
\|f_n-F\|_A\longrightarrow0,\qquad
\|f\|_A=\int|f|\,d\omega_A,
\]
\[
F\ge0,\qquad
\int F\,d\xi_A^-=1,\qquad
\int F\,d\xi_A^+=1,\qquad
b_A(F)=0.
\tag{2}
\]
The functions \(f_n\) are finite real angular crossing tests. The limit is row-analytic and satisfies, for every fixed \(k\) and \(\gamma<\Gamma_A\),
\[
|\partial_E^kF(E,J)|
\le C_{k,\gamma}(1+E)^{p_k}e^{-\gamma S(E,J)}
\tag{3}
\]
above a finite cutoff. The corresponding compact bounds hold below it.

Let \(\nu\) be the original positive discrete canonical input at \(a\), and choose the accepted even density \(w_0\), positive on an interval, with support in
\[
|t|\le t_0<\frac12\log(A/a).
\tag{4}
\]
The support is also chosen inside the original smoothing interval. The preceding note proves
\[
b_{w_0}(F)=\int F\,d\mathcal L_{w_0}\nu>0.
\tag{5}
\]
All constants in this note are for fixed input and parameters. There is no assertion of uniformity as \(a\to\infty\).

## An exact charge decomposition

Put
\[
u=\sqrt{E+J},\qquad v=\sqrt{E-J},
\]
\[
W_s(z)=\cosh(2\pi\sqrt s\,z)
       -\cosh(2\pi\sqrt{s-2}\,z),
\qquad
p_s(E,J)=2W_s(u)W_s(v).
\tag{6}
\]
Here the expressions involving square roots of \(s\) are defined by their entire power series. The density \(p_s\,d\omega\) is the exact denominator-one contribution of the full canonical four-atom vacuum, including both null terms.

The accepted edge comparison gives
\[
p_A\,d\omega\le C\omega_A.
\tag{7}
\]
For completeness, in the replaced strip \(E-j\le h_j\), the leading numerator is at most \(Ch_j e^{\Gamma_A\sqrt{2j}}\), which is bounded by the retained positive edge numerator. Outside that strip the eventual canonical leading density controls it. The finite band is covered by \(\sigma\). Thus
\[
P(A):=\int_{\Omega_g}Fp_A\,d\omega<\infty.
\tag{8}
\]

For \(s\ge2\), every \(s\)-derivative of \(W_s(z)\) is nonnegative for \(z\ge0\). Indeed,
\[
W_s(z)=
\sum_{n\ge1}\frac{(2\pi z)^{2n}}{(2n)!}
\bigl(s^n-(s-2)^n\bigr),
\tag{9}
\]
and, on writing \(t=s-2\ge0\), every polynomial
\((t+2)^n-t^n\) has nonnegative coefficients. Leibniz's rule therefore gives
\[
\partial_s^kp_s(E,J)\ge0
\qquad(k\ge0,\ s\ge2).
\tag{10}
\]
For \(s<A\), (3) justifies integration and differentiation. In particular,
\[
P(s)=\int_{\Omega_g}Fp_s\,d\omega
\]
has nonnegative derivatives of every order.

Use exactly the common-prefix family
\[
\xi_s=\xi_A+(R_s-R_A)
+\operatorname{Repair}_C[(R_A-R_s)_{\le C}]
\tag{11}
\]
from the preceding note. Its complete repair includes the direct prefix and the threshold convention. Write
\[
R_s|_{\Omega_g}=p_s\,d\omega+R_s^{\mathrm{rem}},
\qquad
D_A=(\xi_A-R_A)|_{\Omega_g}.
\]
Then the extended lower-charge budget has the exact decomposition
\[
\boxed{b_s^{\mathrm{ext}}(F)=P(s)+H(s),}
\tag{12}
\]
where
\[
H(s)=
\int F\,dD_A
+\int F\,dR_s^{\mathrm{rem}}
+\int F\,d\operatorname{Repair}_C[(R_A-R_s)_{\le C}].
\tag{13}
\]
The scalar threshold coefficient of a canonical vacuum is independent of \(s\), so it cancels in the difference in (11). No polar term or finite-band term has been discarded in (13).

The function \(H\) is holomorphic through \(s=A\). Here is a direct tail justification. On a closed disk \(|s-A|\le r<A\), enlarge the disk slightly while keeping its radius below \(A\), and put \(M=A+r'\) for the enlarged radius. The denominator-\(m\ge2\) estimate in the accepted [global estimate](../input/paper/appendices/D-global-estimates.tex) extends to complex \(s\) and gives
\[
|r_s^{\mathrm{rem}}(E,J)|
\le C_M(1+E)^p
\exp(2\pi\sqrt M\,\sqrt E).
\tag{14}
\]
Choose
\[
\frac{2\pi\sqrt M}{\sqrt2}<\gamma<\Gamma_A.
\]
Because \(M<2A\), this is possible. Equations (3), (14), and \(S\ge\sqrt{2E}\) give an integrable majorant uniform in \(s\) and in the spin sum. The finite-band source in (13) is holomorphic in total variation; its complete repair has uniform polynomial tails. Finally \(D_A\) is independent of \(s\) and is absolutely integrable against \(F\), by (7), the analogous bound for \(R_A\), and the construction of \(\xi_A\).

This argument extends \(H\), not \(P\) or the complete budget, through \(A\).

## The first critical moment

For every fixed integer \(k\ge1\), there are positive constants \(c_k,C_k\) and a finite cutoff such that
\[
c_k S^k p_A
\le
\left.\partial_s^kp_s\right|_{s=A}
\le
C_k S^k p_A
\tag{15}
\]
above the cutoff, uniformly in spin and in arbitrarily thin interior edge positions. At an exact nonzero-spin edge all three terms vanish.

To see the uniformity, for large \(z\),
\[
\frac{\partial_s^kW_s(z)|_{s=A}}{W_A(z)}
=\left(\frac{\pi z}{\sqrt A}\right)^k
\bigl(1+O_k(z^{-1})\bigr).
\tag{16}
\]
On bounded \(z\), the ratio is bounded and nonnegative, and for \(k\ge1\) tends to zero as \(z\downarrow0\). At least one of \(u,v\) is large when \(E\) is large. Its \(k\)-th derivative supplies the lower bound in (15); Leibniz's rule supplies the upper bound. Also,
\(\max(u,v)\le S\le2\max(u,v)\).

Define the critical moment
\[
M_k(F)=\int_{\Omega_g}S^kFp_A\,d\omega.
\tag{17}
\]
Compact bands contribute finitely. Monotone convergence in (10) and analyticity of \(H\) give
\[
\lim_{s\uparrow A}\frac{d^k}{ds^k}b_s^{\mathrm{ext}}(F)
=H^{(k)}(A)
+\int F\left.\partial_s^kp_s\right|_{s=A}\,d\omega
\in\mathbb R\cup\{+\infty\}.
\tag{18}
\]
The limit is finite if and only if \(M_k(F)<\infty\).

For \(k=1\), this is also the extended left derivative of the continuous endpoint value:
\[
b'_{A-}(F)
=\lim_{h\downarrow0}
\frac{b_A(F)-b_{A-h}^{\mathrm{ext}}(F)}h.
\tag{19}
\]
This follows from convexity of \(P\) and smoothness of \(H\).

At the attained zero in (2), a positive or infinite value in (19) implies
\[
b_{A-h}^{\mathrm{ext}}(F)<0
\quad\text{for all sufficiently small }h>0.
\tag{20}
\]
As proved in the preceding note, each negative budget in (20) excludes every positive canonical spectrum at charge \(A-h\) supported on \(\Omega_g\). This uses compact pairing at the strictly smaller charge; it is not restricted to bounded densities relative to \(\omega_A\).

Consequently, any attained endpoint whose budget remains nonnegative immediately to the left must satisfy
\[
\boxed{M_1(F)<\infty,\qquad b'_{A-}(F)\le0.}
\tag{21}
\]
The same necessary condition follows if positive canonical spectra with the prescribed gap exist along any sequence of charges increasing to \(A\). The single actual input at \(a\) does not itself provide such a sequence.

There is no sign for \(H'(A)\). Its signed remainder and exact prefix repair prevent deduction of canonical monotonicity from (10).

## Double contact survives the derivative test

If \(b'_{A-}(F)<0\), the charge budget is positive immediately to the left and has a simple downward zero. If
\[
b'_{A-}(F)=0,\qquad M_2(F)<\infty,
\]
then
\[
b_{A-h}^{\mathrm{ext}}(F)
=\frac12b''_{A-}(F)h^2+o(h^2).
\tag{22}
\]
A positive second derivative permits a nonnegative double contact.

Even a divergent second moment can have this sign. If \(b'_{A-}(F)=0\), \(M_1(F)<\infty\), and \(M_2(F)=\infty\), then
\[
\frac{b_{A-h}^{\mathrm{ext}}(F)}{h^2}\longrightarrow+\infty.
\tag{23}
\]
Indeed, \(P''(s)\uparrow+\infty\), and
\[
P(A-h)-P(A)+hP'_{A-}
=\int_{A-h}^A(u-A+h)P''(u)\,du.
\]
After division by \(h^2\), this is bounded below by
\(\tfrac12P''(A-h)\). The corresponding contribution from \(H\) stays bounded. Thus finiteness of the second moment is not forced by nonnegative left contact.

There is also a finite-test illustration that simplicity does not follow from the four-atom charge formula alone. Let
\[
y_1=\frac14,\qquad y_2=\frac13,\qquad y_3=\frac12,
\qquad
f_i(E,J)=e^{-2\pi y_iE}-y_i^{-1}e^{-2\pi E/y_i}.
\tag{24}
\]
These are actual radial crossing tests, and their full canonical budgets are
\[
B_i(s)=b_s(f_i)
=y_i^{-1}e^{2\pi s/y_i}(1-e^{-2\pi/y_i})^2
-e^{2\pi s y_i}(1-e^{-2\pi y_i})^2.
\tag{25}
\]
For \(A\ge100\), define
\[
\lambda_i=\frac{B_i'(A)}{B_i(A)},\qquad
(d_1,d_2,d_3)
=(\lambda_2-\lambda_3,\,-\lambda_1+\lambda_3,\,
\lambda_1-\lambda_2),
\]
\[
f=\sum_{i=1}^3\frac{d_i}{B_i(A)}f_i.
\tag{26}
\]
Then, exactly,
\[
b_A(f)=0,\qquad b'_A(f)=0.
\tag{27}
\]
The quantities \(\lambda_i\) differ exponentially little from
\((8\pi,6\pi,4\pi)\), while \(B_i''(A)/B_i(A)\) differ exponentially little from their squares. Hence
\[
b''_A(f)=16\pi^3+O(e^{-cA})>0,
\qquad d_1>0.
\tag{28}
\]
More explicitly, the ratio of the cold term to the hot term in (25) is at most \(\tfrac12e^{-3\pi A}\). Logarithmic differentiation and the second derivative therefore give the stated estimates with absolute constants, far below the leading positive quantities when \(A\ge100\). The slowest physical exponential in (26) is
\[
\frac{d_1}{B_1(A)}e^{-\pi E/2},
\]
with positive coefficient. Therefore \(f(E,J)>0\) for all sufficiently large \(E\), uniformly in \(J\).

This example has a large required gap. It does not supply an attained obstruction for the actual \(\Omega_g\), does not satisfy the normalization in (2) by construction, and does not refute positive capacity for the actual input. Its narrow conclusion is that the exact vacuum dependence and eventual physical positivity do not force a simple or increasing charge zero.

## Individual polar evaluation below the target

The charge margin also allows an individual continuation that was not needed in the preceding note. It is useful here because the canonical vacuum lives on just three spin rows.

Fix an input spin \(j'\). Use the uncorrected canonical kernel \(Q\) from the accepted [completion formula](../input/paper/appendices/A-canonical-completion.tex), rather than the corrected kernel \(R\). The kernel \(Q_{J,j'}(E,z)\) is entire in the input energy \(z\); its induced threshold coefficient \(c_{j'}\) is independent of \(z\). This avoids the scalar square-root term introduced by the optional constant-continuum correction in \(R\).

For real physical \(z>C\), the exact unit-seed completion has spectrum
\[
\delta_{(z,j')}+Q_{\cdot,j'}(\cdot,z)\,d\omega
+c_{j'}\delta_{(0,0)}.
\]
Clear its positive low band with the accepted complete repair, and remove its threshold with the unit-threshold anchor \(\mathcal A_C\). The remaining exterior density is
\[
K_z\,d\omega
=Q_{\cdot,j'}(\cdot,z)\,d\omega
-\operatorname{Repair}_C[
  Q_{\cdot,j'}(\cdot,z)\,d\omega|_{0<E\le C}]_{>C}
-c_{j'}\mathcal A_C|_{>C}.
\tag{29}
\]
The direct anchor density is retained. Exact modularity gives, for every finite physical test,
\[
f(z,j')=-\sum_J\int_{E>C}f(E,J)K_{z,J}(E)\,d\omega_J(E).
\tag{30}
\]

Consider the connected domain
\[
\mathcal D_{A,j'}
=\left\{z:
\max_{\pm}|\operatorname{Im}\sqrt{z\pm j'}|<\sqrt A
\right\}.
\tag{31}
\]
The absolute imaginary part is independent of the square-root branch. Equivalently,
\[
\operatorname{Re}z>
|j'|-A+\frac{(\operatorname{Im}z)^2}{4A}.
\tag{32}
\]
For a compact subset of this domain, choose \(\kappa<\sqrt A\) bounding both imaginary square roots. The cosine-product formula gives an exterior estimate of the form
\[
|K_{z,J}(E)|
\le C(1+E)^p e^{2\pi\kappa S(E,J)}.
\tag{33}
\]
The arithmetic term is polynomial, the low-band source is holomorphic in total variation, and its repair and anchor have polynomial tails. With
\(2\pi\kappa<\gamma<\Gamma_A\), equation (3) gives a uniform integrable tail in (30).

The right side of (30) is therefore holomorphic on (31). It agrees with the entire finite test on a physical interval, so the identity theorem extends (30) throughout that domain. The same estimates show that any bounded sequence in \(\|\cdot\|_A\) converging locally on the physical cone converges locally uniformly on (31) to the continuation defined by (30). Thus the continuation is compact as an evaluation map.

For example, for \(s<A\) sufficiently close to \(A\),
\[
b_s^{\mathrm{ext}}(F)
=-F(-s,0)+F(1-s,1)+F(1-s,-1)-F(2-s,0).
\tag{34}
\]
Every point in this formula lies strictly inside its domain (31). No assertion is made that all four individual evaluations have finite limits at \(s=A\). The cancellation in their combined canonical budget is retained.

## Observation on the vacuum rows

Every point in the support of the smaller boosted vacuum in (4) also lies strictly inside its corresponding domain (31). To verify this, the magnitudes of the two imaginary chiral coordinates of the original vacuum atoms are at most \(\sqrt a\). A boost by \(|t|\le t_0\) increases each magnitude to at most \(e^{t_0}\sqrt a<\sqrt A\), and it preserves the spin \(0,\pm1\).

Compact continuation in (30), followed by integration over this compact polar orbit, therefore gives the actual identity
\[
b_{w_0}(F)=-\langle F,\mathcal L_{w_0}v_a\rangle.
\tag{35}
\]
It agrees with the positive physical sampling extension in (5).

If \(F\) vanished identically on the physical rows \(J=0,1,-1\), the identity theorem would make each of those continued rows vanish on (31). Equation (35) would then be zero, contradicting (5). Consequently,
\[
\boxed{\text{At least one of }F(\cdot,0),\
F(\cdot,1),\ F(\cdot,-1)\text{ is nonzero.}}
\tag{36}
\]

There is a quantitative finite-test version. Fix any interval
\[
I=[E_*,E_*+1],\qquad E_*>\max(g,1),
\]
and write
\[
L(f)=\int f_+\,d\xi_A^-,
\qquad
P(f)=\int f_+\,d\xi_A^+,
\qquad
\varepsilon(f)=\int f_-\,d\omega_A.
\]
There are \(c_I,\varepsilon_I>0\) such that
\[
\boxed{
\sum_{j=-1}^{1}\int_I|f(E,j)|\,dE\ge c_I
}
\tag{37}
\]
for every finite physical test satisfying
\[
L(f)=1,\qquad P(f)\le2,\qquad
\varepsilon(f)\le\varepsilon_I,
\tag{38}
\]
unless this region is empty for some sufficiently small \(\varepsilon_I\).

Otherwise, a sequence contradicting (37) would have a locally analytic subsequential limit \(F\ge0\) with \(L(F)=1\). Compactness of the smaller-boost pairing gives (5), while the vanishing trace integral makes all three rows zero on \(I\). Their analytic continuation then contradicts (35). This also proves (37) for any fixed interval as above, without a claim that its constant is effective or asymptotically uniform.

The observation is on all three vacuum rows. Vanishing on the scalar row alone is not excluded, and (37) supplies no lower bound for the target budget.

## Remaining condition

The exact linear capacity modulus in the preceding note remains unproved. For its attained zero-budget alternative, the present result adds a sharp first-moment sign test and a quantitative observation on the full vacuum spin support. A surviving endpoint can still have a finite first critical moment, a nonpositive left derivative, nontrivial vacuum rows, and a positive smaller-boost budget.

Closing capacity requires an additional comparison that excludes this simultaneous behavior or bounds the finite-band deficit linearly by the negative envelope mass. Positivity of the denominator-one charge derivatives, analytic continuation strictly below \(A\), and the full four-atom formula do not by themselves supply that comparison.
