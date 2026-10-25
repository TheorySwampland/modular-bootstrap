# A compact source estimate from genuine mixed jets

Once the polar source has been canceled by a supplied modular reference tail, vanishing finitely many genuine mixed jets quantitatively suppresses a compact remaining source in the complete physical trace dual. The estimate below is uniform over the trace-norm unit ball and includes all angular directions. Its constants depend on the fixed compact source band; no useful simultaneous large-charge bound for those constants is asserted.

This gives a finite sufficient test for replacing the head of an already supplied integer reference with a different integer head and then correcting its tail. The finite head must satisfy the stated jet matching and positivity conditions. No higher-gap head meeting that test is constructed here.

The [entry](../ENTRY.md) was reread in full. The only trace-space input is the analytic energy evaluation estimate (7) in [source frame](source-frame.md). The broad-Gaussian projection extends the radial construction in [compact physical face](compact-physical-face.md) to compact integer-spin traces. The argument does not choose an ambient Fourier representative with norm controlled by the trace quotient.

## Compact source and norm

Fix $0<g<R<\infty$ and the physical compact set

$$
\mathcal K_{g,R}=\{(E,J):g\le E\le R,\ E\ge|J|,\ J\in\mathbb Z\}.
\tag{CJS-1}
$$

Fix $a\ge1$, $\theta>0$, and $s>6$. On the real span $\mathcal V$ of all finite self-dual mixed crossing jets, use

$$
\|f\|_{\mathcal H}^2
=\sum_J\int_{|J|}^\infty
(1+E)^s e^{2\pi\theta\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
|\partial_Ef(E,J)|^2\,dE.
\tag{CJS-2}
$$

Take the exact trace quotient and its Hilbert completion, as in the linked source-frame theorem. Let $\mathcal V_N$ be the genuine mixed-jet subspace through total order $N$.

**Compact approximation theorem.** There are $C,c,N_0>0$, depending on the fixed parameters above, such that for every $N\ge N_0$ and every $f\in\mathcal V$ there is $G_N\in\mathcal V_N$ with

$$
\sup_{\mathcal K_{g,R}}|f-G_N|
\le C\exp\left[-\frac{c\sqrt N}{\log(N+2)}\right]\|f\|_{\mathcal H}.
\tag{CJS-3}
$$

Consequently every finite signed measure $\sigma$ supported on $\mathcal K_{g,R}$ and annihilating $\mathcal V_N$ obeys

$$
\boxed{
\|\sigma\|_{\mathcal H^*}
\le C\|\sigma\|_{\rm TV}
\exp\left[-\frac{c\sqrt N}{\log(N+2)}\right].}
\tag{CJS-4}
$$

These are bounds for a compact physical source. An uncanceled negative-energy vacuum evaluation is excluded from the hypothesis.

## Polynomial approximation on the actual rows

The source-frame analytic estimate supplies a fixed energy radius $\rho>0$ and a bound for $\partial_Ef$ in its complex neighborhoods, uniformly over all physical centers and integer spins, by $C_\rho\|f\|_{\mathcal H}$. Values on the physical rows are bounded too: recover $f(E,J)$ by integrating its derivative from infinity and apply weighted Cauchy--Schwarz. Thus $f(\cdot,J)$ has a uniformly bounded analytic extension to a fixed neighborhood of

$$
I_J=[\max(g,|J|),R],\qquad |J|\le\lfloor R\rfloor.
\tag{CJS-5}
$$

For $T\ge2$, the same holds for $e^{2\pi E/T}f(E,J)$ with constants independent of $T$. Polynomial approximation on a Bernstein ellipse inside that neighborhood gives a degree-$d$ polynomial $p_{J,d}$ whose uniform error is at most $Ce^{-c_1d}\|f\|_{\mathcal H}$ and whose monomial coefficient sum is at most $Ce^{C_1d}\|f\|_{\mathcal H}$. This follows by the Cauchy estimate for Chebyshev coefficients and their elementary exponential monomial bound. If $I_J$ is shorter than the analytic radius, use the Taylor polynomial instead; a singleton interval needs only its value. There are finitely many rows, so the constants can be chosen uniformly over them.

Let $\ell_J(v)$ be the ordinary Lagrange polynomial for the integer grid $-\lfloor R\rfloor,\ldots,\lfloor R\rfloor$. The polynomial

$$
P_d(E,v)=\sum_{|J|\le\lfloor R\rfloor}\ell_J(v)p_{J,d}(E)
\tag{CJS-6}
$$

has total degree $D\le d+2\lfloor R\rfloor$, coefficient sum at most $Ce^{C_1d}\|f\|_{\mathcal H}$, and

$$
\sup_{\mathcal K_{g,R}}
|f-e^{-2\pi E/T}P_d(E,J)|
\le Ce^{-c_1d}\|f\|_{\mathcal H}.
\tag{CJS-7}
$$

Only rowwise analytic continuation was used. No interpolation of an uncontrolled ambient trace between the integer spin rows is assumed.

## Broad Gaussian and genuine jet projection

Use oscillator coordinates

$$
x_1^2=2\pi(E+J),\qquad x_2^2=2\pi(E-J),\qquad
u=|x|^2=4\pi E.
\tag{CJS-8}
$$

The Fourier transform here is unitary with kernel $(2\pi)^{-1}e^{-ix\cdot\xi}$. Under this convention the Gaussian $e^{-|x|^2/2}$ is fixed, and the Fourier eigenvalue of $\psi_{2r}(x_1)\psi_{2q}(x_2)$ is $(-1)^{r+q}$, where $\psi_n$ is the normalized Hermite function. The separately even modes with $r+q$ odd and $r+q\le N$ span $\mathcal V_N$ after restriction to physical integer-spin rows. Indeed Taylor differentiation of the chiral Gaussian at the self-dual point spans every polynomial of degree at most $N$ in $E,J$, and applying $I-\mathcal F$ keeps exactly those odd modes. The nonzero prefactor $\sqrt y$ makes only an invertible triangular change of jet coordinates.

Set $t=1/T$ and

$$
v(x)=P_d(E,J)e^{-t|x|^2/2},\qquad
G=(I-\mathcal F)v.
\tag{CJS-9}
$$

The transformed term is small on the source band. Fourier differentiation of the Gaussian gives

$$
\sup_{\mathcal K_{g,R}}|\mathcal Fv|
\le C\|P_d\|_{\rm coef}\,
T[CDT(1+RT)]^D e^{-2\pi gT}.
\tag{CJS-10}
$$

For this bound, convert $P_d(E,J)$ to a polynomial in $x_1^2,x_2^2$, which costs at most a constant to the power $D$. Each Fourier-transformed monomial is a derivative of $T e^{-T|x|^2/2}$. The finite Hermite derivative formula bounds its polynomial factor on $|x|^2\le4\pi R$ by $[CDT(1+RT)]^D$. The lower bound $|x|^2\ge4\pi g$ supplies the displayed exponential.

There is also a uniform finite-mode approximation to $G$. For one coordinate, Gaussian integration gives the exact coefficient

$$
\int_{\mathbb R}e^{-tx^2/2}\psi_{2r}(x)\,dx
=\frac{\sqrt2\,\pi^{1/4}}{\sqrt{1+t}}
\frac{\sqrt{(2r)!}}{2^r r!}
\left(\frac{1-t}{1+t}\right)^r.
\tag{CJS-11}
$$

The factorial ratio is at most one. For complex widths within $t/2$ of $t$, the ratio of widths has modulus at most $e^{-c_2t}$. Differentiating the two widths to generate the polynomial and applying Cauchy's estimate therefore bounds the coefficient at $(2r,2q)$ by

$$
C\|P_d\|_{\rm coef}(CDT)^D e^{-c_2(r+q)/T}.
\tag{CJS-12}
$$

All constants here are independent of $r,q,N,T,D$. The elementary ladder relation gives $\|\psi_n'\|_2^2=n+1/2$. Since $\|\psi_n\|_2=1$, integration of $(\psi_n^2)'$ gives $\|\psi_n\|_\infty\le C(n+1)^{1/4}$. Thus the product modes have only polynomial pointwise growth, uniformly on the real plane.

Retain only $r+q\le N$ in $G$, calling the result $G_N$. It lies in $\mathcal V_N$, and summing (CJS-12) with the preceding pointwise bound gives

$$
\sup_{\mathbb R^2}|G-G_N|
\le C\|P_d\|_{\rm coef}(CDT)^D
\operatorname{poly}(N,T)e^{-c_3N/T}.
\tag{CJS-13}
$$

For example the polynomial can be taken as a fixed power of $N+T+1$ times $T$; its degree does not grow with $D$. This is a pointwise Hermite-series estimate, not a bound on an ambient norm of the original $f$.

## Choice of degree and source estimate

Choose $T=\sqrt N$ and then

$$
d=\left\lfloor\frac{\varepsilon\sqrt N}{\log(N+2)}\right\rfloor
-2\lfloor R\rfloor,
\tag{CJS-14}
$$

where $\varepsilon>0$ is sufficiently small depending on the fixed band, and $N$ is sufficiently large that $d\ge1$. The logarithms of both polynomial factors raised to $D$ in (CJS-10) and (CJS-13) are $O(\varepsilon\sqrt N)$. The coefficient bound following (CJS-6) adds only $O(d)$. Choose $\varepsilon$ so those terms are dominated both by $2\pi g\sqrt N$ and by $c_3\sqrt N$. The two projection errors are then at most $Ce^{-c_4\sqrt N}\|f\|_{\mathcal H}$.

The row approximation error in (CJS-7) is $Ce^{-c_1d}\|f\|_{\mathcal H}$, which gives (CJS-3). If $\sigma$ annihilates $\mathcal V_N$, then $\sigma(f)=\sigma(f-G_N)$, proving (CJS-4). The same estimate extends to the Hilbert completion by continuity.

There is an approximate version with an explicitly normalized finite block. Let

$$
\Psi_{r,q}(E,J)=\psi_{2r}\!\left(\sqrt{2\pi(E+J)}\right)
\psi_{2q}\!\left(\sqrt{2\pi(E-J)}\right),
\qquad r+q\text{ odd},
\tag{CJS-15}
$$

and let $b_N=\max_{r+q\le N}|\sigma(\Psi_{r,q})|$. The coefficient construction bounds the sum of the retained coefficients of $G_N$ by $Ce^{C\sqrt N}\|f\|_{\mathcal H}$. Consequently

$$
\boxed{
\|\sigma\|_{\mathcal H^*}
\le C\|\sigma\|_{\rm TV}e^{-c\sqrt N/\log(N+2)}
+Ce^{C\sqrt N}b_N.}
\tag{CJS-16}
$$

The residual $b_N$ is in this Hermite normalization. It is not silently identified with an unnormalized raw derivative error.

## Finite sufficient condition for a reference-tail repair

Suppose an actual positive integer modular reference $\mu_*$ has a supplied all-level tail energy correction scheme above a fixed cutoff $R$. Let $\tau_*>0$ be its admissible source radius in $\mathcal H^*$, including the physical movement margins, inverse norm, and curvature condition of [global integer tail surgery](global-integer-tail-surgery.md). This is an existing tail-control input; it is not inferred merely from exact modularity of an arbitrary reference.

Replace its finite head by a positive integer head $Q$, keeping the vacuum and the tail above $R$ initially unchanged. Assume the compact difference

$$
\sigma=Q-\mu_*|_{E\le R}
\tag{CJS-17}
$$

is supported in a fixed band $\mathcal K_{g,R}$ with $g>0$. Its full modular source is exactly $\sigma$, since the reference already cancels the polar vacuum. If it matches the genuine mixed jets through order $N$ and

$$
C\|\sigma\|_{\rm TV}e^{-c\sqrt N/\log(N+2)}<\tau_*,
\tag{CJS-18}
$$

the supplied all-level correction moves only the old integer tail and gives an exact positive integer modular spectrum. The head remains exactly $Q$. Any desired lower gap is preserved when $Q$ has that gap and the supplied tail movement margins remain above it. Thermal convergence and integrality are inherited from the reference-tail correction theorem.

For fixed band and fixed reference correction scheme, the sufficient order in (CJS-18) grows at most like a constant times $L^2\log^2(2+L)$, where $L=\log(2+C\|\sigma\|_{\rm TV}/\tau_*)$. This is a finite source-matching criterion, rather than a requirement to verify an unbounded hierarchy on the replacement head.

The remaining construction task is substantive: produce a positive integer $Q$ with the requested higher gap and the required finite mixed-jet matching. Compact physical faces can obstruct such a replacement. Neither the constants in (CJS-3) nor feasibility of this finite head problem are controlled here in a way that improves the asymptotic gap. In particular, compact modular accuracy of an arbitrary vacuum-one finite witness does not automatically give the compact reference mismatch or the normalized residual assumed in (CJS-17)--(CJS-18).
