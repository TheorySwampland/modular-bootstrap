# A reserve weighted scalar thermal correction

Date: 2026-09-23. An exponentially tilted Rodrigues density adds the actual fixed thermal equation to the spin-dependent shell profile while preserving every ordinary row equation through degree \(\lfloor7a/10\rfloor\) and the scalar square-root equation. Its relative reserve cost has upper logarithmic rate strictly below \(-1/10\). The construction uses two derivatives of one common positive weight, so the additional square-root constraint causes no exponential loss.

This is a scalar moment correction. It does not control full inverse energy, the inverse threshold response, angular equations, or the signed spatial field. In particular every test whose scalar component vanishes is unaffected by this correction.

## Actual target and explicit density

Use the actual profile and signed thermal defect from [the surviving thermal theorem](spin-shell-thermal.md):

\[
f_a=n_a+r_a+q_a,\qquad
\mathfrak d_a=\langle U,f_a\rangle=-\exp\{Sa+o(a)\},
\quad U_J(E)=v_{32,a/4}(E)\ \text{on }\Omega_{a/4},
\]
\[
S=\frac{4\pi}{\sqrt{10}}+\pi\left(\sqrt{3/5}-1\right).
\tag{1}
\]

The source is the actual continuous all-spin vacuum deletion; no source replacement or scalar evaluation target is made. The ordinary output and the scalar projection lift are those of [spin shell cost](spin-shell-cost.md) and [spin shell rank](spin-shell-rank.md). Fix

\[
a\ge100,\quad \alpha=\frac{2001}{10000},\quad
v_+=\frac{2499}{10000},\quad \Delta=v_+-\alpha=\frac{249}{5000},
\quad l=\alpha a,\quad u=v_+a,\quad d=u-l,
\]
\[
\theta=\frac7{10},\quad L=\lfloor\theta a\rfloor,
\quad N=L+1,\quad K=N+1,
\quad \sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},
\quad \tau=\sigma d.
\tag{2}
\]

On I = (l,u), define

\[
W_a(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,
\quad p_j(E)=\frac{d^j}{dE^j}W_a(E),
\quad G_j=\int_I\sqrt E\,p_j(E)dE\quad(j=N,K),
\]
\[
R_g=\frac{G_K}{G_N},\qquad Z_a=d^KK!,\qquad
h_a(E)=\frac{p_K(E)-R_gp_N(E)}{Z_a}\mathbf1_I(E),
\qquad B_a=\int_Iv_{32,a/4}(E)h_a(E)dE.
\tag{3}
\]

The quantity h is an ordinary density with respect to dE. The physical scalar numerator corresponding to it is E h, because \(d\omega_0=dE/E\). The proof below shows \(G_N<0\), so \(R_g\) is defined for every stated a, and shows \(B_a>0\) for all sufficiently large a. At those scales set

\[
\boxed{
t_{a,0}(E)=-\frac{\mathfrak d_a}{B_a}E h_a(E),
\qquad t_{a,J}=0\quad(J\ne0).
}
\tag{4}
\]

Then the exact actual-source profile satisfies

\[
\int E^k t_{a,J}\,d\omega_J=0\quad(0\le k\le L),
\qquad \langle g_C,t_a\rangle=0,
\qquad \langle U,f_a+t_a\rangle=0,
\tag{5}
\]

and

\[
\boxed{
\limsup_{a\to\infty}\frac1a\log\|t_a/H_a\|_\infty
<-\frac1{10}.
}
\tag{6}
\]

No explicit finite-a onset for (4) or (6) is asserted. They are eventual statements for a completely specified formula. At each applicable scale, the density is bounded on its scalar shell, has no endpoint atom, and is a Hilbert numerator.

## Exact moment cancellation

The weight W vanishes to order K at both endpoints. Integration by parts through either N or K therefore has no boundary term. Both \(p_N\) and \(p_K\) annihilate every polynomial of degree below N. For \(g(E)=\sqrt E\),

\[
(-1)^j g^{(j)}(E)<0\quad(j\ge1),\qquad
\frac{|g^{(N+1)}(E)|}{|g^{(N)}(E)|}=\frac{N-1/2}{E}.
\]

Consequently \(G_N,G_K<0\), and \(R_g\) is a positive weighted mean of \((N-1/2)/E\). In particular

\[
\boxed{
\frac{N-1/2}{u}\le R_g\le\frac{N-1/2}{l}<\frac{15}{4}.
}
\tag{7}
\]

For the last inequality use \(N/a\le71/100\) and \(\alpha>1/5\). The definition of \(R_g\) gives \(\int\sqrt E\,h_a(E)dE=0\) exactly. This proves all annihilation assertions in (5); the last equality follows by scaling with the actual \(\mathfrak d_a\).

## A uniform tilted Rodrigues bound

Put \(x=(E-l)/d\), \(P(x)=x(1-x)\), so
\(W=d^{2K}e^{\tau x}P(x)^K\). For \(0<x<1\), apply Cauchy's derivative formula on the circle
\(z=\sqrt{P(x)}e^{it}\). The elementary identity

\[
\frac{P(x+z)}z=(1-2x)-2i\sqrt{P(x)}\sin t,
\qquad
\left|\frac{P(x+z)}z\right|^2
=1-4P(x)\cos^2t
\tag{8}
\]

gives a bound uniform in x. Indeed, with \(y=2\sqrt{P(x)}\cos t\), one has \(|y|\le1\), and

\[
e^{\tau\operatorname{Re}z}
\left|\frac{P(x+z)}z\right|^K
\le\exp\left(\frac\tau2 y-\frac K2 y^2\right)
\le e^{\tau^2/(8K)}.
\tag{9}
\]

Here \(\log(1-y^2)\le-y^2\); the boundary value \(|y|=1\) follows directly by zero modulus. Cauchy's formula and its factorial then yield

\[
\frac{e^{-\tau x}}{K!}
\left|D_x^K[e^{\tau x}P(x)^K]\right|
\le e^{\tau^2/(8K)}.
\]

For order \(K-1\), the same contour has one additional factor z in the integrand, bounded by \(1/2\). Returning to E and dividing by \(Z_a\), these estimates give

\[
\frac{|p_K(E)|}{Z_a}\le e^{\sigma(E-l)+\tau^2/(8K)},
\qquad
\frac{|p_N(E)|}{Z_a}\le\frac{d}{2K}
e^{\sigma(E-l)+\tau^2/(8K)},
\]
\[
\boxed{
|h_a(E)|\le
\left(1+\frac{R_gd}{2K}\right)
e^{\sigma(E-l)+\tau^2/(8K)}.
}
\tag{10}
\]

Endpoint limits follow by continuity of the derivatives. In contrast to a termwise Jacobi or Laguerre majorant, (8) retains the complex-contour geometry before taking absolute values.

## Reserve bound

Concavity of the scalar reserve exponent gives its chord lower bound

\[
4\pi\sqrt{aE}\ge4\pi\sqrt\alpha\,a+\sigma(E-l)
\quad(l\le E\le u).
\]

Since \(a+E+1\le(63/50)a\) on the shell, (10) implies the finite inequality

\[
\boxed{
\left\|\frac{E h_a}{H_{a,0}}\right\|_\infty
\le\frac{u(63a/50)^{10}}{\epsilon_0}
\left(1+\frac{R_gd}{2K}\right)
\exp\left\{-4\pi\sqrt\alpha\,a+\frac{\tau^2}{8K}\right\}.
}
\tag{11}
\]

Define \(c=\sigma\Delta=4\pi(\sqrt{v_+}-\sqrt\alpha)\). Since \(K/a\to\theta\), the upper logarithmic rate in (11) is

\[
R_{\rm probe}=-4\pi\sqrt\alpha+\frac{c^2}{8\theta}.
\tag{12}
\]

The scalar numerator factor E is included in (11). It contributes only a polynomial factor and is never replaced by a finite scalar mass at the origin; the entire probe stays in I.

## High derivative and square-root separation

The following uses the exact adjacent-window derivative and its uniform large-order asymptotic proved in [thermal projection lift, equations (8)–(13)](spin-shell-thermal-lift.md). With \(X=1-4E/a\), \(\eta=j/a\), write

\[
D_\eta(X)=\sqrt{\eta^2+\pi^2X},\qquad
q_\eta(X)=\frac\pi{\eta+D_\eta(X)},\qquad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X).
\]

For j = N or K, uniformly over the scalar shell,

\[
S_j(E):=(-1)^jv_{32,a/4}^{(j)}(E)
=(2\pi)^j a\mathcal J_\eta(X)
e^{a(F_\eta(X)-\pi)}[1+O(a^{-1})],
\qquad \mathcal J_\eta(X)>0.
\tag{13}
\]

The positive smooth prefactor is bounded above and below on the relevant compact \((\eta,X)\) set. This is the actual four-term adjacent difference, not an estimate obtained by discarding one of its compact-seed terms.

For completeness, the noncancelling factor after extracting a positive common Q term is

\[
q-\frac{65}{67}+q^{66}\left(\frac{65}{67}q-1\right)
=\frac{(q-1)^3}{67}
\sum_{r=0}^{64}(r+1)(65-r)q^r>0\quad(q>1).
\]

On \(2/3\le\eta\le3/4\) and \(X<1/5\), the positive root of
\(Xq^2+(2\eta/\pi)q=1\) exceeds \(5/4\), since the left side at \(5/4\) is less than \(15/16\). Also \(\partial_\eta F_\eta=\log q_\eta\). Thus (13), with its smooth prefactor, gives the consecutive ratio

\[
\frac{S_K(E)}{S_N(E)}=2\pi q_{N/a}(X)[1+O(a^{-1})]>7
\tag{14}
\]

uniformly on the shell for sufficiently large a. All arguments X stay in \([1/2500,499/2500]\), so this use of the large-order expansion remains in its positive compact domain.

Integrating by parts in (3), using (7) and (14), now proves

\[
\boxed{
B_a=\frac1{Z_a}\int_I W_a(E)[S_K(E)-R_gS_N(E)]dE
\ge\frac3{Z_a}\int_IW_a(E)S_N(E)dE>0.
}
\tag{15}
\]

The two-order square-root correction therefore preserves the thermal pairing's exponential scale. It does not require comparing two different weight saddles.

## A midpoint capacity lower bound

Let \(m=(\alpha+v_+)/2=9/40\), so \(X(m)=1/10\), and put

\[
s=\sqrt{\theta^2+\pi^2/10}.
\]

Restrict the positive integral in (15) to \(|E-ma|\le1\), which lies inside I for every \(a\ge100\). On this interval,
\((E-l)(u-E)=d^2/4+O(1)\),
\(\sigma(E-l)=\tau/2+O(1)\), and the smooth phase in (13) differs from its midpoint value by \(O(a^{-1})\). The positive prefactor is bounded below. Stirling's formula for \(Z_a=d^KK!\), with \(N=K-1\), then gives

\[
\liminf_{a\to\infty}\frac1a\log B_a
\ge J_{\rm mid}:=
\frac c2+s+\theta\log\frac\pi{\theta+s}-\pi
+\theta\left[1+\log\frac{\pi\Delta}{2\theta}\right].
\tag{16}
\]

One can verify the factorial cancellation directly: the midpoint integral has factors \((2\pi)^Nd^{2K}4^{-K}\), and division by \(d^KK!\) contributes the rate \(\theta[1+\log(\pi\Delta/(2\theta))]\). The remaining fixed-width integration and positive a prefactor have zero logarithmic rate. No maximization or numerical saddle evaluation is needed.

Combining (12) and (16), the achieved thermal pairing per unit reserve has lower rate at least

\[
\mathcal C_{\rm mid}=J_{\rm mid}-R_{\rm probe}
=2\pi(\sqrt\alpha+\sqrt{v_+})
-\frac{2\pi^2}{\theta}(\sqrt{v_+}-\sqrt\alpha)^2
+s-\pi
+\theta\left[1+\log\frac{\pi^2\Delta}{2\theta(\theta+s)}\right].
\tag{17}
\]

This is a constructive capacity lower bound. It need not equal the optimum weighted capacity.

## Exact negative cost margin

The following coarse rational comparisons suffice:

\[
\sqrt\alpha>\frac{4473}{10000},\quad
\sqrt{v_+}>\frac{4998}{10000},\quad
\sqrt{v_+}-\sqrt\alpha<\frac{53}{1000},
\]
\[
\frac{607}{500}<s<\frac{1221}{1000},\qquad
\frac{493}{50}<\pi^2<10,
\quad \frac{157}{50}<\pi<\frac{22}{7}.
\]

The lower bound on \(\pi^2\) follows from the finite Machin comparison \(\pi>314159/100000\) in [spin shell cost](spin-shell-cost.md), in its exact rate certificate. Define

\[
A_-:=\frac{(493/50)\Delta}{2\theta(\theta+1221/1000)}.
\]

The positive exponential partial sum through degree five at \(7/4\) satisfies
\(A_-\sum_{k=0}^{5}(7/4)^k/k!>1\). Thus the logarithm in (17) is strictly greater than \(-7/4\). Using also
\(\sqrt{1/10}<3163/10000\) and \(\sqrt{3/5}<7746/10000\), subtraction of the actual source rate S yields

\[
\begin{aligned}
\mathcal C_{\rm mid}-S
&>2\frac{157}{50}\frac{9471}{10000}
-\frac{20}{\theta}\left(\frac{53}{1000}\right)^2
+\frac{607}{500}-\frac{3\theta}{4}
-\frac{22}{7}\left(4\frac{3163}{10000}+\frac{7746}{10000}\right)\\
&=\frac{255029}{1750000}>\frac1{10}.
\end{aligned}
\tag{18}
\]

All comparisons can be reproduced with exact rational arithmetic:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
from math import factorial
alpha, v, theta = F(2001,10000), F(2499,10000), F(7,10)
assert F(4473,10000)**2 < alpha
assert F(4998,10000)**2 < v
assert v-alpha < F(53,1000)*F(9471,10000)
assert F(314159,100000)**2 > F(493,50)
assert theta**2+F(157,50)**2/10 > F(607,500)**2
assert theta**2+1 < F(1221,1000)**2
A = F(493,50)*(v-alpha)/(2*theta*(theta+F(1221,1000)))
assert A*sum((F(7,4)**k/factorial(k) for k in range(6)),F()) > 1
assert F(3163,10000)**2 > F(1,10)
assert F(7746,10000)**2 > F(3,5)
gap = (2*F(157,50)*F(9471,10000)
       -20*F(53,1000)**2/theta+F(607,500)-3*theta/4
       -F(22,7)*(4*F(3163,10000)+F(7746,10000)))
assert gap == F(255029,1750000) > F(1,10)
print('PASS: constructive reserve-capacity rate exceeds actual target by > 1/10')
PY
```

Finally (1), (4), (11), and (16) imply

\[
\limsup a^{-1}\log\|t_a/H_a\|_\infty
\le S+R_{\rm probe}-J_{\rm mid}
=S-\mathcal C_{\rm mid}<-\frac1{10},
\]

which proves (6). The preceding ordinary output plus rank lift already has relative rate below \(-391/10000\). Adding this new correction therefore retains that combined rate, while setting the actual fixed thermal moment to zero and keeping every old ordinary and g equation.

The success of this weighted profile is compatible with the positive cost rate proved for the particular unweighted Riesz lift. The two profiles solve the same one-moment problem by different densities. This proof does not supply a finite-scale onset or control any additional thermal or angular window. In particular scalar-zero angular witnesses remain unchanged, so no full-energy or spectral-feasibility conclusion is inferred.

## Review

An independent reviewer rederived the Cauchy contour bound, both derivative factorials, the common-weight square-root cancellation, and the midpoint capacity exponent, then read the complete proof through (18). A separate derivation checked the actual high-order adjacent-window sign and the consecutive-derivative separation. The root reviewer also read (1)–(18) in full. Both full reviews passed without mathematical corrections, including the physical scalar numerator factor, all integration-by-parts boundary terms, the eventual rather than finite-a positivity onset, and cancellation of the actual all-spin thermal defect. The embedded exact arithmetic, equation tags, local links, and control-character checks passed. No source quadrature, field value, or numerical energy was computed.
