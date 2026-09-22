# Scalar response capacity after polynomial row matching

Date: 2026-09-23. Independent verification of the scalar continuation argument proposed for the two families in [row-polynomial-cost.md](row-polynomial-cost.md). The argument passes: on every positive scalar open interval, the actual inverse response row is independent of every finite family of nonnegative half-integer powers. Consequently an additional scalar shell correction can preserve all existing polynomial row moments, ordinary scalar mass, and the input rank overlap while imposing any prescribed inverse response. The resulting capacity is strictly positive at each fixed scale; no affordable asymptotic cost is proved.

## Scalar continuation and growth

Use the shaped band and the notation of [scalar-response-row.md](scalar-response-row.md), equations (1), (2), (7), and (8):
\[
P_C=I+Q_C+12|g_C\rangle\langle g_C|,
\qquad g_C(E,J)=\mathbf1_{J=0}\sqrt E,
\]
\[
\psi=P_C^{-1}g_C,\qquad
\eta=\langle g_C,\psi\rangle>0,\qquad
\alpha=1-12\eta<0,
\qquad C\ge\frac38.
\tag{1}
\]
The strict sign follows from [scalar-rank-positivity.md](scalar-rank-positivity.md), equations (6) and (10a). The scalar measure is \(d\omega_0=dE/E\), and the scalar input interval is \((0,C]\). In particular \(\|g_C\|^2=C\).

Here \((Q\psi)_0(e)\) denotes integration of the original kernel against the compact input \(\psi\), evaluated at arbitrary scalar output energy e. It is not an additional application of a cutoff projection at that output. The scalar output specialization of [the canonical kernel](concentration-transfer.md), equation (5), has no central term. Its subtracted cosine series is entire in e and vanishes at zero. On each compact complex e-set it is bounded by a constant times E, uniformly over the finitely many input spins and \(0<E\le2C\). Indeed each cosine is entire in e, subtraction removes the constant term, and the remaining denominator bound is a convergent multiple of \(\sum_{l\ge1}l^{-2}\). Since
\[
\int_{\Omega_C}E|\psi|\,d\omega<\infty,
\]
Cauchy–Schwarz and normal convergence justify the integral continuation. Thus
\[
F(e):=(Q\psi)_0(e)
\quad\text{is entire in e},\qquad F(e)=O(e)\quad(e\to0).
\tag{2}
\]
This is also the scalar regularity used in the cited response note, equations (3) and (9).

The global positive-energy growth needs the compact-input, unrestricted-output form of the inherited [global kernel estimate](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md), (GI5). Set
\[
D_C=\max(2,2C),\qquad D_0=345895983.
\]
Every shaped input has \(E\le D_C\). GI5 assumes only that the input energy is at most its stated cutoff and that both input and output are physical; it does not require \(e\le D_C\). GI6 and Cauchy–Schwarz therefore give, for every \(e>0\),
\[
\begin{aligned}
|(\mathcal R\psi)_0(e)|
&\le D_0(1+\log D_C)\sqrt e
\int_{\Omega_C}\sqrt E|\psi|\,d\omega\\
&\le\sqrt3D_0D_C(1+\log D_C)\|\psi\|\sqrt e.
\end{aligned}
\tag{3}
\]
This keeps the scalar input factor \(\sqrt E\); it never integrates a constant against \(dE/E\) near zero. Since the rank convention is exactly
\[
(\mathcal R\psi)_0(e)=F(e)+12\eta\sqrt e,
\]
(3) implies \(F(e)=O_{C,\psi}(\sqrt e)\) on the entire physical scalar axis.

The equation \(P_C\psi=g_C\) gives the continuous representative
\[
\psi_0(e)=\alpha\sqrt e-F(e)\qquad(0<e<C).
\tag{4}
\]
Its continuation in \(s=\sqrt e\) is the entire function
\[
\widetilde\psi(s)=\alpha s-F(s^2),
\qquad
\widetilde\psi(s)=\alpha s+O(s^2)\quad(s\to0),
\qquad
\widetilde\psi(s)=O_{C,\psi}(s)\quad(s\to+\infty).
\tag{5}
\]
Only the continued expression is evaluated beyond the input band. No inverse equation outside that band is asserted.

## Independence on a scalar interval

Let \(I\) be any nonempty open interval with \(\overline I\subset(0,C)\). For every finite integer \(M\ge0\),
\[
\boxed{\psi_0|_I\notin
\operatorname{span}\{E^{k/2}:0\le k\le M\}|_I.}
\tag{6}
\]
To prove this, suppose \(\psi_0(E)=\sum_{k=0}^M c_kE^{k/2}\) almost everywhere on I. Continuity makes the equality pointwise there. The entire identity theorem applied in s to (5) then gives
\[
\widetilde\psi(s)=\sum_{k=0}^M c_ks^k
\quad\text{for all }s\in\mathbb C.
\]
Its growth as \(s\to+\infty\) makes every \(c_k\) with \(k\ge2\) vanish. Its expansion at zero gives \(c_0=0\) and \(c_1=\alpha\), with absent coefficients interpreted as zero. Hence \(\psi_0(E)=\alpha\sqrt E\) throughout the scalar input interval. Because g has no spinning components,
\[
\eta=\langle g_C,\psi\rangle
=\int_0^C\sqrt E\,\alpha\sqrt E\,\frac{dE}{E}
=\alpha C<0,
\]
contradicting (1). This proves (6). Equality in a weighted function space also leads to this contradiction, since every weight used below is strictly positive on I.

## Preservation of the polynomial family

Use the benchmark and shell of [row-polynomial-cost.md](row-polynomial-cost.md), equations (1), (2), and (8):
\[
a\ge100,\quad C=a/4,\quad
I=I_a=(9a/40,6a/25),\quad H(E)=H_{a,0}(E)>0.
\tag{7}
\]
The scalar patch \(I\times\{0\}\) lies strictly inside \(\Omega_C\setminus\Omega_B\), away from zero. At each finite degree L define the scalar restriction of the constraints to be preserved by
\[
V_1=\operatorname{span}\{1,E,\ldots,E^L,\sqrt E\},
\qquad
V_2=\operatorname{span}\{E^{k/2}:0\le k\le2L+1\}.
\tag{8}
\]
For the first polynomial family, use \(V_1\); this appends preservation of the already existing value of the g overlap. That value need not be zero. For the second family, use \(V_2\); its g overlap is already matched to zero. Both spaces contain the ordinary scalar constant and the rank row \(\sqrt E\), and (6) says that neither contains \(\psi_0|_I\).

Let \(f_0=n_a+r_0\) be either matched numerator, and let t be any prescribed real value of the inverse response. Set
\[
\delta=t-\langle\psi,f_0\rangle.
\tag{9}
\]
This is a finite Hilbert pairing. A scalar correction q supported on I, satisfying
\[
\int_I v(E)q_0(E)\,\frac{dE}{E}=0\quad(v\in V_i),
\qquad
\int_I\psi_0(E)q_0(E)\,\frac{dE}{E}=\delta,
\tag{10}
\]
preserves every old condition on all nonzero spin rows because it vanishes there. It preserves every scalar polynomial or half-power condition, including ordinary mass, and it preserves the input g overlap. Self-adjointness of \(P_C^{-1}\) gives the exact output identity
\[
\langle g_C,P_C^{-1}(f_0+q)\rangle
=\langle\psi,f_0+q\rangle=t.
\tag{11}
\]
Taking \(t=0\) cancels the square-root response coefficient in [scalar-response-row.md](scalar-response-row.md), equation (3). The scalar constant is a legitimate local test on I although it is not a Hilbert vector on \((0,C]\). Its old source pairing is an ordinary absolutely convergent integral; (10) preserves that integral without reinterpreting it as a global Hilbert pairing.

## Exact capacity and Gram correction

Write V for either space in (8), and define
\[
\boxed{\Delta_I(V)=\inf_{v\in V}
\int_I H(E)|\psi_0(E)-v(E)|\,\frac{dE}{E}>0.}
\tag{12}
\]
It is finite because the functions and positive weight are bounded on the closure of I. Its positivity follows from (6) and closedness of the finite-dimensional space V in \(L^1(I,H\,dE/E)\). The exact cost of the separate response correction is
\[
\boxed{\min_{q\text{ satisfying }(10)}
\|q_0/H\|_{L^\infty(I)}
=\frac{|\delta|}{\Delta_I(V)}.}
\tag{13}
\]
For the lower bound subtract any v in V in the response pairing. For attainment, the functional on \(V+\mathbb R\psi_0\) that vanishes on V and takes value \(\delta\) on \(\psi_0\) has weighted \(L^1\) norm \(|\delta|/\Delta_I(V)\). Real Hahn–Banach and \((L^1)^*=L^\infty\) give a representative u with that norm; taking \(q_0=Hu\) proves (13). Such q is a Hilbert numerator and an ordinary finite measure density, supported only on the permitted scalar shell. Values at the endpoints can be set to zero; no atoms occur.

For an explicit Riesz formula choose an independent real basis \(\phi_1,\ldots,\phi_p\) of V and put
\[
G_{ij}=\int_I H^2\phi_i\phi_j\,\frac{dE}{E},
\qquad h_i=\int_I H^2\phi_i\psi_0\,\frac{dE}{E},
\]
\[
\chi=\psi_0-\sum_i(G^{-1}h)_i\phi_i,
\qquad s_\psi=\int_I H^2\chi^2\,\frac{dE}{E}>0.
\tag{14}
\]
The Gram matrix is positive definite and the last strict inequality follows from (6). Then
\[
q_0(E)=\frac{\delta}{s_\psi}H(E)^2\chi(E)\mathbf1_I(E),
\qquad q_J=0\quad(J\ne0)
\tag{15}
\]
satisfies (10) and has the finite costs
\[
\|q_0/H\|_{L^2(dE/E)}^2=\frac{\delta^2}{s_\psi},
\qquad
\|q_0/H\|_\infty
=\frac{|\delta|}{s_\psi}\|H\chi\|_\infty<\infty.
\tag{16}
\]
The first expression is the minimum weighted quadratic cost. These formulas are the scalar-patch specialization of the response note, equations (16)–(20), with the different old space V justified by (6).

## Scope

For every fixed a and finite L, the response capacity and Gram complement are finite and strictly positive. A nonzero prescribed correction has a finite, strictly positive minimum reserve cost; when \(\delta=0\), the zero correction has cost zero. The argument does not give an upper bound on that cost uniform in a or L, and does not retain either exponentially small cost rate proved for the original polynomial interpolant. In particular no conclusion is drawn that the additional correction fits a fixed positivity reserve. For a total reserve estimate one must add its cost to the old output cost by the triangle inequality.

Every ordinary row mass remains zero, so the direct central-kernel cancellation survives. In the second family, the direct rank cancellation also survives. Cancelling (11) with \(t=0\) removes one scalar branch of the inverse output; it does not bound the remaining analytic response, the full inverse energy, or the threshold, and it does not establish a complete spectrum. The GI5 growth bound, entire continuation, measure factors, and both capacity identities above were checked independently against the cited formulas; no numerical inverse or capacity evaluation is involved.
