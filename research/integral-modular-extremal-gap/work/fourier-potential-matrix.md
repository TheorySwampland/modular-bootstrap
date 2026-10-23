# A matrix certificate for a Fourier potential

Date: 2026-10-23. Status: the full phase inequality for a finite Fourier potential has a complete family of explicit positive-semidefinite matrix certificates. The matrices depend affinely on the potential coefficients and retain the entire physical energy and spin domain. A uniform dilation estimate proves completeness for strictly feasible potentials, and a hotter thermal estimate handles every omitted energy. This replaces phase-box verification by matrix verification; matrix dimension and physical conditioning can still be large. No improved gap bound or matching spectrum is obtained.

The [entry](../ENTRY.md) was read in full. The starting mechanism is the [complete Fourier potential certificate](compressed-periodic-cut.md). This note gives a self-contained matrix construction rather than assuming a multivariate factorization theorem. The [Fourier direction bound](fourier-potential-resolution.md) addresses a separate limitation on how much arithmetic separation such potentials can obtain. New deductions await separate review.

## Potential and physical increment

Retain a finite physical crossing vector $k:\Omega_g\to\mathbb R^m$, its complete vacuum source $b$, a period $R>0$, and the hotter positive thermal cost

$$
h(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE},
\qquad
B=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2.
\tag{1}
$$

Here $\Omega_g=\{E\ge\max(g,|J|),\,J\in\mathbb Z\}$, and $Y$ is chosen so that $h>0$ and $k/h\to0$ uniformly on the physical spin cone. Both vacuum null factors are retained. Write a real finite trigonometric potential as

$$
p(t)=\sum_{n\in\mathcal F\cup\{0\}}c_n e^{2\pi i n\cdot t/R},
\qquad
\mathcal F\subset\mathbb Z^m\setminus\{0\},
\qquad c_{-n}=\overline{c_n}.
\tag{2}
$$

The finite set $\mathcal F$ is symmetric. Frequencies with zero coefficient may be omitted. The constant coefficient has no effect on any increment.

For a physical point $x=(E,J)$, the phase inequality is the nonnegativity of

$$
q_x(t)=h(E)-p(t+k(x))+p(t)
=\sum_n a_n(x)e^{2\pi i n\cdot t/R},
\tag{3}
$$

where

$$
a_0(x)=h(E),
\qquad
a_n(x)=-c_n\bigl(e^{2\pi i n\cdot k(x)/R}-1\bigr)
\quad(n\in\mathcal F),
\tag{4}
$$

and every other coefficient is zero. The Fourier-potential theorem proves that $q_x(t)\ge0$ for all $t,x$, together with $p(b)-p(0)>B$, excludes every integral modular spectrum. Its proof telescopes over unit primary copies and retains infinitely many copies through absolute thermal convergence.

## An explicit Gram matrix

Choose integers $N_j>\max_{n\in\mathcal F}|n_j|$, and set

$$
\mathcal I=\prod_{j=1}^m\{0,\ldots,N_j-1\},
\qquad
M=\prod_{j=1}^m N_j,
\qquad
r_n=\prod_{j=1}^m(N_j-|n_j|).
\tag{5}
$$

For $n$ in the difference set $\mathcal I-\mathcal I$, $r_n$ counts pairs $(u,v)\in\mathcal I^2$ with $v-u=n$. Define the $M$ by $M$ Hermitian matrix

$$
Q_x(u,v)=\frac{a_{v-u}(x)}{r_{v-u}},
\qquad u,v\in\mathcal I.
\tag{6}
$$

Terms with $a_{v-u}=0$ vanish. If $z_u(t)=e^{2\pi i u\cdot t/R}$, direct counting gives the exact identity

$$
\boxed{z(t)^*Q_x z(t)=q_x(t).}
\tag{7}
$$

No truncation error occurs in this identity. Therefore the following conditions are a sound integer exclusion certificate:

$$
\boxed{
Q_x\succeq0\quad(x\in\Omega_g),
\qquad p(b)-p(0)>B.
}
\tag{8}
$$

Every entry in (6) is affine in the real sine and cosine coefficients of $p$, once the physical vector and frequencies have been fixed. Positive semidefiniteness is thus a linear matrix inequality in those coefficients. The dependence on $x$ is explicit but not polynomial: it contains exponentials of finite physical response functions.

The single matrix condition is sufficient for the full phase inequality. Checking $Q_x$ only at sampled physical points is not sufficient for (8); the complete energy and tail verification below remains necessary.

## Positivity after finite dilation

The special Gram matrix (6) is eventually positive for every phase polynomial having a uniform positive margin relative to its mean. This is the main completeness step.

Assume that, for some fixed $0<\delta\le1$,

$$
q_x(t)\ge\delta h(E)\qquad(t\in\mathbb T_R^m,\ x\in\Omega_g).
\tag{9}
$$

Since $q_x$ is nonnegative and has mean $h(E)$, each Fourier coefficient obeys

$$
|a_n(x)|\le h(E).
\tag{10}
$$

This follows by integrating $q_x$ against a unit-modulus character. Define the finite Toeplitz matrix $T_x(u,v)=a_{v-u}(x)$. Its quadratic form is the integral of $q_x$ times the squared modulus of a trigonometric polynomial. Orthogonality and (9) give

$$
T_x\succeq\delta h(E)I.
\tag{11}
$$

For each nonzero frequency, let

$$
D_n=\frac{M}{r_n}-1
=\prod_{j=1}^m\left(1-\frac{|n_j|}{N_j}\right)^{-1}-1.
\tag{12}
$$

Then

$$
Q_x=\frac1M\left[T_x+
T\bigl((a_n(x)D_n)_{n\ne0}\bigr)\right].
\tag{13}
$$

A finite Toeplitz matrix with coefficients $e_n$ is a sum of partial shifts multiplied by $e_n$, so its operator norm is at most $\sum_n|e_n|$. Using (10)–(13) proves the uniform lower bound

$$
\boxed{
Q_x\succeq\frac{h(E)}M
\left(\delta-\sum_{n\in\mathcal F}D_n\right)I.
}
\tag{14}
$$

All physical points share the same finite frequency set and the same $D_n$. Hence choosing the $N_j$ so that $\sum_nD_n\le\delta/2$ gives

$$
Q_x\succeq\frac{\delta h(E)}{2M}I
\qquad(x\in\Omega_g).
\tag{15}
$$

This is a uniform relative thermal margin, despite $h(E)\to0$ at infinite energy.

For a simple explicit choice, take all $N_j=N$ and put

$$
S_1=\sum_{n\in\mathcal F}\|n\|_1.
\tag{16}
$$

Any integer $N\ge2$ with

$$
N\ge\frac{8S_1}{\delta}
\tag{17}
$$

suffices. Indeed, $|n_j|/N\le1/2$ and $2\|n\|_1/N\le1$, so

$$
\log(1+D_n)\le\frac{2\|n\|_1}{N},
\qquad
D_n\le\frac{4\|n\|_1}{N}.
\tag{18}
$$

Summing proves the assertion. The anisotropic exact condition preceding (15) may be substantially smaller than (17). Neither condition is asserted to be optimal.

Strict positivity is important here. A nonnegative phase polynomial with zeros need not have a positive canonical matrix (6) at every large dilation. The preceding Fourier-potential theorem supplies the needed strict margin by scaling a strict source certificate slightly before approximating its coefficients. No such positivity assumption is silently added to an arbitrary borderline candidate.

## Complete matrix representation of integer infeasibility

**Theorem.** At fixed positive charge and positive shifted gap, the actual integral modular class is empty if and only if some finite physical response vector, hotter positive thermal cost, finite Fourier potential and finite dilation satisfy (8).

Soundness follows from (7) and integer telescoping. For completeness, the earlier periodic-cut and Fourier-potential theorems produce a finite potential with strict source inequality and a uniform phase margin $q_x\ge\delta h$ for some $\delta>0$. Equations (14)–(17) then supply one finite matrix certificate. The potential may already have rational sine and cosine coefficients, as in the coefficient-rounding argument of that theorem.

This theorem gives a union of finite matrix certificate classes indexed by the physical responses, frequencies and dilation. It does not require the canonical matrices at successive dilations to have nested feasible sets. A monotone search can retain certificates found at all earlier indices. No assertion of monotonicity for the individual canonical matrix maps is used.

The result is different from a convex positivity hierarchy that reconstructs only real spectral measures. Here integrality enters through translation by each unit primary response in (3), followed by telescoping. The matrix is a way to verify that particular integer certificate; it does not replace its source inequality by an ordinary linear functional on the spectrum.

## Complete physical tail

For an explicitly specified potential, set

$$
L_Q=\frac{2\pi}{R}
\sum_{n\in\mathcal F}|c_n|\|n\|_1\frac{M}{r_n}.
\tag{19}
$$

Since $|e^{iu}-1|\le|u|$, equations (4) and (6), followed by the partial-shift operator estimate, give

$$
\left\|Q_x-\frac{h(E)}M I\right\|_{\mathrm{op}}
\le\frac{L_Q}{M}\|k(x)\|_\infty.
\tag{20}
$$

Thus the purely scalar condition

$$
L_Q\|k(E,J)\|_\infty\le\frac12h(E)
\qquad(E>L,\ |J|\le E)
\tag{21}
$$

proves $Q_x\succeq h(E)I/(2M)$ on every omitted physical row and energy. The standard colder-vector estimate

$$
\|k(E,J)\|_\infty\le C(1+E)^D e^{-\beta E},
\qquad
h(E)\ge d_Ye^{-\alpha E},
\qquad \beta>\alpha=2\pi/Y
\tag{22}
$$

makes (21) valid beyond an explicit finite cutoff. This step contains no phase grid and no finite-spin assumption at high energy. It retains the actual hotter cost and its complete vacuum budget.

## Finite core verification

On $E\le L$, there are finitely many integer-spin rows. On each such row, $Q_{E,J}$ is continuous and differentiable in energy. The same shift estimate gives

$$
\|\partial_E Q_{E,J}\|_{\mathrm{op}}
\le\frac1M\left(|h'(E)|+
L_Q\|\partial_E k(E,J)\|_\infty\right).
\tag{23}
$$

For a compact row interval $I$ with midpoint $E_I$, let $\ell_I$ be a verified lower bound on the least eigenvalue of $Q_{E_I,J}$, and let $C_I$ bound the right side of (23) throughout $I$. Then

$$
\ell_I-\frac{|I|}{2}C_I\ge0
\tag{24}
$$

certifies the whole interval. Direct interval-matrix enclosures can also be used. The midpoint lower bound can be supplied by an enclosed Cholesky factorization or another exact rational positive-semidefinite certificate with its numerical error retained.

For the complete certificates produced by (15), every compact core has strictly positive minimum eigenvalue at least $\delta\min_{g\le E\le L}h(E)/(2M)$. Sufficiently fine row intervals therefore verify (24). Together with (21), this yields a finite physical verification without any phase-box subdivision.

The source uses the same finite vacuum response $b$ as before. If $b$ has an enclosure of radius $\varepsilon_b$ in the infinity norm, a bound on $\sup\|\nabla p\|_1$ gives source error at most that bound times $\varepsilon_b$. The upper enclosure of $B$ must also be included. No numerical phase or source sampling is itself a certificate.

## Search and its unresolved scale

At any fixed response vector, frequency set, dilation and collection of physical core sample points, maximizing $p(b)-p(0)$ subject to $Q_x\succeq0$ is a semidefinite program in the real potential coefficients. A sampled program can propose a potential, after which (19)–(24) verify the complete physical domain. The finite verification is essential: feasible sampled matrices alone do not imply a valid modular certificate.

If the frequency vectors generate a lattice of rank $d<m$, one may first choose an integer basis of that frequency lattice and express $p$ in the resulting $d$ torus coordinates. The corresponding torus homomorphism is onto, so this reduces the matrix tensor dimension without losing phase points or increment inequalities. The transformed physical response and source must be retained exactly.

The construction replaces a high-dimensional phase cover by a matrix whose dimension is $\prod_jN_j$. A bound such as (17) can be very large when the phase margin is small or many frequency directions are needed. The Fourier direction obstruction still applies to every certified potential. Consequently this matrix representation is not an efficiency theorem and does not supply the missing asymptotic source margin.

The explicit two-harmonic certificate in the direction-count note gives a further reason to retain sparse analytic verification when it is available. It uses only two frequency pairs but can have an exponentially large high-frequency index; its direct sine bound verifies every phase. The tensor matrix (6) fills in the intervening indices and can lose that compactness. Its completeness does not imply that it is the best representation for each potential.

The concrete gain is a complete, phase-free matrix certificate with linear coefficient dependence and a uniform physical-tail proof. A growing response and frequency family with affordable matrix size and a favorable complete budget remains to be constructed; neither the sharp upper bound nor its matching spectrum follows from this representation alone.

