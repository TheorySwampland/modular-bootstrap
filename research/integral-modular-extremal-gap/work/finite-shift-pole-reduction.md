# Finite-shift reduction to the complete determinant pole sum

For the specified shifted raw transport, each fixed genuine scale jet at the base scale has an exact finite-pole decomposition. On every bounded interval of physical shifts, its complete remainder has normalized source rate below \(7.522\). This remainder includes the target-weight mismatch. The finite sum retains every determinant pole; no sign or dominance assertion about an isolated origin pole is used to estimate the full row.

The result reduces the bounded-shift cancellation problem to a finite family. It does not yet prove a lower bound for the complete signed source over all physical spins. A separate evaluation lemma below explains how conjugate macroscopic poles can be separated at subexponential cost, provided their integrated column asymptotics are established.

The [entry](../ENTRY.md) was read in full. The candidate is [specified-shifted-source.md](specified-shifted-source.md). The exact Bessel transfer, finite polynomial, and translated target mismatch are those of [shifted-radial-residual.md](shifted-radial-residual.md). The actual discrete Padé norm comparison is retained throughout.

## Fixed scale jet

Keep
\[
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad c=.255,\quad d=.025,\quad
B=\beta a,\quad \Lambda=4\pi B,\\
p_0=4.2,\quad \lambda=.227,\quad \rho=.0001,\quad
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,\\
N=m+k_a+2K+208,\qquad \nu=\lambda+2\rho.
\end{gathered}
\tag{1}
\]
The derivative used here is \(\partial_{\lambda_H}\), where \(\lambda_H=4\pi H\). A derivative in \(\gamma=H/a\) differs by \((4\pi a)^j\) at each fixed order and has the same exponential rate.

For \(0\le\delta\le D\), with \(D\) fixed independently of \(a\), put
\[
\begin{gathered}
E'=E-\delta,\qquad \xi=\frac{E/a-c}{d},\qquad r=\frac{\delta}{ad},\\
P_\delta(E)=(B+\delta-E)^KQ_{r,a}(\xi),\\
U_\delta(E)=\mathscr F_B(E'),\qquad
V_B(E')=U_\delta(E)\Pi_B(E'),\\
r_{1,r}=\frac{\partial_\Lambda V_B(E')}{V_B(E')},
\qquad e_r=r_{1,r}-r_{1,r}^{\mathrm P}.
\end{gathered}
\tag{2}
\]
Here \(Q_{r,a}\) is the actual row denominator for the translated infinite measure with the unchanged weight \(\rho_{0,a}\). The rational approximation \(r_{1,r}^{\mathrm P}\) is exactly the one in the shifted residual note.

Let \(a_{H,\delta},b_{H,\delta}\) be the exact paired \(I/K\) coefficients, so that
\[
\frac{V_H(E)}{V_B(E')}=a_{H,\delta}(E')+b_{H,\delta}(E')r_{1,r}(\xi).
\tag{3}
\]
For a fixed nonnegative integer \(j\), define
\[
a_{j,\delta}
=\left.\partial_{\lambda_H}^{\,j}a_{H,\delta}\right|_{H=B},
\qquad
b_{j,\delta}
=\left.\partial_{\lambda_H}^{\,j}b_{H,\delta}\right|_{H=B},
\qquad
V_j=\left.\partial_{\lambda_H}^{\,j}V_H\right|_{H=B}.
\tag{4}
\]
The functions entering the exact decomposition are
\[
\begin{aligned}
Y_{j,\delta}
&=P_\delta U_\delta
  (a_{j,\delta}+b_{j,\delta}r_{1,r}^{\mathrm P}),\\
Z_{j,\delta}
&=P_\delta U_\delta b_{j,\delta}e_r .
\end{aligned}
\tag{5}
\]
Consequently
\[
\boxed{
(I-\mathcal T_\delta)V_j
=\frac{\Pi_B(E')}{P_\delta(E)}
\left[
Z_{j,\delta}-\Pi_NZ_{j,\delta}
+(I-\Pi_N)Y_{j,\delta}
\right].
}
\tag{6}
\]
This identity does not use shifted-weight orthogonality.

## Complete finite part

The possible finite poles of \(Y_{j,\delta}\), outside a turning cut, are the zeros of the fixed-degree determinant \(\mathcal P_\Lambda\), evaluated at the shifted energy \(E'\). The factors \(Q_{r,a}\) and \(L_a(\xi-r)\) occurring in \(r_{1,r}^{\mathrm P}\) are canceled by \(P_\delta U_\delta\). Differentiation in \(H\) leaves the base determinant denominator fixed.

Retain every surviving pole, including multiplicity. Let its target-coordinate locations be \(q_{\alpha,\delta}\), and write the complete principal part as
\[
\operatorname{PP}Y_{j,\delta}(\xi)
=\sum_{\alpha}\sum_{h=1}^{h_\alpha}
\frac{c_{\alpha,h}^{(j,\delta)}}{(\xi-q_{\alpha,\delta})^h}.
\tag{7}
\]
The coefficients in (7) are defined from the actual rational model \(Y_{j,\delta}\). A possible collision with a positive spectral node does not require deleting a pole by convention. In particular, the identity
\(\operatorname{Res}Y=-\operatorname{Res}Z\) is used only where the physical sum \(Y+Z\) is analytic.

Choose a contour \(\Gamma_\delta\) enclosing the turning cut in a fixed physical neighborhood of \([B-\delta,B]\) in the \(E'\)-plane, and enclosing no determinant zero. Its image in the \(\xi\)-plane has diameter \(O_D(a^{-1})\). Endpoint poles of the second Bessel solution are included inside this contour. Set
\[
C_{j,\delta}(\xi)
=\frac{1}{2\pi i}
\oint_{\Gamma_\delta}
\frac{Y_{j,\delta}(q)}{\xi-q}\,dq .
\tag{8}
\]
The contour is counterclockwise. Thus a simple pole \(c/(q-q_*)\) inside the contour would contribute \(c/(\xi-q_*)\).

At \(H=B\), a fixed parameter derivative of the paired transfer has only algebraic growth at infinity:
\[
a_{j,\delta}=O(|\xi|^{j/2+C}),\qquad
b_{j,\delta}=O(|\xi|^{(j-1)/2+C}),
\tag{9}
\]
where \(C\) is fixed and independent of \(a,j,\delta\). One may take a larger fixed \(C\) without affecting any degree comparison below. To see the absence of an exponential at infinity, write the paired Bessel cross products in their two-wave form. Their exponential arguments are differences of the two Bessel phases. At equal scale and fixed energy displacement, this difference is \(O(|\xi|^{-1/2})\). Each fixed scale derivative contributes at most a fixed power of \(\sqrt{\xi}\). The same cancellation holds in adjacent sectors by the exact continuation formulas; it is the cancellation in the paired cross product, not a separate bound on its two summands.

Subtracting (7) and (8) therefore leaves an entire function of polynomial growth. Hence
\[
Y_{j,\delta}
=H_{j,\delta}+\operatorname{PP}Y_{j,\delta}+C_{j,\delta},
\qquad
\deg H_{j,\delta}\le m+K+k_a+C_j,
\tag{10}
\]
with \(C_j\) fixed for each \(j\). Since \(N-(m+K+k_a)=K+208\to\infty\), this polynomial is reproduced for all sufficiently large \(a\).

For
\[
\mathcal K_{N,h}(q,\xi)
=\frac{1}{(\xi-q)^h}
-\Pi_N\!\left[(\,\cdot-q)^{-h}\right](\xi),
\tag{11}
\]
the complete row identity becomes
\[
\boxed{
(I-\mathcal T_\delta)V_j
=\frac{\Pi_B(E')}{P_\delta(E)}
\left[
\sum_{\alpha,h}
c_{\alpha,h}^{(j,\delta)}
\mathcal K_{N,h}(q_{\alpha,\delta},\xi)
+Z_{j,\delta}-\Pi_NZ_{j,\delta}
+(I-\Pi_N)C_{j,\delta}
\right].
}
\tag{12}
\]
The identity is uniform for fixed \(j\) and bounded \(\delta\). At a general fixed scale \(H\ne B\), the entire part need not be a polynomial; (10) is a fixed-jet statement.

There is a useful exact residue formula before taking the scale jet. Let \(\zeta\) be a simple base determinant zero, put \(q=(\zeta+\delta-ac)/(ad)\), and assume \(V_B^I(\zeta)\ne0\) and that \(q\) is off the shifted positive spectral support. Write
\[
f=V_B^I(\zeta),\qquad g=V_B^K(\zeta),\qquad
\mathscr W'=\partial_E\mathscr W_\Lambda(\zeta).
\]
Then the coefficient of \((\xi-q)^{-1}\) in the rational model at scale \(H\) is
\[
\boxed{
c_q(H,\delta)=
\frac{P_\delta(q)U_\delta(q)e_r(q)}
{ad\,\mathscr W'}
\left[
gV_H^I(\zeta+\delta)-fV_H^K(\zeta+\delta)
\right],
\qquad
U_\delta(q)=\frac{f}{\Pi_B(\zeta)}.
}
\tag{12a}
\]
Indeed, at the determinant zero both base branches have the same logarithmic parameter derivative \(s\). The numerator of \(a+b r_{1,r}^{\mathrm P}\) becomes
\((s-r_{1,r}^{\mathrm P})[gV_H^I-fV_H^K]\), and \(s-r_{1,r}^{\mathrm P}=e_r\). Division by the simple Wronskian zero and conversion from energy to \(\xi\) give (12a). Taking \(\partial_{\lambda_H}^{\,j}\) yields the coefficient in (7). Both nonzero real origin determinant roots satisfy these hypotheses for all sufficiently large \(a\).

## Target projection bound

Write \(L=2m+1\), and let \(W_r\) be the monic degree-\(L\) polynomial of actual target interpolation zeros. Its positive orthogonality weight is
\[
\omega_r(u)
=\frac{\rho_{0,a}(u)I_r(u)}{|Q_{r,a}(u)|},
\qquad
I_r(u)=\int
\frac{Q_{r,a}(p)^2}{(p-u)W_r(p)}\,d\mu_{a,r}(p).
\tag{13}
\]
All denominator zeros exceed \(p_0+r\). The finite weight \(\rho_{0,a}\) has uniformly bounded condition number on the target interval after irrelevant constant normalization. Also
\[
\frac{\max I_r}{\min I_r}\le\frac{p_0+1}{p_0-1},
\qquad
\frac{|Q_{r,a}(-1)|}{|Q_{r,a}(1)|}
\le\left(\frac{p_0+1}{p_0-1}\right)^m .
\tag{14}
\]
Thus, with \(R=13/8\),
\[
\frac{\max\omega_r}{\min\omega_r}\le C R^{m+1}.
\tag{15}
\]

Use a monic Chebyshev polynomial as a trial in the actual target norm. Extremality of \(W_r\), followed by the ordinary polynomial \(L^2\)-to-supremum inequality, gives
\[
\|W_r\|_{\infty,[-1,1]}
\le\operatorname{poly}(a)\,2^{-L}R^{m/2}.
\tag{16}
\]
No distribution of the target zeros is assumed.

The positive square error is
\[
F_r(u)-\frac{A_{r,a}(u)}{Q_{r,a}(u)}
=W_r(u)\mathcal N_r(u),\qquad
\mathcal N_r(u)=\frac{I_r(u)}{Q_{r,a}(u)^2}.
\tag{17}
\]
The accepted discrete norm comparison bounds \(\mathcal N_r\) by \(Ca\) times its exact half-line comparison norm. In the latter formula every factor
\[
\sqrt{p_0+r-u}+\sqrt{p_0+r-x_{\ell,r}}
\]
is at least \(2\sqrt{p_0-1}\). The remaining prefactors are bounded by a polynomial. Hence
\[
\sup_{-1\le u\le1}\mathcal N_r(u)
\le\operatorname{poly}(a)
[2\sqrt{p_0-1}]^{-2L}.
\tag{18}
\]
Equations (16)–(18), including the fixed prefactor in \(e_r\), imply
\[
\boxed{
\sup_{[-1,1]}|e_r|
\le\exp[-T_*a+o(a)],\qquad
T_*=2\lambda\log[8(p_0-1)]
-\frac{\lambda}{2}\log\frac{13}{8}.
}
\tag{19}
\]
The error is uniform over bounded physical shifts.

On the target interval, \(U_\delta\) and each fixed \(b_{j,\delta}\) have polynomial bounds, uniformly over \(\delta\le D\). For \(b_{j,\delta}\), propagate the exact energy system over a bounded physical interval. Its coefficients are uniformly bounded away from the turning point, and the inverse base coefficient matrix has only a polynomial cost. Parameter differentiation a fixed number of times preserves this bound.

For a source point \(\xi<-1\) and target point \(u\in[-1,1]\), every root of \(P_\delta\) lies to their right, so
\[
\left|\frac{P_\delta(u)}{P_\delta(\xi)}\right|\le1.
\tag{20}
\]
The Legendre projection kernel has the standard exterior bound
\(\operatorname{poly}(a)e^{Ng(E/a)}\), where
\(g(x)=\operatorname{arcosh}((c-x)/d)\).
The accepted endpoint phase estimate for the retained MWK source therefore gives
\[
\limsup_{a\to\infty}\frac1a\log
\left|
e^\Lambda
\sum_{\substack{J\ne0\\\delta_J\le D}}
\int
\frac{\Pi_B(E-\delta_J)}{P_{\delta_J}(E)}
\,\Pi_NZ_{j,\delta_J}(\xi(E))
\,d\mu_{a,J}^{>}(E)
\right|
\le A_*-T_*,
\tag{21}
\]
where
\[
A_*=R_0+\nu g(\kappa),\qquad
R_0=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}].
\tag{22}
\]
The displayed elementary constants give \(A_*-T_*<7.39\).

This estimate bounds the entire projection. In particular, it includes every Cauchy term arising from the unshifted target-weight mismatch; those terms need not be estimated separately.

## Direct error and finite cut

The direct \(Z\) term in (12) is \(V_B(E')b_{j,\delta}e_r\). For bounded physical shifts, all fixed transfer jets cost only a polynomial, and \(r=O_D(a^{-1})\). The actual shifted positive square estimate and the target zero comparison used in [the Bernstein–Szegő rate](pade-szego-rate.md) are uniform in this range. In that proof replace the support edge \(p_0\) by \(p_0+r\); its constants and Green function vary continuously, and the unchanged finite target weight still has bounded logarithmic derivative. Thus the complete bounded-shift direct error obeys
\[
\limsup_{a\to\infty}\frac1a\log
\left|
e^\Lambda
\sum_{\substack{J\ne0\\\delta_J\le D}}
\int V_B(E-\delta_J)b_{j,\delta_J}e_{r_J}\,
d\mu_{a,J}^{>}(E)
\right|
\le R_{\mathrm{Sz}}<7.521824.
\tag{23}
\]

On the physical contour in (8),
\[
|B-E'|\le C_D.
\]
The \(I/K\) arguments have size \(O_D(\sqrt a)\). After their common normalization and division by the exact base Wronskian, the paired transfer and its fixed jets have bounds
\(\operatorname{poly}(a)e^{C_D\sqrt a}\).
The finite determinant has no zero near this contour.

The turning factor in \(P_\delta\), relative to a retained source point, supplies
\[
\left|\frac{B-E'}{B-(E-\delta)}\right|^K
\le\left(\frac{C_D}{(\beta-\kappa)a}\right)^K.
\tag{24}
\]
All remaining factors cost at most \(e^{O_D(a)}\). This includes the polynomial numerator \(A_{r,a}\): its weighted projection formula bounds its target norm by that of \(Q_{r,a}F_r\), and fixed-point polynomial extrapolation to the contour costs \(e^{O(m)}\). It also includes the exterior Legendre kernel, the complete retained MWK mass, and the quotient of the target and source values of \(Q_{r,a}\).

Consequently the entire cut contribution in (12) satisfies
\[
\boxed{
\left|
e^\Lambda
\sum_{\substack{J\ne0\\\delta_J\le D}}
\int
\frac{\Pi_B(E-\delta_J)}{P_{\delta_J}(E)}
(I-\Pi_N)C_{j,\delta_J}(\xi(E))
\,d\mu_{a,J}^{>}(E)
\right|
\le
\exp[-\rho a\log a+O_{D,j}(a)].
}
\tag{25}
\]
The \(O(a)\) number of possible spin rows can be absorbed in the displayed bound. This is a finite-cut estimate for the actual shifted operator, not a Taylor truncation in \(\delta\).

Combining (12), (21), (23), and (25) proves the promised reduction:
\[
\boxed{
e^\Lambda\sum_{\substack{J\ne0\\\delta_J\le D}}
\int (I-\mathcal T_J)V_j\,d\mu_{a,J}^{>}
=
e^\Lambda\sum_{\substack{J\ne0\\\delta_J\le D}}
\int\frac{\Pi_J}{P_J}
\sum_{\alpha,h}c_{\alpha,h}^{(j,\delta_J)}
\mathcal K_{N,h}(q_{\alpha,\delta_J},\xi)\,d\mu_{a,J}^{>}
+\mathcal E_{j,D,a},
}
\tag{26}
\]
with
\[
\limsup_{a\to\infty}a^{-1}\log|\mathcal E_{j,D,a}|<7.522.
\tag{27}
\]
Every determinant principal part remains in (26). The actual scalar row and the unbounded-shift tail have separate prescribed operators and are not silently substituted into this statement.

## Error over the complete physical spin range

The direct \(Z\) and target-projection estimates extend to every physical shift of the specified source. The finite-cut estimate (25) is not extended in this paragraph.

The physical support gives
\[
0\le\delta_J=\frac{J^2}{4\beta a}
\le\frac{E^2}{4\beta a}
\le\frac{\kappa^2}{4\beta}a=\frac{a}{64},
\qquad 0\le r_J\le\frac58 .
\tag{27a}
\]
In particular \(E-\delta_J\ge(1-\kappa/(4\beta))E>0\). The base determinant is uniformly separated from this retained real interval on the macroscopic scale.

For the same fixed jet order \(j\), the exact two-branch formula gives
\[
\begin{aligned}
|b_{j,\delta}(E-\delta)|
&\le\operatorname{poly}(a)e^{8.23\delta},
&&\epsilon_0a\le E\le\kappa a,\\
|b_{j,\delta}(E-\delta)|
&\le\operatorname{poly}(a)e^{13.33\delta},
&&sa\le E\le za.
\end{aligned}
\tag{27b}
\]
Indeed, the increasing phase difference is
\[
4\pi\sqrt{B(B-E+\delta)}
-4\pi\sqrt{B(B-E)}.
\]
Its derivative in \(\delta\) is at most
\(2\pi\sqrt{\beta/(\beta-\kappa)}<8.23\) on source and
\(2\pi\sqrt{\beta/(\beta-z)}<13.33\) on target. The second paired term has the opposite phase difference. Fixed scale derivatives and all finite coefficient factors cost only a polynomial uniformly on these compact real ranges. The same product estimate gives
\[
\left|\frac{\Pi_B(E-\delta)}{\Pi_B(E)}\right|
\le\operatorname{poly}(a)e^{8.23\delta}.
\tag{27c}
\]

The target bound (19) remains uniform for \(0\le r\le5/8\): increasing the spectral edge only improves (14) and (18). The direct Bernstein–Szegő estimate also remains uniform. Its actual target weight satisfies
\[
(\log\omega_r)'(u)
\le C+\frac{m+1}{p_0+r-u}
\le C+\frac{m+1}{p_0-u}.
\]
Thus the same comparison target zeros apply. For a left source point \(\xi\), its Green gain is
\[
G_{r,\xi}(u)
=\log\frac{\sqrt{p_0+r-\xi}+\sqrt{p_0+r-u}}
{\sqrt{p_0+r-\xi}-\sqrt{p_0+r-u}}.
\]
Since the difference of the two squared square roots is the fixed positive quantity \(u-\xi\), this function is increasing in \(r\). The old pointwise positive error envelope is therefore valid for every physical shift.

The direct source error costs at most \(e^{16.46\delta}\): one factor comes from the transferred coefficient and one from the shifted base window. The target projection costs at most \(e^{21.56\delta}\): its target coefficient costs \(13.33\delta\), its source positive-zero product costs \(8.23\delta\), and (20) still applies.

The exact global Gaussian estimate from [translated Padé stability](translated-pade-stability.md) has
\[
\rho^{(1)}_{a,J}(ax)
\le\operatorname{poly}(a)\rho^{(1)}_{a,0}(ax)
e^{-q_x\delta_J},
\qquad
q_x=\frac{2\pi\beta}{x^{3/2}}
\ge q_\kappa>38.935 .
\tag{27d}
\]
Its weighted integer-spin sum costs only a polynomial for either exponent \(16.46\) or \(21.56\). Consequently the leading MWK density gives the same rates as (21) and (23) over all physical rows.

For the signed MWK remainder, use its physical-interval integral envelope and its half-entropy exponent. The growth \(21.56\delta\) is not compared with \(q_\kappa/2\). Instead, the entire physical shift costs at most \(21.56a/64\), whereas the endpoint entropy loss is \(2\pi\sqrt\kappa\,a\). Their difference exceeds \(2.09a\). The endpoint is still the maximizing source point: even the more restrictive direct-error phase satisfies
\[
\frac{2\pi}{\sqrt\kappa}
-2\pi\sqrt{\frac{\beta}{\beta-\kappa}}
-\frac{2\lambda}{s-\kappa}>2.3 .
\tag{27e}
\]
The target-projection bound replaces the last term by
\(\nu/(d\sqrt{p_0^2-1})\) and has a larger margin. These inequalities, the accepted integrated spin-edge estimate, and (27a) give the stated strict entropy deficit without a pointwise estimate for the signed remainder at a spin edge.

Thus the complete nonzero-spin direct and target-projection errors, with all MWK terms included, retain respectively the bounds
\[
\boxed{
R_{\mathrm{direct}}<7.521824,\qquad
R_{\mathrm{projection}}<7.39 .
}
\tag{27f}
\]
For \(\delta\) of order \(a\), however, the turning cut has length of order \(a\); the factor in (24) then supplies only an exponential gain. Formula (27f) leaves that entire cut contribution explicitly unresolved.

## Exact scalar fixed-jet identity

The scalar row has its prescribed extra square:
\[
P_0=\mathcal P_\Lambda(t)^2(B-E)^KQ_{0,a}(\xi).
\tag{27g}
\]
At \(\delta=0\), each fixed pair \(a_{j,0},b_{j,0}\) is rational in \(t\), with its finite determinant denominator dividing \(\mathcal P_\Lambda(t)\), and with only a fixed-order additional turning pole. The square in (27g) cancels the determinant poles. The factor \((B-E)^K\) cancels the turning pole for all sufficiently large \(a\).

The resulting scalar model \(Y_{j,0}\) is a polynomial of degree at most \(m+K+k_a+C_j'\), where \(C_j'\) includes the fixed added determinant degree. It is therefore reproduced by \(\Pi_N\). Moreover, for
\[
Z_a=\frac{\rho_{0,a}(Q_{0,a}F_a-A_{0,a})}{4\pi a},
\]
the scalar error is
\[
Z_{j,0}=C_{j,a}Z_a
\]
with a polynomial \(C_{j,a}\) of degree at most \(K+C_j''\). The exact original target orthogonality gives
\[
\Pi_NZ_{j,0}=0
\quad\text{once}\quad N+K+C_j''\le2m,
\]
which holds because \(m/a\to.227\) and \(K/a\to.0001\). Consequently the actual scalar operator satisfies
\[
\boxed{
(I-\mathcal T_0)V_j
=V_B\,b_{j,0}e_0
\qquad\text{for every fixed \(j\), for all sufficiently large \(a\)}.
}
\tag{27h}
\]
This is the scalar operator with \(\mathcal P_\Lambda^2\), not the nonscalar zero-shift continuation.

The prescribed multiplicity obeys
\(M\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}\), as recorded in [the complete shifted source](shifted-window-source.md). Integrating (27h) against the actual scalar measure \(\mu_{a,0}^{>}-M\delta_g\), including its rounding, is therefore covered by the same direct positive-error bound \(R_{\mathrm{Sz}}<7.521824\). No finite determinant principal part survives on the actual scalar row at a fixed jet order.

## Separation of a finite family

A simple leading-slope Vandermonde argument is insufficient for the remaining sum. At a macroscopic determinant pole write
\[
u=\sqrt{1-E_*/B}=e^{i\theta},\qquad \Re u>0.
\]
The two Bessel phase derivatives at the base scale are
\[
s_I=-1+\frac{u+u^{-1}}2=-1+\cos\theta,
\qquad
s_K=-1-\frac{u+u^{-1}}2=-1-\cos\theta.
\tag{28}
\]
Conjugate poles have the same real slope. Their next derivatives differ:
\[
\partial_\Lambda s_I
=\frac{\sin^2\theta\,e^{-i\theta}}{\Lambda},
\qquad
\Im(\partial_\Lambda s_I)
=-\frac{\sin^3\theta}{\Lambda},
\tag{29}
\]
with the opposite sign for the \(K\) phase. This is nonzero at every nonreal macroscopic pole.

The following finite-dimensional lemma isolates the useful mechanism. Suppose a finite family of exact columns, at fixed sample parameters \(t\), has normalized asymptotics
\[
M_{j,a}(t)
=e^{L_a s_jt}[h_j(t)+o(1)],\qquad
L_a\to\infty,\quad L_a=o(a),
\tag{30}
\]
uniformly at the selected finite sample points. Group equal real slopes together and order the groups. Suppose that, within each group, the matrix of its \(h_j\)'s on the sample points allocated to that group has a nonzero determinant. Then the full evaluation matrix is invertible for large \(a\), and
\[
\|M_a^{-1}\|\le e^{O(L_a)}.
\tag{31}
\]
To prove this, expand its determinant by permutations. The rearrangement inequality makes the ordered allocation of slope groups to ordered sample points uniquely maximal, apart from permutations inside each equal-slope block. All other allocations have a fixed strictly smaller coefficient of \(L_a\). The leading coefficient is the product of the assumed nonzero block determinants. Cofactor bounds then give (31).

For a conjugate pair of quadratic phases,
\[
h_\pm(t)=t^r e^{c_\pm t^2},\qquad
c_-=\overline{c_+},\qquad \Im c_+\ne0,
\tag{32}
\]
the two-point block determinant is a nonzero scalar multiple of
\[
\sin\!\left[\Im c_+(t_2^2-t_1^2)\right].
\tag{33}
\]
Generic distinct positive sample points make all finitely many such blocks nonzero.

The natural genuine window scale is
\[
\gamma=\beta-\frac{t}{\sqrt a}.
\tag{34}
\]
Then \(L_a=\sqrt a\), and the quadratic coefficient in the exponent obtained from (29) has a nonzero imaginary part. The corresponding canonical normalization changes by \(e^{O(\sqrt a)}\), so a bound of the form (31) would preserve every exponential rate. If the leading coefficient of the physical window vanishes at a simple macroscopic pole, a displacement as in (34) produces a first prefactor proportional to \(t/\sqrt a\); the factor \(t^r\) in (32) accommodates this.

This lemma does not assert that the actual spin-integrated columns already satisfy (30). Those columns contain their complete source and Padé weights. Their nonzero uniform amplitude asymptotics, and a uniform remainder bound at the scales (34), are still required before applying the lemma to the specified source. In particular, neither (26) nor the separation lemma converts an isolated positive origin component into a complete-source lower bound.
