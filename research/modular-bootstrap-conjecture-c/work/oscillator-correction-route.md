# Oscillator correction route

Date: 11 September 2026. This note tests removal of the oscillator chiral row left by the positive indefinite theta construction in [Indefinite theta route](indefinite-theta-route.md). It supplies two further obstructions within specified construction classes. Enhanced level-one \(A_{N-1}\) symmetry, including automorphisms that mix Cartan oscillators with charged currents, fixes an explicit positive-norm weight-four Virasoro primary for every \(N\ge4\). Separately, at fixed oscillator rank, signed mixing of the exact connected horizontal-singlet rows cannot produce the isolated Virasoro vacuum when taking the sum or limit commutes with projection onto the right vacuum.

The second statement permits infinitely many distinct global spectra and signed coefficients; it does not assume a finite-dimensional modular representation for their complete partition functions. Its uniform vacuum-projection hypothesis is additional. A limit with signed mass concentrating at the chiral boundary can evade it. Neither result constructs a spectrum in \(\mathcal T_c\) or proves Conjecture C.

## Required row

Put \(q=e^{2\pi i\tau}\), \(S(q)=\prod_{n\ge1}(1-q^n)^{-1}\), and fix an integer \(K>1\). For a construction written with the common oscillator denominator

\[
\mathcal Z(\tau_L,\tau_R)
=\frac{\mathcal A(\tau_L,\tau_R)}
 {\eta(\tau_L)^K\eta(\tau_R)^K},
\]

the right vacuum projection of an eligible \(c=K\) spectrum must be

\[
\lim_{Y\to\infty}e^{-\pi K Y/12}\mathcal Z(\tau,iY)
=\chi_{\mathrm{vac},K}(\tau)
=q^{-K/24}(1-q)S(q).
\tag{1}
\]

Thus its charge numerator row must equal

\[
B_K(q)=\eta(\tau)^K\chi_{\mathrm{vac},K}(\tau)
=(1-q)\prod_{n\ge1}(1-q^n)^{K-1}.
\tag{2}
\]

In particular, \([q]B_K=-K\). Negative numerator coefficients are required in this presentation; this does not mean negative physical state or Virasoro-primary multiplicities. The coefficient-cone discussion in [Indefinite theta route](indefinite-theta-route.md#vacuum-subtraction-in-a-general-pairing) already distinguishes these conditions.

The function \(B_K\) is not a polynomial for \(K>1\). For \(q=e^{-t}\), \(t\downarrow0\),

\[
0<B_K(e^{-t})
\le (1-e^{-t})
 (1-e^{-1})^{(K-1)\lfloor1/t\rfloor}.
\tag{3}
\]

It vanishes faster than every power of \(t\), whereas a nonzero polynomial has a finite order of vanishing at \(q=1\). Since \(B_K(0)=1\), the zero polynomial is also excluded. For \(K=1\), by contrast, \(B_1=1-q\); that exceptional rank is outside the present \(c>1\) construction.

## An exact signed cancellation test

Signed modular mixing really can cancel oscillator currents while retaining positive integer physical multiplicities. In the circle convention

\[
Z_R=\frac1{|\eta|^2}
\sum_{m,n\in\mathbb Z}
q^{(m/R+nR)^2/4}\bar q^{(m/R-nR)^2/4},
\]

with self-dual radius \(R=1\), the reflection orbifold obeys the exact identity

\[
Z_{\mathrm{orb}}(R)=\frac12 Z_R+Z_2-\frac12 Z_1.
\tag{3a}
\]

The right side is modular. Its positive integer state decomposition follows from the reflection-invariant untwisted sector and the two projected twisted sectors of the left side. The latter have ground weights \((1/16,1/16)\). These sector formulas, radius-independent correction, and circle/orbifold intersection are given in Paul Ginsparg, [Applied Conformal Field Theory](https://arxiv.org/pdf/hep-th/9108028v1), arXiv:hep-th/9108028v1, corrected November 1988, Equations (8.20)–(8.24) and (8.26). His radius \(r\) is related by \(R=\sqrt2\,r\). The compact charge lattice and oscillator products give local finiteness and convergence at every positive temperature.

For \(R^2\) irrational, set \(\theta_M(q)=\sum_{n\in\mathbb Z}q^{Mn^2}\). The right-vacuum numerator in (3a) is

\[
F(q)=\frac12+\theta_4(q)-\frac12\theta_1(q)
=1-q+q^4-q^9+q^{16}-\cdots.
\tag{3b}
\]

Indeed, \(2F-1=\sum_n(-1)^nq^{n^2}
=\prod_{n\ge1}(1-q^n)/(1+q^n)\), so \(F/\eta\) is exactly the even-oscillator projection of the zero-charge Fock space. The weight-one current disappears through signed charge cancellation. The extra chiral contribution first appears at weight four.

For \(K\ge2\) copies, the exact numerator row is \(F^K\), and

\[
F(q)^K-B_K(q)=(K-1)q^2+O(q^3).
\]

Thus the positive integer Virasoro decomposition at \(c=K\) still has relative-stress chiral primaries. A twisted ground state in one factor also keeps the full primary gap at most \(1/8\), uniformly in \(K\). This is an explicit failed construction, used here to show why rejecting a correction merely because it has negative theta weights would be invalid; the product obstruction itself was already known.

## Enhanced horizontal projection

Let \(Q\) be an irreducible simply-laced root lattice of rank \(r\), with roots normalized to squared length two, and let \(G\) be the compact connected horizontal group acting on its level-one affine vacuum module \(V_Q\). This group includes transformations mixing oscillator currents and charged root states. Let \(\rho\) be the Weyl vector, \(W\) the finite Weyl group, and \(m_1,\ldots,m_r\) the exponents, with \(m_1=1\).

**Proposition 1.** The exact graded character of the horizontal-singlet subspace is

\[
\begin{aligned}
\operatorname{Tr}_{V_Q^G}q^{L_0-r/24}
&=\eta(\tau)^{-r}P_Q(q),\\
P_Q(q)
&=\prod_{\alpha>0}(1-q^{\operatorname{ht}\alpha})
=\prod_{i=1}^r\prod_{j=1}^{m_i}(1-q^j).
\end{aligned}
\tag{4}
\]

Equivalently,

\[
\operatorname{Tr}_{V_Q^G}q^{L_0-r/24}
=q^{-r/24}
\prod_{i=1}^r\prod_{n\ge m_i+1}(1-q^n)^{-1}.
\tag{5}
\]

**Proof.** The character refined by the Cartan torus is

\[
\eta(\tau)^{-r}\sum_{\lambda\in Q}
q^{(\lambda,\lambda)/2}z^\lambda.
\]

At each grade, the multiplicity of the trivial finite-dimensional \(G\)-representation is the constant term after multiplying its Weyl-invariant character by \(\prod_{\alpha>0}(1-z^{-\alpha})\). This follows directly from the Weyl character formula: for a dominant highest weight \(\lambda\), a constant term in the resulting alternating numerator requires \(w(\lambda+\rho)=\rho\), hence \(\lambda=0,w=1\).

Using the finite Weyl denominator identity, the constant-term extraction therefore gives

\[
P_Q(q)
=\sum_{w\in W}\det(w)\,
q^{\|\rho-w\rho\|^2/2}
=\sum_{w\in W}\det(w)\,
q^{(\rho,\rho-w\rho)}.
\tag{6}
\]

Because \((\rho,\alpha)=\operatorname{ht}\alpha\) for simply-laced roots, principal specialization of that same denominator identity yields the first product in (4). The root-height/exponent dual-partition identity gives the second product. A primary source and elementary proof of the latter identity is Sankaran Viswanath, [A note on exponents vs root heights for complex simple Lie algebras](https://arxiv.org/pdf/math/0609248), arXiv:math/0609248v1, 8 September 2006, §2. Cancelling the factors against \(\eta^{-r}=q^{-r/24}S^r\) proves (5). All operations are finite at each grade and the characters converge on \(|q|<1\). \(\square\)

For \(r>1\), comparison with the \(c=r\) Virasoro vacuum character shows an extra singlet at weight \(d_2=m_2+1\), where exponents are ordered increasingly. There are no earlier additional states in (5). In the positive-definite invariant Hilbert space, a state at this first additional weight orthogonal to all vacuum descendants is annihilated by every positive Virasoro mode: each such mode maps it to a lower grade consisting solely of vacuum descendants. Thus it is a positive-norm chiral Virasoro primary. The conclusion uses a character count and unitarity, without assuming a freely generated \(\mathcal W\)-algebra presentation.

| Root type | First additional connected-group invariant weight |
| --- | --- |
| \(A_r,\ r\ge2\) | \(3\) |
| \(D_r,\ r\ge4\) | \(4\) |
| \(E_6\) | \(5\) |
| \(E_7\) | \(6\) |
| \(E_8\) | \(8\) |

The exponent lists are \(1,2,\ldots,r\) for \(A_r\), \(1,3,\ldots,2r-3,r-1\) for \(D_r\), and respectively \((1,4,5,7,8,11)\), \((1,5,7,9,11,13,17)\), and \((1,7,11,13,17,19,23,29)\) for the exceptional cases. A primary-source table is Equation (4.18) of Baptiste Cerclé, [\(\mathcal W\)-algebras, Gaussian free fields, and \(\mathfrak g\)-Dotsenko–Fateev integrals](https://doi.org/10.1112/plms.70109), first published 18 December 2025.

For a reducible root lattice of total rank \(K\), the products in (4) multiply. With at least two simple factors, separate invariant stress tensors already give an extra primary at weight two. Adding \(K-r>0\) neutral Heisenberg directions leaves weight-one currents. Accordingly, for these connected horizontal projections at \(K>1\), a chiral primary survives at an integer weight at most eight.

This conclusion applies to an orbifold projection by any subgroup of the specified connected horizontal group, because its invariant space contains \(V_Q^G\). Positive twisted sectors cannot remove an existing untwisted invariant. Projection by disconnected diagram symmetries requires an additional check; it is supplied for the unbounded \(A\)-series below. The horizontal-singlet character by itself is not asserted to be a modular-invariant partition function.

## Full enhanced automorphism of the \(A\)-series

The connected-group weight-three primary of \(A_{N-1}\) can be odd under its outer automorphism. Nevertheless, a different explicit weight-four primary survives the full automorphism group.

**Proposition 2.** For \(N\ge4\), the unitary root-lattice vacuum algebra \(V_{A_{N-1}}\), at central charge \(c=N-1\), contains a positive-norm weight-four Virasoro primary fixed by every automorphism. Every consistent unitary orbifold whose left action is through this automorphism group retains it in the untwisted sector.

**Proof.** Use Cartan oscillators satisfying

\[
[a_m^i,a_n^j]
=m\left(\delta_{ij}-\frac1N\right)\delta_{m+n,0},
\qquad \sum_{i=1}^N a_m^i=0.
\tag{7}
\]

With the vacuum implicit, define

\[
\begin{aligned}
D&=\sum_i(a_{-1}^i)^4,&
A&=\sum_i a_{-3}^i a_{-1}^i,\\
B&=\sum_i(a_{-2}^i)^2,&
C&=\left(\sum_i(a_{-1}^i)^2\right)^2,
\end{aligned}
\]

and

\[
\begin{aligned}
W_4={}&D+
\frac{4(N-2)(N-3)}{N(5N+17)}A
-\frac{3(N-2)(N-3)}{N(5N+17)}B\\
&-\frac{3(7N-5)}{N(5N+17)}C.
\end{aligned}
\tag{8}
\]

Put \(Q_2=\sum_i(a_{-1}^i)^2\), \(Q_{21}=\sum_i a_{-2}^ia_{-1}^i\). Direct oscillator commutation gives

\[
\begin{array}{c|rrrr}
&D&A&B&C\\ \hline
L_1&0&3Q_{21}&4Q_{21}&0\\
L_2&6(N-1)Q_2/N&3Q_2&0&2(N+1)Q_2
\end{array}.
\tag{9}
\]

The coefficients in (8) cancel both rows. Since \(L_1,L_2\) generate the positive Virasoro modes, \(W_4\) is primary.

It remains to check the enhanced group, rather than only linear Cartan rotations. For any root \(\alpha=e_i-e_j\), set \(x=\alpha\cdot a_{-1}\), \(y=\alpha\cdot a_{-2}\), \(z=\alpha\cdot a_{-3}\). In the vertex operator of the charged current \(e^\alpha\), its action on an oscillator polynomial replaces \(a_{-m}\) by \(a_{-m}-\alpha\,u^{-m}\) and multiplies by

\[
\exp\!\left(\sum_{m\ge1}
 \frac{\alpha\cdot a_{-m}}{m}u^m\right)e^\alpha.
\]

The coefficient of \(u^{-1}\), with the final \(e^\alpha\) suppressed, is

\[
R_A=-\frac{x^3}{6}+\frac{xy}{2}-\frac z3,
\qquad
R_D=-2R_A,\quad R_B=-2R_A,\quad R_C=-4R_A.
\tag{10}
\]

Writing (8) as \(D+aA+bB+c_0C\), its coefficients obey \(-2+a-2b-4c_0=0\). Thus every root-current zero mode annihilates \(W_4\); Cartan zero modes also annihilate this charge-zero state. The connected enhanced group fixes it.

The algebra \(V_{A_{N-1}}=L_1(\mathfrak{sl}_N)\) is generated by its weight-one Lie algebra. Restriction to that Lie algebra identifies its automorphism group with \(\operatorname{Aut}(\mathfrak{sl}_N)\), which is the inner group extended by the order-two diagram automorphism. Indeed, restriction is faithful by generation, while any Lie automorphism preserves the invariant bilinear form and extends to the affine vacuum algebra and its simple quotient. This standard structure is stated in Hiroki Shimakura, [Automorphism groups of the holomorphic vertex operator algebras associated with Niemeier lattices and the \(-1\)-isometries](https://www.jstage.jst.go.jp/article/jmath/72/4/72_1119/_pdf), J. Math. Soc. Japan 72 (2020), §3.3, printed pages 1128–1129.

A lift of the Cartan map \(-\mathrm{Id}\) represents the nontrivial outer class, up to an inner Weyl action. Every term of (8) contains an even number of oscillators, so this lift also fixes \(W_4\). Lattice cocycle phases on charged states do not change its action on the charge-zero oscillator state.

Finally the only nonzero inner products among these four states are

\[
\begin{aligned}
\|A\|^2&=3(N-1),&
\|B\|^2&=8(N-1),\\
\|C\|^2&=8(N-1)(N+1),&
\|D\|^2&=\frac{24(N-1)(N^2-3N+3)}{N^2},\\
\langle D,C\rangle&=\frac{24(N-1)^2}{N}.
\end{aligned}
\tag{11}
\]

Substitution gives

\[
\boxed{\displaystyle
\|W_4\|^2=
\frac{144(N-1)(N-2)(N-3)(N+1)}
 {N^2(5N+17)}>0.}
\tag{12}
\]

Tensoring with the right vacuum produces the claimed chiral primary. A positive untwisted invariant cannot be cancelled by adding positive twisted sectors. \(\square\)

This extends the linear-oscillator obstruction in [Construction route](construction-route.md) to all enhanced automorphisms in this particular unbounded family. It is not a theorem about arbitrary interacting deformations, arbitrary vertex algebras, or signed differences of orbifold partition functions.

## Signed mixing at fixed oscillator rank

A proposed correction could first construct modular completions of connected horizontal-singlet sectors, then combine completions with signed weights and vary charge lattices or theta index. The following obstruction concerns their exact right-vacuum rows, even if their complete modular spectra differ in infinitely many ways.

Fix \(K>1\), and let \(\mathcal P_K\) be the span of the polynomials \(P_Q\) in (4), allowing reducible ADE root systems of rank at most \(K\) and the empty root system \(P_\varnothing=1\). There are finitely many such root types. Therefore there is a finite \(D_K\) such that

\[
\mathcal P_K\subseteq\mathbb C[q]_{\le D_K}.
\tag{13}
\]

Neutral oscillator directions do not change this numerator. No claim is made that every lattice orbifold or every completed twisted sector has a row in this space.

**Proposition 3.** Suppose \(Z_N\) are signed finite combinations of functions at fixed \(c=K\), with exact right-vacuum rows

\[
R_N(\tau)=\eta(\tau)^{-K}P_N(q),
\qquad P_N\in\mathcal P_K.
\tag{14}
\]

Assume \(Z_N\) converge locally normally on \(\mathbb H^2\) to \(Z\), and assume uniform vacuum projection: for each compact \(C\subset\mathbb H\),

\[
\lim_{Y\to\infty}
\sup_N\sup_{\tau\in C}
\left|e^{-\pi K Y/12}Z_N(\tau,iY)-R_N(\tau)\right|=0.
\tag{15}
\]

Then \(Z\) cannot have the isolated Virasoro vacuum row (1).

**Proof.** Fix \(C\) and make the remainder in (15) uniformly small by choosing \(Y\) large. At that fixed \(Y\), local normal convergence of \(Z_N\) makes \(R_N\) uniformly Cauchy on \(C\). Its limit is the right-vacuum projection of \(Z\). Multiplying by \(\eta^K\), the limit lies in the finite-dimensional closed polynomial space \(\mathcal P_K\). If (1) held, this polynomial would be \(B_K\), contradicting (3). \(\square\)

The same polynomial argument applies directly to a coefficientwise sum of these exact rows, provided the final row is the sum of the ingredient rows. No sign restriction, integrality assumption, or bound on the number of ingredients is used. Fixed \(K\) is essential: \(D_K\) is allowed to grow with \(K\). Nevertheless, an exact completion at each chosen \(K>1\) must already evade this row obstruction.

Here is a checkable sufficient condition for (15). Write the full state expansion of a regulator as

\[
Z_N(\tau_L,\tau_R)
=q_L^{-K/24}q_R^{-K/24}
\int_{[0,\infty)^2}q_L^h q_R^{\bar h}\,
d\mu_N(h,\bar h),
\tag{16}
\]

where \(\mu_N\) is a real or complex signed locally finite state measure. Its \(\bar h=0\) part defines \(R_N\). For each \(y_0>0\), suppose some \(Y_0>0\), independent of \(N\), satisfies

\[
\sup_N\int e^{-2\pi(y_0h+Y_0\bar h)}\,d|\mu_N|
<\infty
\tag{17}
\]

and

\[
\lim_{\delta\downarrow0}\sup_N
\int_{0<\bar h<\delta}
e^{-2\pi(y_0h+Y_0\bar h)}\,d|\mu_N|=0.
\tag{18}
\]

Then (15) follows. On a left compact set take \(y_0\le\inf\operatorname{Im}\tau\), bound its fixed factor \(|q_L^{-K/24}|\), and split the nonzero-\(\bar h\) measure at \(\delta\). The first piece is bounded by (18), while the second is at most the bound in (17) times \(e^{-2\pi(Y-Y_0)\delta}\). Choose \(\delta\) first and \(Y\) second.

Condition (18) forbids weighted signed variation from concentrating arbitrarily close to the chiral boundary. It is not a consequence of final-spectrum positivity, integer spin, or individual all-temperature convergence. For example, for a fixed positive integer \(j\), the one-atom measures

\[
\mu_N=\delta_{(j+1/N,\,1/N)}
\tag{19}
\]

have positive integer multiplicity, spin \(j\), uniformly bounded thermal moments, and locally normally convergent Laplace transforms. Every regulator has zero right-vacuum row; the limit has an atom at \((j,0)\). Thus their right-vacuum projections do not commute with the limit. This example is not modular, but directly disproves an inference of (15) from those positivity and convergence properties alone.

Consequently a successful signed completion from the row class (14) must either violate uniform vacuum projection, use ingredients with different exact rows, or change the common-oscillator architecture. No particular singular completion meeting full modularity, discrete positive integer final primary counts, the isolated vacuum, and a gap exceeding \(c/12+\varepsilon c\) has been produced here.

## Review

The signed reflection identity and its row were independently checked against the sector formulas and Jacobi identity. Proposition 1 was independently derived by the theta construction reviewer through Weyl constant-term extraction; its use of unitarity only at the first excess grade was checked separately. Proposition 2 was constructed and independently checked by the enhanced-Casimir reviewer and a separate normalization/source reviewer; the note author also checked its Virasoro equations, root residues, Wick contractions, and outer-automorphism action. A separate analytic reviewer accepted Proposition 3 and its sufficient signed-measure criterion, checking the order of limits, fixed-\(K\) polynomial closure, the left prefactor, and the required quantifier for every left height \(y_0>0\). A mistaken draft anchor and the sign convention in the constant-term explanation were corrected; neither changed a displayed result. No numerical computation is being used as a substitute for the exact arguments above.

Final status: the complete artifact received an additional read-through after those corrections. Its formula transcription, source normalization, construction scope, and limit quantifiers were accepted. The note is frozen for integration.
