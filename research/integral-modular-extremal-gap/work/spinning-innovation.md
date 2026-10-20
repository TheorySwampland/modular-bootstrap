# A finite angular band with all radial orders

The radial sampling theorem extends to every fixed finite angular band of the physical crossing space. It allows arbitrarily high radial Laguerre order and uses derivative samples on only $d+1$ fixed integer-spin rows when the angular degree is at most $2d$. The actual cumulative-rounding source, summed over **all** spin rows, has a finite norm on this whole space.

Every fixed integer row of an actual input has the required exponentially dense quantiles after any fixed positive Lorentz smoothing. Thus the selected-row hypotheses are available for every finite $d$ at one fixed charge. Their onset energy and frame constant are not uniform in $d$. The altered polar vacuum remains a separate source, so this result does not restore the canonical vacuum or complete the nonlinear construction.

There is a substantive reason to retain the source rather than merely improve an ambient frame constant: the full Fourier-odd space has exact nulls on every integer-spin row. Angular truncations of an explicit null force ambient frame constants to grow at least exponentially with $d$, while the true rowwise source annihilates the limiting null. The all-angular problem is consequently a source estimate on the quotient by these trace nulls.

The [entry](../ENTRY.md) was read in full. This note develops the [radial physical innovation](physical-innovation.md), using the same actual-input estimates and the [movable cascade](movable-cascade.md) source convention. The finite angular extension was developed with the delegated `polar_lift` analysis. No separate review of the unchanged radial result was undertaken.

## Physical angular sector

Use momentum coordinates

$$
p=\sqrt{E+J},\qquad q=\sqrt{E-J},\qquad
E=\frac{p^2+q^2}{2},\quad J=\frac{p^2-q^2}{2}.
\tag{1}
$$

The Fourier convention is $e^{-2\pi i(p,q)\cdot(\xi,\eta)}$. Finite physical $S$-crossing tests are exactly the Fourier-odd polynomials times $e^{-\pi(p^2+q^2)}$ that are even in each momentum variable. To see this, derivatives of the chiral Gaussian at $p_{\rm temp}=q_{\rm temp}=1$ span all such polynomial Gaussians. Applying $I-\mathcal F$ gives their crossing tests; on the Fourier-odd part it is multiplication by $2$. The normalization factor in the reduced partition function only changes the derivative basis by a triangular transformation.

Put $p=r\cos\theta$, $q=r\sin\theta$. For $\ell\ge0$, let

$$
\mathscr H_\ell(E,J)
=\operatorname{Re}(p+iq)^{2\ell}
=(2E)^\ell T_\ell(J/E),
\tag{2}
$$

where $T_\ell$ is a Chebyshev polynomial. The right side extends polynomially to all $(E,J)$; it is homogeneous of degree $\ell$. The angular sector $\mathcal V_d$ consists of the finite physical tests

$$
f(E,J)=\sum_{\ell=0}^d\mathscr H_\ell(E,J)h_\ell(E).
\tag{3}
$$

The functions $h_\ell$ are finite combinations

$$
h_\ell(E)=e^{-2\pi E}
\sum_{\substack{n\ge0\\n+\ell\ {\rm odd}}}
c_{\ell n}L_n^{2\ell}(4\pi E).
\tag{4}
$$

Here and below every sum in a finite test has finite support. No bound on $n$ is imposed.

The harmonic Fourier identity identifies $h_\ell(|x|^2/2)$ as a radial Fourier eigenfunction in dimension

$$
D_\ell=4\ell+2,
\qquad
\mathcal F_{D_\ell}h_\ell=(-1)^{\ell+1}h_\ell.
\tag{5}
$$

The factor $(-1)^\ell$ from the degree-$2\ell$ harmonic is the reason for the parity condition in (4).

For a direct normalization check, the harmonic Gaussian identity is

$$
\mathcal F_2\!\left[
\mathscr H_\ell(p,q)e^{-\pi z(p^2+q^2)}
\right]
=(-1)^\ell z^{-2\ell-1}
\mathscr H_\ell(\xi,\eta)e^{-\pi(\xi^2+\eta^2)/z}.
$$

The factor $z^{-2\ell-1}$ is exactly the radial Gaussian factor in dimension $4\ell+2$. Differentiation in $z$, or the associated Laguerre generating function, proves (5) for the finite tests above.

Equivalently, write

$$
f(E,J)=\sum_{j=0}^d J^j b_j(E).
\tag{6}
$$

The harmonic and monomial coefficients are related by homogeneous triangular transformations

$$
b_j(E)=\sum_{\ell\ge j}c_{\ell j}E^{\ell-j}h_\ell(E),
\qquad
h_\ell(E)=\sum_{j\ge\ell}d_{\ell j}E^{j-\ell}b_j(E).
\tag{7}
$$

Terms of the wrong parity are zero. All constants in (7) depend only on $d$.

## A norm independent of radial order

For $L\ge0$, define

$$
B_h(L)=\sum_{\ell=0}^d
\int_L^\infty E^{2\ell+4}|h_\ell'(E)|^2\,dE,
\qquad
B_b(L)=\sum_{j=0}^d
\int_L^\infty E^{2j+4}|b_j'(E)|^2\,dE.
\tag{8}
$$

Use $B_h=B_h(0)$ and $B_b=B_b(0)$.

**Lemma 1.** For every $\ell$,

$$
\int_0^\infty E^{2\ell+2}|h_\ell''|^2\,dE
=16\pi^4\int_0^\infty E^{2\ell+2}|h_\ell|^2\,dE
\le
\frac{64\pi^4}{(2\ell+3)^2}
\int_0^\infty E^{2\ell+4}|h_\ell'|^2\,dE.
\tag{9}
$$

Moreover,

$$
C_d^{-1}B_h(L)\le B_b(L)\le C_d B_h(L)
\qquad(L\ge0)
\tag{10}
$$

for a finite $C_d$ independent of radial order and $L$.

To prove (9), put $g=h_\ell'$ and use the radial Laplacian in dimension $4\ell+2$:

$$
\Delta h_\ell=2\bigl[Eg'+(2\ell+1)g\bigr].
$$

Plancherel and (5) give

$$
\int_0^\infty E^{2\ell}
|Eg'+(2\ell+1)g|^2\,dE
=16\pi^4\int_0^\infty E^{2\ell+2}|h_\ell|^2\,dE.
$$

The cross term cancels the $|g|^2$ term exactly after integration by parts. Weighted Hardy gives the last inequality in (9). More generally,

$$
\int_L^\infty E^p|u(E)|^2\,dE
\le\frac4{(p+1)^2}
\int_L^\infty E^{p+2}|u'(E)|^2\,dE
\qquad(p>-1),
\tag{11}
$$

for the decaying functions here. The boundary term at $L$ has the favorable negative sign. Differentiate both transformations (7) and apply (11) with $p=2\ell+2$ or $p=2j+2$. This proves both directions of (10), including their uniformity in $L$.

## A frame on finitely many rows

Fix $d+1$ distinct integer spins $J_0,\ldots,J_d$. On each selected row let $x_{r,i}$ be a strictly increasing sequence of distinct tail energies tending to infinity, and let $A_{r,i}>0$ be the derivative weights. Write

$$
h_{r,i}=x_{r,i+1}-x_{r,i},
\qquad
w_{r,i}^{(d)}
=\int_{x_{r,i}}^{x_{r,i+1}}E^{2d+4}\,dE.
\tag{12}
$$

Coincident unit nodes on the same row contribute to $A_{r,i}$ through multiplicity and squared movement scale, but do not create new mesh points.

**Theorem 2.** Suppose that for some $C,\lambda>0$ and $c>\sqrt2\pi$,

$$
h_{r,i}\le Ce^{-c\sqrt{x_{r,i}}},
\qquad
A_{r,i}\ge\lambda w_{r,i}^{(d)}
\tag{13}
$$

eventually on every selected row. Then there is a finite constant $K_d$, independent of radial Laguerre order, such that

$$
\boxed{\quad
B_h\le K_d
\sum_{r=0}^d\sum_i
A_{r,i}\left|\partial_E f(x_{r,i},J_r)\right|^2
\qquad(f\in\mathcal V_d).
\quad}
\tag{14}
$$

The constant can depend on $d$, the selected rows, the specified node tails, and their weights. No uniformity in $d$ or effective numerical bound is claimed.

### Tail estimate

Let $g_r(E)=\partial_E f(E,J_r)$. The fixed Vandermonde matrix $(J_r^j)_{r,j=0}^d$ recovers the $b_j'$ from the $g_r$. Thus, for large $L$,

$$
B_h(L)\le C_{d,J}
\sum_{r=0}^d\int_L^\infty E^{2d+4}|g_r(E)|^2\,dE.
\tag{15}
$$

There is also the curvature estimate

$$
\sum_{r=0}^d\int_1^\infty E^2|g_r'(E)|^2\,dE
\le C_{d,J}B_h.
\tag{16}
$$

Indeed, differentiating (7) twice expresses each $b_j''$ as a sum of

$$
E^{\ell-j}h_\ell'',\qquad
E^{\ell-j-1}h_\ell',\qquad
E^{\ell-j-2}h_\ell.
$$

On $E\ge1$, after multiplication by $E^2$ in the squared norm, the first type is bounded by (9). The second is bounded by $B_h$. The third is bounded by (11) and $B_h$. Terms with zero differentiation coefficients are omitted. The fixed factors $J_r^j$ change only the constant.

For each mesh cell, the elementary interpolation estimate gives

$$
\begin{aligned}
\int_{x_i}^{x_{i+1}}E^{2d+4}|g(E)|^2\,dE
&\le2w_i^{(d)}|g(x_i)|^2\\
&\quad+\frac{2h_iw_i^{(d)}}{x_i^2}
\int_{x_i}^{x_{i+1}}E^2|g'(E)|^2\,dE.
\end{aligned}
\tag{17}
$$

Since $h_iw_i^{(d)}/x_i^2\le C_d x_i^{2d+2}h_i^2$ eventually, (13)–(17) imply

$$
B_h(L)
\le C_{d,J,\lambda}
\sum_{\substack{r,i\\x_{r,i}\ge L-o(1)}}
A_{r,i}|g_r(x_{r,i})|^2
+C_{d,J}L^{2d+2}e^{-2c\sqrt L}B_h.
\tag{18}
$$

The finitely many boundary cells only modify constants.

### Compactness and uniqueness

Suppose (14) failed. Normalize a sequence by $B_h=1$ while its sample sums tend to zero. Equation (18) makes its derivative norms tight at infinity. At zero, (9) and the ordinary $H^1([1,2])$ bound imply

$$
|h_\ell'(E)|
\le C_\ell(1+E^{-\ell-1/2}),
\qquad 0<E\le1.
\tag{19}
$$

Hence

$$
\int_0^\epsilon E^{2\ell+4}|h_\ell'(E)|^2\,dE
\le C_\ell\epsilon^4.
\tag{20}
$$

Local $H^1$ compactness of the derivatives, (18), and (20) give a subsequence converging strongly in the norm $B_h$ to a limit with $B_h=1$. The selected derivative samples all vanish in this limit.

Recover $h_\ell(E)=-\int_E^\infty h_\ell'(t)\,dt$. At infinity this yields

$$
E^{2\ell}|h_\ell(E)|^2\le C_\ell E^{-3}.
\tag{21}
$$

Near zero, $h_0$ is uniformly bounded; for $\ell\ge1$, (19) gives $h_\ell(E)=O(E^{1/2-\ell})$. Thus $E^{2\ell}|h_\ell(E)|^2=O(E)$ there. These are integrable majorants for the radial $L^2$ measure in dimension $4\ell+2$. The Fourier eigenrelation (5) therefore passes to the limit.

Using its zero samples in (18) gives

$$
B_h(L)\le C_{d,J}L^{2d+2}e^{-2c\sqrt L}.
\tag{22}
$$

Another Cauchy–Schwarz estimate then yields

$$
|h_\ell(E)|
\le C_{d,J,\ell}
E^{d-\ell-1/2}e^{-c\sqrt E}
\qquad(E\ \hbox{large}).
\tag{23}
$$

Let $b=c/\sqrt2$. In its own dimension $4\ell+2$, each radial function $h_\ell(|x|^2/2)$ is integrable with weight $e^{b'|x|}$ for every $b'<b$. The Fourier eigenrelation consequently extends

$$
z\longmapsto h_\ell(z^2/2)
$$

to a bounded holomorphic function on every strip $|\operatorname{Im}z|<s<b/(2\pi)$. Its derivative is bounded on each slightly narrower strip.

For each selected spin, the function

$$
G_r(z)=f(z^2/2,J_r)
=\sum_{\ell\le d}\mathscr H_\ell(z^2/2,J_r)
h_\ell(z^2/2)
\tag{24}
$$

is therefore holomorphic and polynomially bounded on such strips. Divide $G_r'$ by $(z+iA)^{2d+2}$ with $A>s$ to make it bounded without changing any real zero.

The sample zeros of $G_r'$ lie at $z_{r,i}=\sqrt{2x_{r,i}}$. The mesh in (13) supplies at least a constant times $R e^{bR}$ distinct zeros in each sufficiently large interval $[R,R+1]$. The strip Blaschke condition requires

$$
\sum_i e^{-\pi z_{r,i}/(2s)}<\infty
\tag{25}
$$

unless the bounded analytic function vanishes identically. As in the radial proof, choose

$$
\frac{\pi}{2b}<s<\frac{b}{2\pi},
$$

which is possible because $c>\sqrt2\pi$. The zero density contradicts (25). Hence every $G_r'$ vanishes identically. Decay along the real axis makes each $G_r$ zero. The $d+1$ distinct row values then force all $b_j$ to vanish by Vandermonde inversion, contradicting $B_h=1$. This proves Theorem 2.

## The actual source includes every spin row

Let $\nu$ be a positive real spectrum with integer spin, purity $E\ge|J|$, and positive gap $g_*$. In each row let $Q^0$ be its cumulative floor rounding. Define the row cumulative discrepancy on the whole real line by

$$
H_J(E)=Q^0_J((-\infty,E])-\nu_J((-\infty,E]).
\tag{26}
$$

Then $|H_J|\le1$ and $H_J(E)=0$ below $\max(g_*,|J|)$. Distributional integration by parts gives

$$
\langle f,Q^0-\nu\rangle
=-\sum_J\int_0^\infty
H_J(E)\partial_E f(E,J)\,dE.
\tag{27}
$$

An atom at the lower endpoint is included in the distributional derivative of $H_J$. Thus (27) has no missing spin-edge boundary term. The Gaussian decay and the bounds below justify summation and integration.

Using (6), put

$$
M_j(E)=\sum_{|J|\le E}J^jH_J(E).
$$

For every $j\ge0$,

$$
|M_j(E)|\le(2E+1)E^j.
\tag{28}
$$

In particular, the sum in (27) is over all spin rows, not just the rows used for derivative reserve. Cauchy–Schwarz gives the explicit source bound

$$
\boxed{\quad
|\langle f,Q^0-\nu\rangle|
\le
\sqrt{(d+1)C_H(g_*)}\,\sqrt{B_b}
\le C_d\sqrt{(d+1)C_H(g_*)}\,\sqrt{B_h},
\quad}
\tag{29}
$$

where

$$
C_H(g_*)=
\int_{g_*}^\infty\frac{(2E+1)^2}{E^4}\,dE
=\frac4{g_*}+\frac2{g_*^2}+\frac1{3g_*^3}.
\tag{30}
$$

Combining (14) and (29) gives a finite all-radial-order source estimate on $\mathcal V_d$:

$$
|\langle f,Q^0-\nu\rangle|^2
\le C_d^2(d+1)C_H(g_*)K_d
\sum_{r,i}A_{r,i}
|\partial_Ef(x_{r,i},J_r)|^2.
\tag{31}
$$

If $\nu$ has the desired canonical vacuum and is exactly modular, its physical crossing equations identify the left side with the full physical defect of $Q^0$ on this angular band, including that vacuum. Consequently all finite source norms in this band remain bounded as the radial derivative order grows without bound.

Finite modifications of the initial spectrum in a compact positive-energy region preserve finiteness of this estimate. More generally, (19)–(21) and $|\mathscr H_\ell(E,J)|\le(2E)^\ell$ on the pure cone imply

$$
\sup_{E\ge|J|}|f(E,J)|\le C_d\sqrt{B_h}.
\tag{32}
$$

Thus a compact finite signed source on the nonnegative pure cone, including a threshold atom, is also continuous in this norm. Negative-energy polar sources are not covered by (32).

## Availability for the actual boosted input

Fix one charge $a\ge4$ and an exactly modular positive input with gap at least $\kappa a$, $\kappa>0$. For **every fixed integer** $J$, [spectral input](spectral-input.md), equation (30), is uniform in the row extractor $J$. At zero frequency its error is at most

$$
\operatorname{poly}(y^{-1})
\exp\left[2\pi a\left(y+\frac1{4y}\right)\right].
\tag{33}
$$

The positive reference density in [augmented reserve](augmented-reserve.md), equation (15), has fixed-row rate $4\pi\sqrt a\,\sqrt E$. Thus

$$
\log P_{\nu,J}(y)
=\frac{2\pi a}{y}+O(\log(1/y)),
\qquad y\downarrow0,
\tag{34}
$$

and the constant-feature Chernoff argument gives

$$
\lim_{X\to\infty}
\frac{\log\nu_J([\alpha X,\beta X])}{\sqrt X}
=4\pi\sqrt{a\beta}
\quad(0<\alpha<\beta).
\tag{35}
$$

This is the fixed-row argument written out in [physical innovation](physical-innovation.md), equations (43)–(45). It uses no determinant subsequence. The restriction $|J|\le a/2$ from a different near-$a$ finite reserve is not used: here $E\to\infty$ at arbitrary fixed $J$. The onset threshold need not be uniform as $J$ grows.

Let $w$ be an even continuous probability density supported on $[-T,T]$, positive for $|t|<T$, with fixed $T>0$. Write $j=|J|>0$, output energy $E=j\cosh r$, and source energy $e=j\cosh u$. The exact density formula from [edge transfer](edge-transfer.md), equation (1), is

$$
\rho_{w,J}(E)
=\frac1{2\sqrt{E^2-j^2}}
\int\left[
w\left(\frac{u-r}{2}\right)
+w\left(\frac{u+r}{2}\right)
\right]\,d\nu_J(e).
\tag{36}
$$

For $r>2T$ the second term vanishes. The source interval of the first term has endpoints

$$
j\cosh(r\pm2T)
=Ee^{\pm2T}(1+o(1)).
\tag{37}
$$

The prefactor is $(2E)^{-1}(1+o(1))$. For an upper bound use the cumulative row count up to $j\cosh(r+2T)$. For a lower bound restrict $u-r$ to a fixed compact interval strictly inside $(0,2T)$ where $w$ has a positive minimum, apply (35) to a proportional energy window inside that interval, and then let its upper endpoint approach $2T$. This proves

$$
\boxed{\quad
\lim_{E\to\infty}
\frac{\log\rho_{w,J}(E)}{\sqrt E}
=4\pi\sqrt a\,e^T
\quad\hbox{for every fixed integer }J.
\quad}
\tag{38}
$$

The scalar formula and the same rate were proved in physical innovation, equations (46)–(47).

For any fixed finite row set, take the maximum of its finitely many onset thresholds. Each row's continuous tail then has a lower density $e^{c\sqrt E}$ for every

$$
\sqrt2\pi<c<4\pi\sqrt a\,e^T.
\tag{39}
$$

Its unit quantiles are distinct and have mesh bounded by a constant times $e^{-c\sqrt E}$. On fixed rows their movement scale can be $1/2$ eventually, while the polynomial cell weights in (12) tend to zero. Thus both hypotheses of Theorem 2 hold for every fixed $d$ after boosting, at this same fixed charge.

This proves a frame and a source estimate for rounding the boosted positive measure, including all radial orders in each finite angular band. The full boosted solution carries a boosted polar vacuum. Replacing it by a canonical single vacuum contributes an additional polar source, which the estimate above does not control. No bounded-shift restoration of that polar source is asserted.

## Why the all-angular limit needs the trace quotient

There is an explicit nonzero ambient trace null. Set

$$
F_1(E,J)=e^{-2\pi E}\sin(2\pi J),
\qquad
F_2(E,J)=e^{-\pi E}\sin(\pi J).
$$

Direct Fourier transformation of the two complex Gaussians gives

$$
\mathcal F F_1=-\frac1{\sqrt2}F_2,
\qquad
\mathcal F F_2=-\sqrt2F_1.
$$

Therefore

$$
F_{\rm null}=F_1+\frac1{\sqrt2}F_2
\tag{40}
$$

is Fourier odd and even in each momentum variable. But

$$
F_{\rm null}(E,J)
=\partial_EF_{\rm null}(E,J)=0
\qquad(J\in\mathbb Z).
\tag{41}
$$

Thus derivative samples on integer-spin rows cannot control a nondegenerate ambient norm on the full completed Fourier-odd space. The actual bounded-CDF source also annihilates (40), so this fact does not obstruct a source estimate on the quotient by row-trace nulls.

The failure of a uniform ambient frame can already be seen through the finite angular bands. Let $P_d$ retain angular harmonics of degree at most $2d$ and put $F_d=P_dF_{\rm null}$. Angular projection commutes with Fourier transformation. The degree-$2$ harmonic of (40) is nonzero, so

$$
B_h(F_d)\ge b_0>0
\qquad(d\ge1).
\tag{42}
$$

Suppose the node weights have all-temperature summability, as they do for multiplicities times bounded squared movement scales. For every

$$
0<\eta<\frac12\operatorname{arsinh}(1),
\qquad
\beta=\pi\bigl(1-\sinh(2\eta)\bigr)>0,
$$

the angular functions in (40) are bounded on $|\operatorname{Im}\theta|\le\eta$ by a constant times $e^{-\beta E}$. Their radial derivatives have the same bound. Angular Fourier coefficients therefore decay as $e^{-2\eta\ell}e^{-\beta E}$. Since $|T_\ell(z)|\le1$ and $|T_\ell'(z)|\le\ell^2$ for $|z|\le1$, on a positive-gap spectrum

$$
|\partial_E(F_{\rm null}-F_d)(E,J)|
\le C_{\eta,g_*}(d+1)^2
e^{-2\eta d}e^{-\beta E}
\qquad(E\ge\max(g_*,|J|)).
\tag{43}
$$

Combining (41) with all-temperature summability gives

$$
\sum_i m_i s_i^2|\partial_EF_d(E_i,J_i)|^2
\le C_{\eta,Q,g_*}(d+1)^4e^{-4\eta d}.
\tag{44}
$$

The functions $F_d$ belong to the completion of $\mathcal V_d$ relevant to (14). One direct justification uses the even Hermite generating function

$$
\sum_{n\ge0}e^{-\pi p^2}L_n^{-1/2}(2\pi p^2)t^n
=(1-t)^{-1/2}
\exp\left[-\pi p^2\frac{1+t}{1-t}\right].
\tag{45}
$$

For the Gaussian parameters in (40), $|t|=1/\sqrt5<1$ in each coordinate. Truncating their tensor expansions converges with a strictly Gaussian majorant for the function and its energy derivative. Fourier-odd projection and then $P_d$ produce finite tests in $\mathcal V_d$ converging in $B_h$ and in the derivative sample norm. Thus an inequality for the finite tests passes to $F_d$.

Equations (42) and (44) show that even a frame using **all** nodes must have best constant at least

$$
K_d\ge c_{\eta,Q,g_*}(d+1)^{-4}e^{4\eta d}.
\tag{46}
$$

In particular,

$$
\liminf_{d\to\infty}\frac{\log K_d}{d}
\ge2\operatorname{arsinh}(1).
\tag{47}
$$

This is a specific limitation of ambient norm estimates, rather than an inference from poor finite Gram conditioning. For the same family, the true source obeys

$$
\langle F_d,Q-\nu\rangle
=-\langle F_{\rm null}-F_d,Q-\nu\rangle,
\tag{48}
$$

because both measures have integer spin. Its decay consequently retains the trace cancellation that the separate estimate through $B_h$ discards.

## Remaining construction

The new theorem handles all radial orders at every fixed finite angular degree, with an actual all-row rounding source and a reserve on finitely many fixed spin rows. It also establishes that those reserve rows are available after boosting at one fixed charge.

To reach an exact integral modular spectrum, the next estimate must control the actual source uniformly through increasing angular degree **after quotienting the trace nulls**, rather than seek a uniform ambient frame forbidden by (47). Quantitative smallness and nonlinear movement control are additionally needed. A canonical-vacuum application also requires an exactly modular positive input with that same vacuum and the selected-row mesh, or a separate justified treatment of the polar restoration.

No extremal-gap bound or exact fixed-charge integral construction follows from this note alone.
