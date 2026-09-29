# Signed atomic deformation down to the pure gap

## Result

The sigma deformation of [real-gap-deformation](../real-gap-deformation/REPORT.md) extends to the parameter range

\[
-\frac14\le s<0,\qquad
b_s=\frac{13}{12}+\frac s3\in[1,13/12).
\tag{1}
\]

It retains the absolute thermal bound for every fixed \(a>0\); there is no additional lower threshold on \(a\). Combining this extension with the reviewed nonnegative-parameter construction gives the following statement.

**Theorem.** For every real \(b\ge1\), there is a nonzero real signed, locally finite atomic homogeneous modular kernel

\[
\mathcal F_b(\tau)=\sqrt y\,\Theta_b(\tau,-\bar\tau),
\qquad
\Theta_b(\tau,-\bar\tau)
=\sum_{E,J}d_b(E,J)e^{-2\pi yE+2\pi ixJ},
\tag{2}
\]

with full \(S,T\) invariance and

\[
\begin{gathered}
E\in b+\frac13\mathbb Z_{\ge0},\qquad
J\in\mathbb Z,\qquad E\ge |J|+b-1,\\
d_b(E,-J)=-d_b(E,J),\qquad
d_b(b,1)=1,\quad d_b(b,-1)=-1.
\end{gathered}
\tag{3}
\]

Its exact gap is \(b\), and its scalar sector vanishes. Its absolute thermal sum is finite for every \(t>0\). For every fixed \(a>0\) and \(b\ge1\), some finite \(D_{a,b}\) satisfies

\[
P_{\mathrm{abs},b}(t)
:=\sum_{E,J}|d_b(E,J)|e^{-2\pi tE}
\le D_{a,b}\,t^{-1}e^{2\pi a/t}
\qquad(t>0).
\tag{4}
\]

The lower endpoint \(b=1\) is the smallest possible gap for any nonzero pure atomic kernel with integer spin and zero scalar sector: every support point then has \(|J|\ge1\), hence \(E\ge1\). The construction attains that endpoint on the purity boundary.

These are signed real homogeneous directions. They do not have a vacuum or positive integer multiplicities and are not demonstrated differences of positive target spectra. No conclusion about \(\kappa_*\) follows.

## Branch and spectral support

Use the reviewed constants and functions

\[
\begin{gathered}
\Lambda=\mathbb Z+e^{\pi i/3}\mathbb Z,\qquad
K=\frac{2\pi}{\sqrt3},\qquad A>0,\\
Q=e^{2\pi i\tau/6},\qquad
W=e^{2\pi iw/6},\qquad z(\tau)=\mathcal U(Q)=AQ+O(Q^7),\\
\Phi(z,v)=\sigma_\Lambda(z)\sigma_\Lambda(v)e^{-Kzv},\\
B(Q)=\frac{\sigma_\Lambda(\mathcal U(Q))}{AQ},
\qquad L(Q)=\log B(Q),\qquad L(0)=0.
\end{gathered}
\tag{5}
\]

The committed covering theorem gives \(z(\mathbb H)=\mathbb C\setminus\Lambda\). Consequently \(B\) is a nonvanishing holomorphic unit on the full disk and its normalized logarithm exists globally. The sigma normalization, its quasi-periods, and the covering input are detailed and independently reviewed in [the preceding report](../real-gap-deformation/REPORT.md); no new sigma identity is assumed here.

For any real \(s\), including negative \(s\), define

\[
\begin{aligned}
C_s(Q,W)
&=\exp\{s[L(Q)+L(W)-K\mathcal U(Q)\mathcal U(W)]\},\\
D_s(\tau,w)
&=\exp\left(\frac{2\pi i s}{6}(\tau+w)\right)C_s(Q,W),\\
\Theta_s(\tau,w)
&=\eta(\tau)\eta(w)G(z(\tau),z(w))D_s(\tau,w).
\end{aligned}
\tag{6}
\]

Here \(G\) is the fixed normalized odd sixfold kernel from the preceding construction. The logarithm in (5) is unchanged; (6) uses no principal-branch choice on a punctured disk. The unit \(C_s\) remains holomorphic, real in its Taylor coefficients, symmetric in \(Q,W\), and invariant under \((Q,W)\mapsto(e^{\pi i/3}Q,e^{-\pi i/3}W)\).

On the physical slice, \(D_s=A^{-2s}\Phi(z,\bar z)^s>0\). Since \(\Phi(z,\bar z)>0\), taking a negative real power preserves its exact modular invariance. The same holomorphic uniqueness argument as before extends this equality to the paired transformations on \(\mathbb H^2\). Moreover, for independent variables,

\[
|D_s(\tau,w)|
=A^{-2s}|\Phi(z(\tau),z(w))|^s.
\tag{7}
\]

The genuine bidisk expansion and its labels are therefore

\[
\begin{gathered}
\Theta_s(\tau,w)
=q_\tau^{\alpha_s}q_w^{\alpha_s}
\sum_{r,\ell\ge0}h^{(s)}_{r,\ell}Q^rW^\ell,
\qquad \alpha_s=\frac1{24}+\frac s6,\\
h^{(s)}_{r,\ell}\in\mathbb R,\qquad
h^{(s)}_{r,\ell}=-h^{(s)}_{\ell,r},\qquad
h^{(s)}_{r,\ell}=0\ \text{unless }r-\ell\in6\mathbb Z,\\
E=\frac1{12}+\frac s3+\frac{r+\ell}{6},
\qquad J=\frac{r-\ell}{6}.
\end{gathered}
\tag{8}
\]

Its first nonzero homogeneous part is still \(Q^6-W^6\), because \(C_s(0,0)=1\). For \(s\ge-1/4\), \(\alpha_s\ge0\), so the chiral energies are nonnegative and
\(E-|J|\ge1/12+s/3=b_s-1\ge0\).
All the support, gap, reality, spin, and scalar statements in (3) follow exactly from (8). Local finiteness and all-temperature absolute convergence follow from the holomorphic bidisk series and Cauchy's estimate. At \(s=-1/4\), \(\alpha_s=0\), which is allowed: the leading atoms lie at \((E,J)=(1,\pm1)\) on the pure boundary.

## Cusp lower bound

Define the nonnegative torus function

\[
\mathcal T(z)=|\sigma_\Lambda(z)|e^{-K|z|^2/2}.
\tag{9}
\]

Sigma quasi-periodicity makes \(\mathcal T\) lattice-periodic, and its rotation law makes it invariant under \(z\mapsto e^{\pi i/3}z\). Therefore \(\mathcal T(z(\tau))\) is a positive modular-invariant function on \(\mathbb H\): the \(S\) action is \(z\mapsto1-z\), and the \(T\) action is the indicated rotation.

Let \(\tau'=X+iY\) lie in the standard closed fundamental domain. At its cusp,

\[
\mathcal T(z(X+iY))
=A e^{-\pi Y/3}
\left(1+O(e^{-2\pi Y/3})\right),
\qquad Y\longrightarrow\infty,
\tag{10}
\]

uniformly in \(|X|\le1/2\). Indeed \(|Q|=e^{-\pi Y/3}\), \(z=AQ+O(Q^7)\), \(\sigma_\Lambda(z)=z+O(z^3)\), and \(e^{-K|z|^2/2}=1+O(|Q|^2)\). Positivity and continuity on the remaining compact part of the fundamental domain then give a constant \(c>0\) such that

\[
\mathcal T(z(\tau'))\ge c e^{-\pi Y/3}
\qquad(\tau'\text{ in the standard domain}).
\tag{11}
\]

For any \(\tau=x+iy\), choose \(\gamma\in\mathrm{SL}_2(\mathbb Z)\) taking it to this domain. If the bottom row of \(\gamma\) is \((c_0,d_0)\), then

\[
Y=\frac{y}{|c_0\tau+d_0|^2}
\le\max(y,1/y).
\tag{12}
\]

For \(c_0=0\), \(Y=y\); otherwise \(|c_0\tau+d_0|^2\ge c_0^2y^2\ge y^2\). In particular \(Y\le1/y\) when \(0<y\le1\).
Existence of such a reduction needs no estimate beyond the usual modular fundamental-domain argument: choose a primitive pair minimizing the nonzero lattice length \(|c_0\tau+d_0|\), then translate the image into \(|X|\le1/2\); maximality of its height forces \(|\tau'|\ge1\).

Using (11) alone would introduce an unnecessary exponential cost for negative powers. The eta factor cancels that cost in precisely the pure parameter range.

## Eta cancellation

The eta transformation law and its cusp product give

\[
|\eta(\tau)|
=\left(\frac Yy\right)^{1/4}|\eta(\tau')|
\le C\left(\frac Yy\right)^{1/4}e^{-\pi Y/12}.
\tag{13}
\]

The upper constant is uniform on the standard domain, since \(Y\ge\sqrt3/2\) and the absolute product \(\prod_{n\ge1}(1+e^{-2\pi nY})\) is uniformly bounded.

Write \(r_s=|s|\in(0,1/4]\). Modular invariance of \(\mathcal T(z(\tau))\) and (11)–(13) give

\[
|\eta(\tau)|\,\mathcal T(z(\tau))^{-r_s}
\le C_{r_s}y^{-1/4}Y^{1/4}
\exp\left[-\pi Y\left(\frac1{12}-\frac{r_s}{3}\right)\right].
\tag{14}
\]

If \(r_s<1/4\), the function of \(Y\) on the right is bounded. If \(r_s=1/4\), the exponential equals one and (12) bounds \(Y^{1/4}\le y^{-1/4}\) for \(0<y\le1\). Consequently

\[
|\eta(\tau)|\,\mathcal T(z(\tau))^{-r_s}
\le
\begin{cases}
C_{r_s}y^{-1/4},&0<r_s<1/4,\\
C y^{-1/2},&r_s=1/4,
\end{cases}
\qquad 0<y\le1.
\tag{15}
\]

For independent \(z,v\), the exact identity

\[
|\Phi(z,v)|
=\mathcal T(z)\mathcal T(v)
\exp\left(\frac K2|z-\bar v|^2\right)
\ge\mathcal T(z)\mathcal T(v)
\tag{16}
\]

allows (15) to be applied separately to the two eta factors. In particular, at independent heights \(y_1,y_2\), equations (6)–(7) imply

\[
|\Theta_s(\tau,w)|
\le A^{2r_s}|G(z(\tau),z(w))|
\prod_{u\in\{\tau,w\}}
\left[|\eta(u)|\mathcal T(z(u))^{-r_s}\right].
\tag{17}
\]

The retained eta decay is the essential difference from a bound on \(D_s\) alone.

## Absolute coefficient estimate

The fixed kernel obeys

\[
|G(z,v)|\le C\exp\{C(1+|z|^2+|v|^2)\},
\qquad
|z(x+iy)|\le C(1+\log(1/y))
\tag{18}
\]

on a strip of width six, as proved in the original construction. On the outer bidisk
\(|Q|=|W|=e^{-\pi t/6}\), both heights are \(t/2\). Equations (15), (17), and (18) yield

\[
\sup|\Theta_s|
\le
\begin{cases}
\mathcal C_s t^{-1/2}\exp\{\mathcal C_s(1+\log^2(1/t))\},
&-1/4<s<0,\\
C t^{-1}\exp\{C(1+\log^2(1/t))\},
&s=-1/4,
\end{cases}
\quad 0<t\le1.
\tag{19}
\]

Dividing out \(q_\tau^{\alpha_s}q_w^{\alpha_s}\) in (8) costs the bounded factor \(e^{2\pi\alpha_st}\). Cauchy's estimate from this outer radius to the thermal radius \(e^{-\pi t/3}\) costs at most
\((1-e^{-\pi t/6})^{-2}=O(t^{-2})\). Therefore

\[
P_{\mathrm{abs},b_s}(t)
\le
\begin{cases}
\mathcal C_s t^{-5/2}\exp\{\mathcal C_s(1+\log^2(1/t))\},
&-1/4<s<0,\\
C t^{-3}\exp\{C(1+\log^2(1/t))\},
&s=-1/4.
\end{cases}
\tag{20}
\]

At \(t\ge1\), the exact gap gives

\[
P_{\mathrm{abs},b_s}(t)
\le P_{\mathrm{abs},b_s}(1)e^{-2\pi b_s(t-1)}.
\tag{21}
\]

Since \(\log^2(1/t)=o(1/t)\), (20)–(21) prove (4) for every fixed \(a>0\), including the endpoint \(b_s=1\). The constants need not be uniform as \(s\to-1/4\), and the estimate does not assert such uniformity.

## Scope and review

The theorem covers every real pure scalar-free gap \(b\ge1\). The endpoint attains the elementary support lower bound, not an extremum for the positive-vacuum optimization problem. The original signed leading pair and the lack of established integrality remain unchanged limitations.

An irrational \(b\) gives an irrational energy offset. A theorem assuming rational energy phases therefore has a different hypothesis, while a theorem additionally assuming integer coefficients is not contradicted even at rational \(b\). There is no assertion of positivity, integer or rational coefficients, a vacuum, or a specified separation rank.

The only new estimate is the lower sigma bound combined with the eta cusp factor; the branch, spectral support, and modularity reuse the reviewed preceding construction. An independent read-only derivation check passed the cusp normalization, modular height bound, eta cancellation, both polynomial losses, and endpoint purity. The root agent's complete-file [review](review.md) passed, and the central-charge-rigidity agent independently read and approved the complete report. This note changes no frozen earlier report.
