# Global integer correction

Date: 12 September 2026. Scope: Conjecture C and the exact spectrum class in [ENTRY.md](../ENTRY.md) and [the statement](../input/statement.md). This note gives necessary conditions and obstructions for turning a positive modular reference into a discrete integer spectrum. It does not supply a positive modular high-gap reference, construct an admissible counterexample, or prove C.

The main result is an order restriction on any two exact spectra above the threshold \(a=(c-1)/12\): unless their total dimension distributions agree, their cumulative primary counts differ with both signs arbitrarily far out in energy. A second result bounds the thermal error that bounded dimension shifts can repair. A third tests a specific infinite-dimensional Newton mechanism: its energy derivative is compact and fails surjectivity onto the analytic Banach completion of its own residual span. A fourth constructs exact modular packets that tend to zero in every fixed modular Sobolev norm while retaining nonzero negative primary mass on a fixed energy interval. This last result applies near a positive continuous threshold reference and does not assume the missing high-gap reference.

The first two statements use exact thermal modularity and positivity. They do not require parity, OPE, a uniform twist gap, or finite character blocks. Integrality is not assumed for a reference; this makes the restrictions applicable before a proposed integer conversion. Full modularity is retained wherever an exact reference or target is assumed.

## Exact vacuum cancellation

Fix \(c>1\), put

$$
a=\frac{c-1}{12},\qquad
v(y)=(1-e^{-2\pi y})^2,
$$

and let the raw total primary sum be

$$
P(y)=\int_0^\infty e^{-2\pi y\Delta}\,d\mu(\Delta).
\tag{1}
$$

Here \(\mu\) forgets spin and retains multiplicity. The arguments in this section and the order theorem apply to positive locally finite measures, including positive real atomic or continuous references, provided the displayed sums converge at every \(y>0\). An eligible integer spectrum is a special case. Assume that every primary lies at \(\Delta\ge g>0\).

The reduced thermal partition function is

$$
F(y)=\sqrt y\,e^{2\pi ay}[v(y)+P(y)].
$$

Its modular equation gives

$$
P(y)+v(y)
=L(y)[P(1/y)+v(1/y)],
\qquad
L(y)=y^{-1}e^{2\pi a(1/y-y)}.
\tag{2}
$$

If two exact spectra have the same \(c\) and the prescribed unit vacuum, subtraction cancels that vacuum exactly:

$$
P_1(y)-P_2(y)
=L(y)[P_1(1/y)-P_2(1/y)].
\tag{3}
$$

For any fixed \(t_0>0\), positivity and the common gap imply

$$
P_i(1/y)
\le P_i(t_0)e^{-2\pi g(1/y-t_0)}
=O(e^{-2\pi g/y})
\qquad (y\downarrow0).
\tag{4}
$$

The constants may depend on the two fixed spectra. No uniform estimate over central charge is asserted.

Two consequences will be used separately. First,

$$
P_1(y)-P_2(y)
=O\!\left(y^{-1}e^{-2\pi(g-a)/y-2\pi ay}\right).
\tag{5}
$$

Second, the exact ratio difference is

$$
\frac{P_1(y)}{P_2(y)}-1
=
\frac{P_1(1/y)-P_2(1/y)}
{v(1/y)+P_2(1/y)-L(y)^{-1}v(y)}.
\tag{6}
$$

The denominator tends to one. Thus, already for \(g>0\),

$$
\frac{P_1(y)}{P_2(y)}
=1+O(e^{-2\pi g/y}),
\qquad
\log\frac{P_1(y)}{P_2(y)}
=O(e^{-2\pi g/y}).
\tag{7}
$$

There is no extra vacuum approximation error in (5) or (7): cancellation occurred in (3) before estimation.

## Cumulative order theorem

Define the right-continuous total primary counts

$$
N_i(D)=\mu_i([0,D]),\qquad H(D)=N_1(D)-N_2(D).
\tag{8}
$$

**Theorem.** Suppose both exact spectra have the same \(c\), unit vacuum and a common gap \(g>a\). If \(H\) is eventually nonnegative, or eventually nonpositive, then \(N_1=N_2\) everywhere. Equivalently, if the total dimension distributions differ, then for every finite \(R\) there are \(D_+,D_->R\) with

$$
N_1(D_+)>N_2(D_+),\qquad
N_1(D_-)<N_2(D_-).
\tag{9}
$$

This concerns total dimension distributions. Two spectra with different spin assignments but identical total counts are not distinguished by the theorem.

**Proof.** All-temperature convergence makes each cumulative count exponentially integrable at every positive rate. For example, for any \(s>0\),

$$
N_i(D)\le e^{sD}P_i(s/(2\pi)).
$$

Taking \(s<t\) justifies integration by parts and gives

$$
\mathcal F(t):=\int_0^\infty H(D)e^{-tD}\,dD
=\frac{P_1(t/(2\pi))-P_2(t/(2\pi))}{t}.
\tag{10}
$$

Equation (5), with \(t=2\pi y\), implies

$$
\mathcal F(t)
=O\!\left(t^{-2}e^{-\kappa/t-at}\right),
\qquad
\kappa=4\pi^2(g-a)>0.
\tag{11}
$$

In particular \(\mathcal F(t)\) tends to zero faster than every positive power of \(t\).

It suffices to treat eventual nonnegativity. Choose \(L<\infty\) with \(H(D)\ge0\) for \(D>L\). Write

$$
d\nu_+(D)=H_+(D)\,dD,
\qquad
d\nu_-(D)=H_-(D)\,dD.
$$

The negative measure is finite and supported on \([0,L]\); let its mass be \(M\). Since \(\mathcal F(t)\to0\), monotone convergence applied to the positive measure gives

$$
\nu_+([0,\infty))
=\lim_{t\downarrow0}\int e^{-tD}\,d\nu_+
=\lim_{t\downarrow0}\left[\mathcal F(t)+\int e^{-tD}\,d\nu_-\right]
=M.
\tag{12}
$$

Both measures are therefore finite, with equal mass. Only now define \(\mathcal F(0)=0\).

For each fixed integer \(m\ge1\), a finite difference of the Laplace transform is exactly

$$
\frac1{t^m}\sum_{j=0}^m(-1)^j\binom mj\mathcal F(jt)
=\int\left(\frac{1-e^{-tD}}{t}\right)^m d(\nu_+-\nu_-)(D).
\tag{13}
$$

Every term on the left tends to zero by (11), including the zero term by its definition. As \(t\downarrow0\), the nonnegative integrand on the right increases to \(D^m\). Monotone convergence for \(\nu_+\), and bounded convergence on the compact support of \(\nu_-\), establish finite equal moments:

$$
\int D^m\,d\nu_+
=\int D^m\,d\nu_-
\le ML^m.
\tag{14}
$$

For \(R>L\),

$$
\nu_+([R,\infty))
\le R^{-m}\int D^m\,d\nu_+
\le M(L/R)^m.
$$

Sending \(m\to\infty\) shows that \(\nu_+\) is also supported on \([0,L]\). If \(L=0\), both measures already have zero mass. Otherwise, equality of all moments and uniform polynomial approximation on \([0,L]\) imply \(\nu_+=\nu_-\). Since they are the positive and negative parts of the same signed density, \(H=0\) almost everywhere. Right continuity of \(H\) upgrades this to equality at every \(D\). Replacing \(H\) by \(-H\) treats eventual nonpositivity. This proves the theorem.

### Consequence for conversion

Suppose a fixed positive modular high-gap reference is quantized into another exact spectrum with the same unit vacuum and gap still above \(a\). If the two total dimension distributions differ, their cumulative discrepancy must take both signs arbitrarily far out. A quantization whose cumulative count stays everywhere, or eventually, below the reference cannot itself be the exact target. The same holds for cumulative count above the reference. For a continuous reference and an integer atomic target, the distributions necessarily differ.

A coefficient-preserving one-sided motion of dimensions is even more rigid. If every labeled dimension moves upward, the target cumulative count is everywhere below the reference; if every dimension moves downward, it is everywhere above. Provided both endpoints satisfy the theorem's hypotheses, the total Laplace sums must agree. But their termwise Laplace differences all have one sign, so every labeled displacement is zero. This conclusion does not require bounded displacements. It assumes positivity, fixed multiplicities, and convergent admissible endpoints; it does not establish that an arbitrary displacement produces such an endpoint.

### Threshold test

The strict inequality \(g>a\) is essential to the flatness in (11). At \(g=a\), that bound is only \(O(t^{-2})\). There is an explicit positive homogeneous modular block at precisely this threshold:

$$
\mathcal B_c(\tau,\bar\tau)
=\frac1{|\eta(\tau)|^2}
\sum_{m,n\in\mathbb Z}
q^{(m+n)^2/4}\bar q^{(m-n)^2/4}.
\tag{15}
$$

Interpret (15) in the \(c>1\) nonvacuum Virasoro basis. Its primary weights are

$$
h_{m,n}=\frac a2+\frac{(m+n)^2}{4},\qquad
\bar h_{m,n}=\frac a2+\frac{(m-n)^2}{4}.
\tag{16}
$$

All are strictly positive, their spins \(mn\) are integers, their dimensions are \(a+(m^2+n^2)/2\), and their multiplicities after combining coincident pairs are positive integers. Local finiteness and all-temperature convergence follow from the Gaussian lattice sum. The block has no vacuum and has lowest primary dimension exactly \(a\).

For completeness, its full modularity follows directly from Poisson summation. Its numerator is

$$
\Theta(x,y)=\sum_{m,n}e^{-\pi y(m^2+n^2)+2\pi ixmn}.
$$

The Gaussian matrix \(A=\left(\begin{smallmatrix}y&-ix\\-ix&y\end{smallmatrix}\right)\) has determinant \(x^2+y^2\). Under \(S\), the corresponding matrix becomes \(A^{-1}\). Two-dimensional Poisson summation gives \(\Theta(-1/\tau)=|\tau|\Theta(\tau)\), which cancels the transformation of \(|\eta|^2\). Integer spin gives \(T\) invariance.

Its raw primary thermal sum satisfies

$$
P_{\mathcal B}(y)
=e^{-2\pi ay}\left(\sum_{m\in\mathbb Z}e^{-\pi ym^2}\right)^2
\sim y^{-1}e^{-2\pi ay}.
\tag{17}
$$

Thus its cumulative Laplace transform has the \(t^{-2}\) behavior excluded by (11) when \(g>a\). Conditional on the existence of a unit-vacuum exact reference with gap at least \(a\), adding \(\mathcal B_c\) gives a distinct exact spectrum with the same vacuum, gap at least \(a\), and cumulative count everywhere larger. This is a threshold mechanism, not an unconditional construction of that missing reference or a counterexample to C.

## Bounded shift test

Now let a positive exactly modular reference have raw sum \(P_d\). Suppose a chosen integer multiplicity rounding on a discrete support produces

$$
P_m(y)=\sum_n m_ne^{-2\pi y\Delta_n},
\qquad m_n\in\mathbb Z_{>0}.
$$

Assume this sum converges at every temperature. If a subsequent correction keeps the \(m_n\) and moves every dimension by at most \(B<\infty\), positivity gives

$$
e^{-2\pi yB}P_m(y)
\le P_{\mathrm{target}}(y)
\le e^{2\pi yB}P_m(y).
\tag{18}
$$

If the target is exactly modular with the same unit vacuum and both reference and target have gap at least \(g>0\), (7) and (18) imply the necessary condition

$$
\boxed{
\left|\log\frac{P_m(y)}{P_d(y)}\right|
\le2\pi By+O(e^{-2\pi g/y})
\qquad(y\downarrow0).
}
\tag{19}
$$

A nonunit limiting thermal amplitude after rounding rules out bounded repair. So does a relative rounding error proportional to \(\sqrt y\), even though that error tends to zero. A leading Cardy exponent alone is insufficient to check (19). The condition is necessary, not sufficient; no proposed high-gap reference is known here to satisfy the entire correction problem.

There is a direct linearized range statement. For bounded dimension shifts \(u_n\) at the exactly modular reference, the variation of the reduced sum is

$$
H_u(y)=-2\pi y^{3/2}e^{2\pi ay}
\sum_n d_nu_ne^{-2\pi y\Delta_n}.
$$

Writing \(F_d(y)\) for the reduced modular reference, positivity and \(F_d(y)=F_d(1/y)\) give

$$
\frac{|H_u(y)-H_u(1/y)|}{F_d(y)}
\le2\pi\|u\|_\infty
\left[y+\frac1y\frac{P_d(1/y)}{v(1/y)+P_d(1/y)}\right]
=2\pi\|u\|_\infty y
+O\!\left(\|u\|_\infty y^{-1}e^{-2\pi g/y}\right).
\tag{20}
$$

Consequently, a normalized rounding crossing residual larger than \(O(y)\) cannot lie in this bounded-shift linearized range. Unlike a generic compactness argument, (19) and (20) can test the particular residual of a specified rounding rule.

## Analytic Newton test

This section specifies a support-preserving chart and refutes a usual Banach-space surjectivity claim for its crossing derivative. It does not assume the center of the chart is modular.

Start with positive integer \(m_n\), integer spins \(J_n\), locally finite dimensions \(\Delta_n\), and all-temperature convergence. Choose a lower floor \(g\) strictly below the gap and positive numbers

$$
0<b_n\le\min\left\{1,\frac{\Delta_n-|J_n|}{2},\frac{\Delta_n-g}{2}\right\}.
\tag{21}
$$

For \(u\in\ell^\infty\) with \(\|u\|_\infty\le1\), replace \(\Delta_n\) by \(\Delta_n+b_nu_n\), leaving every spin, multiplicity, and the unit vacuum unchanged. Every real spectrum in this chart has strict \(\Delta_n+b_nu_n>|J_n|\), gap greater than \(g\), local finiteness, and convergence at every temperature. Bounded shifts prove the last two statements; no uniform lower bound on twist was assumed.

Put

$$
\phi_n(x,y)=\sqrt y\,e^{-2\pi y(\Delta_n-a)+2\pi ixJ_n},
\qquad
g_n=(I-S)[-2\pi y\,m_nb_n\phi_n].
\tag{22}
$$

The derivative of the crossing residual at \(u=0\) is

$$
Au=\sum_n u_ng_n.
\tag{23}
$$

For a compact physical domain \(K\), set

$$
\eta=\min_{K\cup S(K)}y>0,\qquad
Y=\max_{K\cup S(K)}y,\qquad
C_K=4\pi Y^{3/2}e^{2\pi aY}.
$$

Then

$$
\|g_n\|_{C(K)}\le C_Km_nb_ne^{-2\pi\eta\Delta_n}.
\tag{24}
$$

Let \(A_R\) retain only dimensions at most \(R\); it has finite rank. With \(M_m(t)=\sum_n m_ne^{-2\pi t\Delta_n}\),

$$
\|A-A_R\|
\le C_K\sum_{\Delta_n>R}m_nb_ne^{-2\pi\eta\Delta_n}
\le C_KM_m(\eta/2)e^{-\pi\eta R}.
\tag{25}
$$

Thus \(A:\ell^\infty\to C(K)\) is compact.

The same conclusion holds in a Banach space of analytic residuals, so the obstruction does not depend on adding arbitrary nonanalytic functions to the target. Complexify \(x,y\) near \((0,1)\), using the polydisc

$$
U=\{|x|<1/20,\ |y-1|<1/20\}.
$$

The complexified modular operation is

$$
(x,y)\longmapsto
\left(-\frac{x}{x^2+y^2},\frac{y}{x^2+y^2}\right).
$$

It is regular on \(U\). Both before and after this operation, \(\operatorname{Re}y-|\operatorname{Im}x|>4/5\), and the relevant \(|y|\) are bounded by two. To check the transformed bound, write \(d=x^2+y^2\), \(x'=-x/d\), \(y'=y/d\). Then \(|d-1|<0.105\), \(|y'-1|<0.055/0.895\), and \(|x'|<0.05/0.895\), so

$$
\operatorname{Re}y'-|\operatorname{Im}x'|
>1-\frac{0.105}{0.895}>\frac45.
$$

The principal square root is regular there. Since \(|J_n|<\Delta_n\), each column in (22) is bounded holomorphic on \(U\), with a bound of the form (24), now in \(H^\infty(U)\) and with \(\eta=4/5\). Hence (25) proves compactness in this analytic Banach norm as well. The nonlinear spectral map is analytic from bounded \(\ell^\infty\) balls into this space, by the same normally convergent exponential series.

An exact zero of the crossing residual on the physical slice of \(U\) would give full \(S\) invariance by real analytic continuation on the upper half-plane: every spectrum in the chart already converges at all temperatures. Its integer spins give \(T\) invariance. Thus the analytic residual tests the global equation through a neighborhood, rather than a finite modular jet.

If the support is infinite, this derivative has infinite rank. Local finiteness permits selection of arbitrarily many atoms with distinct dimensions greater than \(a\). A finite relation between their columns, restricted to \(x=0\), would imply

$$
P(1/t)=t^3P(t),\qquad
P(t)=\sum_{k=1}^N\alpha_ke^{-2\pi E_kt},\quad E_k>0,
\tag{26}
$$

first near \(t=1\) and then at every real \(t>0\) by analyticity. The right side is smaller than every power of \(1/t\) at infinity. Analyticity of the finite exponential sum \(P(z)\) at zero forces all its Taylor coefficients to vanish. Thus \(P\) is identically zero and all \(\alpha_k\) vanish, since the \(E_k\) are distinct.

Let \(Y_A\) be the closed linear span of these crossing columns in \(H^\infty(U)\). It is an infinite-dimensional Banach space, and \(A\) takes values in it by normal convergence. A compact operator cannot surject onto an infinite-dimensional Banach space: the open mapping theorem and compactness would make its unit ball compact. Therefore

$$
A:\ell^\infty\longrightarrow Y_A
\quad\text{is not surjective and has no bounded right inverse.}
\tag{27}
$$

This refutes a Banach implicit-function argument whose codomain is this natural analytic completion of the derivative's own residual span. It does not exclude a stronger target norm in which the derivative is no longer compact, a scale of function spaces with norm loss, or a smaller residual class for which an inverse is proved separately. In particular, failure on the completed residual space alone does not show that a specific integer rounding residual is outside the range.

One necessary test for an individual residual follows directly from (25). If \(Au=r\), then

$$
\operatorname{dist}\!\left(r,\operatorname{span}\{g_n:\Delta_n\le R\}\right)
\le\|u\|_\infty C_KM_m(\eta/2)e^{-\pi\eta R},
\tag{28}
$$

with the corresponding constant in the chosen compact or analytic norm. An unbounded ratio of the left side to the tail bound proves that no linear correction with bounded chart coordinates exists. It also excludes a linear correction from any uniformly bounded physical dimension shifts: replace \(g_n\) by \(g_n/b_n\), which leaves each finite span unchanged, and repeat (25) using \(\|g_n/b_n\|\le C_Km_ne^{-2\pi\eta\Delta_n}\).

## Prerequisite for rounding

If a real-positive discrete reference has coefficients \(d_n>0\), all-temperature convergence of \(\sum_n d_ne^{-s\Delta_n}\) does not by itself permit upward integer rounding. With \(m_n=\lceil d_n\rceil\), the inequalities

$$
1\le m_n\le d_n+1
$$

show that rounded convergence at every temperature is equivalent to the additional unweighted support-count condition

$$
\sum_n e^{-s\Delta_n}<\infty
\qquad\text{for every }s>0.
\tag{29}
$$

For example,

$$
\Delta_n=g+\log\log(n+e),\qquad J_n=0,\qquad d_n=e^{-n}
$$

has locally finite strictly nonchiral support and weighted convergence at every temperature. Upward rounding gives \(m_n=1\), and the resulting sums diverge at every temperature. Any uniformly bounded dimension shifts preserve this divergence. This example is not asserted modular; it demonstrates a condition that a proposed modular reference must separately supply.

For a continuous reference, a different chart issue arises. A spinwise \(C^1\) transport \(\Delta\mapsto\Delta+u_J(\Delta)\) with \(\|u_J'\|_\infty<1\) is locally bi-Lipschitz and preserves absolute continuity. It cannot convert a nonzero continuous component into a discrete spectrum. Quantizing by collapsing intervals leaves this small \(C^1\) chart. Arbitrary bounded measurable transports are outside this argument and may collapse intervals; the obstruction is not a claim about all transport schemes.

## Harmonic inversion and coefficient positivity

A correction estimate in modular function norms does not by itself control the signs of the primary spectral measure. This section gives explicit smooth, fully modular corrections that tend to zero in every fixed spectral Sobolev norm, and in every derivative on compact subsets of the upper half-plane, while their spin-one spectral measures retain a nonzero amount of negative mass on one fixed energy interval. Adding a fixed multiple of these corrections to any reference with bounded local spin-one density produces negative primary density. The construction does not need an eligible high-gap reference and does not supply one.

The correction is an auxiliary signed continuous spectrum. Its full scalar inverse is an ordinary measure of finite total variation, not a formal finite part. Together with an all-spin absolute thermal bound, this makes the positivity failure a statement about actual spectral measures. The construction retains full modularity, strict positive chiral weights and any separately prescribed vacuum, but does not retain primary positivity or discreteness. The central charge is fixed while the harmonic frequency tends to infinity.

### Normalization

Put

$$
a=\frac{c-1}{12}>0,\qquad E=\Delta-a,\qquad
F(\tau)=\sqrt y\,|\eta(\tau)|^2Z(\tau),\qquad
\mathscr D=-y^2(\partial_x^2+\partial_y^2).
\tag{30}
$$

The modular inner product uses \(dx\,dy/y^2\) on the standard fundamental domain. Let \(\mathcal E_s\) denote the Eisenstein series with constant Fourier coefficient \(y^s+\varphi(s)y^{1-s}\), and define

$$
\Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s),\qquad
\varphi(s)=\frac{\Lambda(1-s)}{\Lambda(s)},\qquad
\mathcal E_t^*=\Lambda(1/2+it)\mathcal E_{1/2+it}.
\tag{31}
$$

These conventions, the Eisenstein functional equation and the continuous spectral measure \(dt/(4\pi)\) are those of [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, arXiv:2107.10744v3, 27 May 2022, equations (2.7)–(2.10) and (A.2)–(A.4)](https://arxiv.org/html/2107.10744v3). The functional equation makes \(\mathcal E_t^*\) real and even in \(t\). Its constant Fourier coefficient is \(2\sqrt y\,\operatorname{Re}[\Lambda(1/2+it)y^{it}]\). At every nonzero integer spin \(j\), its coefficient is

$$
2\sqrt y\,\tau_{it}(|j|)K_{it}(2\pi|j|y),\qquad
\tau_{it}(n)=n^{-it}\sigma_{2it}(n)\in\mathbb R,\qquad
|\tau_{it}(n)|\le d(n),
\tag{32}
$$

where \(d(n)\) is the divisor-counting function. Pairing divisors \(d\) and \(n/d\) proves reality, and the triangle inequality proves the bound. In particular, \(\tau_{it}(1)=1\). Also \(\mathscr D\mathcal E_t^*=(1/4+t^2)\mathcal E_t^*\).

Fix \(\delta>0\) and a nonzero even function \(\beta\in C_c^\infty(\mathbb R)\), with \(\beta\ge0\) and support in \([-\delta,\delta]\). For \(T>\delta\), set

$$
\beta_T(t)=\beta(t-T),\qquad
B=\int_{-\delta}^{\delta}\beta(v)\,dv>0,\qquad
H_T(\tau)=\int_0^\infty\beta_T(t)\mathcal E_t^*(\tau)\,dt.
\tag{33}
$$

Every \(H_T\) is a real, smooth, exactly \(S,T\)-modular function. No cutoff in spin or modular derivatives is taken.

### Smallness in modular function norms

**Lemma.** For every fixed nonnegative integer \(m\), the packet belongs to the domain of \((1+\mathscr D)^m\), and

$$
\begin{aligned}
\|(1+\mathscr D)^mH_T\|_2^2
&=2\pi\int_0^\infty\beta_T(t)^2
\left(\frac54+t^2\right)^{2m}
|\Lambda(1/2+it)|^2\,dt\\
&=O_{\beta,m}\!\left(T^{4m}\log^2T\,e^{-\pi T}\right).
\end{aligned}
\tag{34}
$$

Consequently \(H_T\to0\) in every fixed spectral Sobolev norm, and in \(C^r(K)\) for every fixed nonnegative integer \(r\) and compact \(K\subset\mathbb H\).

**Proof.** In the full-line spectral convention, the compatible coefficient representing (33) is

$$
\alpha_T(t)=2\pi\beta(|t|-T)\Lambda(1/2+it).
$$

It obeys \(\alpha_T(-t)=\varphi(1/2+it)\alpha_T(t)\). Thus the positive- and negative-frequency terms represent the same completed Eisenstein mode, rather than independent copies. Plancherel gives the first identity in (34), including its factor \(2\pi\).

Square-integrability can also be seen directly at the cusp. The constant Fourier coefficient of \(H_T\) is \(\sqrt y\) times a Schwartz function of \(\log y\): it is the Fourier transform of a smooth compactly supported function of \(t\). Its squared norm in the cusp reduces to an integrable function of \(\log y\). The nonzero Fourier coefficients decay exponentially in \(y\). Multiplication of the harmonic weight by any fixed power of \(5/4+t^2\) preserves these properties.

Gamma reflection, in the form [DLMF 5.4.4](https://dlmf.nist.gov/5.4.E4), gives

$$
|\Lambda(1/2+it)|^2
=\frac{|\zeta(1+2it)|^2}{\cosh(\pi t)}.
$$

The elementary bound \(\zeta(1+2it)=O(\log t)\) follows from Euler summation with a cutoff comparable to \(t\). Since \(\beta_T\) has fixed support width, the second line of (34) follows. Local elliptic regularity for \(1+\mathscr D\), followed by Sobolev embedding on a compact neighborhood of \(K\), bounds any prescribed \(C^r(K)\) norm by finitely many norms in (34). This proves the final assertion. These are spectral Sobolev norms on the modular quotient; no claim about an unspecified uniform Euclidean norm throughout the cusp is used.

### Full signed primary measure

The [integral representation DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9), with \(E=|j|\cosh u\), gives

$$
K_{it}(2\pi|j|y)
=\int_{|j|}^\infty e^{-2\pi yE}
\frac{\cos(t\,\operatorname{arcosh}(E/|j|))}
{\sqrt{E^2-j^2}}\,dE.
$$

Therefore the nonzero-spin density of \(H_T/\sqrt y\) is the ordinary locally integrable function

$$
\rho_{T,j}(E)
=\frac{2\mathbf1_{E>|j|}}{\sqrt{E^2-j^2}}
\int_0^\infty\beta_T(t)\tau_{it}(|j|)
\cos\!\left(t\,\operatorname{arcosh}(E/|j|)\right)dt,
\qquad j\ne0.
\tag{35}
$$

The endpoint singularity is integrable. There is no endpoint atom in this formula.

The scalar inverse requires a separate convergence argument. Define, for each fixed \(T>\delta\),

$$
\begin{aligned}
b_T(t)&=\frac{\beta_T(t)\Lambda(1/2+it)(2\pi)^{-it}}{\Gamma(-it)},\\
\rho_{T,0}(E)&=2\operatorname{Re}\int_0^\infty
b_T(t)E^{-1-it}\,dt,\qquad E>0.
\end{aligned}
\tag{36}
$$

Extend \(b_T\) by zero outside its positive compact support. It is a smooth compactly supported function. Its Fourier transform in \(v=\log E\) is Schwartz, so

$$
\int_0^\infty|\rho_{T,0}(E)|\,dE
\le2\int_{\mathbb R}
\left|\int_0^\infty b_T(t)e^{-itv}\,dt\right|dv<\infty.
$$

The primitive

$$
N_T(E)=2\operatorname{Re}\int_0^\infty
\frac{b_T(t)}{-it}E^{-it}\,dt
\tag{37}
$$

has derivative \(\rho_{T,0}\) and tends to zero at both \(E\downarrow0\) and \(E\to\infty\). This follows again from the Schwartz Fourier transform, because the support of \(b_T\) stays away from \(t=0\). For \(s=2\pi y>0\), integration by parts is now justified with no endpoint term. Fubini in the primitive integral is justified by \(|E^{-it}|=1\), compact \(t\) support and the integrability of \(e^{-sE}\). Hence

$$
\begin{aligned}
\int_0^\infty e^{-2\pi yE}\rho_{T,0}(E)\,dE
&=s\int_0^\infty e^{-sE}N_T(E)\,dE\\
&=2\operatorname{Re}\int_0^\infty
\frac{b_T(t)}{-it}\Gamma(1-it)s^{it}\,dt\\
&=2\operatorname{Re}\int_0^\infty
\beta_T(t)\Lambda(1/2+it)y^{it}\,dt.
\end{aligned}
\tag{38}
$$

The last step uses \(\Gamma(1-it)=(-it)\Gamma(-it)\). Equation (38) is exactly the scalar Fourier coefficient of \(H_T/\sqrt y\). It establishes the inverse as an ordinary finite signed measure and introduces no threshold atom or finite-part distribution. In particular, the total signed scalar mass is \(N_T(\infty)-N_T(0)=0\).

Every nonzero spin also has an absolute thermal bound. Using (32), (35), and the same Bessel integral at \(t=0\), one obtains

$$
\begin{aligned}
\int_{|j|}^\infty e^{-2\pi yE}|\rho_{T,j}(E)|\,dE
&\le2B\,d(|j|)K_0(2\pi|j|y),\\
\sum_{j\ne0}\int_{|j|}^\infty
e^{-2\pi yE}|\rho_{T,j}(E)|\,dE
&\le4B\sum_{j=1}^\infty d(j)K_0(2\pi jy)<\infty.
\end{aligned}
\tag{39}
$$

The last series converges for every \(y>0\), since \(K_0(2\pi jy)=O_y(j^{-1/2}e^{-2\pi jy})\). Together with the finite total variation of (36), this proves absolute all-temperature convergence of the full signed primary measure. It also proves finite total variation below every fixed total dimension: only finitely many spins have \(|j|\le E\) in that range. These statements concern local finiteness of a measure, not the finite number of primary weight pairs required in the discrete class.

At the target central charge, the associated primary weights are

$$
h=\frac{a+E+j}{2},\qquad
\bar h=\frac{a+E-j}{2}.
$$

The scalar density has \(E>0\), and each nonzero-spin density has \(E>|j|\), so both weights are strictly positive. No vacuum or chiral primary is added. Thus \(H_T/(\sqrt y|\eta|^2)\) has a genuine signed Virasoro-primary expansion satisfying the stated support and convergence properties, as well as full \(S,T\) modularity. It is continuous and signed; it is not an element of \(\mathcal T_c\).

### Persistent variation on a fixed interval

Define the cosine transform

$$
C_\beta(u)=\int_{-\delta}^{\delta}\beta(v)\cos(vu)\,dv.
$$

Choose once and for all a nondegenerate closed interval \(U=[u_1,u_2]\subset(0,\pi/(2\delta))\), and write \(I=[\cosh u_1,\cosh u_2]\). Then \(C_\beta(u)\ge B\cos(\delta u_2)>0\) on \(U\). Since \(\beta\) is even and \(\tau_{it}(1)=1\), the spin-one measure under \(E=\cosh u\) is exactly

$$
\rho_{T,1}(E)\,dE
=2C_\beta(u)\cos(Tu)\,du.
\tag{40}
$$

**Proposition.** Let \(\mu_{T,1}\) be the spin-one signed measure in (40). Its positive and negative parts on the fixed interval \(I\) obey

$$
\begin{aligned}
|\mu_{T,1}|(I)
&\longrightarrow\frac4\pi\int_U C_\beta(u)\,du>0,\\
\mu_{T,1}^+(I),\ \mu_{T,1}^-(I)
&\longrightarrow\frac2\pi\int_U C_\beta(u)\,du>0.
\end{aligned}
\tag{41}
$$

In contrast, \(H_T\to0\) in all the modular function norms in (34) and locally in \(C^\infty\).

**Proof.** The means of the periodic functions \(|\cos v|\), \((\cos v)_+\), and \((\cos v)_-\) are \(2/\pi\), \(1/\pi\), and \(1/\pi\), respectively. For any continuous weight on \(U\), averaging these functions at frequency \(T\to\infty\) gives their means times the integral of the weight. This follows, for example, by uniform trigonometric approximation and the Riemann–Lebesgue lemma. Apply this to the weight \(2C_\beta\) in (40). The change of variable is a bijection on these fixed intervals and preserves the masses of the positive, negative and total-variation measures. This proves (41).

Thus inverse transformation from modular functions to even the local spin-one spectral measure is not continuous from these modular Sobolev norms, or from local \(C^\infty\) convergence, into total variation on \(I\). The signed spin-one measures themselves converge weakly to zero on this interval; their positive and negative parts do not. This is an explicit failure of coefficient control, not a failure of modularity or of the inverse formula.

### Perturbation of a reference

**Proposition.** Suppose a reference reduced partition function \(F_{\mathrm{ref}}\) has, on the fixed spin-one interval \(I\), a nonnegative density \(r_{\mathrm{ref}}(E)\) whose pullback

$$
q(u)=r_{\mathrm{ref}}(\cosh u)\sinh u
$$

is bounded on \(U\). Then one fixed multiplier \(A>0\), independent of \(T\), makes

$$
F_T=F_{\mathrm{ref}}+A H_T
\tag{42}
$$

have a negative spin-one spectral part of mass bounded below on \(I\) for all sufficiently large \(T\). Nevertheless \(F_T-F_{\mathrm{ref}}\to0\) in every fixed spectral Sobolev norm and locally in \(C^\infty\). This statement assumes no global existence or positivity theorem for a reference; it applies to any reference satisfying the displayed local density hypothesis.

**Proof.** Put \(M=\|q\|_{L^\infty(U)}\), \(c_0=\min_U C_\beta>0\), and choose \(A\) with \(Ac_0\ge M+1\). On

$$
S_T=\{u\in U:\cos(Tu)\le-1/2\},
$$

the perturbed density in \(u\) is

$$
q(u)+2A C_\beta(u)\cos(Tu)
\le M-Ac_0\le-1.
$$

The set where \(\cos v\le-1/2\) occupies one third of each period, so \(|S_T|\to|U|/3\). Therefore the negative part \(\nu_{T,1}^-\) of the perturbed spin-one measure satisfies

$$
\nu_{T,1}^-(I)\ge|S_T|\ge\frac{|U|}{4}
\qquad\text{for every sufficiently large }T.
\tag{43}
$$

The norm assertions follow from (34), because \(A\) is fixed. The same argument would work with any fixed positive lower bound in place of one. The multiplier may depend on the reference, the fixed central charge and the chosen interval; no uniform bound as \(c\to\infty\) is asserted.

There is a published continuous reference to which this local test applies. [Di Ubaldo–Perlmutter, arXiv:2308.01787v1, 3 August 2023, equations (5)–(13) and Appendix B](https://arxiv.org/html/2308.01787v1) gives a fully modular unit-vacuum construction and states positivity for sufficiently large \(\xi=(c-1)/24\). Taking \(\xi=2k\) gives the allowed charges \(c=48k+1\). Fix one sufficiently large charge in that stated positive regime. Its spin-one continuum is smooth on every compact interval \(E>1\), so it satisfies the local hypothesis above. The positivity down to the smallest allowed charges is described in that source as numerical evidence; no assertion for every \(k\ge1\) is needed here. The published reference claim is an input to this application, not a new consequence of the instability proof.

For this reference, (42) retains exact \(S,T\) modularity, the prescribed unit Virasoro vacuum, strict \(h,\bar h>0\) for the nonvacuum signed measure, and absolute all-temperature convergence. It fails primary positivity by (43). The reference itself has a continuous component and gap exactly \(a\). Its positive scalar threshold atom is unchanged, since (36) adds no atom at \(E=0\); therefore the perturbed signed spectrum also has support infimum \(a\), rather than a gap above \(a\). Neither the reference nor its perturbations meet the discrete target class. Also \(F_{\mathrm{ref}}\) itself is not in modular \(L^2\) because of its vacuum growth: only the difference in (42) is measured in the norms above.

### Consequence and review

A correction theorem formulated through small modular Sobolev norms or local smooth convergence still requires a separate estimate on its actual inverse primary measure. Positive weights in the completed Eisenstein expansion do not provide that estimate: the packets in (33) already have such weights, yet (41) gives persistent negative spectral mass. Applying a sufficiently large fixed multiplier produces the same defect around the stated continuous reference, even though the modular correction tends to zero in every fixed norm considered here.

This does not exclude an inverse theorem for specially constrained residuals, a norm that directly controls the spectral measure, or a coupled correction that proves every required coefficient inequality. It supplies neither a positive discrete reference obtained by relaxing integrality alone, nor a positive continuous reference with a fixed gap margin above \(c/12\). The full Conjecture C construction problem remains open.

The inverse Bessel normalization, scattering-compatible Plancherel coefficient, spectral Sobolev estimate, fixed-interval variation limits and perturbation lower bound were independently checked. The full scalar primitive argument and all-spin thermal variation estimate were included to distinguish an ordinary signed spectral measure from a merely formal inverse. The versioned external sources above were inspected on 12 September 2026; DLMF was version 1.2.7, released 15 June 2026. No finite-jet computation or numerical positivity extrapolation enters the propositions proved here.

## Relation to the existing route

The [growing-jet theorem](growing-jet-route.md) proves finite-dimensional right-inverse estimates in a specified derivative range. Its witnesses have finite primary support and do not obey full thermal modularity. Equation (27) identifies why a fixed Banach inverse bound cannot be inferred by simply completing that finite-dimensional target. The cumulative theorem and (19) impose additional exact conditions on an eventual global correction; they are not additional finite jet constraints.

The [shared-schedule criterion](global-primal-reassessment.md) remains a separate route to exact integer compactness with strict chiral support. The chart (21) preserves strict support around a fixed spectrum, but supplies neither such a spectrum nor the shared schedule needed to construct it by compactness.

The checked external motivation is [Keller–Maloney, arXiv:1407.6008v1, 22 July 2014, §5 near Equation (104)](https://arxiv.org/html/1407.6008v1), accessed 12 September 2026. That passage asserts a discrete modular completion involving order-one changes of weights. It gives no right-inverse estimate or rounding asymptotic that verifies the mechanisms tested here. This observation concerns the displayed argument, not the impossibility of every completion.

## Verification

The lead derived the cumulative-order theorem. The investigator independently checked exact vacuum cancellation, the constant \(\kappa=4\pi^2(g-a)\), exponential integrability of the cumulative difference, the order of the mass and finite-difference steps, moment finiteness, compact support from moment growth, right continuity, and the limitation to total dimension distributions. The threshold block was derived explicitly and sent to the lead as a conditional sharpness test.

A separate checker independently accepted the bounded-shift thermal obstruction, including the exact coefficient \(2\pi B\) and the absence of extra vacuum error, and the compactness tail estimate. The checker emphasized the necessary qualification about the norm of the residual space; it is included in (27). The explicit complex polydisc and infinite-rank proof are recorded here to make the analytic Banach conclusion independently checkable.

The lead then read the full draft and accepted its proofs. A fresh full-note reviewer independently accepted the cumulative theorem, threshold block, bounded repair estimates, explicit complex-domain bounds, passage from local to global modularity, infinite rank, compactness conclusion and rounding prerequisites. That review requested a clarification distinguishing bounded chart coordinates from bounded physical shifts in (28); the column rescaling justification is now stated there. A delegated source audit also checked the exact Keller–Maloney version, date and attribution. No numerical truncation or finite jet computation is used in these results.

No globally positive modular reference with conjecture-violating gap was produced. The surviving construction problem requires such a reference or an independent primal construction, a quantization obeying the necessary thermal and cumulative conditions, and an exact correction theorem for its actual residual while preserving every spectral requirement.
