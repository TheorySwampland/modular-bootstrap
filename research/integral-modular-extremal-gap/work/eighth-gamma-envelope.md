# Eta envelope for the one-eighth Gamma average

Date: 2026-10-20. Status: a closed global angular bound for the exact Gamma average supported above \(c/8\). It supplies quadratic damping at zero frequency, a fixed negative margin on the intermediate range, and linear damping at large frequency. The positive-average identity, charge-dependent prefactors, and resulting functional obstruction are treated in [One-eighth Gamma obstruction](eighth-gamma-obstruction.md).

The [entry](../ENTRY.md) was read in full for this batch. The source law remains the fixed signed law with \(\epsilon=1/100\). Earlier notes are unchanged. The checks below concern only the new explicit constants and do not replay an earlier certificate.

## Parameter

Let \(z_v,\beta_v\) be the vacuum saddle of the fixed source, so that
\[
1.00373<z_v<1.00374,\qquad
z_v=\mathcal A(\beta_v),\qquad
\mathcal A(\beta)=1+4\beta\sum_{n\ge1}\frac n{e^{n\beta}-1}.
\]
Define
\[
h=\frac{\pi^2}{6},\qquad
q=\frac{1-z_v}{2}+\frac{\beta_v}{12}-\frac h{\beta_v},
\qquad
\alpha=z_v+1.
\tag{1}
\]
These are the dual parameters for support \(g=1/8\), since
\[
h=4\pi^2\left(\frac18-\frac1{12}\right).
\]
The bounds used in the proof are
\[
\boxed{
\frac{73}{125}<q<\frac{587}{1000},\qquad
\frac{411}{250}<h<\frac{329}{200},\qquad
\alpha>2.
}
\tag{2}
\]
In decimal notation, the first two intervals are \((0.584,0.587)\) and \((1.644,1.645)\).

For completeness, the new beta bracket is
\[
9.19<\beta_v<9.20.
\tag{3}
\]
The elementary exponential comparisons
\[
e^{9.19}<9800,\qquad e^{9.20}>9890
\]
give
\[
\mathcal A(9.19)-1>\frac{36.76}{9800}>0.00374,
\]
\[
\mathcal A(9.20)-1
<
36.8\,\frac{r(1+r)}{(1-r)^3}
<0.00373,\qquad r=\frac1{9890}.
\]
The second estimate uses \(\sigma_1(n)\le n^2\). Monotonicity of \(\mathcal A\) proves (3). The exponential inequalities can be certified by the degree-40 Taylor sum; for the upper bound, its positive remainder is at most
\[
\frac{x^{41}}{41!}\frac1{1-x/42}.
\]

The classical rational bounds
\[
\frac{3141}{1000}<\pi<\frac{355}{113}
\]
give the interval for \(h\) in (2). Substituting (3), that interval, and the interval for \(z_v\) into (1) gives the stated bounds for \(q\).

Put
\[
b=\sqrt{q^2+\frac h3},\qquad
d=\frac{49}{100}\alpha-b.
\]
The exact rational comparison
\[
\left(\frac{587}{1000}\right)^2+\frac{329}{600}
<
\left(\frac{189}{200}\right)^2
\]
shows that
\[
\boxed{b<\frac{189}{200}=0.945,\qquad d>\frac7{200}.}
\tag{4}
\]
All subsequent estimates hold throughout the parameter box (2).

## Global bound

Write
\[
L(\beta)=\log\prod_{n\ge1}(1-e^{-n\beta}),
\qquad \operatorname{Re}\beta>0,
\]
with its analytic logarithm real on the positive axis, and define
\[
\phi_\theta(\rho)
=q\log\frac{\rho}{2\pi}
-\frac{\rho\cos\theta}{12}
-\frac{h\cos\theta}{\rho}
+2\operatorname{Re}L(\rho e^{i\theta}),
\qquad
k=\max_{\rho>0}\phi_0(\rho).
\tag{5}
\]
For \(t>0\), set
\[
\theta=\arctan\frac t\alpha,\qquad
u=\log\sec\theta,
\]
\[
D_\alpha(t)
=\frac t2\arctan\frac t\alpha
+\frac{\alpha}{2}\log\cos\!\left(\arctan\frac t\alpha\right).
\tag{6}
\]
Then
\[
\boxed{
\sup_{\rho>0}\phi_\theta(\rho)-k
-\frac{t\theta}{2}
+\frac{49}{50}D_\alpha(t)
\le
\begin{cases}
-\theta^2/100,&0<\theta\le1/5,\\[1mm]
-11/20000,&1/5\le\theta<\pi/2.
\end{cases}
}
\tag{7}
\]
In addition, for \(t\ge\alpha\),
\[
\boxed{
\sup_{\rho>0}\phi_\theta(\rho)-k
-\frac{t\theta}{2}
+\frac{49}{50}D_\alpha(t)
\le-\frac{t}{200}.
}
\tag{8}
\]
Conjugation gives the corresponding statements for negative frequency.

The fixed source obeys
\[
\operatorname{Re}[m(-z_v+it)-m(-z_v)]
\le\frac{49}{50}D_\alpha(t).
\tag{9}
\]
Thus (7)–(8) provide a global phase majorant for the actual signed source and the Gamma-averaged carrier. The remainder of this note proves those bounds.

## Exact radial comparison

For \(H\ge0\), define the bare and full real maxima separately:
\[
M(H)=\max_{x>0}
\left\{q\log\frac{x}{2\pi}-\frac{x}{12}-\frac Hx\right\},
\]
\[
K(H)=\max_{x>0}
\left\{q\log\frac{x}{2\pi}-\frac{x}{12}-\frac Hx+2L(x)\right\}.
\tag{10}
\]
In particular \(K(h)=k\).
The bare maximizer is
\[
x_{\mathrm b}(H)=6q+\sqrt{36q^2+12H}.
\tag{11}
\]
The full real phase has a unique maximizer \(x_{\mathrm e}(H)\). Indeed its second derivative with respect to \(\log x\) is
\[
-\frac{x}{12}-\frac Hx
+2x\{L'(x)+xL''(x)\}<0.
\]
The last term is negative term by term, because
\[
\frac{d}{dx}\frac{xn}{e^{nx}-1}<0.
\]
The real phase tends to \(-\infty\) at both endpoints. Its derivative at the bare maximizer is positive because \(L'(x)>0\), so
\[
x_{\mathrm e}(H)>x_{\mathrm b}(H).
\tag{12}
\]

For \(H=h e^{-2u}\), the envelope derivative gives
\[
\frac{d}{du}\{K(H)+qu\}
=q+\frac{2H}{x_{\mathrm e}(H)}
\le q+\frac{2H}{x_{\mathrm b}(H)}
=\sqrt{q^2+\frac H3}\le b.
\]
The same upper bound holds for \(M(H)+qu\), with equality in the first comparison. Integration from \(u=0\) proves both inequalities
\[
\boxed{
K(h e^{-2u})+qu\le k+bu,
\qquad
M(h e^{-2u})+qu\le M(h)+bu.
}
\tag{13}
\]
The first includes the real eta product and is essential near zero frequency. The second is used with an absolute product bound at larger angles.

The original bare maximizer satisfies \(x_{\mathrm b}(h)>9\), as follows by evaluating its logarithmic derivative at \(9\) using (2). Hence
\[
k\ge M(h)+2L(x_{\mathrm b}(h))
>M(h)-\frac1{4000}.
\tag{14}
\]
Here
\[
-2L(x)\le\frac{2e^{-x}}{(1-e^{-x})^2},
\qquad e^9>8100
\]
were used. This \(1/4000\) comparison always concerns the original maximum at \(H=h\); it is not asserted for a maximizer after \(H\) has decreased.

We also need a rough absolute lower bound. The trial value \(x=9\), together with
\(\log(9/2\pi)>7/20\), gives
\[
k>
\frac{73}{125}\frac7{20}
-\frac34-\frac{329}{1800}-\frac1{4000}
>-\frac{73}{100}.
\tag{15}
\]

For the rest of the proof, put
\[
x=\rho\cos\theta,\qquad
H=h\cos^2\theta=h e^{-2u}.
\]
The rotation and source terms satisfy the exact identity
\[
-\frac{t\theta}{2}+\frac{49}{50}D_\alpha(t)
=-\frac{t\theta}{100}-\frac{49}{100}\alpha u.
\tag{16}
\]
Consequently (13), combined with any radial error \(C\), gives the total bound
\[
C-du-\frac{t\theta}{100}.
\tag{17}
\]

## Region below six

The eta-height estimate established in [Global envelope for the Gamma-averaged eta carrier](gamma-eta-envelope.md) is
\[
\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2<\frac35.
\]
Equivalently, for \(\operatorname{Re}\beta=x>0\),
\[
2\operatorname{Re}L(\beta)-\frac{x}{12}
<
\log\frac35-\frac12\log\frac{x}{2\pi}.
\tag{18}
\]

For \(x\le6\), retain the inverse-beta term rather than discarding it. Since \(q>1/2\), (18) gives
\[
\phi_\theta(\rho)
<
\left(q-\frac12\right)\log\frac6{2\pi}
+qu+\log\frac35-\frac h6e^{-2u}.
\]
Using \(\log(6/2\pi)<0\), \(\log(3/5)<-1/2\), and (15), the total excess in (7) is smaller than
\[
\frac{23}{100}
-\frac{137}{500}e^{-2u}
-\frac{393}{1000}u
-\frac{t\theta}{100}.
\tag{19}
\]
The constants follow from \(h/6>0.274\) and
\((49/100)\alpha-q>0.393\).

For \(0\le u\le1/4\), use \(e^{-2u}\ge1-2u\). The first three terms of (19) are then at most
\[
-\frac{44}{1000}+\frac{155}{1000}u
\le-\frac{21}{4000}.
\]
For \(u\ge1/4\), their derivative is negative because
\[
\frac{274}{500}e^{-2u}-\frac{393}{1000}
<
\frac{274}{500}\frac23-\frac{393}{1000}<0.
\]
Thus
\[
\boxed{
\text{total excess}<-\frac{21}{4000}-\frac{t\theta}{100}
\qquad(x\le6,\ 0\le\theta<\pi/2).
}
\tag{20}
\]

## Region from six to eight

Suppose \(6\le x\le8\) and \(0\le\theta\le2/5\). Since
\(\cos\theta\ge1-\theta^2/2\ge23/25\), (2) implies
\[
H=h\cos^2\theta>\frac{139}{100}.
\tag{21}
\]
The bare radial function
\[
f_H(x)=q\log\frac{x}{2\pi}-\frac{x}{12}-\frac Hx
\]
increases on \([6,8]\). This follows from its derivative at \(8\) using the lower bounds in (2) and (21), together with its strict concavity as a function of \(\log x\).

For every complex beta with real part \(x\),
\[
2\operatorname{Re}L(\beta)
\le E(x):=\frac{2}{e^x-1}.
\tag{22}
\]
On \([7,8]\), monotonicity and the trial value \(f_H(9)\le M(H)\) give
\[
\begin{aligned}
f_H(x)+E(x)-M(H)
&\le f_H(8)-f_H(9)+E(7)\\
&<
\frac{73}{125}\log\frac89+\frac1{12}
-\frac{139}{7200}+\frac{2}{e^7-1}\\
&<-\frac{29}{10000}.
\end{aligned}
\tag{23}
\]
On \([6,7]\), the analogous bound is
\[
\begin{aligned}
f_H(x)+E(x)-M(H)
&\le f_H(7)-f_H(9)+E(6)\\
&<
\frac{73}{125}\log\frac79+\frac16
-\frac{278}{6300}+\frac{2}{e^6-1}\\
&<-\frac{19}{1000}.
\end{aligned}
\tag{24}
\]
The substitution of the lower bounds for \(q,H\) increases these differences because \(7,8<9\).

Both strict comparisons are certified with rational arithmetic: for \(r=7/9\) or \(8/9\), set \(z=(r-1)/(r+1)\) and use
\[
\log r<
2\left(z+\frac{z^3}{3}+\frac{z^5}{5}\right),
\qquad
e^j>\sum_{\ell=0}^{16}\frac{j^\ell}{\ell!},
\quad j=6,7.
\]
No numerical optimization is involved.

Combine (23)–(24) with the bare comparison in (13) and the original slack (14). This yields
\[
\boxed{
\text{total excess}
<-\frac1{400}-du-\frac{t\theta}{100}
\qquad(6\le x\le8,\ \theta\le2/5).
}
\tag{25}
\]

## Cold region at a small angle

For \(x\ge8\), direct comparison with the real eta product gives
\[
\begin{aligned}
2\operatorname{Re}L(x+iy)-2L(x)
&=2\sum_{n\ge1}\sigma_{-1}(n)e^{-nx}(1-\cos(ny))\\
&\le y^2T(x),\qquad
T(x)=\sum_{n\ge1}n\sigma_1(n)e^{-nx}.
\end{aligned}
\tag{26}
\]
Since \(\sigma_1(n)\le n^2\),
\[
T(x)\le
\frac{r(1+4r+r^2)}{(1-r)^4},\qquad r=e^{-x}.
\]
The function \(x^2e^{-x}\) decreases for \(x\ge8\), and \(e^8>2900\). Therefore the exact rational estimate at \(r=1/2900\) gives
\[
\boxed{x^2T(x)<\frac1{40}\qquad(x\ge8).}
\tag{27}
\]

Set \(y=x\tan\theta\). The full real comparison in (13), with (26)–(27), gives
\[
\phi_\theta(\rho)-k
\le bu+\frac1{40}\tan^2\theta.
\]
For \(0<\theta\le1/5\),
\[
u\ge\frac{\theta^2}{2},\qquad
t\theta=\alpha\theta\tan\theta>2\theta^2,\qquad
\tan^2\theta\le\left(\frac{50}{49}\right)^2\theta^2.
\]
It follows that
\[
\begin{aligned}
\text{total excess}
&<
\left\{
\frac1{40}\left(\frac{50}{49}\right)^2
-\frac7{400}-\frac1{50}
\right\}\theta^2\\
&<-\frac{\theta^2}{100}.
\end{aligned}
\tag{28}
\]
This proof has no fixed additive slack near zero frequency: the real eta product was included in \(K(H)\).

## Cold region at a larger angle

For \(x\ge8\), equations (13), (14), and (22) give
\[
\text{total excess}
<
\frac{19}{20000}-du-\frac{t\theta}{100},
\tag{29}
\]
because \(E(8)<7/10000\). If \(\theta\ge1/5\), the right side is at most
\[
\frac{19}{20000}
-\left(\frac7{400}+\frac1{50}\right)\theta^2
\le-\frac{11}{20000}.
\tag{30}
\]

For \(x\ge6\), use \(e^6>401\), hence \(E(6)<1/200\). The corresponding bound is
\[
\text{total excess}
<
\frac{21}{4000}-du-\frac{t\theta}{100}.
\tag{31}
\]
When \(\theta\ge2/5\), this is at most
\[
\frac{21}{4000}-\frac3{80}\theta^2
\le-\frac3{4000}.
\tag{32}
\]
This covers the remaining part of \(6\le x\le8\).

Equations (20), (25), (28), (30), and (32) exhaust all radii and angles. For \(0<\theta\le1/5\), the fixed negative bounds in (20) and (25) are stronger than \(-\theta^2/100\). For larger angles the weakest uniform bound is (30). This proves (7).

If \(t\ge\alpha\), then \(\theta\ge\pi/4\). In the region \(x\le6\), (20) immediately gives a bound smaller than \(-t/200\). For \(x\ge6\), (31) gives
\[
\text{total excess}
<
\frac{21}{4000}-\frac{\pi t}{400}
<-\frac{t}{200},
\]
using \(t>\!2\) and \(\pi>31/10\). This proves (8).

## Relation to the actual average

For the parameters in (1), the real maximizer in (5) is exactly \(\beta_v\). Indeed
\[
q-\frac{\beta_v}{12}+\frac h{\beta_v}
+2\beta_vL'(\beta_v)=0
\]
is the vacuum saddle equation after substitution. Strict concavity, already proved above, makes it the unique maximum.

The positive Gamma average beginning at \(c/8\) has the dual phase (5). At complex tilt \(-z_v+it\), its logarithmic exponent changes by \(it/2\), so rotation to \(\arg\beta=\theta\) contributes exactly \(-t\theta/2\). For every fixed frequency, this rotation is valid in the right half-plane: the eta product is analytic and nonzero there, its modular transform supplies decay at the small-radius endpoint, and the term \(-\beta/12\) supplies decay at the large-radius endpoint.

Combining the source bound (9) with (7)–(8) therefore supplies the required global exponential-rate estimate for this exact average. The companion proof treats the remaining amplitude bounds and inverse-transform localization. The present note does not infer the averaged functional's sign from a formal saddle alone.

The new arithmetic checks comprised the degree-40 exponential bounds in (3), the two interval comparisons (23)–(24), the rational constants (4), (27), and (28), and positive Taylor lower bounds for \(e^6,e^8,e^9\).
