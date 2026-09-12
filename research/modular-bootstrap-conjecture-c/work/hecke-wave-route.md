# Ordinary primary measure and the cuspidal Hecke wave

Date: 12 September 2026. Scope: [Conjecture C and the full torus spectrum class](../input/statement.md). This note applies the known Lindenstrauss–Venkatesh Hecke–wave annihilator to actual primary spectral measures. It derives an ordinary-measure transport formula and a necessary nonzero low-spin cuspidal defect, valid for every fully modular high-gap spectrum, including the discrete integer class. No positive reference with a gap above the threshold is constructed, and no such reference is excluded.

## Baseline

Take \(c>25\), which suffices for the asymptotic question, and put

\[
a=(c-1)/12,\quad E=\Delta-a,\quad F=\sqrt y|\eta|^2Z,
\quad \mathscr D=-y^2(\partial_x^2+\partial_y^2).
\]

Let \(F_{\rm MWK}\) be the usual Keller–Maloney regularized completion of the exact Virasoro vacuum. Its induced scalar measure has atom \(-6\delta_0\), its scalar continuum is regular at zero, and its nonzero-spin induced measures are supported on \(E\ge |j|\). Use the fixed modular theta function

\[
\Theta(\tau)=\sqrt y\sum_{m,n\in\mathbb Z}
e^{-\pi y(m^2+n^2)+2\pi i mnx},\qquad
B=F_{\rm MWK}+6\Theta.
\tag{1}
\]

This is a fixed subtraction, not a search over theta parameters. The theta measure has \(E=(m^2+n^2)/2\), \(j=mn\), so it contributes one scalar atom at zero. Consequently \(B\) has the prescribed unit vacuum and no primary atom at \(E=0\). Its scalar continuum is the MWK one, with added scalar atoms of multiplicity \(24\) at \(E=n^2/2\), \(n\ge1\). The baseline is signed and is not asserted positive.

For a positive modular target with gap \(\Delta\ge a+b\), \(b>0\), set

\[
U=F_{\rm target}-B.
\tag{2}
\]

The complete vacuum cancels. The target contribution at the cusp is \(O(\sqrt y e^{-2\pi by})\); the baseline's scalar continuum is \(O(y^{-1/2})\), and the remaining terms decay exponentially. Thus \(U\in L^2(\mathcal F,dx\,dy/y^2)\). The ordinary signed inverse measures of the MWK completion have local finite variation and absolute thermal convergence, as the following argument verifies without a conjectural uniform bound on Kloosterman zeta values.

For nonzero spin \(j\), separate the regularized zeroth-order coefficient \(q^{(0)}_j\) from the induced continuum. Its exact expression is given in (18a). The remaining density \(r^{(\ge1)}_j\) is obtained by subtracting one from every cosh product in the denominator sum. For fixed \(a>2\), the elementary Kloosterman estimate \(|S(j,J;s)|/s\le1\) and the bound on each cosh product minus one give

\[
|r^{(\ge1)}_j(E)|
\le \frac{C_a E e^{C_a\sqrt E}}{\sqrt{E^2-j^2}},
\qquad E>|j|.
\tag{2a}
\]

The denominator sum uses \(\sum_s s^{-2}<\infty\), uniformly in \(j\). At any fixed \(y>0\), absorb \(E e^{C_a\sqrt E}\) into half the thermal exponential; the resulting integral is bounded by a constant times \(K_0(\pi |j|y)\), summable over all \(j\ne0\). Every derivative of the Fourier–Laplace function only adds polynomial energy or spin factors and is handled in the same way. This part therefore defines a smooth periodic function with absolute thermal variation at every temperature. The scalar continuum has regular behavior at zero and at most \(e^{C_a\sqrt E}\) times polynomial growth at infinity, so it also has absolute thermal convergence.

Subtract these functions and the known vacuum from the smooth regularized \(F_{\rm MWK}\). The remainder \(R\) is smooth and periodic, with Fourier coefficients

\[
R_j(y)=q^{(0)}_j\sqrt y\,K_0(2\pi|j|y),\qquad j\ne0.
\tag{2b}
\]

At any chosen height \(y_0>0\), boundedness of \(R(x+iy_0)\) and the positive \(K_0\) asymptotic imply

\[
|q^{(0)}_j|\le C_{y_0}\sqrt{|j|}\,e^{2\pi |j|y_0}.
\tag{2c}
\]

For the desired temperature \(y\), choose \(y_0=y/2\). Then

\[
\sum_{j\ne0}|q^{(0)}_j|K_0(2\pi|j|y)<\infty.
\tag{2d}
\]

This is exactly the total thermal variation of the zeroth-order inverse densities. It also gives their smooth convergence after any fixed derivative by choosing a smaller \(y_0\) if necessary. Together with (2a) and the explicit theta sum, it proves the required measure and cusp properties of \(B\). The target hypotheses supply the corresponding properties for its positive measures, hence also for their differences.

This subtraction is needed at the DPU threshold. On its allowed charges \(c=48k+1\), the Di Ubaldo–Perlmutter reference has scalar threshold multiplicity \(N_0=-6+8d(j_*)\) and multiplicity two at each of \(j=\pm j_*\), where \(j_*=a/4=k\). Therefore \(F_{\rm target}-F_{\rm DPU}\) has leading cusp term \(-\sqrt y[N_0+4\cos(2\pi j_*x)]\) and truncated squared norm \((N_0^2+8)\log Y+o(\log Y)\). It is not an ordinary \(L^2\) correction. Equation (1) removes this issue without using a nonanalytic cutoff. DPU's Appendix C explicitly uses a regulator for its spectral formula; its threshold formula should not be interpreted as an ordinary square-integrable expansion.

## Bounded operator

The annihilator below is established in [Lindenstrauss–Venkatesh, arXiv:math/0503724v1, 31 March 2005, §2, Proposition 1 and Corollary 1](https://arxiv.org/html/math/0503724v1#S2). Its explicit wave form, finite propagation interpretation and norm bound appear in [Booker–Strömbergsson–Venkatesh, *Effective computation of Maass cusp forms*, §3.1, proof of Lemma 1, equations (20)–(22), author PDF pages 11–12](https://math.stanford.edu/~akshay/research/bsv.pdf). Our sign convention is the negative of their displayed operator. The LV model quotient also identifies reflection; the explicit eigenvalue argument below applies on the full \(PSL(2,\mathbb Z)\) quotient and imposes no parity restriction.

For a prime \(p\), normalize the Hecke operator by

\[
T_p f(\tau)=p^{-1/2}\left[f(p\tau)+\sum_{r=0}^{p-1}f((\tau+r)/p)\right].
\]

Define

\[
\mathcal A_p=T_p-2\cos\!\left(\log p\sqrt{\mathscr D-1/4}\right).
\tag{3}
\]

The cosine is defined by the entire function of \(\mathscr D-1/4\), including its negative constant eigenvalue. On \(\mathcal E_{1/2+it}\), both terms have eigenvalue \(p^{it}+p^{-it}\). On constants, both have eigenvalue \(\sqrt p+1/\sqrt p\). Hence

\[
V=\mathcal A_pU
\tag{4}
\]

is purely cuspidal. If \(\Pi_{\rm cusp}\) denotes the orthogonal projection onto the cuspidal subspace, then

\[
\mathcal A_pU=\mathcal A_p\Pi_{\rm cusp}U,\qquad
\|V\|_2\le 2(\sqrt p+1/\sqrt p)\|\Pi_{\rm cusp}U\|_2.
\tag{5}
\]

In a simultaneous Hecke–Laplacian cusp basis the multiplier is

\[
\lambda_n(p)-2\cos(t_n\log p),\qquad
\mathscr D\phi_n=(1/4+t_n^2)\phi_n.
\tag{6}
\]

No parity or simplicity of the Laplacian spectrum is assumed. Possible imaginary \(t_n\) may be handled by the same entire cosine.

## Exact measure transport

Assume now \(b>p\). The actual spin-one and spin-\(p\) measures of \(U\), denoted \(\mu_1\) and \(\mu_p\), are supported on \(E\ge1\) and \(E\ge p\), respectively. Let \(Q_j\) be the even measure on \(\mathbb R\) lifting \(\mu_j\) under \(E=j\cosh u\): an atom away from zero splits equally between the two inverse images, while an atom at \(E=j\) stays at \(u=0\). Then

\[
k_j(y):=U_j(y)/\sqrt y
=\int_{\mathbb R}e^{-2\pi j y\cosh u}\,dQ_j(u).
\tag{7}
\]

These measures need not be tempered. The argument below uses only their absolute thermal convergence. Thermal moment bounds for the target, together with the baseline's regular scalar continuum at zero and exponential nonzero-spin cusp decay, also give \(U\in\bigcap_{m\ge0}\operatorname{Dom}\mathscr D^m\): each fixed differential order only adds polynomial energy and spin factors, while the scalar cusp behavior remains \(O(y^{-1/2})\). The spectral wave is therefore smooth, and Fourier extraction gives its ordinary local Cauchy problem.

With \(v=\log y\) and \(\widetilde k_j(v)=k_j(e^v)\),

\[
(\mathscr D-1/4)(\sqrt y\,\widetilde k_j(\log y)e^{2\pi ijx})
=\sqrt y e^{2\pi ijx}
\left[-\partial_v^2+(2\pi j e^v)^2\right]\widetilde k_j(v).
\tag{8}
\]

For \(K(v,u)=e^{-2\pi e^v\cosh u}\), the spin-one operator satisfies

\[
\left[-\partial_v^2+(2\pi e^v)^2\right]K=-\partial_u^2K.
\tag{9}
\]

Consequently the function

\[
k_t(v)=\int K(v,u)\,d(\tau_tQ_1+\tau_{-t}Q_1)(u)
\tag{10}
\]

solves the one-dimensional wave equation with potential in (8), with initial data \(2\widetilde k_1\) and zero time derivative. Here \(\tau_t\) denotes translation of a measure by \(t\). On compact \(v,t\) sets, \(\cosh(u\pm t)\ge e^{-|t|}\cosh u\); every derivative is bounded by a polynomial in \(\cosh u\) times a thermally integrable exponential. Thus all differentiations in (10) are justified. Local uniqueness and domain of dependence for this smooth wave equation identify it with the spin-one Fourier coefficient of \(2\cos(t\sqrt{\mathscr D-1/4})U\), divided by \(\sqrt y\). This does not exchange a Maass series with an inverse Laplace transform.

Direct Fourier extraction from the Hecke definition gives

\[
(T_pU)_1(y)=\sqrt p\,U_p(y/p).
\tag{11}
\]

Putting \(L=\log p\), (4), (10), and (11) give the exact ordinary-measure identity

\[
\boxed{
\frac{V_1(pY)}{\sqrt{pY}}
=\int_{\mathbb R}e^{-2\pi pY\cosh u}\,
d\bigl[Q_p-\tau_LQ_1-\tau_{-L}Q_1\bigr]\!(u).
}
\tag{12}
\]

Laplace uniqueness makes this a statement about the actual signed measure. The transformed measure retains absolute convergence at every temperature because the translations are finite.

There is an equivalent formula directly in energy. Define, for \(E\ge1\),

\[
\Phi_{p,\pm}(E)=\frac{(p^2+1)E\pm(p^2-1)\sqrt{E^2-1}}2.
\tag{12a}
\]

Writing \(\nu_j=\mu_{{\rm target},j}-\mu_{B,j}\), equation (12) becomes

\[
\frac{V_1(pY)}{\sqrt{pY}}
=\int e^{-2\pi YE}\,
d\left[\nu_p-(\Phi_{p,+})_*\nu_1-(\Phi_{p,-})_*\nu_1\right]\!(E).
\tag{12b}
\]

The height on the left is \(pY\). Accordingly, the energy \(E\) on the right is \(p\) times the actual shifted spin-one energy in the Fourier coefficient of \(V\). This scaling leaves its rapidity \(u\) unchanged and matches the target's spin-\(p\) energy in the transport formula.

Both branches preserve a lower energy bound because

\[
\Phi_{p,-}(E)=E+\frac{p^2-1}{2(E+\sqrt{E^2-1})}\ge E,
\qquad \Phi_{p,+}(E)\ge\Phi_{p,-}(E).
\tag{12c}
\]

The maps are proper by (12c), so they also preserve local finiteness and absolute thermal convergence. The minus branch need not be monotone: it attains its minimum \(p\) at \(E=(p+p^{-1})/2\). The pushforward statement requires no monotonicity. In the exact integer target class,

\[
\mu_{{\rm target},p}
-(\Phi_{p,+})_*\mu_{{\rm target},1}
-(\Phi_{p,-})_*\mu_{{\rm target},1}
\tag{12d}
\]

is a locally finite signed integer atomic measure supported at \(E\ge b\). Each branch retains each atom's multiplicity; collisions add integer weights. This is a further exact constraint on the full cuspidal inverse, not just on its low-energy portion. No statement that the two transported spins form a separate physical spectrum is needed.

The fixed theta contribution cancels from this difference identically for prime \(p\). Its spin-one measure is \(2\delta_1\), its spin-\(p\) measure is \(4\delta_{(p^2+1)/2}\), and both maps in (12a) send \(1\) to \((p^2+1)/2\). Hence the known defect can equivalently be computed from the MWK continuum alone.

## Low-energy condition

On an interval with smooth baseline continuum, write

\[
q_{B,j}(u)=\sqrt{E^2-j^2}\,r_{B,j}(E),\qquad E=j\cosh u,
\]

and extend \(q_{B,j}\) evenly. This is the density in positive rapidity, so \(Q_{B,j}\) has density \(q_{B,j}/2\) on the full line.

For

\[
|u|<U_p:=\operatorname{arcosh}(b/p),
\]

both shifted spin-one arguments remain inside its gap, since

\[
U_p+\log p
=\log\left(b+\sqrt{b^2-p^2}\right)
<\operatorname{arcosh}b.
\tag{13}
\]

Thus the target measures vanish at all three arguments. After folding the even signed measure in (12) onto \(u\geq0\), its positive-rapidity density is forced to equal

\[
\boxed{
D_{a,p}(u)=q_{B,1}(u+\log p)
+q_{B,1}(u-\log p)-q_{B,p}(u),
\qquad |u|<U_p.
}
\tag{14}
\]

The formula is extended evenly in (14); the full-line measure in (12) has density \(D_{a,p}/2\). This is the exact coupled requirement on the cusp coefficients. The scalar constant term constrains the continuous spectrum through its scattering relation; regardless of how that scalar condition is solved, every high-gap target must also supply the cuspidal function (4) with inverse measure (14). Its cusp coefficients in (6) are shared across all spins and cannot be chosen independently for each spin.

For completeness, this scalar condition can be stated without an unspecified spectral projection. Put

\[
m=\frac3\pi\int_{\mathcal F}U\,\frac{dx\,dy}{y^2},\quad
q(v)=e^{-v/2}[U_0(e^v)-m],\quad
A(t)=\int_{\mathbb R}q(v)e^{-itv}\,dv.
\]

The Fourier transform is understood in \(L^2\). The constant term of an ordinary modular \(L^2\) function obeys

\[
q\in L^2(\mathbb R),\qquad
A(-t)=\frac{\Lambda(1/2-it)}{\Lambda(1/2+it)}A(t),
\quad \Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s).
\tag{14a}
\]

Conversely this scattering relation characterizes the scalar constant term of a constant-plus-Eisenstein \(L^2\) completion. To check normalization, its canonical full-line spectral coefficient \(h\) obeys the same reflection relation, and the two constant-term branches combine to give \(q(v)=(2\pi)^{-1}\int h(t)e^{itv}\,dt\). Thus \(A=h\) and \(\|q\|_2^2=2\|\Pi_{\rm cont}U\|_2^2\). Compact spectral approximations justify the identity in \(L^2\). The converse by itself supplies neither smoothness nor an ordinary thermally convergent primary inverse. It leaves the cusp coefficients free. Equations (12b) and (14) constrain those remaining coefficients using the same target, while (14a) constrains its scalar measure.

## Nonzero requirement at large central charge

Fix a compact interval

\[
I\Subset(0,\min\{\log p,\operatorname{arcosh}(b/p)\}).
\tag{15}
\]

It avoids the theta atoms in all three terms of (14). At fixed spin and fixed \(E>|j|\), the denominator-one MWK continuum is

\[
q^{(1)}_{B,j}(E)
=2\bigl[\cosh(2\pi\sqrt{a(E+j)})-
\cosh(2\pi\sqrt{(a-2)(E+j)})\bigr]
\bigl[\cosh(2\pi\sqrt{a(E-j)})-
\cosh(2\pi\sqrt{(a-2)(E-j)})\bigr].
\tag{16}
\]

Uniformly on compact intervals away from \(E=|j|\), this is

\[
\frac{2\pi^2}{a}\sqrt{E^2-j^2}
\exp\left(2\pi\sqrt a[\sqrt{E+j}+\sqrt{E-j}]\right)
\left[1+O(a^{-1/2})\right].
\tag{17}
\]

For clarity, put \(f_{j,J;s}=S(j,J;s)/s\) and

\[
C_{\alpha\beta;s}(E,j)=
\cosh\!\left(\frac{2\pi}{s}\sqrt{(a-\alpha)(E+j)}\right)
\cosh\!\left(\frac{2\pi}{s}\sqrt{(a-\beta)(E-j)}\right),
\quad \alpha,\beta\in\{0,2\}.
\]

The complete spinning continuum, with the theta atoms omitted, is

\[
\begin{aligned}
q_{B,j}(E)=q^{(0)}_{B,j}+2\sum_{s\geq1}\bigl[
&f_{j,0;s}(C_{00;s}-1)-f_{j,-1;s}(C_{02;s}-1)\\
&-f_{j,1;s}(C_{20;s}-1)+f_{j,0;s}(C_{22;s}-1)\bigr].
\end{aligned}
\tag{17a}
\]

This also makes the bound (2a) explicit. The full regularized denominator tail is exponentially smaller than (17). Its zeroth-order term can be retained exactly. Keller–Maloney equation (64), with \(m=0\), gives

\[
(F_{E_{\rm seed},J_{\rm seed}})_{j,0}(y)
=2Z_{j,J_{\rm seed}}(1/2)\sqrt y\,K_0(2\pi|j|y).
\]

It is independent of the seed energy. The corresponding vacuum rapidity density is the finite constant

\[
q^{(0)}_{B,j}=-2[Z_{j,1}(1/2)+Z_{j,-1}(1/2)],
\tag{18a}
\]

using \(Z_{j,0}(1/2)=0\). Thus subtract one from each cosh product in the denominator expression and add (18a) once. The remaining denominator sum converges absolutely. Each product minus one is bounded by \(C_I a s^{-2}e^{K/s}\). The elementary Kloosterman bound \(|S(j,k;s)|\le s\), combined with its prefactor \(1/s\), then gives

\[
\left|q_{B,j}(a,E)-q^{(1)}_{B,j}(a,E)\right|
\le |q^{(0)}_{B,j}|+C_I a e^{K/2},
\quad K=2\pi\sqrt a[\sqrt{E+j}+\sqrt{E-j}].
\tag{18}
\]

Only fixed-spin finiteness of the regularized Kloosterman values in (18a) is used here. At denominator one the four constant terms cancel, so (16) is unchanged by this subtraction. The summable bound uses \(\sum_{s\ge2}s^{-2}<\infty\); it is for the full denominator sum, not a fixed cutoff.

For \(u\in I\), the larger shifted spin-one exponential in (17) agrees exactly with the spin-\(p\) one:

\[
K_1(u+\log p)=K_p(u)
=2\pi\sqrt{2ap}\,e^{u/2}.
\]

The other shifted branch has strictly smaller exponential, uniformly on \(I\). Their leading prefactors obey

\[
\sinh(u+\log p)-p\sinh u
=\frac{p-p^{-1}}2 e^{-u}>0.
\]

Equations (14), (17), and (18) therefore imply

\[
\boxed{
D_{a,p}(u)=
\frac{\pi^2(p-p^{-1})e^{-u}}{a}
\exp\left(2\pi\sqrt{2ap}\,e^{u/2}\right)
\left[1+O_I(a^{-1/2})\right]>0
}
\tag{19}
\]

for all sufficiently large \(a\), uniformly on \(I\). For the fixed-margin Conjecture C problem, \(b\) grows linearly with \(c\), so one may take a fixed prime and a fixed interval once \(c\) is large enough.

For an exact numerical normalization check, take \(p=2\), \(u=\log(4/3)\). The three energies are \(25/12\), \(73/48\), and \(13/12\). Then

\[
D_{a,2}(\log(4/3))
\sim \frac{9\pi^2}{8a}e^{8\pi\sqrt{a/3}}.
\tag{20}
\]

Hence every such target has \(\mathcal A_pU\ne0\). In particular, an ordinary \(L^2\) constant-plus-Eisenstein correction of the canonical baseline cannot produce a high-gap positive target: the required removal of its low spin-one measure would leave negative spin-\(p\) continuum on the interval in (15). This exclusion applies to corrections with actual thermally convergent signed measures; it does not require compact harmonic support or termwise inverse reconstruction. Arbitrary regularized or generalized spectral expansions are not included.

## Scope and remaining condition

The main statement is (12)–(14), with the nonzero asymptotic (19): it applies to every fully modular high-gap positive measure in the stated class, including a hypothetical admissible integer counterexample. It forces a specific nonzero cuspidal correction after the critical threshold subtraction. It does not show that the infinite cusp system is inconsistent, and no estimate from the raw inverse density to the \(L^2\) norm is claimed. Such an inference requires further control; the [harmonic instability construction](global-integer-correction.md#harmonic-inversion-and-coefficient-positivity) already excludes a general inverse-variation estimate from modular Sobolev norms. Here fixed \(p,I\) give growth of order \(e^{O(\sqrt c)}\), not a positive exponential rate in \(c\). No estimate with a growing prime is asserted. A next norm argument would need a bounded thermal or wave test and control of its higher-energy contribution after the required cancellations.

A complete positive-reference construction would still need scalar scattering, all these coupled cusp conditions, and positivity of every final spin measure above the gap. Discreteness and integer multiplicity would be additional requirements for a counterexample to C. Nothing here imposes parity, finite character span, a uniform twist gap, OPE, or separate modularity of a vacuum row.

## Source and review

The density conventions and exact vacuum/null expression are from [Di Ubaldo–Perlmutter, arXiv:2308.01787v1, equations (26), (28), (32), (36), and Appendix C](https://arxiv.org/html/2308.01787v1), using \(a=2\xi\), \(E=2t+j\), and the density Jacobian \(r_E=\rho_t/2\). The precise zeroth-order regularization is from [Keller–Maloney, arXiv:1407.6008v1, equations (53), (64), (78), and (96)](https://arxiv.org/html/1407.6008v1). The latter source's Appendix B final paragraph calls its full uniform-spin polynomial estimate (133) a conjecture, notwithstanding equation (89). That estimate is not used here: (18) needs only fixed-spin finiteness, and (2a)–(2d) prove all-temperature variation directly from the smooth completion. The cited sources, including the LV version and BSV author PDF identified above, were inspected on 12 September 2026.

An independent reviewer checked the critical subtraction, exact wave conjugation, kernel identity, ordinary-measure justification, Hecke normalization, local gap relation, all constants in (20), and full denominator-tail estimate. After the lead identified the conjectural status of the KM uniform-spin bound, the reviewer independently accepted its replacement by (2a)–(2d). The lead independently checked the wave transport and identified the prior LV/BSV operator. The new application here is the measure transport, its gap-preserving signed integer atomic consequence and the required low-spin cuspidal defect. A small direct evaluation of the denominator-one expression gave ratios to (20) of approximately 0.0495, 0.2000, 0.4275, 0.6451, and 0.8002 at \(a=4,16,64,256,1024\), consistent with the slowly converging asymptotic; this numerical check is not part of the proof.
