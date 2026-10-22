# An angular cancellation and its remaining reserve cost

A correlated choice of three delayed forms cancels the entire first-input angular kernel in spin \(J=K\), while retaining a strictly positive **complete** old scalar moment. The cancellation is exact, preserves the gap and flat prefix, and has polynomial normalization cost. Every component has zero mean separately.

The remaining tail block nevertheless prevents this design from improving the current amplitude ceiling. For every real choice of its remaining Fourier parameter \(h_A\), at least one of the complete rows \(K+2,K+3\) has an isolated negative packet. The proof is uniform in \(h_A\), including unbounded and exponentially large choices. Its normalized action gives the same coupled reserve ceiling as before.

This result concerns the angular-cancelling window family and the explicit regular bump specified below. It does not prove an obstruction for arbitrary smooth three-form profiles. No upper envelope for the source is treated as an attained lower bound.

The [entry](../ENTRY.md) was reread in full. The [three-form synthesis](three-form-scalar-control.md), [complete reserve inequality](three-form-reserve-budget.md), and [old scalar test](causal-eta-window.md) are used as established results. The single `charge_difference` helper derived the angular recurrence, exact cancellation, and uniform remaining-tail estimate. Only this new note is written.

## Correlated form

Use the fixed parameters
\[
\kappa=.15,\quad b=.175,\quad T=1/4,
\quad e_0=N/12,\quad N=2m+1,
\quad g=e^{-2T}e_0,
\quad g/A\to\kappa,
\]
\[
K=L+1=
\left\lceil2e^{2T}A\bigl(b-\sqrt{b g/A}\bigr)\right\rceil,
\qquad d=m+12L,
\qquad Q=N+24K=2d+25.
\tag{1}
\]
The limiting constants remain
\[
u=.247308190605019\ldots,
\quad\ell=.042805692777193\ldots,
\quad D=1.997517456956428\ldots.
\tag{2}
\]
Let \(f_{N,L+i}\) denote the maximally delayed form of order \(d+12i\). Its leading coefficient is one and its first \(L+i\) subsequent coefficients vanish. Put
\[
a=a_{0,K}>0,
\qquad f_0=f_{N,L},
\]
and replace the higher forms by
\[
\boxed{\begin{aligned}
\widehat f_1&=f_{N,L+1}+a\,\eta^{Q},\\
\widehat f_2&=f_{N,L+2}
+a\,\eta^{Q}E_4^3+h_Aa\,\eta^{Q+24}.
\end{aligned}}
\tag{3}
\]
The added terms have exactly the required weights. Every form still has coefficient one at the same leading exponent and vanishes at Fourier indices \(1,\ldots,L\). Their first delayed coefficients now agree:
\[
\widehat a_{0,K}=
\widehat a_{1,K}=
\widehat a_{2,K}=a.
\tag{4}
\]
Thus all three can participate in the same first angular row, without allowing any nonleading response below \(R=bA\) under a width-\(T\) window. The parameter \(h_A\in\mathbb R\) is unrestricted.

## Exact angular recurrence

For a first input \((e,j)\), write
\[
\Lambda=\sqrt{e^2-j^2},\qquad x=e/\Lambda.
\]
On a boost branch define
\[
(-\partial_e)^nW(t)
=(2\Lambda)^{-n}\mathscr A_n(\partial_t,x)W(t).
\]
Besides the earlier differential recurrence, these polynomials satisfy the three-term identity
\[
\boxed{\displaystyle
\mathscr A_{n+2}(X,x)
=2(2n+1)x\,\mathscr A_{n+1}(X,x)
+(X^2-4n^2)\mathscr A_n(X,x).}
\tag{5}
\]
It follows by differentiating the hyperbolic-coordinate equation obeyed by the exponential test function. At \(x=1\), it reduces to the corresponding identity for \(P_n(X)\).

Fix the first delayed input
\[
j=K,\quad e=e_0+K,\quad
\Lambda_K=\sqrt{e_0(e_0+2K)},
\quad x_K=(e_0+K)/\Lambda_K.
\tag{6}
\]
Apply (5) for twelve and twenty-four steps to obtain even polynomials
\[
\begin{aligned}
\mathscr A_{d+12}&=\alpha_1(X^2)\mathscr A_d
+\beta_1(X^2)\mathscr A_{d+1},\\
\mathscr A_{d+24}&=\alpha_2(X^2)\mathscr A_d
+\beta_2(X^2)\mathscr A_{d+1}.
\end{aligned}
\tag{7}
\]
All angular polynomials in (7) are evaluated at \(x_K\). The degrees are respectively \((6,5)\) and \((12,11)\). No large resultant or high-degree division is needed: start with the coefficient pairs \((1,0)\), \((0,1)\), then use (5).

Set
\[
C_0=\alpha_1\beta_2-\alpha_2\beta_1,
\qquad C_1=-\beta_2,
\qquad C_2=\beta_1.
\tag{8}
\]
Then
\[
C_0(X^2)\mathscr A_d
+C_1(X^2)\mathscr A_{d+12}
+C_2(X^2)\mathscr A_{d+24}=0
\tag{9}
\]
as an exact polynomial identity. The degrees of \(C_0,C_1,C_2\) are at most \(17,11,5\).

## Window, mean, and scalar normalization

Choose
\[
\varepsilon=.145,\qquad M=d+40,
\quad Y(t)=(1-t^2/\varepsilon^2)_+^M,
\quad Z=(\partial_t^2-1)Y.
\tag{10}
\]
Use the even physical windows
\[
\boxed{\displaystyle
W_i=(4\pi\Lambda_K)^{12i}
C_i(\partial_t^2)Z,
\qquad i=0,1,2.}
\tag{11}
\]
Since \(\int Z\cosh t\,dt=0\), each window has zero mean separately. The highest derivative of \(Y\) required by the complete density is \(d+36\), below its endpoint power \(d+40\); all three responses are ordinary measures. Their support is at \(R\ge e_0e^{-2\varepsilon}>bA\), so they preserve the base gap and flat prefix.

By (4), the three first-input contributions in row \(K\) have the same coefficient and the same input \((e_0+K,K)\). Formula (11) supplies the precise physical factors needed for (9). Their sum is therefore zero for every point on either boost branch. This cancels the whole first-input kernel, rather than only its highest derivative or an endpoint packet. Later inputs in that row are not claimed to vanish.

To inspect the leading scalar response, write
\[
P_{d+12i}(X)/P_d(X)
=\mathcal E_i(X^2)+X\mathcal O_i(X^2),
\qquad r=(\Lambda_K/e_0)^{12}.
\]
Its effective profile is
\[
Q_{\rm eff}=
\left[C_0+rR_1C_1+r^2R_2C_2\right](\partial_t)Z,
\tag{12}
\]
where the polynomial substitutions are understood as above. Its odd part is
\[
\partial_t\,\mathcal T(\partial_t^2)Z,
\qquad
\mathcal T=-r\beta_2\mathcal O_1
+r^2\beta_1\mathcal O_2.
\tag{13}
\]
Let \(a_* =\log(\Lambda_K/e_0)\to .148632826840\ldots\). The recurrence gives
\[
\beta_1(0)\sim(2d)^{11}U_{11}(x_K),
\qquad
\beta_2(0)\sim(2d)^{23}U_{23}(x_K),
\]
where \(U_n\) is the Chebyshev polynomial of the second kind. Since
\(U_{23}(\cosh a_*)=2\cosh(12a_*)U_{11}(\cosh a_*)\),
\[
\mathcal T(0)
\sim12(r^2-1)U_{11}(x_K)(2d)^{34}>0.
\tag{14}
\]
Also
\[
Z''(0)=\frac{12M(M-1)}{\varepsilon^4}
+\frac{2M}{\varepsilon^2}>0.
\]
Every higher central derivative in
\(Q_{\rm eff}'(0)=\partial_t^2\mathcal T(\partial_t^2)Z(0)\)
is smaller than the leading term by a power of \(d\). Therefore
\[
\mathcal L_A:=Q_{\rm eff}'(0)
\sim\mathcal T(0)Z''(0)>0,
\qquad \mathcal L_A=\Theta(d^{36}).
\tag{15}
\]
Normalize all three windows by \(\mathcal L_A\), and call the resulting complete control \(\sigma_{A,h}\). All conversion and normalization factors are polynomial in \(A\). Before this normalization, the window operators have size at most \(O(d^{35})\) at derivative scale \(\partial_t=O(d)\); no exponential factor is hidden in (11).

The leading scalar response begins at \(.185051708994\ldots A\), above the old adjoint correction's support endpoint \(.183712059969\ldots A\). Every nonleading scalar response begins at \(.249111589774\ldots A>e_0\), independently of \(h_A\). Hence the old complete scalar test sees only the effective leading profile, exactly:
\[
\boxed{\displaystyle
\int\widetilde F_A\,d\sigma_{A,h,0}
=\mathfrak M_A:=\frac{(d-2)!}{4(2\pi)^d e_0}>0.}
\tag{16}
\]
This retains the useful scalar moment after exact angular cancellation and exact mean cancellation.

## The remaining first-tail block

Let \(a_{i,n}\) denote the coefficients of the correlated forms (3), and define
\[
g_{i,s}=a_{i,K+s}/a,
\qquad
z_s=\left(\frac{\Lambda_K}{\Lambda_{K+s}}\right)^{12}
=\left(1+\frac{24s}{Q}\right)^{-6}.
\tag{17}
\]
The last equality uses \(e_0+2K=Q/12\) and is exact.

The highest coefficients of the three angular syzygy polynomials are
\[
[z^{17}]C_0=12x_K(Q+10),
\quad [z^{11}]C_1=-24x_K(Q-2),
\quad [z^5]C_2=12x_K(Q-14).
\]
Thus, after division by \(12x_Ka\), the highest edge coefficient in row \(K+s\) is exactly
\[
\boxed{\displaystyle
E_s=(Q+10)g_{0,s}
-2(Q-2)z_sg_{1,s}
+(Q-14)z_s^2g_{2,s}.}
\tag{18}
\]
At \(s=0\), this is zero, consistent with the full cancellation (9).

For the fixed positive saddle \(r_0=.010386519522657\ldots\), put
\[
\chi=V(r_0)^{-24}/r_0=124.020019788\ldots,
\qquad J=U(r_0)\chi,
\quad U=E_4^3.
\]
For finite \(A\), use the exact quantities
\[
J_A=a_{0,K+1}/a+Q+720,
\qquad
\chi_A=a^{\rm max}_{1,K+1}/a,
\tag{19}
\]
where the superscript denotes the maximally delayed higher form before (3). They tend to \(J,\chi\). In particular,
\[
g_{0,1}=-Q-720+J_A,
\quad g_{1,1}=-Q+\chi_A,
\quad g_{2,1}=720-Q+h_A.
\]
There is a unique exact choice \(h_c(A)\) making \(E_1=0\); it is obtained directly from (18). Its expansion is
\[
h_c=2\chi_A-J_A
+\frac{-312J_A+312\chi_A+248832}{Q}
+o(Q^{-1}).
\tag{20}
\]

At that choice, the next two coefficients are
\[
E_2(h_c)=Q\Delta^2+o(Q),
\qquad
E_3(h_c)=-Q^2\Delta^2+o(Q^2),
\]
\[
\Delta=J-\chi-864,
\qquad \Delta^2=29880042.684\ldots>0.
\tag{21}
\]
The square is a consequence of correlated Fourier coefficients and the physical \(\Lambda_{K+s}\) factors; it is not obtained by treating the three tails independently.

For clarity, one derivation factors the common product \(V(q)^Q\) from the first tails. With \(v(q)=qV(q)^{24}\), their fixed-coefficient limiting prefactors are
\[
H_0=\frac1{U-Jv},\qquad
H_1=1+\frac{\chi v}{U-Jv},\qquad
H_2=U+h v+\frac{\chi^2v^2}{U-Jv}.
\tag{22}
\]
At the leading tuning \(h=2\chi-J\),
\[
H_0-2H_1+H_2
=\frac{[U-1+(\chi-J)v]^2}{U-Jv}.
\]
Expanding the exact weights in (18), rather than replacing them by \((1,-2,1)\), changes the resulting \(720\) to \(864\). More explicitly, for every fixed \(s\ge2\),
\[
E_s(h_c)=
\frac{(-1)^sQ^{s-1}}{(s-2)!}
(J-\chi-864)^2+o(Q^{s-1}),
\tag{23}
\]
which gives (21). Exact finite-\(A\) quantities (19) are used before taking these expansions.

The obstruction is uniform in **all real** \(h_A\). The exact slopes are
\[
B_s:=\partial_hE_s
=(Q-14)z_s^2[q^{s-1}]V(q)^{Q+24}.
\tag{24}
\]
For large \(A\), \(B_2<0\) and \(B_3>0\), and the \(h\)-independent combination satisfies
\[
B_3E_2-B_2E_3
=-\bigl(\Delta^2/2+o(1)\bigr)Q^4<0.
\tag{25}
\]
Both weights on the left are positive. Equivalently, with \(\eta=Q(h-h_c)\), one has the useful uniform bound
\[
\boxed{\displaystyle
\min\left\{E_2/Q,E_3/Q^2\right\}
\le-\frac{\Delta^2+|\eta|}{10}}
\tag{26}
\]
for every real \(h\), once \(A\) is sufficiently large. The limiting pair is
\((\Delta^2-\eta,-\Delta^2+\eta/2)\); the constant \(1/10\) leaves room for the uniform coefficient errors. Thus tuning the remaining form coefficient cannot remove both negative edges.

## From an edge coefficient to a complete negative measure

Use the left window coordinate \(t=-\varepsilon+s_{\rm edge}\), with
\[
d^{-8}\le s_{\rm edge}\le2d^{-8}.
\tag{27}
\]
The common highest derivative in the first-input kernels is \(Y^{(d+36)}\), which is positive there. Its remaining endpoint power is four. Every lower derivative is smaller by a power of \(s_{\rm edge}\), while all operator coefficients have only polynomial growth in \(d\).

The negative coefficient selected by (26) controls the full coefficient norm uniformly in \(h_A\). Therefore the sum of all lower terms is \(o(1)\) relative to the negative highest term on a possibly shortened interval of the same polynomial width. This makes at least one of the **full** first-input kernels in rows \(K+2,K+3\) negative. The argument remains valid when \(h_A\) grows exponentially; both the leading coefficient and the remainder bounds are affine in \(h_A\), and (26) controls their ratio.

Let \(j_A\in\{K+2,K+3\}\) be the selected row and \(\mathcal P_A\) its physical packet. After the scalar normalization (15),
\[
\mathfrak N_A:=-\sigma_{A,h,j_A}(\mathcal P_A)>0,
\]
\[
\boxed{\displaystyle
\liminf A^{-1}\log\mathfrak N_A
\ge n_*=
\Phi+D\left[\log\frac{D}{2\pi\Lambda_*\varepsilon}-1\right]
=2.302158917939\ldots.}
\tag{28}
\]
Here \(\Phi=.237651185007429\ldots\) is the action of \(a_{0,K}\), and
\(\Lambda_*=\sqrt{u(u+2\ell)}=.286938561363\ldots\).
The coefficient normalization, the fixed additional derivatives, the choice between two rows, and the ordinary packet width \(O(A^{-7})\) contribute only polynomial factors. Larger \(|h_A|\) can increase the cost, so a lower bound is the appropriate uniform statement.

Retain the explicit flat mean-zero base completion with scalar cutoff \(c=.18\) from the preceding note. Its central void is
\(|t|<.158839221603\ldots\), larger than \(\varepsilon\), so its first input is zero on these packets. The packets have
\[
R/A\to r_*=b e^{2T-2\varepsilon}
=.215893660492\ldots.
\tag{29}
\]
The first possible later base input has minimum shaped radius
\(.227147001718\ldots A+O(1)\), and every later control input starts beyond
\(.280226272404\ldots A+O(1)\). The second branch is outside the windows. Therefore the negative packet is isolated in the complete base-plus-control spectrum, not merely in a single summand of a row.

## Actual reserve ceiling

Consider
\[
\mu_A+t_A\bigl(\rho_A^{\rm flat}
+\theta_A\sigma_{A,h}\bigr),
\qquad t_A>0,
\tag{30}
\]
with arbitrary real \(h_A,\theta_A\). Here \(\mu_A\) is the actual positive donor, and the base has complete scalar density one on \([g,bA)\). Define
\[
\mathfrak I_A=\int_g^{bA}\widetilde F_A(E)\,dE,
\qquad
\mathfrak B_A=\int_{bA}^{e_0}\widetilde F_A\,d\mu_{A,0},
\qquad
\mathfrak R_A=\mu_{A,j_A}(\mathcal P_A).
\]
Using the exact positive moment (16) and the actual isolated negative mass (28), positivity of (30) gives
\[
t_A\mathfrak I_A
\le\mathfrak B_A+t_A\theta_A\mathfrak M_A,
\qquad
t_A\theta_A\mathfrak N_A\le\mathfrak R_A.
\]
Thus the exact necessary budget remains
\[
\boxed{\displaystyle
t_A\le\frac{\mathfrak B_A}{\mathfrak I_A}
+\frac{\mathfrak M_A\mathfrak R_A}
{\mathfrak I_A\mathfrak N_A}.}
\tag{31}
\]
This eliminates the freely chosen relative control amplitude and applies to every tail parameter \(h_A\).

Under the stated canonical-order upper bounds on the actual scalar donor and packet mass,
\[
\limsup A^{-1}\log(\mathfrak B_A/\mathfrak I_A)
\le4.663735655634\ldots,
\]
\[
\limsup A^{-1}\log\mathfrak R_A
\le4\pi\sqrt{r_*}=5.838883484727\ldots.
\]
The exact scalar normalization has
\[
\lim A^{-1}\log(\mathfrak I_A/\mathfrak M_A)
=-.367343832005\ldots.
\]
Consequently the second term in (31) has action at most
\[
5.838883484727\ldots
+ .367343832005\ldots
-2.302158917939\ldots
=3.904068398793\ldots,
\tag{32}
\]
and the whole family satisfies
\[
\boxed{\displaystyle
\limsup A^{-1}\log t_A
\le4.663735655634\ldots.}
\tag{33}
\]
The donor hypotheses mean an ordinary scalar density bounded uniformly by
\(\exp[(4\pi\sqrt z+o(1))A]\) at \(E=Az\), \(\kappa\le z\le u\), and actual packet mass bounded by
\(\exp[(4\pi\sqrt{r_*}+o(1))A]\).
No lower bound on the source is part of these hypotheses.

## Scope for a profile change

The exact recurrence (5), correlated forms (3), and syzygy (9) are constructive tools: they remove the whole first angular kernel while leaving useful scalar control. The negative result is the complete budget for the regular seed (10), uniformly over every remaining Fourier coefficient \(h_A\). It is stronger than a scan of particular choices of that coefficient.

The same ceiling extends to
\[
Y_A=p_A(t^2)(1-t^2/\varepsilon^2)_+^{d+C},
\qquad \deg p_A\le m_0,
\tag{34}
\]
for fixed \(m_0\) and fixed \(C\ge40\), with arbitrary real \(A\)-dependent coefficients, provided the scalar moment is positive before normalization. Here is the finite-dimensional argument, which avoids an unproved extension to arbitrary smooth profiles.

Put \(N_d=d+36\), \(F=Y_A^{(N_d)}\), and use the left endpoint coordinate \(s=t+\varepsilon\). On \([0,\delta]\), \(\delta=d^{-8}\), all lower endpoint jets vanish, so
\[
\|Y_A^{(N_d-r)}\|_{[0,\delta]}
\le\frac{\delta^r}{r!}\|F\|_{[0,\delta]}.
\tag{35}
\]
The scaled coefficient triple \((E_1,E_2/Q,E_3/Q^2)\) has both a positive and a negative member of magnitude at least \((\Delta^2+|\eta|)/10\). At a point where \(|F|\) is maximal, select the row whose coefficient has the opposite sign. All lower operator terms are only \(O(d^4\delta)\) of the negative leading term, uniformly in \(h_A\) and the coefficients of \(p_A\). Since \(\deg F=O(d)\), Markov's inequality supplies a same-sign interval of width at least \(c\delta/d^2\).

The first \(m_0+1\) endpoint coefficients of \(p_A(t^2)\) determine all of its coefficients by a fixed invertible triangular map. After multiplication by the common endpoint factor in (34), the corresponding derivatives of \(F\) are
\((2/\varepsilon)^{d+C}(d+C+k)!\), \(0\le k\le m_0\), times those data, through a polynomially conditioned triangular transform. The central scalar functional \(Q_{\rm eff}'(0)\) is a fixed-order, polynomial-in-\(d\) functional of the same coefficients. Applying Markov's inequality to these finitely many endpoint derivatives therefore gives
\[
\|F\|_{[0,\delta]}
\ge\operatorname{poly}(d)^{-1}
\left(\frac2\varepsilon\right)^d d!
\,|Q_{\rm eff}'(0)|.
\tag{36}
\]
After positive scalar normalization, the complete negative packet retains the lower action (28), now in one of \(K+1,K+2,K+3\). The same support separation and actual-reserve inequality prove (33) throughout the class (34).

This extension does not cover polynomial degrees or other profile complexity growing with \(A\), arbitrary smooth profiles flat to infinite order, or completions supplying quantitatively sufficient cancellation on the selected rows.

No affordable all-spin correction has been constructed. The new exact cancellation mechanism survives, but this correlated tail block still fails the actual reserve test. Further work must change the profile's exponential response or supply a complete cancellation of the remaining block; removing one first-input row alone is insufficient.
