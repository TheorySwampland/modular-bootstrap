# Central-spin packet synthesis

A prescribed canonical prefix can be completed to an **integer homogeneous correction** whose additional signed atoms all lie outside the corresponding shaped band. An auxiliary canonical spectrum supplies the positive reserve needed to integerize this completion. The construction controls its coefficient uniformly in charge and includes the complete inverse and direct threshold anchor.

The resulting cost is larger than the removed prefix's leading exponential rate. Moreover, its negative atoms belong to the auxiliary base, not automatically to the original spectrum. Thus this is an actual prescribed-prefix correction, but not a positive higher-gap spectrum at the original charge. The finite capacity problem at that charge remains unresolved.

The [coupled tail](coupled-integer-tail.md), [prescribed packet](prescribed-tail.md), [complete shaped column](shaped-inverse.md), and [tail transfer](quantitative-lower.md) are accepted inputs below. No established gap bound changes.

## Statement

Write \(a=(c-1)/12\), fix \(0<\delta<\kappa\), and let \(\nu_a\) be the complete primary prefix below \(g=\kappa a\) of an accepted integer construction with gap at least \(\delta a\). More generally, the argument accepts any positive integral finite measure supported on

$$
\delta a\le E<\kappa a,\qquad |J|\le E,\qquad J\in\mathbb Z,
\tag{1}
$$

whose mass in every bounded-length row cell has the canonical upper rate

$$
\nu_a(\text{cell at }E,J)
\le \exp\!\left[
2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)+o(a)
\right].
\tag{2}
$$

The error in (2) is uniform over the finite prefix. The actual integer tail has this property: its exact designs preserve cell masses, cells have bounded length, and the action varies by \(O(\sqrt a)\) on such a cell. There are only polynomially many cells in (1).

Define the closed shaped band

$$
\Omega_g=
\left\{(E,J):E\ge |J|,\quad
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt g
\right\}.
\tag{3}
$$

For \(|J|\le2g\), its row endpoint is
\(\tau_J(g)=g+J^2/(4g)\); it is empty on the other rows. In particular it contains every uncensored point with \(E\le g\).

Fix \(q>4\pi\), put \(\chi=q/(4\pi)\), and define

$$
s_q=4\pi\sqrt{\kappa(1+\chi^2\kappa)}.
\tag{4}
$$

Let \(\kappa_0=0.142351\) be the established sufficient initialization slope. Choose a fixed auxiliary charge ratio \(R\) satisfying

$$
R>\max\left\{1+\chi^2\kappa,\ \frac{\delta}{2\kappa_0}\right\},
\qquad A=Ra.
\tag{5}
$$

Then, for sufficiently large \(a\), there is an integer, locally finite, atomic homogeneous modular measure \(\eta_a\) such that

$$
\boxed{\quad
\eta_a|_{\Omega_g}=-\nu_a,\qquad
|\eta_a|(\{E\le H\})
\le \exp(s_q a+o(a))(1+H)^{P_a},
\quad
P_a=\lceil\sqrt A\rceil+O(1).
\quad}
\tag{6}
$$

It has integer spin, uncensored support, gap at least \(\delta a\), no vacuum or threshold, and absolute thermal convergence. Its additional positive and negative atoms lie strictly outside \(\Omega_g\). At \(E=\lambda a\), \(\kappa<\lambda<2\kappa\), this gives exactly

$$
\frac{|J|}{a}<2\sqrt{\kappa(\lambda-\kappa)}.
\tag{7}
$$

The correction is the difference of two positive integral spectra at auxiliary charge \(A\), and

$$
(\eta_a)_-\le \mu_a^-
\tag{8}
$$

at their exact atom locations. Both auxiliary spectra retain other common low atoms. Neither is claimed to have gap \(\kappa a\).

Every fixed \(q>4\pi\) gives (6). Thus the available coefficient rates approach

$$
s_*=4\pi\sqrt{\kappa(1+\kappa)}
\tag{9}
$$

from above. This statement does not silently replace the fixed-\(q\) propagation theorem by a uniform theorem with \(q=4\pi\).

## Complete prefix cost

First perform the construction with continuous exterior measure. Use a shaped band with parameter
\(B=g+O(1)\), large enough to contain the finite stage of the auxiliary base described below. Apply the exact complete shaped repair to the finite signed input \(-\nu_a\).

The output has band measure precisely \(-\nu_a\), vanishing threshold, and no vacuum. Its exterior is the sum of the raw kernel and

$$
\mathcal N_{B;jJ}(e,E)
=-(Rf_{E,J})_j(e)
-\zeta_J(E)\mathcal A^{\rm num}_j(e).
\tag{10}
$$

The second term includes the direct anchor density. The accepted estimate is

$$
|\mathcal N_{B;jJ}(e,E)|
\le \operatorname{poly}(B,e)
\exp\!\left(q\sqrt B\sqrt{\tau_J(B)-E}+o(B)\right).
\tag{11}
$$

All inputs here are physical and belong to \(\Omega_B\). The raw physical kernel has only polynomial growth and does not increase the rate below.

To bound the whole finite prefix, write \(E=\lambda a\), \(J=\xi a\), and

$$
u=\frac{\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}}2,
\qquad
v=\frac{\sqrt{\lambda+\xi}-\sqrt{\lambda-\xi}}2.
\tag{12}
$$

Then \(u^2+v^2=\lambda\le\kappa\), the source rate is \(4\pi u\), and

$$
\kappa\!\left(\kappa+\frac{\xi^2}{4\kappa}-\lambda\right)
=(\kappa-u^2)(\kappa-v^2).
\tag{13}
$$

Consequently its complete nonraw rate is at most

$$
\begin{aligned}
4\pi u+q\sqrt{(\kappa-u^2)(\kappa-v^2)}
&\le4\pi u+q\sqrt\kappa\sqrt{\kappa-u^2}\\
&\le \sqrt\kappa\sqrt{16\pi^2+q^2\kappa}
=s_q .
\end{aligned}
\tag{14}
$$

The final inequality is Cauchy–Schwarz. The enlarged domain \(0\le\lambda\le\kappa\) attains it at \(v=0\), \(u^2=\kappa/(1+\chi^2\kappa)\). If the actual lower endpoint \(\delta\) excludes that point, (14) is still an upper bound. The constrained maximum need not then occur in the scalar row.

The polynomial number of source cells, their \(O(\sqrt a)\) action variation, and the polynomial factor in (11) give a complete exterior density \(r_a\) with

$$
|r_{a,j}(e)|
\le K_{0,a}(1+e)^{m_0},
\qquad
\log K_{0,a}\le s_q a+o(a),
\tag{15}
$$

where \(m_0\) is fixed. This is a bound on the complete repair, not on its raw part alone. It is an operator upper bound, not a lower bound proving that every possible completion pays the excess in (4).

## Auxiliary positive base

Initialize the auxiliary canonical spectrum at charge \(A=Ra\) with front

$$
b_0=\frac{\delta a}{2},
\qquad
\frac{b_0}{A}=\frac{\delta}{2R}<\kappa_0.
\tag{16}
$$

This uses the established finite initializer. It introduces common low atoms below the desired gap; they are retained. In the case of an actual accepted original prefix, \(\delta\le\kappa_0\), so the second condition in (5) is automatic.

Continue this base using forced-node designs that include every prescribed atom of \(\nu_a\). The source's cell count has exponent \(S_a(E,J)\), whereas the auxiliary reference reserve has exponent
\(\sqrt R\,S_a(E,J)\), where

$$
S_a(E,J)=2\pi\sqrt a
\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr).
\tag{17}
$$

On the support (1), \(S_a\ge2\pi\sqrt{2\delta}\,a\). Since \(R>1\), the strict exponential advantage dominates the degree, cell, and forced-node losses uniformly. Thus the auxiliary base contains \(\nu_a\) at its exact locations.

Stop at a resumable least-front stage just above \(g\). Its previously processed energies are at most \(g+O(1)\). Choose \(B=g+O(1)\) to contain this entire processed region, and add the complete correction of the previous section. In the protected prefix this simply removes the forced \(\nu_a\), leaving a nonnegative integral measure. The other common low atoms remain.

Outside \(\Omega_B\), the auxiliary reference action is at least
\(4\pi\sqrt{AB}=4\pi\sqrt{R\kappa}\,a+o(a)\). Equation (5) says precisely

$$
4\pi\sqrt{R\kappa}>s_q.
\tag{18}
$$

Hence (15) is smaller than the auxiliary tail envelope with spare budget, uniformly over the entire exterior. Polynomial output factors are absorbed by the increasing reference action. Inside \(\Omega_B\) the pending densities are identical. Both initialized functions are therefore exactly modular, canonical at charge \(A\), and satisfy the accepted tail invariant.

At this stage their difference has the prescribed \(-\nu_a\), a continuous exterior, and the uniform coefficient (15). The next two steps integerize it while preserving its shaped-band measure.

## Localized common packet

The common-packet lemma admits a support constraint. Let \(I\) be a paired cell of integer mass \(M\), and let \(O\subset I\) be an exterior subinterval. Suppose the equal-mass difference \(\Delta=\Lambda_+-\Lambda_-\) is supported in \(O\), with variation at most \(D\).

Let \(\Lambda_O\) be the restriction of the old cell functional to \(O\), of positive mass \(M_O\). Suppose

$$
\Lambda_-(p)\ge B_I\operatorname{Var}_I p,
\qquad
\frac{\Lambda_O(p)}{M_O}\ge\alpha_O\operatorname{Var}_O p
\tag{19}
$$

for nonnegative polynomials on the indicated intervals. Put
\(T_O=\|\Lambda_O\|_{\rm TV}/M_O\). Choose an integer \(r\) satisfying

$$
r\alpha_O\ge D+2,\qquad
B_I\ge rT_O+2.
\tag{20}
$$

Define

$$
\Lambda_{\rm old}=\frac r{M_O}\Lambda_O,\qquad
\Lambda_{\rm new}=\Lambda_{\rm old}+\Delta,\qquad
\Lambda_{\rm common}=\Lambda_--\Lambda_{\rm old}.
\tag{21}
$$

The first two have integer mass \(r\), are supported in \(O\), and have variation reserve at least two. For the new functional, subtract \(\min_O p\) before applying the \(D\)-bound.

For the common functional put \(m=\min_Ip\). Then

$$
\Lambda_{\rm common}(p)
\ge (B_I-rT_O)\operatorname{Var}_I p+(M-r)m.
\tag{22}
$$

Also \(M\ge B_I\), by testing an affine polynomial ranging from zero to one and its complement. Since \(T_O\ge1\), (20) gives \(M>r\). Thus the common functional has a positive integer unit design as well.

Use one common design in both spectra and separate designs for the two \(r\)-packets. Their atomic difference is supported entirely in \(O\), with variation at most \(2r\). This is an exact support statement, not an absorption of atoms by a continuous density.

Apply this lemma to the boundary cell on each row of \(\Omega_g\). Arrange that it extends at least a fixed positive energy length beyond \(\tau_J(g)\); enlarging the usual bounded-length cell by at most a fixed factor achieves this. Take \(O\) to be its portion outside \(\Omega_g\). Positive insets place its residual unit nodes strictly outside. Cells wholly inside \(\Omega_g\) have identical functionals and are given the same design. Cells wholly outside use the ordinary common-packet construction.

Use paired endpoints of equal integer mass as before. Their tiny collars lie in the exterior portion for a boundary cell. The normalized reserve and variation ratio satisfy

$$
\alpha_O^{-1},\ T_O
\le e^{C\sqrt A}(A+L+1)^d
\tag{23}
$$

for some fixed \(d,C\), including a spin opening. This follows from the accepted weighted polynomial estimate and the \(O(\sqrt A)\) action oscillation on a bounded-length cell.

The full reserve of an active boundary or exterior cell has the auxiliary action, while its required packet has the coefficient rate \(s_q\). The strict margin (18), together with the polynomial closure below, makes both conditions in (20) hold uniformly. A fallback using independent designs is not needed at the shaped boundary.

Finally, choose each complete repair cutoff to be

$$
C_L=\max\{2B+3,\ L+3\}.
\tag{24}
$$

This contains \(\Omega_g\) and all previous cells. Both complete repairs vanish there, so their difference cannot reintroduce density in \(\Omega_g\). Their atomic difference already vanishes there by (21). Induction preserves the prescribed restriction throughout the infinite construction. Since \(L\ge g+O(1)\), \(C_L\) is bounded by a fixed multiple of \(A+L\); the accepted moment estimates still apply after increasing their fixed degree multiplier.

## Uniform coefficient through the tail

The fixed-charge coupling theorem leaves its polynomial coefficient uncontrolled as \(a\) grows. A slowly growing polynomial exponent removes that issue without shortening cells or weakening the positive tail invariant.

Use

$$
Q_a=\lceil\sqrt A\rceil,\qquad
k_L=\lceil A_{\rm tail}(A+L+1)\rceil,
\tag{25}
$$

with \(A_{\rm tail}\) a sufficiently large fixed constant. The letter \(Q_a\) here is a polynomial exponent, not a moment functional. Increase the large-\(a\) threshold so that \(Q_a>m_0+d+10\).

Bootstrap the difference of pending densities by

$$
|\rho^+_j(e)-\rho^-_j(e)|
\le K_a(1+e)^{Q_a},
\qquad
K_a=4\max\{1,K_{0,a}\}.
\tag{26}
$$

The paired endpoint estimate, (23), and either common-packet lemma give the complete difference residual in a cell at \(L\) the bound

$$
\|\Delta\nu_L\|_{\rm TV}
\le e^{C\sqrt A}(K_a+1)(1+L)^{Q_a+d_1},
\tag{27}
$$

with fixed \(d_1,C\). Its moments through \(k_L\) vanish. Constants here can be chosen independently of \(Q_a\): integrating a power uses its maximum, and comparing \(L\) with \(L+O(1)\) costs
\(\exp(O(Q_a/L))=O(1)\) for \(L\ge\kappa a+O(1)\).

The full repair bound used in the accepted coupling proof has the form

$$
\begin{aligned}
|r_{C_L,j}[\Delta\nu_L](e)|
\le{}&
C\|\Delta\nu_L\|_{\rm TV}\operatorname{poly}(C_L)\sqrt e\\
&{}\times\left[
\min\{1,2^{-k_L}e^{c\sqrt e}\}
+2^{-k_L}e^{c_1C_L}
\right].
\end{aligned}
\tag{28}
$$

The last term is the complete nonraw inverse-and-anchor contribution. It is not dropped.

Split the raw sum at \(L=\sqrt e\). There are \(O(L+1)\) cells per unit interval of nominal front after summing all spin rows.

* For \(L<\sqrt e\), the physical raw bound and (27) give

    $$
    e^{C'\sqrt A}(K_a+1)(1+e)^{(Q_a+d_2)/2}
    \tag{29}
    $$

    with fixed \(d_2\). This sum is empty unless \(e\ge(\kappa a+O(1))^2\). Where it is nonempty, its ratio to \(K_a(1+e)^{Q_a}\) is at most
    \(\exp(C'\sqrt A-(Q_a-d_2)\log a+O(Q_a))\), which tends to zero.

* For \(L\ge\sqrt e\), use the moment bound. Uniformly over \(L\ge\kappa a+O(1)\),
    \((Q_a+d_1)\log(1+L)=o(A+L)\).
    A fixed sufficiently large \(A_{\rm tail}\) therefore absorbs this factor, the complex raw growth, the cutoff factor in (24), and the \(e^{C\sqrt A}\) loss. The sum is smaller than \(K_a(1+e)^{Q_a}/4\).

* The nonraw term in (28) is exponentially summable over all \(L\ge\kappa a+O(1)\) by the same choice. Its remaining \(\sqrt e\) is bounded by \((1+e)^{Q_a}\). This sum also takes less than a quarter of (26).

The initial difference takes a quarter, and (29) takes less than a quarter for sufficiently large \(a\). Thus (26) closes from the initial front, without an uncontrolled preliminary energy cutoff or a charge-dependent finite exceptional construction.

For the localized design, the same bootstrap proves feasibility rather than assuming it. Its required \(rT_O\) has coefficient \(\exp(s_q a+o(a))\) times a power of degree \(O(\sqrt a)\). The auxiliary full reserve on a boundary cell has rate \(4\pi\sqrt{R\kappa}>s_q\). Farther out, the action grows like \(\sqrt{aL}\), which dominates \(Q_a\log(1+L)\) uniformly from \(L\asymp a\) onward. Hence (20) holds at each inductive step.

Summing the residual unit packets gives

$$
|\eta_a|(\{E\le H\})
\le e^{C\sqrt A}K_a(1+H)^{Q_a+d_3}.
\tag{30}
$$

Common nodes cancel exactly. The individual spectra keep their ordinary positive tail invariant, so their standard modular limits exist. Equation (30) gives the stated uniform coefficient, and exact negative-part domination follows from taking their difference.

Although the exponent in (30) depends on charge, it is harmless for leading exponential estimates at fixed temperature or scaled energy. Indeed,
\(P_a\log a=o(a)\), and for every fixed \(\beta>0\), \(\lambda>0\), and integer \(m\ge0\),

$$
\int_{E\ge\lambda a}(1+E)^m e^{-\beta E}\,d|\eta_a|
\le
\exp\!\left[(s_q-\beta\lambda)a+o(a)\right].
\tag{31}
$$

Stieltjes integration proves this because
\((P_a+m)/(1+\lambda a)\to0\). In particular the earlier negative-companion delay argument remains valid under (30), even though its original sufficient formulation used a fixed polynomial degree.

## What the auxiliary construction leaves open

At the original charge, the complete prefix has rate
\(\sigma=4\pi\sqrt\kappa\), and the original reserve on the boundary of \(\Omega_g\) has that same rate. The constructed correction is controlled only at the larger rate \(s_q\). Its auxiliary negative atoms therefore cannot be transferred to the original base by the available capacity estimate.

If only the coefficient rate in (6) is used, the original charge's strict sufficient capacity begins at the shaped parameter

$$
B_{\rm cap}
=\left(\frac{s_q}{4\pi}\right)^2a
=\kappa(1+\chi^2\kappa)a.
\tag{32}
$$

The synthesized correction has companions outside \(\Omega_{\kappa a}\), not necessarily outside the larger band in (32). Their cellwise locations and multiplicities in the intervening finite region remain to be controlled. An upper bound on the completion operator does not prove that its actual packets saturate that bound, but it also does not certify the smaller needed cost.

The exact progress is therefore an integral correction with the desired prescribed low restriction and favorable geometric support, together with a complete, uniform coefficient estimate. The missing step is positivity on a canonical base at the original charge whose entire unwanted prefix is \(\nu_a\). The auxiliary base contains additional common low atoms and does not provide that step.

## Angular thermal limitation

The simplest full-angular extension of the negative-companion delay estimate does not rule out source-scale confinement in this cone.

For a homogeneous measure with gap \(\delta a\), define

$$
L_a(p,q)=
\int e^{-p(E+J)/2-q(E-J)/2}\,d\eta_a,
\qquad p,q>0.
\tag{33}
$$

Holomorphic continuation of the absolutely convergent two-variable thermal transform gives the exact \(S\) identity

$$
L_a(p,q)=\frac{2\pi}{\sqrt{pq}}\,
L_a\!\left(\frac{4\pi^2}{p},\frac{4\pi^2}{q}\right).
\tag{34}
$$

Set \(x=(E+J)/(2a)\), \(y=(E-J)/(2a)\). The favorable region becomes

$$
K_\kappa=\{\sqrt x+\sqrt y\ge\sqrt{2\kappa}\},
\qquad
h_\kappa(p,q)=\inf_{K_\kappa}(px+qy)
=\frac{2\kappa pq}{p+q}.
\tag{35}
$$

At hypothetical source-scale coefficient \(\sigma=4\pi\sqrt\kappa\), absolute estimates for allowed negative companions and for the transformed gap have rates respectively

$$
\sigma-h_\kappa(p,q),
\qquad
\sigma-\frac{4\pi^2\delta}{\max(p,q)}.
\tag{36}
$$

Every deleted prefix point belongs to the complement of \(K_\kappa\). In fact, for every point of that complement, its canonical source rate
\(\mathcal S=2\pi\sqrt2(\sqrt x+\sqrt y)\) satisfies

$$
\sigma-\mathcal S+px+qy
\ge
\min\left\{
h_\kappa(p,q),\
2\pi^2\left(\frac1p+\frac1q\right)
\right\}.
\tag{37}
$$

To see this, put
\(t=(\sqrt x+\sqrt y)/\sqrt{2\kappa}\in[0,1]\).
Cauchy–Schwarz gives \(px+qy\ge h_\kappa t^2\), whereas
\(\sigma-\mathcal S=\sigma(1-t)\).
If \(h_\kappa\le\sigma/2\), the minimum of
\(\sigma(1-t)+h_\kappa t^2\) is \(h_\kappa\).
Otherwise its minimum is
\(\sigma-\sigma^2/(4h_\kappa)\ge\sigma^2/(4h_\kappa)\).
Finally \(\sigma^2/(4h_\kappa)=2\pi^2(1/p+1/q)\).

For \(\delta\le1\), the latter number is at least
\(4\pi^2\delta/\max(p,q)\). Thus the source rate can never exceed both rates in (36). Fixed \(p,q\) anisotropic Laplace comparison gives no leading-exponent contradiction to confinement in \(K_\kappa\).

The same conclusion applies to those sign-valid fixed-degree polynomial moment tests that estimate unknown companions by absolute variation: differentiation of (34) adds only polynomial factors, and multiplying the known source by such a polynomial cannot increase its exponent. This does not cover degrees or parameters growing with \(a\), an improved estimate using cancellations on the dual side, or a row-specific operator calculation. It establishes no positivity or capacity at the boundary.
