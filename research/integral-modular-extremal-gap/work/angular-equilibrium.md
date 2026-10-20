# Angular equilibrium and a two-harmonic dual

Date: 2026-10-20. Status: a new globally valid positive angular dual, combined with a quantitative concentration obstruction, strengthens the enlarged-class method floor to

\[
\boxed{\inf\mu\ge
0.11603952442390553587357316379850371447\ldots .}
\tag{1}
\]

Every positive-mass candidate has a strictly larger coefficient than the displayed critical value. The argument keeps the complete modular functions and applies to all shape parameters \(J\in\mathbb R,\ B>0\). It uses stationarity and the primary angular condition, without the old \(P\)-positivity, the vacuum condition, or a finite shape dictionary. The two-harmonic witness alone gives \(0.11603948725134750\ldots\); the [concentration estimate](angular-equilibrium-concentration.md) rules out its zero-mass equality limit and supplies the explicit improvement in (1).

This is a floor for the stated multiplier method. It is not a spectral lower bound. The established spectral upper coefficient remains \(0.11642055\), and \(\gamma_{\mathbb Z}\) remains undetermined.

## Inherited interface

Use the notation and class of [upper-global.md](upper-global.md). For \(v\in(1/2,1)\), set

\[
w=1-v,\quad s=v(1-v),\quad A=\frac{2+s}{1-s},\quad
u=\frac{256(1-s)^3}{s^2},
\]

\[
r=\exp[-\pi K(v)/K(w)],\quad t=r^2,\quad
\kappa(v)=\frac{4(2v-1)K(w)^2}{\pi^2},\quad
L(v)=\frac{r}{\pi(1+r)^2},
\]

\[
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},
\qquad
\mu(v)=\frac1{12}\left[1+\frac{K(w)^2}{K(v)^2}\right].
\tag{2}
\]

Here \(K\) uses the elliptic parameter convention. A nonzero finite positive measure \(\nu\), supported on a compact subset of the upper shape half-plane, has mass \(N\) and obeys

\[
\int f_v(a)\,d\nu(a)=b_v,\qquad
f_v(a)=Au\operatorname{Re}(a-u)^{-1}-1.
\tag{3}
\]

Its full primary angular condition implies, at this particular radius,

\[
\int[G_a(r,\cos(\phi/2))-48]\,d\nu(a)\le2,
\qquad -\pi\le\phi\le\pi.
\tag{4}
\]

Write

\[
D(q)=q\prod_{n\ge1}(1-q^n)^{24},\quad
j(q)=E_4(q)^3/D(q),\quad
W_a(q)=D(q)^2(j(q)-a)(j(q)-\bar a),
\]

\[
u_a(q)=\log|W_a(q)|,\qquad
K_0(\phi)=\frac1{1-\cos\phi}.
\]

The earlier boundary identity proves the global inequality

\[
I_a:=\left\langle K_0(\phi)
[u_a(te^{i\phi})-u_a(t)]\right\rangle
\ge\kappa f_v(a)+\kappa+2(h_t-E_2(t)),
\tag{5}
\]

where angle brackets mean the average on \([-\pi,\pi]\),

\[
E_2(t)=tD'(t)/D(t),\quad
h_t=1-\frac{2B_t'(1)}{1-b_t},
\]

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,\quad
B_t(z)=\sum_{n\ge1}c_nt^{n+1}\sum_{k=1}^{n}z^k,\quad
b_t=B_t(1).
\tag{6}
\]

All \(c_n\) are nonnegative. Equation (5) is exact: the Poisson contribution from zeros and the full modular correction are included. The previous proof supplies univalence of \(j\) on the relevant small disk and deals with both the bounded interior and unbounded exterior of its image curve. That proof is used as an analytic lemma; no previous certificate or cover is replayed.

## Positive weight

Replace \(K_0\) by

\[
\boxed{\mathcal K(\phi)=K_0(\phi)
+\frac{11}{16}\cos\phi+\frac3{16}\cos2\phi.}
\tag{7}
\]

For \(x=\cos\phi\),

\[
(1-x)\mathcal K(\phi)
=\frac{(1+x)(13+x-6x^2)}{16}\ge0
\qquad(-1\le x\le1).
\tag{8}
\]

Indeed the concave quadratic \(13+x-6x^2\) is at least \(6\) on that interval. The pole at zero has the same coefficient as \(K_0\), while the added part has zero angular mean. These two properties preserve the stationary pole without introducing a logarithmic divergence for shapes approaching the real base point tangentially.

The corresponding finite positive dual measure is

\[
d\lambda_2(\phi)=
\frac{r}{(1+r)^2}(1-\cos(\phi/2))
\mathcal K(\phi)\frac{d\phi}{2\pi}.
\tag{9}
\]

At zero the apparent singularity is removable. For \(n\ge1\),

\[
\left\langle(1-\cos(\phi/2))\cos n\phi\right\rangle
=\frac{2(-1)^n}{\pi(4n^2-1)}.
\]

Consequently its exact total mass is

\[
\boxed{\lambda_2([-\pi,\pi])
=L\left[1-\frac{2}{3}\frac{11}{16}
+\frac{2}{15}\frac3{16}\right]
=\frac{17}{30}L.}
\tag{10}
\]

Thus the angular cost has dropped from \(2L\) to \(17L/15\). The remaining issue is a global bound for the two added Fourier moments.

## Global Fourier bound

Define

\[
M_n(a)=\left\langle\cos n\phi\,
u_a(te^{i\phi})\right\rangle,\qquad
H(t)=\sum_{n\ge1}c_nt^{n+1}.
\]

We prove

\[
\boxed{
M_1(a)\ge-m_1(t),\quad
m_1(t)=1+24t+H(t),}
\tag{11}
\]

\[
\boxed{
M_2(a)\ge-m_2(t),\quad
m_2(t)=\frac12+36t^2+
[H(t)-196884t^2]+\frac{H(t)^2}{2}.}
\tag{12}
\]

Both inequalities hold for every \(J\in\mathbb R,\ B>0\).

Let \(\Gamma_t=j(\{|q|=t\})\). If \(a\) belongs to its bounded interior, \(W_a\) has no zeros in the disk. The first two coefficients of \(\log W_a\), or equivalently the Fourier integral of that analytic logarithm, give

\[
M_1(a)=t(720-J),
\]

\[
M_2(a)=t^2\operatorname{Re}
\left[196848-\frac{(a-744)^2}{2}\right].
\tag{13}
\]

For completeness, \(E_4^3-aD=1+(720-a)q+(179280+24a)q^2+O(q^3)\); taking its logarithm and adding the conjugate factor gives (13).

The boundary curve lies in \(\{\operatorname{Re}a\le j(t)\}\) and in the disk centered at \(744\) of radius \((1+H(t))/t\), by positivity of the \(j\)-coefficients. Its bounded interior lies in both convex sets. Thus

\[
t(720-J)\ge-1-24t-H(t),
\]

\[
M_2(a)\ge196848t^2-\frac{(1+H(t))^2}{2}
=-m_2(t).
\]

If \(a\) belongs to the exterior, write \(a=j(tz)\), \(|z|<1\). Its two interior zeros are \(tz,t\bar z\). For an interior zero \(\zeta\), the correction to the \(n\)-th cosine moment of the formal logarithm at zero is

\[
\frac1{2n}\operatorname{Re}
\left[\left(\frac t\zeta\right)^n-
\left(\frac\zeta t\right)^n\right].
\tag{14}
\]

This follows by expanding \(\log|te^{i\phi}-\zeta|\) on the circle; pairing the conjugate zeros gives ordinary integrable expressions. Substitution in (13), using \(a=1/(tz)+744+\sum c_n(tz)^n\), gives

\[
M_1(a)=-\operatorname{Re}z-24t
-\sum_{n\ge1}c_nt^{n+1}\operatorname{Re}z^n,
\tag{15}
\]

\[
\begin{aligned}
M_2(a)={}&-\frac12\operatorname{Re}z^2-36t^2\\
&-\operatorname{Re}\sum_{n\ge2}c_nt^{n+1}z^{n-1}
-\frac12\operatorname{Re}
\left(\sum_{n\ge1}c_nt^{n+1}z^n\right)^2.
\end{aligned}
\tag{16}
\]

The cancellation \(196884-196848=36\) includes the full discriminant contribution. Since \(|z|\le1\) and \(c_n\ge0\), (15) and (16) prove the same bounds. Shapes on \(\Gamma_t\), with \(B>0\), follow by continuity of the logarithmic Fourier integrals. This finishes the global pricing estimate without a shape grid.

## Uniform modular estimate

Use \(T=1/20000\), \(R=1/1000\), and \(\rho=T/R=1/20\). The previous analytic product majorant proves \(F(R)<3\), where \(F(q)=qj(q)\). Its first coefficients are

\[
F(q)=1+744q+196884q^2+
21493760q^3+864299970q^4+\cdots.
\tag{17}
\]

They follow by multiplying the Eisenstein series and the reciprocal discriminant product. Their positivity and \(F(R)<3\) give, for every later coefficient \(d_m\), \(d_mR^m<3\).

Let \(d_2,d_3,d_4\) have the exact values in (17), and define the following rational bounds:

\[
\overline H=
\sum_{m=2}^4d_mT^m+\frac{3\rho^5}{1-\rho},
\]

\[
\overline b=
\sum_{m=2}^4(m-1)d_mT^m+
3\left[\frac{\rho^2}{(1-\rho)^2}
-\sum_{m=2}^4(m-1)\rho^m\right],
\]

\[
\overline B=
\sum_{m=2}^4\frac{m(m-1)}2d_mT^m+
3\left[\frac{\rho^2}{(1-\rho)^3}
-\sum_{m=2}^4\frac{m(m-1)}2\rho^m\right].
\tag{18}
\]

For \(0<t\le T\), positivity gives \(H(t)\le\overline H\), \(b_t\le\overline b\), and

\[
\frac{B_t'(1)}{1-b_t}
\le\frac{\overline B}{T(1-\overline b)}\,t<11t.
\tag{19}
\]

The last inequality is an exact rational comparison. On the other hand,

\[
E_2(t)=1-24\sum_{n\ge1}\frac{nt^n}{1-t^n}
<1-24t.
\]

It follows that

\[
\boxed{h_t-E_2(t)>2t>0.}
\tag{20}
\]

This sign improvement is useful: the complete modular correction in (5) can be discarded favorably, rather than paid for by a coarse negative constant.

For the Fourier moments put

\[
\overline m_1=1+24T+\overline H,\qquad
\overline m_2=\frac12+36T^2+
(\overline H-196884T^2)+\frac{\overline H^2}{2}.
\tag{21}
\]

The term \(H(t)-196884t^2\) has nonnegative coefficients, so these uniformly bound (11) and (12). Conservative decimal summaries, used only for readability, are

\[
\overline H<0.000495889,\quad
\overline b<0.000501599,\quad
\frac{\overline B}{T(1-\overline b)}<10.214,
\]

\[
\overline m_1<1.001695889,\qquad
\overline m_2<0.500003892.
\tag{22}
\]

No Fourier truncation is treated as exact: every omitted term is included in (18).

## Pricing and range

Integrating (4) against the new measure and applying (5), (11), and (12) yields

\[
\boxed{
\kappa(v)b_v+C_2(v)N\le\frac{17}{15}L(v),}
\tag{23}
\]

where a valid global pricing constant is

\[
C_2(v)=\kappa(v)+2[h_t-E_2(t)]
-\frac{11}{16}m_1(t)-\frac3{16}m_2(t)
-48\frac{17}{30}L(v).
\tag{24}
\]

Equivalently, the nonnegative angular measure \(\lambda_2/\kappa(v)\) has cost \(17L/(15\kappa)\), and its pointwise pricing gap above \(f_v\) is at least \(C_2/\kappa\).

Take \(v_0=899/1000\). The new scalar certificate proves

\[
t(v_0)<T,\qquad
\kappa(v_0)>\frac{8413}{10000},\qquad
L(v_0)<\frac{2091}{10^6},\qquad b_{v_0}>0.
\tag{25}
\]

The inherited monotonicities are exact: \(t\) and \(L\) decrease, while \(\kappa\) and \(b_v\) increase. Therefore, for every \(v_0\le v<1\), equations (20)–(25) imply

\[
\begin{aligned}
C_2(v)
&>\frac{8413}{10000}
-\frac{11}{16}\overline m_1-\frac3{16}\overline m_2
-48\frac{17}{30}\frac{2091}{10^6}\\
&=\frac{5938716046345737330408076307090253}
{2957312000000000000000000000000000000}\\
&>\frac1{500}>0.
\end{aligned}
\tag{26}
\]

Let \(v_2\) be the unique root in \((v_0,1)\) of

\[
\boxed{\kappa(v_2)b_{v_2}=\frac{17}{15}L(v_2).}
\tag{27}
\]

Existence follows from its negative sign at \(v_0\) and positive limit \(1/24\) at \(1\). Uniqueness follows from the same monotonicities, using \(b_{v_0}>0\). Since \(N>0\), (23) and (26) exclude every \(v\ge v_2\), including equality, even when the angular condition is weak. Values \(v<v_0\) already satisfy \(v<v_2\).

Since \(\mu(v)\) decreases, every candidate obeys \(\mu(v)>\mu(v_2)\), and the infimum over the stated class and its feasible-candidate limits is at least \(\mu(v_2)\). No strong-duality assumption is used.

## Scalar certificate

The new standalone [driver](angular-equilibrium-scalar.py) and [record](angular-equilibrium-scalar.json) use 256-bit Arb arithmetic, 24 rigorous AGM steps, and exact rational arithmetic for (18)–(26). The frozen driver SHA-256 is `000328479815bd6b8ee1375fc4160085c4874db6253f4f7f08d51974d504836c`. They certify

\[
\begin{aligned}
0.8992081206029262515726757223718627886044
&<v_2\\
&<0.8992081206029262515726757223718627886045,
\end{aligned}
\]

\[
\begin{aligned}
0.11603948725134750100680110696483832370
&<\mu(v_2)\\
&<0.11603948725134750100680110696483832374.
\end{aligned}
\tag{28}
\]

The computation concerns only these new scalar and rational inequalities. The analytic proof supplies the global shape and parameter coverage. Reproduce it in a fresh output path with

```sh
uv run --with python-flint python \
    research/integral-modular-extremal-gap/work/angular-equilibrium-scalar.py \
    --output /tmp/angular-equilibrium-scalar.json
```

## Positive mass and strengthened endpoint

The companion [full modular concentration theorem](angular-equilibrium-concentration.md) proves

\[
N>\frac1{32000}\qquad(v\ge899/1000).
\tag{29}
\]

Its positive localized Poisson weight and logarithmic-potential estimate apply uniformly to all compact shape supports, with no common lower bound on \(B\) or upper bound on \(J,B\). For this range the only scalar inputs beyond the shared nome bound are

\[
\kappa(v)b_v>\frac{23}{10000},
\qquad \frac{r(v)}{(1+r(v))^2}<\frac{33}{5000}.
\]

Both follow by monotonicity from the new certified values at \(v_0\). The companion proof uses the fixed Poisson parameters \(h=1/8\), \(\rho=7/8\), \(\sigma=63/64\); all its remaining constants are exact rational comparisons, including an elementary bound for \(\log8\). These comparisons are also recorded in the same new scalar certificate.

Combining (23), (26), and (29) gives the stronger necessary inequality

\[
\boxed{\kappa(v)b_v+\frac1{16000000}
<\frac{17}{15}L(v).}
\tag{30}
\]

Let \(v_+\in(v_0,v_2)\) be the unique zero of the difference between the two sides of (30). The same monotonicity proof applies, and the base sign at \(v_0\) is negative. Thus every candidate has \(v<v_+\) and \(\mu(v)>\mu(v_+)\), giving (1) for the infimum.

The executed scalar record additionally certifies

\[
\begin{aligned}
0.8992078483264318460201531585947448808021
&<v_+\\
&<0.8992078483264318460201531585947448808022,
\end{aligned}
\]

\[
\begin{aligned}
0.11603952442390553587357316379850371446
&<\mu(v_+)\\
&<0.11603952442390553587357316379850371450.
\end{aligned}
\tag{31}
\]

In particular the simpler rational method floor is
\(\inf\mu>1450494/12500000=0.11603952\). The strict rational inequality follows because the certified critical value is strictly larger than that rational; the infimum statement at the critical value itself remains weak.

## Equilibrium implication

The previous single-kernel floor would require \(N\to0\) in any equality sequence. Equations (23) and (26) show the same phenomenon for this stronger two-harmonic floor. Stationarity simultaneously requires \(b_v\) to remain positive, so the shape mass would have to concentrate increasingly near the real point \(a=u\).

The companion concentration proof rules this out using positive localized Poisson weights and a full modular distortion estimate. Its general inequality supplies a uniform positive lower bound on \(N\) in any parameter range with a positive lower stationary reward and a uniform modular estimate. Thus a feasible sequence cannot approach \(v_2\). Equation (30) quantifies the resulting separation, yielding the strengthened endpoint \(v_+\). This conclusion is stronger than saying that no finite atomic measure attains equality; it still does not identify the optimal measure or prove that the strengthened floor is sharp.

The useful new geometry is that a finite-cost dual may have an infinite separated logarithmic source, provided its subtraction is retained. Adding zero-mean harmonics changes its angular cost while leaving the stationary pole fixed. The two-harmonic example gives a simple certified improvement; the remaining variational problem is to choose such positive weights and their global pricing constants more effectively, or construct feasible measures away from the resulting concentration obstruction.
