# Source comparison in an anisotropic trace norm

An exponential weight retaining both chiral square roots gives a useful charge-dependent comparison between the entire physical crossing space and its observable tail. The complete shaped inverse bounds the squared frame constant by

$$
\exp\!\left[
4\pi A\sqrt\kappa
\bigl(\sqrt{4\kappa+\theta^2}-\theta\bigr)+o(A)
\right].
$$

High-order local interpolation transfers this exponent to actual integer nodes when sufficiently dense clusters are available throughout the shaped exterior. Cumulative-floor rounding above the gap $\kappa A$ has dual norm at most $\exp[-\pi\theta\sqrt{2\kappa}\,A+o(A)]$. These bounds put pure rounding inside the simultaneous nonlinear correction radius if

$$
\kappa<\frac{1+4\sqrt2}{32}\theta^2.
$$

The additional assumption is substantial: the available clusters must start at a cutoff proportional to $A$. The eventual density theorem for a fixed canonical background does not yet give this uniform onset. The complete canonical initialization and edge-redistribution source must also be controlled. Thus this note proves a conditional quantitative mechanism and a source-dependent finite-prefix criterion, not a new integral gap bound.

The [entry](../ENTRY.md) was reread in full. The inputs are the differentiated canonical reproducer in [trace quotient](trace-quotient.md), the complete column estimate in [shaped inverse](shaped-inverse.md), and the actual edge construction in [canonical background](canonical-background.md). The `polar_lift` helper supplied the continuous observation estimate and its shaped optimization. The analytic source interpolation and high-order discrete transfer below are new deductions. No numerical experiment or independent review was performed.

## Norm and analytic radius

Fix $s>6$, $\theta>0$, and $A\ge1$. Write

$$
\begin{aligned}
\gamma&=2\pi\sqrt A,\\
S_J(E)&=\sqrt{E+J}+\sqrt{E-J},\\
W_J(E)&=(1+E)^s e^{\theta\gamma S_J(E)},\\
\mathcal B(f)&=\sum_{J\in\mathbb Z}\int_{|J|}^{\infty}
W_J(E)|g_J(E)|^2\,dE,
\qquad g_J=\partial_E f(\,\cdot\,,J).
\end{aligned}
\tag{1}
$$

All tests are finite real combinations of physical crossing derivatives, taken modulo the exact integer-spin trace null space. Their completion in $\sqrt{\mathcal B}$ is $\mathcal H_W$. A finite physical test has an exponential-polynomial representative, so (1) is finite. Real and imaginary angular equations are included in the real space.

Eliminating $f$ from the differentiated reproducer gives

$$
g_{J'}(E')
=\sum_J\int_{|J|}^{\infty}
\mathcal K_{J',J}(E',t)g_J(t)\,dt,
\qquad
\mathcal K_{J',J}(E',t)
=\int_{|J|}^{t}
\partial_{E'}Q_{J,J'}(E,E')\,d\omega_J(E).
\tag{2}
$$

Here $d\omega_J=dE/\sqrt{E^2-J^2}$. The differentiated kernel is regular at the physical input edges; its arithmetic constant and scalar threshold coefficient have disappeared.

For $x\ge0$ and $|\delta|\le R$,

$$
|\operatorname{Im}\sqrt{x+\delta}|\le\sqrt R.
\tag{3}
$$

The entire derivative identity
$(\cos(c\sqrt z))'=-(c^2/2)\operatorname{sinc}(c\sqrt z)$ and
$|\operatorname{sinc}z|\le e^{|\operatorname{Im}z|}$ therefore imply

$$
\begin{aligned}
|\partial_{E'}Q_{J,J'}(E,E'+\delta)|
&\le C_1E\,e^{2\pi\sqrt R\,S_J(E)},\\
|\mathcal K_{J',J}(E'+\delta,t)|
&\le C_1t\,e^{2\pi\sqrt R\,S_J(t)},
\qquad C_1=\frac{4\pi^4}{3}.
\end{aligned}
\tag{4}
$$

These bounds hold around every real physical input $(E',J')$, including a spin threshold. The second line uses monotonicity of $S_J$ and
$\int_{|J|}^t E\,d\omega_J(E)=\sqrt{t^2-J^2}\le t$.

If

$$
0<R<\frac{\theta^2A}{4},
\tag{5}
$$

define the finite constant

$$
C_R^2
=C_1^2\sum_J\int_{|J|}^{\infty}
\frac{t^2}{(1+t)^s}
e^{-(\theta\gamma-4\pi\sqrt R)S_J(t)}\,dt.
\tag{6}
$$

Cauchy--Schwarz in (2) proves a holomorphic continuation to every such disk, with

$$
\sup_{|\delta|\le R}
|g_{J'}(E'+\delta)|\le C_R\sqrt{\mathcal B(f)},
\qquad
|g_{J'}^{(n)}(E')|
\le n!C_RR^{-n}\sqrt{\mathcal B(f)}.
\tag{7}
$$

The first inequality can be taken on a slightly smaller closed disk if desired. For a fixed fraction
$R=\xi\theta^2A/4$, $0<\xi<1$, the constants in (6) grow at most polynomially in $A$; in fact they are bounded for $A\ge1$ with $\theta,\xi,s$ fixed. Thus every fixed derivative order has a subexponential, uniformly all-spin bound. The isotropic weight using only the edge action $\theta\gamma\sqrt{2E}$ would give the smaller radius $\theta^2A/8$ by this argument.

There is also the charge-independent curvature estimate

$$
\|g'\|_\infty\le L_s\sqrt{\mathcal B(f)},
\qquad
L_s=C_2
\left[\int_0^\infty
\frac{(2t+1)t^4}{(1+t)^s}\,dt\right]^{1/2},
\quad C_2=\frac{32\pi^8}{135}.
\tag{8}
$$

It follows from $W_J(E)\ge(1+E)^s$ and the polynomial reproducer bound. All these evaluations extend continuously to $\mathcal H_W$.

## Edge source and available weight

Use the notation of [canonical background](canonical-background.md): $\beta<\gamma$, $\Delta=\gamma-\beta$, $r_j=\sqrt{2j}$, and an edge interval of width

$$
h_j=H_Ne^{-\Delta r_j}.
\tag{9}
$$

The signed replacement error $\delta_J$ has zero energy moments through degree $N$ and obeys

$$
\|\delta_J\|_{\rm TV}
\le C_Nj^{-1/2}e^{(\beta-\Delta/2)r_j}.
\tag{10}
$$

The exponential weight improves the Taylor estimate while leaving $s$ fixed. To see this, fix integers $M>N$ and put

$$
\alpha=\frac{2(M-N)}{2M+1}<1.
\tag{11}
$$

The one-sided interpolation inequality on a unit physical row interval, together with a global bound for $g^{(M)}$, gives

$$
|g^{(N)}_J(E)|
\le C_{A,N,M}W_J(E)^{-\alpha/2}
\sqrt{\mathcal B(f)}.
\tag{12}
$$

For completeness, the relevant inequality is

$$
|u^{(N)}(0)|
\le C_{M,N}
\left(
\|u\|_{L^2(0,1)}^{\alpha}
\|u^{(M)}\|_\infty^{1-\alpha}
+\|u\|_{L^2(0,1)}
\right).
\tag{13}
$$

It follows by bounding a degree-$(M-1)$ Taylor polynomial on a short interval and optimizing that interval's length. The bounded-interval remainder covers the case in which the optimizing length exceeds one. Apply it on $[E,E+1]$; monotonicity of $W_J$ bounds the local $L^2$ norm by $W_J(E)^{-1/2}\sqrt{\mathcal B}$. Equation (7), or the real differentiated reproducer, supplies the other factor. No regularity of the weight at $E=|J|$ is needed.

Taylor's formula using the matched moments, (9), (10), and (12) yields

$$
|\delta_J(f)|
\le C_{A,N,M}j^{-1/2}(1+j)^{-s\alpha/2}
e^{-\lambda r_j}\sqrt{\mathcal B(f)},
\qquad
\lambda=
\left(N+\frac32\right)\Delta-\beta
+\frac{\theta\alpha\gamma}{2}.
\tag{14}
$$

Consequently the high-spin source belongs to $\mathcal H_W^*$, and its norm tends to zero when its starting spin tends to infinity, whenever

$$
\left(N+\frac32\right)\Delta
>\beta-\frac{\theta\alpha\gamma}{2}.
\tag{15}
$$

One may choose $\alpha$ arbitrarily close to one by increasing $M$. Near $\beta/\gamma=1$, the required moment degree is approximately halved relative to the polynomial-norm criterion. The trace exponent $s$ need not increase with $N$, since the exponential weight controls every fixed derivative.

The retained ordinary density on a replaced edge interval is at least

$$
c_Nj^{-1/2}
\exp\!\left(\frac{\gamma+\beta}{\sqrt2}\sqrt j\right).
\tag{16}
$$

For macro-cells of width $e^{-c\sqrt E}$, the aggregate squared movement capacity divided by the weight integral has the edge exponential rate

$$
\frac{\gamma+\beta}{\sqrt2}
-\theta\gamma\sqrt2-2c.
\tag{17}
$$

Thus a strict positive edge reserve is available when

$$
\theta\gamma\sqrt2+2c<\frac{\gamma+\beta}{\sqrt2}.
\tag{18}
$$

This uses clusters in the upper part of a macro-cell, where each allowed movement is at least a fixed fraction of the cell width. It includes a cell starting exactly at the spin edge. Using individual quantile cells would not justify (17).

Equations (15) and (18) are compatible. They are fixed-background tail statements; they do not bound the charge dependence of the first usable cell. In particular, (18) alone does not verify the uniform onset required in the discrete theorem below.

## Continuous observation from the shaped exterior

Put $B=\kappa A$, with fixed $\kappa>0$, and let

$$
\begin{aligned}
\Omega_B&=\{(E,J):E\ge|J|,\ S_J(E)\le2\sqrt B\},\\
\mathcal B_{\rm ext}(f)
&=\sum_J\int_{\{E:(E,J)\notin\Omega_B\}}
W_J(E)|g_J(E)|^2\,dE.
\end{aligned}
\tag{19}
$$

For $|J|\le2B$, the row endpoint is
$\tau_J=B+J^2/(4B)$; the remaining rows lie entirely in the exterior.

**Continuous observation theorem.** For every fixed $\kappa,\theta,s$ as above and every $\varepsilon>0$, all sufficiently large $A$ satisfy

$$
\mathcal B(f)
\le C_\varepsilon
\exp[(k(\kappa,\theta)+\varepsilon)A]\,
\mathcal B_{\rm ext}(f)
\tag{20}
$$

for every physical test, where

$$
k(\kappa,\theta)
=4\pi\sqrt\kappa
\left(\sqrt{4\kappa+\theta^2}-\theta\right).
\tag{21}
$$

The input is exactly the complete column estimate (28) of [shaped inverse](shaped-inverse.md), including its uniformity in all exterior output energies and spins. No background measure is required for this theorem.

To prove it, use the shaped completion of an interior point $x=(E,J)$. Its band measure is exactly $\delta_x$, its scalar threshold coefficient is zero, and its exterior density is

$$
K_B(y;x)=R(y;x)+\mathcal N_B(y;x).
\tag{22}
$$

Since the completed measure has no polar source, every physical crossing test obeys

$$
f(x)=-\int_{\Omega_B^c}K_B(y;x)f(y)\,d\omega(y).
\tag{23}
$$

There is no separate $f(0,0)$ term. The subtraction of the normalized threshold anchor is essential for this identity.

For each fixed $q>4\pi$, the complete-column estimate gives, on a fixed bounded scaled complex input domain,

$$
|\mathcal N_B(e,j;z,J)|
\le P(B,e)
\exp\!\left[q\sqrt B\operatorname{Re}\sqrt{\tau_J-z}+o(B)\right].
\tag{24}
$$

Its output polynomial is uniform in $j$. The raw term has its physical polynomial bound and, for $|z-E|\le r$, has the sufficient complex bound

$$
|R(e,j;z,J)|
\le P(B,e)e^{2\pi\sqrt r\,S_j(e)}.
\tag{25}
$$

Scalar rank factors are retained in (25). For fixed positive $r/B$, their prefactors are polynomial in $A$.

Every exterior row is a terminal interval. Recovering
$f(e,j)=-\int_e^\infty g_j(t)\,dt$ and applying weighted Cauchy--Schwarz therefore gives, for any fixed polynomial output factor,

$$
\int_{\Omega_B^c}P(B,e)|f(e,j)|\,d\omega
\le P_1(A)e^{-\theta\gamma\sqrt B}
\sqrt{\mathcal B_{\rm ext}(f)}.
\tag{26}
$$

One can prove (26) directly by reversing the two energy integrals. The integrated $d\omega$ singularity at a spin edge is finite; its resulting factor is polynomial in $t$ and $A$ because exterior energies are at least $B$. The remaining integral has squared exponential factor $e^{-\theta\gamma S_j(t)}$, whose exterior minimum is $e^{-2\theta\gamma\sqrt B}$. Row counting and the remaining Laplace integral cost only polynomial factors. Similarly, if $4\pi\sqrt r<\theta\gamma$, inserting the extra exponential in (25) replaces the factor in (26) by
$e^{-(\theta\gamma-4\pi\sqrt r)\sqrt B}$.

Take $r=\epsilon B$ for a sufficiently small fixed $\epsilon>0$. Apply (23) on the circle $|z-E|=r$, then Cauchy's inequality to the entire physical function $f$. Equations (24)--(26) give, uniformly in $\Omega_B$,

$$
|g_J(E)|
\le P_\epsilon(A)
\exp\!\left[
q\sqrt B\sqrt{\tau_J-E+r}
-\theta\gamma\sqrt B
+O(\sqrt\epsilon B)+o(B)
\right]
\sqrt{\mathcal B_{\rm ext}(f)}.
\tag{27}
$$

The scalar column has an explicit square-root branch, but the pairing in (23) equals the entire function $f$. Continue the identity on both consistent banks of the scalar cut and use its limiting bounds on the circle. Cauchy's inequality is applied to $f$, not to a scalar rank term in isolation. This also covers $E=0$.

The leading exponent can be optimized exactly. For an interior physical point put

$$
z=\frac{\sqrt{E+J}+\sqrt{E-J}}{2\sqrt B},
\qquad
d=\frac{\sqrt{E+J}-\sqrt{E-J}}{2\sqrt B}.
\tag{28}
$$

Then $0\le z\le1$, $|d|\le z$, and

$$
\frac{\tau_J-E}{B}
=(1-z^2)(1-d^2)\le1-z^2.
\tag{29}
$$

After multiplying the square of (27) by $W_J(E)$, the amplitude exponent before squaring is bounded, up to $O(\sqrt\epsilon B)+o(B)$, by

$$
qB\sqrt{1-z^2}+\theta\gamma\sqrt B(z-1).
\tag{30}
$$

Its maximum on $0\le z\le1$ is

$$
\sqrt{q^2B^2+\theta^2\gamma^2B}
-\theta\gamma\sqrt B.
\tag{31}
$$

The interior energy length, number of rows, and polynomial weight have polynomial size. First take $A\to\infty$ with $q,\epsilon$ fixed, then let $\epsilon\downarrow0$ and $q\downarrow4\pi$. Squaring (31), in the sense of doubling its logarithmic exponent, proves (20)--(21). No uniform bound in physical derivative order was lost.

## Transfer to actual integer nodes

The following is an explicit additional hypothesis about a family of actual rounded spectra as $A\to\infty$. It is stronger than eventual density for each fixed $A$.

Fix $u>0$. Partition every exterior row in (19) into consecutive macro-cells $I=[\ell,\ell+h_I]$ with

$$
h_I=e^{-u\sqrt{A\ell}},
\qquad
W_I=\int_IW_J(E)\,dE.
\tag{32}
$$

For any fixed integer $n$, assume that every such cell has $n$ disjoint node clusters lying in its upper half, of widths and mutual separations comparable to $h_I$ with constants depending only on $n$. Let actual integer multiplicities be $m_i\ge1$, and let

$$
s_i=\frac12\min\{1,x_i-g,x_i-|J_i|\},
\qquad g=\kappa A.
\tag{33}
$$

Assume the raw capacity of each cluster $C_{I,k}$ satisfies

$$
A_{I,k}:=\sum_{i\in C_{I,k}}m_i s_i^2
\ge\frac{W_I}{n}.
\tag{34}
$$

Only the finite value of $n$ selected below is needed. The exterior starts at or above $g$, so the first-cell clusters have strictly positive movement scales even on the gap or spin boundary.

Normalize the sample weights inside a cluster by

$$
a_i=\frac{W_I}{nA_{I,k}}m_i s_i^2,
\qquad
S(f)=\sum_i a_i|g_{J_i}(x_i)|^2.
\tag{35}
$$

Then $a_i\le m_i s_i^2\le m_i/4$, and the total weight in a cell is $W_I$.

**Discrete observation theorem.** Under (32)--(34), the weights can be chosen so that

$$
\mathcal B(f)\le
\exp[(k(\kappa,\theta)+o(1))A]S(f)
\tag{36}
$$

uniformly over the entire physical crossing space. The sampling map is also bounded above for each $A$, and its upper constant can be taken subexponential in $A$.

To prove the lower bound, select one node from each cluster with probability proportional to $m_i s_i^2$. Every selected $n$-tuple has separation at least $c_nh_I$. Its Lagrange interpolation polynomial has uniformly bounded rescaled coefficients. For $E\in I$,

$$
|g_J(E)|^2
\le C_n\sum_{k=1}^n|g_J(y_k)|^2
+C_nh_I^{2n}\|g_J^{(n)}\|_{\infty,I}^2.
\tag{37}
$$

Averaging over the independent selections and integrating against $W_J$ gives

$$
\mathcal B_{\rm ext}(f)
\le C_n S(f)
+C_nD_n(A)^2
\left(\sum_IW_Ih_I^{2n}\right)\mathcal B(f),
\tag{38}
$$

where $\|g^{(n)}\|_\infty\le D_n(A)\sqrt{\mathcal B}$ and
$D_n(A)=e^{o(A)}$ by (7). These are fixed-order interpolation constants; $n$ does not depend on the physical test.

Since $S_J(E)\le2\sqrt E$ and every exterior energy is at least $B=\kappa A$,

$$
\sum_IW_Ih_I^{2n}
\le
\exp\!\left[
-(2nu-4\pi\theta)\sqrt\kappa\,A+o(A)
\right]
\tag{39}
$$

whenever $2nu>4\pi\theta$. More explicitly, the sum is bounded by a polynomial in $A$ times

$$
\int_B^\infty(2E+1)(1+E)^s
e^{-(2nu-4\pi\theta)\sqrt{AE}}\,dE.
\tag{40}
$$

Cellwise variation changes only a bounded or subexponential factor. Choose a fixed $n$ sufficiently large that

$$
(2nu-4\pi\theta)\sqrt\kappa>k(\kappa,\theta).
\tag{41}
$$

Combine (20) with (38); the last term is then absorbable for all sufficiently large $A$. This proves (36) with exactly the same leading exponent as continuous observation. A first-derivative quadrature estimate would not suffice when $\theta$ is close to its density limit.

For the upper bound, a polynomial approximation on one cell gives, for every $x_i\in I$,

$$
|g_J(x_i)|^2
\le\frac{C_n}{h_I}\int_I|g_J(E)|^2\,dE
+C_nh_I^{2n}\|g_J^{(n)}\|_{\infty,I}^2.
\tag{42}
$$

This follows by projecting onto polynomials of degree $n-1$, applying their finite-dimensional point-evaluation bound after rescaling, and estimating the Taylor remainder. The ratio of the largest and smallest $W_J$ in a cell is bounded for large $A$, uniformly even at a spin opening: the square-root variation is at most $2\sqrt{h_I}$. Multiply (42) by $a_i$, sum, and use (39). Thus the analysis map $Tf=(\sqrt{a_i}g_{J_i}(x_i))_i$ is bounded above and below on $\mathcal H_W$.

An ordinary density lower bound can supply (34). In a separated cluster in the upper half of a cell, the cumulative-floor count is its continuous mass with an error bounded by a fixed constant, and $s_i\ge c_nh_I$. Hence

$$
A_{I,k}\ge c_n\,\rho_{\min,I}h_I^3
\tag{43}
$$

once its mass is large. Comparing with $W_I\asymp W_J(\ell)h_I$ gives the familiar condition $\rho_{\min,I}h_I^2\gg W_J(\ell)$. Equation (18) is exactly the worst edge exponential reserve for this calculation. Dividing into a fixed number $n$ of clusters changes only constants.

For a charge-dependent family with $\beta/\gamma=b$ fixed and $c=u\sqrt A$, (18) becomes

$$
0<u<\frac{\pi}{\sqrt2}(1+b-2\theta).
\tag{44}
$$

Thus the edge rate permits $\theta<(1+b)/2$. The actual background theorem still has a starting threshold depending on $A$ and on the input spectrum. It does not establish (34) on the entire shaped exterior with endpoint $B=\kappa A$. This is the outstanding density-onset assumption in (36).

## Pure rounding versus the nonlinear radius

Let $\bar\nu$ be a positive real measure supported in the physical cone with gap at least $g=\kappa A$, and let $Q$ be its cumulative-floor quantization row by row. Its exact rowwise CDF discrepancy

$$
H_J(E)=(Q_J-\bar\nu_J)([|J|,E])
\tag{45}
$$

vanishes below the gap and satisfies $|H_J(E)|\le1$. Stieltjes integration by parts, including all endpoint atoms, proves

$$
(Q-\bar\nu)(f)=-\sum_J\int H_J(E)g_J(E)\,dE.
\tag{46}
$$

Consequently its actual source obeys

$$
\begin{aligned}
\|Q-\bar\nu\|_{\mathcal H_W^*}^2
&\le
\sum_J\int_{\max(g,|J|)}^\infty W_J(E)^{-1}\,dE\\
&\le
\int_g^\infty(2E+1)(1+E)^{-s}
e^{-\theta\gamma\sqrt{2E}}\,dE.
\end{aligned}
\tag{47}
$$

In particular,

$$
\|Q-\bar\nu\|_{\mathcal H_W^*}
\le \exp[-d(\kappa,\theta)A+o(A)],
\qquad
d(\kappa,\theta)=\pi\theta\sqrt{2\kappa}.
\tag{48}
$$

For the node weights in (35), the local nonlinear proof of [trace quotient](trace-quotient.md) applies verbatim: its second derivative constant is bounded by $L_s$ from (8), and $a_i\le m_i/4$. If $K_A$ is the lower frame constant, it suffices that the total source norm be at most

$$
\min\left\{
\frac1{4\sqrt{K_A}},\,
\frac1{2L_sK_A}
\right\}.
\tag{49}
$$

Combining (36) and (48), pure cumulative rounding meets (49) for all sufficiently large $A$ whenever $k(\kappa,\theta)<d(\kappa,\theta)$. The exact simplification is

$$
\boxed{\quad
\kappa<\frac{1+4\sqrt2}{32}\theta^2.
\quad}
\tag{50}
$$

Indeed, cancel $\pi\sqrt\kappa$ from the inequality and square
$\sqrt{4\kappa+\theta^2}<\theta(1+\sqrt2/4)$.
The coefficient in (50) is approximately $0.2080267$. For $\kappa=0.142351$ it requires $\theta>0.8272$. Even the limiting edge cap $b>1/\sqrt2$ permits $\theta$ up to $(1+1/\sqrt2)/2\approx0.85355$, leaving a nonempty parameter interval.

This is an all-order, all-angular-order comparison. It uses the actual bounded CDF source and actual motion capacities. It does not assert that $\bar\nu$ has the desired exact modular vacuum. For a canonical approximate background, its initialization and edge error must be added to (46). That complete source has not yet been shown to satisfy (49), and the uniform-onset hypothesis remains unproved.

## A source-dependent finite-prefix criterion

A compact physical-cone source can be much cheaper to correct than the worst-case bound $\sqrt K\|\eta\|_{\mathcal H_W^*}$. The row-mass-preserving initialization in [canonical initialization](canonical-initialization.md) gives a useful form of this source:

$$
\eta(f)=-\sum_J\int H_J(E)g_J(E)\,dE,
\tag{51}
$$

where finitely many $H_J$ are nonzero and each is compactly supported. Its exact coefficients can retain cancellations.

For one such interval on row $J$, choose a physical center $x_J$, a source radius $r_J$, an analytic radius $R_J$, and $n_J$ distinct interpolation anchors $y_{J,k}$ satisfying

$$
\begin{aligned}
\operatorname{supp}H_J&\subset[x_J-r_J,x_J+r_J],\\
|y_{J,k}-x_J|&\le d_J,\\
r_J+2d_J&<R_J<\frac{\theta^2A}{4}.
\end{aligned}
\tag{52}
$$

If a source row needs several intervals, split its integral into finitely many pieces and apply the same argument to each. Let $\ell_{J,k}$ be the Lagrange polynomials of the anchors. Define the actual coefficients

$$
b_{J,k}=-\int H_J(E)\ell_{J,k}(E)\,dE.
\tag{53}
$$

The contour remainder and (7) give

$$
\left|
\eta(f)-\sum_{J,k}b_{J,k}g_J(y_{J,k})
\right|
\le\epsilon_{\rm an}\sqrt{\mathcal B(f)},
\tag{54}
$$

with

$$
\epsilon_{\rm an}
\le
\sum_J C_{R_J}\|H_J\|_1
\frac{R_J}{R_J-r_J}
\left(\frac{r_J+d_J}{R_J-d_J}\right)^{n_J}.
\tag{55}
$$

To derive (55), write the interpolation remainder as the contour integral of
$g(z)\omega(E)/[(z-E)\omega(z)]$. On $|z-x_J|=R_J$, its product ratio is at most
$[(r_J+d_J)/(R_J-d_J)]^{n_J}$. The inequality in (52) makes that ratio strictly less than one.

Around each anchor choose a finite cluster of actual integer nodes on the same row, disjoint from the other selected clusters, with $|x_i-y_{J,k}|\le h_{J,k}$. Retain its full raw weight $a_i=m_i s_i^2$, and write

$$
A_{J,k}=\sum_{i\in C_{J,k}}a_i>0.
\tag{56}
$$

This is a permitted finite modification of the globally normalized frame: increasing finitely many weights cannot worsen its lower constant, and point-evaluation continuity keeps its upper constant finite.

Distribute the coefficient $b_{J,k}$ proportionally to those raw weights:

$$
(u_0)_i=\frac{b_{J,k}\sqrt{a_i}}{A_{J,k}}
\quad(i\in C_{J,k}).
\tag{57}
$$

Then

$$
\begin{aligned}
D^2:=\|u_0\|_2^2
&=\sum_{J,k}\frac{|b_{J,k}|^2}{A_{J,k}},\\
\|\eta-T^*u_0\|_{\mathcal H_W^*}
&\le\epsilon_{\rm an}
+L_s\sum_{J,k}|b_{J,k}|h_{J,k}
=:\epsilon.
\end{aligned}
\tag{58}
$$

The cluster error is the Lipschitz estimate (8). Every coefficient and capacity in (58) refers to the actual source and actual nodes.

If another source $e$ is present, simply add $\|e\|_{\mathcal H_W^*}$ to $\epsilon$, or supply its own explicit control vector and combine the vectors. A frame right inverse with norm at most $\sqrt K$ then gives an exact linear control $v$ for the complete source, with

$$
\|v\|_2\le D+\sqrt K\,\epsilon.
\tag{59}
$$

Set $r=\min\{1/2,1/(L_s\sqrt K)\}$. The same contraction argument, now centered on the explicit vector $v$, shows that

$$
\boxed{\quad
D+\sqrt K\,\epsilon\le\frac r2
\quad}
\tag{60}
$$

is sufficient for an actual simultaneous nonlinear node correction. Namely, use $u\mapsto v-R\mathcal N(u)$ on the radius-$r$ ball; its image and Lipschitz estimates are unchanged.

The analytic radius in (52) can bridge an empty prefix of length less than $\theta^2A/4$ from clusters near its upper endpoint. This explains the relevance of the improved anisotropic radius when $\kappa<\theta^2/4$. It does not place nodes there: the capacities in (56) must still be supplied by the actual background. Nor does increasing $n_J$ alone prove (60), since the interpolation coefficients and required capacities can grow.

The initialization in [canonical initialization](canonical-initialization.md) preserves each affected row's mass. Its centered finite reweights therefore leave every cumulative-floor tail node and its quantile phase exactly fixed. A tail frame and the clusters in (56) can be chosen once and retained throughout those finite source adjustments. This removes a dependence of the frame on the finite reweight, while retaining the unresolved actual estimates in (58)--(60).

## Scope

The continuous exponent (21), the analytic radius (5), the improved edge-source condition (15), and the actual-source interpolation estimate (58) are unconditional deductions from the stated accepted kernel and completed-inverse inputs. The discrete exponent requires the explicit full-exterior capacities (34). Pure rounding is quantitatively small enough under those capacities and (50).

The remaining work is to produce, from an actual real extremal input, a canonical positive background whose usable node capacities begin at the required scaled energy and whose complete initialization plus edge source satisfies (49) or the sharper (60). Fixed-charge eventual density, finite-dimensional invertibility, and convergence of a high-spin source tail do not establish that simultaneous comparison.
