# Review of local approximation growth

## Energy cutoff

This independent argument proves that a fixed thermal cap and exponentially accurate local thermal crossing require an energy cutoff at least proportional to the logarithm of the reciprocal error. It uses positivity at a negative real argument of the analytic thermal residual. The evaluation there is analytic continuation, not a physical negative-temperature crossing requirement.

Fix \(a,b>0\), \(s>0\), and \(M>0\). Let \(\mu\) be a finite positive measure supported in \([b,L]\), and put

\[
P(u)=\int e^{-2\pi uE}\,d\mu(E),
\qquad
v_a(u)=e^{2\pi au}(1-e^{-2\pi u})^2,
\]

\[
f(u)=P(u)+v_a(u)-u^{-1}[P(1/u)+v_a(1/u)].
\tag{1}
\]

Assume the cap \(P(s)\le M\). A finite cutoff makes \(P\) entire, so \(f\) is single-valued and holomorphic on \(\mathbb C\setminus\{0\}\). On positive real \(u\), it is the ordinary thermal crossing residual divided by \(\sqrt u\).

Suppose for some \(\delta>0\),

\[
\sup_{e^{-\delta}\le u\le e^{\delta}}|f(u)|\le\varepsilon.
\tag{2}
\]

For a symmetric interval \([1-h,1+h]\), \(0<h<1\), one may take \(\delta=\log(1+h)\), since its multiplicative subinterval lies inside the original interval.

Choose any \(A>\delta\), and define

\[
R=e^A,
\qquad
W=e^{2\pi aR}(1+e^{2\pi R})^2,
\qquad
B_0=(1+R)(M+W),
\qquad
C_L=2\pi(s+R).
\tag{3}
\]

For \(R^{-1}\le|u|\le R\), both \(\operatorname{Re}u\) and \(\operatorname{Re}(1/u)\) are at least \(-R\). Positivity and the cap give

\[
|P(u)|\le\int e^{-2\pi sE}e^{2\pi(s-\operatorname{Re}u)E}\,d\mu(E)
\le M e^{C_LL},
\]

and the same bound holds for \(P(1/u)\). The vacuum terms satisfy \(|v_a(u)|,|v_a(1/u)|\le W\), while \(|u^{-1}|\le R\). Consequently

\[
|f(u)|\le B_0 e^{C_LL}=:B_L
\quad(R^{-1}\le|u|\le R).
\tag{4}
\]

The positive value at the antipodal point supplies the obstruction:

\[
f(-1)=2[P(-1)+v_a(-1)]\ge F_0>0,
\quad
F_0=2e^{-2\pi a}(1-e^{2\pi})^2.
\tag{5}
\]

If the candidate contains a unit atom at its exact gap \(b\), the stronger fixed lower bound

\[
F_0=2[e^{2\pi b}+e^{-2\pi a}(1-e^{2\pi})^2]
\tag{6}
\]

is valid. Integer multiplicities are not otherwise needed for this argument.

## Explicit continuation constant

Consider \(g(w)=f(e^w)\) on the half-strip

\[
D_A=\{w:\ |\operatorname{Re}w|<A,\quad\operatorname{Im}w>0\}.
\]

It is holomorphic and bounded by \(B_L\). The boundary segment \([-\delta,\delta]\) carries the stronger bound \(\varepsilon\). The map

\[
\zeta=\sin\frac{\pi w}{2A}
\]

maps \(D_A\) conformally to the upper half-plane. The point \(w=i\pi\), where \(g(i\pi)=f(-1)\), maps to \(iY\), and the distinguished boundary interval maps to \([-q,q]\), where

\[
Y=\sinh\frac{\pi^2}{2A},
\qquad
q=\sin\frac{\pi\delta}{2A}.
\]

Its harmonic measure at \(iY\) is therefore

\[
\theta=\frac2\pi\arctan\frac{q}{Y}
=\frac2\pi\arctan\left(
\frac{\sin(\pi\delta/(2A))}{\sinh(\pi^2/(2A))}
\right)>0.
\tag{7}
\]

Applying the two-constants inequality to the subharmonic function \(\log|g|\) yields

\[
F_0\le|f(-1)|\le\varepsilon^{\theta}B_L^{1-\theta}.
\tag{8}
\]

The boundedness of \(g\) suffices on this unbounded half-strip; equivalently, apply the Poisson inequality to the bounded holomorphic function on the upper half-plane. Zeros are handled by the usual subharmonic limiting argument. If \(\varepsilon=0\), the identity theorem already contradicts (5).

Combining (3), (4), and (8) gives the fully explicit estimate

\[
L\ge
\frac{
\theta\log(1/\varepsilon)+\log F_0-(1-\theta)\log B_0
}{(1-\theta)\,2\pi(s+e^A)}.
\tag{9}
\]

Thus, with the thermal cap, vacuum, and local interval fixed,

\[
L\ge c\log(1/\varepsilon)-C
\tag{10}
\]

for explicit \(c>0\) and finite \(C\). A negative right side in (9) is harmless. No asymptotic approximation or unknown harmonic-measure constant enters this statement.

## Scope

The hypothesis is a uniform thermal crossing bound on an interval containing \(u=1\). It follows from a uniform full-crossing certificate on a patch containing that interval, after accounting for the factor \(\sqrt u\) and any fixed normalization of the residual. Finitely many fitted thermal sample points by themselves do not meet this hypothesis.

The bound is necessary, not a construction of candidates. The constants are intentionally elementary and are not optimized. Finite integer spectra obey this result, but their integrality enters only through the optional strengthened lower bound (6). The estimate supplies no upper bound on how quickly energy cutoffs may need to grow in a successful full-crossing construction.

## Cap-free strengthening

The cap-based derivation above passes review, but its thermal-cap hypothesis can be removed. This stronger version uses the positive total mass in the negative-real lower bound as well as in the annulus upper bound.

Let \(N=\mu([0,L])<\infty\). On the same annulus, direct estimation gives

\[
|P(u)|,\ |P(1/u)|\le Ne^{2\pi RL},
\qquad
|f(u)|\le C_A(1+N)e^{2\pi RL},
\]

where \(C_A=(1+R)(1+W)\) and \(R,W\) are as in (3). At the negative real point,

\[
f(-1)\ge2[N+v_a(-1)]\ge c_a(1+N),
\qquad
c_a=2\min(1,v_a(-1))>0.
\]

The same harmonic measure \(\theta\) then yields

\[
c_a(1+N)
\le\varepsilon^\theta
\left[C_A(1+N)e^{2\pi RL}\right]^{1-\theta},
\]

or

\[
L\ge
\frac{
\theta\log(1/\varepsilon)+\theta\log(1+N)+\log c_a
-(1-\theta)\log C_A
}{(1-\theta)2\pi R}.
\tag{10a}
\]

Dropping the nonnegative term \(\theta\log(1+N)\) proves \(L\ge c\log(1/\varepsilon)-C\) without any cap. Positive support in \([0,L]\) and the fixed vacuum are sufficient. The constants remain explicit, and no bound on the number or spacing of distinct energy levels is needed.

## Multiplicity check

The complementary lower bound on total multiplicity also passes independent review. Here let \(N=\mu([b,\infty))<\infty\), and assume

\[
\sup_{1-h\le u\le1+h}|f(u)|\le\varepsilon,
\qquad 0<h\le\tfrac14.
\tag{11}
\]

This part needs positivity and finite total mass, but neither a thermal cap nor a finite energy cutoff. On \(\operatorname{Re}u\ge1/2\), the normalized holomorphic residual

\[
H(u)=e^{-2\pi au}f(u)
\]

obeys the explicit bound

\[
|H(u)|\le B_N:=(1+e^{-\pi})^2+3Ne^{-\pi a}+8e^{3\pi a}.
\tag{12}
\]

Indeed, \(P(u)\) and \(P(1/u)\) have modulus at most \(N\), \(|u^{-1}|\le2\), and \(\operatorname{Re}(1/u)\le2\). The first normalized vacuum term is \((1-e^{-2\pi u})^2\); the reciprocal vacuum term is bounded by \(8e^{3\pi a}\).

For

\[
T=\max\left(2,\frac{\log[8(N+4e^{2\pi a})]}{2\pi a}\right),
\tag{13}
\]

positivity on the positive real axis gives

\[
H(T)\ge(1-e^{-2\pi T})^2
-\frac{e^{-2\pi aT}}T[N+4e^{2\pi a}]
>\frac12.
\tag{14}
\]

The term \(e^{-2\pi aT}P(T)\) was discarded with the favorable sign. The deliberately loose reciprocal-vacuum estimate is valid because \(T\ge2\).

The Joukowski map

\[
u=1+\frac h2(w+w^{-1})
\]

maps \(|w|=1\) to the data interval. The ellipse at \(|w|=2\) lies in \(\operatorname{Re}u\ge1/2\), since its left endpoint is \(1-5h/4\ge11/16\). The three-circle inequality applied to the composite function on \(1\le|w|\le2\) gives

\[
|H(u)|\le\sqrt{\varepsilon B_N}
\quad\text{for }|u-1|\le d,\qquad d=\frac h{2\sqrt2}.
\tag{15}
\]

The inner Bernstein ellipse with parameter \(\sqrt2\) contains this disk, and \(|H|\le|f|\) on the original positive data interval.

Write

\[
\alpha=\sqrt{\tfrac14-d^2},
\qquad
k=\frac{1/2+\alpha}{d}.
\]

In the half-plane \(\operatorname{Re}u>1/2\) with the disk \(|u-1|\le d\) removed, the harmonic measure of the disk boundary at real \(T\ge2\) is

\[
\omega(T)=
\frac{\log[(T-1/2+\alpha)/(T-1/2-\alpha)]}{\log k}
\ge\frac{2\alpha}{(T-1/2)\log k}.
\tag{16}
\]

For verification, translate \(z=u-1/2\). The map \((z-\alpha)/(z+\alpha)\) takes the half-plane boundary to the unit circle and the removed circle to radius \(1/k\), so the logarithm of its modulus gives the stated harmonic measure.

Apply the two-constants inequality with disk bound (15) and outer bound (12). Equations (14) and (16) yield

\[
\log\frac1\varepsilon
\le\frac{(T-1/2)\log k}{\alpha}\log(2B_N).
\tag{17}
\]

Since \(T=O_a(1+\log(1+N))\) and \(\log(2B_N)=O_a(1+\log(1+N))\), this proves

\[
\log(1+N)\ge c_{a,h}\sqrt{\log(1/\varepsilon)}-C_{a,h}
\tag{18}
\]

for fixed positive constants after restricting to \(0<\varepsilon<1\). This checks the proposed stretched-exponential necessary multiplicity growth. It does not show that the rate is achievable under full crossing or the gap requirement.

## Review verdict

The quantitative mechanisms in [the main note](rate.md) pass independent review. Its larger admissible \(B_N=4+8e^{4\pi a}+3N\) and smaller witness temperature using \(N+e^{\pi a}\) are valid: for real \(T\ge2\), \(v_a(1/T)\le e^{\pi a}\). The cap-free cutoff bound there specializes (10a) using \(N\ge1\) and \(P(-1)\ge Ne^{2\pi b}\), which yields the sharper lower bound \(2Ne^{2\pi b}\) at the negative point.

The bulk-floor inequality also has the correct sign. If \(R(it)=r_{\rm pin}(t)+\sqrt tP_\nu(t)-t^{-1/2}P_\nu(1/t)\) and \(|R(it)|\le\eta<r_{\rm pin}(t)\), then \(P_\nu(1/t)\ge\sqrt t[r_{\rm pin}(t)-\eta]\). Combining this with the cap above \(s\) forces some remaining bulk to stay below a fixed energy.

The conditional upper orders follow directly from truncating an exact spectrum. They do not establish existence. In fact, the total-count upper estimate needed for this conclusion can be derived without a Tauberian theorem: thermal crossing and positivity give

\[
P(u)\le u^{-1}[e^{2\pi a/u}+P(1)]
\qquad(0<u\le1).
\]

Hence \(N_\mu(L)\le e^{2\pi uL}P(u)\), and choosing \(u=\sqrt{a/L}\) for \(L\ge a\) yields

\[
\log N_\mu(L)\le4\pi\sqrt{aL}+O_{a,\mu}(\log L).
\]

Together with the exponential omitted-tail bound on any fixed compact patch, this proves the sufficient orders \(L=O(\log(1/\varepsilon))\) and \(\log N=O(\sqrt{\log(1/\varepsilon)})\), conditional on an exact spectrum. The review of the main note's numeric bulk-floor example is delegated to its separate certificate; this file establishes the analytic inequalities.
