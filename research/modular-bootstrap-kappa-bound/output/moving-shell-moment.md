# Moving shell moment obstruction

This note makes the next-window obstruction uniform over moving, narrowing, and coalescing positive shell shapes. The stronger conclusion does not require exact moment matching: any signed combination of a fixed number of ordered positive shapes has an adaptive thermal witness with a uniformly nonzero source overlap. After summing a shell output over spin at each energy, a bounded number of sign blocks therefore prevents the base-energy bound in the spatial shell criterion.

The assumptions are the canonical modular completion, positive finite-band compression, thermal closure, and vacuum source estimates used in [inverse-rate.md](inverse-rate.md), [finite-shell-moment.md](finite-shell-moment.md), and [spatial-construction.md](../work/spatial-construction.md). This is a necessary condition for that compact shell-control architecture. It does not prove a new feasible κ or an upper bound on the optimal κ of the full spectrum problem.

## Statement

Fix

\[
\kappa=\frac1{10},\qquad \beta=\frac15,\qquad
\gamma=\frac14,\qquad
b=\kappa a,\quad B=\beta a,\quad C=\gamma a.
\]

Write \(A=\Omega_C\setminus\Omega_B\), \(\nu_a=-\mathbf1_{0<E\le b}\mu_a^{\rm vac}\), and

\[
M_\gamma=\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}
=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},\qquad
\Lambda=4\pi(M_\gamma-\gamma).
\tag{1}
\]

Let \(m\ge1\) be fixed, and let \(0<\delta<\gamma-\beta\) be fixed. Consider any m nonzero positive finite ordinary measures \(\rho_{i,a}\), supported at energies in \([\beta a,(\gamma-\delta)a]\), whose supports are ordered in the following precise sense: after normalizing them to probability measures and writing \(y_i=E_i/a\), one has \(y_1<\cdots<y_m\) for product-almost every tuple. This includes arbitrary positive densities on ordered disjoint intervals, with no lower bound on their widths or separation. Their locations, shapes, masses, and rates of coalescence may depend on a.

Let \(v_{j,a}=v_C^{(32+j)}\), \(0\le j\le m\), be the exact threshold-vanishing thermal windows from the sharp theorem. For every sufficiently large a there are real coefficients \(\alpha_{j,a}\), depending on the shapes, such that

\[
W_a=v_{m,a}-\sum_{j=0}^{m-1}\alpha_{j,a}v_{j,a},
\qquad
\int W_a\,d\rho_{i,a}=0\quad(1\le i\le m),
\qquad
\max_{j<m}|\alpha_{j,a}|\le K_{m,\delta}.
\tag{2}
\]

The starting scale and constant are uniform over every permitted shape family. Moreover, there are uniform constants \(0<c_{m,\delta}<C_{m,\delta}<\infty\) such that

\[
c_{m,\delta}t_0(a)
\le |\langle W_a,\nu_a\rangle|
\le C_{m,\delta}t_0(a),
\qquad
t_0(a)=-\langle v_{0,a},\nu_a\rangle>0,
\qquad
\lim a^{-1}\log t_0(a)=\Lambda.
\tag{3}
\]

Consequently every signed combination of these shapes is annihilated by \(W_a\), regardless of its coefficients or of whether any selected window moment is matched. Any compact Hilbert seed \(\sigma_a\), supported in \(\Omega_C\), whose complete output there is the deletion source plus that shell output must satisfy

\[
\boxed{\liminf_{a\to\infty}a^{-1}
\log\sqrt{\langle\sigma_a,P_C\sigma_a\rangle}
\ge4\pi M_\gamma.}
\tag{4}
\]

The ordinary measures in (2) need not individually be scalar measures: since the witnesses depend only on energy, positive all-spin shapes can first be pushed forward to ordinary energy measures. A measure-level moment statement requires only finite mass. The seed-energy conclusion additionally requires the Hilbert output and seed hypotheses just stated; it does not insert atoms into Hilbert energy.

## Window regularity

Put \(x=1-y/\gamma\), \(\lambda=4\pi\gamma a\), and

\[
G_\ell(x)=
\frac{x^{\ell/2}-x^{-(\ell+1)/2}}{\ell+1/2}
-\frac{x^{(\ell+1)/2}-x^{-(\ell+2)/2}}{\ell+3/2}.
\]

On every fixed compact subinterval of \(0<y<\gamma\), the exact Bessel formulas imply

\[
\frac{v_{j,a}(ay)}{
\lambda x^{-1/4}e^{-\lambda(1-\sqrt x)}}
=G_{32+j}(x)+O(a^{-1})
\quad\hbox{in }C^m.
\tag{5}
\]

Here m and all Bessel orders are fixed. This differentiable assertion requires more than differentiating a real uniform error bound. To justify it, choose a fixed complex neighborhood of the compact x interval that avoids zero and the negative real axis. The exact formulas for the compact seed and its Hankel transform are analytic there. The fixed-order expansion of \(I_\ell(\lambda\sqrt x)\), uniform in a closed sector strictly inside \(|\arg z|<\pi/2\), gives an analytic \(O(a^{-1})\) remainder after removing the displayed common factor. Cauchy's estimate on a smaller fixed neighborhood gives every fixed derivative bound in (5). The sector form used here is [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1), version 1.2.8, inspected on 2026-09-22; the exact normalization and denominator expansion are equations (17)–(19) of the sharp theorem.

Since \(G_{32}>0\) on \(0<x<1\), the exact denominator window is positive on the compact interval for all sufficiently large a. Thus

\[
u_{j,a}(y)=\frac{v_{j,a}(ay)}{v_{0,a}(ay)}
\longrightarrow
u_j(y)=\frac{G_{32+j}(1-y/\gamma)}{G_{32}(1-y/\gamma)}
\quad\hbox{in }C^m,
\qquad u_{0,a}=u_0=1.
\tag{6}
\]

We use (6) on \(K=[\kappa,\gamma-\delta]\), with a slightly larger compact interval for the complex-neighborhood argument.

## Confluent positivity

Set \(z=-\tfrac12\log(1-y/\gamma)>0\). The exact leading-coefficient identity is

\[
G_\ell(1-y/\gamma)=4e^{z/2}F_{\ell+1}(z),
\qquad
F_n(z)=\int_0^z\sinh(nt)\sinh(t/2)\,dt.
\tag{7}
\]

For distinct positive \(n_1,\ldots,n_p\), every nonzero linear combination of the functions \(\sinh(n_i z)\) has at most \(p-1\) positive zeros, counted with multiplicity. Indeed, it is an odd linear combination of at most \(2p\) exponentials with distinct real exponents. A nonzero combination of r such exponentials has at most \(r-1\) real zeros counted with multiplicity: multiply by \(e^{-\lambda_{\min}z}\), where \(\lambda_{\min}\) is the smallest exponent, differentiate, and induct using Rolle's theorem. If the odd combination had p positive zeros, it would also have p negative zeros and a zero at the origin, contradicting that bound.

Every nonzero combination \(F=\sum c_iF_{n_i}\) therefore also has at most \(p-1\) positive zeros counted with multiplicity. Otherwise its p positive zeros together with \(F(0)=0\) would force at least p positive zeros of

\[
F'(z)=\sinh(z/2)\sum_i c_i\sinh(n_i z),
\]

which is impossible. This proves the extended Chebyshev property directly, including multiple zeros. Division by the positive common function \(F_{33}\), and the increasing change of variable \(y\mapsto z\), preserve zero multiplicity. Hence every initial family \(u_0,\ldots,u_{p-1}\) is an extended Chebyshev system on K.

Its ordinary ordered evaluation determinants are positive by the strict total positivity proof in the finite-shell theorem: expand \(\sinh(nt)\) in positive odd powers, apply Cauchy–Binet, and integrate against the ordered step kernel in (7). Every confluent evaluation determinant is nonzero by the zero-count argument. Its orientation is positive by approaching it with strictly ordered distinct nodes and dividing by the positive within-cluster Vandermonde factors.

For \(p\le m+1\), define

\[
D_{p,a}(y_1,\ldots,y_p)
=\det[u_{j,a}(y_i)]_{j=0,\ldots,p-1;\ i=1,\ldots,p},
\qquad
V_p(y)=\prod_{i<k}(y_k-y_i).
\]

The quotient \(D_{p,a}/V_p\) has a continuous extension to the closed ordered simplex in \(K^p\). Newton column operations express it as the determinant of columns of divided differences of orders \(0,\ldots,p-1\). The integral formula for divided differences shows that this extension depends continuously, uniformly over the simplex, on the functions in \(C^{p-1}\). Equation (6), confluent positivity, and compactness therefore give constants

\[
0<c_p\le \frac{D_{p,a}(y)}{V_p(y)}\le C_p<\infty
\tag{8}
\]

for every sufficiently large a, uniformly even when nodes approach arbitrary collisions. The same divided-difference formula bounds the absolute quotient by a uniform constant when one of the first m function rows is replaced by \(u_{m,a}\); positivity of that replacement determinant is not needed.

## Averaged interpolation

Normalize each shape by its positive zeroth-window moment:

\[
M_{i,a}=\int v_{0,a}(E)\,d\rho_{i,a}(E)>0,
\qquad
d\mu_{i,a}(y)=M_{i,a}^{-1}v_{0,a}(ay)\,d\rho_{i,a}(ay).
\tag{9}
\]

The latter notation denotes the pushforward to \(y=E/a\); each \(\mu_i\) is a probability measure. Put

\[
\mathsf A_{ji}=\int u_{j,a}(y)\,d\mu_i(y)\quad(j<m),
\qquad
b_i=\int u_{m,a}(y)\,d\mu_i(y),
\qquad
\alpha^{\mathsf T}=b^{\mathsf T}\mathsf A^{-1}.
\tag{10}
\]

Multilinearity and Fubini express each determinant as an average of point-evaluation determinants. Let

\[
Z_a=\int V_m(y_1,\ldots,y_m)\,
d\mu_1(y_1)\cdots d\mu_m(y_m)>0.
\]

The ordering hypothesis gives strict positivity almost everywhere, although \(Z_a\) may be arbitrarily small. By (8),

\[
c_mZ_a\le\det\mathsf A\le C_mZ_a.
\tag{11}
\]

Thus the exact matrix is invertible. Cramer's rule for \(\alpha_j\) replaces a row of \(\mathsf A\) by \(b^{\mathsf T}\). The replacement determinant is bounded by \(KZ_a\), from the last assertion after (8). Consequently

\[
|\alpha_j|\le K/c_m
\tag{12}
\]

uniformly over all shape choices and all rates of collision. The raw inverse \(\mathsf A^{-1}\) need not be uniformly bounded; only this next-row interpolation functional is.

Define

\[
q_a(y)=u_{m,a}(y)-\sum_{j<m}\alpha_j u_{j,a}(y).
\]

The augmented averaged determinant with last column \((u_{j,a}(\kappa))_{j=0}^m\) equals \(\det(\mathsf A)q_a(\kappa)\). Moving that source column to the first position requires m transpositions. Its pointwise Vandermonde equals

\[
V_m(y_1,\ldots,y_m)\prod_{i=1}^m(y_i-\kappa).
\]

Using (8), (11), and \(y_i\ge\beta>\kappa\) proves

\[
(-1)^mq_a(\kappa)
\ge\frac{c_{m+1}}{C_m}(\beta-\kappa)^m>0.
\tag{13}
\]

An upper bound independent of the shapes follows from (12) and boundedness of the u functions. Equations (10) and (12) prove the annihilator statement (2).

## Signed source remainder

For every fixed \(0\le j\le m\), the source concentration established in the finite-shell theorem gives

\[
t_j(a)=-\langle v_{j,a},\nu_a\rangle,
\qquad
\frac{t_j(a)}{t_0(a)}\longrightarrow u_j(\kappa),
\qquad
\lim a^{-1}\log t_0(a)=\Lambda.
\tag{14}
\]

The scalar denominator-one vacuum term is positive and concentrates at \(E/a=\kappa\), since \(\kappa<\gamma/(1+\gamma)\). The all-spin vacuum estimate suppresses energies macroscopically below κ, and the signed remainder is exponentially smaller. The scalar numerator's zero at E=0 is retained in the source estimate; the reference measure \(dE/E\) is never integrated there against a constant bound.

The error in (14) is independent of the shape family. By (6) and the uniform coefficient bound (12),

\[
-\frac{\langle W_a,\nu_a\rangle}{t_0(a)}
=\frac{t_m}{t_0}-\sum_{j<m}\alpha_j\frac{t_j}{t_0}
=q_a(\kappa)+o(1),
\tag{15}
\]

uniformly over all permitted shapes. Equations (13) and (15) prove (3), including eventual sign \(\operatorname{sgn}\langle W_a,\nu_a\rangle=(-1)^{m+1}\). No concentration rate stronger than convergence is needed. In particular, no small signed-source remainder is multiplied by the possibly large raw matrix inverse.

## Energy implication

Let \(U_{j,a}=\mathbf1_{\Omega_C}v_{j,a}\) denote the all-spin truncation. The inherited window energy bound is

\[
\langle U_{j,a},P_CU_{j,a}\rangle
\le\operatorname{poly}_{m,\delta}(a)e^{-8\pi\gamma a}
\quad(0\le j\le m).
\]

Positivity of the form and (12) give the same bound for \(U_{W,a}=\mathbf1_{\Omega_C}W_a\). If the compact seed has complete output \(\nu_a+r_a\,d\omega\) in \(\Omega_C\), then

\[
|\langle W_a,\nu_a+r_a\,d\omega\rangle|
=|\langle U_{W,a},P_C\sigma_a\rangle|
\le\sqrt{\langle U_{W,a},P_CU_{W,a}\rangle}
\sqrt{\langle\sigma_a,P_C\sigma_a\rangle}.
\tag{16}
\]

For any signed combination of the lower-shell shapes, its pairing vanishes exactly. Equations (3) and (16) prove (4). This argument includes all cancellation in the complete compact seed, and imposes no threshold condition. Each witness already vanishes at the scalar threshold.

As a special case, if a signed combination matches the first m windows exactly, its next-window overlap equals the left side of (15) times \(-t_0\), because all subtracted moments vanish. Thus the unmatched next window retains exact exponential rate Λ uniformly over moving and coalescing shapes. This strengthens the fixed-geometry result without assuming a well-conditioned raw inverse.

## Full shell and sign complexity

Now take a general real shell numerator \(r_{a,J}(E)\), supported in A, satisfying the critical reserve bound

\[
|r_{a,J}(E)|\le\varepsilon H_{a,J}(E),\qquad
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
e^{2\pi\sqrt a\mathcal S(E,J)},
\tag{17}
\]

with fixed \(\varepsilon<\infty\). This uses H as the integrated reserve defined in the spatial criterion, not as a pointwise vacuum lower bound at a spin edge.

Choose \(\delta=10^{-4}\). Then

\[
\sqrt\gamma+\sqrt{\gamma\delta}=0.505<M_\gamma.
\tag{18}
\]

The strict inequality is exact: \(1/\sqrt{10}>63/200\) and \(\sqrt{3/80}>19/100\), whose lower bounds sum to \(101/200=0.505\).

Push the lower portion of \(r_a\,d\omega\) forward under the energy map:

\[
\rho_a(D)=\sum_J\int_{\substack{(E,J)\in A\\
E/a\in D\cap[\beta,\gamma-\delta]}}
r_{a,J}(E)\,d\omega_J(E).
\tag{19}
\]

This is a finite signed ordinary measure on the macroscopic energy interval. Spin-edge singularities are integrable, and the shell stays away from zero. Since r is a numerator density, the pushed-forward measure is absolutely continuous. Say that it has at most m sign blocks if it can be partitioned into at most m ordered energy intervals on each of which its density has constant sign almost everywhere. Null intervals are ignored; no lower width, gap, or mass is required. This definition concerns the net energy measure after summing over spin, not a separate count on each spin row.

For \(\ell\le m\) nonzero blocks, use the positive absolute restrictions of (19) as the \(\ell\) ordered shapes. The preceding construction with orders \(32,\ldots,32+\ell\) supplies an adaptive \(W_a\) annihilating the entire lower portion, with uniformly bounded coefficients. Taking the minimum or maximum of finitely many constants makes all estimates uniform over \(0\le\ell\le m\); for \(\ell=0\), use \(W_a=v_{0,a}\).

The remaining shell strip may contain energies up to \(2C\), where the windows need not be positive. No positivity assertion is needed there. The fixed-order Bessel bounds, using monotonicity of their positive power series below the cutoff, give throughout \((\gamma-\delta)a\le E<C\),

\[
|v_{j,a}(E)|\le\operatorname{poly}_m(a)
e^{-4\pi(\gamma-\sqrt{\gamma\delta})a}.
\]

For \(E\ge C\) the exterior bound has the stronger rate \(-4\pi\gamma\). On \(\Omega_C\), the reserve is at most \(\epsilon_0a^{-10}e^{4\pi\sqrt\gamma a}\). The inherited all-spin cumulative estimate \(N(R)=\sum_J\int_{E\le R}E\,d\omega_J\le3R^2\) bounds the shell's reference mass by \(N(2C)/B\le12C^2/B=O(a)\). Therefore (12), (17), and (18) imply

\[
|\langle W_a,\mathbf1_{E\ge(\gamma-\delta)a}
r_a\,d\omega\rangle|
\le\operatorname{poly}_m(a)
e^{4\pi(\sqrt\gamma-\gamma+\sqrt{\gamma\delta})a}
=o(t_0(a)).
\tag{20}
\]

The overlap on the full shell plus source consequently still has rate Λ, and (16) proves (4) for every reserve-bounded profile whose net lower-shell energy measure has at most m sign blocks. This includes arbitrary a-dependent sign-block locations and shapes and arbitrary all-spin cancellations inside each energy fiber.

Finally,

\[
M_\beta=\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}
=\frac1{\sqrt{10}}+\frac1{\sqrt{50}}<M_\gamma.
\]

Suppose a reserve-bounded compact shell construction achieves the spatial criterion's base-energy upper rate \(\limsup a^{-1}\log\sqrt{\langle\sigma_a,P_C\sigma_a\rangle}\le4\pi M_\beta\). Then its lower-strip energy-aggregated sign-block count must tend to infinity as a tends to infinity. Otherwise some fixed m would bound that count along a sequence tending to infinity; the uniform proof above would give lower rate \(4\pi M_\gamma\) along that sequence, contradicting the upper bound.

## General geometry

The argument also applies to any fixed parameters

\[
0<\kappa<\beta<\gamma<1,
\qquad
M_\gamma=M(\kappa,\gamma)>\sqrt\gamma,
\]

where

\[
M(\kappa,\eta)=\max_{0\le x\le\kappa}
\bigl[\sqrt x+\sqrt{\eta(\eta-x)}\bigr].
\tag{21}
\]

Keep the same vacuum-only deletion source, shaped shell, reserve, compact Hilbert seed, and inherited analytic premises. Define

\[
\xi_* =\min\{\kappa,\gamma/(1+\gamma)\}<\beta.
\tag{22}
\]

The phase \(\sqrt x+\sqrt{\gamma(\gamma-x)}\) is strictly concave and has the unique maximizer \(\xi_*\) on the source interval. The source cancellation proof in equations (35)–(38) of [inverse-rate.md](inverse-rate.md) supplies the positive leading contribution and strictly smaller signed remainder for these parameters. Positivity and concentration at the unique maximizer therefore give

\[
\frac{t_j(a)}{t_0(a)}\longrightarrow u_j(\xi_*),
\qquad
\lim a^{-1}\log t_0(a)=4\pi(M_\gamma-\gamma).
\tag{23}
\]

This also covers an interior maximizer or the transition \(\kappa=\gamma/(1+\gamma)\): only uniqueness and the strict exponent gap away from the maximizer are used, not a nonzero endpoint derivative.

Choose any fixed

\[
0<\delta<\min\left\{\gamma-\beta,
\frac{(M_\gamma-\sqrt\gamma)^2}{\gamma}\right\}.
\tag{24}
\]

Apply the confluent determinant proof on \([\xi_*,\gamma-\delta]\). Its residual lower bound is now

\[
(-1)^m q_a(\xi_*)
\ge\frac{c_{m+1}}{C_m}(\beta-\xi_*)^m>0.
\]

Equation (24) makes the full upper-shell strip strictly smaller than the source exponential rate. Hence every reserve-bounded shell with a uniformly bounded number of energy-aggregated sign blocks below \((\gamma-\delta)a\) again forces

\[
\liminf a^{-1}\log\sqrt{\langle\sigma_a,P_C\sigma_a\rangle}
\ge4\pi M(\kappa,\gamma).
\tag{25}
\]

Any such family with a compact-energy upper rate strictly below this value must have lower-strip sign-block count tending to infinity. In particular,

\[
M(\kappa,\beta)<M(\kappa,\gamma),
\]

because \(\sqrt{\eta(\eta-x)}\) strictly increases with \(\eta>x\); evaluating the γ-phase at a maximizer of the β-phase makes the strict inequality explicit. Thus the base-energy target is strictly smaller. The additional inequality \(M(\kappa,\beta)<\sqrt\gamma\), when it holds, is the separate remote-tail affordability condition of the spatial criterion.

The strict premise \(M(\kappa,\gamma)>\sqrt\gamma\) is essential for this particular strip argument. No conclusion at equality is claimed. Separately, the algebraic rate theorem in [rate.md, Proposition 3–4](rate.md) implies this strict premise for every fixed \(\gamma>\kappa\) when \(\kappa>\kappa_g=(5\sqrt5-11)/2\). Applying (25) there identifies a necessary growing-oscillation mechanism within the specified shell-control architecture. It remains distinct from an impossibility statement for full admissible spectra or a conclusion about the golden endpoint.

## Scope

The new exclusion concerns a bounded number of ordered positive shape components, and more intrinsically a bounded number of sign blocks in the net lower-shell energy measure. Exact moment matching is unnecessary. There is no uniformity in growing m, so this result supplies no quantitative growth rate for the required sign complexity. It does not exclude a fixed collection of signed basis functions whose shapes themselves have increasing oscillation count, unordered overlapping positive shapes with arbitrarily alternating aggregate sign, or a growing family of controls. The required Schur-energy upper bound, exact threshold control, and a successful signed shell construction remain open.

The proof is analytic. It uses no finite-matrix extrapolation, numerical quadrature, or spectral enumeration. The collision estimate relies on confluent positivity and the shared Vandermonde factor, rather than inferring uniformity from distinct fixed-node determinants. The independent [review](../work/moving-shell-review.md) checks the complete argument and its parameter scope.
