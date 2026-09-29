# Finite unions of analytic crossing curves

No finite set of horizontal crossing curves forces full modularity from analyticity, T periodicity, pure support, integer spin, and thermal convergence alone. The same remains true after prescribing any finite normal derivative order on each curve, or replacing the horizontal curves by finitely many of their modular images. The explicit counterexamples below are compactly supported signed ordinary measures.

These measures have continuous energy components and both signs. They are not positive discrete integer spectra, and they do not contain the prescribed vacuum. Thus the result identifies a limit of analytic and group propagation, rather than answering the physical uniqueness question in the [target problem](../../input/problem.md).

## Circle measure

For \(v>0\), use the circle kernel from [the single-curve construction](../angular-curve/curve-rigidity.md):

\[
B_v(x,y)=\cosh\!\left(2\pi\sqrt{y^2-y/v}\right)-\cos(2\pi x).
\tag{1}
\]

The square-root expression denotes its entire power series. This is the Fourier–Laplace transform of the finite real signed measure

\[
\nu_v=\sigma_v(dE)\delta_0(dJ)
-\frac12\delta_{(0,1)}-\frac12\delta_{(0,-1)},
\tag{2}
\]

where

\[
\begin{aligned}
d\sigma_v(E)
={}&\frac12e^{-\pi/v}\delta_{-1}
+\frac12e^{\pi/v}\delta_1\\
&-\mathbf1_{(-1,1)}(E)\,
\frac{\pi}{2v}e^{\pi E/v}
\frac{J_1((\pi/v)\sqrt{1-E^2})}{\sqrt{1-E^2}}\,dE.
\end{aligned}
\tag{3}
\]

The referenced construction derives this identity by an ordinary Bessel integral. The density has finite endpoint limits, so no derivative of a delta or other distributional inverse is involved.

The support of \(\nu_v\) satisfies

\[
-1\le E\le1,\qquad J\in\{0,\pm1\},
\qquad E\ge |J|-1.
\tag{4}
\]

Furthermore, \(B_v\) vanishes on the S image of the horizontal line \(y=v\), since that circle satisfies \(x^2+y^2=y/v\). Near the lower scalar endpoint \(E=-1\), the continuous density in (3) is strictly negative.

Convolution below adds both energy and spin. Fourier–Laplace transforms multiply under convolution of these compactly supported finite signed measures.

## Arbitrary finite height and derivative order

**Theorem.** Fix distinct heights \(v_1,\ldots,v_r>0\), positive integers \(m_1,\ldots,m_r\), and a desired gap \(b>0\). There exists a nonzero compactly supported finite real signed ordinary measure \(\mu\) with integer spin such that:

* Its support satisfies \(E\ge |J|+b\), and the atom at \((b,0)\) is nonzero.
* Its primary chiral transform is entire, and its thermal transform converges absolutely at every positive temperature.
* Its reduced transform \(F_\mu(x+iy)=\sqrt y\int e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J)\) is T periodic.
* For \(R_\mu=F_\mu-F_\mu\circ S\),

\[
\partial_y^qR_\mu(x+iv_i)=0
\quad
(x\in\mathbb R,\ 0\le q<m_i,\ 1\le i\le r).
\tag{5}
\]

* \(F_\mu\) is not S invariant on the upper half-plane.

**Construction.** Choose arbitrary \(d_i>0\), and put

\[
q_i=e^{-2\pi d_iv_i},\qquad
\lambda_i=\delta_{(d_i,0)}-q_i\delta_{(0,0)},
\qquad
N=\sum_{i=1}^r m_i,\qquad A=b+N.
\tag{6}
\]

Let \(T_A\) translate energy by \(A\), and define

\[
\mu=(T_A)_*
\left[
\mathop{*}_{i=1}^r
(\lambda_i*\nu_{v_i})^{*m_i}
\right].
\tag{7}
\]

Its transform is

\[
F_\mu(x+iy)
=\sqrt y\,e^{-2\pi Ay}
\prod_{i=1}^r
\left[
(e^{-2\pi d_iy}-q_i)B_{v_i}(x,y)
\right]^{m_i}.
\tag{8}
\]

Every term in the convolution support has total energy at least the sum of the absolute constituent spins minus \(N\), before the final shift. The triangle inequality therefore gives \(E\ge |J|+b\). In particular, the support is pure, and \(|J|\le N\). It is contained in the compact energy interval

\[
b\le E\le b+2N+\sum_i m_id_i.
\tag{9}
\]

The atom at the lower endpoint comes uniquely from the scalar endpoint \(-1\) of every circle measure and the zero-energy atom of every line factor. Its coefficient is

\[
\mu\{(b,0)\}
=(-1)^N2^{-N}
\exp\!\left(-\pi\sum_i\frac{m_i}{v_i}\right)
\prod_i q_i^{m_i}\ne0.
\tag{10}
\]

Compact support gives all stated convergence and analyticity properties. Integer spin gives T periodicity.

At \(y=v_i\), the line factor in (8) vanishes to order \(m_i\), so \(F_\mu\) has that normal vanishing order. The factor \(B_{v_i}\) vanishes on the S image of this line. Consequently \(B_{v_i}(S(x+iy))\) is locally divisible by \(y-v_i\), as follows directly from real analyticity and its vanishing for every \(x\) at \(y=v_i\). Its \(m_i\)-th power gives the same normal order for \(F_\mu\circ S\). This proves (5). Arbitrary tangential derivatives of those identities also vanish, so this covers any prescribed finite collection of mixed derivatives with normal order below \(m_i\).

The measure has a nonzero continuous component. To see this without relying on a possible cancellation in the scalar sector, inspect spin \(J=N-1\). Exactly one circle factor then contributes spin zero and every other factor contributes spin \(+1\). Near energy \(A-1\), before any positive \(d_i\)-shift can enter, the continuous density is a common nonzero signed prefactor times a sum of the scalar densities near \(-1\). These densities are all strictly negative there by (3), and their sum cannot cancel. This argument includes \(N=1\).

It also has both signs: a nonzero positive or negative measure supported at positive energy cannot have a vanishing thermal transform at \(y=v_i\), whereas (8) does. Therefore the counterexample does not satisfy either positivity or atomic integer multiplicity.

Finally, at \(x=0\) and \(y\downarrow0\),

\[
F_\mu(iy)
=C\,y^{N+1/2}+O(y^{N+3/2}),
\qquad
C=(-2\pi^2)^N
\prod_i\left(\frac{1-q_i}{v_i}\right)^{m_i}\ne0.
\tag{11}
\]

The positive gap instead gives

\[
|F_\mu(i/y)|
\le\|\mu\|_{\mathrm{TV}}\,
y^{-1/2}e^{-2\pi b/y}.
\tag{12}
\]

Equations (11) and (12) are incompatible with full S invariance. This completes the proof.

## Finite modular images

The same obstruction applies to a larger family of analytic curves. A nonhorizontal rational-cusp horocycle has equation

\[
C_{p/q,h}:\qquad
(x-p/q)^2+y^2=h y,
\qquad p\in\mathbb Z,\quad q\in\mathbb Z_{>0},\quad h>0.
\tag{13}
\]

One may take \(p/q\) in lowest terms. Define

\[
D_{q,h}(x,y)
=\cosh\!\left(2\pi q\sqrt{y^2-hy}\right)-\cos(2\pi qx)
=B_{1/(qh)}(qx,qy).
\tag{14}
\]

On the circle (13), the first term becomes \(\cos(2\pi q(x-p/q))=\cos(2\pi qx)\), so \(D_{q,h}\) vanishes. Its period is \(1/q\), hence it is T periodic. It is the transform of the measure obtained from \(\nu_{1/(qh)}\) by multiplying both energy and spin by \(q\); this measure has support \(E\ge|J|-q\), scalar lower endpoint \(-q\), and only spins \(0,\pm q\).

Every modular image of a horizontal line is either horizontal or of the form (13). More explicitly, for

\[
g=\begin{pmatrix}a&b'\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\qquad c\ne0,
\]

the image of \(y=v\) has center \(a/c\) on the real axis and satisfies (13) with \(h=1/(c^2v)\). Applying S preserves this family, allowing a horizontal line when the rational tangent point maps to infinity.

**Corollary.** For any finite collection of modular images of horizontal lines and any \(b>0\), there is a compactly supported finite signed ordinary measure with pure support, exact gap \(b\), integer spin, and all-temperature convergence whose reduced transform satisfies crossing on every selected curve but fails full S invariance.

To construct it, list the selected curves together with their S images. For each distinct horizontal member include a line factor \(e^{-2\pi d y}-e^{-2\pi d v}\), with \(d>0\). For each nonhorizontal member include the corresponding circle factor (14). Multiply these finitely many transforms and then multiply by \(e^{-2\pi Ay}\), where

\[
A=b+\sum_{\text{circle factors}}q.
\tag{15}
\]

The corresponding convolution is an ordinary signed measure. Its purity defects add to at most the sum in (15), and its least-energy scalar atom is nonzero. The resulting reduced transform vanishes on every selected curve and on its S image.

At least one circle factor occurs for a nonempty selected family: S maps a horizontal line to a nonhorizontal horocycle. Each circle factor has the nonzero expansion

\[
D_{q,h}(0,y)=-2\pi^2q^2h\,y+O(y^2).
\tag{16}
\]

The line factors have nonzero constant terms at \(y=0\). Thus the thermal transform again has a nonzero polynomial leading term, while its inverted-temperature value has the exponentially small bound (12). Full S invariance fails. Repeating factors gives any finite prescribed normal vanishing orders, with the energy shift enlarged by the repeated purity defects.

## Scope

The construction obeys the modular group relations automatically because it is an actual globally T-periodic function and \(R_\mu=F_\mu-F_\mu\circ S\). It therefore excludes a proof of full modularity based only on those relations, real or chiral analyticity, and finitely many of the stated analytic crossing curves.

It does not prove that every finite collection of arbitrary analytic curves fails to be a uniqueness set. In particular, a curve with infinitely many accumulating local branches, or a curve that is not analytic at an accumulation point, requires a different analysis. The finite-curve obstruction also leaves open rigidity that uses positivity and discrete integer multiplicity essentially.

Adding this homogeneous perturbation to a fully modular background preserves the background's crossing identities on the selected curves and its prescribed vacuum, but produces a signed continuous perturbation. That observation is not a construction in the physical target class.
