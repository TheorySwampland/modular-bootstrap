# Mellin transfer and the complete Virasoro vacuum

Date: 2026-10-20. Status: an exact transfer of a new signed Gaussian family to the canonical Virasoro crossing equation, including absolute interchange with the complete spectrum. The undressed source profile is not directly admissible at the imaginary vacuum. The dressed family is admissible; its primary and vacuum signs remain unresolved. No improved gap bound is claimed.

The [entry](../ENTRY.md) was read in full. This note records the new source and the transfer calculation, rather than extending the preceding finite-degree architecture. A separate [positive dimension descent](dimension-descent.md) gives a polynomial transfer with an exact Gamma-expectation vacuum.

## Source

The primary source is [OpenAI, *Ten Advances in Mathematics and Theoretical Computer Science*](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), updated August 6, 2026, Chapter 1. The downloaded PDF has SHA-256 `ebc561ab5c53dbd240e17a8fdb6fffeb648591eca85dbfc7466f563638f8c566`.

Theorem 1.2 proves \(A_\pm(d)/\sqrt d\to1/\pi\), for real integrable Fourier eigenfunctions with value zero at the origin and eventual nonnegativity. Theorem 4.1 constructs a Schwartz Fourier pair \(f_-,f_+\) with \(f_+>0\), equal positive origin values, and \(f_-<0\) outside the stated radius. Thus \(g=f_+-f_-\) is Fourier odd, vanishes at zero, and is strictly positive on that exterior. Its Mellin data are given in equations (35), (36), (38), and (41). The Fourier convention is \(e^{-2\pi i x\cdot\xi}\).

The theorem concerns \(d\to\infty\) and an origin condition. Our canonical Virasoro reduction has dimension two and a complete imaginary-vacuum functional. These are different conditions.

## A signed Gaussian representation

The following calculation gives an exact representation of the source family and then defines its dressed version for every real \(c>1\). Set
\[
\lambda=c,\qquad
p(z)=2z(1-z^2).
\tag{1}
\]
Fix a real compactly supported integrable function \(w\) on \((0,\infty)\), and put
\[
h(\zeta)=\int_0^\infty w(u)(\cos(u\zeta)-1)\,du.
\tag{2}
\]
For the cited construction, \(w\) consists of a negative part on \([a_0,A]\) and a strictly positive part on \([B,B+1]\), where \(B>A+1\). Its precise cutoff choices may be taken from the source; the transfer below only requires compact support and finite total variation.

Define a symmetric finite signed measure \(m_c\) on \(\mathbb R\) by
\[
\int \varphi(s)\,dm_c(s)
=\frac c2\int_0^\infty
w(u)\bigl[\varphi(u)+\varphi(-u)\bigr]\,du,
\]
and its convolution exponential by
\[
\boxed{
\nu_c=e^{-m_c(\mathbb R)}
\sum_{k=0}^\infty\frac{m_c^{*k}}{k!}.
}
\tag{3}
\]
Here \(m_c^{*0}\) is the unit atom at zero. The series converges in total variation. It is symmetric, has total mass one, and satisfies
\[
\int e^{i\zeta s}\,d\nu_c(s)=e^{c h(\zeta)}
\qquad(\zeta\in\mathbb C).
\tag{4}
\]
In particular, the assertion about exponential moments concerns **total variation**:
\[
\boxed{
\int e^{q|s|}\,d|\nu_c|(s)
\le
\exp\!\left(
-m_c(\mathbb R)+
\int e^{q|s|}\,d|m_c|(s)
\right)<\infty
\quad(q\ge0).
}
\tag{5}
\]
Indeed, apply \(|s_1+\cdots+s_k|\le\sum|s_j|\) to each convolution term. This also justifies (4) at every complex argument.

Let
\[
\beta(s)=2\pi e^{2s/c},\qquad
\mathscr G_c(\Delta)
=2\pi^{c/2}
\int_{\mathbb R}
p(\partial_s)\bigl[e^s e^{-\beta(s)\Delta}\bigr]
\,d\nu_c(s).
\tag{6}
\]
The derivative acts on the bracket, not on the measure. For \(\Delta>0\), differentiation under the integral is justified by (5). Direct calculation gives
\[
p(\partial_s)\bigl[e^s e^{-\beta\Delta}\bigr]
=e^s P_c(\beta\Delta)e^{-\beta\Delta},
\]
\[
\boxed{
P_c(x)=\frac{8x}{c^3}
\left[(c+1)(c+2)-3(c+2)x+2x^2\right].
}
\tag{7}
\]
Thus (6) is a concrete signed Gaussian mixture with only a cubic prefactor.

When \(d=2c\) is an integer, use the radial Mellin transform
\[
X_f(t)=\int_0^\infty f(r)r^{c-it-1}\,dr.
\]
The Gaussian \(G(r)=2\pi^{c/2}e^{-\pi r^2}\) has transform
\[
X_G(t)=\pi^{it/2}\Gamma((c-it)/2).
\]
The dilation \(e^sG(re^{s/c})\) multiplies this transform by \(e^{its/c}\). Also, for \(Z=1+(r/c)\partial_r\), the Mellin multiplier of \(Z\) is \(it/c\). Consequently the radial profile \(\mathscr G_c(r^2/2)\) has transform
\[
\pi^{it/2}\Gamma((c-it)/2)
e^{c h(t/c)}
\,2i(t/c)\bigl[1+(t/c)^2\bigr].
\tag{8}
\]
This is exactly the source difference \(f_+-f_-\). It also proves its Fourier-odd identity. Formula (6), and the thermal crossing argument below, remain defined for all real \(c>1\); the source theorem's exterior-sign assertion is only being imported in its stated integer-dimensional setting.

## Why the raw profile cannot evaluate our vacuum

For the source choice of \(w\), its remote positive interval implies that there are constants \(C_1,C_2>0\), depending on the fixed cutoffs, such that
\[
h(-iv)\ge C_1 e^{Bv}-C_2e^{Av}-C_2
\ge \tfrac12C_1e^{Bv}
\quad(v\ \text{sufficiently large}).
\tag{9}
\]
For example, restrict the positive integral to a fixed subinterval of \([B,B+1]\), and bound the negative integral by its total variation times \(e^{Av}\). The strict separation \(B>A\) gives the last inequality.

Put \(v_n=1+2n/c\). The even Taylor coefficient \(a_n\) of \(g(r)=\mathscr G_c(r^2/2)\) at the origin, obtained from the gamma pole in (8), is
\[
a_n=
\frac{2\pi^{c/2+n}(-1)^n}{n!}
e^{c h(-iv_n)}
\,2v_n(1-v_n^2).
\tag{10}
\]
For \(n\ge1\), its last factor is nonzero. Equation (9) therefore gives
\[
\lim_{n\to\infty}|a_n|^{1/(2n)}=\infty.
\tag{11}
\]
The smooth origin expansion has zero radius of convergence. In particular, this Schwartz function has no holomorphic extension through the origin.

There is a stronger obstruction relevant to swapping. Since \(\widehat g=-g\), differentiation of the ordinary Fourier integral yields
\[
(2n)!a_n
=(-1)^{n+1}(2\pi)^{2n}
\int_{\mathbb R^d}x_1^{2n}g(x)\,dx.
\tag{12}
\]
All polynomial moments exist because \(g\) is Schwartz. If
\(\int e^{\eta|x|}|g(x)|\,dx<\infty\) for some \(\eta>0\), then
\[
\left|\int x_1^{2n}g(x)\,dx\right|
\le (2n)!\eta^{-2n}
\int e^{\eta|x|}|g(x)|\,dx.
\]
This contradicts (11) through (12). Thus
\[
\boxed{
\int_{\mathbb R^d}e^{\eta|x|}|g(x)|\,dx=\infty
\quad\text{for every }\eta>0.
}
\tag{13}
\]
The source family is eventually positive. Hence the divergence is a positive exterior-tail divergence, rather than a cancellation near the origin. Changing the radial polynomial volume weight does not repair it: finiteness with one weight and an exponential rate \(\eta\) would imply finiteness with any other polynomial weight and rate \(\eta/2\).

For our \(a=(c_{\rm Vir}-1)/12>2\), the complete thermal vacuum weight is
\[
w_a(E)=I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E}).
\tag{14}
\]
At \(E=r^2/2\), its first term eventually dominates the others, and it grows at least as \(e^{\eta_a r}\) for some \(\eta_a>0\). Therefore direct insertion of the source profile into the corresponding positive Bessel pairing diverges to \(+\infty\).

This rules out direct use of the raw source profile as an imaginary-vacuum test function. It does **not** rule out a transfer that changes the profile. In particular, the signed character dressing below is a different operation and has a well-defined complete vacuum.

## Exact character dressing

For real \(c>1\), define
\[
D_c(q)=\prod_{m\ge1}(1-q^m)^{2(c-1)}
=\sum_{n\ge0}b_nq^n,\qquad |q|<1.
\tag{15}
\]
Use the branch obtained from the convergent logarithmic product at \(q=0\). Its first coefficients include
\[
b_0=1,\qquad b_1=-2(c-1).
\]
The negative coefficient shows that eventual positivity of \(\mathscr G_c\) alone is not a positivity theorem for its dressing.

For a canonical Virasoro spectrum, write
\[
C_Z(\beta)=(1-e^{-\beta})^2+
\sum_{\rm primary}d_\Delta e^{-\beta\Delta}.
\tag{16}
\]
Spin is summed here; all coefficients are positive and no spin restriction is used. On the imaginary axis,
\[
Z(it)=e^{\beta c/12}
\prod_{m\ge1}(1-e^{-m\beta})^{-2}C_Z(\beta),
\qquad \beta=2\pi t.
\]
Multiplication by \(t^{c/2}|\eta(it)|^{2c}\) gives the exact modular invariant quantity
\[
\boxed{
Z_U(t)=t^{c/2}D_c(e^{-\beta})C_Z(\beta)
=Z_U(1/t).
}
\tag{17}
\]
This identity does not assert positive \(U(1)^c\) multiplicities.

Define the dressed primary action directly by the convergent integral
\[
\boxed{
F_c(\Delta)=2\pi^{c/2}
\int_{\mathbb R}
p(\partial_s)
\left[e^sD_c(e^{-\beta(s)})
e^{-\beta(s)\Delta}\right]
\,d\nu_c(s).
}
\tag{18}
\]
The full vacuum action is
\[
\boxed{
V_c=2\pi^{c/2}
\int_{\mathbb R}
p(\partial_s)
\left[e^sD_c(e^{-\beta(s)})
(1-e^{-\beta(s)})^2\right]
\,d\nu_c(s).
}
\tag{19}
\]
Thus
\[
V_c=F_c(0)-F_c(1)-F_c(1)+F_c(2).
\tag{20}
\]
This retains the four original left/right null terms. The two middle terms coincide because the functional is radial. In canonical energy \(E=\Delta-a\), the primary action is \(f_a(E)=F_c(E+a)\); equation (20) is its complete vacuum action at \(-a,1-a,1-a,2-a\). No isolated imaginary evaluation is being assumed.

For an explicit integrand using only ordinary derivatives, write \(P_c(x)=\sum_{k=1}^3p_{c,k}x^k\), and set
\[
\mathcal P_c K(\beta)
=\sum_{k=1}^3p_{c,k}(-1)^k\beta^kK^{(k)}(\beta).
\tag{21}
\]
Then
\[
p(\partial_s)[e^sK(\beta(s))]
=e^s\mathcal P_cK(\beta(s)).
\tag{22}
\]
Equations (18) and (19) therefore give the requested concrete Gaussian–eta integral. They can be analyzed without constructing or subtracting a list of dressed coefficients.

## Absolute interchange with the full spectrum

The following argument closes the swapping issue for (18), for every fixed real \(c>1\). Constants may depend on \(c\), the fixed measure, and the chosen spectrum. No bound uniform in \(c\) is asserted in this section.

Put
\[
D(\beta)=D_c(e^{-\beta}),\qquad
B_Z(\beta)=D(\beta)C_Z(\beta).
\]
The character sum converges at every positive temperature by the spectrum assumptions. At large \(\beta\), \(C_Z(\beta)\) is bounded and tends to one, while \(D(\beta)\to1\). Equation (17) then gives
\[
B_Z(\beta)\le C_{c,Z}(1+\beta^{-c})
\quad(\beta>0).
\tag{23}
\]

Let \(\ell(\beta)=\log D(\beta)\), and put \(p_0=2(c-1)>0\). For \(j\ge1\),
\[
|\ell^{(j)}(\beta)|
=p_0\sum_{m,l\ge1}m^jl^{j-1}e^{-ml\beta}.
\tag{24}
\]
In particular,
\[
0<\ell'(\beta)
=p_0\sum_{m\ge1}\frac{m}{e^{m\beta}-1}
\le \frac{p_0\pi^2}{6\beta^2}.
\tag{25}
\]
For (25), the function \(x/(e^x-1)\) decreases, so its positive Riemann sum is at most its integral \(\pi^2/6\). The same positive series in (24), or elementary exponential-sum estimates, gives
\[
|\ell^{(j)}(\beta)|\le C_{c,j}\beta^{-j-1}
\quad(0<\beta\le1).
\]
The derivative formulas for an exponential consequently imply, for \(0\le k\le3\),
\[
|D^{(k)}(\beta)|
\le C_{c,k}\beta^{-2k}D(\beta)
\quad(0<\beta\le1).
\tag{26}
\]
For \(\beta\ge1\), these derivatives are bounded; derivatives of positive order are \(O_c(e^{-\beta})\).

Let
\[
M_k(\beta)=
\sum_{\rm primary}d_\Delta\Delta^ke^{-\beta\Delta}.
\]
For \(0<\beta\le1\), take \(\delta=\beta^2/4\). The elementary inequality
\(\Delta^ke^{-\delta\Delta}\le k!\delta^{-k}\) gives
\[
D(\beta)M_k(\beta)
\le k!\delta^{-k}
\frac{D(\beta)}{D(\beta-\delta)}
B_Z(\beta-\delta).
\tag{27}
\]
By (25) and \(\beta-\delta\ge3\beta/4\),
\[
0\le
\log\frac{D(\beta)}{D(\beta-\delta)}
\le
\frac{p_0\pi^2\delta}{6(\beta-\delta)^2}
\le\frac{2p_0\pi^2}{27}.
\tag{28}
\]
Thus (23) implies the useful bound
\[
\boxed{
D(\beta)M_k(\beta)
\le C_{c,Z,k}\beta^{-c-2k}
\quad(0<\beta\le1).
}
\tag{29}
\]
The temperature displacement of order \(\beta^2\) is essential: a displacement proportional to \(\beta\) would leave an exponential Cardy loss. For \(\beta\ge1\), comparison with \(\beta-1/2\) gives a uniform bound on \(M_k(\beta)\).

Apply Leibniz's rule to (21). A term with \(k\) total derivatives and \(l\) derivatives on \(e^{-\beta\Delta}\), after summing absolute values over the spectrum, is bounded at small \(\beta\) by
\[
\beta^k\,
\beta^{-2(k-l)}\,
D(\beta)M_l(\beta)
\le C_{c,Z}\beta^{-c-k}.
\]
Multiplying by \(e^s=(\beta/(2\pi))^{c/2}\), and using \(k\le3\), gives the uniform endpoint estimate
\[
\boxed{
\sum_{\rm primary}d_\Delta
\left|
p(\partial_s)
[e^sD(\beta)e^{-\beta\Delta}]
\right|
\le C_{c,Z}
\begin{cases}
\beta^{-c/2-3},&0<\beta\le1,\\
\beta^{c/2+3},&\beta\ge1.
\end{cases}
}
\tag{30}
\]
The vacuum expression has the same type of bound. Since
\(\beta(s)=2\pi e^{2s/c}\), the right side grows at most exponentially in \(|s|\). Equation (5) makes it integrable against \(|\nu_c|\).

Tonelli's theorem applied to these absolute bounds now proves
\[
\sum_{\rm primary}d_\Delta|F_c(\Delta)|<\infty
\]
and permits interchange of the complete primary sum with (18). It also permits all differentiations used above. Finally, \(Z_U(e^{2s/c})\) is even in \(s\), \(p(\partial_s)\) is odd, and \(\nu_c\) is symmetric. Therefore
\[
\boxed{
V_c+\sum_{\rm primary}d_\Delta F_c(\Delta)
=2\pi^{c/2}
\int p(\partial_s)Z_U(e^{2s/c})\,d\nu_c(s)
=0.
}
\tag{31}
\]
This is the exact canonical modular functional identity with the complete spectrum. It uses no sampled energy interval and no assumption of \(U(1)^c\) currents.

## Relation to the signed coefficient series

For completeness, (18) also equals
\[
F_c(\Delta)
=\sum_{n\ge0}b_n\mathscr G_c(\Delta+n),
\tag{32}
\]
with the source value \(\mathscr G_c(0)=0\). One way to justify this single-primary identity is to bound the coefficients in (15).

The modular transformation of \(\eta\), followed by reduction to a fundamental domain, gives
\[
|\eta(\tau)|\le C(\operatorname{Im}\tau)^{-1/4}.
\]
Indeed, \(y^{1/4}|\eta(\tau)|\) is modular invariant and bounded on a fundamental domain, including its cusp. Cauchy's estimate on \(|q|=e^{-1/(n+1)}\) consequently gives
\[
|b_n|\le C_c(n+1)^{(c-1)/2}.
\tag{33}
\]
The mixture (6) is smooth and rapidly decaying on the positive radial axis: after any fixed derivative, Gaussian estimates and the total-variation moment bound (5) give decay of any prescribed power. Hence (32) converges absolutely.

Alternatively, expand (15) inside (18). The absolute coefficient sum, after at most three derivatives, has only a power growth as \(\beta\downarrow0\) by (33), and is controlled by (5). This proves the same identity directly.

Equation (32) by itself does not justify applying the functional to an entire Virasoro spectrum; the additional absolute estimate (30) is what does so. It also shows why the raw profile's lack of exponential moments does not invalidate the dressed family.

## A concrete large-charge sign problem

Equations (18), (19), and (31) leave a definite task. A charge-dependent choice of the compactly supported \(w\) gives an upper bound at threshold \(\Delta_*\) if
\[
F_c(\Delta)\ge0\quad(\Delta\ge\Delta_*),
\qquad V_c>0.
\tag{34}
\]
Both requirements concern the explicit dressed integral. The source theorem proves neither of them.

There is a useful stationary-phase calculation, but it is not a sign proof. Write
\[
m(z)=h(-iz),\qquad \sigma=s/c,\qquad
\beta=2\pi e^{2\sigma},\qquad \Delta=\gamma c.
\]
At leading exponential order, the character factor in (18) has phase
\[
\Phi_\gamma(\sigma)
=\sigma+
2\log\!\prod_{m\ge1}(1-e^{-m\beta})
-\gamma\beta.
\tag{35}
\]
Combining this with the inverse transform of the convolution exponential gives the formal joint phase
\[
m(z)-z\sigma+\Phi_\gamma(\sigma).
\]
Its real critical-point equations are
\[
\boxed{
\sigma=m'(z),\qquad
z=1+4\beta\sum_{m\ge1}\frac{m}{e^{m\beta}-1}
-2\gamma\beta,\qquad
\beta=2\pi e^{2\sigma}.
}
\tag{36}
\]
The leading cubic multiplier is \(p(z)\).

This calculation identifies a vacuum difficulty, not a successful bound. For the vacuum, \(\gamma=0\); the fixed null factor in (19) changes the amplitude but not (35). Every real critical point would satisfy \(z>1\), where \(p(z)<0\). Thus a single regular real saddle with a positive leading prefactor would give a negative vacuum action. To conclude an actual sign, one must still prove an applicable contour representation, identify the dominant contribution, and control all other saddles and endpoints. The signed measure does not permit a probability large-deviation argument.

The source's negative dilation component was designed for an origin-zero Fourier condition. The complete Virasoro vacuum changes that sign problem. Adjusting the odd multiplier or the dilation density is now a concrete possible continuation, but any such change must prove (34) on the entire unbounded primary interval and retain the interchange established here.

## Scope

The direct Mellin-profile obstruction is proved by (9)–(14). The signed Gaussian representation, exact character dressing, full null terms, and complete-spectrum identity are proved by (3)–(31), for every real \(c>1\). The dimension-two polynomial transfer in the companion note is also exact, but has a separate unproved vacuum-sign condition.

The critical-point equations (36) are an algebraic diagnostic for future asymptotic analysis. They are not a recovery theorem or a positive-vacuum certificate. The established upper value from [half-angle.md](half-angle.md) is unchanged.
