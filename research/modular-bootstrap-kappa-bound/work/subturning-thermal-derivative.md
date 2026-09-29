# Thermal derivative across the compact cutoff

Date: 2026-09-23. The entire interior continuation of the actual adjacent window \(v_{32,a/4}\) has uniformly positive signed high derivatives on the full weighted shell
\[
\frac Ea\in\left[\frac{2001}{10000},\frac{2599}{10000}\right],
\qquad
\frac Na\in\left[\frac{71}{100},\frac{73}{100}\right]
\]
for all sufficiently large a. The relative asymptotic error is \(O(a^{-1})\), including where \(X=1-4E/a\) is negative. An exact coefficient-circle integral proves this directly; no positive-argument modified-Bessel asymptotic is applied to an imaginary argument.

The same proof gives an additive-amplitude asymptotic and an absolute bound on the larger source-to-shell interval \(0\le E/a\le2599/10000\). Positivity is asserted only on the shell. Hermite–Genocchi interpolation across \(E=a/4\) must use the entire continuation and retain the physical cutoff defect separately.

## Entire function and exact circle

Let \(\lambda=\pi a\), and define
\[
Q_m(X)=X^{-m/2}I_m(\lambda\sqrt X)
=\left(\frac{\lambda}{2}\right)^m
\sum_{k=0}^{\infty}
\frac{(\lambda^2X/4)^k}{k!(m+k)!},
\qquad m\in\mathbb Z_{\ge0}.
\tag{1}
\]
The series is entire in X and defines its value at zero. It follows from the defining modified-Bessel series [DLMF 10.25.2](https://dlmf.nist.gov/10.25.E2), checked on 2026-09-23. Termwise coefficient extraction on any circle \(|z|=\rho>0\) gives the exact identity
\[
Q_m(X)=\left(\frac{\pi a}{2}\right)^m
\frac1{2\pi i}\oint_{|z|=\rho}
e^{z+\pi^2a^2X/(4z)}z^{-m-1}\,dz.
\tag{2}
\]
It is valid for positive, zero and negative real X.

Put
\[
\eta=\frac ma,\quad
D_\eta(X)=\sqrt{\eta^2+\pi^2X}>0,\quad
q_\eta(X)=\frac{\pi}{\eta+D_\eta(X)},\quad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X).
\]
Choose the positive radius \(\rho=a(\eta+D_\eta)/2\). Then
\[
\rho+\frac{\pi^2a^2X}{4\rho}=aD_\eta,\qquad
\rho-\frac{\pi^2a^2X}{4\rho}=a\eta=m.
\]
Parametrizing the circle by \(z=\rho e^{it}\) in (2) therefore gives
\[
\boxed{
Q_m(X)=\frac{e^{aF_\eta(X)}}{2\pi}
\int_{-\pi}^{\pi}
\exp\{aD_\eta(X)(\cos t-1)
+ia\eta(\sin t-t)\}\,dt.
}
\tag{3}
\]
For negative X, the same circle remains admissible and the real part has its unique maximum at \(t=0\). Its curvature is \(D_\eta>0\). No change of contour class, branch choice at \(X=0\), or saddle accessibility assumption is needed.

## Uniform Gaussian comparison

Use the enlarged fixed parameter rectangle
\[
\mathcal R=\left\{(\eta,X):
\frac7{10}\le\eta\le\frac{37}{50},\
-\frac{99}{2500}\le X\le1\right\}.
\tag{4}
\]
The elementary bounds \(3<\pi<22/7\) imply throughout this rectangle
\[
\frac3{10}<D_\eta(X)<\frac{13}{4},
\qquad
\frac34<q_\eta(X)<\frac{22}{7}.
\tag{5}
\]
For example
\[
D_\eta^2\ge\frac{49}{100}
-\left(\frac{22}{7}\right)^2\frac{99}{2500}
>\frac9{100}.
\]
These fixed positive bounds also cover all order shifts used below.

The imaginary part of the integral in (3) is odd. Its real part has integrand
\[
e^{aD(\cos t-1)}\cos[a\eta(\sin t-t)].
\]
For \(|t|\le\pi\),
\[
\cos t-1\le-\frac{2t^2}{\pi^2},\quad
0\le\cos t-1+\frac{t^2}{2}\le\frac{t^4}{24},\quad
|\sin t-t|\le\frac{|t|^3}{6}.
\]
Consequently, with \(b=2D/\pi^2\),
\[
\left|
e^{aD(\cos t-1)}\cos[a\eta(\sin t-t)]
-e^{-aDt^2/2}
\right|
\le
\left(\frac{aDt^4}{24}+\frac{a^2\eta^2t^6}{72}\right)
e^{-bat^2}.
\tag{6}
\]
The fourth and sixth Gaussian moments bound the integral of the right side by \(Ca^{-3/2}\), uniformly on \(\mathcal R\). Explicitly, after extension to the real line, that bound is
\[
\sqrt\pi\left(\frac{D}{32b^{5/2}}
+\frac{5\eta^2}{192b^{7/2}}\right)a^{-3/2}.
\]
The omitted Gaussian tails outside \([-\pi,\pi]\) are bounded by
\(2(aD\pi)^{-1}e^{-aD\pi^2/2}\), and hence also by \(Ca^{-3/2}\) for \(a\ge1\). Thus
\[
\int_{-\pi}^{\pi}
e^{aD(\cos t-1)+ia\eta(\sin t-t)}\,dt
=\sqrt{\frac{2\pi}{aD}}\,[1+O(a^{-1})],
\]
with one constant on all of \(\mathcal R\). We have proved
\[
\boxed{
Q_m(X)=\frac{e^{aF_{m/a}(X)}}{\sqrt{2\pi aD_{m/a}(X)}}
[1+O(a^{-1})]>0
}
\tag{7}
\]
uniformly for every integer \(m\) with \((m/a,X)\in\mathcal R\), once a is sufficiently large. Formula (7) includes \(X=0\), where (1) reduces to \((\pi a/2)^m/m!\).

There is also an absolute estimate without waiting for relative positivity. Taking absolute values in (3) and using its quadratic real-part bound gives
\[
|Q_m(X)|\le
\frac{\sqrt\pi}{2\sqrt{2aD_{m/a}(X)}}e^{aF_{m/a}(X)}.
\tag{8}
\]

## Fixed shift and actual adjacent window

For an integer N with \(\eta=N/a\in[71/100,73/100]\), every fixed shift \(|c|\le34\) lies in (4) once \(a\ge3400\). On \(\mathcal R\) the functions are smooth and
\[
\partial_\eta F_\eta=\log q_\eta,\qquad
\partial_\eta^2F_\eta=-D_\eta^{-1}.
\]
Taylor expansion in (7), with uniform control of its positive prefactor, gives
\[
Q_{N+c}(X)=
\frac{e^{aF_\eta(X)}}{\sqrt{2\pi aD_\eta(X)}}
q_\eta(X)^c[1+O(a^{-1})]
\quad(|c|\le34).
\tag{9}
\]
This real uniform statement follows directly from (3)–(7) and holds across the sign change of X.

Set
\[
P_j(X)=X^{j/2}I_j(\pi a\sqrt X),\quad
d_j=I_j(\pi a)-I_{j+1}(\pi a),
\]
\[
\widetilde v(E)=
\frac{P_{32}(X)-Q_{33}(X)}{d_{32}}
-\frac{P_{33}(X)-Q_{34}(X)}{d_{33}},
\qquad X=1-\frac{4E}{a}.
\tag{10}
\]
This is the entire interior continuation of the actual \(v_{32,a/4}\); both adjacent compact-seed terms are present. The exact derivative identities
\(\partial_EP_j=-2\pi P_{j-1}\),
\(\partial_EQ_j=-2\pi Q_{j+1}\), and \(P_{-j}=Q_j\) imply, for \(N>33\),
\[
\boxed{
S_N(E):=(-1)^N\widetilde v^{(N)}(E)
=(2\pi)^N
\left\{
\frac{Q_{N-32}-Q_{N+33}}{d_{32}}
-\frac{Q_{N-33}-Q_{N+34}}{d_{33}}
\right\}.
}
\tag{11}
\]

The exact positive-normalizer identity in [weighted angular matrix](../output/weighted-angular-matrix.md), equations (32)–(33), gives for \(j=32,33\)
\[
d_j(\pi a)=
\frac{(j+1/2)e^{\pi a}}{\sqrt{2\pi}(\pi a)^{3/2}}
[1+O(a^{-1})].
\tag{12}
\]
Its relative error lies between
\(- (j-1/2)(j+3/2)/(2\pi a)\) and zero. Thus this estimate does not subtract two uncontrolled Bessel approximations.

Define the signed adjacent amplitude
\[
\mathcal A(q)=
\frac{q^{-32}-q^{33}}{65}
-\frac{q^{-33}-q^{34}}{67}.
\]
Its exact factorization from [weighted angular correction](../output/weighted-angular-correction.md), equation (12), is
\[
\mathcal A(q)=
\frac{q^{-33}(q-1)^3}{65\cdot67}
\sum_{r=0}^{64}(r+1)(65-r)q^r.
\tag{13}
\]
Substituting (9) and (12) into the exact four-term expression (11) proves, uniformly for \(0\le E/a\le2599/10000\),
\[
\boxed{
S_N(E)=(2\pi)^N\,2\pi^{3/2}aD_\eta(X)^{-1/2}
e^{a(F_\eta(X)-\pi)}
\left[\mathcal A(q_\eta(X))+O(a^{-1})\right].
}
\tag{14}
\]
The error in brackets is additive, uniformly in the full source-to-shell interval. In particular,
\[
|S_N(E)|\le C(2\pi)^N a\,e^{a(F_\eta(1-4E/a)-\pi)}.
\tag{15}
\]
A relative claim on the whole interval would be unjustified: the leading amplitude has a third-order zero at \(q=1\), equivalently \(E/a=\eta/(2\pi)\), and changes sign there.

## Uniform shell positivity and phase

On the full weighted shell \(2001/10000\le x=E/a\le2599/10000\), one has
\[
-\frac{99}{2500}\le X\le\frac{499}{2500},\qquad
D_\eta(X)<\frac85,\qquad
q_\eta(X)>\frac{50}{39}>\frac54.
\tag{16}
\]
These bounds hold even with \(\eta\in[7/10,37/50]\): use
\((37/50)^2+(22/7)^2(499/2500)<(8/5)^2\).
The upper q bound in (5) still applies.

For \(q\ge5/4\), group the amplitude as
\[
\mathcal A(q)=
q^{33}\left(\frac q{67}-\frac1{65}\right)
+q^{-33}\left(\frac q{65}-\frac1{67}\right).
\]
Both terms are positive, and the first bracket is at least \(1/(5\cdot67)\). If
\[
\mathcal A^{\rm abs}(q)=
\frac{q^{-32}+q^{33}}{65}
+\frac{q^{-33}+q^{34}}{67},
\]
then on \(5/4\le q\le22/7\) one may use the safe bounds
\[
\mathcal A(q)\ge\frac{q^{33}}{5\cdot67}>0,\qquad
\mathcal A^{\rm abs}(q)\le
\frac{8q^{33}}{67},\qquad
\frac{\mathcal A^{\rm abs}}{\mathcal A}\le40.
\tag{17}
\]
Thus relative cancellation is bounded. Equations (14)–(17) give the requested uniform result
\[
\boxed{
S_N(E)=
(2\pi)^N\,2\pi^{3/2}aD_\eta(X)^{-1/2}
\mathcal A(q_\eta(X))
e^{a(F_\eta(X)-\pi)}
[1+O(a^{-1})]>0
}
\tag{18}
\]
on the entire weighted shell, for all sufficiently large a.

For source Hermite–Genocchi estimates the phase is smooth on the full interval and satisfies
\[
\partial_xF_\eta(1-4x)=-2\pi q_\eta(1-4x),\qquad
\partial_x^2F_\eta(1-4x)=
-\frac{4\pi^2q_\eta(1-4x)^2}{D_\eta(1-4x)}<0.
\tag{19}
\]
Hence the same phase supplies the uniform absolute bound (15), a positive two-sided shell bound from (18), and ordinary smooth phase differentiation. No source-to-shell signed integral is evaluated by this note; such an integral must account for the possible sign change before the shell.

## Physical cutoff and scope

For \(E>a/4\) the physical window has lost its two compact P terms. Therefore
\[
v_{32,a/4}(E)-\widetilde v(E)
=-\frac{P_{32}(X)}{d_{32}}+\frac{P_{33}(X)}{d_{33}}.
\tag{20}
\]
For negative \(X=-r\) the entire series gives
\(P_j(-r)=(-1)^j r^{j/2}J_j(\pi a\sqrt r)\), equivalently the standard connection formula [DLMF 10.27.6](https://dlmf.nist.gov/10.27.E6). On the shell \(0\le r\le99/2500<1\); the integer-order real bound \(|J_j|\le1\) gives
\[
|v_{32,a/4}(E)-\widetilde v(E)|
\le d_{32}^{-1}+d_{33}^{-1}
\le Ca^{3/2}e^{-\pi a}.
\tag{21}
\]
This is a zeroth-order cutoff-defect bound for actual source-plus-shell pairings.

The physical cutoff window is not globally \(C^N\) for the orders \(N\sim0.72a\) considered here. Equation (18) concerns the derivative of \(\widetilde v\), not a distributional derivative of the cutoff window. A Hermite–Genocchi formula spanning the cutoff must therefore be applied to \(\widetilde v\), with (20)–(21) added separately to the actual pairing. No high-order cutoff regularity, global modular functional, source-pairing sign, moment capacity or inverse-energy conclusion is asserted.

## Review

Two independent reviewers read equations (1)–(21) and the scope in full; both passed without mathematical corrections. They checked the coefficient-circle normalization for negative and zero X, the enlarged parameter rectangle, both Gaussian-moment coefficients and the absolute bound, fixed-shift coverage, the exact four-Q expression and normalizer, the cubic adjacent-amplitude factorization and bounded relative cancellation, the source additive error, shell positivity, phase derivatives and physical cutoff distinction. Exact rational arithmetic checked the parameter and cancellation bounds, and direct integer polynomial multiplication checked the degree-67 amplitude identity. Equation tags, local links, control characters and whitespace were checked. No source integration, parameter scan or numerical asymptotic fit is used.
