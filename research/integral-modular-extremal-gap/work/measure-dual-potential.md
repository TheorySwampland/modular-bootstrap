# Angular dual potential

Date: 2026-10-20. Status: structural deductions for continuous shape pricing; no new numerical optimization or spectral bound is claimed. The measure theorem and its finite angular dual obstruction are in [upper-measure.md](upper-measure.md). The deductions below explain how a continuous angular dual can avoid that obstruction, and what it must still satisfy.

## Exact decomposition

Identify the shape rectangle with the complex set \(K=\{a=J+iB:J_-\le J\le J_+,\ B_-\le B\le B_+\}\), where \(B_->0\). For an angular point \(y=(r,\theta)\), put

\[
t=r^2,\qquad q=t e^{2i\theta},\qquad x=\cos\theta,
\qquad c_y=\frac{(1+r)^2}{r(1-x)},
\qquad w_y=j(q),\qquad u_y=j(t)\in\mathbb R.
\]

Initially take \(r>0\), \(x<1\). Since \(j=E_4^3/D\),

\[
W_a(q)=D(q)^2(w_y-a)(w_y-\bar a),
\qquad
W_a(t)=D(t)^2|u_y-a|^2.
\]

Therefore the exact angular kernel is

\[
G_a(y)=c_y\left[
2\log\frac{|D(q)|}{D(t)}
+\log|a-w_y|+\log|a-\bar w_y|-2\log|a-u_y|
\right].
\tag{1}
\]

Let \(\lambda\) be a finite nonnegative angular dual measure supported on a compact set with \(r\ge r_0>0\) and \(x\le1-\epsilon\). Define plane measures

\[
\sigma=(w_\cdot)_*(c_\cdot\lambda)+(\bar w_\cdot)_*(c_\cdot\lambda),
\qquad
\tau=(u_\cdot)_*(2c_\cdot\lambda),
\]

and write \(U_\eta(a)=\int\log|a-w|\,d\eta(w)\). Then

\[
\int[G_a(y)-48]\,d\lambda(y)
=C_\lambda+U_\sigma(a)-U_\tau(a),
\tag{2}
\]

where

\[
C_\lambda=\int\left[2c_y\log\frac{|D(q)|}{D(t)}-48\right]d\lambda(y).
\]

The measure \(\tau\) lies on the real axis, so its potential is harmonic throughout the open upper half-plane. The lower half-plane part of \(\sigma\) is also harmonic there. At a nonreal image \(w_y\), exactly one of \(w_y,\bar w_y\) is in the upper half-plane: the interior source has weight \(c_y\,d\lambda(y)\), not twice that weight. Equivalently its position is \(\widehat w_y=\operatorname{Re}w_y+i|\operatorname{Im}w_y|\).

Using \(\Delta\log|a-w|=2\pi\delta_w\), with the Laplacian in \((J,B)\), equation (2) gives

\[
\Delta_a\int[G_a(y)-48]d\lambda(y)
=2\pi\sigma\big|_{\{B>0\}}\ge0.
\tag{3}
\]

The sign is positive. An upper pricing inequality has gap “angular cost plus other cost minus reward,” so its gap is subharmonic, not superharmonic.

## Harmonic remainder

All bounded real kernels used in the fixed-vacuum measure problem are harmonic in shape. In particular, if \(j_v=j(v)\) and \(A_v=(2+s_v)j_v/(1-s_v)\), then

\[
f_v(a)=A_v\operatorname{Re}\frac1{a-j_v}-1.
\tag{4}
\]

For \(0<s\le1/4\), the real polynomial satisfies

\[
H_a(s)=\frac{s^4}{65536}|j(s)-a|^2,
\qquad
\partial_s\log H_a(s)=\frac4s-2j'(s)\operatorname{Re}\frac1{a-j(s)}.
\tag{5}
\]

Here \(j(s)=256(1-s)^3/s^2\). The real phase kernel is \(2\log|a-j(z)|-2\log[z(1-z)]\). Thus the stationarity, mixed-real, mass, and real-vacuum phase contributions, with either sign, belong to the harmonic remainder. Their endpoint extensions remain harmonic by uniform convergence on compact subsets of the upper half-plane; the shape-independent cusp terms cancel as in the measure theorem. Finite dual measures in the real variable can be integrated when the stated boundedness is uniform.

Consequently every pricing gap of this type has the form

\[
Q(a)=H(a)+U_\sigma(a),\qquad H\text{ harmonic near }K,
\qquad \Delta Q=2\pi\sigma\text{ in }K^\circ.
\tag{6}
\]

Charges outside \(K\) may of course be absorbed into the local harmonic part.

## Continuous potential

A sufficient condition for \(U_\sigma\) to be finite and continuous near \(K\) is a uniform local mass bound

\[
\sigma(B(a,h))\le C h^\beta
\quad(a\text{ near }K,\ 0<h<h_0),\qquad\beta>0.
\tag{7}
\]

Indeed the logarithmic contribution within distance \(h\) is controlled by

\[
\int_0^h\frac{\sigma(B(a,t))}{t}\,dt\le\frac C\beta h^\beta.
\]

Splitting the difference of two potentials into distances below twice their separation and dyadic exterior annuli proves continuity. For \(0<\beta<1\) this gives a local modulus \(O(h^\beta)\); for \(\beta=1\), \(O(h\log(1/h))\) suffices. Distant charges contribute a Lipschitz term.

In particular, take finitely many compact regular \(C^1\) curves in the \(q\)-plane, with bounded angular density along them and with \(r\ge r_0>0\), \(x\le1-\epsilon\). A holomorphic map with finite-order critical points sends their weighted arclength measures to measures satisfying (7), with some positive exponent. Near a critical point of order \(m\), the elementary local factorization \(j(q)-j(q_0)=(q-q_0)^m g(q)\), \(g(q_0)\ne0\), gives exponent \(1/m\). A finite cover of the compact curves makes the bound uniform.

For the modular \(j\), the exponent near this positive-width shape rectangle can be taken to be \(1\). The identities

\[
qj'(q)=-\frac{E_4(q)^2E_6(q)}{D(q)},\qquad
E_4(q)^3-E_6(q)^2=1728D(q)
\]

show that every critical value is \(0\) or \(1728\), both real. The first identity follows immediately by differentiating \(E_4^3/D\) with \(qE_4'=(E_2E_4-E_6)/3\) and \(qD'=E_2D\). Thus any part of a compact curve whose image approaches \(K\) has \(|j'|\) bounded below; its pushforward has bounded local arclength density, even when finitely many local branches overlap. The folding \(w\mapsto\widehat w\) is smooth on those branches because \(B_->0\).

Nonatomicity alone does not suffice. The finite measure on \((0,e^{-1})\) with density

\[
\frac{dt}{t[\log(1/t)]^2}
\]

has logarithmic potential \(-\infty\) at zero. Bounded density on a regular curve, or a direct condition such as (7), is a substantive hypothesis.

If an angular curve reaches \(r=0\), the separate terms in (2) need not be integrable because \(c_y\) diverges. This does not create a local source near a fixed \(K\): \(j(q)\to\infty\), while the complete kernel has the uniform expansion \(G_a(y)=O(r)\). Cut off a sufficiently small cusp neighborhood, integrate its complete harmonic kernel into \(H\), and apply (2) to the remaining compact segment. Treating divergent separated potentials as finite measures would be incorrect. The continuous curvature kernel at \(x=1\) is likewise harmonic in shape; the present curve construction avoids that endpoint.

## Boundary reduction

Assume the regularity above and let

\[
S=K\cap\operatorname{supp}\sigma.
\]

Then \(Q\) is continuous on \(K\) and harmonic on \(K^\circ\setminus S\). Therefore

\[
Q\ge0\text{ on }K
\quad\Longleftrightarrow\quad
Q\ge0\text{ on }\partial K\cup S.
\tag{8}
\]

To prove the nontrivial direction, a negative minimum outside the displayed set lies in a component of \(K^\circ\setminus S\). The harmonic minimum principle forces constancy on that component, and continuity carries the same minimum to its boundary, which is contained in \(\partial K\cup S\). This is a contradiction. For finitely many smooth angular curves, (8) reduces the two-dimensional shape check to the outer rectangle and finitely many pushed-forward curves. A two-dimensional angular source can have two-dimensional support, in which case this reduction gives no dimension saving.

The outer boundary alone is insufficient. For normalized arclength \(\omega_\epsilon\) on the circle \(|w-a_0|=\epsilon\), direct expansion of the logarithm gives

\[
U_{\omega_\epsilon}(a)=\log\max\{\epsilon,|a-a_0|\}.
\tag{9}
\]

On a larger disk of radius \(R\), the gap \(U_{\omega_\epsilon}-\log R\) vanishes on the outer boundary and is negative inside. This is a continuous curve source counterexample, not an atomic singularity. It illustrates the limitation of potential structure alone; it does not assert that its chosen harmonic term is achievable by the present dual coefficients.

## Green obstacle

Let \(\Omega=K^\circ\), and normalize its Dirichlet Green function by

\[
-\Delta_a g_\Omega(a,w)=2\pi\delta_w,
\qquad g_\Omega(\cdot,w)=0\text{ on }\partial\Omega,
\qquad g_\Omega\ge0.
\]

Let \(h_\partial\) be the harmonic extension of \(Q|_{\partial K}\). Distributional Laplacians and boundary values give the exact representation

\[
Q(a)=h_\partial(a)-\int_\Omega g_\Omega(a,w)\,d\sigma(w).
\tag{10}
\]

The difference of the two sides is harmonic with zero continuous boundary values, hence is zero. Thus global dual feasibility is equivalently the obstacle inequality

\[
\int_\Omega g_\Omega(a,w)\,d\sigma(w)\le h_\partial(a)
\qquad(a\in\Omega).
\tag{11}
\]

Positive angular source consumes the available harmonic boundary allowance. In particular, if \(Q\ge0\) and \(Q=0\) on the whole outer boundary, then \(\sigma(\Omega)=0\) and \(Q\equiv0\). A nontrivial positive interior source cannot coexist with zero outer boundary gap.

There is a local quantitative form that requires no rectangle Green function. If \(\overline{B(a_0,R)}\subset K^\circ\), Poisson–Jensen gives

\[
\frac1{2\pi}\int_0^{2\pi}Q(a_0+Re^{it})\,dt-Q(a_0)
=\int_{|w-a_0|<R}\log\frac R{|w-a_0|}\,d\sigma(w).
\tag{12}
\]

It follows either from (10) for the disk, whose central Green function is \(\log(R/|w-a_0|)\), or by integrating the circular mean identity for \(\Delta Q\). If \(Q\ge0\) and \(Q\le M\) on that circle, then every \(0<\epsilon<R\) obeys

\[
\boxed{\sigma(B(a_0,\epsilon))\le\frac{M}{\log(R/\epsilon)}.}
\tag{13}
\]

This strengthens the finite point dual obstruction: smoothing a fixed positive source into arbitrarily short arcs cannot give a uniformly bounded feasible pricing gap. Either its weighted source mass tends to zero at least at the logarithmic scale, or the surrounding pricing gap must grow. Finite logarithmic potentials remove the literal \(-\infty\) obstruction but do not remove this concentration cost.

## Contact restriction

Suppose a valid dual and a primal shape measure \(\nu\) attain equality, so the usual nonnegative-gap identity gives

\[
\int_K Q\,d\nu=0.
\]

Then \(\operatorname{supp}\nu\subset\{Q=0\}\). If a contact point lies in a component \(U\) of \(K^\circ\setminus S\), harmonicity and \(Q\ge0\) force

\[
Q\equiv0\quad\text{on }U.
\tag{14}
\]

Thus, unless the certificate has a whole zero-gap component, interior primal support must meet the pushed-forward angular source curves. This is a useful geometric target for continuous dual construction: generic isolated interior optimal atoms cannot have arbitrary unrelated dual curves.

The zero-component exception is real. Equation (9), now normalized as \(U_{\omega_\epsilon}-\log\epsilon\), is nonnegative and vanishes throughout the enclosed disk. One must not strengthen (14) to an unconditional claim that every optimal primal atom lies on a source curve.

For an attained finite atomic primal measure, complementary slackness actually forces this exception at every interior atom. If \(\nu\) has an atom of positive mass at \(a_*\), then every angular point whose matching shape is \(a_*\) has primal angular cost \(-\infty\). Upper semicontinuity supplies a neighborhood with a uniform strict slack. Angular complementary slackness forces \(\lambda\) to vanish on this neighborhood. Compactness of its support and continuity of the folded \(j\)-map then give \(a_*\notin\operatorname{supp}\sigma\). Since \(Q(a_*)=0\), equation (14) forces a whole zero-gap component containing \(a_*\). Thus an attained atomic optimum with an attained continuous dual requires flat pricing regions, not merely isolated interior contact. If the outer boundary gap is strictly positive, each such region must be separated from the outer boundary by the angular source support. This is a conditional necessity, not an existence or dual-attainment claim.

For a smooth source arc with Hölder density \(\rho\) and no intersecting source branch, the normal derivative jump is

\[
\partial_n^+Q-\partial_n^-Q=2\pi\rho.
\tag{15}
\]

This follows locally by differentiating \(\int\rho(t)\log\sqrt{t^2+y^2}\,dt\); the singular part tends to \(\pm\pi\rho\) on the two sides. At a zero-gap point, nonnegativity requires \(\partial_n^+Q\ge0\) and \(\partial_n^-Q\le0\), hence the average normal derivative has magnitude at most \(\pi\rho\). Equation (15) supplies a further local condition when designing smooth contact curves; no derivative regularity is needed for (8), (11), or (14).

## Circle ansatz

The following is a concrete finite-parameter family of continuous angular dual measures. Choose \(a_0\) and \(R\) with \(0<R<\operatorname{Im}a_0\), and an analytic inverse branch \(q=\chi(w)\) of \(j\) on a neighborhood of the closed disk \(|w-a_0|\le R\). Require its image to lie in an allowed angular domain, bounded away from \(r=0\) and \(x=1\). A sufficiently small disk around any available nonreal regular image has such a branch. Put

\[
w_\phi=a_0+Re^{i\phi},\qquad q_\phi=\chi(w_\phi),\qquad
r_\phi=\sqrt{|q_\phi|},\qquad
2\theta_\phi=\arg q_\phi,
\]

\[
c_\phi=\frac{(1+r_\phi)^2}{r_\phi(1-\cos\theta_\phi)},\qquad
u_\phi=j(|q_\phi|),\qquad
d\lambda=\frac{m}{2\pi c_\phi}\,d\phi,
\qquad m\ge0.
\tag{16}
\]

A continuous branch of the argument is chosen on the small image disk; replacing the curve by its conjugate gives the same angular kernel if the preferred angular chart requires a positive angle. The upper source is exactly \(m\) times normalized arclength on the circle \(|w-a_0|=R\), and its reflected source lies wholly below the real axis. Denote uniform angular averages by \(\langle\cdot\rangle\) and set \(L=\langle1/c_\phi\rangle\). Equation (1) then yields the explicit pricing column

\[
\begin{aligned}
A_{a_0,R}(a):={}&\frac1m\int[G_a(y)-48]d\lambda(y)\\
={}&\log\max\{R,|a-a_0|\}+\log|a-\bar a_0|
-2\left\langle\log|a-u_\phi|\right\rangle\\
&+2\log|D(\chi(a_0))|
-2\left\langle\log D(|q_\phi|)\right\rangle-48L.
\end{aligned}
\tag{17}
\]

At \(m=0\), the right side defines the column independently of the coefficient. The reflected-circle potential is \(\log|a-\bar a_0|\) because every upper-half-plane shape lies outside that circle. The mean-value property gives \(\langle\log|D(q_\phi)|\rangle=\log|D(\chi(a_0))|\), since \(D\circ\chi\) is holomorphic and nonzero on the disk. All remaining averages are smooth one-dimensional integrals; only the first term has a source in the upper half-plane.

Integrating the relaxed primal angular inequalities \(\int[G_a(y)-48]d\nu(a)\le2\) against (16) gives the exact budget

\[
m\int A_{a_0,R}(a)\,d\nu(a)\le2mL.
\tag{18}
\]

For a common strict margin \(\delta\), the right side is \((2-\delta)mL\). Thus a finite list of admissible circles yields a linear dual ansatz in their nonnegative coefficients \(m\), with known costs and analytic singular parts. It may be combined with real and stationary pricing columns. Its global shape verification reduces to \(\partial K\) and the finitely many circle arcs inside \(K\); the smooth remainder still needs a controlled one-dimensional quadrature or analytic bound. Equation (17) supplies a constructible ansatz, not a claim that some chosen coefficients already form a valid dual certificate.

## Strength-box limitation

The preceding reduction uses the exact angular kernel \(h_a(y)=G_a(y)-48\). At a fixed relative strength tolerance, the robust kernel is \(h+\epsilon|h|\). Even where \(h\) is harmonic, this expression has an additional distributional Laplacian on its zero level. For a smooth regular zero level, its additional density is \(2\epsilon|\nabla h|\) with respect to arclength. The identity follows from \(\Delta|h|=2\delta(h)|\nabla h|^2\) away from the original logarithmic source. For \(0\le\epsilon<1\), the robust kernel remains subharmonic because it is the maximum of the two subharmonic functions \((1-\epsilon)h\) and \((1+\epsilon)h\), but its source is no longer confined to the pushed-forward \(j\)-curve. Integrating over angular curves can fill a two-dimensional source region. Therefore (8) with only the original pushed-forward curves is justified for the \(\epsilon=0\) relaxation; it must not be transferred unchanged to a fixed robust tolerance.

## Practical consequence

A continuous dual can be organized as a finite collection of smooth angular curves with nonnegative density, plus the harmonic real and stationary terms. Its proof obligations are then explicit: control the pushed-forward density, certify the gap on the outer shape boundary and source curves, and account for the positive source through the Green obstacle. A grid dual cannot be repaired by an arbitrarily narrow smoothing at fixed mass. Conversely, the source curves and any enclosed zero-gap region give a concrete target for locating candidate optimal shape support.

These statements concern the positive-shape measure proof class only. They do not prove existence or strong duality for the full infinite constraint problem, and they do not identify the sharp modular spectral constant.
