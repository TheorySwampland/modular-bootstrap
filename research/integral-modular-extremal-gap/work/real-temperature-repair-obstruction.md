# Vacuum cost of a positive real-temperature repair

Date: 2026-10-22. Status: positive mixtures of real-temperature crossing evaluations cannot repair the raw compact inverse functional while retaining a positive complete vacuum action. The statement applies to the physical contact-derived numerator family and sufficiently small fixed inverse strength. It does not exclude signed evaluations, higher real-temperature derivatives, simultaneous arbitrary complex jets, or a changed mixed kernel.

The [entry](../ENTRY.md) was read in full. The only new scalar input is the exact [real-temperature vacuum ratio](real-temperature-vacuum-ratio.md). The raw primary saddle and pole orbit come from [compact pole residue](compact-pole-residue.md); the complete vacuum contour and real-path estimates are retained from [compact pole phase](compact-pole-phase.md) and [complete theta limit transfer](complete-theta-limit-transfer.md). No numerical producer, old certificate, or parameter scan was rerun.

## Positive evaluation and its exact cost

Write the central charge as \(C\), set \(a=(C-1)/12\), and let \(z_t\in(1/2,1)\) be the real point with \(-i\tau(z_t)=t\in(0,1)\). The character normalization

\[
A_C(z)=[256z(1-z)]^{-C/12}\eta(\tau(z))^{-2}
\tag{1}
\]

is positive at \(z_t\). Hence the normalized real crossing evaluation is

\[
\mathcal E_t(F_\Delta)
=A_C(z_t)^{-1}F_\Delta(z_t)
=\phi_x(t)
=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\qquad x=\Delta-a.
\tag{2}
\]

For the complete vacuum \(F_{\rm vac}=F_0-2F_1+F_2\), the same normalization gives

\[
\mathcal E_t(F_{\rm vac})=V_a(t)
=e^{2\pi at}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2.
\tag{3}
\]

The two null factors in (3) are retained. The companion lemma proves the exact pointwise inequality

\[
\boxed{
\phi_x(t)>0,
\qquad
-V_a(t)\ge c_0e^{2\pi\Delta}\phi_x(t),
\qquad
c_0=(1-e^{-2\pi})^2,
}
\tag{4}
\]

whenever \(a\ge x>1/(4\pi)\). It is uniform on the entire open interval \(0<t<1\), including temperatures depending on charge and approaching either endpoint.

Let \(\lambda_C\) be any positive Borel measure for which the proposed evaluation correction has finite primary and vacuum actions, and put

\[
\mathcal L_C(F)=\int_{(0,1)}\mathcal E_t(F)\,d\lambda_C(t).
\tag{5}
\]

The measure and its total mass may depend arbitrarily on \(C\). Tonelli's theorem applies to the nonnegative quantities in (4), giving

\[
\boxed{
-\mathcal L_C(F_{\rm vac})
\ge c_0e^{2\pi\Delta}\mathcal L_C(F_\Delta).
}
\tag{6}
\]

For a legal functional one additionally requires its usual spectral interchange. The obstruction below already holds at the level of the two finite actions in (6), so imposing interchange cannot evade it. An infinite negative vacuum action is not an admissible repair.

## An abstract repair criterion

Suppose a real functional \(\Omega_C\) has a primary dimension \(\Delta_C\) with

\[
M_C=-\Omega_C(F_{\Delta_C})>0,
\qquad
a\ge\Delta_C-a>\frac1{4\pi}.
\tag{7}
\]

If \(\Omega_C+\mathcal L_C\) is nonnegative at that primary, then
\(\mathcal L_C(F_{\Delta_C})\ge M_C\). Consequently

\[
(\Omega_C+\mathcal L_C)(F_{\rm vac})
\le |\Omega_C(F_{\rm vac})|-c_0e^{2\pi\Delta_C}M_C.
\tag{8}
\]

In particular, the strict inequality

\[
|\Omega_C(F_{\rm vac})|
<c_0e^{2\pi\Delta_C}M_C
\tag{9}
\]

precludes a positive complete vacuum action after any such repair. The orientation is the one required for spectral exclusion: nonnegative primary actions and a strictly positive complete vacuum action.

## Full raw compact action

Take the actual complementary functional \(\Omega_C=\omega_0+\omega_1\) with inverse pair \(A=744+i\), inverse multiplicity \(m_C=\lfloor\epsilon C\rfloor\), and the finite positive numerator obtained in the physical contact construction. In particular, its positive numerator measure \(\nu_C\), of mass \(N_C\), has

\[
0\le N_C\le\frac1{700},
\qquad \operatorname{Re}B>8124,
\qquad |B|<23300.
\tag{10}
\]

We retain the strict complete vacuum contour and negative-real margins of that construction. The support box (10) alone is not substituted for those contour hypotheses. Define the actual moving cusp threshold

\[
r_C=\frac18+3\left(N_C-\frac{m_C}{C}\right).
\tag{11}
\]

After decreasing the fixed upper bound on \(\epsilon\), we have \(.124\le r_C<.130\). The raw primary result supplies a point

\[
\Delta_C=Cr_C+\xi_C,
\qquad 2\le\xi_C\le8,
\qquad M_C=-\Omega_C(F_{\Delta_C})>0.
\tag{12}
\]

We need the size of this negative action and an upper bound for the full vacuum, rather than a vacuum sign guess.

Use the zero-inverse comparison phase, evaluated with the actual numerator data,

\[
\begin{aligned}
\Psi_{\mu,\nu_C}(z)={}&-
\left(\frac1{12}+2N_C\right)\log s
-\frac23\log2\\
&+\int\log[(j(z)-B)(j(z)-\overline B)]\,d\nu_C(B)
+2\pi i\tau(z)(\mu-1/12),
\qquad s=z(1-z).
\end{aligned}
\tag{13}
\]

Let \(p_L\) be the near-vertical left pole and \(p_R=1-\overline{p_L}\) its right mirror. Set

\[
P_C=\operatorname{Re}\Psi_{r_C,\nu_C}(p_L),
\qquad
R_C=\operatorname{Re}\Psi_{0,\nu_C}(p_R).
\tag{14}
\]

Any chosen positive multiplier normalization is common to both actions. It will be included in a positive factor \(b_C\), along with the common HMR normalization \(X_{d_0}\). The ratio \(X_{d_1}/X_{d_0}\to1\), so the second channel introduces no separate exponential scale.

For every sufficiently small fixed \(\eta>0\), the existing compact saddle and contour estimates imply, after choosing \(\epsilon>0\) sufficiently small and then \(C\) sufficiently large,

\[
\boxed{
M_C\ge b_Ce^{C(P_C-\eta)},
\qquad
|\Omega_C(F_{\rm vac})|\le b_Ce^{C(R_C+\eta)}.
}
\tag{15}
\]

Here is the full justification of the upper estimate, which does not require a new vacuum saddle calculation at a high-order pole.

* The three right poles are exactly the vacuum residue set. Their winding is minus one; the three left poles have winding zero. At zero inverse strength, the near-vertical right pole has a rate more than \(.30\) above the other two right poles.
* Choose disjoint fixed Cauchy circles around the right poles, all avoiding the opposite inverse factor and all on the actual character sheet. Their radii can first be made small enough that the real part of (13) differs from its center value by less than any prescribed small amount. Compactness and the numerator separation in (10) make this choice uniform over the retained physical family.
* On these circles the logarithm of the inverse multiplier is bounded. Its rate contribution is \(O(\epsilon)\), with the fixed circle radii included in the constant. Thus the Cauchy bound for every order-\(m_C\) residue is at most \(b_C\exp[C(R_C+o_{\epsilon\to0}(1)+o_{C\to\infty}(1))]\). This order of choices handles \(m_C\asymp C\); it never fixes the pole order during the large-charge limit.
* The complete vacuum contour lies below all six poles and remains separated from them. Its zero-inverse rate is at least \(.05979488071\) below \(R_C\). The retained complete vacuum angular bound controls the whole arc, and the negative-real bound controls the remaining real path. Their strict margins persist under the small inverse factor and the physical numerator perturbation. The accepted endpoint estimates integrate their prefactors with at most subexponential loss.
* At every residue and on the contour, the complete character combination is \(f_0(1-e^{2\pi i\tau})^2\). This is analytic on each chosen circle and nonzero at the poles. Bounding this full factor retains both null subtractions. Summing the finitely many residue and contour terms gives the second estimate in (15).

For the first estimate, the actual primary residue saddle action is
\(\Psi_{r_C,\nu_C}(p_L)-\epsilon_C\log\epsilon_C+O(\epsilon_C)\), with \(\epsilon_C=m_C/C\). Its complete complementary amplitude is nonzero, and changing \(\xi_C\) through \([2,8]\) supplies a negative real part of fixed fractional magnitude. The other residues and the complete positive-real cap are exponentially smaller. This is precisely the large-order saddle argument of the raw primary result. Its polynomial prefactor and the bounded shift \(\xi_C\) are absorbed in \(\eta\), proving the first estimate in (15).

## Strict primary-to-vacuum rate separation

The two near-vertical poles have equal \(|s|\), and their \(j\)-values are conjugates. The real numerator potential in (13) is therefore identical at the two poles, without any replacement of that potential by a model. Put

\[
y_L=\operatorname{Im}\tau(p_L),
\qquad y_R=\operatorname{Im}\tau(p_R).
\tag{16}
\]

The directed orbit enclosure gives
\(y_L=.973098508145\ldots\) and
\(y_R=.972765098665\ldots\). The exact phase difference is

\[
R_C-P_C
=2\pi\left[r_Cy_L-\frac{y_L-y_R}{12}\right].
\tag{17}
\]

In particular, the weaker outward inequalities \(y_L<.974\) and \(y_L>y_R\), together with \(r_C\ge.124\), already show

\[
\begin{aligned}
2\pi r_C-(R_C-P_C)
&=2\pi\left[r_C(1-y_L)+\frac{y_L-y_R}{12}\right]\\
&>2\pi(.124)(.026)>.02.
\end{aligned}
\tag{18}
\]

No new numerical isolation is needed for (18). Choose \(\eta<.004\) in (15), and then make the inverse strength sufficiently small for that estimate. Since \(\Delta_C=Cr_C+\xi_C\), the fixed shift only strengthens the following bound for all sufficiently large \(C\):

\[
\boxed{
\frac{|\Omega_C(F_{\rm vac})|}
{e^{2\pi\Delta_C}M_C}
\le e^{-.01C}.
}
\tag{19}
\]

Moreover, (11)–(12) give \(a\ge\Delta_C-a>1/(4\pi)\) at all sufficiently large charges, so the exact scalar ratio (4) applies at the actual negative primary.

Combining (8) and (19), any positive real-temperature mixture making the action nonnegative at \(\Delta_C\) has

\[
\boxed{
(\Omega_C+\mathcal L_C)(F_{\rm vac})
\le-(c_0-e^{-.01C})e^{2\pi\Delta_C}M_C<0.
}
\tag{20}
\]

Thus it cannot supply a spectral exclusion functional on any primary half-line containing this negative window.

## Scope

The [complex-jet order barrier](crossing-jet-order-barrier.md) and (20) concern different correction classes. The former controls arbitrary coefficients on the fixed nonreal pole orbit up to a small linear derivative order. The present theorem controls arbitrary positive measures over all real temperatures without a restriction on their number or concentration. It does not combine those freedoms: additional complex jets can change the vacuum-to-negative-primary ratio used in (19).

Signed real-temperature measures, unrestricted real-temperature derivatives, and the [mixed-kernel pole cancellation](mixed-kernel-pole-cancellation.md) remain outside this argument. No universal spectral bound changes, and no conclusion about the sharp constant follows from this method obstruction.
