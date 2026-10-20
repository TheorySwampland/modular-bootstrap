# Scalar defect and radius lift

The bounded low scalar defect in [Narain capacity](narain-capacity.md) can be confined to a single scalar multiple of one fixed positive measure. The strongest version uses the homogeneous automorphic constant: the low defect has density \(cE^{-1/2}\) on the scalar interval \((0,g)\), has no threshold atom, and its exact removal changes only the high scalar row. Every nonzero-spin row stays positive; the remaining positivity condition is a single explicit scalar density inequality.

Retaining a signed radius density gives a complementary explicit lift of the defect above the original gap, including its threshold atom and its high scalar divisor tail. A finite square-divisor inverse decides whether a given low scalar measure has such a lift.

There is also a concrete small-response regime. A smooth signed radius profile with zero first radius moment has an exterior response smaller than every power of the radius scale. Its threshold coefficient can be prescribed independently. This gives an exact positive correction at the original gap whenever the existing signed canonical solution has that particular low trace and a positive exterior reserve. The capacity construction does not presently force this moment condition.

The [entry](../ENTRY.md) was read in full. The canonical envelope, analytic propagation, and capacity separation are accepted from the preceding notes. The `physical_cell` helper supplied the single-coefficient refinement, the automorphic-constant refinement, and the radius asymptotic check. The calculations below are new deductions from the exact theta family and constant function, with no independent review.

## A single scalar coefficient

Fix the notation of [Narain capacity](narain-capacity.md):
\[
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\},
\qquad
b_A(f)=-\langle f,v_A\rangle,
\qquad
\omega_A=|\xi_A|+\sigma.
\tag{1}
\]
Here \(V\) is the real space of finite physical crossing tests. The signed representative \(\xi_A\) has a compact negative part and a uniformly positive exponential tail; the compact filler \(\sigma\) gives full support on \(\Omega_g\).

Choose a smooth nonnegative probability density \(\chi\) supported on a compact radius interval \([R_0,R_1]\), with \(R_0^2/2>g\), and put
\[
\Theta=\int\chi(R)\Theta_R\,dR=H+\kappa.
\tag{2}
\]
The exact lattice spectrum is
\[
\Theta_R=\sum_{n,w\in\mathbb Z}
\delta_{\left((n^2R^2+w^2/R^2)/2,\;nw\right)}.
\tag{3}
\]
Thus \(H=\Theta|_{\Omega_g}\) is positive and absolutely continuous, \(H\le C_\Theta\omega_A\), while \(\kappa\) is a finite positive scalar measure on \([0,g)\). It contains exactly one threshold atom. Every nonzero-spin term lies in \(H\). For every physical test,
\[
H(f)=-\kappa(f_0).
\tag{4}
\]

The estimate used in the preceding capacity proof has the sharper form
\[
\begin{aligned}
\int |f|\,dH
&=-\kappa(f_0)+2\int f_-\,dH\\
&\le |\kappa(f_0)|+2C_\Theta\int f_-\,d\omega_A.
\end{aligned}
\tag{5}
\]
There is no need to replace the first term by \(\kappa(|f_0|)\).

For a prescribed \(0<r<1\), apply the accepted analytic observation argument to
\[
\zeta_r=\xi_A-r\omega_A,
\qquad
\ell_r(f)=b_A(f)-r\omega_A(f).
\tag{6}
\]
The radius interval may be enlarged first so that the observation intervals cover the compact negative band of \(\zeta_r\). Write
\[
L_r(f)=\int f_+\,d\zeta_r^-,
\qquad
N_r(f)=\int|f|\,d|\zeta_r|,
\qquad
\varepsilon(f)=\int f_-\,d\omega_A.
\]
The observation estimate and (5) give
\[
L_r(f)\le C N_r(f)^{1-\alpha}
\bigl(\varepsilon(f)+|\kappa(f_0)|\bigr)^\alpha.
\tag{7}
\]
If \(\ell_r(f)<0\), the same positive-part decomposition as before gives
\[
N_r(f)\le C_r\bigl(L_r(f)+\varepsilon(f)\bigr).
\]
Dividing (7) by \(\varepsilon+|\kappa(f_0)|\) and solving the resulting scalar inequality proves, for some finite \(M_r\),
\[
\boxed{
\ell_r(f)\ge
-M_r\left(\varepsilon(f)+|\kappa(f_0)|\right)
\qquad(f\in V).
}
\tag{8}
\]

The support function on the right is exactly that of
\[
0\le\lambda\le M_r\omega_A,
\qquad
-M_r\le c\le M_r,
\]
acting by \(\lambda(f)+c\kappa(f_0)\). Finite-coordinate separation and the weak-* finite-intersection argument therefore give
\[
\boxed{
\eta_r+c\kappa\ \text{has canonical vacuum }v_A,
\qquad
r\omega_A\le\eta_r\le(r+M_r)\omega_A,
\qquad
|c|\le M_r.
}
\tag{9}
\]
All physical crossing equations are imposed in (9). The entire low scalar defect, including its threshold, is one scalar multiple of a fixed measure.

Subtract the complete homogeneous theta measure \(c\Theta\). The resulting measure
\[
\boxed{\nu=\eta_r-cH}
\tag{10}
\]
is supported on \(\Omega_g\) and has exactly the canonical vacuum. It is positive whenever
\[
c\le0
\quad\text{or}\quad
c\,C_\Theta\le r.
\tag{11}
\]
Strict inequality in the second condition retains a positive density floor. Equation (11) is a sufficient condition; the sharper condition is \(\eta_r-cH\ge0\) almost everywhere. The finite coefficient bound in (9) does not imply either condition.

## A threshold-free scalar direction

There is a stronger choice of the single low measure. The positive scalar measure
\[
C=\mathbf1_{\{J=0,\ E>0\}}E^{-1/2}\,dE
\tag{11a}
\]
is homogeneous modular, since its reduced thermal transform is the constant
\[
\sqrt y\int_0^\infty E^{-1/2}e^{-2\pi yE}\,dE
=\frac1{\sqrt2}.
\]
It has no threshold atom. Split it as
\[
C=H_0+\kappa_0,
\qquad
H_0=\mathbf1_{\{J=0,\ E\ge g\}}E^{-1/2}\,dE,
\qquad
\kappa_0=\mathbf1_{\{J=0,\ 0<E<g\}}E^{-1/2}\,dE.
\tag{11b}
\]
Then \(H_0\le C_0\omega_A\), and the low measure is finite with mass \(2\sqrt g\).

The constant measure alone does not observe a nonscalar negative band. The complete quantitative chain uses the Narain observation first. For \(\zeta_r\) in (6), retain its radius-average witness and let
\[
T_\kappa(f)=\int|f(E,0)|\,d\kappa(E).
\]
The accepted global observation gives
\[
L_r(f)\le C N_r(f)^{1-\alpha}
\bigl(\varepsilon(f)+T_\kappa(f)\bigr)^\alpha.
\tag{11c}
\]
This is the step that observes every row of the compact negative band.

Choose a fixed nonempty compact scalar interval \(I\subset(g,\infty)\). Scalar analytic propagation from \(I\) to the compact support of \(\kappa\), including zero, gives
\[
T_\kappa(f)
\le
C N_r(f)^{1-\beta}
\left(\int_I|f(E,0)|\,dE\right)^\beta
\tag{11d}
\]
for some \(0<\beta<1\). The equivalence of \(N_r\) with the accepted envelope norm supplies all compact holomorphic bounds required here.

Now the constant identity gives
\[
\begin{aligned}
\int_I|f(E,0)|\,dE
&\le C_I\int|f(E,0)|\,dH_0(E)\\
&=C_I\left[-\kappa_0(f_0)+2H_0((f_0)_-)\right]\\
&\le C\left(|\kappa_0(f_0)|+\varepsilon(f)\right).
\end{aligned}
\tag{11e}
\]
Put \(q_0(f)=\varepsilon(f)+|\kappa_0(f_0)|\). Since \(\varepsilon\le C N_r\) and \(\varepsilon\le q_0\), inserting (11d)–(11e) into (11c) yields
\[
L_r(f)\le
C N_r(f)^{1-\alpha\beta}q_0(f)^{\alpha\beta}.
\tag{11f}
\]
For a negative budget \(\ell_r(f)<0\), the bound \(N_r\le C(L_r+\varepsilon)\) again converts this to a linear capacity inequality. Thus there is a finite \(M_0\) such that
\[
\ell_r(f)\ge
-M_0\left(\varepsilon(f)+|\kappa_0(f_0)|\right)
\quad(f\in V).
\tag{11g}
\]
Product separation gives a measure \(\widehat\eta_r\) and a scalar \(c_0\) with
\[
\boxed{
\widehat\eta_r+c_0\kappa_0\ \text{canonical},
\qquad
r\omega_A\le\widehat\eta_r\le(r+M_0)\omega_A,
\qquad
|c_0|\le M_0.
}
\tag{11h}
\]
The bounded low defect is absolutely continuous, scalar, and has no threshold atom. It is the low restriction of the automorphic-constant direction already separated from the tempered scalar scattering operator in [infinite scalar synthesis](infinite-spectrum.md).

Subtracting \(c_0 C\) leaves the exact gapped canonical measure
\[
\boxed{\widehat\nu=\widehat\eta_r-c_0H_0.}
\tag{11i}
\]
Every row \(J\ne0\) of \(\widehat\nu\) retains the full positive floor of \(\widehat\eta_r\). The only remaining positivity condition is
\[
\boxed{
\frac{d\widehat\eta_{r,0}}{dE}(E)
\ge c_0 E^{-1/2}
\quad\text{for almost every }E\ge g.
}
\tag{11j}
\]
This is automatic for \(c_0\le0\). A sufficient condition for \(c_0>0\) is \(c_0 C_0\le r\). Neither follows from (11h).

Adding \(tC\) before removing the low defect shifts
\((\widehat\eta_r,c_0)\) to
\((\widehat\eta_r+tH_0,c_0+t)\), leaving the candidate (11i) unchanged. Thus increasing the reserve in precisely this direction does not by itself solve (11j).

## Retaining a radius parameter

A useful alternative keeps a signed density on the radius interval. Write
\[
\Theta_R=H_R+\kappa_R,
\qquad
\kappa_R=\delta_0+
2\sum_{\substack{w\ge1\\w^2/(2R^2)<g}}
\delta_{w^2/(2R^2)}
\quad\text{on row }0.
\tag{12}
\]
The scalar momentum terms \(n^2R^2/2\) are above \(g\), so they belong to \(H_R\). Radius averaging is essential for domination by an absolutely continuous envelope; the individual \(H_R\) is atomic.

Replacing \(|\kappa(f_0)|\) in (7) by
\[
\int\chi(R)|\kappa_R(f_0)|\,dR
\tag{13}
\]
gives the same linear capacity argument. Separation now produces a measurable radius coefficient \(a\) satisfying
\[
|a(R)|\le M_r\chi(R),
\qquad
\rho_a=\int a(R)\kappa_R\,dR,
\qquad
\eta_r+\rho_a\ \text{canonical}.
\tag{14}
\]
The case \(a=c\chi\) recovers (9). Define
\[
H_a=\int a(R)H_R\,dR,
\qquad
\Theta_a=H_a+\rho_a.
\tag{15}
\]
The signed measure \(\Theta_a\) is homogeneous modular, has all-temperature absolute convergence, and has exact threshold
\[
\rho_a(\{0\})=\int a(R)\,dR.
\tag{16}
\]
Consequently
\[
\nu_a=\eta_r-H_a
\tag{17}
\]
solves every canonical crossing equation at the original gap. No separate threshold repair occurs.

Let
\[
\mathcal C_+(a)=
\left\|\frac{(H_a)_+}{\omega_A}\right\|_\infty,
\qquad
\mathcal C(a)=
\left\|\frac{|H_a|}{\omega_A}\right\|_\infty.
\tag{18}
\]
These are explicit functions of one radius density. If \(\mathcal C_+(a)<r\), then
\[
\nu_a\ge(r-\mathcal C_+(a))\omega_A>0.
\tag{19}
\]
The sufficient symmetric condition is \(\mathcal C(a)<r\). For example, \(|a|\le t\chi\) implies \(\mathcal C(a)\le tC_\Theta\).

The densities in (18) require only one-dimensional evaluations. For \(J\ne0\), set \(j=|J|\), \(d\omega_J=dE/\sqrt{E^2-J^2}\). Away from the edge,
\[
\frac{dH_{a,J}}{d\omega_J}(E)
=
\sum_{\substack{n,w\in\mathbb Z\\nw=J}}
\ \sum_{\substack{R\in[R_0,R_1]\\
(n^2R^2+w^2/R^2)/2=E}}
\frac{R\,a(R)}2.
\tag{20}
\]
The formula extends as an almost-everywhere density through a critical radius. Radius integration creates the integrable \(d\omega_J\) edge singularity, with no edge atom.

For the high scalar row \(E\ge g\), the ordinary density is
\[
\frac{dH_{a,0}}{dE}(E)
=\frac1E\left[
\sum_{n\ge1}R_n^+(E)a(R_n^+(E))
+
\sum_{w\ge1}R_w^-(E)a(R_w^-(E))
\right],
\tag{21}
\]
where
\[
R_n^+(E)=\frac{\sqrt{2E}}n,
\qquad
R_w^-(E)=\frac{w}{\sqrt{2E}},
\]
and values outside the radius support are zero. Both sums in (21) must be kept. Moving all nonzero-spin terms to high energy does not remove the scalar winding tail.

## A finite scalar inverse

The exact low trace has an elementary arithmetic characterization. Use the primitive scalar energy
\[
t=\frac1{2R^2},
\qquad
I=[\alpha,\beta]
=\left[\frac1{2R_1^2},\frac1{2R_0^2}\right].
\tag{22}
\]
Choose the interval so that
\[
0<\alpha\le\beta<\min\!\left(g,\frac1{4g}\right).
\tag{23}
\]
Let \(p\) be the pushforward of \(a(R)\,dR\) to \(t\). If \(D_n\) denotes pushforward under \(t\mapsto n^2t\), then the positive-energy part \(h\) of the low scalar trace and its threshold \(\tau\) satisfy
\[
h=2\sum_{n\ge1}\mathbf1_{(0,g)}D_np,
\qquad
\tau=p(I).
\tag{24}
\]
The sums are finite below \(g\) because \(p\) is supported above \(\alpha\).

Conversely, let \(h\) be a finite signed measure supported in \([\alpha,g)\). Define
\[
\boxed{
p_h=\frac12\sum_{n\ge1}\mu(n)\,
\mathbf1_{(0,g)}D_nh,
}
\tag{25}
\]
where \(\mu\) is the Möbius function. This is a finite sum: only \(n^2\alpha<g\) contributes. The divisor identity
\[
\sum_{d\mid k}\mu(d)=\mathbf1_{\{k=1\}}
\]
shows directly that
\[
2\sum_{n\ge1}\mathbf1_{(0,g)}D_np_h=h.
\tag{26}
\]
It also proves uniqueness among primitive measures supported in \([\alpha,g)\).

Thus a prescribed \(\rho=\tau\delta_0+h\) is the low trace of a radius measure on the specified interval if and only if
\[
\boxed{
\operatorname{supp}p_h\subset I,
\qquad
\tau=p_h(I).
}
\tag{27}
\]
These are exact one-dimensional conditions, including the threshold. If \(p_h\) has a bounded ordinary density, then the corresponding bounded radius density is
\[
a(R)=\frac1{R^3}\,
p_h\!\left(\frac1{2R^2}\right).
\tag{28}
\]
Equations (20), (21), and (28) then evaluate the reserve cost (18). If \(p_h\) has atoms, the radius measure has atoms and its high response need not be dominated by the absolutely continuous reserve. That case is outside this bounded-density criterion.

In particular, the additional moment condition
\[
\boxed{
\int_I(2t)^{-1/2}\,dp_h(t)=0
}
\tag{29}
\]
is exactly \(\int R a(R)\,dR=0\). It is not an adjustable parameter after the low trace has been fixed. For a nonzero rank-one trace \(c\kappa_\chi\), the inverse is the pushforward of \(c\chi(R)\,dR\), whose first radius moment is
\[
c\int R\chi(R)\,dR\ne0.
\tag{30}
\]
Therefore a moment cancellation cannot be added to that particular trace while preserving it exactly within this radius class.

## Large radius and the scalar tail

Fix
\[
q\in C_c^\infty((s_0,s_1)),
\qquad
0<s_0<s_1,
\qquad
a_L(R)=L^{-1}q(R/L),
\qquad L\ge1.
\tag{31}
\]
For large \(L\), every momentum and nonzero-spin term lies above \(g\), because its energy is at least
\[
X_L=\frac{L^2s_0^2}{2}.
\tag{32}
\]
Put
\[
m_0=\int q(s)\,ds,
\qquad
m_1=\int s q(s)\,ds,
\qquad
F(s)=s q(s).
\tag{33}
\]
The threshold is exactly \(m_0\), independently of \(L\).

The winding contribution to (21) is exactly
\[
W_L(E)=
\frac1E\sum_{w\ge1}
F\!\left(\frac{w}{L\sqrt{2E}}\right).
\tag{34}
\]
Extend \(F\) by zero to the real line. It is smooth and vanishes on the nonpositive axis. Poisson summation, or its proof by Fourier series of the periodization, gives for \(X>0\)
\[
\sum_{w\ge1}F(w/X)
=X\int F+
X\sum_{k\ne0}\widehat F(2\pi kX).
\]
For every integer \(N\ge2\),
\[
\left|
\sum_{w\ge1}F(w/X)-Xm_1
\right|
\le
\frac{2\zeta(N)}{(2\pi)^N}
\|F^{(N)}\|_1 X^{1-N}.
\tag{35}
\]
It follows that
\[
\boxed{
W_L(E)=
\sqrt2\,L\,m_1 E^{-1/2}
+\mathcal R_{L,N}(E),
\qquad
|\mathcal R_{L,N}(E)|
\le C_{q,N}L^{1-N}E^{-(N+1)/2}.
}
\tag{36}
\]
This bound is uniform for \(E\ge g\). Large radius alone increases the leading scalar continuum whenever \(m_1\ne0\).

For precision about domination, write
\[
d\omega_{A,J}=A_J(E)\,d\omega_J.
\tag{37}
\]
The compact filler and the accepted positive tail imply
\[
D_{A,g}=\operatorname*{ess\,sup}_{E\ge g}
\frac{\sqrt E}{A_0(E)}<\infty,
\qquad
D_{A,g,N}=\operatorname*{ess\,sup}_{E\ge g}
\frac{E^{(1-N)/2}}{A_0(E)}<\infty.
\tag{38}
\]
The same controlled edge construction gives some fixed \(c,C,p>0\) such that, beyond its onset,
\[
A_J(E)\ge C^{-1}(1+E)^{-p}e^{c\sqrt E}
\quad\text{uniformly in }J,\ E\ge|J|.
\tag{39}
\]
Inside the replaced edge this follows from its retained exponential numerator. Outside that edge the canonical lower bound has already overtaken the polynomial completed responses. Reducing \(c\) absorbs their common polynomial factors.

In (20), each summand for \(a_L\) has absolute numerator bounded by \(\|s q(s)\|_\infty/2\). There are \(O(d(|J|))=O(\sqrt E)\) terms. In the scalar momentum sum there are \(O(1+\sqrt E/L)\) terms, again with bounded numerator. Consequently the combined momentum and nonzero-spin measure, denoted \(P_L\), obeys
\[
\left|\frac{dP_{L,J}}{d\omega_J}(E)\right|
\le C_q(1+\sqrt E)\mathbf1_{\{E\ge X_L\}}.
\tag{40}
\]
Equation (39) therefore yields
\[
\left\|\frac{|P_L|}{\omega_A}\right\|_\infty
\le C_q(1+L)^p e^{-c'L}.
\tag{41}
\]
All constants here are at fixed \(A,g,q\).

Combining (36)–(41) proves the explicit radius cost
\[
\boxed{
\mathcal C(a_L)
\le
\sqrt2\,L|m_1|D_{A,g}
+C_{q,N}D_{A,g,N}L^{1-N}
+C_q(1+L)^p e^{-c'L}.
}
\tag{42}
\]
For the one-sided cost \(\mathcal C_+\), \(|m_1|\) in this upper bound can be replaced by \((m_1)_+\). A negative leading scalar continuum helps the positivity of \(\eta-H_{a_L}\).

If \(m_1\ne0\), the absolute cost is also at least a positive multiple of \(L|m_1|\) for large \(L\). To see this, fix any finite scalar interval above \(g\) on which \(A_0\) is finite and bounded above on a set of positive measure. The momentum term is absent there for large \(L\), and (36) has its nonzero linear leading term. Thus no general small-cost conclusion follows from moving the nonzero-spin support to infinity.

If \(m_1=0\), however,
\[
\boxed{
\mathcal C(a_L)\le C_{A,g,q,K}L^{-K}
\qquad\text{for every fixed }K>0
}
\tag{43}
\]
after increasing the constant. This retains the complete high scalar divisor tail.

## A constructive small-defect regime

The moment cancellation in (43) is compatible with any prescribed threshold \(\tau\). Choose two nonnegative smooth probability bumps \(b_1,b_2\) on disjoint positive radius intervals, with means
\[
\mu_i=\int s b_i(s)\,ds,
\qquad
\mu_1<\mu_2.
\]
Then
\[
q_\tau(s)=
\frac{\tau}{\mu_2-\mu_1}
\left(\mu_2 b_1(s)-\mu_1 b_2(s)\right)
\tag{44}
\]
satisfies
\[
\int q_\tau=\tau,
\qquad
\int s q_\tau=0.
\tag{45}
\]
Let \(\rho_L\) be the exact low trace of \(a_L=L^{-1}q_\tau(R/L)\). Its threshold is \(\tau\).

There is a useful size statement for its positive-energy part. Define
\[
w_q(u)=\frac1u\sum_{w\ge1}
F\!\left(\frac{w}{\sqrt{2u}}\right).
\tag{46}
\]
It vanishes for sufficiently small \(u>0\), and (36) with \(L=1,m_1=0\) makes it decay faster than every power at infinity. The low positive-energy density is exactly
\[
\frac{d\rho_L^{>0}}{dE}(E)
=L^2w_q(L^2E)\mathbf1_{\{0<E<g\}}.
\tag{47}
\]
Thus, for every nonnegative integer \(k\),
\[
\boxed{
\int_0^g E^k\,d|\rho_L^{>0}|(E)
\le
L^{-2k}\int_0^\infty u^k|w_q(u)|\,du.
}
\tag{48}
\]
Its signed total positive-energy mass tends to \(-\tau\). Indeed,
\[
\int_0^U w_q(u)\,du
=2\int q(s)\lfloor s\sqrt{2U}\rfloor\,ds
\longrightarrow-\int q(s)\,ds=-\tau,
\tag{49}
\]
because \(m_1=0\) removes the linear term, and averaging the periodic fractional part against a smooth compact profile gives its mean \(1/2\). The threshold and the compensating signed density therefore concentrate together at energy scale \(L^{-2}\). This is not a positive low-energy spectrum.

Suppose now that an exact signed canonical measure has been obtained in the form
\[
\eta_L+\rho_L,
\qquad
\eta_L\ge r\omega_A,
\qquad
\operatorname{supp}\eta_L\subset\Omega_g,
\tag{50}
\]
where \(r>0\) is fixed and \(\rho_L\) is precisely the moment-balanced trace above. Choose \(L\) so that the explicit right side of (42), with \(m_1=0\), is less than \(r\). Then
\[
\boxed{
\eta_L-H_{a_L}
\text{ is a positive canonical measure on }\Omega_g,
\qquad
\eta_L-H_{a_L}\ge
\bigl(r-\mathcal C(a_L)\bigr)\omega_A.
}
\tag{51}
\]
If \(\eta_L\) has a bounded density relative to \(\omega_A\), so does (51). It has no threshold atom and has all-temperature absolute convergence. No gap decrease is required.

This is a constructive sufficient regime: the primitive scalar inverse (25), threshold condition (27), moment test (29), explicit response (20)–(21), and cost bound (42) are all available. It does not assert that an arbitrary bounded low defect can be changed into \(\rho_L\). Changing its radius moment changes its exact low trace.

## Remaining condition

The strongest original-gap capacity theorem here is (11h): the defect is one coefficient times \(E^{-1/2}\,dE\) below \(g\), with no threshold atom. The exact canonical correction (11i) keeps every nonzero-spin row positive. The only unproved sign condition is the scalar inequality (11j). Its proof uses the full Narain negative-band observation followed by scalar analytic propagation; the constant witness does not independently control angular rows.

For general correlated radius traces, the finite Möbius inverse exposes the exact scalar compatibility and threshold conditions. Smooth moment-balanced traces give arbitrarily small exterior cost even with a fixed nonzero threshold coefficient. A positive average \(\chi\), multiplied by a nonzero \(c\), fails that balance by (30), and its high scalar cost grows rather than shrinks when the whole radius interval is dilated.

What is still missing is a reason that the canonical capacity problem admits a correlated trace with sufficient one-sided exterior cost, or a new operation that changes the low trace while controlling the resulting canonical measure. No fixed-charge useful gap bound, proportional-gap initialization, or integrality transfer follows from the present sufficient regime.
