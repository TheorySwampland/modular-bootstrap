# A real exact-gap deformation of a signed atomic kernel

## Result

For every real \(b\ge13/12\), there is a nonzero real signed, locally finite atomic homogeneous modular kernel

\[
\mathcal F_b(\tau)=\sqrt y\,\Theta_b(\tau,-\bar\tau),
\qquad
\Theta_b(\tau,-\bar\tau)
=\sum_{E,J}d_b(E,J)e^{-2\pi yE+2\pi ixJ},
\tag{1}
\]

with integer spin, zero scalar sector, and exact gap \(b\). More precisely,

\[
\begin{gathered}
E\in b+\frac13\mathbb Z_{\ge0},\qquad J\in\mathbb Z,
\qquad E\ge |J|+b-1,\\
d_b(E,-J)=-d_b(E,J),\qquad
d_b(b,1)=1,\quad d_b(b,-1)=-1,\\
\sum_{E,J}|d_b(E,J)|e^{-2\pi tE}<\infty
\qquad(t>0).
\end{gathered}
\tag{2}
\]

It satisfies full \(S,T\) invariance. For every fixed \(a>0\) and \(b\ge13/12\), there is a finite constant \(D_{a,b}\) such that

\[
P_{\mathrm{abs},b}(t)
:=\sum_{E,J}|d_b(E,J)|e^{-2\pi tE}
\le D_{a,b}\,t^{-1}e^{2\pi a/t}
\qquad(t>0).
\tag{3}
\]

The coefficients need not be integers and have both signs. This is a homogeneous direction without a vacuum, not a positive target spectrum or a demonstrated difference of two positive target spectra. The deformation gives arbitrary real exact gap, including an irrational energy offset; it does not establish a new existence interval for \(\kappa_*\).

The construction multiplies the reviewed sixfold kernel of [atomic-rigidity/construction.md](../atomic-rigidity/construction.md) by a nonnegative real power of a paired sigma factor. Its global branch uses the covering result in [atomic-rigidity/descent.md](../atomic-rigidity/descent.md). No negative power is needed.

## Input

Set

\[
\zeta=e^{\pi i/3},\quad
\Lambda=\mathbb Z+\zeta\mathbb Z,\quad
I=\int_1^\infty\eta(it)^4\,dt,\quad
A=\frac3{2\pi I}>0,
\tag{4}
\]

and use the normalized Abel coordinate

\[
z(\tau)=\frac1{-2iI}\int_{i\infty}^{\tau}\eta(w)^4\,dw
=\mathcal U(Q),\qquad Q=e^{2\pi i\tau/6}.
\tag{5}
\]

The committed construction and descent prove

\[
\begin{gathered}
z(S\tau)=1-z(\tau),\qquad
z(T\tau)=\zeta z(\tau),\qquad
z(-\bar\tau)=\overline{z(\tau)},\\
\mathcal U(Q)=AQ+O(Q^7),\qquad
\mathcal U(\zeta Q)=\zeta\mathcal U(Q),\\
z:\mathbb H\longrightarrow\mathbb C\setminus\Lambda
\quad\text{is a universal covering}.
\end{gathered}
\tag{6}
\]

In particular \(\mathcal U(Q)\notin\Lambda\) whenever \(0<|Q|<1\). It is this last fact, beyond the nonvanishing of \(z'\), that justifies the fractional power below.

Fix one reviewed kernel

\[
\Theta_0(\tau,w)=\eta(\tau)\eta(w)G(z(\tau),z(w)),
\tag{7}
\]

where \(G\) is the single orbit kernel \(G_{(1,3)}\), or its fixed Gaussian orbit sum, divided by its positive leading coefficient. For the single orbit, take \(G=I^6G_{(1,3)}/(81\sqrt3)\); the leading coefficient before normalization is \(81\sqrt3/I^6\), as computed in equation (16) of the committed construction. The resulting normalized bidisk series is

\[
\Theta_0(\tau,w)
=q_\tau^{1/24}q_w^{1/24}H_0(Q,W),
\qquad
H_0(Q,W)=Q^6-W^6+\text{terms of total degree greater than six}.
\tag{8}
\]

Here \(W=e^{2\pi iw/6}\). The coefficients of \(H_0\) are real; it is holomorphic on the full unit bidisk and obeys

\[
H_0(\zeta Q,\zeta^{-1}W)=H_0(Q,W),
\qquad H_0(W,Q)=-H_0(Q,W).
\tag{9}
\]

The function \(\sqrt y\,\Theta_0(\tau,-\bar\tau)\) is fully modular invariant. The established growth estimates are

\[
\begin{aligned}
|z(x+iy)|&\le C(1+\log(1/y)),\\
|G(z,v)|&\le C\exp\{C(1+|z|^2+|v|^2)\},
\end{aligned}
\qquad 0<y\le1,
\tag{10}
\]

with the first estimate uniform in a strip of width six. The normalization in (8) only changes these constants.

## Sigma normalization

Let \(\sigma_\Lambda\) be the Weierstrass sigma function normalized by \(\sigma_\Lambda'(0)=1\). The standard defining product makes it odd, entire, and zero precisely and simply at \(\Lambda\). It also gives real Taylor coefficients and

\[
\sigma_\Lambda(\zeta z)=\zeta\sigma_\Lambda(z),
\qquad
\sigma_\Lambda(\bar z)=\overline{\sigma_\Lambda(z)},
\tag{11}
\]

because rotation by \(\zeta\) and conjugation preserve \(\Lambda\). The primary formula reference is [NIST DLMF §23.2, equation 23.2.6](https://dlmf.nist.gov/23.2.E6).

Write \(Z_\Lambda=\sigma_\Lambda'/\sigma_\Lambda\), and let
\(h_\ell=Z_\Lambda(z+\ell)-Z_\Lambda(z)\) be the quasi-period for the full period \(\ell\in\Lambda\). Quasi-periodicity and the Legendre relation are given in [DLMF equations 23.2.11–23.2.17](https://dlmf.nist.gov/23.2#iii). Their full-period normalization is

\[
h_1\zeta-h_\zeta=2\pi i.
\tag{12}
\]

Differentiating (11) gives \(Z_\Lambda(\zeta z)=\zeta^{-1}Z_\Lambda(z)\), so \(h_\zeta=\zeta^{-1}h_1\). Equation (12) therefore yields

\[
K:=h_1=\frac{2\pi}{\sqrt3},
\qquad
h_\ell=K\bar\ell\quad(\ell\in\Lambda).
\tag{13}
\]

For \(\ell=m+n\zeta\), the sigma quasi-period formula becomes

\[
\sigma_\Lambda(z+\ell)
=\epsilon_\ell
\exp\{K\bar\ell(z+\ell/2)\}\sigma_\Lambda(z),
\qquad
\epsilon_\ell=(-1)^{m+n+mn}.
\tag{14}
\]

Conjugation gives \(\epsilon_{\bar\ell}=\epsilon_\ell\).

Define the entire paired factor

\[
\Phi(z,v)=\sigma_\Lambda(z)\sigma_\Lambda(v)e^{-Kzv}.
\tag{15}
\]

The two signs in (14) cancel. Its exponential multipliers also cancel, since

\[
K\bar\ell(z+\ell/2)+K\ell(v+\bar\ell/2)
-K[(z+\ell)(v+\bar\ell)-zv]=0.
\]

Thus

\[
\begin{gathered}
\Phi(z+\ell,v+\bar\ell)=\Phi(z,v),\\
\Phi(\zeta z,\zeta^{-1}v)=\Phi(z,v),\qquad
\Phi(v,z)=\Phi(z,v).
\end{gathered}
\tag{16}
\]

In particular \(\Phi(1-z,1-v)=\Phi(z,v)\). On the physical slice,

\[
\Phi(z,\bar z)=|\sigma_\Lambda(z)|^2e^{-K|z|^2}>0
\qquad(z\notin\Lambda).
\tag{17}
\]

The same calculation supplies the growth estimate needed later, without a separate assertion about order and type. The continuous function
\(|\sigma_\Lambda(z)|e^{-K|z|^2/2}\) is \(\Lambda\)-periodic by (14), so its maximum on a compact fundamental parallelogram bounds it everywhere. Hence

\[
|\sigma_\Lambda(z)|\le C_\Lambda e^{K|z|^2/2},
\qquad
|\Phi(z,v)|\le C_\Lambda^2
\exp\{K(|z|^2+|v|^2)\}.
\tag{18}
\]

The second inequality uses \(-\operatorname{Re}(zv)\le|z||v|\le(|z|^2+|v|^2)/2\).

## Global power

The function

\[
B(Q)=\frac{\sigma_\Lambda(\mathcal U(Q))}{AQ}
\tag{19}
\]

extends to a holomorphic nonvanishing function on the full unit disk, with \(B(0)=1\). At zero this follows from (6) and \(\sigma_\Lambda'(0)=1\); at every other point it follows from \(\mathcal U(Q)\notin\Lambda\). It has real Taylor coefficients and satisfies \(B(\zeta Q)=B(Q)\).

There is therefore a unique holomorphic logarithm \(L(Q)\) on the disk with \(L(0)=0\) and \(e^{L(Q)}=B(Q)\). Uniqueness gives real Taylor coefficients and
\(L(\zeta Q)=L(Q)\).
For a real parameter \(s\ge0\), set

\[
\begin{aligned}
C_s(Q,W)
&=\exp\left\{s\left[L(Q)+L(W)
-K\mathcal U(Q)\mathcal U(W)\right]\right\},\\
D_s(\tau,w)
&=\exp\left(\frac{2\pi i s}{6}(\tau+w)\right)C_s(Q,W).
\end{aligned}
\tag{20}
\]

The notation \((QW)^s\), when used for the first factor in \(D_s\), always means the exponential displayed in (20), not a principal branch in the punctured bidisk. The function \(C_s\) is a nonvanishing holomorphic bidisk unit with \(C_s(0,0)=1\). Its coefficients are real, and

\[
C_s(W,Q)=C_s(Q,W),\qquad
C_s(\zeta Q,\zeta^{-1}W)=C_s(Q,W).
\tag{21}
\]

On \(w=-\bar\tau\), \(W=\bar Q\), the expression inside the logarithm is paired with its conjugate. Equations (19)–(20) give the exact positive identity

\[
D_s(\tau,-\bar\tau)
=A^{-2s}\Phi(z(\tau),\overline{z(\tau)})^s>0.
\tag{22}
\]

The power on the right is the ordinary nonnegative real power of a strictly positive number. It follows from (6), (16), and (22) that \(D_s\) is invariant under the paired physical \(S,T\) transformations. These identities extend to \(\mathbb H^2\): after writing
\((\tau,w)=(x+iy,-x+iy)\), holomorphic uniqueness on an open real two-plane proves equality of the two complexifications. Thus there is no unaccounted modular phase from the fractional power.

For all independent \(\tau,w\in\mathbb H\), the modulus also satisfies

\[
|D_s(\tau,w)|
=A^{-2s}|\Phi(z(\tau),z(w))|^s.
\tag{23}
\]

Indeed the real part of each chosen logarithm equals the logarithm of the modulus. The restriction \(s\ge0\) allows the upper estimate (18) to be raised to the power \(s\); no lower bound near the lattice is needed.

## Spectrum and exact gap

Define

\[
\Theta_s(\tau,w)=\Theta_0(\tau,w)D_s(\tau,w),
\qquad
H_s(Q,W)=H_0(Q,W)C_s(Q,W).
\tag{24}
\]

The product is fully homogeneous modular by the preceding section. It has a genuine expansion

\[
\Theta_s(\tau,w)
=q_\tau^{1/24+s/6}q_w^{1/24+s/6}
\sum_{r,t\ge0}h^{(s)}_{r,t}Q^rW^t.
\tag{25}
\]

The coefficients are real and, by (9) and (21),

\[
h^{(s)}_{r,t}=0\ \text{unless }r-t\in6\mathbb Z,
\qquad
h^{(s)}_{r,t}=-h^{(s)}_{t,r}.
\tag{26}
\]

The spectral labels are

\[
\begin{aligned}
p&=\frac1{24}+\frac s6+\frac r6,&
\bar p&=\frac1{24}+\frac s6+\frac t6,\\
E&=\frac1{12}+\frac s3+\frac{r+t}{6},&
J&=\frac{r-t}{6}.
\end{aligned}
\tag{27}
\]

This assignment is injective. Hence finite energy contains only finitely many support points, spin is integral, and

\[
E-|J|=\frac1{12}+\frac s3+\frac{\min(r,t)}3
\ge\frac1{12}+\frac s3.
\tag{28}
\]

Antisymmetry removes every scalar coefficient. Since \(C_s(0,0)=1\), its multiplication does not change the first nonzero homogeneous part of \(H_0\):

\[
H_s(Q,W)=Q^6-W^6+\text{terms of total degree greater than six}.
\tag{29}
\]

Therefore the exact gap is

\[
b_s=\frac{13}{12}+\frac s3,
\tag{30}
\]

attained at spins \(1,-1\) with coefficients \(1,-1\). Equation (26) makes \(r+t\) even, so the supported energies lie in \(b_s+\frac13\mathbb Z_{\ge0}\). Given any real \(b\ge13/12\), choose \(s=3b-13/4\ge0\). Equations (27)–(30) then give (2).

The common chiral phase in (25) is allowed to be irrational. Its contribution cancels in the physical \(T\) multiplier because it is identical in the two chiral exponents; integer spin follows from (26). No assertion of integer spectral multiplicities is made.

## Absolute thermal estimate

Holomorphy of \(H_s\) on the full bidisk already proves absolute thermal convergence at each \(t>0\): apply Cauchy's estimate on any larger bidisk than
\(|Q|=|W|=e^{-\pi t/3}\).
To retain the quantitative bound (3), use the explicit two-radius argument.

For \(0<t\le1\), put

\[
R=e^{-\pi t/6},\qquad r=e^{-\pi t/3}=R^2.
\tag{31}
\]

On \(|Q|=|W|=R\), the two imaginary parts are \(t/2\). Equations (10), (18), and (23), together with the eta estimate used in the committed construction, give

\[
|\Theta_s(\tau,w)|
\le \mathcal C_s\,t^{-1/2}
\exp\{\mathcal C_s(1+\log^2(1/t))\}.
\tag{32}
\]

Here and below \(\mathcal C_s\) denotes a finite positive constant depending on the fixed deformation parameter. Dividing out the fractional monomial in (25) multiplies the bound by
\(\exp\{2\pi t(1/24+s/6)\}\), which is bounded for fixed \(s\) and \(0<t\le1\). Thus the same form bounds \(\sup_{|Q|=|W|=R}|H_s|\).

If \(M_s(t)\) denotes that supremum, Cauchy's coefficient estimate gives

\[
\begin{aligned}
P_{\mathrm{abs},b_s}(t)
&=e^{-2\pi t(1/12+s/3)}
\sum_{r_0,t_0\ge0}|h^{(s)}_{r_0,t_0}|\,r^{r_0+t_0}\\
&\le \frac{M_s(t)}{(1-r/R)^2}\\
&\le \mathcal C_s\,t^{-5/2}
\exp\{\mathcal C_s(1+\log^2(1/t))\}.
\end{aligned}
\tag{33}
\]

For \(t\ge1\), positivity of the absolute coefficients and the exact gap give

\[
P_{\mathrm{abs},b_s}(t)
\le P_{\mathrm{abs},b_s}(1)e^{-2\pi b_s(t-1)}.
\tag{34}
\]

Since \(\log^2(1/t)=o(1/t)\), (33) implies
\(\sup_{0<t\le1} t e^{-2\pi a/t}P_{\mathrm{abs},b_s}(t)<\infty\)
for every fixed \(a>0\). Equation (34) controls the remaining temperatures, proving (3). A further nonzero scalar rescaling can make the coefficient in (3) arbitrarily small while preserving the exact gap and all qualitative conclusions; it then changes the normalization \(d_b(b,1)=1\).

## Scope and review

The result replaces the discrete gap family of the original real signed construction by every real \(b\ge13/12\). It preserves purity, integer spin, zero scalar sector, full homogeneous modularity, atomic local finiteness, and all-temperature absolute convergence. It does not preserve or assert integer coefficients, positivity, rational coefficients, or a particular holomorphic separation rank.

For an irrational \(b\), the energy offset is irrational, so results restricted to a rational energy phase do not apply on that hypothesis. This observation does not supply an integer counterexample to those results. In particular, the construction does not improve the existence range for the positive-vacuum class in [the problem](../../input/problem.md).

The sigma input is limited to its canonical product, zeros, and standard quasi-period and Legendre identities, with primary links above. Rotation, the value \(K=2\pi/\sqrt3\), paired cancellation, the global branch, the growth estimate, and the spectral conclusions are derived explicitly here. A complete [independent review](review.md) passed, including the full-period normalization, the physical branch and its complexification, the exact gap and purity margin, and both radii in the absolute coefficient estimate. No unresolved mathematical correction remains in the stated result.
