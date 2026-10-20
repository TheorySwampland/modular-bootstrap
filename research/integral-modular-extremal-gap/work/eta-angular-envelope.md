# Eta angular envelope

Date: 2026-10-20. Status: a strict universal bound for the Euler product throughout the right half-plane, proved by modular reduction and elementary estimates. The constant is sharp. The bound is independent of the charge and the source dilation law.

The [entry](../ENTRY.md) was read in full for this batch. This lemma supplies a global angular estimate for the eta carrier studied in [Eta carrier near the source resonance](eta-carrier-resonance.md).

## Theorem

For every complex \(\beta\) with \(\operatorname{Re}\beta>0\), let
\[
\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta}).
\]
Then
\[
\boxed{
\frac{\operatorname{Re}\beta}{|\beta|}
|\mathcal D(\beta)|^2<1.
}
\tag{1}
\]
Equivalently, on every ray \(\beta=\rho e^{i\theta}\), with \(\rho>0\) and \(|\theta|<\pi/2\),
\[
|\mathcal D(\rho e^{i\theta})|^2<\sec\theta.
\tag{2}
\]
The constant \(1\) in (1) cannot be reduced, since \(\mathcal D(\beta)\to1\) as positive real \(\beta\to\infty\).

## Fundamental-domain estimate

For \(\tau\) in the upper half-plane, write
\[
D(\tau)=\prod_{n\ge1}(1-e^{2\pi i n\tau}),
\qquad
\eta(\tau)=e^{\pi i\tau/12}D(\tau),
\]
\[
R(\tau)=
\frac{\operatorname{Im}\tau}{|\tau|}
e^{\pi\operatorname{Im}\tau/6}|\eta(\tau)|^2
=\frac{\operatorname{Im}\tau}{|\tau|}|D(\tau)|^2.
\tag{3}
\]
Thus (1) is \(R(\tau)<1\) with \(\tau=i\beta/(2\pi)\).

Let
\[
\zeta=X+iV,\qquad |X|\le\frac12,\qquad
|\zeta|\ge1,\qquad V\ge\frac{\sqrt3}{2}
\]
belong to the standard closed fundamental domain. Set \(r=e^{-2\pi V}\). We use the coarse strict bounds
\[
r<\frac1{225},
\qquad
r<\frac1{500}\quad\text{if }V\ge\frac{99}{100}.
\tag{4}
\]
For completeness, \(e^{\pi\sqrt3}>225\) and \(e^{99\pi/50}>500\) follow from
\[
\pi>\frac{157}{50},\qquad
\sqrt3>\frac{433}{250},
\qquad
e^x>\sum_{j=0}^{24}\frac{x^j}{j!}.
\]
The two resulting rational Taylor sums respectively exceed \(225\) and \(500\); these comparisons use exact rational arithmetic.

The product estimate
\[
\log|D(\zeta)|^2
\le 2\sum_{n\ge1}\log(1+r^n)
\le\frac{2r}{1-r}
\le E(V):=\frac{2r}{(1-r)^2}
\tag{5}
\]
will suffice away from the imaginary axis.

If \(|X|\le1/8\), the first factor gives a stronger sign. Since \(\cos(2\pi X)\ge1/2\),
\[
\begin{aligned}
\log|D(\zeta)|^2
&\le \log(1-r+r^2)+2\sum_{n\ge2}\log(1+r^n)\\
&\le -r+r^2+\frac{2r^2}{1-r}<0.
\end{aligned}
\tag{6}
\]
Hence \(|D(\zeta)|^2<1\) on this central interval.

If \(|X|\ge1/8\), then
\[
\frac12\log\left(1+\frac{X^2}{V^2}\right)
\ge\frac1{128V^2+2}.
\tag{7}
\]
Here \(\log(1+x)\ge x/(1+x)\) was used. Moreover,
\[
(256V^2+4)e^{-2\pi V}
<(1-e^{-2\pi V})^2
\qquad(V\ge\sqrt3/2).
\tag{8}
\]
Indeed, the left side decreases on this interval, the right side increases, and (4) bounds their endpoint values by \(196/225\) and \((224/225)^2\), respectively. The rational comparison is \(196\cdot225<224^2\). Equations (5), (7), and (8) imply
\[
\log|D(\zeta)|^2
<\frac12\log\left(1+\frac{X^2}{V^2}\right).
\tag{9}
\]
Combining (6) and (9) proves
\[
R(\zeta)<1
\tag{10}
\]
throughout the fundamental domain.

## Modular reduction

For an arbitrary upper-half-plane point, choose
\[
\tau=\frac{a\zeta+b}{c\zeta+d},
\qquad
\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb Z),
\]
with \(\zeta\) in the preceding fundamental domain. The eta transformation and
\(\operatorname{Im}\tau=V/|c\zeta+d|^2\) give the exact formula
\[
\boxed{
R(\tau)=
\frac{V|\eta(\zeta)|^2}{|a\zeta+b|}
\exp\!\left(\frac{\pi V}{6|c\zeta+d|^2}\right).
}
\tag{11}
\]

For any integers \(h,k\) with \(h\ne0\),
\[
|h\zeta+k|\ge|\zeta|.
\tag{12}
\]
When \(|h|=1\), this follows from \(|X|\le1/2\); when \(|h|\ge2\), use
\[
|h\zeta+k|^2\ge4V^2\ge V^2+X^2.
\]
For a primitive pair \((h,k)\), the same argument also gives \(|h\zeta+k|\ge1\), including \(h=0\).

If \(a\ne0\), apply (12) to the denominator of (11), and use \(|c\zeta+d|\ge1\). This yields
\[
R(\tau)\le
\frac{V}{|\zeta|}
e^{\pi V/6}|\eta(\zeta)|^2
=R(\zeta)<1.
\tag{13}
\]

It remains to consider \(a=0\). The determinant condition then gives \(b=\pm1\), \(c=\mp1\), and \(|c\zeta+d|\ge|\zeta|\). Consequently
\[
\log R(\tau)\le g(X,V)+\log|D(\zeta)|^2,
\]
\[
g(X,V)=
\log V-\frac{\pi V}{6}
+\frac{\pi V}{6(V^2+X^2)}.
\tag{14}
\]

If \(|X|\le1/8\), equation (6) applies, and \(g(X,V)\le0\). For \(V\le1\), this follows from \(V^2+X^2\ge1\), which gives \(g\le\log V\). For \(V\ge1\), use
\[
g(X,V)\le f(V):=
\log V-\frac{\pi V}{6}+\frac{\pi}{6V}.
\]
Here \(f(1)=0\), while
\[
f'(V)=\frac{6V-\pi(V^2+1)}{6V^2}<0
\]
because \(\pi>3\) and \(V^2+1\ge2V\). Thus \(\log R(\tau)<0\).

Now suppose \(|X|\ge1/8\).

* If \(V\le99/100\), then
  \[
  g(X,V)\le\log(99/100)<-\frac1{100},
  \qquad
  E(V)<\frac{450}{50176}<\frac1{100}.
  \]
  Equations (5) and (14) give \(\log R(\tau)<0\).

* If \(99/100\le V\le1\), put \(u=1-V^2\) and \(x=X^2\). The fundamental-domain conditions imply \(0\le u\le x\le1/4\), with \(x\ge1/64\). Since \(-\log V\ge u/2\),
  \[
  -g(X,V)
  \ge\frac u2+\frac{\pi V}{6}\frac{x-u}{1+x-u}
  \ge\frac u2+\frac{33\pi}{250}(x-u)
  \ge\frac{33\pi}{16000}.
  \]
  The last step uses \(33\pi/250<1/2\). Meanwhile (4) gives
  \[
  E(V)<\frac{1000}{249001}
  <\frac{33\pi}{16000}.
  \]
  Again \(\log R(\tau)<0\).

* If \(V\ge1\), the bound \(f(V)\le0\) yields
  \[
  g(X,V)
  \le-\frac{\pi X^2}{6V(V^2+X^2)}
  \le-\frac{\pi}{384V(V^2+1/4)}.
  \]
  The function \(E(V)V(V^2+1/4)\) is strictly decreasing for \(V\ge1\): its logarithmic derivative is less than \(3/V-2\pi<0\). At \(V=1\), (4) bounds it by
  \[
  \frac{1250}{249001}<\frac{\pi}{384}.
  \]
  Therefore \(g(X,V)+E(V)<0\).

All possibilities in (11) are covered. This proves the strict universal bound (1).

## Dual envelope

The modular relation also gives a useful second global bound. Put \(\beta^*=4\pi^2/\beta\). Its Euler-product form is
\[
|\mathcal D(\beta)|^2
=\frac{2\pi}{|\beta|}
\exp\!\left(\frac{\operatorname{Re}\beta-\operatorname{Re}\beta^*}{12}\right)
|\mathcal D(\beta^*)|^2.
\tag{15}
\]
Since \(\operatorname{Re}\beta^*>0\), applying (1) to \(\beta^*\) gives
\[
\boxed{
|\mathcal D(\beta)|^2
<
\frac{2\pi}{\operatorname{Re}\beta}
\exp\!\left(
\frac{\operatorname{Re}\beta-\operatorname{Re}(4\pi^2/\beta)}{12}
\right).
}
\tag{16}
\]
Both (1) and (16) hold for every point in the right half-plane, so their smaller right-hand side may be used without a sector restriction.
