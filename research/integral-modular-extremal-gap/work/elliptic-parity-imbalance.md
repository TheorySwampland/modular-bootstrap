# Elliptic parity imbalance

This note proves a necessary Fourier balance for an admissible large-central-charge sequence. It does not improve the primary-gap upper bound. The thermal pressure used below is classical; the result records an exact elliptic identity together with its quantitative consequence for the two spin parities.

## Theorem

Let $a=(c-1)/12\to\infty$, let $Z\in\mathcal U_c$, and suppose that a fixed $\kappa>0$ satisfies

$$
E_\alpha:=\Delta_\alpha-a\ge\kappa a
$$

for every nonvacuum primary in the sequence. Set

$$
b=\pi\sqrt3,\qquad b'=\frac{4\pi}{\sqrt3},\qquad
\delta=b'-b=\frac{\pi}{\sqrt3},\qquad q=\frac1{2b},
$$

$$
v=1+e^{-b},\qquad
C=\frac2{\sqrt3}(1-e^{-b'})^2,\qquad
\eta=\delta\min\{1,\kappa/2\}.
$$

For $\sigma\in\{\mathrm{even},\mathrm{odd}\}$, define

$$
B_\sigma=\sum_{J_\alpha\in\sigma}d_\alpha e^{-b\Delta_\alpha},
\qquad
A_\sigma=\sum_{J_\alpha\in\sigma}d_\alpha(E_\alpha-q)e^{-b\Delta_\alpha}.
$$

The weights defining $A_\sigma$ are positive for sufficiently large $a$. Then:

1. The exact signed identity is

   $$
   A_{\mathrm{even}}-A_{\mathrm{odd}}
   =(a+q)v^2-2e^{-b}v.
   \tag{1}
   $$

2. The unsigned thermal sums satisfy

   $$
   B_{\mathrm{even}}+B_{\mathrm{odd}}
   =Ce^{a\delta}\left[1+O\!\left(e^{-a\delta\min\{1,\kappa\}}\right)\right],
   \tag{2}
   $$

   $$
   A_{\mathrm{even}}+A_{\mathrm{odd}}
   =Ce^{a\delta}\left[
   \frac{4a}{3}+q+\frac{8}{3(e^{b'}-1)}+O(ae^{-\eta a})
   \right].
   \tag{3}
   $$

   In particular, the relative weighted parity imbalance is

   $$
   \frac{A_{\mathrm{even}}-A_{\mathrm{odd}}}
   {A_{\mathrm{even}}+A_{\mathrm{odd}}}
   =\frac{3v^2}{4C}\,e^{-a\delta}\bigl[1+O(a^{-1})\bigr].
   \tag{4}
   $$

3. The ordinary thermal parity fractions obey

   $$
   \frac{B_{\mathrm{even}}}{B_{\mathrm{even}}+B_{\mathrm{odd}}}
   =\frac12+O(a^{-1/2}),\qquad
   \frac{B_{\mathrm{odd}}}{B_{\mathrm{even}}+B_{\mathrm{odd}}}
   =\frac12+O(a^{-1/2}).
   \tag{5}
   $$

No parity symmetry is assumed. In addition, there is an exact signed spin identity

$$
\sum_\alpha(-1)^{J_\alpha}J_\alpha d_\alpha e^{-b\Delta_\alpha}=0.
\tag{6}
$$

## Proof

### Elliptic identity

The scalar function

$$
\widehat Z(\tau,\bar\tau)
=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2Z(\tau,\bar\tau)
$$

is modular invariant. The point $\tau_*=1/2+i\sqrt3/2$ is fixed by $ST^{-1}$, whose derivative there is a nontrivial rotation of order three. Consequently both real first derivatives of $\widehat Z$ vanish at $\tau_*$; this argument also applies when $Z$ is complex because parity symmetry is absent.

Along $\tau=1/2+i\beta/(2\pi)$, its character expansion, up to a constant independent of $\beta$, is

$$
\widehat Z
=\sqrt\beta\left[
e^{a\beta}(1+e^{-\beta})^2
+\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-\beta E_\alpha}
\right].
$$

Differentiating at $\beta=b$ and dividing by $e^{ab}\sqrt b$ gives (1). Differentiation in $\operatorname{Re}\tau$ gives (6), since the vacuum contribution has zero angular derivative at $\operatorname{Re}\tau=1/2$. The first identity also appears as the first elliptic sum rule in [Gliozzi, arXiv:1908.00029v4, equation (19)](https://arxiv.org/html/1908.00029v4); the direct argument here specifies the assumptions needed.

### Thermal estimate

For $0<t<2\pi$, write

$$
P(t)=\sum_\alpha d_\alpha e^{-tE_\alpha},\qquad
V(t)=e^{at}(1-e^{-t})^2,\qquad t'=4\pi^2/t.
$$

The reduced modular crossing equation is

$$
V(t)+P(t)=\frac{2\pi}{t}\bigl[V(t')+P(t')\bigr].
\tag{7}
$$

The gap assumption and positivity imply

$$
0\le P(t')\le e^{-\kappa a(t'-t)}P(t).
$$

Putting $H(t)=(2\pi/t)V(t')$ in (7) therefore gives

$$
H(t)-V(t)\le P(t)
\le\frac{H(t)-V(t)}{1-(2\pi/t)e^{-\kappa a(t'-t)}}.
\tag{8}
$$

For fixed $t<2\pi$ and large $a$, the denominator is positive and $V(t)/H(t)=O(e^{-a(t'-t)})$. Thus

$$
P(t)=H(t)\left[1+O\!\left(e^{-a(t'-t)\min\{1,\kappa\}}\right)\right].
\tag{9}
$$

Multiplication by $e^{-at}$ and specialization to $t=b$ proves (2).

Derivative control does not require differentiating an unspecified asymptotic remainder. For each fixed integer $k\ge1$, positivity gives the explicit bound

$$
\sum_\alpha d_\alpha E_\alpha^k e^{-t'E_\alpha}
\le
\left(\frac{2k}{e(t'-t)}\right)^k
e^{-\kappa a(t'-t)/2}P(t).
\tag{10}
$$

Indeed, split $e^{-(t'-t)E}$ into two equal exponential factors, use $E\ge\kappa a$ in one, and maximize $E^ke^{-(t'-t)E/2}$ in the other. Differentiating the exact equation (7), and using (10) for the derivatives of $P(t')$, yields

$$
\frac{-P'(t)}{P(t)}
=\frac{4\pi^2a}{t^2}+\frac1t
+\frac{8\pi^2}{t^2(e^{t'}-1)}
+O\!\left(ae^{-a(t'-t)\min\{1,\kappa/2\}}\right).
\tag{11}
$$

Since $A_{\mathrm{even}}+A_{\mathrm{odd}}=e^{-ab}[-P'(b)-qP(b)]$, equations (9) and (11) prove (3). Equation (4) follows from (1) and (3).

Applying the same argument through the second derivative gives, for the probability distribution proportional to $d_\alpha e^{-b\Delta_\alpha}$,

$$
m:=\mathbb E[E]=\frac{4a}{3}+O(1),\qquad
\operatorname{Var}(E)=\frac{8a}{3b}+O(1).
\tag{12}
$$

Let $B=B_{\mathrm{even}}+B_{\mathrm{odd}}$, $Q=B_{\mathrm{even}}-B_{\mathrm{odd}}$, and let $D$ denote the right-hand side of (1). Then

$$
D=(m-q)Q+\sum_\alpha(-1)^{J_\alpha}(E_\alpha-m)d_\alpha e^{-b\Delta_\alpha}.
$$

Cauchy–Schwarz bounds the absolute value of the last sum by $B\sqrt{\operatorname{Var}(E)}$. Therefore

$$
\frac{|Q|}{B}
\le\frac{|D|/B+\sqrt{\operatorname{Var}(E)}}{m-q}
=O(a^{-1/2}),
$$

which proves (5).

## Transport consequence and scope

There is a macroscopic transport consequence, but no conclusion about pairing individual levels. Set $X=h-a/2$, $Y=\bar h-a/2$, so $E=X+Y$, $J=X-Y$, and $X,Y\ge0$. The independent-temperature continuation is justified by absolute convergence and analytic continuation of modular invariance. In a fixed neighborhood of $(b,b)$, both transformed inverse temperatures exceed their originals. The analogue of (8) then follows from

$$
P(\beta_L',\beta_R')
\le e^{-\kappa a\min\{\beta_L'-\beta_L,\beta_R'-\beta_R\}}
P(\beta_L,\beta_R).
$$

The analogue of (10) controls all derivatives of fixed order. The leading dual-vacuum expression factorizes in $\beta_L$ and $\beta_R$, giving

$$
\mathbb E[J]=o(1),\qquad
\operatorname{Var}(J)=\frac{8a}{3b}+O(1).
$$

Together with (5) and (12), this shows that the two probability measures on $(E/a,J/a)$ obtained by conditioning the thermal measure on even or odd spin both have first Wasserstein distance $O(a^{-1/2})$ from $\delta_{(4/3,0)}$. Their mutual first Wasserstein distance is consequently $O(a^{-1/2})$ as well. This transport statement permits physical energy and spin differences of order $\sqrt a$; it does not assert microscopic spectral matching.

Equation (4) is the sharper Fourier statement: energy-weighted parity contributions of order $ae^{\pi a/\sqrt3}$ must differ by only order $a$. Neither the unweighted relative imbalance nor general parity-dependent observables have been shown to be exponentially small. Integrality beyond integer spin is not used, so the theorem applies to the positive-real multiplicity class as well. It supplies a necessary condition for an eventual construction or exclusion argument, not a determination of $\gamma_{\mathbb Z}$.
