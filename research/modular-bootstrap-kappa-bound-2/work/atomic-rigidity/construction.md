# Three-phase atomic kernel with real coefficients

## Result and scope

There is a nonzero homogeneous modular function

\[
\mathcal F(\tau)=\sqrt y\,\Theta(\tau),\qquad
\Theta(\tau)=\sum_{E,J}d(E,J)e^{-2\pi yE+2\pi ixJ},
\]

with real signed coefficients, locally finite atomic support, integer spin, zero scalar sector, and exact gap \(13/12\). It satisfies

\[
E\ge |J|+\frac1{12},\qquad
E\in\frac1{12}+\frac13\mathbb Z,
\qquad
\sum_{E,J}|d(E,J)|e^{-2\pi tE}<\infty\quad(t>0).
\tag{1}
\]

The complexified kernel has infinite holomorphic separation rank. Thus finite energy phases, purity, atomicity, absolute thermal convergence, and scalar vanishing do not force finite holomorphic rank over real coefficients. A finite-rank version also exists. The construction uses an elementary primitive of \(\eta^4\), so it requires neither a Maass expansion nor a crown-extension theorem.

For every fixed \(a>0\), its absolute thermal sum obeys a bound

\[
P_{\mathrm{abs}}(t)\le D_a\,t^{-1}e^{2\pi a/t}\qquad(t>0).
\tag{2}
\]

A nonzero rescaling fits any prescribed positive coefficient in (2), for that fixed \(a\). This is the same shape of upper estimate available for an actual pair of positive partitions; the constructed kernel is not asserted to be such a difference. Integer coefficients are not established. Indeed, after normalizing the leading coefficient to one, an explicitly identified next coefficient is nonintegral. Consequently this construction does not resolve the integer atomic homogeneous problem or the target positive-vacuum problem.

Finite rational linear combinations of the same elementary kernels yield exact gaps \(13/12+M/3\) for every integer \(M\ge0\). In particular their gaps are unbounded. This discrete family does not assert arbitrary real exact-gap tunability.

## Affine modular coordinate

Set

\[
\zeta=e^{\pi i/3},\qquad
I=\int_1^\infty\eta(it)^4\,dt>0,
\qquad
u(\tau):=\int_{i\infty}^\tau\eta(s)^4\,ds,
\qquad
z(\tau)=\frac{u(\tau)}{-2iI}.
\tag{3}
\]

The integral defines a holomorphic function on the upper half-plane, since \(\eta^4\) is holomorphic and decays at the cusp. The standard eta product and transformation formulas give

\[
\eta(\tau+1)^4=\zeta\eta(\tau)^4,
\qquad
\eta(-1/\tau)^4=-\tau^2\eta(\tau)^4.
\]

Differentiating \(u(-1/\tau)+u(\tau)\), and then evaluating at \(\tau=i\), gives the constant \(2u(i)=-2iI\). The translation constant is zero by taking the cusp limit. Hence

\[
z(-1/\tau)=1-z(\tau),\qquad
z(\tau+1)=\zeta z(\tau),\qquad
z(-\bar\tau)=\overline{z(\tau)}.
\tag{4}
\]

The last identity also follows from the Fourier series. If

\[
\eta(\tau)^4=q^{1/6}\sum_{n\ge0}b_nq^n,
\qquad b_n\in\mathbb Z,\quad b_0=1,
\]

then

\[
z(\tau)=Aq^{1/6}\sum_{n\ge0}\frac{b_n}{6n+1}q^n,
\qquad A=\frac3{2\pi I}>0.
\tag{5}
\]

The coordinate has nonzero derivative everywhere, because eta has no zero in the upper half-plane. The affine maps in (4) generate rotations by \(\zeta\) and translations by the hexagonal lattice

\[
\Lambda=\mathbb Z+\zeta\mathbb Z.
\]

For example, the composition \(S T^3\) acts by \(z\mapsto z+1\), and its conjugate by \(T\) translates by \(\zeta\). This is the Euclidean triangle quotient of type \((2,3,6)\). The explicit identities (4), rather than any global uniformization assertion, are all that the construction needs.

## Entire torus kernel

For independent complex variables \(z,v\), define

\[
X(z,v)=\frac{\zeta v-\bar\zeta z}{\zeta-\bar\zeta},
\qquad
Y(z,v)=\frac{z-v}{\zeta-\bar\zeta},
\qquad
e_{m,n}(z,v)=\exp\bigl(2\pi i[mX(z,v)+nY(z,v)]\bigr).
\tag{6}
\]

On the physical slice \(v=\bar z\), writing \(z=x+\zeta y\) gives \(X=x\) and \(Y=y\). Thus these are the ordinary characters of the real torus \(\mathbb C/\Lambda\). They are entire on \(\mathbb C^2\) and invariant under paired translations

\[
(z,v)\longmapsto(z+\lambda,v+\bar\lambda),\qquad\lambda\in\Lambda.
\]

Define two maps on the frequency lattice by

\[
R(m,n)=(n,n-m),\qquad C(m,n)=(m,m-n).
\tag{7}
\]

The rotation \((z,v)\mapsto(\zeta z,\zeta^{-1}v)\) sends \(e_k\) to \(e_{Rk}\), and the interchange \((z,v)\mapsto(v,z)\) sends it to \(e_{Ck}\). We have \(R^6=1\), \(R^3k=-k\), and \(CRC=R^{-1}\). For \(k=(1,3)\), the two six-element orbits \(\{R^r k\}\) and \(\{R^r Ck\}\) are disjoint. Put

\[
A_k(z,v)=\sum_{r=0}^5e_{R^r k}(z,v),\qquad
G_k(z,v)=-i\bigl(A_k(z,v)-A_{Ck}(z,v)\bigr).
\tag{8}
\]

This entire kernel is nonzero by uniqueness of torus Fourier coefficients. It is invariant under paired lattice translations and under the above rotation, and it is antisymmetric:

\[
G_k(v,z)=-G_k(z,v).
\tag{9}
\]

Its Taylor coefficients are real. Indeed,

\[
\overline{e_k(\bar z,\bar v)}=e_{-Ck}(z,v),
\]

so \(\overline{A_k(\bar z,\bar v)}=A_{Ck}(z,v)\), using \(-k=R^3k\). This proves \(\overline{G_k(\bar z,\bar v)}=G_k(z,v)\). On the physical slice, \(G_k\) is purely imaginary; this is compatible with real signed spectral coefficients because the coefficients at opposite spins have opposite signs.

For the infinite-rank example take

\[
c_\ell=10^{2-2\ell^2}>0,\qquad
G(z,v)=\sum_{\ell\ge1}c_\ell G_{\ell k}(z,v).
\tag{10}
\]

The series converges normally on every compact subset of \(\mathbb C^2\): each summand is a finite sum of exponentials with exponents linear in \(\ell\), whereas \(c_\ell\) decays as a Gaussian. It inherits all the stated symmetries and real Taylor coefficients. Its distinct torus Fourier orbits have nonzero coefficients, so it is nonzero. The simpler choice \(G=G_k\) will give the finite-rank version.

## Pullback and spectral support

For \(\tau,w\in\mathbb H\), set

\[
\Theta(\tau,w)=\eta(\tau)\eta(w)\,
G\bigl(z(\tau),z(w)\bigr),
\qquad
\mathcal F(\tau)=\sqrt{\operatorname{Im}\tau}\,
\Theta(\tau,-\bar\tau).
\tag{11}
\]

The physical primary transform is \(\Theta(\tau)=\Theta(\tau,-\bar\tau)\), and its associated weight-zero partition expression is \(Z=\Theta/|\eta|^2\). These normalizations agree with the repository convention.

By (4), the physical \(T\) transformation rotates the two kernel arguments by \(\zeta\) and \(\zeta^{-1}\). Their eta multipliers cancel. The physical \(S\) transformation sends the arguments to \((1-z,1-v)\); this is a paired lattice translation composed with the third power of the rotation. Moreover \(\sqrt y\,|\eta(\tau)|^2\) is modular invariant. Thus \(\mathcal F\) is fully \(S,T\) invariant.

Let

\[
Q=e^{2\pi i\tau/6},\qquad W=e^{2\pi iw/6}.
\]

Equation (5), the eta product, and entire holomorphy of \(G\) imply a genuine bidisk expansion

\[
\Theta(\tau,w)
=q_\tau^{1/24}q_w^{1/24}
\sum_{r,s\ge0}h_{r,s}Q^rW^s,
\qquad h_{r,s}\in\mathbb R,
\tag{12}
\]

absolutely convergent for every \(|Q|,|W|<1\). Rotation invariance and antisymmetry imply

\[
h_{r,s}=0\quad\text{unless }r-s\equiv0\pmod6,
\qquad h_{r,s}=-h_{s,r}.
\tag{13}
\]

The corresponding atomic spectrum is

\[
p=\frac1{24}+\frac r6,\quad
\bar p=\frac1{24}+\frac s6,\quad
E=\frac1{12}+\frac{r+s}{6},\quad
J=\frac{r-s}{6},\quad
d(E,J)=h_{r,s}.
\tag{14}
\]

This map from \((r,s)\) to \((E,J)\) is injective. It proves local finiteness, integer spin, and \(E-|J|\ge1/12\). The scalar coefficients vanish because \(h_{r,r}=0\). Since \(r-s\) is divisible by six, \(r+s\) is even, giving the three energy phases in (1). Absolute convergence of (12) at \(Q=W=e^{-\pi t/3}\) proves all-temperature total variation.

Rotation and antisymmetry force all Taylor terms of \(G_k\) of degree below six to vanish. Directly, with

\[
\alpha=\pi\left(\frac5{\sqrt3}+i\right),
\qquad e_{1,3}(z,v)=e^{\alpha z-\bar\alpha v},
\]

one obtains

\[
[z^6]G_k=\frac{\operatorname{Im}(\alpha^6)}{60}
=\frac{64\pi^6}{3\sqrt3}>0,
\qquad [v^6]G_k=-[z^6]G_k.
\tag{15}
\]

Consequently the leading term of (11) is

\[
\frac{81\sqrt3}{I^6}\left(\sum_{\ell\ge1}c_\ell\ell^6\right)
\left(q_\tau^{25/24}q_w^{1/24}
-q_\tau^{1/24}q_w^{25/24}\right).
\tag{16}
\]

The sum in parentheses is positive. Equations (13)–(16) prove exact gap \(13/12\), at spins \(\pm1\).

## Infinite separation rank

Suppose, for contradiction, that the section space

\[
V=\operatorname{span}\{G(\,\cdot\,,v):v\in\mathbb C\}
\]

were finite-dimensional. Paired period one gives

\[
G(z+1,v)=G(z,v-1),
\]

so left translation \(L_1f(z)=f(z+1)\) preserves \(V\). Its characteristic polynomial supplies a nonzero polynomial \(P\) with

\[
P(L_1)G(z,v)=0.
\tag{17}
\]

All shifts can be passed through (10) by normal convergence. Restricting to \(v=\bar z\) gives a normally convergent torus Fourier series. At frequency \(\ell k\), its coefficient is the nonzero original coefficient \(-ic_\ell\) times \(P(e^{\ell\alpha})\). No other orbit in (10) contains \(\ell k\), since \(k\) is primitive and its reflected orbit is distinct. Fourier uniqueness therefore gives

\[
P(e^{\ell\alpha})=0\qquad(\ell\ge1).
\]

But \(e^{\ell\alpha}=(-1)^\ell e^{5\pi\ell/\sqrt3}\) are pairwise distinct. This contradicts \(P\ne0\).

The same infinite-rank statement holds after the pullback (11). Multiplication by nonvanishing eta factors preserves rank. The map \(z(\tau)\) has a local holomorphic inverse, so finite rank of the pullback would make all sufficiently large kernel minors of \(G\) vanish on a product of nonempty open sets. The identity theorem would make those minors vanish everywhere, contradicting the result just proved.

The finite kernel \(G_k\), in contrast, has separation rank at most twelve. It shows that finite rank by itself does not identify the finite rational unary-theta class: no finite-image or congruence representation condition has been imposed here.

## Thermal upper estimate

The function \(y|\eta(\tau)|^4\) is modular invariant, continuous, and decays at the cusp of a standard fundamental domain. Therefore it is globally bounded by some \(B\). From (3),

\[
|z'(x+iy)|\le\frac{B}{2Iy}.
\]

Integrating vertically from height one, and bounding the height-one values on a fixed strip of width six, gives

\[
|z(x+iy)|\le C\bigl(1+\log(1/y)\bigr),
\quad 0<y\le1,
\tag{18}
\]

uniformly on that strip. The Gaussian sum in (10) satisfies

\[
|G(z,v)|\le C\exp\bigl(C(|z|+|v|)^2+C\bigr).
\tag{19}
\]

Let \(H_0(Q,W)\) denote the power series after the fractional prefactor in (12). On \(|Q|=|W|=e^{-\pi t/6}\), corresponding to imaginary parts \(t/2\), the eta factors and (18)–(19) imply

\[
\sup |H_0(Q,W)|
\le C t^{-1/2}\exp\bigl(C\log^2(1/t)\bigr)
\qquad(0<t\le1),
\]

after increasing constants. Bidisk Cauchy estimates, evaluated at the smaller radius \(e^{-\pi t/3}\), now give

\[
P_{\mathrm{abs}}(t)
\le C t^{-5/2}\exp\bigl(C\log^2(1/t)\bigr)
\qquad(0<t\le1).
\tag{20}
\]

For \(t\ge1\), the exact gap and convergence at one give

\[
P_{\mathrm{abs}}(t)
\le P_{\mathrm{abs}}(1)e^{-2\pi(13/12)(t-1)}.
\tag{21}
\]

Since \(\log^2(1/t)=o(1/t)\), (20)–(21) prove (2) for every fixed \(a>0\). The coefficient \(D_a\) can depend on \(a\). A nonzero rescaling changes that coefficient while preserving infinite rank, scalar vanishing, and exact gap. For a finite sum of orbit kernels, (19) improves to an exponential linear in \(|z|+|v|\), and (20) improves to a polynomial in \(1/t\).

## Unbounded exact gap family

Fix an integer \(M\ge0\). For \(1\le\ell\le M+1\), put

\[
x_\ell=\ell^2,\qquad
b_\ell=\frac1{\prod_{j\ne\ell}(x_\ell-x_j)},\qquad
a_\ell=\frac{b_\ell}{x_\ell^3},\qquad
G^{(M)}=\sum_{\ell=1}^{M+1}a_\ell G_{\ell k}.
\]

The empty product for \(M=0\) is one. Lagrange interpolation gives

\[
\sum_{\ell=1}^{M+1}a_\ell\ell^{6+2r}
=\sum_{\ell=1}^{M+1}b_\ell x_\ell^r
=\begin{cases}0,&0\le r<M,\\1,&r=M.\end{cases}
\]

Since \(G_{\ell k}(z,v)=G_k(\ell z,\ell v)\), these identities cancel every homogeneous Taylor component of degrees \(6,8,\ldots,6+2M-2\). Lower degrees and all odd degrees already vanish. The degree \(6+2M\) component is nonzero: writing \(\beta=-\bar\alpha\), the coefficient of \(z^{M+6}v^M\) in the base kernel is

\[
-\frac{6i(\alpha\beta)^M(\alpha^6-\beta^6)}{(M+6)!\,M!}\ne0.
\]

The moment at \(r=M\) is one, so this coefficient survives in \(G^{(M)}\). The coordinate (5) has nonzero linear term and all its corrections have higher degree; the normalized eta product has constant term one. Pullback therefore gives exact gap

\[
E_{\mathrm{gap}}=\frac1{12}+\frac{6+2M}{6}
=\frac{13}{12}+\frac M3,
\]

attained in particular at spins \(\pm1\). Each member retains all the modularity, purity, atomicity, scalar, and thermal properties above. It has finite separation rank and polynomial thermal total variation. The coefficients \(a_\ell\) are rational, but the resulting spectral coefficients are not thereby integer. No arbitrary real exact-gap tunability is asserted.

## Explicit arithmetic limitation

For the one-orbit example, normalize \(d(13/12,1)=1\). Expanding one degree further in each variable yields

\[
\frac{[z^7v]G_k}{[z^6]G_k}=-\frac{|\alpha|^2}{7}
=-\frac{4\pi^2}{3}.
\]

No eta-product or higher term of (5) contributes at this degree. Thus the next spin-one spectral coefficient is

\[
d(17/12,1)=-\frac3{I^2}.
\tag{22}
\]

The elementary product bounds

\[
1-\frac{4e^{-2\pi t}}{1-e^{-2\pi t}}
\le\prod_{n\ge1}(1-e^{-2\pi nt})^4\le1
\quad(t\ge1)
\]

imply

\[
L<I<U,\qquad
U=\frac3\pi e^{-\pi/3},\qquad
L=U-\frac{12e^{-7\pi/3}}{7\pi(1-e^{-2\pi})}.
\tag{23}
\]

In particular \(0.3347<I<0.3352\), which places (22) strictly between \(-27\) and \(-26\). For the Gaussian sum (10), the normalized coefficient is instead

\[
d(17/12,1)=-\frac3{I^2}\,
\frac{\sum_{\ell\ge1}c_\ell\ell^8}
{\sum_{\ell\ge1}c_\ell\ell^6}.
\tag{24}
\]

The ratio lies between one and \(1.000193\), so (24) also lies strictly between \(-27\) and \(-26\). This rules out integer coefficients in this leading-coefficient normalization. It does not, by itself, rule out integrality after every possible global rescaling; that stronger arithmetic assertion is not used here.

## Source and verification

The only external modular input is the eta product and its modular transformation, as stated in [DLMF §27.14(iv)](https://dlmf.nist.gov/27.14.iv) and [DLMF §23.18](https://dlmf.nist.gov/23.18). A primary proof is [Kong and Teo, *An Elementary Proof of the Transformation Formula for the Dedekind Eta Function*](https://arxiv.org/abs/2302.03280). The affine coordinate, kernel, rank argument, support calculation, and thermal estimate are derived above.

The active finite-phase subagent independently checked the affine transformations, orbit symmetries, leading coefficient, absolute convergence, and the translation-polynomial proof of infinite rank. Exact symbolic calculations also checked (15), the ratio preceding (22), and the interpolation moments for \(0\le M\le4\); the proofs above cover every \(M\). The independent [full-note review](review.md) passes both the main construction and the exact-gap interpolation extension for every \(M\ge0\). No claim in this note supplies integer multiplicities or a member of the positive target class \(\mathcal U_c\).
