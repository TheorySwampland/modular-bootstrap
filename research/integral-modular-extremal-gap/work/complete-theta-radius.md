# Complete theta comparison at every primary radius

The complete odd theta field has the same radial Poisson comparison as its first factor. Its higher factors have alternating cut charges, but their sum remains positive throughout a fixed small-nome disk. This extends the positive contact measure of [complete-theta-contact.md](complete-theta-contact.md) from its reference circle to the entire primary interval \(0<r\le1/128\), including the reflected contour angles.

The measure here remains the limiting uncut boundary measure. The successor [physical theorem](complete-theta-physical.md) supplies an admissible positive-width approximation, its stationary reward, complete vacuum and real-phase conditions at a fixed strict point, giving $\gamma_{\mathbb R}<.11631457$. This note supplies its underlying radial comparison.

The [entry](../ENTRY.md) was read in full. The proof extends the exact Green-kernel argument of [theta-background-field.md](theta-background-field.md). Only the new rational constants below were evaluated; no old numerical certificate was executed.

## Complete negative-axis charge

For \(0<r\le1/4\), use the principal square root and define

\[
H_r(z)=\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log|1+r^jz^{j/2}|,\qquad |z|\le1.
\tag{1}
\]

The series is locally normally convergent off the negative axis and continuous across it. Each factor is zero-free in the disk. On \(z=-x\), \(0<x<1\), the upward minus downward normal derivative of the complete sum is

\[
\frac1x S(r\sqrt x),\qquad
S(s)=\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\frac{j(-1)^{(j-1)/2}s^j}{1+s^{2j}}.
\tag{2}
\]

In particular, the higher factors are not individually subharmonic. Their signed sum is positive: for \(0<s\le1/4\),

\[
\begin{aligned}
S(s)
&\ge \frac{s}{1+s^2}
-\sum_{\substack{j\ge3\\j\ {\rm odd}}}js^j\\
&=\frac{s}{1+s^2}
-\frac{s^3(3-s^2)}{(1-s^2)^2}\\
&\ge\left(\frac{16}{17}-\frac{16}{75}\right)s>0.
\end{aligned}
\tag{3}
\]

Also \(|S(s)|\le2s\). The flux through a circle of radius \(\epsilon\) is \(O(\sqrt\epsilon)\), so there is no point charge at zero. Consequently \(H_r\) is subharmonic, with positive Riesz measure

\[
d\lambda_r(-x)=\frac{S(r\sqrt x)}{2\pi x}\,dx .
\tag{4}
\]

Let \(\widehat H_r\) be its harmonic boundary extension. Green's formula gives

\[
\widehat H_r(z)-H_r(z)
=\int_0^1
\log\left|\frac{1+xz}{z+x}\right|
\frac{S(r\sqrt x)}{2\pi x}\,dx .
\tag{5}
\]

For \(z=\xi e^{i\phi}\), each Green kernel has its angular minimum at \(\phi=0\). The positive density in (4) therefore retains that minimum after integration.

## Poisson comparison

Write the complete folded field as

\[
\mathcal B_r(\phi)
=H_r(1)-H_r(e^{i\phi})
=\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log\frac{1+r^j}{|1+r^je^{ij\phi/2}|},
\qquad -\pi\le\phi\le\pi,
\tag{6}
\]

with periodic continuation for Poisson convolution. This notation uses the elliptic nome \(r\); the contact note writes the same function as \(\mathcal B_t\), with \(t=r^2\).

Subtracting (5) at \(\xi e^{i\phi}\) and at \(\xi\) proves the exact comparison

\[
\boxed{
P_\xi\mathcal B_r(\phi)-P_\xi\mathcal B_r(0)
\le \mathcal B_{r\sqrt\xi}(\phi),
\qquad 0\le\xi\le1.
}
\tag{7}
\]

Every term of (6) increases with \(r\). More precisely, if \(c=\cos(j\phi/2)\) and \(a=r^j\), then

\[
\partial_r\log\frac{1+r^j}{|1+r^je^{ij\phi/2}|}
=jr^{j-1}\frac{(1-c)(1-a)}
{(1+a)(1+2ac+a^2)}\ge0.
\tag{8}
\]

Thus, for \(0<y\le r\le R<1\), the first factor alone supplies

\[
\mathcal B_r(\phi)-\mathcal B_y(\phi)
\ge (1-\cos(\phi/2))(r-y)\frac{1-R}{(1+R)^3}.
\tag{9}
\]

## Complete contact measure

Take the positive measure \(\nu_0\) from [the contact theorem](complete-theta-contact.md), with

\[
0<t\le\frac1{20000},\quad
\frac3{10}\le m\le\frac8{25},\quad
A=\frac{\sqrt t}{(1+\sqrt t)^2},
\quad \|f\|_{1/2}<\frac{41}{10}A<\frac{41}{1400}.
\tag{10}
\]

Let \(n\) be its positive-half mass. Its complete root-map coefficients are
\(a_k=2\sum_l b_{kl}t^l M_l(f)\), with
\(|M_l(f)|\le m\|f\|_{1/2}/4\).
The external circular field is
\(\mathcal B_{\sqrt t}(\phi)-\sum_k a_kt^k(1-\cos k\phi)\).
The contact theorem proves that its equilibrium deficit is even, zero on the contact arc and increasing outside it. Therefore the accepted Poisson comparison for that deficit applies.

For \(r^2\le t\), set \(\xi=r^2/t\). Equation (7) bounds its background convolution by \(\mathcal B_r\), and every root-map harmonic cancels exactly. For \(r^2\ge t\), put \(\xi=t/r^2\) and \(y=t/r\). Equation (7) instead gives \(\mathcal B_y\). The remaining root-map increment is bounded by

\[
\begin{aligned}
\left|\sum_{k\ge1}a_k(r^{2k}-y^{2k})(1-\cos k\phi)\right|
&\le \frac8R(1-\cos(\phi/2))(r-y)
\sum_{k\ge1}k^3|a_k|R^{2k}.
\end{aligned}
\tag{11}
\]

The needed outer inequality holds uniformly at \(R=1/128\). For completeness, the coefficient majorant is

\[
A_{\rm c}(q,w)
=\frac{100(100q)(100w)}{(1-100q)(1-100w)}.
\]

At \(q=R^2\), \(w=t\), use \(100q<1/160\), \(100w\le1/200\). For \(0\le i\le3\), its Euler derivatives \(A_i=(q\partial_q)^iA_{\rm c}\) are at most

\[
100\frac{x(1+4x+x^2)}{(1-x)^4}\frac{y}{1-y}
<\frac1{300},
\qquad x=\frac1{160},\quad y=\frac1{200}.
\]

The complete logarithmic coefficient sum consequently satisfies

\[
\begin{aligned}
L_{30}(R^2,t)
&=\sum_{k,l\ge1}k^3b_{kl}R^{2k}t^l\\
&<\frac1{299}+\frac3{299^2}+\frac2{299^3}
<\frac1{290}.
\end{aligned}
\tag{12}
\]

All bounds are for the full infinite series. By (10),

\[
\boxed{
\frac8R\sum_{k\ge1}k^3|a_k|R^{2k}
\le1024\,\frac m2\|f\|_{1/2}L_{30}(R^2,t)
<\frac1{60}
<\frac9{10}<\frac{1-R}{(1+R)^3}.
}
\tag{13}
\]

Equation (9) therefore absorbs (11). Both radial cases give the complete root-potential increment at most \(\mathcal B_r(\phi)\).

For any scaling \(Q>0\), the root mass is \(N=Qn\). The exact theta phase identity now proves

\[
\boxed{
\mathcal E_{Q\nu_0}(r,\phi)
\le-[2+48Qn-Q]\,\mathcal B_r(\phi),
\quad 0<r\le\frac1{128},\quad |\phi|\le\pi.
}
\tag{14}
\]

In particular \(Q(1-48n)<2\) gives strict primary damping throughout this interval. Since \(\mathcal B_r\ge r(1+r)^{-2}(1-\cos(\phi/2))\), it has the same quantitative cusp form needed by the established physical transfer.

## Reflected contour

The folded field suffices for the full angular contour. To retain the actual higher odd-factor angles, put \(\psi=\phi/2\in[-\pi/2,\pi/2]\). The difference of the two possible square-root branches is

\[
\begin{aligned}
&\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log\frac{|1+r^je^{ij\psi}|}{|1-r^je^{ij\psi}|}\\
&\qquad=2\sum_{\substack{\ell\ge1\\\ell\ {\rm odd}}}
\frac{\sigma_1(\ell)}{\ell}r^\ell\cos(\ell\psi).
\end{aligned}
\tag{15}
\]

For odd \(\ell\), \(|\cos(\ell\psi)|\le\ell\cos\psi\), while
\(\sigma_1(\ell)\le\ell^2\). Also, for \(r\le1/4\),

\[
\sum_{\ell\ge3}\ell^2r^\ell
=\frac{r^3(9-11r+4r^2)}{(1-r)^3}
\le\frac{26}{27}r.
\tag{16}
\]

Thus (15) is at least \(2r\cos\psi/27\ge0\). Replacing the principal square root by its negative can only increase the complete background decrement. The root contribution depends on \(q\) and is unchanged by conjugate reflection. Therefore (14) also bounds the reflected angles, using their corresponding folded angle. No separately folded replacement of any higher odd factor was made.

## Scope

At a mass-calibrated parameter of [the adjoint construction](full-modular-adjoint.md), the exact reward identity gives \(R_0=c(1-48n)\). Scaling by \(Q=\kappa b/R_0\) changes the strict condition in (14) to \(\kappa b<2c\). The primary side of this limiting contact construction is therefore controlled on every required radius, rather than only on the reference circle.

This is not yet a physical exclusion at that threshold. The contact measure meets the real root, and its integrated one-sided stationary reward includes the central Poisson contribution. A positive central cut and an inward radial displacement must preserve that reward with the correct order of limits. A proof that these operations preserve strict damping, together with complete vacuum and real-phase estimates and finite positive approximation, remains necessary. The established upper bound \(0.11631552\) is unchanged.
