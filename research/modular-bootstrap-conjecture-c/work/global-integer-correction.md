# Global integer correction

Date: 12 September 2026. Scope: Conjecture C and the exact spectrum class in [ENTRY.md](../ENTRY.md) and [the statement](../input/statement.md). This note gives necessary conditions and obstructions for turning a positive modular reference into a discrete integer spectrum. It does not supply a positive modular high-gap reference, construct an admissible counterexample, or prove C.

The main result is an order restriction on any two exact spectra above the threshold \(a=(c-1)/12\): unless their total dimension distributions agree, their cumulative primary counts differ with both signs arbitrarily far out in energy. A second result bounds the thermal error that bounded dimension shifts can repair. A third tests a specific infinite-dimensional Newton mechanism: its energy derivative is compact and fails surjectivity onto the analytic Banach completion of its own residual span.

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

## Relation to the existing route

The [growing-jet theorem](growing-jet-route.md) proves finite-dimensional right-inverse estimates in a specified derivative range. Its witnesses have finite primary support and do not obey full thermal modularity. Equation (27) identifies why a fixed Banach inverse bound cannot be inferred by simply completing that finite-dimensional target. The cumulative theorem and (19) impose additional exact conditions on an eventual global correction; they are not additional finite jet constraints.

The [shared-schedule criterion](global-primal-reassessment.md) remains a separate route to exact integer compactness with strict chiral support. The chart (21) preserves strict support around a fixed spectrum, but supplies neither such a spectrum nor the shared schedule needed to construct it by compactness.

The checked external motivation is [Keller–Maloney, arXiv:1407.6008v1, 22 July 2014, §5 near Equation (104)](https://arxiv.org/html/1407.6008v1), accessed 12 September 2026. That passage asserts a discrete modular completion involving order-one changes of weights. It gives no right-inverse estimate or rounding asymptotic that verifies the mechanisms tested here. This observation concerns the displayed argument, not the impossibility of every completion.

## Verification

The lead derived the cumulative-order theorem. The investigator independently checked exact vacuum cancellation, the constant \(\kappa=4\pi^2(g-a)\), exponential integrability of the cumulative difference, the order of the mass and finite-difference steps, moment finiteness, compact support from moment growth, right continuity, and the limitation to total dimension distributions. The threshold block was derived explicitly and sent to the lead as a conditional sharpness test.

A separate checker independently accepted the bounded-shift thermal obstruction, including the exact coefficient \(2\pi B\) and the absence of extra vacuum error, and the compactness tail estimate. The checker emphasized the necessary qualification about the norm of the residual space; it is included in (27). The explicit complex polydisc and infinite-rank proof are recorded here to make the analytic Banach conclusion independently checkable.

The lead then read the full draft and accepted its proofs. A fresh full-note reviewer independently accepted the cumulative theorem, threshold block, bounded repair estimates, explicit complex-domain bounds, passage from local to global modularity, infinite rank, compactness conclusion and rounding prerequisites. That review requested a clarification distinguishing bounded chart coordinates from bounded physical shifts in (28); the column rescaling justification is now stated there. A delegated source audit also checked the exact Keller–Maloney version, date and attribution. No numerical truncation or finite jet computation is used in these results.

No globally positive modular reference with conjecture-violating gap was produced. The surviving construction problem requires such a reference or an independent primal construction, a quantization obeying the necessary thermal and cumulative conditions, and an exact correction theorem for its actual residual while preserving every spectral requirement.
