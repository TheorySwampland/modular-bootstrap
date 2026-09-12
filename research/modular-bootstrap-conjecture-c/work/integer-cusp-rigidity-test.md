# Integer cusp rigidity test

Date: 12 September 2026. Scope: the complete torus class in [ENTRY.md](../ENTRY.md) and [the statement](../input/statement.md). There are nonzero, fully modular, discrete signed integer perturbations with strictly positive left and right Virasoro weights whose first-dimension ratio approaches \(1/8\). They preserve the exact vacuum, every chiral row, and every primary coefficient below their support. Their negative coefficients prevent them from being positive spectra. This gives a full modular countertest to rigidity of a signed high-gap remainder; it does not refute Conjecture C.

The construction below takes powers of one published cuspidal function and checks its complete character expansion. It does not assume a finite character span for an unknown member of \(\mathcal T_c\). It complements the [existing integer-transform warning](integer-transform-route.md), the [finite-character obstruction](construction-route.md#finite-modular-character-obstruction), and the [atomic completion audit](infinite-seed-route.md#an-exact-atomic-modular-completion).

## Exact comparison

Put \(\xi=(c-1)/24\), \(a=2\xi\), and define the pure primary numerator \(P_Z=|\eta|^2Z\). Its vacuum is the complete four-term expression

\[
V_c=q^{-\xi}\bar q^{-\xi}
-q^{1-\xi}\bar q^{-\xi}
-q^{-\xi}\bar q^{1-\xi}
+q^{1-\xi}\bar q^{1-\xi}.
\tag{1}
\]

For two spectra with the same exact vacuum and no chiral primary, subtraction gives

\[
P_Z-P_R
=\sum_{h,\bar h>0}b_{h,\bar h}
q^{h-\xi}\bar q^{\bar h-\xi},
\qquad b_{h,\bar h}=d_Z(h,\bar h)-d_R(h,\bar h).
\tag{2}
\]

Missing coefficients are zero, and equal weight pairs are combined. If both spectra are discrete integer spectra, the coefficients in (2) are signed integers with locally finite support and absolute thermal convergence. Full modularity holds for \(D=Z-R\) and for \(F=\sqrt y(P_Z-P_R)\); the pure series \(P_Z-P_R\) instead has weight \((1/2,1/2)\).

A gap above \(a\) in the support of (2) makes \(F\) exponentially decaying at the cusp. A gap above \(c/12\) also makes \(D\) exponentially decaying. These two thresholds differ by \(1/12\). Cuspidal here means exponential decay at infinity; it does not assert vanishing angular average or membership in the Maass cusp eigenspace.

The actual positivity requirement after adding any signed perturbation \(D\), with primary coefficients \(b\), is

\[
d_Z(h,\bar h)+m b_{h,\bar h}\geq0
\quad\text{for every weight pair},\qquad m\in\mathbb Z.
\tag{3}
\]

In particular, for \(m>0\), each negative coefficient requires the exact spectral overlap

\[
d_Z(h,\bar h)\geq m|b_{h,\bar h}|.
\tag{4}
\]

Neither integrality nor modularity turns (4) into an automatic condition or an impossibility. The full class permits specially matched spectra; a genericity assertion cannot replace this coefficientwise comparison.

## Source hypothesis

[Kaidi–Perlmutter, arXiv:2008.02190v3, 23 October 2020](https://arxiv.org/html/2008.02190v3), Theorem 5.1, distinguishes nonexistence with positive coefficients from existence with signed integer coefficients. Its §5.3.2 provides the seed used below. Claim 6.2 explicitly qualifies spectral uniqueness by absence of fine tuning. The separate vector-valued result in §3 uses a finite-dimensional holomorphic modular representation; its integral corollary assumes rational leading exponents and, in that version, the stated integrality conjecture. None of those assumptions supplies a finite representation for the unrestricted torus class.

The positive-coefficient obstruction relevant here has a direct proof. Suppose a nonzero pure series \(P(iy)=\sum b_Ee^{-2\pi yE}\), with \(E>0\), is weight \((1/2,1/2)\), exponentially decaying at infinity, and has \(b_E\geq0\). Then

\[
P(iy)=y^{-1}P(i/y)\longrightarrow0
\qquad(y\downarrow0).
\tag{5}
\]

Any one positive term has a positive limit as \(y\downarrow0\), contradicting (5). This proof needs no integrality. It cannot be applied to the signed difference (2).

## Explicit modular perturbation

Use the five ordinary \(\widehat{su(2)}_4\) characters \(u_i\), numbered \(i=0,\ldots,4\). Their central charge is two and their leading terms are

\[
u_i(q)=(i+1)q^{r_i}(1+O(q)),
\qquad
(r_0,r_1,r_2,r_3,r_4)
=\frac1{24}(-2,1,6,13,22).
\tag{6}
\]

Their coefficients are integers and the series converge absolutely for \(|q|<1\). Define the published difference

\[
C=u_0\bar u_4+u_4\bar u_0+|u_2|^2-|u_1|^2-|u_3|^2.
\tag{7}
\]

For completeness, full modular invariance follows from the standard matrices

\[
S_{ij}=\frac1{\sqrt3}
\sin\frac{(i+1)(j+1)\pi}{6},
\qquad
T_{ij}=\delta_{ij}e^{2\pi ir_i}.
\tag{8}
\]

The gluing matrix \(M\) of (7) has \(M_{04}=M_{40}=M_{22}=1\), \(M_{11}=M_{33}=-1\), and other entries zero. Direct multiplication gives \(S^tMS=M\). The only off-diagonal terms join exponents differing by one, so \(T^\dagger MT=M\). This verifies \(S\) and \(T\) on the whole upper half plane.

The first monomials are

\[
C=-4(q\bar q)^{1/24}
+9(q\bar q)^{1/4}
+5\bigl(q^{-1/12}\bar q^{11/12}
+q^{11/12}\bar q^{-1/12}\bigr)
+\cdots.
\tag{9}
\]

The omitted terms have total exponent greater than \(5/6\). In particular \(C\) is nonzero and exponentially decaying uniformly in the angular variable. The negative individual exponent in the third term is compatible with its positive total exponent.

**Proposition.** For any integer \(n\geq1\) and any real \(c>2n\), the fully modular function \(D_n=C^n\) has an expansion

\[
D_n=\sum_{h,\bar h>0}b^{(n,c)}_{h,\bar h}
\chi_h^{(c)}\overline{\chi_{\bar h}^{(c)}},
\qquad b^{(n,c)}_{h,\bar h}\in\mathbb Z,
\tag{10}
\]

with locally finite support, integer spin, and absolute convergence at every positive temperature. Every supported pair obeys

\[
h,\bar h\geq\frac{c-2n}{24}>0,
\qquad
\Delta\geq\frac{c+n}{12}
=a+\frac{n+1}{12}.
\tag{11}
\]

The second bound is attained at the scalar pair

\[
h=\bar h=\frac{c+n}{24},
\qquad b^{(n,c)}_{h,\bar h}=(-4)^n.
\tag{12}
\]

**Proof.** Expand \(P_n=|\eta|^2C^n\). Each chiral exponent of \(C\) is at least \(-1/12\), and every total exponent is at least \(1/12\). The eta product contributes a leading chiral exponent \(1/24\) and only nonnegative integral shifts. Thus each chiral exponent of \(P_n\) is at least \((1-2n)/24\), and each total exponent is at least \((n+1)/12\). Adding the target shift \(\xi\) in each chirality proves (11). The unique minimum-total-exponent monomial of \(C\) is the first term of (9), so its \(n\)-th power proves (12).

Finite products of the absolutely convergent character series and the eta product remain absolutely convergent. All coefficients are integers. Their exponents lie in a finite union of rational lattices bounded below, which ensures local finiteness after equal pairs are grouped. Products preserve the integral spin of (7), and multiplication by \(|\eta|^2\) changes spins only by integers. Finally, division by \(|\eta|^2\) gives (10) exactly. \(\square\)

No approximation or completion is used in this proposition. The reduced invariant

\[
F_n=\sqrt y\,|\eta|^2C^n
\tag{13}
\]

is smooth, exponentially decaying at the cusp, and belongs to modular \(L^2\). The universal \(\sqrt y\) is not an integer spectral coefficient; the pure series with integer coefficients is \(P_n\).

## Row and sign check

Because all target weights in (11) are strictly positive, (10) adds no vacuum or chiral primary. In particular, adding \(mD_n\) to any member of \(\mathcal T_c\) leaves all four terms (1) unchanged, including their signs. All coefficients with \(\Delta<(c+n)/12\) also stay unchanged.

There are separately polar nonchiral rows. The minimum-left-weight row contains

\[
(h,\bar h)
=\left(\frac{c-2n}{24},\frac{c+22n}{24}\right),
\qquad J=-n,
\qquad b=5^n.
\tag{14}
\]

This follows uniquely from \((u_0\bar u_4)^n\) and the leading eta factors. The reflected pair also occurs. Here \(h<\xi\), but \(h>0\) and \(\Delta>a\). Thus (10) preserves every total-energy polar coefficient \(\Delta\leq a\), while it can change the region \(h<\xi\) or \(\bar h<\xi\). A high dimension gap does not exclude that region, so suppressing it would add an impermissible twist restriction.

Every \(n\) has a negative coefficient. Odd \(n\) already has the negative coefficient (12). For even \(n\), the next scalar pair is

\[
h=\bar h=\frac{c+n+5}{24},
\qquad b=9n(-4)^{n-1}<0.
\tag{15}
\]

It comes from one \(+9(q\bar q)^{1/4}\) term and \(n-1\) leading terms in (9). Its total increment above (12) is \(5/12\), smaller than the increment \(3/4\) of an off-diagonal term and the increment one of any eta or character descendant. Hence nothing cancels it. Even though \(C^{2m}\) is pointwise nonnegative on the physical upper half plane, its primary coefficients are not nonnegative.

## Fixed fractional margin

Take \(c_n=2n+1\). Then the signed perturbation has strict nonchiral support and

\[
\frac{\Delta_{\min}(D_n;c_n)}{c_n}
=\frac{3n+1}{12(2n+1)}
\longrightarrow\frac18.
\tag{16}
\]

For every fixed \(0<\delta<1/24\), its entire primary support lies above \(a_{c_n}+\delta c_n\) for all sufficiently large \(n\). Nonzero integer multiples \(mD_n\) have the same support and row cancellation. In particular,

\[
\|mF_n\|_{L^2}=|m|\,\|F_n\|_{L^2},
\tag{17}
\]

so the signed assumptions alone do not bound its amplitude at fixed \(c_n\). This rules out vanishing or a uniform amplitude estimate based only on full modularity, signed integrality, discreteness, exact vacuum/chiral cancellation, and a high dimension support gap.

Equation (16) is not a lower bound on \(G_{\mathrm{torus}}\). The \(D_n\) have no vacuum and fail coefficient positivity. No eligible base \(Z\) satisfying every overlap inequality (4), and no positive pair separated by \(D_n\), has been constructed. Finite character spans are used only to manufacture this signed test; adding such a correction to an infinite-orbit vacuum spectrum does not make that spectrum finite-dimensional.

### Noncuspidal projection

Let \(\Pi_{\mathrm{nc}}\) be the orthogonal projection in modular \(L^2\) onto the constant and Eisenstein spectrum, and let \(V=\pi/3\) be the area of a standard fundamental domain \(\mathcal F\), with \(d\mu=dx\,dy/y^2\). The angular constant term is nonzero:

\[
A_n(y):=\int_0^1 F_n(x+iy)\,dx
\sim(-4)^n\sqrt y\,e^{-2\pi y(n+1)/12}
\qquad(y\to\infty).
\]

For a smooth compactly supported test function \(\psi(y)\), unfolding its incomplete Eisenstein series gives \(\langle F_n,E_\psi\rangle=\int_0^\infty A_n(y)\overline{\psi(y)}\,dy/y^2\). Choose a nonzero real \(\psi\geq0\) supported sufficiently far up the cusp, where \(A_n\) has a fixed nonzero sign. The pairing is nonzero. Since incomplete Eisenstein series lie in the constant and Eisenstein subspace, this proves \(\Pi_{\mathrm{nc}}F_n\neq0\) for every \(n\).

For a quantitative estimate restrict to even \(n\). Then \(F_n\geq0\) pointwise, and it is nonzero. Its constant projection is already nonzero, despite its exponential decay at infinity.

Choose once and for all a relatively compact open patch \(U\) in the interior of \(\mathcal F\) on which \(|C|\geq r>0\). Such a patch exists because \(C\) is continuous and not identically zero. Put

\[
w_*:=\inf_U\sqrt y\,|\eta|^2>0,
\qquad K:=\frac{w_*\operatorname{area}(U)}{\sqrt V}>0.
\]

Projection onto the normalized constant function gives the exact lower bound

\[
\|\Pi_{\mathrm{nc}}F_n\|_2
\geq\frac1{\sqrt V}\int_{\mathcal F}F_n\,d\mu
\geq K r^n,
\qquad n\text{ even}.
\tag{18}
\]

For \(c_n=2n+1\) and the integer amplitude \(M_n=\lceil e^{c_n^2}\rceil\), equations (11), (15), and (18) hold with unchanged support and coefficients multiplied by \(M_n\). In particular,

\[
\frac1{c_n}\log
\|\Pi_{\mathrm{nc}}(M_nF_n)\|_2
\geq c_n+\frac n{c_n}\log r+\frac{\log K}{c_n}
\longrightarrow+\infty
\tag{19}
\]

along even \(n\). Thus the signed hypotheses do not give a finite exponential rate bound even after projecting away the Maass cusp spectrum. The explicit negative scalar coefficient (15) remains present. Equation (19) says nothing about the amplitude compatible with (3) on top of an actual positive spectrum.

## Reference limitation

To apply a rigidity argument to an actual high-gap spectrum, every reference contribution must survive the subtraction audit.

* Subtracting the bare vacuum (1) cancels the exact polar source but loses full modularity.
* A modular reference with a nonzero continuous primary measure leaves its negative continuous part in (2) when subtracted from an atomic spectrum. An atomic signed correction such as (10) cannot cancel it, by uniqueness of the Lebesgue decomposition. The [construction audit](construction-route.md#poincaré-completion-and-discreteness) already records this obstruction.
* A discrete reference with extra primaries below \(g\) makes the difference there equal to minus those reference coefficients. Such a reference does not give a remainder supported above \(g\). Unmatched states at \(\Delta\leq a\) also spoil exponential decay of the reduced remainder.
* A left chiral reference primary of multiplicity \(r\) contributes to the difference the exact pair \(-r q^{h-\xi}\bar q^{-\xi}+r q^{h-\xi}\bar q^{1-\xi}\); a right chiral primary has the reflected pair. Its boundary row is not removed merely by matching the unit vacuum. Neither of the two charge-two WZW partition functions used to form (7) is an eligible reference for the no-chiral class.

The [infinite completion obstruction](infinite-completion-route.md#construction-consequence) excludes using a finite block ansatz to supply the missing eligible vacuum reference. The present countertest leaves one specific missing condition: coefficientwise positivity must constrain the signed correction through its exact overlap with a complete reference spectrum. No such universal comparison bound follows from the audited theorem or from the explicit family above.

## Review

An independent checker reviewed the complete note and verified the full-character exponent shift, local finiteness, absolute convergence, the leading coefficient (12), the noncancellable negative coefficient (15), and the projected-norm amplification (18)–(19). The modular matrix identity was also checked exactly over \(\mathbb Q(\sqrt3)\), and the separately polar row (14) was checked directly. The published seed and theorem scope were inspected at the linked v3 on 12 September 2026. The power family and its target-charge interpretation are derived above; no literature novelty claim is made. Only this note was written.
