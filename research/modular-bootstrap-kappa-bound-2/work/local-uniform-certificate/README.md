# Uniform local crossing certificate

The canonical finite integer candidate at \(a=30\), \(\kappa=1/5\), and exact shifted gap 6 satisfies

\[
\boxed{
\sup_{0\le x\le1/8,\;7/8\le y\le9/8}
\frac{|R_{30,\mu}(x+iy)|}
{\max\{V_{30}(x+iy),V_{30}(-1/(x+iy))\}}
<0.000701<10^{-3}.
}
\tag{1}
\]

This is a bound at every point of the closed rectangle, including its boundary, rather than a claim inferred from dense samples. The [Arb verifier](certify.py) and [saved certificate](certificate.json) bind the proof to both the exact integer CSV and the verification script by SHA-256. The candidate is [adaptivepc121-integer.csv](../adaptive-crossing/adaptivepc121-integer.csv); its input hash is

```text
27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f
```

The theorem is a finite relative-error certificate. It proves neither full modularity nor feasibility at every accuracy, and gives no new existence interval for κ. Absolute residuals remain very large: the separate [candidate certificate](../adaptive-crossing/adaptivepc121-certificate.json) encloses the residual at \(x=63/512\), \(y=1831/2048\) around \(2.1317\times10^{81}\). A small vacuum-relative error is therefore not an absolute crossing solution.

## Normalization

Use the shifted energy E and the reduced quantities

\[
\begin{aligned}
V_a(x+iy)&=\sqrt y\,e^{2\pi ay}
(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}),\\
F_{a,\mu}(x+iy)&=V_a(x+iy)+\sqrt y
\sum_{(E,J)}d_{E,J}e^{-2\pi yE+2\pi ixJ},\\
R_{a,\mu}(z)&=F_{a,\mu}(z)-F_{a,\mu}(-1/z).
\end{aligned}
\]

Each positive-spin CSV row gives the integer multiplicity at each of the two signed spins. Its contribution is consequently \(2d\sqrt y e^{-2\pi yE}\cos(2\pi xJ)\); a scalar contributes only once. This established parity makes the residual real on the physical upper half-plane. The denominator in (1) is the maximum of the two actual reduced vacuum terms, exactly the normalization used by the candidate's independent holdout calculation.

The verifier reparses exact rational energies and full integer multiplicities. It checks positive integer weights, distinct parity rows, integer spins, \(E\ge|J|\), \(E\ge6\), and the unit scalar at E=6. No rounded logarithmic multiplicity is used.

The unit gap atom is retained exactly, but it is far below the sensitivity of this relative criterion. On this rectangle its entire crossing contribution divided by the denominator is at most

\[
\frac{2\sqrt{8/7}\,e^{-2\pi(7/8)6}}
{f(36/41)}<2\times10^{-86},
\qquad
f(u)=\sqrt u\,e^{60\pi u}(1-e^{-2\pi u})^2.
\tag{2}
\]

Here both physical imaginary heights are at least 7/8 and at most 8/7, while the S-image height is at least 36/41. Thus the exact gap comes from checking the saved spectrum, not from the small relative residual in (1).

## Analytic bound

The proof specializes the [tensor interpolation estimate](../uniform-crossing-control/interpolation.md) to this finite spectrum. It uses its actual thermal sum \(P_\mu(u)\), avoiding the much larger generic thermal-cap majorant.

For independent complexified x and y, put \(p=y-ix\), \(q=y+ix\), and define

\[
\begin{aligned}
A(p,q)&=e^{\pi a(p+q)}(1-e^{-2\pi p})(1-e^{-2\pi q})
+\sum d_{E,J}e^{-\pi p(E+J)-\pi q(E-J)},\\
C(x,y)&=A(p,q)-(pq)^{-1/2}A(1/p,1/q).
\end{aligned}
\]

The square roots are principal branches on the right half-plane. On real physical coordinates, \(C=R/\sqrt y\). Finite support makes each exponential sum entire; the right-half-plane bounds below keep the reciprocal factors and square-root branches holomorphic.

Divide the rectangle into four equal x intervals and sixteen equal y intervals. A tile has center \((x_0,y_0)\), half-widths \(h_x=1/64\), \(h_y=1/128\), and closed Bernstein ellipses with both parameters \(\rho=2\). Thus \(A_\rho=5/4\), \(B_\rho=3/4\). Define

\[
\begin{aligned}
d&=y_0-\tfrac54h_y-\tfrac34h_x,&
D&=y_0+\tfrac54h_y+\tfrac34h_x,\\
Q&=|x_0|+\tfrac54h_x+\tfrac34h_y,&
Y&=y_0+\tfrac54h_y,\\
L&=\max\{0,|x_0|-\tfrac54h_x-\tfrac34h_y\},&
d'&=\min\left\{\frac d{d^2+Q^2},\frac D{D^2+Q^2}\right\}.
\end{aligned}
\]

Both p and q have real part in \([d,D]\), and their imaginary parts have absolute value between L and Q. All tiles have \(d,d'>0\). An upper bound for their reciprocal real parts is

\[
U=\max_{r\in[d,D]}\frac r{r^2+L^2}.
\]

The verifier evaluates this maximum exactly from the two rational endpoint values, also including \(1/(2L)\) when \(L>0\) and \(L\in[d,D]\). The latter is the only possible interior maximum. It follows that

\[
d'\le\operatorname{Re}(1/p),\operatorname{Re}(1/q)\le U,
\qquad |(pq)^{-1/2}|\le1/d.
\]

Positivity and \(E\pm J\ge0\) now give the computable complex bound

\[
|C|\le B=
 e^{2\pi aY}(1+e^{-2\pi d})^2+P_\mu(d)
+\frac1d\left[e^{2\pi aU}(1+e^{-2\pi d'})^2+P_\mu(d')\right].
\tag{3}
\]

Every term uses the exact finite spectrum and is enclosed by Arb arithmetic.

## Denominator bound

For a tile \([x_-,x_+]\times[y_-,y_+]\), put

\[
u_S=\min\left\{
\frac{y_-}{x_+^2+y_-^2},
\frac{y_+}{x_+^2+y_+^2}
\right\}.
\]

The S-image height is at least \(u_S\): it decreases with increasing nonnegative x, and the only stationary point as a function of y is a maximum. Since f in (2) is increasing on \((0,\infty)\),

\[
V_a(z)\ge f(y_-),\qquad V_a(-1/z)\ge f(u_S).
\]

Therefore either displayed quantity is a lower bound for the maximum vacuum denominator. The implementation selects the larger one using rigorous interval comparison; if the comparison is undecided, their average is still a safe lower bound. Call the resulting positive bound W₀.

No holomorphic extension of the maximum denominator is assumed. The interpolation concerns the analytic function C divided by the constant W₀ on each tile; the physical denominator is used only in the final real inequality.

## Interpolation certificate

At the \(33\times33\) tensor Chebyshev–Lobatto points of each tile, the verifier evaluates \(C/W_0\) directly using 256-bit Arb. The endpoint-weighted DCT-I computes interval enclosures of every coefficient \(c_{jk}\) of the degree-32 tensor interpolant. Since \(|T_j|\le1\) on the real interval,

\[
\|I_{32,32}(C/W_0)\|_\infty
\le\sum_{j,k=0}^{32}|c_{jk}|.
\]

The analytic coefficient-tail estimate from the interpolation theorem gives

\[
\left\|C/W_0-I_{32,32}(C/W_0)\right\|_\infty
\le32(B/W_0)2^{-32}.
\]

Combining these inequalities proves the following bound on every tile:

\[
\frac{|R(z)|}{\max(V_a(z),V_a(-1/z))}
\le\sqrt{y_+}
\left[\sum_{j,k=0}^{32}|c_{jk}|+32(B/W_0)2^{-32}\right].
\tag{4}
\]

The saved certificate records every tile's exact geometry, vacuum floor, complex bound, coefficient sum, remainder, and final enclosure. All 64 tile bounds are strictly below \(10^{-3}\). The largest is enclosed around

\[
0.00070094309764915178192200863226776466,
\]

on \([3/32,1/8]\times[7/8,57/64]\), proving (1). Its principal contribution is the conservative analytic remainder; no claim is made that the true residual attains this upper bound.

There are 69,696 node evaluations including shared tile boundaries. The original candidate was not fitted to this tensor grid. Sample fitting, positivity discovery, and optimizer status play no role in the verifier.

## Replay

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/local-uniform-certificate/certify.py
```

The full default run took approximately 23 seconds in the current environment. The [independent review](review.md) checks the interpolation proof and exact implementation, with a separate higher-precision replay.
