# Residue obstruction for the compact inverse pole

Date: 2026-10-22. Status: a directed orbit calculation and an analytic large-charge obstruction for the prescribed inverse pair \(A=744+i\), on the actual bounded positive contact numerator class. The original meromorphic complementary pair has a negative primary action near its moving cusp threshold for every sufficiently large charge, whenever the inverse weight is sufficiently small and fixed. This does not exclude legal crossing-evaluation corrections or combinations of several families.

The [entry](../ENTRY.md) was reread in full. The [new fixed-pole producer](compact-pole-residue.py) and its [directed record](compact-pole-residue.json) use 256-bit Arb/Acb root isolation and elliptic evaluations. No older producer, contact solver, shape scan, or center retuning was run. An initial execution stopped at an overly coarse vacuum-height assertion; the completed evaluation retains the same pole and records that failed coarse condition explicitly.

The contour convention, actual HMR kernels, full Barnes amplitude, and legal-evaluation distinction are those of [meromorphic-kernel-residue.md](meromorphic-kernel-residue.md). The companion [compact-pole-phase.md](compact-pole-phase.md) supplies the full-radius signed-phase analysis. All statements here retain the residues of the actual contour functional.

## Uniform positive numerator class

Let \(\nu\) be a positive shape measure with mass \(N\), including a finite positive approximation to the optimized contact measure. Its roots \(B\) obey

\[
0\le N\le\frac1{700},\qquad
\operatorname{Re}B>8124,\qquad |B|<23300.
\tag{1}
\]

These are open support and mass bounds around the established complete-theta construction. Its angular phase, density coefficients, and individual root moments are not replaced by an ideal model.

With \(s=z(1-z)\), write the complete leading phase as

\[
\begin{aligned}
\Psi_{\mu,\nu}(z)={}&-
\left(\frac1{12}+2N\right)\log s
-\frac23\log2\\
&+\int\log[(j(z)-B)(j(z)-\overline B)]\,d\nu(B)
+2\pi i\tau(z)(\mu-1/12).
\end{aligned}
\tag{2}
\]

At the positive-base endpoint \(r_N=1/8+3N\), its cusp constant is

\[
C_N=-(1+8N)\log2.
\tag{3}
\]

Any fixed positive normalization of the numerator factors adds the same constant to the pole and cusp rates and cancels from their comparison.

## Exact algebraic orbit

For \(A=744+i\), the equation \(j(z)=A\) reduces to

\[
s^3+\left(-\frac3{32}+\frac{i}{256}\right)s^2+3s-1=0,
\qquad z=\frac{1\pm\sqrt{1-4s}}2.
\tag{4}
\]

The producer isolates the three roots of the exact cubic and obtains the six preimages. Conjugation supplies the other member of the inverse pair. For each upper-half-plane preimage it evaluates the actual selected-sheet parameter

\[
\tau(z)=i\frac{K(1-z)}{K(z)}.
\tag{5}
\]

The certified numerical inequalities below are rounded outward from the Acb enclosures. The following approximate table identifies the poles; its labels agree with the record.

| Index | \(j(z)\) | Approximate \(z\) | Approximate \(\tau(z)\) | Primary winding | Vacuum winding |
| --- | --- | --- | --- | --- | --- |
| 0 | \(744-i\) | \(-.538009850+.843782637i\) | \(.768947114+.972765099i\) | \(+1\) | \(0\) |
| 1 | \(744+i\) | \(-.537244954+.842583021i\) | \(.768867922+.973098508i\) | \(+1\) | \(0\) |
| 2 | \(744-i\) | \(.499768682+.274182988i\) | \(.231132078+.973098508i\) | \(+1\) | \(0\) |
| 3 | \(744+i\) | \(.500231318+.274182988i\) | \(.231052886+.972765099i\) | \(0\) | \(-1\) |
| 4 | \(744-i\) | \(1.537244954+.842583021i\) | \(.499888580+.632671514i\) | \(0\) | \(-1\) |
| 5 | \(744+i\) | \(1.538009850+.843782637i\) | \(.500111420+.632671514i\) | \(0\) | \(-1\) |

The displayed decimal table identifies the poles; the proof uses the full directed enclosures in the record.

For a horizontal contour of thermal height \(y_\Gamma>1/2\), the oriented cycle of the residue formula has winding

\[
\boxed{
n_\Gamma(z)=
\mathbf 1_{\{\operatorname{Re}z<1/2\}}
-\mathbf 1_{\{\operatorname{Im}\tau(z)>y_\Gamma\}}.
}
\tag{6}
\]

Indeed the endpoint cycle winds about the left upper half-plane, while the cap between the real axis and the finite arc maps to the part of the ideal thermal triangle above that horizontal line. Subtracting this cap gives (6). No pole lies on the relevant boundaries.

The reflected primary height near the optimized construction is above all six heights. Its endpoint deformation therefore has the three positive windings shown in the table. For the vacuum, take

\[
.89718\le v\le.89720.
\]

Monotonicity of \(K(1-v)/K(v)\), evaluated at these endpoints, gives

\[
.62908955041063295<y(v)<.62911543284277554.
\tag{7}
\]

Every upper pole is above (7). The smallest pole height exceeds
\(.63267151354409753\), giving separation

\[
\boxed{\operatorname{Im}\tau(z)-y(v)>.00355608070132199.}
\tag{8}
\]

The vacuum windings in the table follow. In particular, the three left poles are not the vacuum residue set. The old coarse interval \([.629,.64]\) contains two pole heights and cannot be used as a pole-free vacuum neighborhood.

## Pole action without density quadrature

At all six poles, the real part of the numerator integral in (2) is the same: \(j(z)\) equals \(A\) or \(\overline A\), and the numerator is a product of conjugate pairs. Thus any two orbit rates satisfy exactly

\[
\begin{aligned}
\operatorname{Re}[\Psi_{\mu,\nu}(z_i)-\Psi_{\mu,\nu}(z_j)]
={}&-\left(\frac1{12}+2N\right)
\log\frac{|s_i|}{|s_j|}\\
&-2\pi(\mu-1/12)
[\operatorname{Im}\tau_i-\operatorname{Im}\tau_j].
\end{aligned}
\tag{9}
\]

This retains the exact modular root map and the entire numerator measure. At \(\mu=r_N\), (9) is affine in \(N\), so the two endpoint masses in (1) rigorously cover the whole class.

For an absolute lower bound, (1) gives

\[
|A-B|>7380,\qquad |A-\overline B|>7380.
\tag{10}
\]

Consequently the pole-to-cusp gap is bounded below by

\[
\begin{aligned}
D_i(N)={}&\frac13\log2-\frac1{12}\log|s_i|
-\frac\pi{12}\operatorname{Im}\tau_i\\
&+N\left[
8\log2-2\log|s_i|+2\log7380
-6\pi\operatorname{Im}\tau_i\right].
\end{aligned}
\tag{11}
\]

The unique primary winner is index 2, denoted by \(z_L\). The directed inequalities are

\[
\boxed{
\operatorname{Re}\Psi_{r_N,\nu}(z_L)-C_N
>.06990811956,
}
\tag{12}
\]

\[
\boxed{
\operatorname{Re}[\Psi_{r_N,\nu}(z_L)-\Psi_{r_N,\nu}(z_i)]
>.14033455935\qquad(i=0,1).
}
\tag{13}
\]

Both hold uniformly under (1). The positive numerator does not destroy the pole gap; the coefficient of \(N\) in (11) at \(z_L\) is positive.

The record's `endpoint_gap_uniform` encloses the affine lower estimate \(D_i(N)\). Its lower endpoint certifies a lower bound for the true gap; its upper endpoint is not asserted to bound the true gap from above. The orbit comparisons (9) are exact and need no such qualification.

## Derivative and actual channel coefficient

Let \(K_z=K(z)\). The exact derivative at the positive-base endpoint is

\[
\Psi'_{r_N,\nu}(z)=d_0(z)+Nd_1(z)
+j'(z)\int\left[\frac1{j(z)-B}
+\frac1{j(z)-\overline B}\right]d\nu(B),
\]

\[
d_0=-\frac{1-2z}{12s}+\frac{\pi^2}{48sK_z^2},
\qquad
d_1=-\frac{2(1-2z)}s+\frac{3\pi^2}{2sK_z^2}.
\tag{14}
\]

Using (10), the producer certifies the uniform lower bound

\[
|\Psi'_{r_N,\nu}(z)|
\ge |d_0(z)|-\frac1{700}
\left[|d_1(z)|+\frac{2|j'(z)|}{7380}\right].
\tag{15}
\]

At the dominant pole and its near-vertical mirror \(z_R=1-\overline{z_L}\), this gives

\[
\boxed{
|\Psi'_{r_N,\nu}(z_L)|>.19041158233,
\qquad
|\Psi'_{r_N,\nu}(z_R)|>.19055165708.
}
\tag{16}
\]

For the actual mixed HMR kernel, the complete Barnes amplitude is

\[
\mathcal A_\gamma(z)=
-\frac{2z-1}{(\sqrt z\sqrt{z-1})^3}
\left[1-\frac{4\gamma(s+2)}s\right].
\tag{17}
\]

Both hypergeometric terms which contribute at order \(1/d\) in the alpha kernel are included in (17). The actual complementary sum multiplies it by
\(1+(256s)^{-1}\), since \(X_{d_1}/X_{d_0}\to1\).
For every \(0\le\gamma\le1/85\), the directed bounds at both near-vertical representatives are

\[
\left|1-\frac{4\gamma(s+2)}s\right|
\ge1-\frac4{85}\frac{|s+2|}{|s|}>.66350541129,
\]

\[
\left|1+\frac1{256s}\right|
\ge1-\frac1{256|s|}>.98798728500.
\tag{18}
\]

The remaining factors in (17) and the eta amplitude are nonzero there. Thus the full pair has a nonzero residue coefficient, with no channel cancellation.

For reference, a simple pole at \(z_L\), with \(j(z_L)=\overline A\), contributes

\[
\operatorname{Re}\left[
-\pi K_A\frac{s(z_L)^2\widehat R_k(z_L)}{j'(z_L)}
f_\Delta(z_L)\right]
\tag{19}
\]

on the primary cycle. This uses \(\overline A-A=-2i\) and winding \(+1\). At \(z_R\), \(A-\overline A=2i\) and the vacuum winding is \(-1\), producing the same displayed prefactor with \(z_L\) replaced by \(z_R\). Higher powers use the full Cauchy residue integral, not a simple-pole approximation.

## Whole positive-real cap

This needed global estimate follows from the actual support box. For a positive numerator shape \(B\),

\[
H_B(s)=\left|(1-s)^3-\frac{Bs^2}{256}\right|^2
\le\left(1+\frac{|B|s^2}{256}\right)^2,
\]

\[
\log H_B(s)
\le\frac{|B|s^2}{128}
\le\frac{23300}{864}[-\log(1-z)].
\tag{20}
\]

The last step uses \(-\log(1-z)\ge z\) and
\(z(1-z)^2\le4/27\).

The inverse shape has an additional exact simplification. Set \(u=1-z\) and \(s=zu\). Since \(\operatorname{Re}A/256=93/32\),

\[
\begin{aligned}
\operatorname{Re}\left[(1-s)^3-\frac{As^2}{256}\right]
&=(u+z^2)^3-\frac{93}{32}z^2u^2\\
&=u^3+\frac3{32}z^2u^2+3uz^4+z^6\ge u^3.
\end{aligned}
\tag{21}
\]

Therefore \(H_A(s)\ge(1-z)^6\), and the constant
\(L_A=\sup[-\log H_A]_+/[-\log(1-z)]\) equals six, its limit at zero.

For inverse strength \(\epsilon\), let the net mass be \(N-\epsilon\) and the moving threshold be
\(r=1/8+3(N-\epsilon)\).
The exact real-phase identity and the theta-product inequality
\(g(z)\le-\frac12\log(1-z)\) give

\[
\Phi^+_r(z)-C
\le\left[
\frac18-\left(3+\frac{23300}{864}\right)N-3\epsilon
\right]\log(1-z).
\tag{22}
\]

For \(N\le1/700\) and \(0<\epsilon\le1/1000\), the bracket exceeds \(.079\), hence \(1/16\). The entire positive real integral is thus controlled at the cusp exponential rate. A large interior positive real maximum cannot conceal the residue obstruction.

## Actual compact-pole negative window

Take any fixed finite positive numerator family satisfying (1), including a sufficiently fine positive-width approximation to the contact response. Give the inverse pair integer multiplicity \(m_-=\lfloor\epsilon C\rfloor\), with a sufficiently small fixed \(\epsilon>0\). Let the actual numerator mass at charge \(C\) be \(N_C\), and define

\[
r_C=\frac18+3\left(N_C-\frac{m_-}{C}\right),
\qquad d_k=Cr_C+\frac{3k}{2}.
\tag{23}
\]

There is a positive smallness threshold for \(\epsilon\), independent of sufficiently large \(C\), such that

\[
\boxed{
\text{for every sufficiently large }C,
\text{ some }\Delta_C\in[Cr_C+2,Cr_C+8]
\text{ has }\omega_0(F_{\Delta_C})+\omega_1(F_{\Delta_C})<0.
}
\tag{24}
\]

Here is the analytic passage from the directed inequalities to this conclusion. In the finite-charge asymptotics below, \(\epsilon\) and \(\nu\) denote the actual \(\epsilon_C=m_-/C\) and numerator measure \(\nu_C\); retaining these actual parameters includes the bounded exponential and phase shifts from integer rounding. They approach their fixed limiting data, and all strict bounds remain uniform. The two near-vertical conjugate poles are separated by more than \(.0004626\); a disk of radius \(10^{-4}\) about \(z_L\) isolates the primary pole and remains on the left of the original vertical line. The numerator support is uniformly separated from \(j(z_L)=744-i\), so its phase and all fixed derivatives are uniformly bounded on a smaller disk.

Remove the inverse pole from the leading phase:

\[
\Psi_\epsilon(z)=S_\epsilon(z)-\epsilon\log(z-z_L).
\]

Equation (16) and the analytic implicit function theorem give

\[
z_\epsilon=z_L+h_\epsilon,
\qquad h_\epsilon S_\epsilon'(z_L+h_\epsilon)=\epsilon,
\qquad h_\epsilon=\frac{\epsilon}{\Psi'_{r_N,\nu}(z_L)}+O(\epsilon^2).
\tag{25}
\]

The high-order residue action is

\[
\mathscr A_\epsilon
=S_\epsilon(z_\epsilon)-\epsilon\log h_\epsilon
=\Psi_{r_N,\nu}(z_L)-\epsilon\log\epsilon+O(\epsilon).
\tag{26}
\]

All smallness choices are made after fixing \(A\); the nearby conjugate pole is not ignored. The uniform support bounds make the error constants uniform over the positive numerator class.

On the Cauchy circle \(z=z_L+h_\epsilon e^{i\theta}\), the saddle is the unique global real-part maximum, with quadratic coefficient
\(D_\epsilon=\epsilon+h_\epsilon^2S_\epsilon''(z_\epsilon)=\epsilon+O(\epsilon^2)\).
The leading angular difference is \(\epsilon(\cos\theta-1)\), and \(\operatorname{Re}D_\epsilon>0\). This controls the full residue circle for the order \(m_-\sim\epsilon C\).

The uniform Barnes estimate on that fixed small circle supplies the actual amplitude (17)–(18). The residue has a nonzero leading factor proportional to

\[
\frac{X_{d_0}h_\epsilon}{\sqrt{2\pi C D_\epsilon}}
\mathcal A_\gamma(z_\epsilon)
\left[1+\frac1{256s(z_\epsilon)}\right]h_0(z_\epsilon)
e^{C\mathscr A_\epsilon}
e^{2\pi i\tau(z_\epsilon)\xi},
\quad \Delta=Cr_C+\xi.
\tag{27}
\]

This is a large-order contour estimate, not an expansion with the pole order held fixed.

The positive rate gaps (12)–(13) persist for sufficiently small \(\epsilon\). The other primary residues are bounded on their own fixed isolating circles. The global real cap (22), the accepted open-endpoint kernel estimate, and a fixed sufficiently small primary contour bound every non-residue term below the dominant rate in (27). The same finite-contour argument used in the preceding residue theorem applies, now with the actual compact-pole gaps.

Finally \(\operatorname{Re}\tau(z_\epsilon)\) remains in \((1/5,3/10)\). As \(\xi\) varies from two to eight, the phase of the last factor in (27) covers more than a complete period. One can therefore choose \(\xi_C\) making \(\operatorname{Re}(2\pi i\times\text{residue})\) negative by a fixed fraction of its magnitude. Every other contribution is exponentially smaller. This proves (24), with both complete real integrals convergent on the displayed window.

The sign assertion is uniform under sufficiently small changes of the positive numerator measure satisfying (1). In particular, the contact-response perturbation and finite positive approximation do not evade it merely by changing numerator coefficients within this box.

## Vacuum rate and retained null factor

The directed record also compares the actual pole phase with an upper bound for the complete positive-base vacuum saddle. For \(v\in[.897,.898]\), use
\(s_v\ge(.898)(.102)\), \(y\le.64\), and
\(|j(v)-B|\le j(v)+23300\).
At the near-vertical vacuum representative \(z_R\), this gives

\[
\operatorname{Re}\Psi_{0,\nu}(z_R)
-\Psi_{0,\nu}(v)>.05979488071.
\tag{28}
\]

The same common numerator potential permits exact orbit comparisons here. The two other vacuum residues, indices 4 and 5, have pointwise rates lower than that of \(z_R\) by more than \(.30\). The `vacuum_gap_uniform` entries in the record enclose affine lower estimates for (28), rather than full upper and lower enclosures for the individual true phases.

Equation (28) warns against treating the residues as a harmless vacuum prefactor. It is not, by itself, a theorem about the sign of the full high-order vacuum residue. The complete null factor must remain in its coefficient:

\[
f_0(z)-2f_1(z)+f_2(z)
=f_0(z)(1-e^{2\pi i\tau(z)})^2.
\tag{29}
\]

It is analytic and nonzero at every listed pole and at sufficiently close residue saddles; its derivatives are included in the Cauchy integral. It does not change the leading exponential comparison (28).

The whole orbit has height spread less than \(.340427<.341\). Equations (16) and (18) separately verify nonzero derivative and Barnes amplitude at both near-vertical representatives. These facts are available for a whole-principal-part relocation analysis, but no theorem excluding every legal evaluation correction is asserted here.

## Execution scope

The completed producer has status `PASS`. Exact complex polynomial coefficients are isolated by Acb, and every phase, derivative, support comparison and strict inequality uses ball arithmetic. Floating midpoints are used only to sort and name the finitely many poles; all claimed orderings are then checked by strict directed inequalities.

The first execution halted because two heights lie inside the previously convenient coarse interval \([.629,.64]\). The revised bookkeeping evaluates the actual fixed vacuum-parameter box and keeps `coarse_vacuum_box_avoids_poles: false` in the result. No pole, contact center, shape weight, or optimization parameter was changed, and no additional candidate was tested.

The original compact inverse family therefore has a concrete primary sign obstruction despite its strict reference-circle capacity gain. The established spectral upper bound is unchanged. A correction which preserves crossing must retain its complete modular orbit of evaluation terms, and a sum of meromorphic families must control their combined residues separately.
