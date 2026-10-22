# Elliptic coherent source alignment

The coherent mode from [elliptic-coherent-turning-obstruction.md](elliptic-coherent-turning-obstruction.md) has exponentially small outer-band response. This note compares that response with an actual signed source, retaining the distinction between a compact source and a global sub-Cardy CDF bound.

A sufficiently low compact prefix has a stronger exponential suppression than the outer response. On the occupied scalar row the same mode has a matching polynomial-times-exponential lower response, so the compact source is affordable in this individual channel. This does not give the lower Schur bound needed to preserve all old equations simultaneously. The evolving total-source decomposition and hybrid schedule are treated separately in [transport-source.md](transport-source.md).

## Source convention

Use \(b=\pi\sqrt3\), \(q=\sqrt3/2\), and the complex physical kernel \(G_N(E,J)\) from equation (5) of the coherent turning note. Its real part is an actual forbidden elliptic-jet combination. For a signed primary-measure discrepancy \(\nu\), define

\[
\mathscr S_N(\nu)=
\operatorname{Re}\sum_{J\in\mathbb Z}(-1)^J
\int G_N(E,J)\,d\nu_J(E).
\tag{1}
\]

Let \(U_J(E)=\nu_J([0,E])\). Whenever the thermal boundary term vanishes at infinity,

\[
\mathscr S_N(\nu)=
-\operatorname{Re}\sum_J(-1)^J
\int_0^\infty\partial_EG_N(E,J)\,U_J(E)\,dE.
\tag{2}
\]

If all old forbidden jets through degree \(L<N\) vanish on \(\nu\), then (1) is exactly the source paired with the new coefficient vector: the lower-degree counterterms in the product-to-jet expansion contribute zero. This identification does not assert that the source itself is small.

## Compact source bound

The Mehler identity also converges for

\[
1<t<1/q.
\]

In this range its exponent reverses sign. Maximizing over the real coordinate directions gives

\[
\boxed{
|G_N(E,J)|\le C_t t^{-N}e^{bEK_t},
\qquad
|\partial_EG_N(E,J)|
\le C_t b[1+t\sqrt{2N(2N-1)}]t^{-N}e^{bEK_t},
}
\tag{3}
\]

\[
C_t=\frac43(1-q^2t^2)^{-1/4},\qquad
K_t=\frac{t-1}{1-qt}>0.
\]

These estimates are uniform over \(E\ge|J|\), including the edges. The derivative follows from the same even-Hermite lowering identity as in the turning note: replacing a coordinate by a smaller one decreases the positive growth exponent, while the extra Gaussian decreases the integrand further.

For a source measure supported in \(0\le E\le R\), equation (3) gives

\[
|\mathscr S_N(\nu)|
\le C_t\|\nu\|_{\rm TV}\,t^{-N}e^{bRK_t}.
\tag{4}
\]

There is also a CDF version. Define

\[
\mathcal D_R(\nu)=
\sum_J\left[|U_J(R)|+\int_0^R|U_J(E)|\,dE\right].
\]

Keeping the endpoint term in finite-interval integration by parts yields

\[
|\mathscr S_N(\nu)|
\le C_t\{1+b[1+t\sqrt{2N(2N-1)}]\}
\mathcal D_R(\nu)\,t^{-N}e^{bRK_t}.
\tag{5}
\]

A compactly supported signed measure need not have a compactly supported CDF: its row totals may be nonzero. The term \(|U_J(R)|\) in (5) cannot be discarded without an additional zero-mass condition.

For \(R=o(N)\), choosing \(t=(1-\varepsilon)/q\) with

\[
\varepsilon=\sqrt{\frac{bR(1-q)}{qN}}
\]

when this is admissible gives, up to the logarithm of the source size,

\[
\log|\mathscr S_N|
\le N\log q
+2\sqrt{\frac{b(1-q)}qNR}
+O(R+\log N).
\tag{6}
\]

In particular, fixed compact support and subexponential source size produce rate \(q^N e^{o(N)}\). This decays much faster than the outer-band amplitude rate below.

For a linear prefix \(R=\rho N/b\), the explicit decay exponent is

\[
a_{\rm in}(\rho,t)=\log t-\rho\frac{t-1}{1-qt}.
\tag{7}
\]

It is positive for a suitable \(t>1\) whenever \(\rho<1-q\). A useful fixed choice is

\[
R=\frac{N}{20b},\qquad t=\frac{21}{20},
\]

\[
\boxed{
a_{\rm in}=
\log\frac{21}{20}
-\frac1{10(40-21\sqrt3)}.
}
\tag{8}
\]

Thus a prefix source of total variation or CDF size \(e^{O_a(\sqrt N)}\) satisfies

\[
|\mathscr S_N|\le e^{-a_{\rm in}N+O_a(\sqrt N)}.
\tag{9}
\]

## What a global CDF bound gives

Suppose instead that the source is not compact and, for every \(\eta>0\),

\[
\sum_J|U_J(E)|\le C_\eta(1+E)^k e^{\eta\sqrt E}
\tag{10}
\]

for a fixed finite \(k\). A rowwise sub-Cardy bound gives this form after including the number of allowed spin rows.

Using (2) and the \(0<t<1\) velocity bound gives an integral with exponent

\[
\eta\sqrt E-b\frac{1-t}{1+qt}E.
\]

Take \(t=1-\eta\sqrt{(1+q)/(4bN)}\). Completing the square in \(\sqrt E\) and absorbing polynomial factors gives

\[
\limsup_{N\to\infty}\frac1{\sqrt N}
\log|\mathscr S_N(\nu)|
\le\eta\sqrt{\frac{1+q}{b}}.
\]

Since \(\eta\) is arbitrary,

\[
\boxed{
|\mathscr S_N(\nu)|\le e^{o(\sqrt N)}
}
\tag{11}
\]

in the corresponding upper-bound sense. This estimate does not establish exponentially small alignment. Old-jet vanishing identifies the physical channel as in (1), but no further exponential gain follows from the absolute-value estimate just used. A stronger cancellation estimate would have to use additional structure of the actual evolving discrepancy.

## Matching scalar response

Let \(N\equiv0\pmod6\), put

\[
r=\frac1{\sqrt3},\qquad
\lambda=\frac1{3+\sqrt3}=\frac{1-r}{2},
\qquad
a_{\rm out}=1-r-\log\frac32>0.
\tag{12}
\]

At \(J=0\), \(bE=2N+s\), with \(s\) in any fixed bounded interval, the real forbidden mode has the asymptotic

\[
\boxed{
G_N(E,0)=(-1)^{N/6}
\frac{N^{-1/4}e^{-a_{\rm out}N-\lambda s}}
{6\sqrt2\,\pi^{1/4}\sqrt{1-r}}
\left[1+O(N^{-1})\right].
}
\tag{13}
\]

The estimate is uniform over that interval, and

\[
\frac{\partial_EG_N(E,0)}{G_N(E,0)}
=-b\lambda+O(N^{-1}),
\qquad
\frac{\partial_E^2G_N(E,0)}{G_N(E,0)}
=(b\lambda)^2+O(N^{-1}).
\tag{14}
\]

Here is the saddle calculation. Rotate the \(\phi=\pi/3\) polarization so that its square is \(q\). At \(x=y=T=bE\), the two terms of its even projection reduce, after removing the common phase \(e^{iN\pi/6}\), to

\[
\frac12e^{-T}\frac{2^NN!}{\sqrt{(2N)!}}q^N
\left[
L_N^{-1/2}\!\left(\frac{1+q}{q}T\right)
+L_N^{-1/2}\!\left(-\frac{1-q}{q}T\right)
\right].
\tag{15}
\]

Both coefficient integrals have saddle radius \(r=1/\sqrt3\) at \(T=2N\). The first gives the rate \(a_{\rm out}\), the factor \(N^{-1/4}\), and the shift \(e^{-\lambda s}\) in (13). The second has the strictly larger decay rate

\[
1+r-\log(3/2)=a_{\rm out}+2r.
\]

The \(\phi=\pi\) projected term has rate \(1-\log2>a_{\rm out}\). For \(N\equiv0\pmod6\), the forbidden projection is \(e^{iN\pi/6}/3\) times the first-phase expression minus the isotropic expression. This gives the constant in (13). Inserting the first and second rational derivative multipliers into the same saddle integrals gives (14); differentiating an unspecified error term is not required.

The squared rate \(2a_{\rm out}\) is exactly the rate \(c_*\) in the outer-band upper bound. Thus (13) matches that exponent on an actual integer-spin row.

## Actual one-channel capacity

The occupied-window theorem in [boundary-capacity.md](boundary-capacity.md) supplies, on row zero and in a fixed-width window centered at \(E=2N/b+O(1)\), actual positive mass at least

\[
c_aN^{-1}\exp\left(4\pi\sqrt{\frac{2aN}{b}}\right)
\tag{16}
\]

for sufficiently large \(N\). The same statement holds for the actual unit quantization and under its permitted previous bounded movements, as specified in that theorem.

All scalar velocities in this window have the same sign by (13)–(14). Consequently their aggregate absolute response is at least

\[
\boxed{
c_aN^{-5/4}
\exp\left[-a_{\rm out}N
+4\pi\sqrt{\frac{2aN}{b}}\right].
}
\tag{17}
\]

The unprojected squared sample norm has the corresponding lower bound

\[
c_aN^{-3/2}
\exp\left[-2a_{\rm out}N
+4\pi\sqrt{\frac{2aN}{b}}\right].
\tag{18}
\]

Equation (14) also bounds the local curvature by a fixed multiple of the response. Therefore an isolated scalar source much smaller than (17) can be corrected exactly by a common sufficiently small displacement of these actual nodes, while retaining their integer multiplicities and uncensored support. This is a one-channel statement; that displacement need not preserve the other old jets.

The constants in (8) and (12) satisfy

\[
\boxed{a_{\rm in}>a_{\rm out}.}
\tag{19}
\]

Numerically they are approximately \(0.02122\) and \(0.0171846\). Hence the compact-prefix source (9) is exponentially smaller than the actual response (17), even before using its positive Cardy mass factor. A geometric degree schedule with ratio greater than forty can place all earlier outer-band labels below \(N/(20b)\); the actual total-source bookkeeping for such a schedule belongs to the transport-source note.

## Required protected-source estimate

For a correction restricted to the outer band and bounded node movements, the full velocity upper bound gives the necessary channel budget

\[
|\mathscr S_N|
\le\operatorname{poly}_a(N)
e^{-a_{\rm out}N+O_a(\sqrt N)}
\times\text{allowed displacement scale}.
\tag{20}
\]

A global sub-Cardy CDF estimate of the form (11) does not verify (20). A compact low-energy total source does verify this necessary comparison, and equations (17)–(18) show that the mode has actual unprojected capacity at the matching exponential rate. Fresh donor sources can also share the small kernel when their CDF error is supported in the upward outer band.

The remaining distinction is decisive: the lower bounds (17)–(18) are for this physical mode before enforcing all old equations. The protected Schur response can be smaller. Completing a simultaneous correction requires a lower bound in the actual source direction after global old-jet protection, or a jointly invariant source norm that controls that projection. Neither the small singular-value upper bound nor this successful one-channel alignment settles that question.
