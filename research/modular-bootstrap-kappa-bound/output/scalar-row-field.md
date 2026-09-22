# Scalar field with the arithmetic denominator summed exactly

Date: 2026-09-23. For scalar output, the complete regular canonical kernel can be evaluated from finite spin-row moments and a single convergent power series in the output energy. Each arithmetic denominator sum is exactly a divisor sum divided by a zeta value. No finite Kloosterman matrix or denominator cutoff is needed.

This note gives a finite polynomial evaluator with a rigorous tail uniform on the complete scalar output interval \(0\le e\le C\). It also gives a denominator-one-source center with an explicit uncertainty for the actual vacuum source. The scalar rank correction is absent only for the square-root interpolant, or when its moment has otherwise been imposed. No scalar estimate here controls the nonzero output rows or the full inverse energy.

## Input and polynomial coefficient

Use either actual-source row profile from [row polynomial cost](row-polynomial-cost.md):

\[
a\ge100,\qquad b=a/10,\qquad C=a/4,\qquad
\alpha=9/40,\quad v=6/25,\quad \gamma=1/4,\quad U=va,\quad I=(\alpha a,U),
\]

\[
n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac},\qquad
f=n_a+r_a\quad\text{or}\quad f=n_a+\widetilde r_a.
\tag{1}
\]

Only integer input rows \(|J|\le b\) occur. Their ordinary measures are \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) for \(J\ne0\). The signed measure \(f\,d\omega\) has finite total variation

\[
T_f=\sum_J\int |f_J(E)|\,d\omega_J(E)<\infty
\]

and is supported in \(0<E\le U\). The source and output size estimates in the cited note give an explicit finite upper bound for \(T_f\). All energy moments through L vanish separately on every row:

\[
\int E^k f_J(E)\,d\omega_J(E)=0,\qquad 0\le k\le L.
\tag{2}
\]

The scalar \(k=0\) equation is an ordinary finite-mass identity, not a Hilbert pairing. All moments used below are ordinary absolutely convergent integrals.

Define polynomials in E and J by

\[
\mathscr P_0(E,J)=1,\qquad \mathscr P_1(E,J)=E,\qquad
\mathscr P_n(E,J)=2E\mathscr P_{n-1}(E,J)-J^2\mathscr P_{n-2}(E,J).
\tag{3}
\]

Equivalently \(\mathscr P_n(E,J)=J^nT_n(E/J)\) for \(J\ne0\), where \(T_n\) is the Chebyshev polynomial of the first kind. Equation (3) defines the value at \(J=0\) without division:

\[
\mathscr P_n(E,0)=2^{n-1}E^n\quad(n\ge1),\qquad
\mathscr P_0(E,0)=1.
\tag{4}
\]

For a physical input \(E\ge|J|\), let \(d=\sqrt{E^2-J^2}\). Then

\[
\mathscr P_n(E,J)=\frac{(E+d)^n+(E-d)^n}{2},
\qquad
0\le\mathscr P_n(E,J)\le2^{n-1}E^n\quad(n\ge1).
\tag{5}
\]

The upper bound follows from \(x^n+y^n\le(x+y)^n\) for nonnegative x and y. The polynomial has degree n in E and is even in J. Its first terms are

\[
1,\quad E,\quad 2E^2-J^2,\quad 4E^3-3EJ^2.
\]

For scalar output and an integer denominator \(q\ge1\), put

\[
c_q(e;E,J)=
\cos\left(\frac{2\pi\sqrt{e(E+J)}}q\right)
\cos\left(\frac{2\pi\sqrt{e(E-J)}}q\right).
\]

The exact entire expansion is

\[
\boxed{
c_q(e;E,J)=
\sum_{n\ge0}\frac{(-8\pi^2e/q^2)^n}{(2n)!}\,
\mathscr P_n(E,J).}
\tag{6}
\]

To check the factors, use the product-to-sum identity. The squares of the two resulting frequencies, before the common factor \(4\pi^2e/q^2\), are \(2(E+d)\) and \(2(E-d)\). Their average at order n is \(2^n\mathscr P_n\). The \(n=0\) term is one. For example the first two nonconstant terms of (6) are
\(-4\pi^2eE/q^2\) and
\((8\pi^4e^2/(3q^4))(2E^2-J^2)\).

## Exact Ramanujan summation

In the scalar output row, the continued central kernel is absent. The remaining canonical numerator is

\[
Q_{0J}(e,E)=
2\sum_{q\ge1}\frac{S(0,J;q)}q[c_q(e;E,J)-1].
\tag{7}
\]

Inversion permutes the invertible residues modulo q, so \(S(0,J;q)\) is the Ramanujan sum

\[
c_q(J)=\sum_{\substack{r\bmod q\\(r,q)=1}}
e^{2\pi iJr/q}.
\]

For \(n\ge1\), define

\[
\boxed{
A_n(J):=\sum_{q\ge1}\frac{c_q(J)}{q^{2n+1}}
=
\begin{cases}
\displaystyle\frac{\sigma_{-2n}(|J|)}{\zeta(2n+1)},&J\ne0,\\[6pt]
\displaystyle\frac{\zeta(2n)}{\zeta(2n+1)},&J=0.
\end{cases}}
\tag{8}
\]

Here \(\sigma_{-2n}(N)=\sum_{d\mid N}d^{-2n}\) is a finite divisor sum. The nonzero-J identity is Ramanujan's original formula, [“On certain trigonometrical sums and their applications in the theory of numbers,” Transactions of the Cambridge Philosophical Society 22 (1918), 259–276, §7, Eq. (7.2)](https://ramanujan.sirinudi.org/Volumes/published/ram21.pdf), inspected in the linked transcription on 2026-09-23.

A short proof also fixes the normalization. Möbius inversion gives

\[
c_q(J)=\sum_{d\mid(q,J)}d\,\mu(q/d).
\]

For \(J\ne0\), summing at a real exponent \(s>2\) and writing \(q=dr\) gives

\[
\sum_{q\ge1}\frac{c_q(J)}{q^s}
=\sum_{d\mid |J|}d^{1-s}
\sum_{r\ge1}\frac{\mu(r)}{r^s}
=\frac{\sigma_{1-s}(|J|)}{\zeta(s)}.
\]

For \(J=0\), \(c_q(0)=\varphi(q)\), and the same divisor identity instead gives \(\zeta(s-1)/\zeta(s)\). These manipulations are absolutely convergent at the exponents \(s=2n+1\ge3\) used here. In particular,

\[
0<A_n(J)\le\frac{\zeta(2n)}{\zeta(2n+1)}\le\zeta(2n).
\tag{9}
\]

The \(n=0\) term must not be included in (8). It was removed by the subtraction of one in (7) before any denominator sum. No continuation of a divergent \(q^{-1}\) series is used.

Combining (6)–(8) gives the scalar kernel itself:

\[
\boxed{
Q_{0J}(e,E)=
2\sum_{n\ge1}
\frac{(-8\pi^2e)^n}{(2n)!}A_n(J)\mathscr P_n(E,J).}
\tag{10}
\]

For example, at \(J=0\) its linear term is
\(-8\pi^2eE\,\zeta(2)/\zeta(3)\), agreeing with
\(-2\sum_q\varphi(q)\sin^2(2\pi\sqrt{eE}/q)/q\).

## Exact field and convergence

Set

\[
\beta_n=\sum_{|J|\le b}A_n(J)
\int\mathscr P_n(E,J)f_J(E)\,d\omega_J(E).
\tag{11}
\]

The sum has finitely many physical integer rows. Since every \(\mathscr P_n\) has degree n, (2) gives \(\beta_n=0\) for \(1\le n\le L\). The complete scalar regular field is

\[
\boxed{
(Q_Cf)_0(e)=
2\sum_{n\ge L+1}\frac{(-8\pi^2e)^n}{(2n)!}\beta_n.}
\tag{12}
\]

To justify all interchanges directly, on \(|e|\le R\), \(E\le U\), use \(|c_q(J)|\le q\), (5), and

\[
2\sum_{n\ge1}\sum_{q\ge1}
\frac{(8\pi^2R)^n}{(2n)!q^{2n}}\,
2^{n-1}U^nT_f
\le
\zeta(2)T_f\bigl[\cosh(4\pi\sqrt{RU})-1\bigr]<\infty.
\tag{13}
\]

This is a bound on the series of absolute integrated terms, not a cancellation argument. It proves interchange of the denominator sum, the power series, the ordinary source/output integrals, and the finite spin sum. The field in (12) is entire in e. In particular it vanishes to order at least \(L+1\) at the scalar origin.

The full corrected scalar field is

\[
(R_Cf)_0(e)=(Q_Cf)_0(e)+12\sqrt e
\int\sqrt E\,f_0(E)\,\frac{dE}{E}.
\tag{14}
\]

The last integral is finite for these profiles. It is zero for the square-root construction. It is an additional separately evaluable term for the ordinary energy interpolant. The assertions concern direct action on f, not action on \(P_C^{-1}f\).

## Finite Taylor evaluator and rigorous tail

Choose an integer \(M\ge L\), set \(m=M+1\), and define the finite polynomial

\[
V_M(e)=2\sum_{n=L+1}^{M}\frac{(-8\pi^2e)^n}{(2n)!}\beta_n,
\tag{15}
\]

with an empty sum equal to zero. A useful tail bound does not require an eventual ratio condition on the absolute power series. The real cosine Taylor remainder, followed by the product-to-sum identity, gives

\[
\left|c_q(e;E,J)-
\sum_{n=0}^M\frac{(-8\pi^2e/q^2)^n}{(2n)!}\mathscr P_n(E,J)\right|
\le
\frac{(8\pi^2e)^m}{(2m)!q^{2m}}\mathscr P_m(E,J)
\tag{16}
\]

for every physical input and every \(e\ge0\). Indeed each real cosine remainder is bounded by the magnitude of its first omitted even power. Summing the absolute denominator remainder in (7) and using (5) yields

\[
\boxed{
|(Q_Cf)_0(e)-V_M(e)|
\le
\frac{\zeta(2m)(16\pi^2e)^m}{(2m)!}
\sum_J\int E^m|f_J(E)|\,d\omega_J(E)
\le
\frac{\zeta(2m)T_f(16\pi^2eU)^m}{(2m)!}.}
\tag{17}
\]

This estimate includes every arithmetic denominator. It holds for all \(M\ge L\), not just after the ratio of successive absolute terms becomes smaller than one. For fixed finite \(a,L\), its right side tends to zero as \(M\to\infty\).

Replacing e by C in (17) gives a uniform bound on the complete scalar output band. Its retained \(e^m\) factor also gives the scalar Hilbert estimate

\[
\|(Q_Cf)_0-V_M\|_{L^2((0,C),de/e)}
\le
\frac{\zeta(2m)T_f(16\pi^2CU)^m}{(2m)!\sqrt{2m}}.
\tag{18}
\]

There is no integration of a constant error bound against \(de/e\).

For a finite evaluator supplied with certified coefficients
\(|\widehat\beta_n-\beta_n|\le\varepsilon_n\), the additional pointwise error is at most

\[
2\sum_{n=L+1}^M
\frac{(8\pi^2e)^n}{(2n)!}\varepsilon_n.
\tag{19}
\]

For a uniform bound use \(e=C\); for a scalar Hilbert bound divide the nth summand at C by \(\sqrt{2n}\) and sum. The final numerical evaluation error of the polynomial itself must be included as well.

There is a simple concrete linear Taylor cutoff for the two prescribed degree choices. Take \(M=\lceil8a\rceil\), so \(m\ge8a\), and put \(q_v=2\pi\sqrt{\gamma v}=\pi\sqrt6/5<8/5\). From \((2m)!\ge(2m/\mathrm e)^{2m}\) and \(\mathrm e<3\), (17) gives

\[
\sup_{0\le e\le C}|(Q_Cf)_0(e)-V_M(e)|
\le\zeta(2)T_f\left(\frac35\right)^{16a}.
\tag{19a}
\]

Here \(\mathrm e\) is the exponential constant, while e elsewhere is output energy. Since \(\log(5/3)>1/2\) and the two profiles have total-variation upper rate at most \(209/40\), this tail has upper logarithmic rate below \(-111/40\). The logarithm inequality follows, for example, from \(\mathrm e<11/4<25/9\). This is only a truncation-error rate: it places no bound on the finite polynomial \(V_M\), whose coefficients and cancellations still must be evaluated.

The arithmetic weights are also finitely certifiable. For any \(s>1\) and integer \(N\ge1\),

\[
\sum_{r=1}^N r^{-s}+\frac{(N+1)^{1-s}}{s-1}
\le\zeta(s)\le
\sum_{r=1}^N r^{-s}+\frac{N^{1-s}}{s-1}.
\tag{20}
\]

Combining these positive intervals with the finite divisor sums encloses every \(A_n(J)\). This sums the original arithmetic denominators analytically; the optional short zeta enclosures are a different computation and require no Kloosterman matrix.

## Source-only moments and a correlated vacuum enclosure

For the actual Riesz profiles, let \(\Pi_J\) be the projection used in [row field evaluation](row-field-evaluation.md), Eq. (5): the degree-L Lebesgue Legendre projection on I for the energy construction and all nonzero rows, or the degree-\(2L+1\) projection in \(s=\sqrt E\) on the scalar row of the square-root construction. The projected polynomial is evaluated at the source point even though it lies outside I.

Define the finite polynomial residual

\[
H_{n,J}(t)=\mathscr P_n(t,J)-(\Pi_J\mathscr P_n)(t).
\tag{21}
\]

For a nonzero row it is a polynomial in t. On the square-root scalar row it is a polynomial in \(\sqrt t\). Substitution of the exact Riesz coefficients gives

\[
\int\mathscr P_n(E,J)f_J(E)\,d\omega_J(E)
=\int H_{n,J}(t)n_{a,J}(t)\,d\omega_J(t).
\tag{22}
\]

Thus (15) can be evaluated from actual source moments alone. The projection and the recurrence (3) are finite polynomial algebra; no integration over the shell is required after its polynomial coefficients are formed.

There is also a source-only version of (17). Let \(\Lambda_J(t)\) bound the projection's evaluation norm on the shell supremum norm. Explicit choices are

\[
\Lambda_J(t)=
\begin{cases}
\displaystyle\sum_{k=0}^L(2k+1)|P_k(T(t))|,
&\text{energy projection},\\[4pt]
\displaystyle\sum_{k=0}^{2L+1}(2k+1)
|P_k(\tau(\sqrt t))|,
&\text{square-root scalar projection},
\end{cases}
\]

\[
T(t)=\frac{400t/a-93}{3},\qquad
\tau(s)=\frac{2s-\sqrt{\alpha a}-\sqrt U}{\sqrt U-\sqrt{\alpha a}}.
\]

Applying the scalar kernel remainder before and after the projection proves

\[
\boxed{
|(Q_Cf)_0(e)-V_M(e)|
\le
\frac{\zeta(2m)(16\pi^2e)^m}{(2m)!}
\sum_J\int_0^b
[t^m+U^m\Lambda_J(t)]|n_{a,J}(t)|\,d\omega_J(t).}
\tag{23}
\]

The lower endpoint on a nonzero row is \(|J|\). Either (17) or (23), or the smaller certified value, may be used. The same division by \(\sqrt{2m}\) gives its scalar Hilbert version. For a completely elementary finite bound, use
\(\Lambda_J(t)\le(L+1)^2 62^L\) in the energy coordinate and
\(\Lambda_0(t)\le(2L+2)^2 124^{2L+1}\) in the square-root coordinate, together with the proved source total variation.

To use the explicitly known denominator-one vacuum numerator, put

\[
W_{M,J}(t;e)=
2\sum_{n=L+1}^M
\frac{(-8\pi^2e)^n}{(2n)!}A_n(J)H_{n,J}(t),
\]

\[
V_{M,1}(e)=
-\sum_J\int_0^b W_{M,J}(t;e)q^{(1)}_{a,J}(t)\,d\omega_J(t).
\tag{24}
\]

The inherited actual-source remainder is dominated by

\[
d\tau_J(t)=512at\,e^{2\pi\sqrt{at}}\,d\omega_J(t),
\qquad
|q^{\rm vac}_{a,J}-q^{(1)}_{a,J}|\,d\omega_J\le d\tau_J.
\]

It holds down to zero on the scalar row by the normal-series bound; the continued central source term is absent there. Consequently a certified evaluation \(\widehat V_{M,1}(e)\) with absolute numerical error at most \(\eta_{\rm num}(e)\) obeys

\[
\boxed{
|(Q_Cf)_0(e)-\widehat V_{M,1}(e)|
\le {\rm Tail}_M(e)+\eta_{\rm num}(e)
+\sum_J\int_0^b|W_{M,J}(t;e)|\,d\tau_J(t),}
\tag{25}
\]

where \({\rm Tail}_M\) is either valid bound (17) or (23). The source-minus-output dependence remains inside \(H_{n,J}\), and all finite n cancellations remain inside \(W_{M,J}\). In particular this encloses the profile built from the actual source, not just a different profile built from \(q^{(1)}\).

A completely explicit uniform version of the last term is

\[
2\sum_{n=L+1}^M\frac{(8\pi^2C)^n}{(2n)!}
\sum_J A_n(J)\int_0^b|H_{n,J}(t)|\,d\tau_J(t).
\tag{26}
\]

For its Hilbert version, divide the nth summand by \(\sqrt{2n}\). The integral in (26) has a finite elementary upper bound using
\[
|H_{n,J}(t)|
\le2^{n-1}[t^n+U^n\Lambda_J(t)]
\]
and \(\sum_J\int d\tau_J\le1536ab^2e^{2\pi\sqrt{ab}}\). Retaining the full signed polynomial in (25) can be much sharper. Increasing M removes the Taylor tail; it does not by itself remove the uncertainty in the actual vacuum source.

## Finite source implementation and scope

No large quadrature is necessary to define or certify (24). The stable factorization used in the companion evaluator is

\[
q^{(1)}_{a,J}(t)=32\pi^4(t^2-J^2)\chi_a(t+J)\chi_a(t-J),
\]

\[
\chi_a(u)=\operatorname{sinhc}(\alpha_a\sqrt u)
\operatorname{sinhc}(\alpha'_a\sqrt u),\qquad
\alpha_a=\pi(\sqrt a+\sqrt{a-2}),\quad
\alpha'_a=2\pi^2/\alpha_a.
\tag{27}
\]

Each \(\operatorname{sinhc}(A\sqrt u)\) has the positive power series
\(\sum_{k\ge0}(A^2u)^k/(2k+1)!\).
On \(0\le u\le2b\), after truncation at k=P, set \(T=A\sqrt{2b}\). If
\[
\rho=\frac{T^2}{(2P+4)(2P+5)}<1,
\]
the omitted tail is at most
\[
\frac{T^{2P+2}}{(2P+3)!(1-\rho)}.
\tag{28}
\]
The product error follows by telescoping the four factors, each bounded by its corresponding \(e^T\). These bounds are multiplied by \(32\pi^4(t^2-J^2)\) and the certified absolute polynomial bound for \(W_{M,J}\) to form part of \(\eta_{\rm num}\).

After this finite truncation, nonzero-row integration reduces to
\[
I_r(J;b)=\int_{|J|}^b\frac{t^r}{\sqrt{t^2-J^2}}\,dt,\qquad
I_0=\operatorname{arcosh}(b/|J|),\quad I_1=\sqrt{b^2-J^2},
\]
\[
I_r=\frac{b^{r-1}\sqrt{b^2-J^2}}r
+\frac{(r-1)J^2}{r}I_{r-2}\quad(r\ge2).
\tag{29}
\]
The scalar source polynomial retains its factor \(t^2\). Its required integer or half-integer exponents are therefore positive, and
\(\int_0^b t^\rho\,dt/t=b^\rho/\rho\) for \(\rho>0\).
The rows \(|J|=b\), if present, have zero continuous source mass.

The resulting scalar evaluator uses finitely many source rows, the recurrence (3), finite divisor sums, enclosed zeta values, and finite polynomial arithmetic. It avoids both the general \(q\le2048\) denominator array and the Kloosterman sums for scalar output. No high-degree coefficient evaluation, quadrature, or numerical field value has been computed in this note. Large cancellation can still demand high precision; this is a validity and reduction result, not a claim of numerical conditioning.

Equations (17)–(18), (23), and (25) are finite error certificates. They do not alone establish a new asymptotic residual exponent, a bound on the nonzero output rows, a threshold equation, or an improvement to the full inverse-energy criterion. The ordinary interpolant's additional rank term in (14) remains separate.

## Review

The complete argument received independent and root reviews. The independent audit checked every equation, the primary Ramanujan identity, the scalar limit, real Taylor remainders, the linear cutoff, source dependence, and scalar-origin integrability. Thirteen exact cosine–Chebyshev polynomial identities and three cutoff/rate comparisons also passed. The only clarification was the local definition of gamma. No finite field value was inferred from the error estimates.
