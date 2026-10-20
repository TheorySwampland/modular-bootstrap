# Canonical capacity in an envelope at the target charge

An envelope with the target charge \(A>a\) makes the original input and sufficiently small boosts compact sampling functionals. In particular, their full angular smoothing error is \(O(m_2)\) in the new norm. The same argument does not make the target canonical budget compact.

A failure of positive canonical capacity has a precise alternative. Either its limiting test excludes positive canonical spectra at an interval of charges immediately below \(A\), or the obstruction converges in the new envelope norm to a nonzero nonnegative test with zero target budget. The second case has no escaping positive tail mass. Neither case has been excluded for the actual input. An exact linear modulus, stated below, identifies the remaining quantitative condition and also has a version that would retain an absolutely continuous density floor.

The [entry](../ENTRY.md) was reread in full. The signed representative and capacity theorem are accepted from [positive capacity](positive-capacity.md), and the analytic propagation argument is from [one-sided sampling](one-sided-sampling.md). The `physical_cell` helper supplied the subcritical sampling argument, uniform smaller-boost witness, and the common-prefix Abel construction. The envelope completion, explicit boundary alternative, and capacity modulus are assembled below. No independent review was performed.

## The target envelope

Fix a positive discrete canonical input \(\nu\) at \(a\ge100\), with shifted gap \(g_\nu>0\). Let \(w\) be an accepted even smooth boost density, positive near zero, and put
\[
\beta=\mathcal L_w\nu,\qquad
T_*=\operatorname*{ess\,sup}_{w(t)>0}|t|,\qquad
B=ae^{2T_*},\qquad
g=e^{-2T_*}g_\nu.
\tag{1}
\]
Choose
\[
a<A<B,\qquad
\Gamma_s=2\pi\sqrt s,\qquad
S(E,J)=\sqrt{E+J}+\sqrt{E-J}.
\tag{2}
\]
The interval in (2) allows \(A-a=o(a)\) when \(T_*=o(1)\). All constants below are for fixed input and parameters; no asymptotic uniformity is asserted.

Use the exactly canonical signed representative \(\xi_A=q_A\beta\) constructed in [positive capacity](positive-capacity.md). It has gap at least \(g\), a compact negative part, and a positive tail on every physical spin row after one finite onset. Its controlled edge replacement has the upper and lower bounds recorded in that note.

Write
\[
\mathcal N_A(f)=\int|f|\,d|\xi_A|.
\tag{3}
\]
To avoid making a finite support hole part of the capacity problem, choose a cutoff \(R\) beyond the onset, and add the finite positive measure
\[
d\sigma_J
=\mathbf 1_{\{\max(g,|J|)\le E\le R\}}\,d\omega_J,
\qquad
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}},
\quad d\omega_0=\frac{dE}{E}.
\tag{4}
\]
There are only finitely many rows in (4), and \(g>0\). Define
\[
\omega_A=|\xi_A|+\sigma,\qquad
\|f\|_A=\int|f|\,d\omega_A,
\qquad
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
\tag{5}
\]
The envelope is absolutely continuous, has all-temperature convergence, and has full support on \(\Omega_g\).

The compact evaluation bounds from the accepted analytic argument give
\[
\mathcal N_A(f)\le\|f\|_A\le C\mathcal N_A(f)
\tag{6}
\]
for every finite real angular crossing test. Indeed, \(\sigma\) is finite and compactly supported, while \(\sup_{\operatorname{supp}\sigma}|f|\le C_R\mathcal N_A(f)\). Thus filling the holes does not change the test-space completion up to equivalent norms.

For every fixed derivative order \(k\) and every \(\gamma<\Gamma_A\), the same fixed-cutoff reproducer and outward-interval propagation used in the preceding sampling note give
\[
|\partial_E^k f(E,J)|
\le C_{k,\gamma}\mathcal N_A(f)(1+E)^{p_k}e^{-\gamma S(E,J)}
\tag{7}
\]
above a finite cutoff, uniformly in spin. Compact derivative bounds hold on the remaining band. This uses the actual eventually positive canonical tail of \(\xi_A\), including its thin edge replacement. No positive canonical measure at \(A\) is presumed.

## What the charge margin makes compact

Fix
\[
0<t_0<\frac12\log(A/a).
\tag{8}
\]
Let \(L_t\) denote the physical Lorentz boost, including the branch compression used in the accepted construction. On each branch,
\[
S(E_t,J)\ge e^{-|t|}S(E,J),
\qquad
E_t\le e^{2|t|}E.
\tag{9}
\]
Choose
\[
\Gamma_a e^{t_0}<\gamma<\Gamma_A.
\tag{10}
\]
The actual input counting bound has exponent \(\Gamma_a\), while (7) evaluated at the boosted point has exponent at least \(\gamma e^{-t_0}>\Gamma_a\). Every fixed derivative with respect to \(t\) introduces only an additional polynomial in \(E\). Consequently, for each fixed \(k\),
\[
\sup_{|t|\le t_0}
\left|\int \partial_t^k(L_tf)\,d\nu\right|
\le C_{k,t_0}\mathcal N_A(f).
\tag{11}
\]
The same estimates give uniform tail convergence in (11), with a positive exponential margin in \(\sqrt E\).

Suppose \(f_n\) is bounded in \(\mathcal N_A\) and converges locally, with its energy derivatives, to \(F\). Then
\[
\int \partial_t^k(L_tf_n)\,d\nu
\longrightarrow
\int \partial_t^k(L_tF)\,d\nu
\tag{12}
\]
uniformly on every closed boost interval satisfying (8). Thus these are compact sampling functionals, not merely bounded ones.

For finite tests, exact boosted modularity identifies the pairing with the polar budget
\[
b_t(f):=-\langle f,L_tv_a\rangle
=\int L_tf\,d\nu.
\tag{13}
\]
Equations (11)–(12) extend this combined polar budget to the limit and justify each fixed Lorentz-generator pairing. They do not assert convergence of individual evaluations at negative energies without this extension.

There is a useful full-source estimate. If \(\widetilde w\) is any even probability density supported in \([-t_0,t_0]\), Taylor expansion, cancellation of its first moment, and (11) give
\[
\boxed{
|b_{\widetilde w}(f)-b_a(f)|
\le C_{A,t_0}m_2(\widetilde w)\mathcal N_A(f),
\qquad
m_2(\widetilde w)=\int t^2\widetilde w(t)\,dt.
}
\tag{14}
\]
This holds for every finite angular crossing combination, with one constant independent of that combination. The gap between the maximal boosted input exponent and \(\Gamma_A\) is essential. Equation (14) does not estimate \(b_A-b_a\) by a small quantity.

The function \(t\mapsto\int L_tF\,d\nu\) is \(C^\infty\) on the strict interval (8). Real analyticity of the infinite sum is not needed and is not claimed.

## A failed capacity sequence

The desired bounded positive capacity is
\[
\eta=h\omega_A,\qquad
0\le h\le M,\qquad
\int f\,d\eta=b_A(f)
\quad\text{for every finite physical test }f,
\tag{15}
\]
for some finite \(M\). By the accepted full capacity theorem, (15) is equivalent to
\[
b_A(f)\ge-M\int f_-\,d\omega_A
\tag{16}
\]
for all such \(f\); applying the inequality to \(-f\) supplies the upper side.

Let \(K=\operatorname{supp}\xi_A^-\). If no finite \(M\) works, choose tests \(f_n\), and rescale them so that
\[
\begin{gathered}
L(f_n):=\int_K(f_n)_+\,d\xi_A^-=1,\\
P(f_n):=\int(f_n)_+\,d\xi_A^+\le1,\qquad
\varepsilon_n:=\int(f_n)_-\,d\omega_A\longrightarrow0,\\
b_A(f_n)<0.
\end{gathered}
\tag{17}
\]
Here is the normalization explicitly. Starting with
\(b_A(f_n)<-n\varepsilon_n\), write
\[
b_A(f)=P(f)-L(f)-D(f),
\qquad
D(f)=\int f_-\,d\xi_A,
\qquad
|D(f)|\le\int f_-\,d\omega_A.
\tag{18}
\]
For \(n>1\), one has \(L(f_n)>0\). After division by \(L(f_n)\),
\(P(f_n)<1\) and \(\varepsilon_n\le1/(n-1)\).

Equations (17)–(18) imply
\[
\mathcal N_A(f_n)\le2+\varepsilon_n.
\tag{19}
\]
The analytic bounds therefore give a subsequence converging locally with all fixed derivatives to a row-analytic \(F\). Because \(\omega_A\) has full support, vanishing negative norm implies
\[
F\ge0\quad\text{on }\Omega_g,\qquad
\int_KF\,d\xi_A^-=1.
\tag{20}
\]
In particular, at least one row of \(F\) is nonzero. Fatou's lemma also gives
\[
P_\infty:=\int F\,d\xi_A^+\le1.
\tag{21}
\]
Thus the target pairing \(\int F\,d\xi_A=P_\infty-1\) is absolutely defined, even though compact convergence alone does not preserve it.

## The actual input detects every such limit

Choose a smooth even probability density \(w_0\), positive on a small interval and supported in
\[
[-t_0,t_0]\subset(-T_*,T_*),
\]
where \(w\) is positive and (8) holds. Put \(\beta_0=L_{w_0}\nu\). Its support lies in \(\Omega_g\).

For any limit in (20),
\[
G(t)=\int L_tF\,d\nu\ge0.
\tag{22}
\]
It is not identically zero. Every input row has unbounded support, by the accepted actual-input smoothing result. Choose an original atom in a row where \(F\) is nonzero. The value of that analytic row function along one boost orbit is a nonnegative analytic function of \(t\), and is not identically zero. It is positive except at isolated points and contributes positively to (22). In particular,
\[
b_{w_0}(F):=\int F\,d\beta_0>0.
\tag{23}
\]

This witness is uniform. Local limits of tests satisfying
\[
L(f)=1,\qquad P(f)\le2,\qquad
\int f_-\,d\omega_A\longrightarrow0
\]
form a compact set in the local analytic topology. The compact sampling result makes \(b_{w_0}\) continuous there, and (23) makes its minimum positive. Consequently there are fixed \(c,\varepsilon_0>0\) such that every finite test with
\[
L(f)=1,\qquad
P(f)\le2,\qquad
\int f_-\,d\omega_A\le\varepsilon_0
\tag{24}
\]
satisfies
\[
\boxed{b_{w_0}(f)\ge c.}
\tag{25}
\]
If the limiting set is empty, some sufficiently small \(\varepsilon_0\) makes (24) empty instead.

Equation (25) is a source-specific positive witness. It does not compare the sign of \(b_A(f)\) with that witness. Adding a sufficiently large multiple of \(\beta_0\) can compensate a compact negative band, but changes the polar source; no vanishing correction coefficient follows.

## The target budget as a left Abel limit

The lower-charge budget is compact for every \(s<A\). To see this without changing the prescribed prefix, fix a cutoff \(C\) used in the construction of \(\xi_A\), and define
\[
\xi_s
=\xi_A+(R_s-R_A)
+\operatorname{Repair}_C[(R_A-R_s)_{\le C}],
\qquad s<A.
\tag{26}
\]
The repair is the accepted homogeneous complete physical repair, including its direct prefix. Hence \(\xi_s\) is exactly canonical at \(s\), agrees with \(\xi_A\) on \(E\le C\), and retains gap \(g\). Positivity of \(\xi_s\) is not asserted.

The original construction of \(\xi_A\) writes \(\xi_A-R_A\) as a finite-band discrepancy, a polynomially bounded completed density, and direct thin-edge discrepancies. Set
\[
\Gamma=\Gamma_A,\qquad
\frac{\Gamma}{\sqrt2}<\vartheta<\frac{5\Gamma}{7},
\qquad
h_j=H e^{-(\Gamma-\vartheta)\sqrt{2j}}.
\tag{27}
\]
The direct edge discrepancy in row \(j\) has total variation at most
\[
Cj^{-1/2}
\exp\!\left(\frac{3\vartheta-\Gamma}{2}\sqrt{2j}\right).
\tag{28}
\]
The exponent in (28) is strictly below \(\Gamma\). Above \(C\), the remaining terms in (26) are \(R_s\) and polynomial completed responses. For \(s\) in a compact subset of \(s<A\), choose \(\gamma<\Gamma\) larger than both \(\Gamma_s\) and the exponent in (28). Equation (7) then gives uniform integrable tails. Therefore
\[
b_s(f_n)\longrightarrow
b_s^{\rm ext}(F):=\int F\,d\xi_s,
\qquad s<A.
\tag{29}
\]

There is also uniform domination as \(s\uparrow A\):
\[
|\xi_s|\le C\omega_A
\qquad(A-\delta\le s\le A)
\tag{30}
\]
for a fixed sufficiently small \(\delta>0\). The finite prefix and intermediate band are controlled by the filler in (4). The high-energy estimate includes the thin edge:

* Inside \(E-j\le h_j\), the canonical leading numerator of \(R_s\) is at most \(C h_j e^{\Gamma_s\sqrt{2j}}\), which is at most \(C e^{\vartheta\sqrt{2j}}\). This matches the retained lower numerator of \(\xi_A\). The remainder has a smaller exponent because \(\vartheta>\Gamma/\sqrt2\).
* Outside the replaced interval, the retained canonical leading density bounds \(R_s\) in absolute value uniformly for \(s\le A\). Polynomial completed responses are absorbed by the positive exponential tail.

The finite-band source in (26) varies continuously in \(s\), and its completed response has uniform polynomial bounds on this compact parameter interval. These observations prove (30) and almost-everywhere convergence \(\xi_s\to\xi_A\) in their densities. Since \(F\in L^1(\omega_A)\), dominated convergence gives
\[
\boxed{
\lim_{s\uparrow A}b_s^{\rm ext}(F)
=\int F\,d\xi_A=P_\infty-1.
}
\tag{31}
\]
This is a left Abel limit. It is not an interchange of the critical target budget with the original locally convergent sequence.

## The two possible boundary losses

Pass to a further subsequence so that \(P(f_n)\to P_*\le1\). By (18),
\[
\ell:=\lim_n b_A(f_n)=P_*-1\le0.
\]
The escaped positive target-weighted mass is
\[
e_\infty=P_*-P_\infty\ge0.
\]
Consequently
\[
\boxed{
\int F\,d\xi_A=\ell-e_\infty\le0.
}
\tag{32}
\]

If the right side is strictly negative, (31) implies
\[
b_s^{\rm ext}(F)<0
\quad\text{for every }s<A\text{ sufficiently close to }A.
\tag{33}
\]
There can be no positive canonical spectrum at any such \(s\), supported on \(\Omega_g\). Indeed, the actual positive canonical counting bound at charge \(s\), together with (7) at any \(\gamma\in(\Gamma_s,\Gamma_A)\), makes the pairing with that spectrum compact along \(f_n\). Exact crossing would identify its nonnegative integral against \(F\) with the negative number in (33).

This exclusion concerns all positive canonical measures with the prescribed gap, rather than only bounded multipliers of \(\omega_A\). It does not contradict the original input at \(a\): the excluded interval need not reach \(a\).

If instead
\[
\int F\,d\xi_A=0,
\tag{34}
\]
then (32) forces
\[
\ell=0,\qquad e_\infty=0,\qquad
P(f_n)\longrightarrow1=\int F\,d\xi_A^+.
\tag{35}
\]
The positive parts converge pointwise and have convergent integrals against \(\xi_A^+\). Scheffé's lemma gives convergence in that \(L^1\) norm. The negative parts have norm at most \(\varepsilon_n\), and convergence on the compact negative band and on \(\sigma\) is uniform. Hence
\[
\boxed{\|f_n-F\|_A\longrightarrow0.}
\tag{36}
\]
The remaining non-strict obstruction is therefore attained in the completion of the physical test space:
\[
F\ge0,\qquad
F\ne0,\qquad
b_A(F)=0,\qquad
b_{w_0}(F)>0.
\tag{37}
\]
The norm-continuous target budget is well-defined in (37). The smaller-boost witness survives in both alternatives, but its positive sign alone does not eliminate either one.

## The quantitative condition that would close capacity

The remaining condition can be tested entirely on finite physical functions. For
\[
L(f)=1,\qquad
P(f)\le2,\qquad
\varepsilon(f)=\int f_-\,d\omega_A,
\]
define the finite negative-band deficit
\[
d(f)=(1-P(f))_+.
\tag{38}
\]
Then bounded positive canonical capacity (15) holds if and only if there exist finite \(C\) and \(\varepsilon_0>0\) such that
\[
\boxed{
d(f)\le C\varepsilon(f)
\quad\text{whenever }
L(f)=1,\ P(f)\le2,\ \varepsilon(f)\le\varepsilon_0.
}
\tag{39}
\]

For necessity, (16) and (18) give
\[
1-P(f)\le(M+1)\varepsilon(f).
\]
For sufficiency, (39) and \(|D|\le\varepsilon\) give the lower capacity inequality on the normalized small-\(\varepsilon\) region. When \(P>2\) and \(\varepsilon<1\), the budget is positive. When \(\varepsilon\ge\min(\varepsilon_0,1)\), the elementary bound \(b_A(f)\ge-1-\varepsilon\) gives a finite multiple of \(-\varepsilon\). Homogeneity handles \(L>0\), and \(L=0\) gives \(b_A(f)\ge-\varepsilon\) directly. Applying the resulting inequality to \(-f\) proves both sides of full capacity.

Thus a modulus that merely tends to zero is insufficient: its negative-band deficit must be at most linear in the negative envelope mass. Equations (25) and (32) describe the actual input witness and the possible boundary loss, but do not prove this linear estimate.

There is a precise version retaining a density reserve. Fix \(0<r<1\), and replace the signed representative in this criterion by
\[
\xi_A^{(r)}=\xi_A-r\omega_A.
\tag{40}
\]
It has a compact negative part and an eventually positive tail \((1-r)\xi_A\). If the corresponding finite-band linear condition is proved, the capacity theorem gives
\[
b_A(f)-r\int f\,d\omega_A
=\int f\,d\lambda,\qquad
0\le\lambda\le M\omega_A.
\]
Then
\[
\boxed{
\eta=r\omega_A+\lambda,\qquad
r\omega_A\le\eta\le(r+M)\omega_A
}
\tag{41}
\]
is exactly canonical and retains an explicit absolutely continuous reserve. Conversely, such a two-sided representation supplies the same one-sided inequality and hence the corresponding linear modulus.

Neither (39) nor its reserve version is established here. The charge margin now controls the actual input and its smaller boosts, including their full \(O(m_2)\) smoothing source. The missing step is a target-charge comparison at the finite negative band that is strong enough to force the linear modulus, or an argument excluding the attained zero-budget alternative.
