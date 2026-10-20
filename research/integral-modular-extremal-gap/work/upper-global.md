# Global angular dual without real positivity

Date: 2026-10-20. Status: a continuous primary-angular dual proves a new method floor for the enlarged positive-shape class. The proof retains the full modular functions, applies globally in the shape variables, and uses neither the old \(P\)-positivity condition nor a finite shape grid. Its scalar endpoint is certified separately below. It does not establish a spectral lower bound or determine \(\gamma_{\mathbb Z}\).

Let \(v_*\) be the unique solution in \((0.9,1)\) of

\[
\kappa(v_*)b_{v_*}=2L(v_*),
\qquad
\kappa(v)=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\qquad
L(v)=\frac{r(v)}{\pi(1+r(v))^2},
\tag{1}
\]

where

\[
r(v)=\exp\!\left[-\pi\frac{K(v)}{K(1-v)}\right],
\qquad
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{2}
\]

Here \(K(m)\) uses the elliptic parameter \(m\), rather than the modulus. The new necessary condition is

\[
\boxed{v<v_*,\qquad
\mu(v)>\mu_*:=\frac1{12}
\left[1+\frac{K(1-v_*)^2}{K(v_*)^2}\right]
=0.11503853318673867387868\ldots .}
\tag{3}
\]

It applies to every nonzero finite positive shape measure supported on a compact subset of \(\{J+iB:J\in\mathbb R,\ B>0\}\), provided stationarity and the weak primary angular bound below hold. In particular, it applies to the entire enlarged class used in [upper-relaxed.md](upper-relaxed.md), to the union of its compact shape domains, and to limits of such feasible candidates. Strictness in (3) holds for each candidate with positive mass; the resulting infimum bound is weak, \(\inf\mu\ge\mu_*\). The established spectral upper bound remains \(0.11642055\).

## Assumption

Put \(s=v(1-v)\), \(A=(2+s)/(1-s)\), and \(u=256(1-s)^3/s^2\). For \(a=J+iB\), define

\[
R_a=\operatorname{Re}\frac1{a-u},
\qquad f_v(a)=AuR_a-1.
\]

The positive measure \(\nu\) has mass \(N>0\) and obeys

\[
\int f_v(a)\,d\nu(a)=b_v.
\tag{4}
\]

Only one radius of the full primary angular bound is needed: \(r=r(v)\). With \(t=r^2\), \(-\pi\le\phi\le\pi\), and \(x=\cos(\phi/2)\), suppose

\[
\int [G_a(r,x)-48]\,d\nu(a)\le2.
\tag{5}
\]

The full certificate in the current class includes this radius and all these angles. No vacuum angular condition, mass cap, whole-real positivity, or negative-vacuum envelope is needed for the present necessity result.

Use the normalized discriminant and Eisenstein series

\[
D(q)=q\prod_{n\ge1}(1-q^n)^{24},\qquad
E_4(q)=1+240\sum_{n\ge1}\sigma_3(n)q^n,\qquad
j(q)=E_4(q)^3/D(q).
\]

In this note \(q=e^{2\pi i\tau}\), the square of the elliptic nome. The identities \(j(t)=u\) and \(t=r^2\) follow from the [elliptic nome convention](https://dlmf.nist.gov/23.15.E1) and the [modular \(\lambda\) formula](https://dlmf.nist.gov/23.19.E2), with the latter's normalized invariant multiplied by \(1728\). The product and Fourier conventions agree with [DLMF §23.17](https://dlmf.nist.gov/23.17).

Set

\[
W_a(q)=D(q)^2(j(q)-a)(j(q)-\bar a),\qquad
u_a(q)=\log|W_a(q)|.
\]

The apparent pole at \(q=0\) cancels, \(W_a(0)=1\), and \(W_a(t)>0\). The exact angular kernel is

\[
G_a(r,\cos(\phi/2))
=\frac{(1+r)^2}{r(1-\cos(\phi/2))}
[u_a(te^{i\phi})-u_a(t)].
\tag{6}
\]

This is the kernel already used in [measure-dual.md](measure-dual.md), including its \(D\) factor.

## Continuous multiplier

Choose the positive angular measure

\[
d\lambda(\phi)=\frac{r}{(1+r)^2}
\frac{1-\cos(\phi/2)}{1-\cos\phi}\,
\frac{d\phi}{2\pi}
=\frac{r}{4(1+r)^2\cos^2(\phi/4)}
\frac{d\phi}{2\pi}.
\tag{7}
\]

Its density is bounded, including at \(\phi=0\), and its total mass is exactly

\[
\lambda([-\pi,\pi])=\frac{r}{\pi(1+r)^2}=L.
\tag{8}
\]

Multiplication by (6) yields the renormalized angular integral

\[
I_a=\int G_a\,d\lambda
=\frac1{2\pi}\int_{-\pi}^{\pi}
\frac{u_a(te^{i\phi})-u_a(t)}{1-\cos\phi}\,d\phi.
\tag{9}
\]

The numerator vanishes quadratically at zero because \(W_a\) has real coefficients and \(W_a(t)>0\). Logarithmic singularities at other angular zeros are integrable. Thus (9) is an ordinary finite improper integral for every \(B>0\). Uniform local bounds on a compact shape set justify integration against \(\nu\), so (5) gives

\[
\int I_a\,d\nu(a)\le(2+48N)L.
\tag{10}
\]

Although \(\lambda\) has finite mass, the separated positive source \(c_\phi\,d\lambda=d\phi/[2\pi(1-\cos\phi)]\) has infinite mass near zero. The subtraction in (9) is therefore essential. The earlier finite-logarithmic-source pole obstruction in [upper-measure-continuum.md](upper-measure-continuum.md) does not apply to this renormalized integral. No divergent source term is integrated separately.

## Boundary identity

For the analytic \(W_a\), the exact identity is

\[
I_a=-t\frac{d}{dt}\log W_a(t)
+\sum_{\substack{W_a(\zeta)=0\\|\zeta|<t}}
\frac{t^2-|\zeta|^2}{|t-\zeta|^2}.
\tag{11}
\]

Zeros are counted with multiplicity. A direct proof avoids any approximation: remove the finitely many zeros from \(W_a\), expand the remaining zero-free logarithm in Fourier modes, and use

\[
\frac1{2\pi}\int_{-\pi}^{\pi}
\frac{\cos(n\phi)-1}{1-\cos\phi}\,d\phi=-n.
\]

For a single interior factor \(\log|q-\zeta|\), the symmetric principal value is \(\operatorname{Re}[\zeta/(t-\zeta)]\). Its difference from the negative radial derivative is exactly the displayed Poisson kernel. Pairing conjugate zeros cancels the odd sine terms and makes this an ordinary improper integral; the zero-free real part is also even. Boundary zeros other than \(t\) follow by the integrable logarithmic limit and contribute zero Poisson kernel. There is no zero at \(t\), since \(B>0\).

Write

\[
E_2(t)=tD'(t)/D(t)
=1-24\sum_{n\ge1}\frac{nt^n}{1-t^n}\le1,
\qquad c_0=-2tj'(t).
\]

Then

\[
t\frac{d}{dt}\log W_a(t)=2E_2(t)+c_0R_a.
\tag{12}
\]

The remainder of the proof gives a global lower bound for (11), including the zero contribution.

## Modular control

The full series

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n
\]

has \(c_n\ge0\), because \(qj(q)=E_4(q)^3\prod(1-q^n)^{-24}\) has nonnegative coefficients. Define, for \(|z|\le1\),

\[
B_t(z)=\sum_{n\ge1}c_nt^{n+1}
z(1+z+\cdots+z^{n-1}),\qquad
b_t=B_t(1).
\]

Then

\[
j(tz)-j(t)=\frac{1-z}{tz}[1-B_t(z)],
\qquad c_0=\frac{2(1-b_t)}t.
\tag{13}
\]

For any two distinct nonzero \(q_1,q_2\) in \(|q|\le t\),

\[
j(q_1)-j(q_2)=\frac{q_2-q_1}{q_1q_2}
\left[1-q_1q_2
\sum_{n\ge1}c_n\sum_{k=0}^{n-1}q_1^kq_2^{n-1-k}\right].
\tag{14}
\]

The term subtracted from \(1\) in brackets has modulus at most \(b_t\). Hence \(b_t<1\) implies that \(j\) is meromorphically univalent on this disk. Its boundary is a Jordan curve, its punctured disk maps to the unbounded exterior, and each point outside that curve has exactly one preimage. This establishes the needed univalence directly from the full Fourier series.

The function with its pole removed,

\[
\mathcal H_t(z)=\frac{1+z}{1-z}
+\frac{2tj'(t)}{j(tz)-j(t)},
\]

is holomorphic on the closed disk, with removable values at \(0\) and \(1\). Equation (13) gives the exact formula

\[
\mathcal H_t(z)=1+
\frac{2z[b_t-B_t(z)]}{(1-z)[1-B_t(z)]}.
\tag{15}
\]

The quotient \([b_t-B_t(z)]/(1-z)\) has nonnegative coefficients and is bounded in modulus by \(B_t'(1)\). Consequently

\[
\operatorname{Re}\mathcal H_t(z)\ge
h_t:=1-\frac{2B_t'(1)}{1-b_t}.
\tag{16}
\]

All estimates below are uniform for \(0<t\le1/20000\). Put \(R=1/1000\) and \(F(q)=qj(q)\). Since \(\sigma_3(n)\le n^4\),

\[
E_4(R)\le
1+240\frac{R(1+11R+11R^2+R^3)}{(1-R)^5}<\frac54.
\]

Also,

\[
\prod_{n\ge1}(1-R^n)^{-24}
\le\exp\!\left[\frac{24R}{(1-R)^2}\right]
<e^{1/40}<\frac{40}{39}.
\]

Thus \(F(R)<3\). If \(F(q)=\sum d_mq^m\), coefficient positivity gives \(d_mR^m<3\). With \(\rho=t/R\le1/20\),

\[
b_t\le3\sum_{m\ge2}(m-1)\rho^m
\le\frac3{361},\qquad
B_t'(1)\le3\sum_{m\ge2}\frac{m(m-1)}2\rho^m
\le\frac{60}{6859}.
\]

In particular,

\[
\boxed{b_t<1,\qquad h_t\ge\frac{3341}{3401}>0.}
\tag{17}
\]

The complete infinite modular correction has been controlled here. No cusp truncation is used.

## Global pricing

Let \(\Gamma_t=j(\{|q|=t\})\). Suppose first that \(a\) lies in the unbounded exterior of \(\Gamma_t\), and write \(a=j(tz)\), \(|z|<1\). The two zeros of \(W_a\) in the disk are \(tz\) and its conjugate. Taking real parts in the definition of \(\mathcal H_t\) gives

\[
\frac{1-|z|^2}{|1-z|^2}
=c_0R_a+\operatorname{Re}\mathcal H_t(z).
\]

Equations (11) and (12) imply

\[
I_a=c_0R_a+2[\operatorname{Re}\mathcal H_t(z)-E_2(t)]
\ge c_0R_a+2[h_t-E_2(t)].
\tag{18}
\]

If \(a\) lies in the bounded interior of \(\Gamma_t\), \(W_a\) has no zeros in the disk, so \(I_a=-2E_2-c_0R_a\). To bound \(R_a\), evaluate the same identity on \(|z|=1\), \(z\ne1\). It gives \(c_0R_a=-\operatorname{Re}\mathcal H_t(z)\le-h_t\). Equivalently, \(\Gamma_t\) lies in the closed disk

\[
\left|a-u+\frac{c_0}{2h_t}\right|
\le\frac{c_0}{2h_t},
\tag{19}
\]

which includes the omitted boundary point \(a=u\) by continuity. Its bounded Jordan interior lies in the same disk. Therefore \(c_0R_a\le-h_t\) throughout that interior, and

\[
-2E_2-c_0R_a\ge c_0R_a+2(h_t-E_2).
\]

Boundary points with \(B>0\) follow by continuity. We have proved the single global inequality

\[
\boxed{I_a\ge c_0R_a+2(h_t-E_2(t))
=\kappa(v)f_v(a)+\kappa(v)+2(h_t-E_2(t))}
\tag{20}
\]

for every \(J\in\mathbb R\), \(B>0\), whenever \(t\le1/20000\).

For the last equality, differentiation of the elliptic nome gives

\[
t\frac{dw}{dt}=\frac{2w(1-w)K(w)^2}{\pi^2},\qquad w=1-v.
\]

This follows from the complete-integral derivative and [Legendre's relation](https://dlmf.nist.gov/19.7.E1). Combining it with \(d\log j/dw=-A(1-2w)/[w(1-w)]\) gives \(c_0/(Au)=4(1-2w)K(w)^2/\pi^2=\kappa(v)\) exactly.

Integrating (20), and using (4) and (10), gives the explicit dual certificate

\[
\boxed{\kappa(v)b_v+
\left[\kappa(v)+2(h_t-E_2(t))-48L(v)\right]N
\le2L(v).}
\tag{21}
\]

Equivalently, the angular dual measure is \(\lambda/\kappa(v)\), its cost is \(2L/\kappa(v)\), and its pointwise pricing gap above \(f_v\) is at least \([\kappa+2(h_t-E_2)-48L]/\kappa\). No strong-duality or dual-attainment assertion is needed.

## Global range

The scalar certificate verifies \(r(0.9)^2<1/20000\). Since \(r(v)\) decreases, all preceding estimates hold for \(0.9\le v<1\). In this range \(K(1-v)\ge\pi/2\), so \(\kappa(v)\ge2v-1\ge4/5\). Also \(r<1/140\) and \(\pi>3\), so \(48L<4/35\). By (17) and \(E_2\le1\), the coefficient of \(N\) in (21) has the uniform rational lower bound

\[
\kappa+2(h_t-E_2)-48L
>\frac45-\frac{120}{3401}-\frac4{35}
>\frac{13}{20}>0.
\tag{22}
\]

Because \(N>0\), even the weak angular condition implies

\[
\kappa(v)b_v<2L(v).
\tag{23}
\]

The function \(b_v\) is strictly increasing and is positive at \(0.9\). The function \(L(v)\) is strictly decreasing. Finally, the integral representation of \(K\) gives \(K'(w)/K(w)\le1/[2(1-w)]\); hence \((1-2w)K(w)^2\) is strictly decreasing for \(0<w<1/2\), and \(\kappa(v)\) is strictly increasing. It follows that \(\kappa b_v-2L\) is strictly increasing on \([0.9,1)\). It is negative at \(0.9\) and tends to \(1/24\) as \(v\uparrow1\). Therefore (1) has exactly one root, and every \(v\ge v_*\), including equality, is infeasible. Values \(v<0.9\) already satisfy \(v<v_*\).

The reflected \(\mu(v)\) is strictly decreasing, so this proves (3) throughout the original range \(1/2<v<1\). Candidate limits can approach equality; no attainment or strictly separated infimum is claimed.

## Scalar certificate

The standalone [Arb driver](upper-global-scalar.py) and [record](upper-global-scalar.json) certify the rational endpoint signs, the nome bound at \(v=0.9\), and the enclosure of the reflected coefficient. They use 256-bit arithmetic and 24 rigorous AGM steps, with no input from an old angular cover or shape search. The frozen driver SHA-256 is `75fc54294a4815a64975c98118f80f37e3bc1e641c66df750ed61b7da3620c8d`.

The scalar bounds are

\[
\begin{aligned}
0.9064542698934443329312335009705685379353
&<v_*\\
&<0.9064542698934443329312335009705685379354,
\end{aligned}
\]

\[
\begin{aligned}
0.11503853318673867387868310979254677435
&<\mu_*\\
&<0.11503853318673867387868310979254677438.
\end{aligned}
\tag{24}
\]

The analytic estimates (14)–(22) supply the global shape and parameter control; the script only certifies the finite scalar evaluations required by that proof. Reproduce it in a fresh output path with

```sh
uv run --with python-flint python \
    research/integral-modular-extremal-gap/work/upper-global-scalar.py \
    --output /tmp/upper-global-scalar.json
```

## Consequence

The enlarged shape-measure class has an explicit remaining interval between this necessary floor \(0.11503853318\ldots\) and the achieved sufficient coefficient \(0.11642054266\ldots\). This interval concerns the method and does not bracket the physical spectral constant. Removing \(P\)-positivity alone does not remove the primary-angular barrier.

The new witness is structurally different from adding more finite angular dual columns: it puts finite dual cost up to the angular normalization point and keeps the divergent positive and negative logarithmic pieces together. More flexible renormalized boundary weights may strengthen the floor. The separate [continuum-family analysis](upper-global-continuum.md) proves that every locally real-pole potential at \(v\ge0.894\) has primary curvature cost \(>56/25>2\), excluding the useful smooth circle and Cauchy-line limits. A vertical arcsine distribution can lower that local cost, but its formally best thin-segment limit has nearby angular cost diverging as the inverse support scale. Nondegenerate arcsine remains open. These family-specific conclusions complement the global necessity result.
