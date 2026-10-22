# Elliptic angular phase obstruction

This note gives an explicit mixed-jet direction whose response is exponentially small on an entire turning band restricted to a fixed closed cone. Unlike [elliptic-row-projection-obstruction.md](elliptic-row-projection-obstruction.md), the result permits all donor spin rows to cooperate and protects the old equations only globally. It therefore bounds the actual joint Schur matrix, not a rowwise surrogate.

At fixed charge, the actual number of states in a turning band is at most \(e^{O_a(\sqrt N)}\). The direction below has response \(e^{-cN+O(\sqrt N)}\) on every fixed cone \(|J|\le\vartheta E\), \(\vartheta<1\). Consequently a protected frame costing only \(e^{O_a(\sqrt N)}\) cannot be obtained from such a reserve. This does not rule out a moving reserve approaching the light-cone edge. The estimate identifies the approach scale that escapes this particular obstruction.

## Product coordinate

Use

\[
b=\pi\sqrt3,\qquad x=b(E+J),\qquad y=b(E-J),
\qquad L_m=L_m^{-1/2}.
\]

The exact polynomials \(P_{mn}\) are those in [elliptic-laguerre-constraint.md](elliptic-laguerre-constraint.md). The product basis

\[
U_{mn}(E,J)=L_m(x)L_n(y)
\]

is related to them by

\[
U_{mn}=\sum_{\ell=0}^{\min(m,n)}c_\ell
P_{m-\ell,n-\ell},
\qquad
c_\ell=\frac1{4^\ell}\binom{2\ell}{\ell}\le1.
\tag{1}
\]

This follows by multiplying the generating function for \(P\) by \((1-wz)^{-1/2}\). The transformation preserves \(m-n\). Thus every product with \(m-n\not\equiv0\pmod3\) is an actual finite combination of forbidden elliptic jets, involving only lower degrees in the same sector.

For a phase \(\phi\), define

\[
H_N^\phi(E,J)=
\sum_{m=0}^N e^{im\phi}L_m(x)L_{N-m}(y).
\tag{2}
\]

Its generating function is

\[
\sum_{N\ge0}H_N^\phi z^N
=\frac{1}{\sqrt{(1-e^{i\phi}z)(1-z)}}
\exp\left[-\frac{xe^{i\phi}z}{1-e^{i\phi}z}
-\frac{yz}{1-z}\right].
\tag{3}
\]

Project onto the forbidden sector and choose \(\phi=\pi/3\):

\[
A_N(E,J)=
\sum_{m=0}^N
e^{i\pi m/3}\mathbf1_{\{2m-N\not\equiv0\ (3)\}}
L_m(x)L_{N-m}(y).
\tag{4}
\]

The projection is exact:

\[
A_N=
\frac23H_N^{\pi/3}
-\frac13e^{-2\pi iN/3}H_N^{-\pi/3}
-\frac13e^{-4\pi iN/3}H_N^\pi.
\tag{5}
\]

In particular, none of the three retained phases is zero. This is the source of the angular cancellation. The coefficients in (4) have unit modulus on the allowed top-degree indices; no exponentially large rescaling is hidden in the construction.

## Closed-cone estimate

Fix \(0<\delta\le1/2\) and suppose

\[
|J|\le(1-2\delta)E.
\tag{6}
\]

Equivalently, \(x,y\ge\delta(x+y)\). Put

\[
q=\frac{\sqrt3}{2},\qquad
B_\delta=
\frac{4\delta(1-q)}{(\cosh1+q)(\cosh1+1)},
\qquad
t_\delta=\sqrt{6B_\delta},
\tag{7}
\]

\[
c_\delta=\frac{\sqrt6}{2}B_\delta^{3/2},\qquad
\mathcal H_\delta(t)=
(1-2\delta)\tanh(t/2)
+\frac{2\delta\sinh t}{\cosh t+q}.
\tag{8}
\]

One has \(0<t_\delta<1\). For all \(N\ge1\), \(W\ge0\), and allowed points with

\[
\left|E-\frac{2N}{b}\right|\le W,
\]

the following explicit bound holds:

\[
\boxed{
|e^{-bE}A_N(E,J)|
\le
\frac{4}{3(1-e^{-t_\delta})}
\exp\left[-c_\delta N
+bW\mathcal H_\delta(t_\delta)\right].
}
\tag{9}
\]

The same bound for the \(p\)-th energy derivative has the additional factor

\[
\left[b\coth(t_\delta/2)\right]^p,
\qquad p=0,1,2,\ldots.
\tag{10}
\]

In particular, (9) controls the physical energy-Jacobian columns when \(p=1\).

To prove (9), use \(|z|=r=e^{-t}\) in (3). The real part of each thermally weighted exponent is expressed through a Poisson kernel:

\[
\operatorname{Re}\frac{1+re^{i\psi}}{1-re^{i\psi}}
=\frac{1-r^2}{1+r^2-2r\cos\psi}.
\]

For each of the phases in (5), \(|\cos(\phi/2)|\le q\). If \(D_1,D_2\) denote the two denominators, then

\[
D_i\le(1+r)^2,
\qquad
\frac1{D_1}+\frac1{D_2}
\ge\frac{2}{1+r^2+2rq}.
\]

Using (6) to allocate \(\delta(x+y)\) to each denominator gives

\[
\frac{x}{D_1}+\frac{y}{D_2}
\ge(x+y)\left[
\frac{1-2\delta}{(1+r)^2}
+\frac{2\delta}{1+r^2+2rq}
\right].
\]

Cauchy's coefficient bound consequently yields

\[
|e^{-bE}H_N^\phi(E,J)|
\le(1-e^{-t})^{-1}
\exp\left[Nt-bE\mathcal H_\delta(t)\right].
\tag{11}
\]

At \(E=2N/b\), its exponent divided by \(N\) is

\[
\begin{aligned}
f_\delta(t)
&=t-2\mathcal H_\delta(t)\\
&=t-2\tanh(t/2)
-\frac{4\delta(1-q)\sinh t}
{(\cosh t+q)(\cosh t+1)}.
\end{aligned}
\]

For \(0<t\le1\),

\[
f_\delta(t)\le\frac{t^3}{12}-B_\delta t.
\]

The choice \(t=t_\delta\) gives \(f_\delta(t_\delta)\le-c_\delta\). The energy-window error is at most \(bW\mathcal H_\delta(t_\delta)\), and the three coefficients in (5) have total absolute value \(4/3\), proving (9).

An energy derivative of the weighted generating function multiplies it by

\[
-\frac b2\left[
\frac{1+e^{i\phi}z}{1-e^{i\phi}z}
+\frac{1+z}{1-z}\right].
\]

Its modulus is at most \(b(1+r)/(1-r)=b\coth(t/2)\). Repeating this argument gives (10).

## Actual joint Schur matrix

Let the old coordinates be all forbidden jets through total degree \(L<N\), and let the new coordinates be all forbidden jets of degrees \(L+1,\ldots,N\). Use the actual physical response

\[
v_{mn}^{(p)}(E,J)
=(-1)^J\partial_E^p[e^{-bE}P_{mn}(E,J)].
\tag{12}
\]

Take any finite collection of actual donor atoms in the band and cone of (6), with nonnegative column weights \(\omega_i\). No assumption about their spacing or density is made. Define the conditional quadratic form by

\[
\mathcal S[c]=
\inf_d\sum_i\omega_i
\left|
\sum_{\mathrm{new}}c_{mn}v_{mn}^{(p)}(E_i,J_i)
+\sum_{\mathrm{old}}d_{mn}v_{mn}^{(p)}(E_i,J_i)
\right|^2.
\tag{13}
\]

This is the globally projected new-block Gram matrix. It remains well-defined if the old Gram matrix is singular; when that matrix is invertible it is the usual Schur complement. All donor rows participate in the same projection.

By (1), the forbidden combination (4) expands as

\[
A_N=
\sum_{\ell=0}^{\lfloor N/2\rfloor}
c_\ell e^{i\pi\ell/3}
\sum_{m=0}^{N-2\ell}
e^{i\pi m/3}
\mathbf1_{\{2m-(N-2\ell)\not\equiv0\ (3)\}}
P_{m,N-2\ell-m}.
\tag{14}
\]

Separate (14) into old and new degrees. The top-degree new coefficient vector has at least \(2N/3\) nonzero entries of modulus one. Thus the squared norm of the full new vector is at least \(2N/3\). Choosing the old coefficients in (13) to be precisely the old part of (14) and applying (9)–(10) proves

\[
\boxed{
\lambda_{\min}(\mathcal S)
\le
\frac{3\mathcal M}{2N}
\left[
\frac{4[b\coth(t_\delta/2)]^p}
{3(1-e^{-t_\delta})}
\right]^2
\exp\left[-2c_\delta N
+2bW\mathcal H_\delta(t_\delta)\right],
}
\tag{15}
\]

where \(\mathcal M=\sum_i\omega_i\). The inequality holds for every split \(L<N\), including \(L=N-\lfloor\sqrt N\rfloor\). Complex coefficients in (14) are harmless: one of the real or imaginary coefficient vectors has Rayleigh quotient no larger than their combined quotient, so (15) also bounds the real response matrix.

The fixed factor \(e^{-ba}\) may be restored if all jets are normalized by \(e^{-b\Delta}\); it multiplies the Gram matrix by \(e^{-2ba}\) and does not change the degree-dependent conclusion.

## Comparison with actual thermal mass

Suppose the donor atoms come from an actual admissible spectrum at fixed \(a\), with a positive shifted gap. Let \(R_+=2N/b+W\). The universal thermal cap, with

\[
s=2\pi\sqrt{a/R_+},
\]

gives the actual multiplicity bound

\[
\sum_{E_i\le R_+}d_i
\le\operatorname{poly}_a(N)
\exp\left(4\pi\sqrt{aR_+}\right)
\tag{16}
\]

for sufficiently large \(N\). This follows by multiplying the cap for \(\sum d_i e^{-sE_i}\) by \(e^{sR_+}\). It is uniform over a common positive-gap class at that fixed charge.

For the natural unit-state Gram weights, \(\mathcal M\) is at most (16). If a distinct-level coordinate moves its whole multiplicity and produces squared multiplicity weights, \(\mathcal M\le(\sum d_i)^2\); its logarithm is still \(O_a(\sqrt N)\). Arbitrarily rescaled column norms are not covered by this comparison; their actual mass must remain explicit in (15).

For fixed \(\delta>0\), \(W=O_a(\sqrt N)\), and any fixed derivative order \(p\), equations (15)–(16) imply

\[
\boxed{
\lambda_{\min}(\mathcal S)
\le\exp[-2c_\delta N+O_a(\sqrt N)].
}
\tag{17}
\]

Hence the actual Cardy-scale mass cannot yield a lower frame of size \(e^{-O_a(\sqrt N)}\) for the complete protected new block while the reserve remains in a fixed closed cone. This obstruction already includes global cancellation among all its spin rows.

## Moving-edge consequence

The rate in (7)–(8) is explicitly

\[
c_\delta=C_*\delta^{3/2},\qquad
C_*=
\frac{\sqrt6}{2}
\left[\frac{4(1-q)}{(\cosh1+q)(\cosh1+1)}\right]^{3/2}>0.
\tag{18}
\]

Also \(t_\delta=O(\sqrt\delta)\), \(\mathcal H_\delta(t_\delta)=O(\sqrt\delta)\), and the prefactor in (15) grows only as a power of \(\delta^{-1}\) at fixed \(p\). Thus, for \(W=O(\sqrt N)\), the obstruction exceeds a Cardy-scale exponent \(O(\sqrt{aN})\) whenever

\[
\delta_N\gg\left(\frac aN\right)^{1/3}
\tag{19}
\]

at fixed \(a\), or along regimes where the displayed error terms remain subordinate. To avoid this specific obstruction, a turning-band reserve must therefore reach a distance from the light cone of order at most

\[
E-|J|=O\!\left(a^{1/3}N^{2/3}\right),
\qquad E\asymp N.
\tag{20}
\]

Equation (20) is a necessary scale suggested by this explicit upper bound, not a sufficient frame theorem. It leaves room for an expanding near-edge region: its distance from the edge still tends to infinity at fixed charge. A tilted occupied-row theorem may therefore supply atoms there. The remaining task is a lower bound for the globally protected matrix using such moving near-edge reserves, or a stronger obstruction that includes them.
