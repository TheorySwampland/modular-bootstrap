# A fixed-charge scalar physical-box diagnostic

A single experiment at \(a=16\) found no compensation-box separator in a concrete ten-dimensional space of actual scalar-row tests. Its normalized source response was \(e^{5.88960a}\); optimizing the multiplicity and the target density reduced the projected response to \(e^{5.51773a}\). An explicit piecewise density on the continuous target reproduced the latter value. Both are well below the comparison level \(e^{7.53982a}\).

These are fixed-charge numerical diagnostics, not asymptotic rates or an interval certificate. The tested space does not contain the complete dangerous spectral block. In particular, neither a full inverse bound nor a feasible complete initializer follows. The experiment identifies a small physical test space that does not reject the box, while retaining all target spin rows and accounting for the complete arithmetic source.

The [entry](../ENTRY.md) was read in full. The exact kernel is the one in the accepted paper and the [relative cosine model](relative-cosine-model.md). The optimization uses the source and amplitude convention of [spectral box initialization](box-spectral-initialization.md). The executed calculation is retained in [scalar-box-probe.py](scalar-box-probe.py); no second value of \(a\) was tested.

## Exact scalar test interface

Let a test \(F\) have only a scalar component, supported on \(0<E<B\). Then the continued arithmetic matrix \(2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2)\) vanishes identically in both \(RF\) and \(Q_B(F)\). This is an exact cancellation by the support of the test, not a truncation of that matrix. Every nonzero-spin output of \(RF\) is still retained.

The remaining arithmetic coefficients are elementary Dirichlet series:

$$
\mathcal Z_{0,0}(k+1/2)=\frac{\zeta(2k)}{\zeta(2k+1)},\qquad
\mathcal Z_{0,J}(k+1/2)=
\frac{\sigma_{-2k}(|J|)}{\zeta(2k+1)}\quad(J\ne0).
\tag{1}
$$

Thus the complete scalar kernel is

$$
R_{0,0}(E,E')=
12\sqrt{EE'}+
\sum_{k\ge1}
\frac{(-1)^k(4\pi)^{2k}}{(2k)!}
\frac{\zeta(2k)}{\zeta(2k+1)}(EE')^k.
\tag{2}
$$

The scalar rank term is present throughout the calculation. For an arbitrary physical source row, set

$$
L_\pm(E,J)=2\left(E\pm\sqrt{E^2-J^2}\right),
\qquad S_k(E,J)=L_+^k+L_-^k.
\tag{3}
$$

The exact scalar-input response column is

$$
R_{J,0}(E,t)=
12\mathbf1_{J=0}\sqrt{Et}
+\sum_{k\ge1}
\frac{(-1)^k(2\pi)^{2k}}{(2k)!}
\mathcal Z_{0,J}(k+1/2)S_k(E,J)t^k.
\tag{4}
$$

The recurrence \(S_k=4ES_{k-1}-4J^2S_{k-2}\), with \(S_0=2\), \(S_1=4E\), evaluates it without square-root cancellation at a spin edge. Formula (4) includes every arithmetic denominator through (1).

There is also an exact positivity bound on the non-scalar response. If \(f\) is scalar-supported and \(h\) is supported on the other rows, then

$$
|\langle f,Rh\rangle|
=|\langle f,P_Bh\rangle|
\le\sqrt{Q_B(f)Q_B(h)}.
\tag{5}
$$

The identity contribution is zero because the supports are disjoint. Thus a small scalar eigenvalue cannot by itself amplify a Hilbert source on the other rows. This helps explain why scalar tests can miss a collective spin obstruction; it supplies no upper bound for the complete inverse.

## Fixed space and scalar quadratic form

The numerical parameters were fixed as

$$
a=16,\quad B=5.76,\quad g=.15a=2.4,\qquad
T=[3.68,4.48]\times\{0,\pm1,\pm2\}.
\tag{6}
$$

Use the scalar reference measure \(dE/E\). A convenient orthonormal polynomial family is

$$
\phi_k(E)=\sqrt{2k+2}\,\frac EB
P_k^{(0,1)}(2E/B-1),\qquad 0\le k<L,
\tag{7}
$$

and adjoin the normalized remainder of \(\sqrt{E/B}\) after its projection onto these functions. This spans precisely
\(\{\sqrt E,E,\ldots,E^L\}\), and represents the scalar origin and rank term explicitly. Its moments are

$$
\int_0^B E^n\phi_k(E)\frac{dE}{E}
=\sqrt{2k+2}\,B^n
\frac{\Gamma(n)\Gamma(n+1)}
{\Gamma(n-k)\Gamma(n+k+2)}.
\tag{8}
$$

For integer \(n\ge1\), the right side vanishes when \(k\ge n\). The corresponding half-integer formula gives the projection of \(\sqrt E\). Inserting these moments into (2) gives the actual Galerkin quadratic form, including the rank term, as a convergent sum of rank-one matrices.

The principal calculation used \(L=96\), 160 decimal digits, and cosine degree 220. A single basis-enlargement check from \(L=48\) to \(96\), at this same \(a\), gave the following lowest values. The displayed numbers are \(\log\lambda/a\), not asymptotic limits.

| Mode | \(L=48\) | \(L=96\) |
| --- | ---: | ---: |
| 1 | \(-3.526951836195705\) | \(-3.526951836195916\) |
| 2 | \(-2.595411199115453\) | \(-2.595411199115476\) |
| 3 | \(-1.838324703221284\) | \(-1.838324703221287\) |
| 4 | \(-1.193072331667142\) | \(-1.193072331667142\) |

There were four Galerkin eigenvalues below \(e^{-a}\). The test space was built from the lowest twelve eigenvectors, divided by the square roots of their eigenvalues. It is therefore orthonormal in this scalar quadratic form before the two constraints below. These are eigenvectors of a scalar Galerkin compression, not of the full spin operator.

## Complete MWK source without an unknown continued constant

The source includes the full four vacuum terms. For \(a>2\), define

$$
A_\pm=\cosh\!\left(\frac{2\pi}{m}\sqrt{a(E\pm J)}\right),
\qquad
B_\pm=\cosh\!\left(\frac{2\pi}{m}\sqrt{(a-2)(E\pm J)}\right).
\tag{9}
$$

Its convergent positive-energy numerator, apart from the continued row constant, is the sum over all \(m\ge1\) of

$$
\frac2m\left[
c_m(J)(A_+A_-+B_+B_--2)
-S(J,1;m)(B_+A_--1)
-S(J,-1;m)(A_+B_--1)
\right],
\tag{10}
$$

where \(c_m(J)=S(J,0;m)\). For \(J=0\), there is no continued constant. On a nonzero row it is
\(-2[\mathcal Z_{J,1}(1/2)+\mathcal Z_{J,-1}(1/2)]\).

Let \(q_F=RF\). Impose the two exact linear constraints

$$
\int_J^g (q_F)_J(E)\frac{dE}{\sqrt{E^2-J^2}}=0,
\qquad J=1,2.
\tag{11}
$$

Spin symmetry handles the negative rows. These constraints remove the continued MWK constants from the source pairing for every test in the resulting space. They do not remove any of the convergent arithmetic terms in (10).

The constraint matrix is computable from the full convergent series (4). If \(U_J=\operatorname{arcosh}(g/J)\), then

$$
\int_J^g S_k(E,J)\frac{dE}{\sqrt{E^2-J^2}}
=\frac{2(2J)^k}{k}\sinh(kU_J).
\tag{12}
$$

Consequently no quadrature is needed to define (11). The two constraints had numerical singular values approximately \(.18456302\) and \(.08654390\) in the twelve-dimensional energy coordinates. Their nullspace defines the actual ten-dimensional tested space \(\mathcal W\). The exact constraints use the infinite series; degree 220 is their numerical evaluation, with the tail controlled below.

## Full source tail

Only the first twelve denominators of (10) were evaluated explicitly. The rest were bounded, not set to zero. For physical \(E\ge|J|\), put \(X(E)=4\pi\sqrt{aE}\). The elementary bounds \(|S|\le m\) and
\(|\cosh u\cosh v-1|\le (u+v)^2e^{u+v}/2\) give the complete tail bound

$$
|\rho_J^{(m>M)}(E)|
\le\frac{4X(E)^2}{M}
\exp\!\left(\frac{X(E)}{M+1}\right),
\qquad M=12.
\tag{13}
$$

This includes all four seed terms and every omitted denominator. It vanishes linearly at the scalar origin and is integrable on every used spin edge.

An explicit projected bound is also available. Let \(U\) map Euclidean energy coordinates in \(\mathcal W\) to scalar Hilbert vectors. For the retained twelve modes, before imposing (11),

$$
\|U\|\le\|U\|_{\rm HS}
\le\left(\sum_{i=1}^{12}\lambda_i^{-1}\right)^{1/2}.
\tag{14}
$$

The complete Ramanujan kernel satisfies the elementary real-axis estimate

$$
|R_{0,J}(t,E)|\le(16\pi+12)\sqrt{tE}.
\tag{15}
$$

Indeed, the cosine-minus-one contribution is bounded by
\(\sum_{m\ge1}\min\{4,X^2/m^2\}\le\int_0^\infty\min\{4,X^2/u^2\}\,du=4X\), with \(X=4\pi\sqrt{tE}\). The rank term contributes at most \(12\sqrt{tE}\).

Pairing (13) with (15) gives the uniform vector-error bound

$$
\begin{aligned}
\mathcal T_M\le{}&
\frac{64\pi^2a}{M}
e^{4\pi\sqrt{ag}/(M+1)}(16\pi+12)\sqrt{Bg}\,\|U\|_{\rm HS}\\
&\times\left[g+2\sum_{1\le J\le g}\sqrt{g^2-J^2}\right].
\end{aligned}
\tag{16}
$$

Using the calculated whitening norm gives \(a^{-1}\log\mathcal T_{12}=3.03931\) as a safe rounded value. The more detailed positive-tail integral had numerical log-size \(2.29924\). Even the coarser bound is far below the observed projected response. Neither estimate silently discards the MWK remainder.

The cosine-degree tail is much smaller. For a scalar test of Hilbert norm at most \(U_*=4\times10^{12}\), Cauchy–Schwarz bounds the omitted quadratic form by

$$
U_*^2\sum_{k>220}
\frac{2(4\pi B)^{2k}}{(2k)!(2k)},
\tag{17}
$$

and an omitted physical response column at \(E\le4.48\) by

$$
U_*\sum_{k>220}
\frac{2(4\pi\sqrt{4.48B})^{2k}}{(2k)!\sqrt{2k}}.
\tag{18}
$$

The resulting bounds are below \(10^{-134}\) and \(10^{-169}\), respectively. The computed whitening norm is below \(U_*\). These analytic truncation bounds are distinct from a formal interval treatment of the numerical eigensystem, which was not performed.

## Box optimization and a continuous density

The tested box used \(\epsilon=1\):

$$
H_J(E)=(a+E+1)^{-10}
\exp\!\left(2\pi\sqrt{a(E+J)}+2\pi\sqrt{a(E-J)}\right).
\tag{19}
$$

The polynomial prefactor was retained. This is an enlarged box relative to any prescribed \(\epsilon<1\); its optimized value must not be presented as an initializer for such a smaller finite-charge box.

In energy-orthonormal coordinates on \(\mathcal W\), minimize

$$
\left\|
-\int \mathbf q\,d\mu^{\rm MWK}_{\le g}
+M\mathbf q(g,0)
+\sum_J\int_{3.68}^{4.48}\mathbf q_J(E)w_J(E)\,d\omega_J(E)
\right\|_2,
\tag{20}
$$

subject to \(|w_J|\le H_J\) and
\(1\le M\le\exp(4\pi\sqrt{.15}\,a)\). Every row \(J=0,\pm1,\pm2\) is included. The source quadrature uses \(E=gt^2\) on the scalar row and \(E=J\cosh u\) on a nonzero row, so the physical endpoint singularities are removed.

The 64-point target quadrature fit had a projected log-size

$$
\frac1a\log\mathcal E_{\mathcal W}=5.517730301910415,
\tag{21}
$$

and its finite quadrature dual gave \(5.517730301755812\). These are values of the discretized optimization, not a continuum dual certificate.

To produce a genuine density, adjacent quadrature nodes with the same sign were merged, with switch points at their midpoints. Set \(w_{-J}=w_J\), and use the following values of \(w_J/H_J\):

| Row | Target interval partition | Values |
| --- | --- | --- |
| \(0\) | \([3.68,4.48]\) | \(-1\) |
| \(1\) | \(3.68,\ 3.73867426111866536,\ 4.15741361283279998,\ 4.48\) | \(+1,-1,+1\) |
| \(2\) | \(3.68,\ 3.71198173815791152,\ 4.11889118821678392,\ 4.21370860606557581,\ 4.48\) | \(-1,+1,-1,+1\) |

Round the fitted multiplicity to the integer

$$
M=92295724298770198245408339173482.
\tag{22}
$$

This defines a measurable density on the entire target with \(|w|\le H\), independently of any grid interpretation. Direct 48-point integration on each of its constant-sign intervals gave

$$
\boxed{\frac1a\log\mathcal E_{\mathcal W}
=5.5177303019102478.}
\tag{23}
$$

The agreement with (21) supports the quadrature diagnosis. It is not used to claim a certified continuum optimum. In particular, the arithmetic tail bound (16) and numerical quadrature error have different statuses: the former is an explicit complete-source majorant, while the latter was not enclosed by interval arithmetic.

Even the universally admissible choice \(w=0\), \(M=1\), without consuming any box reserve, had projected log-size

$$
\frac1a\log\mathcal E_{\mathcal W}=5.8895993302434912.
\tag{24}
$$

Thus this finite test space supplies no evidence against the desired cap even for a smaller \(\epsilon\). The all-spin problem can still fail in directions outside \(\mathcal W\), just as the prior controlled derivative span missed the fixed Padé obstruction.

## Scope and continuation

The experiment retains actual physical quadratic forms, all target spin rows, the scalar rank term, and the full arithmetic source through exact annihilation plus a convergent tail bound. It avoids assigning guessed values to continued Kloosterman constants. Its computational size was 97 scalar basis vectors, twelve retained modes, two exact row constraints, and ten optimized physical test coordinates.

No estimate of the full spectral Gram cost \(\mathcal K_a\) follows from these numbers. The charge was fixed at 16, the scalar compression was only a test subspace, and no asymptotic extrapolation was made. A useful next computation would need genuinely coupled spin directions, or an observation theorem controlling their target Gram matrix; increasing the number of scalar tests alone is not supported by this diagnostic as the decisive next step.

The separate [growing-order Bessel obstruction](bessel-order-multiplier.md) closes another proposed bridge: repairing the ordinary polynomial multiplier domain by raising the Bessel order restores strict box capacity, so its old polynomial separator does not survive unchanged.
