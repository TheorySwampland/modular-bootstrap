# Quantitative datum for the scalar response capacity

Date: 2026-09-23. The scalar response capacity has an exact signed spectral-moment reduction and an explicit family of scalar tests that preserves all ordinary polynomial moments and the rank row. A quantitative pairing with one such test would give a lower capacity bound. No such lower pairing is presently established for the canonical inverse.

The known positivity, response normalization, entire continuation, growth bounds and sharp full inverse rate do not suffice by themselves: a comparison model satisfying these coarse properties has normalized capacity smaller than every fixed exponential when the polynomial degree grows linearly. This is a limitation of these estimates, not an obstruction for the canonical construction. The actual source defect must also be retained; a small capacity alone does not imply an expensive correction.

## Normalization and the actual defect

Use the canonical shaped compression and [response row](scalar-response-row.md):
\[
P=I+Q+12|g\rangle\langle g|>0,
\quad g=\mathbf1_{J=0}\sqrt E,
\quad C=a/4,\quad \psi=P^{-1}g,
\quad \eta=\langle g,\psi\rangle.
\tag{1}
\]
The scalar input interval is \((0,C]\), with measure \(dE/E\). The [response growth theorem](scalar-response-growth.md) gives \(\eta\ge C/2\). Put
\[
w=\psi/\eta,\qquad F(e)=(Q\psi)_0(e),\qquad f(e)=F(e)/\eta.
\]
Then
\[
\langle g,w\rangle=1,\qquad
w_0(e)=(\eta^{-1}-12)\sqrt e-f(e),
\]
\[
\boxed{\int_0^C f(E)\,\frac{dE}{\sqrt E}
=\frac C\eta-12C-1.}
\tag{2}
\]
The function f is entire in e and vanishes at zero. Define
\[
I=(u_-a,u_+a),\quad u_-=\frac{2001}{10000},\quad
u_+=\frac{2499}{10000},\qquad
V_L=\operatorname{span}\{1,E,\ldots,E^L,\sqrt E\}|_I.
\tag{3}
\]
Let \(H=H_{a,0}>0\) be the scalar reserve. The exact normalized capacity is
\[
\boxed{d_{I,L}:=\frac{\Delta_I(V_L)}\eta
=\operatorname{dist}_{L^1(I,H\,dE/E)}(w_0,V_L)
=\operatorname{dist}_{L^1(I,H\,dE/E)}(f,V_L)>0.}
\tag{4}
\]
Thus the negative square-root coefficient disappears from the distance exactly. It cannot itself lower-bound (4).

Let \(F_0=n_a+r_0\) be the actual matched numerator, with its full continuous all-spin vacuum deletion source, and suppose \(\langle g,F_0\rangle=0\). The exact additional reserve cost from [row response capacity](row-response-capacity.md) is
\[
\boxed{\mathfrak c(F_0)=
\frac{|\langle w,F_0\rangle|}{d_{I,L}}
=\frac{|\langle w,QF_0\rangle|}{d_{I,L}}.}
\tag{5}
\]
The second equality follows from \(Pw=g/\eta\), self-adjointness, and the matched g row. It preserves the source and shell pairing before taking an absolute value. The numerator is a full-spin pairing, while the denominator uses only the scalar trace. The scalar spectral formula below does not by itself provide the additional relation needed to evaluate this full-spin numerator.

Positivity supplies the valid but coarse bounds
\[
\|w\|^2\le\frac{\|P^{-1}\|}{\eta},\qquad
|\langle w,F_0\rangle|
\le\sqrt{\frac{\|P^{-1}\|}{\eta}}\,\|QF_0\|.
\tag{6}
\]
At \(C=a/4\), the prefactor has upper logarithmic rate at most \(\pi\), under the inherited sharp inverse theorem. This is only a numerator upper bound. It does not supply the denominator in (5).

## Exact canonical spectral measure

For physical compact input \((E,J)\in\Omega_C\), set
\[
\lambda_\pm(E,J)=2\pi\left|\sqrt{E+J}\pm\sqrt{E-J}\right|,
\qquad 0\le\lambda_\pm\le T:=4\pi\sqrt C.
\]
Let \(c_q(J)=S(0,J;q)\) be the Ramanujan sum, so \(|c_q(J)|\le q\). The scalar-output cosine product in the canonical kernel gives
\[
Q_{0J}(s^2,E)=\sum_{q\ge1}\frac{c_q(J)}q
\sum_{\varepsilon\in\{+,-\}}
\left[\cos\left(\frac{\lambda_\varepsilon s}q\right)-1\right].
\tag{7}
\]
There is no continued central term at scalar output. Define a finite signed measure \(\mu_\psi\) on \([0,T]\) by pushing forward the measures
\[
\frac{c_q(J)}q\left(\frac{\lambda_\varepsilon(E,J)}q\right)^2
\psi_J(E)\,d\omega_J(E)
\quad\text{under}\quad E\longmapsto\lambda_\varepsilon(E,J)/q,
\tag{8}
\]
and summing over the finite input spin set, q and the two signs. A zero frequency has zero coefficient in (8). The variation estimate
\[
\boxed{\|\mu_\psi\|_{\rm TV}
\le16\pi^2\zeta(2)\int_{\Omega_C}E|\psi|\,d\omega}
\tag{9}
\]
follows from \(\lambda_+^2+\lambda_-^2=16\pi^2E\). Its right side is finite by Cauchy–Schwarz. Normal convergence on compact complex s-sets then proves the exact formula
\[
\boxed{F(s^2)=\int_{[0,T]}
\frac{\cos(\omega s)-1}{\omega^2}\,d\mu_\psi(\omega).}
\tag{10}
\]
The integrand has its removable value \(-s^2/2\) at zero. In fact \(\mu_\psi\) has no mass there. Nonzero frequencies are not bounded away from zero, because q is unbounded.

There is quantitative control near zero, but no positive frequency gap:
\[
\boxed{|\mu_\psi|([0,r])
\le8\sqrt2\pi r\int_{\Omega_C}\sqrt E|\psi|\,d\omega
\le16\sqrt6\pi C\|\psi\|r.}
\tag{11}
\]
For each \(\lambda>0\),
\(\sum_{q:\lambda/q\le r}\lambda^2/q^2\le2\lambda r\).
Also \(\lambda_++\lambda_-\le4\sqrt2\pi\sqrt E\), and the inherited measure bound is \(\int_{\Omega_C}E\,d\omega\le12C^2\). These give (11). The measure can have either sign: positivity of P is not positivity of \(\psi\) or of (8).

Put \(\nu=\mu_\psi/\eta\) and
\[
k_C(\omega)=\frac{2}{\omega^2}
\left[\sqrt C-\frac{\sin(\omega\sqrt C)}\omega\right],
\qquad k_C(0)=\frac{C^{3/2}}3.
\]
The exact response normalization (2) becomes
\[
\boxed{\int k_C(\omega)\,d\nu(\omega)
=12C+1-\frac C\eta.}
\tag{12}
\]
This is one low-frequency-sensitive integral. It does not lower-bound any spectral moment of high degree.

More explicitly, the scalar arithmetic identity in [scalar row field](scalar-row-field.md) gives, for \(n\ge1\),
\[
\int\omega^{2n-2}\,d\mu_\psi
=2(8\pi^2)^n\langle b_n,\psi\rangle,
\]
\[
b_n(E,J)=A_n(J)P_n(E,J),\quad
P_0=1,\ P_1=E,\ P_n=2EP_{n-1}-J^2P_{n-2},
\]
\[
A_n(J)=\frac{\sigma_{-2n}(|J|)}{\zeta(2n+1)}\ (J\ne0),
\qquad A_n(0)=\frac{\zeta(2n)}{\zeta(2n+1)}.
\tag{13}
\]
Each \(b_n\) is a genuine Hilbert row on \(\Omega_C\). Consequently the Taylor coefficients are actual inverse cross-pairings, not free source moments:
\[
f(e)=\sum_{n\ge1}\frac{(-1)^ne^n}{(2n)!}
\int\omega^{2n-2}\,d\nu
=2\sum_{n\ge1}\frac{(-8\pi^2e)^n}{(2n)!}
\langle b_n,w\rangle.
\tag{14}
\]
Matching ordinary degree L removes the Taylor polynomial through L in the capacity. Adding g can remove a further direction in the distance. None of (9), (11) or (12) controls the remaining signed cross-pairings from below. In particular a positivity argument for \(P^{-1}\) as an order-preserving kernel is unavailable: \(g\ge0\), but the actual scalar \(P^{-1}g\) is negative near zero.

For comparison, the real cosine remainder does give the rigorous upper bound
\[
d_{I,L}\le
\frac{W_I U^{L+1}T^{2L}}{(2L+2)!}\,\|\nu\|_{\rm TV},
\qquad U=u_+a,\quad W_I=\int_IH(E)\,\frac{dE}{E}.
\tag{15}
\]
This uses a particular Taylor polynomial. Its direction is an upper bound; it is not a lower capacity certificate.

## An explicit response probe preserving the old row

The missing quantity can be localized to a concrete canonical pairing, without estimating the whole distance. Put \(N=L+1\), \(c=(\inf I+\sup I)/2\), \(h=(\sup I-\inf I)/2\), and write
\[
\mathcal P_n(E)=P_n^{\rm Leg}\left(\frac{E-c}{h}\right),
\qquad \beta_n=\int_I\sqrt E\,\mathcal P_n(E)\,dE.
\]
There is no collision with the two-variable polynomial \(P_n(E,J)\) in (13). Every \(\beta_n\), \(n\ge1\), is nonzero. Rodrigues' formula gives
\[
\beta_n=\frac{h^{n+1}}{2^n n!}
\int_{-1}^1(1-t^2)^n
\left.\partial_E^n\sqrt E\right|_{E=c+ht}\,dt,
\tag{16}
\]
whose sign is \((-1)^{n-1}\).

Define
\[
p_N(E)=\frac{\beta_{N+1}\mathcal P_N(E)
-\beta_N\mathcal P_{N+1}(E)}
{|\beta_{N+1}|+|\beta_N|},
\qquad q_N(E,J)=\mathbf1_{J=0}\mathbf1_I(E)E p_N(E).
\tag{17}
\]
Then \(|p_N|\le1\), and q annihilates every element of \(V_L\) against \(dE/E\). Its scalar g pairing vanishes by the numerator in (17). In particular
\[
\|q_N/H\|_\infty\le U/H_{\min},
\qquad H_{\min}=\inf_IH>0.
\]
Define the entire, explicitly finite-integral spectral kernel
\[
K_N(\omega)=\int_Ip_N(E)
\frac{\cos(\omega\sqrt E)-1}{\omega^2}\,dE.
\tag{18}
\]
The removable value is used at zero. Substitution \(E=s^2\) reduces this to integrals of an ordinary polynomial times cosine on a finite interval; each coefficient \(\beta_n\) is likewise an elementary finite sum. Thus defining this probe requires no new inverse solution or source replacement.

Its exact response pairing and lower certificate are
\[
\langle w,q_N\rangle=-\int K_N\,d\nu,
\qquad
\boxed{d_{I,L}\ge
\frac{H_{\min}}U\left|\int K_N\,d\nu\right|.}
\tag{19}
\]
The same construction for every \(N\ge L+1\) gives further probes if one pairing is small or zero. Some member of this complete sequence pairs nontrivially: otherwise the unnormalized Legendre pairings \(\int_I w_0(E)\mathcal P_N(E)\,dE\), for \(N\ge L+1\), would all have the same ratio to the nonzero pairings \(\beta_N\), forcing \(w_0\in V_L\) in \(L^2(I,dE)\), contrary to the established independence. This argument gives neither a bound on the required N nor a lower size for its pairing. A bounded group of measured pairings must be treated jointly or maximized; qualitative independence does not assert that the first probe pairs nontrivially.

A sufficient quantitative target is now unambiguous: bound one of the canonical signed numbers \(\int K_N\,d\nu\) from below, and bound the correlated actual numerator in (5) above. For example (19) gives
\[
\mathfrak c(F_0)\le
\frac{U\,|\langle w,QF_0\rangle|}
{H_{\min}|\int K_N\,d\nu|}
\quad\text{when the denominator is nonzero.}
\tag{20}
\]
Equation (13) expresses the required spectral data through the actual canonical inverse pairings \(\langle b_n,P^{-1}g\rangle\). An arithmetic cancellation or inverse-weighted coupling estimate for these pairings would address the missing information. A total variation upper bound or the single normalization (12) would not.

A finite inverse proxy also gives a rigorous version without assuming a sign. If \(\|P^{-1}-\widetilde P^{-1}\|\le e_M\) and \(\widetilde\psi=\widetilde P^{-1}g\), then
\[
\Delta_I(V_L)\ge
\frac{\bigl(|\langle\widetilde\psi,q_N\rangle|
-e_M\sqrt C\,\|q_N\|\bigr)_+}
{\|q_N/H\|_\infty},
\]
\[
|\langle\psi,F_0\rangle|
\le|\langle\widetilde\psi,F_0\rangle|
+e_M\sqrt C\,\|F_0\|.
\tag{21}
\]
The numerator here contains the actual all-spin source. This is a specific certificate to seek, not an evaluation of it. No quadrature or inverse computation has been performed.

## Limitation of the coarse hypothesis

The following comparison is deliberately not the canonical kernel. It shows why the preceding missing pairing cannot be inferred from positivity and the available scalar analytic bounds alone.

For \(C\ge25\), let
\[
\eta_*=C,\quad \alpha_*=1-12C,\quad
A_*:=\frac{6C^{3/2}}{1-\sin1},\qquad
F_*(E)=-A_*[1-\cos\sqrt{E/C}],
\]
\[
\psi_{*,0}(E)=\alpha_*\sqrt E-F_*(E)
\quad(0<E<C),\qquad \psi_{*,J}=0\ (J\ne0).
\tag{22}
\]
The identity
\(\int_0^C(1-\cos\sqrt{E/C})\,dE/\sqrt E
=2\sqrt C(1-\sin1)\)
gives \(\langle g,\psi_*\rangle=C\) exactly. Taylor bounds for sine give
\[
36C^{3/2}\le A_*\le54C^{3/2},\qquad
|F_*(e)|\le27\sqrt C\,e,\qquad
|F_*(e)|\le54C\sqrt e\quad(e>0),
\]
\[
|F_*(z)|\le27\sqrt C\,|z|e^{\sqrt{|z|/C}},
\qquad \|\psi_*\|^2\le1521C^3.
\tag{23}
\]
Thus the model is entire of order one half, has much smaller type than (10), and obeys the recorded scalar-origin and positive-axis growth bounds with polynomial constants. Its spectral measure is the positive measure
\(\mu_*=A_*C^{-1}\delta_{C^{-1/2}}\).
Its normalization is \(\int k_C\,d\mu_*=12C^2\). Here the compatibility with both integral bounds, not only their norm relaxations, is explicit. On \(0<E\le C/16\), (23) gives
\[
\psi_{*,0}(E)\le-(21C/4-1)\sqrt E
\le-\frac{17C}{4}\sqrt E,
\]
\[
\int E|\psi_*|\,d\omega\ge\frac{17C^{5/2}}{384},
\qquad
\int\sqrt E|\psi_*|\,d\omega\ge\frac{17C^2}{64}.
\]
These lower bounds in the right sides of (9) and the first bound in (11) dominate respectively \(54\sqrt C\) and \(54Cr\) for \(C\ge25\). The latter is a bound for the model measure on every \([0,r]\): it is zero below \(r=C^{-1/2}\), and at larger r its total mass is at most \(54\sqrt C\le54Cr\).

Even positivity and the sharp full inverse norm can be retained in an abstract realization. Choose a unit spinning vector z, orthogonal to the scalar vectors, put \(m=e^{-8\pi C}\), and define
\[
P_*:=I+\frac{|g\rangle\langle g|}C
-\frac{|\psi_*\rangle\langle\psi_*|}{\|\psi_*\|^2}
-(1-m)|z\rangle\langle z|.
\tag{24}
\]
Then \(P_*\psi_*=g\), \(0<P_*\le2I\), and its scalar block is at most \(2I\). On \(\operatorname{span}\{g,\psi_*\}\) its eigenvalues have sum 2 and product \(C/\|\psi_*\|^2\), so the inverse norm there is at most \(3042C^2\). Consequently \(\|P_*^{-1}\|=e^{8\pi C}\). The row \(((P_*-I-12gg^*)\psi_*)_0\) equals \(F_*\) on the input band. This does not identify \(P_*\) with the canonical arithmetic compression, or give its rank-removed kernel the canonical continuation for arbitrary inputs.

Nevertheless, truncating the cosine series through degree L gives
\[
\boxed{0<\frac{\Delta_{*,I}(V_L)}{\eta_*}
\le\frac{54W_I\sqrt C}{(2L+2)!}.}
\tag{25}
\]
The strict positivity follows by entire continuation: equality with a polynomial plus a square root on I would force \(F_*\) to be a polynomial globally, which it is not. For the upper bound, the real Taylor remainder is at most
\(A_*(E/C)^{L+1}/(2L+2)!\) on \(0\le E\le C\), and \(\sqrt E\in V_L\).

For the actual scalar reserve,
\[
W_I\le\epsilon_0a^{-10}\log(u_+/u_-)
\exp(4\pi\sqrt{u_+}\,a),
\]
by [the reserve definition](row-polynomial-cost.md). Hence if \(L=\ell a+O(1)\), \(\ell>0\),
\[
\boxed{\log\frac{\Delta_{*,I}(V_L)}{\eta_*}
\le-2\ell a\log a+O(a).}
\tag{26}
\]
Even polynomial \(\eta_*\) and \(\|\psi_*\|\) therefore permit a capacity smaller than every fixed exponential under these coarse data. A nonatomic positive comparison measure supported on \([1/(2\sqrt C),1/\sqrt C]\), rescaled to the same normalization, gives the same factorial upper bound: on that interval \(19C^{3/2}/60\le k_C\le C^{3/2}/3\), so its mass is between \(36\sqrt C\) and \((720/19)\sqrt C<54\sqrt C\). Thus discreteness of the comparison measure is not the mechanism.

This does not show that the actual cost (5) is large. Its numerator may share the small high-order factor in (25), and the actual numerator has spinning components absent from this scalar comparison. It proves only that the desired exponential lower capacity estimate requires additional canonical information. Equations (13), (19) and (20) specify one concrete form that information could take.

## Review and remaining datum

Two independent full-note audits passed equations (1)–(26), including the canonical spectral measure and normalization, arithmetic moment factors, the scalar probe and physical measure conversion, actual-source defect, proxy error, and comparison-model scope. A supplemental audit passed the explicit integral compatibility bounds and completeness of the infinite probe sequence. The complete root review also passed, including these additions. Exact rational checks and local-link, whitespace and control-character checks passed. These finite checks support the displayed arithmetic only; they do not replace the analytic arguments. The note is frozen after review. The unresolved canonical quantity is a noncancelling inverse-response pairing such as \(\int K_N\,d(\mu_\psi/\eta)\), together with the correlated actual-source defect in (5). No bare independence argument, inverse norm, or negative origin coefficient supplies it. No new numerical scan, quadrature, source approximation or Lean work is used.
