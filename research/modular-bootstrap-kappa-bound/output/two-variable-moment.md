# Two-variable physical moment cost

Date: 2026-09-23. A rectangular family of growing angular and Bessel orders has an actual-source moment fit with exponentially decaying relative reserve cost. The proof controls arbitrary linear combinations by a tensor interpolation bound. It requires a growing starting Bessel order to make every member a genuine function-valued modular null row. With a fixed starting order of 64, the same interior moment estimate remains valid, but high angular derivatives create distributions at the cutoff.

## Statement

Fix

\[
\kappa=\frac1{10},\quad\beta=\frac15,\quad\gamma=\frac14,
\qquad b=\kappa a,\ B=\beta a,\ C=\gamma a,
\qquad a\ge100.
\]

Let \(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\) be the actual all-spin vacuum-only deletion numerator. Use the vacuum bound and cumulative measure estimate inherited in [physical-moment-cost.md](physical-moment-cost.md):

\[
|n_a(E,J)|\le1100aE e^{4\pi\sqrt{aE}},\qquad
\sum_J\int_0^R E\,d\omega_J\le3R^2\quad(R\ge2).
\tag{1}
\]

The reserve is

\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]

Take integers \(N,K\ge0\) with \(K\le a/50\), and put

\[
\nu_0=64+4K,\qquad
\mathsf D_J=\tfrac14-E\partial_E-E^2\partial_E^2+J^2\partial_E^2,
\]

\[
\mathcal V_{a,N,K}
=\operatorname{span}_{\mathbb R}
\{\mathsf D_J^k v_{n,C}(E):0\le k\le K,
\ \nu_0\le n\le\nu_0+N\}.
\tag{2}
\]

These are exact modular null rows, with the same threshold-subtracted Bessel windows used in [scalar-shell-energy.md](scalar-shell-energy.md). Define

\[
L=N+65+6K,\qquad D=2L+1=2N+12K+131,
\]

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},\qquad
F_* =\frac1{10}+\frac12\left(\sqrt{\frac9{40}}+\sqrt{\frac{37}{200}}\right),
\qquad w_*=4\pi(F_*-M_\gamma)>\frac12.
\tag{3}
\]

There exists a real signed output r, supported on integer spins \(|J|\le a/50\), vanishing outside the open energy interval

\[
\frac{41}{200}<E/a<\frac{21}{100},
\tag{4}
\]

such that

\[
\boxed{\langle f,n_a+r\rangle=0\quad\text{for every }f\in\mathcal V_{a,N,K},}
\tag{5}
\]

and

\[
\boxed{
\|r/H_a\|_\infty
\le\frac{330000\,3^{10}}{\epsilon_0}
 a^{13}D^4\,166^D(12e)^{2K}e^{-w_*a}.}
\tag{6}
\]

Its topological support is contained in the corresponding closed energy interval, and it has no endpoint atom. The support lies strictly in \(\Omega_C\setminus\Omega_B\). The row functions in (2) are linearly independent, so (5) comprises \((N+1)(K+1)\) independent real constraints.

In particular,

\[
\boxed{N(a)=K(a)=\lfloor a/256\rfloor
\quad\Longrightarrow\quad
\limsup_{a\to\infty}a^{-1}\log\|r/H_a\|_\infty
<-\frac9{64}.}
\tag{7}
\]

Thus a genuinely two-dimensional family with quadratically growing dimension can be matched at decaying relative cost. This statement does not control the full Schur energy, impose the separate threshold equation, or construct the final positive integer spectrum. Nor does it establish that this span captures every small eigenmode of the full compact operator. The separate earlier thermal family beginning at order 32 is not included in the constraints asserted here.

## Why the starting order grows

Inside the cutoff, write \(x=1-E/C\), \(\lambda=4\pi C\), and \(c=\lambda/2\). The compact seed is

\[
f_{n,C}(E)=\mathbf1_{E\le C}x^{n/2}I_n(\lambda\sqrt x).
\]

At \(E=C\), its leading term is a nonzero constant times \((C-E)_+^n\). The highest derivative in \(\mathsf D_J^k\) is \((J^2-E^2)^k\partial_E^{2k}\). Consequently the fixed-order window \(v_{64,C}\) acquires a nonzero derivative-of-delta term at \(E=C\) when \(k=33\), for every \(|J|<C\). Its adjacent compact seed starts at order 65, and the smooth Hankel terms cannot cancel the resulting highest distributional derivative. It is therefore incorrect to regard the original rectangle starting at order 64 and with unbounded K as a family of Hilbert row functions.

The choice \(\nu_0=64+4K\) removes this problem and supports the exact closure argument below. This adjustment is independent of the moment-cost estimate: for the original fixed-start rectangle, the identical interior estimate holds with \(L=N+65+2K\), \(D=2N+4K+131\), when its members are interpreted only as their analytic traces below C. That trace statement alone supplies no global function-valued null identity.

## Global null closure

For every finite zero-origin Hankel-odd Laguerre test v, its thermal functional annihilates every reduced modular-invariant function. Composing this functional with the invariant hyperbolic Laplacian k times gives the spectral row \(\mathsf D_J^k v\). The scalar threshold is still annihilated, since

\[
(\mathsf D_0^k v)(0)=4^{-k}v(0)=0.
\tag{8}
\]

This uses the Laplacian acting on the modular function; it does not assert that \(\mathsf D_0\) preserves Hankel oddness.

We give a sufficient approximation argument at each fixed a, N and K. Every compact seed of order at least \(\nu_0\) belongs to the Laguerre-oscillator domain \(\operatorname{Dom}\mathcal L^m\), with

\[
m=2K+20,\qquad \nu_0\ge2m.
\]

Indeed the integrations by parts involve derivatives through order \(2m-1\) at C, which vanish; the twentieth-domain argument in the scalar-output theorem applies verbatim at this larger finite m. The Hankel transform preserves this domain. The coefficients of each window satisfy

\[
\sum_{j\ge0}(1+j)^{2m}|a_j|^2<\infty.
\tag{9}
\]

There is a useful correlated degree bound. Write

\[
\mathsf D_J^k=\sum_{r=0}^{2k}a_{k,r}(E,J)\partial_E^r.
\]

Every \(a_{k,r}\) is a polynomial homogeneous of total degree r in E and J and is even in J. This follows inductively by composition with \(\tfrac14-E\partial_E+(J^2-E^2)\partial_E^2\): differentiating a coefficient lowers its degree by precisely the number of derivatives transferred to it. Thus on the physical cone,

\[
|a_{k,r}(E,J)|\le C_K E^r\qquad(|J|\le E).
\tag{10}
\]

Let \(\phi_j(E)=e^{-2\pi E}L_j(4\pi E)\). The operator \(E\partial_E+1/2\) has a finite-band Laguerre matrix with coefficients growing at most linearly in j; so does multiplication by E. Since \(E^r\partial_E^r\) is a polynomial of degree r in \(E\partial_E\),

\[
\sup_{E\ge0}(1+E)^6|E^r\phi_j^{(r)}(E)|
\le C_r(1+j)^{6+r}.
\tag{11}
\]

Combining (9)–(11), Cauchy–Schwarz leaves at worst
\(\sum_j(1+j)^{-28}<\infty\). Finite odd partial sums, corrected to have value zero at the origin, therefore converge after applying every \(\mathsf D_J^k\), uniformly on the physical cone with weight \((1+E)^6\). In the scalar row near zero, the corresponding first derivative also converges: its Laguerre growth is at most \((1+j)^{2K+1}\), which is controlled by (9). Together with (8), the scalar row error is \(o(1)E\) there.

These estimates imply Hilbert convergence and dominated convergence in every fixed completed-column pairing. They also suffice for pairings with degree-two polynomial repair outputs. The inherited cumulative measure and column bounds are the same as in the scalar-output theorem. Consequently every member of (2) is an ordinary Hilbert row and obeys

\[
\boxed{(I+\mathcal R)\mathsf D^k v_{n,C}=0.}
\tag{12}
\]

No uniform-in-K graph norm is asserted or needed. The graph argument establishes the exact identity separately at each finite a and K; the quantitative moment bound below is derived algebraically and does not use its constants.

## Exact energy module

The Bessel notation below follows [physical-moment-cost.md](physical-moment-cost.md):

\[
P_n=x^{n/2}I_n(\lambda\sqrt x),\quad
Q_n=x^{-n/2}I_n(\lambda\sqrt x),\quad
A_n=P_n-Q_{n+1},
\]

\[
v_n=A_n/d_n-A_{n+1}/d_{n+1},\qquad
 d_n=I_n(\lambda)-I_{n+1}(\lambda)>0.
\]

Set

\[
F_0=I_0(\lambda\sqrt x),\qquad
F_1=I_1(\lambda\sqrt x)/\sqrt x,\qquad
S_\lambda=F_1/F_0.
\]

The exact differential relations are

\[
F_0'=cF_1,\qquad F_1'=(cF_0-F_1)/x.
\tag{13}
\]

For a representation \(f=x^{-\ell}(pF_0+qF_1)\), differentiation gives

\[
\partial_x f=x^{-\ell-1}
\left([x\partial_x-\ell]p+cq\right)F_0
+x^{-\ell-1}
\left(cxp+[x\partial_x-\ell-1]q\right)F_1.
\]

Write the polynomial-pair operator as

\[
\mathcal M_\ell=
\begin{pmatrix}x\partial_x-\ell&c\\cx&x\partial_x-\ell-1\end{pmatrix}.
\tag{14}
\]

In x coordinates,

\[
\mathsf D_J=\tfrac14+(1-x)\partial_x+
\left[(J/C)^2-(1-x)^2\right]\partial_x^2.
\]

Thus its exact numerator update, with clearing exponent increased from \(\ell\) to \(\ell+2\), is

\[
\mathcal T_{\ell,J}
=\frac{x^2}{4}I+x(1-x)\mathcal M_\ell
+\left[(J/C)^2-(1-x)^2\right]\mathcal M_{\ell+1}\mathcal M_\ell.
\tag{15}
\]

Put \(L_0=\nu_0+N+1\). The undifferentiated order recurrence proves

\[
x^{L_0}v_n/F_0=p_n+q_n S_\lambda,
\quad \deg p_n\le\lfloor3L_0/2\rfloor,
\quad \deg q_n\le\lceil3L_0/2\rceil.
\]

This is the same exact argument as for the order-32 family. The largest compact P index is \(L_0=\nu_0+N+1\), whereas the largest Q index is \(L_0+1\); the numerator divisibility clears the last apparent pole. Formula (15) maps the balanced degree bounds for \(\ell\) to those for \(\ell+2\): each numerator degree increases by at most three. Lower angular orders can be brought to a common clearing power by multiplying their numerator pair by \(x^{2(K-k)}\). Therefore every \(f\in\mathcal V_{a,N,K}\) satisfies, for each fixed real J,

\[
\boxed{
\frac{x^Lf(x,J)}{F_0(x)}=p_J(x)+q_J(x)S_\lambda(x),
\quad\deg p_J\le\lfloor3L/2\rfloor,
\quad\deg q_J\le\lceil3L/2\rceil.}
\tag{16}
\]

Also \(f(x,J)\) is an even polynomial of degree at most \(2K\) in J. Its coefficient functions are entire in x below the physical cutoff. Hence the Markov representative in (16) has an L-fold zero at x=0. We do not assume that it vanishes at x=1 for nonzero J.

## Energy interpolation

The positive Stieltjes identity

\[
S_\lambda(x)=\frac2\lambda\sum_{j\ge1}
\frac1{x+j_{0,j}^2/\lambda^2}
\]

and the Cauchy–Vandermonde determinant from the physical moment theorem apply to (16). The full Markov dimension is \(3L+2\). Imposing the L confluent zero conditions at x=0 leaves dimension \(2L+2=D+1\). Unlike the purely thermal proof, no additional zero at x=1 is used.

For any distinct shell nodes \(\xi_0<\cdots<\xi_D\), the constrained Markov cardinal function \(\psi_j\) obeys

\[
|\psi_j(x)|\le(x/\xi_j)^L|\ell_j(x)|
\qquad(x\ge\max_i\xi_i),
\tag{17}
\]

where \(\ell_j\) is the ordinary polynomial cardinal function. The positive determinant integral decreases when \(\xi_j\) is replaced by a larger x; the remaining factor is precisely the Vandermonde contribution of the L prescribed zeros. This is the proof of the earlier cardinal bound with its unused x=1 constraint deleted.

Define \(h(x,J)=e^{-\lambda\sqrt x}f(x,J)\). The clearing power cancels in (17), while \(e^{-z}I_0(z)\) decreases for positive z. Thus

\[
|h(x,J)|\le\sum_{j=0}^D|\ell_j(x)|\,|h(\xi_j,J)|.
\tag{18}
\]

The new energy interval is

\[
I_*=[4/25,9/50],\qquad |I_*|=1/50,
\]

whereas source energies correspond to \(x\in[3/5,1]\). The perturbed Chebyshev argument in the physical moment theorem gives

\[
\boxed{
\|h(\cdot,J)\|_{L^\infty[3/5,1]}
\le10000D^4\,166^D
\|h(\cdot,J)\|_{L^1(I_*)}.}
\tag{19}
\]

For completeness, Chebyshev extrema in \(I_*\) have minimum gap at least \(1/(50D^2)\). Perturb each in a disjoint interval of length \(\delta=1/(5000D^4)\), choosing its value no larger than \(\delta^{-1}\|h\|_1\). The denominator distortion is at most \(\exp(1/(49D))\). Every source numerator distance is at least \(21/50\), so its distortion is at most \(\exp(1/(2100D^3))\). Their product is less than two. The ideal cardinal sum is \(T_D(100x-17)\le T_D(83)<166^D\). This proves (19) without an exponential loss in a or dependence on any coefficient of f.

## Integer spin interpolation

For \(K\ge1\), set

\[
\Delta_J=\left\lfloor\frac{a}{50K}\right\rfloor,
\qquad j_r=(r-K)\Delta_J\quad(0\le r\le2K).
\tag{20}
\]

The assumption \(K\le a/50\) ensures \(\Delta_J\ge a/(100K)\). All nodes are distinct integers with \(|j_r|\le a/50\). For a polynomial P of degree at most \(d=2K\), Lagrange interpolation at these nodes gives, for \(|J|\le a/10\),

\[
\sum_{r=0}^{d}|\ell_r^J(J)|
\le\left(\frac{(1/10+1/50)a}{\Delta_J}\right)^d
\sum_{r=0}^d\frac1{r!(d-r)!}
\le\frac{(12d)^d}{d!}\le(12e)^d.
\tag{21}
\]

There is no factor \(a^d\). For K=0 use only the node zero. Apply (21) to \(h(x,J)\), then (19) to each node. The result is the uniform tensor estimate

\[
\boxed{
\sup_{\substack{x\in[3/5,1]\\|J|\le a/10}}|h(x,J)|
\le10000D^4\,166^D(12e)^{2K}
\sum_{r=0}^{2K}\int_{I_*}|h(x,j_r)|\,dx.}
\tag{22}
\]

Only the source's physical integer spins are needed on the left. Taking a supremum over the larger real rectangle is a harmless convenience. Equation (22) controls all possible cancellations in the full two-variable span, rather than adding separate bounds for individual windows.

## Shell geometry and phase margin

Write \(y=E/a\) and \(z=J/a\). On the proposed shell, \(y\in[41/200,21/100]\) and \(|z|\le1/50\). Monotonicity in y and in \(|z|\) gives

\[
\sqrt{y+z}+\sqrt{y-z}
\ge\sqrt{9/40}+\sqrt{37/200}>
\frac{237}{500}+\frac{43}{100}=\frac{113}{125}.
\tag{23}
\]

The squared lower bound exceeds \(4/5\), whereas the squared upper bound is at most \(4y\le21/25<1\). Since \(\Omega_T\) is the shaped region \(\mathcal S(E,J)\le2\sqrt T\), this proves strict containment in \(\Omega_C\setminus\Omega_B\). The physical cone is also strict on this shell.

The full reserve times Bessel phase satisfies

\[
\pi\sqrt{1-4y}+2\pi(\sqrt{y+z}+\sqrt{y-z})
\ge4\pi F_*.
\tag{24}
\]

Indeed the first square root is at least \(2/5\). The elementary bounds used in the earlier cost certificate, \(M_\gamma<12747/25000\) and \(\pi>157/50\), combine with (23) to yield

\[
w_*>4\pi\left(\frac{69}{125}-\frac{12747}{25000}\right)
>\frac{165321}{312500}>\frac12.
\tag{25}
\]

This is a joint energy-spin margin; it does not replace the spinning reserve by its larger scalar value.

## Actual source and exact matching

For \(f\in\mathcal V_{a,N,K}\), define the actual source functional

\[
\mathcal L_a(f)=-\langle f,n_a\rangle.
\]

Equation (1) and the fact that \(F_\gamma(y)=\sqrt y+\sqrt{\gamma(\gamma-y)}\) increases on \([0,\kappa]\) give

\[
|\mathcal L_a(f)|\le33a^3e^{4\pi M_\gamma a}
\sup_{\substack{x\in[3/5,1]\\|J|\le a/10}}|h(x,J)|.
\tag{26}
\]

This includes the full actual vacuum source and every physical spin. No leading-source evaluation or denominator-one replacement is made.

Define the shell norm using only the selected integer nodes:

\[
\mathcal D_a(f)=\sum_{r=0}^{2K}
\int_{41a/200}^{21a/100}|f(E,j_r)|H_{a,j_r}(E)\,d\omega_{j_r}(E).
\]

Under \(x=1-4E/a\),

\[
d\omega_{j_r}=
\frac{dx}{\sqrt{(1-x)^2-(4j_r/a)^2}}\ge dx.
\]

Also \(a+E+1\le3a\). Hence (24) gives

\[
\mathcal D_a(f)\ge\frac{\epsilon_0}{3^{10}a^{10}}
 e^{4\pi F_*a}\sum_{r=0}^{2K}\int_{I_*}|h(x,j_r)|\,dx.
\tag{27}
\]

Combine (22), (26), and (27). The exact physical dual value satisfies

\[
\boxed{\sup_{0\ne f\in\mathcal V_{a,N,K}}
\frac{|\mathcal L_a(f)|}{\mathcal D_a(f)}
\le\frac{330000\,3^{10}}{\epsilon_0}
 a^{13}D^4\,166^D(12e)^{2K}e^{-w_*a}.}
\tag{28}
\]

A zero shell restriction implies, by analyticity in energy and interpolation at \(2K+1\) spin nodes, that f vanishes on the whole interior source rectangle. Thus the source functional is well-defined on the shell function span; this also follows directly from (22) and (28). The independence argument below proves the stronger injectivity statement. Hahn–Banach extension in the finite sum of weighted shell \(L^1\) spaces, followed by \((L^1)^*=L^\infty\), gives an output r supported on these nodes with (5) and (6). Endpoint values and exceptional null sets can be set to zero without altering a moment. This also yields a pointwise representative satisfying the stated reserve bound. Averaging under \(J\mapsto-J\), if desired, gives an even output with the same bound and moments.

The family itself is independent. Suppose a linear combination vanishes on the physical rows, or just on all the selected shell rows. On their common open energy interval, its degree at most \(2K\) polynomial in J vanishes at \(2K+1\) distinct integer nodes. Every coefficient therefore vanishes there and, by analytic continuation, identically in x. Its highest power \(J^{2K}\) is a combination of \(v_{n,C}^{(2K)}\). For each fixed finite a and K, the entire continuations of these derivatives are independent: as \(x\to+\infty\), their largest-order compact Bessel terms have a common exponential \(e^{\lambda\sqrt x}\) times distinct powers \(x^{n/2+1/4-K}\), with nonzero coefficients. The adjacent highest term gives this power, and the transformed Q terms have strictly smaller powers. A largest-n term therefore cannot cancel. Remove the highest angular order and repeat. This proves the claimed \((N+1)(K+1)\) independent constraints; it is not needed for the dual bound itself.

Finally, for \(N=K=\lfloor a/256\rfloor\), the polynomial prefactor in (6) has zero logarithmic rate. The strict elementary inequalities \(\log166<6\) and \(\log(12e)<4\) follow from \(\sum_{j=0}^{5}6^j/j!=899/5>166\) and \(\sum_{j=0}^{3}3^j/j!=13>12\), respectively. Therefore

\[
\limsup a^{-1}\log\|r/H_a\|_\infty
\le\frac{14\log166+2\log(12e)}{256}-w_*
<\frac{84+8}{256}-\frac12=-\frac9{64}.
\tag{29}
\]

The spin-node condition holds for this choice. All constants in (28) are uniform in a, N and K. Dependence of the exact null-closure approximation on these finite parameters does not enter (28).

## Scope and verification

The subsequent [union theorem](mixed-thermal-union.md) combines this rectangle with the complete earlier thermal band through order 32 + floor(a/16), preserving the strict total cost rate below −3/80. This additional conclusion requires its separate scalar-module and mixed-denominator argument; it is not implicit in the rectangular theorem above.

The exact module calculation and the integer-spin interpolation were derived independently. A separate check confirmed the shell geometry, the physical Jacobian and the rational phase margin. The global regularity issue is essential: omitting the growing starting order would leave the claimed function-valued null family undefined for sufficiently high derivatives.

The construction controls a two-dimensional collection of exact source moments at affordable reserve cost. It leaves the full compact inverse energy and the true threshold equation unresolved. The number of constraints and their location are not evidence that they exhaust the full small-eigenvalue subspace.

The complete [independent review](../work/two-variable-review.md) records two full audits and the clarifications incorporated before freezing. The [standard-library checker](verify-two-variable-moment.py) and [certificate](two-variable-moment-certificate.json) preserve six groups of exact rational comparisons. They verify finite constants only and do not replace the analytic module, closure, source or duality arguments.
