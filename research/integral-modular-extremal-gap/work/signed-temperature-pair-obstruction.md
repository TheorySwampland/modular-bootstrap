# A primary obstruction to a signed temperature pair

Date: 2026-10-23. Status: a fixed two-temperature repair of the raw compact inverse family cannot make its complete primary action nonnegative. This includes the vacuum-neutral pair and its fixed-multiplier variant with positive vacuum action. The proof controls the negative high-energy contribution and annihilates the entire raw residue ledger, without assuming a sign or dominance for any far residue.

The [entry](../ENTRY.md) was read in full. The actual raw negative primary and comparison phase are from [compact pole residue](compact-pole-residue.md). The new exact scalar input is [vacuum-neutral temperature pair](vacuum-neutral-temperature-pair.md). The transfer of the real-phase estimate below to the actual kernels, including both open endpoints, is proved in [signed thermal tail](signed-thermal-tail.md). No numerical producer, old certificate, or parameter scan was executed.

## Correction class and conclusion

Let \(a=(C-1)/12\), \(x=\Delta-a\), and use the normalized real crossing evaluations

\[
\mathcal E_t(F_\Delta)=\phi_x(t)
=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\qquad 0<t<1.
\tag{1}
\]

Their complete vacuum action is

\[
V_a(t)=e^{2\pi at}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2<0.
\tag{2}
\]

Fix \(0<t_2<t_1<1\) and \(\varkappa_T>0\), independently of \(C\). Put

\[
k_a=\frac{V_a(t_1)}{V_a(t_2)}>0,
\qquad
\mathcal D_C=\mathcal E_{t_1}-\varkappa_Tk_a\mathcal E_{t_2}.
\tag{3}
\]

The complete vacuum response is exactly

\[
\mathcal D_C(F_{\rm vac})=(1-\varkappa_T)V_a(t_1).
\tag{4}
\]

Thus \(\varkappa_T=1\) is neutral and \(\varkappa_T>1\) gives a positive vacuum response. Both null factors in (2) remain in the definition.

Take the raw complementary compact-inverse functional \(\Omega_C\) with \(A=744+i\), inverse multiplicity \(m_C=\lfloor\epsilon C\rfloor\), and a fixed finite positive numerator family, with the actual rounded measure \(\nu_C\) satisfying

\[
0\le N_C:=\nu_C(1)\le\frac1{700},
\qquad \operatorname{Re}B>8124,
\qquad |B|<23300.
\tag{5}
\]

Retain the actual HMR complementary kernels and their fixed allowed mixing parameter. Define

\[
\epsilon_C=\frac{m_C}{C},
\qquad n_C=N_C-\epsilon_C,
\qquad r_C=\frac18+3n_C.
\tag{6}
\]

For sufficiently small fixed \(\epsilon>0\) and all sufficiently large \(C\), **no real coefficient \(\lambda_C\)** makes
\(\Omega_C+\lambda_C\mathcal D_C\) nonnegative on the complete half-line \(\Delta\ge Cr_C+2\). The same conclusion holds for any proposed gap half-line containing the raw negative point supplied below. In particular this cannot repair the lower primary half-lines needed by the proposed compact-inverse improvement.

The charge threshold may depend on the fixed temperatures and \(\varkappa_T\). Charge-dependent temperatures, exponentially varying \(\varkappa_T\), general signed mixtures and simultaneous arbitrary complex-jet corrections are outside the statement.

## Exact scalar sign and tail

The scalar note proves that (3), acting on \(F_\Delta\), has exactly one zero in \(x\ge1/(4\pi)\) for all sufficiently large charges. It is positive below that zero and negative above it. Its limiting dimension is

\[
\mu_c=\frac{1+(t_1t_2)^{-1}}{12}>\frac16.
\tag{7}
\]

For all \(x>1/(4\pi)\), the elementary bound

\[
\mathcal D_C(F_\Delta)\le\phi_x(t_1)
\le e^{-2\pi t_1x}
\tag{8}
\]

holds. The exact vacuum ratio has leading rate

\[
\frac1C\log k_a
\longrightarrow
-\frac\pi6\left(\frac1{t_2}-\frac1{t_1}\right).
\tag{9}
\]

Choose the fixed far dimension

\[
\mu_2=\frac{1+t_2^{-2}}{12}>\mu_c.
\tag{10}
\]

Uniformly for \(\Delta/C\ge\mu_2\), including unbounded dimensions, the exact tail estimate is

\[
-\mathcal D_C(F_\Delta)
\ge\frac{\varkappa_Tk_a}{2}e^{-2\pi t_2(\Delta-a)}
\tag{11}
\]

once \(C\) is sufficiently large. No relative estimate at the transition zero is used.

## A global upper phase at the far dimension

Write \(z\in(0,1)\), \(s=z(1-z)\), and
\(t=K(1-z)/K(z)\). For a conjugate numerator pair define

\[
H_B(s)=\left|(1-s)^3-\frac{Bs^2}{256}\right|^2.
\tag{12}
\]

Remove only the common positive inverse normalization \(K_A^{m_C}\). The exact real exponential phase of the actual positive integral is

\[
\begin{aligned}
\Phi_C(\mu,z)&=k_C(t)-2\pi t(\mu-1/12),\\
k_C(t)&=-\left(\frac1{12}+6n_C\right)\log z
+\frac16\log(1-z)+16n_C\log2-\frac23\log2\\
&\hspace{1em}+\int\log H_B(s)\,d\nu_C(B)
-\epsilon_C\log H_A(s).
\end{aligned}
\tag{13}
\]

This follows from \(j=256(1-s)^3/s^2\), the actual signed-degree covariance and the character. No numerator potential is replaced by its limiting contact model. The two channels have the same leading phase; their fixed endpoint powers remain in their prefactors.

The elementary shape bounds needed on the whole real interval are

\[
\log H_B(s)<4,
\qquad -\log H_A(s)<3,
\qquad 0\le s\le\frac14.
\tag{14}
\]

For the first, \(|(1-s)^3-Bs^2/256|<1+23300/4096<7\). For the second, the real part of the expression for \(A=744+i\) decreases on this interval and is at least

\[
\left(1-\frac14\right)^3-\frac{93}{32}\left(\frac14\right)^2
=\frac{123}{512}.
\]

Its square is greater than \(1/18\), giving (14).

Let
\(k_0(t)=-(1/12)\log z+(1/6)\log(1-z)-(2/3)\log2\).
For \(0<t\le1\), the exact theta products, with \(Q=e^{-2\pi/t}\), give

\[
k_0(t)+\frac\pi{6t}
=\frac43\sum_{k\ge1}\log(1+Q^k)
-\frac23\sum_{k\ {\rm odd}}\log(1-Q^k)
\le\frac\pi6-\frac34\log2.
\tag{15}
\]

Every summand increases with \(t\); the endpoint value uses \(z=1/2\). The first sum is over **all** positive integers. Since \(-\log z\le\log2\), equations (13)–(15) yield

\[
k_C(t)+\frac\pi{6t}
\le\frac\pi6-\frac34\log2
+N_C(22\log2+4)+3\epsilon_C<.04
\tag{16}
\]

for \(N_C\le1/700\) and \(\epsilon_C\le1/1000\). At \(\mu=\mu_2\), the arithmetic-geometric mean inequality then gives
\(\Phi_C(\mu_2,z)<.04-\pi/(3t_2)\) on this part of the real interval.

For \(t\ge1\), put \(p=e^{-\pi t}\). The other theta product gives

\[
\begin{aligned}
k_0(t)={}&\frac{\pi t}{12}-\log2
-\frac23\sum_{n\ge1}\log(1+p^{2n})\\
&+\frac43\sum_{n\ge1}\log(1-p^{2n-1})
-\frac23\sum_{n\ge1}\log(1+p^{2n-1})
\le\frac{\pi t}{12}-\log2.
\end{aligned}
\tag{17}
\]

Moreover,

\[
-\log z=\pi t-4\log2+\mathfrak a(t),
\qquad
0<\mathfrak a(t)<\frac{8p}{1-p^2}<.35.
\tag{18}
\]

The last bound uses \(p\le e^{-\pi}<1/23\). Separating \(n_C=N_C-\epsilon_C\) in (13), and discarding only negative terms, gives

\[
k_C(t)\le
\left(\frac\pi{12}+6\pi N_C\right)t
-\log2+(6.1-8\log2)N_C
+(8\log2+3)\epsilon_C.
\tag{19}
\]

At \(\mu_2\), the coefficient of \(t\) in \(\Phi_C\) is negative. Its maximum on \(t\ge1\) is therefore bounded by the value of the right side at one. With \(u=1/t_2\ge1\), this implies

\[
\begin{aligned}
\Phi_C(\mu_2,z)+\frac\pi{3t_2}
\le{}&-\log2+\frac\pi4
+(6\pi+6.1-8\log2)N_C\\
&+(8\log2+3)\epsilon_C
-\frac\pi6(u-1)^2
<.13.
\end{aligned}
\tag{20}
\]

The last inequality holds at the stated mass bounds, even after dropping its final nonpositive term. Equations (16) and (20) prove the global cap

\[
\boxed{
\Phi_C(\mu_2,z)\le .13-\frac\pi{3t_2}
\qquad(0<z<1).
}
\tag{21}
\]

The [actual integral transfer](signed-thermal-tail.md) retains the complete finite-parameter HMR kernels and the endpoint character product. In the common positive normalization
\(b_C=X(d_0)K_A^{m_C}\), it gives

\[
\sum_{k=0}^1 I_{k,C}(\Delta)
\le b_C\exp\left[C\left(.13-\frac\pi{3t_2}+o(1)\right)\right]
\qquad(\Delta\ge\mu_2C).
\tag{22}
\]

Here \(I_{k,C}=\int_0^1Q_kf_\Delta\) is positive and decreases exactly with \(\Delta\). Thus the extension in (22) to the unbounded half-line does not require a new uniform saddle calculation. The polynomial normalization ratio of the two actual channels is retained.

## Cost forced by the raw negative primary

The compact-pole theorem supplies \(\Delta_C=Cr_C+\xi_C\), \(2\le\xi_C\le8\), such that

\[
M_C=-\Omega_C(F_{\Delta_C})>0,
\qquad
M_C\ge b_Ce^{C(P_C-\eta)},
\qquad
P_C=\operatorname{Re}\Psi_{r_C,\nu_C}(p_L).
\tag{23}
\]

For any fixed \(\eta>0\), this holds after choosing sufficiently small fixed inverse strength and then sufficiently large charge. The complete large-order residue amplitude and all other primary terms are included in this bound.

The same directed point-phase estimate, with \(r_{N_C}=1/8+3N_C\), gives

\[
P_C\ge-(1+8N_C)\log2+.0699
+6\pi\epsilon_C y_L,
\qquad y_L=\operatorname{Im}\tau(p_L)>0.
\tag{24}
\]

Consequently, for \(\epsilon_C\le10^{-5}\),

\[
\begin{aligned}
P_C+2\pi r_C
&\ge-\log2+\frac\pi4+.0699
+(6\pi-8\log2)N_C-6\pi\epsilon_C\\
&>.16.
\end{aligned}
\tag{25}
\]

At this primary, \(\mathcal D_C(F_{\Delta_C})>0\) for all large charges, because \(r_C<.130<\mu_c\). A repair must therefore have \(\lambda_C>0\). Equations (8) and (23) force

\[
\lambda_C\ge
b_C\exp\left[C\left(P_C+2\pi t_1(r_C-1/12)-\eta\right)\right].
\tag{26}
\]

The fixed positive contribution from \(\xi_C+1/12\) has only been discarded in writing this lower bound.

Since \(r_C-1/12<1/12\), the function
\(t_1(r_C-1/12)+(12t_1)^{-1}\) decreases on \(0<t_1\le1\). Thus

\[
P_C+2\pi\left[t_1(r_C-1/12)+\frac1{12t_1}\right]
\ge P_C+2\pi r_C>.16.
\tag{27}
\]

Combining (9), (11), and (26) on the interval

\[
\mathcal W_C=[\mu_2C,\mu_2C+7m_C]
\tag{28}
\]

shows, after taking \(\eta=10^{-3}\), decreasing the fixed inverse strength if necessary, and increasing \(C\), that

\[
\boxed{
-\lambda_C\mathcal D_C(F_\Delta)
\ge b_C\exp\left[C\left(.15-\frac\pi{3t_2}\right)\right]
\qquad(\Delta\in\mathcal W_C).
}
\tag{29}
\]

Indeed, the additional rate loss across the interval is at most
\(14\pi t_2\epsilon_C\le14\pi\times10^{-5}\). The fixed scalar factors and the convergence in (9) cost arbitrarily small further rate. The margin between (27) and (29) absorbs all these losses. The coefficient \(\lambda_C\) was not assumed to have a finite exponential rate.

## Exact elimination of the whole residue ledger

Above the real-integral convergence threshold, the raw action is exactly

\[
\Omega_C(F_\Delta)
=\sum_{k=0}^1c_{k,C}(\Delta)I_{k,C}(\Delta)
+\mathcal P_C(\Delta),
\qquad 0\le c_{k,C}(\Delta)\le2.
\tag{30}
\]

The three left poles are the entire primary residue set. At fixed charge their complete ledger has the form

\[
\mathcal P_C(\Delta)
=\operatorname{Re}\sum_{j=1}^3
e^{\alpha_j\Delta}P_{j,C}(\Delta),
\qquad
\alpha_j=2\pi i\tau(p_j),
\qquad \deg P_{j,C}<m_C.
\tag{31}
\]

This is exact for the order-\(m_C\) poles, with both actual complementary kernels already combined in the polynomials. No asymptotic residue replacement is used here.

Write \(\alpha_j=a_j+ib_j\), with \(b_j>0\), and define

\[
h_j=\frac\pi{b_j},
\qquad
\sigma_j=\frac{\delta_0+e^{-a_jh_j}\delta_{h_j}}
{1+e^{-a_jh_j}}.
\tag{32}
\]

The Laplace transform of this positive probability measure vanishes at \(\alpha_j\) and its conjugate. Therefore

\[
\sigma_C=\mathop{*}_{j=1}^3\sigma_j^{*m_C}
\tag{33}
\]

annihilates every polynomial-exponential term in (31): its transform has zeros of order at least \(m_C\). The old pole enclosure has \(\operatorname{Re}\tau(p_j)>.23\), so
\(\sum_jh_j<3/(2\times.23)<7\). The support of \(\sigma_C\) lies in \([0,7m_C]\), and

\[
\int\mathcal P_C(\mu_2C+s)\,d\sigma_C(s)=0.
\tag{34}
\]

This is the elementary positive annihilator also used in the [finite exponential-polynomial lemma](finite-exponential-polynomial-one-sided-observability.md). Here only exact vanishing is needed, so no coefficient-recovery estimate or restriction on the residue amplitudes enters.

By (22), the positive part of (30) is at most
\(b_C\exp[C(.14-\pi/(3t_2))]\) on \(\mathcal W_C\), for large charges. Equation (29) is strictly larger in magnitude and negative. Integrating the corrected action against \(\sigma_C\), equation (34) removes every raw residue and leaves a strictly negative answer. The action therefore cannot be nonnegative at all points of \(\mathcal W_C\). This proves the claimed primary obstruction.

## Scope and consequence

The signed pair escapes the earlier [positive-temperature vacuum cost](real-temperature-repair-obstruction.md): it can supply a positive vacuum response and a positive primary response throughout a macroscopic low interval. The present obstruction is different. Paying the raw negative primary forces a high-energy negative contribution that exceeds the complete positive real-integral budget; exact averaging prevents the raw residues from repairing it everywhere.

The result also survives addition of any convergent term
\(-\int_{(0,1)}\mathcal E_t\,d\eta_C(t)\) with \(\eta_C\ge0\), since its primary action is nonpositive for every \(x>1/(4\pi)\). It does not cover a general signed measure with additional positive-temperature components, temperatures that move with charge, or arbitrary complex jets. The [signed thermal feasibility interface](signed-thermal-feasibility.md) records exact amplitude conditions and a sufficient whole-half-line comparison for other base kernels; failure of that sufficient test alone is not the proof given here.

No physical upper bound changes. The genuine open direction is a larger correction class with a complete high-energy budget, rather than a local vacuum-neutral sign adjustment alone.
