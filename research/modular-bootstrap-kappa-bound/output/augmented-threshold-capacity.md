# Threshold capacity after the common moment

Date: 2026-09-23. The true scalar threshold row remains strictly independent of every finite augmented thermal family after the value-one window is added. The proof uses its physical growth at arbitrarily large scalar energy and the entire continuation of the interior Bessel formulas. It does not require nonvanishing of the scalar rank coefficient.

Consequently the common-moment Riesz output, including its three-row angular correction, can be completed to the exact true threshold by a bounded scalar shell correction preserving all those moments. This is a finite-\(a\) compatibility theorem. The exact reserve cost is a positive-distance quotient; no exponentially affordable bound for that quotient or full compact-energy upper bound is proved.

The canonical kernel, positive compression, inverse, and ordinary threshold-domain premises are those of [riesz-threshold.md](riesz-threshold.md) and [operator-compression.md](operator-compression.md). The augmented thermal construction is [common-moment-cost.md](common-moment-cost.md). These remain conditional analytic inputs, not conclusions of a finite numerical calculation.

## Definition

Fix \(C\ge2\) and a finite integer \(N\ge0\), and put \(L=N+33\), \(\lambda=4\pi C\). Below the cutoff, define the energy functions

\[
\widehat w_n(E)=
\frac{P_n(1-E/C)-Q_{n+1}(1-E/C)}{d_n},
\qquad
d_n=I_n(\lambda)-I_{n+1}(\lambda)>0,
\]

\[
P_n(x)=x^{n/2}I_n(\lambda\sqrt x),\qquad
Q_n(x)=x^{-n/2}I_n(\lambda\sqrt x).
\tag{1}
\]

The hats denote the entire continuation of the interior formula in the energy variable \(E\). For \(0\le E<C\), it equals the physical value-one thermal window \(w_{n,C}\). For \(E>C\), it generally does not equal that physical window, whose compact seed has vanished. Define the finite space

\[
\mathcal W_N=\operatorname{span}_{\mathbb R}
\{\widehat w_{32},\ldots,\widehat w_L\}.
\tag{2}
\]

On any scalar shell below \(C\), this is precisely the space obtained by adjoining \(w_{32,C}\) to the adjacent windows \(v_{32,C},\ldots,v_{32+N,C}\).

Let \(P_C=I+\mathcal R_C\) be the full shaped-band operator and let \(h\) be the smoothed threshold row. Write

\[
v=P_C^{-1}h,\qquad
u_C=c-v,\qquad c_0=-1,\quad c_J=2d(|J|)\ (J\ne0).
\tag{3}
\]

The row \(u_C\) represents the actual seed threshold against ordinary source numerators. It is not a Hilbert vector on the scalar band, and \(u_C\,d\omega\) is not an ordinary finite measure at zero. All uses of \(\mathcal R u_C\) below are justified weighted integrals, not an application of the Hilbert operator to \(u_C\).

## Scalar extension and physical growth

The weighted moments needed for the kernel integral are finite:

\[
\int_{\Omega_C}\sqrt E\,|u_C|\,d\omega<\infty,\qquad
\int_{\Omega_C}E\,|u_C|\,d\omega<\infty.
\tag{4}
\]

For the \(c\) part, the scalar integrals are respectively \(2\sqrt C\) and \(C\); there are finitely many nonzero-spin rows with finite reference mass. For \(v\in\mathcal H_C\), Cauchy–Schwarz and the inherited finite moments \(\int E\,d\omega\), \(\int E^2\,d\omega\) prove (4).

The absolutely convergent identities \(h=\mathcal R_Cc\) and \(P_Cv=h\) give

\[
\mathcal R_Cu_C=h-\mathcal R_Cv=v,\qquad
u_C=c-\mathcal R_Cu_C.
\]

Extend its scalar row to every positive output energy by

\[
U_C(e)=-1-
\sum_J\int_{\Omega_C}\mathcal R_{0J}(e,E)u_{C,J}(E)\,d\omega_J(E).
\tag{5}
\]

It equals \(u_{C,0}(e)\) on the scalar part of \(\Omega_C\).

Every input energy in this integral is at most \(2C\). The inherited physical kernel estimate (GI5) has a compact-input bound and no upper restriction on the physical output energy. Therefore

\[
\boxed{|U_C(e)|\le1+K_C\sqrt e\qquad(e>0)}
\tag{6}
\]

for the finite constant
\[
K_C=K_0(2C)\int_{\Omega_C}\sqrt E\,|u_C|\,d\omega,
\qquad K_0=345895983.
\]

No estimate on the size of \(K_C\) is needed for strict independence. Even without this sharper estimate, the scalar higher-kernel refinement \(|\mathcal Q_{0J}(e,E)|\le130eE\), together with the exact rank term and (4), gives \(U_C(e)=O_C(1+e)\). That weaker growth would also suffice for the contradiction below.

The scalar higher-kernel row is entire in \(e\), with zero value at \(e=0\); its central coefficient is zero. On each compact complex \(e\)-disk, its normal majorant is bounded by a constant times the input energy \(E\). Thus (4) permits integration of its series, giving

\[
U_C(e)=A_C(e)-12M_C\sqrt e,\qquad
A_C\text{ entire},\quad A_C(0)=-1,
\]

\[
M_C=\int_{\Omega_C}\mathbf1_{J=0}\sqrt E\,u_C(E,J)\,d\omega.
\tag{7}
\]

Equivalently,
\[
\mathscr U_C(z):=A_C(z^2)-12M_Cz
\]

is an entire function of \(z\), whose positive real values equal \(U_C(z^2)\). This continuation retains the scalar rank term exactly.

## Strict independence theorem

**Theorem.** On every scalar energy interval of positive length with closure contained in \((0,C)\),

\[
\boxed{u_{C,0}\notin\mathcal W_N.}
\tag{8}
\]

In particular, the true threshold row and all \(N+2\) augmented thermal rows are linearly independent there. This holds for every fixed \(C\ge2\) and finite \(N\), without assuming \(M_C\ne0\).

Suppose instead that \(U_C(e)=F(e)\) almost everywhere on such an interval, where
\[
F(e)=\sum_{n=32}^{L}a_n\widehat w_n(e).
\]

The continuous difference vanishes throughout the interval. Both \(\mathscr U_C(z)\) and \(F(z^2)\) are entire, so the identity theorem extends their equality to all complex \(z\). Comparing odd parts gives \(M_C=0\), while evaluation at zero gives \(F(0)=-1\). Thus \(F\) is nonzero and
\[
|F(e)|=|U_C(e)|\le1+K_C\sqrt e\qquad(e>0).
\tag{9}
\]

Let \(m\) be the largest index with \(a_m\ne0\). Evaluate the entire interior continuation at
\[
e=C(1+t^2),\qquad t>0,\qquad x=-t^2.
\]

The exact series, or the Bessel connection formula, give

\[
P_n(-t^2)=(-1)^nt^nJ_n(\lambda t),\qquad
Q_n(-t^2)=t^{-n}J_n(\lambda t).
\tag{10}
\]

For each fixed integer \(n\), the real large-argument expansion is

\[
J_n(\lambda t)=
\sqrt{\frac2{\pi\lambda t}}
\cos\left(\lambda t-\frac{n\pi}{2}-\frac\pi4\right)
+O_{n,\lambda}(t^{-3/2}).
\]

This is the standard fixed-order expansion in [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3); the continuation in (10) also follows from [DLMF 10.27.6](https://dlmf.nist.gov/10.27.E6), both inspected on 2026-09-23. Consequently,

\[
F(C(1+t^2))=
A_m t^{m-1/2}
\cos\left(\lambda t-\frac{m\pi}{2}-\frac\pi4\right)
+O(t^{m-3/2}),
\]

\[
A_m=\frac{(-1)^ma_m}{d_m}\sqrt{\frac2{\pi\lambda}}\ne0.
\tag{11}
\]

Lower-index \(P_n\) terms have at least one lower power of \(t\), and every \(Q_{n+1}\) term decays. They cannot cancel the displayed leading term. Use explicitly the sequence
\[
t_k=\frac{2\pi k+m\pi/2+\pi/4}{\lambda},
\]

on which the cosine equals one. Equation (11) then contradicts (9), since (9) is \(O(t_k)\) while \(m-1/2>1\). This proves (8).

The argument fixes \(C\), the finite order family, and its coefficients before sending \(t\) to infinity. It therefore proves independence at every member of a growing family \(N=N(a)\), but does not provide a uniform large-\(a\) separation estimate. Using the decaying physical exterior window in place of the entire continuation in (10) would invalidate this proof.

## Exact correction capacity

Return to \(C=a/4\) and the scalar shell
\[
\mathcal D_a=\{(E,0):a/5<E<21a/100\}.
\]

Let \(r_*\) already satisfy the augmented thermal conditions, and optionally the angular condition in [spinning-moment-correction.md](spinning-moment-correction.md). Write

\[
e=s-\theta(n_a+r_*),\qquad
\theta(y)=\mathfrak a(P_C^{-1}y\,d\omega).
\]

Define the exact weighted distance

\[
\boxed{\Delta^+_{N,a}
=\inf_{f\in\mathcal W_N}
\int_{\mathcal D_a}H_{a,0}(E)
|u_{C,0}(E)-f(E)|\,\frac{dE}{E}>0.}
\tag{12}
\]

Strict positivity follows from (8), positive weight, and closedness of a finite-dimensional subspace in weighted \(L^1\). The exact least relative norm of a scalar correction preserving every augmented moment and changing the true threshold by \(e\) is

\[
\boxed{
\min_{\substack{\langle f,q\rangle=0\ (f\in\mathcal W_N)\\
\langle u_C,q\rangle=e,\ q=0\ {\rm a.e.\ on}\ \mathcal D_a^c}}
\|q/H_a\|_\infty
=\frac{|e|}{\Delta^+_{N,a}}.}
\tag{13}
\]

For necessity, subtract any \(f\in\mathcal W_N\) from \(u_C\) in the threshold pairing and apply weighted Hölder. For attainment, take a best approximant
\[
f_*\in\arg\min_{f\in\mathcal W_N}
\int_{\mathcal D_a}H_{a,0}|u_{C,0}-f|\,d\omega_0.
\]

It exists by finite dimensionality. The residual is a nonzero real-analytic function on a neighborhood of the closed shell, so its zero set there is finite. Differentiating the objective in every moment direction gives
\[
\int_{\mathcal D_a}H_{a,0}f\,
\operatorname{sgn}(u_{C,0}-f_*)\,d\omega_0=0
\quad(f\in\mathcal W_N).
\]

Hence an explicit optimal correction is

\[
\boxed{q_0(E)=
\frac{e}{\Delta^+_{N,a}}H_{a,0}(E)
\operatorname{sgn}(u_{C,0}(E)-f_*(E))}
\tag{14}
\]

on the scalar shell, zero elsewhere and on endpoint/null sets. It has finitely many sign changes at each fixed \(a,N\), with no uniform bound proved here. Formula (14) is zero when \(e=0\).

Every scalar correction pairs to zero with the angular row because \(\Psi_{a,0}=0\). Thus (14) preserves the angular condition as well. The complete family consisting of \(\mathcal W_N\), the true threshold row, and \(\Psi_a\) is strictly independent on the three-row region: restrict a relation first to the scalar row and use (8), then to the nonzero spin-one angular row. The latter nonvanishing retains its sufficiently-large-\(a\) assumption.

If the initial output fits relative reserve \(\varepsilon_0\), a sufficient and exact scalar-correction budget condition for an additional amplitude \(\sigma\) is
\[
|e|\le\sigma\Delta^+_{N,a}.
\tag{15}
\]

The resulting corrected output fits amplitude \(\varepsilon_0+\sigma\). This statement does not assert that (15) holds for a specified small \(\sigma\).

## Finite Gram realization

The independence theorem also makes a further Riesz update well defined. Use the augmented scalar basis from the common-moment theorem, with its positive Gram matrix \(G_+\) and weighted functions \(k_i(x)\). Put

\[
k_u(x)=\frac{H_{a,0}(a(1-x)/4)}{1-x}
u_{C,0}(a(1-x)/4),\qquad x\in I=[4/25,1/5],
\]

\[
\alpha_u=(\int_I k_i k_u)_i,\qquad
\beta_u=\int_I k_u^2,\qquad
\delta_u=\beta_u-\alpha_u^{\mathsf T}G_+^{-1}\alpha_u>0.
\]

The scalar relative correction

\[
z_q(x)=\frac{e}{\delta_u}
\left[k_u(x)-\sum_i(G_+^{-1}\alpha_u)_i k_i(x)\right],
\qquad
q_0(E)=H_{a,0}(E)z_q(1-4E/a)
\tag{16}
\]

preserves all augmented thermal moments and has true threshold \(e\). Its relative norm is exactly the supremum of the displayed finite function, and its \(L^2(I)\) norm is \(|e|/\sqrt{\delta_u}\). The old Markov derivative bound for the thermal module cannot be applied to \(k_u\) without a new proof. Computing (16) would also require certified values of the actual inverse row \(u_C\), which the thermal Gram certificates do not supply.

## Quantitative limitation

Let \(\varepsilon_{\rm com}\) be the optimal relative cost for the common thermal targets on the scalar shell. Their target functional, expressed in energy variables, is
\[
\mathcal L_{a,s}(f)=-\langle f,n_a\rangle-sf(0).
\]

The true-threshold target for shell output is \(d=s-\langle u_C,n_a\rangle\). For any best approximant \(f_*\) in (12), define

\[
\boxed{\mathcal R^+_{N,a}
=\frac{|d-\mathcal L_{a,s}(f_*)|}{\Delta^+_{N,a}}
=\frac{|s[1+f_*(0)]-\langle u_C-f_*,n_a\rangle|}
{\Delta^+_{N,a}}.}
\tag{17}
\]

The additional endpoint term \(s f_*(0)\) is essential after adding the value-one window. Weighted duality and the triangle inequality give the exact comparison for the optimal scalar cost with the true threshold also imposed:

\[
\boxed{\max\{\varepsilon_{\rm com},\mathcal R^+_{N,a}\}
\le\varepsilon_{\rm true}
\le2\varepsilon_{\rm com}+\mathcal R^+_{N,a}.}
\tag{18}
\]

For completeness, apply the lower bound to a pure thermal direction and to \(u_C-f_*\). For the upper bound, write a general combined direction as \(F=f+\alpha u_C\). The distance definition gives \(|\alpha|\Delta^+_{N,a}\le\|F\|_{H,1}\), while
\(\|f+\alpha f_*\|_{H,1}\le2\|F\|_{H,1}\). Splitting its target into
\(\mathcal L_{a,s}(f+\alpha f_*)+\alpha[d-\mathcal L_{a,s}(f_*)]\)
proves the upper bound. Strict independence ensures the combined functional is well defined and attained.

The common-moment theorem bounds \(\varepsilon_{\rm com}\) with a strictly negative rate for \(N=\lfloor a/16\rfloor\). It does not bound \(\mathcal R^+_{N,a}\). A strictly negative upper rate for the latter would suffice for an exponentially affordable true-threshold completion; the present independence proof supplies no such rate.

There is also an unavoidable energy tradeoff for every correction in (13), not only for spin-balanced corrections. Such a correction annihilates \(w_{32,C}\) itself. The exact value-one thermal identity therefore gives

\[
|\langle u_C,q\rangle|
\le\mathcal T_C\sqrt{\langle q,P_C^{-1}q\rangle},
\qquad \mathcal T_C\le e^{-4\pi C+O(\log C)}.
\]

Thus

\[
\boxed{\sqrt{\langle q,P_C^{-1}q\rangle}
\ge |e|e^{4\pi C-O(\log C)}.}
\tag{19}
\]

Conversely, the bounded correction in (14) has the finite but generally coarse upper bound

\[
\sqrt{\langle q,P_C^{-1}q\rangle}
\le\sqrt{\|P_C^{-1}\|}
\frac{|e|}{\Delta^+_{N,a}}\,
\|H_{a,0}\|_{L^2(\mathcal D_a,d\omega_0)}.
\tag{20}
\]

Neither estimate is a full-energy upper bound adequate for the repair construction. In particular, the previous existence of a small-reserve common-moment profile cannot be combined with strict positivity of (12) to assert a small-reserve exact-threshold profile.

## Review status

The complete proof, equations (1)–(20), passed [independent review](../work/augmented-threshold-review.md), including a second derivation of the Bessel growth and capacity arguments. The review checked the unrestricted physical output-energy bound, weighted treatment of the non-Hilbert row, exact continuation signs, additive asymptotic, attained correction quotient, Gram Jacobian, common-target endpoint term, and energy bounds. The interval and almost-everywhere support wording were clarified during review; no mathematical correction remains outstanding.
