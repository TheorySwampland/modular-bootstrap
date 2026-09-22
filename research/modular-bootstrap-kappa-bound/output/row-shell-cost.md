# Polynomial moment cost with a wider shell

Date: 2026-09-23. A wider physical shell permits ordinary energy degree \(\lfloor3a/5\rfloor\) independently on every nonzero source spin row and scalar half-power degree \(\lfloor3a/5\rfloor\), while retaining a strictly negative actual-source reserve-cost rate. The proof first gives a parameterized shell estimate, then certifies one fixed rational geometry. This is a separate construction from [the narrow-shell refinement](row-cost-refinement.md); its kernel-field error bounds have not been evaluated here.

## Parameterized estimate

Keep the benchmark
\[
\kappa=\frac1{10},\quad\beta=\frac15,\quad\gamma=\frac14,
\quad b=\kappa a,\quad C=\gamma a,\quad a\ge100.
\]
The actual ordinary source is
\[
n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac},
\qquad |n_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}},
\tag{1}
\]
with the canonical physical reference measure. The scalar numerator factor E is retained. The source has no threshold atom, theta atom or added marker. Use the same reserve \(H_{a,J}\) and \(\epsilon_0=(2^{20}66^6)^{-1}\) as [the row construction](row-polynomial-cost.md).

Fix shell parameters
\[
\frac{17}{80}<\alpha<v<\frac14,
\qquad I_a=(\alpha a,va).
\tag{2}
\]
For every source row \(|J|\le b\), the inner shaped boundary satisfies
\[
\beta a+\frac{J^2}{4\beta a}\le\frac{17a}{80}<\alpha a,
\]
and \(va<C\). Hence the entire shell lies strictly between the shaped cutoffs and away from the spin openings. Endpoint values may be zero; there are no atoms.

Define
\[
R_E(\alpha,v)=
\frac{\alpha+v-2\kappa+2\sqrt{(\alpha-\kappa)(v-\kappa)}}{v-\alpha},
\]
\[
R_s(\alpha,v)=
\frac{\sqrt\alpha+\sqrt v-2\sqrt\kappa+
2\sqrt{(\sqrt\alpha-\sqrt\kappa)(\sqrt v-\sqrt\kappa)}}
{\sqrt v-\sqrt\alpha},
\]
\[
\Delta_E(\alpha)=2\pi\left(\sqrt{\alpha+\kappa}
+\sqrt{\alpha-\kappa}-2\sqrt\kappa\right),
\qquad
\Delta_s(\alpha)=4\pi(\sqrt\alpha-\sqrt\kappa).
\tag{3}
\]
The sufficient monotonicity thresholds are
\[
\Lambda_E=\frac{2\pi\sqrt{(\alpha-\kappa)(v-\kappa)}}{\sqrt\kappa},
\qquad
\Lambda_s=4\pi\sqrt{(\sqrt\alpha-\sqrt\kappa)(\sqrt v-\sqrt\kappa)}.
\tag{4}
\]
For nonnegative integers L and D with
\[
L/a\le\Lambda_E,\qquad D/a\le\Lambda_s,
\tag{5}
\]
there is an explicit real Hilbert numerator supported in \(I_a\) on the source spin rows that matches the actual source against
\[
E^k\quad(0\le k\le L,\ J\ne0),
\qquad
E^{k/2}\quad(0\le k\le D,\ J=0).
\tag{6}
\]
The target is zero for the source plus output on each individual row. In particular D at least one includes \(\langle g_C,n_a+r_a\rangle=0\). The scalar ordinary energy degree is \(\lfloor D/2\rfloor\); D is independent of L.

With the finite constant
\[
\mathcal C_{\alpha,v}=
\frac{1100\kappa}{\epsilon_0}\frac{v}{v-\alpha}
(1+v+1/100)^{10},
\]
one has
\[
\boxed{\|r_a/H_a\|_\infty\le
\mathcal C_{\alpha,v}a^{12}
\max\left\{(L+1)^2R_E^L e^{-\Delta_Ea},
(D+1)^2R_s^D e^{-\Delta_sa}\right\}.}
\tag{7}
\]
There is also an all-row ordinary-energy version: use degree L on the scalar row as well, omit the separate half-power construction, and keep just the first term of (7). That version does not separately match g.

For fixed \(\alpha,v\), prescribed slopes satisfying (5) give upper rates
\[
\theta_E\log R_E-\Delta_E,
\qquad \theta_s\log R_s-\Delta_s.
\tag{8}
\]
If shell parameters are instead allowed to vary with a, their explicit constant and extrapolation factors in (7) must be tracked; no rate assertion for arbitrary moving shells is made.

## Proof with the actual source

Let
\[
\rho_E(x)=\frac{\alpha+v-2x+2\sqrt{(\alpha-x)(v-x)}}{v-\alpha}
\quad(0\le x\le\kappa),
\]
and set \(A=\sqrt\alpha\), \(V=\sqrt v\),
\[
\rho_s(y)=\frac{A+V-2y+2\sqrt{(A-y)(V-y)}}{V-A}
\quad(0\le y\le\sqrt\kappa).
\]
Their exact logarithmic derivatives are
\[
(\log\rho_E)'(x)=-\frac1{\sqrt{(\alpha-x)(v-x)}},
\qquad
(\log\rho_s)'(y)=-\frac1{\sqrt{(A-y)(V-y)}}.
\tag{9}
\]
On the respective source intervals, the derivatives of
\[
4\pi\sqrt x+(k/a)\log\rho_E(x),
\qquad
4\pi y+(k/a)\log\rho_s(y)
\]
are bounded below by their values at the upper endpoints. Conditions (4)–(5) make these derivatives nonnegative. Thus the joint factors are maximized at \(x=\kappa\) and \(y=\sqrt\kappa\), including when the endpoint derivative is zero.

Use the Legendre reproducing kernel on \(I_a\) for ordinary rows, with
\[
t_a(E)=\frac{2E/a-\alpha-v}{v-\alpha},
\qquad
\mu_{J,k}=\int P_k(t_a(F))n_{a,J}(F)\,d\omega_J(F).
\]
The integral is over the physical source interval. The joint bound and (1) give
\[
\begin{aligned}
|\mu_{J,k}|
&\le1100a\int_{|J|}^{b}F
 e^{4\pi\sqrt{aF}}\rho_E(F/a)^k\,d\omega_J(F)\\
&\le1100a\sqrt{b^2-J^2}
 e^{4\pi\sqrt\kappa\,a}R_E^k\\
&\le1100\kappa a^2e^{4\pi\sqrt\kappa\,a}R_E^k.
\end{aligned}
\tag{10}
\]
On the scalar row \(\int_0^bF\,d\omega_0=b\). Hence the all-row ordinary version also follows, without treating \(dE/E\) as a finite measure at zero.

For the mixed construction, push forward the actual scalar measure by \(s=\sqrt E\):
\[
d\widetilde\nu_0(s)=2n_{a,0}(s^2)\frac{ds}{s},
\qquad
\tau_a(s)=\frac{2s/\sqrt a-A-V}{V-A}.
\]
Its Legendre coefficients satisfy
\[
\begin{aligned}
|\widetilde\mu_k|
&\le2200a\int_0^{\sqrt b}s
 e^{4\pi\sqrt a\,s}\rho_s(s/\sqrt a)^k\,ds\\
&\le1100\kappa a^2e^{4\pi\sqrt\kappa\,a}R_s^k.
\end{aligned}
\tag{11}
\]
Thus both bounds retain the actual source and the source-energy dependence before taking the maximum.

The exact output formulas are
\[
r_{a,J}(E)=-\frac{\sqrt{E^2-J^2}}{(v-\alpha)a}
\sum_{k=0}^{L}(2k+1)\mu_{J,k}P_k(t_a(E))
\mathbf1_{I_a}(E),\quad J\ne0,
\]
\[
r_{a,0}(E)=-\frac{\sqrt E}{2\sqrt a(V-A)}
\sum_{k=0}^{D}(2k+1)\widetilde\mu_kP_k(\tau_a(\sqrt E))
\mathbf1_{I_a}(E).
\tag{12}
\]
The physical density converts to a Lebesgue density in E on the first line and in s on the second. Legendre reproduction proves every exact moment in (6). Since \(|P_k|\le1\) on its interval, their numerator bounds use the factors
\[
\frac{v}{v-\alpha},\qquad
\frac{V}{2(V-A)}=
\frac{v+\sqrt{\alpha v}}{2(v-\alpha)}
<\frac{v}{v-\alpha},
\tag{13}
\]
respectively. The scalar coefficient D need not be tied to L.

Finally
\[
a+E+1\le(1+v+1/100)a,
\]
while the nonzero-row reserve exponent is at least
\(2\pi a(\sqrt{\alpha+\kappa}+\sqrt{\alpha-\kappa})\)
and the scalar exponent is at least \(4\pi a\sqrt\alpha\). Dividing the numerator bounds by these reserves gives (7), with a maximum over disjoint rows. No spin-count factor is introduced.

## A fixed wider shell

Choose
\[
\boxed{\alpha=\frac{427}{2000},\qquad
v=\frac{499}{2000},\qquad
L=D=\lfloor3a/5\rfloor.}
\tag{14}
\]
The geometric gaps are exact:
\[
\alpha-\frac{17}{80}=\frac1{1000},
\qquad \frac14-v=\frac1{2000},
\qquad v-\alpha=\frac9{250}.
\tag{15}
\]
At \(a\ge100\),
\[
1+v+1/a<\frac{63}{50},
\qquad \frac{v}{v-\alpha}=\frac{499}{72}<7.
\]
Therefore the common finite constant in (7) may be replaced by
\[
\boxed{\mathcal C_*=\frac{770(63/50)^{10}}{\epsilon_0}.}
\tag{16}
\]

For every tested ordinary degree, the joint phase derivative is greater than \(66/5\): use \(\pi>3\), \(\sqrt\kappa<1/3\), and
\[
(\alpha-\kappa)(v-\kappa)
=\frac{67873}{4000000}>\frac1{64}.
\]
For every tested scalar half-degree, its joint derivative is greater than \(39/5\): use \(A>23/50\), \(V>49/100\), \(\sqrt\kappa<8/25\), and
\[
(A-\sqrt\kappa)(V-\sqrt\kappa)
>\frac{119}{5000}>\frac1{49}.
\]
These strict inequalities prove (5) at the slope \(3/5\).

The strict rate margins are
\[
\boxed{\Delta_E-\frac35\log R_E>\frac{541}{10000},
\qquad
\Delta_s-\frac35\log R_s>\frac{1141}{10000}.}
\tag{17}
\]
Thus the finite bound (7) with (16) gives
\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
<-\frac{541}{10000}.}
\tag{18}
\]
This also holds for the separate all-row ordinary-energy construction with \(L=\lfloor3a/5\rfloor\). In the mixed version, the scalar ordinary degree is \(\lfloor\lfloor3a/5\rfloor/2\rfloor\), and the square-root moment is included.

## Exact arithmetic for the margins

Use the same rational Machin lower bound \(\pi>314159/100000\) as in the narrow-shell certificate. The square comparisons
\[
\sqrt{\alpha+\kappa}>\frac{559910}{10^6},\quad
\sqrt{\alpha-\kappa}>\frac{336897}{10^6},\quad
\sqrt\kappa<\frac{316228}{10^6}
\]
imply
\[
\Delta_E>\frac{16609}{10000}.
\tag{19}
\]
Here the ordinary extrapolation variable at the source edge is
\[
w_E=\frac{\alpha+v-2\kappa}{v-\alpha}=\frac{263}{36},
\qquad R_E=w_E+\sqrt{w_E^2-1}.
\]
The exact comparison
\[
\frac{263}{36}<\frac12\left(\frac{291}{20}+\frac{20}{291}\right)
\]
gives \(R_E<291/20\). The positive finite sum
\[
\sum_{j=0}^{12}\frac{(1339/500)^j}{j!}>\frac{291}{20}
\]
then proves \(\log R_E<1339/500\), and the first margin in (17) follows.

For the scalar gap use
\[
\sqrt\alpha>\frac{4620606}{10^7},\quad
\sqrt\kappa<\frac{3162278}{10^7},\qquad
\Delta_s>\frac{733}{400}.
\tag{20}
\]
The quantity \(w_s=(A+V-2\sqrt\kappa)/(V-A)\) increases with A and decreases with V and \(\sqrt\kappa\). Bounds
\[
A<\frac{462061}{10^6},\quad
V>\frac{499499}{10^6},\quad
\sqrt\kappa>\frac{316227}{10^6}
\]
give
\[
w_s<\frac{329106}{37438}
<\frac12\left(\frac{1753}{100}+\frac{100}{1753}\right),
\qquad R_s<\frac{1753}{100}.
\]
Finally
\[
\sum_{j=0}^{12}\frac{(358/125)^j}{j!}>\frac{1753}{100}
\]
proves \(\log R_s<358/125\). The exact subtraction
\[
\frac{733}{400}-\frac35\frac{358}{125}
=\frac{1141}{10000}
\]
gives the second margin in (17). For orientation, the two actual margins are approximately \(0.05473864\) and \(0.11445622\); the proof uses only the strict rational bounds.

## Scope and reproduction

All source moment integrals are ordinary and absolute, including the scalar constant condition. Only that scalar constant is omitted from the finite-band Hilbert test space. The mixed full-space count is
\[
2\lfloor a/10\rfloor(L+1)+(D+1)
\sim\frac{3a^2}{25}
\]
for the choice (14). Positive and negative spin equations are independent in the unrestricted real signed-row space; an even sector duplicates them.

The input rank overlap is zero in the mixed construction. The actual inverse-response row is a separate condition. No thermal-angular union, inverse-energy bound, true threshold, field error, or completed spectrum is asserted. In particular a kernel-field estimate derived on the narrower shell must be evaluated again with the geometry (14) before it is used for this output.

The [checker](verify-row-shell-cost.py) and [certificate](row-shell-cost-certificate.json) verify the finite comparisons by exact rational arithmetic, with no source coefficient or integral evaluation. Run from the repository root:

```sh
uv run --no-project python -B \
  research/modular-bootstrap-kappa-bound/output/verify-row-shell-cost.py
```

## Review

The root agent and a separate independent reviewer read the complete parameterized theorem and its finite specialization. The independent audit also replayed all 41 exact rational comparisons and obtained a certificate identical to the saved one. Both passed without a mathematical correction. The [review record](../work/row-shell-cost-review.md) documents the source, support, degree, and finite-arithmetic scope.
