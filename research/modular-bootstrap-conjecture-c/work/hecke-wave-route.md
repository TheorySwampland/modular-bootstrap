# Ordinary primary measure and the cuspidal Hecke wave

Date: 12 September 2026. Scope: [Conjecture C and the full torus spectrum class](../input/statement.md). This note applies the known Lindenstrauss–Venkatesh Hecke–wave annihilator to actual primary spectral measures. It derives an ordinary-measure transport formula, a required low-spin cuspidal defect, and a bounded thermal test forcing an exponential cuspidal norm rate under a fixed violating gap. These necessary conditions apply to the complete torus class. No positive reference with a gap above the threshold is constructed. A subsequent [compact seed test](spinning-seed-route.md#compact-uncensored-repair) excludes one proposed repair family; the general existence question remains open.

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

The subsequent [fixed-input estimate](spinning-seed-route.md#fixed-input-spin-estimate) strengthens (2c) to \(Z_{j,J}(1/2)=O_J(|j|)\) for each fixed nonzero input spin \(J\), by applying this same convergence argument to the uncensored auxiliary seed \((E,J)=(|J|,J)\) and then using its modular cusp bound. In particular, the vacuum coefficient \(q_j^{(0)}\) is \(O(|j|)\). The lemma alone leaves the input-spin dependence uncontrolled. Combining its \(J=1\) case with Selberg's identity in the [continuous reference construction](gapped-continuous-reference.md) subsequently gives \(|Z_{j,J}(1/2)|\leq C|jJ|\) for nonzero indices. No conjectural joint estimate is used, and the original argument above remains sufficient for this ordinary-measure construction.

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

## Bounded thermal test and exponential cuspidal rate

The required inverse defect admits a bounded test with controlled target terms. Fix a prime \(p\), and define its complete baseline thermal response by

\[
H_{a,p}(t)=\int_0^\infty e^{-2\pi pt\cosh u}
\bigl[q_{B,1}(u+\log p)+q_{B,1}(u-\log p)-q_{B,p}(u)\bigr]du.
\tag{21}
\]

The continuum is understood in (21), together with the ordinary zeroth-order density; the theta contribution cancels identically. For every fixed \(p\) and compact positive-height interval, uniformly in \(t\) on that interval,

\[
\boxed{
H_{a,p}(t)=
\frac{\pi^2(p^2-1)t^{5/2}}{\sqrt2\,a^{5/2}}
e^{2\pi(a-1)/t}\bigl[1+O(a^{-1})\bigr]>0.
}
\tag{22}
\]

The positivity in (22) refers to the complete thermal integral at sufficiently large \(a\). It does not assert positivity of the full inverse defect at every energy.

### Exact cancellation and thermal saddle

The fixed-rapidity asymptotic (19) cannot be integrated with a uniform error to obtain (22): its relevant saddle moves to \(u\sim\log a\). Instead put

\[
x=e^{u/2},\qquad
C=\pi\sqrt{2p}(\sqrt a+\sqrt{a-2}),\qquad
D=\pi\sqrt{2p}(\sqrt a-\sqrt{a-2}),
\qquad CD=4\pi^2p.
\]

The denominator-one vacuum/null expression (16) gives the exact factorization

\[
\begin{aligned}
q_p^{(1)}(u)
&=2[\cosh(Cx)-\cosh(C/x)]
     [\cosh(Dx)-\cosh(D/x)],\\
q_1^{(1)}(u+\log p)
&=2[\cosh(Cx)-\cosh(C/(px))]
     [\cosh(Dx)-\cosh(D/(px))],\\
q_1^{(1)}(u-\log p)
&=2[\cosh(Cx/p)-\cosh(C/x)]
     [\cosh(Dx/p)-\cosh(D/x)].
\end{aligned}
\tag{23}
\]

These identities hold for all \(x\ge1\), including \(u<\log p\), because the rapidity density is even. The denominator-one defect equals \(M(x)+R(x)\), where

\[
M(x)=2\cosh(Cx)[\cosh(D/x)-\cosh(D/(px))]>0,
\tag{24}
\]

and the exact remainder is

\[
\begin{aligned}
R(x)={}&2\cosh(C/x)[\cosh(Dx)-\cosh(Dx/p)]\\
&+2\cosh(Cx/p)[\cosh(Dx/p)-\cosh(D/x)]\\
&-2\cosh(C/(px))[\cosh(Dx)-\cosh(D/(px))].
\end{aligned}
\tag{25}
\]

Write \(\gamma=\pi pt\). The thermal factor is \(e^{-\gamma(x^2+x^{-2})}\), and \(du=2dx/x\). The positive term has saddle

\[
x_0=\frac{C}{2\gamma}
=\sqrt{\frac{2a}{pt^2}}[1+O(a^{-1})],
\qquad
u_0=\log\frac{2a}{pt^2}+O(a^{-1}).
\tag{26}
\]

In a fixed relative neighborhood of that saddle,

\[
M(x)=(1-p^{-2})D^2x^{-2}\cosh(Cx)[1+O(a^{-2})].
\]

The Gaussian saddle, with its exponentially negligible complement, therefore gives

\[
\int_0^\infty e^{-2\pi pt\cosh u}M(e^{u/2})du
=(1-p^{-2})D^2x_0^{-3}\sqrt{\frac\pi\gamma}
e^{C^2/(4\gamma)}[1+O(a^{-1})].
\tag{27}
\]

Here the omitted factor \(e^{-\gamma/x_0^2}\) is \(1+O(a^{-1})\). Since

\[
\frac{C^2}{4\gamma}
=\frac{\pi}{2t}(\sqrt a+\sqrt{a-2})^2
=\frac{2\pi(a-1)}t+O(a^{-1}),
\]

the prefactor in (27) equals the one in (22). The first and third terms of (25) integrate to \(e^{O(\sqrt a)}\); its second term contributes at most

\[
O_{p,t}\!\left(e^{2\pi a/(p^2t)}\right).
\tag{28}
\]

All these estimates are uniform for \(t\) in a fixed compact subset of \((0,\infty)\).

The complete denominator tail also stays exponentially smaller. Use the subtracted expression (17a), \(|f_{j,J;s}|\le1\), and

\[
|C_{\alpha\beta;s}-1|
\le C a(E+j)s^{-2}e^{K/s}.
\]

For all three rapidities in (21), \(E+j\le C_p x^2\) and \(K\le2\pi\sqrt{2ap}\,x\). Summing \(s\ge2\) bounds the absolute tail by

\[
C_p+C_p a x^2e^{\pi\sqrt{2ap}\,x}.
\]

The constant includes the finite, \(a\)-independent regularized zeroth-order coefficients at spins \(1,p\). Completing the square in its thermal integral gives

\[
O_{p,t}\!\left(a^{3/2}e^{\pi a/(2t)}\right).
\tag{29}
\]

Equations (27)–(29) prove (22) for the full regularized baseline, without a denominator cutoff or a uniform-spin Kloosterman assumption. The dominant transported energy is \(p\cosh u_0=a/t^2+O(1)\).

### Positive target tail

Let the actual target have \(E\ge b\), and write its total shifted primary thermal sum as

\[
M_a(t)=\sum_\alpha d_\alpha e^{-2\pi E_\alpha t}.
\]

For \(b>1/(4\pi)\), the first derivative of exact thermal crossing at \(t=1\) yields

\[
M_a(1)\le Q(a,b)e^{2\pi a},\qquad
Q(a,b)=\frac{(2\pi a+1/2)(1-q)^2+4\pi q(1-q)}{2\pi b-1/2},
\quad q=e^{-2\pi}.
\tag{30}
\]

Indeed, \(F(it)=\sqrt t[e^{2\pi at}(1-e^{-2\pi t})^2+M_a(t)]\) has zero derivative at \(1\), and \(M_a'(1)\le-2\pi bM_a(1)\). Thermal convergence justifies that derivative. For a fixed positive gap margin, \(Q(a,b)=O(1)\).

In (12b), the target spin-\(p\) term has positive sign. Both negative terms are pushforwards of the positive spin-one measure, and \(\Phi_{p,\pm}(E)\ge E\). Hence for every \(t\ge1\),

\[
\frac{V_1(pt)}{\sqrt{pt}}
\ge H_{a,p}(t)-2Q(a,b)
e^{2\pi a-2\pi b(t-1)}.
\tag{31}
\]

This inequality controls the complete higher-energy target contribution using the actual positive spectrum. It assumes neither a density for that spectrum nor parity symmetry.

### Bounded strip functional

Fix \(Y>1\), \(d>0\), and set

\[
\mathcal L_{p,Y,d}[V]
=\int_Y^{Y+d}\frac{V_1(pt)}{\sqrt{pt}}dt,
\qquad
J_{Y,d}=\int_Y^{Y+d}t\,dt=dY+d^2/2.
\tag{32}
\]

The strip \(pY\le y\le p(Y+d)\), \(|x|\le1/2\), lies in the fundamental cusp. Fourier extraction, Parseval, and Cauchy–Schwarz give

\[
\int_Y^{Y+d}\frac{|V_1(pt)|^2}{pt^2}dt\le\|V\|_2^2,
\qquad
|\mathcal L_{p,Y,d}[V]|
\le\sqrt{J_{Y,d}}\,\|V\|_2
\le2(\sqrt p+p^{-1/2})\sqrt{J_{Y,d}}\,
\|\Pi_{\rm cusp}U\|_2.
\tag{33}
\]

Thus this is a bounded \(L^2\) functional, with a central-charge-independent norm. Its complete baseline response follows from (22) by endpoint Laplace asymptotics:

\[
\int_Y^{Y+d}H_{a,p}(t)dt
\sim
\frac{\pi(p^2-1)Y^{9/2}}{2\sqrt2\,a^{7/2}}
e^{2\pi(a-1)/Y}.
\tag{34}
\]

The endpoint width is \(Y^2/(2\pi a)\). The negative target integral has the exact upper bound

\[
2Q(a,b)\int_Y^{Y+d}e^{2\pi a-2\pi b(t-1)}dt
\le\frac{Q(a,b)}{\pi b}
e^{2\pi a-2\pi b(Y-1)}.
\tag{35}
\]

Suppose \(b/a\to\kappa\in(0,1)\). Choose each \(Y>1/\kappa\) and \(d>0\) fixed before the central-charge limit. The exponent difference between (34) and (35), divided by \(2\pi a\), tends to

\[
\frac1Y-1+\kappa(Y-1)
=(Y-1)(\kappa-1/Y)>0.
\tag{36}
\]

This also gives uniform pointwise separation on the fixed interval, but the integrated estimate (35) suffices and compares the correct shared lower endpoint. Combining (31)–(36) proves

\[
\boxed{
\|\Pi_{\rm cusp}U\|_2
\ge (1-o(1))
\frac{\pi(p^2-1)Y^{9/2}}
{4\sqrt2(\sqrt p+p^{-1/2})\sqrt{J_{Y,d}}\,a^{7/2}}
e^{2\pi(a-1)/Y}.
}
\tag{37}
\]

For the fixed-margin Conjecture C question, use the guaranteed lower gap \(g\ge(1/12+\varepsilon)c\) and choose

\[
b=\varepsilon c+1/12,
\qquad a=(c-1)/12,
\qquad b/a\longrightarrow12\varepsilon.
\]

For every \(0<\varepsilon<1/12\), (37) holds for every fixed \(Y>1/(12\varepsilon)\). Taking the central-charge limit first, and only then taking \(Y\downarrow1/(12\varepsilon)\), gives the necessary cuspidal rate

\[
\boxed{
\liminf_{c\to\infty}\frac1c
\log\bigl(1+\|\Pi_{\rm cusp}(F_{\rm target}-B)\|_2\bigr)
\ge2\pi\varepsilon.
}
\tag{38}
\]

The limit inferior is along any hypothetical sequence of actual targets satisfying the fixed-margin hypothesis. No existence of such a sequence is assumed. Larger margins can also be tested using any smaller fixed \(\varepsilon\) in this interval. The result applies to the full discrete positive-integer torus class and, in fact, does not require integrality. It forces exponential growth of the actual cuspidal correction; it does not provide the upper norm estimate needed for a gap contradiction.

## Ceiling of the single thermal comparison with a growing prime

Growing the prime does not improve the domination threshold within this single-height comparison and its available positive-tail bound. Here is an action-level inequality that isolates the obstruction; it is not a claim about arbitrary bounded wave functionals.

Take \(p/a\to r\in(0,\kappa)\), where \(b/a\to\kappa\in(0,1)\). At a fixed rapidity, use the scaled spin-one source energy \(e=re^u/2\ge r/2\), and put

\[
G_r(e)=e+\frac{r^2}{4e}.
\]

The growing-prime denominator-one thermal action is

\[
\mathcal B(r,Y)
=\sup_{e\ge r/2}\bigl[2\sqrt e-YG_r(e)\bigr]
\le\frac1Y.
\tag{39}
\]

The right inequality discards the nonnegative \(Yr^2/(4e)\) term and maximizes \(2\sqrt e-Ye\). The saddle action also describes the full baseline integral in this regime. To verify this without extrapolating (22), write \(r_a=p/a\). On each fixed compact interval of positive rapidity, (23)–(25) give the complete inverse defect

\[
\begin{aligned}
D_{a,p}(u)
={}&e^{2\pi\sqrt{2ap}\,e^{u/2}}\biggl\{
e^{-\pi\sqrt{2r_a}\,e^{u/2}}
\left[\cosh\!\left(\pi\sqrt{2r_a}\,e^{-u/2}\right)-1\right]
+o(1)\biggr\}.
\end{aligned}
\tag{39a}
\]

The limiting prefactor is strictly positive. Indeed, \(C=2\pi\sqrt{2ap}-\pi\sqrt{2r_a}+o(1)\), \(D=\pi\sqrt{2r_a}+o(1)\), and the main term (24) gives (39a); the other terms have smaller exponents there. The derivative of the action in (39) at \(e=r/2\) is \(\sqrt{2/r}>0\), while its derivative is strictly decreasing and tends to \(-Y\). Its unique maximizer is therefore interior. The largest competing \(C/x\) phase in (25) has its maximum at \(u=0\), strictly below this interior value. The remaining elementary terms have smaller action.

At denominator \(s\geq2\), replace \(2\sqrt e\) by \(2\sqrt e/s\). Its action is at most \(\mathcal B-\sqrt{r/2}\), with the subtracted \(s^{-2}\) bound controlling the full sum. The regularized zeroth coefficient is independent of \(a\). Applying (2c) at one fixed baseline charge and arbitrary \(y_0>0\) gives \(\log(1+|q_p^{(0)}|)=o(p)\); its thermal action is at most \(-rY\), also below \(\mathcal B\). These bounds control the complement of a fixed neighborhood of the main saddle. Thus \(H_{a,p}(Y)>0\) eventually and

\[
\lim_{a\to\infty}\frac1{2\pi a}\log H_{a,p}(Y)
=\mathcal B(r,Y).
\tag{39b}
\]

This assertion requires \(p/a\to r\in(0,\kappa)\) and fixed \(Y>1\); it is separate from the fixed-prime prefactor theorem (22).

The minus-branch target transport obeys \(\Phi_{p,-}(ae)/a\to G_r(e)\), uniformly for \(e\) in compact subsets of \([\kappa,\infty)\). The thermal estimate (30) therefore gives for its negative contribution the upper action

\[
\mathcal N(r,Y)
=1-\inf_{z\ge\kappa}
\left[(Y-1)z+\frac{Yr^2}{4z}\right],
\qquad Y>1.
\tag{40}
\]

The minimizing energies in (40) stay bounded because \(Y>1\). The plus branch has a superexponentially small upper bound on the \(a\) scale, since \(\Phi_{p,+}(E)\geq(p^2+1)E/2\) and \(E\geq b\). Here \(2\pi a\mathcal B\) is the established baseline exponent, while \(2\pi a\mathcal N\) is the available upper-bound exponent for the negative target term. The latter is not an established rate of the actual target contribution. For every \(1<Y\le1/\kappa\),

\[
\boxed{\mathcal B(r,Y)\le\mathcal N(r,Y).}
\tag{41}
\]

To prove this, write \(h(z)=(Y-1)z+Yr^2/(4z)\). If \(e\ge\kappa\), then \(2\sqrt e\le1+e\) directly gives

\[
2\sqrt e-YG_r(e)\le1-h(e)
\le1-\inf_{z\ge\kappa}h(z).
\]

If \(e<\kappa\), compare with the allowed endpoint \(z=\kappa\). Since \(Y\le1/\kappa\),

\[
\begin{aligned}
2\sqrt e-YG_r(e)-[1-h(\kappa)]
&=2\sqrt e-1-\kappa+Y(\kappa-e)
  +\frac{Yr^2}{4}(\kappa^{-1}-e^{-1})\\
&\le-\frac{(\sqrt e-\kappa)^2}{\kappa}
  +\frac{Yr^2}{4}(\kappa^{-1}-e^{-1})
\le0.
\end{aligned}
\]

Taking the supremum proves (41). Thus the available upper bound on the negative target wave is at least as large, on the exponential scale, as the baseline signal throughout \(Y\le1/\kappa\). Increasing \(p\) cannot establish dominance there by this comparison. For \(Y>1/\kappa\), (39) also bounds the optimized signal rate by the fixed-prime limiting value \(\kappa\). This does not rule out improved control using modular relations, multiple tests, or a different bounded functional; it rules out an improvement from the growing-prime saddle alone paired with (30).

## Compatibility of several primes

The low-spin identities can be tested together, but their algebraic compatibility supplies no additional contradiction. For each involved nonzero positive spin, use the same even rapidity lift and define

\[
(H_pQ)_j=Q_{pj}+\mathbf1_{p\mid j}Q_{j/p},
\qquad W_p=\tau_{\log p}+\tau_{-\log p},
\qquad R_p=(H_p-W_p)Q.
\tag{42}
\]

The normalized Hecke Fourier coefficient is

\[
(T_pU)_j(y)=\sqrt p\,U_{pj}(y/p)
+p^{-1/2}\mathbf1_{p\mid j}U_{j/p}(py).
\]

After division by \(\sqrt y\), both terms become exactly those in \(H_p\), without extra measure weights. All \(H_p,W_q\) commute on arbitrary such measure sequences. Hence

\[
(H_p-W_p)R_q=(H_q-W_q)R_p.
\tag{43}
\]

This equality does not require modularity. The same is true of the prime-power and coprime-product identities

\[
\begin{aligned}
H_p^2&=H_{p^2}+I,& W_p^2&=W_{p^2}+I,\\
R_{p^2}&=(H_p+W_p)R_p,&
R_{pq}&=H_pR_q+W_qR_p\quad(p\ne q),
\end{aligned}
\tag{44}
\]

where

\[
(H_nQ)_j=\sum_{d\mid(n,j)}Q_{nj/d^2},
\qquad W_n=\sum_{d\mid n}\tau_{\log(n/d^2)},
\qquad R_n=(H_n-W_n)Q.
\]

For any finite composition, real rapidity requires \(E\geq|j|\) at every spin used. Taking \(b\) larger than all those spins is sufficient; for example \(b>pqj\) suffices for (43) at spin \(j\). This is available eventually for each fixed test in a fixed-margin sequence, but is not a simultaneous all-prime assertion at finite \(c\). The target class allows \(E<|j|\) at larger spins. The global \(L^2\) commutativity of \(\mathcal A_p\) itself has no such restriction.

On an overlap region where every underlying target argument lies below the gap, the prescribed defect is \(-R_p(Q_B)\). All relations (43)–(44) then hold automatically by applying the same algebra to the one baseline measure sequence. Folding the translated symmetric pairs retains signed integer masses for integer targets, so these overlaps add no independent integer obstruction.

There is a separate analytic range condition. In a simultaneous cusp basis, prescribed functions \(V_p\) must have coefficients

\[
v_{p,n}=d_n(p)u_n,\qquad
d_n(p)=\lambda_n(p)-2\cos(t_n\log p),
\qquad (u_n)\in\ell^2.
\tag{45}
\]

Pairwise compatibility gives \(d_n(p)v_{q,n}=d_n(q)v_{p,n}\), but does not prove that the common quotients are square-summable. If all tested multipliers at one mode vanish, its prescribed \(v_{p,n}\) must also vanish. The known low-energy inverse data do not determine the full coefficients \(v_{p,n}\). Baseline automaticity concerns the measure algebra only: the vacuum-bearing \(B\) is not itself an \(L^2\) correction or a proposed solution of (45).

## Scope and remaining condition

The ordinary-measure identity (12)–(14), the local asymptotic (19), and the bounded norm estimate (38) apply to every eligible fixed-margin sequence. The new norm lower bound uses the moving thermal saddle and an actual bounded strip functional with controlled negative target contribution. It is not inferred from the raw inverse density; the [harmonic instability construction](global-integer-correction.md#harmonic-inversion-and-coefficient-positivity) still excludes a general inverse-variation estimate from modular Sobolev norms. The fixed-prime local density has order \(e^{O(\sqrt c)}\), whereas the thermal saddle at energy of order \(c\) forces the norm rate \(2\pi\varepsilon\).

The subsequent [canonical subtraction comparison](remainder-rate-route.md#canonical-vacuum-subtraction) proves \(\|B_a-P_{a,\eta}\|_2\leq C_{a_0,\eta}+C(a-a_0)e^{2\pi a\eta}\), for fixed \(a_0>2\), \(a\geq a_0\) and \(\eta<\sqrt3/2\). Thus (38) transfers to the ordinary cutoff remainder for every fixed \(\eta<\min(\sqrt3/2,12\varepsilon)\). All projected exponential rates agree when \(c\to\infty\) precedes \(\eta\downarrow0\). Reflection averaging of the target preserves positivity and the gap; since integrality was unused, (38) also holds for the even cusp projection of the original \(U\), without assuming a parity-symmetric target. The same refinement transfers to the cutoff remainder.

Neither this lower rate nor the growing-prime comparison supplies a contradictory upper estimate. The comparison ceiling concerns \(p/a\to r\in(0,\kappa)\), fixed \(Y>1\), and the particular thermal mass bound (30); it does not cover arbitrary bounded wave tests or additional global crossing information. Formal compatibility among finitely many primes is automatic, while the common analytic range and coefficient positivity conditions remain unresolved. Further tuning of this single thermal comparison is not a substitute for an improved physical upper estimate or a construction satisfying those conditions.

A complete positive-reference construction would still need scalar scattering, all these coupled cusp conditions, and positivity of every final spin measure above the gap. Discreteness and integer multiplicity would be additional requirements for a counterexample to C. Nothing here imposes parity, finite character span, a uniform twist gap, OPE, or separate modularity of a vacuum row.

## Source and review

The density conventions and exact vacuum/null expression are from [Di Ubaldo–Perlmutter, arXiv:2308.01787v1, equations (26), (28), (32), (36), and Appendix C](https://arxiv.org/html/2308.01787v1), using \(a=2\xi\), \(E=2t+j\), and the density Jacobian \(r_E=\rho_t/2\). The precise zeroth-order regularization is from [Keller–Maloney, arXiv:1407.6008v1, equations (53), (64), (78), and (96)](https://arxiv.org/html/1407.6008v1). The latter source's Appendix B final paragraph calls its full uniform-spin polynomial estimate (133) a conjecture, notwithstanding equation (89). That estimate is not used here: (18) needs only fixed-spin finiteness, and (2a)–(2d) prove all-temperature variation directly from the smooth completion. The cited sources, including the LV version and BSV author PDF identified above, were inspected on 12 September 2026.

An independent reviewer checked the critical subtraction, exact wave conjugation, kernel identity, ordinary-measure justification, Hecke normalization, local gap relation, all constants in (20), and full denominator-tail estimate. After the lead identified the conjectural status of the KM uniform-spin bound, the reviewer independently accepted its replacement by (2a)–(2d). The lead independently checked the wave transport and identified the prior LV/BSV operator. The new application here is the measure transport, its gap-preserving signed integer atomic consequence and the required low-spin cuspidal defect. A small direct evaluation of the denominator-one expression gave ratios to (20) of approximately 0.0495, 0.2000, 0.4275, 0.6451, and 0.8002 at \(a=4,16,64,256,1024\), consistent with the slowly converging asymptotic; this numerical check is not part of the proof.

The bounded extension received separate complete review. The lead independently reconstructed the cancellation in (23)–(25), Gaussian normalization and endpoint factor; the investigator's checker and an independent synthesis reviewer accepted all uniform errors, the complete denominator tail, positive target bound and strip norm. The interval \(0<\varepsilon<1/12\) and sequential choice of \(Y\) are explicit. The lead derived the growing-prime full-baseline justification (39a)–(39b), and the synthesis reviewer checked its positive prefactor, interior saddle, lower-order phases and subexponential zeroth coefficient. The negative target action remains only an upper-bound action. A separate investigator and checker accepted the finite-composition Hecke algebra, its real-rapidity domain, signed integer transport and distinction from the analytic range condition.
