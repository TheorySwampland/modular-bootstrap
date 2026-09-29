# Independent analytic review

This review checks the analytic ingredients of a uniform vacuum-relative crossing certificate for the immutable finite candidate [adaptivepc121-integer.csv](../adaptive-crossing/adaptivepc121-integer.csv), at \(a=30\), \(b=6\), on

\[
K=[0,1/8]\times[7/8,9/8].
\]

The review does not infer exact modularity, an infinite completion, every-accuracy feasibility, or a new bound on \(\kappa_*\) from one finite certificate. The implementation review and independent 384-bit replay below pass: the continuous uniform relative residual is below \(0.000700944\) with the original maximum-vacuum normalization.

## Residual normalization

For this parity-symmetric candidate define

\[
\begin{aligned}
F(x+iy)&=V_a(x+iy)+\sqrt y\sum_{(E,j,n)}d_jn e^{-2\pi yE}\cos(2\pi jx),\\
V_a(x+iy)&=\sqrt y e^{2\pi ay}|1-e^{2\pi i(x+iy)}|^2,\\
d_j&=\begin{cases}1,&j=0,\\2,&j>0.\end{cases}
\end{aligned}
\]

The CSV stores the integer multiplicity **of each sign**, so the factor \(d_j\) must occur both here and in the thermal sum

\[
P(t)=\sum_{(E,j,n)}d_jn e^{-2\pi tE}.
\]

With \(R(z)=F(z)-F(-1/z)\), the analytic function \(C\) of [the interpolation argument](../uniform-crossing-control/interpolation.md) satisfies exactly \(C(x,y)=R(x+iy)/\sqrt y\) on the real rectangle. Indeed \(p=y-ix\), \(q=y+ix\) obey \((pq)^{-1/2}=1/|z|\), and \((p^{-1},q^{-1})\) are the two corresponding variables for \(-1/z\). The principal square roots used in the complex extension agree with this positive factor on the real rectangle. Parity makes \(R\) real on this rectangle; this is an algebraic property of the actual paired CSV, rather than permission to discard a general imaginary residual.

There are two reasonable positive weights:

\[
W_{\max}(z)=\max\{V_a(z),V_a(-1/z)\},\qquad
W_{\Sigma}(z)=V_a(z)+V_a(-1/z).
\]

The existing [sample verifier](../adaptive-crossing/search.py) uses \(W_{\max}\). A new sum-normalized certificate must identify its denominator explicitly. Their relative errors satisfy

\[
\frac{|R|}{W_{\Sigma}}\le\frac{|R|}{W_{\max}}
\le2\frac{|R|}{W_{\Sigma}}.
\]

## Candidate-specific analytic bound

For every interpolation tile use the geometric constants \(d,D,Q,Y,d'\) from equation (2) of the interpolation argument. Verify \(d>0\), \(d'>0\), and verify \(E\ge |j|\) for every candidate row. The finite sum then gives the valid bound

\[
\begin{aligned}
B={}&e^{2\pi aY}(1+e^{-2\pi d})^2+P(d)\\
&+d^{-1}\left[e^{2\pi a/d}(1+e^{-2\pi d'})^2+P(d')\right].
\end{aligned}
\]

In detail, each signed primary term has modulus at most \(e^{-\pi d(E+j)-\pi d(E-j)}=e^{-2\pi dE}\); the inverted term uses \(d'\). The vacuum factors obey \(|1-e^{-2\pi p}|\le1+e^{-2\pi d}\), \(\operatorname{Re}(p+q)\le2Y\), and \(\operatorname{Re}(p^{-1}+q^{-1})\le2/d\). Finally \(|(pq)^{-1/2}|\le1/d\). Summing these four bounds proves \(|C|\le B\).

No separately proved thermal cap is required for this **finite candidate-specific** bound. The same observation does not supply a uniform thermal cap for a varying sequence of candidates.

The implementation sharpens the inverse-vacuum exponent further. On a tile's product ellipse,

\[
|\operatorname{Im}p|,|\operatorname{Im}q|
\ge L_0:=\max\{0,|x_0|-h_xA_{\rho_x}-h_yB_{\rho_y}\}.
\]

Consequently \(\operatorname{Re}(1/p),\operatorname{Re}(1/q)\le U\), where

\[
U=\max_{d\le r\le D}\frac r{r^2+L_0^2}.
\]

This maximum occurs at an endpoint, or at \(r=L_0\) if \(L_0\in[d,D]\). The script evaluates exactly these possibilities with rational arithmetic. Replacing \(e^{2\pi a/d}\) in the bound by \(e^{2\pi aU}\) is therefore valid. The separate factor \(d^{-1}\) remains unchanged.

## Vacuum denominator

Define

\[
f(t)=\sqrt t e^{2\pi at}(1-e^{-2\pi t})^2,\qquad t>0.
\]

The elementary inequality \(|1-e^{2\pi iz}|\ge1-e^{-2\pi\operatorname{Im}z}\) gives \(V_a(z)\ge f(\operatorname{Im}z)\). Each positive factor in the displayed definition of \(f\) is increasing, so \(f\) is increasing.

For a real tile \([x_-,x_+]\times[l,u]\subset K\), put \(X=\max(|x_-|,|x_+|)\). Then

\[
s(x,y):=\operatorname{Im}(-1/(x+iy))=\frac y{x^2+y^2}
\ge s(X,y).
\]

Because \(l\ge7/8>X\), the function \(y\mapsto s(X,y)\) is decreasing throughout the tile. Thus the simple bound

\[
W_{\Sigma}(z)\ge f(l)+f\!\left(\frac u{X^2+u^2}\right)
\]

is correct, but loses substantial information about the relation between the two heights.

### Maximum weight

Let \(r=\sqrt{1-X^2}\), and let \(\bar y\) be \(r\) clamped to the interval \([l,u]\). Set

\[
T=\max\left\{\bar y,\frac{\bar y}{X^2+\bar y^2}\right\}.
\]

The maximum of the increasing function \(y\) and the decreasing function \(s(X,y)\) is minimized at their intersection, if it lies in the interval, and at the nearest endpoint otherwise. Consequently

\[
\boxed{W_{\max}(z)\ge f(T),\qquad W_{\Sigma}(z)\ge f(T).}
\]

This is a rigorous lower bound on a whole tile, without minimizing a rapidly growing exponential numerically.

### Sum weight

For \(a\ge1\), \(f\) is convex on \((0,\infty)\). One direct proof uses

\[
f(t)=(2\pi)^2t^{5/2}e^{2\pi(a-1)t}
\left(\frac{\sinh(\pi t)}{\pi t}\right)^2.
\]

Every factor is nonnegative, increasing, and convex. This is immediate for the first two factors; for the last factor it follows from the power series with nonnegative coefficients. Products of two such functions remain increasing and convex, as is verified by differentiating twice. Jensen's inequality therefore gives

\[
W_{\Sigma}(z)\ge f(y)+f(s(X,y))
\ge2f\!\left(\frac{y+s(X,y)}2\right).
\]

Write

\[
g_X(y)=y+\frac y{X^2+y^2},\qquad
y_c=\sqrt{\frac{1-2X^2+\sqrt{1-8X^2}}2}.
\]

The derivative of \(g_X\) vanishes only where

\[
(X^2+y^2)^2+X^2-y^2=0.
\]

For \(0\le X\le1/8\), the smaller nonnegative root lies below \(7/8\), and the larger root is \(y_c\). Thus let \(H\) be half the minimum of \(g_X(l)\), \(g_X(u)\), and \(g_X(y_c)\) when \(y_c\in[l,u]\). Then

\[
\boxed{W_{\Sigma}(z)\ge2f(H).}
\]

An interval implementation may safely include \(g_X(y_c)\) even when \(y_c\) lies outside the tile: this can weaken the bound, but cannot make its lower bound invalid. Alternatively it may evaluate \(g_X\) at \(y_c\) clamped to the interval, since \(g_X\) decreases and then increases throughout \([7/8,9/8]\).

On the full patch, evaluation with 160-bit Arb arithmetic gives

\[
\begin{aligned}
y_c&\approx0.9757469822380916,\\
H&\approx0.9920275415967042,\\
T&=\sqrt{63}/8\approx0.9921567416492215,\\
f(7/8)+f(\operatorname{Im}(-1/(1/8+9i/8)))
&\approx1.0995939221304025\times10^{72},\\
f(T)&\approx1.6485280806121318\times10^{81},\\
2f(H)&\approx3.2175109193974550\times10^{81}.
\end{aligned}
\]

These rounded decimals illustrate the improvement; the replay should retain Arb enclosures and use their proved lower bounds.

## Uniform interpolation estimate

Let \(m,n\ge1\) be the two interpolation degrees and \(\rho_x,\rho_y>1\). The certified tail is

\[
E_{\mathrm{tail}}=
\frac{8B(\rho_y\rho_x^{-m}+\rho_x\rho_y^{-n})}
{(\rho_x-1)(\rho_y-1)}.
\]

If \(M_{\mathrm{node}}\) is a proved upper bound on \(\max|C(x_j,y_k)|\), the elementary sample estimate is \(\|I_{m,n}C\|_\infty\le4mn M_{\mathrm{node}}\). If Arb enclosures of the Chebyshev coefficients \(c_{jk}^{I}\) are computed with the correctly weighted tensor discrete cosine transform, the sharper bound is

\[
L=\sum_{j=0}^{m}\sum_{k=0}^{n}|c_{jk}^{I}|_{\mathrm{upper}},
\qquad \|I_{m,n}C\|_\infty\le L.
\]

Either may be used, and their minimum remains valid. With any proved positive tile lower bound \(W_{\min}\) for the stated vacuum weight, the resulting certificate is

\[
\boxed{
\sup_{z\text{ in tile}}\frac{|R(z)|}{W(z)}
\le\frac{\sqrt u}{W_{\min}}
\left[\min\{4mnM_{\mathrm{node}},L\}+E_{\mathrm{tail}}\right].}
\]

Take the maximum over a collection of closed tiles whose union is exactly \(K\). This proves a continuous uniform bound; finite samples alone do not.

The precise DCT normalization, independently checked in a separate review, is as follows. Let \(w_j^{(m)}=1/2\) at \(j=0,m\), and \(w_j^{(m)}=1\) otherwise. For the ordinary expansion \(I_{m,n}C=\sum_{\ell,h}c_{\ell h}^{I}T_\ell T_h\),

\[
c_{\ell h}^{I}=
\frac4{mn}w_\ell^{(m)}w_h^{(n)}
\sum_{j=0}^{m}\sum_{k=0}^{n}
w_j^{(m)}w_k^{(n)}C_{jk}
\cos\frac{\ell j\pi}{m}\cos\frac{hk\pi}{n}.
\]

Both sample endpoint weights and coefficient endpoint weights are required. The formula includes degree one, where it gives \((C_0\pm C_1)/2\). The script applies this transformation in the two coordinates in succession using Arb arithmetic.

## Implementation audit

The reviewed [script](certify.py) and its [canonical certificate](certificate.json) use \(W=W_{\max}\), \(4\times16\) closed tiles, \(m=n=32\), and \(\rho_x=\rho_y=2\). The tile boundaries cover exactly \(K\). The script uses the elementary valid denominator floor

\[
W_{\min}=\max\left\{f(l),f\!\left(\frac u{X^2+u^2}\right)\right\},
\]

implemented by comparing the two Arb balls. If that comparison is undecided, their average remains a valid floor because each of the two exact values is individually at most \(W_{\max}(z)\). The sharper correlated denominator bounds above are optional derivations and are not needed for the recorded numerical result.

The implementation checks the immutable CSV hash, positive integer multiplicities, purity \(E\ge|j|\), gap \(E\ge6\), uniqueness of rows, and the exact gap atom \((6,0,1)\). Integer multiplicities enter directly, enclosed by Arb; they are not reconstructed from rounded logarithms. The code transforms \(C/W_{\min}\), so both its coefficient norm and its analytic remainder are already divided by the same tile constant. Multiplication by \(\sqrt u\) gives the claimed bound on \(|R|/W_{\max}\). The real-valued implementation is justified by the explicit spin pairs in the CSV. No floating-point arithmetic enters the certificate logic; floating-point time is used only for its elapsed-time diagnostic.

The 256-bit canonical replay gives

\[
\sup_K\frac{|R(z)|}{W_{\max}(z)}
<0.000700944<10^{-3}.
\]

The computed upper-bound ball is \([0.00070094309764915178192200863226776466\ \pm\ 2.71\times10^{-39}]\).

An independent full 384-bit replay passed all 64 tiles. Its intervals overlap the canonical intervals for every tile's coefficient norm, analytic remainder, and final relative bound. Its output was redirected to a temporary directory to avoid overwriting the canonical certificate. This replay was made immediately before the script's diagnostic maximum was changed from a float-based selection to `Arb.max`, and before source-hash and global-bound metadata were added. Those final changes were reviewed separately; none changes a tile's coefficient norm, analytic remainder, or threshold comparison. The final canonical source hash matches the current script:

```text
126475c106f4f5f7e892b2b001617d906d2a30c897754552e936fdd64c0de689
```

The largest certified upper bound occurs on \([3/32,1/8]\times[7/8,57/64]\), and is dominated by the conservative analytic remainder. The statement is an upper bound, not an estimate of the actual supremum. It supplies one finite-accuracy local certificate for this one fixed finite integer candidate.

The [README's gap-atom visibility estimate](README.md) is also correct. On the full patch, \(y,y_S\in[7/8,8/7]\) and \(y_S\ge36/41\). The triangle inequality bounds the scalar gap atom's absolute crossing contribution by \(2\sqrt{8/7}e^{-2\pi(7/8)6}\), while \(W_{\max}\ge f(36/41)\). Independent 192-bit Arb evaluation of their ratio gives approximately \(1.4337467\times10^{-86}\), strictly below the displayed \(2\times10^{-86}\). Thus the saved integer spectrum establishes the exact gap; the local relative residual is insensitive to this unit atom.
