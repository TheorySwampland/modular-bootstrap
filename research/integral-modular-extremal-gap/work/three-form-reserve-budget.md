# The complete reserve cost of a three-form control

The explicit regular three-form control studied here has an isolated negative packet in the complete spinning spectrum. Exact mean cancellation does not remove it. Combining its physical cost with scalar positivity proves that this particular flat-prefix family cannot exceed the preceding one-form amplitude ceiling \(4.663735655634\ldots\).

The result is conditional on the actual donor reserve specified below. The source amplitude is a free parameter throughout. In particular, the present upper envelope \(5.219205700775\ldots\) is not assumed to be attained by the actual deficit.

There are two reusable results beyond this negative instance: mean can be cancelled separately in every form by two fixed profile moments, without any ratio of modular integrals; and scalar and angular positivity give the exact coupled budget (32), expressed using actual reserve integrals. These can be used for other profiles.

The [entry](../ENTRY.md) was reread in full. The construction uses [three-form scalar control](three-form-scalar-control.md) and the complete scalar test from [the causal window analysis](causal-eta-window.md). The single `charge_difference` helper derived the delayed coefficients and the full negative packet. Only this new note is written.

## Parameter and candidate

Keep
\[
\kappa=.15,\quad b=.175,\quad T=1/4,
\quad N=2m+1,\quad e_0=N/12,
\quad g=e^{-2T}e_0,
\quad g/A\to\kappa.
\]
Set
\[
K=L+1
=\left\lceil2e^{2T}A
\bigl(b-\sqrt{b g/A}\bigr)\right\rceil,
\qquad d=m+12L.
\tag{1}
\]
The three forms are \(f_i=f_{N,L+i}\), with input derivative orders \(d+12i\), \(i=0,1,2\). Their common leading scalar input is \(e_0\). Write
\[
u=.247308190605019\ldots,
\quad\ell=.042805692777193\ldots,
\quad D=1.997517456956428\ldots
\tag{2}
\]
for the limits of \(e_0/A,L/A,d/A\).

We consider a complete correction of the form
\[
t_A\bigl(\rho_A^{\rm flat}+\eta_A\sigma_A\bigr),
\qquad t_A>0,
\tag{3}
\]
where the base response has complete ordinary scalar density one on \([g,bA)\), and \(\sigma_A\) is a three-form donor control supported above that interval. The relative coefficient \(\eta_A\) is unrestricted and may depend on \(A\). All responses in (3) have zero mean and threshold, and gap at least \(g\).

## Mean cancellation without modular norm ratios

Use the notation
\[
R_i(X)=P_{d+12i}(X)/P_d(X)
=\mathcal E_i(X^2)+X\mathcal O_i(X^2),
\]
and the Bézout pair
\[
\mathcal A\mathcal O_1+\mathcal B\mathcal O_2=1,
\quad\deg\mathcal A\le10,
\quad\deg\mathcal B\le4.
\]
For an effective profile \(Q\), the previous construction uses
\[
V(t)=\int_{-\infty}^{t}Q_{\rm odd}(s)\,ds,
\qquad \mathcal C=\mathcal E_1\mathcal A+\mathcal E_2\mathcal B,
\]
\[
\begin{aligned}
W_0&=Q_{\rm even}-\mathcal C(\partial_t^2)V,\\
W_1&=(4\pi e_0)^{12}\mathcal A(\partial_t^2)V,\\
W_2&=(4\pi e_0)^{24}\mathcal B(\partial_t^2)V.
\end{aligned}
\tag{4}
\]
Each window is even. Its modular mean is its form's positive modular integral times \(\int W_i(t)\cosh t\,dt\).

It is sufficient to impose
\[
\int Q(t)e^t\,dt=\int Q(t)e^{-t}\,dt=0.
\tag{5}
\]
Indeed these are exactly
\(\int Q_{\rm even}\cosh=0\) and
\(\int Q_{\rm odd}\sinh=0\). Integration by parts gives
\(\int V\cosh=-\int Q_{\rm odd}\sinh=0\). Since an even differential polynomial acts on \(\cosh t\) by evaluation at \(\partial_t^2=1\), all three windows in (4) then have zero mean separately.

A compact profile
\[
Q=(\partial_t^2-1)Z
\tag{6}
\]
automatically satisfies (5). This costs only two additional derivatives and preserves support. Thus no estimate of a ratio of Faber modular norms is needed for exact mean cancellation.

For the explicit odd control choose
\[
\varepsilon=.145,\qquad M=d+40,
\qquad Q_*(t)=t(1-t^2/\varepsilon^2)_+^M,
\]
\[
\boxed{\displaystyle
\overline Q(t)=
-\frac{(\partial_t^2-1)Q_*(t)}{1+6M/\varepsilon^2}.}
\tag{7}
\]
It is odd, satisfies (5), and has \(\overline Q'(0)=1\). Its compact even primitive is
\[
V_*(t)=-\frac{\varepsilon^2}{2(M+1)}
(1-t^2/\varepsilon^2)_+^{M+1},
\qquad
\overline V=
-\frac{(\partial_t^2-1)V_*}{1+6M/\varepsilon^2}.
\tag{8}
\]
Apply (4) with \(Q_{\rm even}=0\), \(V=\overline V\). This defines \(\sigma_A\). Its regularity exceeds the requirement for all three input derivative orders: the highest required derivative of \(V_*\) is \(d+34\), while its endpoint power is \(d+41\). Therefore all rows are ordinary measures, including the boost folds. All three means vanish exactly.

## A flat mean-zero base with a central void

The base response in (3) is specified explicitly so that the spinning packet below cannot be hidden by an unspecified completion. Put \(c=.18\), and define
\[
t_b=\frac12\log(bA/e_0),\qquad
t_c=\frac12\log(cA/e_0),\qquad -T<t_b<t_c<0.
\]
Let \(w_{\rm causal}\) be the exactly normalized causal scalar window
\[
w_{\rm causal}(t)=
\frac{2e_0(2\pi e_0)^d}{d!}
e^{2t}(1-e^{-2(t+T)})_+^d.
\tag{9}
\]
On the negative half-axis solve causally
\[
(\partial_t^2-1)Z_-(t)=w_{\rm causal}(t),
\qquad
Z_-(t)=\int_{-T}^{t}\sinh(t-s)w_{\rm causal}(s)\,ds.
\tag{10}
\]
Multiply \(Z_-\) by a cutoff equal to one for \(t\le t_b\) and zero for \(t\ge t_c\). For example, on the transition interval use the beta-polynomial cutoff
\[
\chi_H(x)=
\frac{\int_x^1z^H(1-z)^H\,dz}
{\int_0^1z^H(1-z)^H\,dz},
\quad x=(t-t_b)/(t_c-t_b),
\quad H=d+50,
\tag{11}
\]
extended by one and zero outside \([0,1]\). Reflect the resulting compact function evenly to obtain \(Z_{\rm flat}\), and set
\[
W_{\rm flat}=(\partial_t^2-1)Z_{\rm flat},
\qquad \rho_A^{\rm flat}=\rho_0[W_{\rm flat}].
\tag{12}
\]
The window is even, has the allowed \(C^{d-1,1}\) causal onset, and is regular enough elsewhere. Its mean is exactly zero by (6). Equations (9)–(10) retain complete scalar density one on \([g,bA)\); nonleading Fourier terms have not begun there.

The window vanishes on the central interval
\[
|t|<T_c:=\frac12\log(e_0/(cA)),
\qquad T_c\to .158839221603\ldots>\varepsilon.
\tag{13}
\]
Both (12) and the three-form control have complete bounds of the usual type \(\exp(CA+C\sqrt{AE})\), hence joint all-temperature absolute convergence. These bounds establish that (3) is a legal complete signed response; they are not used as an affordability assertion.

## Complete scalar normalization

Retain the positive old scalar test
\[
F_A(E)=E(e_0-E)^{d-2}\mathbf1_{[g,e_0]}(E),
\qquad \widetilde F_A=F_A-B_0^*F_A.
\tag{14}
\]
The preceding complete-row theorem gives
\[
(1-e^{-\delta A})F_A\le\widetilde F_A\le F_A,
\quad\delta>1.25,
\qquad
\int\widetilde F_A\,d\rho_{A,0}^{\rm flat}=0.
\tag{15}
\]
For the control width \(\varepsilon=.145\), the leading scalar response starts at
\[
e_0e^{-2\varepsilon}/A\to .185051708994\ldots,
\]
above the old adjoint support endpoint
\(c_Ke_0/A\to .183712059969\ldots\), where \(c_K=e_0/(e_0+2K)\).
The first nonleading scalar response starts at
\[
(e_0+2K)e^{-2\varepsilon}/A
\to .249111589774\ldots>u.
\tag{16}
\]
Thus all Fourier tails vanish on the old test support, and its adjoint correction vanishes on the control's leading response. The exact complete scalar moment is
\[
\boxed{\displaystyle
\mathfrak M_A:=\int\widetilde F_A\,d\sigma_{A,0}
=\frac{(d-2)!}{4(2\pi)^d e_0}>0.}
\tag{17}
\]
No mean correction is appended; (7) already makes every component mean zero and retains \(\overline Q'(0)=1\).

Define the weighted prefix size
\[
\mathfrak I_A=\int_g^{bA}\widetilde F_A(E)\,dE.
\]
Endpoint integration and Stirling's formula give
\[
\frac1A\log\frac{\mathfrak I_A}{\mathfrak M_A}
\longrightarrow
q_*:=D\left[1+\log\frac{2\pi(u-\kappa)}D\right]
=-.367343832005\ldots.
\tag{18}
\]
This is the physical normalization needed to change the old scalar moment by the size of the entire flat prefix. It is not an arbitrarily chosen unit coefficient of a window.

## An isolated negative spinning packet

Let \(a_{i,n}\) be the real Fourier coefficients of the three forms. The base first delayed coefficient is positive and has action
\[
a_{0,K}>0,
\qquad A^{-1}\log a_{0,K}\to\Phi
=.237651185007429\ldots.
\tag{19}
\]
Here the positive saddle solves
\(2D\sum_{n\ge1}\sigma_1(n)r^n=\ell\), with
\(r=.010386519522657\ldots\), and
\(\Phi=-2D\log V(r)-\ell\log r\).

Consider the first input in spin \(J=K\):
\[
e=e_0+K,\qquad
\Lambda=\sqrt{e^2-K^2},\qquad x=e/\Lambda,
\quad
\Lambda/A\to\Lambda_*:=\sqrt{u(u+2\ell)}
=.286938561363\ldots.
\tag{20}
\]
On its first boost branch write \(t=-\varepsilon+s\). The exact angular polynomial is defined by
\[
(-\partial_e)^nW(t)
=(2\Lambda)^{-n}\mathscr A_n(\partial_t,x)W(t),
\qquad \mathscr A_n(X,1)=P_n(X).
\]
It has leading coefficient one. The complete first-input kernel of the base-form part of the control is proportional to
\[
-\mathscr A_d(\partial_t,x)
\mathcal C(\partial_t^2)\overline V(t).
\tag{21}
\]
The other two forms have \(a_{1,K}=a_{2,K}=0\).

The highest coefficient of \(\mathcal C\) is positive:
\[
\mathcal C_{16}=\mathcal A_{10}+\mathcal B_4
\sim\beta d^{-30},
\qquad \beta=\frac{303485}{2^{61}}>0.
\tag{22}
\]
Here is an explicit way to determine the sign, beyond a coefficient upper bound. Let \(E(z),O(z)\) be the even and odd parts of \((X+2)^{12}\). The scaled Bézout coefficients satisfy
\[
d^{22}\mathcal B(d^2z)\to\mathfrak b(z),
\qquad d^{10}\mathcal A(d^2z)\to-2E(z)\mathfrak b(z).
\]
At the roots \(z_k=-4\tan^2(k\pi/12)\) of \(O\), adjacent-block expansion gives
\(\mathfrak b(z_k)=-[288(4-z_k)^{11}]^{-1}\).
Polynomial interpolation yields
\[
\mathfrak b(z)=
-\frac{
2731365z^4+199977180z^3+2860138320z^2
+11160302144z+10986694144}{9\cdot2^{61}}.
\tag{23}
\]
Thus \(\mathcal B_4\sim-\beta d^{-30}\),
\(\mathcal A_{10}\sim2\beta d^{-30}\), proving (22).

Take the microscopic interval
\[
d^{-4}\le s\le2d^{-4}.
\tag{24}
\]
Put \(P=M+1=d+41\) and \(J(t)=1-t^2/\varepsilon^2\). The unique highest derivative in (21) is
\[
-\mathcal C_{16}
\frac{\varepsilon^2}{2P(1+6M/\varepsilon^2)}
\partial_t^{d+34}J(t)^P.
\tag{25}
\]
On (24),
\[
\partial_t^{d+34}J(t)^P
=\left(\frac2\varepsilon\right)^P
\frac{P!}{7!}\,s^7\,[1+O(d^2s)]>0.
\tag{26}
\]
The sum of **all** lower terms in the angular and Bézout operators is only \(O(d^2s)=O(d^{-2})\) relative to (25). One direct bound uses
\[
\frac{\partial_t^{d+34-r}J^P}
{\partial_t^{d+34}J^P}
\le2s^r\frac{7!}{(7+r)!},
\]
the coefficient bounds
\(\mathcal C_j/\mathcal C_{16}=O(d^{32-2j})\), and
\(\mathscr A_d(R,x)/R^d\le\exp(Cd^2/R)\) at \(R=1/s\), obtained from the exact positive Legendre expansion of \(\mathscr A_d/P_d\). Therefore (21) is strictly negative throughout (24). This is a sign statement for the full kernel, not just its leading derivative.

Let \(\mathcal P_A\) be the corresponding physical energy interval in row \(J=K\), and define
\[
\mathfrak N_A=-\sigma_{A,K}(\mathcal P_A)>0.
\]
The interval has ordinary width of order \(A^{-3}\); this polynomial width does not change its mass action. Stirling's formula applied to (19), (25), and (26) gives
\[
\boxed{\displaystyle
\frac1A\log\mathfrak N_A\longrightarrow
n_*:=\Phi+D\left[\log\frac{D}{2\pi\Lambda_*\varepsilon}-1\right]
=2.302158917939\ldots.}
\tag{27}
\]

The packet is isolated in the **complete** candidate (3). Its shaped radius is
\[
R/A\to r_*:=b e^{2T-2\varepsilon}
=.215893660492\ldots.
\tag{28}
\]
The first base input sees the central void (13), so contributes zero there. The next possible base input in this spin has \((n,l)=(2K,K)\), and its minimum shaped radius tends to
\[
e^{-2T}
\frac{u+3\ell+\sqrt{(u+3\ell)^2-\ell^2}}2
=.227147001718\ldots>r_*.
\tag{29}
\]
The analogous next control input starts still later, at
\(.280226272404\ldots A\). The other two forms have no first input in row \(K\), and their later inputs cannot arrive earlier. The second boost branch is outside every window. Hence the complete base response is zero on \(\mathcal P_A\), and the complete control is strictly negative there.

## Exact coupled budget against the actual donor

Let \(\mu_A\) be the actual positive donor. Define its two reserve amounts by
\[
\mathfrak B_A=
\int_{bA}^{e_0}\widetilde F_A(E)\,d\mu_{A,0}(E),
\qquad
\mathfrak R_A=\mu_{A,K}(\mathcal P_A).
\tag{30}
\]
These are actual measure integrals, not a reference density presumed to be present.

Suppose the complete candidate
\(\mu_A+t_A(\rho_A^{\rm flat}+\eta_A\sigma_A)\)
is positive. Its scalar positivity outside the unchanged flat prefix gives, using (15) and (17),
\[
t_A\mathfrak I_A
\le\mathfrak B_A+t_A\eta_A\mathfrak M_A.
\]
Its positivity on the isolated negative spinning packet gives
\[
t_A\eta_A\mathfrak N_A\le\mathfrak R_A.
\tag{31}
\]
Both inequalities are valid without fixing \(\eta_A\) in advance, even if it is negative. Eliminating it gives the exact necessary budget
\[
\boxed{\displaystyle
t_A\le
\frac{\mathfrak B_A}{\mathfrak I_A}
+\frac{\mathfrak M_A\mathfrak R_A}
{\mathfrak I_A\mathfrak N_A}.}
\tag{32}
\]
This formulation keeps the scalar and spinning reserves correlated with the actual complete correction. It also specifies exactly when scalar positivity forces full moment-size control: if
\(t_A\mathfrak I_A/\mathfrak B_A\to\infty\), then (31) requires
\[
\eta_A\ge(1-o(1))\mathfrak I_A/\mathfrak M_A.
\tag{33}
\]
No lower bound for the actual source is assumed in deriving this condition.

For comparison with the current canonical-order donor, assume its ordinary scalar density satisfies
\(p_A(Az)\le\exp[(4\pi\sqrt z+o(1))A]\) uniformly for \(\kappa\le z\le u\), and its actual mass in \(\mathcal P_A\) is at most \(\exp[(4\pi\sqrt{r_*}+o(1))A]\). Then
\[
\limsup A^{-1}\log(\mathfrak B_A/\mathfrak I_A)
\le s_0:=4.663735655634\ldots,
\]
\[
\limsup A^{-1}\log\mathfrak R_A
\le r_{\rm res}:=4\pi\sqrt{r_*}
=5.838883484727\ldots.
\tag{34}
\]
The second term in (32) has action at most
\[
\boxed{\displaystyle
s_{\rm spin}=r_{\rm res}-q_*-n_*
=3.904068398793\ldots.}
\tag{35}
\]
Consequently (32) proves
\[
\limsup A^{-1}\log t_A\le\max(s_0,s_{\rm spin})=s_0.
\tag{36}
\]
Equivalently, if scalar positivity requires control at its full moment size because the proposed source rate exceeds \(s_0\), angular positivity simultaneously requires that rate to be at most \(3.904068398793\ldots\), a contradiction.

At the illustrative source-envelope rate \(5.219205700775\ldots\), the forced negative packet has an action exceeding its available canonical reserve by
\[
5.219205700775\ldots+q_*+n_*-r_{\rm res}
=1.315137301982\ldots.
\tag{37}
\]
This comparison says that the explicit family cannot guarantee repair at that envelope. It does not establish that the actual deficit has that rate.

## Information retained for another profile

Distinct delayed forms do not automatically cancel their first Fourier tails. For the same fixed saddle \(r\), put
\[
\chi=V(r)^{-24}/r=124.020019788\ldots,
\qquad Q_A=N+24K.
\]
For fixed \(i\in\{0,1,2\}\) and fixed nonnegative integer \(s\), coefficient extraction gives
\[
a_{i,K+i}=\chi^i a_{0,K}(1+O(A^{-1})),
\qquad
a_{i,K+i+s}
=a_{i,K+i}\frac{(-Q_A)^s}{s!}(1+O(A^{-1})).
\tag{38}
\]
These follow from the positive saddle for the first omitted coefficient; the adjacent output coefficients are generated by the same exponentially large term with fixed-order polynomial factors.

More generally, for an odd effective control \(Q_{\rm even}=0\), before any later input reaches a fixed row \(j\), its three first-input contributions are exactly
\[
\frac1{2(4\pi\Lambda_j)^d}
\left[
-a_{0,j}\mathscr A_d\mathcal C(\partial_t^2)
+a_{1,j}\left(\frac{e_0}{\Lambda_j}\right)^{12}
\mathscr A_{d+12}\mathcal A(\partial_t^2)
+a_{2,j}\left(\frac{e_0}{\Lambda_j}\right)^{24}
\mathscr A_{d+24}\mathcal B(\partial_t^2)
\right]V(t)
\tag{39}
\]
relative to \(d\omega_j\), on the first branch. Here
\(\Lambda_j=\sqrt{e_0(e_0+2j)}\),
\(x_j=(e_0+j)/\Lambda_j\), and every angular operator in (39) is evaluated at \((\partial_t,x_j)\). Formula (39), the mean conditions (5), and the actual-reserve inequality (32) remain available when choosing a different controlled profile.

The negative result applies to the polynomial control (7), the completion (12), and donors satisfying the stated reserve assumptions. It does not rule out all three-form profiles, a different completion with quantitatively controlled packet cancellation, or a smaller actual deficit. No improved extremal-gap coefficient is claimed.
