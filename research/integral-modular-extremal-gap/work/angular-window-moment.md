# Integer-spin moment constraint for exact angular cancellation

A compact response that cancels every actual tilted Bessel window must satisfy additional ordinary mass moments. Integer spin is essential: the endpoint phase of the Fourier transform is \(e^{2\pi iJ}=1\). The first two forced moments are
\[
\int dy=0,\qquad
\int\left(C^2-CE+\frac{J^2}{4}\right)dy=0.
\]
These conditions rule out exact angular cancellation by a positive scalar deficit and positive removal farther out in the annulus. They also rule out an alternating three-region class with angular donors at intermediate parabolic depth and an upper positive contribution at strictly smaller depth.

The result concerns **exact cancellation of the entire tilted family**. It does not give a quantitative bound for exponentially small nonzero pairings, and therefore does not establish an inverse-energy obstruction for unrestricted complete modular repairs. The full exterior and threshold terms remain in that different problem.

The [entry](../ENTRY.md) was read in full. The actual windows and completion identities are those in [threshold source reduction](threshold-source-reduction.md) and [monotone annulus cost](annulus-monotone-cost.md). The scalar deficit and complete remote-anchor initializer are those in [scalar annulus redistribution](scalar-annulus-redistribution.md). The new Fourier calculation uses [Poisson's Bessel integral](https://dlmf.nist.gov/10.9.E4) and its elementary power-series consequence, derived below.

## Exact cancellation hypothesis

Fix \(C>0\), and use the accepted order \(n=32\). Let \(y\) be a finite real signed ordinary measure on integer-spin physical points in \(\Omega_C\). Assume its support is compact and separated from the physical spin edge:

$$
E-|J|\ge\epsilon>0
\quad\text{on }\operatorname{supp}y.
\tag{1}
$$

For a family indexed by \(a\), this separation may depend on \(a\); the argument in this section is at fixed \(a\). The compact physical-interior hypothesis is material. A measure whose support accumulates at \(E=|J|\) is not covered by the separation argument below.

Put

$$
u=\tanh\theta,\qquad
B=C\sqrt{1-u^2},
\qquad
E_\theta=\frac{E+uJ}{\sqrt{1-u^2}},
\tag{2}
$$

and use the parity-even test
\[
V_\theta(E,J)=\frac{U_B(E_\theta)+U_B(E_{-\theta})}{2}.
\]
The exact cancellation hypothesis is

$$
\int V_\theta\,dy=0
\qquad\text{for every finite real }\theta.
\tag{3}
$$

Symmetrizing \(y\) under \(J\mapsto-J\) preserves (1), (3), all sign and depth hypotheses below, and every even moment used in the conclusion. Thus assume \(y\) is parity even and replace (3) by \(\int U_B(E_\theta)\,dy=0\).

Define

$$
\begin{aligned}
\lambda&=4\pi,&
\nu&=n+1,&
q&=\nu+\tfrac12=n+\tfrac32,\\
p_C(E,J)&=C^2-CE+\frac{J^2}{4},&
v_u(E,J)&=C^2(1-u^2)-C(E+uJ).
\end{aligned}
\tag{4}
$$

The shaped-band condition gives \(p_C\ge0\), and
\[
v_u=p_C-\left(Cu+\frac J2\right)^2.
\]
The quantity \(p_C\) will be called the parabolic depth.

## Separation of the entire transform

Introduce the entire function

$$
F_\nu(v)
=v^{-\nu/2}I_\nu(\lambda\sqrt v)
=\sum_{k\ge0}
\frac{(\lambda/2)^{\nu+2k}v^k}
     {k!\,\Gamma(\nu+k+1)}.
\tag{5}
$$

The accepted Hankel transform of the compact window is exactly
\[
(Hf_{n,B})(E_\theta)=B^\nu F_\nu(v_u).
\]
The other term \(f_{n,B}(E_\theta)\) vanishes unless \(v_u\ge0\). By (1),
\[
v_u\le C^2(1-u^2)-C\epsilon<0
\]
for all \(u\) in a sufficiently small open interval below \(1\). Hence (3), including its actual normalization, implies

$$
D(u):=\int F_\nu(v_u)\,dy=0
\tag{6}
$$

on that open interval. Compact support makes \(D\) entire in \(u\). The identity theorem therefore gives \(D\equiv0\).

No analytic continuation of the compactly supported first window term was used. It was first removed on a real open interval where it is identically zero.

## Fourier endpoint and ordinary moment

Write
\[
G_q(w)={}_0F_1(;q;w)
=\sum_{k\ge0}\frac{w^k}{k!(q)_k}.
\]
Poisson's Bessel integral and the series in the first argument give, for \(T\ge0\) and real \(Z\),

$$
\begin{aligned}
F_\nu(T^2-Z^2)
&=
c_\nu\int_{-\lambda}^{\lambda}
e^{i\xi Z}
(\lambda^2-\xi^2)^{\nu-\frac12}
G_q\!\left(\frac{T^2(\lambda^2-\xi^2)}4\right)d\xi,\\
c_\nu
&=\frac1{\sqrt\pi\,\Gamma(q)(2\lambda)^\nu}.
\end{aligned}
\tag{7}
$$

For completeness, at \(T=0\) this is precisely the Poisson formula for \(Z^{-\nu}J_\nu(\lambda Z)\). Expanding in \(T^2\) uses
\[
F_\nu(T^2-Z^2)
=\sum_{k\ge0}\frac{T^{2k}}{k!}
\left(\frac\lambda2\right)^kF_{\nu+k}(-Z^2).
\]
Inserting the Poisson formula term by term produces the series for \(G_q\). The series converges uniformly on the compact integration interval and on bounded \(T\), which also justifies its use against \(y\).

Apply (7) with \(T^2=p_C\) and \(Z=Cu+J/2\). Equation (6) becomes the Fourier transform of the integrable density
\[
c_\nu(\lambda^2-\xi^2)^{\nu-\frac12}H(\xi),
\]
where

$$
H(\xi)=
\int e^{i\xi J/2}
G_q\!\left(\frac{p_C(\lambda^2-\xi^2)}4\right)dy.
\tag{8}
$$

Fourier uniqueness gives \(H=0\) on \((-\lambda,\lambda)\). The function \(H\) is entire, so its endpoint values and derivatives vanish as well.

Since \(J\in\mathbb Z\),
\[
e^{i\lambda J/2}=e^{2\pi iJ}=1.
\]
Consequently,

$$
H(\lambda)=\int dy,\qquad
H'(\lambda)
=\frac i2\int J\,dy-\frac{\lambda}{2q}\int p_C\,dy.
\tag{9}
$$

Parity removes the odd moment. Thus

$$
\boxed{\int dy=0,\qquad \int p_C\,dy=0.}
\tag{10}
$$

Even without symmetrization, real and imaginary parts of \(H'(\lambda)=0\) separate these moments. One further derivative gives the additional constraint

$$
\boxed{
\int\left[
p_C^2-\frac{q(q+1)}{16\pi^2}J^2
\right]dy=0.
}
\tag{11}
$$

Here the already vanishing \(p_C\) moment and the odd \(Jp_C\) moment have been removed. Higher derivatives of (8) give further explicit mixed moments. These are necessary conditions; no converse asserting that a finite collection suffices is claimed.

## Removal-only consequence

Suppose \(y=\mu-\nu_-\), with \(\mu,\nu_-\ge0\), \(\mu\ne0\), and
\[
\inf_{\operatorname{supp}\mu}p_C
>
\sup_{\operatorname{supp}\nu_-}p_C.
\]
The first identity in (10) equates their masses, and the second then contradicts the strict depth separation. Hence (3) is impossible.

This applies to an inner scalar cell and any donor region separated from it in shaped radius. Indeed, at shaped radius
\[
r=\frac{E+\sqrt{E^2-J^2}}2,
\]
one has

$$
p_C
=C(C-r)\left(1-\frac{J^2}{4Cr}\right)
\le C(C-r).
\tag{12}
$$

The scalar point \((g,0)\) has depth \(C(C-g)\). Every donor with \(r>g\) has strictly smaller depth. A scalar interval of positive width is handled by a strict separation between its maximal energy and the donors' minimal shaped radius. The donor spin need not be small.

## Alternating angular three-region consequence

Consider now \(C=\beta a\), and a response

$$
y_a=\mu_a-\nu_a+\pi_a,
\qquad
\mu_a,\nu_a,\pi_a\ge0,
\qquad
m_a:=\mu_a(\Omega_C)>0.
\tag{13}
$$

Assume all measures satisfy (1), and their depths obey fixed separated bounds

$$
\begin{array}{ll}
\mu_a:&
L_-a^2\le p_C\le L_+a^2,\\
\nu_a:&
N_-a^2\le p_C\le N_+a^2,\\
\pi_a:&
0\le p_C\le (N_--\Delta)a^2,
\end{array}
\qquad
0<\Delta<N_-\le N_+<L_-.
\tag{14}
$$

Assume in addition that \(\mu_a\) is scalar and remains on a fixed macroscopic interval strictly between \(0\) and \(C\). No exponential lower bound on its mass is needed.

If every tilted pairing vanished exactly, (10) would imply, writing \(P_a=\pi_a(\Omega_C)\) and \(N_a=\nu_a(\Omega_C)\),

$$
N_a=m_a+P_a,
\qquad
N_-(m_a+P_a)
\le L_+m_a+(N_--\Delta)P_a.
\tag{15}
$$

Therefore

$$
P_a\le\frac{L_+-N_-}{\Delta}\,m_a,
\qquad
N_a\le
\left(1+\frac{L_+-N_-}{\Delta}\right)m_a.
\tag{16}
$$

The ordinary masses of both the angular removal and the upper addition are bounded by a fixed multiple of the actual deficit mass.

The zero-tilt window now contradicts (3). On the scalar support of \(\mu_a\), its negative pairing has absolute value at least
\[
m_a\exp\!\left[
\left(4\pi\sqrt{L_-}-4\pi\beta+o(1)\right)a
\right].
\]
On the other two supports, the cold argument at zero tilt is
\[
C^2-CE=p_C-\frac{J^2}{4}\le N_+a^2.
\]
The actual Bessel formula, including its bounded oscillatory part, gives
\[
\left|\int U_C\,d(\pi_a-\nu_a)\right|
\le
\operatorname{poly}(a)m_a
\exp\!\left[
\left(4\pi\sqrt{N_+}-4\pi\beta\right)a
\right].
\]
Since \(L_->N_+\), these quantities cannot cancel for all sufficiently large \(a\). Thus the separated three-region class (13)–(14) cannot satisfy the exact continuum constraint, even with arbitrary angular donors and arbitrary coefficients.

This conclusion uses the depth ordering in (14). Ordering only by energy is insufficient, because a spinning upper addition can have larger \(p_C\).

## Application to the actual scalar deficit

For the known remote-anchor initializer, the actual scalar deficit \(d_a(E)dE/E\) is supported in
\[
.15a<E<.18a
\]
once the fixed anchor loss is chosen small enough. If that deficit is nonzero, take it as \(\mu_a\). At \(\beta=.36\), it satisfies

$$
L_-=.0648,\qquad L_+=.0756.
\tag{17}
$$

Allow the negative donor to use all integer spins in the fixed-energy reservoir

$$
E=x_*a+O(1),\qquad
x_*=\frac{\beta}{1+\beta},
\qquad
|J|\le j_*a+O(1),
\qquad
j_*=\frac{\sqrt\beta(x_*-\kappa)}{\sqrt{\beta-\kappa}}.
\tag{18}
$$

This includes the common angular donor profile. Its limiting depth range is

$$
\begin{aligned}
j_*&=.1501852538683\ldots,\\
N_-&=\beta(\beta-x_*)
=.0343058823529\ldots,\\
N_+&=N_-+\frac{j_*^2}{4}
=.0399447849728\ldots.
\end{aligned}
\tag{19}
$$

An upper positive scalar reservoir at \(E=.30a+O(1)\) has depth
\[
p_C/a^2=.0216+o(1)<N_-.
\]
Choose slightly relaxed fixed bounds to absorb the \(O(1)\) cell widths and integer rounding. They still satisfy (14). The strict zero-tilt action gap is

$$
4\pi\left(\sqrt{.0648}-\sqrt{N_+}\right)
=.6873368228641\ldots.
\tag{20}
$$

Thus replacing the narrow scalar donor by this entire angular reservoir, while retaining an upper positive scalar cell, cannot make all tilted band moments vanish exactly. This statement uses the actual deficit of the specified initializer and permits its mass to be arbitrarily small. If the actual deficit vanishes, the zero response remains available.

## Scope for a complete modular repair

For an actual compact seed \(\eta_a\), its complete band response \(y_a=(\eta_a+R\eta_a)|_{\Omega_C}\) obeys

$$
\int_{\Omega_C}V_\theta y_a\,d\omega
=-t(\eta_a)
-\int_{\Omega_C^c}V_\theta(\eta_a+R\eta_a)\,d\omega.
\tag{21}
$$

The direct remote anchor is included in the exterior term. A threshold-free repair removes the first term, but does not remove the second. The present result therefore excludes a specified **exact band-moment design**, rather than setting the right side of (21) to zero without justification.

A useful inverse bound requires exponentially accurate simultaneous control of these nonzero pairings. The analytic-continuation step used to derive (10) has not been made quantitatively stable at that accuracy. The result also leaves open positive upper contributions whose parabolic-depth range overlaps or crosses the donor range, and responses approaching the physical spin edge.
